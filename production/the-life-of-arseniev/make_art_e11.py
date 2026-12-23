#!/usr/bin/env python3
"""Episode 11 of The Life of Arseniev: parts 5.I - 5.V (Orel in spring, the April night road home, the Ista dawn, the Turkish sofa, the cemetery)."""
import os, json, sys, math
sys.dont_write_bytecode = True
import artlib
from artlib import *
from chars import *

def sky(*cols): return vgrad(0, 0, W, H, *cols)
def dome(x, y, r, col="#c8a84a"):
    b = path(f"M{x-r} {y} C{x-r*1.3:.0f} {y-r*1.2:.0f} {x-r*.2:.0f} {y-r*1.5:.0f} {x} {y-r*2:.0f} C{x+r*.2:.0f} {y-r*1.5:.0f} {x+r*1.3:.0f} {y-r*1.2:.0f} {x+r} {y} Z", col)
    return b + line(x, y - r * 2, x, y - r * 2.6, GOLD, 4) + line(x - r * .2, y - r * 2.4, x + r * .2, y - r * 2.4, GOLD, 4)
def church(x, y, s=1.0, wall_="#e8e0cc", dc="#3f6a6a"):
    b = rect(-70, -150, 140, 150, wall_) + rect(-16, -110, 32, 60, "#3a3036", 14) + rect(-24, -230, 48, 80, wall_) + dome(0, -230, 30, dc) + dome(-60, -150, 18, dc) + dome(60, -150, 18, dc)
    return g(b, x, y, s)
def wheel(x, y, r, col="#3a2a20"):
    b = circ(x, y, r, "none", f'stroke="{col}" stroke-width="6"') + circ(x, y, 6, col)
    for i in range(8):
        a = i * math.pi / 4
        b += line(x, y, x + r * math.cos(a), y + r * math.sin(a), col, 3)
    return b
def birch(x, base, h, seed=1, leaf="#9aa050"):
    r = R(seed)
    b = path(f"M{x-10} {base} L{x-5} {base-h} L{x+6} {base-h} L{x+12} {base} Z", "#e4e0d4")
    for i in range(6): b += rect(x - 8 + r.uniform(-2, 2), base - h * (.12 + i * .15), 16, 5, "#2a2620")
    for _ in range(18):
        b += ell(x + r.uniform(-.28, .28) * h, base - h * .9 + r.uniform(-.2, .2) * h, r.uniform(.07, .13) * h, r.uniform(.05, .09) * h, leaf, op(.92))
    return b
def cross(x, y, s=1.0, col="#2a2018", lean=0):
    return g(rect(-5, -90, 10, 90, col) + rect(-24, -70, 48, 9, col) + rect(-14, -86, 28, 6, col), x, y, s, 1, f'transform-origin="{x} {y}"') if not lean else \
        f'<g transform="translate({x} {y}) rotate({lean}) scale({s})">{rect(-5, -90, 10, 90, col) + rect(-24, -70, 48, 9, col) + rect(-14, -86, 28, 6, col)}</g>'

