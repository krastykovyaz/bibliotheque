#!/usr/bin/env python3
"""Pictures for chapters XVII-XVIII of The Enchanted Wanderer: Grusha on the river bank at night, her story (the prince, the porch, the bee-garden
farmstead, the old beekeeper), her last plea.  Run from the book folder:  ../pipeline/.venv/bin/python make_art_XVII-XVIII.py"""
from art_common import *


# ---------------------------------------------------------------- own helpers
def manor_far(x, y, s=1.0):
    """The prince's house across the river on the wedding night, every window blazing."""
    b = glow(0, -160, 520, "#ffcf7e", .45) + dacha(0, 0, 1.0, lit=True, wall_="#5a4e52", roof="#2a2430", veranda=False)
    b += "".join(circ(dx, -210 + (i % 2) * 14, 7, "#ffe2a0") + glow(dx, -210, 40, "#ffd890", .6) for i, dx in enumerate(range(-320, 340, 80)))
    return g(b, x, y, s)


def night_bank(seed=1, moon=(260, 130), edge=1060, top=690):
    """Night: starry sky, the lit house across the river, light pillars in the water, the near steep bank (dark) on the left."""
    b = starsky(seed, 90, 470, "#0a0c22", "#262850") + glow(*moon, 160, "#e8ecff", .35) + circ(*moon, 34, "#eef0f6")
    b += hill(420, "#1a2030", seed + 3, 14) + "".join(tree(x, 440, h, "#0e1018", ("#141c22", "#1a2228", "#10161c"), seed + i) for i, (x, h) in enumerate(((140, 170), (420, 150), (640, 190), (1520, 200), (1420, 140))))
    b += manor_far(1050, 440, .62)
    b += vgrad(0, 440, W, 460, "#141a34", "#0a0e20")
    r = R(seed + 7)
    for cx in list(range(880, 1240, 34)) + [moon[0]]:
        col = "#eef0f6" if cx == moon[0] else "#ffd890"
        for k in range(7):
            yy = 456 + k * 26 + r.uniform(-4, 4)
            L = r.uniform(18, 40) * (1 + k * .15)
            b += path(f"M{cx - L/2:.0f} {yy:.0f} q{L/4:.0f} -4 {L/2:.0f} 0 t{L/2:.0f} 0", "none", col, 3.5, op(f"{.75 - k * .08:.2f}"))
    b += "".join(path(f"M{r.uniform(0, W):.0f} {r.uniform(470, 880):.0f} q20 -5 40 0 t40 0", "none", "#8a94c0", 2, op(.25)) for _ in range(26))
    # the near steep bank
    b += path(f"M-20 {top} C300 {top-20} 700 {top-12} {edge-60} {top} C{edge} {top+10} {edge+30} {top+90} {edge+70} 920 L-20 920 Z", "#1a1712")
    b += path(f"M-20 {top} C300 {top-20} 700 {top-12} {edge-60} {top} L{edge-60} {top+16} C700 {top+6} 300 {top-4} -20 {top+18} Z", "#2c3424")
    b += tufts(seed + 11, top - 6, top + 40, 30, "#3a4630", edge - 80)
    b += "".join(path(f"M{edge + 10 + k*14} {top + 60 + k*50} l-30 20", "none", "#2a241c", 6) for k in range(4))
    return b


def tatters(x, y, s=1.0, flip=1, col="#3a3440", w=72):
    """A ragged hem added below a woman()'s skirt."""
    pts = " ".join(f"L{-w + i * (2 * w / 12):.0f} {(8 if i % 2 else -6) + (i % 3) * 4}" for i in range(13))
    return g(path(f"M{-w} -20 {pts} L{w} -20 Z", col), x, y, s, flip)


def bare_feet(x, y, s=1.0, flip=1):
    return g(ell(-24, -4, 16, 6, SKIN2) + ell(30, -4, 16, 6, SKIN2), x, y, s, flip)


def shawl(x, y, s=1.0, flip=1, col="#c8323c", fringe="#e8b040", sit=False):
    """A shawl round the shoulders of a standing woman() (sh = -252)."""
    b = path("M-30 -250 C-6 -268 26 -268 36 -246 C46 -210 40 -170 26 -140 L-6 -178 L-40 -150 C-46 -190 -44 -226 -30 -250 Z", col)
    b += "".join(line(-40 + k * 6, -150 + (k % 2) * 3 - k * 2, -40 + k * 6, -138 - k * 2, fringe, 2) for k in range(6))
    return g(g(b, 0, 32) if sit else b, x, y, s, flip)


