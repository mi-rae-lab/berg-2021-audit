"""Compute aggregate checks on an independent reading of Figure 2.

Use audit(m, scores, directory). Supply m as a 10-element vector of Table I
distances in mm and scores as 4 x 10 x 3 percentages in Figure 2 panel order,
legend order and 8, 10, 12 channel order. This module contains and exports no
row-level records. It requires Python, NumPy and SciPy.
"""
from pathlib import Path
from itertools import combinations
import csv
import numpy as np
from scipy.stats import pearsonr

REPORT = [(-.43, -.45), (-.40, .19), (-.70, .11), (-.71, -.18)]
PANELS = ['CNC', 'AzBio quiet', 'AzBio +5 dB', 'Vowels']


def transform(p, n):
    """Finite-count rationalized arcsine sensitivity, including noninteger np."""
    x = n * p / 100
    return (146 / np.pi * (np.arcsin(np.sqrt(x / (n + 1)))
                          + np.arcsin(np.sqrt((x + 1) / (n + 1)))) - 23)


def r(x, y):
    return np.corrcoef(x, y)[0, 1]


def enclosure(m, d, e):
    """Conservative Pearson r bounds under +/-e pp per score, +/-.005 mm per m."""
    def angle(x, rad):
        h = np.sqrt(x.size) * rad
        length = np.linalg.norm(x - x.mean())
        # When a perturbation could reach zero, give the entire angular range.
        return np.arcsin(h / length) if h < length else np.pi
    a = angle(m, .005) + angle(d, 2 * e)
    return np.cos(np.clip(np.arccos(r(m, d)) + np.array([a, -a]), 0, np.pi))


