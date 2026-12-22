"""Aggregate sound quality checks for Berg et al., JASA 149 (2021), pp. 2756–2759.

Usage: python -B sq_strokes.py /path/to/journal.pdf [--write] [--bars bars.csv]
Default: check sq_strokes.csv in the data folder. Requires Python, NumPy, Pillow,
pdfimages and pdftocairo. No subject-level files or coordinates are exported.
"""

import argparse
import csv
import hashlib
import io
import re
import subprocess
import tempfile
import xml.etree.ElementTree as ET
from pathlib import Path

import numpy as np
from PIL import Image

PDF_SHA256 = "8486356876bf9757a8603696b0fd33a94b64a31db7f5b545cbfbecaca947a197"
OUTPUT = Path(__file__).resolve().parents[1] / "data/sq_strokes.csv"
# Outcome, printed means (Results III.A–C), gross Fig. 3 panel bounds (native
# pixels), gross Fig. 4 row bounds (SVG page units). No fitted centers as inputs.
PANELS = (
    ("cnc_sq", (2.7, 5.0, 6.1, 6.9), (115, 694, 20, 462), (80, 190)),
    ("quiet_sq", (2.1, 5.2, 6.2, 7.5), (830, 1402, 20, 462), (220, 330)),
    ("noise_sq", (0.6, 2.7, 2.9, 3.4), (115, 694, 530, 972), (355, 470)),
)
CHANNELS = (4, 8, 10, 12)


def require(condition, message):
    if not condition:
        raise ValueError(message)


def runs(mask):
    """Half-open intervals for contiguous True pixels."""
    edges = np.flatnonzero(np.diff(np.r_[False, mask, False]))
    return edges.reshape(-1, 2)


def stem_x(image, nominal, top, bottom):
    # Each mean glyph is just left of its category tick. Locate the vertical
    # stem by continuity alone. Do not find either horizontal cap.
    columns = np.arange(round(nominal) - 26, round(nominal) + 3)
    lengths = []
    for x in columns:
        spans = runs(image[top:bottom - 3, x] < 40)
        lengths.append(np.max(spans[:, 1] - spans[:, 0], initial=0))
    chosen = columns[np.asarray(lengths) >= 0.85 * max(lengths)]
    require(max(lengths) >= 25 and 3 <= len(chosen) <= 7
            and np.ptp(chosen) == len(chosen) - 1, "Unclear stem support")
    return chosen.mean()


def calibration(image, bounds):
    x0, x1, y0, y1 = bounds
    x = x0 + np.argmax(np.sum(image[y0:y1, x0:x1] < 100, axis=0))
    ticks = runs(image[y0:y1, x + 6] < 128).mean(axis=1) + y0 - 0.5
    require(len(ticks) == 11 and np.allclose(np.diff(ticks), 41, atol=1.5),
            "Unexpected Fig. 3 ticks")
    levels = np.arange(10, -1, -1)
    full = np.polyfit(ticks, levels, 1)
    ends = np.polyfit(ticks[[0, -1]], [10, 0], 1)
    residual = max(abs(np.polyval(full, ticks) - levels))
    top, bottom = np.rint(np.polyval(np.polyfit(levels, ticks, 1), [10, 0])).astype(int)
    right = x + np.flatnonzero(image[round(ticks[-1]), x:x1] < 128)[-1] + 1
    nominal = x + np.arange(1, 8, 2) * (right - x) / 8
    stems = np.array([stem_x(image, t, top, bottom) for t in nominal])
    return full, ends, residual, top, bottom, stems


def line(image, a, b, top, bottom, cutoff, margin):
    # Fit the thick black connector using only columns far from both end
    # symbols. Ignore faint traces and ambiguous columns, including crossings.
    xs, ys = [], []
    for x in range(round(a) + margin, round(b) - margin):
        edges = runs(image[top:bottom - 2, x] < cutoff)
        width = edges[:, 1] - edges[:, 0]
        candidates = edges[(width >= 4) & (width <= 9)]
        if len(candidates) == 1:
            xs.append(x)
            ys.append(candidates.mean() + top - 0.5)
    require(len(xs) >= 35, "Insufficient connector support")
    coeff = np.polyfit(xs, ys, 1)
    keep = abs(np.polyval(coeff, xs) - ys) < 1.5
    require(keep.sum() >= 35, "Unstable connector fit")
    xfit, yfit = np.asarray(xs)[keep], np.asarray(ys)[keep]
    coeff = np.polyfit(xfit, yfit, 1)
    return coeff, len(xfit), max(abs(np.polyval(coeff, xfit) - yfit))


def stroke_readings(image, bounds):
    full, ends, tick_error, top, bottom, stems = calibration(image, bounds)
    scenarios = []
    for cutoff in (15, 30, 55):
        for margin in (28, 32, 36):
            lines = [line(image, a, b, top, bottom, cutoff, margin)
                     for a, b in zip(stems[:-1], stems[1:])]
            for axis in (full, ends):
                for shift in (-1, 0, 1):
                    predictions = [[] for _ in CHANNELS]
                    for j, (coeff, _, _) in enumerate(lines):
                        for k in (j, j + 1):
                            y = np.polyval(coeff, stems[k] + shift)
                            predictions[k].append(np.polyval(axis, y))
                    center = np.array([np.mean(p) for p in predictions])
                    scenarios.append(center)
                    if cutoff == 30 and margin == 32 and axis is full and shift == 0:
                        main = center
                        diagnostic = (
                            min(row[1] for row in lines),
                            max(row[2] for row in lines),
                            max(np.ptp(p) for p in predictions),
                            tick_error,
                        )
    return main, np.min(scenarios, axis=0), np.max(scenarios, axis=0), diagnostic


