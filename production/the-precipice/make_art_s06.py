#!/usr/bin/env python3
"""The Precipice, segment 06: chapters 3.XIX-4.IX."""
import os, json, sys
sys.dont_write_bytecode = True
import artlib
from artlib import *
from chars import *


# ---------------------------------------------------------------- local helpers
def stars(seed, n=60, y1=380):
    r = R(seed)
    return "".join(circ(r.uniform(0, W), r.uniform(0, y1), r.uniform(.8, 1.9), "#fff6dc", op(f"{r.uniform(.3, .9):.2f}")) for _ in range(n))

def mist(seed, y0, y1, n, col="#e8eee0", o=.22):
    r = R(seed)
    return "".join(ell(r.uniform(0, W), r.uniform(y0, y1), r.uniform(160, 340), r.uniform(14, 34), col, op(f"{r.uniform(.4, 1) * o:.2f}")) for _ in range(n))

def clouds(seed, y0, y1, n, col="#f4eee0", o=.7):
    r = R(seed)
    out = ""
    for _ in range(n):
        x, y = r.uniform(0, W), r.uniform(y0, y1)
        for k in range(4):
            out += ell(x + k * 50, y + r.uniform(-8, 8), r.uniform(60, 110), r.uniform(14, 26), col, op(o))
    return out

def fence(y, x0=0, x1=W, col="#6a5238", h=70):
    b = rect(x0, y - h * .55, x1 - x0, 9, col) + rect(x0, y - h * .2, x1 - x0, 9, col)
    for x in range(int(x0), int(x1), 56):
        b += rect(x, y - h, 12, h, col, 2) + path(f"M{x} {y-h} L{x+6} {y-h-10} L{x+12} {y-h} Z", col)
    return b

def apple_tree(x, base, h, seed, fruit="#c8453a", n=9, leaf=("#4a6a38", "#5a7a40", "#3a5430")):
    r = R(seed + 99)
    b = tree(x, base, h, leaf=leaf, seed=seed)
    for _ in range(n):
        b += circ(x + r.uniform(-.24, .24) * h, base - h * .64 + r.uniform(-.2, .2) * h, 7, fruit)
    return b

def flowers(seed, y0, y1, n, cols=("#e07a8a", "#f4e8c0", "#d94a4a", "#f0b040")):
    r = R(seed)
    return "".join(circ(r.uniform(0, W), r.uniform(y0, y1), r.uniform(4, 8), r.choice(cols)) for _ in range(n))

def paper(x, y, s=1.0, rot=0):
    return g(rect(-22, -14, 44, 28, "#f4eddc", 2) + line(-14, -4, 14, -4, "#9a8a70", 2) + line(-14, 4, 8, 4, "#9a8a70", 2), x, y, s, 1).replace("scale(", f"rotate({rot}) scale(", 1)

def dog(x, y, s=1.0, flip=1, col="#7a5a38"):
    b = ell(0, -34, 40, 20, col) + circ(44, -52, 16, col) + path("M52 -64 L66 -50 L56 -46 Z", "#2a1a14") + path("M40 -66 L36 -80 L50 -68 Z", col)
    b += rect(-30, -34, 10, 34, col) + rect(26, -34, 10, 34, col) + path("M-38 -40 Q-60 -62 -54 -78", "none", col, 8)
    return g(b, x, y, s, flip)

def boat(x, y, s=1.0, flip=1):
    b = path("M-150 -30 L150 -30 C130 20 -110 20 -150 -30 Z", "#4a3020") + path("M-150 -30 L150 -30", "none", "#2a1a14", 5) + ell(0, 22, 140, 6, "#00000030")
    return g(b, x, y, s, flip)

def lit_window(x, y, w, h, col="#ffd48a"):
    return glow(x + w / 2, y + h / 2, w * 1.6, "#ffc873", .4) + rect(x - 8, y - 8, w + 16, h + 16, "#2a1a14", 3) + rect(x, y, w, h, col) + \
        line(x + w / 2, y, x + w / 2, y + h, "#2a1a14", 6) + line(x, y + h * .42, x + w, y + h * .42, "#2a1a14", 5)

def moon(x, y, r=46):
    return glow(x, y, r * 4, "#e8eefc", .4) + circ(x, y, r, "#f6f2e0")

