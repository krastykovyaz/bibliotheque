"""The two covers (3000x3000): a little room of small windows onto tiny scenes (the poems), an old oak, a lamp."""
from artx import *


def cover(lang="en"):
    S = 3000
    b = rect(0, 0, S, S, "#15101c") + vgrad(0, 0, S, 2300, "#1a1430", "#3a2646", "#7a4a56")
    r = R(77)
    b += "".join(circ(r.uniform(0, S), r.uniform(0, 1500), r.uniform(2, 5), "#f4e8d8", op(f"{r.uniform(.3, .9):.2f}")) for _ in range(110))
    b += circ(2350, 1000, 160, "#f2e6cc") + glow(2350, 1000, 700, "#f0d8b0", .25)
    b += path("M0 2250 C500 2180 1000 2260 1500 2200 C2000 2140 2500 2230 3000 2190 L3000 3000 L0 3000 Z", "#150e16")
    # an old oak, centered
    oak = path("M-90 0 C-70 -160 -100 -260 -60 -360 C-120 -440 -240 -420 -300 -520 C-360 -640 -200 -740 -60 -700 C0 -760 160 -760 220 -680 C380 -660 400 -500 300 -430 C260 -380 140 -400 90 -350 C70 -260 100 -140 110 0 Z", "#2a1c18") + "".join(ell(-200 + i * 70, -640 + (i % 3) * 36, 100, 70, ["#3a4a34", "#4a5a3a", "#2e3e2c"][i % 3]) for i in range(7)) + "".join(ell(-120 + i * 80, -520 + (i % 2) * 40, 80, 56, ["#2e3e2c", "#3a4a34"][i % 2]) for i in range(5))
    b += g(oak, 1500, 2350, 3.0)
    # little lit windows (the poems) hanging among the branches
    for x, y, c in ((900, 1180, "#ffd98a"), (1160, 900, "#ffc873"), (1500, 1000, "#fff0c0"), (1820, 880, "#ffc873"), (2080, 1150, "#ffd98a"), (1300, 1260, "#ffe8b0"), (1700, 1280, "#ffd27a")):
        b += glow(x, y, 120, c, .5) + rect(x - 26, y - 34, 52, 68, c, 6) + line(x, y - 34, x, y + 34, "#3a2a20", 4) + line(x - 26, y, x + 26, y, "#3a2a20", 4)
    b += g(man(0, 0, 1.0, 1, "#2a2a38", "#181824", BROWN, "short", arm=[(20, 70), (30, 110)], tilt=6), 760, 2900, 3.2) + g(woman(0, 0, 1, -1, "#3a2a3a", "#2a1a14", "long", arm=[(30, 70), (50, 60)]), 2260, 2900, 3.1)
    if lang == "ru":
        a, t, sub = "ИВАН ТУРГЕНЕВ", [("Стихотворения", 300), ("в прозе", 300)], ["1878 — 1882"]
    else:
        a, t, sub = "IVAN TURGENEV", [("Poems", 340), ("in Prose", 340)], ["SENILIA · 1878 – 1882"]
    txt = f'<g font-family="Lora, Georgia, serif" text-anchor="middle"><text x="1500" y="250" font-size="100" letter-spacing="30" fill="{GOLD}">{a}</text>'
    y = 520
    for w, fs in t:
        txt += f'<text x="1500" y="{y}" font-size="{fs}" font-weight="700" fill="{CREAM}">{w}</text>'; y += fs + 10
    txt += f'<rect x="1270" y="{y}" width="460" height="6" fill="{GOLD}"/>'
    for k, w in enumerate(sub):
        txt += f'<text x="1500" y="{y + 130 + k * 120}" font-size="78" letter-spacing="14" fill="{CREAM}" opacity=".88">{w}</text>'
    return svg(b + txt + "</g>", S, S, False)
