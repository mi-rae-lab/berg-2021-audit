# Counterreview of the preliminary discrepancy

**Group C · exploratory · conditional construction · numerical inequalities checked with interval arithmetic**

The strongest reconciliation located here takes the Table II reference to a corrected model seriously. Interpret the seven displayed F, p and partial eta squared triples as the **whole model against a constant**, retaining the distance tests as conditional tests and the overall Wilks line as a channel test. Keep six two-sided comparisons within each outcome and use a common ANCOVA error. This interpretation changes the hypothesis attached to each triple. It cannot preserve the printed channel label and numerator 3 for those triples.

The arithmetic discrepancy under the literal interpretation survives. A stronger suggestion that even the other inferential summaries could not have arisen together fails in a broader class of models. Two sets of abstract moments meet these constraints simultaneously.

| Quantity constrained | How it was checked |
|---|---|
| Seven relabeled triples and seven distance triples | F, p, eta bins, df 4 or 1 over 35 in each [example](results/models_omnibus.csv) |
| Directions and p statements for 42 comparisons | Six contrasts per outcome from one shared fit and [step-down adjustments](results/models_pairs.csv), including all reported nonsignificant decisions |
| Wilks, F, both df, p and effect | [Rao conversion and determinant effect](results/models_wilks.csv) |
| Fourteen r and two-sided p pairs | Matched directions for levels and changes with [ten-listener correlations](results/models_correlations.csv), using a common all-contact reference |
| Vowel mean pattern | Centered proportions fixed by 23, 37, 43, 47. Translation and positive scaling can reproduce these four means |

**What changes between the examples?** Only a few hypothetical means, covariate contrasts and residual moments need to vary. The *actual channel test in each construction* has numerator 3.

| Abstract fit | R² of distance on conditions | Residual equicorrelation | Vowel channel F(3,35) | p | 4 vs 12 adjusted p |
|---|---:|---:|---:|---:|---:|
| I | .04744 | .406 | 2.98060 | .044519 | .040 |
| II | .06326 | .389 | 2.85000 | .051341 | .040 |

Thus, even with these post hoc results, the adjusted vowel omnibus decision at .05 is not identified by this subset under the proposed relabeling. A contrast can be significant when a three-df omnibus is not. The construction assumes no mandatory channel-specific gate before pairwise testing. Conversely, a rule requiring that gate would preclude example II as a reporting workflow. A different family definition, paired instead of pooled errors, unadjusted p reported alongside adjusted decisions or other procedures require separate tests.

**These are mathematical examples.** They neither estimate the original moments nor demonstrate that either analysis was run. They assume unrestricted continuous analysis-scale responses. They do not enforce all descriptive means, SEMs, individual changes, stimulus counts, RAU or rater normalization constraints, physical CT contact geometry or valid sampling errors. In particular, matching Pearson summaries assumes that levels and differences are defined on the constructed outcome scale and that the same distance reference is used. The examples cannot simultaneously satisfy a raw mean of 0.6 and a strict lower bound of 1 on every contributing SQ rating. The latter two statements alone already conflict if read literally in the same units. Details of scoring could change that premise. No invented participant records are supplied.

## Derivation in moment coordinates

All quantities below are hypothetical. Work in the 40-dimensional row space, split into the four normalized condition indicators and their 36-dimensional orthogonal complement. Each indicator has normalization 1/√10. Subtract the grand means and scale the distance column to unit norm **after** removing condition means. Write its four centered group coordinates as b and the remaining unit vector as w. Then the centered covariate has squared norm D = 1 + b′b. Its regression R² on the group indicators is b′b/D.

Scale outcome j to MSE one. Let M and C denote its target corrected-model F and conditional distance F. Choose centered four-vectors a with squared norm 4M − C. The full fitted part after centering has group coordinates a and complement component −√C w. A negative slope is chosen for feasibility only. Let the residual matrix have Gram matrix E with diagonal 35 and off-diagonal 35ρ, orthogonal to both the group indicators and w. For 0 < ρ < 1 the matrix is positive definite because its eigenvalues are 35(1−ρ) and 35(1+6ρ), with multiplicities six and one. Seven directions fit into 35 residual dimensions.

