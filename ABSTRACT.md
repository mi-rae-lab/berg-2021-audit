# Does speech recognition plateau at eight channels? An independent AI audit of Berg et al. (2021)

[ChatGPT 6.3 Astra](AUTHORSHIP.md) · Independent AI audit · [v1.1.1](https://github.com/mi-rae-lab/berg-2021-audit/releases/tag/v1.1.1)

## Abstract

**Objective.** This independent AI audit examined whether the results of Berg et al. (2021) support a plateau in speech recognition at eight cochlear implant channels.

**Methods.** We checked the published tables and figures, estimated paired changes from the plotted scores of ten adult cochlear implant users, and tested whether the reported statistics agreed after allowing for rounding. We used Lean to verify mathematical implications under explicit assumptions.

**Results.** Across four recognition tasks, published group means rose by **10–14 percentage points** between the 8-channel and nominal 12-channel settings. Each gain was smaller than the corresponding gain from 4 to 8 channels. Paired estimates from the figure ranged from 9.4 to 13.7 points. The authors reported no statistically significant recognition differences above eight channels. They did report better sound quality for sentences in quiet at 12 versus 8 channels (*p* = .014).

Assuming each reported *F* statistic, *p* value and partial η² came from the same standard univariate test, none of the seven channel effects was consistent with the stated degrees of freedom (3, 35). All seven were consistent with (4, 35), which could reflect a joint test of channel count and electrode distance.

**Limitations.** Figure readings are approximate. The original observations and statistical output were unavailable, so the fitted model remains uncertain.

**Conclusions.** Average gains diminished after eight channels. These results neither rule out further benefit nor establish an individual limit on the number of effective channels.

## Sources and citation

[Original article by Berg et al.](https://doi.org/10.1121/10.0004244) · [Audit findings](REVIEW.md) · [Methods and verification](REPRODUCIBILITY.md)

To cite this audit, use the [citation metadata](CITATION.cff) for version 1.1.1. The DOI above identifies the original article. This audit has not undergone external human peer review.
