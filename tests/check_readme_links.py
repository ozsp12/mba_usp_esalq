"""Check local Markdown links in tracked README files."""
from pathlib import Path
import re
ROOT=Path(__file__).resolve().parents[1]
missing=[]
for doc in ROOT.rglob("README.md"):
    # Skip virtual environments or build caches
    if any(p.startswith(".") for p in doc.relative_to(ROOT).parts[:-1]):
        continue
    text=doc.read_text(encoding="utf-8")
    for url in re.findall(r"\[[^\]]+\]\(([^)]+)\)",text):
        if url.startswith(("http://","https://","mailto:","#")):
            continue
        path=(doc.parent/url.split("#",1)[0])
        if not path.exists():
            missing.append(f"{doc.relative_to(ROOT)} -> {url}")
if missing:
    raise SystemExit("Broken local README links:\n"+"\n".join(missing))
print("PASS: all local README links resolve")