# ---------------------------------------------------------------- 1. Orel morning, the bishop's carriage
def orel_morning():
    b = sky("#a8c4dc", "#e6eadc", "#f6e8c0")
    b += glow(1250, 200, 260, "#fff0c0", .5)
    b += hill(470, "#b8b898", 5, 8)
    # churches over the roofs (bells ringing)
    b += church(1120, 540, 1.5, "#efe8d6", "#3f6a8a") + church(300, 520, 1.1, "#f0e8d8", "#c8a84a")
    b += rect(560, 400, 60, 130, "#e8e0cc") + rect(570, 340, 40, 70, "#e8e0cc") + dome(590, 340, 26, "#c8a84a")
    # houses along the boulevard
    for i, (x, c) in enumerate(((120, "#d9c9a0"), (460, "#c8d4b8"), (1440, "#e0cfc0"))):
        b += rect(x - 130, 440 + (i % 2) * 20, 260, 140, c) + "".join(rect(x - 100 + k * 70, 480 + (i % 2) * 20, 34, 50, "#4a4450") for k in range(4)) + path(f"M{x-150} {440+(i%2)*20} L{x-110} {400+(i%2)*20} L{x+110} {400+(i%2)*20} L{x+150} {440+(i%2)*20} Z", "#8a4a3a")
    b += rect(0, 580, W, 320, "#b9a47c")
    b += path("M0 700 C500 650 1100 660 1700 720 L1700 900 L0 900 Z", "#a89468")
    b += tufts(8, 840, 890, 20, "#8a7a50")
    # boulevard lindens
    b += tree(80, 640, 300, seed=3, leaf=("#6a9a40", "#7aaa48", "#5a8a38")) + tree(1520, 640, 340, seed=4, leaf=("#6a9a40", "#7aaa48", "#5a8a38"))
    b += rect(0, 636, 230, 10, "#6a5a3a") + rect(1380, 636, 240, 10, "#6a5a3a")
    # the bishop's carriage with a pair of black horses, moving left to right
    b += horse(880, 760, .62, 1, "#1e1a22") + horse(740, 770, .62, 1, "#25202a")
    b += rect(280, 600, 330, 120, "#1e1a28", 10) + rect(300, 622, 80, 58, "#8a9aa8") + rect(400, 622, 80, 58, "#8a9aa8") + rect(498, 640, 80, 12, "#2a2430") + wheel(340, 730, 46, "#14121a") + wheel(540, 730, 54, "#14121a")
    b += g(priest(0, 0, 1, 1, arm=[(30, 60), (70, 50)]), 450, 676, .4)
    b += path("M330 600 L330 560 L610 560 L610 600 Z", "#14121a")
    # passers-by and the youth, fresh haircut, a pack of papirosy in the hand
    b += alexei_youth(1180, 860, 1.0, -1, arm=[(30, 50), (50, 20)])
    b += gentleman(1400, 830, .6, -1) + lady(260, 840, .6, 1) + baba(120, 880, .8, 1)
    return b

# ---------------------------------------------------------------- 2. the April night road, the lit window
def april_night():
    b = sky("#1c2230", "#2a3a44", "#5a7a62")
    b += glow(300, 330, 420, "#9ac8a0", .35) + path("M-50 360 C300 320 600 350 900 380 L900 420 L-50 420 Z", "#7aa890", e=op(.45))
    b += "".join(circ(x, y, 3, "#e8e8d8", op(.8)) for x, y in ((1100, 90), (1300, 170), (900, 60), (1450, 80), (700, 150), (1250, 40)))
    b += path("M-100 480 C300 440 700 470 1100 440 C1400 420 1600 450 1700 460 L1700 900 L-100 900 Z", "#14161a")
    b += path("M-100 560 C400 520 900 560 1700 540 L1700 900 L-100 900 Z", "#1c1c20")
    # the manor on the rise at right, one lit window, pines
    b += path("M600 900 C900 700 1100 520 1300 480 C1450 450 1600 450 1700 450 L1700 900 Z", "#101216")
    b += rect(1330, 380, 240, 100, "#16181c") + path("M1310 382 L1360 340 L1540 340 L1590 382 Z", "#101216") + rect(1370, 410, 36, 44, "#ffc873") + glow(1388, 432, 130, "#ffc873", .6)
    for x, h in ((1260, 250), (1630, 280), (1210, 190), (1590, 210)):
        b += path(f"M{x} 480 L{x-8} {480-h} L{x+8} {480-h} Z", "#0a0c0e") + ell(x, 480 - h, 46, 26, "#0c1010") + ell(x, 480 - h * .75, 54, 24, "#0c1010") + ell(x, 480 - h * .5, 62, 22, "#0c1010")
    # the small cart in the black field, the muzhik walking beside it, the young man sitting
    b += path("M-100 760 C300 730 800 700 1180 600", "none", "#2a2a2a", 80, op(.5))
    b += horse(820, 700, .46, 1, "#4a3a2a") + rect(560, 650, 180, 26, "#2e241c", 4) + wheel(600, 680, 28, "#14110e") + wheel(700, 680, 28, "#14110e")
    b += alexei_youth(650, 656, .55, 1, sit=True) + peasant(900, 710, .55, 1, arm=[(10, 70), (20, 120)])
    # quail and the rain
    b += rain(7, 90, .22, "#a8b8c8")
    b += "".join(path(f"M{x} {y} q10 -7 20 0", "none", "#0a0c10", 3) for x, y in ((380, 250), (440, 230), (520, 262)))
    return b

