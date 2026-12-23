#!/usr/bin/env python3
"""Yama, segment 01 (1.I - 1.VIII): the pictures. Run: python3 make_art_s01.py"""
import os, json, sys, math
sys.dont_write_bytecode = True
import artlib
from artlib import *
from chars import *

# ------------------------------------------------------------ helpers
def row(vp, x0, y0, t0, t1, hh, wall_, roof, lit=0, lantern=True, seed=1, porch=True):
    """A facade seen in perspective along a line from (x0,y0) at the viewer to the vanishing point vp. t in 0..1 (0 near)."""
    vx, vy = vp
    X = lambda t: vx + (x0 - vx) * (1 - t)
    Y = lambda t: vy + (y0 - vy) * (1 - t)
    Hh = lambda t: hh * (1 - t)
    xa, xb, ya, yb, ha, hb = X(t0), X(t1), Y(t0), Y(t1), Hh(t0), Hh(t1)
    b = path(f"M{xa:.0f} {ya:.0f} L{xb:.0f} {yb:.0f} L{xb:.0f} {yb-hb:.0f} L{xa:.0f} {ya-ha:.0f} Z", wall_)
    # roof band
    b += path(f"M{xa:.0f} {ya-ha:.0f} L{xb:.0f} {yb-hb:.0f} L{xb:.0f} {yb-hb-hb*.16:.0f} L{xa:.0f} {ya-ha-ha*.16:.0f} Z", roof)
    r = R(seed)
    n = max(2, int(abs(xa - xb) / 55 / max(.4, (1 - (t0 + t1) / 2))))
    n = min(n, 5)
    for k in range(n):
        u0 = t0 + (t1 - t0) * (k + .18) / n
        u1 = t0 + (t1 - t0) * (k + .62) / n
        if porch and k == n // 2:
            # porch with lantern
            pu0, pu1 = t0 + (t1 - t0) * (k + .15) / n, t0 + (t1 - t0) * (k + .7) / n
            px0, px1, py0, py1, ph0, ph1 = X(pu0), X(pu1), Y(pu0), Y(pu1), Hh(pu0), Hh(pu1)
            b += path(f"M{px0:.0f} {py0:.0f} L{px1:.0f} {py1:.0f} L{px1:.0f} {py1-ph1*.56:.0f} L{px0:.0f} {py0-ph0*.56:.0f} Z", "#3a2418")
            b += path(f"M{px0:.0f} {py0-ph0*.56:.0f} L{px1:.0f} {py1-ph1*.56:.0f} L{(px0+px1)/2:.0f} {(py0+py1)/2-(ph0+ph1)/2*.72:.0f} Z", "#5a3a28")
            lx, ly = (px0 + px1) / 2, (py0 + py1) / 2 - (ph0 + ph1) / 2 * .5
            sc = (1 - (pu0 + pu1) / 2)
            if lantern:
                b += glow(lx, ly + 20 * sc, 150 * sc + 30, "#ff3a2a", .55)
                b += rect(lx - 9 * sc - 2, ly - 12 * sc, 18 * sc + 4, 30 * sc + 4, "#e23a2e", 3) + rect(lx - 5 * sc, ly - 8 * sc, 10 * sc, 22 * sc, "#ff8a5a", 2) + line(lx, ly - 12 * sc, lx, ly - 30 * sc, "#2a1a14", 2 + sc)
            # birch sapling beside porch (Trinity)
            bx = px0; by = py0
            b += line(bx, by, bx - 6 * sc, by - 130 * sc, "#e6e2d6", 5 * sc + 1) + ell(bx - 6 * sc, by - 140 * sc, 16 * sc + 2, 30 * sc + 2, "#5f7a42", op(.8))
            continue
        wx0, wx1, wy0, wy1, wh0, wh1 = X(u0), X(u1), Y(u0), Y(u1), Hh(u0), Hh(u1)
        on = (k + seed) % 3 != 0
        col = "#ffcf7a" if on else "#4a4040"
        if on:
            b += glow((wx0 + wx1) / 2, (wy0 + wy1) / 2 - (wh0 + wh1) / 4, 70 * (1 - (u0 + u1) / 2) + 20, "#ffb050", .35)
        b += path(f"M{wx0:.0f} {wy0-wh0*.22:.0f} L{wx1:.0f} {wy1-wh1*.22:.0f} L{wx1:.0f} {wy1-wh1*.62:.0f} L{wx0:.0f} {wy0-wh0*.62:.0f} Z", col)
        b += path(f"M{(wx0+wx1)/2:.0f} {(wy0+wy1)/2-(wh0+wh1)/2*.22:.0f} L{(wx0+wx1)/2:.0f} {(wy0+wy1)/2-(wh0+wh1)/2*.62:.0f}", "none", "#2a1a14", 3)
    return b

