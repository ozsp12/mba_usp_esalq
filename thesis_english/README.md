# Retail Bank Branch Clustering — English Research Book (2026)

**Pragmatic Applications of Clustering Algorithms in Financial Institutions and Retail Banking: A Reproducibility Audit of a k-Means Branch Segmentation**

Osvaldo L. Santos-Pereira · Institute of Physics, Federal University of Rio de Janeiro (UFRJ). The original MBA course project was defended at USP/ESALQ in July 2023 under the supervision of Thiago Gentil Ramires.

This book revises the 2023 research using the original code and archived labeled observations in the companion repository: https://github.com/ozsp12/mba_usp_esalq. The historical estimator for Table 5.1 is standard deviation divided by the mean. The fitted 2023 segmentation uses min–max scaling and a seeded six-cluster K-means procedure. The archived dataset is a separate realization of the underlying synthetic generator relative to the published manuscript tables.

## Compile

The complete source tree is provided. XeLaTeX, `latexmk`, `makeindex`, and the EB Garamond font family are required. From this folder:

```bash
latexmk -xelatex clustering_retail_banking_en.tex
```

The equivalent master file `main.tex` is retained for continuity. The output `clustering_retail_banking_en.pdf` is the inspected release copy. The `figures/` directory contains the illustrations used by the book, including a vector plot of audited cluster-count criteria. The `audit/archived_audit_results.json` file records exact metrics verified by successful GitHub Actions run 50372801313; the companion repository's `src/stage04_audit.py` reproduces them from the 2023 archived data.

## Statistical interpretation

The historical workbook `table_dispersion__a3.csv` verifies that within-cluster dispersion is standard deviation divided by mean. The cross-cluster profile scores use mean absolute deviation. On the archived labeled dataset, min–max K-means for K=6 recovers the generating partition (adjusted Rand index 1.000). Silhouette favors K=2 (0.454); Caliński–Harabasz favors K=3 (3460). The interpretation does not imply that any internal index identifies an optimal business policy. Financial-accounting inconsistencies in the synthetic generator remain documented.

**No reuse license has been granted for the source or dataset.**
