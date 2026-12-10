# Data

This directory contains the 31 UTF-8 CSV exports of all worksheets in the four
original Excel workbooks. Each filename follows `<workbook>__<sheet>.csv`.
All worksheet cell values were verified before migration, including the cached
values of 6,771 formula cells. Original workbook formulas, formatting and pivot
interactivity are not stored in CSV; the exported values and worksheet layout
(including blank cells and multi-row headers) are retained. The Excel originals
remain available in the repository history. [Historical workbooks](https://github.com/ozsp12/mba_usp_esalq/tree/4e40d6ffbe8395d0f897e3c13b0f69609e1b784a/data)

Only three parameter files are read by the default pipeline:
`deparas__ProbFeatures.csv`, `deparas__state.csv` and `deparas__dummy.csv`.
The other files are historical inputs and reference results, not generated
outputs of the current execution.

## Generation parameters (deparas.xlsx)

| CSV file | Contents |
|---|---|
| `deparas__ProbFeatures.csv` | **Pipeline input.** 306 feature/profile records: means, standard deviations, intensities and seven feature groups. |
| `deparas__state.csv` | **Pipeline input.** Brazilian state population estimates and prior probabilities, by synthetic profile. |
| `deparas__dummy.csv` | **Pipeline input.** Shopping-center and prime-zone indicator probabilities by profile. |
| `deparas__ds_clusters.csv` | Descriptions and seven qualitative intensity summaries for the six synthetic profiles. |
| `deparas__Aux.csv` | Auxiliary feature parameter calculations and profile-level intensity summaries. |
| `deparas__dpIntensity.csv` | Mapping from intensity codes to parameter names and positions. |
| `deparas__dpds.csv` | Feature dictionary: parameter levels, feature types, subtypes and descriptions. |

## Historical clustering (cluster_analysis.xlsx)

| CSV file | Contents |
|---|---|
| `cluster_analysis__Sheet1.csv` | Original labeled synthetic dataset: 5,200 branches and 58 columns. |
| `cluster_analysis__Planilha1.csv` | Historical pivot table: counts and feature sums by fitted cluster. |

## Historical dispersion tables (table_dispersion.xlsx)

| CSV file | Contents |
|---|---|
| `table_dispersion__a1.csv` | Per-feature means by cluster. |
| `table_dispersion__a2.csv` | Per-feature standard deviations by cluster. |
| `table_dispersion__a3.csv` | Per-feature relative dispersion (standard deviation / mean) by cluster. |
| `table_dispersion__a4.csv` | Relative dispersion table with additional aggregate statistics. |

## Historical thesis analysis (tables.xlsx)

| CSV file | Contents |
|---|---|
| `tables__a0.csv` | Historical labeled dataset; identical CSV contents to `cluster_analysis__Sheet1.csv`. |
| `tables__a1.csv` | Per-feature cluster means and cross-cluster summary statistics. |
| `tables__a2.csv` | Per-feature cluster standard deviations and summary statistics. |
| `tables__a3.csv` | Relative dispersions, cluster counts and overall summaries. |
| `tables__b1.csv` | Reorganized cluster mean table with cross-cluster summaries. |
| `tables__b2.csv` | Reorganized dispersion table with cross-cluster summaries. |
| `tables__b3.csv` | Feature-level dispersion ranking, weighted and unweighted aggregates. |
| `tables__b4.csv` | Dispersion by feature group and individual feature. |
| `tables__b5.csv` | Cluster feature profiles, normalized scores and supporting weighted statistics. |
| `tables__b6.csv` | Summary statistics of normalized cluster profiles. |
| `tables__b7.csv` | Cluster summaries by the seven feature groups, including raw means. |
| `tables__b8.csv` | Descriptive names and qualitative characteristics of clusters. |
| `tables__b9.csv` | Pivot counts and sums of the prime-zone and shopping-center indicators. |
| `tables__b10.csv` | Relative state distribution by cluster and supporting geographic summaries. |
| `tables__c1.csv` | Publication-oriented table of cluster means. |
| `tables__c2.csv` | Feature groups, names and Portuguese descriptions. |
| `tables__c3.csv` | Publication-oriented macro-group dispersion summaries. |
| `tables__c4.csv` | Macro-group means, standard deviations and dispersion summaries. |
