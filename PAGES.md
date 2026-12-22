# Paginated source check

The journal PDF of [Berg et al. (2021)](https://doi.org/10.1121/10.0004244) was obtained after the indexed-text extraction. I inspected the twelve rendered pages and checked the two-column text against the 160 source A entries. The [page ledger](data/pages.csv) gives detailed locators for the now paginated [source table](data/source_A.csv). **No numeric transcription change was required.** Agreement with the printed document establishes what appeared in print. It leaves the original statistical and measurement questions open.

Join on `id` to `data/source_A.csv`. The `page` column gives the journal page of the primary numeric or textual evidence. The one-based PDF index equals that page minus 2751. Import the two page fields as text to preserve ranges. Table and figure pages are journal numbers. A blank secondary locator means none was used. The hash of the reviewed PDF (SHA-256) is `8486356876bf9757a8603696b0fd33a94b64a31db7f5b545cbfbecaca947a197`. The historical v1.0.0 source A hash before the page and note update was `22ff83a96313d8f4ed3afe86ad6e1c2b37d70c44058ebec7bcf37658f7cac16c`.

| Status | Entries | Evidence checked |
|---|---:|---|
| printed | 93 | Numeric or verbal statement, heading or summary row. Figure links for means identify the related panel. |
| printed_and_table | 34 | Fourteen effect rows checked in prose and Table II, plus twenty pairwise results with directions in the table and probabilities or bounds in prose. |
| printed_and_figure_label | 7 | All seven level correlations agree with the printed r and p annotations in Fig. 4. |
| collective_statement | 22 | Remaining contrasts covered jointly by a nonsignificance statement. Individual probabilities remain unavailable. |
| recounted | 4 | Aggregate tallies independently checked across the ten rows of Table I. |

## What pagination clarified

- **2752–2754.** The initial abstract distinguishes group results from individual changes. The 2019 CIS comparison cited in the introduction appears on 2753, right. The two hypothesized performance patterns span 2754, left to right. They do not define equivalence margins. Section II.A gives the cohort and array specifications in the right column.
- **2755–2756.** The Table I recount confirms three STANDARD and seven FLEX28 rows, versus three and eight in the prose. Five clinical maps had eleven available sites. The other five had twelve. Fig. 1 illustrates nominal maps. The four-site template includes positions omitted from the eight-site template, so the sequence is not fully nested. A constant overall input range coexists with changes in band boundaries. Individual programming logs would be needed to verify actual delivery.
- **2756–2758.** Section III separates the clinical FS4 comparison from statistical testing and describes eleven or twelve clinical channels. The captions to Figs. 2 and 3 simplify that reference to twelve. Table II on 2757 repeats the reported degrees and F values, and its caption mentions the corrected model. The quiet sentence SQ comparison A054 starts at the bottom right of 2757 and its p value appears at the top of the left text column on 2758, below Fig. 3.
- **2758–2759.** The SQ scale in II.B and the Fig. 3 axis labels specify 1 through 10. The plots extend to zero, with response symbols at zero in panels b and c. Thus A074, the printed mean 0.6, has supporting graphical evidence for values below the stated floor. This does not resolve the intended coding, validity of zeros or handling of missing responses. The first gain correlation A015 spans the page break. Fig. 4 displays level correlations only. No person-level trajectories or coordinates were transcribed into this supplement.
- **2760–2761.** The inconsistent quiet SQ wording occurs in IV.A on 2760. The nine-of-ten statement is the third summary bullet on 2761. Counts of directional changes and thresholded improvements have different definitions. The summary does not provide a participant-level overlap matrix.
- **2762–2763.** The closing pages contain acknowledgments and references, including the 2019 perimodiolar paper and the 2017 Zhou paper. No additional numerical study results, statistical appendix or explicit data availability statement were found in these twelve pages.

The page check used the rendered symbols for the noise level, SEM notation, effect sizes and improvement threshold. Plain-text PDF extraction can misread those glyphs. This supplement supplies locators and aggregate checks only. It contains no source document, page images or participant records.
