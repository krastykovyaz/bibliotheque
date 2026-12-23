#!/usr/bin/env python3
"""Episode 12 of The Life of Arseniev: parts 5.VI - 5.X (the moonlit sleigh to the train, poetry in Orel, the grey coat on the hanger, the amateur play)."""
import os, json, sys, math
sys.dont_write_bytecode = True
import artlib
from artlib import *
from chars import *

def stars(seed, n, y1=420):
    r = R(seed)
    return "".join(circ(r.uniform(0, W), r.uniform(0, y1), r.uniform(1, 2.2), "#f4f0e0", op(f"{r.uniform(.3, .9):.2f}")) for _ in range(n))

def snowfield(y, cols=("#c8d4e8", "#a8b8d4"), seed=3, glints=80):
    b = vgrad(0, y, W, H - y, *cols)
    r = R(seed)
    for _ in range(glints):
        b += ell(r.uniform(0, W), r.uniform(y + 6, H), r.uniform(8, 26), 2.5, "#f4f8ff", op(f"{r.uniform(.3, .8):.2f}"))
    return b

def sleigh(x, y, s=1.0, flip=1):
    b = path("M-120 -10 C-150 -10 -160 -50 -140 -60 L-130 -50 L130 -50 L150 -80 L160 -66 L130 -10 Z", "#3a2a20")
    b += path("M-120 -50 L-100 -120 L100 -120 L130 -50 Z", "#4a3426") + rect(-100, -124, 200, 12, "#2a1c16", 4)
    b += alexei_youth(-30, -90, .62, 1, coat="#5a4a3c") + peasant(70, -90, .6, 1)
    return g(b, x, y, s, flip)

def sleigh_moon():
    b = vgrad(0, 0, W, H, "#10183a", "#26386a", "#6a82aa") + stars(7, 90, 380)
    b += glow(1100, 230, 380, "#dfe8f4", .5)
    for rr, o in ((150, .5), (176, .3), (204, .18)):
        b += circ(1100, 230, rr, "none", f'stroke="#e8d8b8" stroke-width="7" opacity="{o}"')
    b += circ(1100, 230, 70, "#f4f0e0") + circ(1080, 218, 12, "#d8d4c4", op(.5)) + circ(1122, 250, 9, "#d8d4c4", op(.5))
    b += path("M0 560 C300 520 700 540 1000 520 C1300 500 1500 530 1600 520 L1600 900 L0 900 Z", "#8a9cc0")
    b += snowfield(590, ("#b8c8e4", "#7a8cb4"), 4, 120)
    # far line of bare trees
    r = R(5)
    for i in range(9):
        x = 100 + i * 190 + r.uniform(-30, 30)
        b += line(x, 560, x, 530 - r.uniform(0, 30), "#1c2a4a", 5) + path(f"M{x} 540 l-18 -26 M{x} 548 l20 -22", "none", "#1c2a4a", 3)
    # track ruts
    b += path("M-100 840 C400 770 900 730 1400 700", "none", "#6a7aa0", 16, op(.5)) + path("M-100 880 C400 810 900 770 1400 740", "none", "#6a7aa0", 16, op(.5))
    # the pair racing right
    b += horse(1150, 745, .78, 1, "#2a2a30") + horse(1000, 775, .8, 1, "#5a3a28")
    b += path("M1040 560 L840 760", "none", "#3a2a20", 4)
    b += sleigh(700, 800, .95, 1)
    # flying snow clumps
    r = R(9)
    for _ in range(40):
        b += circ(r.uniform(280, 520), r.uniform(690, 850), r.uniform(3, 9), "#f4f8ff", op(f"{r.uniform(.4, .9):.2f}"))
    return b

def poetry_sofa():
    b = rect(0, 0, W, 640, "#6a4a3c") + "".join(rect(x, 0, 10, 640, "#7a5a48", 0, op(.5)) for x in range(20, W, 80))
    b += vgrad(0, 640, W, 260, "#4a3022", "#20120e") + rect(0, 630, W, 14, "#2a1a14")
    # frosted window with blizzard
    b += rect(1010, 90, 420, 400, "#2a1a14", 4) + vgrad(1030, 110, 380, 360, "#aab8cc", "#e8eef4")
    r = R(11)
    for _ in range(90):
        b += circ(r.uniform(1040, 1400), r.uniform(120, 460), r.uniform(2, 6), "#ffffff", op(f"{r.uniform(.5, 1):.2f}"))
    b += path("M1030 400 C1120 360 1200 380 1300 340 C1340 330 1380 350 1410 340", "none", "#ffffff", 10, op(.5))
    b += rect(1215, 110, 10, 360, "#2a1a14") + rect(1030, 260, 380, 10, "#2a1a14") + rect(990, 490, 460, 20, "#3a261c")
    b += rect(1010, 90, 420, 400, "none", 0, 'stroke="#c8d8e8" stroke-width="3" opacity=".3"')
    # sofa
    b += rect(150, 420, 760, 130, "#5a2a34", 30) + rect(130, 520, 800, 120, "#7a3a44", 24) + rect(110, 500, 60, 140, "#6a2e3a", 20) + rect(890, 500, 60, 140, "#6a2e3a", 20)
    b += rect(140, 626, 24, 20, "#2a1a14") + rect(900, 626, 24, 20, "#2a1a14")
    # Lika half lying on the sofa, back to us, face turned from us
    b += path("M250 520 C300 440 420 440 520 470 L760 500 C800 520 790 560 740 566 L270 566 C230 566 230 540 250 520 Z", "#5a6a8c")
    b += circ(300, 470, 34, "#7a5a3a") + path("M276 470 C270 520 300 570 330 600", "none", "#8a6a44", 22) + circ(330, 488, 20, SKIN)
    b += path("M740 540 C800 570 840 610 860 630", "none", "#4a5a7c", 34) + ell(865, 634, 18, 10, "#2a1a20")
    # Alexei standing with an open book
    b += alexei_youth(1000, 790, 1.5, -1, arm=[(10, 70), (-30, 100)])
        # table with lamp and book stack
    b += rect(960, 600, 18, 150, "#2a1a14")
    b += table(1220, 640, 300, 140, "#7a5030") + lamp(1220, 640, 1.1, "#c8603c")
    b += rect(1100, 620, 70, 14, "#3a5a6a") + rect(1106, 606, 58, 14, "#8a4a3a")
    b += glow(1220, 520, 480, "#ffc873", .3)
    return b

