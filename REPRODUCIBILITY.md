# Reproducing the release

Use a fresh checkout of tag v1.1.1 on Linux x86-64. The [dependency pins](requirements.txt) record the analysis environment, including plotting and supporting packages. Use CPython 3.14.4 without optimization. Run from the repository root.

```bash
sha256sum -c --quiet SHA256SUMS
python3 -VV
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements.txt
python -B verify.py
```

The default check verifies the recorded manifest, pinned versions and local links. It runs two source checks, exact fractions, 300-bit Arb bounds, independent angle integration, SciPy, sensitivity calculations, two fixed moment certificates and a matrix cross-check. It regenerates outputs in a temporary directory and checks the archived Lean registry, certificates and logs. The manifest excludes itself. It does not authenticate an untrusted download without a separate trusted reference. Output bytes may vary with operating system, graphics stack or numerical libraries. The release test requires exact matches. It never replaces the published tables.

For the full proof replay install Lean and Mathlib v4.37.1 and the Linux checkers detailed in [proof scope](PROOF_STATUS.md), then use `python -B verify.py --full`. A cache matching the [offline manifest](formal/offline/lake-manifest.json) permits `python -B verify.py --full --cache /absolute/path/to/cache`. In online mode Lake needs the pinned Git dependencies and may compile Mathlib. The nine Lean binaries must have the recorded hashes. Each full run creates two clean project directories, elaborates the imports, tests mutations, verifies theorem and axiom lists, replays both exports with six checkers and compares them. See [environment](formal/verification/environment.json) and [agreement](formal/verification/agreement.json).

Use `Rscript --vanilla scripts/reference.R` with R 4.5.2 or append `--r` to the Python command. The recorded R pass ran the Ubuntu r-base-core 4.5.2-1ubuntu2 binary from a local extraction, with the package's own Renviron and stats library. The deb SHA-256 was df99ab5948f6cf56dab735d882ff980c10e3c731581b48eb6cd8da4808fc80b9. [Binary hashes](verification/R.sha256) · [Results](verification/R.txt). The R pass checks central F tails and quantiles and uses both noncentral t tails for power. Python uses the equivalent noncentral F for power. A preliminary SciPy noncentral t calculation returned NaN far out in a tail and was replaced before reporting results.

The R script also computes twelve paired summaries and twelve distance associations directly from archived sums and cross-products, then compares seven scatterplot probabilities via Student's t reference. The published R transcript includes these additions.

## Integrated figure workflow

The ordinary offline run validates all 160 page joins, templates, the raster and vector summaries, the paired, distance and responder checks, shared-axis certificates and the two additional plots. The [16 new negative tests](verification/graph_negative.log) run in temporary copies. They perturb a page, bar position, vector moment, paired and distance moments, second reads, a count, plot input, probability, both kinds of radius, a scatter witness, two SVGs and PDF bytes. The earlier [test suite](scripts/negative.py) remains active. The last line of the ordinary run is preceded by an explicit report on whether direct PDF checks ran.

For the PDF pass, supply a lawful copy with SHA-256 `8486356876bf9757a8603696b0fd33a94b64a31db7f5b545cbfbecaca947a197`. The article is not bundled. The tested Poppler tools are version 26.01.0. Changing the renderer, file version or vector layout may require a new extraction. Executable SHA-256 values on the test host follow.

| Program | SHA-256 |
|---|---|
| pdftotext | 4f7ead0d77e5ed9016f7af415eabf65a3a9ff20d72e51c6d1437677895f3100f |
| pdfimages | 14618bd648d82c2b8a57397b0f1d0d5d207bbc77402ec5bcc01d3536f8641ff1 |
| pdftocairo | af708b2482b84ed2a98f16a1dc9f5bd23e4604536d796fd43ef449e748420e45 |

```bash
python -B verify.py --pdf /path/to/journal.pdf
python -B verify.py --full --cache /path/to/cache --pdf /path/to/journal.pdf
```

Append `--r` when the reference Rscript is on PATH. The [acquisition log](verification/figure_checks.log) covers the PDF, paired and distance passes. The PDF option runs the [table and plot parser](scripts/pdf_figures.py), [vowel diagnostic](scripts/diagnostic.py) and separate [stroke detector](scripts/sq_strokes.py) against a private temporary extraction. It checks native coordinates and aggregates without touching source files. A successful PDF run does not automatically repeat manual symbol matching, the narrative reading or every page-level judgment.

To check one component directly from the root, use the following commands.

```bash
python -B scripts/pdf_figures.py
python -B scripts/paired.py
python -B scripts/distance.py data/source_A.csv
python -B scripts/recheck.py
python -B scripts/triangulate.py
python -B scripts/reader_checks.py
python -B scripts/check_aggregates.py
python -B scripts/shared_axis.py
python -B scripts/crossplot.py
```

Use the first command with `--pdf /path/to/journal.pdf` to repeat the table and graphic checks. The optional maintainer flags `--record` on that parser and `--write` on output generators update the corresponding data or results. Use a separate development copy for regeneration. The [independent reading helper](scripts/trace_reader.py) accepts a fresh private transcription. It is deliberately separate from aggregate-only offline verification. See [data definitions](DATA.md) and [reader assumptions](RECOGNITION_RECHECK.md).

## Additional audit paths

- [Numerical transcript](verification/numeric.log) · [Rejected mutations](verification/negative.log) · [Model search](verification/model_search.txt) · [Model check](verification/models.txt)
- Run `python -B scripts/model_search.py --search` for exploratory optimization. The frozen moment certificates, independently checked under other algorithms, determine feasibility. Tiny optimizer differences are immaterial to those certificates.
- [Source ledgers](DATA.md) are inputs. Article access is not required for offline arithmetic. To audit extraction, inspect the source independently. Historical metadata checks are documented as queries and response hashes. The protocol checksum records a local sequence without a trusted time service.
- The negative suite changes single fields across two ledgers, assumptions, rounding, covariance, a result file, graph inputs, graphic bytes and an integrity record. Its rejection criterion differs from the Lean changed-application controls. Tests detect specified corruptions, without establishing complete tamper resistance.

## Abstract and citation checks

The release review compares the six paragraphs under **Abstract** in the [README](README.md) and the [standalone abstract](ABSTRACT.md). The Markdown must match exactly. Rendering the paragraphs as plain text, separating them with a blank line and omitting the final newline must give the decoded `abstract` field of [CITATION.cff](CITATION.cff). Use UTF-8 throughout. The SHA-256 of that text is `71dc96ff1735279468bf8190d4b054476761055f62e6e111d93c1a385fa5c718`.

For the separate metadata check, parse the YAML with duplicate keys rejected and validate it against the [CFF 1.2.0 schema](https://raw.githubusercontent.com/citation-file-format/citation-file-format/1.2.0/schema.json) using JSON Schema Draft 7. Check the version, date and release URL against the published release. These publication checks are separate from the offline scientific replay. The repository manifest covers all three files.
