#!/usr/bin/env python3
"""Covers of Yama: art/cover.svg (EN) and art/cover_ru.svg (RU), 3000x3000. A street of low houses at dusk, red lanterns glowing over the porches, a lone reporter walking away in the dusk."""
import os, sys
sys.dont_write_bytecode = True
import artlib
from artlib import *
from chars import platonov
S = 3000

def scene():
    k = S / 1600
    r = R(11)
    b = vgrad(0, -200, 1600, 1300, "#1a1426", "#3e2a44", "#8a4a4c", "#d68a58")
    b += ell(800, 1000, 700, 90, "#e8a868", op(.35))
    # two rows of low houses converging
    for side in (-1, 1):
        for n in range(6):
            t = n / 6
            x0 = 800 + side * (760 - 560 * t) - (0 if side > 0 else 230 - 160 * t)
            w = 230 - 160 * t; h = 330 - 200 * t; y = 1010 - 90 * t
            b += rect(x0, y - h, w, h, ["#4a3a4c", "#5a4250", "#3e3248"][n % 3])
            b += path(f"M{x0-10:.0f} {y-h:.0f} L{x0+w/2:.0f} {y-h-60*(1-t):.0f} L{x0+w+10:.0f} {y-h:.0f} Z", "#2a1e2c")
            for xx in (x0 + w * .2, x0 + w * .62):
                b += rect(xx, y - h * .66, w * .16, h * .2, "#f2c878", 2) + glow(xx + w * .08, y - h * .56, 90 * (1 - t * .6), "#ffc873", .3)
            lx = x0 + (w * .5 - 9)
            b += rect(lx, y - h * .3, 18 * (1 - t * .5), 34 * (1 - t * .5), "#e23a2c", 3) + glow(lx + 9, y - h * .3 + 17, 150 * (1 - t * .6), "#ff4030", .55)
    b += vgrad(0, 1010, 1600, 300, "#3a2838", "#140e18")
    b += path("M720 1010 L880 1010 L1000 1310 L600 1310 Z", "#e8a868", e=op(.12))
    b += platonov(800, 1190, 0.8, 1)
    return g(b, 0, 260, k)

def cover(lang):
    b = rect(0, 0, S, S, "#140e18") + scene()
    if lang == "ru":
        a, t, sub = "АЛЕКСАНДР КУПРИН", [("Яма", 520)], "РОМАН · 1909–1915"
    else:
        a, t, sub = "ALEXANDER KUPRIN", [("Yama", 520)], "THE PIT · A NOVEL · 1909–1915"
    txt = f'<g font-family="Lora, Georgia, serif" text-anchor="middle"><text x="1500" y="260" font-size="100" letter-spacing="22" fill="{GOLD}">{a}</text>'
    y = 700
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
