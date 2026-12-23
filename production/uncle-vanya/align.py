import math, re
from norm import *
def wc(x): return max(1, len(re.sub(r"[\(\[][^\)\]]*[\)\]]", "", x["t"]).split()))
RATIO = 1.32
def cost11(a, b):
    if a["sp"] != b["sp"]: return 99
    return min(abs(math.log(wc(a) / (RATIO * wc(b)))) * 0.8, 3)
def align(e, r):
    n, m = len(e), len(r); INF = 1e9
    D = [[INF] * (m + 1) for _ in range(n + 1)]; B = [[None] * (m + 1) for _ in range(n + 1)]
    D[0][0] = 0
    GAP = 2.2
    for i in range(n + 1):
        for j in range(m + 1):
            d = D[i][j]
            if d >= INF: continue
            def upd(i2, j2, c, mv):
                if i2 <= n and j2 <= m and d + c < D[i2][j2]: D[i2][j2] = d + c; B[i2][j2] = (i, j, mv)
            if i < n and j < m:
                upd(i + 1, j + 1, cost11(e[i], r[j]), "11")
            if i < n: upd(i + 1, j, GAP, "10")
            if j < m: upd(i, j + 1, GAP, "01")
            if i + 1 < n and j < m and e[i]["sp"] == e[i + 1]["sp"] == r[j]["sp"]:
                upd(i + 2, j + 1, 1.0 + min(abs(math.log((wc(e[i]) + wc(e[i + 1])) / (RATIO * wc(r[j])))) * 0.8, 3), "21")
            if j + 1 < m and i < n and r[j]["sp"] == r[j + 1]["sp"] == e[i]["sp"]:
                upd(i + 1, j + 2, 1.0 + min(abs(math.log(wc(e[i]) / (RATIO * (wc(r[j]) + wc(r[j + 1]))))) * 0.8, 3), "12")
    i, j = n, m; moves = []
    while (i, j) != (0, 0):
        pi, pj, mv = B[i][j]; moves.append((mv, pi, pj, i, j)); i, j = pi, pj
    return moves[::-1]
if __name__ == "__main__":
    E_, R_ = en_items(), ru_items()
    for a in E_:
        e = [x for x in normalize(E_[a], "en") if x["k"] == "S"]; r = [x for x in normalize(R_[a], "ru") if x["k"] == "S"]
        print("==", a, len(e), len(r))
        for mv, i, j, i2, j2 in align(e, r):
            if mv != "11":
                print(mv, "EN", i, [(x["sp"], x["t"][:60]) for x in e[i:i2]], "RU", j, [(x["sp"], x["t"][:60]) for x in r[j:j2]])
            else:
                c = cost11(e[i], r[j])
                if c > 1.2: print("  ratio", round(wc(e[i]) / wc(r[j]), 2), "EN", i, e[i]["t"][:50], "RU", j, r[j]["t"][:50])
