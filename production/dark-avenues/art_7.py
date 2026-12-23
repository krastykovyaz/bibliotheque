"""Illustrations K=7: XXVIII The Second Coffeepot ... XXXV Revenge."""
from cast import *
import math, re
import artlib
_g0 = artlib.g
def g(inner, x=0, y=0, s=1.0, flip=1, e=""):
    m = re.match(r'transform="(rotate\([^"]*\))"', e)
    if m:
        return f'<g transform="{m.group(1)}">' + _g0(inner, x, y, s, flip) + '</g>'
    return _g0(inner, x, y, s, flip, e)

def clip(inner, x, y, w, h):
    i = artlib._id()
    return f'<defs><clipPath id="{i}"><rect x="{x}" y="{y}" width="{w}" height="{h}"/></clipPath></defs><g clip-path="url(#{i})">{inner}</g>'

# ------------------------------------------------------------------ helpers
def shade(o=.3, col="#000"): return rect(0, 0, W, H, col, 0, op(o))

def beam(pts, col="#fff2c0", o=.18):
    d = "M" + " L".join(f"{x:.0f} {y:.0f}" for x, y in pts) + " Z"
    return path(d, col, e=op(o))

def hy(tall=1.0, sit=False, woman_=False):
    if woman_: return -258 if sit else -290
    return -262 if sit else -302 * tall

def tophat(x, y, s=1.0, flip=1, sit=False, col="#17131a"):
    cx, cy = x + 6 * s * flip, y + hy(sit=sit) * s
    return rect(cx - 24 * s, cy - 82 * s, 48 * s, 56 * s, col, 4) + rect(cx - 36 * s, cy - 30 * s, 72 * s, 8 * s, col, 4) + rect(cx - 24 * s, cy - 40 * s, 48 * s, 7 * s, "#3a3040")

def furcap(x, y, s=1.0, flip=1, sit=False, col="#4a3626"):
    cx, cy = x + 6 * s * flip, y + hy(sit=sit) * s
    return ell(cx, cy - 32 * s, 34 * s, 20 * s, col) + rect(cx - 32 * s, cy - 38 * s, 64 * s, 16 * s, col, 6)

def palm(x, base, h, lean=0, col="#2f5a38", col2="#3f7040", seed=1, tr="#6a5238"):
    r = R(seed)
    tx, ty = x + lean, base - h
    b = path(f"M{x-12} {base} Q{x+lean*.2:.0f} {base-h*.5:.0f} {tx-5:.0f} {ty} L{tx+5:.0f} {ty} Q{x+lean*.2+16:.0f} {base-h*.5:.0f} {x+12} {base} Z", tr)
    for k in range(0, int(h / 18)):
        yy = base - k * 18
        b += line(x + lean * (k * 18 / h) ** 1.4 - 11, yy, x + lean * (k * 18 / h) ** 1.4 + 11, yy - 4, "#00000030", 3)
    for i in range(10):
        a = math.radians(-170 + i * 20 + r.uniform(-6, 6))
        L = r.uniform(.5, .75) * h * .62 + 60
        ex, ey = tx + math.cos(a) * L, ty + math.sin(a) * L * .55 + (L * .5 if abs(math.cos(a)) > .5 else 0)
        mx, my = tx + math.cos(a) * L * .55, ty + math.sin(a) * L * .7 - 30
        c = col if i % 2 else col2
        b += path(f"M{tx:.0f} {ty:.0f} Q{mx:.0f} {my-14:.0f} {ex:.0f} {ey:.0f} Q{mx:.0f} {my+16:.0f} {tx:.0f} {ty+6:.0f} Z", c)
    b += circ(tx, ty + 8, 12, "#4a3a28") + circ(tx + 14, ty + 14, 9, "#4a3a28")
    return b

def spruce(x, base, h, col="#14201c", snow=None, w=None):
    w = w or h * .34
    b = rect(x - 6, base - h * .15, 12, h * .15, "#1a1410")
    n = 7
    for i in range(n):
        yt = base - h + i * h * .13
        yb = yt + h * .24
        ww = w * (.25 + .75 * (i + 1) / n)
        b += path(f"M{x} {yt:.0f} L{x+ww:.0f} {yb:.0f} Q{x} {yb-12:.0f} {x-ww:.0f} {yb:.0f} Z", col)
        if snow:
            b += path(f"M{x} {yt:.0f} L{x+ww*.55:.0f} {yt+(yb-yt)*.5:.0f} Q{x} {yt+(yb-yt)*.38:.0f} {x-ww*.55:.0f} {yt+(yb-yt)*.5:.0f} Z", snow, e=op(.8))
    return b

def elk(x, y, s=1.0, flip=1, col="#3a2c24"):
    b = ""
    for a, dy in ((-86, 0), (-58, 6), (56, 6), (84, 0)):
        b += path(f"M{a} -150 L{a+(4 if a>0 else -4)} -80 L{a} -4", "none", col, 18) + ell(a, -3, 11, 5, "#0e0a08")
    b += "<g transform=\"translate(0 104)\">" + ell(0, -262, 108, 50, col) + path("M-100 -250 Q-120 -240 -118 -214 L-104 -214 Z", col) + ell(66, -300, 54, 34, col) + ell(-4, -226, 90, 18, "#5a4a3c", op(.6))
    b += path("M96 -310 Q150 -350 200 -340 L204 -290 Q150 -270 112 -266 Z", col) + path("M180 -346 Q262 -336 282 -290 Q290 -264 266 -260 Q226 -262 190 -296 Z", col) + ell(278, -272, 24, 20, "#2a1f1a") + path("M214 -300 Q222 -250 212 -236 Q206 -254 204 -296 Z", col)
    b += path("M186 -350 L176 -380 L204 -360 Z", col) + circ(228, -318, 3.2, "#e8d8a0")
    for dx, c, sc in ((0, "#5a4a3c", .94), (-18, "#3e3028", 1.0)):
        pal = f"M{206+dx} -356 Q{180+dx} -390 {148+dx} -386 L{126+dx} -424 L{156+dx} -416 L{142+dx} -458 L{172+dx} -438 L{170+dx} -484 L{196+dx} -444 L{214+dx} -476 L{224+dx} -436 L{256+dx} -450 L{244+dx} -406 L{266+dx} -398 L{238+dx} -370 L{224+dx} -352 Z"
        b += path(pal, c)
    b += ell(232, -290, 46, 28, col) + "</g>"
    return g(b, x, y, s, flip)

def owl(x, y, s=1.0, flip=1):
    b = ell(0, -50, 34, 54, "#8a6a40") + ell(0, -40, 22, 40, "#b89868") + "".join(path(f"M{-12+k*8} {-60+r*14} l0 8", "none", "#5a4026", 3) for r in range(3) for k in range(4))
    b += circ(0, -110, 36, "#8a6a40") + path("M-26 -128 L-34 -164 L-10 -138 Z M26 -128 L34 -164 L10 -138 Z", "#6a4a2a") + ell(0, -106, 28, 26, "#c8b080")
    b += circ(-13, -108, 11, "#e8a820") + circ(13, -108, 11, "#e8a820") + circ(-13, -108, 5, INK) + circ(13, -108, 5, INK) + path("M0 -102 l-4 12 l8 0 Z", "#4a3a2a")
    b += path("M-26 0 L-26 -10 M26 0 L26 -10", "none", "#3a2a1a", 5)
    return g(b, x, y, s, flip)

def sea(y0, y1, c1, c2, seed=1, spark="#ffffff", n=70, so=.5, sw=(20, 70)):
    r = R(seed)
    b = vgrad(0, y0, W, y1 - y0, c1, c2)
    for _ in range(n):
        x, y = r.uniform(0, W), r.uniform(y0 + 4, y1)
        wd = r.uniform(*sw) * (.4 + (y - y0) / (y1 - y0))
        b += line(x, y, x + wd, y, spark, 2.4, op(f"{r.uniform(.15, so):.2f}"))
    return b

def servant(x, y, s=1.0, flip=1):
    b = path("M-36 -170 C-44 -110 -50 -50 -48 0 L48 0 C46 -50 40 -110 34 -170 Z", "#efeadc") + path("M-30 -170 C-10 -186 20 -186 36 -170 L38 -150 L-34 -150 Z", "#f6f2e6")
    b += limb("M-30 -168 L-44 -100 L-40 -60", "#f6f2e6", 18) + limb("M32 -168 L44 -100 L40 -60", "#f6f2e6", 18) + circ(-40, -56, 9, "#6a4430") + circ(40, -56, 9, "#6a4430")
    b += rect(-8, -204, 16, 26, "#5a3824") + ell(0, -226, 22, 28, "#5a3824") + path("M-22 -232 C-24 -258 20 -262 22 -232 C14 -240 -10 -240 -22 -232 Z", "#14100e") + circ(2, -262, 12, "#14100e")
    b += ell(-22, -4, 16, 7, "#3a2a20") + ell(22, -4, 16, 7, "#3a2a20")
    return g(b, x, y, s, flip)

def ground_shadow(x, y, rx, o=.35): return ell(x, y, rx, rx * .09, "#000", op(o))

def hand_up(x, y, s=1.0, col=SKIN, cuff="#2a2430", flip=1):
    """a raised hand in blessing, wrist at (0,0), fingers up"""
    b = path("M-16 40 L-14 0 L14 0 L16 40 Z", cuff) + path("M-14 2 C-22 -20 -20 -40 -12 -44 L-6 -70 L0 -44 L8 -76 L14 -44 L20 -66 L22 -36 C28 -20 22 -6 14 2 Z", col)
    b += path("M-14 -4 C-30 -14 -34 -28 -24 -34 C-18 -26 -14 -18 -10 -12 Z", col)
    return g(b, x, y, s, flip)

# ------------------------------------------------------------------ XXVIII The Second Coffeepot
def studio_znamenka():
    b = rect(0, 0, W, 640, "#d9ccb0") + rect(0, 560, W, 90, "#c4b496") + vgrad(0, 640, W, 260, "#a07c52", "#5a3e28")
    b += "".join(line(0, 640 + k * 28, W, 640 + k * 28 + k * 6, "#00000030", 2) for k in range(1, 9)) + "".join(line(x, 640, 800 + (x - 800) * 1.9, H, "#00000028", 2) for x in range(-200, 1800, 160))
    # big north window
    b += rect(1010, 70, 480, 440, "#3a2a20", 6) + vgrad(1024, 84, 452, 412, "#cfe0ee", "#f4eedc") + "".join(line(1024 + 113 * k, 84, 1024 + 113 * k, 496, "#3a2a20", 8) for k in range(1, 4)) + line(1024, 290, 1476, 290, "#3a2a20", 8)
    b += rect(1000, 508, 500, 18, "#4a342a") + beam([(1030, 500), (1480, 500), (1000, 900), (380, 900)], "#fff4cc", .28)
    # canvases on the wall
    b += rect(90, 120, 260, 330, "#3a2a20", 4) + vgrad(100, 130, 240, 310, "#9ab08a", "#4a6a48") + path("M100 330 Q200 290 340 360 L340 440 L100 440 Z", "#6a8a60") + rect(380, 220, 190, 240, "#3a2a20", 4) + vgrad(388, 228, 174, 224, "#d8b890", "#9a6a4a") + circ(470, 330, 40, "#c8a078", e=op(.6))
    b += rect(620, 150, 150, 120, "#3a2a20", 4) + vgrad(628, 158, 134, 104, "#8a9aaa", "#c8c0a8")
    # easel with canvas
    b += line(560, 700, 640, 300, "#5a3a22", 14) + line(760, 700, 700, 300, "#5a3a22", 14) + line(660, 720, 668, 300, "#5a3a22", 12) + rect(520, 580, 280, 14, "#6a4a2a", 3)
    b += rect(540, 250, 250, 330, "#3a2a20", 4) + vgrad(550, 260, 230, 310, "#7a9a6a", "#2e4a34")
    b += path("M550 400 Q640 370 700 440 Q740 480 780 470 L780 570 L550 570 Z", "#4a7a6a") + path("M580 520 Q660 440 760 520", "none", "#b8d4d0", 10, op(.8))
    b += clip("".join(ell(560 + k * 46, 300 + (k % 3) * 20, 40, 30, ["#3a5a38", "#4a6a3a", "#2e4a30"][k % 3]) for k in range(6)), 550, 260, 230, 140)
    b += ell(660, 470, 18, 10, "#e8c8a8") + path("M648 470 C646 440 674 440 672 470 Z", "#e8c8a8") + ell(656, 436, 9, 10, "#3a2a20")
    # dais
    b += rect(850, 700, 430, 40, "#8a6240") + path("M850 700 L1280 700 L1230 664 L900 664 Z", "#a07a52") + rect(850, 740, 430, 14, "#5a3c28")
    # straw mats
    b += path("M300 800 L760 780 L860 880 L240 900 Z", "#c8a860") + "".join(line(300 + k * 30, 800 - k * 2, 250 + k * 36, 895, "#a88840", 2) for k in range(16))
    # woman from behind in a wrap
    b += woman(1070, 664, 1.5, 1, dress="#e8d8c0", hair="#e8b84a", style="back", arm=[(4, 56), (-20, 96)], collar="#f6eedc") + ground_shadow(1060, 668, 100, .3)
    # coffeepot and gas ring on a table
    b += rect(110, 560, 250, 20, "#4a3626", 3) + rect(130, 580, 14, 160, "#4a3626") + rect(326, 580, 14, 160, "#4a3626") + rect(160, 540, 110, 22, "#2a2a2e", 4) + rect(170, 530, 90, 12, "#3a3a40", 3)
    b += path("M175 530 L186 460 L252 460 L262 530 Z", "#8a8a92") + rect(182, 450, 76, 12, "#a0a0a8", 3) + circ(220, 442, 8, "#2a2a2e") + path("M262 480 Q300 470 316 440", "none", "#8a8a92", 10) + path("M180 486 Q130 480 120 450", "none", "#8a8a92", 8) + path("M176 456 L260 456", "none", "#2a2a2e", 3)
    b += path("M210 420 Q198 390 218 366 Q232 344 216 322", "none", "#fff", 10, op(.3)) + glow(220, 548, 70, "#6aa8ff", .35)
    b += rect(300, 540, 40, 40, "#c8b08a", 4) + ell(60, 700, 70, 18, "#00000030")
    b += glow(1250, 300, 700, "#fff4d0", .25)
    return b

