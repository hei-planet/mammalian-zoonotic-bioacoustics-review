# Regenerating the paper figures

`notebooks/03_results_and_figures.ipynb` draws the manuscript and supplementary figures from the extraction, quality and reference tables in `data/`. Each figure is saved to `figures/`, named after the figure it belongs to; the file format and resolution are set once in the notebook's export settings cell (`FIGURE_FORMAT`, `FIGURE_DPI`). The layouts are reproducible redesigns, not the exact original graphics.

| Manuscript / supplement | Notebook section | Output |
| --- | --- | --- |
| Figure 3: ML approaches and model architectures by taxonomic order | Figure 3 | `figures/Fig3_ml_approaches_sankey` |
| Figure 4: geographic coverage of the included studies | Figure 4 | `figures/Fig4_geographic_coverage` (combined), `Fig4a_study_map`, `Fig4b_regional_coverage` (panels) |
| Supplementary E2: bioacoustic analysis pipeline | E2 | `figures/SuppE2_analysis_pipeline_sankey` |
| Supplementary F: methodological quality scores | F | `figures/SuppF_quality_scores` |
| Supplementary G1: study-level reported performance | G1 | `figures/SuppG1_study_performance` |
| Supplementary H: IUCN conservation status of the species studied | H | `figures/SuppH_iucn_status` |
| Supplementary I: geographic coverage by continent | I | `results/tables/SuppI_geographic_coverage_by_continent.csv` |

Plots under the notebook's *Others* heading (`figures/Other_*`) are not part of the manuscript.

**Not generated in this repository:** Figure 1 (conceptual workflow) is an original illustration, not a data plot; keep the original artwork. Figure 2 (order → zoonotic relevance → model evidence), the Supplementary D PRISMA diagram and the earlier Supplementary E1 figure were drawn by `scripts/paper_figures.py`, which has been removed. Figure 2 also needs a complete species-coverage list (including species without published models) that is not in the repository.

## Notes on individual figures

**Figure 3 and Supplementary E2** count unique publication-level method/feature combinations rather than treating repeated species datasets as separate publications. A publication can contribute several combinations, so flow totals are not the number of studies. The associations reflect co-reporting within each extraction entry, not proof that each combination was tested independently.

**Supplementary F** uses one row per included study (23) from the quality assessment, normalized by each domain's maximum score. The boxplot uses standard 1.5-IQR whiskers, and every study is shown as a point.

**Supplementary G1** has 24 extraction entries from 23 publications; the two Dufourq (2022) datasets are kept separate. § marks values the review calculated from class-wise results or a matching confusion matrix; other values keep their original definitions. See the [macro-average audit](macro_average_audit.md) for the calculation and source of each marked value.

**Supplementary H** uses the IUCN Red List statuses saved in `data/derived/species_list_with_iucn_status.csv` (one row per species), retrieved from the IUCN Red List API v4. The ten bats that Alipek (2023) classified only as members of species groups (*Myotis*, *Plecotus* and nyctaloid bats) were added later from the IUCN Red List global checklist (version 2026-07-28, doi:10.48580/d4775) as published on GBIF. The same source supplied the statuses of six species the original lookup missed (three *Eptesicus* species IUCN now lists under *Cnephaeus*, two *Sorex* species and *Tupaia belangeri*), The two *Rhinolophus cornutus* subspecies are listed separately, as the review records them, and both carry the species-level assessment, so that species counts twice in this figure. For these rows the `source` is the GBIF record and the assessment year is not recorded. The live Red List changes over time, so current statuses can differ from this snapshot. Never substitute unverified status counts.

**Supplementary I** lists, per continent, the studies, recording datasets and species covered, next to the number of extant wild terrestrial mammal species from the Mammal Diversity Database v2.5 (`data/processed/mdd_species_by_region.csv`).
