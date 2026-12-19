# Version 10 — Archived-code and source-data audit

18 December 2026. The 2023 published numerical tables are preserved. Revision 10 replaces unresolved assumptions regarding the historical estimator and preprocessing with verifiable statements from the archived workbook and executable code in `ozsp12/mba_usp_esalq`.

## Changes

- **Estimator:** Table 5.1 uses within-cluster standard deviation divided by feature mean. This is confirmed by `data/historical/table_dispersion__a3.csv` and the original analysis code; its original 51 numerical rows are preserved. The distinct mean-absolute-deviation denominator for standardized profile scores remains as before.
- **Pipeline:** The 2023 model uses feature-wise `MinMaxScaler`, then `KMeans(init='random', n_clusters=6, n_init=10, max_iter=300, random_state=42)`. Generator seed 42, integer rounding, and staffing-capacity truncation at one are documented.
- **Archived-data reconstruction:** Chapter 6 and Table 6.1 now use the archived labeled 5,200-branch dataset and candidate K=2..10 metrics from the successful GitHub Actions audit. K=6 MinMax adjusted Rand index = 1.000; unscaled K=6 = 0.493807; silhouette maximum at K=2 (0.453725); Calinski–Harabasz maximum at K=3 (3459.998). 4.346% of archived branches contain at least one negative value. Previous independent Gaussian reconstruction retained as one secondary sensitivity paragraph.
- **Geography:** The full 27-state integer matrix produces chi-square 91.991356 (df=130; p=0.995256), Cramer's V = 0.059482. Rounded published state percentages remain in Table 5.9; caption now points to the exact archival worksheet.
- **Accounting:** Historical generator parameter means independently contain the same revenue/cost/loss/EBITDA contradictions, which are discussed without inventing corrective values.
- **Front matter:** Updated the Preface data/code-availability statement, Abstract, and Portuguese Resumo. Added the 2023 min–max transformation as a numbered equation.
- **Visuals:** Replaced cluster-count figure with a new vector plot derived from the successful archived-data audit; labels are legible and distinct in grayscale. Eliminated an orphaned line on an otherwise empty page.

## Verification

- GitHub Actions run [50373757361](https://github.com/ozsp12/mba_usp_esalq/actions/runs/50373757361): **PASS** for original-vs-restructured pipeline, 24 CSV SHA-256 comparisons, archival workbook assertions, state analysis, K=2..10 metrics, and README links.
- Archived workbook means 51 rows with maximum error 1.16e-10; dispersion 51 rows with maximum error 1.67e-16; standardized profile scores 51 rows with median absolute error 0.
- Book: `latexmk -xelatex -interaction=nonstopmode -halt-on-error clustering_retail_banking_en.tex` **PASS**; 64 portrait pages, 53 PDF bookmarks, no overfull boxes, unresolved references, or missing glyphs.
- Against v9, source tables `table_04`, `table_06`, `table_07`, `table_08`, and `table_09` are byte-identical. `table_01` and `table_10` change their captions only, leaving all numeric cells unchanged. The new Chapter 6 results are explicitly updated from the archived-data analysis.

## Repository status

The companion repository branch is [`restructure-2026`](https://github.com/ozsp12/mba_usp_esalq/tree/restructure-2026) and has a draft pull request. All Python and archived-data verification checks pass. **The English book source and compiled PDF are complete in this ZIP, but have not been uploaded to `thesis_english/` on the GitHub branch.** The PR remains a draft until that synchronization is completed and independently verified. Do not represent the repository as fully synchronized or merge-ready at this stage.