def carriage(x, y, s=1.0, flip=1, body="#2a2a3a", hood="#1c1c26", wheel="#3a2a1c"):
    b = path("M-150 -80 L150 -80 L170 -150 L120 -150 L100 -110 L-110 -110 L-130 -150 L-160 -150 Z", body)
    b += path("M-160 -150 C-160 -230 -80 -250 -40 -250 L-30 -150 Z", hood) + rect(-120, -130, 220, 14, "#5a3a2a", 4) + rect(40, -150, 110, 40, "#4a3a3a", 6)
    for wx, r_ in ((-120, 62), (110, 50)):
        b += circ(wx, -50 + (62 - r_), r_, "none", f'stroke="{wheel}" stroke-width="9"') + "".join(line(wx, -50 + (62 - r_), wx + r_ * math.cos(a * math.pi / 6), -50 + (62 - r_) + r_ * math.sin(a * math.pi / 6), wheel, 4) for a in range(12)) + circ(wx, -50 + (62 - r_), 10, wheel)
    b += line(150, -90, 330, -120, "#3a2a1c", 7)
    return g(b, x, y, s, flip)


def log_hive(x, y, s=1.0, col="#7a5a3a", roof="#5a6a4a"):
    """An old upright log beehive (koloda) with a little plank roof."""
    b = rect(-30, -130, 60, 130, col, 10) + "".join(line(-26, -120 + k * 26, 26, -116 + k * 26, "#5a3e26", 3, op(.6)) for k in range(5))
    b += path("M-44 -126 L0 -160 L44 -126 Z", roof) + ell(0, -70, 7, 9, "#1a120c")
    return g(b, x, y, s)


def skep(x, y, s=1.0, col="#c89a4a"):
    b = rect(-40, -10, 80, 12, "#5a3a24") + path("M-36 -10 C-40 -80 40 -80 36 -10 Z", col) + "".join(path(f"M{-36 + k} {-10 - k * 14} Q0 {-26 - k * 14} {36 - k} {-10 - k * 14}", "none", "#9a7030", 3) for k in range(4))
    b += ell(0, -16, 8, 5, "#1a120c")
    return g(b, x, y, s)


def bees(seed, x0, x1, y0, y1, n=30, sc=1.0):
    r = R(seed)
    out = ""
    for _ in range(n):
        x, y = r.uniform(x0, x1), r.uniform(y0, y1)
        out += ell(x - 3 * sc, y - 4 * sc, 4 * sc, 3 * sc, "#f4f4ff", op(.75)) + ell(x + 3 * sc, y - 4 * sc, 4 * sc, 3 * sc, "#f4f4ff", op(.75)) + ell(x, y, 5 * sc, 3.4 * sc, "#e0a020") + line(x - 1, y - 3 * sc, x - 1, y + 3 * sc, INK, 1.6 * sc)
    return out


def fir(x, base, h, col="#24382c", col2="#2e4634"):
    b = rect(x - 5, base - h * .12, 10, h * .12, "#2a1c14")
    for k in range(4):
        w_ = h * (.34 - k * .07)
        yb = base - h * .1 - k * h * .2
        b += path(f"M{x - w_:.0f} {yb:.0f} L{x} {yb - h * .36:.0f} L{x + w_:.0f} {yb:.0f} Z", col if k % 2 else col2)
    return b


def sofa(x, y, w=380, col="#5a2e34", flip=1):
    return g(rect(-w / 2, -150, w, 120, col, 22) + rect(-w / 2 - 22, -118, 52, 118, col, 18) + rect(w / 2 - 30, -118, 52, 118, col, 18) + rect(-w / 2 + 20, -60, w - 40, 56, "#00000030", 14), x, y, 1, flip)


