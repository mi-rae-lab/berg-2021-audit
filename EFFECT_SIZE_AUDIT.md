# What matches the same test?

The [article](https://pmc.ncbi.nlm.nih.gov/articles/PMC8062138/) labels the seven channel rows with (3,35) and reports partial eta squared in sections III.A–D. Use F = (H/m)/(E/n) for the same hypothesis SS H and residual SS E. Then η²p = H/(H+E) = mF/(mF+n). This is an exact identity of positive quantities. An approximate F, a mixed-model df approximation or a different effect definition needs its own interpretation.

| Outcome | F | Printed η²p | With (3,35) | With (4,35) | p at (3,35) | p at (4,35) |
|---|---:|---:|---:|---:|---:|---:|
| CNC | 14.23 | .62 | .54949 | .61923 | .00000318 | .00000054 |
| CNC quality | 9.21 | .51 | .44116 | .51281 | .00012505 | .00003417 |
| Quiet | 12.41 | .59 | .51544 | .58648 | .00001105 | .00000219 |
| Quiet quality | 14.58 | .63 | .55550 | .62495 | .00000253 | .00000042 |
| Noise | 9.64 | .52 | .45244 | .52420 | .00008852 | .00002304 |
| Noise quality | 8.12 | .48 | .41038 | .48133 | .00030956 | .00009657 |
| Vowels | 4.07 | .32 | .25863 | .31747 | .01398037 | .00819831 |

The table uses centers. [Full bins](results/compatibility.csv) allow ±.005 for F and eta and ±.0005 for numeric three-place p. A printed inequality remains strict. We test a common hidden F by intersecting the effect-compatible F interval with the printed F interval, then evaluating survival at its endpoints. Every exclusion survives both endpoint ties. Every acceptance has an interior witness. See [exact inverse analysis](IDENTIFIABILITY.md).

**0/7 at (3,35) versus 7/7 at (4,35)** for F, p and eta jointly. Quiet quality illustrates the importance of simultaneous rounding. At exactly 14.58, .624946… would round to .62. Values above 175/12 ≈ 14.58333 and below 14.585 work, including 14.584. Treating every numeric field as truncated toward zero instead gives 0/7 and 3/7, respectively. Mixed policies are unresolved.

![Vowel probability versus F and both display bins](figures/vowel.svg)

For vowels (3,35) yields p between .013908 and .014054 over the displayed F bin, versus .008148 to .008249 at (4,35). Both centers are below .05. Only the second is below .01. For the first six the printed p < .001 survives either substitution. These comparisons hold F fixed. A different fitted hypothesis can change F itself.

All **seven distance terms** fit (1,35) with rounding. For example a hidden 1.293 for CNC quality permits p = .263 on display. A hidden 19.264 for noise permits .36. The [alternative fits](results/models_omnibus.csv) check all seven. Ordinary eta relative to a larger total or generalized eta adding nonnegative denominator components to the same SS fraction would move it downward. Neither explains the larger printed channel fractions alone. Changing the hypothesis, dataset, missingness, error term, metric or software export could break the proposed link. An effect size convention alone leaves the vowel p discrepancy.

## Is the same pattern present in earlier reports?

This separate exploratory screen uses [24 channel terms](data/earlier.csv) from [2019 experiment I](https://pmc.ncbi.nlm.nih.gov/articles/PMC6435372/) and [2020](https://pmc.ncbi.nlm.nih.gov/articles/PMC7255811/). It checks the formula at the displayed df conditional on an ordinary F conversion. In particular the mixed-model report may use unrounded effective df or a separately defined effect.

- 2019 has 11/12 joint matches. QSMD F(4,40) = 11.67 gives .53853, across-bin .53842–.53864, outside .32 ± .005. Its p ≈ .00000226 fits the inequality. An integer numerator at fixed 40 would have to lie between about 1.58 and 1.65.
- 2020 has 11/12 effect matches and 10/12 joint matches. Manner F(4,31) = 1.206 gives .13461–.13471 versus .14. Noise recognition F(4,30) = 8.497 gives p ≈ .00010423, just above a literal <.0001 bound. Both are small boundary discrepancies under the specified assumptions.
- The [results](results/earlier.csv) show no comparable seven-row displacement. The 2019 outlier is in the opposite direction. These checks provide no evidence for attributing a uniform calculation practice to the authors.
