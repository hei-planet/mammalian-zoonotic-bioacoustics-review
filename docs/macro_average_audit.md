# Review-derived macro-average audit

For the selected evaluation, calculate the unweighted arithmetic mean of the available **complete** set of output-class metrics. For a full count confusion matrix, calculate one-vs-rest precision, recall, specificity and F1 independently for each class, then average the resulting values; overall accuracy is diagonal sum / total. Do not compute F1 from the already averaged precision and recall. Preserve published aggregates and do not duplicate macro recall in UAR. Where a matrix is averaged over runs, metrics from that matrix need not equal the mean of per-run metrics. Calculations using rounded source values are approximate.

## Added to the extraction table

| Study | Source and evaluation | Added metrics (%; rounded) |
| --- | --- | --- |
| Tabak 2022 | [Table 3, published DOI](https://doi.org/10.1016/j.ecoinf.2021.101526); [full preprint](https://doi.org/10.1101/2021.06.23.449619); 9 species, external tests, class scores weighted across the two test datasets | P 80.44, R 83.78, F1 80.67 |
| Kobayashi 2021 | [Table 6](https://doi.org/10.1016/j.ecoinf.2021.101253); nested CV, 30 species + noise (31 classes); mean F1 reproduces the reported 96.2% | P 96.91, R 95.82 |
| Alipek 2023 | [Fig. 11a](https://doi.org/10.3390/ani13162560); three-species test confusion matrix averaged over five runs (includes rare P. pygmaeus, omitted in Table 9); derived from displayed counts | Accuracy 99.33, P 81.43, R 66.29, specificity 95.81, F1 69.11 |
| Bandara 2023 | [Fig. 7a](https://doi.org/10.1007/s40857-023-00298-5); XGBoost four-species held-out test (38 observations), matching reported 82% accuracy | P 81.29, R 80.90, specificity 93.71, F1 80.68 |

The 82% accuracy in Bandara is retained as author-reported (matrix gives 31/38 = 81.58%). The 96.2% F1 from Kobayashi is retained as author-reported. Alipek's rare class has just 3 correct classifications from 33 observations, so the high overall accuracy masks low macro recall. No values are selected from a two-class subset of the three-class model.

## Remaining multiclass records

| Study | Decision |
| --- | --- |
| MacIsaac 2024 | [Fig. 9](https://doi.org/10.1016/j.ecoinf.2024.102851) concerns another balanced/unbalanced training experiment; the extracted 96.43% accuracy averages across training sample sizes. No matching matrix used. |
| Mahbub 2024 | [Fig. 6](https://doi.org/10.3390/s24092899) provides approximate macro P 96.88%, R 96.96%, F1 96.89% from the eight plotted species values. The reported mean F1 in Section 4.1 is 95.78%; its aggregation is not demonstrated to be the same as the plotted results. Retain the selected published average accuracy and F1; keep figure-derived values separate rather than combining different summaries. |
| Pellegrini 2021 | [Fig. 1](https://doi.org/10.21437/Interspeech.2021-1911) presents development-set results, while selected UAR 92.5% is test-set; no matching test matrix used. UAR is already macro recall. |
| Müller 2021 | [Fig. 2](https://doi.org/10.21437/Interspeech.2021-1274) presents development-set matrices, whereas selected UAR 89.3% is test-set; no matching test matrix used. UAR is already macro recall. |
| Sossover 2024 | [Article](https://doi.org/10.1007/s13364-023-00725-y) reports species-specific detection under different evaluation conditions, not a complete comparable multiclass confusion matrix or class-wise metrics. No common aggregate derived. |

## Other records (single-target group)

Jeantet, Salem, Dufourq (2022, two records), Dufourq (2021), Owens, Ravaglia, Ruan, Clink, Manriquez, Pann, Tzirakis, Avots, Batist and Jung retain their existing target-class metrics. Averaging the target with background would change the reporting convention; it is not applied selectively to these studies. Tzirakis already reports UAR. Manriquez's emotional-valence outcome remains separately flagged for eligibility review.

## Selected evaluation decisions

- **Ruan 2022:** retain the manually assisted post-processing 2 results from Table 3; mark them as such, rather than describing them as fully automated performance. Automated step 1 results are recorded separately in the metric context.
- **Batist 2024:** retain the published accuracy of 90.0% and reported F1 of 70.0%. The validation confusion matrix (Table 3: TP 112, FP 89, FN 7, TN 27,237) implies 99.65% accuracy, inconsistent with the published value. Precision, recall and specificity are calculated from that matrix; the discrepancy is explicitly flagged, not silently resolved.
- **Jeantet 2023:** retain reported F1 of 90% for the daytime-recording experiment (Section 4.2); this is not a combined day/night aggregate.
- **Manriquez 2024:** retain the reported 89% accuracy and the study in the current review pending co-author discussion of eligibility. It predicts emotional valence, not species identity.

## Manuscript wording

Methods (following the data extraction/performance metric description): Where published class-specific performance metrics or matching confusion matrices covered all classes, we calculated unweighted macro-averages as the arithmetic mean of class-level values. For multiclass confusion matrices, each class was evaluated against all other classes. We distinguished review-calculated from author-reported metrics and did not calculate aggregates from incomplete class information or mismatched evaluation datasets.

Supplementary G caption: § denotes performance metrics calculated by the review authors from reported class-level metrics or matching confusion matrices. These calculations are approximate when the original data were rounded or averaged across runs. Differences in classification tasks, class distributions, averaging conventions and evaluation approaches limit cross-study comparability.