def cab(x, y, s=1.0, flip=1, horse_col="#d9d4c8", body="#2a2230", glowlamp=True):
    """A lacquered cab (lichach) with a pale horse; feet-line at y."""
    b = horse(-60, 0, 1.0, 1, horse_col)
    b += rect(-310, -150, 20, 20, "#000", 0, op(0))
    b += rect(-480, -190, 250, 100, body, 10) + path("M-490 -190 Q-355 -290 -220 -190 Z", "#1a1620") + rect(-470, -90, 230, 18, "#6a5a40", 3)
    b += circ(-440, -50, 46, "#16121a") + circ(-440, -50, 38, "none", 'stroke="#8a7a58" stroke-width="5"') + circ(-290, -50, 36, "#16121a") + circ(-290, -50, 29, "none", 'stroke="#8a7a58" stroke-width="5"')
    b += line(-230, -140, -70, -160, "#3a2a1a", 6)
    if glowlamp:
        b += glow(-236, -170, 90, "#ffd27a", .7) + rect(-244, -184, 16, 22, "#ffd27a", 2)
    return g(b, x, y, s, flip)

def pale_sky(top, mid, low):
    return vgrad(0, 0, W, 560, top, mid, low)

def hallwall(fy=640, col="#5a2a34", stripe="#6a323c"):
    return wall(col, stripe, "#a4743c", fy)

def mirror(x, y, w, h):
    b = rect(x - 14, y - 14, w + 28, h + 28, GOLD, 6) + vgrad(x, y, w, h, "#5a6a74", "#2e3a44")
    b += path(f"M{x+w*.2:.0f} {y+h:.0f} L{x+w*.5:.0f} {y:.0f} L{x+w*.62:.0f} {y:.0f} L{x+w*.32:.0f} {y+h:.0f} Z", "#ffffff", None, 0, op(.08))
    return b

def chair_plush(x, y, s=1.0, flip=1, col="#7a2230"):
    b = rect(-34, -70, 68, 18, col, 6) + rect(-34, -150, 14, 90, col, 6) + rect(-30, -52, 8, 52, "#2a1a14") + rect(22, -52, 8, 52, "#2a1a14") + rect(-30, -160, 62, 16, "#2a1a14", 6)
    return g(b, x, y, s, flip)

def chandelier(x, y, s=1.0, lit=False):
    b = line(0, -200, 0, 0, "#3a2a1a", 4) + ell(0, 6, 70, 12, GOLD) + path("M-70 6 Q-50 50 0 56 Q50 50 70 6", "none", GOLD, 5)
    for dx in (-60, -30, 0, 30, 60):
        b += path(f"M{dx} 20 L{dx} 60", "none", "#cfe6f0", 3, op(.7)) + circ(dx, 62, 5, "#cfe6f0")
        if lit: b += rect(dx - 3, -22, 6, 26, "#f4efe2") + path(f"M{dx} -46 C{dx+7} -34 {dx+4} -28 {dx} -26 C{dx-5} -28 {dx-7} -36 {dx} -46 Z", "#ffd04a")
    return (glow(x, y, 420 * s, "#ffd890", .5) if lit else "") + g(b, x, y, s)

def sedge(seed, y0, y1, n):
    r = R(seed); out = ""
    for _ in range(n):
        x, y = r.uniform(0, W), r.uniform(y0, y1)
        a = r.uniform(-.7, .7)
        out += line(x, y, x + 46 * math.cos(a), y - 8 + 22 * math.sin(a), r.choice(["#6a7a3a", "#7f8c44", "#586a30"]), 3)
    return out

