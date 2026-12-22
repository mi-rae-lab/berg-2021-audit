# Probability and algebra behind the audit

## Reference law

Suppose U and V are independent chi-square variates with m and n positive degrees. Let x = (U/m)/(V/n). Transform (U,V) to total w = U+V and share z = V/w. The Jacobian is w. The density factors into a gamma density for w and z^(n/2−1)(1−z)^(m/2−1)/B(n/2,m/2). Since z = n/(n+mx) decreases, the right tail at x is the **lower** regularized incomplete beta at z with that order of parameters. Differentiation gives density (m/n)^(m/2) x^(m/2−1) (1+mx/n)^(-(m+n)/2) / B(m/2,n/2) for x > 0. This derives the reference law. Its relevance to a fitted repeated-measures model is a separate question.

With n = 35 put u = √z. The transformed kernel is proportional to u^34(1−u²)^(m/2−1). The density on the F axis multiplies its normalized value by |du/dx| = 35m/[2u(35+mx)²]. For m = 4 the normalized kernel is 1295u^34(1−u²)/2. An antiderivative vanishing at zero is u^35(37−35u²)/2. It equals one at u = 1. Squaring the positive tail leaves a rational expression for rational x. For m = 3 integrate u^34√(1−u²) and divide by its integral over [0,1]. The tail decreases strictly, giving a unique quantile. The [Lean project](PROOF_STATUS.md) proves these calculus claims for the specified kernels. The chi-square change of variables above is a paper proof.

For the printed vowel bin at m = 3, u ≥ .86. Bound the numerator below by .86^35/70 using √(1−y²) ≥ 1/2 through .86. Bound the denominator above by integrating y^34(17/8−2y²), using the nonnegative square of √(1−y²)−1/4. This gives 17/280−2/37 and a tail lower bound above .0109. It suffices for the Lean exclusion at .0085. See the [separate MGF proof](IDENTIFIABILITY.md) for all integer degrees.

## Independent computational routes

[Audit code](scripts/audit.py) uses exact fractions for decimal endpoints and 300-bit Arb enclosing balls for the beta function. The lower and upper bounds in [tails](results/tails.csv) are decimal rational multiples of 10⁻³². The script requires the entire ball strictly between them. The tested points are centers and endpoints, 22 settings × 3. A distinct quadrature substitutes u = sin θ and integrates sin^(n−1)θ cos^(m−1)θ from zero to atan √(n/(mx)), normalized by the full quadrant. Its agreement is numerical. SciPy, [R](verification/R.txt) and the [source-first recurrence](scripts/reviewer_A.py) give further checks. Shared mathematical identities can still transmit a common error.

[Critical brackets](results/critical.csv) bisect [0,128] 55 times, requiring strict endpoint signs, width 2⁻⁴⁸. All 21 concern fixed degrees and upper tail levels .05, .01, .001. Neither numerical precision nor the formal brackets sharpen the original printed inputs. The transformed survival for one of the seven Lean witnesses uses 14.584, distinct from the printed 14.58 in the numeric center grid. The decimal margins are not confidence intervals.

For univariate SS, inverse intervals and rank see [effect sizes](EFFECT_SIZE_AUDIT.md), [identification](IDENTIFIABILITY.md) and [design](ANCOVA_ANALYSIS.md). For a joint construction using positive definite residual matrices see [counterreview](COUNTERREVIEW.md). For partial variance bounds see [saturation](CHANNEL_SATURATION.md).

## Geometric and count implications added in v1.1.0

With bottom and top ticks z and h, range R and mean cap ordinate m, target t between zero and R needs |t(z−h)−R(z−m)| ≤ 2Re when each coordinate can move by e pixels. Moving the two ticks together by the signed gap divided by 2R and the caps oppositely attains equality in the radius bound. The [formal proof](formal/Berg/Figures.lean) handles positive span and ordered caps. A single pair of tick shifts for the entire panel is a stronger constraint.

For each printed interval [l,r], with common tick displacements u,v, eliminate the independent midpoint displacement between −e and e. Two inequalities remain.

    (R−l)u + lv + Re ≥ l(z−h) − R(z−m)
    (r−R)u − rv + Re ≥ R(z−m) − r(z−h)

Together with |u|,|v| ≤ e and positive span these characterize accessibility of every display bin on that panel. A cap midpoint can move by any permitted amount by shifting both ends equally. [Exact rational certificates](scripts/shared_axis.py) provide a feasible point and nonnegative weights combining active constraints into a lower bound on e. For CNC quality the [individual tests](results/radii.csv) need at most 3.195 pixels. The joint minimum is 135/28 ≈ 4.82143, reached at u = 711/196, v = −135/28. This comparison uses closed bins including both ties. A strict rounding policy can change endpoint attainment.

For two ten-element sets of measurements, five low starts and six high ends necessarily share at least one index. The [formal argument](formal/Berg/Figures.lean) uses inclusion and exclusion. Neither that argument nor the radius proof infers any data from a picture.
