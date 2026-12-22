# Independent check of recognition scores and distance correlations

Berg et al. (2021), DOI 10.1121/10.0004244, Table I, Figs. 2 and 4, §§III.E and IV.A. This check uses only the published material. Values read from the figures are approximate. [Source](https://pmc.ncbi.nlm.nih.gov/articles/PMC8062138/) · [Reader aggregates](data/reader) · [Direct comparison](results/reader_summary.csv)

**Nine of ten clear the threshold on at least one recognition task under this interpretation. Two test-specific counts differ.** The article describes improvements beyond eight in its summary without specifying only 8 versus 12 there. Our nine-of-ten check uses that specific comparison on the four recognition tasks. The four reported change correlations are closer to those estimated for 10 to 12 channels than for 8 to 12. The analysis files would be needed to establish why.

## Recognition changes

The comparison uses the nominal HDCIS conditions and measures final minus initial percent correct in percentage points (pp). A gain of at least 10 pp follows one interpretation of the paper's threshold. These counts do not establish reliable individual change.

| Test | 8 to 12 mean (pp) | Estimated gains ≥10 pp, count (range) | Reported count (range) | 10 to 12 mean (pp) | 10 to 12 gains ≥10 pp |
|---|---:|---:|---:|---:|---:|
| CNC | +13.7 | 5 (16–40) | 5 (20–40) | +9.5 | 6 |
| AzBio quiet | +13.5 | 5 (19–36) | 5 (12–36) | +7.8 | 3 |
| AzBio +5 dB | +10.0 | 5 (17–28) | 4 (17–25) | +9.9 | 5 |
| Vowels | +9.6 | 5 (13–31) | 6 (13–31) | +4.4 | 3 |

From 8 to 12, nine listeners had a gain of at least 10 pp on one or more tests, even allowing ±1 pp per plotted score with fixed pairings. From 10 to 12, eight did (sensitivity range 8–9). Two declines in noise of at least 10 pp agree with §IV.A. One apparent vowel decline of about 10.3 pp is close to the cutoff. Relative gains of at least 10% from 8 to 12 give counts of 6/10, 6/10, 7/9 and 6/10 in table order, excluding zero baselines.

**The upper limit for gains in noise is particularly informative.** In this rounded reading, five scores at 8 channels are at most 9% and six at 12 channels are at least 36%. With ten listeners these sets must overlap, forcing at least one gain of 27 pp or more under every pairing. The second-highest vowel scores similarly force a decline of about 10.3 pp under every pairing, though slight reading errors could bring it below 10.

### Sensitivity to reading error

| Error per endpoint | Fixed noise count ≥10 pp | Fixed vowel count ≥10 pp | Largest noise gain, fixed pairs (pp) | Smallest possible maximum noise gain, all pairings (pp) |
|---|---:|---:|---:|---:|
| None | 5 | 5 | 28 | 27 |
| ±0.5 pp | 5–6 | 5 | 27–29 | 26–28 |
| ±3 pixels | 5–6 | 5 | 26.76–29.24 | 25.76–28.24 |
| ±1 pp | 5–7 | 5 | 26–30 | 25–29 |

With the drawn pairings, both count differences and the 25 pp maximum difference persist throughout this grid. Under arbitrary reassignment, ±3 pixels still excludes 25 pp even if rounded to the nearest whole point. At ±1 pp the order-only lower bound reaches 25 pp. That bound alone no longer excludes the reported maximum.

The ±3 pixel scenario uses a total allowance of 300/482 pp per endpoint, including reading and rounding, with the axis calibration held fixed. Each paired difference can move by twice the endpoint allowance. Sorting both margins independently minimizes the largest paired increase. At each rank the number of low starting scores plus high final scores exceeds ten, forcing an overlap. Taking the largest rank difference gives the sharp bound, attained by matching equal ranks. The last column encloses this minimum across possible reading errors. It does not bound the largest gain above for arbitrary pairings.

The [overlap calculation](data/reader/count_evidence.csv) treats 25% as an upper bound of 25 percentage points, rounded to the nearest point. This is a conditional interpretation of the printed improvement range, not a measured error tolerance. At ±0.5 point per endpoint the [formal implication](formal/Berg/Figures.lean) forces at least one gain of 26 points. Lean assumes the counts. It cannot validate the visual read.

A separate [check on the first reading](data/edge_checks.csv) uses the unrounded axis calibration. The smallest possible maximum gain in noise is about 26.915 points. The sixth-highest final score in this reading is slightly below 36 but above 35.5. With a fixed 483-pixel span and ±3 pixels per center the lower bound is about 25.67. If the endpoint ticks can also move three pixels in opposite directions, the bound falls to (26.915 × 483 − 600) / 489 ≈ 25.36 points. It then no longer rules out a rounded 25. Tick uncertainty is common to the panel. None of these sensitivity choices models a wrong symbol count.

## Distance check

Pearson correlations use the printed all-contact mean distances in Table I (n = 10). The estimated 12-channel correlations are within 0.04 of §III.E. For changes, the mean absolute gap from the four published coefficients is 0.334 with the stated baseline and 0.033 with the alternative. All eight graph-based change tests have unadjusted two-sided p > .17.

| Test | Published 12 | Estimated 12 | Published 8 to 12 | Estimated 8 to 12 | Estimated 10 to 12 |
|---|---:|---:|---:|---:|---:|
| CNC | −.43 | −.393 | −.45 | +.049 | −.461 |
| AzBio quiet | −.40 | −.378 | +.19 | +.440 | +.132 |
| AzBio +5 dB | −.70 | −.712 | +.11 | +.261 | +.088 |
| Vowels | −.71 | −.715 | −.18 | +.257 | −.220 |

- Allowing ±0.005 mm in distance and ±0.5 pp per score, conservative bounds for 8-to-12 correlations exclude all four reported values. Widening to ±1 pp still excludes three, with noise the exception. All four 10-to-12 bounds include the reported values. Inclusion alone cannot show that a joint fit exists.
- An illustrative finite-count rationalized arcsine calculation gives 8-to-12 correlations of +.015, +.463 and +.392 to +.413 for the first three tests. It uses 50 CNC items and a sweep over common effective counts of 20–300 for AzBio because exact list denominators are unavailable. Vowels remain on their published scale. Varying denominators by list was not tested.
- Every single interchange of two scores within 5 pp at either endpoint was tested separately. The smallest absolute gaps from the published 8-to-12 coefficients remained .460, .196, .125 and .395. A swap can raise the vowel count to six. No such swap lowers the noise count to four.

## Reading and verification

The first reading was recorded independently before refinement. Marker shapes and connecting lines were checked on the 1553 × 1145 raster (about 4.82 pixels per pp), with magnified PDF views and Fig. 4 as an endpoint cross-check. The plotted 10-channel noise mean is about 27% versus 28% in §III.C. Reading an overlapping CNC endpoint one point lower changes the two mean gains by 0.1 pp and leaves the conclusions unchanged.

Run `python -B scripts/check_aggregates.py` from the repository root to check the count proof, error intervals, and arithmetic using only aggregate inputs. To recompute the statistics from a fresh reading, [trace_reader.py](scripts/trace_reader.py) accepts an independent transcription in memory via `audit(m, scores, directory)`. Supply an empty destination directory. The unshared person-level readings are not required for the [cross-check](scripts/reader_checks.py) of the released aggregate tables. For a centered vector of length n and norm L, coordinate error bounded by e can rotate it by at most arcsin(√n e/L) when √n e < L, because centering cannot increase the error norm. For larger perturbations the code allows the full range of correlations for nonconstant vectors. Summing the distance and change angle bounds, with twice the score error for changes, gives conservative correlation enclosures. These are sensitivity bounds with fixed pairings. They do not quantify sampling uncertainty.

The transformation uses x = np for a proportion p and computes (146/π)[asin√(x/(n+1)) + asin√((x+1)/(n+1))] − 23. Noninteger x here is a sensitivity input. Neither this choice nor a fixed sentence denominator is asserted to be the authors' implementation. The nearby-swap check varies one pair at one endpoint at a time. It does not exhaust multiple simultaneous swaps.