def cabmen_tavern():
    b = vgrad(0, 0, W, 640, "#3a2a22", "#4e3a2c") + "".join(rect(0, y, W, 4, "#00000040") for y in range(40, 640, 70))
    b += rect(0, 0, W, 60, "#2a1c16") + rect(380, 0, 40, 640, "#2a1c16") + rect(1200, 0, 36, 640, "#2a1c16")
    b += vgrad(0, 640, W, 260, "#4a3424", "#1e140e") + "".join(line(0, 640 + k * 40, W, 640 + k * 40, "#00000030", 2) for k in range(1, 7))
    # frosty window with dawn
    b += rect(760, 110, 340, 300, "#241a14", 6) + vgrad(772, 122, 316, 276, "#4a6a9a", "#e8c0a0") + line(930, 122, 930, 398, "#241a14", 8) + line(772, 260, 1088, 260, "#241a14", 8) + "".join(path(f"M{780+k*40} 398 q10 -30 20 -50", "none", "#dfe8f4", 3, op(.4)) for k in range(7))
    # doorway left with dawn blue
    b += rect(60, 170, 280, 470, "#241a14") + vgrad(76, 186, 248, 454, "#5a7ab0", "#b8c0d4") + path("M76 560 Q200 520 324 570 L324 640 L76 640 Z", "#e4eaf4") + beam([(76, 640), (324, 640), (560, 880), (-120, 880)], "#aac4ee", .22)
    # counter
    b += rect(700, 560, 840, 40, "#6a4a2c", 4) + rect(700, 600, 840, 130, "#3a2616") + "".join(rect(720 + k * 100, 614, 80, 100, "#2e1e12", 3) for k in range(8))
    b += samovar(1200, 560, 1.7) + "".join(path(f"M{1200+dx} 220 q-30 -50 10 -100 q30 -40 -10 -90", "none", "#fff", 22, op(.18)) for dx in (-10, 30))
    b += "".join(cup(1000 + k * 60, 560, .8) for k in range(3)) + plate(1420, 556, "#c89048", .8)
    # shelf with bottles
    b += rect(1260, 330, 280, 10, "#2a1c16") + "".join(rect(1275 + k * 36, 276, 22, 54, ["#3a6a4a", "#7a3a2a", "#3a4a7a"][k % 3], 4) for k in range(7))
    # lamp
    b += glow(560, 180, 340, "#ffc060", .5) + line(560, 0, 560, 140, "#1a1210", 4) + path("M530 170 L590 170 L604 140 L516 140 Z", "#c8903a") + ell(560, 172, 24, 8, "#ffe08a")
    # waiter behind counter
    b += man(1020, 700, 1.25, -1, coat="#f0ebe0", trousers="#2a2630", hair="#2a1c16", style="short", moust="#2a1c16", shirt="#f0ebe0", arm=[(10, 60), (-6, 100)], apron=True)
    # girl with samovar
    b += woman(620, 890, 1.45, -1, dress="#8a6a5a", hair="#6a4028", style="scarf", arm=[(30, 54), (62, 56)], arm2=[(26, 60), (54, 74)], collar="#d8cfc0")
    b += path("M560 620 L650 620 L644 580 L566 580 Z", "#e8e3d6", e=op(0)) + samovar(500, 716, .85) + g(rect(-40, -20, 80, 18, "#6a4a2c", 3), 500, 730)
    # men in doorway
    b += man(220, 640, 1.2, 1, coat="#6a5038", trousers="#2a2228", hair="#2a1c16", moust="#2a1c16", arm=[(-10, 60), (10, 100)], tilt=-10, wide=1.3) + tophat(220, 640, 1.2, 1)
    b += man(300, 640, 1.2, -1, coat="#3a3028", trousers="#2a2228", hair="#6a3a1e", beard=("#6a3a1e", 40), arm=[(0, 60), (-20, 100)], tilt=8, wide=1.3) + furcap(300, 640, 1.2, -1)
    b += shade(.12, "#2a1030")
    return b

# ------------------------------------------------------------------ XXIX Iron Wool
def northern_forest():
    b = vgrad(0, 0, W, 520, "#8a949c", "#e4e4dc") + hill(470, "#9aa0a0", 291, 10)
    b += sea(430, 540, "#b4b8b8", "#8a9498", 291, "#f0f2f0", 24, .4)
    b += "".join(ell(x, 450, 420, 34, "#eceae4", op(.55)) for x in (300, 800, 1400))
    b += vgrad(0, 520, W, 380, "#6a6858", "#2a2a24") + path("M0 580 Q400 540 800 580 T1600 560 L1600 900 L0 900 Z", "#d6d8d2", e=op(.55))
    b += "".join(spruce(x, 600 + (k % 3) * 8, 260 + (k * 37) % 100, "#2a3a36", "#e8ecec", 80) for k, x in enumerate(range(380, 1300, 140)))
    b += rect(0, 300, W, 330, "#e4e4dc", 0, op(.4))
    b += vgrad(0, 700, W, 200, "#4a4a3a", "#14140e") + path("M0 740 Q500 700 1000 750 T1600 720 L1600 900 L0 900 Z", "#d6d8d4", e=op(.5)) + tufts(292, 740, 890, 40, "#6a6a4a")
    b += elk(1000, 790, 1.4, -1) + ground_shadow(990, 794, 230, .4)
    for k, x in enumerate((90, 250, 1420, 1540)):
        b += path(f"M{x-24} 900 L{x-14} 60 L{x+16} 60 L{x+28} 900 Z", "#120e0c") + "".join(path(f"M{x} {200+j*80} L{x+(130 if j%2 else -140)} {250+j*80} L{x} {228+j*80} Z", "#0e0b0a") for j in range(8))
    b += path("M180 250 L560 290 L566 306 L180 270 Z", "#120e0c") + path("M340 270 L370 220 L382 224 L360 280 Z", "#120e0c") + owl(400, 286, 1.0, 1)
    b += snowfall(293, 70, .8, 0, W, 0, 760) + shade(.1, "#101830")
    return b

def bedchamber_icons():
    b = rect(0, 0, W, 700, "#4a2e1e") + "".join(rect(0, y, W, 5, "#2a180e") + rect(0, y + 5, W, 3, "#6a4430", 0, op(.4)) for y in range(0, 700, 62))
    b += vgrad(0, 700, W, 200, "#3a2416", "#140a06") + "".join(line(0, 700 + k * 36, W, 700 + k * 36, "#00000040", 2) for k in range(1, 6))
    # open door right
    b += rect(1160, 100, 340, 640, "#1a0e08") + vgrad(1180, 120, 300, 620, "#0e1830", "#2a3c64")
    b += "".join(circ(1200 + (k * 71) % 270, 140 + (k * 53) % 240, 2, "#f4efd8", op(.8)) for k in range(14))
    b += "".join(spruce(1200 + k * 90, 560, 330 - (k % 2) * 60, "#0c1420", "#b8c4d8", 70) for k in range(4)) + path("M1180 600 Q1330 560 1480 610 L1480 740 L1180 740 Z", "#aab8d0") + rect(1140, 740, 380, 6, "#0a0604")
    b += path("M1160 100 L1060 130 L1060 760 L1160 740 Z", "#3a2214") + circ(1100, 440, 8, "#c8a040") + beam([(1180, 740), (1480, 740), (1500, 900), (700, 900)], "#9ab0e0", .18)
    # icon corner
    b += rect(70, 70, 460, 14, "#2a180e") + rect(80, 84, 440, 170, "#3a2216") + "".join(rect(100 + k * 104, 98 + (k % 2) * 8, 84, 130, "#a8802a", 3) + ell(142 + k * 104, 140 + (k % 2) * 8, 20, 22, "#e0b890") + rect(116 + k * 104, 166 + (k % 2) * 8, 52, 56, ["#6e2a2c", "#3a4a6a", "#6e2a2c", "#2a5a4a"][k], 3) for k in range(4))
    b += rect(40, 250, 530, 8, "#6a4a2a") + "".join(line(x, 258, x, 300, "#2a180e", 3) for x in (180, 440))
    b += glow(180, 330, 300, "#ff2a10", .55) + glow(440, 330, 300, "#ff2a10", .55) + "".join(ell(x, 316, 14, 18, "#a02a1a") + path(f"M{x} 286 C{x+7} 302 {x+4} 308 {x} 310 C{x-4} 308 {x-6} 300 {x} 286 Z", "#ffb040") for x in (180, 440))
    b += rect(60, 70, 480, 230, "#ff2a10", 0, op(.1))
    # embroidered towels
    b += rect(30, 90, 36, 230, "#e8e0d0", 3) + "".join(rect(30, 110 + k * 36, 36, 8, "#b02a2a") for k in range(5))
    # bed
    b += stove(150, 720, 1.5, False) + rect(30, 540, 250, 24, "#6a4a2a") + ell(780, 880, 420, 34, "#00000050") + bed(780, 870, 2.1, "#fbf6ea", "#fbf6ea") + ell(620, 640, 90, 30, "#fbf6e8") + ell(760, 630, 80, 28, "#f2ecdc") + rect(580, 628, 80, 10, "#c02a2a", 3, op(.8)) + path("M900 700 L1100 700", "none", "#c02a2a", 6, op(.8)) + path("M900 716 L1100 716", "none", "#2a2a2a", 3, op(.6))
    b += rect(420, 640, 24, 14, "#c0a070") + beam([(1170, 740), (1480, 740), (1250, 900), (700, 900)], "#9ab0e0", .16)
    b += shade(.06, "#100810")
    return b

# ------------------------------------------------------------------ XXX Cold Autumn
def summer_estate():
    b = vgrad(0, 0, W, 560, "#9cc8e8", "#f6ecd0") + "".join(ell(300 + k * 380, 120 + (k % 2) * 40, 200, 40, "#fff", op(.7)) for k in range(4))
    b += vgrad(0, 520, W, 380, "#6a9a48", "#3a5a2c") + hill(540, "#5a8a3c", 301, 14)
    for k, x in enumerate((140, 420, 700, 980, 1280, 1520)):
        b += rect(x - 14, 300, 28, 260, "#3a2a1c") + "".join(ell(x + math.sin(j * 1.7) * 60, 280 - j * 22, 90 - j * 4, 70, ["#3a6a30", "#4a7e3a", "#2e5a28"][j % 3]) for j in range(7)) + ell(x, 574, 90, 14, "#00000030")
    b += beam([(150, 0), (330, 0), (900, 880), (560, 880)], "#fffbd0", .15)
    # veranda
    b += rect(0, 0, W, 130, "#e8dfc8") + rect(0, 120, W, 24, "#cfc4a8") + "".join(rect(x, 140, 56, 520, "#efe8d6") + rect(x - 8, 140, 72, 14, "#d8cfb8") for x in (40, 1020, 1500))
    b += vgrad(0, 660, W, 240, "#a88a60", "#5a4028") + "".join(line(0, 660 + k * 36, W, 660 + k * 36, "#00000030", 2) for k in range(1, 7))
    b += rect(1060, 300, 440, 360, "#2a2018") + vgrad(1074, 314, 412, 346, "#4a3a2e", "#1e1610") + rect(1090, 330, 150, 330, "#cfc4a8", 0, op(.15))
    # table
    b += table(480, 610, 560, 200, "#f2ece0") + samovar(380, 614, 1.35) + "".join(cup(520 + k * 70, 618, .95) for k in range(3)) + plate(640, 602, "#c89048", .8)
    b += path("M560 640 L700 628 L730 668 L590 684 Z", "#e8e6e0") + "".join(line(584 + k * 6, 646 + k * 7, 704 + k * 6, 636 + k * 7, "#6a6a66", 2) for k in range(4)) + path("M540 680 L520 760 M700 680 L720 760", "none", "#3a2a1c", 8, op(0))
    b += chair(300, 800, 1.3, "#5a3a24") + chair(740, 810, 1.3, "#5a3a24", -1)
    b += man(1250, 660, 1.5, -1, coat="#e4dccb", trousers="#d4cdbc", hair="#cfc9c0", style="short", moust="#cfc9c0", beard=("#cfc9c0", 30), shirt="#fff", arm=[(-10, 60), (-18, 104)], arm2=[(-8, 60), (6, 104)]) + glow(1180, 400, 160, "#fff0c0", .2)
    b += shade(.06, "#ffe8a0")
    return b

