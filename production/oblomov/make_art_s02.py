#!/usr/bin/env python3
"""Oblomov, segment 02 (1.V-1.VIII, 1.X-1.XI): five illustrations."""
import os, json, sys, math
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import artlib
from artlib import *
from chars import *


def cobweb(x, y, r, dx=1, dy=1, col="#e8e4d8", o=.55):
    out = ""
    for a in range(0, 91, 18):
        t = math.radians(a)
        out += line(x, y, x + dx * r * math.cos(t), y + dy * r * math.sin(t), col, 1.6, op(o))
    for k in (.35, .65, 1.0):
        pts = [(x + dx * r * k * math.cos(math.radians(a)), y + dy * r * k * math.sin(math.radians(a))) for a in range(0, 91, 18)]
        d = f"M{pts[0][0]:.0f} {pts[0][1]:.0f} " + " ".join(f"Q{(pts[i][0]+pts[i+1][0])/2 - dx*4:.0f} {(pts[i][1]+pts[i+1][1])/2 - dy*4:.0f} {pts[i+1][0]:.0f} {pts[i+1][1]:.0f}" for i in range(len(pts) - 1))
        out += path(d, "none", col, 1.4, op(o))
    return out


def sofa(x, y, w, col="#6a4a36", dark="#4a3226"):
    """(x, y) = left end, floor line; seat top is 170 above the floor."""
    b = rect(x, y - 330, w, 210, dark, 16) + rect(x - 40, y - 250, 60, 250, col, 14) + rect(x + w - 20, y - 250, 60, 250, col, 14)
    b += rect(x - 10, y - 172, w + 20, 86, col, 14) + rect(x - 10, y - 90, w + 20, 80, dark, 6)
    b += rect(x + 12, y - 10, 16, 20, "#2a1c14") + rect(x + w - 28, y - 10, 16, 20, "#2a1c14")
    b += "".join(circ(x + 30 + i * 60, y - 210 + (i % 2) * 6, 7, "#3a261c") for i in range(int(w / 60)))
    return b


def clock(x, y, r=40, t=(10, 10)):
    b = circ(x, y, r + 6, "#3a261c") + circ(x, y, r, "#efe6d2")
    b += "".join(line(x + (r - 8) * math.sin(math.radians(a)), y - (r - 8) * math.cos(math.radians(a)), x + (r - 2) * math.sin(math.radians(a)), y - (r - 2) * math.cos(math.radians(a)), INK, 3) for a in range(0, 360, 30))
    b += line(x, y, x + r * .5 * math.sin(math.radians(t[0] * 30)), y - r * .5 * math.cos(math.radians(t[0] * 30)), INK, 4) + line(x, y, x + r * .75 * math.sin(math.radians(t[1] * 6)), y - r * .75 * math.cos(math.radians(t[1] * 6)), INK, 3)
    b += line(x, y + r + 6, x, y + r + 90, "#8a6a30", 3) + circ(x, y + r + 96, 12, "#b58a42")
    return b


def slippers(x, y, s=1.0):
    return g(ell(0, 0, 34, 11, "#6a3a2c") + ell(14, -6, 22, 10, "#8a4a38") + ell(70, 4, 34, 11, "#6a3a2c") + ell(84, -2, 22, 10, "#8a4a38"), x, y, s)


def abacus(x, y, s=1.0, tilt=-10):
    b = rect(-70, -40, 140, 80, "#8a6a3a", 4) + rect(-60, -30, 120, 60, "#d8cdb0", 2)
    for i in range(4):
        b += line(-60, -22 + i * 15, 60, -22 + i * 15, "#4a3a28", 2)
        b += "".join(circ(-50 + j * 15 + (i * 7) % 20, -22 + i * 15, 6, "#7a3a2a") for j in range(5))
    return g(b, x, y, s, e=f'transform-origin="{x} {y}"') if False else f'<g transform="rotate({tilt} {x} {y})">{g(b, x, y, s)}</g>'


