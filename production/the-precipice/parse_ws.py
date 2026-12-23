#!/usr/bin/env python3
"""raw/ws/<part>.<chapter>.txt (ru.wikisource.org wikitext, fetched by fetch_ws.py) -> raw/ws_paras.json {"1.I": [paragraphs]}.
Paragraph = block between blank lines (lines inside a block joined by a space). Mechanical changes only (hyphen used as a dash -> em dash, poems one verse line per paragraph, ): template header/footer, category, 'Примечания' section, <ref>..</ref> footnotes,
{{Опечатка|x}} (kept: its text), wiki links reduced to their text, quote marks of markup (''), nbsp."""
import json, os, re, html
TITLES = json.load(open("raw/ws_titles.json"))
def roman_ok(x): return x
paras = {}
for t in TITLES:
    m = re.match(r".*/Часть (\w+)/Глава (\w+)$", t)
    if not m: continue
    P = {"I": 1, "II": 2, "III": 3, "IV": 4, "V": 5}[m.group(1)]
    s = open(f"raw/ws/{m.group(1)}.{m.group(2)}.txt", encoding="utf-8").read()
    s = re.sub(r"\A\s*\{\{Отексте.*?\n\}\}(__NOEDITSECTION__)?", "", s, count=1, flags=re.S)
    s = s.replace("__NOTOC__", "").replace("__NOEDITSECTION__", "")
    s = re.split(r"\n==\s*Примечания\s*==", s)[0]
    s = re.sub(r"\[\[Категория:[^\]]*\]\]", "", s)
    s = re.sub(r"<ref[^>]*>.*?</ref>", "", s, flags=re.S)
    s = re.sub(r"<!--.*?-->", "", s, flags=re.S)
    s = re.sub(r"\{\{Опечатка\|([^}]*)\}\}", r"\1", s)
    s = re.sub(r"\{\{примечания[^}]*\}\}", "", s)
    s = re.sub(r"\[\[(?:[^\]|]*\|)?([^\]]*)\]\]", r"\1", s)
    # poems: {{poem1||...|}} -> one paragraph per verse line; centred headings of Raisky's draft in 5.XXIII; {{right|x}} (signature)
    def poem(m): return "\n\n" + "\n\n".join(l.lstrip(":").strip() for l in m.group(1).split("\n") if l.strip(":| ").strip()) + "\n\n"
    s = re.sub(r"\{\{poem1\|\|(.*?)\|\}\}", poem, s, flags=re.S)
    s = re.sub(r"\{\{right\|([^}]*)\}\}", r"\1", s)
    s = re.sub(r"<?/?center>", "", s)
    s = re.sub(r"</?div[^>]*>", "", s)
    s = s.replace("'''", "").replace("''", "")
    out = []
    for b in re.split(r"\n\s*\n", s):
        b = html.unescape(re.sub(r"\s+", " ", b.replace("\xa0", " "))).strip()
        b = re.sub(r"^=+\s*[IVXLХ]+\s*=+\s*", "", b)
        if not b: continue
        b = re.sub(r"^-\s+", "— ", b); b = re.sub(r"(?<=\s)-(?=\s)", "—", b)   # hyphen used as dash in some chapters -> em dash
        out.append(b)
    paras[f"{P}.{m.group(2)}"] = out
def rv(k):
    p, c = k.split("."); v = {"I": 1, "V": 5, "X": 10, "L": 50}; n = 0
    for i, ch in enumerate(c): n += -v[ch] if i + 1 < len(c) and v[c[i + 1]] > v[ch] else v[ch]
    return (int(p), n)
paras = {k: paras[k] for k in sorted(paras, key=rv)}      # numeric order (Wikisource lists the pages alphabetically)
json.dump(paras, open("raw/ws_paras.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
az = json.load(open("raw/ru_paras.json", encoding="utf-8"))
print(len(paras), sum(len(p.split()) for v in paras.values() for p in v), "words;", sum(len(v) for v in paras.values()), "paragraphs")
