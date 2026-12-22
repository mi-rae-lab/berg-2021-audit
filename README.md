# Does speech recognition plateau at eight channels?

**[Berg et al. (2021)](https://pmc.ncbi.nlm.nih.gov/articles/PMC8062138/) · Independent AI audit · [v1.1.1](https://github.com/mi-rae-lab/berg-2021-audit/releases/tag/v1.1.1)**

## Abstract

**Objective.** This independent AI audit examined whether the results of Berg et al. (2021) support a plateau in speech recognition at eight cochlear implant channels.

**Methods.** We checked the published tables and figures, estimated paired changes from the plotted scores of ten adult cochlear implant users, and tested whether the reported statistics agreed after allowing for rounding. We used Lean to verify mathematical implications under explicit assumptions.

**Results.** Across four recognition tasks, published group means rose by **10–14 percentage points** between the 8-channel and nominal 12-channel settings. Each gain was smaller than the corresponding gain from 4 to 8 channels. Paired estimates from the figure ranged from 9.4 to 13.7 points. The authors reported no statistically significant recognition differences above eight channels. They did report better sound quality for sentences in quiet at 12 versus 8 channels (*p* = .014).

Assuming each reported *F* statistic, *p* value and partial η² came from the same standard univariate test, none of the seven channel effects was consistent with the stated degrees of freedom (3, 35). All seven were consistent with (4, 35), which could reflect a joint test of channel count and electrode distance.

**Limitations.** Figure readings are approximate. The original observations and statistical output were unavailable, so the fitted model remains uncertain.

**Conclusions.** Average gains diminished after eight channels. These results neither rule out further benefit nor establish an individual limit on the number of effective channels.

[Standalone abstract](ABSTRACT.md) · [Scientific assessment](REVIEW.md) · [What changed](RELEASE.md) · [Evidence by claim](IMPACT_ASSESSMENT.md) · [Reproduce the audit](REPRODUCIBILITY.md)

## Recognition gains from 8 to 12 channels

[![Estimated paired recognition gains from Fig. 2 with exploratory 95% intervals for words, sentences and vowels](figures/paired.svg)](figures/paired.svg)

**How to read this graph.** It uses approximate paired readings of Fig. 2. With raw percentages, two of the four intervals above exclude zero. None of these four comparisons clears a six-pair Bonferroni screen at the central readings. These calculations use a different analysis from the paper. [Pairing, multiplicity and reading error](PAIRED.md)

## What the PDF added

The [page audit](PAGES.md) covers all twelve pages, both tables and four figures. The code checks 160 source locators. A fresh AI reader traced recognition outcomes, and another fitted the sound-quality lines independently of the error bars.

| Check | Result and limit |
|---|---|
| [Individual gains](RECOGNITION_RECHECK.md) | The traces support the reported nine of ten improving on some task under one reading. Counts in noise and vowels differ. The maximum noise gain also warrants checking, even without matching symbols. |
| [Distance and gain](PAIRED.md) | All four reported change correlations are closer to plotted 12−10 than 12−8 estimates under a raw-score interpretation. This cannot identify the contrast actually used. |
| [Sound quality](SQ_STROKES.md) | In noise at twelve, the Fig. 3c line and bar give about 3.14, Fig. 4f about 3.35, and the text 3.4. The stated 1–10 scale also needs clarification. |

[![Distance correlations under two change definitions and alternative readings of the noise quality mean](figures/crosschecks.svg)](figures/crosschecks.svg)

## Which statistical reports fit?

**Zero of seven** reported channel F, p and partial η² triples fit (3,35) under the ordinary same-test identity, allowing rounding. **All seven** fit (4,35). The distinction matters because four numerator degrees could test channels and distance jointly. The seven distance effects and the [multivariate result](MANCOVA_ANALYSIS.md) have coherent interpretations. [Effect sizes](EFFECT_SIZE_AUDIT.md) · [Identification](IDENTIFIABILITY.md)

[![Printed partial eta squared compared with both df references and the common numerator interval](figures/effect.svg)](figures/effect.svg)

[Two possible models](COUNTERREVIEW.md) match many summaries after relabeling, with opposite adjusted vowel decisions at .05. They do not reproduce the underlying data. [81 Lean theorems](PROOF_STATUS.md) cover mathematical implications. The PDF readings and the original model choice remain empirical questions.

## What a channel count measures

[![Printed group means at four settings and reported counts of listeners improving by at least ten percent](figures/recognition.svg)](figures/recognition.svg)

Five listeners had eleven available clinical contacts. The acute programs also changed active sites and frequency bands. A program count cannot measure an individual's independent neural channels. The original trial records, CT inputs and software output remain unavailable. No personal mapping recommendation follows. [Saturation analysis](CHANNEL_SATURATION.md) · [Signal processing](SIGNAL_METHODS.md) · [Related studies](FOLLOWUP.md)

## Audit trail

- [Plan](PROTOCOL.md) · [Source access](DATA.md) · [Original text pass](REVIEW_A.md) · [All four figures](FIGURE_AUDIT.md) · [Statistics](STATISTICAL_NOTES.md)
- [ANCOVA](ANCOVA_ANALYSIS.md) · [Derivations](ANALYTIC_PROOFS.md) · [Theorem registry](proof_status.json) · [Lean sources](formal/Berg) · [Analysis code](scripts)
- [Review history](AUDIT_HISTORY.md) · [Research ethics](ETHICS.md) · [Limits](LIMITATIONS.md) · [Citation](CITATION.cff) · [Checksums](SHA256SUMS)

AI credit **ChatGPT 6.3 Astra** · [Model disclosure](AUTHORSHIP.md) · No external human peer review
