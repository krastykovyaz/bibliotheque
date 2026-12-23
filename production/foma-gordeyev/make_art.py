#!/usr/bin/env python3
"""Illustrations for «Foma Gordeyev» (Фома Гордеев): art/<name>.svg 1600x900, covers 3000x3000. Run in this folder; optional picture names (or "covers") as arguments."""
import math, os, sys
sys.dont_write_bytecode = True
import artlib
from artlib import *
from chars import *

# ------------------------------------------------------------------ settings
def room(col="#6a5a46", stripe="#5e4e3c", fy=650, floor="#3a2418"):
    return rect(0, 0, W, H, "#2a2024") + wall(col, stripe, floor, fy)
def win(x, y, w, h, night=False, curtain="#6e2a34", garden=True):
    return window(x, y, w, h, ("#141a30", "#2a3450") if night else ("#9bb0c8", "#e0d8c4"), False, curtain=curtain, garden=garden and not night)
def stars(seed=3, n=60, h=380, w=W):
    r = R(seed); return "".join(circ(r.uniform(0, w), r.uniform(0, h), r.uniform(1, 2.6), "#f1e6cc", op(f"{r.uniform(.4,.9):.2f}")) for _ in range(n))
def river(y, h, cols=("#8fb0c4", "#4a6c88"), seed=2, glint="#f4f0e0", n=60):
    r = R(seed); b = vgrad(0, y, W, h, *cols)
    for _ in range(n):
        yy = r.uniform(y + 8, y + h - 6); k = (yy - y) / h
        b += rect(r.uniform(-40, W), yy, r.uniform(30, 90) * (.5 + k), 3 + 2 * k, glint, 2, op(f"{r.uniform(.12,.4):.2f}"))
    return b
def shore(y, col="#4e6a48", seed=4, trees=True):
    b = hill(y - 30, col, seed, 24, h=int(y + 20))
    if trees:
        r = R(seed + 9)
        for i in range(46):
            x = i * 36 + r.uniform(-14, 14); hh = r.uniform(30, 62)
            b += path(f"M{x:.0f} {y-hh-8:.0f} L{x+18:.0f} {y-4:.0f} L{x-18:.0f} {y-4:.0f} Z", "#34503a")
    return b + rect(0, y, W, 22, "#b0986c")
def day(sky=("#93b6d0", "#ece4cc")):
    return vgrad(0, 0, W, H, *sky)
def clouds(seed, n=8, col="#f4f0e6", o=.7, h=260):
    r = R(seed); b = ""
    for _ in range(n):
        x, y = r.uniform(0, W), r.uniform(50, h)
        b += "".join(ell(x + d * 60, y + abs(d) * 10, 90 - abs(d) * 20, 34 - abs(d) * 6, col, op(o)) for d in (-1, 0, 1))
    return b
def smoke(x, y, n=7, col="#4a4650", dx=-60):
    return "".join(circ(x + i * dx, y - i * 22 - i * i * 2, 24 + i * 9, col, op(f"{max(.12, .8 - i*.1):.2f}")) for i in range(n))
def steamer(x, y, s=1.0, hull="#2e2a32", house_="#e8e2d0", wheel="#9a3c30", flip=1):
    """(x, y) = waterline under the middle; bow to the right."""
    b = smoke(-40, -260, col="#3a3640") + rect(-62, -250, 44, 130, "#1c1a20") + rect(-66, -232, 52, 16, "#a8433a")
    b += path("M-330 -70 L300 -70 Q360 -68 384 -52 L330 4 L-300 4 Z", hull) + rect(-320, -62, 650, 9, "#c8a060")
    b += rect(-240, -126, 430, 58, house_) + rect(-252, -134, 456, 12, "#8a6a4a") + "".join(rect(-224 + i * 46, -112, 24, 30, "#4a4450", 3) for i in range(9))
    b += rect(-150, -184, 190, 52, house_) + rect(-160, -192, 212, 10, "#8a6a4a") + "".join(rect(-134 + i * 44, -172, 26, 26, "#4a4450", 3) for i in range(4))
    b += path("M-82 4 A92 92 0 0 1 102 4 Z", wheel) + "".join(line(10, 0, 10 + 80 * math.cos(a), -80 * math.sin(a), "#e8e2d0", 5) for a in (math.pi * k / 7 for k in range(1, 7)))
    b += line(230, -70, 230, -230, "#3a2a20", 6) + path("M230 -230 L290 -214 L230 -198 Z", "#a8433a")
    b += path("M-360 14 L400 14", "none", "#ffffff", 10, op(.55))
    return g(b, x, y, s, flip)
def barge(x, y, s=1.0, col="#6a4a30", mast=True):
    b = path("M-270 -70 L270 -70 L220 6 L-220 6 Z", col) + "".join(line(-250 + i * 6, -52 + i * 18, 250 - i * 6, -52 + i * 18, "#3a2618", 3) for i in range(3))
    b += rect(-260, -84, 520, 16, "#8a6a44")
    if mast:
        b += line(0, -80, 0, -360, "#4a3424", 10) + line(0, -350, -220, -80, "#2a2018", 3) + line(0, -350, 220, -80, "#2a2018", 3) + path("M0 -360 L56 -346 L0 -332 Z", "#a8433a")
    b += rect(150, -140, 90, 58, "#7a5a3c") + path("M138 -138 L195 -170 L252 -138 Z", "#4a3020") + rect(178, -122, 30, 40, "#2a1c14")
    return g(b, x, y, s)
def raft(x, y, w, d=90):
    n = int(d / 18)
    b = path(f"M{x} {y} L{x+w} {y} L{x+w+40} {y+d} L{x-40} {y+d} Z", "#8a6440")
    for i in range(n):
        yy = y + i * d / n; k = 40 * i / n
        b += line(x - k, yy, x + w + k, yy, "#5a3c24", 4) + ell(x + w + k + 3, yy + 9, 6, 9, "#c8a070")
    return b + rect(x - 40, y + d, w + 80, 16, "#4a3020")
def bottle(x, y, s=1.0, col="#2e5a3e"):
    return g(path("M-12 0 L-12 -46 Q-12 -56 -5 -62 L-5 -80 L5 -80 L5 -62 Q12 -56 12 -46 L12 0 Z", col) + rect(-12, -36, 24, 16, "#e8dcb8"), x, y, s)
def chair(x, y, col="#7a5a3a"):
    return rect(x - 36, y - 92, 72, 14, col, 4) + rect(x - 32, y - 80, 10, 80, col) + rect(x + 24, y - 80, 10, 80, col) + rect(x - 38, y - 200, 12, 112, col)
def pigeon(x, y, s=1.0, flip=1):
    return g(path("M-20 0 Q0 -14 22 -4 Q10 10 -10 8 L-30 12 Z", "#f4f2ee") + path("M-4 -4 Q-14 -40 -36 -46 Q-10 -26 14 -4 Z", "#d8dce4") + circ(22, -7, 7, "#f4f2ee") + path("M28 -8 l9 3 l-9 3 Z", "#c8803c"), x, y, s, flip)
def apple(x, y, r=13): return circ(x, y, r, "#b8382c") + circ(x - r * .3, y - r * .3, r * .3, "#e8907a") + line(x, y - r, x + 4, y - r - 8, "#3a2a1a", 3)
def fire(x, y, s=1.0):
    return glow(x, y - 40 * s, 340 * s, "#ff9a3c", .7) + g(line(-60, 0, 50, -18, "#3a2416", 16) + line(-50, -18, 60, 0, "#2a1a10", 16) +
        path("M-44 -10 C-60 -60 -20 -66 -22 -110 C6 -86 4 -66 16 -56 C24 -76 40 -80 36 -100 C66 -66 58 -30 40 -10 Z", "#ff8a2a") + path("M-20 -10 C-28 -40 -4 -48 -2 -72 C16 -50 28 -34 20 -10 Z", "#ffd04a"), x, y, s)
def clock(x, y):
    return rect(x - 46, y - 420, 92, 420, "#4a2a18", 8) + circ(x, y - 372, 36, "#e8e0c8") + line(x, y - 372, x, y - 398, INK, 4) + line(x, y - 372, x + 18, y - 364, INK, 4) + \
        rect(x - 28, y - 310, 56, 220, "#1c100c", 6) + line(x, y - 300, x + 14, y - 150, GOLD, 5) + circ(x + 14, y - 144, 18, GOLD)
