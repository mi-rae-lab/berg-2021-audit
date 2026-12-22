# Berg 2021 · Paginated source and figure audit

**Integrated in v1.1.0** · [Article](https://pmc.ncbi.nlm.nih.gov/articles/PMC8062138/) · [Previous supplement](https://github.com/mi-rae-lab/berg-2021-audit/releases/tag/v1.0.0)

The initial release used indexed text. An ordinary PMC browser download then yielded a twelve-page journal PDF, pp. 2752–2763, with no embedded files. This edition integrates the earlier attachment and tests new readings against it. We reviewed both tables and four figures. No study data file, individual CT measurements or software output became available with the PDF.

**Conclusion.** Diminishing average improvement is visible. An eight-channel limit is still unestablished. The extra information in the traces makes the statistical interpretation more sensitive to pairing and multiplicity than the reported significance labels alone reveal.

- [Page register](PAGES.md) and [160 locators](data/pages.csv) for the [paginated ledger](data/source_A.csv). The check found no numeric transcription change. It confirmed the text, headings and reported degrees of freedom, including the corrected-model language. Neither a change of label nor a choice of fitted model follows from the PDF.
- [Paired analysis](PAIRED.md) and [chart](figures/paired.svg). At nominal 12 versus 8 the four recognition gains estimated from Fig. 2 range from 9.4 to 13.7 percentage points. A raw paired analysis gives nominal p below .05 for words and quiet sentences. Neither 8 to 12 comparison clears a six-pair Bonferroni screen at the primary graph estimates. Results differ for some other contrasts. These are exploratory calculations under an alternative analysis.
- [Distance contrasts](results/distance.csv). Using the plotted raw scores and rounded Table I distances, the estimated 12−10 correlations are closer than 12−8 to four printed 12−8 correlations. The original contrasts and transformation require confirmation. This observation does not change the compatibility of printed r and p as pairs.
- [Independent diagnostics](DIAGNOSTIC.md). Vowel SEMs pass one necessary condition for a corrected-model interpretation. The SQ floor and differences among plotted and printed sound-quality means remain unresolved.

## How the figures were read

### 1. Channel maps

[Forty-six illustrated active bands](results/templates.csv) give the two twelve-contact templates and the three smaller examples on p. 2755. Integer labels are transcribed as shown. Exclude blacked-out positions and count a repeated edge across inactive positions once. The central boundary in the four-site row is 1456 Hz, compared with 1458 on the other rows. The nominal eight-site row omits contacts 4 and 8 used at four sites. Even where a contact is retained its band can change. These are template labels. Neither individual frequencies nor tolerances of actual delivery are available. Clinical deactivations could leave only eleven sites in the largest program.

### 2 and 3. Marginal bars

[Bar readings](results/bars.csv) contain 28 plotted midpoint and SEM estimates, dotted FS4 reference estimates, rounded printed comparators and sensitivity flags. FS4 is a clinical reference outside the experimental tests. The headings specify twelve channels for the reference while the text discusses eleven or twelve. Rows use native pixel coordinates with origin at the upper left. The script locates dark strokes in manually selected windows in the embedded Fig. 2 and 3 rasters. Units are percentages for recognition means, percentage points for their differences and SEMs, and raw rating units for SQ. Printed rounding half-steps assume nearest display. Extra digits support reproducible comparisons only.

Take z and h as the lower and upper tick y values and R as 100 or 10. Read each pair of cap centers a < b. Multiply z − (a+b)/2 and (b−a)/2 by R/(z−h) to obtain the mean and SEM. Apply the same linear calibration to the visually selected dotted line. A simultaneous e-pixel displacement of caps and ticks moves an interior mean by at most 2eR/(z−h) because extrema occur with both ticks shifted together against the caps. SEM bounds use the perturbed half-length divided by the oppositely perturbed axis span. These are deterministic scenarios. They do not account for asymmetric errors, an alternative plotted statistic, scoring differences or arbitrary misidentification.

At three pixels per cap and tick all sixteen recognition means overlap their display bins. The ten-channel noise midpoint of 26.92% is below the printed 28% and is sensitive to the chosen tolerance. Three SQ comparisons miss the printed bins at three pixels, CNC at four and ten and noise at twelve. The first two are borderline. For noise at twelve, 3.136 in Fig. 3c stays below the bin for 3.4 through four pixels. A five-pixel allowance admits overlap. The text gives 0.6 at four, and symbols at zero in Fig. 3b and c independently prompt a check of the stated minimum of one.

[Forty-two sensitivity rows](results/contrasts.csv) use marginal bars alone. For complete pairs with SEMs s and t, let d be the higher minus lower mean and q the two-sided 95% t critical value with nine df. The paired SE lies between |s−t| and s+t. The outer envelope d ± q(s+t) need not be attainable. A nominal exclusion of zero needs correlation strictly above (s²+t²−(d/q)²)/(2st) when the SE is positive. Thresholds outside [−1,1] retain their literal inequality meaning. The [trace analysis](PAIRED.md) uses additional graphical evidence for the three higher settings.

### 4. Scatterplot geometry

[Seven aggregate summaries](results/scatter.csv) use vector paths on page 2759. The code reads 70 circular marker objects in drawing order and seven axis spines. Coincident marks are retained, including a duplicate center in panel b. No assignment across panels is required. Reverse the sign of vertical coordinates for Pearson r. For u = |r| and ten pairs, the conventional two-sided reference probability is 1 − (35u − 35u³ + 21u⁵ − 5u⁷)/16. Compute each raw mean and sample SEM with the corresponding vertical calibration. Figure 4 shows levels only.

All seven r estimates round to their annotations. Five p estimates fall inside the corresponding three-place bins. The two exceptions are b (about .70425 versus .703) and d (.46274 versus .461). Center reading is approximate. A sensitivity column allows coordinate movement by .05 page unit per axis. With centered vectors x,y and perturbation norm at most h = √10 × .05 each, the absolute change in the correlation is bounded by 2h(1/‖x‖ + 1/‖y‖), by the normalized-vector triangle inequality. This allowance is a scale check. It does not prove a joint graphical fit or certify exact source coordinates.

All four recognition means at nominal twelve are within 0.05 percentage point of the corresponding Fig. 2 bar midpoints. The three SQ means inferred from Fig. 4 exceed Fig. 3 midpoints by about .10, .10 and .21 rating units. Noise SQ is about 3.349 in Fig. 4f, very near the rounding boundary 3.35 for a printed 3.4. The Fig. 3c and Fig. 4f mean intervals remain separate under the three-pixel and .05-page-unit allowances. Further interpretation needs the original rating records and plotting code.

## One calibration per panel

Three pixels exclude three individual quality readings. Four pixels leave only the final noise quality reading outside when each row can choose its own ticks. Fitting the four means of each panel jointly changes this picture. At four pixels both the CNC and noise quality panels fail. The [exact shared-axis results](results/shared_axis.csv) require 135/28 (about 4.82143) pixels for CNC quality and 4.3825 for noise quality. All seven panels fit at five pixels under this model, with independent tick choices between panels. The [derivation](ANALYTIC_PROOFS.md) gives the inequalities, feasible displacements and dual lower bounds. These calculations allow a plotting perturbation. They cannot determine its cause.

## Resolving small p discrepancies

The [new calculation](results/scatter_witness.csv) treats each panel separately. At the five centers already inside their display bins it keeps the reading. In b and d invert the two-sided t tail with eight df at the printed p. The required correlations lie inside the printed r bins. Keep the horizontal vector fixed. In the plane of the two centered coordinates rotate the centered, sign-reversed vertical vector to the required angle, preserving its norm and mean after translation. If its norm is L and the correlations are r and r′, the total displacement is

    2 L sin(|acos(r) − acos(r′)| / 2).

The Euclidean displacements are about 0.0223 and 0.0286 page unit. Each coordinate changes by at most that amount. Hence a 0.05-unit allowance can accommodate each r and p pair. This constructive check does not impose a discrete response grid, a shared plotting transform across panels or simultaneous consistency with the other figures.

## Independent readings and limits

The [sound quality review](SQ_STROKES.md) estimates Fig. 3 means by fitting black connectors, excluding their ends. The [recognition review](RECOGNITION_RECHECK.md) examines overlap, possible symbol reassignments and counts without using the earlier reader's estimates during the initial pass. The [exact radius tests](results/radii.csv) separate geometric feasibility from the question of how the study was scored. Measurement error and graphical uncertainty are distinct.

[Run the checks](REPRODUCIBILITY.md) · [Acquisition log](verification/figure_checks.log) · [Adversarial input tests](verification/graph_negative.log) · [Lean coverage](PROOF_STATUS.md)

The page ledger, map transcription, detector windows, dotted reference lines and marker matching require source judgment. The scripts can check the PDF bytes, reproduce specified extractions and audit arithmetic from aggregate inputs. The article and individual records are excluded from this release.
