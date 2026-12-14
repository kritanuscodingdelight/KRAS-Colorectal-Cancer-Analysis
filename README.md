# KRAS Mutation Landscape in Colorectal Cancer

A reproducible bioinformatics study investigating the prevalence, mutational spectrum and prognostic significance of KRAS mutations in colorectal cancer using TCGA PanCancer Atlas data.

## Dataset

- Source: cBioPortal
- Study: Colorectal Adenocarcinoma (TCGA, PanCancer Atlas)
- Mutation-profiled patients: 534
- Survival analysis cohort: 530
- Multivariable regression cohort: 518

## Methodology

- Clinical and genomic data acquisition through the cBioPortal REST API
- Mutation profiling and protein variant characterisation
- Kaplan–Meier survival estimation
- Log-rank hypothesis testing
- Univariate and multivariable Cox regression
- Proportional hazards assumption testing

## Key Findings

| Metric | Result |
|---|---:|
| KRAS mutation prevalence | 40.82% |
| Mutated patients | 218 |
| Mutation records | 223 |
| Most frequent variant | G12D |
| Log-rank p-value | 0.71 |
| Unadjusted hazard ratio | 0.93 |
| Adjusted KRAS p-value | 0.56 |
| Multivariable concordance index | 0.72 |

KRAS mutation status was not significantly associated with overall survival in the selected cohort.

## Results

### Mutation Prevalence

![Mutation prevalence](figures/kras_prevalence.png)

### Mutation Spectrum

![Mutation spectrum](figures/kras_variants.png)

### Overall Survival

![Kaplan–Meier survival](figures/kaplan_meier_final.png)

### Multivariable Cox Regression

![Forest plot](figures/cox_forest.png)

## Repository Structure

- `scripts/` — Data acquisition, preprocessing, statistical analysis and visualisation
- `figures/` — Research figures in PNG and PDF formats
- `results/` — Aggregate statistical results
- `requirements.txt` — Python dependencies

## Installation

```bash
pip install -r requirements.txt
```

Execute the analysis scripts in numerical order from the project root. Patient-level data are excluded from this repository and can be retrieved through the supplied data acquisition scripts.

## Limitations

This retrospective study is based on a single TCGA cohort. Gene-specific sequencing coverage could not be independently confirmed. Treatment-specific effects and external validation were not investigated.

## Author

**Kritanu Chattopadhyay**

Department of Mechanical Engineering  
National Institute of Technology Durgapur, India

## Disclaimer

This repository is intended for academic research and educational purposes, not clinical decision-making.