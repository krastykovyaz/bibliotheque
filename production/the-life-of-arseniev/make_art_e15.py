#!/usr/bin/env python3
"""Episode 15 of The Life of Arseniev: parts 5.XXIV - 5.XXXI (Poltava years' end, melon field, the empty rooms, the brown notebook)."""
import os, json, sys, math
sys.dont_write_bytecode = True
import artlib
from artlib import *
from chars import *

def sky(*cols): return vgrad(0, 0, W, H, *cols)
def shawl(x, y, s=1.0, col="#8a96b0"):
    return g(path("M-40 0 C-44 -40 -30 -70 -6 -86 C14 -70 30 -50 44 -10 C48 6 20 10 0 8 C-20 12 -38 8 -40 0 Z", col) + path("M-30 -10 C-10 -30 10 -30 34 -8", "none", "#00000030", 3), x, y, s)
def chair(x, y, s=1.0, col="#4a3024"):
    b = rect(-40, -90, 80, 14, col, 4) + rect(-40, -90, 10, 90, col) + rect(30, -90, 10, 90, col) + rect(-40, -200, 10, 112, col) + rect(30, -200, 10, 112, col) + rect(-40, -204, 80, 14, col, 4) + rect(-30, -170, 60, 60, "#6a4a3a")
    return g(b, x, y, s)
def melon(x, y, r, col="#7a9a4a"):
    return ell(x, y, r, r * .8, col) + path(f"M{x-r*.6:.0f} {y-r*.3:.0f} Q{x} {y-r*.9:.0f} {x+r*.6:.0f} {y-r*.3:.0f}", "none", "#4a6a2a", 3, op(.7)) + path(f"M{x-r*.8:.0f} {y+r*.1:.0f} Q{x} {y-r*.4:.0f} {x+r*.8:.0f} {y+r*.1:.0f}", "none", "#4a6a2a", 3, op(.7))

# ---------------------------------------------------------------- 1. the bedroom in the town office house, the open book
def bedroom_book():
    b = wall("#b89a6e", "#a88a5e", "#5a3a28", 640)
    b += window(1090, 110, 320, 380, ("#e8b070", "#f4cc88", "#f8dca0"), rain=False, seed=9, curtain="#d8c8a8")
    b += glow(1250, 300, 500, "#ffd890", .45)
    # the bed with a lace-trimmed pillow
    b += rect(60, 470, 560, 70, "#5a3a28", 6) + rect(60, 440, 40, 250, "#5a3a28", 6) + rect(580, 440, 40, 250, "#5a3a28", 6)
    b += rect(90, 540, 500, 120, "#c8b8a8", 14) + rect(90, 540, 500, 38, "#e8e0d0", 10)
    b += path("M110 540 C120 480 260 470 330 500 L330 545 Z", "#f4efe2") + path("M118 536 q20 -10 40 0 q20 -10 40 0 q20 -10 40 0 q20 -10 40 0", "none", "#d8cdb8", 4)
    b += rect(90, 640, 500, 20, "#7a5a4a", 6)
    # night table with the open book and a braid ribbon
    b += rect(700, 520, 230, 18, "#6a4a30", 4) + rect(716, 538, 198, 140, "#7a5232") + rect(730, 560, 170, 40, "#8a6240", 3) + circ(815, 580, 6, "#d8b060") + rect(720, 678, 18, 40, "#4a3020") + rect(892, 678, 18, 40, "#4a3020")
    b += path("M740 520 L815 494 L890 520 Z", "#f4efe2") + path("M815 494 L815 520", "none", "#c8bca0", 3) + path("M752 514 L810 500 M752 508 L808 494 M822 500 L880 514 M822 494 L878 508", "none", "#8a8070", 2)
    b += path("M850 506 q40 -20 60 10 q-30 -4 -58 -6", "#8a4a5a")
    b += path("M780 520 L760 500", "none", "#a8484a", 3)
    # toilette things on a small shelf, a brush and a mirror
    b += rect(700, 300, 220, 14, "#6a4a30") + ell(760, 288, 20, 12, "#8a6a40") + rect(800, 250, 70, 46, "#4a4a58", 4) + rect(806, 256, 58, 34, "#b8c8d0", 3)
    # a trunk and travel coat on the floor
    b += rug(520, 820, 480, "#6e3a34")
    b += rect(360, 690, 190, 90, "#5a3a24", 6) + rect(360, 720, 190, 8, "#c8a050") + rect(440, 730, 30, 20, "#c8a050", 3)
    b += alexei_man(640, 790, 1.5, 1, coat="#6a6a5a")
    b += rect(0, 0, W, H, "#3a1a0a", 0, op(.07))
    return b

