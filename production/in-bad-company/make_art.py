#!/usr/bin/env python3
"""The illustrations of In Bad Company: art/*.svg (1600x900) and the two covers (3000x3000). The ruined castle on its island, the old chapel
on the hill and the vault under it, the grey stones, autumn and the little grave. Flat painted shapes; people are known by outline and colour:
Vasya in a blue blouse, Valek thin, dark and ragged, Marusia tiny and fair, Tiburtsi tall, stooped and reddish, the Professor in his great cap.
Uses the drawing helpers of ../gooseberries/make_art.py. Run in this folder."""
import os, sys, math
import importlib.util
_p = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "gooseberries", "make_art.py")
_s = importlib.util.spec_from_file_location("gb", _p); gb = importlib.util.module_from_spec(_s); _s.loader.exec_module(gb)
for _k in dir(gb):
    if not _k.startswith("__"):
        globals()[_k] = getattr(gb, _k)


def limb(pts, col, w):
    d = "M" + " L".join(f"{x:.0f} {y:.0f}" for x, y in pts)
    return path(d, "none", "#140f10", w + 4, op(.45)) + path(d, "none", col, w)


def face(x, y, r, hair="short", hc="#6b4a32", beard=None, mood="calm", nose=None, hat=None):
    """A head in profile, facing right."""
    b = ""
    if hair == "girl":
        b += path(f"M{x} {y-r-4} C{x-r*1.6} {y-r} {x-r*1.3} {y+r*1.5} {x-r*1.5} {y+r*2} L{x-r*.1} {y+r*1.5} Z", hc)
    b += circ(x, y, r, SKIN) + circ(x + r * .97, y + r * .14, r * .17, nose or SKIN)
    if mood == "closed":
        b += path(f"M{x+r*.3} {y-r*.1} q{r*.16} {r*.16} {r*.36} 0", "none", INK, max(2, r * .09))
    else:
        b += circ(x + r * .48, y - r * .16, max(2.2, r * .11), INK)
    if mood == "smile":
        b += path(f"M{x+r*.42} {y+r*.48} q{r*.2} {r*.18} {r*.44} -{r*.06}", "none", "#8a4a40", max(2, r * .09))
    elif mood == "stern":
        b += path(f"M{x+r*.3} {y-r*.46} L{x+r*.84} {y-r*.3}", "none", INK, max(2.5, r * .12)) + path(f"M{x+r*.45} {y+r*.55} l{r*.36} 0", "none", "#8a4a40", max(2, r * .09))
    elif mood == "sad":
        b += path(f"M{x+r*.42} {y+r*.58} q{r*.2} -{r*.18} {r*.44} {r*.04}", "none", "#8a4a40", max(2, r * .09))
    else:
        b += path(f"M{x+r*.48} {y+r*.5} l{r*.34} 0", "none", "#8a4a40", max(2, r * .09))
    if hair in ("short", "girl"):
        b += path(f"M{x-r-2} {y+r*.2} C{x-r-4} {y-r*1.45} {x+r+4} {y-r*1.45} {x+r*.86} {y-r*.42} C{x+r*.2} {y-r*.55} {x-r*.3} {y-r*.3} {x-r*.45} {y+r*.55} Z", hc)
    elif hair == "shaggy":
        b += path(f"M{x-r-8} {y+r*.8} L{x-r-4} {y-r*.3} L{x-r-10} {y-r*.7} L{x-r*.5} {y-r*.9} L{x-r*.4} {y-r*1.35} L{x} {y-r*1.1} L{x+r*.4} {y-r*1.34} L{x+r*.55} {y-r*.95} L{x+r*1.05} {y-r*.7} L{x+r*.7} {y-r*.5} L{x} {y-r*.55} L{x-r*.4} {y} L{x-r*.6} {y+r*.9} Z", hc)
    elif hair == "crop":
        b += path(f"M{x-r} {y} C{x-r} {y-r*1.25} {x+r*.6} {y-r*1.3} {x+r*.78} {y-r*.62} C{x} {y-r*.8} {x-r*.45} {y-r*.35} {x-r*.6} {y+r*.4} Z", hc)
        b += "".join(line(x + a * r, y - r * .9, x + a * r * 1.3, y - r * 1.3, hc, 4) for a in (-.6, -.25, .1, .45))
    elif hair == "bald":
        b += path(f"M{x-r} {y-r*.2} C{x-r*1.15} {y+r*.4} {x-r*.8} {y+r*.9} {x-r*.3} {y+r*.8} L{x-r*.4} {y} Z", hc) + ell(x, y - r * .66, r * .4, r * .17, "#f2cfa8", op(.8))
    if beard:
        b += path(f"M{x-r*.35} {y+r*.3} C{x-r*.1} {y+r*1.5} {x+r*.9} {y+r*1.6} {x+r*.98} {y+r*.4} C{x+r*.5} {y+r*.8} {x+r*.1} {y+r*.7} {x-r*.35} {y+r*.3} Z", beard)
    if hat == "cap":
        b += path(f"M{x-r-4} {y-r*.5} C{x-r-8} {y-r*1.75} {x+r+8} {y-r*1.8} {x+r+3} {y-r*.6} Z", "#343842") + path(f"M{x+r*.5} {y-r*.66} l{r*1.15} {r*.3} l-{r*1.2} 0 Z", INK)
    elif hat == "bigcap":
        b += path(f"M{x-r*1.5} {y-r*.62} C{x-r*1.6} {y-r*1.8} {x+r*1.6} {y-r*1.85} {x+r*1.4} {y-r*.7} Z", "#4a4a44") + path(f"M{x+r*.6} {y-r*.72} l{r*1.5} {r*.45} l-{r*1.5} 0 Z", "#201c1c") + circ(x + r * .2, y - r * 1.05, r * .17, "#20201c")
    elif hat == "straw":
        b += ell(x, y - r * .65, r * 1.9, r * .36, "#c9a75c") + path(f"M{x-r} {y-r*.7} C{x-r*.9} {y-r*1.8} {x+r*.9} {y-r*1.8} {x+r} {y-r*.7} Z", "#d8b86c")
    return b