def dining_room_lamp():
    b = wall("#4a3626", "#3e2c1e", "#2a1810", 640)
    b += rect(0, 540, W, 110, "#2a1a10") + rect(0, 560, W, 8, "#6a4a30", 0, op(.5))
    # balcony door with misted panes
    b += rect(1180, 90, 300, 580, "#1c120c") + vgrad(1196, 106, 268, 548, "#2e3a50", "#506078") + "".join(line(1196 + 134 * k, 106, 1196 + 134 * k, 654, "#1c120c", 8) for k in (1,)) + "".join(line(1196, 106 + 137 * k, 1464, 106 + 137 * k, "#1c120c", 8) for k in (1, 2, 3))
    b += "".join(path(f"M{1210+(k*53)%240} {120+(k*97)%500} q4 30 0 56", "none", "#c8d4e8", 3, op(.45)) for k in range(14)) + circ(1330, 230, 3, "#fff", op(.7)) + circ(1290, 330, 2.4, "#fff", op(.6)) + circ(1400, 420, 2.4, "#fff", op(.6))
    # sideboard far wall + clock
    b += rect(260, 380, 540, 200, "#2e1c12", 4) + rect(280, 300, 500, 90, "#3a2418", 4) + circ(540, 340, 38, "#e8e0cc") + line(540, 340, 540, 312, INK, 3) + line(540, 340, 556, 346, INK, 3)
    b += frame(880, 160, 200, 150, "#4a4a5a")
    b += glow(800, 330, 800, "#ffb050", .38)
    # table
    b += table(780, 640, 900, 230, "#ece3d0") + "".join(rect(540 + k * 70, 650 + (k % 2) * 6, 28, 40, "#f6f0e2", 3, f'transform="rotate({(k*7)%12-6} {554+k*70} 670)"') + circ(554 + k * 70, 668, 5, "#b02a2a" if k % 2 else INK) for k in range(7))
    b += "".join(rect(560 + k * 70, 706 + (k % 3) * 4, 26, 36, "#f6f0e2", 3) + circ(573 + k * 70, 724, 5, "#b02a2a" if k % 3 else INK) for k in range(6))
    b += rect(1070, 640, 40, 50, "#cfd6e4", 3)
    # hanging lamp
    b += line(800, 0, 800, 180, "#1a1210", 5) + glow(800, 280, 560, "#ffc060", .6) + path("M730 250 L870 250 L910 190 L690 190 Z", "#d8a040") + ell(800, 252, 70, 10, "#fff0b0") + rect(792, 170, 16, 24, "#8a6a30")
    # pacing figure
    b += man(380, 560, 1.0, -1, coat="#26303a", trousers="#1e2630", hair="#2a1c16", arm=[(0, 70), (4, 110)], arm2=[(-10, 70), (-30, 100)]) + ground_shadow(380, 564, 70, .3)
    # girl seated back, foreground left
    b += woman(210, 900, 1.9, 1, dress="#3a3a5a", hair="#4a2a1a", style="back", sit=True, arm=[(70, 40), (170, 28)], seat="#2a1a10") + ell(300, 820, 120, 22, "#00000040", op(0))
    b += shade(.2, "#120808")
    return b

def departure_morning():
    b = vgrad(0, 0, W, 560, "#a8d0ec", "#fbefd8") + glow(1180, 380, 500, "#fff2c0", .55)
    b += hill(480, "#c8d4d8", 302, 10)
    b += "".join(tree(x, 540, h, trunk="#3a2c28", leaf=("#d8c070", "#c89a40", "#b8782c"), seed=303 + k) for k, (x, h) in enumerate(((120, 400), (360, 340), (1480, 420), (1280, 320))))
    b += vgrad(0, 520, W, 380, "#e4eee8", "#a8bcc0") + tufts(304, 560, 700, 90, "#8a9a7a")
    b += path("M900 640 Q1300 600 1700 640 L1700 700 Q1300 660 900 700 Z", "#b8a888", e=op(.6))
    # carriage with two horses
    b += horse(1080, 640, .62, -1, "#3a2a22") + horse(960, 650, .62, -1, "#2a1e1a")
    b += rect(1180, 510, 200, 80, "#2a2030", 14) + path("M1170 510 Q1280 450 1390 510 Z", "#1a141c") + circ(1220, 612, 36, "#2a1a14") + circ(1340, 612, 36, "#2a1a14") + circ(1220, 612, 36, "none", 'stroke="#8a6a30" stroke-width="5"') + circ(1340, 612, 36, "none", 'stroke="#8a6a30" stroke-width="5"')
    b += ell(1200, 660, 220, 14, "#4a5a60", op(.3)) + path("M1000 640 Q700 700 520 860", "none", "#4a4030", 6, op(.4))
    # distant officer in greatcoat
    b += man(1010, 700, .6, -1, coat="#6a6a62", trousers="#3a3a3a", hair="#3a2a1c", arm=[(0, 70), (0, 110)], arm2=[(0, 70), (0, 110)]) + rect(990, 580, 40, 18, "#3a4a5a", 4) + ell(1030, 704, 30, 5, "#00000030")
    b += path("M860 700 L1010 700", "none", "#fff", 1)
    # steps and porch foreground
    b += rect(0, 700, 760, 200, "#cdc6b6") + "".join(rect(0, 700 + k * 56, 780 - k * 20, 10, "#efe9da") + rect(0, 710 + k * 56, 780 - k * 20, 46, "#b8b0a0") for k in range(4))
    b += rect(40, 0, 70, 700, "#efe8d6") + rect(24, 0, 102, 24, "#d8cfb8") + rect(24, 660, 102, 40, "#d8cfb8") + shade(0)
    b += rect(0, 0, 150, 700, "#cfc7b2", 0, op(.25))
    # women from behind raising hands
    b += woman(360, 760, 1.65, 1, dress="#4a3a58", hair="#8a5a3a", style="back", arm=[(20, -30), (46, -96)], arm2=[(8, 30), (4, 70)], collar="#8a8aa0") + hand_up(0, 0, 0, "none") if False else ""
    b += woman(370, 790, 1.7, 1, dress="#3e3a58", hair="#8a5a3a", style="back", arm=[(24, -30), (50, -92)], arm2=[(8, 50), (6, 90)]) + woman(540, 760, 1.8, 1, dress="#2a2a34", hair="#b8b4ac", style="back", arm=[(24, -28), (52, -86)], arm2=[(8, 50), (6, 90)])
    b += ell(460, 808, 200, 16, "#00000030") + "".join(ell(1010 + k * 36, 650 - k * 6, 26 - k * 3, 8, "#fff", op(.35)) for k in range(3))
    b += shade(.05, "#ffe8c0")
    return b

def nice_window():
    b = rect(0, 0, W, H, "#2a2430") + rect(0, 640, W, 260, "#1e1620") + "".join(line(0, 640 + k * 45, W, 640 + k * 45, "#00000040", 2) for k in range(1, 6))
    # window with sea
    b += rect(500, 70, 600, 600, "#14101a", 6) + vgrad(520, 90, 560, 560, "#2a3a6a", "#e89a6a", "#f6c890")
    b = b.replace("", "")
    b += rect(520, 360, 560, 290, "#1a2a50") + sea(400, 650, "#26386a", "#0e1a3a", 305, "#f6d890", 40, .5, (10, 40))
    b += path("M520 500 Q700 470 880 500 T1080 480 L1080 560 Q820 600 520 560 Z", "#141c34") + "".join(circ(540 + k * 40, 520 - 14 * math.sin(k * .45) + (k % 2) * 2, 4, "#ffd870") + glow(540 + k * 40, 520 - 14 * math.sin(k * .45), 22, "#ffd870", .7) for k in range(14))
    b += "".join(line(540 + k * 40, 530 - 14 * math.sin(k * .45), 540 + k * 40, 620, "#ffd870", 3, op(.25)) for k in range(14))
    b += path("M520 400 Q600 360 700 420 Q780 380 860 430 Q960 380 1080 420 L1080 480 L520 480 Z", "#222a4a", e=op(.8)) + palm(570, 480, 170, 30, "#0c1018", "#141a24", 306, "#0c1018")
    b += line(800, 90, 800, 670, "#14101a", 12) + line(520, 340, 1080, 340, "#14101a", 12) + rect(480, 666, 640, 22, "#3a2c34")
    b += path("M420 60 L520 60 L520 700 Q500 600 420 720 Z", "#4a2a3a") + path("M1180 60 L1100 60 L1100 700 Q1120 600 1180 720 Z", "#4a2a3a")
    # old woman from behind
    b += woman(800, 900, 1.9, 1, dress="#17151c", hair="#c8c4bc", style="back", arm=[(10, 50), (-10, 90)], arm2=[(4, 50), (-6, 90)], collar="#2a2630") + path("M730 640 Q800 600 880 640 L900 820 L700 820 Z", "#24222c", e=op(0))
    b += path("M742 540 Q800 500 866 540 L880 760 L740 760 Z", "#1f1c26", e=op(.0))
    # table with icon
    b += rect(1180, 700, 380, 24, "#5a3c28", 4) + rect(1200, 724, 18, 176, "#5a3c28") + rect(1520, 724, 18, 176, "#5a3c28") + rect(1260, 696, 110, 14, "#d8cfc0", 2)
    b += glow(1400, 690, 170, "#ffd070", .35) + rect(1380, 604, 50, 90, "#a8802a", 4) + rect(1388, 612, 34, 70, "#d8b050", 2) + circ(1405, 640, 11, "#7a4a2a") + path("M1405 650 L1405 676", "none", "#7a4a2a", 8)
    b += path("M1405 604 Q1380 560 1420 548 Q1460 540 1440 600", "none", "#6a5638", 3) + path("M1350 704 Q1380 690 1420 702 Q1460 710 1500 700", "none", "#8a7048", 3)
    b += beam([(520, 670), (1080, 670), (1000, 900), (600, 900)], "#f0a860", .1) + shade(.12, "#0a0614")
    return b

# ------------------------------------------------------------------ XXXI The Steamer Saratov
def spring_dusk_room():
    b = rect(0, 0, W, 640, "#4a3a3c") + "".join(rect(x, 0, 12, 640, "#3e2f32", 0, op(.5)) for x in range(20, W, 90)) + rect(0, 560, W, 90, "#00000030") + vgrad(0, 640, W, 260, "#3a2420", "#150c0c")
    # open window to the garden street
    b += rect(560, 70, 560, 520, "#1e1418", 6) + vgrad(574, 84, 532, 492, "#5a5a8a", "#e8a88a", "#f2c8a0") + rect(574, 430, 532, 146, "#5a5a48") + path("M574 470 Q840 440 1106 480 L1106 576 L574 576 Z", "#8a8a86", e=op(.6)) + "".join(line(600 + k * 70, 500 + k % 3 * 6, 640 + k * 70, 500 + k % 3 * 6, "#c8d8f0", 3, op(.4)) for k in range(7))
    for k, x in enumerate((650, 780, 900, 1020)):
        b += path(f"M{x} 480 Q{x-24} 300 {x-6} 120 Q{x} 90 {x+6} 120 Q{x+24} 300 {x} 480 Z", "#26362a") + path(f"M{x} 480 Q{x-14} 300 {x} 140", "none", "#3a5a3a", 6, op(.5))
    b += "".join(circ(700 + k * 60, 160 + (k * 29) % 120, 2, "#fff2c0", op(.7)) for k in range(6))
    b += path("M574 84 L574 576 L700 576 L700 120 Z", "#14101a", e=op(.0)) + path("M520 70 L660 90 L660 420 L520 560 Z", "#e8dcd0", e=op(.9)) + path("M520 70 L560 70 L560 560 L520 560 Z", "#d0c4b8") + path("M1160 70 L1090 100 L1090 400 L1160 540 Z", "#e0d4c8", e=op(.85))
    # kitchen beyond: doorway to left with tin lamp
    b += rect(80, 150, 260, 480, "#14100e") + vgrad(94, 164, 232, 466, "#c88a50", "#6a4426") + glow(210, 330, 230, "#ffb850", .8) + rect(196, 330, 28, 8, "#8a8a8a") + path("M186 330 L234 330 L226 300 L194 300 Z", "#b8b8b8") + path("M210 296 C220 276 216 266 210 260 C204 266 200 276 210 296 Z", "#ffd860") + rect(100, 520, 220, 12, "#3a2418") + circ(150, 495, 22, "#6a6a6e") + circ(260, 490, 18, "#8a5a3a")
    # ottoman by window
    b += g(rect(-200, -90, 400, 90, "#6a3a30", 14) + rect(-210, -150, 420, 70, "#7a4a3a", 16) + "".join(circ(-160 + k * 60, -112, 4, "#c8a050") for k in range(6)) + rect(-200, -20, 400, 22, "#3a2018") + ell(-110, -170, 50, 20, "#c8b090") + ell(110, -170, 40, 16, "#a8483a"), 840, 790)
    # chair with sabre and cap
    b += chair(1360, 780, 1.3, "#4a2a1c") + path("M1300 690 L1420 600 L1432 610 L1316 710 Z", "#3a3438") + rect(1312, 694, 22, 10, "#c8a040", 2) + path("M1280 590 Q1350 540 1400 590 L1394 612 L1290 616 Z", "#3a4a5a") + rect(1284, 606, 112, 12, "#1a1a22", 3) + rect(1330, 574, 14, 12, "#c8a040", 2)
    b += glow(1340, 560, 220, "#ffb060", .12) + beam([(574, 576), (1106, 576), (1300, 900), (300, 900)], "#f2c8a0", .1) + shade(.22, "#1a1030")
    return b