def volga(y0, y1, c1, c2, seed=3, hi="#ffffff", o=.2):
    b = vgrad(0, y0, W, y1 - y0, c1, c2)
    r = R(seed)
    for _ in range(40):
        x, y = r.uniform(0, W), r.uniform(y0 + 6, y1 - 4)
        b += line(x, y, x + r.uniform(40, 120), y, hi, 2, op(f"{r.uniform(.3, 1) * o:.2f}"))
    return b


# ---------------------------------------------------------------- 1. Marfinka and Vikentev
def marfinka_vikentev():
    b = vgrad(0, 0, W, 560, "#9cc4e0", "#e6efe4", "#f6e8c8") + clouds(4, 60, 240, 5)
    b += hill(470, "#7a9a6a", 5, 26) + hill(520, "#5e8a56", 9, 20)
    b += house(1260, 540, 1.35, "#e2d4b0", "#4a7050")
    b += vgrad(0, 540, W, 360, "#5e8a48", "#3a5c34") + tufts(7, 560, 880, 40, "#2e4a2a")
    b += tree(220, 640, 560, seed=11) + tree(1480, 700, 480, seed=12)
    b += rect(560, 700, 560, 30, "#c8a874", 4) + path("M0 800 Q500 740 900 780 T1600 760 L1600 900 L0 900 Z", "#b89a68", e=op(.35))
    # flower bed
    b += ell(520, 760, 330, 56, "#4a3220") + flowers(5, 735, 790, 70)
    b += ell(1080, 780, 280, 46, "#4a3220") + flowers(6, 760, 808, 60, ("#f4e8f8", "#e8a0c8", "#f0d060"))
    b += vikentev(740, 790, 1.6, flip=1, arm=[(26, 56), (84, 40)]) + marfinka(900, 790, 1.55, flip=-1, arm=[(-10, 62), (-70, 52)], arm2=[(-6, 58), (14, 98)])
    b += glow(820, 560, 360, "#ffe9a8", .22)
    return b


# ---------------------------------------------------------------- 2. at Vera's window
def vera_window():
    b = vgrad(0, 0, W, 900, "#aab0b8", "#c8c6c0")
    b += rect(0, 0, W, 640, "#c8b890") + "".join(rect(x, 0, 6, 640, "#00000012") for x in range(20, W, 40))
    b += rect(0, 600, W, 60, "#7a6a50")  # foundation
    # window opening with room inside
    wx, wy, ww, wh = 520, 150, 560, 400
    b += rect(wx - 30, wy - 30, ww + 60, wh + 60, "#e8e0cc", 6)
    b += rect(wx, wy, ww, wh, "#3a2a2a")
    b += glow(wx + ww * .5, wy + wh * .5, 340, "#d8a868", .35)
    b += rect(wx + 30, wy + 30, 160, 360, "#4a3a3e") + rect(wx + ww - 150, wy + 60, 110, 300, "#5a3a34")
    b += vera(wx + ww / 2, wy + wh + 40, 1.55, flip=-1, arm=[(30, 56), (50, 100)])
    b += path(f"M{wx-20} {wy-10} L{wx+110} {wy-10} C{wx+90} {wy+160} {wx+60} {wy+260} {wx+100} {wy+wh} L{wx-20} {wy+wh} Z", "#8a5a62")
    b += path(f"M{wx+ww+20} {wy-10} L{wx+ww-110} {wy-10} C{wx+ww-90} {wy+160} {wx+ww-60} {wy+260} {wx+ww-100} {wy+wh} L{wx+ww+20} {wy+wh} Z", "#8a5a62")
    b += rect(wx - 50, wy + wh, ww + 100, 24, "#d8cfb8", 4) + ell(wx + 90, wy + wh - 6, 40, 14, "#f4e8d0")
    # garden in front
    b += vgrad(0, 640, W, 260, "#6a8a50", "#3a5430") + tufts(2, 660, 880, 50, "#2a4426")
    b += tree(150, 700, 640, seed=21) + flowers(8, 680, 760, 50, ("#d8a0c8", "#f4e8c0", "#c85a6a"))
    b += raisky(1200, 860, 1.7, flip=-1, arm=[(20, 40), (-30, 10)])
    b += rect(1400, 760, 20, 130, "#4a3020") + circ(1410, 740, 70, "#4a6a38") + circ(1370, 770, 50, "#5a7a40")
    b += rain(5, 80, .22)
    return b


