#!/usr/bin/env python3
"""Episode 4 extra scenes (chapters 23-28). Reuses the helpers of ep4.py. Run from the book folder: python3 art_src/ep4x.py"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ep4 import *

OUT = "art"; os.makedirs(OUT, exist_ok=True)


def a23x1_stairs():
    r = R(2311); d, b = wall("#5a4438", "#78584a", 720, "#4a3226", wains="#5a3e30")
    # the front hall: open front door on the right, night and snow outside, a staircase with a banister on the left
    b += rect(1100, 120, 360, 600, "#1a2038") + rect(1090, 110, 380, 14, "#3a2a22") + "".join(circ(1130 + (i * 53) % 320, 200 + (i * 71) % 480, 4, "#fff", .8) for i in range(14)) + rect(1100, 690, 360, 40, "#d8dff0")
    for i in range(7): b += rect(80 + i * 90, 560 - i * 56, 90, 40 + i * 56 + 160, "#6a4630" if i % 2 else "#7a5238") + rect(80 + i * 90, 556 - i * 56, 90, 10, "#8a6244")
    b += f'<path d="M80 470 L640 98" stroke="#2a1c16" stroke-width="14"/>' + "".join(rect(100 + i * 90, 468 - i * 56 - 4, 10, 100, "#2a1c16") for i in range(7))
    b += halo(520, 230, 360, .3) + rect(512, 220, 16, 70, "#b99a52") + rect(496, 188, 48, 36, "#fff0c0") + flame(520, 214, .9)
    # children on the stairs watching: the boy, Volodya, others, higher up
    for i, (c, h) in enumerate((("#6a8a52", "#7a5a38"), ("#7a98c0", "#6b4a2f"), ("#6a5a88", "#2a1a10"), ("#8a5a5a", "#c8a050"))):
        b += human(150 + i * 130, 556 - i * 56 - 40 + 40 - 0, 1.1, "boy", c, hair=h) if False else human(190 + i * 140, 520 - i * 56 + 0, 1.2, "boy", c, hair=h, arms=((-24, -92, -30, -60), (24, -92, 34, -118 if i == 0 else -60)))
    # Sonechka below, wrapped in a pale hooded coat, her mother beside her, at the open door
    b += human(940, 840, 1.45, "girl", "#e8e0f0", hair="#d8b070", arms=((-22, -90, -28, -58), (22, -90, 60, -120))) + f'<path d="M906 700 Q940 668 974 700 Q960 718 940 716 Q920 718 906 700Z" fill="#f4eee4"/>'
    b += human(1100, 850, 1.6, "lady", "#6a5a78", hair="#4a3a2a", arms=((-24, -122, -30, -80), (24, -122, 30, -80))) + human(430, 860, 1.5, "boy", "#6a8a52", hair="#7a5a38", turn=1, arms=((-24, -92, 6, -118), (24, -92, 20, -60)))
    b += "".join(circ(r.randint(1100, 1450), r.randint(150, 650), 3.2, "#fff", .85) for _ in range(20))
    return svg(b, d)


def a25x1_flamande():
    d, b = wall("#e8dcc0", "#f1e6cc", 700, "#a07a50", wains="#c8b48a")
    b += rect(900, 80, 420, 560, "#d8ecf4") + rect(900, 80, 420, 560, "none", 'stroke="#f4eee0" stroke-width="14"') + f'<path d="M1110 80 V640" stroke="#f4eee0" stroke-width="10"/>' + circ(1010, 200, 40, "#fff7d8", .8)
    b += f'<path d="M900 660 L1320 660 L1380 760 H850Z" fill="#f4ecdc" opacity=".35"/>' + f'<path d="M900 80 L1100 80 L880 640 H840Z" fill="#fff" opacity=".18"/>'
    # swallows through the open balcony door, spring branches
    b += "".join(f'<path d="M{x} {y} q14 -12 28 0 q14 -12 28 0" stroke="#2a2a3a" stroke-width="5" fill="none"/>' for x, y in ((980, 220), (1160, 300), (1230, 180))) + f'<path d="M1320 200 Q1230 280 1180 400" stroke="#6a4a3a" stroke-width="8" fill="none"/>' + "".join(circ(1300 - i * 28, 230 + i * 36, 14, "#f4c0cc", .9) for i in range(5))
    # mother in a pale dress in an armchair with a shawl, the fair Flemish girl sitting by her, Lyubochka at a small table tearing paper
    b += rect(240, 560, 280, 160, "#8a5a5a") + rect(220, 440, 70, 280, "#7a4a4a") + rect(470, 520, 70, 200, "#7a4a4a")
    b += bust(380, 480, 1.6, "#f1e6dc", "#6a4a30", collar="#f1e6dc") + f'<path d="M300 520 Q380 600 460 520 L470 700 H290Z" fill="#c8b0d0" opacity=".9"/>'
    b += human(640, 780, 1.55, "lady", "#f4eee4", hair="#e8d090", arms=((-24, -122, -40, -80), (24, -122, -10, -122))) + human(1020, 800, 1.0, "girl", "#e8a8b0", hair="#6a4a30", arms=((-22, -90, -40, -60), (22, -90, 40, -60)))
    b += rect(700, 640, 330, 16, "#7a5434") + rect(720, 656, 12, 140, "#5a3a24") + rect(1000, 656, 12, 140, "#5a3a24") + "".join(f'<rect x="{x}" y="{y}" width="{w}" height="10" fill="{PAPER}" transform="rotate({a} {x} {y})"/>' for x, y, w, a in ((760, 626, 70, -12), (850, 630, 60, 20), (930, 622, 50, -30))) + rect(1120, 600, 70, 60, "#d8b070") + circ(1156, 590, 24, "#f4a0b0")
    return svg(b, d)


def a25x2_orangery():
    r = R(2521); d, b = sky("#aac4dc", "#f1e6cc")
    b += circ(1250, 150, 60, "#fff7d8", .9) + "".join(f'<ellipse cx="{r.randint(100,1400)}" cy="{r.randint(60,260)}" rx="{r.randint(80,160)}" ry="20" fill="#fff" opacity=".7"/>' for _ in range(4))
    b += f'<path d="M0 460 Q500 410 1000 450 T1600 430 V900 H0Z" fill="#8aa05a"/>' + f'<path d="M0 520 Q400 480 800 520 T1600 500 V900 H0Z" fill="#7a9a50"/>' + "".join(f'<ellipse cx="{r.randint(0,1600)}" cy="{r.randint(560,620)}" rx="{r.randint(50,120)}" ry="12" fill="#eef0f4" opacity=".75"/>' for _ in range(3))
    # a glass orangery with blooming peach trees, a dry path leading to it
    b += f'<path d="M560 900 L900 900 L860 560 L790 560Z" fill="#d8c8a0"/>' + rect(700, 290, 520, 270, "#cfe6ea", 'opacity=".7"') + f'<path d="M680 292 L960 190 L1240 292Z" fill="#9ab8c0"/>' + "".join(f'<path d="M{x} 292 V560" stroke="#f4eee0" stroke-width="8"/>' for x in range(700, 1240, 90)) + rect(690, 556, 540, 16, "#f4eee0")
    for x, h in ((780, 220), (940, 250), (1100, 220)): b += rect(x - 6, 560 - h * .5, 12, h * .5, "#5a3a2c") + "".join(circ(x + dx, 560 - h * .5 - dy, 26, "#f2b8c8", .95) for dx, dy in ((-34, 0), (0, 30), (34, 6), (-12, 60), (22, 70)))
    b += birch(250, 560, 330, 160, .0, 31) + "".join(circ(250 + dx, 230 + dy, 7, "#9ab850") for dx, dy in ((-80, 20), (-30, -40), (50, 10), (90, 60), (-110, 70)))
    b += birch(1450, 600, 300, 140, .0, 32) + "".join(f'<path d="M{x} {y} q14 -12 28 0 q14 -12 28 0" stroke="#2a2a3a" stroke-width="5" fill="none"/>' for x, y in ((420, 160), (560, 220), (1000, 120), (1300, 200)))
    # mother in a pale dress with a light shawl, little Lyubochka holding up the first spring flowers, the two boys and the tutor behind
    b += human(520, 840, 1.9, "lady", "#f1e6dc", hair="#6a4a30", arms=((-24, -122, -50, -88), (24, -122, 40, -96))) + human(640, 860, 1.15, "girl", "#e8a8b0", hair="#6a4a30", arms=((-22, -90, -30, -60), (22, -90, -30, -118))) + circ(610, 740, 9, "#f4f0a0") + circ(630, 736, 9, "#a8b8f0")
    b += human(1010, 800, 1.3, "boy", "#6a8a52", hair="#7a5a38") + human(1130, 800, 1.5, "boy", "#7a98c0", hair="#6b4a2f") + human(1250, 820, 1.55, "man", "#2f5a8a", hair="#c8b8a0", cap="red")
    return svg(b, d)


def a25x3_farewell():
    r = R(2531); d, b = wall("#12182e", "#202642", 700, "#241c24", wains="#1c2240")
    b += rect(400, 60, 800, 560, "#0e1430") + rect(400, 60, 800, 560, "none", 'stroke="#3a2a30" stroke-width="16"') + f'<path d="M800 60 V620 M400 300 H1200" stroke="#3a2a30" stroke-width="10"/>'
    b += "".join(circ(r.randint(430, 1170), r.randint(90, 590), r.uniform(2, 4.5), "#f1e6cc", r.uniform(.5, .95)) for _ in range(36)) + circ(1040, 170, 42, "#f4ecc8") + circ(1022, 158, 42, "#0e1430")
    # the mother as a pale soft glowing figure in the window above the family, her arms open
    b += circ(800, 330, 280, "#f4e8c8", .08) + circ(800, 330, 170, "#f4e8c8", .1) + f'<g transform="translate(800 590) scale(2.5)" opacity=".85"><path d="M-30 -60 Q-26 -150 0 -164 Q26 -150 30 -60 Q60 -20 70 0 H-70 Q-60 -20 -30 -60Z" fill="#f4eee4"/><path d="M-24 -146 Q-70 -110 -78 -76 M24 -146 Q70 -110 78 -76" stroke="#f4eee4" stroke-width="12" fill="none" stroke-linecap="round"/><circle cx="0" cy="-178" r="18" fill="#f1e2cc"/><path d="M-18 -180 Q0 -206 18 -180 Q10 -190 0 -190 Q-10 -190 -18 -180Z" fill="#c8a070"/></g>'
    # three children and the father, seen from behind, in the dark foreground; a table with the letter and a candle at right
    b += halo(1380, 540, 280, .3) + rect(1260, 640, 280, 22, "#6a4430") + rect(1280, 662, 18, 238, "#4a2e22") + paper(1400, 636, 150, 16, -3) + cand(1500, 636, 50, .8) + rect(1100, 720, 300, 180, "#0c0a10", 'opacity="0"')
    for x, s, c, hr in ((250, 1.7, "#2a3040", "#6b4a2f"), (480, 1.5, "#1a2638", "#8a5a38"), (660, 1.3, "#2e2c44", "#c8a060"), (1010, 1.9, "#2a1e1c", "#4a3a2a")):
        b += f'<g transform="translate({x} 900) scale({s})"><path d="M-50 0 L-44 -100 Q0 -120 44 -100 L50 0Z" fill="{c}"/><circle cx="0" cy="-134" r="24" fill="{hr}"/></g>'
    return svg(b, d)


def a27x1_remembering():
    r = R(2741); d, b = wall("#15151f", "#241c22", 720, "#1c1618", wains="#1e1c26")
    b += rect(0, 540, 1600, 360, "#1a1418") + coffin(120, 560, 880) + holder(80, 760, 180) + holder(1090, 760, 180) + halo(560, 520, 460, .22) + halo(80, 600, 260, .2) + halo(1090, 600, 260, .2)
    # the boy at the head of the coffin, hands on its edge, face lifted; a memory floats above him as a round vignette: the mother in a summer garden
    b += human(1180, 880, 1.8, "boy", "#4a5a40", hair="#7a5a38", arms=((-24, -92, -60, -86), (24, -92, -50, -70)), turn=1)
    b += '<clipPath id="mem"><circle cx="1180" cy="300" r="230"/></clipPath>' + circ(1180, 300, 244, "#e8d8a0", .35) + '<g clip-path="url(#mem)">' + rect(940, 70, 480, 460, "#a8d0e8") + circ(1290, 190, 50, "#fff3c0") + f'<path d="M940 380 Q1100 330 1420 390 V540 H940Z" fill="#8ab060"/>' + rect(1010, 260, 16, 140, "#5a3a2c") + circ(1018, 250, 70, "#6a9a48") + "".join(circ(1090 + i * 24, 440 - (i % 2) * 14, 8, c) for i, c in enumerate(("#e84a3a", "#f4d03a", "#f1e6cc", "#d8a0d0", "#e84a3a", "#f4d03a", "#f1e6cc"))) + '</g>'
    b += f'<g transform="translate(1180 470) scale(2.0)"><path d="M-22 -58 L-16 -112 Q0 -122 16 -112 L22 -58 Q42 -22 48 0 H-48 Q-42 -22 -22 -58Z" fill="#f4eee4"/><circle cx="0" cy="-126" r="15" fill="{SKIN}"/><path d="M-15 -128 Q-15 -148 0 -148 Q15 -148 15 -128 Q8 -136 0 -135 Q-8 -136 -15 -128Z" fill="#6a4a30"/></g>' + circ(1075, 435, 7, "#f4f0a0") + circ(1050, 520, 20, "#1a1418", 0)
    b += circ(1180, 640, 8, "#f1e6cc", .0) + "".join(circ(1100 + i * 50, 600 + (i % 3) * 24, 4, "#f4e8c8", .5) for i in range(5))
    return svg(b, d)


def a27x2_orphans():
    r = R(2742); d, b = wall("#585a64", "#6c6a6c", 720, "#4a3c36", wains="#4a4650")
    b += rect(0, 0, 1600, 900, "#1a1820", 'opacity=".1"') + pane(1180, 100, 230, 380, "#a4b0bc", "#3a3238", curtain="#6a5a6a") + rect(230, 110, 180, 600, "#2a2228") + rect(250, 130, 140, 580, "#4a3a34")
    # the open buffet door far left with the kneeling old woman, deep in its shadow
    b += rect(250, 130, 20, 580, "#2a2228") + f'<g transform="translate(330 705)"><path d="M-46 0 Q-48 -60 -12 -78 Q32 -78 42 0Z" fill="#5a5048"/><circle cx="4" cy="-98" r="22" fill="{SKIN}"/><path d="M-20 -102 Q4 -132 28 -102 Q4 -96 -20 -102Z" fill="#e4e0d8"/><path d="M8 -74 L34 -128 M-4 -74 L22 -126" stroke="#5a5048" stroke-width="11"/></g>' + halo(330, 600, 160, .12, "#f4e8c8")
    # in front, a knot of whispering visitors with kerchiefs and handkerchiefs, looking toward the two orphan boys at the right
    cols = ["#6a5a48", "#7a4a44", "#4a5a6a", "#5a6a4a", "#8a7a68"]
    for i, (x, y, s) in enumerate(((560, 840, 1.9), (760, 860, 2.0), (960, 850, 1.85), (660, 780, 1.5), (870, 790, 1.5))):
        b += human(x, y, s, "nurse" if i % 2 == 0 else "lady", cols[i], hair="#d0c8b8", arms=((-24, -122, -10, -128), (24, -122, 30, -90)))
    b += human(1230, 890, 1.75, "boy", "#4a5a8a", hair="#7a5a38", arms=((-24, -92, -10, -86), (24, -92, 10, -86)), turn=1) + human(1370, 880, 1.9, "boy", "#2a2a3a", hair="#8a5a38", turn=1, arms=((-24, -92, -20, -60), (24, -92, 22, -60)))
    b += human(1480, 870, 1.8, "man", "#2a2a2a", hair="#4a3a2a", turn=1, arms=((-24, -135, -26, -92), (24, -135, 26, -92)))
    b += holder(110, 720, 160) + halo(110, 580, 220, .18)
    return svg(b, d)


def a28x1_soul():
    d, b = wall("#2c2024", "#3e2c2c", 780, "#2a1c18", wains="#35262a")
    b += rect(0, 0, 1600, 150, "#241a1c") + rect(0, 140, 1600, 24, "#4a3438") + rect(0, 164, 1600, 14, "#3a2a2e") + rect(0, 0, 80, 800, "#241a1c", 'opacity=".6"')
    b += halo(800, 300, 600, .1, "#f4e8c8") + halo(800, 300, 280, .14, "#f4e8c8")
    # a pale soft light under the cornice: the soul, drawn as a gentle white dove-like glow with rays
    b += f'<g transform="translate(800 290)"><path d="M-110 20 Q-70 -50 -10 -20 Q30 -60 100 -30 Q50 0 20 30 Q-40 70 -110 20Z" fill="#f4f0e4" opacity=".92"/><circle cx="-20" cy="-10" r="8" fill="#f4f0e4"/><path d="M-120 -20 Q-90 -70 -40 -50" stroke="#f4f0e4" stroke-width="6" fill="none" opacity=".6"/></g>' + "".join(f'<path d="M800 290 L{800+int(math.cos(a)*420)} {290+int(math.sin(a)*420)}" stroke="#f4e8c8" stroke-width="3" opacity=".12"/>' for a in [i * .5 for i in range(13)])
    b += icon_corner(1320, 360, True, 1.2) + halo(1320, 300, 240, .22, "#e86a4a")
    # below: the boy looking up with his head tilted back, the old nurse seated close beside him
    b += rect(520, 700, 560, 40, "#4a3226") + rect(520, 740, 560, 160, "#3a281e")
    b += f'<g transform="translate(700 720)"><path d="M-60 80 Q-56 -50 -10 -70 Q30 -70 50 -10 L66 80Z" fill="#4a4a5a"/><circle cx="-6" cy="-96" r="25" fill="{SKIN}"/><path d="M-34 -98 Q-34 -136 -6 -136 Q22 -136 22 -98 Q10 -86 -6 -92 Q-22 -86 -34 -98Z" fill="#b4a898"/><path d="M26 -50 L60 -130" stroke="#4a4a5a" stroke-width="14" stroke-linecap="round"/></g>'
    b += f'<g transform="translate(900 730)"><path d="M-40 70 Q-36 -20 0 -24 Q36 -20 40 70Z" fill="#6a8a52"/><circle cx="6" cy="-52" r="24" fill="{SKIN}"/><path d="M-20 -60 Q-18 -88 8 -84 Q30 -84 30 -56 Q18 -70 6 -68 Q-8 -68 -20 -60Z" fill="#7a5a38"/></g>'
    return svg(b, d)


def a28x2_inheritance():
    d, b = wall("#5a5a60", "#78726c", 700, "#4a3a30", wains="#68625e")
    b += pane(180, 120, 260, 380, "#aab4be", "#3a3030") + rect(0, 0, 1600, 900, "#14121a", 'opacity=".12"')
    # the old nurse's room, bare: a stripped bed, the open empty chest, a plain icon corner with a single small lamp
    b += rect(940, 520, 480, 180, "#4a3226") + rect(940, 440, 20, 260, "#4a3226") + rect(950, 560, 460, 110, "#c8c0a8") + rect(960, 570, 300, 20, "#e0d8c0")
    b += rect(560, 580, 300, 130, "#5a3a24") + rect(560, 520, 300, 70, "#4a2e1c", 'transform="rotate(-12 560 590)"') + rect(580, 600, 260, 100, "#1a1010") + "".join(rect(560 + x, 580, 12, 130, "#2a1c18") for x in (50, 140, 230)) + f'<path d="M600 700 h60 v-20 h-60Z" fill="#c8c0b0" opacity=".9"/>'
    b += icon_corner(1300, 330, True, .9) + halo(1300, 290, 150, .15, "#e86a4a")
    # her brother, a peasant in a coat and cap held in his hands, staring in disbelief at the few things; the steward woman with a list
    b += human(430, 840, 1.9, "man", "#6a5a48", hair="#a89888", trou="#3a2a24", arms=((-24, -135, -30, -80), (24, -135, 10, -80))) + rect(450, 744, 40, 24, "#3a2a24")
    b += human(720, 820, 1.7, "nurse", "#4a5a6a", arms=((-24, -122, -10, -92), (24, -122, 30, -118))) + paper(770, 640, 80, 10, 6)
    b += "".join(circ(620 + i * 22, 716 - (i % 2) * 4, 7, "#c8c0a0") for i in range(3)) + holder(1500, 700, 60) + halo(1500, 640, 200, .2)
    return svg(b, d)


FILES = {"23x1_stairs": a23x1_stairs, "25x1_flamande": a25x1_flamande, "25x2_orangery": a25x2_orangery, "25x3_farewell": a25x3_farewell,
         "27x1_remembering": a27x1_remembering, "27x2_orphans": a27x2_orphans, "28x1_soul": a28x1_soul, "28x2_inheritance": a28x2_inheritance}

if __name__ == "__main__":
    for n, fn in FILES.items():
        open(f"{OUT}/{n}.svg", "w", encoding="utf-8").write(fn()); print("wrote", n)
