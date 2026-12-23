import json, math, re
from align import *
def words(s): return max(1, len(re.findall(r"\w+", s)))
def sp_en(g): return " ".join([g[0]["t"]] + g[0].get("more", []))
def sp_ru(g): return " ".join(u["t"] for u in g if u["k"] in ("sp", "cont"))
def nw(R, E, tweak=None):
    R = [g for g in R]; n, m = len(R), len(E)
    sr = [SPK[g[0]["name"]] if g[0]["k"] == "sp" else "-" for g in R]; se = [g[0]["who"] if g[0]["k"] == "sp" else "-" for g in E]
    GAP = -2.5
    def sc(i, j):
        if sr[i] != se[j]: return None
        r = words(sp_en(E[j])) / words(sp_ru(R[i]))
        return 1.0 - abs(math.log(r / 1.25)) * 1.2
    D = [[0.0] * (m + 1) for _ in range(n + 1)]; B = [[None] * (m + 1) for _ in range(n + 1)]
    for i in range(1, n + 1): D[i][0] = i * GAP; B[i][0] = "u"
    for j in range(1, m + 1): D[0][j] = j * GAP; B[0][j] = "l"
    for i in range(1, n + 1):
        for j in range(1, m + 1):
            best, bb = D[i - 1][j] + GAP, "u"
            if D[i][j - 1] + GAP > best: best, bb = D[i][j - 1] + GAP, "l"
            s = sc(i - 1, j - 1)
            if s is not None and D[i - 1][j - 1] + s > best: best, bb = D[i - 1][j - 1] + s, "d"
            D[i][j], B[i][j] = best, bb
    i, j, out = n, m, []
    while i or j:
        b = B[i][j]
        if b == "d": out.append((i - 1, j - 1)); i -= 1; j -= 1
        elif b == "u": out.append((i - 1, None)); i -= 1
        else: out.append((None, j - 1)); j -= 1
    return out[::-1]
if __name__ == "__main__":
    for p in "I II III IV".split():
        R, E = ru_groups(p), en_groups(p)
        for a, b in nw(R, E):
            if a is None or b is None:
                print(p, "UNMATCHED", "RU", a, SPK[R[a][0]["name"]] if a is not None and R[a][0]["k"]=="sp" else "", sp_ru(R[a])[:100] if a is not None else "", "| EN", b, E[b][0].get("who") if b is not None else "", sp_en(E[b])[:100] if b is not None else "")
            else:
                r = words(sp_en(E[b])) / words(sp_ru(R[a]))
                if r > 2.2 or r < 0.8: print(p, "RATIO %.2f" % r, a, b, sp_ru(R[a])[:70], "||", sp_en(E[b])[:70])
