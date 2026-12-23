#!/usr/bin/env python3
"""Covers of Oblomov: art/cover.svg (EN) and art/cover_ru.svg (RU), 3000x3000. A tall window with the grey-blue Petersburg evening, the sofa with the wine-red Persian dressing-gown thrown over its arm, a pair of soft slippers on the rug, a cobweb in the corner and a round table with a plate."""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import artlib
from artlib import *
S = 3000

def scene():
    k = S / 1600; r = R(4)
    b = rect(0, -200, 1600, 1500, "#3a2c30") + "".join(rect(x, 0, 12, 1000, "#463640", 0, op(.5)) for x in range(20, 1600, 90))
    b += rect(0, 880, 1600, 300, "#4a3226") + rect(0, 860, 1600, 24, "#2a1c16")
    # tall window with a view of roofs at dusk
    b += rect(560, 120, 480, 620, "#241a1c", 10) + vgrad(580, 140, 440, 580, "#8a9ab8", "#d0b8a8")
    for xx, hh, ww in ((590, 120, 90), (680, 190, 110), (790, 100, 90), (880, 160, 100), (975, 110, 40)):
        b += rect(xx, 720 - hh, ww, hh, "#2e2a3c") + rect(xx + 20, 720 - hh + 24, 16, 22, "#f0cc82")
    b += rect(796, 140, 8, 580, "#241a1c") + rect(580, 400, 440, 8, "#241a1c")
    b += path("M560 120 Q500 400 470 740 L560 740 Z", "#6a2a34") + path("M1040 120 Q1100 400 1130 740 L1040 740 Z", "#6a2a34")
    b += glow(800, 400, 520, "#e8d0b0", .22)
    # sofa
    x0, y0, w = 280, 930, 780
    b += rect(x0, y0 - 230, w, 120, "#6a5236", 30) + rect(x0 - 30, y0 - 180, 60, 180, "#6a5236", 20) + rect(x0 + w - 30, y0 - 180, 60, 180, "#6a5236", 20)
    b += rect(x0, y0 - 120, w, 84, "#86683e", 16) + rect(x0 + 10, y0 - 38, w - 20, 34, "#3a2a20", 6)
    # the dressing-gown over the arm and the seat
    b += path(f"M{x0+w-40} {y0-200} C{x0+w+20} {y0-170} {x0+w+30} {y0-60} {x0+w-10} {y0-10} L{x0+w-190} {y0-20} C{x0+w-150} {y0-80} {x0+w-130} {y0-140} {x0+w-150} {y0-190} Z", "#7a2e3a")
    b += path(f"M{x0+w-190} {y0-20} L{x0+w-40} {y0-110} L{x0+w-10} {y0-10} Z", "#8e3a46")
    b += path(f"M{x0+w-150} {y0-190} C{x0+w-110} {y0-210} {x0+w-70} {y0-206} {x0+w-40} {y0-200}", "none", "#c79a4a", 6)
    # the soft slippers on the rug
    b += ell(700, 1040, 380, 40, "#5a2a2c", op(.8)) + ell(700, 1040, 330, 28, "#6e3434")
    for dx in (0, 120):
        b += path(f"M{560+dx} 1040 C{560+dx} 1000 {600+dx} 990 {650+dx} 1000 C{690+dx} 1010 {690+dx} 1040 {650+dx} 1046 Z", "#3a2a22") + path(f"M{580+dx} 1000 C{600+dx} 982 {640+dx} 984 {650+dx} 1000", "none", "#7a5a3a", 5)
    # round table with a plate, a glass and crumbs, at the right
    b += ell(1250, 830, 180, 36, "#2a1c16") + rect(1236, 830, 28, 150, "#2a1c16") + ell(1250, 980, 90, 14, "#1e1410")
    b += ell(1250, 820, 150, 26, "#cdbd9e") + ell(1250, 812, 70, 12, "#efe6d2") + ell(1250, 810, 44, 7, "#d8c8a0")
    b += rect(1170, 760, 26, 52, "#9ab0c0", 4, op(.8)) + rect(1296, 780, 40, 36, "#d9c9a8", 6)
    # cobweb in the corner
    for a in (0, 22, 45, 68, 90):
        import math
        b += line(0, 0, 150 * math.cos(math.radians(a)), 150 * math.sin(math.radians(a)), "#c8c4b8", 2, op(.7))
    b = b.replace("</g>", "</g>")
    cw = ""
    for a in (0, 22, 45, 68, 90):
        cw += line(1600, 0, 1600 - 190 * math.cos(math.radians(a)), 190 * math.sin(math.radians(a)), "#c8c4b8", 2, op(.65))
    for rr in (60, 110, 160):
        cw += path(f"M{1600-rr} 0 Q{1600-rr*.8:.0f} {rr*.55:.0f} {1600-rr*.5:.0f} {rr*.86:.0f} Q{1600-rr*.2:.0f} {rr*.97:.0f} 1600 {rr}", "none", "#c8c4b8", 1.8, op(.6))
    b += cw
    # dust motes in the window light
    for _ in range(40): b += circ(600 + r.random() * 440, 160 + r.random() * 540, 2 + r.random() * 2.5, "#fff2d0", op(.5))
    return g(b, 0, 880, k)

def cover(lang):
    b = rect(0, 0, S, S, "#2a1e24") + scene()
    if lang == "ru": a, t, sub = "ИВАН ГОНЧАРОВ", [("Обломов", 330)], "РОМАН · 1859"
    else: a, t, sub = "IVAN GONCHAROV", [("Oblomov", 330)], "A NOVEL · 1859"
    txt = f'<g font-family="Lora, Georgia, serif" text-anchor="middle"><text x="1500" y="230" font-size="96" letter-spacing="22" fill="{GOLD}">{a}</text>'
    y = 560
    for w, fs in t:
        txt += f'<text x="1500" y="{y}" font-size="{fs}" font-weight="700" fill="{CREAM}">{w}</text>'; y += fs + 10
    txt += f'<rect x="1270" y="{y}" width="460" height="6" fill="{GOLD}"/>'
    txt += f'<text x="1500" y="{y + 110}" font-size="70" letter-spacing="12" fill="{CREAM}" opacity=".9">{sub}</text>'
    return svg(b + txt + "</g>", S, S, False)

if __name__ == "__main__":
    os.makedirs("art", exist_ok=True)
    for name, lang in (("cover", "en"), ("cover_ru", "ru")):
        artlib._ids[0] = 0
        open(f"art/{name}.svg", "w").write(cover(lang))
    print("covers written")
