# What would count as a plateau?

A practical plateau at eight would require sufficiently small changes, with uncertainty, for **both** higher settings in the intended population, task and duration. A structural ceiling on independent auditory channels requires a measurement model as well.

## Direct differences

Subtract the printed [section III means](data/source_A.csv). Recognition is in percentage points. Sound quality (SQ) is in raw rating units. The tests use the scales described in [statistical notes](STATISTICAL_NOTES.md).

| Outcome | 4 → 8 | 8 → 10 | 8 → 12 | 10 → 12 | Above-eight rejection reported |
|---|---:|---:|---:|---:|---|
| CNC | +28 | +5 | +14 | +9 | None |
| Sentences in quiet | +37 | +6 | +14 | +8 | None |
| Sentences in noise | +20 | +1 | +10 | +9 | None |
| Vowels | +14 | +6 | +10 | +4 | None |
| CNC SQ | +2.3 | +1.1 | +1.9 | +0.8 | None |
| Quiet SQ | +3.1 | +1.0 | +2.3 | +1.3 | 8 vs 12, p = .014 |
| Noise SQ | +2.1* | +0.2 | +0.7 | +0.5 | None |

*The four-channel mean of 0.6 needs scale clarification. [Rounding envelopes](results/changes.csv) allow ±1 point on recognition differences and ±0.1 on SQ. They describe numerical display only.*

Comparing increments of the same size, 4 → 8 and 8 → 12, shows smaller later gains on every recognition task. Noise scores rise much more from 10 to 12 than from 8 to 10. Neither a constant response after eight nor a compulsory smoothly concave curve describes all printed means. With four settings, a continuous optimum, a change point between observations and a limit above twelve cannot be located without extra assumptions. An interval of statistically identified plateau locations cannot be recovered from significance labels.

## Equivalence versus absence of detection

For paired differences D = higher minus lower, a conventional TOST at .05 needs both ends of the 90% interval strictly inside (−δ,δ). Noninferiority of the lower setting needs the upper gain bound below δ. The paired t half-width is t(.95,9) s_D/√10. These are single-comparison criteria. Simultaneous claims need a specified family and appropriate error control.

The paper uses 10% for individual speech changes. We examine a point-scale reading. A [separate MCID study](https://pubmed.ncbi.nlm.nih.gov/39264921/) gives distribution-based benchmarks of 7.4 for CNC, 9.0 for quiet and 4.9 for noise, with limited external anchor discrimination. None is a validated equivalence margin for this acute experiment. The [126 sensitivity cases](results/margin.csv) use those alternatives and 10 points, with hypothetical paired SDs from 5 to 30. Some SDs are incompatible with the separate responder constraints below. For vowels we use only the paper's common rule. No SQ cutoff is imposed.

- For 8 → 12, all four printed estimates are at or beyond 10 points. Even rounding leaves CNC and quiet above 10. Noise and vowels could be slightly below it. The three external margins fail the point-estimate screen even allowing rounding.
- For 8 → 10, CNC at +5 with SD 5 has a 90% half-width ≈2.90. It fits ±10 but fails ±7.4. With SD 10 it fails both. This illustrates dependence on missing covariance.
- For 10 → 12, CNC and noise are +9. Even SD 5 is too large to support ±10 equivalence at those centers. The censoring of nonsignificant p values prevents inversion into paired intervals.

For a two-sided paired t test at .05 with ten Gaussian differences, 80% power requires approximately **0.996 paired SD**. With a Bonferroni family of six, it requires 1.371. The [design grid](results/power.csv) solves a noncentral F power equation with numerator 1, error n−1, noncentrality n times squared standardized gain. It uses no observed effect as power evidence.

## What the PDF contributes

The [paired traces](PAIRED.md) yield additional descriptive estimates of covariance. Under a simple raw-scale paired model the 8-to-12 results require symmetric equivalence margins wider than roughly 21.31, 21.66, 18.81 and 17.43 points, respectively. Those values come from estimated 90% intervals and have no standing as clinical benchmarks. No task meets a ten-point equivalence criterion in that calculation. A nominal paired difference can be significant even while a different analysis does not reject.

The [independent recognition pass](RECOGNITION_RECHECK.md) estimates five gains at or above ten points on each task. The noise count and maximum, and the vowel count, warrant clarification. The following older bounds deliberately use the reported values. They describe a conditional scenario. Do not combine them with a conflicting digitization as if both were known to describe the same observations.

## Individual variation places partial bounds on uncertainty

[Section IV](https://pmc.ncbi.nlm.nih.gov/articles/PMC8062138/) gives threshold counts and ranges for 8 → 12. Five listeners improved on words (20–40%), five in quiet (12–36%), four in noise (17–25%) and six on vowels (13–31%). Two declined in noise by 12–18% beyond eight. Nine listeners improving on some measure is a union across tasks. Marginals cannot identify individual trajectories or stable responder types. A participant can improve on one task and decline on another.

Take changes as percentage points. Put k improvements in their displayed range, the others in [−10,10], and, conditionally, the two noise losses in [−18,−12] for the same comparison. Constrain the sum by ten times the group difference ±10 in total. These relaxed bounds allow ties and ignore exact attainment of endpoints. The sensitivity variant widens each individual interval by a point. If the noise losses concern another comparison, drop that row of the upper-bound analysis.

Sample variance is convex. A maximum occurs at a vertex of the interval box intersected by the sum slab. At most one coordinate is away from its endpoints there, since two free coordinates admit an opposite perturbation. The [code](scripts/sensitivity.py) enumerates vertices without retaining person-level examples. A lower bound follows by retaining only the variation between k improvers and the rest. For minimum improver gain L and mean gain μ this gives variance at least 10k max(0,L−μ)²/[9(10−k)].

| Task | SD upper bound | Outer envelope of possible paired 95% t intervals |
|---|---:|---:|
| CNC | 26.36 | −5.86 to 33.86 |
| Quiet | 24.25 | −4.35 to 32.35 |
| Noise, conditional | 17.18 | −3.29 to 23.29 |
| Vowels | 19.36 | −4.85 to 24.85 |

These outward-rounded [bounds](results/bounds.csv) combine conservative extrema. They are neither estimated intervals nor evidence that every enclosed value is attainable.

**Even allowing rounding, the threshold counts obstruct equivalence.** For vowels μ lies in [9,11] and at least six gains are ≥12 even after widening. Thus the upper 90% t limit is at least μ + 1.833√(60/36)(12−μ)/√10, minimized at μ = 9 and above 11.24. For noise use k = 4 and L = 16, giving a minimum above 12.49. Thus, under this point interpretation, a conventional paired test cannot show ±10 equivalence on any of the four raw 8 → 12 recognition contrasts. This is conditional arithmetic, separate from transformed adjusted tests. Failure of equivalence does not prove superiority.

Large individual gains can coexist with weak group evidence through dispersion, opposing changes and multiplicity. Exact zero population gain, missed positive gain and heterogeneous effects cannot be separated by these summaries. Array-dependent gains are plausible across studies. A randomized array effect and a personal effective channel count remain unresolved.