def cottage_room(seed=1):
    b = wall("#7a5a48", "#6c4e3e", "#3a251c", 640)
    b += window(1140, 110, 260, 300, ("#3a3a60", "#c8885a"), rain=False, seed=seed, curtain="#8a2a34", garden=True)
    b += frame(180, 150, 170, 130, "#5a3a40")
    # guitar on the wall
    b += g(ell(0, 40, 46, 54, "#a8642c") + ell(0, -30, 36, 40, "#a8642c") + circ(0, 10, 14, "#3a2010") + rect(-8, -170, 16, 110, "#4a2a14") + rect(-12, -196, 24, 30, "#3a2010"), 470, 260, .9)
    return b


# ---------------------------------------------------------------- the pictures
def p17a():
    b = night_bank(17)
    b += glow(760, 520, 360, "#dce4ff", .18)
    b += path("M540 800 C530 720 560 664 640 662 C720 660 740 720 730 800 Z", "#3a3630") + path("M560 700 C590 676 650 672 700 680", "none", "#5a564c", 6, op(.6))
    b += flyagin_young(640, 790, 1.25, 1, sit=True, arm=[(30, 60), (64, 104)], arm2=[(10, 60), (40, 100)])
    # Grusha coming out of the dark, clinging at his shoulder, peering into his face
    b += g(grusha(0, 0, 1, -1, dress="#3a3440", arm=[(34, 34), (84, 22)], arm2=[(26, 44), (70, 50)], tilt=12), 830, 786, 1.12) + tatters(830, 786, 1.12, -1)
    b += bare_feet(830, 786, 1.12, -1)
    b += "".join(path(f"M{850 + k * 26} {500 + k * 14} q-30 -20 -10 -50", "none", "#d8dcff", 3, op(.25)) for k in range(3))
    return b


def p17b():
    b = night_bank(171, moon=(1450, 110), edge=1180, top=700)
    b += glow(720, 480, 420, "#dce4ff", .16)
    # he holds both her hands and looks at her
    b += flyagin_young(560, 860, 1.55, 1, arm=[(46, 64), (100, 84)], arm2=[(30, 70), (92, 92)])
    b += grusha(820, 860, 1.45, -1, dress="#3a3440", arm=[(30, 40), (70, 50)], arm2=[(24, 50), (66, 60)], tilt=-6) + tatters(820, 860, 1.45, -1) + bare_feet(820, 860, 1.45, -1)
    # black locks tossing about her cheeks
    return b


def p17c():
    b = cottage_room(172) + glow(560, 420, 520, "#ffc873", .3)
    b += sofa(380, 700, 400, "#6a2a3a") + candle(1060, 560, 1.0) + rect(990, 560, 140, 14, "#4a2e1c") + rect(1050, 574, 16, 120, "#4a2e1c")
    # the tight dress he had made for her, thrown on a chair
    b += chair(1270, 790, 1.0, "#4a2e1c") + path("M1236 600 C1260 580 1300 580 1316 610 L1340 720 L1220 720 Z", "#3a5a9a") + path("M1240 640 L1316 640", "none", "#e8e0d0", 6)
    # Grusha in a loose gown reaching out; the prince turning away to the door
    b += grusha(640, 860, 1.5, 1, dress="#d8c6a8", wide=1.25, arm=[(40, 40), (90, 20)], arm2=[(30, 50), (80, 40)], tilt=-4) + shawl(640, 860, 1.5, 1, "#c89030", "#8a2a2a")
    b += rect(830, 260, 150, 380, "#4a3024", 4) + rect(842, 272, 126, 356, "#5a3a2a", 4)
    b += prince(900, 860, 1.6, 1, arm=[(10, 60), (-10, 110)], arm2=[(-20, 60), (-40, 30)])
    return b