def boudoir():
    b = rect(0, 0, W, 660, "#6a3a46") + "".join(rect(x, 0, 18, 660, "#7e4a56", 0, op(.5)) for x in range(10, W, 100)) + rect(0, 560, W, 100, "#00000030") + vgrad(0, 660, W, 240, "#4a2630", "#1c0e14")
    # oriental rug on wall
    b += rect(980, 90, 420, 300, "#7a2a2a", 4) + rect(1000, 110, 380, 260, "#a8503a", 2) + "".join(path(f"M{1010+k*70} 120 l35 40 l-35 40 l-35 -40 Z", "#e0b868", e=op(.8)) + path(f"M{1010+k*70} 280 l35 40 l-35 40 l-35 -40 Z", "#e0b868", e=op(.8)) for k in range(5))
    b += frame(160, 130, 160, 200, "#3a2a40") + frame(380, 150, 120, 150, "#4a3a50") + path("M620 140 Q700 70 790 140 L790 180 L620 180 Z", "#e8d8c0", e=op(.5))
    # door ajar
    b += rect(1440, 130, 130, 560, "#14080c") + path("M1440 130 L1440 690 L1500 680 L1500 140 Z", "#e8c88a", e=op(.85)) + path("M1500 140 L1570 160 L1570 690 L1500 680 Z", "#3a1a20") + beam([(1440, 690), (1500, 680), (1000, 900), (700, 900)], "#ffe8b0", .12)
    # rug
    b += ell(780, 800, 620, 90, "#5a1e2a") + ell(780, 800, 540, 70, "none", f'stroke="{GOLD}" stroke-width="5" opacity=".5"') + ell(780, 800, 440, 54, "#7a2e3a", op(.6))
    # settee
    b += g(rect(-280, -190, 560, 170, "#3a3a6a", 28) + rect(-310, -150, 70, 150, "#4a4a7a", 24) + rect(240, -150, 70, 150, "#4a4a7a", 24) + rect(-250, -100, 500, 80, "#5a5a8a", 18) + "".join(circ(-230 + k * 70, -190, 6, "#c8a050") for k in range(7)) + rect(-280, -20, 560, 24, "#241830"), 1130, 760)
    # pouffe
    b += ell(380, 760, 90, 20, "#00000040") + path("M300 760 Q296 690 320 680 L440 680 Q464 690 460 760 Z", "#b0485a") + ell(380, 682, 62, 16, "#c8607a") + circ(380, 672, 5, "#e0b868")
    # oriental table
    b += ell(800, 560, 150, 24, "#8a5a2a") + rect(660, 560, 280, 8, "#6a3a1c") + path("M690 568 L720 760 M910 568 L880 760 M800 568 L800 760", "none", "#5a3418", 12) + ell(800, 556, 144, 20, "#a8703a") + "".join(circ(800 + math.cos(k * 1.05) * 100, 556 + math.sin(k * 1.05) * 12, 5, "#e0b868") for k in range(6))
    b += ell(720, 546, 28, 8, "#4a8a7a") + ell(720, 542, 20, 5, "#2a2a2a") + path("M830 538 L1010 480 L1016 488 L836 548 Z", "#d88a28") + rect(1006, 478, 14, 12, "#3a2a1a", 2)
    b += "".join(path(f"M{1020+d} 470 q-26 -50 10 -90 q34 -44 -16 -96", "none", "#f4efe8", 12, op(.18)) for d in (0, 24))
    # lamp with rose shade
    b += lamp(660, 560, 1.15, "#e87a8a") + glow(660, 440, 520, "#ff9aa8", .3)
    # doll in red sarafan
    b += g(rect(-34, -12, 70, 14, "#8a1a24", 4) + path("M-30 -12 L-18 -64 L24 -64 L36 -12 Z", "#b02a34") + circ(2, -84, 18, "#e8d8c0") + path("M-14 -92 Q2 -110 20 -92 L20 -82 L-14 -82 Z", "#6a3a22") + circ(6, -84, 2, INK) + path("M-18 -60 L-46 -50 M24 -60 L56 -48", "none", "#e8d8c0", 8) + rect(-6, -76, 16, 14, "#e8d8c0", 0, op(.0)), 560, 830, 1.6)
    b += shade(.14, "#200818")
    return b

def amber_holder():
    b = vgrad(0, 0, W, H, "#4a2430", "#1c0c14") + glow(1100, 200, 900, "#ff9aa8", .38)
    # lampshade at top right
    b += glow(1150, 220, 420, "#ffc0c0", .55) + path("M1010 280 L1290 280 L1360 120 L940 120 Z", "#f08a98") + ellipse_t(1150, 280, 140, 22, "#ffe0d8") + rect(1060, 100, 180, 24, "#c8a050", 4) + path("M1100 280 L1100 420 M1200 280 L1200 420", "none", "#c8a050", 3, op(0))
    # silk drapes
    b += path("M0 0 L260 0 Q200 300 280 900 L0 900 Z", "#6a2a48") + path("M0 0 L120 0 Q80 350 140 900 L0 900 Z", "#8a3a5a", e=op(.6)) + "".join(path(f"M{40+k*50} 0 Q{20+k*50} 450 {60+k*50} 900", "none", "#a85a78", 4, op(.3)) for k in range(4))
    # table surface with silk
    b += path("M0 700 Q800 640 1600 700 L1600 900 L0 900 Z", "#3a1624") + path("M0 760 Q700 700 1600 780", "none", "#c8607a", 4, op(.3)) + path("M300 900 Q500 760 900 770 Q1300 780 1600 900 Z", "#5a2a40", e=op(.7))
    # man's hand gripping the settee arm (bottom right)
    b += path("M980 900 Q960 640 1120 580 Q1360 540 1600 620 L1600 900 Z", "#3a3a6a") + path("M1000 640 Q1200 560 1600 640", "none", "#6a6aa0", 10, op(.7)) + path("M1040 700 Q1260 620 1600 700", "none", "#24244a", 8, op(.5))
    sk = "#c89878"
    b += path("M1180 880 C1170 790 1200 740 1260 700 C1340 650 1470 640 1520 690 C1540 730 1500 790 1440 840 Z", sk) + "".join(path(f"M{1260+k*64} {690+k*(-4)} C{1250+k*64} 640 {1300+k*64} 628 {1316+k*64} 660 C{1318+k*64} 700 {1304+k*64} 740 {1290+k*64} 760", sk, "#7a5438", 3) + path(f"M{1262+k*64} {660-k*4} q16 -8 28 4", "none", "#a87858", 4, op(.7)) for k in range(4))
    b += path("M1240 850 Q1220 760 1260 720 Q1330 700 1400 760 L1400 880 Z", "#b88868", e=op(.6)) + path("M1200 870 L1180 900 L1560 900 L1440 820 Z", "#2a2234") + rect(1180, 868, 300, 40, "#2a2234", 0, op(.0))
    # woman's pale hand with holder
    pk = "#f0d4c0"
    b += path("M60 900 L170 520 C230 480 300 500 340 520 L300 620 C240 700 200 800 160 900 Z", "#8a3a5a") + path("M150 540 Q250 440 360 520 L330 610 Q230 570 150 600 Z", "#a8486a", e=op(.8))
    b += path("M300 540 C400 500 470 500 540 520 C600 540 610 580 580 600 C540 620 480 600 430 610 L330 620 Z", pk) + "".join(path(f"M{480+k*38} {516+k*8} C{520+k*38} {480+k*8} {560+k*38} {520+k*8} {540+k*38} {566+k*8}", pk, "#c8a088", 2) for k in range(3)) + path("M440 520 C470 470 520 460 556 480 C550 500 510 510 470 530 Z", pk, "#c8a088", 2)
    b += path("M330 530 L320 500 L340 500 Z", "#d82a4a") + path("M560 490 L1040 380 L1048 396 L572 520 Z", "#e0902a") + path("M560 490 L1040 380 L1046 388 L566 502 Z", "#f6c060", e=op(.7)) + rect(1038, 372, 28, 28, "#2a1c14", 6, 'transform="rotate(-14 1050 386)"')
    b += "".join(path(f"M{1050+d} 372 q-40 -80 14 -140 q56 -64 -22 -150 q-20 -30 10 -60", "none", "#f6ecec", 16, op(.2)) for d in (0, -20)) + path("M1056 372 q-50 -60 -10 -120", "none", "#fff", 8, op(.2))
    b += shade(.12, "#180410")
    return b

def ellipse_t(x, y, rx, ry, col): return ell(x, y, rx, ry, col)

def steamer_deck():
    b = vgrad(0, 0, W, 360, "#dff0fa", "#f6fbfc") + sea(300, 560, "#c6e4f4", "#2a6aa8", 311, "#ffffff", 120, .8, (20, 100))
    b += rect(0, 330, W, 6, "#f6fbfc") + glow(1100, 360, 600, "#ffffff", .6)
    # awning
    b += path("M0 0 L1600 0 L1600 150 Q800 210 0 150 Z", "#f1e8d0") + "".join(path(f"M{k*200} 0 Q{k*200+30} 90 {k*200+0} 170", "none", "#d8cdb0", 4) for k in range(9)) + path("M0 150 Q800 210 1600 150 L1600 176 Q800 236 0 176 Z", "#d4c8a8") + "".join(path(f"M{k*114+8} 176 l6 20", "none", "#bfae88", 3) for k in range(14))
    b += rect(100, 160, 14, 520, "#8a6a42") + rect(760, 190, 14, 480, "#8a6a42") + rect(1470, 160, 14, 520, "#8a6a42")
    # rail and steel side
    b += rect(0, 560, W, 20, "#2a3036") + "".join(rect(20 + k * 120, 480, 8, 90, "#e8ecee") for k in range(14)) + line(0, 484, W, 484, "#e8ecee", 7) + line(0, 520, W, 520, "#e8ecee", 4)
    # deck planks
    b += vgrad(0, 580, W, 320, "#d4b684", "#a07a48") + "".join(line(0, 600 + k * 40, W, 600 + k * 40 + k * 4, "#7a5a30", 2, op(.6)) for k in range(8)) + beam([(0, 190), (500, 190), (1100, 900), (300, 900)], "#fff", .1)
    # men: seated and lying
    def conv(x, y, s, flip, pose):
        cc = "#f1ead8"
        if pose == "sit":
            return man(x, y, s, flip, coat="#e4dcc8", trousers=cc, hair="#2a1c16", moust="#2a1c16", sit=True, arm=[(20, 70), (50, 80)], arm2=[(10, 70), (40, 90)], shirt="#f6f0e0") + g(path("M60 -10 q-8 -12 -20 -4", "none", "#3a3a3a", 3) + circ(40, -6, 4, "none", 'stroke="#2a2a2a" stroke-width="3"') + circ(98, -6, 4, "none", 'stroke="#2a2a2a" stroke-width="3"'), x, y, s, flip)
        if pose == "lie":
            return g(ell(0, -22, 90, 22, cc) + ell(-100, -26, 22, 22, "#d29c80") + path("M-120 -30 Q-100 -52 -80 -34 Z", "#3a2a1c") + path("M70 -22 L180 -14 L186 -26 Z", cc) + rect(150, -26, 40, 22, cc) + ell(190, -16, 14, 8, "#3a2a20") + circ(172, -4, 5, "none", 'stroke="#2a2a2a" stroke-width="3"') + path("M170 -2 q14 4 22 -2", "none", "#2a2a2a", 3) + ell(0, 0, 130, 10, "#00000028"), x, y, s, flip)
    b += conv(260, 770, 1.35, 1, "sit") + conv(780, 840, 1.2, -1, "lie") + conv(1200, 760, 1.3, -1, "sit") + conv(480, 700, 1.1, 1, "lie")
    # man at rail from behind
    b += man(1440, 612, 1.45, 1, coat="#e4dcc8", trousers="#f1ead8", hair="#3a2a1c", style="back", arm=[(30, 20), (50, -30)], arm2=[(20, 30), (46, 30)], shirt="#f6f0e0") + rect(1240, 440, 330, 40, "#e8ecee", 0, op(.0))
    b += shade(.0)
    return b

# ------------------------------------------------------------------ XXXII The Raven
def ballroom_base(floor="#8a6a46", col="#e8e0d0"):
    b = vgrad(0, 0, W, 640, "#f0e8d0", "#e0d4b8") + "".join(rect(x, 40, 70, 600, "#fbf6e8") + rect(x - 8, 40, 86, 22, "#d8c8a0") + rect(x - 8, 620, 86, 24, "#d8c8a0") for x in (0, 380, 800, 1220, 1530))
    b += rect(0, 0, W, 50, "#d8c8a0") + "".join(rect(x, 54, 4, 20, "#b89a48") for x in range(0, W, 20))
    b += vgrad(0, 640, W, 260, floor, "#3a2616") + "".join(line(x, 640, 800 + (x - 800) * 2, H, "#00000028", 2) for x in range(-400, 2000, 120)) + "".join(line(0, 640 + k * k * 9, W, 640 + k * k * 9, "#00000022", 2) for k in range(1, 5))
    return b

def chandelier(x, y, s=1.0):
    b = line(0, -400, 0, 0, "#6a5a30", 4) + ell(0, 0, 90, 14, "#c8a040") + "".join(path(f"M{k*18} 4 Q{k*30} 50 {k*14} 100", "none", "#e8d8a0", 2, op(.8)) for k in range(-4, 5)) + "".join(circ(k * 34, -14, 6, "#fff2b8") for k in range(-3, 4)) + circ(0, 60, 24, "#f0f6ff", op(.5))
    return glow(x, y + 30 * s, 220 * s, "#ffe8a0", .6) + g(b, x, y, s)

def charity_kiosk():
    b = ballroom_base()
    b += chandelier(520, 400, 1.2) + chandelier(1180, 420, 1.2)
    # dancers
    cols = ["#c8a0b8", "#a0b8d0", "#d8c098", "#b0c8a8", "#e0a8a0"]
    for k, x in enumerate((1000, 1140, 1270, 1400, 1520)):
        b += woman(x, 700 + (k % 2) * 20, .8, 1, dress=cols[k], hair=["#4a2a1a", "#8a5a2a", "#2a1a14"][k % 3], style="bun", arm=[(30, 40), (50, 20)]) + man(x + 40, 700 + (k % 2) * 20, .8, -1, coat=["#26303a", "#3a3a4a", "#2a2a30"][k % 3], arm=[(-10, 50), (-24, 40)], hair="#3a2a1c")
    b += rect(0, 640, W, 260, "#241408", 0, op(.0))
    # kiosk (cottage with carved gable)
    b += rect(210, 360, 560, 300, "#a8301e", 4) + path("M170 370 L490 160 L810 370 Z", "#6a2a14") + path("M190 366 L490 180 L790 366", "none", "#e8c060", 8) + "".join(path(f"M{230+k*60} 370 l30 -26 l30 26", "none", "#e8c060", 5) for k in range(9)) + path("M440 220 L490 176 L540 220 Z", "#e8c060")
    b += rect(250, 400, 480, 22, "#e8c060", 3) + "".join(path(f"M{262+k*36} 411 l10 -8 l10 8 l-10 8 Z", "#a8301e") for k in range(13))
    b += rect(250, 440, 480, 220, "#d8c8a8") + rect(250, 440, 480, 220, "#6a2a14", 0, op(.25))
    b += woman(440, 690, 1.2, 1, dress="#2a5a4a", hair="#8a5a2a", style="bun", wide=1.5, arm=[(40, 60), (74, 56)], arm2=[(20, 50), (52, 56)], collar="#e8c060")
    b += path("M408 330 L440 286 L472 330 Z", "#d8a830") + path("M398 346 Q440 298 490 346 L492 358 L398 358 Z", "#e8c060") + "".join(circ(412 + k * 14, 354, 3, "#fff") for k in range(6))
    b += rect(240, 560, 500, 26, "#6a3a1e", 4) + rect(240, 586, 500, 74, "#8a2a1a") + "".join(rect(258 + k * 60, 596, 40, 56, "#e8c060", 0, op(.7)) for k in range(8))
    b += "".join(path(f"M{258+k*50} 562 L{262+k*50} 520 Q{272+k*50} 500 {282+k*50} 520 L{286+k*50} 562 Z", "#e8f0f4", e=op(.9)) + circ(272 + k * 50, 500, 3, "#f6e8a0") for k in range(7))
    b += rect(560, 520, 90, 40, "#b8b8b8", 6) + rect(590, 540, 6, 22, "#6a6a6a")
    # the raven man
    b += man(1130, 890, 1.75, -1, coat="#0e0c10", trousers="#0e0c10", hair="#0a0808", style="short", wide=1.45, tall=1.05, arm=[(-4, 76), (-10, 130)], arm2=[(6, 76), (10, 130)], shirt="#d8d4cc", tilt=10) if False else ""
    b += man(840, 890, 1.7, -1, coat="#0e0c10", trousers="#0e0c10", hair="#0a0808", wide=1.5, tall=1.05, arm=[(-10, 76), (-20, 130)], arm2=[(0, 76), (2, 130)], shirt="#d8d4cc", tilt=14) + ground_shadow(850, 892, 130, .4)
    b += path("M800 400 L760 470 Q790 450 820 440 Z", "#0a0808", e=op(.0)) + shade(.04, "#ffd890")
    return b