def dust(seed, x0, y0, x1, y1, n=70):
    r = R(seed)
    return "".join(circ(r.uniform(x0, x1), r.uniform(y0, y1), r.uniform(1.4, 3.2), "#fff6dc", op(f"{r.uniform(.25, .7):.2f}")) for _ in range(n))


def lightbeam(wx, wy, ww, wh, tx, ty, col="#fff0c0", o=.22):
    return path(f"M{wx} {wy} L{wx+ww} {wy} L{tx+ww*1.6:.0f} {ty} L{tx} {ty} Z", col, None, 0, op(o))


# 1 ------------------------------------------------ the dusty study, twelfth year in Petersburg
def study_dust():
    b = wall("#a8976e", "#988760", "#4a3022", 610)
    b += rect(0, 0, W, 40, "#00000025")
    b += window(110, 150, 300, 300, ("#e4dcc0", "#f2ead0"), rain=False, curtain="#7a6a48", garden=False)
    b += rect(70, 482, 380, 14, "#3a2a1c") + "".join(line(90 + i * 40, 496, 100 + i * 40, 508, "#d8cfae", 4, op(.5)) for i in range(9))  # dusty sill
    b += lightbeam(110, 150, 300, 300, 150, 780)
    b += cobweb(0, 0, 150, 1, 1) + cobweb(W, 0, 190, -1, 1) + cobweb(560, 40, 120, 1, 1, "#e8e4d8", .4)
    b += frame(1130, 130, 190, 140, "#5a6a58") + cobweb(1130, 130, 80, 1, 1) + frame(1340, 150, 150, 200, "#6a5a48")
    b += clock(780, 190)
    b += rug(520, 800, 380, "#5a3a3a")
    # round table with plates and bottles
    b += table(560, 580, 320, 180, "#d8cfb4")
    b += plate(500, 574, "#a8602c", 1.0) + plate(620, 584, "#b88c4a", .9) + cup(700, 562) + cup(440, 586, .9)
    b += rect(548, 534, 22, 44, "#3a5a40", 4) + rect(554, 520, 10, 16, "#3a5a40")
    # the sofa, with Oblomov in his gown sitting, an open book on his knee
    b += sofa(850, 800, 620)
    b += oblomov(1100, 800, 1.55, 1, sit=True, seat=None, arm=[(24, 70), (70, 96)], arm2=[(-4, 60), (30, 100)])
    b += slippers(930, 812, .9)
    b += rect(1190, 560, 70, 10, "#e8dcc0", 2) + rect(1192, 548, 66, 12, "#8a3a2c", 2)
    b += dust(3, 80, 220, 700, 760, 90) + glow(260, 360, 360, "#fff2c8", .35)
    return b