def icon_lamp(x, y, s=1.0):
    b = rect(-36, -80, 72, 100, "#8a5a28", 3) + rect(-28, -72, 56, 84, "#a8803a") + circ(0, -48, 16, "#d8b878") + rect(-10, -30, 20, 30, "#c0a060")
    return glow(x, y - 20, 120 * s, "#ff9a4a", .5) + g(b, x, y, s) + circ(x + 0, y + 48 * s, 6, "#ff6a2a") + glow(x, y + 48 * s, 36 * s, "#ff8a3a", .8)

def bed(x, y, w=380, s=1.0, col="#e8e0cc", blanket="#5a6a8a"):
    b = rect(0, -130, w, 18, "#2a1a14", 4) + rect(-14, -230, 22, 230, "#2a1a14", 6) + rect(w - 8, -190, 22, 190, "#2a1a14", 6)
    b += rect(8, -110, w - 14, 70, col, 12) + rect(8, -120, w - 14, 60, blanket, 14) + ell(60, -128, 54, 18, "#f4efe2") + rect(8, -50, w - 14, 50, "#3a2418")
    return g(b, x, y, s)

def doorway(x, y, w=190, h=400, col="#2a1a14", inside="#1a1014"):
    return rect(x - w / 2 - 18, y - h - 18, w + 36, h + 18, "#4a2c1c", 4) + rect(x - w / 2, y - h, w, h, inside)

# ------------------------------------------------------------ 1. the Yama quarter at dusk (opener)
def yama_dusk():
    b = pale_sky("#232850", "#8a4a5a", "#f0a860")
    b += glow(800, 420, 700, "#ffb060", .45)
    r = R(8)
    # distant roofs and a tall chimney
    for k in range(12):
        x = k * 150 + r.uniform(-30, 30)
        b += rect(x, 400 - r.uniform(10, 40), 100, 60, "#3a2c40", 0, op(.7))
    b += rect(340, 300, 20, 110, "#2c2234") + rect(1250, 320, 18, 90, "#2c2234")
    # ground
    b += vgrad(0, 420, W, 480, "#6a5460", "#3a2a30")
    vp1, vp2 = (560, 430), (1130, 430)
    # road shine
    b += path("M560 430 L-200 900 L780 900 Z", "#7a5a5c", None, 0, op(.5)) + path("M1130 430 L820 900 L1800 900 Z", "#7a5a5c", None, 0, op(.5))
    b += glow(600, 700, 260, "#ff4a30", .28) + glow(1050, 720, 260, "#ff4a30", .28)
    # facades, far to near
    for t0, t1, c in ((.62, .8, "#a99ab0"), (.38, .62, "#a88a8c"), (.14, .38, "#b99a84"), (-.1, .14, "#8a6a60")):
        pass
    b += row(vp1, -320, 900, .66, .96, 560, "#8a7088", "#3a2a3a", seed=3, lantern=True)
    b += row(vp1, -320, 900, .38, .66, 560, "#b08a7a", "#4a2a32", seed=1)
    b += row(vp1, -320, 900, .1, .38, 560, "#c29a78", "#5a2a30", seed=2)
    b += row(vp2, 1920, 900, .66, .96, 560, "#8a7088", "#3a2a3a", seed=5)
    b += row(vp2, 1920, 900, .38, .66, 560, "#a88a88", "#4a2a32", seed=4)
    b += row(vp2, 1920, 900, .1, .38, 560, "#c29a78", "#5a2a30", seed=7)
    # wedge block between the two streets
    b += row(vp1, 760, 900, .2, .9, 520, "#c8a07a", "#5a2a30", seed=2)
    b += row(vp2, 840, 900, .2, .9, 520, "#b88c70", "#5a2a30", seed=1)
    # near corner of the wedge: a lamp post
    b += rect(720, 392, 178, 420, "#c8a07a") + path("M706 396 L809 330 L912 396 Z", "#5a2a30") + rect(760, 560, 100, 252, "#3a2418") + rect(772, 572, 76, 240, "#2a1a14")
    b += glow(809, 520, 230, "#ff3a2a", .6) + rect(790, 470, 38, 54, "#e23a2e", 4) + rect(798, 478, 22, 38, "#ff9a6a", 3) + line(809, 470, 809, 440, "#2a1a14", 3)
    b += rect(735, 440, 40, 60, "#ffcf7a") + rect(845, 440, 40, 60, "#ffcf7a")
    b += rect(700, 806, 220, 94, "#3a2a30")
    # people: small figures on the roads, a cab
    b += cab(380, 760, .42, 1)
    b += g(girl(0, 0, 1, 1, dress="#7a2a3a"), 960, 700, .34)
    b += g(man(0, 0, 1, 1, coat="#3a3a48"), 1010, 705, .32)
    b += g(platonov(0, 0, 1, 1), 640, 640, .3)
    b += g(man(0, 0, 1, 1, coat="#2c2a30", trousers="#1a181e", style="short"), 1400, 760, .42, -1)
    b += g(girl(0, 0, 1, 1, dress="#4a6a7a"), 1470, 765, .42, -1)
    return b