def cold_dining_room():
    b = vgrad(0, 0, W, 620, "#a8a8a4", "#c8c4b8") + "".join(rect(x, 80, 150, 440, "#e8e8e8") + vgrad(x + 10, 90, 130, 420, "#b8c8d4", "#e0e4e4") + line(x + 75, 90, x + 75, 510, "#8a8a84", 6) + line(x + 10, 250, x + 140, 250, "#8a8a84", 6) for x in (140, 460, 1000, 1320))
    b += rect(0, 0, W, 70, "#8a8a82") + "".join(rect(x, 70, 50, 550, "#d8d6cc") for x in (330, 880, 1200)) + rect(0, 560, W, 60, "#8a8a84")
    b += vgrad(0, 620, W, 280, "#b09a78", "#6a5238") + "".join(rect(x, 640, 150, 250, "#e8f0f4", 0, op(.14)) for x in (140, 460, 1000, 1320)) + "".join(line(x, 620, 800 + (x - 800) * 2.2, H, "#00000024", 2) for x in range(-400, 2000, 140))
    b += chandelier(800, 130, 1.3)
    b += rect(220, 400, 1160, 36, "#f6f2ea", 4) + path("M220 436 L1380 436 L1400 560 L200 560 Z", "#e8e4da") + rect(200, 556, 1200, 14, "#cfcabc") + "".join(plate(300 + k * 140, 410, "#b89868", .45) for k in range(8))
    # people behind table
    b += woman(560, 560, 1.15, 1, dress="#f4f0e8", hair="#e0b458", style="bun", sit=True, arm=[(14, 70), (34, 60)], arm2=[(10, 70), (34, 66)], tilt=8) + child(780, 560, 2.2, -1, col="#3a3040", hair="#14100e", arm=[(10, 70), (30, 80)])
    b += man(1250, 560, 1.4, -1, coat="#14121a", trousers="#14121a", hair="#0e0a0c", beard=("#0e0a0c", 36), wide=1.35, tall=1.0, sit=True, arm=[(-10, 70), (-20, 90)], arm2=[(-4, 70), (-20, 90)], shirt="#d8d4cc")
    b += rect(220, 440, 1160, 130, "#00000000") + ell(800, 880, 600, 20, "#00000028")
    # old manservant foreground
    b += man(260, 900, 1.65, 1, coat="#3a3a46", trousers="#2a2a34", hair="#cfcdca", style="bald", beard=("#cfcdca", 22), wide=.95, arm=[(40, 60), (100, 70)], arm2=[(34, 70), (96, 74)], shirt="#e8e4d8") + circ(364, 706, 11, "#b0aca4") + ell(370, 684, 66, 12, "#e8ecf0") + ell(370, 676, 48, 12, "#b8803a") + ell(344, 668, 18, 10, "#c8a050")
    b += shade(.16, "#101828")
    return b

def samovar_evening():
    b = wall("#6a3a2a", "#5a2e22", "#3a2216", 640) + rect(0, 560, W, 90, "#00000030") + glow(800, 380, 900, "#ffb050", .45)
    b += frame(150, 150, 220, 170, "#4a3a2a") + frame(1230, 130, 200, 190, "#3a3a4a") + door(1030, 220, 130, 420)
    b += rug(800, 840, 650, "#5a2a34")
    # main table w/ samovar
    b += table(700, 620, 520, 200, "#f6efe0") + samovar(640, 626, 1.5) + cup(780, 630, 1.1) + cup(520, 632, 1.0) + plate(850, 614, "#c89048", .7) + path("M600 440 q-24 -40 6 -80 q24 -36 -6 -70", "none", "#fff", 18, op(.14))
    b += lamp(560, 626, 1.0, "#d86a3a")
    b += woman(470, 880, 1.55, 1, dress="#f2eee6", hair="#e0b458", style="bun", arm=[(36, 56), (84, 40)], arm2=[(20, 70), (60, 76)], collar="#d8cfc0") + ell(470, 884, 90, 12, "#00000040")
    # heavy man in armchair holding out cup
    b += g(rect(-120, -200, 240, 190, "#4a2a30", 28) + rect(-140, -140, 50, 140, "#5a3238", 20) + rect(90, -140, 50, 140, "#5a3238", 20) + rect(-120, -20, 240, 22, "#2a1418"), 1160, 880, 1.2, -1)
    b += man(1150, 840, 1.45, -1, coat="#1e1a22", trousers="#1e1a22", hair="#0e0a0c", beard=("#0e0a0c", 34), wide=1.5, sit=True, arm=[(-40, 70), (-100, 60)], arm2=[(-10, 70), (-30, 90)], shirt="#d8d4cc") + path("M1150 560 L1160 640 L1190 650 L1200 560 Z", "#b02a2a", e=op(.0))
    b += path("M1040 680 L1060 660 L1072 700 Z", "#b02a2a", e=op(0)) + g(ell(0, 0, 22, 6, "#f8e8a0") + path("M-16 -18 L16 -18 C14 0 8 4 0 4 C-8 4 -14 0 -16 -18 Z", "#fff") + path("M-17 -18 L17 -18", "none", GOLD, 4), 925, 700, 1.3)
    b += path("M1070 660 Q1110 700 1150 700", "none", "#b02a2a", 14, op(0))
    # young man at card table
    b += table(210, 640, 240, 150, "#2a5a3a") if False else rect(110, 630, 220, 16, "#2a5a3a", 4) + rect(124, 646, 12, 110, "#2a1a10") + rect(300, 646, 12, 110, "#2a1a10")
    b += "".join(rect(130 + k * 38, 618, 24, 14, "#f6f0e2", 2) + circ(142 + k * 38, 625, 3, "#b02a2a" if k % 2 else INK) for k in range(5))
    b += man(260, 820, 1.2, -1, coat="#2a3a4a", trousers="#1e2a38", hair="#6a4a2a", sit=True, seat="#3a2216", arm=[(-30, 70), (-70, 60)], arm2=[(-20, 70), (-50, 80)])
    b += shade(.14, "#200c04")
    return b

def fire_brigade_window():
    b = vgrad(0, 0, W, 520, "#48566a", "#8a96a0") + rect(0, 380, W, 20, "#58606a")
    # buildings opposite
    b += "".join(rect(x, 200 + (k % 3) * 40, 220, 320, ["#6a5a54", "#7a6a5a", "#5a5a64"][k % 3]) + "".join(rect(x + 20 + j * 66, 240 + (k % 3) * 40 + i * 70, 40, 44, "#f2c870" if (i + j + k) % 3 == 0 else "#2e2a34") for j in range(3) for i in range(3)) for k, x in enumerate(range(80, 1600, 240)))
    b += vgrad(0, 500, W, 400, "#4a4e56", "#1a1c24") + path("M0 600 Q800 560 1600 600 L1600 700 Q800 660 0 700 Z", "#6a707a", e=op(.5))
    # poplars
    b += "".join(path(f"M{x} 560 Q{x-40} 300 {x-8} 60 Q{x} 20 {x+8} 60 Q{x+40} 300 {x} 560 Z", "#1e2e26") + path(f"M{x} 560 Q{x-20} 300 {x} 90", "none", "#2e4a3a", 8, op(.5)) for x in (60, 300, 760, 1320, 1540))
    # fire wagons
    def wagon(x, y, s):
        o = path("M-400 -110 L260 -110 L260 -50 L-400 -50 Z", "#a82a1c") + rect(-400, -56, 660, 10, "#3a1410") + rect(-380, -200, 14, 90, "#8a2a1c") + path("M-390 -200 L240 -230", "none", "#d8c8a0", 8) + path("M-390 -226 L240 -256", "none", "#d8c8a0", 8) + "".join(line(-380 + k * 60, -230 + k * -4, -380 + k * 60, -200, "#d8c8a0", 4) for k in range(11))
        o += "".join(circ(-350 + k * 90, -330, 20, "#d8b040") + path(f"M{-370+k*90} -330 Q{-350+k*90} -392 {-330+k*90} -330 Z", "#e8c050") + rect(-368 + k * 90, -310, 36, 112, "#24202a") for k in range(6)) if False else ""
        o += "".join(rect(-360 + k * 84, -180, 42, 70, "#1e1a24", 6) + ell(-339 + k * 84, -200, 24, 16, "#d8b040") + path(f"M{-363+k*84} -196 Q{-339+k*84} -240 {-315+k*84} -196 Z", "#e8c050") + ell(-339 + k * 84, -188, 14, 12, "#d29c80") for k in range(7))
        o += "".join(circ(-290 + k * 180, -34, 52, "#14100e") + circ(-290 + k * 180, -34, 52, "none", 'stroke="#c8a040" stroke-width="6"') + circ(-290 + k * 180, -34, 8, "#c8a040") for k in range(4))
        o += path("M-200 -112 q60 -40 120 0", "none", "#2a2a2a", 10, op(.0))
        return g(o, x, y, s)
    b += wagon(780, 730, .85)
    for hx, hyy in ((1130, 700), (1330, 712)):
        b += horse(hx, hyy, .8, 1, "#16120e") + path(f"M{hx+60} {hyy-150} Q{hx+120} {hyy-300} {hx+190} {hyy-170}", "none", "#c8a040", 6) + circ(hx + 125, hyy - 245, 7, "#d8b040") + "".join(line(hx + 40 + k * 30, hyy - 100, hx - 20 + k * 30, hyy - 20, "#fff", 2, op(.15)) for k in range(0))
    b += "".join(line(1000 + k * 60, 760 + k * 6, 1100 + k * 60, 760 + k * 6, "#e8f0f6", 3, op(.25)) for k in range(5))
    b += "".join(ell(60 + k * 200, 790 + (k % 2) * 40, 80, 8, "#8a98a8", op(.4)) for k in range(8)) + rain(321, 260, .45)
    # window frame (foreground) and figures from behind
    b += rect(0, 0, W, 90, "#1c1218") + rect(0, 0, 120, H, "#1c1218") + rect(1480, 0, 120, H, "#1c1218") + rect(0, 810, W, 90, "#2a1a14") + rect(100, 800, 1400, 30, "#4a342a") + path("M100 90 L330 90 L240 780 L100 780 Z", "#2a1a24", e=op(.9)) + path("M1500 90 L1270 90 L1360 780 L1500 780 Z", "#2a1a24", e=op(.9))
    b += path("M70 60 L300 60 L180 760 L70 760 Z", "#e4d8d4", e=op(.0))
    b += woman(300, 900, 1.9, 1, dress="#4a3a58", hair="#5a3a22", style="back", arm=[(10, 60), (40, 110)], arm2=[(0, 60), (30, 110)]) + man(470, 900, 1.9, 1, coat="#2a2a34", trousers="#1e1e28", hair="#4a3a28", style="back", arm=[(10, 50), (40, 100)], arm2=[(-10, 60), (-30, 110)])
    b += shade(.18, "#080818")
    return b

