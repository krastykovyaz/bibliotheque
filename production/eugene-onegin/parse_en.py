#!/usr/bin/env python3
"""Spalding's English (Project Gutenberg #23997) -> {canto: [{"label": "XII", "paras": [[...]], "lines": [...]}]}.
Drops Spalding's footnote markers "(12)" and his bracketed notes [Note N: ...]; keeps the verse as printed."""
import re
# (canto, stanza) -> index of the line that is continued on the next printed line (checked against raw/pg23997.txt)
JOIN = {(3, "XLI"): 0, (6, "XXVIII"): 0, (7, "XXXVIII"): 0}
def load():
    L = open("raw/pg23997.txt", encoding="utf-8").read().split("\n")
    starts = {}
    for i, l in enumerate(L):
        m = re.match(r"\s+CANTO THE (\w+)\s*$", l)
        if m and i > 400: starts[m.group(1)] = i
    names = ["FIRST", "SECOND", "THIRD", "FOURTH", "FIFTH", "SIXTH", "SEVENTH", "EIGHTH"]
    bounds = [starts[n] for n in names] + [next(i for i, l in enumerate(L) if l.strip() == "The End")]
    out = {}
    for c, (a, b) in enumerate(zip(bounds, bounds[1:]), 1):
        seg = L[a + 1:b]
        txt = "\n".join(seg)
        txt = re.sub(r"\[Note[^\]]*\]", "", txt, flags=re.S)
        seg = txt.split("\n")
        items, cur = [], None
        for l in seg:
            if re.match(r"^\s{1,6}[IVXLC]+\s*$", l):
                cur = {"label": l.strip(), "paras": [[]]}; items.append(cur); continue
            if cur is None: continue
            if re.match(r"^\s*End of Canto", l, re.I): cur = None; continue
            s = re.sub(r"\(\d+\)", "", l).strip()
            if not s:
                if cur["paras"][-1]: cur["paras"].append([])
            else: cur["paras"][-1].append(s)
        for it in items:
            it["paras"] = [p for p in it["paras"] if p]
            for (cc, lab), k in JOIN.items():       # a verse line Spalding prints broken in two: join it
                if cc == c and lab == it["label"]:
                    p = it["paras"][0]; p[k:k + 2] = [p[k] + " " + p[k + 1]]
            it["lines"] = [l for p in it["paras"] for l in p]
        out[c] = items
    return out
if __name__ == "__main__":
    E = load()
    for c, its in E.items():
        odd = [(i["label"], len(i["lines"]), len(i["paras"])) for i in its if len(i["lines"]) != 14]
        print(c, len(its), odd)
