#!/usr/bin/env python3
"""ru_ws.json (primary) + ru_az.json (second source) -> raw/ru_base.json (the working Russian text) and raw/ru_pairs.json (every paragraph where the two
sources still differ after the mechanical az artifacts are ignored, for the readers to decide). Paragraphs only in az are added when they are real text."""
import json, re, difflib, unicodedata
ws = json.load(open("raw/ru_ws.json")); az = json.load(open("raw/ru_az.json"))
def norm(t):
    t = unicodedata.normalize("NFD", t).replace("\u0301", ""); t = unicodedata.normalize("NFC", t)
    t = t.replace("ò", "о").replace("ё", "е").replace("Ё", "Е").replace("è", "ç").replace("ç", "c").replace("ï", "i").replace("î", "i")
    t = t.replace("o", "о") if False else t
    t = t.lower().replace("чтo", "что")
    return " ".join(re.findall(r"[a-zа-я0-9]+", t))
JUNK = re.compile(r"^[—\-]+$|Комментарии|gabrielmv|^a b c d e f|^\(?комментар", re.I)
base, pairs, added, dropped = {}, [], [], []
# 3.3.XXXIV: WS lacks its heading; take the chapter split from az
for k in az:
    A = az[k]; W = ws.get(k, [])
    if k not in ws or k == "3.3.XXXIII":    # WS merges the end of XXXIII into the chapter before; az has the clean split
        base[k] = A; added.append((k, "whole chapter from az", len(A))); continue
    na, nw = [norm(p) for p in A], [norm(p) for p in W]
    sm = difflib.SequenceMatcher(None, na, nw, autojunk=False)
    out = []
    for op, i1, i2, j1, j2 in sm.get_opcodes():
        if op == "equal": out += W[j1:j2]
        elif op == "delete":      # only in az
            for p in A[i1:i2]:
                if JUNK.search(p): dropped.append((k, p[:60])); continue
                out.append(p); added.append((k, "az-only paragraph", p[:80]))
        elif op == "insert": out += W[j1:j2]; pairs.append({"chapter": k, "kind": "ws_only", "ru_par": list(range(len(out) - (j2 - j1), len(out))), "ws": W[j1:j2], "az": []})
        else:
            out += W[j1:j2]; pairs.append({"chapter": k, "kind": "differs", "ru_par": list(range(len(out) - (j2 - j1), len(out))), "ws": W[j1:j2], "az": A[i1:i2]})
    base[k] = out
print(len(pairs), "disagreements;", len(added), "az additions;", len(dropped), "dropped as junk")
for a in added[:40]: print(a)
json.dump(base, open("raw/ru_base.json", "w", encoding="utf-8"), ensure_ascii=False, indent=0)
json.dump(pairs, open("raw/ru_pairs.json", "w", encoding="utf-8"), ensure_ascii=False, indent=0)
print(sum(len(" ".join(v).split()) for v in base.values()), "words", len(base), "chapters")