# ---------------------------------------------------------------- 3. the Ista cliff at dawn
def ista_dawn():
    b = sky("#e8a878", "#f4cc84", "#fbe8a8")
    b += glow(1000, 480, 520, "#fff0b0", .7) + circ(1000, 480, 50, "#fff6c8", op(.9))
    b += path("M-100 520 C300 500 700 540 1000 520 C1300 500 1500 530 1700 520 L1700 900 L-100 900 Z", "#d8c070")
    b += hill(560, "#c8b060", 9, 12) + hill(600, "#b89c52", 10, 12)
    b += "".join(path(f"M{x} {y} l14 -22 l14 22 Z", "#a88a44") for x, y in ((200, 640), (330, 660), (480, 630), (700, 670), (900, 640), (1250, 650)))
    # the river lowland, mist
    b += path("M-100 600 C300 620 600 580 900 600 C1200 620 1500 590 1700 610 L1700 700 L-100 700 Z", "#a8b8b0", e=op(.5))
    b += path("M0 640 C400 680 900 600 1700 650", "none", "#f6e4a8", 10, op(.55))
    # the cliff edge and ground in the foreground
    b += path("M-100 720 C300 700 700 720 1100 760 C1300 780 1500 800 1700 840 L1700 900 L-100 900 Z", "#6a5a34")
    b += path("M-100 780 L-100 900 L1700 900 L1700 860 C1300 800 700 780 -100 780 Z", "#4a3c24")
    b += tufts(33, 770, 880, 40, "#8a7a3c")
    # the old birch on the slope at left, the manor with its rotten balcony and the last lamp
    b += birch(250, 760, 480, 4, "#8a9a46") + birch(150, 790, 380, 5, "#a0a850")
    b += rect(-80, 300, 280, 190, "#8a7a62") + path("M-100 304 L-30 244 L170 244 L220 304 Z", "#5a4a3a") + rect(-40, 390, 60, 100, "#3a2e28") + glow(-10, 390, 140, "#ffc873", .45)
    # Lika at the very edge facing the sun, singing; the young man stands a little behind, under the birch
    b += lika(760, 790, 1.15, 1, dress="#b8a070", arm=[(-4, 60), (-6, 100)]) if False else lika(760, 800, 1.15, 1)
    b += alexei_youth(500, 820, 1.2, 1, arm=[(10, 70), (20, 110)])
    b += "".join(path(f"M{x} {y} q12 -9 24 0 q12 -9 24 0", "none", "#6a5a4a", 3) for x, y in ((1200, 300), (1280, 260), (1360, 330)))
    return b