def town(y, seed=6, lit=True, col="#2c2a3a"):
    r = R(seed); b = ""; x = -20
    while x < W:
        w, h = r.uniform(130, 250), r.uniform(150, 300)
        b += rect(x, y - h, w - 8, h, col) + path(f"M{x-8:.0f} {y-h:.0f} L{x+w/2-4:.0f} {y-h-50:.0f} L{x+w:.0f} {y-h:.0f} Z", "#1e1c28")
        for i in range(int((w - 40) // 56)):
            for j in range(int(h // 90)):
                b += rect(x + 24 + i * 56, y - h + 28 + j * 86, 28, 42, "#ffc873" if lit and r.random() < .28 else "#16141e")
        x += w
    return b
def lamppost(x, y, s=1.0):
    return glow(x, y - 320 * s, 240 * s, "#ffc873", .6) + g(rect(-6, -300, 12, 300, "#14101a") + rect(-24, -344, 48, 46, "#ffd890", 4) + path("M-32 -344 L32 -344 L0 -372 Z", "#14101a"), x, y, s)

# ------------------------------------------------------------------ I
def ice_barge():
    b = day(("#8d9cae", "#d8d4cc")) + clouds(2, 9, "#b8bcc4", .8) + shore(430, "#7a7a70", 5, False)
    b += river(452, 450, ("#7a8c9c", "#3e5266"), 3)
    b += g(barge(0, 0, 1, "#5a3c28"), 1050, 640, 1.25, 1, 'transform-origin="0 0"').replace('scale(1.250 1.250)', 'scale(1.25) rotate(-13)')
    r = R(12)
    for _ in range(70):
        x, y = r.uniform(380, W), r.uniform(480, 880); s = .4 + (y - 450) / 330
        if 640 < y < 670 or r.random() < .9:
            b += path(f"M{x:.0f} {y:.0f} l{50*s:.0f} {-16*s:.0f} l{46*s:.0f} {10*s:.0f} l{-20*s:.0f} {22*s:.0f} l{-58*s:.0f} {4*s:.0f} Z", r.choice(["#e8eef2", "#d0dce4", "#f4f6f8"]))
    b += "".join(path(f"M{x} {y} l60 -70 l34 30 l30 -52 l26 92 Z", "#eef3f6") for x, y in ((790, 690), (1240, 700), (1040, 712)))
    b += path("M0 560 C200 540 380 600 520 700 C600 780 640 850 660 900 L0 900 Z", "#5a4a38") + path("M0 560 C200 540 380 600 520 700", "none", "#e8eef2", 18)
    b += ignat(270, 830, 1.65, 1, arm=[(30, 40), (64, 4)], arm2=[(-24, 56), (-14, 108)])
    return b
def birth_son():
    b = room("#7a5a48", "#6a4c3c", 640) + win(1190, 120, 250, 320, curtain="#7a3a34")
    b += rect(150, 160, 130, 170, GOLD, 6) + rect(164, 174, 102, 142, "#5a2418") + circ(215, 226, 28, "#d9a860") + path("M178 310 Q215 240 252 310 Z", "#c79a4a") + candle(215, 380, .9) + rect(160, 380, 110, 12, "#4a2a18")
    b += rect(560, 640, 30, 130, "#4a3020") + rect(980, 640, 30, 130, "#4a3020") + rect(540, 620, 490, 30, "#6a4a30", 6)
    b += anfisa(1090, 850, 1.75, -1, dress="#8a6a5a", arm=[(30, 56), (84, 74)], arm2=[(20, 70), (70, 96)])
    b += path("M660 530 L930 530 L900 622 L690 622 Z", "#9a7448") + line(668, 562, 922, 562, "#5a4028", 7) + ell(795, 530, 136, 24, "#b8d0dc")
    b += ell(808, 510, 40, 30, "#d98a7a") + circ(766, 488, 28, "#e0988a") + circ(756, 484, 3, INK) + path("M752 500 q8 8 16 0", "none", INK, 3) + path("M824 500 q26 -20 40 -36 M814 492 q10 -30 0 -44", "none", "#d98a7a", 13)
    b += ignat(390, 860, 1.75, 1, coat="#3a2a3a", tilt=14, arm=[(-30, 66), (-44, 112)], arm2=[(-34, 60), (-30, 108)])
    b += rug(800, 862, 340)
    return b

# ------------------------------------------------------------------ II
def on_the_bridge():
    b = day() + clouds(4) + shore(400, "#5e7e54", 8) + river(422, 480, seed=6)
    b += steamer(1270, 500, .42)
    b += rect(0, 690, W, 210, "#8a6a48") + "".join(line(x, 690, x - 60, 900, "#5a4028", 4) for x in range(60, 1800, 110))
    b += rect(0, 580, 1040, 16, "#4a3020", 6) + "".join(rect(x, 590, 12, 110, "#4a3020") for x in range(20, 1040, 90))
    b += ignat(430, 850, 1.75, 1, grey=True, arm=[(36, 50), (80, 30)]) + boy(690, 850, 1.9, 1, arm=[(34, 40), (64, 24)])
    return b
def aunt_tales():
    b = room("#3c3a54", "#34324a", 650, "#2a1a16") + win(1180, 130, 250, 310, True, "#2a2644") + stars(9, 14, 300, 250).replace('cx="', 'data-x="') 
    b += circ(1350, 220, 30, "#f1e6cc")
    b += rect(280, 420, 40, 340, "#4a2e1e", 8) + rect(300, 650, 560, 30, "#6a4a30") + rect(820, 560, 36, 220, "#4a2e1e", 8)
    b += ell(410, 560, 105, 45, "#ece6d8") + g(boy(0, 0, 1, 1, "#e8e0d0", sit=True), 0, 0, 0) 
    b += circ(420, 520, 48, SKIN) + path("M372 520 C366 456 452 444 474 500 C446 492 420 496 400 512 L388 540 Z", BLACK) + circ(440, 516, 4.5, INK) + circ(465, 516, 4.5, INK) + path("M444 543 q8 6 16 0", "none", INK, 3)
    b += path("M360 580 C460 540 640 560 830 590 L850 660 L330 660 Z", "#8a3c34") + path("M360 582 C460 550 640 566 830 594", "none", "#e8e0d0", 14)
    b += chair(1000, 830, "#5a3a24") + anfisa(990, 830, 1.8, -1, sit=True, arm=[(30, 56), (80, 40)], arm2=[(30, 66), (66, 86)])
    b += table(1330, 640, 190, 180, "#6a5a5a") + candle(1330, 636, 1.5)
    # a fairy-tale rider in the dark above the bed
    b += g(horse(0, 0, 1, 1, "#d8d4ec") + path("M-10 -196 L-24 -270 L14 -296 L34 -268 L26 -196 Z", "#d8d4ec") + circ(8, -314, 20, "#d8d4ec") + line(20, -250, 90, -330, "#d8d4ec", 8), 560, 390, .8, 1, op(.33))
    return b
def drowned_night():
    b = vgrad(0, 0, W, 460, "#07080f", "#1c2234") + river(440, 460, ("#141c2c", "#05070c"), 7, "#4a5a78", 70)
    for i, x in enumerate((240, 420, 1250, 1420, 1540)):
        b += path(f"M{x-90} 452 L{x+90} 452 L{x+66} 476 L{x-66} 476 Z", "#0a0b12") + line(x, 452, x, 280 + i * 14, "#0a0b12", 6) + glow(x, 440, 50, "#ffc873", .9) + circ(x, 440, 5, "#ffe8b0")
    b += ell(1000, 700, 290, 100, "#c8a860", op(.22)) + ell(1000, 700, 190, 66, "#e8cc80", op(.25))
    b += ell(1010, 706, 92, 36, "#14161c") + ell(1000, 692, 46, 30, "#9aa8a0", op(.75)) + path("M952 690 C970 650 1040 652 1058 690 C1030 670 986 668 952 690 Z", "#1a1a20")
    b += "".join(ell(1000, 708, rx, rx * .22, "none", 'stroke="#c8b888" stroke-width="3" opacity=".3"') for rx in (130, 180, 240))
    b += path("M0 560 L640 600 L600 900 L0 900 Z", "#241a16") + rect(0, 540, 660, 30, "#3a2a20", 6) + "".join(rect(x, 560, 14, 120, "#3a2a20") for x in range(40, 640, 100))
    b += line(470, 470, 930, 680, "#6a4a30", 12) + path("M930 680 q34 6 26 34", "none", "#8a8a94", 8)
    b += worker(330, 820, 1.45, 1, v=1, coat="#3a3a48", arm=[(50, 40), (104, 70)], arm2=[(40, 50), (84, 60)])
    b += boy(120, 840, 1.6, 1, col="#d8d0c0") + glow(560, 560, 200, "#ffc873", .45) + rect(548, 540, 26, 34, "#ffd890", 4)
    return b

# ------------------------------------------------------------------ III
def pigeons():
    b = day(("#4f86b8", "#cfe0e4")) + clouds(11, 6)
    r = R(4)
    for i in range(16):
        b += pigeon(r.uniform(500, 1500), r.uniform(70, 420), r.uniform(.7, 1.7), r.choice((1, -1)))
    b += town(900, 3, False, "#7a6a5a")
    b += path("M-40 700 L260 600 L900 590 L1180 700 Z", "#8a3c30") + "".join(line(260 + i * 90, 600, 100 + i * 130, 700, "#6a2a22", 5) for i in range(8)) + rect(-40, 696, 1240, 220, "#6a4a30")
    b += "".join(line(x, 700, x, 900, "#4a3020", 5) for x in range(0, 1200, 80))
    b += boy(330, 690, 1.7, 1, col="#a8433a", arm=[(30, 10), (50, -60)], arm2=[(-20, 0), (-34, -70)])
    b += boy(560, 690, 1.35, 1, col="#4a6a54", hair="#141014", arm=[(34, 30), (60, -20)], wide=.75) + boy(770, 690, 1.6, 1, col="#42608a", hair="#c2602a", arm=[(20, 40), (24, -10)])
    b += line(960, 700, 1070, 250, "#5a3a24", 8) + path("M1070 250 L1140 270 L1076 306 Z", "#d8c8a0") + rect(930, 620, 150, 80, "#c8a878") + "".join(line(942 + i * 22, 620, 942 + i * 22, 700, "#6a4a30", 4) for i in range(6))
    return b
def orchard_caught():
    b = day(("#a8c4d0", "#e8dcb8")) + hill(520, "#7e9a58", 5) + rect(0, 560, W, 340, "#6e8a48")
    b += "".join(rect(x, 420, 46, 250, "#8a6a48") + path(f"M{x} 420 l23 -26 l23 26 Z", "#8a6a48") for x in range(0, 1600, 56)) + rect(0, 480, W, 18, "#6a4a30")
    for x, h, sd in ((190, 640, 2), (1400, 600, 5)):
        b += tree(x, 790, h, seed=sd)
        r = R(sd + 3); b += "".join(apple(x + r.uniform(-130, 130), 790 - h * .68 + r.uniform(-120, 110)) for _ in range(20))
    b += tufts(8, 620, 890, 70, "#4a6432")
    b += boy(760, 850, 2.3, 1, arm=[(30, 56), (10, 82)], arm2=[(-30, 50), (-50, 90)])
    b += man(970, 850, 1.55, -1, coat="#55604a", trousers="#3a3a40", hair="#cfcac0", style="bald", moust="#cfcac0", wide=.75, arm=[(50, 26), (116, 46)], arm2=[(40, 50), (100, 66)])
    b += "".join(apple(x, y, 17) for x, y in ((650, 860), (712, 874), (600, 872), (834, 868), (776, 604), (744, 624)))
    return b
def kama_loading():
    b = day(("#9ac0dc", "#f4e4c0")) + circ(1360, 190, 66, "#fff0c0") + glow(1360, 190, 380, "#ffe0a0", .6) + shore(380, "#46664a", 3) + river(402, 500, seed=8)
    b += barge(560, 560, 1.0, "#6a4a30") + barge(1290, 500, .7, "#5a3c28", False) + "".join(ell(x, 468 - (i % 2) * 16, 34, 22, "#d8c49a") for i, x in enumerate(range(400, 640, 46)))
    b += path("M0 700 C300 640 700 690 900 730 C1150 780 1400 720 1600 700 L1600 900 L0 900 Z", "#b89a6c") + line(520, 560, 760, 750, "#8a6a44", 34) + line(520, 548, 760, 738, "#c8a878", 10)
    for i, (x, y, s) in enumerate(((820, 790, 1.0), (680, 690, .82), (560, 590, .66))):
        b += worker(x, y, s, -1, v=i, tilt=18, arm=[(30, 10), (4, -30)]) + ell(x + 18 * s, y - 298 * s, 62 * s, 36 * s, "#d8c49a") + line(x + 40 * s, y - 326 * s, x + 56 * s, y - 340 * s, "#8a7450", 6)
    b += palageya(1110, 860, 1.6, -1, arm=[(30, 40), (10, 70)]) + woman(1470, 850, 1.3, -1, dress="#42608a", hair="#d8c060", style="scarf")
    b += foma(1360, 870, 1.65, -1, beard=False, coat="#3a3444", arm=[(20, 60), (20, 112)])
    b += "".join(ell(x, y, 60, 42, "#cdb78a") + line(x - 8, y - 38, x + 8, y - 52, "#8a7450", 8) for x, y in ((90, 850), (200, 865), (150, 800)))
    return b
def cabin_evening():
    b = room("#3a2a30", "#322428", 650, "#24140f")
    b += rect(120, 120, 560, 340, "#1c100c", 8) + vgrad(140, 140, 520, 300, "#141c38", "#3a3450") + rect(140, 340, 520, 100, "#1a2438")
    b += fire(380, 360, .55) + ell(380, 380, 60, 10, "#ff9a3c", op(.5)) + "".join(g(man(0, 0, 1, f, coat="#0c0a10", trousers="#0c0a10", hair="#0c0a10", shirt="#0c0a10", sit=True), x, 368, .3) for x, f in ((270, 1), (500, -1))) + stars(5, 20, 230, 520).replace('cx="', 'cx="') 
    b += line(400, 140, 400, 440, "#1c100c", 12) + path("M100 100 L250 100 C230 250 170 300 190 480 L100 480 Z", "#7a2c30") + path("M700 100 L560 100 C580 250 640 300 610 480 L700 480 Z", "#7a2c30")
    b += rect(820, 620, 560, 90, "#6a2c34", 20) + rect(840, 500, 520, 140, "#7a343c", 30) + rect(850, 700, 20, 70, "#2a1a14") + rect(1330, 700, 20, 70, "#2a1a14")
    b += foma(980, 830, 1.65, 1, beard=False, sit=True, coat="#d8d0c0", arm=[(30, 56), (70, 66)])
    b += palageya(1270, 830, 1.65, -1, sit=True, arm=[(30, 46), (86, 46)], tilt=8)
    b += table(560, 650, 260, 180, "#8a7a68") + bottle(520, 645) + bottle(580, 650, .8, "#6a3a24") + cup(630, 645) + glow(700, 560, 500, "#ff9a3c", .25)
    return b
def upstream():
    b = day(("#7c92aa", "#d8c8b0")) + clouds(14, 9, "#c8c4c8", .8) + shore(400, "#5a6e50", 2) + river(422, 500, ("#7c98ac", "#38526a"), 5)
    b += steamer(1220, 530, .5, flip=-1)
    b += "".join(path(f"M{0} {640+i*44} q200 -30 400 0 t400 0 t400 0 t420 0", "none", "#e8eef2", 6 - i, op(.45)) for i in range(4))
    b += rect(0, 740, W, 160, "#7a5a3c") + "".join(line(x, 740, x - 40, 900, "#4a3020", 4) for x in range(60, 1700, 120))
    b += rect(0, 590, W, 20, "#e8e2d0", 6) + "".join(rect(x, 608, 14, 135, "#e8e2d0") for x in range(10, W, 76))
    b += rect(0, 0, W, 70, "#e8e2d0") + rect(0, 70, W, 16, "#8a6a4a") + rect(150, 70, 26, 680, "#e8e2d0") + rect(1500, 70, 26, 680, "#e8e2d0")
    b += foma(640, 830, 1.75, 1, beard=False, coat="#2a2a38", tilt=10, arm=[(40, 46), (84, 62)], arm2=[(30, 56), (70, 66)])
    return b
def under_apple_tree():
    b = day(("#8fc0e0", "#eef0d8")) + hill(540, "#86a460", 7) + rect(0, 570, W, 330, "#74964c") + house(1330, 580, .9, "#d9cdb0", "#3f6a4a") + tufts(3, 600, 890, 80, "#52743a")
    b += tree(470, 800, 820, "#3a2818", ("#4a7038", "#5c8444", "#3c5c30"), 12)
    r = R(21); b += "".join(apple(470 + r.uniform(-240, 240), 230 + r.uniform(-130, 150), 14) for _ in range(30))
    b += "".join(path(f"M{x} 250 L{x+50} 250 L{x+180} 830 L{x+90} 830 Z", "#fff4c0", e=op(.13)) for x in (430, 600))
    b += rect(540, 600, 40, 200, "#6a4424", 8) + rect(540, 700, 200, 30, "#6a4424", 8) + rect(710, 720, 24, 100, "#5a3418")
    b += ignat(620, 820, 1.55, 1, grey=True, sit=True, coat="#eeeae0", trousers="#d8d4c8", shirt="#f8f6ee", arm=[(36, 60), (84, 68)], tilt=-6)
    b += rect(560, 590, 36, 180, "#6a4424", 8)
    b = b if False else b
    b += table(950, 660, 280, 170) + samovar(950, 655, 1.0) + cup(860, 655, 1.1) + cup(1050, 658, 1.1)
    b += chair(1190, 830) + foma(1180, 830, 1.6, -1, beard=False, sit=True, coat="#42506a", arm=[(30, 58), (70, 68)])
    return b

# ------------------------------------------------------------------ IV
def funeral():
    b = day(("#77787e", "#c4bcac")) + clouds(7, 10, "#8a8a90", .8) + town(560, 8, False, "#8a8078")
    b += rect(0, 556, W, 344, "#8a7a62")
    r = R(6)
    for row, (y, s) in enumerate(((600, .55), (640, .68), (690, .82))):
        for i in range(20):
            x = 20 + i * 84 + r.uniform(-20, 20) + row * 25
            if row == 2 and x > 500: continue
            b += g(merchant(0, 0, 1, -1, v=i + row), x, y, s) if (i + row) % 4 else woman(x, y, s, -1, dress="#2a2630", hair="#1c141a", style="scarf")
    # coffin carried forward
    b += merchant(690, 800, 1.25, -1, v=1) + merchant(1010, 800, 1.25, -1, v=3)
    b += path("M560 420 L1120 400 L1170 450 L1140 500 L590 520 L540 468 Z", "#c79a4a") + line(570, 470, 1140, 452, "#8a6a30", 8) + path("M840 410 L840 500 M800 436 L880 434", "none", "#f4efe2", 10)
    b += merchant(620, 860, 1.4, -1, v=2) + merchant(1100, 860, 1.4, -1, v=4)
    b += man(210, 870, 1.55, -1, coat="#c79a4a", trousers="#8a6a30", hair="#cfcac0", style="long", beard=("#cfcac0", 80), shirt="#c79a4a", arm=[(30, 50), (60, 20)]) + path("M118 390 l0 90 M92 412 l52 0", "none", "#e8c870", 9)
    b += foma(1330, 880, 1.75, -1, beard=True, coat="#1c1a22", tilt=12) + mayakin(1500, 880, 1.75, -1, coat="#26242a", tilt=6)
    return b
def foundation():
    b = day(("#a0bcd4", "#e8e0c8")) + clouds(5, 7) + town(520, 14, False, "#b0a08a") + rect(0, 515, W, 385, "#a89070")
    r = R(3); b += "".join(g(merchant(0, 0, 1, r.choice((1, -1)), v=i), 40 + i * 74, 560 + r.uniform(-8, 8), .5) for i in range(22))
    b += "".join(rect(470 - i * 8, 690 - i * 22, 300 + i * 16, 18, "#c89a5a", 4) for i in range(3))
    for row in range(3):
        b += "".join(rect(560 + i * 96 + (row % 2) * 40, 790 - row * 36, 88, 32, "#a8503c", 3) for i in range(5))
    b += man(330, 830, 1.55, 1, coat="#d8c070", trousers="#8a6a30", hair="#cfcac0", style="long", beard=("#cfcac0", 84), shirt="#d8c070", arm=[(40, 40), (90, 30)]) + path("M424 455 l0 -70 M402 405 l44 0", "none", "#c79a4a", 9)
    b += man(170, 820, 1.45, 1, coat="#1e3a34", hair="#cfcac0", style="bald", moust="#cfcac0", chain=True, wide=.95)
    b += foma(1080, 870, 1.65, -1, coat="#1c1a22", arm=[(30, 50), (80, 60)]) + mayakin(930, 860, 1.6, -1, arm=[(30, 40), (70, 20)])
    b += medynskaya(1350, 860, 1.65, -1, dress="#3a3450") + woman(1500, 850, 1.5, -1, dress="#6a3a4a", hair="#4a2a20")
    b += path("M985 612 l40 -10 l6 26 l-40 8 Z", "#c8ccd4")
    return b
def lyuba_lamp():
    b = room("#5a4a5a", "#4e404e", 660) + win(170, 110, 260, 350, curtain="#4a2c30") + window(560, 110, 260, 350, ("#4a3a5a", "#e8945a"), False, 8, "#4a2c30")
    b += clock(1460, 800) + rect(980, 420, 240, 260, "#4a2a18", 8) + "".join(rect(1000, 450 + i * 70, 200, 8, "#c79a4a") for i in range(3)) + samovar(1100, 450, .5) + cup(1040, 520) + cup(1150, 520) + plate(1100, 588, "#cfd6e4")
    b += glow(690, 250, 420, "#ffc873", .55) + line(690, 0, 690, 190, "#8a6a30", 6) + path("M640 190 L740 190 L780 260 L600 260 Z", "#3a6a4a") + ell(690, 262, 70, 12, "#fff0c0")
    b += table(690, 640, 380, 180, "#b89a7a")
    b += chair(400, 830) + foma(390, 830, 1.65, 1, sit=True, arm=[(30, 58), (80, 60)])
    b += lyuba(860, 840, 1.85, -1, dress="#7a5a7a", arm=[(30, -10), (94, -50)], arm2=[(-6, 58), (14, 98)])
    b += path("M762 340 l-60 -74", "none", "#c8a060", 4) + rug(800, 866, 520)
    return b

# ------------------------------------------------------------------ V
def sleigh_field():
    b = day(("#78aede", "#e8f0f4")) + circ(1330, 150, 54, "#fff4c8") + glow(1330, 150, 300, "#fff0b0", .7) + clouds(9, 5)
    b += shore(470, "#8a9aa0", 6, True) + rect(0, 486, W, 414, "#e4ecf0")
    r = R(5)
    for _ in range(34):
        x, y = r.uniform(0, W), r.uniform(510, 890); k = (y - 470) / 300
        b += ell(x, y, r.uniform(40, 130) * k, r.uniform(8, 18) * k, r.choice(["#5a4436", "#6a5240", "#b8ccd8"]))
    for _ in range(13):
        x, y = r.uniform(60, 1540), r.uniform(560, 880)
        b += ell(x, y, 17, 10, "#17121a") + circ(x + 14, y - 8, 7, "#17121a") + path(f"M{x+19} {y-9} l13 4 l-12 3 Z", "#8a8a8a") + path(f"M{x-4} {y+9} l-2 10 M{x+6} {y+9} l2 10", "none", "#17121a", 2)
    b += path("M0 800 C500 760 1000 790 1600 740", "none", "#9a9088", 26) + path("M0 850 C500 815 1000 845 1600 795", "none", "#9a9088", 18)
    b += horse(1100, 760, 1.35, 1, "#4a2a1a") + line(1100, 560, 1215, 530, "#8a2a2a", 10) + line(700, 640, 1100, 560, "#2a1a10", 7)
    b += foma(560, 704, 1.1, 1, sit=True, coat="#4a3a2a") + mayakin(690, 704, 1.15, 1, sit=True, coat="#2a2a30", arm=[(-10, 40), (-50, 20)])
    b += path("M380 580 C350 700 400 772 520 772 L820 762 C880 752 900 690 890 620 L860 620 C850 640 820 642 780 642 L500 644 C440 644 420 620 420 580 Z", "#7a2c28")
    b += path("M340 790 L900 772 Q950 764 940 720", "none", "#2a1a10", 14) + line(470, 745, 470, 790, "#2a1a10", 12) + line(780, 740, 780, 776, "#2a1a10", 12)
    return b

# ------------------------------------------------------------------ VI
def bead_curtain():
    b = room("#6a3a52", "#5e3048", 660, "#3a1c1c") + frame(380, 130, 230, 170) + win(1220, 120, 250, 340, True, "#8a4a6a")
    b += rect(590, 600, 640, 100, "#3c6a64", 24) + path("M590 600 C590 420 700 440 800 470 C940 520 1080 420 1230 470 L1230 640 L590 640 Z", "#2e5650") + rect(620, 690, 18, 90, "#c79a4a") + rect(1180, 690, 18, 90, "#c79a4a")
    b += medynskaya(850, 800, 1.8, 1, sit=True, dress="#e8dcd4", arm=[(20, 60), (60, 90)], tilt=14)
    b += tree(560, 780, 330, "#3a2a18", ("#3f6a44", "#2e5436"), 3) + path("M520 780 L600 780 L586 840 L534 840 Z", "#8a5a3a")
    b += lamp(1340, 640, 1.3, "#d8708a") + table(1340, 645, 170, 190, "#5a2a3a") + rug(880, 830, 480, "#7a3040")
    b += rect(0, 0, 300, H, "#2a1420") + rect(280, 0, 40, H, "#4a2430")
    cols = ["#e8b850", "#78b0a0", "#d8607a", "#b898d8", "#e8e0c8"]
    for i, x in enumerate(range(336, 760, 34)):
        ln = 900 if i < 5 else 900 - (i - 4) * 105
        for j, y in enumerate(range(12, max(ln, 90), 30)):
            b += circ(x + math.sin(j * .5 + i) * 5, y, 8, cols[(i + j // 3) % 5], op(.85))
    b += foma(170, 880, 2.0, 1, coat="#141218", trousers="#100e14", arm=[(30, 40), (90, 20)])
    b += rect(1520, 0, 80, H, "#2a1420")
    return b
def moon_walk():
    b = vgrad(0, 0, W, H, "#121a38", "#3a4668") + stars(4, 50, 300) + circ(1250, 160, 66, "#f4f0dc") + glow(1250, 160, 360, "#dce4ff", .5)
    b += town(640, 21, True, "#2a2e48") + rect(0, 640, W, 260, "#3a425e")
    b += "".join(path(f"M{x} 640 L{x+170} 640 L{x+70} 900 L{x-150} 900 Z", "#20263c", e=op(.6)) for x in (180, 640, 1280))
    for x in (130, 1440):
        b += rect(x - 12, 430, 24, 300, "#10101c") + path(f"M{x} 500 q-60 -60 -130 -80 M{x} 470 q50 -90 120 -100 M{x} 440 q-20 -80 -60 -130 M{x} 440 q30 -60 20 -150", "none", "#10101c", 10)
        b += path(f"M{x} 730 q80 60 240 70 M{x+90} 778 q30 40 110 90", "none", "#161a2c", 7)
    for x, y, rx in ((560, 820, 150), (900, 860, 190), (1180, 790, 110)):
        b += ell(x, y, rx, rx * .14, "#c8d4ec", op(.8)) + path(f"M{x-rx*.6:.0f} {y} l{rx*.5:.0f} -8 l{rx*.2:.0f} 14 M{x} {y-6} l{rx*.5:.0f} 12", "none", "#5a6a8a", 3)
    b += foma(720, 820, 1.7, 1, coat="#15131c", tilt=14, arm=[(36, 56), (80, 90)]) + line(844, 530, 905, 848, "#8a6a40", 8)
    b += "".join(path(f"M{x} {y} l8 -18 l6 16 Z", "#e8f0ff") for x, y in ((890, 840), (925, 848), (870, 830)))
    return b

# ------------------------------------------------------------------ VII
def shchurov_room():
    b = room("#8a7a52", "#7a6a46", 650)
    b += rect(230, 110, 300, 340, "#3a281c") + vgrad(245, 125, 270, 310, "#b8c4cc", "#d8d4c8") + path("M245 330 L300 250 L450 250 L515 320 L515 435 L245 435 Z", "#8a4434") + "".join(line(270 + i * 40, 250, 250 + i * 46, 435, "#6a2e24", 4) for i in range(6)) + line(380, 125, 380, 435, "#3a281c", 9)
    b += rect(820, 520, 50, 240, "#4a2e1e", 8) + rect(840, 640, 560, 40, "#d8d0bc") + rect(850, 680, 540, 30, "#6a4a30") + rect(1370, 560, 40, 220, "#4a2e1e", 8) + ell(1300, 625, 80, 34, "#ece6d8")
    b += shchurov(960, 800, 1.95, -1, sit=True, coat="#c8c0ac", trousers="#8a8474", arm=[(16, 64), (30, 108)], arm2=[(-20, 60), (10, 108)], tilt=6)
    b += table(560, 650, 240, 180, "#b8a888") + samovar(560, 645, .95) + cup(460, 645) + cup(655, 650)
    b += foma(160, 870, 1.8, 1, coat="#23303a", arm=[(20, 62), (34, 100)])
    return b
def club_fight():
    b = room("#3a5a4a", "#324e40", 640, "#3a2418") + "".join(frame(x, 130, 200, 160) for x in (130, 1270))
    b += glow(800, 150, 520, "#ffd890", .55) + line(800, 0, 800, 120, GOLD, 6) + ell(800, 130, 130, 18, GOLD) + "".join(candle(690 + i * 55, 126, .5) for i in range(5))
    b += table(260, 650, 330, 170) + bottle(200, 645) + bottle(300, 650, .9, "#6a3a24") + plate(260, 652)
    b += g(man(0, 0, 1, -1, coat="#4a4650", hair="#6a6660", style="short", moust="#6a6660", wide=1.55, chain=True, arm=[(20, -10), (70, -60)], arm2=[(-30, -10), (-60, -70)]), 940, 850, 1.7).replace("scale(1.700 1.700)", "scale(1.7) rotate(13)")
    b += foma(690, 860, 1.85, 1, coat="#17151c", arm=[(56, 0), (132, -44)], arm2=[(-30, 0), (-20, -80)])
    b += circ(1002, 690, 20, GOLD) + path("M960 610 Q1040 620 1002 690", "none", GOLD, 5)
    b += man(1310, 850, 1.55, -1, coat="#5a4a3a", hair="#a8743a", style="short", moust="#a8743a", arm=[(30, 30), (90, 10)]) + merchant(1470, 850, 1.5, -1, v=1, arm=[(10, 20), (40, -30)])
    b += g(chair(0, 0), 470, 850, 1, 1, "").replace("scale(1.000 1.000)", "rotate(-62)")
    return b

# ------------------------------------------------------------------ VIII
def far_bank():
    return day(("#8cb4d4", "#f0e0c0")) + clouds(6, 6) + shore(360, "#5a7258", 9) + river(382, 520, ("#9ab0b0", "#4a5e6a"), 10)
def raft_party():
    b = far_bank() + raft(120, 610, 1300, 180)
    b += fire(250, 660, .6) + path("M180 540 L250 470 L320 540 M250 470 L250 560", "none", "#2a1a10", 7) + ell(250, 560, 40, 26, "#1c1820")
    b += foma(560, 730, 1.3, 1, sit=True, coat="#8a3a30", arm=[(30, 56), (80, 56)], seat="#5a3a24") + sasha(670, 720, 1.3, -1, sit=True, seat="#5a3a24")
    b += man(980, 730, 1.3, -1, sit=True, seat="#5a3a24", coat="#8a8272", hair="#b8905a", style="bald", moust="#b8905a", wide=.85, tilt=10) + woman(1210, 730, 1.3, -1, dress="#4a7a8a", hair="#d8b060", sit=True, seat="#5a3a24") + man(1090, 730, 1.3, -1, sit=True, coat="#3a4a3a", hair="#4a3a2a", moust="#4a3a2a")
    b += rect(590, 612, 560, 22, "#c8a070") + rect(620, 634, 20, 110, "#6a4a2c") + rect(1100, 634, 20, 110, "#6a4a2c")
    b += "".join(bottle(x, 612, .8, c) for x, c in ((720, "#2e5a3e"), (800, "#6a3a24"), (920, "#2e5a3e"))) + plate(1000, 610, s=.8) + "".join(circ(x, 602, 13, "#e8902c") for x in (840, 864, 852))
    b += "".join(bottle(x, y, .8).replace("<g ", "<g ", 1) for x, y in ((380, 770), (1330, 760)))
    return b
def raft_adrift():
    b = vgrad(0, 0, W, H, "#4a4a74", "#e89a70") + shore(340, "#2e3a48", 9) + river(362, 540, ("#a87c7c", "#232a48"), 11, "#ffd0a0")
    b += raft(720, 460, 420, 70)
    b += man(790, 505, .62, -1, coat="#8a8272", hair="#b8905a", style="bald", arm=[(10, -30), (30, -90)]) + woman(880, 500, .62, 1, dress="#4a7a8a", hair="#d8b060", arm=[(30, -20), (60, -70)]) + man(970, 510, .66, 1, coat="#3a4a3a", arm=[(30, -20), (50, -80)], arm2=[(-30, -20), (-50, -80)]) + sasha(1110, 505, .66, -1)
    b += "".join(ell(930, 556 + i * 16, 320 + i * 40, 8, "#f4d0b0", op(.35)) for i in range(4))
    b += raft(-100, 710, 600, 120)
    b += foma(330, 790, 1.75, 1, coat="#8a3a30", arm=[(30, 40), (76, 40)], arm2=[(-30, 50), (-30, 100)])
    b += path("M440 800 q70 40 130 10 q50 -20 90 20", "none", "#c8a878", 9) + line(500, 740, 540, 792, "#c8ccd4", 14) + line(490, 728, 506, 748, "#5a3a20", 16)
    return b
def rescue():
    b = vgrad(0, 0, W, 300, "#34365a", "#c87c68") + shore(260, "#242c3c", 2) + river(282, 620, ("#8a6a74", "#141a30"), 13, "#ffc8a0", 90)
    b += raft(100, 610, 640, 130)
    b += path("M880 600 C900 640 960 660 1020 700 L880 720 C840 690 830 640 880 600 Z", "#1e1a24")
    b += g(head(0, 0, "#1a1216", "long"), 930, 560, 2.2, -1) + path("M880 620 C820 590 750 600 690 612", "none", "#1e1a24", 44) + hand(690, 612) + circ(690, 612, 18, SKIN)
    b += g(foma(0, 0, 1, 1, sit=True, coat="#8a3a30", tilt=14, arm=[(56, 70), (120, 96)], arm2=[(50, 90), (104, 112)]), 380, 790, 1.8)
    b += "".join(ell(930, 710, rx, rx * .18, "none", 'stroke="#f4d8c8" stroke-width="7" opacity=".6"') for rx in (110, 180, 270))
    r = R(3); b += "".join(circ(r.uniform(820, 1080), r.uniform(630, 720), r.uniform(4, 9), "#e8eef6", op(.8)) for _ in range(34))
    return b

# ------------------------------------------------------------------ IX
def garden_tea():
    b = day(("#a8cce0", "#eef0d8")) + rect(0, 520, W, 380, "#7a9a50") + house(330, 540, 1.15, "#c8b490", "#6a4a3a")
    r = R(2); b += "".join(ell(r.uniform(820, 1560), r.uniform(60, 380), r.uniform(70, 140), r.uniform(50, 90), r.choice(["#3f6a34", "#52803e", "#335a2c"])) for _ in range(60))
    b += "".join(circ(x, y, 9, "#b0202c") + circ(x + 16, y + 6, 9, "#c82c34") + path(f"M{x} {y-8} q8 -18 16 -2", "none", "#3a5a20", 3) for x, y in ((r.uniform(840, 1520), r.uniform(100, 420)) for _ in range(34)))
    b += rect(840, 300, 30, 460, "#5a3a24") + rect(1480, 300, 30, 460, "#5a3a24")
    b += path("M300 900 C500 760 700 760 900 800 L700 900 Z", "#d8c49a")
    b += rect(820, 690, 360, 26, "#8a6a44", 6) + rect(850, 710, 22, 110, "#5a3a24") + rect(1130, 710, 22, 110, "#5a3a24")
    b += mayakin(940, 822, 1.85, 1, sit=True, coat="#e8e2d4", arm=[(46, 30), (86, -30)], arm2=[(-10, 60), (30, 70)])
    b += path("M926 424 q26 30 66 8", "none", "#f8f6ee", 18)
    b += table(1270, 660, 270, 170) + samovar(1310, 655) + cup(1190, 655, 1.1)
    b += lyuba(1490, 860, 1.7, -1, dress="#e0b8b0", arm=[(24, 54), (64, 30)]) + path("M1395 610 q-30 -30 -60 -10", "none", "#4a7030", 6)
    return b
def hut_morning():
    b = rect(0, 0, W, H, "#4a3220") + "".join(rect(0, y, W, 66, "#7a5636" if (y // 70) % 2 else "#6e4c30", 30) for y in range(0, 640, 70))
    b += rect(900, 130, 380, 280, "#2a1a10") + vgrad(920, 150, 340, 240, "#6e7480", "#a8a8ac") + "".join(ell(x, y, 110, 40, c) for x, y, c in ((990, 200, "#565a68"), (1160, 250, "#4a4e5c"), (1060, 310, "#6a6e7a"))) + line(1090, 150, 1090, 390, "#2a1a10", 12) + rect(880, 410, 420, 20, "#3a2414")
    b += vgrad(0, 640, W, 260, "#4a3220", "#22140c")
    r = R(9)
    b += path("M80 820 C200 640 500 660 700 690 C900 720 1150 700 1240 830 Z", "#c8a24c")
    b += "".join(line(x, y, x + r.uniform(-60, 60), y + r.uniform(-30, 14), r.choice(["#e8c870", "#a8842c", "#d8b458"]), 4) for x, y in ((r.uniform(110, 1220), r.uniform(690, 830)) for _ in range(260)))
    b += path("M420 700 C520 660 760 690 1000 735 L990 780 L400 770 Z", "#4a506a") + line(960, 750, 1130, 770, BLACK, 50) + line(420, 720, 300, 706, "#e8e2d4", 80)
    b += g(head(0, 0, BLACK, "short", ("#1d161c", 34)), 292, 640, 2.1) + line(360, 730, 520, 790, "#e8e2d4", 34) + hand(530, 794) + circ(530, 794, 18, SKIN)
    b += table(1420, 640, 240, 180, "#8a7458") + bottle(1390, 635, 1.1) + bottle(1460, 640, .9, "#6a3a24") + cup(1340, 640) + g(bottle(0, 0), 1280, 850, 1.1).replace("scale(1.100 1.100)", "scale(1.1) rotate(88)")
    b += sasha(640, 620, 1.0, 1, sit=True).replace("#1e1a24", "#2a2434") if False else ""
    return b
def barge_lift():
    b = day(("#5c6272", "#b8b4ac")) + clouds(17, 12, "#6a6c7a", .85, 300) + shore(380, "#54604c", 3) + river(402, 500, ("#8a7a60", "#4a4234"), 14)
    r = R(4); b += "".join(path(f"M{x:.0f} {y:.0f} q30 -18 60 0", "none", "#e8e4d8", 6) for x, y in ((r.uniform(0, W), r.uniform(440, 700)) for _ in range(40)))
    b += barge(250, 600, .85) + barge(1380, 600, .85)
    b += g(path("M-260 -40 L250 -60 L210 40 L-220 50 Z", "#141216") + line(-20, -50, 60, -170, "#2a2018", 16) + line(60, -170, 110, -150, "#2a2018", 12), 820, 600, 1.05, 1, "")
    b += path("M560 560 Q640 640 720 600 M930 556 Q1010 640 1090 590", "none", "#2a2a30", 8) + line(260, 300, 690, 580, "#2a2a30", 6) + line(1380, 300, 950, 570, "#2a2a30", 6)
    b += path("M0 720 L1600 700 L1600 900 L0 900 Z", "#7a5a3a") + "".join(line(x, 712, x - 30, 900, "#4a3020", 4) for x in range(40, 1700, 90))
    b += line(820, 100, 820, 720, "#4a3020", 22)
    for i, (x, f) in enumerate(((110, 1), (300, 1), (480, 1), (1210, -1), (1400, -1))):
        b += worker(x, 850 + (i % 2) * 20, 1.1, f, v=i, tilt=10, arm=[(40, 40), (90, 40)], arm2=[(30, 56), (80, 46)])
    b += "".join(line(a, 640 + 4, c, 640, "#5a3a20", 16) for a, c in ((150, 640), (1070, 1520)))
    b += "".join(ell(860, 812 - i * 26, 130 - i * 14, 30, "#b89a68", 'stroke="#6a5030" stroke-width="5"') for i in range(4))
    b += foma(850, 736, 1.45, 1, coat="#2a2a32", arm=[(40, 20), (90, -20)])
    return b
def pier_mayakin():
    b = day() + clouds(3, 6) + shore(360, "#5a7a50", 12) + river(382, 520, seed=15)
    b += steamer(330, 640, 1.05)
    b += rect(640, 640, 960, 40, "#8a6a44") + "".join(rect(x, 680, 26, 220, "#4a3020") for x in range(660, 1600, 130)) + "".join(line(x, 646, x, 678, "#5a3a24", 4) for x in range(660, 1600, 60))
    b += line(540, 540, 800, 660, "#a8805a", 24) + line(540, 460, 800, 560, "#4a3020", 8)
    b += sasha(640, 590, 1.05, 1, hat=True) + foma(735, 634, 1.1, 1, coat="#4a3a2a")
    b += woman(905, 650, 1.35, -1, dress="#8a4a3a", hair="#4a2a20", style="scarf", wide=1.4) + woman(1290, 650, 1.35, -1, dress="#4a6a5a", hair="#8a5a30", style="bun", wide=1.45)
    b += mayakin(1120, 660, 1.5, -1, coat="#2a2a30", arm=[(40, -20), (70, -100)])
    b += ell(1015, 222, 50, 18, "#1c1a22") + rect(986, 190, 58, 30, "#1c1a22", 8)
    b += merchant(1420, 660, 1.3, -1, v=2) + worker(1550, 660, 1.3, -1, v=3)
    return b
def tavern_alone():
    b = room("#5a3a2a", "#4e3022", 630, "#2e1c14") + win(1180, 110, 270, 300, curtain="#7a2c28", garden=False) + clock(170, 790)
    b += rect(420, 190, 420, 16, "#3a2014") + "".join(bottle(450 + i * 55, 190, 1.1, ["#2e5a3e", "#6a3a24", "#8a8a90"][i % 3]) for i in range(7))
    b += glow(800, 300, 420, "#ffc873", .4)
    b += chair(590, 860, "#6a4424") + mayakin(600, 860, 2.2, 1, sit=True, coat="#23222a", arm=[(36, 56), (96, 40)], arm2=[(-20, 50), (30, 66)], tilt=16)
    b += rect(680, 560, 620, 30, "#8a5a34", 6) + rect(720, 590, 30, 240, "#4a2e1a") + rect(1230, 590, 30, 240, "#4a2e1a")
    b += ell(900, 556, 160, 24, "#3a3a44") + ell(900, 553, 144, 18, "#6a6a74") + path("M820 552 q30 -16 60 0 t60 0 q30 14 -10 10 q-40 -4 -60 4 M850 560 l80 -14", "none", "#d8a040", 5)
    b += cup(1110, 556, 1.4) + path("M1190 556 L1186 470 Q1215 456 1244 470 L1240 556 Z", "#b87a2c") + ell(1215, 470, 29, 8, "#e8c070") + bottle(1280, 556, 1.1)
    return b

# ------------------------------------------------------------------ X
def ezhov_room():
    b = room("#8a825e", "#7c7454", 640, "#3a2a1c")
    for x in (760, 1110):
        b += rect(x - 12, 100, 264, 344, "#3a2a1c") + vgrad(x, 112, 240, 320, "#b8c0c8", "#d8d4c8") + line(x + 120, 112, x + 120, 432, "#3a2a1c", 9) + line(x, 240, x + 240, 240, "#3a2a1c", 8)
    b += path("M850 432 L868 250 L884 432 Z M868 320 q-60 -50 -100 -130 M870 290 q60 -40 90 -150 M866 270 q-10 -80 20 -150 M869 350 q70 -20 130 -10 M866 366 q-40 -10 -90 -10", "#3a3028", "#3a3028", 9)
    r = R(3)
    for x, y in ((250, 140), (380, 210), (520, 130), (1460, 170), (600, 300), (180, 300)):
        b += "".join(g(rect(0, 0, 80, 120, ["#e8e0c8", "#d8ceb0", "#f0e8d4"][i]) + "".join(line(10, 20 + j * 16, 70, 20 + j * 16, "#8a8474", 3) for j in range(6)), x + i * 14, y + i * 8, 1) for i in range(3)) + circ(x + 60, y + 16, 7, INK)
    b += rect(80, 560, 40, 220, "#4a3020") + rect(100, 670, 520, 34, "#6a5a50") + rect(590, 640, 34, 140, "#4a3020") + ell(190, 640, 85, 36, "#d8d4c8")
    b += g(head(0, 0, BLACK, "short", ("#1d161c", 34), tilt=-8), 230, 590, 2.0) + path("M250 640 C380 580 520 620 600 672 L240 680 Z", "#5a6a5a")
    b += chair(1000, 830, "#5a3a24") + ezhov(1010, 830, 2.3, -1, sit=True, coat="#e8e2d4", trousers="#cfc8b8", arm=[(36, 50), (92, 34)], arm2=[(30, 62), (78, 52)], tilt=10)
    b += rect(700, 630, 300, 22, "#7a5a3a") + rect(720, 650, 18, 180, "#4a3020") + rect(962, 650, 18, 180, "#4a3020") + rect(760, 618, 110, 12, "#f4efe2") + line(818, 620, 850, 556, "#3a3a44", 5) + cup(930, 630)
    r = R(8); b += "".join(path(f"M{x:.0f} {y:.0f} l{r.uniform(40,90):.0f} {r.uniform(-20,20):.0f} l{-r.uniform(5,30):.0f} {r.uniform(20,40):.0f} l{-r.uniform(40,70):.0f} {-r.uniform(0,14):.0f} Z", r.choice(["#e8e0c8", "#cfc4a4"])) for x, y in ((r.uniform(120, 1500), r.uniform(790, 870)) for _ in range(26)))
    return b
def sasha_parting():
    b = day(("#c89a80", "#f0d8b0")) + shore(360, "#5a6a58", 5) + river(382, 520, ("#c8a890", "#5a5e74"), 16)
    b += steamer(1180, 610, .85)
    b += path("M0 660 L900 640 L960 900 L0 900 Z", "#8a6a48") + "".join(line(x, 655, x - 50, 900, "#5a4028", 4) for x in range(60, 1000, 100))
    b += rect(130, 700, 130, 90, "#7a4a2a", 8) + rect(150, 640, 100, 60, "#3a4a5a", 8)
    b += sasha(740, 830, 1.8, 1, hat=True, arm=[(10, 56), (20, 110)])
    b += man(900, 790, 1.6, -1, coat="#6a5a4a", hair="#8a5a30", moust="#8a5a30", wide=1.35, chain=True, arm=[(40, 30), (100, 40)])
    b += foma(360, 850, 1.85, 1, coat="#3a3440", tilt=6)
    return b
def ezhov_reads():
    b = room("#8a825e", "#7c7454", 640, "#3a2a1c") + win(1230, 110, 250, 330, curtain=None, garden=True)
    r = R(5)
    for x, y in ((160, 130), (300, 220), (880, 130), (1030, 230), (700, 190)):
        b += rect(x, y, 100, 140, "#e8e0c8") + "".join(line(x + 12, y + 24 + j * 18, x + 88, y + 24 + j * 18, "#8a8474", 3) for j in range(6)) + circ(x + 50, y + 8, 7, INK)
    b += rect(150, 660, 400, 60, "#6a5a50", 16) + rect(170, 720, 20, 70, "#4a3020") + rect(510, 720, 20, 70, "#4a3020")
    b += foma(300, 810, 1.7, 1, sit=True, coat="#23303a", arm=[(30, 58), (76, 72)])
    b += ezhov(930, 860, 2.4, -1, coat="#4a4438", arm=[(46, 0), (86, -20)], arm2=[(-40, -10), (-66, -90)])
    b += g(rect(-70, -90, 140, 180, "#f0e8d4") + rect(-56, -74, 112, 20, "#3a3a40") + "".join(line(-56, -36 + j * 18, 56, -36 + j * 18, "#8a8474", 4) for j in range(7)), 748, 405, 1, 1)
    b += "".join(g(rect(0, 0, 80, 100, "#e8e0c8") + line(10, 20, 70, 20, "#8a8474", 5) + line(10, 45, 70, 45, "#8a8474", 3), x, y, 1, 1).replace("scale(1.000 1.000)", f"rotate({a})") for x, y, a in ((1090, 260, 24), (1150, 470, -31), (680, 830, 74), (1180, 800, 50)))
    b += table(1360, 660, 220, 180, "#b8a888") + samovar(1340, 655, .8) + cup(1440, 660) + bottle(1280, 655)
    return b
def printers_fire():
    b = vgrad(0, 0, W, 620, "#141a38", "#5a3a5a", "#d85a3c") + stars(6, 40, 250) + town(540, 9, True, "#2a1e30").replace("#1e1c28", "#2a1e30")
    b += hill(560, "#221c28", 3, 16) + rect(0, 570, W, 330, "#2a2a22")
    for x, h, s in ((60, 560, 2), (240, 420, 3), (1400, 440, 4), (1560, 600, 7)):
        b += tree(x, 640, h, "#120c10", ("#141c18", "#1c2620", "#101410"), s)
    b += fire(800, 760, 1.2)
    def p(x, y, s, f, v, **k): return man(x, y, s, f, coat=["#4a4a52", "#5a4a3a", "#3a4a4a", "#6a5a4a"][v % 4], hair=["#2a2018", "#8a6a40", "#4a3a2a"][v % 3], moust="#2a2018" if v % 2 else None, sit=True, **k)
    b += p(560, 720, 1.0, 1, 0) + p(690, 700, .95, 1, 1) + p(930, 700, .95, -1, 2, arm=[(30, 40), (60, 10)]) + p(1060, 720, 1.0, -1, 3)
    b += p(340, 800, 1.25, 1, 2) + path("M400 620 h70 v46 h-70 Z M416 620 v46 M432 620 v46 M448 620 v46", "#a8433a", "#e8e0d0", 4) + p(1240, 800, 1.25, -1, 1)
    b += ezhov(1090, 880, 1.9, -1, sit=True, coat="#8a8070", arm=[(30, 10), (60, -50)]) + foma(1360, 890, 1.6, -1, sit=True, coat="#23303a")
    b += "".join(bottle(x, y, .9) for x, y in ((650, 830), (960, 840))) + plate(720, 850, "#8a3a30") + plate(880, 858, "#e8dcb8") + glow(800, 700, 640, "#ff9a3c", .25)
    return b

# ------------------------------------------------------------------ XI
def lyuba_mirror():
    b = room("#a86a78", "#9a5e6c", 670, "#4a2a20") + win(120, 110, 260, 340, curtain="#5a2a40")
    b += rect(930, 100, 340, 540, GOLD, 170) + rect(950, 120, 300, 500, "#b8ccd4", 150)
    b += g(lyuba(0, 0, 1, -1, dress="#4a5a8a"), 1100, 900, 1.55).replace("<g ", '<g opacity=".8" ', 1).join(['<defs><clipPath id="mir"><rect x="950" y="120" width="300" height="500" rx="150"/></clipPath></defs><g clip-path="url(#mir)">', '</g>'])
    b += path("M970 300 L1060 150 M970 380 L1110 160", "none", "#ffffff", 9, op(.45))
    b += rect(880, 640, 440, 26, "#6a3a24", 6) + rect(900, 660, 20, 150, "#4a2a18") + rect(1280, 660, 20, 150, "#4a2a18") + rect(920, 666, 360, 70, "#5a3020")
    b += "".join(bottle(x, 640, .7, c) for x, c in ((960, "#8a5aa0"), (1000, "#5a8aa0"))) + ell(1220, 632, 34, 12, "#e8d8c8") + circ(1150, 626, 16, "#f4e0d8") + candle(1290, 640, .9)
    b += lyuba(610, 860, 2.05, 1, dress="#4a5a8a", arm=[(50, 20), (52, -30)], arm2=[(-10, 60), (20, 96)])
    b += circ(724, 355, 17, "#f8f0ec") + rug(800, 866, 520, "#6a2a40")
    return b
def smolin_visit():
    b = room("#5a4a3a", "#4e3e30", 660) + win(660, 100, 280, 340)
    b += rect(1240, 250, 280, 440, "#4a2a18", 8) + rect(1256, 270, 248, 380, "#2a1a14")
    for i in range(3):
        b += rect(1256, 370 + i * 120, 248, 10, "#c79a4a") + samovar(1320, 370 + i * 120, .4) + "".join(cup(1400 + k * 44, 366 + i * 120, .9) for k in range(3))
    b += clock(140, 800)
    b += chair(490, 830) + lyuba(490, 830, 1.8, 1, sit=True, dress="#7a3a58", arm=[(34, 54), (78, 50)], arm2=[(30, 66), (70, 62)])
    b += chair(1090, 830) + smolin(1090, 830, 1.8, -1, sit=True, arm=[(10, 40), (30, -10)], arm2=[(30, 60), (70, 70)])
    b += table(800, 640, 300, 180) + samovar(820, 635, .9) + cup(720, 640) + cup(920, 645) + plate(720, 660, "#e8902c") + circ(650, 527, 21, "#f09a2c") + path("M646 508 q14 -30 -18 -40", "none", "#f0a840", 7) + rug(800, 866, 540)
    return b

# ------------------------------------------------------------------ XII
def taras_arrives():
    b = room("#7a5e44", "#6c523a", 650) + clock(1430, 800) + win(1080, 120, 230, 320)
    b += rect(250, 80, 390, 700, "#3a2416") + rect(280, 110, 330, 670, "#d8c49a") + glow(445, 420, 360, "#ffe0a0", .5)
    b += mayakin(445, 790, 2.05, 1, coat="#1e1c24", arm=[(62, 16), (90, -10)], arm2=[(-62, 16), (-88, -10)])
    b += path("M455 475 q20 30 0 60", "none", GOLD, 4) + "".join(circ(x, 438, 10, GOLD) for x in (428, 452, 476))
    b += taras(870, 850, 1.85, -1, tall=1.08, arm=[(6, 62), (8, 118)]) + rect(970, 770, 130, 90, "#5a3a24", 10) + path("M1000 770 q34 -36 70 0", "none", "#5a3a24", 10)
    b += foma(1200, 870, 1.55, -1, sit=True, seat="#6a4a30", coat="#23303a") + lyuba(160, 850, 1.55, 1, dress="#d8b860", arm=[(30, 20), (30, -20)]) + rug(700, 866, 460)
    return b
def porters():
    b = day(("#a8bcc8", "#e8d8b8")) + clouds(8, 6) + shore(330, "#66705c", 7) + river(352, 560, seed=17)
    b += steamer(330, 620, 1.1, "#4a2a24")
    b += path("M0 700 L1600 660 L1600 900 L0 900 Z", "#8a7256") + "".join(line(x, 700 - x * .025, x - 30, 900, "#5a4430", 4) for x in range(60, 1700, 100))
    b += line(440, 560, 800, 760, "#a8805a", 36)
    barrel = lambda x, y, s: g(ell(0, 0, 66, 74, "#7a4a28") + ell(0, 0, 44, 52, "#9a6438") + "".join(path(f"M{-60} {d} Q0 {d+8} 60 {d}", "none", "#2a1c14", 9) for d in (-36, 34)), x, y, s)
    b += barrel(620, 590, .8) + barrel(860, 750, 1.0) + barrel(1100, 760, 1.05) + path("M620 590 L1240 640", "none", "#c8a878", 8)
    for i, x in enumerate((1270, 1390, 1510)):
        b += worker(x, 830 - i * 10, 1.25, -1, v=i * 2, coat="#a8382c", tilt=-6, arm=[(40, 40), (96, 56)], arm2=[(20, 60), (80, 72)])
    b += worker(760, 870, 1.3, 1, v=1, coat="#b8442c", arm=[(36, 30), (70, 0)])
    b += line(1100, 700, 1200, 640, "#c8a878", 8) + foma(150, 870, 1.55, 1, coat="#2a2a34")
    return b
def door_listening():
    b = rect(0, 0, W, H, "#12101a") + wall("#1e1a28", "#1a1622", "#1a1214", 660)
    b += rect(150, 130, 250, 320, "#0c0c14") + vgrad(165, 145, 220, 290, "#1a2444", "#2a345a") + line(275, 145, 275, 435, "#0c0c14", 10)
    b += rect(930, 60, 380, 720, "#0a0810") + rect(1150, 80, 110, 700, "#f4d890") + glow(1205, 420, 460, "#ffcc70", .55)
    b += g(taras(0, 0, 1, -1, sit=True, coat="#2a2228"), 1270, 770, 1.3).join(['<defs><clipPath id="gap"><rect x="1150" y="80" width="110" height="700"/></clipPath></defs><g clip-path="url(#gap)">', '</g>'])
    b += rect(950, 80, 200, 700, "#241820") + rect(975, 110, 150, 290, "#1c121a", 6) + rect(975, 440, 150, 290, "#1c121a", 6) + circ(1128, 440, 10, GOLD)
    b += path("M1150 780 L1260 780 L900 900 L560 900 Z", "#f4d890", e=op(.5))
    b += foma(820, 850, 1.9, 1, coat="#14121a", trousers="#100e16", tilt=12, arm=[(40, 40), (90, 20)])
    b += rect(150, 650, 330, 70, "#1c1620", 20) + rect(170, 720, 18, 60, "#100c14") + rect(440, 720, 18, 60, "#100c14")
    return b

# ------------------------------------------------------------------ XIII
def white_steamer():
    b = day(("#6a707e", "#b4b4b4")) + clouds(19, 14, "#7a7e8c", .8, 330) + shore(430, "#6a6a54", 4) + river(452, 450, ("#8a929c", "#444c5a"), 18)
    b += steamer(820, 680, 1.65, "#f4f0ea", "#ffffff", "#c82c28") + g(rect(-240, -126, 430, 4, "#e8a0a0"), 820, 680, 1.65)
    b += "".join(circ(x, 452, 9, "#e8dcb0") for x in ()) 
    r = R(2)
    b += "".join(g(merchant(0, 0, 1, r.choice((1, -1)), v=i), 440 + i * 52, 568, .26) for i in range(12))
    b += "".join(path(f"M{0} {750+i*40} q200 -24 400 0 t400 0 t400 0 t420 0", "none", "#d8dce4", 7 - i, op(.5)) for i in range(4))
    return b
def deck():
    b = day(("#787e8c", "#bcbab4")) + clouds(21, 9, "#8a8e9a", .8) + shore(400, "#66685a", 6) + river(422, 300, ("#8a929c", "#525a66"), 19)
    b += path("M0 0 L1600 0 L1600 70 Q1500 100 1400 70 Q1300 100 1200 70 Q1100 100 1000 70 Q900 100 800 70 Q700 100 600 70 Q500 100 400 70 Q300 100 200 70 Q100 100 0 70 Z", "#e8e0cc")
    b += rect(70, 70, 16, 640, "#8a6a4a") + rect(1514, 70, 16, 640, "#8a6a4a") + rect(0, 560, W, 16, "#e8e2d0") + "".join(rect(x, 570, 12, 110, "#e8e2d0") for x in range(20, W, 80))
    return b + vgrad(0, 670, W, 230, "#8a6a48", "#4a3424")
def feast_table(y=640, mess=False):
    b = rect(130, y, 1340, 34, "#f8f4ea") + path(f"M130 {y+30} L1470 {y+30} L1490 {y+200} Q800 {y+230} 110 {y+200} Z", "#e4ded0")
    b += "".join(path(f"M{x} {y+40} q10 80 -4 160", "none", "#c8c0ae", 5) for x in range(220, 1450, 150))
    xs = range(200, 1430, 130)
    for i, x in enumerate(xs):
        if mess:
            b += plate(x, y + 10, ["#b8602c", "#c8ccd4", "#8a3a30"][i % 3], .8)
            b += g(bottle(0, 0), x + 40, y + 2, .9).replace("scale(0.900 0.900)", "scale(.9) rotate(84)") if i % 2 else cup(x + 56, y + 4)
        else:
            b += plate(x, y + 8, s=.8) + bottle(x + 62, y + 6, .9, ["#2e5a3e", "#6a3a24", "#a8a8b4"][i % 3])
    if mess:
        b += ell(640, y + 24, 80, 16, "#8a2434", op(.7)) + ell(1050, y + 20, 56, 12, "#8a2434", op(.6))
    return b
def the_speech():
    b = deck()
    for i, (x, f) in enumerate(((150, 1), (300, 1), (445, 1), (1010, -1), (1140, -1), (1290, -1), (1440, -1))):
        b += merchant(x, 790 + (i % 2) * 14, 1.4 + (i % 3) * .07, f, v=i, arm=[(20, 40), (60, -10)] if i % 3 == 0 else None, arm2=[(-40, 0), (-50, -50)] if i == 4 else None, tilt=[-10, 0, 8][i % 3])
    b += mayakin(580, 820, 1.55, 1, coat="#23222a", arm=[(30, 56), (50, 100)])
    b += foma(790, 800, 2.0, 1, coat="#2a1e26", shirt="#f8f6ee", arm=[(70, -6), (140, -40)], arm2=[(10, 80), (40, 130)])
    b += feast_table(650)
    return b
def bound_alone():
    b = deck() + glow(800, 500, 500, "#c8b8a0", .15)
    b += chair(1000, 850, "#5a3a24") + foma(1000, 850, 2.05, -1, sit=True, coat="#3a3440", shirt="#f8f6ee", tilt=20, arm=[(-30, 50), (-44, 96)], arm2=[(-40, 50), (-48, 92)])
    b += path("M1030 590 q60 16 100 -6 M1028 606 q60 18 104 -2", "none", "#f4efe2", 18) + path("M1118 590 l20 60 M1124 592 l48 40", "none", "#f4efe2", 14)
    b += circ(958, 463, 4, "#cfe4f4") + circ(952, 486, 5, "#cfe4f4")
    b += g(feast_table(640, True), -720, 0)
    b += g(chair(0, 0), 1420, 820, 1, 1).replace("scale(1.000 1.000)", "rotate(-84)") + g(bottle(0, 0), 830, 872, 1).replace("scale(1.000 1.000)", "rotate(-88)")
    b += "".join(g(merchant(0, 0, 1, 1, v=i, coat="#4a4a54", trousers="#3a3a44"), 1330 + i * 92, 690, .75, 1, op(.8)) for i in range(3))
    return b
def holy_fool():
    b = day(("#8a94a4", "#d4ccc0")) + clouds(23, 8, "#a8a8b0", .7) + house(300, 640, 1.6, "#b8a488", "#5a4a44") + house(1020, 610, 1.15, "#9aa090", "#6a3a30") + house(1480, 630, 1.3, "#c0ac8c", "#3f5a4a")
    b += rect(0, 638, W, 262, "#7a6c5c") + "".join(ell(x, y, 100, 14, "#9aa8b4", op(.6)) for x, y in ((420, 800), (1100, 850), (900, 720)))
    b += merchant(130, 810, 1.45, 1, v=0, arm=[(40, 20), (100, 0)], tilt=-10) + man(300, 800, 1.35, 1, coat="#5a4a3a", hair="#8a5a30", moust="#8a5a30", arm=[(14, 40), (20, 80)], tilt=-12) + merchant(445, 790, 1.2, 1, v=3)
    b += man(880, 850, 1.85, -1, coat="#6a6258", trousers="#4a4440", hair="#4a4448", style="long", beard=("#4a4448", 62), moust="#4a4448", shirt="#b8b0a0", tilt=22, wide=.95, arm=[(10, 64), (16, 118)])
    b += "".join(path(d, "none", "#3a342e", 5) for d in ("M850 560 l18 24", "M905 640 l-16 20", "M868 690 l26 8")) + rect(856, 576, 34, 30, "#8a5a44") + rect(892, 700, 30, 26, "#4a5a6a")
    b += child(1300, 790, 1.7, -1, "#a8484a", arm=[(40, 20), (90, -10)]) + boy(1420, 800, 1.6, -1, col="#42608a", hair="#8a5a30")
    return b

ART = {
 "ice_on_barge": (ice_barge, "I", True), "birth_of_son": (birth_son, "I", False),
 "captains_bridge": (on_the_bridge, "II", True), "aunt_tales": (aunt_tales, "II", False), "night_on_the_river": (drowned_night, "II", False),
 "pigeons": (pigeons, "III", True), "caught_in_orchard": (orchard_caught, "III", False), "loading_grain": (kama_loading, "III", False), "cabin_evening": (cabin_evening, "III", False),
 "steamer_home": (upstream, "III", False), "under_apple_tree": (under_apple_tree, "III", False),
 "funeral": (funeral, "IV", True), "foundation_stone": (foundation, "IV", False), "lyuba_lamp": (lyuba_lamp, "IV", False),
 "sleigh_on_thaw": (sleigh_field, "V", True),
 "bead_curtain": (bead_curtain, "VI", True), "moonlit_ice": (moon_walk, "VI", False),
 "old_shchurov": (shchurov_room, "VII", True), "club_fight": (club_fight, "VII", False),
 "raft_feast": (raft_party, "VIII", True), "raft_adrift": (raft_adrift, "VIII", False), "sasha_rescued": (rescue, "VIII", False),
 "tea_in_garden": (garden_tea, "IX", True), "morning_on_hay": (hut_morning, "IX", False), "raising_barge": (barge_lift, "IX", False), "waiting_on_pier": (pier_mayakin, "IX", False), "mayakin_alone": (tavern_alone, "IX", False),
 "yozhov_room": (ezhov_room, "X", True), "sasha_leaves": (sasha_parting, "X", False), "yozhov_reads": (ezhov_reads, "X", False), "printers_bonfire": (printers_fire, "X", False),
 "lyuba_mirror": (lyuba_mirror, "XI", True), "smolin_calls": (smolin_visit, "XI", False),
 "taras_returns": (taras_arrives, "XII", True), "dockers_song": (porters, "XII", False), "behind_the_door": (door_listening, "XII", False),
 "white_steamer": (white_steamer, "XIII", True), "accusation": (the_speech, "XIII", False), "bound_and_alone": (bound_alone, "XIII", False), "prophet_in_street": (holy_fool, "XIII", False),
}

def cover(lang="en"):
    S = 3000
    b = vgrad(0, 0, S, 1900, "#14203c", "#4a4264", "#c8705a", "#f2bc74")
    r = R(8)
    b += "".join(circ(r.uniform(0, S), r.uniform(0, 900), r.uniform(2, 5), "#f4e8d8", op(f"{r.uniform(.3, .8):.2f}")) for _ in range(60))
    b += circ(1900, 1700, 170, "#ffe6b0") + glow(1900, 1700, 800, "#ffd890", .5)
    b += path("M0 1840 C500 1700 900 1800 1400 1770 C2000 1720 2500 1800 3000 1700 L3000 1900 L0 1900 Z", "#3a3050")
    b += vgrad(0, 1850, S, 1150, "#d8906c", "#6a4e6e", "#1c2240")
    for _ in range(150):
        y = r.uniform(1880, 2900); k = (y - 1850) / 1100
        b += rect(r.uniform(0, S), y, r.uniform(60, 220) * (.4 + k), 5 + 6 * k, "#ffd8a0", 4, op(f"{r.uniform(.1, .4):.2f}"))
    b += steamer(1750, 2130, 1.8, "#201a28", "#e8d8c0", "#8a2a28")
    b += path("M0 2420 C300 2380 700 2460 1000 2640 C1150 2740 1220 2880 1240 3000 L0 3000 Z", "#1a1420")
    b += foma(560, 2760, 3.0, 1, coat="#14121c", trousers="#100e16", arm=[(36, 56), (20, 106)], arm2=[(-24, 60), (-6, 108)])
    if lang == "ru": a, t, sub, fs = "МАКСИМ ГОРЬКИЙ", "Фома Гордеев", "РОМАН · 1899", 340
    else: a, t, sub, fs = "MAXIM GORKY", "Foma Gordeyev", "A NOVEL · 1899", 330
    txt = f'<g font-family="Lora, Georgia, serif" text-anchor="middle"><text x="1500" y="270" font-size="110" letter-spacing="26" fill="{GOLD}">{a}</text>'
    txt += f'<text x="1500" y="700" font-size="{fs}" font-weight="700" fill="{CREAM}">{t}</text><rect x="1270" y="800" width="460" height="7" fill="{GOLD}"/>'
    txt += f'<text x="1500" y="940" font-size="74" letter-spacing="14" fill="{CREAM}" opacity=".92">{sub}</text>'
    return svg(b + txt + "</g>", S, S, False)

if __name__ == "__main__":
    os.makedirs("art", exist_ok=True)
    want = sys.argv[1:]
    for n, (fn, ch, op_) in ART.items():
        if want and n not in want: continue
        artlib._ids[0] = 0; open(f"art/{n}.svg", "w").write(svg(fn()))
    if not want or "covers" in want:
        artlib._ids[0] = 0; open("art/cover.svg", "w").write(cover("en")); artlib._ids[0] = 0; open("art/cover_ru.svg", "w").write(cover("ru"))
    print(len(ART), "pictures + covers")