The corrected SS is exactly 4M. Adding distance to the group model explains C. The distance-first SS is (a′b − √C)²/D. For adjusted group coordinates y = a + √C b, the channel SSCP between outcomes i and j is

    H_ij = y_i′ y_j − (y_i′ b)(y_j′ b)/D.

This follows by subtracting the distance-first projection from the full fitted cross-products. H is positive semidefinite since I−bb′/D is positive definite, and rank is at most three by centering. A positive three-row principal minor is also checked. The channel F for each outcome is H_jj/3. For level indices k and l the adjusted t statistic is

    t = (y_l − y_k) / sqrt(2 + (b_l − b_k)²).

This scalar formula uses components of one y. The variance follows from orthogonal group coordinates with variance one, plus an independent unit-variance slope estimate in the chosen normalization under the ordinary Gaussian model. Compute the two-sided t probability with 35 df. In ascending raw-p order use the running maximum of 1−(1−p_i)^(7−i), for one-based ranks i = 1,…,6. This is the [Holm–Sidak convention](https://github.com/statsmodels/statsmodels/blob/main/statsmodels/stats/multitest.py). Verifying the arithmetic does not establish error control for the actual dependence structure or across all outcomes.

## Extending the same construction to the Pearson summaries

Use the nine-dimensional centered listener space per condition. Let e0 be the unit vector along a nonconstant all-contact distance profile. No coordinates of actual people are needed. Take w in each of the four blocks to be e0/2, hence the stacked vector has unit norm. This is one simple additive pattern of deviations around varying group means. The joint ANCOVA is still nonorthogonal to channel contrasts because b is nonzero. This pattern is only an existence assumption on the distance covariate.

Choose seven other orthogonal unit directions e1,…,e7 perpendicular to e0. For each response j and selected level correlation r_j and gain correlation g_j, prescribe centered vectors

    L_j = 2 [r_j e0 + sqrt(1−r_j²) e_j]
    G_j = 2 [g_j e0 + sqrt(1−g_j²) e_next(j)].

The next index cycles back from seven to one. Set the 12-channel centered response to L and the 8-channel response to L−G. These give the specified correlations with e0 by construction. Each two-sided reference tail uses F(1,8) at 8r²/(1−r²). To convert from these responses to residual blocks U12 and U8 add √C e0/2 in each outcome. Let h be the row of projections of those two stacked residual blocks on their part of w. The remaining portion w* in the 4 and 10 blocks has squared length 1/2. An orthogonality correction −2w* h there cancels h at Gram cost 2h′h. The leftover budget is

    K = E − U12′ U12 − U8′ U8 − 2h′h.

All seven [leading principal minors](results/models_residual.csv) are positive in both cases. Sylvester's criterion gives positive definiteness. The remaining centered 18-dimensional space perpendicular to w* has 17 available directions, sufficient to realize a matrix with this Gram matrix by a square root of K. The completed residuals therefore satisfy both E and the required orthogonality. This establishes simultaneous existence at the stated level of abstraction without generating observations.

## A stronger check for listener centering

The additive-distance extension above cannot also impose zero mean across all four maps within each listener and task. Under that centering, residualizing the response on group indicators leaves it orthogonal to every listener-only variable. The conditional distance test would be zero for additive distance. More generally split the group-residualized unit w into orthogonal listener and interaction components. By Cauchy–Schwarz the interaction component must have squared norm at least C/(35+C) for each centered endpoint. The noise SQ row alone requires about 27.5% of the within-group distance variation to lie outside the listener span under that standardization. This requirement depends on the actual reference set used for z scores.

A second completion in [the same residual checks](results/models_residual.csv) imposes zero listener sums after subtracting each outcome's grand mean. It also retains the Pearson constraints. The following details permit a separate check.

1. Scale L and G to length 1.5 instead of 2. Retain w12 = w8 = e0/2. Choose a = .25, c = √(1−a²), and an unused ninth unit direction e8. Set w4 = (a e0 + c e8)/2 and w10 = (a e0 − c e8)/2. This is an abstract nonadditive covariate with no claim about physical plausibility.
2. Given U12 and U8 as before, prescribe the sum of the two remaining residual blocks S = G − 2L + a e0 (√C)′. This makes the total centered outcome over conditions zero for every listener. Here √C denotes the column of seven square roots. Set d = −e0′(U12 + U8 + a S)/c.
3. Write U4 = (S + e8 d + Z)/2 and U10 = (S − e8 d − Z)/2, where e8′Z = 0. Then the stacked w is orthogonal to the residuals by substitution. The two residual blocks consume (S′S + d′d + Z′Z)/2.
4. The required half-Gram Z′Z/2 = E − U12′U12 − U8′U8 − (S′S + d′d)/2 is positive definite in both examples, by the second set of checked minors. Eight directions perpendicular to e8 suffice.

This meets a centering constraint only. It does not impose an identical sum of squared ratings across maps for each listener, which some z-score definitions require. Other within-listener transformations or normalizing across tasks can impose different constraints.

## How to audit the examples

Run `python scripts/models.py` under the pinned environment. It cross-checks the input marks against [the source-first extraction](data/source_A.csv), tests both sets of constants, and compares seven CSV files byte for byte. The `--write` option regenerates them. Internal checks use 256-bit Arb arithmetic with enclosing balls, regularized incomplete beta tails and strict interior comparisons. The ordering of raw probabilities is rechecked with separated intervals. Printed CSV balls include formatting uncertainty. This is computational verification, separate from the Lean declarations.

Run `python -B scripts/model_search.py` to check explicit coefficient covariance matrices, Wald contrasts, generalized eigenvalues and SciPy tails against the fixed certificates. This implementation shares the certificate constants and compares a separate floating-point route to Arb. Use `--search` to repeat the exploratory solver. Optimizer trajectories may vary across machines. The recorded [search output](verification/model_search.txt) includes candidate values before the final interval checks.

The candidate constants were found by exploratory nonlinear least squares on normalized 8 and 10 positions between 4 and 12 and on three independent distance contrasts. Numeric p targets were inverted to t targets at their putative ranks. Inequalities were enforced with one-sided residuals. The second search penalized vowel SS above 8.55. A search over admissible equicorrelations tuned Wilks. The resulting coordinates were rounded and checked afresh. Feasibility depends only on the published constants and inequalities, not on the optimizer achieving a global minimum.

## Remaining counterarguments

- A transcription or export-row mismatch is plausible. The examples demonstrate one reconciliation and cannot assign a cause. A different effect metric alone still leaves the vowel p to explain.
- A generalized eta with the same effect and extra nonnegative denominator terms would only decrease the univariate value. The reported pattern requires an increase relative to the literal (3,35) identity. Other metrics or hypotheses would need explicit definitions.
- Separate univariate and multivariate hypotheses can coexist. Agreement of the multivariate line does not validate labels on the univariate lines.
- No conclusion about intentionality, data integrity, appropriate clinical settings or the true plateau follows from these constructions. Output rows, contrasts, covariate values, normalization scripts and listener-level covariance are decisive missing evidence.

## Reassessment after PDF retrieval

The [vowel SEM check](DIAGNOSTIC.md) supplies a feasible scalar consequence of the corrected-model hypothesis. The [new trace checks](RECOGNITION_RECHECK.md) also identify constraints the two examples were never designed to satisfy. In particular they do not encode a raw graphical distance-change vector, the apparent noise range or the [zero coding issue](SQ_STROKES.md). A mathematical fit to the selected summaries cannot decide those questions. The numerical certificates remain examples under their original assumptions.