# ---------------------------------------------------------------- 4. the Turkish sofa
def turkish_sofa():
    b = wall("#8a7a5c", "#76684a", "#4a3220", 640)
    # the half-curtained windows, grey native sky
    b += window(180, 170, 280, 300, ("#9aa0a4", "#c4c6c0"), rain=False, garden=False, curtain="#6a3a3a")
    b += window(1050, 170, 280, 300, ("#9aa0a4", "#c4c6c0"), rain=False, garden=False, curtain="#6a3a3a")
    b += rect(150, 160, 340, 130, "#d8d0bc", 0, op(.55)) + rect(1020, 160, 340, 130, "#d8d0bc", 0, op(.55))
    # a clock and a small icon
    b += rect(620, 190, 140, 190, "#3a2a1c", 6) + circ(690, 290, 40, "#e8e0cc") + line(690, 290, 690, 262, INK, 4) + line(690, 290, 710, 296, INK, 4)
    b += frame(840, 210, 110, 150, "#7a6a4a")
    # the staircase up to the second floor with a small red dog on it
    b += path("M1360 640 L1600 360 L1600 900 L1360 900 Z", "#4a3220") + "".join(path(f"M{1380+i*46} {630-i*52} L{1600} {630-i*52} L1600 {650-i*52} L{1380+i*46} {650-i*52} Z", "#6a4a30") for i in range(5))
    b += ell(1500, 410, 40, 22, "#b8582c") + circ(1536, 396, 17, "#c8683a") + path("M1522 380 l6 -20 l8 18 Z", "#8a3a1c") + path("M1458 410 q-30 -24 -34 -50", "none", "#b8582c", 8)
    # the sofa itself with bolsters
    b += rect(300, 560, 760, 130, "#5a2c34", 16) + rect(280, 470, 800, 120, "#6a3a40", 24) + rect(300, 690, 760, 70, "#3a1c24", 6)
    b += "".join(circ(330 + i * 62, 530, 7, "#c8a84a") for i in range(12))
    b += path("M290 700 L1070 700 L1060 760 L300 760 Z", "#2a141c")
    b += rect(320, 590, 200, 50, "#a86a50", 20) + rect(840, 590, 200, 50, "#8a5a4a", 20)
    # the young man alone, smoking, looking at the window; the empty place beside him with a shawl
    b += alexei_youth(500, 700, 1.35, 1, sit=True, arm=[(30, 70), (60, 60)])
    b += path("M700 600 q60 -30 130 -4 q-30 40 -120 40 Z", "#c8c4b8") + path("M760 604 q60 10 70 30", "none", "#a8a498", 6)
    b += path("M586 450 q-14 -40 4 -70 q14 -30 -4 -60", "none", "#d8d4cc", 8, op(.55))
    b += rug(660, 800, 380, "#5a2428")
    return b

# ---------------------------------------------------------------- 5. the monastery cemetery
def cemetery():
    b = sky("#8a8e92", "#b4b0a4", "#cfc4a4")
    b += hill(520, "#8a8a68", 14, 14) + rect(0, 580, W, 320, "#7a7a52")
    b += tufts(15, 600, 880, 70, "#a09a5a")
    # monastery behind, white walls and domes
    b += rect(980, 340, 520, 190, "#d8d0bc") + "".join(rect(1010 + i * 80, 400, 24, 40, "#4a4450") for i in range(6)) + rect(1150, 260, 110, 90, "#e0d8c4") + dome(1205, 260, 44, "#3f6a6a") + dome(1040, 340, 24, "#3f6a6a") + dome(1440, 340, 24, "#3f6a6a")
    b += rect(940, 520, 620, 14, "#9a927c")
    # the old cemetery wall with a gate arch and the painted Judgment above it (only a trumpeting angel in pale blue)
    b += rect(0, 540, 880, 120, "#cdc3a8") + "".join(rect(x, 540, 40, 12, "#a89e84") for x in range(0, 880, 80))
    b += rect(280, 400, 260, 260, "#d4c9ac") + path("M360 660 L360 560 Q410 500 460 560 L460 660 Z", "#2a2420") + path("M270 410 L410 340 L550 410 Z", "#9a8a6a")
    b += rect(300, 420, 220, 120, "#7a8aa0") + path("M310 530 C360 480 460 480 510 530 Z", "#6a7a8a")
    b += path("M360 520 C380 470 420 470 450 440 C440 480 430 500 420 520 Z", "#c8d4e4") + path("M360 500 q-60 -20 -80 20 q40 20 80 -10 Z", "#c8d4e4", 0, op(.8)) + circ(400, 458, 14, "#e8d8c4")
    b += path("M410 450 l50 -30 l8 10 l-44 36 Z", "#e8c860")
    # crosses and slabs inside, leaning, and a dead tree
    for i, (x, y, s, a) in enumerate(((620, 650, .9, 6), (720, 670, .8, -9), (830, 700, 1.1, 4), (140, 650, .9, -6), (420, 720, 1.2, 8), (1020, 700, 1.2, -5), (1220, 690, 1.0, 7), (1400, 740, 1.3, -4), (240, 730, 1.0, 5))):
        b += cross(x, y, s, "#2e2418", a)
    b += rect(540, 740, 120, 40, "#8a8a82", 4) + rect(910, 760, 140, 40, "#8a8a82", 4)
    b += willow_dead(90, 640, 360, 2) if False else ""
    for x, y, h in ((60, 650, 340), (1560, 700, 300)):
        b += path(f"M{x} {y} L{x-6} {y-h} L{x+8} {y-h} Z", "#2a2018") + path(f"M{x} {y-h*.7} q-60 -40 -90 -100 M{x} {y-h*.5} q60 -40 90 -100 M{x} {y-h} q-20 -50 -50 -60", "none", "#2a2018", 8)
    b += rect(0, 840, W, 60, "#6a6a46") + path("M600 900 C700 820 900 800 1100 780", "none", "#9a8a62", 60, op(.7))
    # the wind: a few dry leaves and rooks
    b += "".join(path(f"M{x} {y} q-18 6 -38 0", "none", "#8a6a3a", 6) for x, y in ((700, 600), (760, 570), (1200, 640), (330, 620)))
    b += "".join(path(f"M{x} {y} q10 -9 20 0 q10 -9 20 0", "none", "#1a1a1a", 4) for x, y in ((900, 150), (980, 190), (1100, 130), (1190, 170)))
    # the lonely walker at the gate
    b += alexei_youth(1010, 890, .95, -1, arm=[(10, 70), (20, 110)])
    return b