# ------------------------------------------------------------ 2. the hall at two in the afternoon
def sleepy_salon():
    b = hallwall(650)
    b += rect(0, 0, W, 16, "#2a1418")
    # drawn curtains with sun at the edges
    for cx in (220, 1380):
        b += rect(cx - 150, 60, 300, 470, "#1a1018") + rect(cx - 138, 74, 276, 450, "#6a2a34") + rect(cx - 6, 74, 12, 450, "#00000025")
        for k in range(-4, 5): b += line(cx + k * 30, 74, cx + k * 30 - 4, 524, "#00000030", 5)
        b += rect(cx - 148, 70, 4, 460, "#ffe7a0") + rect(cx + 144, 70, 4, 460, "#ffe7a0")
        b += path(f"M{cx-146} 520 L{cx-250 if cx<800 else cx-330} 700 L{cx-200 if cx<800 else cx-280} 700 L{cx-146} 530 Z", "#ffe7a0", None, 0, op(.18))
    b += mirror(520, 120, 150, 330) + mirror(930, 120, 150, 330)
    b += frame(740, 150, 130, 90, "#7a5a3a") + rect(0, 0, 0, 0, "#000")
    b += chandelier(800, 0, 1.0)
    b += icon_lamp(1500, 330, .8) if False else ""
    # floor shine
    b += ell(800, 790, 560, 70, "#c8944c", op(.18))
    b += sedge(11, 690, 880, 170)
    # chairs along both walls
    for k, x in enumerate((60, 190, 320, 450, 580)): b += chair_plush(x, 690 + k * 3, 1.0)
    for k, x in enumerate((1020, 1150, 1280, 1410, 1540)): b += chair_plush(x, 690, 1.0, -1)
    b += piano(800, 650, 1.0)
    # icon lamp in the corner
    b += icon_lamp(1360, 310, 1.0) if False else ""
    # birch twigs in a bowl near the door
    b += g(line(0, 0, -16, -150, "#e6e2d6", 6) + ell(-16, -170, 26, 44, "#5f7a42", op(.8)) + line(0, 0, 22, -130, "#e6e2d6", 6) + ell(22, -150, 24, 40, "#6a8548", op(.8)), 700, 780, 1.0)
    b += g(girl(0, 0, 1, 1, dress="#3a4a60", style="bun"), 1100, 820, 0.0001)
    b += rect(0, 0, W, H, "#0a0610", 0, op(.18))
    return b