def vector_shapes(path):
    """Keep only the vertical ticks and circular paths in the SQ column."""
    ticks, circles = [], []
    for node in ET.parse(path).findall(".//{*}path"):
        d = node.get("d", "")
        if not d.startswith("M ") or "fill-rule" not in node.attrib:
            continue
        points = np.array(re.findall(r"-?\d+(?:\.\d+)?", d), float).reshape(-1, 2)
        x, y = (points.max(axis=0) + points.min(axis=0)) / 2
        w, h = np.ptp(points, axis=0)
        if 331 < x < 335 and abs(w - 3.80) < .12 and abs(h - 1) < .1:
            ticks.append(y)
        if (340 < x < 500 and abs(w - 5.6) < .15 and abs(h - 5.6) < .15
                and d.count("C") == 4 and "L" not in d):
            circles.append((x, y))
    return np.array(ticks), np.array(circles)


def scatter_reading(shapes, row):
    ticks, circles = shapes
    a, b = row
    t = np.sort(ticks[(ticks > a) & (ticks < b)])
    c = circles[(circles[:, 1] > a) & (circles[:, 1] < b)]
    require(len(t) == 6 and np.allclose(np.diff(t), 19, atol=.3)
            and len(c) == 10, "Unexpected Fig. 4 geometry")
    ratings = np.polyval(np.polyfit(t, np.arange(10, -1, -2), 1), c[:, 1])
    snapped = np.rint(2 * ratings) / 2
    return [len(c), len(np.unique(c, axis=0)), np.sum(abs(ratings) < .01),
            ratings.mean(), np.corrcoef(c[:, 0], ratings)[0, 1],
            max(abs(ratings - snapped)), snapped.mean()]


def read_pdf(pdf):
    require(hashlib.sha256(pdf.read_bytes()).hexdigest() == PDF_SHA256,
            "Different PDF. Check layout before applying this detector.")
    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        subprocess.run(["pdfimages", "-f", "7", "-l", "7", "-png",
                        pdf, tmp / "raster"], check=True)
        subprocess.run(["pdftocairo", "-f", "8", "-l", "8", "-svg",
                        pdf, tmp / "scatter.svg"], check=True)
        with Image.open(tmp / "raster-000.png") as graph:
            image = np.array(graph.convert("L"))
        require(image.shape == (1077, 1553), "Unexpected raster size")
        shapes = vector_shapes(tmp / "scatter.svg")
    return image, shapes


def rows_from_pdf(pdf):
    image, shapes = read_pdf(pdf)
    rows = []
    for i, (name, printed, box, row) in enumerate(PANELS):
        main, low, high, diagnostics = stroke_readings(image, box)
        scatter = scatter_reading(shapes, row)
        print(name, "min fitted columns, max fit residual (px), max join gap (SQ),"
              " max tick residual (SQ):", *(f"{v:.5f}" for v in diagnostics))
        for j, channels in enumerate(CHANNELS):
            outside = high[j] < printed[j] - .05 or low[j] > printed[j] + .05
            estimate = main[j]
            values = [name, channels, "3" + "abc"[i], printed[j], estimate,
                      estimate - printed[j], low[j], high[j], bool(outside)]
            if channels == 12:
                values += ["4" + "bdf"[i], *scatter, scatter[3] - estimate]
            else:
                values += [""] * 9
            rows.append(values)
    return rows


def compare_bars(path, rows):
    with path.open(encoding="utf-8", newline="") as src:
        reference = {(r["outcome"], int(r["channels"])): float(r["mean_est"])
                     for r in csv.DictReader(src)}
    gaps = [abs(r[4] - reference[r[0], r[1]]) for r in rows]
    print(f"Maximum absolute difference from supplied cap means: {max(gaps):.6f} SQ")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pdf", type=Path)
    parser.add_argument("--write", action="store_true", help="Replace the aggregate CSV")
    parser.add_argument("--bars", type=Path, help="Compare to prior aggregate bars after fitting")
    args = parser.parse_args()
    rows = rows_from_pdf(args.pdf.resolve())
    if args.bars:
        compare_bars(args.bars, rows)
    buffer = io.StringIO()
    writer = csv.writer(buffer, lineterminator="\n")
    writer.writerow(("outcome channels fig3 printed_mean stroke_mean stroke_minus_printed "
                     "variant_min variant_max all_variants_outside_printed_bin "
                     "fig4 paths distinct_centers near_zero_count scatter_mean scatter_r "
                     "max_half_grid_residual half_grid_mean scatter_minus_stroke").split())
    for row in rows:
        writer.writerow([f"{v:.6f}" if type(v) is np.float64 else v for v in row])
    data = buffer.getvalue().encode("ascii")
    if args.write:
        OUTPUT.write_bytes(data)
    require(OUTPUT.read_bytes() == data, "CSV mismatch")
    print(OUTPUT.name, len(rows), "aggregate rows checked", hashlib.sha256(data).hexdigest())


if __name__ == "__main__":
    main()