def stand(x, y, h, coat, legs="#35302c", s=1.0, flip=1, hair="short", hc="#6b4a32", stoop=0, arm=None, arm2=None, long=False, bare=False,
          ragged=False, dress=False, **head):
    """A standing figure, feet at (x, y), h tall. arm / arm2: hand position relative to the feet (near and far arm)."""
    r = h * (.105 if h < 260 else .085)
    sh, hip = -h * .75, -h * .40
    w = h * .12
    hx, hy = stoop, -h + r * 1.25 + stoop * .35
    arm = arm or (w * .9 + stoop * .4, -h * .36)
    arm2 = arm2 or (-w * .7 + stoop * .4, -h * .36)
    shx = stoop * .6
    b = limb([(shx - w * .5, sh + 8), ((shx + arm2[0]) / 2 - w * .5, (sh + arm2[1]) / 2 + 8), arm2], shade(coat), h * .055) + circ(*arm2, h * .028, SKIN)
    for dx, fx in ((-w * .45, -w * .7), (w * .35, w * .55)):
        if bare:
            b += limb([(dx, hip), (fx, -h * .02)], SKIN, h * .045) + limb([(dx, hip), ((dx + fx) / 2, -h * .2)], legs, h * .07) + ell(fx + h * .025, -h * .012, h * .045, h * .018, SKIN)
        else:
            b += limb([(dx, hip), (fx, -h * .03)], legs, h * .07) + ell(fx + h * .025, -h * .018, h * .055, h * .028, INK)
    hem = -h * .14 if long else hip + h * .06
    wh = w * (1.7 if dress else 1.15)
    hemline = f"L{wh} {hem}"
    if ragged:
        hemline += "".join(f" L{wh - (k + .5) * wh / 3:.0f} {hem - h*.035:.0f} L{wh - (k + 1) * wh / 3:.0f} {hem:.0f}" for k in range(6))
    else:
        hemline += f" Q0 {hem + h*.03} {-wh} {hem}"
    b += "<!--neck-->"
    b += path(f"M{-wh} {hem} C{-w*1.2} {sh*.75} {shx-w*1.25} {sh} {shx} {sh-h*.03} C{shx+w*1.1} {sh} {w*1.2} {sh*.7} {wh} {hem} {hemline} Z", coat)
    b = b.replace("<!--neck-->", line(shx, sh + h * .02, hx - r * .1, hy + r * .6, shade(SKIN), r * .7))
    b += face(hx, hy, r, hair, hc, **head)
    b += limb([(shx + w * .25, sh + 6), ((shx + arm[0]) / 2 + w * .35, (sh + arm[1]) / 2 + 14), arm], coat, h * .06) + circ(*arm, h * .032, SKIN)
    return g(b, x, y, s, flip)


def sit(x, y, h, coat, legs="#35302c", s=1.0, flip=1, hair="short", hc="#6b4a32", arm=None, bare=False, dress=False, stoop=0, **head):
    """A figure sitting, seat at (x, y), legs to the front."""
    r = h * (.105 if h < 260 else .085)
    w = h * .12
    sh = -h * .38
    arm = arm or (h * .2, -h * .08)
    skin_leg = SKIN if bare else legs
    b = limb([(0, -h * .03), (h * .24, -h * .1), (h * .3, h * .15)], shade(skin_leg), h * .065)
    b += limb([(0, 0), (h * .28, -h * .05), (h * .38, h * .18)], skin_leg, h * .065) + ell(h * .41, h * .19, h * .05, h * .025, SKIN if bare else INK)
    if dress:
        b += path(f"M{-w*1.3} {h*.04} L{stoop-w*.8} {sh} L{stoop+w*.8} {sh} L{h*.27} {h*.02} Z", coat)
    else:
        b += path(f"M{-w*1.1} {h*.03} C{-w*1.2} {sh*.6} {stoop-w} {sh} {stoop} {sh-h*.03} C{stoop+w} {sh} {w} {sh*.4} {w*1.2} {h*.03} Z", coat)
    b += line(stoop, sh, stoop * 1.4, sh - r * .5, shade(SKIN), r * .7)
    b += face(stoop * 1.4, sh - r * .9, r, hair, hc, **head)
    b += limb([(stoop, sh + 6), (stoop * .5 + w * .9, sh * .45), arm], coat, h * .06) + circ(*arm, h * .032, SKIN)
    return g(b, x, y, s, flip)


def shade(c):
    n = int(c[1:], 16)
    return "#%02x%02x%02x" % tuple(int(((n >> k) & 255) * .76) for k in (16, 8, 0))


def vasya(x, y, **k):
    f = k.pop("f", stand)
    return f(x, y, k.pop("h", 250), "#3f6390", legs="#2f2e36", hc="#9a6a38", **k)


def valek(x, y, **k):
    f = k.pop("f", stand)
    if f is stand:
        k.setdefault("ragged", True)
    return f(x, y, k.pop("h", 260), "#7d6a50", legs="#4a4238", hair="shaggy", hc="#1f1a18", bare=True, **k)


def marusia(x, y, **k):
    f = k.pop("f", stand)
    return f(x, y, k.pop("h", 170), k.pop("coat", "#a9a08c"), legs="#a9a08c", hair="girl", hc="#e3c47a", bare=True, dress=True, **k)


def tyburtsy(x, y, **k):
    f = k.pop("f", stand)
    if f is stand:
        k.setdefault("ragged", True); k.setdefault("long", True); k.setdefault("stoop", 34)
    return f(x, y, k.pop("h", 420), "#5e5348", legs="#3b352f", hair="crop", hc="#a0522d", **k)


def professor(x, y, **k):
    f = k.pop("f", stand)
    if f is stand:
        k.setdefault("long", True); k.setdefault("stoop", 52)
    return f(x, y, k.pop("h", 340), "#8a887c", legs="#4a4640", hair="bald", hc="#c9c7bd", hat="bigcap", **k)


def shadow(x, y, rx=70, o=.3): return ell(x, y + 3, rx, rx * .14, "#100c10", op(o))


def reeds(seed, y, x0, x1, n=90, col="#56663f"):
    r = R(seed)
    out = ""
    for _ in range(n):
        x, h = r.uniform(x0, x1), r.uniform(30, 90)
        out += path(f"M{x:.0f} {y + r.uniform(-8, 14):.0f} q{r.uniform(-6, 10):.0f} {-h*.6:.0f} {r.uniform(-14, 22):.0f} {-h:.0f}", "none", r.choice((col, "#6f7d48", "#435033")), 4)
        if r.random() < .25:
            out += ell(x + 3, y - h * .8, 5, 15, "#5a3b28")
    return out


def cross(x, y, s=1.0, tilt=0, col="#4a3b30"):
    return g(f'<g transform="rotate({tilt})">' + line(0, 0, 0, -90, col, 12) + line(-28, -66, 28, -66, col, 10) + "</g>", x, y, s)


