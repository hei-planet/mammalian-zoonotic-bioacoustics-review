# Regenerating the paper figures

`notebooks/03_results_and_figures.ipynb` draws the manuscript and supplementary figures from the extraction, quality and reference tables in `data/`. Each figure is saved to `figures/`, named after the figure it belongs to; the file format and resolution are set once in the notebook's export settings cell (`FIGURE_FORMAT`, `FIGURE_DPI`). The layouts are reproducible redesigns, not the exact original graphics.

| Manuscript / supplement | Notebook section | Output |
| --- | --- | --- |
| Figure 3: ML approaches and model architectures by taxonomic order | Figure 3 | `figures/Fig3_ml_approaches_sankey` |
| Supplementary E1: methodological landscape (same graphic as Figure 3) | Figure 3 | `figures/SuppE1_ml_approaches_sankey` |
| Figure 4: geographic coverage of the included studies | Figure 4 | `figures/Fig4_geographic_coverage` (combined), `Fig4a_study_map`, `Fig4b_regional_coverage` (panels) |
| Figure 5: species coverage by zoonotic host status | Figure 5 | `figures/Fig5_zoonotic_host_status` |
| Figure 6: study-level performance (same graphic as G1) | G1 | `figures/Fig6_study_performance` |
| Supplementary E2: bioacoustic analysis pipeline | E2 | `figures/SuppE2_analysis_pipeline_sankey` |
| Supplementary F: methodological quality scores | F | `figures/SuppF_quality_scores` |
| Supplementary G1: study-level reported performance | G1 | `figures/SuppG1_study_performance` |
| Supplementary H: IUCN conservation status of the species studied | H | `figures/SuppH_iucn_status` |
| Supplementary I: geographic coverage by continent | I | `results/tables/SuppI_geographic_coverage_by_continent.csv` |

Plots under the notebook's *Others* heading (`figures/Other_*`) are not part of the manuscript.

**Not generated in this repository:** Figure 1 (conceptual workflow) is an original illustration, not a data plot; keep the original artwork. The older order → zoonotic relevance → model evidence diagram and the Supplementary D PRISMA diagram were drawn by `scripts/paper_figures.py`, which has been removed. The older order → zoonotic relevance → model evidence diagram also needs a complete species-coverage list (including species without published models) that is not in the repository.

## Notes on individual figures

**Figure 3 and Supplementary E2** count unique publication-level method/feature combinations rather than treating repeated species datasets as separate publications. A publication can contribute several combinations, so flow totals are not the number of studies. The associations reflect co-reporting within each extraction entry, not proof that each combination was tested independently.

**Supplementary F** uses one row per included study (23) from the quality assessment, normalized by each domain's maximum score. The boxplot uses standard 1.5-IQR whiskers, and every study is shown as a point.

**Figure 6 / Supplementary G1** has 24 extraction entries from 23 publications; the two Dufourq (2022) datasets are kept separate. § marks values the review calculated from class-wise results or a matching confusion matrix, including Batist precision, recall and specificity; * marks Ruan’s manually assisted post-processing and † marks Manriquez’s emotional-valence outcome. Other values keep their original definitions. See the [macro-average audit](macro_average_audit.md) for the calculation and source of each marked value.

**Supplementary H** uses the IUCN Red List statuses saved in `data/derived/species_list_with_iucn_status.csv` (one row per species), retrieved from the IUCN Red List API v4. The ten bats that Alipek (2023) classified only as members of species groups (*Myotis*, *Plecotus* and nyctaloid bats) were added later from the IUCN Red List global checklist (version 2026-07-28, doi:10.48580/d4775) as published on GBIF. The same source supplied the statuses of six species the original lookup missed (three *Eptesicus* species IUCN now lists under *Cnephaeus*, two *Sorex* species and *Tupaia belangeri*), The two *Rhinolophus cornutus* subspecies have the same species-level assessment and are combined into one *R. cornutus* record. The unidentified *Cercopithecus* group is excluded from species counts but retained in the extraction details. The list therefore contains 101 named non-human taxa under the review’s counting convention (domestic dog and pig retained); 24 are CR, EN or VU. For these rows the `source` is the GBIF record and the assessment year is not recorded. The live Red List changes over time, so current statuses can differ from this snapshot. Never substitute unverified status counts.

**Figure 4 / Supplementary I** count unique named species within each recording region (not anonymous placeholder taxa); species that occur in more than one region are counted once in each, so regional totals do not sum to 101. Group-only classifications are represented by named component species where reported, not assumed individually discriminated. The numerator includes the retained domestic taxa, whereas the MDD comparison is wild species, so the percentages are descriptive coverage ratios, not exact shares of wild species. The table lists studies, recording datasets and species represented, next to the number of extant wild terrestrial mammal species from the Mammal Diversity Database v2.5 (`data/processed/mdd_species_by_region.csv`).

**Figure 5** counts species by order and zoonotic host status from the species-level classification in `data/Bioacoustic_host_status_REVISION.xlsx`: its *Species status* sheet gives each of the 101 species' order, host status, example agents, documented role and sources, and its *Categories* sheet defines the four host-status categories, the order in which they are assigned, the sources screened and the taxonomy and counting rules. The notebook checks that each order's total matches the Supplementary H species list. The resulting counts match the aggregate counts in the revised manuscript supplied 24 December 2026, kept in `data/derived/host_status_counts_from_manuscript.csv` (compared when the workbook was added on 28 December 2026; no code repeats that comparison). The workbook follows Mammal Diversity Database v2.5 names, so eight species are named differently from `data/derived/species_list_with_iucn_status.csv` (for example *Cnephaeus serotinus* for *Eptesicus serotinus*, *Sus domesticus* for *Sus scrofa domestica*). These counts are not independently reclassified from the species–pathogen records; the latter are still plotted separately in `Other_zoonotic_transmission`.
