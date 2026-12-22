# What the proofs establish

**Formally Verified** applies to the Lean propositions under their stated premises. Matching the premises to the published study is a separate, fallible step. No proof infers a listener's performance, the original software settings or a physiological ceiling.

The [machine-readable index](proof_status.json) contains 81 named theorem roots, with file and line, statement including hypotheses, type as printed from the compiled term, direct constants from its type and value, transitive axioms and link to a claim in [Berg et al.](https://doi.org/10.1121/10.0004244). Every listed root uses only the three standard axioms `propext`, `Classical.choice` and `Quot.sound`. [Inventory.lean](formal/Inventory.lean) compares the expected names with the compiled public theorem names directly under `Berg`. Definitions, compiler-generated auxiliary names and imported lemmas are excluded from the count. The kernel export includes the dependency closure.

## Reading the claims

| Module | Main result | Scope boundary |
|---|---|---|
| [Effect](formal/Berg/Effect.lean) | `ss_identity`, `df_identity` and `inverse_df` connect positive sums of squares, mean squares, partial η² and df. `interval_iff` constructs a witness and proves necessity. The seven interval theorems give exact ranges for the ratio m/n of numerator to error df. | One univariate hypothesis and its own error term. Real-valued closed rounding boxes, including both ties. |
| [Effect](formal/Berg/Effect.lean) | Each decision excludes 3/35 even with both ties, and exhibits a strictly interior witness for 4/35. The intersection is [1000/8751, 4200/36613]. With n = 35 the sole positive integer m is 4. All scaled pairs (4k,35k) pass this ratio test. | The quiet sound-quality center 14.58 alone misses .625. The hidden F witness 14.584 is admissible, not observed. The ratio result alone cannot identify both df. |
| [Law](formal/Berg/Law.lean) | `law_three` and `law_four` prove the entire `reference` predicate for the two transformed kernels. It includes positive density on x > 0, integral one, CDF and upper-tail integrals, continuity, strict decrease and a unique nonnegative quantile at each tail level in (0,1). | The coordinate is u = √(35/(35+mx)). The density is the normalized kernel at u times the absolute Jacobian. Identification with the textbook central F law uses the change of variables explained in the [analytic notes](ANALYTIC_PROOFS.md). No derivation of the sampling law from the experiment. |
| [Tail](formal/Berg/Tail.lean) | For (4,35), the seven `joint…` roots use the same F witness for the effect and tail. Each survival bracket has width 10⁻²⁴. `criticalFive` places the .05 critical value strictly between 2.6414651861285 and 2.6414651861286. | Numerical width is for each specified input. It does not reduce the unknown rounding uncertainty in the paper. |
| [Three](formal/Berg/Three.lean) | `vowelPExcluded` proves the (3,35) tail exceeds .0085 throughout [4.065,4.075]. The numerator integral has a polynomial lower bound and the normalizing integral an upper bound. | This one-sided separation is sufficient for exclusion. No 10⁻²⁰ Lean enclosure for this law, and no other numerical critical brackets in Lean. |
| [Identification](formal/Berg/Identification.lean) | The common ratio forces 8m < n < 9m. `envelope_bound` bounds the Chernoff base throughout the vowel rounding interval. `unique_integer_reference` adds a lower bound of .0075 for the vowel tail and a **conditional** tail inequality to force (4,35) among all positive integer pairs. | The input inequality p² ≤ [x / ((x+t)/(1+t))^(1+t)]^m, with t = n/m, is an explicit hypothesis. The probability argument via independent chi-squares and their moment-generating functions is analytic. Lean verifies the implication, including reduction to m < 8 and the remaining integer cases. |
| [Wilks](formal/Berg/Wilks.lean) | For F in [2.775,2.785] the specified Rao transformation yields Λ in (.215,.225) and 1 − Λ^(1/3) in (.395,.405). In contrast, 21F/(21F+n) exceeds .405 even allowing n in [83.5,84.5]. | Conditional on the formulas and design in the [multivariate analysis](MANCOVA_ANALYSIS.md). Multivariate p, sampling assumptions and actual software behavior are outside this proof. |
| [Design](formal/Berg/Design.lean) | A complete ten-by-four design has pooled rank 5 with within-map variation of the covariate, blocked rank 13, and adjusted blocked rank 14 if a listener-by-map covariate contrast is nonzero. The residual dimensions then are 35, 27 and 26. | The proofs use actual column spans. The variation hypotheses need data. Dimension arithmetic alone cannot validate an F reference. |
| [Design](formal/Berg/Design.lean) | `scatter_psd` proves nonnegative projected sums of squares. `paired_variance` identifies the cross-product needed for a difference variance with centered inputs. `heterogeneity` gives a zero-mean change vector with a positive component. `separate_equivalence` shows a symmetric interval covering zero cannot fit strictly inside symmetric margins no wider than its radius. | Algebraic counterexamples and necessary conditions only. No patient-level reconstruction or selected clinical margin. |

### Nine additional roots in v1.1.0

[Figures.lean](formal/Berg/Figures.lean) adds three groups of implications while retaining the previous 72 theorem records.

- `bar_reading_iff`, `noise_twelve_radius` and `noise_four_radius` establish exact individual-bar reachability. For Fig. 3c, reaching the closed display interval of 3.4 at nominal twelve needs a radius of at least 1753/400 pixels. Reaching the stated scale at four needs at least 209/20. Four means sharing a pair of ticks require a [separate exact computational check](results/shared_axis.csv).
- `trace_variance`, `trace_gain_moments`, `trace_sd_bounds` and `trace_error_bounds` verify the centered variance identity, the gain mean and variance from aggregate sums, the SD bounds and displacement limits for ten observations. These formulas do not assert that markers have been assigned correctly or that a t reference is appropriate.
- `forced_gain` and `forced_gain_threshold` show that five scores at or below 9.5 and six at or above 35.5 force at least one gain of at least 26 for every matching within ten. The inputs are conditional readings of Fig. 2c. Comparing to A145 assumes absolute point gains and nearest-point display.

[The cross-check](formal/check.py) also tests the bar conversions, A145 threshold, positive definiteness of four aggregate Gram matrices and twelve paired summaries with exact fractions. These extra tests are computational checks.

The analytic notes and numerical outputs cover additional tests. Formal coverage does not extend to all post hoc tests, multiple-comparison procedures, fitted covariance structures, clinical judgments or source transcription.

## Rechecking

From the repository root with CPython 3.14.4 and assertions enabled, run

```bash
python3 -B formal/check.py
(cd formal && python3 -B verify.py)
```

The first command checks the archived evidence and regenerates the matched mutation inputs. It connects [source B](data/source_B.csv) to the seven Lean F, p and η² specifications and independently checks the rational squared survival certificates. The second performs two fresh project builds using the toolchain selected in [lean-toolchain](formal/lean-toolchain) and the pinned [Git package manifest](formal/lake-manifest.json). It requires the official Linux Lean release with all six checkers on the same toolchain, and access to the pinned packages. For a local cache matching the recorded setup use

```bash
python3 -B formal/verify.py --cache /absolute/path/to/cache --out /absolute/path/to/new-builds
```

The optional output directory must be new. Omit it to use automatic temporary directories. The cache contains `lean-4.37.1-linux`, `mathlib4-4.37.1` and `packages/<name>` for all eight transitive dependencies. [Offline Lake manifest](formal/offline/lake-manifest.json) specifies the path substitutions. The [environment record](formal/verification/environment.json) contains expected Git revisions, nine executable hashes, the recorded Python build and a digest over the sorted source-file manifest. Python build hashes can be vendor-specific. The script enforces Python implementation and version, the Lean commit and binary hashes, and the offline source digest in cache mode. The maintainer-only `--record` option regenerates evidence. Normal checks leave published files untouched.

Both recorded builds used the offline setup and separate project directories on one machine. They shared the source snapshot, operating system, toolchain, package sources and compiled dependency cache. The [agreement file](formal/verification/agreement.json) records identical SHA-256 values across the two runs for the exports, inventories, root lists, registries and controls. It excludes runtime-dependent logs. Shared code, common premises and checker implementations limit independence.

[Build A](formal/verification/build-A.log) and [build B](formal/verification/build-B.log) show strict elaboration, module replay, and six successful checker invocations on each full export. The checkers are leanchecker, leanchecker-paranoid, lean4lean, nanoda_bin, con-ron and con-leche. The default and paranoid programs both report the Lean kernel. Checker-specific declaration counts include library dependencies and may differ. The [mutation program](formal/mutations.py) verifies 58 unchanged applications, then requires one type mismatch per changed application and nonzero process exit. It tests reuse of the same proof after a changed statement. Rejection by type mismatch alone does not establish the negation of an arbitrary edited proposition.
