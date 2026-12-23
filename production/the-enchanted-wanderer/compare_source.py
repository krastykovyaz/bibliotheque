#!/usr/bin/env python3
"""Word-by-word comparison of source_clean.json with raw/az_utf.html (az.lib.ru text_0029, cp1251 -> utf-8). Prints the differences left after ё=е, dash and quote unification."""
import difflib, html as H, json, re
def norm(s):
    s = s.lower().replace("ё", "е").replace("…", "...")
    s = re.sub(r"[—–−]|--", " ", s); s = re.sub(r"[«»“”„\"]", " ", s)
    return re.findall(r"\w+(?:-\w+)*", s)
a = [w for x in json.load(open("source_clean.json")) for p in x["paragraphs"] for w in norm(p)]
raw = open("raw/az_utf.html", encoding="utf-8").read()
lines = [l for l in raw.split("\n") if l.startswith("<dd>")]
txt = []
for l in lines:
    l = re.sub(r"<[^>]+>", "", l); l = H.unescape(l).replace("\xa0", " ")
    l = re.sub(r"\(\*\d+\)", "", l).strip()
    if l: txt.append(l)
start = next(i for i, t in enumerate(txt) if t.startswith("Мы плыли"))
end = max(i for i, t in enumerate(txt) if t.startswith("Так как наш странник"))
b = [w for t in txt[start:] for w in norm(t)]
print("wiki tokens", len(a), "az tokens", len(b))
sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
for tag, i1, i2, j1, j2 in sm.get_opcodes():
    if tag != "equal":
        print(tag, "|", " ".join(a[max(0, i1 - 4):i2 + 4]), "||", " ".join(b[max(0, j1 - 4):j2 + 4]))
