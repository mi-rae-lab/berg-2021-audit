# Independent graph-based check of recognition gains

Berg et al. (2021), [DOI](https://doi.org/10.1121/10.0004244), Table I p. 2755, Fig. 2 p. 2757, section III.E pp. 2758–2759. Read the markers in each panel separately from the embedded native raster. Use the linear 0–100 axis, symbols, connecting lines and offsets, and check against the group bars. Resolve hidden symbols by inspecting plausible line continuations. Use displayed nominal settings. No cross-panel identification was required. The [aggregate estimates](data/alt-paired.csv) use sample covariance and sample SD with divisor nine. Values are graphical estimates, not observed participant data.

| Recognition | 12 level, printed r | 12 level, estimated r | 12 minus 8, printed r | 12 minus 8, estimated r | 12 minus 10, estimated r |
|---|---:|---:|---:|---:|---:|
| CNC | −.43 | −.393 | −.45 | .049 | −.461 |
| AzBio quiet | −.40 | −.383 | .19 | .438 | .111 |
| AzBio noise | −.70 | −.715 | .11 | .259 | .082 |
| Vowels | −.71 | −.716 | −.18 | .254 | −.223 |

These exploratory Pearson calculations assume legend numbering corresponds to the order in Table I and use its rounded all-contact distances against raw percent correct or later minus earlier percentage points. They require no access to Fig. 4. The article mentions RAU for the CNC and sentence analyses. Difference of transformed scores, other definitions of change, a different distance column, subject order or analysis subset could change these results. The distance reference for changes should be confirmed directly. The 12 minus 10 pattern is closer in this reading, a post hoc observation that cannot identify the analysis performed.

The CSV sensitivity limits apply only to the estimated distance–gain r. Assume each score can move by one percentage point and each distance by .005 mm with assignments fixed. For n=10, centering is a contraction, so the perturbation norm for a centered vector with component errors at most e is at most sqrt(10) e. Its direction can rotate by at most asin(sqrt(10) e / (3 sampleSD)) when the ratio is below one. Add these bounds for distance and gain, using e=.005 and e=2 respectively. Apply cosine to the resulting clipped angular interval. This is a deterministic scenario, not sampling uncertainty or a guarantee of digitization accuracy. A symbol swap, especially in the crowded high-score regions, can exceed these allowances. The printed gains for CNC, quiet and vowels lie outside this narrow scenario. Noise overlaps.

The noise recognition mean at ten is about 26.93% by the markers and 26.97% by the bar midpoint, below the printed 28%. Other graph-based means and bar midpoints agree to within about 0.15 point of one another in this pass. Differences between printed and plotted scales and rounding should be checked before treating a reconstructed paired test as a replication.
