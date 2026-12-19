"""Release verification for version 9; run from project root after latexmk."""
import re, json, unicodedata, sys, subprocess
from pathlib import Path
import fitz
root=Path(__file__).resolve().parent.parent
pdf=fitz.open(root/'main.pdf')
all_text='\n'.join(p.get_text(sort=True) for p in pdf)
layout=(root/'main.pdf').with_name('main.pdf')
# 1. String checks on pdftotext -layout extraction
text=subprocess.run(['pdftotext','-layout',str(root/'main.pdf'),'-'],capture_output=True,text=True,check=True).stdout
blocked=['groupsbservations','text-mode tabular','designated partition','variance conventions',
'only when their assumptions hold','plausible','LC 105/2001','for the modeling table',
'Accounting constraints','instead of','rather than','2023 tables','published published']
hits={s:len(re.findall(re.escape(s),text,re.I)) for s in blocked}
assert all(v==0 for v in hits.values()),hits
# 2. PDF hyphen-minus immediately before a digit -- frontmatter identifiers and bibliography exceptions
hyphen_by_page={i+1:len(re.findall(r'-(?=\d)',p.get_text(sort=True))) for i,p in enumerate(pdf)}
nonexempt={page:n for page,n in hyphen_by_page.items() if n and page not in {2,58,59,60}}
assert not nonexempt,nonexempt
# 3. Contents 6.4, separate Contents page, list captions all complete
TOC='\n'.join(pdf[i].get_text() for i in (6,7))
assert '6.4' in TOC and 'Target-setting rule' in TOC and 'Accounting constraints' not in TOC
assert pdf[6].get_text().strip().startswith('Contents')
assert len([x for x in pdf.get_toc() if x[1]=='Contents'])==1
lof=pdf[8].get_text();lot=pdf[9].get_text()
assert 'Branch populations in the six groups' in lof
assert 'Measurement definitions for the banking indicators' in lot
assert 'Conditional reconstruction for' in lot
# 4. all bibliography author names in index; only body-text page numbers
manifest=json.loads((root/'audit/release_v9_manifest.json').read_text())
refs=(root/'references.tex').read_text()
refcount=len(re.findall(r'\\bibitem\{',refs))
assert refcount==34,refcount
refauthors=manifest['expected_author_index_names']
ind=(root/'authorindex.ind').read_text()
normalize=lambda s:unicodedata.normalize('NFKD',s).casefold().replace('\\','').replace(' ','')
for a in set(refauthors):
 assert normalize(a) in normalize(ind),f'author not indexed: {a}'
idx_page_nums=[int(n) for v in re.findall(r'\\hyperpage\{([^}]+)\}',ind) for n in re.findall(r'\d+',v)]
assert idx_page_nums and max(idx_page_nums)<47,max(idx_page_nums)
assert not re.search(r'\\index\[authorindex\]',refs)
# 5. subject index with mandated terms and reference page validation
subject=(root/'subject.ind').read_text()
terms=['ATM','INSS','EBITDA','centroid','BCSS','TSS','WCSS','mean absolute deviation','adjusted Rand index',
       'business potential','credit','financial health','investment','size','transaction value','transaction volume']
checks={}
for term in terms:
 m=re.search(r'\\item\s+'+re.escape(term)+r',\s*\\hyperpage\{(\d+)\}',subject,re.I)
 assert m,f'subject term absent {term}'
 page=int(m.group(1));physical=page+10
 assert 0<physical<=len(pdf)
 target=re.sub(r'\s+',' ',pdf[physical-1].get_text())
 needle=term.lower()
 if term=='ATM':match=bool(re.search(r'\bATMs?\b',target))
 elif term in ('BCSS','TSS','WCSS','INSS','EBITDA'): match=bool(re.search(r'\b'+term+r'\b',target))
 elif term=='business potential':match='business potential' in target.casefold()
 else:match=(needle in target.casefold())
 assert match,('entry on wrong page',term,page,physical)
 checks[term]=page
# 6. Validate every numeric row of Tables 5.1--5.9 and 6.1 against frozen version-8 digest
import hashlib

