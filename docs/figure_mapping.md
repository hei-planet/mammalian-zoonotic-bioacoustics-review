# Regenerating the paper figures

The named publication-figure generator (`scripts/paper_figures.py`, also called in the final section of notebook 03) uses the current extraction and quality tables. Outputs are local PNG and PDF files. The layout is a reproducible redesign, not the exact original graphic.

| Manuscript / supplement | Source and regeneration |
| --- | --- |
| Manuscript Figure 1: conceptual workflow | Original illustration, not a data plot; retain original artwork. |
| Manuscript Figure 2: order → zoonotic relevance → model evidence | New plotting function `coverage_figure`. Requires the original full species-coverage list, including species without published models, not present in the repository. See below. |
| Supplementary D: PRISMA | `supplementary_D_prisma.png/.pdf`; revised PRISMA counts (2,002 identified, 139 assessed, 116 excluded, 23 included). |
| Supplementary E1: ML approaches | `supplementary_E1_methods.png/.pdf`; existing notebook section “Machine learning approaches” also has interactive versions. |
| Supplementary E2: acoustic features | `supplementary_E2_features.png/.pdf`; existing notebook section “Acoustic feature representations” also has an interactive version. |
| Supplementary F: quality scores | `supplementary_F_quality.png/.pdf`; derived from the 23 study-level quality assessments, normalized by each domain maximum. The Python boxplot uses standard 1.5-IQR whiskers; individual outliers are shown. |
| Supplementary G: performance | `supplementary_g_performance_heatmap.png/.pdf`; 24 extraction entries in 23 publications, distinct Dufourq datasets preserved. |
| Supplementary H: conservation status | Notebook 03, “Conservation status plots,” function `create_stacked_histogram_by_order_wo_elephants`; exports `supplementary_H_conservation_status.png/.pdf` when run with live IUCN credentials. |

E1 and E2 count unique publication-level method/feature combinations rather than treating repeated species datasets as separate publications. A publication can contribute multiple combinations, so flow totals are not the total number of studies. The associations are based on co-reporting within each extraction entry, not proof that each method/feature combination was independently tested. Review the revised flow widths and update captions accordingly.

## Figure 2 original input required

The repository's zoonotic-reservoir table describes species in the review and cannot establish the complete universe of species without published models. To avoid fabricating coverage counts, the Figure 2 function will only plot a supplied comprehensive source file, with one row per species and these exact columns:

```csv
species,order,zoonotic_relevance,model_evidence
```

Allowed zoonotic relevance values: `Reservoir`, `Unclear/Unknown`. Allowed model evidence values: `Model published`, `No model published`. Use the original reference species list and its reviewed evidence classifications, not assumptions from missing literature. Then run:

```bash
.venv/bin/python scripts/paper_figures.py --coverage-csv /path/to/original_species_coverage.csv
```

For Supplementary H see README's optional IUCN steps; live status can differ from the original figure. No historic species-level IUCN status snapshot is committed. Never substitute unverified status counts.

In Supplementary G, § marks reviewer-calculated cells from class-wise results or a matching confusion matrix. Other values retain their original definitions. See [macro-average audit](macro_average_audit.md) for the calculation and source for each cell.