# ------------------------------------------------------------ 3. Tamara sewing, the girls talking
def tamara_sewing():
    b = wall("#d6c4a0", "#c9b48a", "#8a6038", 650)
    b += window(1180, 110, 280, 360, sky=("#bcd0e0", "#f0e6c8"), rain=False, garden=True, curtain="#a8a0b8")
    b += glow(1320, 300, 520, "#ffe7a0", .35)
    b += bed(130, 700, 400, 1.0, blanket="#7a8aa0")
    # Manka (small, fair) and Zoya sit on the bed edge, a book, a cigarette-less pose
    b += girl(250, 618, 1.0, 1, dress="#9a6a5a", hair="#e8cc98", style="short", sit=True, arm=[(28, 50), (60, 70)], arm2=[(10, 56), (44, 82)])
    b += girl(370, 618, 1.0, 1, dress="#4a6a5a", hair="#2c2018", style="bun", sit=True, arm=[(18, 40), (44, 24)], tilt=-4)
    # Tamara on a chair near the window
    b += tamara(870, 760, 1.05, -1, sit=True, seat="#7a4a2a", arm=[(40, 66), (6, 96)], arm2=[(0, 60), (-22, 92)])
    b += rect(640, 820, 0, 0, "#000")
    # small table with tea
    b += table(1040, 650, 190, 140, "#e8e2d0") + cup(1000, 650, 1.0) + cup(1080, 654, 1.0) + samovar(1160, 630, .75)
    # embroidery frame on lap hint: gold cloth
    b += path("M780 690 Q830 660 870 700 L850 740 L790 730 Z", "#d9a850")
    b += frame(520, 120, 120, 160, "#5a4a38") + rect(10, 150, 3, 3, "#000", 0, op(0))
    # shelf with icon and lamp
    b += icon_lamp(700, 290, .9)
    b += rug(760, 820, 340, "#8a4a3a")
    return b

# ------------------------------------------------------------ 4. the hall in the evening: Zhenya paces, cards
def hall_evening():
    b = hallwall(650, "#6a2a38", "#7a3442")
    b += rect(0, 0, W, 16, "#2a1418")
    b += mirror(150, 110, 200, 380) + mirror(1250, 110, 200, 380) + mirror(700, 110, 200, 380)
    b += chandelier(800, 0, 1.0, True)
    b += ell(800, 800, 700, 90, "#d8a458", op(.2))
    b += piano(1340, 660, 1.2)
    b += man(1190, 650, 1.0, 1, coat="#2a2a30", hair="#d8c898", sit=True, seat="#3a2418", arm=[(30, 56), (62, 80)])
    # girls on the chairs along the left wall, card game between Manka and Pasha with an empty chair
    b += chair_plush(240, 800, 1.1) 
    b += girl(420, 810, 1.0, 1, dress="#6a4a38", hair="#e8cc98", style="short", sit=True, seat="#7a2230", arm=[(26, 56), (56, 78)])
    b += chair_plush(540, 800, 1.1, 1, "#7a2230") 
    b += girl(700, 810, 1.0, -1, dress="#4a5a6a", hair="#2c2018", style="bun", sit=True, seat="#7a2230", arm=[(26, 56), (56, 78)])
    # card hands
    b += rect(540, 668, 26, 18, "#f4efe2", 2) + rect(520, 674, 26, 18, "#e8e0c8", 2)
    # Zhenya, in orange satin, pacing
    b += zhenka(1000, 830, 1.12, 1, dress="#d9772a", arm=[(26, 40), (50, 56)], arm2=[(-24, 40), (-46, 56)])
    b += g(zhenka(0, 0, 1, -1, dress="#d9772a"), 1000, 830, .0001)
    # candle-lit table by the wall
    b += glow(160, 560, 200, "#ffd27a", .3)
    return b