# ---------------------------------------------------------------- 3. wet night garden under the old house
def wet_night():
    b = vgrad(0, 0, W, 620, "#10162a", "#243044", "#3a4658") + stars(8, 24, 200)
    b += ell(1300, 150, 340, 60, "#2a3448", op(.8)) + ell(300, 110, 300, 44, "#2a3448", op(.7))
    b += hill(520, "#161e24", 4, 26)
    b += mist(3, 520, 700, 10, "#8a9a9a", .26)
    # old house
    b += rect(560, 150, 560, 520, "#2c2a30") + path("M520 170 L840 40 L1160 170 Z", "#1c1c24")
    b += rect(620, 240, 120, 150, "#181a20") + rect(920, 240, 120, 150, "#181a20")
    b += rect(620, 450, 130, 170, "#181a20")
    b += lit_window(900, 450, 140, 170, "#b88a5a") + path("M900 450 L860 470 L860 630 L900 620 Z", "#2a2a30")  # open sash
    b += glow(970, 540, 260, "#ffb868", .28)
    b += rect(0, 660, W, 240, "#1c2a22") + vgrad(0, 660, W, 240, "#223228", "#0e1612") + tufts(6, 700, 880, 50, "#2e4234")
    b += ell(380, 800, 150, 24, "#3a4a60", op(.7)) + ell(1260, 840, 200, 28, "#3a4a60", op(.7))
    b += tree(160, 700, 560, trunk="#12100e", leaf=("#142418", "#1c3022", "#101c14"), seed=31) + tree(1460, 700, 520, trunk="#12100e", leaf=("#142418", "#1c3022", "#101c14"), seed=32)
    b += fence(740, 0, 560, "#2a2420") + fence(740, 1120, W, "#2a2420")
    b += raisky(930, 860, 1.5, flip=1, arm=[(20, 40), (26, 10)], coat="#3a3e4c")
    b += rain(3, 36, .18)
    return b


# ---------------------------------------------------------------- 4. the apple tree and the fence
def orchard_fence():
    b = vgrad(0, 0, W, 600, "#e8a868", "#f4cc8a", "#f8e4b0") + glow(1100, 420, 520, "#fff0c0", .5)
    b += hill(480, "#8a9a6a", 4, 20) + hill(540, "#6a8a58", 6, 18)
    b += vgrad(0, 560, W, 340, "#6a8450", "#34502e") + tufts(9, 600, 880, 50, "#2c4426")
    for i, x in enumerate((140, 420, 1260, 1500)):
        b += apple_tree(x, 650 + (i % 2) * 40, 520, 40 + i)
    # Mark behind the fence
    b += mark(900, 790, 1.55, flip=-1, arm=[(30, 56), (70, 30)], arm2=[(-10, 60), (10, 100)])
    b += rect(560, 700, 760, 12, "#6a5238") + rect(560, 760, 760, 12, "#6a5238")
    for x in range(580, 1320, 70):
        b += rect(x, 660, 14, 160, "#6a5238", 2)
    # Vera's acacia arbour on the right of the picture, small
    b += rect(260, 520, 260, 14, "#4a3a28") + "".join(rect(x, 520, 12, 190, "#4a3a28") for x in (270, 500))
    b += ell(390, 520, 150, 56, "#4a6a38") + ell(310, 560, 60, 40, "#3a5a30") + ell(480, 566, 70, 42, "#3a5a30")
    b += vera(390, 720, 1.2, flip=1, arm=[(18, 52), (36, 30)])
    b += path("M0 880 Q600 840 1100 870 T1600 850 L1600 900 L0 900 Z", "#2c4426")
    b += "".join(circ(1000 + 40 * i, 850 - 6 * (i % 3), 9, "#c8453a") for i in range(5))
    return b


