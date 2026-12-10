# Retail Bank Branch Clustering

This repository contains the capstone project developed for the MBA in Big Data and Analytics at USP/ESALQ.

## Project overview

The project presents a clustering-based methodology for reducing the analytical complexity of retail banking networks. The K-means algorithm is used to group thousands of bank branches into six comparable clusters. Branches assigned to the same cluster share similar behavioral and operational characteristics and can therefore be evaluated against comparable performance targets.

The resulting clusters exhibit low within-cluster dispersion and clear differences between clusters. All data used in the analysis are synthetic. They were generated from statistical distributions calibrated with real retail-banking data to prevent the disclosure of confidential or personal information and to comply with Brazil's General Data Protection Law (Lei Geral de Proteção de Dados, LGPD).

## Reproduce the analysis

From the repository root, install the dependencies and run the three Python stages in order.

```bash
python -m pip install -r requirements.txt
python src/stage01.py
python src/stage02.py
python src/stage03.py
```

| Stage | Operation | Outputs |
| --- | --- | --- |
| [01](src/stage01.py) | Generate 5,200 synthetic branch records from CSV parameters using seed 42. | [Synthetic dataset](assets/dataset.csv) |
| [02](src/stage02.py) | Summarize the stage 01 dataset with descriptive statistics, distributions, and Pearson correlations. | [Exploratory tables](assets/tables_eda/) and [figures](assets/figures_eda/) |
| [03](src/stage03.py) | Fit six K-means clusters on min–max-scaled numerical features from the stage 01 dataset. Export the fitted labels and supporting analyses. | [Labeled dataset](assets/cluster_analysis_dataset.csv), [thesis tables](assets/tables_thesis/), and [figures](assets/figures_thesis/) |

The migration was validated with Python 3.11 against the previous Excel-based implementation. The checks covered both generation profiles, fitted cluster labels, dispersion tables, and K-means inertia. [Validation run](https://github.com/ozsp12/mba_usp_esalq/actions/runs/48447731144)

## Data and outputs

The four original workbooks were exported as 31 CSV files in `assets/data/`. The data guide identifies the three parameter files used by the pipeline and describes each historical worksheet export. The workbooks are available in the repository history. [Data guide](assets/data/README.md) · [Historical workbooks](https://github.com/ozsp12/mba_usp_esalq/tree/4edc722640a604df2f27e97c39cbe8d608150bcb/data)

The assets guide catalogs the generated CSV tables and PNG figures and documents the alternative fixed-parameter generation profile. [Assets guide](assets/README.md)

## Historical notebooks

The notebooks preserve the original data-generation and clustering analyses and reference Excel inputs from the original environment.

- Synthetic data generation. [`create_dataframes.ipynb`](notebooks/create_dataframes.ipynb)
- K-means, statistical analyses, and visualizations. [`cluster_analysis.ipynb`](notebooks/cluster_analysis.ipynb)

## Thesis and presentation

The [`thesis/`](thesis/) directory contains the final manuscript in DOCX and PDF formats, the original capstone proposal, and the defense presentation in PPTX and PDF formats.

## References

The complete bibliography is available in [`REFERENCES.md`](REFERENCES.md). It includes the foundational K-means paper, studies of clustering in banking, locally adaptive metrics, and references on synthetic-data generation.

## Author

**Osvaldo Luiz dos Santos Pereira**

<a href="mailto:olsp@if.ufrj.br">✉</a> **Email:** [olsp@if.ufrj.br](mailto:olsp@if.ufrj.br)  
<a href="https://ozsp12.github.io/">🌐</a> **Academic webpage:** [https://ozsp12.github.io/](https://ozsp12.github.io/)  
<a href="http://lattes.cnpq.br/6730251976463283">🎓</a> **Lattes:** [http://lattes.cnpq.br/6730251976463283](http://lattes.cnpq.br/6730251976463283)  
<a href="https://orcid.org/0000-0003-2231-517X"><img src="https://cdn.simpleicons.org/orcid/A6CE39" height="22" alt="ORCID" align="absmiddle"></a> **ORCID:** [https://orcid.org/0000-0003-2231-517X](https://orcid.org/0000-0003-2231-517X)  
<a href="https://scholar.google.com/citations?user=HIZp0X8AAAAJ&amp;hl=en"><img src="https://cdn.simpleicons.org/googlescholar/4285F4" height="22" alt="Google Scholar" align="absmiddle"></a> **Google Scholar:** [https://scholar.google.com/citations?user=HIZp0X8AAAAJ&hl=en](https://scholar.google.com/citations?user=HIZp0X8AAAAJ&hl=en)  
<a href="https://www.researchgate.net/profile/Osvaldo-Santos-Pereira"><img src="https://cdn.simpleicons.org/researchgate/00CCBB" height="22" alt="ResearchGate" align="absmiddle"></a> **ResearchGate:** [https://www.researchgate.net/profile/Osvaldo-Santos-Pereira](https://www.researchgate.net/profile/Osvaldo-Santos-Pereira)  
<a href="https://github.com/ozsp12"><img src="https://cdn.simpleicons.org/github/888888" height="22" alt="GitHub" align="absmiddle"></a> **GitHub:** [https://github.com/ozsp12](https://github.com/ozsp12)  
<a href="https://br.linkedin.com/in/ozsp12">in</a> **LinkedIn:** [https://br.linkedin.com/in/ozsp12](https://br.linkedin.com/in/ozsp12)  
<a href="https://substack.com/@olsp1982"><img src="https://cdn.simpleicons.org/substack/FF6719" height="22" alt="Substack" align="absmiddle"></a> **Substack:** [https://substack.com/@olsp1982](https://substack.com/@olsp1982)  
<a href="https://medium.com/@ozsp12"><img src="https://cdn.simpleicons.org/medium/888888" height="22" alt="Medium" align="absmiddle"></a> **Medium:** [https://medium.com/@ozsp12](https://medium.com/@ozsp12)  
<a href="https://www.youtube.com/@ozlsp12"><img src="https://cdn.simpleicons.org/youtube/FF0000" height="22" alt="YouTube" align="absmiddle"></a> **YouTube (Educational):** [https://www.youtube.com/@ozlsp12](https://www.youtube.com/@ozlsp12)  
<a href="https://www.youtube.com/@olsp1982"><img src="https://cdn.simpleicons.org/youtube/FF0000" height="22" alt="YouTube" align="absmiddle"></a> **YouTube (Research):** [https://www.youtube.com/@olsp1982](https://www.youtube.com/@olsp1982)  
<a href="https://x.com/ozsp12"><img src="https://cdn.simpleicons.org/x/888888" height="22" alt="X" align="absmiddle"></a> **X:** [https://x.com/ozsp12](https://x.com/ozsp12)

## License and reuse

No explicit open-source license is currently provided. Consequently, the repository may be viewed and referenced, but reuse, redistribution, or modification is not automatically authorized.
