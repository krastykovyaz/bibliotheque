#!/usr/bin/env python3
"""Word-by-word comparison of source_clean.json with raw/az_lib_ru_igrok.html (az.lib.ru, cp1251). Prints the differences left after ё=е, dash and quote unification."""
import difflib, json, re, unicodedata, html as H
def norm(s):
    s = s.lower().replace("ё", "е").replace("…", "...")
    s = re.sub(r"[—–−-]", " ", s); s = re.sub(r"[«»“”„\"]", " ", s)
    s = re.sub(r"\bm[ -]?lle\b", "mademoiselle", s); s = re.sub(r"\bm[ -]?me\b", "madame", s); s = re.sub(r"\bm[ -]?r\b", "monsieur", s)
    s = re.sub(r"[’'`]", "", s)
    s = "".join(c for c in unicodedata.normalize("NFD", s) if not (unicodedata.combining(c) and c != "\u0306" )) if False else re.sub("[éèêë]", "e", re.sub("[àâ]", "a", re.sub("[ôö]", "o", re.sub("[ç]", "c", s))))
    return re.findall(r"\w+|[^\w\s]", s)
a = [w for x in json.load(open("source_clean.json")) for p in x["paragraphs"] for w in norm(p)]
t = open("raw/az_lib_ru_igrok.html", "rb").read().decode("cp1251", "replace")
t = t.split("<!--Section Begins-->")[1].split("<!--Section Ends-->")[0]
t = re.sub(r"<h4>.*?</h4>", " ", t, flags=re.S)
t = H.unescape(re.sub(r"<[^>]+>", " ", t))
b = [w for w in norm(t)][ 0:]
# drop the title block
i = next(k for k in range(len(b)) if b[k:k+3] == ["наконец", "я", "возвратился"]); b = b[i:]
sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
n = 0
for tag, i1, i2, j1, j2 in sm.get_opcodes():
    if tag != "equal":
        bs = " ".join(b[j1:j2])
        if re.search(r"\d|франц|нем|лат", bs) and not " ".join(a[i1:i2]):
            continue
        n += 1; print(tag, "|", " ".join(a[max(0, i1 - 4):i2 + 4]), "||", " ".join(b[max(0, j1 - 4):j2 + 4]))
print(n, "differences;", len(a), len(b), "words")
