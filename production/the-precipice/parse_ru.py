#!/usr/bin/env python3
"""raw/az_obryv.html (az.lib.ru/g/goncharow_i_a/text_0030.shtml, fetched 2026-12-22, windows-1251) -> raw/ru_az.json {"1.I": [paragraphs], ...}
(part number . chapter numeral; the Epilogue is key "5.Эпилог"... see KEYS below). Only mechanical changes: tags removed, entities decoded, nbsp -> space, spaces joined, '--' -> '—'."""
import html, json, re
s = open("raw/az_obryv.html", "rb").read().decode("cp1251", "replace")
i = s.index("<!--Section Begins-->"); j = s.index("<!--Section Ends-->") if "<!--Section Ends-->" in s else len(s)
b = s[i:j]
toks = re.findall(r'<h4>.*?</h4>|<dd>.*?(?=<dd>|<h4>|</div>|<!--|$)', b, flags=re.S)
def clean(x):
    x = re.sub(r"<[^>]+>", "", x); x = html.unescape(x).replace("\xa0", " ")
    return re.sub(r"\s+", " ", x).strip()
paras = {}; part = None; ch = None; heads = []; cnt = {}
def roman(n):
    r = ""
    for v, x in ((10, "X"), (9, "IX"), (5, "V"), (4, "IV"), (1, "I")):
        while n >= v: r += x; n -= v
    return r
ROM = {n: roman(n) for n in range(1, 60)}
PN = {"ПЕРВАЯ": 1, "ВТОРАЯ": 2, "ТРЕТЬЯ": 3, "ЧЕТВЕРТАЯ": 4, "ПЯТАЯ": 5}
for t in toks:
    c = clean(t)
    if not c: continue
    if t.startswith("<h4"):
        m = re.fullmatch(r"ЧАСТЬ (\w+)", c)
        if m and m.group(1) in PN: part = PN[m.group(1)]; ch = None; heads.append(c); continue
        c2 = c.replace("Х", "X").replace("І", "I")      # Cyrillic look-alikes in the chapter numerals of the lib.ru page
        if re.fullmatch(r"[IVXL]+", c2) and part:
            cnt[part] = cnt.get(part, 0) + 1; ch = f"{part}.{ROM[cnt[part]]}"; paras[ch] = []; heads.append(c2); continue   # numbered by order: lib.ru has wrong numerals in parts 2 and 3
        if ch is not None: paras[ch].append(c); heads.append("embedded: " + c); continue   # the headings of Raisky's draft inside 5.XXIII are text
        heads.append("?? " + c); continue
    if ch is None: continue
    c = c.replace(" -- ", " — ").replace("--", "—")
    paras[ch].append(c)
json.dump(paras, open("raw/ru_paras.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print([h for h in heads if h.startswith("??") or not re.fullmatch(r"[IVXL]+", h)])
print({k: len(v) for k, v in paras.items()}); print(len(paras), "chapters", sum(len(p.split()) for v in paras.values() for p in v), "words")