def grey_coat_hanger():
    b = rect(0, 0, W, 640, "#7a6a54") + "".join(rect(x, 0, 6, 640, "#6a5a46", 0, op(.6)) for x in range(40, W, 90))
    b += rect(0, 620, W, 20, "#3a2a20") + vgrad(0, 640, W, 260, "#5a4030", "#2a1a14")
    b += "".join(line(x, 640, x - 90 + (x - 800) * .3, H, "#00000044", 3) for x in range(0, W + 200, 180))
    # morning frost window with low sun streaming in
    b += rect(1030, 70, 400, 380, "#2a1a14", 4) + vgrad(1050, 90, 360, 340, "#f6e4b0", "#fff4d4", "#cfe0ec")
    b += circ(1230, 140, 54, "#fffbe8") + glow(1230, 140, 300, "#ffe6a0", .6)
    b += rect(1225, 90, 10, 340, "#2a1a14") + rect(1050, 250, 360, 10, "#2a1a14")
    for i in range(7):
        b += path(f"M{1060+i*50} 420 q10 -50 {r_(i)} -90", "none", "#ffffff", 3, op(.6))
    b += path("M780 640 L1110 640 L1000 900 L560 900 Z", "#f4e4a8", None, 0, op(.18))
    # the hanger board with pegs
    b += rect(300, 150, 560, 40, "#4a3024", 6)
    for px in (380, 560, 740): b += rect(px - 6, 190, 12, 30, "#2a1a14") + circ(px, 224, 9, "#b58a42")
    # the grey fur jacket on the middle peg
    b += path("M500 226 C470 236 450 290 446 380 C444 450 450 520 460 566 C520 584 600 584 660 566 C672 520 678 450 674 380 C670 290 648 236 620 226 C600 242 520 242 500 226 Z", "#9a9a9e")
    b += path("M500 226 C520 260 600 260 620 226 L612 262 C590 290 530 290 508 262 Z", "#c8c8cc")
    for i in range(14): b += path(f"M{470+i*14} {330+(i%3)*30} l6 14 M{462+i*15} {450+(i%2)*24} l5 12", "none", "#b8b8bc", 3)
    b += path("M446 420 C430 470 436 540 448 590", "none", "#8a8a8e", 26)
    b += path("M674 420 C690 470 684 540 672 590", "none", "#8a8a8e", 26)
    # a shawl on the left peg, a man's coat on the right
    b += path("M356 226 C330 300 340 430 372 480 C400 470 420 300 404 226 Z", "#6a4a5a")
    b += path("M716 226 C690 300 696 470 700 520 L790 520 C794 440 790 300 764 226 Z", "#3a3a48")
    # the grey boots below
    b += ell(520, 720, 52, 14, "#00000040") + path("M470 640 L470 690 C470 710 440 716 438 730 L560 730 C566 700 556 660 556 640 Z", "#8a8a92") + rect(468, 700, 90, 6, "#6a6a72")
    b += ell(640, 724, 52, 12, "#00000040") + path("M606 650 L606 692 C606 710 580 716 578 730 L690 730 C696 700 686 664 686 650 Z", "#8a8a92") + rect(604, 702, 90, 6, "#6a6a72")
    # a desk edge at right with papers
    b += rect(1040, 560, 540, 24, "#4a3024") + rect(1060, 584, 20, 300, "#3a2418") + rect(1520, 584, 20, 300, "#3a2418")
    b += rect(1120, 548, 150, 12, "#efe8d4") + rect(1140, 536, 150, 12, "#e4dcc4") + path("M1380 520 l10 -50 l8 50 Z", "#2a1a14") + ell(1394, 520, 30, 8, "#3a5a6a")
    return b

def r_(i): return (-8 if i % 2 else 10)

