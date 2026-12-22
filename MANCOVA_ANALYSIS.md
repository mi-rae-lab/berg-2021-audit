# A feasible multivariate line

**Computationally Checked.** The opening result in [section III](https://pmc.ncbi.nlm.nih.gov/articles/PMC8062138/) can simultaneously round to all five displayed quantities. The definition of multivariate effect size and the precision of the denominator matter.

## Hypotheses and roots

For the ordinary additive model in [the design analysis](ANCOVA_ANALYSIS.md), replace y by a matrix Y with seven columns. Use the same design D for all responses. Define error SSCP E = Y′(I−P(D))Y and channel SSCP H = Y′(P(D)−P([J,x]))Y. Both are positive semidefinite. Assume E positive definite and rank(H) at most q = 3. The null is zero adjusted channel contrasts on all responses. At least one nonzero contrast is the alternative. A test of the complete model would also include distance and allow rank four. It is a different hypothesis.

Write d = 7 for response dimension, v = 35 for residual df and s = min(d,q). The nonnegative eigenvalues of the symmetric matrix E^(−1/2) H E^(−1/2), padded to s with zeros if necessary, are called roots r. Equivalent bounded roots are z = r / (1+r). Thus

| Statistic | Formula | One common F reference at d = 7, q = 3, v = 35 |
|---|---|---|
| Wilks | Λ = det(E)/det(E+H) = product(1−z) | Rao approximation below |
| Pillai | V = sum z | (93/21)V/(3−V), df (21,93) |
| Hotelling–Lawley | U = sum r | (83/63)U, df (21,83) |
| Roy | R = max r | (31/7)R, df (7,31), upper-bound F and lower-bound p |

These conventions use [Stata's multivariate methods and formulas, p. 384](https://public.econ.duke.edu/stata/Stata-13-Documentation/mv.pdf#page=390). [SAS describes other approximations](https://support.sas.com/documentation/cdl/en/statug/65328/HTML/default/statug_introreg_sect032.htm), especially for the Hotelling–Lawley test. Wilks alone cannot recover the others. For any Λ strictly between zero and one, one root Λ⁻¹−1 with two zeros and three equal roots Λ^(−1/3)−1 give the same product but different traces and maxima. Algebraic compatibility with these reference laws cannot validate their sampling assumptions in repeated observations.

## Rao conversion and rounding

Using the [IBM GLM algorithms, especially p. 11](https://public.dhe.ibm.com/software/analytics/spss/support/Stats/Docs/Statistics/Algorithms/14.0/glm_uni_multivariate.pdf#page=11), one available convention is

    t = sqrt(((dq)² − 4)/(d² + q² − 5))
    a = dq
    b = (v + q/2 − (d+1)/2)t − (dq−2)/2
    F = (Λ^(−1/t) − 1)b/a
    effect = 1 − Λ^(1/s).

Here t = √(437/53) ≈ 2.8714601 and b ≈ 83.82245276. A denominator printed as 84 is feasible. Inverting at F = 2.78 gives Λ ≈ .219212719. The F reference tail is approximately .000501437, rounding to .001, while the determinant effect is approximately .397040, rounding to .40. Substituting b = 84 exactly at the printed F instead gives about .000499254. This tiny difference crosses a three-decimal display boundary. Even at exactly 84, F = 2.776 lies inside the printed F interval and yields a p above .0005. Treating the displayed centers as exact can misclassify this result.

The alternative formula aF/(aF+b) gives .410541 at the unrounded b. Its difference from the determinant definition arises because t and s differ. There is no reason to impose the univariate SS identity on this approximation. These formulas show how the values could arise. They do not identify the statistical package. For the complete-model rank q = 4 instead, Rao gives a = 28 and b ≈ 105.983, incompatible with the printed multivariate degrees under this specification.

## Relation to the univariate results

[Two constructive checks](COUNTERREVIEW.md) share H, E and the design across the seven outcomes within each example. Each also passes the multivariate display tests with room inside the bins. [Computed Wilks rows](results/models_wilks.csv) give the two effect conventions side by side. The matching multivariate result tests a three-dimensional channel hypothesis across seven outcomes. A four-dimensional corrected-model interpretation of the separate univariate summaries can coexist with it only by distinguishing the hypotheses.

The result cannot determine which response, channel pair or listener contributed. Dependence within listeners can invalidate independent-row reference probabilities even if every displayed multivariate quantity agrees arithmetically. For example, stacking all 21 outcome-by-condition contrasts per listener in a naive one-sample multivariate test would leave the sample covariance with rank at most nine. A conventional invertible 21-dimensional Hotelling test would then be unavailable. More parsimonious models, prespecified contrasts or design-appropriate randomization tests would be needed.