# ---------------------------------------------------------------- 5. the ruined arbour in the forest (Part 4 opener)
def forest_arbour():
    b = vgrad(0, 0, W, 900, "#304a38", "#4a6a42", "#2a3e2c")
    b += glow(1200, 120, 520, "#f4e8a0", .35)
    for i, x in enumerate((50, 240, 1360, 1540, 1100, 120)):
        b += tree(x, 760 + (i % 3) * 30, 760, trunk="#241a14", leaf=("#2c4a30", "#3a5a38", "#223a26"), seed=50 + i)
    b += vgrad(0, 680, W, 220, "#4a5e36", "#22301c") + tufts(4, 700, 880, 70, "#1e2e1a")
    b += path("M0 880 C300 800 500 760 760 740 C900 730 1000 735 1100 735", "none", "#7a6a48", 70, op(.7))
    # arbour: crooked roof, posts, table, benches
    ax, ay = 1040, 745
    b += rect(ax - 230, ay - 360, 12, 360, "#5a5a3a") + rect(ax + 218, ay - 330, 12, 330, "#5a5a3a") + rect(ax - 10, ay - 340, 12, 340, "#4a4a30")
    b += path(f"M{ax-290} {ay-350} L{ax-10} {ay-470} L{ax+290} {ay-320} L{ax+260} {ay-306} L{ax-10} {ay-430} L{ax-262} {ay-336} Z", "#4a5a30")
    b += path(f"M{ax-290} {ay-350} L{ax-10} {ay-470} L{ax+290} {ay-320} Z", "#5a6a38", e=op(.8)) + "".join(ell(ax - 200 + i * 60, ay - 380 + (i % 3) * 24 - i * 6, 36, 12, "#6a8a40", op(.8)) for i in range(8))
    b += rect(ax - 210, ay - 40, 440, 18, "#5a4a30") + path(f"M{ax-210} {ay-22} L{ax-170} {ay} L{ax-130} {ay-22} Z", "#3a2e20")  # sagging floor / broken steps
    b += mark(ax - 100, ay - 40, 1.25, flip=1, sit=True, seat="#4a6a3a", arm=[(30, 40), (60, 50)])
    b += path(f"M{ax+20} {ay-150} L{ax+200} {ay-140} L{ax+196} {ay-130} L{ax+18} {ay-132} Z", "#7a6a48") + rect(ax + 40, ay - 150, 12, 110, "#6a5a3c") + rect(ax + 170, ay - 140, 12, 100, "#6a5a3c")
    b += path(f"M{ax+60} {ay-166} L{ax+190} {ay-170}", "none", "#2a2420", 8) + rect(ax + 120, ay - 182, 54, 18, "#6a4a2a", 3)
    b += vera(520, 810, 1.7, flip=1, arm=[(30, 50), (110, 10)])
    b += path("M600 640 L640 520", "none", "#2a2430", 5)
    b += mist(2, 780, 880, 6, "#c8d8b0", .16)
    return b


# ---------------------------------------------------------------- 6. Vera at the chapel
def chapel():
    b = vgrad(0, 0, W, 600, "#3a3458", "#9a6a68", "#e8a870") + glow(300, 560, 480, "#ffd48a", .4)
    b += hill(500, "#4a4a58", 4, 24) + hill(560, "#344038", 7, 20)
    b += vgrad(0, 600, W, 300, "#3e5236", "#1e2e1c") + tufts(5, 640, 880, 50, "#2a4026")
    b += path("M0 880 C400 800 700 780 1000 800 S1500 840 1600 820", "none", "#6a5a3c", 90, op(.55))
    # chapel
    cx, cy = 980, 760
    b += rect(cx - 150, cy - 280, 300, 280, "#c4b898") + path(f"M{cx-190} {cy-270} L{cx} {cy-400} L{cx+190} {cy-270} Z", "#5a4a3c")
    b += rect(cx - 6, cy - 470, 12, 80, "#3a2a20") + rect(cx - 28, cy - 446, 56, 10, "#3a2a20")
    b += rect(cx - 70, cy - 220, 140, 220, "#2a1a14", 70) + glow(cx, cy - 100, 220, "#ffc873", .6) + rect(cx - 50, cy - 200, 100, 200, "#ffcf7a", 50)
    b += rect(cx - 50, cy - 220, 100, 8, "#2a1a14") + rect(cx - 8, cy - 160, 16, 70, "#c79a4a") + rect(cx - 30, cy - 130, 60, 12, "#c79a4a")
    b += rect(cx - 220, cy - 240, 24, 240, "#2a2018") + ell(cx - 208, cy - 250, 70, 70, "#3a5a30") + tree(1450, 780, 540, seed=61)
    b += vera(cx - 40, cy + 100, 1.65, flip=1, tilt=8, arm=[(14, 60), (14, 120)])
    b += raisky(420, 780, .95, flip=1) + tree(220, 800, 480, seed=62)
    b += stars(6, 30, 230)
    return b


