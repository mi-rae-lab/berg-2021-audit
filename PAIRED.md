# What changes when the traces are paired?

**Exploratory graph analysis, separate from the published tests.** The initial v1.0.0 text pass used printed summaries. After its release we inspected Fig. 2 of [Berg et al. (2021)](https://pmc.ncbi.nlm.nih.gov/articles/PMC8062138/) at its native resolution. It provides more information about pairing than the printed means and marginal SEMs. The results below assume ten correctly matched traces in each panel, with no missing scores. Marker overlap, rendering, the scoring procedure and label assignments remain sources of uncertainty.

![Paired changes from Fig. 2](figures/paired.svg)

| Recognition | Estimated gain 8 to 12, pp | Change SD, pp | Paired r | Nominal p | Bonferroni p, six | Minimum symmetric margin boundary, pp |
|---|---:|---:|---:|---:|---:|---:|
| CNC | 13.68 | 13.16 | .54 | .0094 | .0565 | 21.31 |
| Sentences in quiet | 13.37 | 14.28 | .79 | .0159 | .0956 | 21.66 |
| Sentences in noise | 10.06 | 15.09 | .81 | .0642 | .3850 | 18.81 |
| Vowels | 9.38 | 13.89 | .86 | .0615 | .3689 | 17.43 |

Values are rounded for reading. Intervals and tests use a raw percentage-point difference, no distance adjustment and a conventional paired t reference with nine df assuming independent, normally distributed differences. The symmetric margin must **exceed** the unrounded boundary for the corresponding unadjusted 90% interval to lie strictly inside it. These boundaries describe imprecision. They are not proposed clinical cutoffs. The results do not support ±10 point equivalence on these four comparisons.

[All 12 contrasts](results/paired.csv) include the three comparisons above eight for each outcome. Nominal p values below .05 occur for CNC 8 to 12 and 10 to 12, quiet 8 to 12 and 10 to 12, and noise 10 to 12. There are none for 8 to 10. Only quiet 10 to 12 clears a six-pair Bonferroni check at these readings (gain 7.74 points, unadjusted p about .00385, adjusted .0231). A twelve-comparison or broader family changes the threshold. No outcome was prespecified for this exploratory screen.

For a within-endpoint family of six, use the running maximum over ordered nominal p of 1 − (1 − p)^k, with k the number of comparisons remaining. For each of the three contrasts we did read, the Holm–Sidak adjusted p is nondecreasing in each of the three other input probabilities involving four channels. To see this, increasing another p either raises a term before the fixed p or moves a term past that p. In the latter case the fixed p moves one rank earlier, and its new term dominates the displaced term. Swaps elsewhere preserve monotonicity of the ordered values. Consequently three zeros and three ones bound the adjustment without estimating the remaining p values. The bounds include .05 for CNC and quiet 8 to 12 and for noise 10 to 12. Quiet 10 to 12 has bounds .0115 to .0229 at the graph centers. No familywise calibration is assumed for correlated tests under this procedure.

The article reports no significant recognition differences above eight. Its stated transformations, distance adjustment, error model and post hoc comparisons differ from these calculations. Disagreement between a graph-based paired test and a reported comparison cannot decide which analysis was performed or is correct. Digitization alone can affect decisions. Moving each center by up to three pixels with identities fixed gives a conservative nominal p envelope of .00032 to .02495 for quiet 10 to 12, spanning the six-test threshold. No independent confirmation of a clinical advantage follows.

## Reproducible calculations with private source readings

Use the embedded raster of page 2757 at 1553 by 1145. In each of panels a through d, follow the individual marker shapes and gray connecting lines across 8, 10 and nominal 12. Use vertical centers in native pixels, down from the top. Some symbols are offset horizontally. At overlap, inspect the slope on both sides and the centers of unobscured portions. The primary read also inspected gray line support over the interior of each interval. The released input consists of [aggregate moments](data/paired_moments.csv), with one row per panel. The vertical sums, sums of squares and dot products are sufficient for the following calculations. No person records, point lists, matching keys or source images are released. The manual readings are inputs, not an automatically verified reconstruction.

With calibration k = 100 / (bottom tick − top tick), the estimated score is k times (bottom tick − y). For a pair of settings, center the 3 by 3 Gram matrix by subtracting the outer product of coordinate sums divided by ten. Multiply by k²/9 to obtain sample covariance S, in squared percentage points. Each centered matrix must be positive semidefinite. Each variance of a difference is Sᵢᵢ + Sⱼⱼ − 2Sᵢⱼ. The code verifies positive definiteness in these readings and checks that all twelve means and SEMs agree with bar midpoints and half-lengths within 0.16 percentage point. Agreement of marginals alone cannot establish pairing.

For a displacement of three pixels per center the change mean shifts by at most 6k. By contraction under centering and the triangle inequality, its sample SD changes by at most 6k√(10/9). Take opposite extrema to bound the t statistic and tail. Tick scale cancels from t. The sensitivity limits include no protection against misassignment of symbols or differences between plotted and analyzed data.

### How much does the reading matter?

[Uniform displacement scenarios](results/paired_shift.csv) move the two condition means by opposite amounts equivalent to three image pixels per endpoint. Each paired difference changes by the same amount, so the SD is fixed. Reducing the quiet 10-to-12 gain by 1.242 points gives a six-pair Bonferroni p of .0609 instead of .0231. Increasing the CNC 8-to-12 gain by 1.245 points gives .0352 instead of .0565. These shifts test sensitivity of the aggregate calculation. They impose no identity with the printed means, original item grid or validity of a shifted score at a floor or ceiling.

Four of 120 primary centers at the three higher settings extend up to 0.104 point past an axis limit because the readings use pixel centers. [Clipping those coordinates](data/edge_checks.csv) to the score range changes each 8-to-12 gain by less than 0.011 point and its SD by less than 0.004. The main table preserves the original digitization for comparison with the v1.0.0 attachment.

### Separate readings

The coordinator and two AI agents read the same figure separately. In the earlier supplement a second reader obtained 8 to 12 gains of 13.6, 13.5, 10.1 and 9.5 points and sample SDs of 13.2, 14.2, 15.2 and 13.9. A third reader's [aggregate table](data/alt-paired.csv) gives 13.7, 13.61, 10.02 and 9.50 with SDs of 13.12, 14.17, 15.27 and 13.87. Some local reassignment checks gave correlations around .77 rather than .79 for quiet. These checks share article geometry and AI methods. They cannot exclude a common labeling error. A simple ten-point screen looks close to five improvements in each panel, while the text gives five, five, four and six. Overlap, proximity to thresholds and the definition of change prevent a definitive count from this exercise. Preserve the printed counts as reports.

A [new source-first assessment](RECOGNITION_RECHECK.md) in v1.1.0 used another reading. Its refined means and counts are recorded separately in [the reader table](data/reader/changes.csv).

## A distance question that the level plots cannot answer

[Section III.E](https://pmc.ncbi.nlm.nih.gov/articles/PMC8062138/) describes distance associations with scores at twelve and separately with changes from eight to twelve. Only levels appear in Fig. 4. Treat the Fig. 2 legend numbers as corresponding to Table I, take the rounded all-contact distances there and work on raw percentages. These assumptions give the following [conditional estimates](results/distance.csv). The last column is an exploratory comparison, examined after the mismatch emerged.

| Task | Reported level r | Estimated level r | Reported 12−8 r | Estimated 12−8 r | Estimated 12−10 r |
|---|---:|---:|---:|---:|---:|
| CNC | −.43 | −.393 | −.45 | +.050 | −.460 |
| Quiet | −.40 | −.396 | +.19 | +.436 | +.110 |
| Noise | −.70 | −.714 | +.11 | +.265 | +.088 |
| Vowels | −.71 | −.715 | −.18 | +.252 | −.224 |

The 12−10 column is closer to the printed change correlations on each task. A [separate reading](alt-paired.md) gives the same ordering. This observation suggests checking the contrast definition. It cannot identify a substituted comparison. A different distance reference, transformations such as RAU, a change score defined on another scale, symbol assignments, missingness or an unreported step could change these results. No result here implies intention or invalidates the level correlation checks.

The additional [aggregate inputs](data/distance_moments.csv) contain sums of distances m in mm, sums of their squares and their dot products with the vertical coordinates. For an outcome in pixel units use −y₁₂ or yₗₒw − y₁₂. Subtract the product of sums divided by ten from each cross product, then normalize by the centered norms. The common positive scale cancels. The code compares all three columns against the appropriate source labels. For 12−10 the label is intentionally the **printed 12−8** comparison.

If each score can move one percentage point and each m can move .005 mm, vector errors after centering are bounded by √10 times the entry bounds, twice the score bound for a change. For norm L and error radius h < L, a tangent to the perturbation ball bounds the angular error by arcsin(h/L). Add the two angular bounds, clip to [0,π] and apply cosine. These conditional intervals cover all four printed level bins at least in part. For 12−8 they miss the CNC, quiet and vowel bins. They intersect all four when compared with 12−10. Intersection is a necessary screen only. Independent perturbations for different rows need not be jointly feasible. These assumptions exclude swaps and do not bound uncertainty in the scoring model.

To settle the issue one would need the actual assignment key, score transformations, distance vectors, complete-case rules, change definition and correlation output. This audit cannot supply them.
