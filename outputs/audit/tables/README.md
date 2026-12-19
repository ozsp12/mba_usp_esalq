# Archived-data audit tables

These reference outputs were recorded from a successful GitHub Actions run on the `restructure-2026` branch ([run 50372801313](https://github.com/ozsp12/mba_usp_esalq/actions/runs/50372801313)). Regenerate them using `python src/stage04_audit.py`. The audit reads frozen 2023 workbook exports; the original numerical results are unchanged.

- [k_selection.csv](k_selection.csv): candidate K values, external agreement, internal validation, and dispersion summaries.
- [geography_test.csv](geography_test.csv): exact geographic association test on state-by-cluster counts.
- [archive_diagnostics.csv](archive_diagnostics.csv): MinMax vs unscaled K=6 agreement and invalid negative-value frequency.

The same script generates more detailed state counts and generator parameter summaries at runtime.
