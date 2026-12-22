# Reproducing the release

Use a fresh checkout of tag v1.0.0 on Linux x86-64. The [dependency pins](requirements.txt) record the analysis environment, including plotting and supporting packages. Use CPython 3.14.4 without optimization. Run from the repository root.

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

## Additional audit paths

- [Numerical transcript](verification/numeric.log) · [Rejected mutations](verification/negative.log) · [Model search](verification/model_search.txt) · [Model check](verification/models.txt)
- Run `python -B scripts/model_search.py --search` for exploratory optimization. The frozen moment certificates, independently checked under other algorithms, determine feasibility. Tiny optimizer differences are immaterial to those certificates.
- [Source ledgers](DATA.md) are inputs. Article access is not required for offline arithmetic. To audit extraction, inspect the source independently. Historical metadata checks are documented as queries and response hashes. The protocol checksum records a local sequence without a trusted time service.
- The negative suite changes single fields across two ledgers, assumptions, rounding, covariance, a result file, graph inputs, graphic bytes and an integrity record. Its rejection criterion differs from the Lean changed-application controls. Tests detect specified corruptions, without establishing complete tamper resistance.