# ---------------------------------------------------------------- 7. the fisherman brings a note
def fisherman_note():
    b = vgrad(0, 0, W, 560, "#d8a8a8", "#f0cca8", "#f8e8c8") + glow(1180, 430, 460, "#fff0b8", .55)
    b += clouds(7, 80, 260, 4, "#f8e0d0", .65)
    b += hill(430, "#8a8aa0", 3, 18) + hill(470, "#6a7a88", 11, 14)
    b += volga(480, 900, "#a8bcc8", "#4a6478", 5, "#fff6d8", .5)
    b += path("M0 440 C300 420 600 450 900 440 S1400 420 1600 440 L1600 490 L0 490 Z", "#5a6a50")
    b += "".join(line(1100 + i * 20, 570 + i * 30, 1260 + i * 20, 570 + i * 30, "#fff6d8", 3, op(.4)) for i in range(6))
    # near bank
    b += path("M0 800 C200 740 500 760 700 820 L700 900 L0 900 Z", "#3a4a30") + tufts(4, 800, 890, 20, "#26361e") + tree(110, 820, 420, seed=71, leaf=("#3a5a34", "#4a6a3a", "#2e4a2c"))
    b += boat(960, 760, 1.5, 1) + peasant(960, 750, 1.15, flip=-1, arm=[(30, 40), (60, 20)]) + paper(1040, 596, 1.1, -12)
    b += rect(1080, 640, 8, 130, "#5a4028") + path("M1080 770 L1060 800 L1110 800 Z", "#5a4028")
    b += ell(960, 788, 240, 14, "#2a3a48", op(.35))
    return b


# ---------------------------------------------------------------- 8. the homecoming
def homecoming():
    b = vgrad(0, 0, W, 560, "#a8c4d8", "#e0e8e0", "#f4e4c0") + clouds(2, 60, 220, 4)
    b += hill(470, "#a89a58", 5, 22) + hill(520, "#8a9a54", 8, 18)
    b += house(1040, 580, 1.75, "#e0cfa4", "#6a4a38")
    b += rect(820, 590, 440, 22, "#8a6a48") + "".join(rect(x, 560, 14, 40, "#8a6a48") for x in range(830, 1260, 50))
    b += vgrad(0, 580, W, 320, "#8a8a48", "#4a5a30") + tufts(3, 620, 880, 50, "#3a4a24")
    b += tree(160, 700, 560, leaf=("#b8882c", "#c89a3a", "#98702a"), seed=81) + tree(1500, 700, 520, leaf=("#c8782c", "#d89a3c", "#a8602a"), seed=82)
    b += path("M600 900 C700 780 900 700 1000 640", "none", "#b89a68", 150, op(.7))
    b += tatiana(1100, 612, .95, flip=-1) + yakob(1230, 612, .9, flip=-1)
    b += raisky(360, 860, 1.7, flip=1, coat="#6a6a78", arm=[(24, 50), (60, 80)])
    b += rect(250, 800, 90, 54, "#6a4a2a", 5) + rect(240, 790, 110, 12, "#8a6a3a", 4)
    b += marfinka(700, 840, 1.55, flip=-1, arm=[(30, 40), (66, 10)], arm2=[(30, 50), (60, 20)])
    b += vikentev(880, 820, 1.45, flip=-1, arm=[(26, 50), (50, 20)])
    b += dog(560, 880, 1.2, 1) + dog(1000, 700, .9, -1, "#3a2a22") + dog(460, 700, .7, 1, "#c8b898")
    return b