def chapel(x, y, s=1.0, wall="#b7ad9a", roof="#6e4a3c"):
    """The abandoned chapel: cracked walls, a holed roof, empty arched windows."""
    b = rect(-150, -190, 300, 190, wall) + poly([(-168, -186), (0, -300), (168, -186)], roof)
    b += poly([(30, -262), (78, -240), (60, -214), (40, -228), (22, -216)], "#2a2226")
    b += rect(-42, -350, 84, 92, wall) + path("M-46 -346 C-40 -398 40 -398 46 -346 Z", roof) + line(0, -386, 0, -436, "#3c3028", 7) + line(-14, -420, 14, -420, "#3c3028", 6) + path("M-14 -282 v-38 q14 -20 28 0 v38 Z", "#2a2226")
    for wx in (-100, 0, 100):
        b += path(f"M{wx-24} -50 v-80 q24 -34 48 0 v80 Z", "#2a2226")
    b += path("M-150 -150 l34 16 l-12 26 l22 30 M150 -40 l-30 -18 l10 -26", "none", "#6e6456", 4) + poly([(-150, 0), (-150, -34), (-120, -12), (-96, -24), (-80, 0)], "#8c8272")
    return g(b, x, y, s)


def castle(x, y, s=1.0, col="#5d5560"):
    dark = "#1d1820"
    b = poly([(-220, 0), (-220, -200), (-190, -214), (-170, -190), (-130, -206), (-90, -200), (-90, 0)], col)
    b += poly([(-90, 0), (-90, -160), (100, -160), (100, 0)], shade(col)) + poly([(-104, -158), (-60, -216), (30, -216), (44, -180), (60, -190), (114, -158)], "#4a3338")
    b += poly([(100, 0), (100, -270), (124, -292), (140, -262), (166, -300), (190, -258), (206, -268), (206, 0)], col)
    for wx, wy in ((-186, -150), (-134, -150), (-186, -80), (-134, -80), (-58, -106), (-4, -106), (50, -106), (128, -222), (128, -150), (128, -78), (168, -150)):
        b += path(f"M{wx} {wy+40} v-28 q13 -18 26 0 v28 Z", dark)
    return g(b, x, y, s)