def lilya_drawings():
    b = rect(0, 0, W, 640, "#efe6d4") + "".join(rect(x, 0, 6, 640, "#e0d4bc", 0, op(.7)) for x in range(20, W, 80)) + rect(0, 570, W, 80, "#d8ccb0") + vgrad(0, 640, W, 260, "#c4a070", "#7a5632") + "".join(line(0, 640 + k * 40, W, 640 + k * 40 + k * 3, "#00000024", 2) for k in range(1, 6))
    # window w/ raspberries
    b += rect(1000, 80, 440, 420, "#d8ccb4", 6) + vgrad(1018, 98, 404, 384, "#bfe0f6", "#f8f0d0") + "".join(ell(1040 + k * 60, 440 - (k % 3) * 8, 60, 60, ["#4a7a38", "#5a8e44", "#3a6a30"][k % 3]) for k in range(7)) + line(1220, 98, 1220, 482, "#d8ccb4", 10) + line(1018, 270, 1422, 270, "#d8ccb4", 10) + rect(980, 496, 480, 18, "#e8dcc4", 3)
    b += path("M1000 70 L1010 480 Q960 300 940 70 Z", "#fbf6e8", e=op(.9)) + path("M1440 70 L1430 480 Q1480 300 1500 70 Z", "#fbf6e8", e=op(.9)) + beam([(1018, 482), (1422, 482), (1100, 900), (500, 900)], "#fff6d0", .2)
    b += ell(1220, 494, 70, 12, "#cfd6e4") + path("M1156 492 Q1220 520 1284 492 L1270 476 L1170 476 Z", "#f8f6ee") + "".join(circ(1180 + k * 20 + (k % 2) * 6, 470 - (k % 3) * 4, 11, "#c02a46") + circ(1177 + k * 20, 466 - (k % 3) * 4, 3, "#ff8aa0") for k in range(6))
    # bed w/ child
    b += bed(600, 800, 1.7, "#c8d4e0", "#fbf6e8") + ell(420, 640, 120, 50, "#fbf6e8") + ell(470, 600, 90, 40, "#f2ecdc")
    b += child(540, 800, 2.5, 1, col="#e07a98", hair="#14100e", arm=[(30, 50), (70, 30)]) + path("M400 760 Q560 730 760 740 L780 800 L380 810 Z", "#a8c0d8") + path("M400 760 Q560 730 760 740", "none", "#fbf6e8", 8)
    # drawing board with sheets (on the wall easel beside)
    b += rect(80, 100, 460, 380, "#8a6a42", 6) + rect(94, 114, 432, 352, "#fbf6e8") + "".join(rect(106 + (k % 2) * 214, 126 + (k // 2) * 170, 200, 158, "#fff", 2) for k in range(4))
    for k, (x0, y0) in enumerate(((106, 126), (320, 126), (106, 296), (320, 296))):
        cc = ["#e84a4a", "#4a6ae8", "#e8b84a", "#4aa86a"]
        b += "".join(rect(x0 + 20 + j * 34, y0 + 60 - (j * 17 % 40), 22, 90 + (j * 17 % 40) - 60 + 8, cc[(j + k) % 4], 0, op(.85)) + path(f"M{x0+14+j*34} {y0+60-(j*17%40)} L{x0+31+j*34} {y0+36-(j*17%40)} L{x0+48+j*34} {y0+60-(j*17%40)} Z", cc[(j + k + 1) % 4]) for j in range(5))
    b += path("M70 90 Q310 60 550 90", "none", "#8a6a42", 8) + circ(310, 70, 8, "#c8a040")
    # woman embroidering
    b += chair(1000, 860, 1.4, "#6a4a30") + woman(1030, 860, 1.5, -1, dress="#6a8aa8", hair="#5a3a22", style="bun", sit=True, arm=[(-36, 62), (-76, 60)], arm2=[(-26, 70), (-60, 84)], tilt=-10)
    b += path("M905 690 L990 676 L1000 720 L912 736 Z", "#f6f0e2") + "".join(path(f"M{912+k*16} {702-k*2} l8 8 m0 -8 l-8 8", "none", "#c02a2a" if k % 2 else "#14100e", 2) for k in range(5))
    b += shade(.04, "#fff0c0")
    return b

def mariinsky_box():
    b = vgrad(0, 0, W, H, "#1e2a52", "#0c1228")
    # curtain / stage
    b += rect(620, 380, 700, 330, "#6a1a2a") + "".join(path(f"M{620+k*58} 380 Q{640+k*58} 540 {620+k*58} 710", "none", "#8a2a3a", 8) for k in range(13)) + rect(600, 360, 740, 30, "#c8a040") + path("M620 380 Q970 300 1320 380 Z", "#8a2a3a") + rect(620, 704, 700, 14, "#2a1a10")
    # tiers
    for k in range(4):
        y = 160 + k * 66
        b += path(f"M0 {y} Q800 {y-60} 1600 {y} L1600 {y+40} Q800 {y-20} 0 {y+40} Z", "#c8a040") + path(f"M0 {y+40} Q800 {y-20} 1600 {y+40} L1600 {y+60} Q800 {y} 0 {y+60} Z", "#3a4a8a")
        b += "".join(path(f"M{x} {y+40-abs((x-800)/800)**2*-0+0:.0f} l0 24", "none", "#c8a040", 5, op(.0)) for x in range(0, 1600, 100))
        for x in range(20, 1600, 90):
            yy = y + 44 - (60 * (1 - ((x - 800) / 800) ** 2)) + 20 + 0
            b += circ(x, yy - 8, 9, "#e8c8a8", op(.75)) + ell(x, yy + 8, 12, 10, ["#8a2a3a", "#3a4a7a", "#d8d0c0"][(x // 90) % 3], op(.7))
    # ceiling & chandeliers
    b += glow(800, 60, 800, "#ffe8a0", .55) + chandelier(800, 100, 1.5) + chandelier(360, 70, .8) + chandelier(1240, 70, .8) + ell(800, 20, 520, 70, "#6a7ac0", op(.4))
    # stalls
    b += path("M0 720 Q800 640 1600 720 L1600 900 L0 900 Z", "#4a1a2a") + "".join(ell(60 + k * 80, 740 + (k % 2) * 6, 22, 12, "#7a2a3a") for k in range(20)) + "".join(circ(70 + k * 160, 724, 9, "#e8c8a8", op(.75)) + ell(70 + k * 160, 740, 14, 10, "#28345a", op(.8)) for k in range(10))
    # box in foreground: barrier on the right
    b += path("M880 640 Q1500 580 1600 600 L1600 900 L880 900 Z", "#3a0e1a") + rect(840, 600, 760, 70, "#7a1a2a", 8) + rect(840, 592, 760, 16, "#c8a040", 6) + "".join(rect(880 + k * 70, 668, 30, 232, "#5a1222", 0, op(.7)) for k in range(11))
    b += path("M1160 598 q40 -26 90 -8 q20 8 4 18 q-50 16 -94 -10 Z", "#f0e8f4") + path("M1176 594 q30 -10 60 -2", "none", "#c8a8d8", 3) + rect(1250, 590, 14, 16, "#c8a040", 3) + glow(1200, 596, 50, "#ffffff", .3)
    b += man(1320, 900, 1.5, -1, coat="#0e0c12", trousers="#0e0c12", hair="#c8c4bc", style="bald", moust="#c8c4bc", wide=1.2, arm=[(-14, 70), (-40, 70)], arm2=[(-8, 70), (-34, 76)], shirt="#f4f0e4", tilt=-16) + path("M1200 700 L1262 700 L1262 760 L1200 760 Z", "#fbf6e8", e=op(.0))
    b += rect(1224, 698, 52, 64, "#f6f0e2", 2, 'transform="rotate(-18 1250 730)"') + "".join(line(1230, 710 + k * 10, 1268, 704 + k * 10, "#8a8a8a", 2) for k in range(4))
    b += woman(1040, 900, 1.5, 1, dress="#a8102e", hair="#e8c070", style="bun", arm=[(14, 60), (40, 50)], arm2=[(6, 60), (30, 80)], collar="#e8d8c0") + path("M1034 626 L1034 640 M1034 630 l8 0", "none", "#d82040", 0) + circ(1046, 618, 5, "#e82a40") + path("M1046 625 L1046 645 M1038 633 L1054 633", "none", "#e82a40", 4)
    b += shade(.1, "#080818")
    return b

# ------------------------------------------------------------------ XXXIII Camargue
def train_gypsy():
    b = rect(0, 0, W, H, "#5a3e28") + vgrad(0, 0, W, 130, "#3a2a1c", "#4a3422") + vgrad(0, 640, W, 260, "#4a3220", "#1e140c")
    # window with marshes
    b += rect(760, 110, 700, 470, "#2a1a10", 8) + vgrad(780, 130, 660, 430, "#d8e0e4", "#f2ecd8") + path("M780 410 L1440 410 L1440 560 L780 560 Z", "#a8a470") + rect(780, 400, 660, 10, "#8a9a8a") + sea(412, 560, "#a8bcc0", "#7a8c78", 331, "#ffffff", 40, .5, (30, 120))
    b += "".join(path(f"M{790+k*38} 560 q-2 -50 {(k%3)*6-6} -74", "none", "#6a6a40", 3) for k in range(17)) + "".join(path(f"M{820+k*90} 430 l-6 -30 M{822+k*90} 430 l8 -26", "none", "#e8a0b0", 3) for k in range(5)) + "".join(ell(830 + k * 120, 424, 6, 3, "#f0a0b0") for k in range(5))
    b += rect(1090, 130, 14, 430, "#2a1a10") + beam([(780, 560), (1440, 560), (1300, 900), (300, 900)], "#fff", .1)
    # benches
    b += rect(60, 620, 640, 20, "#8a5a30", 4) + rect(60, 560, 30, 120, "#6a4220") + rect(660, 560, 30, 120, "#6a4220") + rect(1500, 560, 90, 60, "#6a4220")
    b += rect(0, 700, 880, 28, "#8a5a30", 4) + rect(1100, 740, 480, 26, "#8a5a30", 4)
    # working people on benches
    pe = [(190, 700, "#3a4a6a", "m"), (330, 700, "#5a3a2a", "w"), (560, 700, "#4a5a3a", "m")]
    b += man(170, 702, 1.45, 1, coat="#3a4a6a", trousers="#2a2a34", hair="#3a2a1c", moust="#3a2a1c", sit=True, seat="#6a4220", arm=[(20, 60), (50, 80)]) + furcap(170, 702, 1.45, 1, True, "#2a3a5a")
    b += woman(400, 702, 1.45, 1, dress="#6a4a3a", hair="#8a8a8a", style="scarf", sit=True, arm=[(30, 60), (50, 90)], seat="#6a4220") + man(660, 702, 1.45, -1, coat="#4a5a3a", trousers="#2a2a34", hair="#7a7a7a", beard=("#7a7a7a", 30), sit=True, seat="#6a4220", arm=[(-30, 60), (-50, 90)])
    # the young woman by window, facing left (profile), sitting on single seat
    b += rect(1020, 700, 120, 24, "#8a5a30", 5) + rect(1030, 724, 14, 80, "#6a4220") + rect(1116, 724, 14, 80, "#6a4220") + rect(1136, 540, 20, 190, "#6a4220", 6)
    b += woman(1090, 712, 1.7, -1, dress="#14101a", hair="#0a0608", style="short", sit=True, arm=[(-10, 70), (-40, 84)], arm2=[(0, 70), (-30, 100)], collar="#2a3a6a", wide=1.1)
    b += path("M1010 470 Q1090 440 1160 470 L1180 560 L1000 560 Z", "#4a62a0", e=op(.8)) + "".join(circ(1044 + k * 5, 520 + k * 5, 3, "#d8dce8") for k in range(0)) + path("M1050 440 L1054 470 M1070 442 L1072 480", "none", "#d8dce8", 4) + circ(1052, 482, 6, "#d8dce8") + circ(1072, 486, 6, "#d8dce8")
    b += ell(1010, 670, 40, 16, "#14101a", op(0)) + "".join(ell(1020 + k * 12, 690 + (k % 2) * 6, 7, 4, "#d8c8a0") for k in range(5)) + "".join(ell(1040 + k * 10, 700, 5, 3, "#9a8a60") for k in range(3))
    b += glow(1100, 600, 300, "#fff8e0", .18) + shade(.2, "#1a0e08")
    return b

# ------------------------------------------------------------------ XXXIV A Hundred Rupees
def courtyard_chair():
    b = vgrad(0, 0, W, 460, "#f8dca0", "#a8d4e0") + glow(240, 420, 600, "#ffe0a0", .6)
    b += sea(380, 560, "#6ab8cc", "#1a6a8c", 341, "#fff0c0", 70, .6, (20, 80)) + rect(0, 376, W, 3, "#e8f4f4", 0, op(.7))
    b += vgrad(0, 560, W, 340, "#d8c898", "#9a8a5e") + "".join(circ(40 + (k * 83) % 1560, 600 + (k * 47) % 280, 3, "#fff0d0", op(.5)) for k in range(70))
    # house with veranda on left
    b += rect(-20, 120, 760, 460, "#f2eadc") + path("M-40 130 L380 20 L780 130 L780 170 L-40 170 Z", "#b8523a") + "".join(line(-40 + k * 50, 160, 380 + (k * 50 - 380) * .97, 36 + k * 4 * 0, "#00000022", 3) for k in range(0, 17)) + path("M180 120 Q380 50 580 120 L580 170 L180 170 Z", "#efe6d2") + path("M260 100 Q380 40 500 100", "none", "#c8b898", 6)
    b += rect(-20, 360, 760, 220, "#d8c8a8") + rect(-20, 340, 760, 24, "#8a5a38") + "".join(rect(x, 180, 24, 400, "#6a4430") + rect(x - 8, 180, 40, 14, "#4a2e1e") for x in (60, 300, 540, 720)) + rect(-20, 570, 760, 20, "#b8a888") + rect(420, 400, 130, 170, "#2a1e18") + rect(80, 400, 160, 150, "#3a2a20", 0, op(.5))
    b += path("M-20 340 L740 340 L760 372 L-20 372 Z", "#00000030", e=op(.0)) + beam([(600, 580), (740, 580), (900, 900), (560, 900)], "#2a1a10", .0)
    # palms
    b += palm(940, 640, 480, -40, "#2a5a38", "#3a7a48", 342) + palm(1180, 600, 380, 60, "#2a5a38", "#3a7a48", 343) + palm(1450, 660, 520, -60, "#245038", "#34703e", 344) + palm(780, 560, 340, 30, "#2e6040", "#3e8048", 345)
    b += ell(950, 700, 120, 10, "#4a4a3a", op(.35)) + ell(1460, 720, 140, 10, "#4a4a3a", op(.35)) + ell(300, 640, 300, 24, "#3a3a2a", op(.2))
    # cane chair in thin shade
    b += ell(430, 760, 200, 20, "#6a5a38", op(.35)) + g(path("M-90 -130 Q-90 -300 0 -310 Q90 -300 90 -130 Z", "#a87a3a") + rect(-100, -140, 200, 30, "#8a5a28", 8) + path("M-100 -140 L-110 0 M100 -140 L110 0 M-60 -110 L-70 0 M60 -110 L70 0", "none", "#6a4220", 10) + "".join(path(f"M{-80+k*20} -290 L{-80+k*20} -140", "none", "#d8aa5a", 2) for k in range(9)) + "".join(path(f"M-90 {-260+k*26} L90 {-260+k*26}", "none", "#d8aa5a", 2) for k in range(5)) + rect(-132, -190, 50, 14, "#8a5a28", 4) + rect(82, -190, 50, 14, "#8a5a28", 4), 420, 740, 1.2)
    b += g(path("M-4 -14 L-4 -64 Q-50 -110 -34 -150 L30 -150 Q60 -110 4 -64 L4 -14 Z", "#d8b868", e=op(0)) + path("M0 -60 C-50 -70 -52 -128 0 -140 C52 -128 50 -70 0 -60 Z", "#e8cc78") + "".join(path(f"M0 -60 L{-40+k*13} -134", "none", "#a88a38", 2) for k in range(7)) + path("M0 -60 L0 -10", "none", "#6a4220", 6), 540, 574, 1.1, 1, 'transform="rotate(-20 540 574)"') if False else ""
    b += g(path("M0 0 C-60 -10 -64 -90 0 -104 C64 -90 60 -10 0 0 Z", "#e8cc78") + "".join(path(f"M0 0 L{-44+k*15} -90", "none", "#a88a38", 2) for k in range(7)) + path("M0 0 L12 40", "none", "#6a4220", 6), 540, 568, .9, 1, 'transform="rotate(-70 540 568)"') if False else ""
    b += g(path("M0 0 C-40 -8 -50 -70 -6 -84 C40 -70 44 -8 0 0 Z", "#e8cc78") + "".join(path(f"M0 0 L{-34+k*11} -72", "none", "#a88a38", 2) for k in range(7)) + path("M0 0 L8 26", "none", "#6a4220", 6), 540, 548, .9, 1, 'transform="rotate(-80 540 548)"')
    # small table with tray and cup
    b += g(rect(-60, -70, 120, 10, "#6a4220", 3) + rect(-8, -62, 16, 62, "#5a3418") + ell(0, 2, 40, 8, "#5a3418") + ell(0, -72, 56, 12, "#c8b068") + g(ell(0, 4, 26, 7, "#cfd6e4") + path("M-17 -22 L17 -22 C15 0 8 4 0 4 C-8 4 -15 0 -17 -22 Z", "#f8f6ee") + ell(0, -22, 17, 4, "#d8902a") + path("M16 -18 q16 2 -2 14", "none", "#f8f6ee", 5), -10, -76, .9) + ell(30, -78, 18, 6, "#ffffff", op(.0)), 640, 760, 1.5)
    b += path("M640 560 q-8 -30 8 -50", "none", "#fff", 8, op(.35))
    b += servant(1000, 880, 1.5, -1) + ell(1000, 884, 70, 10, "#00000030") + "".join(path(f"M{820+k*40} {850+(k%2)*10} l12 -4", "none", "#b8a878", 3, op(.5)) for k in range(5))
    b += shade(.04, "#ffe0a0")
    return b

# ------------------------------------------------------------------ XXXV Revenge
def cannes_pension():
    b = rect(0, 0, W, 640, "#d8c8a0") + "".join(rect(x, 0, 10, 640, "#cfbd90", 0, op(.6)) for x in range(10, W, 80)) + rect(0, 580, W, 70, "#00000028") + vgrad(0, 640, W, 260, "#6a3a24", "#2a140c") + "".join(line(0, 640 + k * 38, W, 640 + k * 38, "#00000030", 2) for k in range(1, 7))
    b += rect(0, 0, W, 60, "#b8a070") + rect(0, 590, W, 14, "#8a6a40")
    # open window right to the garden
    b += rect(1010, 80, 520, 520, "#3a2a1c", 6) + vgrad(1030, 100, 480, 480, "#8cc8ec", "#f2ecc8") + path("M1030 400 Q1270 380 1510 410 L1510 580 L1030 580 Z", "#e4d0a0") + "".join(ell(1070 + k * 90, 380, 50, 70, "#2e5a3a") for k in range(5)) + palm(1190, 560, 300, 40, "#2a5a38", "#3a7a48", 351) + "".join(circ(1360 + (k * 41) % 120, 330 + (k * 29) % 80, 6, "#f2d048") for k in range(10)) + rect(1030, 540, 480, 40, "#d8c8a0", 0, op(.5))
    b += path("M1000 70 L1050 70 L1050 560 Q1020 400 1000 70 Z", "#fbf6e8", e=op(.0)) + line(1270, 100, 1270, 580, "#3a2a1c", 10) + rect(1004, 596, 550, 18, "#7a5a38", 3)
    b += beam([(1030, 580), (1510, 580), (1000, 900), (240, 900)], "#fff2c0", .22) + "".join(ell(1100 + k * 100, 780 + (k % 2) * 40, 60, 12, "#fff6cc", op(.2)) for k in range(5))
    # tables
    for x, y in ((480, 690), (760, 740), (1100, 760)):
        b += table(x, y, 180, 120, "#f6f2e6") + plate(x - 30, y - 6, "#c89048", .5) + cup(x + 30, y - 2, .7)
    # separate table with woman in red dress (left)
    b += table(200, 700, 220, 140, "#fbf6ec") + cup(160, 700, .85) + path("M230 696 q20 -6 40 0", "none", "#3a2a20", 3) + rect(180, 680, 30, 8, "#e8d8b8", 2)
    b += chair(130, 880, 1.2, "#5a3a24") + woman(150, 860, 1.5, 1, dress="#c0202a", hair="#2a1a14", style="bun", sit=True, arm=[(30, 60), (60, 56)], arm2=[(20, 70), (48, 70)], tilt=6, collar="#f0e0d0")
    # waitress with tray
    b += woman(640, 880, 1.4, -1, dress="#3a3a4a", hair="#8a5a2a", style="bun", arm=[(-30, 50), (-70, 28)], arm2=[(-26, 60), (-56, 40)], collar="#fbf6ec") + path("M610 380 L630 392", "none", "#000", 0) + rect(536, 546, 120, 8, "#cfd6e4", 3) + g(cup(0, 0, .8), 570, 544) + g(cup(0, 0, .8), 620, 544)
    b += path("M594 900 L690 900 L680 726 L604 726 Z", "#fbf6ec", e=op(.9)) if False else ""
    b += glow(1250, 300, 700, "#fff6d0", .3) + shade(.12, "#2a1008")
    return b

def cove_rocks(sh=1.0):
    red = ["#8a2a1e", "#a8382a", "#6a1e18", "#c04a32"]
    return red

def red_cove():
    b = vgrad(0, 0, W, 380, "#7ac4ee", "#d8ecf6") + sea(380, 640, "#2a9a8a", "#1a7a6a", 361, "#ffffff", 150, .8, (10, 50)) + rect(0, 376, W, 6, "#c8e8f0", 0, op(.6))
    b += path("M520 400 Q760 340 1060 400 L1060 470 L520 470 Z", "#3a8a98", e=op(.4)) + "".join(ell(700 + k * 70, 480 + (k % 3) * 20, 30, 8, "#e8ffff", op(.35)) for k in range(6))
    # left cliff
    b += path("M0 0 L500 0 Q430 140 470 260 Q380 360 330 480 Q180 560 120 680 L0 760 Z", "#a8382a") + path("M0 0 L300 0 Q260 160 300 280 Q200 380 140 520 L0 560 Z", "#c04a32") + path("M120 680 Q250 560 330 480 Q380 360 470 260 Q430 200 400 260 Q300 420 120 600 Z", "#6a1e18", e=op(.7)) + "".join(path(f"M{30+k*60} {80+k*10} q40 60 0 120", "none", "#6a1e18", 6, op(.4)) for k in range(5))
    b += path("M1600 0 L1180 0 Q1240 100 1210 220 Q1300 320 1360 440 Q1480 540 1520 680 L1600 740 Z", "#8a2a1e") + path("M1600 0 L1400 0 Q1420 160 1390 260 Q1480 360 1540 520 L1600 560 Z", "#a8382a") + path("M1360 440 Q1300 320 1210 220 Q1250 200 1280 240 Q1340 380 1470 520 Z", "#5a1814", e=op(.6))
    # pines above
    b += path("M300 20 Q380 -10 480 40", "none", "#1e1a14", 14) + "".join(ell(330 + k * 40, 60 - k * 6, 40, 14, "#2e4a2a") for k in range(4)) + path("M1260 10 Q1180 30 1100 80", "none", "#1e1a14", 12) + "".join(ell(1180 + k * 36, 54 + k * 14, 36, 12, "#2e4a2a") for k in range(4))
    # pebble beach
    b += path("M0 760 Q300 640 600 700 Q800 660 1100 700 Q1400 640 1600 760 L1600 900 L0 900 Z", "#d8c8b0") + "".join(ell((k * 97) % 1600, 720 + (k * 53) % 180, 14 + (k % 4) * 6, 8 + (k % 3) * 3, ["#c8b49a", "#b8a086", "#e4d6c0", "#c8a08a"][k % 4]) for k in range(150))
    b += path("M0 680 Q300 620 600 670 Q800 640 1100 670 Q1400 620 1600 700 L1600 730 Q1200 680 800 700 Q400 690 0 740 Z", "#e8f6f4", e=op(.6))
    # man seated high on the stones (upper left)
    b += ell(300, 482, 100, 26, "#6a1e18") + man(300, 480, .6, 1, coat="#e8e0d0", trousers="#c8c0a8", hair="#3a2a1c", style="back", sit=True, arm=[(20, 50), (40, 70)], shirt="#f4efe2")
    # dress folded on rock, parasol, espadrilles
    b += path("M880 640 Q960 600 1100 630 L1120 690 L860 690 Z", "#a8382a") + path("M900 628 Q980 600 1090 626 L1080 646 L900 650 Z", "#fbf6e8") + path("M910 636 q30 -8 60 0 M980 630 q30 -8 70 4", "none", "#d8cfc0", 3)
    b += g(path("M-120 -10 Q-100 -150 0 -170 Q100 -150 120 -10 Q60 -40 0 -20 Q-60 -40 -120 -10 Z", "#c0202a") + path("M0 -170 L0 -176", "none", "#000", 3) + "".join(path(f"M0 -170 L{-120+k*60} -10", "none", "#8a1018", 3, op(.6)) for k in range(5)) + path("M0 -20 L40 90", "none", "#6a4a2a", 7) + circ(0, -176, 6, "#6a4a2a"), 560, 800, 1.1, 1, 'transform="rotate(-30 560 800)"') + ell(640, 884, 140, 14, "#00000024")
    b += g(path("M-50 0 Q-60 -20 -34 -24 L20 -20 Q50 -22 54 0 Z", "#e8d8a8") + path("M-40 -2 L50 -2", "none", "#c8a868", 4), 1020, 800, 1) + g(path("M-50 0 Q-60 -20 -34 -24 L20 -20 Q50 -22 54 0 Z", "#e8d8a8") + path("M-40 -2 L50 -2", "none", "#c8a868", 4), 1090, 818, 1.0, -1)
    b += shade(.0)
    return b

def casino_roulette():
    b = vgrad(0, 0, W, 560, "#2a1a14", "#4a3020") + "".join(rect(x, 0, 60, 560, "#5a3c24") + rect(x - 8, 0, 76, 26, "#c8a040") for x in (60, 480, 900, 1320)) + rect(0, 0, W, 60, "#c8a040")
    b += path("M0 40 Q800 140 1600 40 L1600 90 Q800 190 0 90 Z", "#6a4a2a", e=op(.8))
    b += "".join(rect(x + 8, 160, 44, 300, "#3a2a1c") + "".join(rect(x + 14, 170 + k * 70, 32, 56, "#6a4a30") for k in range(4)) for x in (60, 480, 900, 1320))
    for x in (400, 800, 1200):
        b += chandelier(x, 160, 1.5)
    b += vgrad(0, 560, W, 340, "#2a4a2a", "#0c1c10")
    # table
    b += path("M180 900 L420 560 L1180 560 L1420 900 Z", "#1f6a3a") + path("M180 900 L420 560 L1180 560 L1420 900 Z", "none", "#4a2a14", 14) + "".join(line(420 + k * 94, 560, 220 + k * 230, 900, "#e8e0c0", 3, op(.4)) for k in range(0, 9)) + "".join(path(f"M{430+k*90} 640 l16 -12 l16 12 l-16 12 Z", "#c0202a" if k % 2 else "#14101a", e=op(.7)) for k in range(8))
    b += ell(800, 640, 190, 40, "#3a2010") + ell(800, 636, 150, 28, "#6a4a28") + ell(800, 632, 100, 18, "#14101a") + "".join(line(800, 632, 800 + math.cos(k * math.pi / 6) * 100, 632 + math.sin(k * math.pi / 6) * 18, "#c8a040", 2) for k in range(12)) + ell(800, 632, 30, 6, "#c8a040") + "".join(circ(800 + math.cos(k * .52) * 120, 632 + math.sin(k * .52) * 22, 4, ["#c0202a", "#14101a", "#1f6a3a"][k % 3]) for k in range(12)) + circ(870, 636, 5, "#fff") + glow(870, 636, 20, "#fff", .8)
    b += "".join(g(rect(0, -k * 7, 30, 6, c, 2), x, 700, 1) for x, c in ((560, "#d8d0c0"), (640, "#c0202a")) for k in range(6)) + "".join(rect(940 + j * 6, 700 - k * 7, 30, 6, "#2a4a8a", 2) for j in (0,) for k in range(8)) + "".join(rect(1020, 740 - k * 7, 30, 6, "#e8c040", 2) for k in range(5)) + "".join(rect(1100, 780 - k * 7, 30, 6, "#d8d0c0", 2) for k in range(3))
    # other gamblers dim
    b += "".join(man(300 + k * 200, 560, .75, 1, coat="#14121a", trousers="#14121a", hair="#2a1c16", style="back", arm=[(10, 60), (30, 60)]) for k in range(2)) + man(1380, 560, .75, 1, coat="#14121a", hair="#8a8a8a", style="back") + shade(.35, "#0a0804") if False else ""
    b += "".join(man(260 + k * 150, 600, .8, 1, coat="#101018", trousers="#101018", hair="#2a1c16", style="back") for k in range(2)) + man(1400, 600, .8, -1, coat="#101018", trousers="#101018", hair="#8a8a8a", style="back") + shade(.3, "#0a0804")
    # foreground pair from behind
    b += woman(1230, 960, 1.75, 1, dress="#17151e", hair="#2a1a14", style="back", arm=[(20, 50), (50, 80)], arm2=[(6, 60), (20, 80)], collar="#17151e") + man(1390, 940, 1.75, 1, coat="#1e1a24", trousers="#1a1620", hair="#6a5a40", style="back", arm=[(10, 70), (20, 100)], arm2=[(0, 70), (4, 110)], shirt="#d8d0c0", tilt=10)
    b += path("M1120 560 L1190 560 L1180 600 L1120 600 Z", "#d8d0c0", e=op(.0)) + "".join(glow(x, 200, 200, "#ffd890", .18) for x in (400, 800, 1200)) + shade(.1, "#200c04")
    return b

def red_cliffs_shade():
    b = vgrad(0, 0, W, 360, "#7ac4ee", "#e8f4f8") + sea(340, 700, "#2ab8a0", "#1a8a78", 371, "#ffffff", 200, .9, (10, 50)) + rect(0, 338, W, 6, "#d8f0f4", 0, op(.8))
    b += "".join(ell(600 + k * 100, 560 + (k % 3) * 40, 40, 10, "#e8ffff", op(.35)) for k in range(6))
    # sunlit pebbles & parasol far
    b += path("M300 700 Q700 600 1200 690 L1300 740 L200 760 Z", "#f0e0c4") + "".join(ell(320 + (k * 71) % 900, 680 + (k * 29) % 70, 9, 5, ["#d8c4a4", "#e8d8bc", "#b87a5a"][k % 3]) for k in range(70))
    b += g(path("M-90 0 Q-70 -100 0 -116 Q70 -100 90 0 Q40 -26 0 -14 Q-40 -26 -90 0 Z", "#d02a30") + path("M0 -14 L26 60", "none", "#6a4a2a", 5), 560, 730, .9, 1, 'transform="rotate(-24 560 730)"') + g(path("M-30 0 Q-40 -14 -22 -18 L14 -14 Q34 -16 36 0 Z", "#e8d8a8"), 780, 730, .9) + g(path("M-30 0 Q-40 -14 -22 -18 L14 -14 Q34 -16 36 0 Z", "#e8d8a8"), 830, 742, .8, -1)
    # shaded foreground: dark red rock mass
    b += path("M0 0 L1600 0 L1600 150 Q1300 120 1100 180 Q900 160 700 200 Q420 150 220 220 Q100 260 0 330 Z", "#6a1a14") + path("M0 0 L700 0 Q500 100 340 160 Q160 210 0 280 Z", "#8a2a1e") + path("M0 330 Q100 260 220 220 Q260 400 160 540 L0 600 Z", "#5a1612") + path("M1600 150 Q1480 200 1420 330 Q1460 470 1600 560 Z", "#5a1612")
    b += path("M0 900 L0 640 Q200 600 360 720 Q500 640 700 770 Q900 700 1100 790 Q1350 700 1600 760 L1600 900 Z", "#4a1410") + path("M0 900 L0 780 Q200 740 360 800 Q500 760 700 830 L1000 900 Z", "#3a100e") + path("M1000 760 Q1200 720 1350 780 Q1500 740 1600 790 L1600 900 L1000 900 Z", "#6a1e18", e=op(.8))
    b += "".join(path(f"M{40+k*130} {10+(k%3)*30} q30 80 -10 160", "none", "#4a1410", 8, op(.4)) for k in range(12))
    # two figures in shade
    b += woman(1010, 800, 1.1, 1, dress="#2a2a34", hair="#2a1a14", style="back", sit=True, arm=[(10, 50), (20, 80)]) + man(1120, 800, 1.1, 1, coat="#2a2a30", trousers="#2a2a30", hair="#4a3a28", style="back", sit=True, arm=[(10, 50), (20, 80)]) + shade(0)
    # pine boughs
    b += path("M1300 0 Q1250 120 1100 200", "none", "#1e1810", 20) + "".join(ell(1250 - k * 38, 90 + k * 28, 50, 16, "#2e4a2a") for k in range(5)) + path("M200 40 Q300 90 420 70", "none", "#1e1810", 14) + "".join(ell(260 + k * 40, 70 + k * 6, 44, 14, "#2e4a2a") for k in range(4))
    b += glow(800, 500, 600, "#fff6d0", .12)
    return b

def casino_tearoom():
    b = vgrad(0, 0, W, 640, "#d8c8a0", "#b8a070") + rect(0, 0, W, 60, "#8a6a30")
    # tall windows with dusk
    for x in (150, 520, 890, 1260):
        b += rect(x, 90, 260, 520, "#4a3a28", 6) + vgrad(x + 14, 104, 232, 492, "#1e2a5a", "#e89a7a", "#f2c08a") + sea(430, 596, "#8a6a8a", "#3a3a6a", 381 + x, "#ffd8a0", 22, .4, (20, 60)) + rect(x + 14, 424, 232, 3, "#ffd8a0", 0, op(.5)) + line(x + 130, 104, x + 130, 596, "#4a3a28", 8)
        b += path(f"M{x+14} 104 Q{x-40} 220 {x+30} 330", "none", "#2a4a30", 18, op(.0))
    b += palm(300, 640, 160, 0, "#1a3a28", "#244a32", 382, "#2a1e16") + palm(1010, 640, 150, 20, "#1a3a28", "#244a32", 383, "#2a1e16") + path("M1330 80 Q1300 200 1190 280 Q1290 230 1340 340 Q1360 200 1420 130 Z", "#1a3a28")
    b += vgrad(0, 640, W, 260, "#6a4a30", "#241408") + "".join(line(x, 640, 800 + (x - 800) * 2.2, H, "#00000028", 2) for x in range(-400, 2000, 140))
    # bandstand empty with chairs
    b += rect(60, 610, 460, 40, "#6a4a2a") + rect(60, 600, 460, 12, "#8a6a40") + "".join(path(f"M{110+k*82} 600 L{110+k*82} 520 Q{136+k*82} 500 {150+k*82} 520 L{150+k*82} 600", "none", "#2a1a10", 9) + rect(104 + k * 82, 566, 48, 8, "#2a1a10", 3) for k in range(5)) + "".join(line(130 + k * 100, 600, 130 + k * 100, 540, "#2a1a10", 4) + rect(106 + k * 100, 518, 48, 26, "#e8e0d0", 2, 'transform="skewX(-6)"') for k in range(4) if False)
    b += "".join(line(150 + k * 110, 600, 150 + k * 110, 548, "#1a1008", 4) + path(f"M{126+k*110} 548 L{176+k*110} 548 L{170+k*110} 520 L{132+k*110} 520 Z", "#efe6d2") for k in range(4))
    b += chandelier(800, 90, 1.3) + chandelier(1250, 120, 1.0) + glow(800, 400, 900, "#ffd890", .25)
    # round tables
    for x, y, s in ((520, 720, 1.0), (1000, 770, 1.15), (1400, 730, 1.0)):
        b += g(ell(0, 0, 130, 30, "#f4eedc") + ell(0, 14, 130, 18, "#d8cfb8") + rect(-8, 14, 16, 100, "#2a1a10") + ell(0, 118, 50, 10, "#2a1a10"), x, y, s) + plate(x - 40 * s, y - 6 * s, "#d89a58", .45 * s) + plate(x + 30 * s, y - 2 * s, "#c8704a", .4 * s)
    b += g(path("M-60 0 L60 0 L66 -18 L-66 -18 Z", "#d4d4dc") + path("M-60 0 L-60 14 L60 14 L60 0", "#8a8a98") + rect(-52, -12, 104, 5, "#2a2a30", 1) + "".join(line(-40 + k * 18, -12, -40 + k * 18, -6, "#6a6a70", 2) for k in range(6)), 1000, 772, 1.3) if False else ""
    # open empty silver case close on the table
    b += g(path("M-70 -4 L70 -14 L84 14 L-56 26 Z", "#8a8a98") + path("M-62 -2 L68 -11 L78 10 L-50 21 Z", "#e8e8f0") + path("M-60 0 L66 -8 L74 8 L-48 18 Z", "#3a3a44") + rect(-70, 26, 140, 8, "#6a6a76", 2) + path("M-40 -2 L52 -8", "none", "#5a5a64", 3), 1005, 750, 1.15)
    # waiter
    b += man(1180, 890, 1.45, -1, coat="#2a5a3a", trousers="#1e3a28", hair="#2a1c16", moust="#2a1c16", arm=[(-10, 60), (-30, 100)], arm2=[(0, 70), (-6, 110)]) + rect(1148, 866, 62, 22, "#14100e", 4) + rect(1148, 866, 62, 6, "#a8a8b0") + "".join(rect(1160 + k * 4, 790 + k * 0, 3, 3, "#c8a040") for k in range(0))
    b += path("M1118 650 L1160 650 L1156 720 L1122 720 Z", "#e8e0d0", e=op(0))
    b += shade(.14, "#1a0818")
    return b

def late_cove():
    b = vgrad(0, 0, W, 400, "#f2a858", "#fae0a8", "#c8e0e8") + glow(1450, 360, 600, "#ffd070", .5)
    b += sea(400, 700, "#4ab0a0", "#1a6a68", 391, "#ffe0a0", 170, .8, (10, 50)) + rect(0, 398, W, 5, "#fff0c8", 0, op(.5))
    # right-hand cliffs with shadows cast across water
    b += path("M1600 0 L1100 0 Q1180 160 1130 300 Q1050 420 940 520 Q1000 620 1080 700 L1600 780 Z", "#c0452c") + path("M1600 0 L1400 0 Q1420 160 1380 260 L1600 380 Z", "#d8603a") + path("M1130 300 Q1050 420 940 520 Q1000 620 1080 700 L1180 700 Q1130 560 1200 440 Z", "#7a2018")
    b += path("M0 440 Q0 560 0 560 L0 900 L0 440 Z", "#000", e=op(0))
    b += path("M1000 700 L1250 700 L40 880 L-300 880 Z", "#0a3a44", e=op(.45)) + path("M1100 620 L1200 620 L400 760 L100 760 Z", "#0a3a44", e=op(.35)) + path("M1060 540 L1120 540 L560 650 L360 650 Z", "#0a3a44", e=op(.3))
    b += path("M0 800 Q300 700 700 740 Q1000 700 1300 760 L1600 790 L1600 900 L0 900 Z", "#dccab2") + "".join(ell((k * 97) % 1600, 780 + (k * 53) % 120, 13 + (k % 4) * 6, 8 + (k % 3) * 3, ["#c8b49a", "#b8a086", "#e4d6c0", "#a8503a"][k % 4]) for k in range(130)) + path("M0 800 Q300 700 700 740 Q1000 700 1300 760 L1600 790 L1600 900 L0 900 Z", "#6a2a30", e=op(.22))
    # clothes + parasol
    b += path("M500 780 Q560 750 650 770 L660 810 L490 820 Z", "#e8dcc8") + path("M520 776 q40 -10 100 6", "none", "#c8bca4", 3) + g(path("M-90 0 Q-70 -90 0 -104 Q70 -90 90 0 Q40 -22 0 -12 Q-40 -22 -90 0 Z", "#c82a30") + path("M0 -12 L22 50", "none", "#6a4a2a", 5), 760, 790, .9, 1, 'transform="rotate(-70 760 790)"')
    # two figures far off
    b += ell(980, 655, 90, 18, "#7a2018") + woman(960, 652, .38, 1, dress="#e8e0d0", hair="#2a1a14", style="back", sit=True, arm=[(8, 40), (14, 60)]) + man(1010, 652, .38, 1, coat="#e8e0d0", trousers="#c8c0a8", hair="#4a3a28", style="back", sit=True, arm=[(8, 40), (14, 60)]) + glow(990, 600, 160, "#ffd070", .25)
    # pine branch foreground
    b += path("M-20 40 Q300 90 640 230 Q760 270 840 340", "none", "#1a1410", 22) + path("M120 70 Q300 190 380 330", "none", "#1a1410", 10) + "".join(path(f"M{140+k*55} {58+k*20+(k%2)*10} l{70-(k%3)*10} {40+(k%3)*14} M{140+k*55} {58+k*20+(k%2)*10} l{-30} {50}", "none", "#2a4a24", 12) + ell(180 + k * 55, 110 + k * 20 + (k % 2) * 10, 60, 18, "#2e5028", 'transform="rotate(14)"') for k in range(10)) if False else ""
    b += path("M-20 40 Q300 90 640 230", "none", "#1a1410", 20) + path("M120 70 Q300 190 380 330", "none", "#1a1410", 9)
    for k in range(11):
        x, y = 120 + k * 52, 64 + k * 15
        b += "".join(line(x, y, x + dx, y + dy, "#24421e", 4) for dx, dy in ((60, 50), (40, 70), (-30, 56), (30, 90), (-60, 30))) + ell(x + 20, y + 40, 60, 24, "#2e5028", op(.9))
    b += shade(.02, "#ffa050")
    return b


PICS = {
    "28a_studio_znamenka": studio_znamenka,
    "28b_cabmen_tavern": cabmen_tavern,
    "29a_northern_forest": northern_forest,
    "29c_bedchamber_icons": bedchamber_icons,
    "30a_summer_estate": summer_estate,
    "30b_dining_room_lamp": dining_room_lamp,
    "30d_departure_morning": departure_morning,
    "30f_nice_window": nice_window,
    "31a_spring_dusk_room": spring_dusk_room,
    "31b_boudoir": boudoir,
    "31c_amber_holder": amber_holder,
    "31e_steamer_deck": steamer_deck,
    "32a_charity_kiosk": charity_kiosk,
    "32b_cold_dining_room": cold_dining_room,
    "32c_samovar_evening": samovar_evening,
    "32e_fire_brigade_window": fire_brigade_window,
    "32f_lilya_drawings": lilya_drawings,
    "32h_mariinsky_box": mariinsky_box,
    "33a_train_gypsy": train_gypsy,
    "34a_courtyard_chair": courtyard_chair,
    "35a_cannes_pension": cannes_pension,
    "35c_red_cove": red_cove,
    "35d_casino_roulette": casino_roulette,
    "35e_red_cliffs_shade": red_cliffs_shade,
    "35f_casino_tearoom": casino_tearoom,
    "35g_late_cove": late_cove,
}
FX = {"29a_northern_forest": "snow", "32e_fire_brigade_window": "rain", "28b_cabmen_tavern": "flicker", "29c_bedchamber_icons": "flicker", "30b_dining_room_lamp": "flicker"}