# 2 ------------------------------------------------ Zakhar on the stove couch in his anteroom
def zakhar_anteroom():
    b = wall("#6a5840", "#5a4a34", "#3a2a1e", 640)
    b += rect(0, 0, W, 30, "#00000030")
    # the stove couch: whitewashed brick block with a worn blanket
    b += rect(50, 560, 700, 260, "#a49a82", 6) + rect(50, 552, 700, 34, "#6a4a3a", 8) + "".join(rect(70 + i * 90, 600 + (i % 2) * 70, 78, 56, "#8f866e", 3) for i in range(7))
    b += rect(80, 520, 220, 40, "#8a3a30", 10) + path("M80 540 Q200 500 300 540", "none", "#a8503a", 6)  # pillow
    b += zakhar(430, 820, 1.55, 1, sit=True, arm=[(20, 64), (56, 112)])
    b += circ(407, 590, 9, "#7a6a54")  # the hole in the elbow
    # the door to the study, ajar, warm light, a bell on a spring
    b += rect(1180, 150, 330, 670, "#2a1a10", 6) + rect(1200, 170, 290, 650, "#e8c680", 4) + glow(1340, 500, 360, "#ffd890", .45)
    b += path("M1200 170 L1330 190 L1330 820 L1200 820 Z", "#4a2e20") + circ(1316, 520, 8, GOLD)
    b += line(1380, 70, 1380, 140, "#3a2a1c", 3) + path("M1360 150 Q1380 110 1400 150 Z", "#b58a42") + circ(1380, 156, 6, "#8a6a30")
    # bench with the livery coat, boots, a broom
    b += rect(840, 680, 280, 22, "#7a5632", 5) + rect(856, 700, 16, 120, "#3a281a") + rect(1088, 700, 16, 120, "#3a281a")
    b += path("M860 680 C870 600 960 580 1040 640 L1090 680 Z", "#3a3c40") + rect(930, 640, 40, 12, "#b0a070")
    b += ell(900, 818, 40, 12, "#1c1612") + path("M880 820 L880 770 L922 770 L930 820 Z", "#1c1612") + ell(1020, 820, 40, 12, "#1c1612")
    b += line(790, 820, 800, 380, "#5a3a1c", 8) + path("M770 790 L830 790 L822 840 L784 840 Z", "#a8803c") if False else line(790, 600, 810, 800, "#5a3a1c", 8)
    b += window(820, 190, 180, 200, ("#b0b4b2", "#cfd0c6"), rain=False, curtain=None, garden=False)
    b += cobweb(0, 0, 130, 1, 1) + cobweb(760, 30, 90, -1, 1, "#e8e4d8", .4)
    b += glow(1000, 300, 280, "#dfe4e0", .25) + dust(8, 60, 100, 800, 700, 40)
    return b


# 3 ------------------------------------------------ the butcher's bill: Oblomov throws up his hands
def accounts():
    b = wall("#9a8a68", "#8a7a5a", "#4a3224", 620)
    b += window(1240, 170, 250, 280, ("#d6d8d2", "#ece8d6"), rain=False, curtain="#6e2a34", garden=False)
    b += lightbeam(1240, 170, 250, 280, 1000, 800, "#fff0c0", .15)
    b += cobweb(0, 0, 160, 1, 1) + frame(120, 150, 200, 150, "#5a6a58") + cobweb(120, 150, 70, 1, 1)
    b += rug(780, 790, 420, "#5a3a3a")
    b += sofa(80, 800, 560)
    b += oblomov(330, 800, 1.7, 1, sit=True, arm=[(30, -30), (46, -96)], arm2=[(-14, -20), (6, -86)])  # both hands thrown up
    b += slippers(210, 815, .9)
    # table with the ham plate and ink
    b += table(1060, 640, 260, 170, "#d8cfb4") + plate(1010, 636, "#c08a7a", .9) + rect(1090, 610, 22, 28, "#222", 3) + line(1100, 610, 1114, 570, "#e8e0c8", 3)
    # Zakhar: sideways, grumpy, thrusting greasy account books and the abacus
    b += zakhar(840, 815, 1.7, -1, arm=[(-30, 60), (-72, 78)], arm2=[(-8, 62), (-30, 100)])
    b += abacus(738, 700, .75, -14)
    b += rect(700, 722, 54, 40, "#e0d8c0", 3, 'transform="rotate(-12 726 742)"') + rect(704, 716, 54, 40, "#c8bfa2", 3, 'transform="rotate(-6 726 742)"')
    b += "".join(rect(720 + i * 20, 842 + (i % 3) * 8, 36, 24, "#e0d8c0", 2, f'transform="rotate({i*37} {738+i*20} 854)"') for i in range(4))  # scattered bills on the carpet
    b += dust(11, 700, 220, 1450, 700, 50)
    return b


