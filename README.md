# Towards ML-based bioacoustics-based surveillance of mammal zoonotic reservoirs

**Public reproducibility release manuscript under revision**

This repository contains the **study data**, **quality assessments**, **Python notebooks** and **analysis scripts** used to explore and summarize machine-learning approaches for terrestrial mammal bioacoustics. It contains **no original audio recordings**, and it is not a repository of trained machine-learning models.

The [systematic-review protocol is registered on OSF](https://doi.org/10.17605/OSF.IO/CSFQT); the full protocol is not duplicated here. Search methods and eligibility criteria are described in the manuscript and its supplementary material.

**Live interactive dashboard:** https://review-paper-dashboard.onrender.com/ (the hosted dashboard is separate from the notebook code; its deployment/source code is not part of this repository).

## Reproduce the results

**Requirements:** [uv](https://docs.astral.sh/uv/getting-started/installation/) (0.13.15 or newer recommended) and internet access for initial dependency installation. The project requires Python 3.12 or later and defaults to Python 3.12 via `.python-version`. No API key is required for the standard offline analysis. Dependencies are declared in `pyproject.toml` and pinned in `uv.lock`.

Install or synchronise the locked project environment:

```bash
uv sync --locked
```

This creates or updates the project-local `.venv/`; manual virtual-environment activation and pip installation are not needed. To use Python 3.14 explicitly, run `uv sync --locked --python 3.14` and set `UV_PYTHON=3.14` when running the scripts.

From a checkout of this repository:

### 1. Validate the extracted data and rebuild summary tables

```bash
bash run_analysis.sh
```

This runs `scripts/validate_data.py` and `scripts/generate_summary.py`. It checks the extracted-study and quality-score tables, then regenerates six descriptive CSV tables under `results/tables/`:

| Table | What it shows |
| --- | --- |
| `dataset_counts.csv` | Numbers of studies, extraction rows and quality assessments |
| `taxa_by_study.csv` | Taxonomic orders represented, counted by unique study |
| `method_category_by_study.csv` | Machine-learning categories counted by unique study |
| `evaluation_method_by_study.csv` | Evaluation approaches reported by unique study |
| `classification_type_by_study.csv` | Single-class versus multiclass, counted by unique publication |
| `quality_domain_means.csv` | Mean normalized quality scores by domain and overall |

These outputs are derived directly from the frozen CSV inputs. **23 unique studies contribute 24 extraction rows** because one study has two species-specific entries; study-level counts use distinct IDs. Classification Type uses only **Single-class** (one target category; presence/absence background is not a second target) and **Multiclass** (multiple target categories, including independently detected species). These are review-level groupings, not a claim that model outputs are mutually exclusive. Metric averaging conventions retain their original terminology. The current grouping is 14 Single-class and 9 Multiclass publications. Hold-out validation appears in 18 publications (17 hold-out only and one combined with cross-validation), equivalent to 19 extraction entries. The 13 methodological quality criteria have a maximum raw total of 26 points.

### 2. Reproduce the notebook plots

The repository includes three notebooks:

| Notebook | Outputs |
| --- | --- |
| `notebooks/01_data_exploration.ipynb` | Descriptive extraction-data visualizations |
| `notebooks/02_quality_assessment.ipynb` | Quality-assessment visualizations |
| `notebooks/03_results_and_figures.ipynb` | Results figures, Sankey diagrams and related visualizations |

**Recommended (works on Arch Linux/Omarchy without changing system Python):**

```bash
bash scripts/run_figures.sh
```

The script uses `uv run --locked` to execute the three notebooks in the project environment and exports their displayed Matplotlib/Plotly figures into `results/figures/`. The generated PNG/HTML figures and notebook-cell manifests are **local outputs** and are intentionally excluded from Git so anyone can regenerate them.

For manual execution or opening Jupyter:

```bash
uv run --locked python scripts/export_notebook_figures.py
uv run --locked jupyter notebook
```

**Arch Linux/Omarchy:** GeoPandas uses Pyogrio rather than Fiona, and the original Natural Earth boundaries are bundled under `data/reference/naturalearth_lowres/`. If you want to prohibit source builds on a supported wheel platform, use `uv sync --locked --no-build`.

For a single notebook:

```bash
bash scripts/run_figures.sh --notebook 03_results_and_figures.ipynb
```

The notebook exporter captures plots displayed by notebook cells. The number of files is **not** necessarily the number of final manuscript figures: exploratory and duplicate plots can be present, and some defined plots are not displayed. Use each notebook's `manifest.json` to locate the originating cells and compare the generated outputs to the manuscript.

### Named manuscript and supplementary figures

`notebooks/03_results_and_figures.ipynb` saves each figure to `figures/`, named after the figure it belongs to: `Fig<number>` for main-text figures (with a panel letter, such as `Fig4a`, where needed), `Supp<label>` for supplementary material and `Other` for plots that are not in the manuscript, followed by a short description (for example `Fig3_ml_approaches_sankey.png` or `SuppH_iucn_status.png`). File format and resolution are set once, in the notebook's export settings cell (`FIGURE_FORMAT`, `FIGURE_DPI`). The Supplementary I table is saved to `results/tables/SuppI_geographic_coverage_by_continent.csv`. See [figure mapping and inputs](docs/figure_mapping.md) for the full list.

Supplementary G1 (study-level reported performance) keeps both Dufourq (2022) datasets. The corrected metrics and metric-specific averaging/context notes are in `data/processed/study_extraction.csv`. Missing or non-comparable aggregates are not imputed, and values the review calculated from published class-level results are marked §. Batist's author-reported 90% accuracy is retained even though the validation matrix implies 99.65% (precision, recall and specificity were recalculated). Values are not directly comparable between models.

### 3. IUCN conservation-status plot (Supplementary H)

The results notebook draws Supplementary H from the saved IUCN Red List statuses in `data/derived/species_list_with_iucn_status.csv` (one row per species), so the exporter produces it offline like the other figures and no API token is needed. These statuses were retrieved from the live IUCN Red List API v4, which changes over time; the code in this repository does not refresh them. **Never commit `.env` or a credential**. The previously embedded notebook token must be revoked/rotated if still active.

## Repository structure

```text
data/
  processed/            # Study extraction, 23-study lookup, QA, reference data and plot lookup tables
  derived/              # Numeric quality-score export and saved IUCN Red List statuses
  SHA256SUMS            # Checksums of frozen source CSVs and definitions
notebooks/              # 3 reproducible analysis notebooks
figures/                # Figures saved by notebook 03 (Fig…, Supp…, Other…)
scripts/                # Validation, table generation, figure export, plot helpers and IUCN test
pyproject.toml          # Project dependencies and tooling configuration
uv.lock                 # Locked reproducible dependency versions
.python-version         # Default Python version
results/tables/         # 6 reproducible descriptive tables, plus the Supplementary I table from notebook 03
docs/                   # Data provenance, extraction codebook and quality rubric
```

The underlying data files are never overwritten by the reproducibility scripts. You can verify the frozen input snapshots using:

```bash
sha256sum -c data/SHA256SUMS
```

Source definitions: [extraction codebook](docs/extraction_codebook_complete.csv), [quality assessment rubric](docs/quality_scoring.md), [criteria details](docs/quality_criteria.csv) and [data provenance](docs/data_provenance.md).

## Data and code availability

This public repository provides the versioned **v1.0.0** source snapshot of curated data, analysis notebooks and scripts for reproducing the review's descriptive results. The manuscript is under revision; journal citation details will be updated after acceptance. The protocol is registered separately on OSF. The repository contains no original audio data and requires no external archive service.

Licenses selected by the authors: **MIT** for software and notebook code ([LICENSE](LICENSE)); **CC BY 4.0** for the authors' original curated review data and documentation ([LICENSE-DATA.md](LICENSE-DATA.md)), subject to the third-party rights exceptions in the license notice.

**Citation:** [CITATION.cff](CITATION.cff) contains the working author information; manuscript publication metadata will be updated after acceptance.

**Security:** This public repository was created from a clean exported source snapshot with a **new Git history**, without inheriting the earlier private research commits or unpublished screening materials. Do not commit credentials or the local `.env` file.

### Review-derived macro-averages

The updated extraction and Supplementary G1 include explicitly marked review-calculated macro metrics where complete class-level results or matching test confusion matrices are available, without imputing missing classes. Run `uv run --locked python scripts/macro_metrics.py` to reproduce/check the calculations. See [the audit and source locations](docs/macro_average_audit.md). These descriptive values do not make results directly comparable across different tasks, splits, averaging conventions, or datasets.
