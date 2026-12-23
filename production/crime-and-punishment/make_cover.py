#!/usr/bin/env python3
"""Covers of Crime and Punishment: art/cover.svg (EN) and art/cover_ru.svg (RU), 3000x3000. A Petersburg canal at dusk under a dim yellow sky, a lone figure in a hat on the stone bridge seen from behind, one lit window in a tall tenement, a far cupola."""
import os, sys
sys.dont_write_bytecode = True
import artlib
from artlib import *

S = 3000


def figure(x, y, s):
    """A slender man in a round hat, from behind (feet at x, y)."""
    c = "#15131a"
    b = path("M-14 -150 L-16 0 M14 -150 L16 0", "none", c, 22) + ell(-16, -2, 22, 8, c) + ell(16, -2, 22, 8, c)
    b += path("M-34 -300 C-40 -250 -32 -190 -26 -140 L26 -140 C34 -190 40 -250 34 -300 C20 -318 -20 -318 -34 -300 Z", "#2a3028")
    b += path("M-34 -290 L-48 -190 M34 -290 L48 -190", "none", "#2a3028", 14) + circ(-48, -186, 8, "#c89a7e") + circ(48, -186, 8, "#c89a7e")
    b += rect(-9, -330, 18, 24, "#c89a7e") + ell(0, -348, 21, 25, "#2a2018")
    b += ell(0, -372, 34, 7, c) + path("M-22 -370 C-22 -402 22 -402 22 -370 Z", c)
    return g(b, x, y, s)


def scene():
    k = S / 1600
    b = vgrad(0, 0, 1600, 1100, "#2a2616", "#5e5226", "#a88c3c", "#d8b85a", "#e8c872")
    b += glow(900, 960, 520, "#f2d890", .5)
    r = R(5)
    b += "".join(ell(r.uniform(0, 1600), r.uniform(520, 900), r.uniform(120, 260), 12, "#c8a850", op(f"{r.uniform(.15, .3):.2f}")) for _ in range(9))
    # far skyline with a cupola
    sk = "#4a3e2a"
    b += rect(560, 960, 1040, 160, sk) + "".join(rect(x, 960 - h, w, h + 20, sk) for x, w, h in ((600, 90, 40), (700, 70, 70), (800, 120, 30), (1000, 100, 60), (1130, 80, 30), (1400, 110, 50), (1500, 100, 80)))
    b += rect(1228, 860, 44, 120, "#4a3e2a") + path("M1214 872 C1214 800 1250 770 1250 770 C1250 770 1286 800 1286 872 Z", "#3c3220") + rect(1246, 730, 8, 44, "#3c3220") + rect(1234, 744, 32, 6, "#3c3220")
    b += rect(1245, 706, 10, 28, "#3c3220") + circ(1250, 764, 5, "#d8b060")
    # the tall tenement on the left, with one lit window
    b += rect(40, 700, 470, 520, "#3a3226") + rect(30, 690, 490, 24, "#2c261c") + path("M30 690 L520 690 L520 700 L30 700 Z", "#241f18")
    for row in range(5):
        for col in range(5):
            wx, wy = 76 + col * 88, 740 + row * 92
            lit = (row, col) == (2, 3)
            b += rect(wx, wy, 44, 62, "#f6c860" if lit else "#1c1812") + (line(wx + 22, wy, wx + 22, wy + 62, "#3a3226", 3) + line(wx, wy + 30, wx + 44, wy + 30, "#3a3226", 3) if lit else rect(wx + 4, wy + 4, 36, 54, "#26211a"))
    b += glow(76 + 3 * 88 + 22, 740 + 2 * 92 + 30, 240, "#ffd070", .6)
    b += rect(220, 1120, 80, 100, "#1c1812")
    # a lower building on the right side of the canal
    b += rect(1260, 900, 340, 340, "#352c20") + "".join(rect(1290 + c * 62, 940 + rr * 80, 34, 48, "#1c1812") for c in range(5) for rr in range(3))
    # the canal water
    b += vgrad(0, 1220, 1600, 380, "#2a2a22", "#16171a", "#0e0f12")
    b += "".join(rect(x, y, w, 6, "#e0b858", 0, op(f"{o:.2f}")) for x, y, w, o in ((780, 1250, 240, .5), (830, 1290, 140, .4), (700, 1330, 300, .35), (900, 1380, 180, .3), (760, 1440, 90, .25)))
    b += rect(150, 1300, 40, 6, "#f6c860", 0, op(".45")) + rect(130, 1340, 80, 6, "#f6c860", 0, op(".3"))
    # the stone bridge: deck, parapets, arch
    b += rect(320, 1170, 1030, 70, "#4a4034") + path("M340 1240 L1330 1240 L1330 1360 L340 1360 Z", "#3a3228")
    b += path("M470 1360 C470 1230 1200 1230 1200 1360 Z", "#0e0f12") + path("M470 1360 C470 1245 1200 1245 1200 1360", "none", "#2a241c", 10)
    b += rect(300, 1120, 1070, 50, "#5a4e3e") + rect(290, 1106, 1090, 20, "#6a5c48")
    b += "".join(rect(x, 1122, 4, 46, "#00000040") for x in range(340, 1370, 90))
    b += rect(30, 1220, 290, 150, "#2a2418") + rect(1350, 1220, 250, 150, "#2a2418") + rect(30, 1200, 300, 24, "#4a4034") + rect(1350, 1200, 250, 24, "#4a4034")
    b += "".join(rect(x, 1228, 70, 3, "#00000050") for x in range(40, 330, 90)) + "".join(rect(x, 1228, 70, 3, "#00000050") for x in range(1360, 1600, 90))
    # the reflection of the figure and the lone figure on the bridge
    b += ell(860, 1450, 20, 90, "#0a0a0c", op(".55"))
    b += figure(860, 1170, 1.0)
    b += glow(860, 1050, 260, "#f2d890", .18)
    # a street lamp, unlit, on the embankment
    b += rect(1450, 960, 10, 245, "#14120e") + rect(1436, 940, 38, 28, "#14120e") + path("M1432 940 L1455 918 L1478 940 Z", "#14120e") + rect(1442, 946, 26, 16, "#e8c870", 0, op(".55"))
    # foreground embankment edge
    b += rect(0, 1560, 1600, 40, "#0a0a0c")
    return g(b, 0, 0, k)


def cover(lang):
    b = rect(0, 0, S, S, "#0e0c08") + scene()
    b += vgrad(0, 0, S, 1300, "#0a0804", "#0a0804").replace('stop-color="#0a0804"', 'stop-color="#0a0804" stop-opacity=".0"')
    i = artlib._id()
    b += f'<defs><linearGradient id="{i}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0a0804" stop-opacity=".78"/><stop offset=".6" stop-color="#0a0804" stop-opacity=".35"/><stop offset="1" stop-color="#0a0804" stop-opacity="0"/></linearGradient></defs><rect x="0" y="0" width="{S}" height="1250" fill="url(#{i})"/>'
    if lang == "ru":
        a, t, sub = "ФЁДОР ДОСТОЕВСКИЙ", [("Преступление", 260), ("и наказание", 290)], "РОМАН · 1866"
    else:
        a, t, sub = "FYODOR DOSTOEVSKY", [("Crime and", 310), ("Punishment", 300)], "A NOVEL · 1866"
    txt = f'<g font-family="Lora, Georgia, serif" text-anchor="middle"><text x="1500" y="230" font-size="100" letter-spacing="24" fill="{GOLD}">{a}</text>'
    y = 520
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
