# Which effect did the F statistic test?

**Conditionally Verified.** Four channel settings give at most three independent contrasts among four means. An additive model with one extra slope can have four degrees of freedom against a constant. This distinction survives changes of coding. It matters even if every printed significance decision were preserved.

## Units and design

[Berg et al., sections II and III, Tables I and II](https://pmc.ncbi.nlm.nih.gov/articles/PMC8062138/) describe ten listeners tested in four acute experimental programs. The clinical comparison is outside that four-level factor. The potential 40 rows are listener by program observations. Repeated measurements, speech tokens and the seven outcomes do not increase the listener count. A missing cell would change the following calculations unless something else also changed.

Let G be the four group indicators, S the ten listener indicators, x the distance column, and y one outcome on its analysis scale. Denote by P(A) the orthogonal projector onto the columns of A. Consider ordinary least squares first. The additive model is

    y_ic = mu + tau_c + beta x_ic + e_ic,    sum(tau) = 0.

With complete cells and x outside the span of G, the design [G,x] has rank five. Each indicator has support on its ten rows and adding x raises rank by one. This fixes residual df at 40 − 5 = 35 independently of whether the row errors are correlated. Calibration against an ordinary exact F distribution needs further assumptions, for example independent Gaussian errors with a common variance conditional on the design. A rank match cannot establish them.

| Model or hypothesis | Rank or reference df in the balanced case | Interpretation |
|---|---|---|
| Independent-row one-way ANOVA | rank 4, F(3,36) | Equality of four marginal means |
| Additive row ANCOVA | rank 5, F(3,35) and F(1,35) | Channels given distance and slope given channels |
| Corrected model in this ANCOVA | F(4,35) | Joint null of no channel contrasts and zero slope |
| Separate slopes by program | rank 8 if x varies within every group, residual 32 | Extra three interactions test common slope. Main effects then depend on the reference x |
| Fixed listeners and programs | rank 10 + 4 − 1 = 13, residual 27 | The two indicator spans intersect only in constants. Tests isolate within-listener changes |
| Classical univariate repeated measures | F(3,27) before correction | Same channel test as the complete balanced fixed-block model under sphericity |
| Fixed listeners, programs and varying x | rank 14, residual 26 if x has a listener-by-program component | A single within-listener slope. A listener-only x or additive x is absorbed |
| Repeated measures with one between-listener covariate and its program interactions | for a multivariate regression of three orthonormal contrasts on a constant and x, residual row df 8 | Under spherical contrast errors the corresponding pooled residual df can be 3 × 8 = 24. A between-listener main covariate alone cancels in contrasts |
| Random-intercept model | 10 clusters, no universal denominator | Within-listener covariance from a random intercept. Additional random slopes or residual structures change precision and degrees |
| Seven-response MANCOVA | see [multivariate analysis](MANCOVA_ANALYSIS.md) | Models dependence between outcomes within rows. Repeated rows need their own covariance treatment |

For the simple repeated-measures model let K be the covariance of three orthonormal contrast scores. Sphericity requires K proportional to the identity. With nonzero K the population correction tr(K)² / (3 tr(K²)) lies between 1/3 and 1 by positivity and Cauchy–Schwarz. Greenhouse–Geisser uses the empirical version and Huynh–Feldt applies a bias adjustment, conventionally capped at one. Multiplying both df by the same epsilon leaves the F-to-partial-eta ratio unchanged. That operation cannot turn 27 into 35. No covariance or epsilon estimate can be recovered from this description.

A useful mixed model is y_ic = mu + tau_c + beta_B mean_i(x) + beta_W (x_ic − mean_i(x)) + u_i + e_ic, optionally adding interactions with program. A single pooled beta constrains the between and within slopes to coincide when both are estimable. For a random intercept with variance a and independent errors of variance b, the variance of a within-person difference is 2b, while the variance calculated by treating the two scores as independent would be 2(a+b). Positive correlation can therefore make an unpaired comparison conservative for a change. Treating replicated listener attributes as independent can have the opposite effect. Heterogeneous slopes, heteroscedasticity, dependence between u and x, or selection can change both. Ten clusters limit covariance estimation, especially with many random effects. A Satterthwaite or Kenward–Roger denominator would require the fitted model. The observed df do not prove pseudoreplication, valid blocking or use of any particular software.

## Distance, interpretation and identifiability

Section II specifies means for each listener and condition over selected contacts. Table I instead summarizes all twelve contacts. Section III.E specifies that all-contact summary for the 12-channel correlations. The actual forty entries used for adjustment are unavailable here. Exact balance would force orthogonality of channel contrasts to a listener-only variable, but selection of contacts can change the mean distance across programs. The relevant collinearity diagnostic is the fraction of centered x explained by all three channel contrasts. A correlation with the numeric label alone can miss nonlinear dependence. If x is exactly constant inside each program, a separate slope cannot be estimated. Near this limit adjusted comparisons can depend on extrapolation outside common support.

Anatomy is measured before programming. The summary of anatomy over the selected contacts is partly determined by the program. Conditioning on this summary can remove a pathway by which a map changes performance, mix selection with anatomy and induce dependence on unmeasured factors. It does not by itself identify an isolated biological effect of adding electrodes. A direct effect would require a specified intervention holding the relevant geometry fixed, overlap, a suitable model and confounding assumptions. Report contrasts of the complete programs as a separate estimand.

## Sum-of-squares ledger

Write D = [G,x], J for a constant column, and use the same MSE = y′(I−P(D))y / 35 throughout. For nested spaces B contained in A define Q(A,B) = y′(P(A)−P(B))y / MSE. It is nonnegative. Dividing by the rank difference gives F.

| Output row | Scaled sum of squares or test |
|---|---|
| Corrected Model | Q(D,J) = 4M |
| Intercept | The constant alone gives 40 times the squared grand mean before scaling. An adjusted intercept can instead test a reference prediction. Neither is an extra component of the centered model SS |
| Channels adjusted for x | Q(D,[J,x]) = 3Fch |
| Distance adjusted for channels | Q(D,G) = C |
| Error | 35 scaled units |
| Corrected total | 4M + 35 |

Type I entry of channels first gives Q(G,J) = 4M − C. Entering distance first gives Q([J,x],J) = B and 3Fch = 4M − B. Both telescoping identities hold without orthogonality. Type II and III give the same adjusted main effects in this full-rank additive design. Their sums need not add to 4M. Models with interactions require explicit contrasts and coding. See [IBM GLM documentation](https://public.dhe.ibm.com/software/analytics/spss/documentation/statistics/23.0/en/client/Manuals/IBM_SPSS_Advanced_Statistics.pdf#page=9).

Only under a further restriction such as centered orthogonality does B = C follow directly. In that sensitivity case, with the displayed F treated as M, [the center calculations](results/models_orthogonal.csv) yield adjusted F values of 18.44, 11.85, 15.41, 18.46, 6.43, 6.39 and 2.07 in table order. The last gives p ≈ .122. These are conditional calculations, not recovered results. The next section rules out this simple scenario if the reported pairwise procedure is interpreted in a specific way.

## A constraint from the vowel comparison

In any full-rank linear model, the squared t for one estimable contrast in the channel hypothesis cannot exceed the channel sum of squares divided by the same MSE. In whitened coefficient coordinates this says the squared projection onto one unit direction cannot exceed the squared norm. For orthogonal channels and distance, even the favorable rounded endpoints give

    t² ≤ 3Fch = 4M − C ≤ 4(4.075) − 10.055 = 6.245.

For six two-sided within-outcome comparisons with common residual df 35 and step-down Sidak adjustment, the only rejection must have the smallest raw p. Its adjusted p would be at least 1 − (1 − Pr[F(1,35) ≥ 6.245])⁶, above .099. This contradicts the rounded .040 under these assumptions. Unknown error terms, a different adjustment family or nonorthogonality remove that argument. [Two nonorthogonal constructions](COUNTERREVIEW.md) satisfy the pairwise decisions.

## An independent check available from the error bars

Assume vowel means m are untransformed percentages, each SEM is sample SD divided by √10, and M and C refer to the corrected and conditional tests above. Then 10 times the centered sum of squares of m is (4M−C)MSE. Within-program SS is (35+C)MSE and also 90 times the sum of the four squared SEMs. Thus

    RMS(SEM)² = (35+C) sum_c (m_c − mean(m))² / [36(4M−C)].

At printed centers this requires 8.161 percentage points. Allowing ±0.5 point on each mean and ±0.005 on both F values gives [7.7796 to 8.5527](results/models_sem.csv), rounded outward here. The centered sum increases in the two highest means and decreases in the first over the box. At their minimizing endpoints the optimal second mean is 37.5. At their maximizing endpoints the second mean farthest from the other three's average is 36.5. This is a prospective diagnostic for figure or data inspection. It is not a reading of the figure. It does not transfer to RAU or z scales without the transformation details.

## What graphical checks constrain

The [scatter plots](results/scatter.csv) represent the all-contact level association. The [alternative distance checks](RECOGNITION_RECHECK.md) use that reference for estimated changes as a sensitivity scenario. These do not supply the within-listener distance column for the fitted model. For vowels the [four marginal errors](DIAGNOSTIC.md) can satisfy the corrected-model sum-of-squares decomposition with a subpixel change. This checks one necessary constraint, leaving the adjusted channel sums of squares, covariance and raw scoring unidentified.
