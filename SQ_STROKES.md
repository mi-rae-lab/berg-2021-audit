# Sound quality in the text and two figures

An independent graphical check of [Berg et al. (2021)](https://doi.org/10.1121/10.0004244), pp. 2756–2759. All estimates are in rating units. The three tasks are CNC words, AzBio sentences in quiet and AzBio sentences at +5 dB SNR. Each experimental setting represents ten observations. The dotted clinical reference is separate.

**The choice of how to read an error bar explains little of the disagreement.** Across all twelve means in Figure 3, the largest absolute difference between a fit to the thick connecting lines and the earlier cap midpoints is 0.0161 points or less. At nominal twelve channels in noise, the line gives about 3.14 and the bar gives about 3.14. Figure 4f gives about 3.35, very close to the threshold for printing 3.4. Only the original ratings and plotting procedure could establish why these numbers differ.

## What the figures show

The printed means come from Results III.A–C. Each pair below gives **printed mean / Figure 3 line estimate** in nominal channel order. Two decimal places help compare the readings. The arithmetic uses unrounded estimates.

| Task | 4 | 8 | 10 | 12 |
|---|---:|---:|---:|---:|
| CNC words | 2.7 / 2.50 | 5.0 / 5.15 | 6.1 / 6.30 | 6.9 / 6.80 |
| AzBio quiet | 2.1 / 1.99 | 5.2 / 5.25 | 6.2 / 6.24 | 7.5 / 7.35 |
| AzBio noise | 0.6 / 0.49 | 2.7 / 2.64 | 2.9 / 2.74 | 3.4 / 3.14 |

Figure 4 compares mean electrode distance with performance in the nominal twelve-channel HDCIS setting. The following comparison retains all ten circular paths per panel, including two coincident paths in 4b. Each scatter estimate uses all six vertical-axis ticks, which can give slightly different calibrations from reading the axis endpoints alone.

| Task | Panel | Scatter mean | Scatter minus line | Scatter r | Mean if half-point grid assumed |
|---|---|---:|---:|---:|---:|
| CNC words | 4b | 6.898 | +0.099 | −0.138 | 6.90 |
| AzBio quiet | 4d | 7.447 | +0.100 | −0.263 | 7.45 |
| AzBio noise | 4f | 3.349 | +0.208 | −0.611 | 3.35 |

The last column is a sensitivity calculation. The methods permit intermediate judgments and give a half-point example, without restricting responses to that grid. All thirty plotted ordinates lie within 0.005 rating units of a half-point multiple. Assigning each to its nearest such multiple and rounding the resulting means to tenths with ties upward gives the three printed means. The assumed grid reconciles **Figure 4 with the text** at twelve channels. The difference from Figure 3 remains. The grid calculation neither identifies the underlying records nor supplies a correction.

## Evidence about zero

The methods on p. 2756 describe anchors at 1 and 10. The Figure 3 axes reach zero, and response symbols appear at zero in 3b and 3c. In Figure 4f one of ten path centers lies within 0.01 rating units of zero. A zero tick by itself would say little about admissible responses. A printed mean of 0.6 in noise at four channels rules out an ordinary mean of ten scores all at least one, even after allowing for rounding. If all ten scores were nonnegative, a rounded mean of 0.6 implies a sum no greater than 6.5. At most six scores could then reach one. This does not establish how the investigators coded zero, which values were admissible or whether a reporting error occurred.

## Reliability of the Figure 3 reading

The initial readings were recorded before consulting the earlier cap estimates. Both methods use the same published graphics. Agreement checks how the graph was read and cannot validate its underlying data.

1. Extract the Figure 3 raster at native resolution. Locate each vertical axis by dark-pixel coverage, identify all eleven ticks and fit an affine rating scale. The largest tick residual is 0.0146 points or less.
2. Locate each mean stem from continuous vertical ink near the expected category. Exclude the 32 pixels nearest either stem from a connector fit. For each remaining column, accept exactly one contiguous run of 4–9 pixels darker than grayscale 30. Fit a straight line to run centers and refit after omitting residuals of at least 1.5 pixels. The procedure does not read cap heights.
3. Extrapolate each connector to the adjacent stems. At interior settings average the two predictions. Each of the nine primary fits retains at least 55 columns. The largest fitted residual is under 0.80 pixel, and adjacent predictions differ by at most 0.0111 points.
4. Repeat with darkness thresholds 15, 30 and 55, endpoint masks of 28, 32 and 36 pixels, all-tick or endpoint calibration and common horizontal offsets of −1, 0 and +1 pixel at prediction. These 54 combinations vary how the visible stroke is read. They do not bound systematic plotting error.

Nine of twelve ranges from these variants miss the closed nearest-tenth display intervals (printed value ±0.05). The exceptions are quiet at eight and ten and noise at eight. The noise result at ten misses by less than 0.001 point at its closest, so the count is sensitive to the chosen variants. The earlier, more permissive test moving each cap and both endpoint ticks by up to three pixels left three discrepancies, CNC at four and ten and noise at twelve. The two checks ask different questions. Neither range is a confidence interval. For the largest discrepancy, all line estimates for noise at twelve fall between 3.128 and 3.147, well below 3.35.

## Reproduction

Run the [script](scripts/sq_strokes.py) against a local journal PDF. It checks the [aggregate CSV](data/sq_strokes.csv). Add `--write` to regenerate the CSV. The optional `--bars` comparison uses the earlier aggregate table only after the new estimates have been computed.

```bash
python -B scripts/sq_strokes.py /path/to/journal.pdf
python -B scripts/sq_strokes.py /path/to/journal.pdf --bars results/bars.csv
```

Tested with Python 3.14.4, NumPy 2.5.5, Pillow 13.0.0 and Poppler 26.01.0 (`pdfimages`, `pdftocairo`). The PDF SHA-256 is `8486356876bf9757a8603696b0fd33a94b64a31db7f5b545cbfbecaca947a197`. Page layout and vector path conventions are specific to this file and toolchain. The printed means and panel boundaries were read manually. Reproduction checks the calculations conditional on those inputs. Source graphics are processed in a temporary directory. The CSV contains only aggregate outputs. Empty Figure 4 columns indicate settings absent from that figure.
