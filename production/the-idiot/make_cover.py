#!/usr/bin/env python3
"""Covers of The Idiot: art/cover.svg (EN) and art/cover_ru.svg (RU), 3000x3000. A foggy Petersburg canal at dusk, a gas lamp, tall house fronts with a few lit windows, a lone figure in a cloak on the bridge."""
import os, sys
sys.dont_write_bytecode = True
import artlib
from artlib import *
from chars import myshkin

S = 3000


def scene():
    k = S / 1600
    r = R(7)
    b = rect(0, -200, 1600, 300, "#141a2a") + vgrad(0, 0, 1600, 1100, "#141a2a", "#2a3452", "#6a6a82", "#c8a080")
    # house fronts along the canal, far and near
    for x0, w, h, col in ((0, 260, 560, "#2a2e44"), (240, 220, 500, "#343852"), (440, 280, 600, "#2a2e44"), (700, 200, 470, "#3a3e58"), (880, 260, 560, "#2a2e44"), (1120, 240, 520, "#343852"), (1340, 300, 620, "#262a40")):
        b += rect(x0, 1000 - h, w, h, col)
        for yy in range(1000 - h + 50, 940, 78):
            for xx in range(x0 + 28, x0 + w - 36, 58):
                lit = r.random() < .16
                b += rect(xx, yy, 26, 42, "#f2c878" if lit else "#1c2034", 2)
                if lit: b += glow(xx + 13, yy + 21, 70, "#ffc873", .28)
    b += rect(0, 1000, 1600, 80, "#1a1e30")
    # fog bands
    for y, o in ((720, .22), (840, .3), (960, .35)):
        b += rect(0, y, 1600, 120, "#b8b4c4", 0, op(o))
    # canal water with reflections
    b += vgrad(0, 1020, 1600, 700, "#1c2238", "#0e121e")
    for xx in range(60, 1600, 130): b += rect(xx, 1060 + (xx % 7) * 12, 90, 5, "#e8c080", 0, op(".25"))
    # bridge
    b += path("M0 1080 Q800 880 1600 1080 L1600 1130 Q800 940 0 1130 Z", "#2a2630")
    b += rect(0, 1130, 1600, 20, "#1a1620")
    for xx in range(40, 1600, 90): b += rect(xx, 1010 - 130 * (1 - ((xx - 800) / 800) ** 2) * 0 - int(120 * (1 - ((xx - 800) / 800) ** 2)), 8, 70, "#14121a")
    # gas lamp
    b += rect(1180, 700, 14, 330, "#14121a") + rect(1170, 690, 34, 40, "#f6dca0") + glow(1187, 710, 340, "#ffd890", .55) + path("M1166 690 L1187 668 L1208 690 Z", "#14121a")
    # the lone figure on the bridge
    b += myshkin(820, 962, 1.25, 1)
    # a cab far left
    b += g(horse(0, 0, .45, -1, "#2a2018"), 330, 1015, 1.0)
    return g(b, 0, 260, k)


def cover(lang):
    b = rect(0, 0, S, S, "#0e1220") + scene()
    if lang == "ru":
        a, t, sub = "ФЁДОР ДОСТОЕВСКИЙ", [("Идиот", 420)], "РОМАН · 1868–1869"
    else:
        a, t, sub = "FYODOR DOSTOEVSKY", [("The Idiot", 380)], "A NOVEL · 1868–1869"
    txt = f'<g font-family="Lora, Georgia, serif" text-anchor="middle"><text x="1500" y="260" font-size="100" letter-spacing="22" fill="{GOLD}">{a}</text>'
    y = 640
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