# 4 ------------------------------------------------ the silent reproach: cobwebs, the dusty mirror, the stained carpet
def reproach():
    b = wall("#8a7a62", "#7a6a52", "#3e2a1e", 600)
    b += rect(0, 0, W, 50, "#00000030")
    # picture with fringe of cobweb at left, mirror (veiled with dust) at right
    b += frame(150, 130, 300, 230, "#4a5a50") + path("M146 126 Q250 210 330 160 T456 134 L456 160 Q330 200 250 250 T146 190 Z", "#e8e4d8", None, 0, op(.35)) + cobweb(150, 130, 160, 1, 1) + cobweb(454, 130, 100, -1, 1, "#e8e4d8", .5)
    b += rect(1090, 100, 260, 400, "#3a2a1c", 10) + vgrad(1106, 116, 228, 368, "#a8aea8", "#8a9290", "#6a7270") + rect(1106, 116, 228, 368, "#d8d4c0", 0, op(.55))
    b += ell(1200, 340, 40, 52, "#3a3430", op(.3))  # a dim face in the dust
    b += line(1130, 190, 1160, 160, "#fff", 4, op(.5)) + line(1150, 220, 1230, 150, "#fff", 3, op(.3))
    b += rug(800, 790, 520, "#6a3030") + "".join(ell(560 + i * 130, 780 + (i % 2) * 30, 40, 8, "#3a2020", op(.5)) for i in range(6))  # stains
    b += lightbeam(1090, 100, 260, 120, 700, 780, "#ffe6b0", .14)
    # Oblomov on the sofa, with the glass of kvass in his hand, looking gently
    b += sofa(130, 790, 540)
    b += oblomov(400, 790, 1.6, 1, sit=True, arm=[(30, 50), (82, 20)], arm2=[(-6, 60), (34, 96)])
    b += ell(480, 590, 12, 5, "#e8e0c8")
    # Zakhar, sideways, eyes down and away
    b += zakhar(1010, 810, 1.75, -1, arm=[(-4, 70), (-6, 124)], arm2=[(-10, 60), (-10, 118)], coat="#4a4c4a")
    b += glow(560, 360, 300, "#ffe0a0", .25) + dust(19, 100, 150, 1400, 700, 60)
    return b


# 5 ------------------------------------------------ at the gate: Zakhar gossips with the coachmen
def gate_gossip():
    b = vgrad(0, 0, W, 560, "#c8cdd0", "#dcd8cc", "#e2d9c0")
    b += rect(0, 540, W, 360, "#7a7464") + vgrad(0, 540, W, 360, "#8a846e", "#4a4438")
    # the big yellow house with a dark archway, windows above
    b += rect(260, 60, 1080, 560, "#d6b866") + rect(260, 40, 1080, 30, "#9a7a4a") + rect(230, 20, 1140, 26, "#6a5a48")
    for j in range(3):
        for i in range(10):
            if j == 2 and 4 <= i <= 5: continue
            b += rect(300 + i * 100, 100 + j * 150, 48, 90, "#4a5058") + line(324 + i * 100, 100 + j * 150, 324 + i * 100, 190 + j * 150, "#d6b866", 3) + rect(292 + i * 100, 92 + j * 150, 64, 8, "#b89a52")
    b += path("M650 620 L650 360 Q800 270 950 360 L950 620 Z", "#2a2420") + path("M680 620 L680 380 Q800 310 920 380 L920 620 Z", "#4a3c30") + glow(800, 520, 200, "#d8c8a0", .25)
    b += rect(640, 610, 320, 20, "#8a8070")
    b += line(1230, 10, 1230, 40, "#2a2a2c", 6)
    # wooden bench by the wall with a boy and a maid
    b += woman(1300, 800, 1.35, -1, dress="#6a7a5a", hair="#6a4a34", style="scarf", arm=[(22, 60), (50, 90)])
    b += child(1210, 790, 1.5, -1, col="#8a6a5a", hair="#4a3a2a")
    # the coachman beside his horse and carriage
    b += horse(170, 770, 1.25, 1, "#5a3a28") + g(rect(-10, -110, 220, 36, "#2a2a2c", 6) + circ(30, -40, 46, "#1c1c20") + circ(190, -40, 46, "#1c1c20") + path("M10 -190 L200 -190 L196 -110 L10 -110 Z", "#3a3a48"), 330, 770, 1.0, 1)
    b += man(560, 800, 1.6, 1, coat="#3a4a5a", trousers="#28282e", hair="#5a3a24", beard=("#6a4a2c", 40), arm=[(18, 60), (60, 70)])
    # the doorkeeper with a broom, leaning
    b += man(1020, 800, 1.6, -1, coat="#6a5a3a", trousers="#34302a", hair="#8a8a84", beard=("#8a8a84", 46), apron=True, arm=[(14, 60), (18, 120)])
    b += line(1070, 800, 1090, 480, "#6a4a2a", 7) + path("M1070 800 L1110 800 L1100 740 L1076 740 Z", "#a8803c")
    # Zakhar in the middle, a bundle of clothes (the dress) on his arm, telling his tale
    b += zakhar(800, 830, 1.75, 1, arm=[(26, 60), (86, 72)], arm2=[(-12, 62), (-22, 106)])
    b += path("M848 650 C870 600 930 610 940 660 C950 700 900 730 860 720 Z", "#8a5a7a") + path("M860 640 C880 620 910 626 918 650", "none", "#b88aa6", 6)
    b += glow(800, 400, 500, "#fff4d0", .18)
    return b


