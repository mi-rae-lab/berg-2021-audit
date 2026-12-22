# Inverting the rounded summaries

For positive F = x, numerator m and denominator n, the same-test partial eta squared e = xr/(1+xr) identifies r = m/n. It gives m = en/[x(1−e)] if n is supplied. This requires 0 < e < 1. At x = 0 the effect is zero for every positive pair. A unit effect cannot come from finite positive x,m,n.

For a printed F interval [a,b] and effect [c,d] in the interior, monotonicity gives the complete closed set

    c / [(1−c)b] ≤ r ≤ d / [(1−d)a].

Sufficiency follows by intersecting [a,b] with [c/((1−c)r), d/((1−d)r)]. Endpoint conventions can remove ties. Every strict interior point admits a strict witness. Intersecting all seven yields [1000/8751, 4200/36613]. At n = 35 this is **3.999542909… ≤ m ≤ 4.014967361…**. For arbitrary positive integers, take each n and every m from ceil(1000n/8751) through floor(4200n/36613). All (4k,35k) work for the effects alone.

## Adding p makes the integer solution unique

Assume a central F reference with common degrees and nearest printing. Solve for the numbers while setting aside the printed numerator label. One vowel p bound suffices to exclude all but one integer pair in that infinite cone.

For independent chi squares U,V of m,n degrees, F ≥ x means U−(x/t)V ≥ 0, t=n/m. By exponential Markov for 0 < s < 1/2,

    p ≤ (1−2s)^(−m/2) (1+2sx/t)^(−n/2).

Indeed, integrating the chi-square density against exp(su) rescales its gamma integral by (1−2s)^(−m/2). Independence factors the expectation. Substitute s=t(x−1)/(2x(t+1)) for x>1. Then

    p² ≤ [x / (1+(x−1)/(t+1))^(t+1)]^m.

The bracket decreases in x above one by log differentiation. It decreases with t because log(1+z) ≥ z/(1+z) for positive z. Throughout the cone t ≥ 8. At x = 4.065 and t = 8, call it C. For m ≥ 8, p ≤ C⁴ ≈ .00714478 < .0075. That excludes the entire printed .008 bin. For 1 ≤ m ≤ 7 the integer inequalities leave only **(4,35)**. Seven Lean witnesses establish sufficiency. The MGF argument is analytic. [Lean](formal/Berg/Identification.lean) checks the conditional envelope and integer elimination. This cannot make four the rank of a four-level main effect.

## Real degrees

At each ratio in the cone form the seven intersections [L,H] above. With S the central F survival at those degrees, require [S(H),S(L)] to meet the p bin in every row, honoring strict inequalities. This implicit set is necessary and sufficient by continuity and strict decrease, with separate latent F values per outcome. The strict witnesses persist in an open neighborhood of (4,35) by continuity of incomplete beta integrals in positive parameters. For a compact local parameter box, use the lowest exponents as an integrable dominating kernel. The real solution is nonunique. The same Chernoff bound excludes real m ≥ 8.

## Small conflicting sets

- One F bin, its paired effect bin and the fixed ratio 3/35 conflict with the ordinary common SS identity. Releasing the ratio or either bin removes this particular contradiction.
- Even without eta, vowel F and p conflict with the central F(3,35) law.
- Four numerator df for ordinary contrasts of four means alone conflict with rank at most three. A separate slope changes the hypothesis.
- A scale lower bound of 1 and a raw mean printed as 0.6 conflict under ordinary averaging, independently of F.

See [two feasible alternative moment systems](COUNTERREVIEW.md) and the [orthogonal case exclusion](ANCOVA_ANALYSIS.md). Feasibility for a subset leaves raw responses with full scoring restrictions unresolved.
