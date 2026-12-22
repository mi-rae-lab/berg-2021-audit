# Vowel error bars and the sound quality scale

Independent image pass on the journal PDF of [Berg et al. (2021)](https://doi.org/10.1121/10.0004244), pp. 2757–2758. Entries are **graph estimates**, in nominal channel order. They come from the midpoint and half-length of the aggregate error bars. Both captions specify one SEM. No individual trajectories enter the calculation.

| Quantity | 4 | 8 | 10 | 12 |
|---|---:|---:|---:|---:|
| Fig. 2d vowel mean, % | 23.44 | 37.45 | 42.58 | 46.94 |
| Fig. 2d vowel SEM, percentage points | 7.99 | 8.71 | 6.90 | 7.94 |
| Fig. 3c noise SQ mean, scale units | 0.49 | 2.64 | 2.74 | 3.14 |
| Section III.C printed noise SQ means | 0.6 | 2.7 | 2.9 | 3.4 |

## The vowel bars pass a necessary condition

Suppose ten observations per setting, untransformed percentages, ordinary sample SEM, a four-df corrected-model F of M and a conditional distance F of C with 35 error df. With m the four means and V the residual mean square, between-condition SS is (4M−C)V = 10 sum(m−average(m))². Within-condition SS is (35+C)V = 90 sum(SEM²). Thus the required root mean square of the four SEMs is

    sqrt((35+C) sum(m−average(m))² / (36(4M−C))).

The figure gives **7.91 points**. At M = 4.07 and C = 10.06 the required value is **7.93** using the graph midpoints, which round to all four printed means. Rescaling each bar about its midpoint by the ratio of required to estimated RMS moves no cap more than 0.104 pixel. At the printed mean centers the prediction is 8.16, with a 7.78–8.55 range allowing rounding of means and both F values. Allowing each cap and each calibration tick one pixel of movement gives an RMS range of 7.67–8.16, or 7.43–8.40 at two pixels. These are graphical sensitivity ranges, not confidence intervals. This scalar constraint is feasible. It does not validate the rest of a joint model, the original analysis or a three-df channel label.

## The SQ discrepancy extends beyond a zero tick

Fig. 3b and 3c show response symbols at zero despite the stated 1–10 scale. In 3c the first mean is below one in both the text and the graph. Zero coding, a different lower anchor or a plotting or reporting issue remain possible. A literal mean of scores all at least one cannot be 0.6.

The final noise SQ midpoint also deserves checking. The 12-channel mean in Fig. 3c is about 3.14 against 3.4 in the text. Even allowing three pixels per cap and calibration tick gives at most 0.147 scale units of displacement, insufficient to reach the 3.35 lower rounding boundary. The 10-channel difference survives a two-pixel allowance but not three pixels. The first difference is sensitive to two pixels and the second to one. This comparison assumes symmetric bars, a linear axis and the same raw scoring in text and figure.

## Reproduction

Run `python -B scripts/diagnostic.py /path/to/journal.pdf` with Pillow and Poppler's `pdfimages` (tested with 26.01.0). The [script](scripts/diagnostic.py) uses manually selected aggregate bar neighborhoods, detects horizontal strokes by dark-pixel counts and calibrates the end ticks. Coordinates count from the upper left of the embedded images on PDF pages 6 and 7. The script uses temporary local files. No source image is distributed. PDF SHA-256 was `8486356876bf9757a8603696b0fd33a94b64a31db7f5b545cbfbecaca947a197`.
