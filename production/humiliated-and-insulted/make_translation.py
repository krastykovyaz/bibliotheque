#!/usr/bin/env python3
"""raw/en_paras_fixed.json + source_clean.json -> translation_en.json. Where the scans lost a paragraph break (two or more Russian paragraphs against one English one)
the English is divided again at a sentence boundary that falls where the Russian one does; no word is changed. -> alignment.json"""
import json, re
exec(open("align.py").read().split("res = {")[0])
EN = json.load(open("raw/en_paras_fixed.json"))
RU = {x["part"]: x["paragraphs"] for x in json.load(open("source_clean.json"))}
splits = 0
def proof(t):      # OCR misreadings found by proof-reading (rn read as m, and the like)
    t = re.sub(r"\bbom\b", "born", t); t = re.sub(r"\bcomer\b", "corner", t); t = re.sub(r"\btom\b", "torn", t)
    for a, b in (("or bum them", "or burn them"), ("kill bim", "kill him"), ("of ray happiness", "of my happiness"), ("ray dear", "my dear"), ("ray story", "my story"), ("just asa comfort", "just as a comfort"),
                 ("“You wy that", "“You say that"), ("turning tome", "turning to me"), ("make it up to mo", "make it up to me"), ("eyes off mo;", "eyes off me;"), ("“Q-ho!", "“O-ho!"), (": ho insisted", ": he insisted"),
                 ("to-day; ho knew", "to-day; he knew"), ("recommended to mo:", "recommended to me:"), ("night ho didn", "night he didn"), ("out of the window In anger", "out of the window in anger")):
        t = t.replace(a, b)
    t = t.replace("”’", "”")          # a closing quotation mark read with a stray apostrophe
    if "‘" not in t:                  # no inner quotation in the paragraph: these are misread closing marks
        t = t.replace("’”", "”"); t = re.sub(r"([?!.,])’(?=\s|$)", r"\1”", t)
    return t.replace("””", "”")
EN = {k: [proof(p) for p in v] for k, v in EN.items()}
for k in RU:
    # a paragraph that begins in lower case is the rest of the one before (a page break)
    v = []
    for p in EN[k]:
        if v and p[:1].islower(): v[-1] += " " + p
        else: v.append(p)
    if k == "1.IV":     # the first paragraph runs over a page, the last one is two in the Russian
        v[0:2] = [v[0] + " " + v[1]]
        m = re.search(r"(?<=[.!?…]) (?=Meanwhile|In the meantime|Meantime)", v[-1])
        if m: v[-1:] = [v[-1][:m.start()], v[-1][m.end():]]
    out = []
    for g in align(RU[k], v):
        en = [v[j] for j in g["en"]]; ru = [RU[k][i] for i in g["ru"]]
        if len(en) == 1 and len(ru) > 1 and "\n" not in en[0]:
            e = en[0]; total = sum(map(len, ru)); done = 0; start = 0; pieces = []
            cuts = [m.end() for m in re.finditer(r"[.!?…][”’]?\s+(?=[“A-Z])", e)]
            for i in range(len(ru) - 1):
                done += len(ru[i]); want = done / total * len(e)
                dialog = ru[i + 1].startswith(("—", "«"))
                c = [x for x in cuts if x > start and abs(x - want) <= max(35, 0.12 * len(e) / len(ru) + 0.04 * len(e)) and (e[x:x + 1] == "“" or not dialog)]
                if not c: continue
                x = min(c, key=lambda x: abs(x - want))
                pieces.append(e[start:x].strip()); start = x; splits += 1
            pieces.append(e[start:].strip()); en = pieces
        out += en
    EN[k] = out
json.dump(EN, open("translation_en.json", "w"), ensure_ascii=False, indent=1)
res = {k: align(RU[k], EN[k]) for k in RU}
json.dump(res, open("alignment.json", "w"))
from collections import Counter
c = Counter((len(g["ru"]), len(g["en"])) for v in res.values() for g in v)
print("splits", splits, "| EN paragraphs", sum(map(len, EN.values())), "| RU", sum(map(len, RU.values())), "| groups", sum(c.values()), c.most_common(8))
empty = [(k, g) for k, v in res.items() for g in v if not g["ru"] or not g["en"]]
print("unmatched", empty)
big = [(k, g["ru"][0], len(g["ru"]), len(g["en"])) for k, v in res.items() for g in v if len(g["ru"]) + len(g["en"]) >= 7]
print(big)
