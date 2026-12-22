# How far do the channel findings travel?

**The most comparable studies support task-dependent responses to changes in the program. They do not identify a common physiological limit at eight.** None of these comparisons reruns the same MED-EL experiment with authenticated paired responses. Evidence for gains above eight, a small or uncertain average gain, and benefits from selective removal can coexist because the interventions differ.

This is a targeted comparison of ten papers, including the index report. It is not a systematic review. The [comparison ledger](data/comparison.csv) has twelve rows because two articles each report two linked experiments. It gives sample units, device and array, strategy, conditions, tests, analysis, primary-source locator, reuse and limits. Results below describe the authors’ reports. They have not been recomputed from participant records. The cross-paper comparisons are exploratory.

## Four distinct questions behind a channel count

| Intervention | Example | What the number counts |
|---|---|---|
| Restrict an acoustic vocoder | [Shannon et al., 1995, Fig. 2](https://www.cns.nyu.edu/~david/courses/perceptionGrad/Readings/Shannon-Science1995.pdf) | Envelope-modulated noise bands heard acoustically |
| Vary a sequential map | [Berg et al., 2021, II.B](https://pmc.ncbi.nlm.nih.gov/articles/PMC8062138/) | Available active sites, with frequency bands redistributed |
| Hold a maximum fixed while changing the available set | [Schvartz-Leyzac et al., 2017, Methods](https://pmc.ncbi.nlm.nih.gov/articles/PMC5641970/) | Sites eligible for selection, with eight selected per frame |
| Hold the available set fixed while changing the maximum | [Berg et al., 2019, III](https://pmc.ncbi.nlm.nih.gov/articles/PMC6435372/) | Selected spectral maxima per frame, with a change in total stimulation |

[Shannon et al. (1995)](https://pubmed.ncbi.nlm.nih.gov/7569981/) tested eight listeners with normal hearing on one to four noise bands. Envelope bandwidth mattered. Strong performance in a few bands on those materials shows which speech cues can suffice under those conditions. The experiment cannot estimate current spread or an implant user's independent stimulation sites.

[Friesen et al. (2001), II–III](https://dbspl.nl/pubs/2001_JASA.pdf) compared five acoustic listeners with ten Nucleus-22 and nine Clarion recipients. SPEAK reassigned outputs of original filters to fewer electrode pairs, increasing effective per-site rates. Clarion used a different reduction scheme. Performance depended on materials and noise. The authors described limited additional segmental gains and a marginal change from seven to ten for Nucleus words and sentences. The target study instead rebuilt frequency allocations at each count. Treating all three systems as interchangeable would suppress a major design difference.

## Cross-checking the Berg series

- **2019.** The [original experiment I, II.D–F](https://pmc.ncbi.nlm.nih.gov/articles/PMC6435372/) lists significant 16 versus 8 CIS contrasts for CNC (p = .03) and AzBio in **quiet** (p = .008). At +5 dB SNR the listed differences are 4 against 10, 16 and all-on, and all-on against 8, 10 and 16. The [2021 introduction](https://pmc.ncbi.nlm.nih.gov/articles/PMC8062138/) attributes a 16 versus 8 CIS gain to sentences in **noise**. That specific contrast is absent from the earlier noise list. The all-on condition used 16 maxima across 19–22 active sites. Experiment II did report a noise advantage with 16 versus 8 **maxima**. These are three distinct contrasts. The discrepancy warrants checking the original comparison output.
- **2020.** [Berg et al., II–IV](https://pmc.ncbi.nlm.nih.gov/articles/PMC7255811/) compared 11 straight arrays in scala tympani and seven translocated precurved arrays. The reported linear mixed model and follow-up tests generally found limited recognition gains above 8–10, with exceptions for quality judgments. A comparison with the 2019 group confounds geometry, location and cohort criteria. The 2020 limitations indicate that the noise screening criterion was introduced after two listeners had completed testing.
- **2021.** [Berg et al., Table II and III.A–D](https://pmc.ncbi.nlm.nih.gov/articles/PMC8062138/) report a single significant upper-setting comparison, 12 over 8 for quiet sentence SQ. The nominal 12 condition included clinically disabled contacts that stayed off. See the [independent check](REVIEW_A.md). The arithmetic uncertainty in the first test column must remain separate from the question of whether the post hoc contrasts were computed correctly.
- **2022.** The DOI [10.1121/10.0012163](https://pmc.ncbi.nlm.nih.gov/articles/PMC9984239/) identifies the adult Advanced Bionics Mid-Scala study. Its first experiment used 4, 8, 10, 12 and 16 channels. For vowels, 4 differed from 10, 12 and 16. A change in significance relative to four does not test 8 versus 10. The second experiment varied maxima among seven returning listeners and reused their 16-channel reference. The article reports no significant maxima effect.
- **2023.** The [follow-up with rate manipulation](https://pmc.ncbi.nlm.nih.gov/articles/PMC10468116/) crossed four nominal counts and three rate settings. Its seven Mid-Scala listeners contributed unequal sets of conditions because of stimulation constraints. Only three contributed at sixteen channels and maximum rate. The absence of significant higher-rate or above-eight gains is compatible with limited precision. The paper cites the 2021 series and uses different hardware and outcomes.

## Evidence that tests other mechanisms

**More eligible sites can help.** [Schvartz-Leyzac et al. (2017)](https://pubmed.ncbi.nlm.nih.gov/28793847/) report seven participants contributing eight ears. The 2021 introduction calls them eight recipients. With eight ACE maxima throughout, reducing the eligible set from 20 to 8 worsened the estimated sentence threshold by about 2 dB and quiet sentence accuracy by about twelve percentage points. The fitted change across a broad range cannot by itself establish a specific 8-to-12 effect.

**Which sites are removed can matter.** [Zhou (2016), Experiments 1–2](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0165476) compared clinical programs with removal of five nonadjacent sites selected for high detection thresholds at 80 pulses per second. A smaller subset also received random-site removal. The reported targeted gains averaged 4.01 dB for sentence reception in noise and 11.14 percentage points in quiet. This tests a selection policy. Reducing an evenly spaced set solely to reach a given count answers a different question. The 2021 discussion cites Zhou **2017** in this context. The 2016 paper is a separate comparator.

**Lexical processing can vary independently of a device count.** [McMurray et al. (2024), Results and Methods](https://www.nature.com/articles/s41467-024-51514-3) analyzed 101 CI users and projected a previously collected sample of 107 listeners with age-typical hearing into a principal-component space. The three dimensions concern delayed access, sustained competition and speed of activation in a visual-world task. Their associations with speech scores motivate studying listener differences. No map manipulation identifies an electrode-count effect. No direct reference to the 2021 target was located in the article text searched. This comparison is conceptual.

## Independence and availability

- Within 2019, all 11 experiment I participants also entered the 30-person experiment II. Within 2022, all seven experiment II listeners came from the 15 in experiment I. In Zhou, ear sets overlap across experiments. In Schvartz-Leyzac, ears are nested in people. These counts cannot be added as independent samples.
- A shared author list, common site, similar eligibility criteria, equal subgroup size or citation establishes no participant linkage on its own. Cross-report overlap in particular between the 2022 and 2023 Mid-Scala reports is unresolved here. The MED-EL sample concerns different implanted hardware. No attempt was made to match people across articles. A same-laboratory follow-up is evidence from another protocol, with possible shared methods and biases.
- [Zhou's data statement](https://doi.org/10.5061/dryad.v466m) identifies a Dryad deposit. McMurray identifies [CI analyses and code](https://doi.org/10.17605/OSF.IO/K32FT) and a [previous listener dataset](https://doi.org/10.17605/OSF.IO/ZTHBW). The [2023 Mid-Scala data statement](https://pmc.ncbi.nlm.nih.gov/articles/PMC10468116/) describes access on request. These sources concern their respective studies. None supplies the 2021 MED-EL paired outcomes. No requests were sent and no records were joined.

A defensible synthesis would separate acute sequential count changes, eligible-set changes at fixed maxima, maxima changes at fixed eligible set, and threshold-guided removal. Within each group it would still require common endpoints, contrasts and covariance estimates, plus a record of study overlap. Counting significant papers or averaging their proposed plateau locations would not answer the target question.

## Coverage of the count axis

![Nominal counts tested in Shannon, Friesen and Berg](figures/settings.svg)

The [design points](data/settings.csv) summarize the study arms in the comparison ledger. Pooling outcome percentages across these arms would assume comparable tests, scales, processing and populations. The [separate arithmetic review](EFFECT_SIZE_AUDIT.md) checks 24 earlier channel terms.