def theatre():
    b = rect(0, 0, W, H, "#1a0f14")
    # proscenium and bright stage
    b += rect(260, 60, 1080, 440, "#3a1a22") + rect(300, 100, 1000, 380, "#7ab0d8")
    b += vgrad(300, 100, 1000, 380, "#9cc8e8", "#f4ecc8", "#f0d890")
    b += glow(800, 300, 520, "#fff0b0", .5)
    # sunlit garden set: backdrop trees and a bench
    for tx, th in ((380, 250), (520, 300), (1100, 280), (1230, 230)):
        b += rect(tx - 12, 480 - th, 24, th, "#5a4030") + ell(tx, 480 - th, 90, 70, "#5a8a48") + ell(tx - 40, 480 - th + 30, 60, 44, "#4a7a3c")
    b += rect(300, 440, 1000, 40, "#b08a58") + rect(300, 440, 1000, 6, "#8a6a3c")
    b += rect(700, 360, 220, 18, "#6a4a30") + rect(710, 378, 12, 62, "#4a3020") + rect(900, 378, 12, 62, "#4a3020")
    # actors, small
    b += woman(640, 450, .45, 1, dress="#d8a0b0", hair="#6a4a2c") + gentleman(980, 450, .45, -1) + lady(820, 450, .42, 1)
    # curtain and valance
    b += path("M260 60 L420 60 C380 180 400 340 300 500 L260 500 Z", "#7a1a2a") + path("M1340 60 L1180 60 C1220 180 1200 340 1300 500 L1340 500 Z", "#7a1a2a")
    b += rect(240, 40, 1120, 50, "#5a1220") + rect(240, 86, 1120, 8, GOLD)
    b += rect(240, 500, 1120, 30, "#3a2018") + "".join(circ(300 + i * 100, 514, 5, "#ffd890") for i in range(11))
    b += glow(800, 520, 700, "#ffd890", .18)
    # orchestra pit edge and dark hall: rows of backs of heads
    r = R(21)
    b += rect(0, 540, W, 360, "#120a0e")
    for row, (yy, sc, n) in enumerate(((600, .5, 14), (700, .75, 11), (820, 1.1, 8))):
        for i in range(n):
            x = (i + .5) * W / n + r.uniform(-16, 16)
            col = r.choice(("#3a3040", "#2a2a38", "#4a3a3a", "#38404a", "#503a46"))
            b += ell(x, yy + 90 * sc, 70 * sc, 70 * sc, col) + circ(x, yy, 38 * sc, r.choice(("#2a1a14", "#4a3020", "#1a1418", "#6a5038", "#8a8a8a")))
            if r.random() < .3: b += ell(x + 16 * sc, yy - 26 * sc, 24 * sc, 12 * sc, "#c8a0a0")
        b += rect(0, yy + 70 * sc, W, 8 * sc, "#00000066")
    b += glow(800, 560, 900, "#ffd890", .1)
    return b

ITEMS = [
 dict(name="e12_moon_sleigh", fn=sleigh_moon, part="5.VI", para=1, alt="Under a huge winter moon ringed by a halo, a pair of horses races a sleigh over the endless silver snow toward the night train.",
      focus=[[0.5, 0.6], [0.45, 0.85], [0.68, 0.25]], fx="snow", fig={"caption": "The moonlit road to the train", "caption_ru": "Лунная дорога к поезду"}, art_part=False),
 dict(name="e12_poetry_sofa", fn=poetry_sofa, part="5.VIII", para=5, alt="In a lamp-lit room a young man reads verses aloud while a young woman lies turned away on a sofa, and a blizzard whirls beyond the window.",
      focus=[[0.5, 0.6], [0.4, 0.88], [0.78, 0.3]], fx="flicker", fig={"caption": "Verses read aloud, unheard", "caption_ru": "Стихи, которых не слышат"}, art_part=False),
 dict(name="e12_grey_coat", fn=grey_coat_hanger, part="5.IX", para=1, alt="In the quiet editorial hall a small grey fur coat hangs on a peg above a pair of grey boots, with the low morning sun in the frosty window.",
      focus=[[0.5, 0.6], [0.35, 0.5], [0.78, 0.3]], fx=None, fig={"caption": "Her grey coat on the hanger", "caption_ru": "Её серая шубка на вешалке"}, art_part=False),
 dict(name="e12_amateur_play", fn=theatre, part="5.X", para=7, alt="From the front row of a dark hall the audience watches a sunlit amateur play on a stage framed by red curtains.",
      focus=[[0.5, 0.5], [0.5, 0.3], [0.5, 0.85]], fx=None, fig={"caption": "The amateur play in Orel", "caption_ru": "Любительский спектакль в Орле"}, art_part=False),
]

if __name__ == "__main__":
    os.makedirs("art", exist_ok=True)
    meta = []
    for it in ITEMS:
        artlib._ids[0] = 0
        open(f"art/{it['name']}.svg", "w").write(svg(it["fn"]()))
        meta.append({k: v for k, v in it.items() if k != "fn"})
    json.dump(meta, open("art_meta_e12.json", "w"), ensure_ascii=False, indent=1)
    print(len(meta), "pictures")