ITEMS = [
    dict(name="s02_study_dust", fn=study_dust, part="1.V", para=1,
         alt="Oblomov in his faded gown sits on the sofa in a dusty study with cobwebs, a round table with plates and a clock on the wall.",
         focus=[[0.5, 0.55], [0.69, 0.55], [0.35, 0.68]], fx=None,
         fig={"caption": "Twelve years in Petersburg", "caption_ru": "Двенадцатый год в Петербурге"}, art_part=False),
    dict(name="s02_zakhar_anteroom", fn=zakhar_anteroom, part="1.VII", para=1,
         alt="Old Zakhar in a worn grey coat sits on the stove couch in the anteroom; the door of his master's study stands ajar with a bell above.",
         focus=[[0.5, 0.6], [0.27, 0.62], [0.85, 0.5]], fx=None,
         fig={"caption": "Zakhar in the anteroom", "caption_ru": "Захар в передней"}, art_part=False),
    dict(name="s02_accounts", fn=accounts, part="1.VIII", para=109,
         alt="Oblomov throws up his hands on the sofa while sulky Zakhar thrusts greasy account books and an abacus at him.",
         focus=[[0.5, 0.6], [0.2, 0.6], [0.52, 0.72]], fx=None,
         fig={"caption": "The butcher's bill", "caption_ru": "Счёт мяснику"}, art_part=False),
    dict(name="s02_reproach", fn=reproach, part="1.VIII", para=241,
         alt="Oblomov looks silently at Zakhar, who stares away at the cobwebs, the dusty mirror and the stained carpet.",
         focus=[[0.5, 0.55], [0.76, 0.35], [0.3, 0.7]], fx=None,
         fig=None, art_part=False),
    dict(name="s02_gate_gossip", fn=gate_gossip, part="1.X", para=1,
         alt="Zakhar with a bundle of clothes talks at the gate of the big house with a coachman, the doorkeeper, a maid and a boy.",
         focus=[[0.5, 0.65], [0.5, 0.78], [0.2, 0.75]], fx=None,
         fig={"caption": "Gossip at the gate", "caption_ru": "Беседа у ворот"}, art_part=False),
]

if __name__ == "__main__":
    os.makedirs("art", exist_ok=True)
    meta = [{k: v for k, v in it.items() if k != "fn"} for it in ITEMS]
    for it in ITEMS: artlib._ids[0] = 0; open(f"art/{it['name']}.svg", "w").write(svg(it['fn']()))
    json.dump(meta, open("art_meta_s02.json", "w"), ensure_ascii=False, indent=1)
