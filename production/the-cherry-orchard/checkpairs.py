import difflib
from units import RU, EN
for ai in range(4):
    a = [u["key"] for u in RU[ai]]; b = [u["key"] for u in EN[ai]]
    sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == "equal":
            for k in range(i2 - i1):
                r, e = RU[ai][i1 + k], EN[ai][j1 + k]
                lr, le = len(r["text"].split()), len(e["text"].split())
                if r["kind"] == "S" and (le > 2.4 * lr + 3 or le < 0.75 * lr - 2):
                    print(ai + 1, i1 + k, j1 + k, r["key"], lr, le, "\n   RU:", r["text"][:160], "\n   EN:", e["text"][:160])