def p18a():
    b = vgrad(0, 0, W, 560, "#8ec0e4", "#dceaf0", "#f4ead0") + glow(1350, 110, 320, "#fff4c8", .45)
    b += hill(470, "#9aac78", 181, 18) + "".join(tree(x, 500, h, seed=180 + i) for i, (x, h) in enumerate(((80, 260), (300, 220), (1520, 280))))
    b += vgrad(0, 500, W, 400, "#9aa868", "#6a7a40") + path("M1000 900 C1050 760 1200 640 1600 600 L1600 900 Z", "#c8b88e")
    # her cottage with its porch
    b += rect(140, 220, 560, 380, "#e6d8b6") + path("M110 226 L420 60 L730 226 Z", "#7a4a3a") + "".join(rect(dx, 300, 70, 100, "#5a6a82") + line(dx + 35, 300, dx + 35, 400, "#e6d8b6", 4) for dx in (190, 520))
    b += rect(330, 270, 140, 330, "#4a3024") + rect(260, 560, 380, 40, "#b89a6a") + rect(280, 600, 340, 30, "#a8885a") + rect(300, 630, 300, 30, "#98784a") + rect(320, 660, 260, 28, "#8a6a40")
    b += "".join(rect(dx, 400, 16, 160, "#d8c8a0") for dx in (270, 610)) + path("M250 404 L650 404 L640 384 L260 384 Z", "#7a4a3a")
    # Grusha in the blue moire dress, red shawl thrown over, running out with open arms
    b += grusha(470, 690, 1.35, 1, dress="#3a5aa0", arm=[(60, -10), (120, -40)], arm2=[(50, 0), (110, -20)], tilt=-8) + shawl(470, 690, 1.35, 1)
    # the prince just arrived, his horses and calash behind him
    b += carriage(1230, 840, 1.15, 1, body="#3a3a4a") + horse(1500, 840, .95, 1, "#5a3a24")
    b += prince(900, 820, 1.55, -1, arm=[(20, 60), (10, 110)], arm2=[(-10, 60), (0, 110)])
    b += tufts(183, 760, 890, 30, "#5a6a30")
    return b


def p18b():
    b = vgrad(0, 0, W, 520, "#7a8a8a", "#b8c0b0", "#d8d4b8") + glow(300, 120, 300, "#fff4d0", .3)
    b += "".join(fir(x, 470 + (i % 3) * 8, h, "#3a4a40", "#445648") for i, (x, h) in enumerate(zip(range(-40, 1700, 70), [260, 300, 240, 320, 280, 250, 310, 270, 290, 230, 300, 260, 320, 280, 250, 300, 270, 290, 240, 310, 280, 260, 300, 270, 290])))
    b += vgrad(0, 460, W, 440, "#6a7a4a", "#3a4a2a")
    # marsh pools
    b += "".join(ell(x, y, rx, ry, "#8a9aa0", op(.7)) + tufts(190 + x, y - 10, y + 8, 4, "#2a3a20", W) for x, y, rx, ry in ((200, 560, 160, 18), (1450, 590, 130, 16), (720, 540, 90, 10)))
    # the farmstead
    b += g(rect(-180, -150, 360, 150, "#7a5a3a") + "".join(line(-180, -150 + k * 22, 180, -150 + k * 22, "#5a3e26", 3) for k in range(7)) + path("M-210 -146 L0 -260 L210 -146 Z", "#5a4a3a")
           + rect(-120, -110, 50, 50, "#3a2a20") + rect(60, -110, 50, 50, "#3a2a20") + rect(-20, -90, 50, 90, "#3a2418"), 1080, 560, 1.0)
    b += "".join(rect(x, 520, 8, 60, "#5a4a3a") for x in range(700, 1500, 40)) + line(700, 540, 1500, 540, "#5a4a3a", 5)
    # the bee-garden in front
    b += "".join(log_hive(x, y, s) for x, y, s in ((330, 640, .7), (440, 650, .75), (560, 640, .7), (240, 700, .9), (380, 720, .95)))
    b += "".join(skep(x, y, s) for x, y, s in ((520, 720, .9), (640, 700, .8)))
    b += bees(185, 200, 700, 470, 700, 26, .9)
    # the calash, the prince inside, Grusha led off by three strapping girls in red skirts
    b += prince(1215, 836, 1.05, -1, sit=True, arm=[(20, 60), (10, 100)])
    b += carriage(1170, 870, 1.25, 1, body="#2a2a3a") + horse(1450, 870, .9, 1, "#4a2c1c")
    for k, x in enumerate((780, 1000)):
        b += woman(x, 870, 1.3, 1 if k == 1 else -1, dress="#b8382a", hair="#8a6030", style="scarf", arm=[(20, 40), (50, 30)], collar="#efe9dc")
    b += grusha(890, 860, 1.3, -1, dress="#3a5aa0", arm=[(30, 30), (70, 10)], tilt=8) + shawl(890, 860, 1.3, -1)
    b += woman(660, 860, 1.25, 1, dress="#b8382a", hair="#6a4020", style="scarf", arm=[(30, 30), (70, 20)])
    return b


