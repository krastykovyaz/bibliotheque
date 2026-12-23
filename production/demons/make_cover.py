#!/usr/bin/env python3
"""Covers of Demons: art/cover.svg (EN) and art/cover_ru.svg (RU), 3000x3000. A snowbound night road, a lone troika lantern, a glow of fire on the horizon, dark shapes whirling in the storm (Pushkin's epigraph)."""
import os, sys
sys.dont_write_bytecode = True
import artlib
from artlib import *
S = 3000

def scene():
    k = S / 1600
    r = R(7)
    b = rect(0, -200, 1600, 300, "#0c0e18") + vgrad(0, 0, 1600, 1100, "#0c0e18", "#1c2038", "#3a3450", "#6a4a4a")
    b += "".join(circ(r.uniform(0, 1600), r.uniform(0, 420), r.uniform(.8, 2.2), "#f0e6d4", op(f"{r.uniform(.25, .8):.2f}")) for _ in range(70))
    b += circ(1180, 600, 54, "#ece0c0", op(".9")) + glow(1180, 600, 300, "#d8d0e8", .22)
    # swirling dark shapes
    for i in range(14):
        x, y, s = r.uniform(120, 1480), r.uniform(430, 760), r.uniform(.6, 1.6)
        b += path(f"M{x:.0f} {y:.0f} C{x+40*s:.0f} {y-60*s:.0f} {x+90*s:.0f} {y+20*s:.0f} {x+130*s:.0f} {y-30*s:.0f} C{x+90*s:.0f} {y+50*s:.0f} {x+40*s:.0f} {y+10*s:.0f} {x:.0f} {y:.0f} Z", "#0a0a12", e=op(f"{r.uniform(.35,.7):.2f}"))
    b += hill(930, "#2a2c44", 31, 24, 1600, 1600) + glow(260, 940, 360, "#ff8a40", .35) + glow(260, 940, 160, "#ffc060", .35)
    b += hill(980, "#1c1e32", 32, 20, 1600, 1600)
    # church and a few houses
    b += rect(1120, 880, 70, 120, "#14162a") + path("M1110 880 L1155 800 L1200 880 Z", "#14162a") + rect(1150, 770, 10, 40, "#14162a")
    b += "".join(house(x, 1000, .55, "#2a2c3e", "#14162a", False) for x in (860, 960, 1260, 1360))
    # snow ground and road
    b += vgrad(0, 1000, 1600, 800, "#8a90a8", "#d8dce8")
    b += path("M640 1600 C720 1400 760 1240 780 1010 L830 1010 C880 1240 1010 1420 1180 1600 Z", "#a0a4b8", e=op(".9"))
    # tracks
    b += path("M700 1600 C760 1400 790 1250 800 1010", "none", "#8088a0", 4) + path("M1060 1600 C940 1420 860 1250 815 1010", "none", "#8088a0", 4)
    # sleigh with lantern
    b += g(horse(0, 0, .5, 1, "#2a2220") + rect(-150, -118, 150, 54, "#3a2a24", 8) + rect(-160, -62, 170, 8, "#14121a") + man(-80, -108, .26, 1, coat="#2a2630") + circ(-176, -110, 12, "#ffd890") + glow(-176, -110, 90, "#ffd890", .6), 850, 1330, 1.0)
    # bare trees
    for x, h in ((330, 520), (470, 420), (1420, 560)):
        b += tree(x, 1120, h, "#14121a", ("#22243a", "#2a2c44", "#1c1e32"), x)
    # snow flakes
    b += "".join(circ(r.uniform(0, 1600), r.uniform(0, 1600), r.uniform(1.5, 4), "#f4f6fc", op(f"{r.uniform(.35,.85):.2f}")) for _ in range(160))
    return g(b, 0, 260, k)

def cover(lang):
    b = rect(0, 0, S, S, "#0a0c14") + scene()
    if lang == "ru":
        a, t, sub = "ФЁДОР ДОСТОЕВСКИЙ", [("Бесы", 420)], "РОМАН · 1871–1872"
    else:
        a, t, sub = "FYODOR DOSTOEVSKY", [("Demons", 400)], "A NOVEL · 1871–1872"
    txt = f'<g font-family="Lora, Georgia, serif" text-anchor="middle"><text x="1500" y="230" font-size="100" letter-spacing="24" fill="{GOLD}">{a}</text>'
    y = 560
    for w, fs in t:
        txt += f'<text x="1500" y="{y}" font-size="{fs}" font-weight="700" fill="{CREAM}">{w}</text>'; y += fs + 10
    txt += f'<rect x="1270" y="{y}" width="460" height="6" fill="{GOLD}"/>'
    txt += f'<text x="1500" y="{y + 120}" font-size="74" letter-spacing="12" fill="{CREAM}" opacity=".9">{sub}</text>'
    return svg(b + txt + "</g>", S, S, False)

if __name__ == "__main__":
    os.makedirs("art", exist_ok=True)
    for name, lang in (("cover", "en"), ("cover_ru", "ru")):
        artlib._ids[0] = 0
        open(f"art/{name}.svg", "w").write(cover(lang))
    print("covers written")
