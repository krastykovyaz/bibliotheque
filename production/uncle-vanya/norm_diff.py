import re, difflib, sys
from parse_all import *
PAUSE = re.compile(r"^\(?\s*(Пауза|Молчание|Долгая пауза|Короткая пауза)\.?\s*\)?\.?$", re.I)
def norm_ru(items):
    out = []
    for it in items:
        if it["k"] == "N" and PAUSE.match(it["t"]):
            out.append({**it, "k": "P"}); continue
        out.append(it)
    # merge: a C directly after a pause P (after speech) -> part of speech
    res = []
    for it in out:
        if it["k"] == "P":
            if res and res[-1]["k"] in "SC":
                res[-1] = {**res[-1], "t": res[-1]["t"] + " (" + it["t"].strip("() ") + ")"}
            else: res.append({**it, "k": "N"})
        elif it["k"] == "C" and res and res[-1].get("merged_ok", True) and res[-1]["k"] in "SC" and res[-1]["t"].endswith(")") and re.search(r"\((Пауза|Молчание)\.?\)$", res[-1]["t"]):
            res[-1] = {**res[-1], "t": res[-1]["t"] + " " + it["t"]}
        else: res.append(it)
    return res
def tok(items): return [(x["k"] + x["sp"]) for x in items]
if __name__ == "__main__":
    E, R = en_items(), ru_items()
    for a in E:
        e, r = E[a], norm_ru(R[a])
        print("=====", a, len(e), len(r))
        sm = difflib.SequenceMatcher(None, tok(e), tok(r), autojunk=False)
        for op, i1, i2, j1, j2 in sm.get_opcodes():
            if op != "equal":
                print(op, "EN", i1, [(x["k"], x["sp"], x["t"][:50]) for x in e[i1:i2]], "\n     RU", j1, [(x["k"], x["sp"], x["t"][:50]) for x in r[j1:j2]])