def save(path, rows):
    with path.open('w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator='\n')
        writer.writeheader()
        for row in rows:
            writer.writerow({k: round(float(v), 5) if isinstance(v, (np.floating, float))
                             else v for k, v in row.items()})


def audit(m, scores, directory):
    m, scores = np.asarray(m, float), np.asarray(scores, float)
    assert m.shape == (10,) and scores.shape == (4, 10, 3)
    assert np.all((scores >= 0) & (scores <= 100)) and np.isfinite(m).all()
    path = Path(directory)
    changes, checks, any_panel, sensitivity = [], [], [], []
    # Conservative common lower bound on panel height, in image pixels.
    errors = [('nominal', 0.), ('half_pp', .5), ('three_px', 300/482), ('one_pp', 1.)]
    for j, start in enumerate((8, 10)):
        d = scores[:, :, 2] - scores[:, :, j]
        any_panel.append(dict(start=start, end=12, n=len(m),
                              any_gain_ge10pp=(d.max(0) >= 10).sum(),
                              any_loss_ge10pp=(d.min(0) <= -10).sum(),
                              gain_lower_1pp=(d.max(0) >= 12).sum(),
                              gain_upper_1pp=(d.max(0) >= 8).sum()))
        for k, panel in enumerate(PANELS):
            x, y = scores[k, :, j], scores[k, :, 2]
            delta = d[k]
            gains = delta[delta >= 10]
            ok = x > 0
            rel = delta[ok] / x[ok]
            level, ref = REPORT[k]
            corr, p = pearsonr(m, delta)
            # Sorted matching gives the smallest possible maximum gain and
            # the smallest possible maximum decline across arbitrary pairings.
            ordered = np.sort(y) - np.sort(x)
            for scenario, e in errors:
                shift = 2*e
                lo, hi = delta - shift, delta + shift
                # Bounds are conservative at the 0 and 100 percent limits.
                sensitivity.append(dict(panel=panel, start=start, end=12, n=len(m),
                    scenario=scenario, per_score_error_pp=e, gain_cutoff_pp=10,
                    gain_count_min=(lo >= 10).sum(), gain_count_max=(hi >= 10).sum(),
                    decline_count_min=(hi <= -10).sum(), decline_count_max=(lo <= -10).sum(),
                    any_test_gain_count_min=(d.max(0) - shift >= 10).sum(),
                    any_test_gain_count_max=(d.max(0) + shift >= 10).sum(),
                    fixed_max_gain_low_pp=lo.max(), fixed_max_gain_high_pp=hi.max(),
                    ordered_max_gain_low_pp=ordered.max() - shift,
                    ordered_max_gain_high_pp=ordered.max() + shift,
                    ordered_max_decline_low_pp=max(0., -ordered.min() - shift),
                    ordered_max_decline_high_pp=max(0., -ordered.min() + shift)))
            changes.append(dict(panel=panel, start=start, end=12, n=len(m),
                                start_mean_pct=x.mean(), end_mean_pct=y.mean(),
                                change_mean_pp=delta.mean(), change_sd_pp=delta.std(ddof=1),
                                gain_ge10pp=len(gains), min_gain_ge10pp=gains.min(),
                                max_gain_ge10pp=gains.max(), loss_ge10pp=(delta <= -10).sum(),
                                gain_lower_1pp=(delta >= 12).sum(), gain_upper_1pp=(delta >= 8).sum(),
                                min_possible_max_gain_pp=max(0., ordered.max()),
                                min_possible_max_decline_pp=max(0., -ordered.min()),
                                relative_valid_n=ok.sum(), relative_gain_ge10pct=(rel >= .10 - 1e-9).sum()))
            b05 = enclosure(m, delta, .5)
            b1 = enclosure(m, delta, 1)
            # Every single interchange at either end involving scores <= 5 pp apart.
            gaps, counts = [], []
            for column in (0, 1):
                for u, v in combinations(range(len(m)), 2):
                    endpoints = [x.copy(), y.copy()]
                    z = endpoints[column]
                    if abs(z[u] - z[v]) <= 5:
                        z[u], z[v] = z[v], z[u]
                        swapped = endpoints[1] - endpoints[0]
                        gaps.append(abs(r(m, swapped) - ref))
                        counts.append((swapped >= 10).sum())
            ns = ([50] if k == 0 else range(20, 301) if k in [1, 2] else [])
            ra = [r(m, transform(y, n) - transform(x, n)) for n in ns]
            checks.append(dict(panel=panel, start=start, end=12, published_r12=level,
                               estimated_r12=r(m, y), published_r_8_to_12=ref,
                               change_r=corr, change_p_unadjusted=p,
                               abs_gap_to_published_change=abs(corr-ref),
                               bound_05pp_low=b05[0], bound_05pp_high=b05[1],
                               bound_1pp_low=b1[0], bound_1pp_high=b1[1],
                               relative_change_r=r(m[ok], rel), RAU_change_r_low=min(ra, default=''),
                               RAU_change_r_high=max(ra, default=''),
                               min_gain_count_one_swap=min(counts), max_gain_count_one_swap=max(counts),
                               swaps_checked=len(gaps), min_abs_gap_with_one_swap=min(gaps)))
    # Anonymous count evidence for the critical noise comparison.
    x, y = scores[2, :, 0], scores[2, :, 2]
    cut_x, cut_y = 9., 36.
    left, right = (x <= cut_x).sum(), (y >= cut_y).sum()
    shared = max(0, left + right - len(m))
    count_evidence = []
    for scenario, e in errors:
        bound = cut_y - cut_x - 2*e if shared else float('nan')
        count_evidence.append(dict(panel='AzBio +5 dB', start=8, end=12, n=len(m),
            scenario=scenario, per_score_error_pp=e, start_cutoff_pct=cut_x,
            start_at_or_below=left, end_cutoff_pct=cut_y, end_at_or_above=right,
            forced_overlap_n=shared, min_gain_in_overlap_pp=bound,
            excludes_reported_25pp=bool(bound > 25),
            excludes_25pp_rounded_to_nearest=bool(bound > 25.5)))
    save(path / 'count_evidence.csv', count_evidence)
    save(path / 'thresholds.csv', sensitivity)
    save(path / 'changes.csv', changes)
    save(path / 'distance.csv', checks)
    save(path / 'any_measure.csv', any_panel)
