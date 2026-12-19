# Version 9 — release change log

**Scope.** Version 8 served as the frozen numerical baseline. Corrections are confined to the specified wording, legal citations, chapter organization, typography, figures, metadata, and indexes. The estimator behind Table 5.1 remains **UNKNOWN** and is retained as a declared limitation.

**Edits.** Revised the Preface opening; cited Lloyd (1982) in Section 2.1; corrected the requested explanations in Sections 2.3, 3.1, 3.4, and 6.2; separated the two legal citations in Section 4.1; removed the redundant “Accounting constraints” section, making “Target-setting rule” Section 6.4; fixed the redundant Appendix A.1 wording; replaced the damaged Figure 5.2 caption; removed the specified glossarial entry and caption sentence; unified variable-identifier fonts and negative-number typography; adjusted the upper legend in Figure 6.1; made terminology consistently American English; and corrected PDF metadata and bookmarks. Original conclusions and numerical data remain unchanged.

## Acceptance evidence

All seven checks **PASS**. Commands run from the LaTeX project root:

1. **Forbidden phrases:** `pdftotext -layout main.pdf -` and `python audit/verify_release_v9.py` — **0 matches for all 13 specified strings**, including `plausible`, `Accounting constraints`, and `text-mode tabular`.
2. **Minus signs:** the same validator scans `fitz.Page.get_text()` for `-(?=\d)` — **0 occurrences in substantive pages**. Exceptions occur only on PDF page 2 (ORCID identifier: 3) and the reference pages 58–60 (9, 5, and 8 respectively, in DOI/URL/date information).
3. **Contents and lists:** inspected PDF pages **7–10**. Contents occupies pages 7–8 and shows **6.4 Target-setting rule**; the figure and table lists occupy pages 9–10, with complete short titles. No obsolete accounting section.
4. **Author index:** `python audit/verify_release_v9.py` checked **49 permitted author entries covering all 34 references**. The largest indexed book page is **37**, before the bibliography (page 47). No index commands remain in `references.tex`.
5. **Subject index:** **16 specified entries** verified against their printed pages (ATM/INSS/EBITDA p. 21; centroid/WCSS p. 7; BCSS/TSS p. 14; mean absolute deviation p. 16; adjusted Rand index p. 37; all seven families). Inspected both final PDF pages **63–64**.
6. **Frozen numbers:** `python audit/verify_release_v9.py` compares normalized numeric rows with `audit/release_v9_manifest.json`, frozen from Version 8: **223/223 rows identical** across Tables 5.1–5.9 and 6.1 (counts: 51, 7, 51, 7, 7, 51, 6, 6, 27, 10). **25/25 equation bodies identical**. The independent comparison with Version 8 also passed.
7. **Compilation:** `latexmk -xelatex -interaction=nonstopmode -halt-on-error main.tex`; `pdfinfo main.pdf` — **64 portrait pages**. LaTeX log: **0 unresolved references/citations, 0 overfull boxes, 0 missing glyphs**. PDF outline has **53 bookmarks**, including all required chapters, sections and back matter.

**Visual inspection:** printed book pages **14, 27, 29, 34, and 38** (physical PDF pages 24, 37, 39, 44, and 48), along with the List of Tables and both indexes. The PDF text was searched for `plausible` and `-0.`; both searches return zero occurrences in the final artifact. American-English spelling was screened against the installed `en_US` Hunspell dictionary, with proper names, identifiers, mathematical tokens and PDF line-break fragments treated separately.
