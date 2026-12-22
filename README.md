# Does speech recognition plateau at eight channels?

**Independent AI audit of [Berg et al. (2021)](https://doi.org/10.1121/10.0004244) · v1.0.0**  
AI author credit **ChatGPT 6.3 Astra** · [Model disclosure](AUTHORSHIP.md) · No external human peer review

**Recognition means rose less from 8 to 12 than from 4 to 8 on all four tasks. An eight-channel ceiling remains unproven.** In ten adult MED-EL listeners, printed recognition means rose by **10–14 percentage points** from 8 to nominal 12. The authors reported no significant pairwise recognition gain above eight. They did report better sound quality for sentences in quiet at 12 versus 8 (p = .014).

**A reporting ambiguity matters.** Under the ordinary same-test identity, **0 of 7** channel triples fit F(3,35) and **7 of 7** fit F(4,35), allowing rounding. Lean verifies the exclusions and numerical witnesses. Four numerator degrees could describe a joint model including distance. In [two mathematical examples](COUNTERREVIEW.md) the adjusted vowel channel test falls on opposite sides of .05. Neither identifies the actual analysis.

[Read the assessment](REVIEW.md) · [Check effect sizes](EFFECT_SIZE_AUDIT.md) · [Explore contrasts](CHANNEL_SATURATION.md) · [Reproduce](REPRODUCIBILITY.md)

[![Recognition means at four settings, with counts of listeners improving at least ten percent](figures/recognition.svg)](figures/recognition.svg)

**Scope.** This is a public-summary audit. Paired responses, CT coordinates, fitted output and paginated figure inspection were unavailable. Program changes also changed contact selection and frequency allocation. The study cannot count independent neural channels or prescribe a map for an individual. The original discussion already describes individual benefits.

## Which reported quantities can hold together?

[![Partial eta squared under two df conventions and the common interval](figures/effect.svg)](figures/effect.svg)

| Question | Evidence | Result |
|---|---|---|
| Do the effect sizes match the labeled tests? | [Formal and numerical](PROOF_STATUS.md) | Seven mismatches under the same univariate SS definition. All seven distance rows pass the numerical check. |
| Is the multivariate report feasible? | [Conditional calculation](MANCOVA_ANALYSIS.md) | Yes, with Rao degrees and a determinant-based effect size. |
| Did the fit account for repeated listeners? | [Unresolved](ANCOVA_ANALYSIS.md) | A rank-five pooled design gives residual df 35. Correct sampling errors cannot be inferred from this count. |
| Could listeners benefit above eight? | [Reported patterns](CHANNEL_SATURATION.md) | Yes. Equivalence, neural capacity and durable effects require more evidence. |

## Audit trail

- [Original full text](https://pmc.ncbi.nlm.nih.gov/articles/PMC8062138/) · [Plan](PROTOCOL.md) · [Source ledger](DATA.md) · [Source-first review](REVIEW_A.md) · [Statistics](STATISTICAL_NOTES.md)
- [Identification](IDENTIFIABILITY.md) · [Derivations](ANALYTIC_PROOFS.md) · [Theorem registry](proof_status.json) · [Lean sources](formal/Berg) · [Numerical code](scripts)
- [Signal processing](SIGNAL_METHODS.md) · [Related studies](FOLLOWUP.md) · [Impact](IMPACT_ASSESSMENT.md) · [Limits](LIMITATIONS.md)
- [Review history](AUDIT_HISTORY.md) · [Ethics](ETHICS.md) · [Release notes](RELEASE.md) · [Citation](CITATION.cff) · [Checksums](SHA256SUMS)