# ---------------------------------------------------------------- 2. the melon field at the Tolstoyan farm, August evening
def melon_field():
    b = sky("#8aa8c0", "#e8c890", "#f6a868")
    b += glow(1180, 520, 420, "#ffd080", .6) + circ(1180, 530, 52, "#ffe4a0")
    b += hill(560, "#b8a060", 31, 16) + hill(610, "#9a9450", 32, 20)
    b += rect(0, 640, W, 260, "#9a8a48")
    b += tufts(33, 650, 890, 70, "#7a7a38")
    # a distant Ukrainian village in orchards
    for i, xx in enumerate((120, 230, 330, 440, 700, 820)):
        b += tree(xx, 600, 90 + (i % 3) * 20, seed=40 + i) + rect(xx + 30, 574, 64, 30, "#e8e0cc") + path(f"M{xx+24} 576 L{xx+62} 552 L{xx+100} 576 Z", "#c8a850")
    # melon rows with vines
    r = R(7)
    for row, y0 in enumerate((690, 745, 815)):
        b += path(f"M-20 {y0+8} Q400 {y0-10} 800 {y0+6} T1620 {y0-4}", "none", "#5a7a30", 7, op(.8))
        for i in range(9):
            x = 60 + i * 190 + r.uniform(-30, 30) + row * 40
            b += melon(x, y0 + 10 + r.uniform(-6, 6), 34 + row * 8, r.choice(("#7a9a4a", "#8aaa52", "#c8b858")))
    # the watchman's hut of poles and straw, left
    hx = 250
    b += path(f"M{hx-120} 680 L{hx} 520 L{hx+120} 680 Z", "#b8964a") + path(f"M{hx-100} 680 L{hx} 540 L{hx+100} 680", "none", "#8a6a30", 6)
    b += path(f"M{hx-50} 680 L{hx} 590 L{hx+50} 680 Z", "#2a1c14") + line(hx - 120, 680, hx - 140, 740, "#5a3a20", 8) + line(hx + 120, 680, hx + 140, 740, "#5a3a20", 8)
    # the two sitting on the ground near the hut: Alexei and the girl
    for bx in (650, 830):
        b += rect(bx - 70, 710, 140, 90, "#c8a858", 14) + path(f"M{bx-70} 740 L{bx+70} 740 M{bx-70} 770 L{bx+70} 770", "none", "#9a7a38", 3)
    b += alexei_man(650, 812, 1.5, 1, sit=True, coat="#4a3a34", arm=[(20, 50), (50, 40)])
    b += baba(830, 812, 1.45, -1, sit=True, dress="#2a2024", arm=[(14, 56), (-4, 100)])
    # long shadows
    b += ell(650, 806, 180, 10, "#3a2a20", op(.25)) + ell(840, 806, 150, 10, "#3a2a20", op(.25))
    b += rect(0, 0, W, H, "#ff9a40", 0, op(.08))
    return b

# ---------------------------------------------------------------- 3. the November night, the rain, the empty chair and the shawl
def empty_chair_night():
    b = wall("#2c2a3a", "#262434", "#22161a", 650)
    b += window(130, 110, 340, 400, ("#10141e", "#1a2030", "#222a3a"), rain=True, seed=12, curtain="#3a2230", garden=False)
    b += rain(15, 0)
    # the icon corner triangle of light in the upper left corner is suggested by a tiny lamp
    b += rect(560, 120, 70, 90, "#4a3a28", 3) + rect(568, 128, 54, 74, "#7a5a30") + circ(595, 160, 14, "#c8a050") + glow(595, 190, 70, "#ffc060", .5)
    # couch (tahta) against the wall and a bowed figure
    b += rect(560, 520, 560, 90, "#4a3040", 12) + rect(560, 470, 560, 70, "#5a3a4a", 14) + rect(540, 500, 40, 130, "#3a2230", 10) + rect(1100, 500, 40, 130, "#3a2230", 10)
    b += rect(580, 610, 16, 60, "#1a1014") + rect(1090, 610, 16, 60, "#1a1014")
    b += alexei_man(860, 668, 1.5, -1, sit=True, seat="#5a3a4a", arm=[(-10, 60), (-28, 100)], tilt=-8)
    # the table with the candle and an empty chair with the shawl
    b += table(1250, 560, 280, 150, "#6a5a52") + candle(1250, 560, 1.5)
    b += chair(1450, 780, 1.5) + shawl(1450, 640, 1.6)
    b += rug(840, 800, 520, "#3a2230")
    b += glow(1250, 480, 520, "#ffc873", .38)
    b += rect(0, 0, W, H, "#06040c", 0, op(.35))
    return b

