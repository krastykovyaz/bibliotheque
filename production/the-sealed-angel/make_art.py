#!/usr/bin/env python3
"""The Sealed Angel: gathers the pictures of make_art_a..d.py (one module per painter) into art/*.svg (1600x900) and draws the two covers (3000x3000).
NAMES = all picture names, META = alt text, camera focus points and fx of every picture (read by make_book_json.py).
Run in this folder: it writes art/*.svg (render.py makes the PNGs). The violence of the book (Bela's death, the duel, the Cossack's murder) is never drawn."""
import importlib, os, sys
sys.dont_write_bytecode = True
import artlib
from artlib import *
from scenery import *
from heroes import *

MODS = [importlib.import_module(f"make_art_{k}") for k in "abcd"]
make_art_d = MODS[3]
NAMES, META = {}, {}
for m in MODS:
    for n, fn in m.PICTURES.items():
        assert n not in NAMES, n
        NAMES[n] = fn
    META.update(m.META)


def cover(lang="en"):
    S = 3000
    r = R(77)
    b = vgrad(0, 0, S, 2400, "#0e1634", "#26305e", "#6a5a7a")
    b += "".join(circ(r.uniform(0, S), r.uniform(0, 1500), r.uniform(2, 5), "#f4e8d8", op(f"{r.uniform(.3, .9):.2f}")) for _ in range(110))
    b += glow(1500, 1450, 1100, "#ffcf7a", .32)
    # snowy steppe and the lit inn at the left
    b += path("M0 2150 C500 2060 1000 2170 1600 2100 C2200 2040 2600 2160 3000 2090 L3000 3000 L0 3000 Z", "#d6dcea") + vgrad(0, 2300, S, 700, "#b8c2da", "#5a6488")
    b += path("M0 2400 C600 2340 1300 2440 2000 2380 C2500 2340 2800 2420 3000 2390 L3000 3000 L0 3000 Z", "#e8ecf6", e=op(.6))
    b += g(izba_cover(), 330, 2300, 3.4)
    # the Angel icon, large, in the middle of the sky, glowing
    ang = make_art_d.angel_icon(0, 0, 100)
    b += glow(1500, 1230, 760, "#ffd890", .45) + g(ang, 1500, 1230, 6.4)
    # snow drifting
    b += "".join(circ(r.uniform(0, S), r.uniform(0, 2700), r.uniform(3, 8), "#ffffff", op(f"{r.uniform(.25, .75):.2f}")) for _ in range(160))
    if lang == "ru":
        a, t, sub = "НИКОЛАЙ ЛЕСКОВ", [("Запечатлённый", 270), ("ангел", 330)], ["ПОВЕСТЬ · 1873"]
    else:
        a, t, sub = "NIKOLAI LESKOV", [("The Sealed", 330), ("Angel", 330)], ["A TALE · 1873"]
    txt = f'<g font-family="Lora, Georgia, serif" text-anchor="middle"><text x="1500" y="230" font-size="100" letter-spacing="30" fill="{GOLD}">{a}</text>'
    y = 2330 if False else 2330
    ty = 2150
    for w, fs in t:
        txt += f'<text x="1500" y="{ty}" font-size="{fs}" font-weight="700" fill="{CREAM}" stroke="#0e1634" stroke-width="10" paint-order="stroke">{w}</text>'; ty += fs + 10
    txt += f'<rect x="1270" y="{ty - 10}" width="460" height="6" fill="{GOLD}"/>'
    for k, w in enumerate(sub):
        txt += f'<text x="1500" y="{ty + 110 + k * 120}" font-size="78" letter-spacing="14" fill="{CREAM}" stroke="#0e1634" stroke-width="8" paint-order="stroke" opacity=".95">{w}</text>'
    return svg(b + txt + "</g>", S, S, False)


def izba_cover():
    """a small lit log inn with a snowy roof, drawn around (0,0) at the ground line, about 400 wide"""
    b = rect(-200, -190, 400, 190, "#4a3022") + "".join(rect(-200, -190 + i * 24, 400, 3, "#2a1a12", 0, op(.6)) for i in range(8))
    b += path("M-230 -190 L0 -310 L230 -190 Z", "#e8ecf6") + path("M-230 -190 L0 -300 L230 -190", "none", "#9aa4bc", 6)
    b += rect(-130, -140, 70, 70, "#ffcf6a") + rect(-100, -140, 6, 70, "#4a3022") + rect(-130, -108, 70, 6, "#4a3022")
    b += rect(40, -130, 60, 130, "#3a2418") + glow(-95, -105, 120, "#ffd890", .6)
    return b


if __name__ == "__main__":
    os.makedirs("art", exist_ok=True)
    for n, fn in NAMES.items():
        if len(sys.argv) > 1 and "covers" not in sys.argv and n not in sys.argv[1:]:
            continue
        if len(sys.argv) > 1 and sys.argv[1] == "covers":
            break
        artlib._ids[0] = 0
        open(f"art/{n}.svg", "w").write(fn())
    if len(sys.argv) == 1 or "covers" in sys.argv:
        artlib._ids[0] = 0
        open("art/cover.svg", "w").write(cover("en"))
        artlib._ids[0] = 0
        open("art/cover_ru.svg", "w").write(cover("ru"))
    print(len(NAMES), "pictures + covers")
