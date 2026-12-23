#!/usr/bin/env python3
"""Second Russian source: az.lib.ru text_0020 (Lib.ru, 1859 text, spelling without yo). Compares word by word with source_clean.json (wikisource), chapter by chapter (after folding yo->e, dashes, case), writes raw/az_vs_ws.json: every place where the two texts differ."""
import difflib, html, json, re
h = open("raw/az_0020_utf8.html", encoding="utf-8").read()
h = "<h4><b>" + h[h.index("ЧАСТЬ ПЕРВАЯ"):]
h = re.split(r"<!--Section Ends-->|<!--Section End", h)[0]
# tokens: headings (part / chapter) and paragraphs (<dd> ...)
items = re.findall(r"<h4>.*?<b>(.*?)</b>.*?</h4>|<dd>(.*?)(?=<dd>|<h4>|$)", h, flags=re.S)
parts = {"ЧАСТЬ ПЕРВАЯ": 1, "ЧАСТЬ ВТОРАЯ": 2, "ЧАСТЬ ТРЕТЬЯ": 3, "ЧАСТЬ ЧЕТВЕРТАЯ": 4}
ROM = {"I":1,"II":2,"III":3,"IV":4,"V":5,"VI":6,"VII":7,"VIII":8,"IX":9,"X":10,"XI":11,"XII":12}
IR = {v: k for k, v in ROM.items()}
az, part, cur = {}, 0, None
for head, body in items:
    if head:
        hd = html.unescape(re.sub(r"<[^>]+>", "", head)).strip()
        if hd in parts: part = parts[hd]
        elif hd in ROM and part: cur = f"{part}.{hd}"; az[cur] = []
        continue
    if cur is None: continue
    t = html.unescape(re.sub(r"<[^>]+>", "", body)).replace("\xa0", " ")
    t = re.sub(r"\s+", " ", t).strip()
    if t: az[cur].append(t)
json.dump(az, open("raw/az_paras.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
src = {x["part"]: x["paragraphs"] for x in json.load(open("source_clean.json", encoding="utf-8"))}
print(len(az), "az chapters;", sum(len(v) for v in az.values()), "az paragraphs;", sum(len(v) for v in src.values()), "ws paragraphs")
def toks(ps):
    out = []
    for i, p in enumerate(ps):
        q = p.lower().replace("ё", "е").replace("—", " ").replace("–", " ").replace("-", "")
        for w in re.findall(r"[а-яa-z0-9]+", q): out.append((w, i))
    return out
res, tot = {}, 0
for k in src:
    if k not in az: print("missing in az", k); continue
    a, b = toks(src[k]), toks(az[k])
    sm = difflib.SequenceMatcher(None, [x[0] for x in a], [x[0] for x in b], autojunk=False)
    diffs = []
    for op, i1, i2, j1, j2 in sm.get_opcodes():
        if op == "equal": continue
        diffs.append({"ws_para": a[i1][1] if i1 < len(a) else None, "ws": " ".join(x[0] for x in a[i1:i2]), "az": " ".join(x[0] for x in b[j1:j2]), "az_para": b[j1][1] if j1 < len(b) else None})
    res[k] = diffs; tot += len(diffs)
json.dump(res, open("raw/az_vs_ws.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(tot, "differences")
for k, d in res.items(): print(k, len(d), len(az.get(k, [])), len(src[k]))