def parse_rows(text):
  rows=[]
  for line in text.splitlines():
    if '&' not in line or '\\\\' not in line:continue
    if any(x in line for x in ['\\toprule','\\midrule','\\bottomrule','\\endfirsthead','\\endhead','\\multicolumn','\\shortstack','\\caption']):continue
    nums=[]
    for cell in line.split('&'):
      cell=cell.split('\\\\')[0].strip()
      cell=re.sub(r'\\tabnum\{([^}]*)\}',r'\1',cell)
      cell=re.sub(r'\\(?:textbf|textnormal|textrm|texttt)\{([^}]+)\}',r'\1',cell)
      if re.fullmatch(r'[−-]?[\d,.]+\\?%?',cell):nums.append(cell.replace('−','-'))
    if len(nums)>1:rows.append(nums)
  return rows

def sha(x):return hashlib.sha256(json.dumps(x,ensure_ascii=False).encode()).hexdigest()

def inline(label,file):
  src=(root/'chapters'/file).read_text()
  pos=src.index('\\label{'+label+'}')
  a=src.rfind('\\begin{table}',0,pos);z=src.find('\\end{table}',pos)
  return parse_rows(src[a:z])
files={'5.1':'table_01.tex','5.2':'table_04.tex','5.3':'table_06.tex','5.4':'table_07.tex','5.5':'table_08.tex','5.6':'table_09.tex','5.9':'table_10.tex'}
rows={key:parse_rows((root/'tables'/fn).read_text()) for key,fn in files.items()}
for key,label,fn in [('5.7','tab:zscores-summary','results.tex'),('5.8','tab:accounting-audit','results.tex'),('6.1','tab:audit-k','extended_discussion.tex')]:rows[key]=inline(label,fn)
for table,data in rows.items():
 assert len(data)==manifest['tables'][table]['rows'],('row mismatch',table)
 assert sha(data)==manifest['tables'][table]['sha256'],('numeric values changed',table)
table_rows={key:len(data) for key,data in rows.items()}
assert sum(table_rows.values())==223
src='\n'.join((root/'chapters'/n).read_text() for n in ['introduction.tex','literature.tex','theory.tex','methods.tex','results.tex','extended_discussion.tex','conclusions.tex'])
eq=re.findall(r'\\begin\{equation\}(.*?)\\end\{equation\}',src,re.S)
assert len(eq)==manifest['equation_bodies']['count']==25
assert sha(eq)==manifest['equation_bodies']['sha256'],'equation changed'
# 7. pdf tech / links / pages / bookmarks
assert 60<=len(pdf)<=66
log=(root/'main.log').read_text()
for term in ['Overfull \\hbox','Overfull \\vbox','Missing character:','undefined references','Citation', 'undefined on input line']:
 assert term not in log,(term,'found in LaTeX log')
outline=[b[1] for b in pdf.get_toc()]
for name in ['Preface','Abstract','Resumo','Contents','List of Figures','List of Tables','Data Dictionary','Bibliography','Glossary','Index of Terms','Index of Authors']:
 assert name in outline,f'bookmark missing {name}'
assert 'Target-setting rule' in outline and 'Accounting constraints' not in outline
metadata=pdf.metadata
assert metadata.get('author')=='Osvaldo L. Santos-Pereira'
assert 'A Reproducibility Audit' in metadata.get('title','')
assert metadata.get('subject')=='cluster analysis; k-means; retail banking; reproducibility'
print(json.dumps({'status':'PASS','blocked_phrase_hits':hits,
'hyphen_minus_counts_by_page':{str(k):v for k,v in hyphen_by_page.items() if v},
'non_exempt_hyphens':nonexempt,'references':refcount,'authors_indexed':len(set(refauthors)),
'author_index_largest_book_page':max(idx_page_nums),'verified_subject_index_entries':checks,
'tables_verified':table_rows,'table_rows_compared':sum(table_rows.values()),'equations_unchanged':len(eq),
'pdf_pages':len(pdf),'bookmarks':len(outline),'unresolved_references':0,'overfull_boxes':0,'missing_glyphs':0},ensure_ascii=False,indent=2))
