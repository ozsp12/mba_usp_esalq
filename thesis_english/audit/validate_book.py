"""Simple static QA for the LaTeX book. Run after compiling main.tex."""
from pathlib import Path
import re
from subprocess import run
root=Path(__file__).resolve().parents[1]
text='\n'.join(p.read_text() for sub in ('chapters','frontmatter','tables') for p in (root/sub).glob('*.tex'))+(root/'main.tex').read_text()
assert all(x not in text for x in ('2023 tables','published published','2023 2023','more than 2023','instead of','translated study','branch-wise','Rondónia','Wt.'))
eq_labels=[]
for p in (root/'chapters').glob('*.tex'):
 t=p.read_text()
 eq_labels+=re.findall(r'\\begin\{equation\}\s*\\label\{([^}]+)\}',t)
assert len(eq_labels)==len(set(eq_labels)), 'Duplicate equation label'
refs=set(re.findall(r'\\eqref\{([^}]+)\}',text))
assert set(eq_labels)<=refs, f'Unreferenced equation labels: {set(eq_labels)-refs}'
for name in ('table_02.tex','table_03.tex','table_05.tex'):
 assert not (root/'tables'/name).exists(),name
for fn in ('pipeline.tikz','audit_k_comparison.pdf','cluster_sizes.png','dispersion_heatmap.png'):
 assert (root/'figures'/fn).exists(),fn
import fitz
book=fitz.open(root/'main.pdf')
assert 55<=len(book)<=65, len(book)
assert all(round(pg.rect.width,1)==468.0 and round(pg.rect.height,1)==666.0 for pg in book)
assert 'Preface' in book[2].get_text()
assert not book[5].get_text().strip(), 'Verso before Contents should be blank'
assert 'Contents' in book[6].get_text() and 'Contents' in book[7].get_text()
assert 'List of Figures' in book[8].get_text()
assert 'Appendix A' in ''.join(p.get_text() for p in book)
log=(root/'main.log').read_text()
assert not any(term in log for term in ('Overfull \\hbox','Overfull \\vbox','undefined references','undefined citations'))
print(f'PASS: {len(book)} pages; {len(eq_labels)} labeled/referenced equations; Contents recto and two pages; no overfull or unresolved boxes.')
