# Source access and data definitions

[Berg et al.](https://doi.org/10.1121/10.0004244), *JASA* 149, 2752–2763, April 2021. [PMC8062138](https://pmc.ncbi.nlm.nih.gov/articles/PMC8062138/) · [PMID 33940865](https://pubmed.ncbi.nlm.nih.gov/33940865/) · [Crossref record](https://api.crossref.org/works/10.1121/10.0004244). Access review on 22 December 2026.

## What was actually inspected?

| Resource | Evidence of existence | Access and inspection |
|---|---|---|
| Article | Metadata, indexed text and [journal pages](PAGES.md) | An ordinary PMC browser download after v1.0.0 yielded the full journal PDF. Earlier direct attempts encountered a challenge or errors. |
| Paginated article | Twelve pages 2752–2763 | All pages rendered, two tables, four figures, methods, notes, acknowledgments and references inspected. No embedded attachments. [160 locators](data/pages.csv) connect the text pass to journal pages. |
| Figures 1–4 | Templates, recognition, SQ and distance | The [figure review](FIGURE_AUDIT.md) covers templates, marginal bars, paired traces, a separate line fit and scatter geometry. No source image or individual scores released. |
| Participants | Table I describes ten listeners | Public table reviewed for aggregate arithmetic. No personal rows or cross-study matching by demographics released. |
| Paired scores and trials | Per-task group means and change summaries | No authenticated listener-by-condition file, item responses or trial order located or downloaded. No data file opened. |
| Electrode and CT inputs | Aggregate distance, insertion and activation descriptions | No complete map-by-contact measurements, image volumes, coordinates or individual program exports obtained. |
| Analysis and protocol | Methods, IRB statement and reported results | No stand-alone protocol, preregistration, model syntax, native output, code, full covariance, adjustment-family log or public analysis archive identified. |
| Supplements and corrections | Europe PMC flags hasPDF Y, hasSuppl N and hasData N. Crossref relations empty in snapshot. | No linked supplement, correction or direct independent rerun found in the reviewed records. Absence in these indexes cannot exclude other versions. |

[Metadata requests](data/probes.csv) include the exact query URL, result, inspection and SHA-256 of the returned metadata. The DOI was queried at Zenodo, Dryad, Figshare, DataCite, GitHub and ClinicalTrials.gov. OSF used a title filter. A first Zenodo request failed, then a quoted DOI query returned zero. Searches also used the title, authors, DOI, correction, preregistration, protocol and replication terms, and repository domains including Vanderbilt institutional pages. No author-hosted downloadable raw dataset was identified. A repository title query cannot index every file or private record. Response digests identify transient search snapshots, not an expectation of future byte equality. No access controls were bypassed or authors contacted.

All 38 [reference metadata rows](data/references.csv) were compared with [Europe PMC references](https://www.ebi.ac.uk/europepmc/webservices/rest/MED/33940865/references?pageSize=100&format=json) by nearest normalized title, yielding 38 distinct matches. Similarity is a lookup aid. The [14 citing records](data/citing.csv) are a title screen in one index, including any forward issue dates as indexed. Detailed review was targeted to [the requested comparisons](FOLLOWUP.md), without claiming full-text review of every citation.

## Data dictionary

- [Pass A](data/source_A.csv) gives 160 keyed records. The page field now gives the journal page or a page range. This is the same source-first transcription with page and cross-reference annotations added. Sections, tables, row names, conditions and figure associations locate the reported tokens. A precision step implies half that step for nearest rounding, except exact counts and inequalities. Measurement uncertainty remains unknown where the source supplies no numeric value. The mean row key may name the test scale, so use the unit column for displayed means.
- [Pass B](data/source_B.csv) is a compact coordinator transcription of sections III.A–E and Table II. For the same DOI, fields F,p,eta refer to channels (3,35), suffix m denotes distance (1,35), m followed by digits denotes a mean, a and b in post hoc keys denote 10 and 12, r12/pr12 are level correlations and p, rg/prg are change correlations and p. Empty comparison p means a reported non-rejection. The joint line is independently entered in [audit.py](scripts/audit.py). Pass A provided its schema, and the coordinator already knew the screening hypothesis. Agreement is a transcription check with shared evidence.
- [Table I arithmetic](data/table_I_checks.csv) uses the ten printed rows, without reproducing them. The mean angle of 516.5 versus 516 may reflect ties or input rounding. Individual rows include rounded quantities. Minimum and maximum are separate column summaries, not linked records.
- [Earlier terms](data/earlier.csv) use indexed and locally available PMC article text. [Comparison arms](data/comparison.csv) retain the original units. These data are contextual.
- Results are calculated. Files with the models prefix contain explicit hypothetical moment checks or conditional bounds. No participant observations were synthesized. Tail bounds use decimal scientific notation. Slash-separated values are exact fractions. Bracketed numbers in model files are Arb enclosures. The margin grid uses hypothetical SDs.

## New graphical inputs and acquisition boundary

The journal PDF SHA-256 is `8486356876bf9757a8603696b0fd33a94b64a31db7f5b545cbfbecaca947a197`. Earlier index and access attempts are historical evidence. The PDF is an article, not the statistical dataset. Page ranges use one-based PDF page = journal page − 2751.

| Inputs to the offline check | How obtained and what they support |
|---|---|
| [Page evidence](data/pages.csv) | Detailed locations keyed to [source A](data/source_A.csv). The optional PDF pass also reads Table II directly and checks Table I counts and distance sums. |
| [Bar coordinates](data/bar_coordinates.csv), [scatter moments](data/scatter_moments.csv) | Extracted by [pdf_figures.py](scripts/pdf_figures.py) using a supplied local copy. Pixel y increases down the page. Vector moments have the same sign convention. Dotted references and [nominal templates](results/templates.csv) are manual reads. |
| [Paired moments](data/paired_moments.csv), [distance cross-products](data/distance_moments.csv) | Sums, squared sums and cross-products of visual reads, with distance in mm. These support aggregate covariance and correlation calculations. [Clipping checks](data/edge_checks.csv) record sensitivity to points slightly outside the plotting axis. |
| [Second reading](data/alt-paired.csv) and [new source-first pass](data/reader) | Separate estimates. The five reader files contain threshold counts and bounds, change summaries and distance checks. They are acquisition inputs derived from private visual readings, not authenticated observations. See [scope](RECOGNITION_RECHECK.md). |
| [Line fit and SQ scatter pass](data/sq_strokes.csv) | Twelve aggregate means and three additional scatter estimates, read by [an independent detector](scripts/sq_strokes.py) with no access to the original cap positions during fitting. |

Read [the methods](PAIRED.md) before combining numerical fields. The offline verifier recalculates the 30 result tables and six SVGs or checks them against regenerated values. Extra decimal places identify calculations rather than measurement precision. The PDF pass directly repeats the automated extraction. Transcription decisions and raw records are outside the reproducibility guarantee.
