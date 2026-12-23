import re
from parse_all import *
PAUSE = re.compile(r"^\(?\s*(Пауза|Молчание|Долгая пауза|Короткая пауза|A pause|Pause|A long pause)\.?\s*\)?\.?$", re.I)
def paren(t, lang):
    t = t.strip()
    return "(" + t.strip("[]() ").rstrip(".") + ".)" if t else ""
def normalize(items, lang):
    # 0. setting = leading N's joined
    res = []
    i = 0
    first = []
    while i < len(items) and items[i]["k"] == "N":
        first.append(items[i]["t"]); i += 1
    res.append({"k": "N", "sp": "", "dir": "", "t": " ".join(first), "setting": True})
    rest = items[i:]
    # 1. pure pauses -> inline into the previous unit
    tmp = []
    for it in rest:
        if it["k"] == "N" and PAUSE.match(it["t"].strip("[]")):
            if tmp: tmp[-1] = {**tmp[-1], "t": tmp[-1]["t"] + " (" + ("Пауза" if lang == "ru" else "A pause") + ".)"}
            continue
        tmp.append(it)
    # 2/3/4. merge continuations
    out = res
    k = 0
    while k < len(tmp):
        it = dict(tmp[k]); k += 1
        if it["k"] == "S":
            while k < len(tmp):
                # gather following N* then C or same-speaker S
                j = k; ns = []
                while j < len(tmp) and tmp[j]["k"] == "N": ns.append(tmp[j]); j += 1
                if j < len(tmp) and tmp[j]["k"] == "C":
                    it["t"] += "".join(" (" + n["t"].strip("[] ").rstrip(".") + ".)" for n in ns) + " " + tmp[j]["t"]; k = j + 1; continue
                if ns and j < len(tmp) and tmp[j]["k"] == "S" and tmp[j]["sp"] == it["sp"] and not tmp[j]["dir"]:
                    it["t"] += "".join(" (" + n["t"].strip("[] ").rstrip(".") + ".)" for n in ns) + " " + tmp[j]["t"]; k = j + 1; continue
                if not ns and j < len(tmp) and tmp[j]["k"] == "C": pass
                break
            out.append(it)
        else:
            out.append(it)
    return out
if __name__ == "__main__":
    import difflib, sys
    E, R = en_items(), ru_items()
    def tok(items): return [(x["k"] + x["sp"]) for x in items]
    for a in E:
        e, r = normalize(E[a], "en"), normalize(R[a], "ru")
        print("=====", a, len(e), len(r))
        sm = difflib.SequenceMatcher(None, tok(e), tok(r), autojunk=False)
        for op, i1, i2, j1, j2 in sm.get_opcodes():
            if op != "equal":
                print(op, "EN", i1, [(x["k"], x["sp"], x["t"][:60]) for x in e[i1:i2]], "\n     RU", j1, [(x["k"], x["sp"], x["t"][:60]) for x in r[j1:j2]])