ITEMS = [
 dict(name="e11_orel_bishop", fn=orel_morning, part="5.I", para=1, alt="On a bright spring morning in Orel a young man with a fresh haircut watches a bishop in a black carriage drawn by two black horses roll past bell-ringing churches.",
      focus=[[0.5, 0.6], [0.28, 0.75], [0.73, 0.85]], fx=None, fig={"caption": "Orel on a ringing spring morning", "caption_ru": "Звонкое весеннее утро в Орле"}, art_part=True),
 dict(name="e11_april_night", fn=april_night, part="5.II", para=1, alt="On a black April night a small cart crosses dark fields in the rain toward a lone lit window of the manor among pines, with a green glow low in the sky.",
      focus=[[0.5, 0.6], [0.42, 0.78], [0.86, 0.6]], fx="rain", fig={"caption": "April night, one lit window", "caption_ru": "Апрельская ночь, огонь в окне"}, art_part=False),
 dict(name="e11_ista_dawn", fn=ista_dawn, part="5.III", para=2, alt="At dawn on the cliff above the Ista a girl in a light skirt faces the golden sunrise over the yellow fields while a young man waits under an old birch.",
      focus=[[0.62, 0.5], [0.48, 0.9], [0.17, 0.65]], fx=None, fig={"caption": "Dawn on the cliff above the Ista", "caption_ru": "Рассвет на обрыве над Истой"}, art_part=False),
 dict(name="e11_turkish_sofa", fn=turkish_sofa, part="5.IV", para=8, alt="A young man sits alone on a Turkish sofa in a dim dining room, smoking, beside an empty place with a shawl, a clock ticking and a red dog on the stairs.",
      focus=[[0.5, 0.65], [0.36, 0.75], [0.93, 0.5]], fx="flicker", fig={"caption": "Alone on the Turkish sofa", "caption_ru": "Один на турецком диване"}, art_part=False),
 dict(name="e11_cemetery", fn=cemetery, part="5.V", para=1, alt="In late autumn a lone young man walks toward the old cemetery wall of the monastery, its gate painted with a blue angel and trumpet, among leaning crosses.",
      focus=[[0.5, 0.55], [0.28, 0.6], [0.65, 0.85]], fx=None, fig={"caption": "The old cemetery behind the monastery", "caption_ru": "Старое кладбище за монастырём"}, art_part=False),
]

if __name__ == "__main__":
    os.makedirs("art", exist_ok=True)
    meta = []
    for it in ITEMS:
        artlib._ids[0] = 0
        open(f"art/{it['name']}.svg", "w").write(svg(it["fn"]()))
        meta.append({k: v for k, v in it.items() if k != "fn"})
    json.dump(meta, open("art_meta_e11.json", "w"), ensure_ascii=False, indent=1)
    print(len(meta), "pictures")