def stone_wall(seed, x, y, w, h, base="#4b4a50", cols=("#5c5b60", "#66646a", "#515056", "#5a5654")):
    r = R(seed)
    out = rect(x, y, w, h, base)
    for row in range(int(h // 62) + 1):
        cx = x - r.uniform(0, 80)
        while cx < x + w:
            bw = r.uniform(80, 170)
            out += rect(cx + 3, y + row * 62 + 3, bw - 6, 56, r.choice(cols), 12)
            cx += bw
    return out


def beam(x0, x1, x2, x3, y=900, o=.2):
    return poly([(x0, 0), (x1, 0), (x3, y), (x2, y)], "#ffe9b4", op(o))


def vault(seed, light=True, floor="#57524e"):
    """The crypt under the chapel: stone arches, two small windows high up and their light."""
    b = stone_wall(seed, 0, 0, W, 660) + rect(0, 0, W, 660, "#14121a", e=op(.35))
    for ax in (-90, 500, 1090):
        b += path(f"M{ax} 660 L{ax} 330 C{ax+40} 40 {ax+560} 40 {ax+600} 330 L{ax+600} 660", "none", "#77726f", 34)
    for cx in (500, 1090):
        b += rect(cx - 34, 320, 68, 340, "#6c6866") + rect(cx - 52, 300, 104, 34, "#84807c") + rect(cx - 52, 640, 104, 34, "#84807c")
    b += rect(0, 660, W, 240, floor)
    r = R(seed + 2)
    for row, yy in enumerate((662, 718, 786, 866)):
        b += line(0, yy, W, yy, "#3c383a", 3)
        for k in range(10):
            xx = k * 180 + row * 70 + r.uniform(-20, 20)
            b += line(xx, yy, xx - 24, yy + 68, "#3c383a", 3)
    if light:
        for wx in (250, 1320):
            b += path(f"M{wx} 190 v-70 q44 -54 88 0 v70 Z", "#f4e2ae") + line(wx + 44, 100, wx + 44, 190, "#5c5450", 6)
        b += beam(252, 336, 420, 700, o=.17) + beam(1322, 1406, 900, 1180, o=.14)
    return b


def doll(x, y, s=1.0, tilt=0):
    """Sonya's doll: porcelain face, red cheeks, flaxen curls and a bright dress."""
    b = f'<g transform="rotate({tilt})">' + poly([(-30, 0), (-12, -52), (12, -52), (30, 0)], "#c2405a") + path("M-30 0 q10 10 20 0 q10 10 20 0 q10 10 20 0", "none", "#f4efe2", 6)
    b += line(-12, -44, -30, -22, "#f4e2d2", 8) + line(12, -44, 30, -22, "#f4e2d2", 8) + line(-10, 2, -12, 22, "#f4e2d2", 9) + line(10, 2, 12, 22, "#f4e2d2", 9)
    b += "".join(circ(dx, dy, 11, "#eccb6a") for dx, dy in ((-18, -74), (-20, -58), (18, -74), (20, -58), (-8, -88), (8, -88)))
    b += circ(0, -70, 19, "#fbe8dc") + circ(-7, -73, 3, "#2a4a8a") + circ(7, -73, 3, "#2a4a8a") + circ(-10, -64, 4, "#e2867c") + circ(10, -64, 4, "#e2867c") + path("M-4 -60 q4 4 8 0", "none", "#a8323c", 3)
    b += rect(-14, -54, 28, 7, "#2f6fae") + "</g>"
    return g(b, x, y, s)


def birch(x, y, s=1.0, seed=1, leaves=("#9ab65a", "#b4c96c", "#83a24c")):
    b = path("M-12 0 C-6 -120 -14 -240 -2 -360 L8 -360 C4 -240 10 -120 14 0 Z", "#e6e2d6")
    r = R(seed)
    b += "".join(rect(-9 + r.uniform(0, 6), -r.uniform(10, 300), r.uniform(8, 16), 4, "#3a3530") for _ in range(16))
    b += crown(0, -370, 110, 90, leaves, seed + 1, 90)
    b += "".join(path(f"M{(a := r.uniform(-90, 90)):.0f} {r.uniform(-380, -320):.0f} q{a*.2:.0f} 30 {a*.1:.0f} {r.uniform(60, 110):.0f}", "none", leaves[0], 3) for _ in range(18))
    return g(b, x, y, s)


def tufts(seed, y0, y1, n, cols):
    r = R(seed)
    out = ""
    for _ in range(n):
        x, y = r.uniform(0, W), r.uniform(y0, y1)
        k = .4 + (y - y0) / (y1 - y0)
        out += "".join(line(x + d * k, y, x + d * k * 1.6, y - r.uniform(8, 20) * k, r.choice(cols), 2.6) for d in (-7, 0, 7))
    return out


def flowers(seed, x0, x1, y0, y1, n, cols=("#f4f0e4", "#e8c14a", "#9a7ac0", "#d86a6a")):
    r = R(seed)
    out = ""
    for _ in range(n):
        x, y, c = r.uniform(x0, x1), r.uniform(y0, y1), r.choice(cols)
        out += line(x, y, x, y + 14, "#4e6a34", 3) + circ(x, y, r.uniform(5, 9), c) + circ(x, y, 2.4, "#c98a2a")
    return out


# ---------------------------------------------------------------- the pictures
def s_castle():
    b = vgrad(0, 0, W, 560, "#4f5578", "#a9808a", "#e8b47c") + clouds(3, 14, 20, 260, cols=("#7a6a86", "#b98a88", "#dca987"), k=.8)
    b += hill(470, "#5c5a68", 5, 20)
    b += path("M1010 560 C1150 470 1230 360 1360 350 C1480 344 1540 390 1640 400 L1640 600 L1010 600 Z", "#3f4638")
    b += chapel(1370, 366, .62, "#a99c8c", "#4e3a3a") + cross(1230, 438, .5, -12) + cross(1280, 420, .45, 9) + cross(1500, 400, .5, -6)
    b += vgrad(0, 540, W, 360, "#d4a178", "#6e6a80", "#37425a")
    b += ell(700, 620, 450, 70, "#35402e") + castle(690, 604, 1.15)
    for k, (px, ps) in enumerate(((330, 1.05), (400, .85), (1000, 1.15), (1070, .8))):
        b += poplar(px, 620, ps, k + 2, ("#2f4238", "#3a503f", "#26362e"))
    r = R(8)
    b += "".join(line((x := r.uniform(260, 1150)), (y := r.uniform(690, 860)), x + r.uniform(30, 110), y, "#e8c49a", 3, op(f"{r.uniform(.12, .4):.2f}")) for _ in range(70))
    b += "".join(rect(x, 686, w, h, "#241e2a", e=op(.3)) for x, w, h in ((470, 60, 90), (545, 170, 70), (810, 45, 130)))
    b += reeds(9, 690, 0, 260, 90) + reeds(10, 650, 1150, 1600, 110) + path("M0 900 L0 780 C200 760 380 820 520 900 Z", "#2c3126")
    b += shadow(200, 830, 60) + vasya(200, 832, h=250, mood="calm") + reeds(12, 900, 0, 520, 50, "#2f3a24")
    return b


def s_street():
    b = vgrad(0, 0, W, 600, "#8ea0b0", "#c4c4bc", "#ddd0b4") + clouds(21, 12, 20, 220, cols=("#e6e2d6", "#c9ccce"), k=.8)
    for x, col, roof, wd in ((160, "#c0ab86", "#6d4a3a", 300), (560, "#a9a392", "#56605c", 260), (980, "#bda078", "#7a4438", 280), (1420, "#9d9482", "#4c525c", 320)):
        b += house(x, 600, 2.0, col, roof, win=3, wdt=wd / 1.6)
    b += rect(0, 596, W, 304, "#8d7a5e")
    r = R(24)
    b += "".join(ell(r.uniform(0, W), r.uniform(620, 890), r.uniform(12, 70), r.uniform(4, 12), r.choice(("#7a684e", "#9d8a6c", "#6f604a")), op(.8)) for _ in range(120))
    b += path("M220 900 C420 760 560 720 760 700", "none", "#6a5a44", 16, op(.7)) + path("M520 900 C640 790 740 740 900 712", "none", "#6a5a44", 16, op(.7))
    b += shadow(700, 820, 90) + professor(700, 820, h=400, arm=(80, -250), arm2=(50, -236), mood="sad")
    b += shadow(1110, 800) + stand(1110, 800, 410, "#6a5040", flip=-1, hc="#b9853c", arm=(130, -300), hat="cap", mood="smile", stoop=12, long=True)
    b += shadow(1330, 780) + stand(1330, 780, 370, "#4c5a48", flip=-1, hair="shaggy", hc="#2a221e", mood="smile", arm=(70, -190))
    b += shadow(250, 790) + stand(250, 790, 390, "#4a5268", hc="#8a8278", beard="#8a8278", nose="#b8564a", hat="cap", ragged=True, long=True, mood="smile", arm=(150, -360))
    return b


def s_barrel():
    b = vgrad(0, 0, W, 600, "#7fa6c0", "#c9d8d4", "#eee2c2") + clouds(31, 9, 20, 200, cols=("#f4efe2", "#dde3e2"), k=.8)
    b += house(230, 580, 2.2, "#d9ccaa", "#a9863c", win=3, wdt=190) + house(1370, 580, 2.2, "#cdb892", "#8d4a3a", win=3, wdt=190)
    b += rect(0, 576, W, 324, "#bda06e") + stubble(33, 600, 890, 150, "#a3854e")
    b += cart(470, 640, 1.2) + horse(1150, 640, .8, -1)
    b += shadow(800, 800, 130) + path("M710 640 C680 690 680 760 712 800 L888 800 C920 760 920 690 890 640 Z", "#7a5232") + "".join(rect(694, yy, 212, 14, "#3f332a", 6) for yy in (664, 762)) + ell(800, 640, 90, 20, "#96683f")
    b += tyburtsy(790, 640, h=440, arm=(150, -480), arm2=(20, -240), mood="calm", stoop=24)
    for x, y, s, f, c in ((250, 850, 1.0, 1, "#e6dcc4"), (430, 830, .92, 1, "#8a5a48"), (600, 880, .95, 1, "#d8ccae"), (1010, 870, .98, -1, "#5a6a58"), (1180, 830, .92, -1, "#e6dcc4"), (1370, 860, 1.0, -1, "#6a5a7a")):
        b += shadow(x, y, 60) + stand(x, y, 350, c, legs="#3c4a68", s=s, flip=f, hat="straw", hc="#4a3422", beard=None, arm=(40, -170))
        b += g(path("M0 0 q14 6 18 40 M0 0 q-6 14 -2 36", "none", "#4a3422", 7), x + f * 32 * s, y - 306 * s, s, f)
    return b


def s_garden():
    b = vgrad(0, 0, W, 620, "#2f3a62", "#6a5a7e", "#d69078")
    b += circ(1340, 150, 46, "#f4e6c4")
    for k in range(9):
        b += crown(90 + k * 190, 470 + (k % 3) * 24, 130, 120, ("#2c3f36", "#35493c", "#24352f"), 40 + k, 60)
    b += rect(0, 560, W, 340, "#3f5236")
    b += path("M560 900 C700 760 880 690 860 560 L920 560 C990 700 1010 780 1120 900 Z", "#a58c6e")
    b += tufts(41, 590, 890, 200, ("#56703f", "#334a2c"))
    for x, y in ((240, 620), (1460, 640)):
        b += rect(x - 16, y - 160, 32, 170, "#3a2e28") + crown(x, y - 230, 150, 120, ("#40583e", "#4c6646", "#334834"), x, 90)
    r = R(44)
    b += "".join(circ(x_ + r.uniform(-90, 90), 400 + r.uniform(-80, 80), 9, "#e8c9c4") for x_ in (240, 1460) for _ in range(34))
    b += rect(930, 724, 330, 24, "#6b4a32", 6) + rect(1226, 610, 22, 130, "#6b4a32", 6) + rect(1190, 614, 70, 18, "#6b4a32", 6) + line(956, 744, 950, 830, "#4a3426", 16) + line(1232, 744, 1240, 830, "#4a3426", 16)
    b += shadow(1100, 830, 180) + sit(1130, 720, 470, "#2c2c3a", legs="#23232e", flip=-1, stoop=80, hc="#4a3a30", mood="closed", arm=(172, -188))
    b += shadow(370, 850) + vasya(370, 850, h=270, arm=(70, -150), mood="sad")
    b += crown(330, 830, 190, 90, ("#2f4a2e", "#3b5a36", "#243a26"), 47, 120) + crown(120, 860, 180, 90, ("#2f4a2e", "#3b5a36"), 48, 90)
    return b


def s_mill():
    b = vgrad(0, 0, W, 560, "#7d8fb8", "#d8a8a4", "#f6d9a4") + glow(330, 470, 420, "#ffe6ac", .9) + circ(330, 480, 62, "#fff0c2")
    b += hill(500, "#8a8f7a", 51, 22)
    b += willow(130, 640, 1.4, 52)
    b += rect(0, 620, W, 280, "#7d8ea0")
    b += rect(940, 260, 420, 400, "#9a7a58") + poly([(910, 266), (1150, 110), (1390, 266)], "#5d4438")
    b += "".join(line(940, y, 1360, y, "#7c5f44", 4) for y in range(300, 640, 34)) + "".join(rect(x, 340, 60, 76, "#3a3030") + line(x + 30, 340, x + 30, 416, "#d9c9a8", 4) for x in (1000, 1200))
    cx, cy = 900, 610
    b += circ(cx, cy, 170, "none", 'stroke="#4a3426" stroke-width="22"') + circ(cx, cy, 130, "none", 'stroke="#5c412e" stroke-width="10"')
    b += "".join(line(cx, cy, cx + 190 * math.cos(k * math.pi / 8), cy + 190 * math.sin(k * math.pi / 8), "#4a3426", 12) for k in range(16)) + circ(cx, cy, 26, "#3a281e")
    r = R(53)
    b += "".join(ell(cx + r.uniform(-230, 120), r.uniform(700, 790), r.uniform(8, 34), r.uniform(4, 12), "#eef2f0", op(f"{r.uniform(.3, .85):.2f}")) for _ in range(90))
    b += "".join(line((x := r.uniform(0, 1550)), (y := r.uniform(690, 880)), x + r.uniform(30, 100), y, "#f2d9b8", 3, op(.3)) for _ in range(60))
    b += path("M0 900 L0 700 C200 690 420 740 560 900 Z", "#56683e") + tufts(54, 760, 890, 30, ("#70854a", "#46582e"))
    b += reeds(55, 710, 430, 600, 30) + shadow(250, 800) + vasya(250, 800, h=300, arm=(80, -190), mood="smile")
    r = R(56)
    b += "".join(path(f"M{(x := r.uniform(500, 1000)):.0f} {(y := r.uniform(90, 300)):.0f} q10 -10 20 0 q10 -10 20 0", "none", "#3a3340", 4) for _ in range(7))
    return b


def s_window():
    b = vgrad(0, 0, W, 760, "#86acc4", "#cbdcd4", "#f0e4c0") + clouds(61, 9, 10, 180, cols=("#f4efe2", "#dde3e2"), k=.8)
    b += hill(640, "#7c8a54", 62, 18)
    b += chapel(930, 740, 1.75)
    b += rect(0, 738, W, 162, "#76844a") + tufts(63, 750, 890, 150, ("#8d9c58", "#5c6a36"))
    for x, y, s, t in ((140, 790, 1.2, -14), (320, 740, .9, 8), (1380, 780, 1.1, 12), (1500, 860, 1.3, -9), (210, 880, 1.0, 20)):
        b += ell(x, y, 66 * s, 18 * s, "#6a5c40") + cross(x, y, s, t)
    wx = 930 - 100 * 1.75
    # one boy bends by the wall and lends his back, the narrator climbs up to the window
    bx = wx - 40
    b += shadow(bx, 780, 120) + limb([(bx - 60, 660), (bx - 78, 776)], "#3a342e", 30) + limb([(bx + 10, 664), (bx + 4, 776)], "#3a342e", 30) + ell(bx - 70, 776, 26, 11, INK) + ell(bx + 14, 776, 26, 11, INK)
    b += path(f"M{bx-90} 660 C{bx-70} 612 {bx+40} 606 {bx+80} 640 L{bx+40} 686 L{bx-72} 690 Z", "#8a4a3a") + face(bx + 98, 640, 30, "short", "#4a3422") + limb([(bx + 46, 660), (bx + 76, 710), (bx + 68, 748)], "#8a4a3a", 24) + circ(bx + 68, 752, 14, SKIN)
    b += vasya(bx - 6, 628, h=260, arm=(62, -215), arm2=(44, -205), stoop=26, mood="calm")
    b += shadow(1240, 800) + stand(1240, 800, 250, "#5c6a48", flip=-1, hc="#c8a058", arm=(80, -180), mood="sad")
    return b


def s_chapel():
    b = vgrad(0, 0, W, 660, "#8c8270", "#b3a68c") + stone_wall(71, 0, 0, W, 660, "#8f8676", ("#a59a86", "#9a907e", "#aea38e"))
    for wx in (210, 1270):
        b += path(f"M{wx} 420 v-260 q65 -100 130 0 v260 Z", "#bfe0e4") + line(wx + 65, 90, wx + 65, 420, "#5c5044", 8) + line(wx, 270, wx + 130, 270, "#5c5044", 8)
    b += rect(520, 120, 560, 30, "#5c4434") + "".join(rect(x, 64, 14, 60, "#5c4434") for x in (540, 610, 680, 750, 960, 1030)) + rect(500, 56, 340, 16, "#6e5240", 6)
    b += "".join(rect(x, 148, 30, 512, "#77634e") for x in (500, 1070))
    b += path("M0 0 L220 0 C150 40 90 100 0 190 Z M1600 0 L1420 0 C1470 60 1540 110 1600 170 Z", "#efe9d8", e=op(.25)) + beam(230, 340, 480, 800, 820, .2)
    # the old owl
    b += g(ell(0, 0, 34, 46, "#8a8478") + path("M-28 -16 C-110 -80 -170 -40 -200 -70 C-176 0 -110 24 -28 22 Z M28 -16 C110 -80 170 -40 200 -70 C176 0 110 24 28 22 Z", "#77706a") + circ(-12, -18, 9, "#f0c04a") + circ(14, -18, 9, "#f0c04a") + circ(-12, -18, 4, INK) + circ(14, -18, 4, INK) + poly([(-4, -8), (6, -8), (1, 4)], "#4a3a20"), 1060, 130, .75)
    b += rect(0, 656, W, 244, "#7d6e5a") + "".join(line(0, y, W, y, "#655845", 4) for y in (690, 744, 818))
    b += rect(930, 530, 300, 40, "#6b4a34", 6) + rect(958, 568, 244, 170, "#5a3c2a") + path("M930 560 C990 600 1050 590 1080 560 L1080 640 C1040 620 980 640 930 620 Z", "#8a5a58") + line(1080, 600, 1080, 720, "#3f2a1c", 5)
    b += path("M1300 800 l-20 -90 h110 l-20 90 Z", "#6a6e74") + path("M1280 712 q55 -60 110 0", "none", "#4a4e54", 7)
    r = R(73)
    b += "".join(poly([((x := r.uniform(100, 1500)), (y := r.uniform(760, 880))), (x + 24, y - 14), (x + 40, y + 6)], r.choice(("#b9ae9a", "#98907e"))) for _ in range(30))
    b += shadow(440, 830) + vasya(440, 830, h=350, arm=(90, -220), arm2=(-70, -190), mood="stern")
    b += shadow(830, 830) + valek(830, 830, h=370, flip=-1, arm=(70, -240), arm2=(-30, -170), mood="stern")
    b += shadow(1010, 790) + marusia(1010, 790, h=220, flip=-1, mood="calm", arm=(70, -150))
    b += flowers(74, 938, 976, 636, 660, 4)
    return b


def s_meadow():
    b = vgrad(0, 0, W, 520, "#86b0cc", "#d4e2d4", "#f2e6c0") + clouds(81, 9, 30, 220, cols=("#f8f4e8", "#e2e8e6"), k=.8)
    b += hill(470, "#8ea07c", 82, 24) + "".join(poplar(x, 500, .5, x) for x in (110, 170, 240)) + house(360, 500, .6, "#d9cdb0", "#8d4a3a") + house(490, 510, .5, "#cbbd9c", "#56605c")
    b += hill(580, "#7f9350", 83, 16) + chapel(1280, 600, .95)
    b += rect(0, 640, W, 260, "#7f9350") + tufts(84, 640, 890, 260, ("#97ab5c", "#607438"))
    for x, y, rx, ry in ((150, 700, 130, 80), (1420, 760, 150, 90), (1010, 660, 80, 46)):
        b += path(f"M{x-rx} {y} C{x-rx} {y-ry*1.2} {x-rx*.2} {y-ry*1.5} {x+rx*.5} {y-ry} C{x+rx*1.1} {y-ry*.5} {x+rx} {y} {x+rx*.8} {y+10} Z", "#8c8e90") + path(f"M{x-rx*.6} {y-ry*.7} q{rx*.4} -{ry*.5} {rx*.9} -{ry*.2}", "none", "#b4b6b4", 6)
    b += flowers(85, 500, 1100, 680, 880, 50)
    # Valek on his back in the grass, looking at the sky
    b += shadow(1120, 840, 220) + limb([(1150, 812), (1240, 772), (1300, 826)], "#4a4238", 32) + limb([(1150, 826), (1330, 836)], "#4a4238", 32) + ell(1344, 830, 16, 24, SKIN)
    b += path("M950 838 C940 784 1010 772 1170 796 L1168 844 Z", "#7d6a50") + g(face(0, 0, 40, "shaggy", "#1f1a18"), 918, 802, 1, 1, "") .replace('scale(1.000 1.000)', 'scale(1.000 1.000) rotate(-90)') + limb([(1000, 800), (1060, 748), (962, 744)], "#7d6a50", 26)
    b += shadow(690, 800, 90) + marusia(690, 780, f=sit, h=260, mood="calm", arm=(70, -40)) + flowers(86, 740, 800, 730, 758, 7)
    b += shadow(420, 830) + vasya(420, 790, f=sit, h=340, mood="smile", arm=(130, -70))
    b += "".join(circ(x, y, 17, c) + line(x, y - 17, x + 4, y - 26, "#5a3a20", 4) for x, y, c in ((556, 724, "#c8423a"), (545, 850, "#d8b04a"), (592, 858, "#c8423a")))
    return b


def s_crypt():
    b = vault(91)
    b += shadow(1110, 790, 120) + rect(1020, 720, 130, 70, "#5c5250", 8) + professor(1080, 724, f=sit, h=400, flip=-1, mood="closed", arm=(150, -60)) + path("M880 660 C930 640 980 700 940 750 C900 740 870 710 880 660 Z", "#6a6258") + line(906, 646, 936, 690, "#dfe3e6", 4)
    b += shadow(640, 820, 100) + marusia(640, 790, f=sit, h=300, mood="smile", arm=(100, -90)) + ell(640, 800, 130, 26, "#8a7a60")
    b += shadow(400, 830) + valek(400, 830, h=360, arm=(140, -220), mood="smile")
    b += shadow(180, 800) + vasya(180, 800, h=350, arm=(60, -210), mood="calm")
    b += circ(244, 586, 20, "#c8423a") + line(244, 566, 250, 554, "#5a3a20", 4)
    return b


def s_caught():
    b = vault(101, floor="#524c48")
    b += shadow(830, 850, 130) + tyburtsy(820, 850, h=560, arm=(190, -430), arm2=(-60, -250), stoop=10, mood="smile")
    # Vasya held up by one leg, head down
    hx, hy = 820 + 190, 850 - 430
    b += limb([(hx, hy), (hx + 60, hy + 80), (hx + 70, hy + 130)], "#2f2e36", 40) + limb([(hx + 70, hy + 130), (hx + 160, hy + 90), (hx + 180, hy + 20)], "#2f2e36", 36) + ell(hx + 186, hy + 6, 17, 30, INK) + circ(hx, hy, 24, SKIN)
    b += path(f"M{hx+30} {hy+120} C{hx+100} {hy+100} {hx+130} {hy+160} {hx+110} {hy+250} L{hx+40} {hy+250} C{hx+20} {hy+200} {hx+10} {hy+150} {hx+30} {hy+120} Z", "#3f6390")
    b += limb([(hx + 50, hy + 220), (hx - 4, hy + 290), (hx + 6, hy + 344)], "#3f6390", 30) + circ(hx + 8, hy + 352, 18, SKIN) + limb([(hx + 96, hy + 226), (hx + 150, hy + 270), (hx + 140, hy + 336)], "#3f6390", 30) + circ(hx + 138, hy + 344, 18, SKIN)
    b += g(face(0, 0, 40, "short", "#9a6a38", mood="stern"), 0, 0).replace('translate(0 0) scale(1.000 1.000)', f'translate({hx+74} {hy+282}) scale(-1 -1)')
    b += shadow(560, 830) + marusia(560, 830, h=260, mood="sad", arm=(110, -190), arm2=(80, -180))
    b += shadow(300, 820) + valek(300, 820, h=380, arm=(52, -302), mood="sad")
    return b


def s_supper():
    b = vault(111, light=False)
    b += rect(80, 300, 300, 420, "#3a3034", 8) + path("M120 720 v-240 q110 -140 220 0 v240 Z", "#171013") + rect(60, 280, 340, 38, "#8a827c", 6)
    b += glow(230, 640, 560, "#ffb050", .75)
    b += line(150, 700, 320, 672, "#4a3020", 24) + line(160, 668, 310, 706, "#5a3a24", 24)
    b += "".join(path(f"M{x-34} 672 C{x-50} 610 {x} 600 {x-6} {y} C{x+30} 600 {x+46} 630 {x+32} 672 Z", c) for x, y, c in ((200, 540, "#e8662a"), (266, 556, "#e8662a"), (232, 584, "#ffc24a")))
    b += line(232, 318, 232, 550, "#57524e", 6) + path("M196 588 q36 -70 72 0", "none", "#57524e", 6)
    b += path("M190 588 q40 40 80 0 q-6 -42 -40 -42 q-34 0 -40 42 Z", "#2a2628")
    b += shadow(1290, 810, 100) + professor(1270, 760, f=sit, h=390, flip=-1, mood="smile", arm=(120, -90))
    b += shadow(940, 800, 130) + rect(870, 726, 130, 80, "#4e4038", 10) + tyburtsy(930, 730, f=sit, h=520, flip=-1, mood="smile", arm=(150, -70))
    b += marusia(850, 690, f=sit, h=210, flip=-1, mood="smile", arm=(60, -70))
    b += shadow(470, 830) + valek(470, 790, f=sit, h=330, arm=(130, -100), mood="smile")
    b += rect(590, 700, 190, 18, "#7a5636", 6) + "".join(line(x, 716, x2, 850, "#5c3f28", 14) for x, x2 in ((614, 592), (686, 690), (756, 780))) + ell(686, 692, 76, 17, "#33302f") + "".join(ell(x, 684, 20, 11, "#8a4a2a") for x in (652, 694, 726))
    b += "".join(path(f"M{x} 666 q-16 -22 0 -44 q16 -22 0 -46", "none", "#e8e4dc", 5, op(.4)) for x in (656, 700, 732))
    b += shadow(1500, 850) + vasya(1495, 820, f=sit, h=330, flip=-1, arm=(120, -70), mood="smile")
    return b


def s_autumn():
    b = vgrad(0, 0, W, 560, "#8aaac4", "#d8dcd0", "#f4dca8") + clouds(121, 8, 30, 220, cols=("#f6f0e0", "#dcd8d4"), k=.8)
    b += glow(1340, 190, 360, "#ffe6a0", .85) + circ(1340, 190, 54, "#fff0be")
    b += hill(500, "#8c8660", 122, 22) + "".join(poplar(x, 530, .55, x, ("#b9902e", "#cfa63c", "#96762a")) for x in (980, 1050, 1110)) + house(860, 540, .6, "#d9cdb0", "#8d4a3a")
    b += hill(620, "#a8904a", 123, 14) + chapel(310, 640, 1.05) + rect(0, 660, W, 240, "#a8904a") + tufts(124, 660, 890, 200, ("#c0a85c", "#86703a"))
    yellow = ("#e0a830", "#f0c44a", "#c97c28")
    b += birch(640, 720, 1.15, 125, yellow) + birch(1480, 780, 1.35, 127, yellow)
    r = R(128)
    b += "".join(ell(r.uniform(0, W), r.uniform(80, 890), 9, 5, r.choice(yellow), f'transform="rotate(0)"') for _ in range(170))
    b += shadow(1060, 830, 200) + path("M880 830 C920 780 1190 776 1250 826 C1170 866 960 868 880 830 Z", "#8a4a44")
    b += marusia(1020, 800, f=sit, h=280, mood="smile", arm=(70, -110)) + path("M980 800 C1020 760 1110 780 1140 826 L990 842 Z", "#6a6e8a")
    b += valek(810, 790, f=sit, h=330, arm=(130, -90), mood="smile")
    b += shadow(1310, 830) + vasya(1310, 800, f=sit, h=320, flip=-1, arm=(130, -100), mood="smile")
    b += flowers(129, 1150, 1180, 700, 720, 3)
    return b


def s_doll():
    b = vault(131)
    b += rect(470, 700, 620, 60, "#5a4432", 8) + line(500, 756, 500, 830, "#3f2e22", 18) + line(1060, 756, 1060, 830, "#3f2e22", 18)
    b += ell(580, 680, 92, 40, "#d9d2c0")
    b += g(face(0, 0, 58, "girl", "#e3c47a", mood="smile"), 640, 640)
    b += path("M680 650 C800 610 1010 640 1090 710 L660 716 C640 700 650 670 680 650 Z", "#7a5a58")
    b += doll(790, 650, 1.55, -12) + limb([(700, 672), (750, 700), (790, 648)], "#a9a08c", 26) + circ(794, 644, 15, SKIN)
    b += shadow(1210, 830, 110) + vasya(1220, 790, f=sit, h=400, flip=-1, mood="smile", arm=(150, -110))
    b += shadow(280, 820) + valek(280, 820, h=390, arm=(130, -200), mood="smile")
    b += glow(690, 600, 360, "#ffdca0", .35)
    return b


def s_study():
    b = vgrad(0, 0, W, 680, "#3b4a44", "#2e3a36") + "".join(rect(x, 0, 10, 680, "#34423d") for x in range(40, W, 90))
    b += rect(60, 90, 300, 600, "#4a3022", 6)
    r = R(141)
    for row in range(4):
        x = 82
        while x < 330:
            w = r.uniform(18, 34)
            b += rect(x, 120 + row * 140 + r.uniform(0, 20), w - 3, 110 - r.uniform(0, 8), r.choice(("#7a3a32", "#35556a", "#8a7440", "#4a5a3a")))
            x += w
        b += rect(60, 232 + row * 140, 300, 14, "#6a4630")
    b += rect(1270, 110, 250, 580, "#6b4a32") + rect(1294, 134, 202, 556, "#c9b486")
    b += rect(0, 680, W, 220, "#5c3c2a") + "".join(line(0, y, W, y, "#4a2f20", 4) for y in (716, 776, 852))
    b += rect(400, 570, 330, 28, "#7a5232", 6) + rect(422, 596, 286, 170, "#5e3e28") + rect(470, 520, 16, 52, GOLD) + path("M436 524 q42 -56 84 0 Z", "#3f7a52") + glow(478, 540, 280, "#ffd484", .7) + rect(580, 556, 90, 14, "#efe6d2") + rect(590, 542, 80, 12, "#dcd0b4")
    b += shadow(830, 840, 90) + stand(830, 840, 560, "#242432", legs="#1c1c26", hc="#3f322a", beard="#3f322a", mood="stern", long=True, arm=(130, -300))
    b += shadow(1010, 840) + vasya(1005, 840, h=330, flip=-1, mood="stern", arm=(50, -130))
    b += shadow(1330, 830, 110) + tyburtsy(1330, 830, h=520, flip=-1, stoop=50, arm=(170, -300), mood="calm")
    b += doll(1152, 540, 1.3, 8) + circ(1160, 530, 20, SKIN)
    return b


def s_grave():
    b = vgrad(0, 0, W, 540, "#8cb8d8", "#d8e8dc", "#f6ecc8") + clouds(151, 9, 30, 200, cols=("#fbf8ee", "#e4ecea"), k=.8)
    b += hill(450, "#92a878", 152, 20) + "".join(poplar(x, 500, .6, x) for x in (90, 160, 620)) + "".join(house(x, 500 + d, .65, c, rf) for x, d, c, rf in ((270, 0, "#e2d8bc", "#8d4a3a"), (430, 16, "#cdbf9e", "#56605c"), (760, 6, "#d6c8a6", "#7a4438")))
    b += ell(560, 560, 420, 34, "#9cbccc") + reeds(153, 570, 150, 340, 30)
    b += hill(620, "#86a455", 154, 16) + rect(0, 660, W, 240, "#86a455") + tufts(155, 650, 890, 230, ("#a0bc64", "#66843c"))
    b += birch(980, 730, 1.3, 156) + birch(1470, 760, 1.5, 158)
    b += path("M1030 790 C1060 720 1290 716 1330 790 Z", "#5f8a3c") + cross(1330, 790, 1.5, 0, "#6a5444") + flowers(159, 1070, 1290, 742, 792, 46)
    b += "".join(line(x, 830, x, 756, "#eee8da", 10) for x in range(1000, 1390, 48)) + line(994, 776, 1390, 776, "#eee8da", 8) + line(994, 808, 1390, 808, "#eee8da", 8)
    b += shadow(430, 830, 100) + stand(430, 830, 1, "#3f6390") if False else ""
    b += shadow(500, 830, 110) + sit(470, 770, 430, "#3f6390", legs="#2f2e36", hc="#9a6a38", mood="calm", arm=(150, -60))
    b += shadow(720, 830, 100) + marusia(700, 770, f=sit, h=370, coat="#e8e2d4", mood="smile", arm=(100, -100)) + rect(764, 660, 60, 44, "#8a3a32", 4) + line(794, 660, 794, 704, "#efe6d2", 3)
    return b


PICTURES = {"1_castle": s_castle, "2_street": s_street, "2_barrel": s_barrel, "3_garden": s_garden, "3_mill": s_mill, "4_window": s_window,
            "4_chapel": s_chapel, "5_meadow": s_meadow, "6_crypt": s_crypt, "7_caught": s_caught, "7_supper": s_supper, "8_autumn": s_autumn,
            "9_doll": s_doll, "9_study": s_study, "10_grave": s_grave}


def cover(title, author, sub, size):
    b = vgrad(0, 0, 3000, 3000, "#28304e", "#28304e", "#a9707a", "#e2a870", "#3a3a2c")
    b += glow(1500, 2050, 1200, "#ffd890", .7) + circ(2440, 1330, 90, "#f6e6c0")
    b += path("M0 2420 C600 2320 900 2080 1500 2060 C2100 2040 2500 2330 3000 2380 L3000 3000 L0 3000 Z", "#3c4630")
    b += chapel(1500, 2100, 2.3, "#b0a290", "#54383a")
    b += "".join(cross(x, y, 2.2, t, "#2e2620") for x, y, t in ((420, 2390, -12), (640, 2300, 8), (2420, 2320, -8), (2680, 2430, 13)))
    b += path("M0 2700 C700 2600 2300 2600 3000 2700 L3000 3000 L0 3000 Z", "#2c3424")
    b += shadow(1250, 2760, 200) + vasya(1250, 2760, h=250, s=2.9, arm=(96, -118), mood="calm")
    b += shadow(1720, 2760, 160) + marusia(1720, 2760, h=190, s=2.9, flip=-1, arm=(64, -84), arm2=(30, -96), mood="smile")
    b += doll(1650, 2500, 2.0, 6)
    t = '<g font-family="Lora, Georgia, serif" text-anchor="middle">'
    t += f'<text x="1500" y="300" font-size="100" letter-spacing="24" fill="#e3c27a">{author}</text>'
    t += f'<text x="1500" y="680" font-size="{size}" font-weight="700" fill="{CREAM}">{title}</text>'
    t += rect(1270, 800, 460, 7, GOLD) + rect(1370, 832, 260, 3, GOLD) + f'<text x="1500" y="970" font-size="88" letter-spacing="18" fill="{CREAM}">{sub}</text></g>'
    return svg(b + t, 3000, 3000, vignette=False)


if __name__ == "__main__":
    os.makedirs("art", exist_ok=True)
    for name, f in PICTURES.items():
        gb._ids[0] = 0
        open(f"art/{name}.svg", "w", encoding="utf-8").write(svg(f()))
    for fn, a in (("cover", ("In Bad Company", "VLADIMIR KOROLENKO", "A STORY · 1885", 300)), ("cover_ru", ("В дурном обществе", "ВЛАДИМИР КОРОЛЕНКО", "ПОВЕСТЬ · 1885", 280))):
        gb._ids[0] = 0
        open(f"art/{fn}.svg", "w", encoding="utf-8").write(cover(*a))
    print(len(PICTURES), "pictures + 2 covers")
