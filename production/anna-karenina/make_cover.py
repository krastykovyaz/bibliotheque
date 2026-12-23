#!/usr/bin/env python3
"""Covers of Anna Karenina: art/cover.svg (EN) and art/cover_ru.svg (RU), 3000x3000. A winter night at a country station: two rails running into a snowstorm, the lamp of an oncoming engine, a platform lantern, a lone figure in black far on the platform with a small red bag at her feet."""
import os, sys, math
sys.dont_write_bytecode = True
import artlib
from artlib import *
GOLD, CREAM = "#d9b25f", "#f3ead6"
S = 3000

def scene():
    k = S / 1600
    r = R(11)
    b = vgrad(0, 0, 1600, 1500, "#121a30", "#25304e", "#46506e", "#8a7e86")
    b += "".join(circ(r.uniform(0, 1600), r.uniform(0, 400), r.uniform(1, 2.2), "#f1e8d8", op(f"{r.uniform(.25, .7):.2f}")) for _ in range(40))
    b += hill(1010, "#2a3248", 7, 16, 1600, 1600)
    # snowy ground
    b += vgrad(0, 1010, 1600, 700, "#cfd4e0", "#8e96ac")
    # rails to the vanishing point (800,1010)
    for dx in (-300, 300):
        b += path(f"M800 1010 L{800+dx*3.2:.0f} 1600 L{800+dx*3.2+34:.0f} 1600 L800 1010 Z", "#2a2a36")
    for i in range(14):
        t = (i + 1) / 14; y = 1010 + 590 * t ** 1.6; w = 40 + 1250 * t ** 1.6
        b += rect(800 - w / 2, y, w, 6 + 18 * t ** 1.6, "#3d3436", 0)
    # engine lamp far away, with beam and glow
    b += glow(800, 1000, 520, "#ffe2a0", .75) + glow(800, 1000, 150, "#fff7dc", .95)
    b += path("M800 1000 L330 1600 L1270 1600 Z", "#fff0c0", e=op(.10))
    b += rect(768, 960, 64, 70, "#1a1a22", 4) + circ(800, 998, 22, "#fffbe8")
    # platform on the left with lantern and the figure
    b += path("M-20 1260 L560 1190 L560 1600 L-20 1600 Z", "#4a4658") + path("M-20 1260 L560 1190 L560 1216 L-20 1292 Z", "#6a6478")
    b += rect(366, 780, 14, 410, "#1a1a22") + path("M340 780 L406 780 L394 730 L352 730 Z", "#1a1a22")
    b += glow(373, 756, 300, "#ffc873", .7) + rect(356, 742, 34, 30, "#ffd98a")
    fig = woman(0, 0, 1, 1, dress="#16141c", hair="#16101a", style="bun", wide=1.0, arm=[(10, 60), (14, 100)], arm2=[(-4, 58), (6, 100)])
    b += g(fig, 190, 1250, .82, 1)
    b += rect(250, 1232, 40, 28, "#b0322e", 8) + path("M255 1232 Q270 1208 285 1232", "none", "#7a1f1c", 4)
    # snow in the air
    for _ in range(240):
        x, y = r.uniform(0, 1600), r.uniform(0, 1600); b += circ(x, y, r.uniform(1.5, 5), "#ffffff", op(f"{r.uniform(.35, .85):.2f}"))
    return g(b, 0, 270, k)

def cover(lang):
    b = rect(0, 0, S, S, "#0e1218") + scene()
    if lang == "ru":
        a, t, sub = "ЛЕВ ТОЛСТОЙ", [("Анна", 300), ("Каренина", 300)], "РОМАН · 1875—1877"
    else:
        a, t, sub = "LEO TOLSTOY", [("Anna", 300), ("Karenina", 300)], "A NOVEL · 1875—1877"
    txt = f'<g font-family="Lora, Georgia, serif" text-anchor="middle"><text x="1500" y="230" font-size="100" letter-spacing="24" fill="{GOLD}">{a}</text>'
    y = 520
    for w, fs in t:
        txt += f'<text x="1500" y="{y}" font-size="{fs}" font-weight="700" fill="{CREAM}">{w}</text>'; y += fs + 10
    txt += f'<rect x="1270" y="{y-10}" width="460" height="6" fill="{GOLD}"/>'
    txt += f'<text x="1500" y="{y + 100}" font-size="74" letter-spacing="12" fill="{CREAM}" opacity=".9">{sub}</text>'
    return svg(b + txt + "</g>", S, S, False)

if __name__ == "__main__":
    os.makedirs("art", exist_ok=True)
    for name, lang in (("cover", "en"), ("cover_ru", "ru")):
        artlib._ids[0] = 0
        open(f"art/{name}.svg", "w").write(cover(lang))
    print("covers written")
