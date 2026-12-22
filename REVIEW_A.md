# Source-first review of Berg et al. (2021)

> Historical v1.0.0 text pass. The subsequent [page check](PAGES.md) and [figure review](FIGURE_AUDIT.md) extend this record.

**Finding.** All seven channel rows conflict with the ordinary single-effect partial eta-squared identity at the printed degrees of freedom. All seven distance rows can satisfy that identity and their displayed probability at once. This localizes a reporting problem. It does not establish which tests were performed. The channel rows also fit a four-degree-of-freedom joint test, which would ask a different question.

## Scope and source trail

I used the [indexed full text in PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC8062138/) and [PubMed metadata](https://pubmed.ncbi.nlm.nih.gov/33940865/) for Berg, Noble, Dawant, Dwyer, Labadie and Gifford, *JASA* 149(4), [DOI 10.1121/10.0004244](https://doi.org/10.1121/10.0004244). The evidence came from indexed sections retrieved through targeted searches. Direct PMC HTML access returned a browser challenge. I did not inspect a paginated copy, digitize plots, obtain paired outcomes or check the authors’ analysis files. Blinding covered the user attachment and other analysts’ results. The shared [plan](PROTOCOL.md) disclosed the candidate numerator degrees 3 and 4 before extraction. This was an independent transcription and computation with a known hypothesis.

The [source ledger](data/source_A.csv) distinguishes 28 displayed means, 14 univariate rows, one multivariate row, 14 Pearson comparisons, all 42 possible within-endpoint pairwise comparisons and selected design and clinical quantities. Sections III.A–D supply effect sizes, means and numeric post hoc results. Table II gives the two sets of univariate degrees, F ratios, probabilities and signs of significant contrasts. Section III.E supplies the correlations. Figure references identify related displays only. The page field is empty throughout this pass.

- Read the CSV as UTF-8 strings to retain trailing zeros, bounds and precision. The raw column records numeric tokens in compact notation with normalized spacing, signs and mathematical labels. Empty raw fields mark counts made from Table I or comparisons covered by a collective nonsignificance statement. These rows have an explicit status. Printed bounds stay strict. Precision is the display step, distinct from measurement error or a standard error.
- Rows named `cnc`, `quiet`, `noise` and `vowels` refer to word recognition, sentences in quiet, sentences at +5 dB SNR and closed-set vowel recognition. A suffix `_sq` identifies a sound quality rating. The row field uses the Table II label as a lookup key. Means use the units in the unit field. Condition numbers are nominal HDCIS settings. Distance is in mm.
- Section III assigns RAU to words and sentences and standardized z scores to SQ. It gives no explicit vowel transformation or z-score reference set. Percent correct and raw SQ in the means are descriptive scales. The text describes the SEM bars without giving their numeric values, the paired covariances or the complete contrast table.
- The protocol and cohort rows omit person-level records. The clinical rows distinguish direction from a thresholded gain and a broad comparison above eight from an explicit comparison with twelve.

## Independent numerical checks

Run `python3 scripts/reviewer_A.py` from this directory. It reads only this pass's ledger and uses the Python standard library. For a univariate F test of a common hypothesis and error, write d and v for numerator and error degrees and e for partial eta squared.

```text
e = dF / (dF + v)
F = ve / [d(1 − e)]
```

I intersected the open printed F interval with the inverse image of the displayed e interval using rational arithmetic. I checked a positive intersection with the indicated p interval by evaluating the decreasing F survival function at both ends. This implementation uses finite beta recurrences starting at integer or half-integer base cases, with ordinary floating-point arithmetic. The exclusions for d = 3 already follow with closed F and e intervals alone. For every row even its largest possible e is below the smallest value that can display as reported.

| Endpoint | Printed e | e at F with d = 3 | e at F with d = 4 | Distance e at printed F, d = 1 |
|---|---:|---:|---:|---:|
| CNC | .62 | .54949 | .61923 | .04372 |
| CNC SQ | .51 | .44116 | .51281 | .03555 |
| Quiet | .59 | .51544 | .58648 | .08854 |
| Quiet SQ | .63 | .55550 | .62495 | .07749 |
| Noise | .52 | .45244 | .52420 | .35496 |
| Noise SQ | .48 | .41038 | .48133 | .27536 |
| Vowels | .32 | .25863 | .31747 | .22326 |

The columns evaluate the displayed F centers. With d = 4 and v = 35, the quiet SQ row reaches e = .625 at F = 14.58333… within the 14.58 bin. For the noise distance row, e = .355 requires F = 19.26357… within the 19.26 bin. The CNC SQ distance row also needs a p check away from its center. These rows all allow interior solutions.

Vowels provide the most informative p value. F = 4.07 gives .0139804 at (3,35) and .0081983 at (4,35). Only the second matches .008 within printing tolerance. Both are below .05. For the other six channel p values, the printed inequality alone has little discriminatory power.

Table II mentions a corrected model, while III.A–D attribute the first tests to channels. A joint test of three channel contrasts **and** a distance slope against an intercept has four degrees under a full-rank additive design. Its rejection could arise from distance alone. Equality of adjusted means for four levels imposes three constraints. The numerical fit motivates inspecting the software row labels, hypothesis matrices, sums of squares and error terms. A mechanical substitution of 4 for 3 would leave the hypothesis unresolved.

### Multivariate and correlation checks

At the printed multivariate center, the F(21,84) survival probability is approximately .000499254. F = 2.778 instead gives .00050359, which can print as .001. The univariate conversion at 2.78 would give .41003. For seven responses and three hypothesis degrees, an alternative multivariate summary, 1 − Λ^(1/3), gives .39632 at Λ = .22. Under the [Rao transformation for Wilks’ lambda](https://public.dhe.ibm.com/software/analytics/spss/support/Stats/Docs/Statistics/Algorithms/14.0/glm_uni_multivariate.pdf), 35 residual degrees give an approximate denominator of 83.82245, compatible with a display of 84. The displayed tuple does not single out software, rounding policy or a within-listener covariance model.

For the Pearson checks I assumed ten complete independent listeners and the conventional two-sided bivariate-normal null. For x = |r| the exact tail is 1 − (35x − 35x³ + 21x⁵ − 5x⁷)/16, obtained by integrating the density proportional to (1 − r²)³. Checking both endpoints of every r bin with rational arithmetic gives overlap with all 14 p bins. For instance, the gain correlation .19 in quiet places p between .589291 and .608881, leaving a narrow overlap with the display .609.

Of seven level correlations with all-contact distance, the noise and vowel estimates are nominally significant (−.70, p = .023 and −.71, p = .020). The smallest of seven gain p values is .192. Even treating the seven level correlations alone as a family, Holm at .05 would stop at .020 > .05/7. This sensitivity check is separate from the paper's post hoc procedure. An association with performance at twelve cannot establish variation in benefit from eight to twelve.

## Internal checks on interpretation

1. Table I contains ten rows, three STANDARD and seven FLEX28. The corresponding counts in II.A total eleven. The reported system counts total ten. The integer depth entries average 516.5°, compared with a displayed mean of 516°. This last difference can reflect hidden precision or tie handling.
2. II.B initially describes a clinical program with twelve contacts. Table I, later II.B and III indicate five listeners with eleven and five with twelve. Deactivated contacts stayed off. The nominal twelve setting should be treated as all available unless programming logs confirm otherwise.
3. The noise SQ mean of 0.6 at four channels is impossible as an average of ratings bounded below by 1 under II.B. Even its upper rounding endpoint is below 1. Verify the actual response options, scoring and transcription before using this endpoint as a raw-scale effect.
4. Twenty of 42 pairwise slots are reported significant under Holm–Sidak, nineteen involving four channels. Among the 21 comparisons restricted to 8, 10 and 12, the only reported positive finding is quiet SQ, twelve over eight (p = .014). The list in IV.A that includes quiet SQ among nonsignificant outcomes conflicts with Table II, III.B and adjacent discussion. The broader SQ wording of IV.C should be narrowed to this contrast. No exact p is recoverable for the other twenty upper comparisons from a collective statement.
5. The summary's nine listeners with at least one improvement of 10% or more above eight is a separate claim from the marginal responder counts. For the explicit 12 versus 8 recognition counts of 5, 5, 4 and 6, the union could range from 6 to 10 by counts alone. Nine is possible. The overlap, reproducibility and a causal participant-specific classification remain unverified. A comparison against a setting above eight need not isolate the effect of a two-contact change.

The [measurement and design review](SIGNAL_METHODS.md) explains why these findings support a limited acute comparison and leave a physiological channel count, equivalence and programming decisions unresolved.