# ------------------------------------------------------------ 5. Vanka-Vstanka at the hall door
def vanka_door():
    b = hallwall(660, "#5a2a34", "#6a323c")
    b += rect(0, 0, W, 16, "#2a1418")
    b += doorway(1240, 660, 210, 440, inside="#2a2018")
    b += rect(1140, 230, 200, 440, "#e8b86a", 0, op(.35))
    b += mirror(220, 120, 180, 330) + mirror(560, 120, 180, 330)
    b += chandelier(800, 0, 1.0, True)
    b += ell(800, 800, 700, 90, "#d8a458", op(.2))
    b += piano(130, 660, 1.1)
    # Vanka-Vstanka: tall thin old man, forester uniform, cap askew, yardstick in pocket
    b += man(1060, 800, 1.18, 1, coat="#3a4a30", trousers="#2a2a22", hair="#c8c4bc", style="short", tall=1.1, wide=.8, arm=[(26, 40), (60, 30)], arm2=[(-4, 60), (6, 110)])
    b += line(1072, 590, 1078, 740, "#c8a05a", 6)
    b += rect(1014, 468, 56, 14, "#2a3a26", 4)
    # Simeon the doorman greets him
    b += simeon(1230, 780, 1.2, -1, arm=[(-20, 50), (-48, 62)])
    # girls on chairs on the left, laughing
    b += girl(560, 810, 1.0, 1, dress="#4a6a9a", hair="#e8e0c0", style="short", sit=True, seat="#7a2230", arm=[(22, 56), (52, 80)])
    b += girl(700, 810, 1.0, 1, dress="#7a2a3a", hair="#2c2018", style="bun", sit=True, seat="#7a2230", arm=[(22, 56), (52, 80)])
    b += g(girl(0, 0, 1, 1, dress="#3a7a5a", style="bun"), 880, 800, .0001)
    # a fat girl nearer, back left
    b += girl(420, 860, 1.15, 1, dress="#6a3a6a", hair="#3a2418", style="bun", wide=1.3, sit=True, seat="#7a2230", arm=[(22, 56), (52, 80)])
    # tobacco smoke
    for k in range(14): b += circ(900 + k * 30, 220 - (k % 3) * 18, 60 + k * 3, "#c8c0d0", op(.035))
    return b

ITEMS = [
    dict(name="s01_yama_dusk_opener", fn=yama_dusk, part="1.I", para=1,
         alt="Two streets of the Yama quarter at dusk: low houses with carved porches, red lanterns over the doors, a cab and a few small figures.",
         focus=[[0.5, 0.5], [0.36, 0.62], [0.72, 0.6]], fx=None, fig=None, art_part=True),
    dict(name="s01_sleepy_salon", fn=sleepy_salon, part="1.II", para=1,
         alt="The empty hall of Anna Markovna's house at two in the afternoon: drawn curtains, plush chairs along the walls, a piano, sedge strewn on the floor for Trinity.",
         focus=[[0.5, 0.55], [0.12, 0.8], [0.5, 0.45]], fx=None,
         fig={"caption": "The hall at two in the afternoon", "caption_ru": "Зала в два часа дня"}, art_part=False),
    dict(name="s01_tamara_sewing", fn=tamara_sewing, part="1.III", para=14,
         alt="In a plain bedroom Tamara sews by the window while two girls sit on the edge of the bed and talk in the long dull afternoon.",
         focus=[[0.55, 0.6], [0.55, 0.78], [0.2, 0.75]], fx=None,
         fig={"caption": "Tamara sews, the girls talk", "caption_ru": "Тамара шьет, девушки болтают"}, art_part=False),
    dict(name="s01_hall_evening", fn=hall_evening, part="1.V", para=32,
         alt="The lit hall in the evening: Zhenya in an orange dress walks past the mirrors while two girls play cards on chairs and the pianist waits.",
         focus=[[0.5, 0.55], [0.63, 0.8], [0.35, 0.8]], fx="flicker",
         fig={"caption": "Evening in the hall", "caption_ru": "Вечер в зале"}, art_part=False),
    dict(name="s01_vanka_vstanka", fn=vanka_door, part="1.VII", para=1,
         alt="The hall fills with night visitors: tall old Vanka-Vstanka in a forester's uniform at the door, the doorman beside him, girls laughing on the chairs.",
         focus=[[0.5, 0.55], [0.68, 0.7], [0.3, 0.8]], fx="flicker",
         fig={"caption": "Vanka-Vstanka arrives", "caption_ru": "Приходит Ванька-Встанька"}, art_part=False),
]

if __name__ == "__main__":
    os.makedirs("art", exist_ok=True)
    meta = []
    for it in ITEMS:
        artlib._ids[0] = 0
        open(f"art/{it['name']}.svg", "w").write(svg(it['fn']()))
        meta.append({k: v for k, v in it.items() if k != "fn"})
    json.dump(meta, open("art_meta_s01.json", "w"), ensure_ascii=False, indent=1)
