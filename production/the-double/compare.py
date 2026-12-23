"""source_clean.json (rvb.ru) against the second copy raw/ws_*.wiki (ru.wikisource.org): word-level differences, punctuation and е/ё ignored."""
import json, re, difflib, sys
src = json.load(open("source_clean.json", encoding="utf-8"))
def tok(s):
    s = s.replace("ё", "е").replace("Ё", "Е").lower()
    return re.findall(r"[^\W_]+", s.replace("-", " "))
def wiki(r):
    raw = open(f"raw/ws_{r}.wiki", encoding="utf-8").read()
    b = raw.split('<section begin="main" />')[1].split('<section end="main" />')[0]
    b = re.sub(r"<ref[^>]*/>", "", b); b = re.sub(r"<ref[^>]*>.*?</ref>", "", b, flags=re.S)
    b = re.sub(r"\[\[(?:[^\]|]*\|)?([^\]]*)\]\]", r"\1", b); b = re.sub(r"\{\{lang(?:-\w+)?\|(?:\w+\|)?([^{}]*)\}\}", r"\1", b)
    b = re.sub(r"\{\{right\|([^{}]*)\}\}", r"\1", b); b = re.sub(r"</?poem>|<div[^>]*>|</div>|== *[IVX]+ *==", "", b)
    return b
only = sys.argv[1:] 
for x in src:
    if only and x["part"] not in only: continue
    w = tok(" ".join(x["paragraphs"])); a = tok(wiki(x["part"]))
    ops = [o for o in difflib.SequenceMatcher(None, w, a, autojunk=False).get_opcodes() if o[0] != "equal"]
    print("==", x["part"], len(w), len(a), len(ops))
    for op, i1, i2, j1, j2 in ops:
        print("  ", op[:3], "| rvb:", " ".join(w[max(0, i1 - 3):i2 + 2]), "| wiki:", " ".join(a[max(0, j1 - 3):j2 + 2]))