# ---------------------------------------------------------------- 9. autumn evening at the cliff
def autumn_cliff():
    b = vgrad(0, 0, W, 560, "#162038", "#2a3a58", "#58587a") + stars(9, 40, 260) + moon(1140, 200, 44)
    b += clouds(5, 120, 300, 4, "#4a5468", .5)
    b += volga(500, 650, "#5a6c8c", "#323e5c", 4, "#e8eefc", .4)
    b += path("M0 500 C300 480 700 510 1100 495 S1500 480 1600 500 L1600 520 L0 520 Z", "#242c40")
    b += hill(430, "#202a3a", 3, 16)
    b += "".join(line(980 + i * 10, 540 + i * 22, 1180 + i * 20, 540 + i * 22, "#f6f2e0", 3, op(.35)) for i in range(6))
    # cliff edge with bushes below
    b += path("M0 640 C300 620 700 650 1000 700 L1000 900 L0 900 Z", "#26382c") + path("M0 650 C300 640 600 660 900 700 L900 900 L0 900 Z", "#2c4234")
    for i, x in enumerate((100, 300, 500, 700, 860)):
        b += ell(x, 700 + i * 12, 150, 60, "#1e3226", op(.9))
    b += path("M1000 700 C1200 740 1400 740 1600 720 L1600 900 L1000 900 Z", "#1c2a20")
    b += vgrad(0, 760, W, 140, "#2a3c2c", "#121e16") + tufts(3, 780, 880, 40, "#3a4c34")
    r = R(5)
    b += "".join(ell(r.uniform(300, 1500), r.uniform(560, 860), 10, 5, r.choice(["#c8782c", "#d89a3c", "#a8602a"]), f'transform="rotate({r.uniform(0,180):.0f})"') for _ in range(28))
    b += tree(1400, 780, 640, trunk="#16120e", leaf=("#a8602a", "#c8782c", "#8a4a22"), seed=91)
    b += raisky(700, 850, 1.7, flip=1, coat="#3a3e50", arm=[(16, 56), (26, 110)])
    # the garden behind, shut windows of the old house
    b += glow(1560, 560, 160, "#ffc873", .18)
    return b


ITEMS = [
  dict(name="s06_marfinka_vikentev", fn=marfinka_vikentev, part="3.XIX", para=4, alt="Marfinka in a pale dress and cheerful Vikentev stand hand in hand among flower beds in the sunny garden before the manor house.",
       fig={"caption": "Marfinka and Vikentev in the garden", "caption_ru": "Марфенька и Викентьев в саду"}, art_part=False),
  dict(name="s06_vera_window", fn=vera_window, part="3.XX", para=5, alt="On a grey day Raisky stands on the lawn by the open window where Vera looks out from her room.",
       fig={"caption": "Raisky at Vera's window", "caption_ru": "Райский у окна Веры"}, art_part=False),
  dict(name="s06_wet_night", fn=wet_night, part="3.XXII", para=5, alt="A rainy night in the misty garden: Raisky waits by the fence below the old house, where one window has opened with a faint light.",
       fig={"caption": "A wet night beneath the old house", "caption_ru": "Мокрая ночь под старым домом"}, art_part=False),
  dict(name="s06_orchard_fence", fn=orchard_fence, part="3.XXIII", para=4, alt="At the end of a summer day a stranger leans on the orchard fence among apple trees while Vera watches from the acacia arbour.",
       fig={"caption": "The stranger at the orchard fence", "caption_ru": "Незнакомец у забора сада"}, art_part=False),
  dict(name="s06_forest_arbour", fn=forest_arbour, part="4.I", para=1, alt="Vera hurries along a forest path toward a ruined, moss-roofed arbour where a man sits beside a gun on the table.",
       fig=None, art_part=True),
  dict(name="s06_chapel", fn=chapel, part="4.II", para=4, alt="At dusk Vera kneels in prayer before a small chapel with a glowing icon lamp, while Raisky watches from afar.",
       fig={"caption": "Vera praying at the chapel", "caption_ru": "Вера молится у часовни"}, art_part=False),
  dict(name="s06_fisherman_note", fn=fisherman_note, part="4.IV", para=2, alt="At dawn on the Volga a fisherman in a small boat holds up a folded note for Raisky.",
       fig={"caption": "A fisherman brings a note", "caption_ru": "Рыбак приносит записку"}, art_part=False),
  dict(name="s06_homecoming", fn=homecoming, part="4.VI", para=1, alt="Raisky returns to the manor in autumn and is greeted by Marfinka, Vikentev and the dogs, while the grandmother waits by the porch.",
       fig={"caption": "Raisky comes home", "caption_ru": "Райский возвращается домой"}, art_part=False),
  dict(name="s06_autumn_cliff", fn=autumn_cliff, part="4.VIII", para=4, alt="On a moonlit autumn evening Raisky stands alone at the edge of the cliff above the shining Volga as dry leaves fall.",
       fig={"caption": "Autumn evening at the cliff", "caption_ru": "Осенний вечер на обрыве"}, art_part=False),
]

if __name__ == "__main__":
    os.makedirs("art", exist_ok=True); meta = []
    for it in ITEMS:
        artlib._ids[0] = 0; open(f"art/{it['name']}.svg", "w").write(svg(it['fn']()))
        meta.append({k: v for k, v in it.items() if k != "fn"})
    json.dump(meta, open("art_meta_s06.json", "w"), ensure_ascii=False, indent=1)
