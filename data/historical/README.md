# Historical research data
Frozen UTF-8 worksheet exports from the four 2023 Excel workbooks. These files are **inputs and published reference outputs**, not products of the current Python execution. The original Excel files can be recovered from [commit 4e40d6f](https://github.com/ozsp12/mba_usp_esalq/tree/4e40d6ffbe8395d0f897e3c13b0f69609e1b784a/data).

The three generator inputs have moved to [data/parameters/](../parameters/). The previous `tables__a0.csv` was byte-identical to `cluster_analysis__Sheet1.csv` (same Git blob SHA: c35556d146cb87ac19834a9895ba656e080a0c72); only the latter is retained. The former duplicated `assets/tables_thesis/clustered_dataset.csv` matched `assets/cluster_analysis_dataset.csv` (SHA e5e6c9cb506b0970efaf17181888af2483ba0650), now at [outputs/clustered_dataset.csv](../../outputs/clustered_dataset.csv).

| Files | Contents |
| --- | --- |
| `cluster_analysis__Sheet1.csv` | Archived labeled synthetic dataset (5,200 branches) |
| `table_dispersion__a1.csv` / `a2.csv` / `a3.csv` | Means, standard deviations and their ratio |
| `table_dispersion__a4.csv` | Aggregate relative dispersion |
| `tables__a1..a3.csv` | Historic feature-level summaries |
| `tables__b1..b8.csv` | Historical profile and score summaries |
| `tables__b10.csv` | State and cluster proportions, derivable counts |
| `tables__c1..c4.csv` | Manuscript-oriented tables and dictionary |
| `deparas__*.csv` | Auxiliary feature metadata and parameters not used by the current generator |
| `historical_cluster_crosswalk.csv` | Frozen label crosswalk |

See the root README for the mapping from manuscript tables to files.
