# Source data and provenance

The review tables were exported from the authors' **Research Protocol / Paper 1** Google Drive workspace on **2026-11-07** and retained as fixed CSV input snapshots. The original working files are held separately in Google Drive.

| File | Source |
| --- | --- |
| `data/processed/study_extraction.csv` | Data Extraction Table / Included-papers tab (24 species-/experiment-specific records) |
| `data/processed/included_studies.csv` | Derived unique-study lookup of 23 IDs |
| `data/processed/quality_assessment.csv` | Quality Assessment Table / Evaluation tab (23 study-level records, with justifications) |
| `data/processed/multiple_species_details.csv` | Data Extraction Table / Details-on-Multiple-Species tab |
| `data/processed/zoonotic_reservoirs.csv` | Bioacoustics-reservoirs-ALL reference sheet |
| `data/derived/papers_with_normalized_scores.csv` | Secondary numeric quality-score export |
| `docs/extraction_codebook_complete.csv` | Original source definitions supplemented with derived column descriptions; check `Definition provenance` for inferred fields |
| `docs/quality_criteria.csv` | Original quality-scoring criteria and guidelines |

There are 23 distinct studies and 24 extraction rows, since one study has two distinct species-specific records.

**Review protocol:** https://doi.org/10.17605/OSF.IO/CSFQT. Search strings, screening and study selection are described in the review protocol, manuscript and supplementary materials, which are separate from this code/data reproducibility package.

The data here do not contain original audio, full-text PDFs, commercial database RIS exports or named reviewer screening archives. Citations and third-party rights are retained as described in `LICENSE-DATA.md`.

## Performance revision

The metric columns and new classification type, class distribution and metric averaging context fields were reconciled with the revised extraction workbook. The DOI and species pair identify each extraction row; no other extraction fields or quality assessments were changed in this revision. Missing aggregate values remain `N/A`; the notes identify source-reporting limitations and derived or manually assisted values. The checksums describe the current committed snapshots.


## Classification and publication counts

The review grouping is Single-class (one target category, excluding background) or Multiclass (multiple target categories, including independently detected species). The original binary metric averaging label is retained wherever reported, because it describes a metric rather than this review grouping. Sossover (2024) evaluates multiple target species independently; Multiclass does not imply mutually exclusive predictions. Manriquez (2024) concerns emotional valence rather than species classification and remains flagged for eligibility review; its Single-class grouping refers to the binary target task, not species identification. Dufourq (2022) retains two species-specific Single-class records, counted once in publication-level summaries.

The revised PRISMA diagram in Supplementary D provides the separate screening-stage counts frozen in `data/processed/prisma_counts.json`. These counts are not inferred from the extraction rows; the flow reconciles to 23 included publications.

## Derived macro-averages

When an otherwise missing aggregate could be derived from complete class-level metrics or a confusion matrix corresponding to the selected evaluation, the review calculates an unweighted mean of the per-class metric values. For multiclass confusion matrices, each class is treated as positive against the remaining classes; F1 is calculated per class before averaging. Calculations from rounded values or run-averaged matrices are approximate and are not represented as author-reported aggregates. The affected cells in Supplementary G are marked §. Reported overall accuracy and author-reported macro scores are retained. The complete audit and source locations are in [macro-average audit](macro_average_audit.md), and `uv run --locked python scripts/macro_metrics.py` checks the calculations against the extraction CSV.

## Species-count harmonisation (24 December 2026)

The frozen IUCN list was harmonised from 103 rows to 101 named non-human taxa by merging the two *Rhinolophus cornutus* subspecies (same saved species-level assessment) and excluding the unidentified *Cercopithecus* group. The domestic dog and pig remain separate operational taxa as in the manuscript. This is coverage of represented taxa, not evidence that each taxon was independently discriminated (Alipek’s named group members and Manriquez’s emotional-valence study remain included). The saved assessment statuses and sources were not refreshed. The regional species lists now explicitly enumerate the species from the multiple-species details table, use the same nomenclature and exclude the genus-only group; the geographic locations themselves have not been independently reverified. The Sossover multiple-species detail ID was corrected to 23 to match the study extraction. The aggregate order × host-status data were transcribed from the revised manuscript Figure 5; no independent host-status reassessment was performed.
