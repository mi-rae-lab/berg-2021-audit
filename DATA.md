# Source access and data definitions

[Berg et al.](https://doi.org/10.1121/10.0004244), *JASA* 149, 2752–2763, April 2021. [PMC8062138](https://pmc.ncbi.nlm.nih.gov/articles/PMC8062138/) · [PMID 33940865](https://pubmed.ncbi.nlm.nih.gov/33940865/) · [Crossref record](https://api.crossref.org/works/10.1121/10.0004244). Access review on 22 December 2026.

## What was actually inspected?

| Resource | Evidence of existence | Access and inspection |
|---|---|---|
| Article | DOI, PMC and Europe PMC metadata | Indexed text including abstract, I–IV, two tables, figure references, author notes and acknowledgments examined via targeted searches. Direct PMC HTML returned an access challenge. |
| Paginated article | Publisher and Europe PMC list a PDF | Publisher request returned 403. PMC and Europe PMC PDF requests did not yield PDF bytes. Open-data bucket prefix empty. Europe PMC XML attempt returned an error. No page-by-page check or image digitization. |
| Figures 1–4 | Map selection, recognition, SQ, scatterplots | Text and caption information only. No bar heights, raw scatter points, contact-frequency matrix or SEM values read from images. Footnote coverage limited to available indexed notes. |
| Participants | Table I describes ten listeners | Public table reviewed for aggregate arithmetic. No personal rows or cross-study matching by demographics released. |
| Paired scores and trials | Per-task group means and change summaries | No authenticated listener-by-condition file, item responses or trial order located or downloaded. No data file opened. |
| Electrode and CT inputs | Aggregate distance, insertion and activation descriptions | No complete map-by-contact measurements, image volumes, coordinates or individual program exports obtained. |
| Analysis and protocol | Methods, IRB statement and reported results | No stand-alone protocol, preregistration, model syntax, native output, code, full covariance, adjustment-family log or public analysis archive identified. |
| Supplements and corrections | Europe PMC flags hasPDF Y, hasSuppl N and hasData N. Crossref relations empty in snapshot. | No linked supplement, correction or direct independent rerun found in the reviewed records. Absence in these indexes cannot exclude other versions. |

[Metadata requests](data/probes.csv) include the exact query URL, result, inspection and SHA-256 of the returned metadata. The DOI was queried at Zenodo, Dryad, Figshare, DataCite, GitHub and ClinicalTrials.gov. OSF used a title filter. A first Zenodo request failed, then a quoted DOI query returned zero. Searches also used the title, authors, DOI, correction, preregistration, protocol and replication terms, and repository domains including Vanderbilt institutional pages. No author-hosted downloadable raw dataset was identified. A repository title query cannot index every file or private record. Response digests identify transient search snapshots, not an expectation of future byte equality. No access controls were bypassed or authors contacted.

All 38 [reference metadata rows](data/references.csv) were compared with [Europe PMC references](https://www.ebi.ac.uk/europepmc/webservices/rest/MED/33940865/references?pageSize=100&format=json) by nearest normalized title, yielding 38 distinct matches. Similarity is a lookup aid. The [14 citing records](data/citing.csv) are a title screen in one index, including any forward issue dates as indexed. Detailed review was targeted to [the requested comparisons](FOLLOWUP.md), without claiming full-text review of every citation.

## Data dictionary

- [Pass A](data/source_A.csv) gives 160 keyed records. The page field is deliberately empty. Sections, tables, row names, conditions and figure associations locate the reported tokens. A precision step implies half that step for nearest rounding, except exact counts and inequalities. Measurement uncertainty remains unknown where the source supplies no numeric value. The mean row key may name the test scale, so use the unit column for displayed means.
- [Pass B](data/source_B.csv) is a compact coordinator transcription of sections III.A–E and Table II. For the same DOI, fields F,p,eta refer to channels (3,35), suffix m denotes distance (1,35), m followed by digits denotes a mean, a and b in post hoc keys denote 10 and 12, r12/pr12 are level correlations and p, rg/prg are change correlations and p. Empty comparison p means a reported non-rejection. The joint line is independently entered in [audit.py](scripts/audit.py). Pass A provided its schema, and the coordinator already knew the screening hypothesis. Agreement is a transcription check with shared evidence.
- [Table I arithmetic](data/table_I_checks.csv) uses the ten printed rows, without reproducing them. The mean angle of 516.5 versus 516 may reflect ties or input rounding. Individual rows include rounded quantities. Minimum and maximum are separate column summaries, not linked records.
- [Earlier terms](data/earlier.csv) use indexed and locally available PMC article text. [Comparison arms](data/comparison.csv) retain the original units. These data are contextual.
- Results are calculated. Files with the models prefix contain explicit hypothetical moment checks or conditional bounds. No participant observations were synthesized. Tail bounds use decimal scientific notation. Slash-separated values are exact fractions. Bracketed numbers in model files are Arb enclosures. The margin grid uses hypothetical SDs.