def p18c():
    b = vgrad(0, 0, W, 700, "#f6e2b0", "#d8e0b0", "#8aa070") + glow(1200, 180, 520, "#fff2c0", .6)
    b += "".join(path(f"M{1200 - k * 60} 160 L{300 + k * 160} 900 L{360 + k * 160} 900 Z", "#fff6d0", e=op(.10)) for k in range(4))
    b += "".join(tree(x, 560, h, "#3a2a1c", ("#4a6a34", "#5a7a3c", "#3a5a2c"), 186 + i) for i, (x, h) in enumerate(((100, 420), (420, 360), (980, 380), (1480, 440))))
    b += vgrad(0, 540, W, 360, "#6a8a40", "#34481e")
    # the old wild-bee hives in the thicket
    b += "".join(log_hive(x, y, s, "#6a4a30", "#4a5a3a") for x, y, s in ((1120, 700, 1.0), (1250, 690, .85), (1380, 720, 1.1)))
    b += rect(1440, 300, 40, 420, "#3a2a1c") + log_hive(1460, 420, .6, "#6a4a30", "#4a5a3a")
    b += bees(187, 1000, 1550, 330, 680, 40, 1.0)
    # Grusha, worn out, sitting on the ground; the waxen old man bending to her with water and a cucumber with honey
    b += "".join(flowers(189, 0, W, 760, 800, 40, ("#f4e8a0", "#e8a0c0", "#f0f0e8")) for _ in range(1))
    b += "".join(ell(x, 790, rx, 60, c) for x, rx, c in ((140, 160, "#3a5a2a"), (330, 120, "#2e4a24"), (1560, 150, "#3a5a2a"), (1000, 110, "#2e4a24")))
    b += grusha(560, 830, 1.35, 1, sit=True, dress="#3a5aa0", arm=[(40, 30), (80, 0)], arm2=[(20, 60), (60, 70)], tilt=-6) + shawl(560, 830, 1.35, 1, "#9a2a34", sit=True)
    b += man(860, 840, 1.45, -1, coat="#c8a858", trousers="#8a7040", hair="#e8e0b0", style="short", beard=("#e8d890", 60), arm=[(40, 50), (84, 60)], arm2=[(30, 60), (70, 80)], tilt=8)
    b += g(path("M-18 -24 L18 -24 L14 10 L-14 10 Z", "#8a6a40") + ell(0, -24, 18, 5, "#6aa0c0"), 757, 612, 1.1)  # the cup of water
    b += g(f'<g transform="rotate(-20)">' + ell(0, 0, 30, 10, "#4a8a3a") + ell(-6, -4, 20, 4, "#e8b030", op(.9)) + "</g>", 722, 548, 1.0)  # the cucumber and honey
    b += bees(188, 790, 900, 400, 470, 6, .8) + "".join(path(f"M{x} 900 q-6 -40 4 -80 M{x+10} 900 q10 -50 30 -70", "none", "#2a4a1c", 6) for x in range(0, W, 90))
    return b


def p18d():
    b = night_bank(181, moon=(1380, 120), edge=1120, top=660)
    b += glow(760, 480, 400, "#dce4ff", .16)
    # he backs away, making the sign of the cross over her; she on her knees, arms wound round his knees
    b += flyagin_young(880, 830, 1.55, -1, arm=[(56, 40), (108, 56)], arm2=[(-14, 64), (-10, 112)], tilt=6)
    b += grusha(690, 830, 1.15, 1, sit=True, dress="#3a3440", arm=[(50, 60), (124, 110)], arm2=[(40, 70), (116, 124)], tilt=-14)
    return b


PICS = {"17a_grusha_in_the_dark": p17a, "17b_her_hands_in_his": p17b, "17c_tight_dresses": p17c,
        "18a_the_blue_dress": p18a, "18b_the_bee_garden": p18b, "18c_the_old_beekeeper": p18c, "18d_the_last_plea": p18d}

if __name__ == "__main__":
    os.makedirs("art", exist_ok=True)
    for n, f in PICS.items():
        artlib._ids[0] = 0
        open(f"art/{n}.svg", "w").write(svg(f()))
    print(len(PICS), "pictures")