# ---------------------------------------------------------------- 4. the brown morocco notebook, the Maritime Alps at dusk
def brown_notebook():
    b = sky("#3a4a78", "#8a7a9a", "#e8a080", "#f4c888")
    b += hill(460, "#4a4a6a", 51, 40) + hill(520, "#3a4660", 52, 30)
    b += path("M0 620 C300 590 700 600 1100 575 C1300 565 1500 580 1600 570 L1600 900 L0 900 Z", "#2a4a6a")
    b += path("M0 620 C300 590 700 600 1100 575 L1100 640 L0 700 Z", "#3a6a8a", None, 0, op(.5))
    b += glow(1000, 600, 300, "#ffd0a0", .45)
    # dark window frame around the view
    b += rect(0, 0, W, 70, "#1a1218") + rect(0, 0, 90, H, "#1a1218") + rect(1510, 0, 90, H, "#1a1218")
    b += rect(780, 70, 24, 560, "#1a1218")
    # cypresses and mimosa
    for xx, hh in ((300, 220), (360, 280), (1300, 250)):
        b += path(f"M{xx} 640 C{xx-34} 560 {xx-24} {640-hh+40} {xx} {640-hh} C{xx+24} {640-hh+40} {xx+34} 560 {xx} 640 Z", "#1e3a2c")
    # the desk
    b += rect(0, 640, W, 260, "#3a2418") + path("M0 640 L1600 640 L1600 668 L0 668 Z", "#5a3a28")
    # brown morocco notebook, open, with a pen
    b += path("M520 780 L800 740 L1080 780 L1060 860 L800 826 L540 860 Z", "#4a2a18") + path("M540 770 L800 734 L800 812 L548 846 Z", "#efe6cc") + path("M800 734 L1060 770 L1052 846 L800 812 Z", "#f6eed6")
    for i in range(5):
        b += line(572, 782 + i * 12 - i * 2, 780, 756 + i * 12, "#8a7a6a", 2, op(.6)) + line(826, 756 + i * 12, 1030, 782 + i * 12 - i * 2 + 4, "#8a7a6a", 2, op(.6))
    b += line(1100, 770, 1260, 700, "#1a1210", 7) + line(1250, 704, 1262, 698, "#c8a050", 7)
    # a lamp lit and a glass with mimosa
    b += lamp(380, 700, 1.0, "#c8603c")
    b += path("M1260 790 L1240 700 L1330 700 L1310 790 Z", "#c8dce0", None, 0, op(.5)) + rect(1244, 700, 82, 10, "#e8f0f0", 3)
    for i, (dx, dy) in enumerate(((-30, -110), (0, -140), (30, -100), (-8, -90), (40, -150), (-40, -150))):
        b += line(1285, 710, 1285 + dx, 700 + dy, "#4a6a3a", 4) + circ(1285 + dx, 700 + dy, 17, "#f2d040") + circ(1285 + dx + 10, 700 + dy + 12, 12, "#f6dc58")
    b += glow(380, 600, 380, "#ffc873", .3)
    return b

ITEMS = [
 dict(name="e15_open_book_bedroom", fn=bedroom_book, part="5.XXIV", para=1, alt="In the sunlit bedroom a tanned young man stands in his travelling coat before a bed and night table where a small book lies open.",
      focus=[[0.5, 0.55], [0.54, 0.62], [0.17, 0.8]], fx=None, fig={"caption": "The open book on her table", "caption_ru": "Раскрытая книга на ночном столике"}, art_part=False),
 dict(name="e15_melon_field", fn=melon_field, part="5.XXVII", para=1, alt="On an August evening a young man and a girl sit on the ground among melons beside a straw watchman's hut, a village beyond the steppe.",
      focus=[[0.5, 0.55], [0.46, 0.85], [0.16, 0.5]], fx=None, fig={"caption": "August evening in the melon field", "caption_ru": "Августовский вечер на баштане"}, art_part=False),
 dict(name="e15_empty_chair_rain", fn=empty_chair_night, part="5.XXIX", para=6, alt="At night with rain on the black window a man sits bowed on a couch by one candle, and beside the table an empty chair holds a shawl.",
      focus=[[0.5, 0.6], [0.55, 0.5], [0.9, 0.82]], fx="flicker", fig={"caption": "The November night, the empty chair", "caption_ru": "Ноябрьская ночь, пустой стул"}, art_part=False),
 dict(name="e15_brown_notebook", fn=brown_notebook, part="5.XXXI", para=3, alt="At dusk by an open window over the Maritime Alps and the sea, a brown morocco notebook lies on a desk beside a lamp and a glass of mimosa.",
      focus=[[0.5, 0.55], [0.5, 0.88], [0.8, 0.82]], fx=None, fig={"caption": "The brown notebook, kept to this day", "caption_ru": "Тетрадь в коричневом сафьяне"}, art_part=False),
]

if __name__ == "__main__":
    os.makedirs("art", exist_ok=True)
    meta = []
    for it in ITEMS:
        artlib._ids[0] = 0
        open(f"art/{it['name']}.svg", "w").write(svg(it["fn"]()))
        meta.append({k: v for k, v in it.items() if k != "fn"})
    json.dump(meta, open("art_meta_e15.json", "w"), ensure_ascii=False, indent=1)
    print(len(meta), "pictures")
