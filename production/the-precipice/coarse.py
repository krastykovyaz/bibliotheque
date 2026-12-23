#!/usr/bin/env python3
"""Rough chapter map: which stretch of the English (paragraphs, in order) belongs to each Russian chapter. Dynamic programming over monotone segmentations;
cost = difference of the proper-name profiles + a length prior (the English is a condensation, about 0.42 of the Russian length, but varies).
Only used to cut windows for the human-style second readers; writes raw/coarse_map.json {chapter: [en_gpar_from, en_gpar_to_exclusive]}."""
import json, re, math, bisect
ru = {x["part"]: x["paragraphs"] for x in json.load(open("source_clean.json", encoding="utf-8"))}
sents = json.load(open("raw/en_sents.json", encoding="utf-8"))
NAMES = [("Райск", "Raisk"), ("Вер[аыеуо]|Верочк|Вероч|Верой", "Ver[ao]|Veroshka|Verochka"), ("Марфеньк|Марфин", "Marfinka|Marfenka"), ("Татьян|Бережков", "Tatiana|Berezhkov"), ("бабушк", "[Gg]rand(?:mother|mama)|Granny"),
 ("Марк[аеуо]?\\b|Маркушк", "\\bMark\\b|Markushka"), ("Волохов", "Volokov|Volokhov"), ("Тушин", "Tushin"), ("Леонти|Козлов", "Leonti|Koslov|Kozlov"), ("Ульян", "Juliana|Ulyana"), ("Полин|Крицк", "Paulina|Kritsky"),
 ("Нил[аеуо]?\\b|Нил Андре", "\\bNiel\\b|Nil\\b"), ("Пахотин|Беловодов|Софь|Милари", "Pakhotin|Belovodov|Sophia|Sofia|Milari"), ("Аянов", "Ayanov"), ("Тит[аомуе]? Никон|Никоныч", "Tiet|Nikonich|Titus"),
 ("Викентьев", "Vikentev|Vikentyev"), ("Марин[аыуо]", "Marina"), ("Яков", "Yakob|Jacob"), ("Савел", "Savili|Saveli"), ("Егорк", "Egorka"), ("Опенкин", "Openkin"), ("Кирилов", "Kirilov"),
 ("Тычков", "Tychkov"), ("Наташ", "Natasha|Natalie"), ("Василис", "Vassilissa|Vasilisa"), ("Колчин", "Kolchino"), ("Малиновк", "Malinovka"), ("Волг", "Volga"), ("Васюков", "Vassyvkov|Vasyukov"),
 ("Шарль|Шарл", "Charles"), ("Пашутк", "Pashutka"), ("Мотьк", "Motka|Motya"), ("Петербург", "Petersburg|St\\. Petersburg"), ("Москв", "Moscow"), ("Париж", "Paris"), ("Рим\\b|Рим[еа]", "Rome"), ("губернатор", "[Gg]overnor"), ("Ватутин", "Vatutin"), ("лес|лесничий", "[Ff]orest"),
 ("обрыв", "[Pp]recipice|cliff"), ("часовн", "chapel"), ("письм", "letter"), ("гроза|гроз[ыуе]", "thunder|storm"), ("рояль|фортепьян", "piano"), ("библиотек", "librar"), ("Пушкин|Гомер|Гете|Шекспир|Байрон", "Pushkin|Homer|Goethe|Shakespeare|Byron")]
RU = [re.compile(a) for a, b in NAMES]; EN = [re.compile(b) for a, b in NAMES]
def vec(texts, rx): t = " ".join(texts); return [float(len(r.findall(t))) for r in rx]
chs = list(ru)
VR = [vec(ru[c], RU) for c in chs]; LR = [float(sum(len(p.split()) for p in ru[c])) for c in chs]
# English paragraphs (global)
gp = {}
for s in sents: gp.setdefault(s["gpar"], []).append(s["text"])
npar = len(gp); VE = [vec(gp[i], EN) for i in range(npar)]; LE = [float(sum(len(t.split()) for t in gp[i])) for i in range(npar)]
CV = [[0.0] * len(NAMES)]
for v in VE: CV.append([x + y for x, y in zip(CV[-1], v)])
CL = [0.0]
for l in LE: CL.append(CL[-1] + l)
def cost(c, a, b):
    ve = [x - y for x, y in zip(CV[b], CV[a])]; le = CL[b] - CL[a]; vr = VR[c]
    pr = (le + 150) / (0.42 * LR[c] + 150); lp = abs(math.log(pr)) * 1.0
    na, nb = math.sqrt(sum(x * x for x in vr)), math.sqrt(sum(x * x for x in ve))
    if na == 0 and nb == 0: sim = 0.5
    elif na == 0 or nb == 0: sim = 0.0
    else: sim = sum(x * y for x, y in zip(vr, ve)) / (na * nb)
    # name counts expected to scale with the English length: compare shares
    return (1 - sim) * 1.5 + lp * 1.2 + (0.6 if le == 0 else 0)
N = len(chs); cumR = [0.0]
for l in LR: cumR.append(cumR[-1] + l)
tot = CL[-1]
# boundary b_c (end of chapter c, exclusive, in English paragraph units) must stay within a window around the proportional position
def exp_end(c): return bisect.bisect_left(CL, tot * cumR[c + 1] / cumR[-1])
W = 340
INF = 1e18
D = [dict() for _ in range(N + 1)]; D[0][0] = (0, None)
for c in range(N):
    lo = max(0, int(exp_end(c)) - W); hi = min(npar, int(exp_end(c)) + W)
    if c == N - 1: lo = hi = npar
    for b in sorted(set(list(range(lo, hi + 1, 4)) + ([npar] if hi == npar else []))):
        best, arg = INF, None
        for a, (v, _) in D[c].items():
            if a > b or b - a > 700 or (c == 0 and False): continue
            x = v + cost(c, a, b)
            if x < best: best, arg = x, a
        if arg is not None: D[c + 1][b] = (best, arg)
b = npar; seg = []
for c in range(N, 0, -1):
    a = D[c][b][1]; seg.append((chs[c - 1], a, b)); b = a
seg = seg[::-1]
json.dump({c: [a, b] for c, a, b in seg}, open("raw/coarse_map.json", "w"), indent=0)
for c, a, b in seg: print(c, a, b, int(sum(LE[a:b])), int(LR[chs.index(c)]), "|", " ".join(gp[a])[:70] if a < b else "")
