#!/usr/bin/env python3
"""The illustrations of The Nose: art/*.svg (1600x900) and the two covers (3000x3000). A bright, comic Petersburg of March and April: the barber's
kitchen, the bridge, the Kazan colonnade, offices and lodgings; the Nose is a tidy, dignified gentleman in a gold-embroidered uniform; the major
without his nose simply has a smooth face. Nothing grotesque, no words in the pictures (they serve both languages). Run here, then render.py."""
import math, os, random

W, H = 1600, 900
INK, GOLD, LAMP, RED, CREAM = "#1d1826", "#d2a24c", "#ffd488", "#a8423a", "#f4ead2"
SKIN, WOOD, WOOD2, GREEN, NAVY = "#eebf9b", "#8a4b32", "#5c3022", "#2f5a4c", "#27355e"
NOSEC, NOSED = "#efb795", "#c9826a"


def R(s): return random.Random(s)
def op(o): return f'opacity="{o}"'
def rect(x, y, w, h, f, rx=0, e=""): return f'<rect x="{x:.0f}" y="{y:.0f}" width="{w:.0f}" height="{h:.0f}" rx="{rx}" fill="{f}" {e}/>'
def circ(x, y, r, f, e=""): return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{f}" {e}/>'
def ell(x, y, rx, ry, f, e=""): return f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{rx:.1f}" ry="{ry:.1f}" fill="{f}" {e}/>'
def path(d, f="none", s=None, w=0, e=""):
    st = f' stroke="{s}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"' if s else ""
    return f'<path d="{d}" fill="{f}"{st} {e}/>'
def poly(pts, f, e=""): return path("M" + " L".join(f"{x:.0f} {y:.0f}" for x, y in pts) + " Z", f, e=e)
def line(x1, y1, x2, y2, s, w, e=""): return path(f"M{x1:.0f} {y1:.0f} L{x2:.0f} {y2:.0f}", "none", s, w, e)
def g(inner, x=0, y=0, s=1.0, flip=1, e="", rot=0):
    return f'<g transform="translate({x:.0f} {y:.0f}) rotate({rot}) scale({s*flip:.3f} {s:.3f})" {e}>{inner}</g>'


_ids = [0]
def sky(c1, c2, x=0, y=0, w=W, h=H):
    _ids[0] += 1
    i = f"g{_ids[0]}"
    return (f'<defs><linearGradient id="{i}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient></defs>'
            + rect(x, y, w, h, f"url(#{i})"))


def glow(x, y, r, col=LAMP, o=0.6):
    _ids[0] += 1
    i = f"r{_ids[0]}"
    return (f'<defs><radialGradient id="{i}"><stop offset="0" stop-color="{col}" stop-opacity="{o}"/><stop offset=".45" stop-color="{col}" stop-opacity="{o*.35:.2f}"/>'
            f'<stop offset="1" stop-color="{col}" stop-opacity="0"/></radialGradient></defs>' + circ(x, y, r, f"url(#{i})"))


def svg(body, w=W, h=H, vignette=True):
    v = ""
    if vignette:
        v = (f'<defs><radialGradient id="vig" cx=".5" cy=".48" r=".75"><stop offset=".6" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#120a10" stop-opacity=".42"/></radialGradient></defs>'
             f'<rect width="{w}" height="{h}" fill="url(#vig)"/>')
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">{body}{v}</svg>'


# ---------------------------------------------------------------- people (feet at 0,0; about 400 high; facing right)
def arm(side, hand, col, bend=40):
    sx = 44 * side
    hx, hy = hand
    mx, my = (sx + hx) / 2 + bend * side, (-270 + hy) / 2 + 22
    return path(f"M{sx} -268 Q{mx:.0f} {my:.0f} {hx} {hy}", "none", col, 28) + circ(hx, hy, 15, SKIN)


def face(mood="calm", nose=True, glasses=False):
    """Features on a head of radius 50 centred at 0,0, turned a little to the right."""
    b = ""
    big = mood == "shock"
    for x in (-6, 28):
        if mood == "shut":
            b += path(f"M{x-8} -8 q8 7 16 0", "none", INK, 4)
        else:
            b += (circ(x, -8, 11, "#fff") if big else "") + circ(x + 2, -7, 5 if not big else 4.5, INK)
    brow = {"calm": (-24, -24), "shock": (-34, -34), "sad": (-20, -30), "angry": (-30, -19), "happy": (-27, -27), "shut": (-22, -22)}[mood]
    b += line(-16, brow[0], 4, brow[1], "#5a3a28", 5) + line(19, brow[1], 40, brow[0], "#5a3a28", 5)
    if nose:
        b += path("M14 -2 Q40 14 34 20 Q26 26 14 21", NOSEC, NOSED, 4)
    else:                    # a perfectly smooth place, like a pancake
        b += ell(17, 9, 15, 13, "#f8d4b4") + path("M9 2 q6 -4 13 -1", "none", "#fff4e4", 3)
    mouth = {"calm": "M6 33 q12 5 24 0", "shock": None, "sad": "M6 38 q12 -10 24 0", "angry": "M5 37 q13 -8 26 -1", "happy": "M0 29 q17 22 36 0 Z", "shut": "M6 33 q12 6 24 0"}[mood]
    b += ell(17, 36, 8, 11, "#6a2a30") if mouth is None else path(mouth, "#6a2a30" if mood == "happy" else "none", "#7a3a34", 4)
    if glasses:
        b += "".join(circ(x, -7, 15, "none", f'stroke="{INK}" stroke-width="4"') for x in (-6, 29)) + line(9, -8, 14, -8, INK, 4)
    return b


def man(coat=NAVY, hair="#6a4528", mood="calm", nose=True, whiskers=True, glasses=False, hat=None, bald=False, hands=((-66, -150), (66, -150)),
        legs="#2a2430", buttons=GOLD, belly=0, tails=True, vest=CREAM):
    b = rect(-36, -150, 28, 148, legs) + rect(10, -150, 28, 148, legs) + ell(-16, -5, 34, 11, INK) + ell(34, -5, 34, 11, INK)
    hem = -100 if tails else -140
    b += path(f"M-54 -286 Q0 -310 54 -286 Q{66+belly} -200 {62+belly*.4:.0f} {hem} Q0 {hem+18} -62 {hem} Q-66 -200 -54 -286 Z", coat)
    b += poly([(-22, -296), (2, -222), (26, -296)], vest) + "".join(circ(4 + dx, y, 6, buttons) for dx in (-22, 22) for y in (-214, -184, -154))
    b += poly([(-14, -298), (2, -278), (18, -298)], "#fffaf0")
    b += arm(-1, hands[0], coat) + arm(1, hands[1], coat)
    h = circ(0, 0, 50, SKIN) + ell(-40, 6, 10, 14, "#e0a886")
    if bald:
        h += path("M-50 6 Q-60 -34 -30 -42 Q-40 -16 -34 20 Z", hair)
    else:
        h += path("M-50 4 Q-60 -58 4 -56 Q56 -56 50 -18 Q30 -38 6 -34 Q-6 -44 -20 -30 Q-34 -26 -34 4 Z", hair)
    if whiskers:
        h += path("M-34 -8 Q-42 36 -2 40 Q12 38 10 26 Q-14 24 -18 -6 Z", hair)
    h += face(mood, nose, glasses)
    if hat == "tricorn":
        h += path("M-74 -34 Q-40 -96 4 -92 Q52 -96 78 -34 Q4 -58 -74 -34 Z", "#191622") + path("M-62 -38 Q4 -60 66 -38", "none", GOLD, 4) + circ(4, -68, 9, GOLD)
    elif hat == "plume":
        h += plumed_hat()
    elif hat == "top":
        h += rect(-36, -112, 74, 68, "#25202e", 6) + ell(2, -46, 62, 11, "#25202e") + rect(-36, -62, 74, 10, RED)
    elif hat == "cap":
        h += path("M-52 -34 Q-40 -84 20 -78 Q58 -68 52 -34 Z", "#4a4254") + path("M24 -36 q40 0 46 12 q-26 6 -48 -4 Z", "#231f2c")
    return b + g(h, 2, -344)


def plumed_hat():
    p = path("M-66 -36 Q-30 -88 10 -86 Q56 -88 78 -36 Q6 -62 -66 -36 Z", "#1c2142") + path("M-56 -40 Q6 -62 68 -40", "none", GOLD, 6)
    for i, (dx, dy) in enumerate(((-46, -40), (-20, -52), (8, -56))):
        p += path(f"M4 -78 Q{dx} {-128+dy*.2:.0f} {dx-24} {-84+i*3}", "none", "#fdfbf4", 16)
    return p


def woman(dress="#c8607a", hair="#4a2c1c", mood="calm", cap=None, hands=((-62, -170), (62, -170)), apron=None):
    b = path("M-42 -270 Q0 -290 42 -270 L50 -220 Q96 -90 104 -4 Q0 18 -104 -4 Q-96 -90 -50 -220 Z", dress)
    b += path("M-88 -36 Q0 -12 88 -36", "none", "#ffffff", 5, op(.4))
    if apron:
        b += path("M-28 -210 L28 -210 L56 -50 Q0 -36 -56 -50 Z", apron)
    b += arm(-1, hands[0], dress) + arm(1, hands[1], dress) + ell(-46, -268, 28, 22, dress) + ell(46, -268, 28, 22, dress)
    h = circ(0, -2, 46, SKIN) + path("M-48 6 Q-58 -58 4 -52 Q54 -50 46 -6 Q30 -34 4 -30 Q-26 -30 -34 -4 Q-34 22 -48 6 Z", hair) + circ(-42, -30, 22, hair)
    h += face(mood, True, False)
    if cap:
        h += path("M-56 -14 Q-60 -78 4 -70 Q54 -70 52 -24 Q8 -54 -56 -14 Z", cap) + "".join(circ(x, y, 9, cap) for x, y in ((-54, -14), (-34, -30), (-10, -42), (16, -46), (40, -36)))
    return b + g(h, 0, -330)


def nose_head(mood="calm", pimple=True, eyes=True):
    """The Nose's head, centred at 0,0, about 190 high, in profile to the right."""
    b = path("M-34 -96 C8 -104 18 -52 50 -20 C96 14 88 62 46 62 C36 82 -2 82 -16 64 C-60 74 -78 30 -54 4 C-62 -36 -62 -86 -34 -96 Z", NOSEC, NOSED, 6)
    b += path("M-14 62 C-34 32 -8 8 14 26", "none", NOSED, 7) + ell(22, 62, 17, 8, "#8a4a42") + path("M-24 -76 C0 -78 12 -40 34 -18", "none", "#fbd9bd", 10)
    if eyes:
        y = -36
        for x in (-30, 4):
            b += circ(x, y, 7, INK) if mood != "shut" else path(f"M{x-9} {y} q9 8 18 0", "none", INK, 5)
        tilt = 12 if mood == "angry" else 0
        b += line(-44, y - 20, -20, y - 22 + tilt, "#6a3a28", 6) + line(-6, y - 22 + tilt, 18, y - 20, "#6a3a28", 6)
        b += path("M-24 36 q12 8 26 -2", "none", "#8a3a34", 5)
    if pimple:
        b += circ(60, 26, 7, "#d8645c")
    return b


def nose_man(coat="#1f4a3a", mood="calm", hands=((-70, -150), (70, -150)), hat=True, sword=True):
    """The state councillor: gold embroidery, high stand-up collar, chamois breeches, a sword, a plumed hat."""
    b = rect(-36, -156, 28, 100, "#d9c08a") + rect(10, -156, 28, 100, "#d9c08a") + rect(-38, -64, 32, 60, INK) + rect(8, -64, 32, 60, INK) + ell(-16, -5, 36, 11, INK) + ell(34, -5, 36, 11, INK)
    if sword:
        b += line(-48, -180, -118, -30, "#c9ccd6", 9) + line(-64, -176, -28, -192, GOLD, 12)
    b += path("M-60 -286 Q0 -312 60 -286 Q72 -200 70 -108 Q0 -90 -70 -108 Q-72 -200 -60 -286 Z", coat)
    for y in (-262, -228, -194, -160):
        b += path(f"M-30 {y} q16 -12 32 0 q16 12 32 0", "none", GOLD, 6) + circ(2, y, 7, "#ffe09a")
    b += path("M-66 -116 Q0 -98 66 -116", "none", GOLD, 9)
    b += arm(-1, hands[0], coat) + arm(1, hands[1], coat)
    b += "".join(ell(x, -282, 30, 13, GOLD) + "".join(line(x + d, -278, x + d, -256, GOLD, 4) for d in (-18, -6, 6, 18)) for x in (-56, 56))
    b += g(nose_head(mood), 6, -382)
    b += path("M-56 -292 L-62 -366 Q-30 -336 4 -320 Q36 -332 58 -352 L56 -292 Q0 -268 -56 -292 Z", coat, GOLD, 6)
    if hat:
        b += g(plumed_hat(), -16, -428, 1.05)
    return b


def little_nose(x, y, s=1.0, rot=0, eyes=False):
    return g(nose_head("calm", True, eyes), x, y, s, rot=rot)


def kovalyov(mood="calm", nose=True, **kw):
    kw.setdefault("coat", "#31528a")
    kw.setdefault("hair", "#7a4a22")
    return man(mood=mood, nose=nose, **kw)


def barber(mood="calm", **kw):
    kw.setdefault("coat", "#37323c")
    b = man(mood=mood, hair="#8a7a6a", bald=True, whiskers=False, buttons="#8a8494", vest="#cfc3a8", **kw)
    r = R(7)
    b += "".join(ell(r.uniform(-44, 44), r.uniform(-250, -120), r.uniform(8, 16), r.uniform(5, 10), r.choice(("#7a6038", "#8a8890", "#9a7a40")), op(.7)) for _ in range(12))
    b += "".join(circ(2 + r.uniform(-22, 30), -344 + r.uniform(26, 44), 2.2, "#7a6458") for _ in range(26))
    return b


def officer(mood="calm", glasses=False, **kw):
    kw.setdefault("hat", "tricorn")
    return man("#244434", hair="#3a2418", mood=mood, glasses=glasses, **kw) + line(-52, -180, -112, -40, "#c9ccd6", 8) + line(-58, -190, 60, -190, "#7a2a26", 14)


def prask(mood="angry", **kw):
    kw.setdefault("dress", "#7a4a8a")
    return woman(mood=mood, hair="#6a3a28", cap="#f6f0e4", apron="#e8dcc4", **kw)


# ---------------------------------------------------------------- things
def room(wall, floor, fy=660, dado=CREAM, stripes=True):
    b = rect(0, 0, W, H, wall)
    if stripes:
        b += "".join(rect(x, 0, 34, fy, "#ffffff", 0, op(.07)) for x in range(20, W, 120))
    b += rect(0, fy - 24, W, 24, dado, 0, op(.85)) + rect(0, fy, W, H - fy, floor)
    b += "".join(line(x, fy, x + (x - 800) * .45, H, "#00000030", 4) for x in range(-100, 1800, 170))
    return b


def window(x, y, w, h, c1="#9cc4e6", c2="#e8eef0", curtain=RED, view=""):
    b = rect(x - 18, y - 18, w + 36, h + 36, CREAM) + sky(c1, c2, x, y, w, h) + view
    b += line(x + w / 2, y, x + w / 2, y + h, CREAM, 12) + line(x, y + h * .42, x + w, y + h * .42, CREAM, 10) + rect(x - 34, y + h + 10, w + 68, 20, CREAM)
    if curtain:
        b += path(f"M{x-40} {y-26} L{x+70} {y-26} Q{x+50} {y+h*.5} {x-4} {y+h*.7} L{x-40} {y+h+30} Z", curtain)
        b += path(f"M{x+w+40} {y-26} L{x+w-70} {y-26} Q{x+w-50} {y+h*.5} {x+w+4} {y+h*.7} L{x+w+40} {y+h+30} Z", curtain)
    return b


def table(x, y, w, h, col=WOOD):
    return rect(x + 18, y, 24, h, WOOD2) + rect(x + w - 42, y, 24, h, WOOD2) + rect(x, y - 16, w, 40, col, 8) + rect(x, y - 16, w, 10, "#ffffff", 4, op(.18))


def cloth_table(x, y, w, h, col="#e9e0cc"):
    return path(f"M{x} {y} L{x+w} {y} L{x+w+22} {y+h} L{x-22} {y+h} Z", col) + "".join(line(x + w * i / 6, y + 10, x + w * i / 6 + (i - 3) * 8, y + h, "#00000018", 8) for i in range(1, 6)) + rect(x - 6, y - 14, w + 12, 22, "#fbf5e6", 8)


def chair(col=RED):
    return rect(-80, -330, 40, 330, WOOD2, 14) + rect(-60, -310, 30, 150, col, 12) + rect(-80, -160, 170, 34, col, 12) + rect(66, -130, 20, 130, WOOD2)


def armchair(col="#8a3a36"):
    return path("M-150 -90 L-140 -380 Q0 -460 140 -380 L150 -90 Z", col) + rect(-190, -200, 80, 190, col, 36) + rect(110, -200, 80, 190, col, 36) + rect(-130, -130, 260, 60, "#a8504a", 20) + rect(-150, -30, 30, 30, WOOD2) + rect(120, -30, 30, 30, WOOD2)


def loaf(x, y, s=1.0):
    return g(ell(0, 0, 92, 50, "#c98a3c") + ell(-6, -12, 76, 30, "#e2a850") + "".join(path(f"M{d} -34 q18 10 14 30", "none", "#f6d08a", 8) for d in (-46, -12, 22)), x, y, s)


def onion(x, y, s=1.0):
    return g(circ(0, 0, 30, "#d9a54a") + path("M-6 -28 q6 -22 14 -28 M2 -28 q0 -18 -10 -26", "none", "#8a9a4a", 6) + path("M-10 -26 q-18 26 2 52 M10 -26 q18 26 -2 52", "none", "#b07a28", 3), x, y, s)


def candle(x, y, s=1.0, lit=True):
    b = rect(-30, -8, 60, 12, GOLD, 5) + rect(-8, -26, 16, 22, GOLD) + rect(-12, -96, 24, 72, CREAM, 5)
    if lit:
        b += glow(0, -128, 190, LAMP, .75) + path("M0 -158 Q20 -122 0 -102 Q-20 -122 0 -158 Z", "#ffcf5a") + ell(0, -116, 6, 10, "#fff6d0")
    return g(b, x, y, s)


def mirror(x, y, w, h, inner="", frame=GOLD):
    _ids[0] += 1
    i = f"c{_ids[0]}"
    return (ell(x, y, w / 2 + 20, h / 2 + 20, frame) + f'<defs><clipPath id="{i}"><ellipse cx="{x}" cy="{y}" rx="{w/2}" ry="{h/2}"/></clipPath></defs>'
            + f'<g clip-path="url(#{i})">' + rect(x - w / 2, y - h / 2, w, h, "#bfd6de") + inner
            + path(f"M{x-w*.38} {y-h*.08} Q{x-w*.28} {y-h*.34} {x-w*.02} {y-h*.4}", "none", "#ffffff", 14, op(.55)) + "</g>")


def bust(mood, nose=False, coat="#f4f0e6"):
    """Head and shoulders of the major, centred on the face, for mirrors and close views."""
    h = path("M-90 150 Q-80 54 0 50 Q80 54 90 150 Z", coat) + circ(0, 0, 50, SKIN) + ell(-40, 6, 10, 14, "#e0a886")
    h += path("M-50 4 Q-60 -58 4 -56 Q56 -56 50 -18 Q30 -38 6 -34 Q-6 -44 -20 -30 Q-34 -26 -34 4 Z", "#7a4a22") + path("M-34 -8 Q-42 36 -2 40 Q12 38 10 26 Q-14 24 -18 -6 Z", "#7a4a22")
    return h + face(mood, nose)


def paper(x, y, w, h, rot=0, lines=5, col=CREAM):
    b = rect(-w / 2, -h / 2, w, h, col, 4) + "".join(line(-w * .38, -h * .3 + i * h * .62 / max(1, lines - 1), w * (.38 if i % 3 else .2), -h * .3 + i * h * .62 / max(1, lines - 1), "#6a5a50", 3) for i in range(lines))
    return g(b, x, y, rot=rot)


def handkerchief(x, y, s=1.0):
    return g(path("M-34 -26 Q0 -38 36 -22 Q46 8 28 36 Q16 22 4 40 Q-12 20 -32 30 Q-44 2 -34 -26 Z", "#fdfbf6", "#c9c2d4", 3), x, y, s)


def house(x, y, w, h, wall, floors=4, cols=4, seed=1, lit=0.0, roof="#4a4254"):
    r = R(seed)
    b = rect(x, y - h, w, h, wall) + rect(x - 8, y - h - 18, w + 16, 22, roof) + "".join(rect(x + r.uniform(10, w - 40), y - h - 44, 18, 28, roof) for _ in range(2))
    cw, fh = w / cols, h / floors
    for i in range(floors):
        for j in range(cols):
            wx, wy = x + j * cw + cw * .24, y - h + i * fh + fh * .22
            c = LAMP if r.random() < lit else "#4c607c"
            b += rect(wx - 5, wy - 7, cw * .52 + 10, 8, CREAM) + rect(wx, wy, cw * .52, fh * .55, c) + line(wx + cw * .26, wy, wx + cw * .26, wy + fh * .55, CREAM, 4)
    return b


def street(sk1="#a8c4dc", sk2="#f0e0cc", base=640, seed=3, pave="#8a828a"):
    b = sky(sk1, sk2)
    x, i = -60, 0
    cols = ("#d9a866", "#c9786a", "#a8b4a0", "#e2c48a", "#9aa8bc", "#d4906a")
    while x < W:
        r = R(seed * 31 + i)
        w, h = r.uniform(260, 380), r.uniform(330, 470)
        b += house(x, base, w, h, cols[(i + seed) % 6], 4, 4, seed + i, 0)
        x += w + 6
        i += 1
    b += rect(0, base, W, H - base, pave) + rect(0, base, W, 26, "#b8b0b4")
    r = R(seed)
    b += "".join(ell(r.uniform(0, W), r.uniform(base + 60, H), r.uniform(20, 60), r.uniform(5, 11), "#c8d4e0", op(.5)) for _ in range(16))
    return b


def lamp_post(x, y, s=1.0):
    return g(line(0, 0, 0, -380, INK, 16) + rect(-22, -14, 44, 18, INK) + poly([(-28, -436), (28, -436), (18, -380), (-18, -380)], "#ffe6a8") + poly([(-40, -436), (0, -466), (40, -436)], INK), x, y, s)


def carriage(col="#6a2a30", window_inner=""):
    b = path("M-190 -250 Q-200 -300 -140 -300 L150 -300 Q200 -300 190 -240 Q180 -90 90 -80 L-100 -80 Q-180 -100 -190 -250 Z", col)
    b += rect(-96, -272, 190, 120, "#c9dce8", 18) + window_inner + path("M-96 -272 Q-60 -240 -96 -180 Z M94 -272 Q58 -240 94 -180 Z", GOLD)
    b += path("M-190 -250 Q0 -220 190 -250", "none", GOLD, 6)
    for x, r in ((-150, 74), (160, 92)):
        b += circ(x, -r, r, "none", f'stroke="{INK}" stroke-width="16"') + "".join(line(x, -r, x + r * math.cos(a), -r + r * math.sin(a), GOLD, 7) for a in (i * math.pi / 4 for i in range(8))) + circ(x, -r, 14, GOLD)
    return b


def horse(col="#8a6a52", mane="#3a281e", shaggy=False):
    b = "".join(line(x, -120, x + dx, -4, col, 24) + rect(x + dx - 16, -14, 32, 16, INK) for x, dx in ((-90, -16), (-50, 14), (60, -10), (100, 26)))
    b += ell(0, -150, 130, 62, col) + path("M70 -176 Q100 -270 140 -300 L186 -270 Q150 -220 120 -130 Z", col) + ell(180, -272, 54, 30, col, 'transform="rotate(28 180 -272)"')
    b += poly([(140, -296), (144, -334), (166, -300)], col) + circ(170, -286, 6, INK) + path("M142 -300 Q96 -270 84 -190", "none", mane, 22) + path("M-124 -170 Q-190 -150 -176 -60", "none", mane, 26)
    if shaggy:
        r = R(9)
        b += "".join(line(x := r.uniform(-110, 110), y := r.uniform(-160, -96), x + r.uniform(-8, 8), y + 34, "#b0947a", 5) for _ in range(46))
    return b


def dog(col="#2c2630", ear="#1c1820"):
    """A poodle, paws at 0,0, facing right."""
    b = "".join(rect(x, -60, 12, 56, col, 6) + circ(x + 6, -8, 13, col) for x in (-52, -30, 24, 44))
    b += ell(-6, -72, 56, 30, col) + "".join(circ(x, y, 24, col) for x, y in ((30, -84), (12, -90), (44, -70))) + path("M-58 -82 Q-80 -100 -76 -122", "none", col, 9) + circ(-76, -128, 16, col)
    b += circ(60, -126, 30, col) + ell(86, -116, 22, 14, col) + circ(104, -118, 7, "#8a4a42") + circ(68, -134, 6, "#fff") + circ(70, -134, 3, INK)
    b += circ(46, -154, 18, col) + circ(62, -162, 18, col) + ell(40, -112, 14, 28, ear)
    return b


def chandelier(x, y):
    b = line(x, 0, x, y, GOLD, 6) + path(f"M{x-130} {y+10} Q{x} {y+90} {x+130} {y+10}", "none", GOLD, 9)
    for dx in (-130, -66, 66, 130):
        yy = y + 10 + 38 * (1 - (dx / 130) ** 2)
        b += glow(x + dx, yy - 36, 56, LAMP, .8) + rect(x + dx - 5, yy - 30, 10, 32, CREAM) + ell(x + dx, yy - 40, 6, 11, "#ffd36a")
    return b


def columns(x0, x1, y0, y1, n, col="#d8c4a4"):
    b = rect(x0 - 40, y0 - 70, x1 - x0 + 80, 70, col) + rect(x0 - 60, y0 - 90, x1 - x0 + 120, 24, "#e8d8bc")
    for i in range(n):
        x = x0 + (x1 - x0) * i / (n - 1)
        b += rect(x - 34, y0, 68, y1 - y0, col) + "".join(line(x + d, y0 + 20, x + d, y1 - 20, "#00000022", 5) for d in (-16, 0, 16))
        b += rect(x - 46, y0 - 6, 92, 24, "#e8d8bc", 8) + rect(x - 46, y1 - 20, 92, 24, "#e8d8bc", 6)
    return b


def mist(seed, y0=0, y1=H, n=26, o=.2):
    r = R(seed)
    return "".join(ell(r.uniform(-100, W + 100), r.uniform(y0, y1), r.uniform(160, 380), r.uniform(40, 100), "#eef0f6", op(o)) for _ in range(n))


def bridge_scene(seed=5):
    b = sky("#9cb8d4", "#f0dcc4")
    x = 0
    for i in range(9):
        r = R(seed + i)
        w, h = r.uniform(160, 220), r.uniform(110, 180)
        b += house(x, 430, w, h, ("#a8a4bc", "#bcaaa4", "#9cb0b4")[i % 3], 3, 3, i, 0, "#6a6478")
        x += w
    b += poly([(1210, 260), (1224, 60), (1238, 260)], GOLD) + rect(1180, 250, 90, 100, "#b8a89c")
    b += rect(0, 430, W, 470, "#5a7a94")
    r = R(seed)
    b += "".join(path(f"M{(x := r.uniform(0, W)):.0f} {(y := r.uniform(450, 880)):.0f} q30 -10 60 0", "none", "#a8c4d8", 5, op(.7)) for _ in range(60))
    b += "".join(poly([(x, y), (x + 70, y - 14), (x + 130, y + 6), (x + 60, y + 20)], "#e8eef4") for x, y in ((90, 500), (1300, 520), (1100, 470)))
    deck = 690
    b += rect(0, deck, W, 210, "#8c7a70") + "".join(line(x, deck, x - 40, H, "#00000028", 4) for x in range(0, 1700, 90))
    rail = rect(0, 560, W, 22, "#4a3a34") + "".join(rect(x, 576, 18, 116, "#4a3a34") for x in range(10, W, 76))
    return b, rail


def sugarloaf(x, y, s=1.0):
    return g(path("M-46 0 Q-34 -100 -8 -146 Q0 -156 8 -146 Q34 -100 46 0 Q0 14 -46 0 Z", "#fbfaf6") + path("M-40 -48 Q0 -36 40 -48 L46 -4 Q0 12 -46 -4 Z", "#3a5a9c") + path("M-14 -130 Q-26 -100 -30 -60", "none", "#d8dce8", 6), x, y, s)


def shelf_clutter(x, y, w):
    r = R(int(x + y))
    b = rect(x, y, w, 16, WOOD2)
    cx = x + 14
    while cx < x + w - 40:
        bw, bh = r.uniform(18, 34), r.uniform(60, 104)
        b += rect(cx, y - bh, bw, bh, r.choice(("#7a2f30", "#2f4a6a", "#5a6a38", "#a8803c")), 3)
        cx += bw + 4
    return b


def bed(x, y):
    return g(rect(-20, -300, 36, 300, WOOD2, 12) + rect(520, -190, 32, 190, WOOD2, 10) + rect(0, -120, 530, 80, WOOD) + ell(90, -158, 90, 38, "#fbf7ec") +
             path("M150 -130 Q200 -190 320 -170 Q460 -160 530 -130 L530 -90 L150 -90 Z", "#c0586a") + "".join(line(x_, -168, x_ - 20, -92, "#e8a0a8", 6) for x_ in range(240, 520, 70)), x, y)


def kitchen(wall="#b9895c"):
    b = room(wall, "#7a4c34", 660, "#e8d8b4")
    st = rect(0, 0, 360, 520, "#eee4d0", 14) + path("M70 520 L70 330 Q180 200 290 330 L290 520 Z", "#3a2018") + glow(180, 470, 130, "#ff9a3c", .95) + path("M130 520 q10 -80 40 -40 q18 -90 46 -20 q30 -30 22 60 Z", "#ffb040")
    st += rect(-20, -30, 400, 40, "#cfc0a4") + "".join(rect(x, y, 70, 40, "none", 4, 'stroke="#7a9ab4" stroke-width="6"') for x in (30, 146, 262) for y in (60, 130))
    return b + g(st, 80, 190) + window(1220, 100, 250, 300, "#a8c8e4", "#f4e4c8", "#4a7a6a")


# ---------------------------------------------------------------- the pictures
def p01():
    b = kitchen()
    b += bed(900, 840)
    b += g(circ(0, 0, 48, SKIN) + path("M-48 -4 Q-52 -38 -22 -44 Q-36 -20 -34 14 Z", "#8a7a6a") + face("shut", True) + path("M-40 -42 Q-10 -104 56 -60 Q28 -58 36 -34 Q0 -56 -40 -42 Z", "#e8e0d0") + circ(58, -58, 14, RED), 996, 650, 1.15, -1)
    b += path("M870 560 q-30 -30 -4 -56 q26 -26 2 -54 M930 540 q-20 -26 0 -48 q20 -22 4 -44", "none", "#fff4dc", 10, op(.8))
    b += g(prask("calm", hands=((50, -200), (120, -196))), 520, 840, 1.15)
    b += g(rect(-10, 0, 220, 14, WOOD2, 5) + loaf(60, -28, .8) + loaf(168, -24, .62), 628, 618)
    for x in (560, 640, 720):
        b += path(f"M{x+100} 540 q-24 -30 0 -56 q24 -26 4 -52", "none", "#ffffff", 8, op(.55))
    return b


def p02():
    b = kitchen("#a87c58")
    m = barber("shock", hands=((-30, -190), (110, -196)), tails=True)
    b += g(m, 640, 870, 1.5)
    b += cloth_table(480, 660, 760, 240)
    half = ell(0, 0, 130, 70, "#c98a3c") + ell(0, -8, 110, 56, "#fbe7bc")
    b += g(half, 900, 608, 1.15, rot=-8) + g(half, 1190, 628, .95, rot=18) + little_nose(902, 590, .72, -10) + glow(900, 590, 190, "#fff4c8", .45)
    b += onion(540, 622, 1.2) + onion(606, 640, 1.0) + ell(1350, 646, 46, 16, "#cfd4dc") + ell(1350, 636, 30, 12, "#ffffff")
    b += line(756, 574, 830, 536, "#d8dce8", 14) + line(730, 586, 758, 573, WOOD2, 22)
    b += g(path("M-40 -90 L40 -90 L54 0 L-54 0 Z", "#cfd4dc") + path("M40 -70 q50 4 30 44", "none", "#cfd4dc", 12) + rect(-30, -112, 60, 24, "#a8acb8", 8), 1290, 580, .9)
    for x, y in ((820, 470), (990, 470), (902, 440)):
        b += line(x, y, x + (x - 902) * .35, y - 36, "#fff4c8", 8)
    return b


def p03():
    b = kitchen("#b0705c")
    b += g(prask("angry", hands=((-70, -190), (170, -310))), 640, 860, 1.4)
    pin = rect(-90, -18, 180, 36, "#d8a868", 16) + rect(-134, -9, 46, 18, WOOD, 8) + rect(88, -9, 46, 18, WOOD, 8)
    b += g(pin, 878, 426, 1.0, rot=-52)
    b += g(barber("sad", hands=((-120, -210), (-96, -250))), 1110, 880, 1.2, -1)
    b += table(1240, 700, 300, 170) + loaf(1330, 660) + little_nose(1450, 654, .42, 20) + onion(1500, 668, .8)
    for x, y in ((820, 230), (870, 190), (930, 240)):
        b += path(f"M{x} {y} l26 -30 l-6 36 l30 -12", "none", RED, 9)
    return b


def p04():
    b = street("#aabfd6", "#f2e2c8", 640, 4)
    booth = rect(-90, -330, 180, 330, "#f0e8da") + "".join(poly([(-90, y), (90, y - 70), (90, y - 40), (-90, y + 30)], INK) for y in (-220, -120, -20)) + poly([(-110, -330), (0, -400), (110, -330)], "#3a3444")
    b += g(booth, 1340, 760)
    guard = man("#4a4250", hair="#3a2418", mood="calm", hat="cap", hands=((-60, -150), (80, -240)), buttons="#c8c4d0")
    guard += line(86, 0, 86, -520, WOOD2, 14) + path("M86 -520 L86 -590 L104 -540 M86 -530 Q40 -540 50 -490 Q70 -500 86 -500", "#c9ccd6", "#c9ccd6", 6)
    guard += path("M-44 -268 Q-130 -250 -170 -170", "none", "#4a4250", 28) + circ(-172, -168, 15, SKIN)
    b += g(guard, 1140, 800, 1.05)
    b += g(barber("shock", hands=((-70, -160), (40, -200)), hat="cap"), 560, 830, 1.15, -1)
    rag = path("M-56 10 Q-60 -34 -14 -38 Q10 -60 28 -36 Q66 -30 56 14 Q0 40 -56 10 Z", "#e8e0cc", "#a8987c", 4) + path("M-14 -38 l-22 -30 M2 -42 l20 -32", "none", "#e8e0cc", 12)
    b += g(rag, 760, 800, 1.1)
    b += path("M700 690 q30 30 40 66 M660 710 q14 24 16 50", "none", "#ffffff", 7, op(.8))
    b += g(man("#6a3a30", hat="top", hands=((-60, -150), (96, -330)), mood="happy"), 220, 790, .9)
    return b


def p05():
    b, rail = bridge_scene(5)
    b += rail
    b += g(barber("shock", hands=((-60, -150), (-130, -230)), hat="cap"), 500, 800, 1.15, -1)
    rag = path("M-46 8 Q-48 -30 -10 -30 Q8 -50 24 -28 Q54 -22 46 12 Q0 32 -46 8 Z", "#e8e0cc", "#a8987c", 4) + path("M-10 -30 l-18 -24 M2 -34 l16 -26", "none", "#e8e0cc", 10)
    b += g(rag, 790, 510, 1.1, rot=30) + path("M690 480 Q760 420 830 440", "none", "#ffffff", 7, op(.8)) + path("M800 540 q30 50 30 100", "none", "#ffffff", 6, op(.6))
    b += path("M810 660 q30 -26 60 0 M786 676 q56 -40 112 0", "none", "#e8f0f8", 6)
    b += g(officer("calm", hands=((-60, -150), (120, -300))), 1250, 790, 1.05, -1)
    b += mist(55, 80, 380, 10, .22)
    return b


def p06():
    b = room("#6a8aa0", "#7a4c34", 660)
    b += window(1150, 90, 300, 380, "#aacbe8", "#f8e8cc", "#c8b068")
    b += bed(240, 850)
    sit = path("M-90 120 Q-96 -60 0 -66 Q96 -60 90 120 Z", "#f4f0e6") + bust("shock", False)
    b += g(sit, 520, 560, 1.35)
    b += path("M400 640 Q620 560 860 690 L880 760 L390 760 Z", "#c0586a")
    b += line(580, 660, 720, 590, "#f4f0e6", 34) + circ(724, 586, 20, SKIN)
    b += line(752, 560, 740, 600, GOLD, 20) + mirror(790, 470, 150, 190, g(bust("shock", False), 790, 460, .95))
    b += table(950, 690, 150, 160) + candle(1025, 672, 1.0, False)
    for x, y in ((420, 330), (630, 320), (524, 290)):
        b += line(x, y, x + (x - 522) * .3, y - 40, CREAM, 9)
    return b


def p07():
    b = street("#9cc4ec", "#f8ecd0", 620, 7, "#a8a0a4")
    b += circ(1380, 110, 60, "#ffe9a0") + glow(1380, 110, 190, "#ffe9a0", .7)
    b += g(woman("#e8a0b8", hands=((-56, -170), (56, -180)), cap="#fbe8c0"), 1240, 770, .95, -1) + g(woman("#8ab4d8", "#8a5a30", cap="#ffffff"), 1400, 800, .98, -1)
    k = kovalyov("happy", True, hat="plume", hands=((-70, -150), (46, -196)))
    k += path("M-30 -240 Q6 -196 46 -236", "none", GOLD, 6) + "".join(circ(x, y, 8, c) for x, y, c in ((-12, -214, "#c0483c"), (8, -208, GOLD), (28, -218, "#c0483c")))
    b += g(k, 760, 850, 1.35)
    seller = woman("#7a8a5a", hair="#8a8a8a", cap="#d8604a", apron="#e8dcc4", hands=((40, -190), (110, -200)))
    seller += rect(60, -214, 110, 26, WOOD, 6) + "".join(poly([(x, -214), (x + 14, -252), (x + 28, -214)], "#ffffff") for x in (66, 100, 134))
    b += g(seller, 360, 800, 1.0)
    return b


def p08():
    b = room("#c89a70", "#6a3a2a", 660, "#f0e0c0")
    b += window(60, 90, 300, 360, "#a8c8e8", "#f4e8d0", "#3a6a5a")
    b += mirror(1050, 330, 300, 420, g(bust("sad", False, "#31528a"), 1050, 330, 1.6))
    b += g(kovalyov("sad", False, hands=((-60, -150), (96, -250))), 690, 850, 1.35)
    b += handkerchief(828, 506, 1.5)
    b += cloth_table(190, 660, 260, 190, "#e8e0f0") + "".join(ell(x, 636, 36, 20, "#e2a850") for x in (240, 310, 380)) + paper(300, 666, 150, 40, -4, 3)
    b += g(chair(), 1450, 850, 1.0, -1)
    b += g(man("#8a6a4a", hair="#c89a50", whiskers=False, tails=False, hands=((-40, -170), (90, -160)), mood="shut"), 1280, 850, .72) + line(1340, 745, 1420, 860, "#c89a50", 10) + poly([(1396, 842), (1450, 870), (1410, 895), (1384, 870)], "#d8b060")
    return b


def p09():
    b = street("#a8c8e8", "#f4e4cc", 620, 9)
    door = rect(-120, -380, 240, 380, "#e8dcc4") + path("M-84 0 L-84 -250 Q0 -340 84 -250 L84 0 Z", "#5c3022") + circ(50, -130, 10, GOLD)
    b += g(door, 1330, 690) + rect(1180, 690, 300, 24, "#cfc4b4") + rect(1150, 714, 360, 24, "#bfb4a8")
    b += g(carriage(), 470, 810, 1.15) + g(horse("#8a5a3a"), 110, 800, .9, -1)
    b += g(nose_man(hands=((-86, -190), (80, -200))), 900, 820, 1.2)
    b += g(kovalyov("shock", False, hands=((-96, -300), (70, -240)), hat="top"), 1400, 860, 1.05, -1) + handkerchief(1330, 612, 1.1)
    return b


def p10():
    b = sky("#3a2c48", "#7a5a58")
    b += path("M500 640 L500 260 Q800 40 1100 260 L1100 640 Z", "#c79a4a") + path("M540 640 L540 280 Q800 90 1060 280 L1060 640 Z", "#5a3a50")
    for i, x in enumerate((600, 700, 800, 900, 1000)):
        b += rect(x - 38, 330 + (i % 2) * 20, 76, 130, GOLD, 8) + rect(x - 28, 340 + (i % 2) * 20, 56, 110, ("#7a2f30", "#2f4a6a", "#3f5a3a")[i % 3], 6) + circ(x, 378 + (i % 2) * 20, 18, "#e8c89a") + circ(x, 378 + (i % 2) * 20, 26, "none", f'stroke="{GOLD}" stroke-width="5"')
    b += columns(120, 380, 160, 700, 2, "#8a6a6a") + columns(1220, 1480, 160, 700, 2, "#8a6a6a")
    b += rect(0, 690, W, 210, "#4a3038") + "".join(line(x, 690, x + (x - 800) * .5, 900, "#ffffff22", 4) for x in range(0, 1700, 150))
    b += chandelier(800, 90)
    for x in (520, 1090):
        b += line(x, 700, x, 540, GOLD, 12) + ell(x, 700, 40, 10, GOLD) + "".join(candle(x + d, 536, .5) for d in (-34, 0, 34))
    b += g(nose_man(mood="shut", hands=((26, -226), (40, -222))), 900, 850, 1.15, -1)
    b += g(kovalyov("shock", False, hands=((-60, -150), (56, -280)), hat=None), 480, 860, 1.05) + handkerchief(548, 556, 1.0)
    return b


def p11():
    b = sky("#4a3450", "#8a6460")
    b += columns(90, 1510, 190, 700, 6, "#9a7a74") + rect(0, 690, W, 210, "#4a3038") + glow(800, 330, 520, LAMP, .35)
    b += g(nose_man(mood="angry", hands=((-70, -150), (30, -210))), 1040, 865, 1.35, -1)
    k = kovalyov("calm", False, hands=((-60, -170), (130, -240)))
    b += g(k, 560, 870, 1.3, rot=0) + handkerchief(404, 646, 1.1)
    return b


def p12():
    b = sky("#52385a", "#a8786a")
    b += columns(100, 1500, 170, 700, 7, "#a88a7c") + rect(0, 690, W, 210, "#5a3a40")
    b += glow(1060, 460, 340, "#fff0d8", .55)
    young = woman("#fdfaf4", "#a8702c", "shut", hands=((-40, -200), (26, -320)))
    young += g(ell(0, 0, 66, 24, "#f2dc96") + path("M-40 -4 Q-30 -52 8 -48 Q40 -44 42 -6 Z", "#f2dc96") + circ(30, -20, 10, "#e88aa0"), 4, -382)
    b += g(young, 980, 830, 1.2, -1) + g(woman("#6a5a8a", "#cfc8c0", cap="#f4ecf4"), 1200, 820, 1.15, -1)
    footman = man("#7a2f30", hair="#2a1a12", hands=((-30, -210), (50, -214)), buttons=GOLD) + rect(2, -234, 44, 30, GOLD, 5) + "".join(path(f"M{-62-i*3} {-290+i*18} Q0 {-262+i*18} {62+i*3} {-290+i*18}", "none", "#a8484a", 7) for i in range(4))
    b += g(footman, 1420, 830, 1.2, -1)
    b += g(kovalyov("happy", False, hands=((-100, -190), (60, -250))), 480, 850, 1.2) + handkerchief(552, 540, 1.1)
    for x, y in ((650, 380), (720, 440), (600, 300)):
        b += path(f"M{x} {y} c-26 -34 -58 6 0 40 c58 -34 26 -74 0 -40 Z", "#e87a8a")
    return b


def p12b():
    b = street("#9cc4ec", "#f6e8cc", 560, 12, "#b0a8a8")
    r = R(122)
    for row, (y, s, n) in enumerate(((640, .55, 11), (730, .68, 9))):
        for i in range(n):
            x = 60 + i * (W - 100) / (n - 1) + r.uniform(-30, 30)
            col = r.choice(("#e8a0b8", "#8ab4d8", "#f0d878", "#a8d0a0", "#c8a0d8", "#f4b090"))
            b += g(woman(col, r.choice(("#4a2c1c", "#8a5a30", "#c89a50")), cap=r.choice(("#ffffff", "#fbe8c0", "#d8f0f0"))), x, y, s, r.choice((1, -1)))
    b += columns(40, 150, 150, 840, 2, "#d8c4a4")
    b += g(kovalyov("shock", False, hands=((-60, -150), (36, -400)), hat="top"), 420, 880, 1.15) + handkerchief(486, 504, 1.0)
    b += g(man("#4a6a48", hat="top", hands=((-60, -150), (110, -340)), mood="happy"), 1330, 880, .95, -1)
    return b


def p13():
    b = street("#b0cce4", "#f2e0c4", 580, 13)
    r = R(131)
    b += "".join(line(x := r.uniform(0, 380), y := r.uniform(400, 760), x + r.uniform(90, 220), y, "#ffffff", 8, op(.65)) for _ in range(18))
    drosh = path("M-190 -170 Q-200 -230 -140 -220 L-120 -150 L120 -150 L150 -230 L180 -220 L160 -110 L-170 -110 Z", "#3a2c38")
    for x in (-130, 130):
        drosh += circ(x, -70, 70, "none", f'stroke="{INK}" stroke-width="14"') + "".join(line(x, -70, x + 70 * math.cos(a), -70 + 70 * math.sin(a), GOLD, 6) for a in (i * math.pi / 4 for i in range(8)))
    k = kovalyov("angry", False, hands=((-70, -150), (140, -250)), hat="top")
    b += g(k, 590, 740, .98) + g(man("#6a4a38", hair="#b87a3c", hat="top", mood="shock", whiskers=True, hands=((60, -190), (90, -200))), 800, 730, .88) + g(drosh, 680, 800, 1.2)
    b += g(horse("#b89a7c", "#7a5a44", True), 1150, 800, 1.2) + path("M860 600 Q1060 520 1330 466", "none", INK, 5) + handkerchief(540, 410, .9)
    r = R(132)
    b += "".join(ell(r.uniform(300, 1300), r.uniform(800, 870), r.uniform(8, 22), r.uniform(5, 10), "#c8d4e0") for _ in range(30))
    return b


def office(wall="#7a8a70"):
    b = room(wall, "#6a4430", 660, "#d8caa4")
    b += shelf_clutter(80, 220, 380) + shelf_clutter(80, 380, 380) + window(1250, 100, 240, 320, "#b8ccdc", "#e8e0d0", None)
    return b


def clerk(mood="calm", **kw):
    kw.setdefault("hands", ((-20, -190), (96, -196)))
    return man("#6a5a48", hair="#c8c4bc", bald=True, whiskers=True, glasses=True, mood=mood, buttons="#a89c80", **kw)


def abacus(x, y):
    b = rect(-90, -52, 180, 100, WOOD2, 6) + rect(-78, -40, 156, 76, CREAM)
    for i in range(4):
        b += line(-78, -28 + i * 19, 78, -28 + i * 19, INK, 3) + "".join(circ(-68 + j * 13 + (60 if j > i + 1 else 0), -28 + i * 19, 7, RED) for j in range(7))
    return g(b, x, y)


def coins(x, y, n=5, seed=1):
    r = R(seed)
    return "".join(ell(x + dx * 34, y - i * 9, 17, 7, "#c8783c", 'stroke="#8a4a20" stroke-width="2"') for dx in range(3) for i in range(int(r.uniform(2, n))))


def p14():
    b = office()
    b += g(clerk("calm"), 600, 800, 1.2)
    b += rect(606, 480, 8, 40, "#fff") + path("M650 430 Q720 380 750 330 Q710 350 668 416 Z", CREAM) + line(656, 430, 610, 448, "#8a7a60", 4)
    b += table(360, 660, 720, 220) + coins(470, 640, 7, 2) + abacus(870, 606) + paper(690, 636, 150, 40, 3, 3)
    b += g(kovalyov("shock", False, hands=((-66, -180), (60, -250)), hat="top"), 1250, 860, 1.2, -1) + handkerchief(1176, 560, 1.2)
    return b


def p15():
    b = office("#8a7a66")
    b += table(560, 670, 380, 210) + g(clerk("calm", hands=((10, -200), (80, -200))), 740, 700, .92) + rect(560, 654, 380, 40, WOOD, 8) + coins(610, 646, 6, 5) + abacus(860, 620)
    b += g(woman("#7a5a48", "#c8c4bc", cap="#d8d0c0", hands=((30, -200), (80, -220))), 160, 860, 1.02) + paper(250, 636, 56, 74, -8, 4)
    footman = man("#2f4a6a", hair="#c89a50", mood="happy", hands=((-50, -170), (96, -240)), buttons=GOLD) + path("M-52 -280 Q-20 -200 -60 -110 M54 -280 Q26 -200 64 -110", "none", GOLD, 10)
    b += g(footman, 420, 870, 1.15) + paper(540, 590, 70, 90, 8, 5) + g(dog("#f4efe4", "#d8ccb4"), 250, 884, .75)
    b += g(man("#6a7a50", hair="#8a3a1c", hands=((-30, -190), (40, -210))), 1100, 850, 1.0, -1) + paper(1046, 636, 60, 80, 10, 4)
    b += g(man("#7a6a58", hair="#5a5a5a", hat="cap", bald=True, hands=((-50, -160), (70, -220))), 1290, 870, 1.08, -1) + paper(1210, 630, 62, 76, -6, 4)
    b += line(1420, 780, 1360, 560, WOOD2, 12) + poly([(1396, 760), (1470, 744), (1480, 870), (1410, 880)], "#c8a050")
    b += g(kovalyov("sad", False, hands=((-60, -150), (56, -280))), 1500, 880, .95, -1) + handkerchief(1448, 612, .9)
    return b


def p15b():
    b = office()
    b += g(clerk("shock", hands=((-40, -200), (80, -330))), 520, 820, 1.3) + table(300, 680, 480, 200) + paper(520, 660, 170, 44, -3, 3) + coins(660, 656, 5, 8)
    b += g(kovalyov("angry", False, hands=((-150, -300), (70, -220))), 1070, 860, 1.3, -1)
    bub = ell(0, 0, 230, 180, "#fbf6e8") + circ(-224, 96, 26, "#fbf6e8") + circ(-268, 120, 14, "#fbf6e8")
    run = nose_man(hands=((-120, -250), (110, -170)), sword=False)
    b += g(bub, 1330, 200, .98) + g(run, 1300, 342, .52, rot=8) + "".join(line(1150, y, 1210, y, "#8a7a90", 7) for y in (200, 250, 300))
    return b


def p15c():
    b = office("#6a7088")
    b += g(clerk("calm", hands=((-70, -160), (110, -310))), 330, 860, 1.25)
    bub = ell(0, 0, 400, 300, "#fbf6e8") + circ(-380, 200, 40, "#fbf6e8") + circ(-440, 262, 24, "#fbf6e8")
    b += g(bub, 1000, 330)
    b += rect(790, 470, 430, 30, WOOD, 6) + g(dog(), 1000, 470, 2.0) + "".join(circ(x, 354, 18, "none", f'stroke="{GOLD}" stroke-width="6"') for x in (1108, 1152)) + line(1126, 354, 1134, 354, GOLD, 5)
    b += rect(1130, 400, 130, 90, "#7a3a30", 8) + circ(1195, 445, 12, GOLD) + coins(800, 466, 8, 11) + coins(880, 468, 6, 12)
    b += g(kovalyov("sad", False, hands=((-60, -150), (60, -240))), 1450, 880, 1.0, -1) + handkerchief(1394, 640, 1.0)
    return b


def p16():
    b = office("#8a6a5c")
    b += g(clerk("shock", hands=((-60, -170), (110, -300))), 470, 880, 1.45)
    b += g(circ(0, 0, 54, "none", f'stroke="{GOLD}" stroke-width="12"') + circ(0, 0, 48, "#d8ecf4", op(.4)) + line(-38, 38, -80, 84, WOOD2, 20), 668, 440)
    b += g(bust("sad", False, "#31528a"), 1000, 470, 2.7) + handkerchief(1180, 770, 2.4) + circ(1190, 786, 34, SKIN)
    b += glow(1048, 495, 150, "#fff4d0", .6)
    return b


def p17():
    b = office("#6f8478")
    b += g(clerk("happy", hands=((-60, -170), (180, -300))), 520, 860, 1.4)
    box = rect(-70, -30, 140, 60, GOLD, 12) + rect(-58, -20, 116, 22, "#6a4020", 6) + ell(0, -86, 62, 52, GOLD) + ell(0, -86, 50, 42, "#d8ecf0") + circ(0, -76, 18, SKIN) + path("M-32 -96 Q0 -134 32 -96 Z", RED) + path("M-24 -52 Q0 -74 24 -52 Z", "#8a5aa0")
    b += g(box, 800, 440, 1.2)
    b += g(kovalyov("angry", False, hands=((-170, -300), (50, -170))), 1130, 860, 1.4, -1)
    r = R(171)
    b += "".join(circ(r.uniform(740, 900), r.uniform(330, 420), r.uniform(2, 6), "#6a4020", op(.7)) for _ in range(30))
    return b


def p18():
    b = room("#a87048", "#5a3828", 660, "#e0c898")
    b += window(100, 110, 250, 300, "#c8d4e4", "#f4e0c0", "#4a6a3a")
    for x, s in ((130, 1.3), (250, 1.0), (360, 1.15), (1320, 1.2), (1440, 1.45), (1540, 1.0)):
        b += sugarloaf(x, 790, s)
    b += table(440, 560, 260, 100) + sugarloaf(500, 546, .8) + sugarloaf(580, 546, .65) + sugarloaf(650, 546, .75)
    insp = man("#244434", hair="#5a3a28", mood="shut", belly=70, hands=((-110, -330), (120, -340)), legs="#4a4458")
    b += g(armchair("#4a6a58"), 850, 860, 1.1) + g(insp, 850, 840, 1.15)
    b += g(path("M-30 -80 L26 -80 L30 -20 Q90 -14 80 6 L-30 6 Z", INK), 1000, 856)
    kid = man("#c8505a", hair="#e0b060", whiskers=False, mood="happy", hands=((-60, -200), (60, -200)), tails=False) + g(path("M-90 -34 Q-40 -110 4 -106 Q52 -110 94 -34 Q4 -66 -90 -34 Z", "#191622") + path("M-74 -42 Q4 -70 78 -42", "none", GOLD, 5), 2, -356)
    b += g(kid, 610, 870, .5)
    b += g(kovalyov("sad", False, hands=((-60, -150), (70, -250)), hat="top"), 1190, 860, 1.15, -1) + handkerchief(1120, 576, 1.1)
    for x, y, s in ((950, 330, 1.0), (1000, 270, 1.4), (1070, 200, 1.9)):
        b += g(path("M-14 -14 h28 l-28 28 h28", "none", CREAM, 7), x, y, s)
    return b


def p19():
    b = room("#6a5478", "#4a3028", 660, "#c8b48a")
    b += window(100, 110, 240, 300, "#4a4a78", "#c88a78", "#5a7a6a")
    sofa = rect(-420, -280, 840, 170, "#5a4030", 60) + rect(-440, -160, 880, 110, "#6a4a38", 30) + rect(-420, -60, 40, 60, WOOD2) + rect(380, -60, 40, 60, WOOD2) + ell(-170, -140, 70, 22, "#4a3428") + ell(190, -110, 50, 18, "#4a3428")
    b += g(sofa, 900, 820)
    ivan = man("#8a8a6a", hair="#c88a40", whiskers=False, mood="happy", hands=((-70, -380), (50, -190)), tails=False)
    b += g(ivan, 1190, 632, .98, rot=-90)
    b += circ(796, 120, 120, "#ffffff", op(.10)) + circ(800, 106, 34, "none", f'stroke="{CREAM}" stroke-width="5"') + circ(800, 106, 12, CREAM)
    b += "".join(circ(x, y, r, "#e8f4ff") for x, y, r in ((838, 420, 8), (826, 330, 9), (814, 240, 10), (804, 170, 8)))
    b += g(kovalyov("angry", False, hands=((-60, -150), (120, -300))), 240, 870, 1.2) + g(rect(-36, -68, 74, 68, "#25202e", 6) + ell(2, -2, 62, 11, "#25202e") + rect(-36, -18, 74, 10, RED), 400, 500, 1.2, rot=35)
    return b


def p20():
    b = room("#3c4468", "#3a2824", 680, "#a89470")
    b += window(1160, 110, 260, 350, "#1c2448", "#4a5080", "#6a3a48", circ(1340, 190, 36, "#f4ecc8"))
    b += candle(470, 586, 1.4) + table(380, 610, 200, 250)
    b += g(armchair(), 830, 860, 1.3)
    k = kovalyov("sad", False, hands=((-116, -190), (30, -380)), coat="#31528a")
    b += g(k, 830, 842, 1.2)
    b += mirror(1280, 640, 190, 240, g(bust("sad", False, "#31528a"), 1280, 640, 1.1)) + rect(1260, 760, 40, 80, GOLD) + ell(1280, 846, 80, 14, GOLD)
    b += g(path("M0 0 q-34 -70 -90 -20 M0 0 q34 -70 90 -20", "none", "#cfc8e8", 8), 620, 250) + little_nose(620, 270, .55, 0) + circ(620, 270, 90, "none", f'stroke="#cfc8e8" stroke-width="4" stroke-dasharray="14 14"')
    return b


def p21():
    b = room("#4a3a60", "#33242c", 680, "#8a7460")
    b += candle(250, 600, 1.2) + table(150, 624, 220, 240)
    b += g(armchair(), 560, 860, 1.2) + g(kovalyov("angry", False, hands=((-100, -190), (40, -300))), 560, 846, 1.15)
    bub = ell(0, 0, 420, 300, "#2a2048", 'stroke="#cfc8e8" stroke-width="8"') + circ(-420, 190, 36, "#2a2048", 'stroke="#cfc8e8" stroke-width="6"') + circ(-490, 250, 20, "#2a2048", 'stroke="#cfc8e8" stroke-width="5"')
    b += g(bub, 1150, 330)
    witch = woman("#3a5a44", "#cfc8c0", "happy", hands=((70, -220), (110, -200))) + poly([(-52, -366), (0, -476), (56, -366)], "#241c30")
    b += g(witch, 940, 560, .8) + g(woman("#7a3a60", "#4a2c1c", "calm", cap="#f4e0c0"), 1370, 570, .85, -1)
    pot = path("M-90 -90 Q-100 30 0 30 Q100 30 90 -90 Z", "#1c1824") + ell(0, -90, 96, 20, "#6ac890") + "".join(circ(x, y, r, "#9ce8b4", op(.8)) for x, y, r in ((-40, -120, 18), (20, -150, 24), (50, -110, 12), (-10, -200, 14)))
    b += g(pot, 1130, 530)
    b += glow(1130, 380, 200, "#9ce8b4", .45)
    return b


def p22():
    b = room("#4c4a70", "#3a2824", 700, "#a89470")
    b += rect(930, 80, 380, 660, WOOD2) + rect(958, 108, 324, 632, "#1c1824")
    b += poly([(958, 108), (780, 160), (780, 800), (958, 740)], WOOD)
    b += glow(1120, 380, 300, LAMP, .35)
    b += g(officer("happy", hands=((-60, -150), (90, -260))), 1120, 800, 1.25, -1)
    b += candle(1006, 452, .8)
    b += g(kovalyov("shock", False, hands=((-110, -250), (70, -330))), 520, 860, 1.25)
    b += table(120, 690, 180, 180) + paper(210, 668, 120, 36, 4, 3)
    return b


def coach(x, y):
    b = rect(-250, -320, 500, 230, "#c8a040", 40) + rect(-250, -200, 500, 18, "#3a2c20") + rect(-200, -290, 110, 80, "#cfe0ec", 12) + rect(40, -290, 110, 80, "#cfe0ec", 12) + rect(-60, -300, 76, 190, "#a8842c", 12)
    b += rect(-220, -372, 120, 54, "#7a3a30", 8) + rect(-90, -362, 100, 44, "#3a5a6a", 8) + rect(30, -382, 130, 62, "#6a5a30", 8) + "".join(line(x_, -386, x_, -318, "#241a14", 6) for x_ in (-180, -40, 90))
    for wx, r in ((-170, 80), (190, 96)):
        b += circ(wx, -r, r, "none", f'stroke="{INK}" stroke-width="16"') + "".join(line(wx, -r, wx + r * math.cos(a), -r + r * math.sin(a), "#7a3a30", 8) for a in (i * math.pi / 4 for i in range(8))) + circ(wx, -r, 14, INK)
    return g(b, x, y)


def p23():
    b = street("#e0b8a0", "#f8e0c0", 600, 23)
    b += coach(500, 800) + g(horse("#6a4a3a"), 130, 800, .9, -1)
    b += g(nose_man(coat="#5a4a6a", hands=((-90, -230), (90, -170)), sword=False), 880, 800, 1.1, -1)
    b += g(rect(-60, -40, 120, 90, "#8a4a30", 14) + path("M-24 -40 q24 -34 48 0", "none", "#5a2c1c", 10) + rect(-60, -2, 120, 12, GOLD), 996, 630)
    off = officer("calm", glasses=True, hands=((-60, -150), (150, -270)))
    b += g(off, 1300, 820, 1.2, -1)
    b += paper(780, 540, 90, 64, -10, 3)
    return b


def p24():
    b = room("#4c4a70", "#3a2824", 700, "#a89470")
    b += candle(800, 520, 1.1) + table(700, 540, 200, 340)
    b += g(officer("happy", hands=((-60, -150), (140, -236))), 1180, 860, 1.35, -1)
    b += g(kovalyov("happy", False, hands=((60, -210), (130, -250))), 420, 860, 1.35)
    b += g(path("M-110 -20 L-60 -66 L-10 -46 L60 -74 L112 -26 L90 60 L-86 66 Z", "#f6f2e6", "#b8ac90", 4), 800, 420) + little_nose(800, 396, .8, -6)
    b += glow(800, 400, 250, "#fff4c0", .5)
    for a in range(7):
        t = math.pi * (1.05 + a * .15)
        b += line(800 + 170 * math.cos(t), 390 + 150 * math.sin(t), 800 + 230 * math.cos(t), 390 + 205 * math.sin(t), "#fff4c8", 9)
    return b


def p25():
    b = room("#54507a", "#3a2824", 700, "#b09c78")
    b += mirror(960, 360, 380, 480, g(bust("shock", False, "#31528a"), 960, 360, 1.9))
    b += table(640, 660, 660, 220) + candle(1230, 642, 1.1)
    b += g(kovalyov("sad", False, hands=((-60, -150), (124, -330))), 470, 870, 1.35)
    b += little_nose(790, 610, .62, 78) + path("M730 440 Q800 470 800 540 M760 430 q50 20 70 70", "none", "#ffffff", 7, op(.8))
    for x, y in ((860, 590), (880, 620), (720, 570)):
        b += line(x, y, x + 28, y - 16, CREAM, 7)
    return b


def doctor(mood="calm", **kw):
    b = man("#1c1a24", hair="#14101a", mood=mood, vest="#fbfaf4", buttons="#4a4458", **kw)
    for hx, hy in kw.get("hands", ((-66, -150), (66, -150))):
        dx, dy = (44 if hx > 0 else -44) - hx, -268 - hy          # the white cuff sits on the arm side of the hand
        d = math.hypot(dx, dy)
        b += circ(hx + dx / d * 17, hy + dy / d * 17, 14, "#ffffff") + circ(hx, hy, 15, SKIN)
    return b


def p26():
    b = room("#5a7a74", "#4a2c28", 680, "#d8c89a")
    b += window(90, 100, 250, 340, "#b8d0e4", "#f0e4cc", "#8a3a36")
    k = kovalyov("shock", False, hands=((-130, -260), (110, -230)))
    b += g(chair(), 1180, 860, 1.2, -1) + g(k, 1130, 860, 1.25, -1, rot=0)
    b += g(doctor("calm", hands=((-60, -150), (186, -316))), 760, 870, 1.35)
    for x, y in ((1064, 400), (1090, 360), (1046, 346)):
        b += path(f"M{x} {y} l14 -34", "none", CREAM, 9)
    b += g(path("M-40 0 L-50 -80 L50 -80 L40 0 Z", INK) + path("M-26 -80 q26 -40 52 0", "none", GOLD, 9), 520, 860)
    return b


def p26b():
    b = room("#5a7a74", "#4a2c28", 680, "#d8c89a")
    b += g(doctor("shut", hands=((-60, -150), (150, -300))), 560, 870, 1.4)
    b += table(960, 650, 460, 220)
    b += ell(1080, 618, 100, 34, "#e8eef4") + ell(1080, 606, 80, 22, "#8ab4d8") + g(path("M-36 -140 L36 -140 L46 -90 Q66 -60 54 0 L-54 0 Q-66 -60 -46 -90 Z", "#e8eef4") + path("M46 -110 q44 6 16 60", "none", "#e8eef4", 12), 1190, 624)
    jar = rect(-60, -150, 120, 150, "#d8ecf4", 20, op(.75)) + rect(-48, -176, 96, 30, WOOD, 8) + rect(-52, -90, 104, 82, "#a8d0c8", 14, op(.7))
    b += g(jar, 1340, 634)
    b += "".join(g(rect(-5, -90, 10, 90, c, 4) + rect(-14, -112, 28, 28, "#fbfaf4", 6), 248 + i * 22, 640, 1.0, rot=-28 + i * 14) for i, c in enumerate((RED, NAVY, GREEN, GOLD, "#7a4a8a")))
    b += table(180, 700, 230, 170) + path("M240 600 L352 600 L338 686 L254 686 Z", "#cfe4ec", e=op(.85))
    b += g(kovalyov("angry", False, hands=((-110, -300), (90, -300))), 880, 880, 1.05, -1)
    return b


def p27():
    b = room("#4a5878", "#3a2824", 690, "#b09c78")
    b += window(110, 110, 260, 340, "#2a3460", "#8a7090", "#6a3a48")
    b += candle(1180, 610, 1.4) + g(chair(), 560, 870, 1.2)
    b += g(kovalyov("angry", False, hands=((60, -200), (140, -214))), 620, 860, 1.3)
    b += table(680, 660, 640, 220) + paper(900, 636, 240, 60, -4, 3) + g(rect(-24, -46, 48, 46, "#241c30", 10) + rect(-14, -58, 28, 14, GOLD), 1080, 650)
    b += path("M812 580 Q880 500 940 400 Q860 460 796 572 Z", CREAM) + line(796, 576, 852, 628, "#8a7a60", 5)
    b += paper(330, 800, 90, 70, 24, 3) + paper(480, 840, 70, 60, -30, 3) + ell(220, 840, 40, 28, CREAM)
    return b


def p28():
    b = room("#b06a7a", "#6a3a30", 670, "#f0dcb4")
    b += window(100, 100, 260, 350, "#b0d0ec", "#f8ecd4", "#5a4a8a") + mirror(1380, 260, 150, 200)
    mum = woman("#8a4a6a", "#8a7a6a", "shock", cap="#fbf4ec", hands=((60, -200), (110, -220)))
    b += g(chair("#3a6a5a"), 520, 860, 1.15) + g(mum, 570, 860, 1.25) + paper(704, 586, 130, 160, -6, 8)
    dau = woman("#8ab4d8", "#a8702c", "happy", hands=((-30, -230), (30, -234)))
    b += g(dau, 1100, 860, 1.12, -1)
    b += path("M1100 360 c-30 -40 -68 8 0 48 c68 -40 30 -88 0 -48 Z", "#e87a8a")
    b += table(760, 700, 200, 170) + "".join(g(rect(-22, -32, 44, 64, "#fbfaf4", 6) + circ(0, 0, 9, c), x, 676, rot=rot) for x, c, rot in ((810, RED, -18), (856, INK, 0), (902, RED, 18)))
    return b


def p29():
    b = street("#a8c8e8", "#f6e8cc", 640, 29)
    shop = rect(480, 150, 640, 500, "#3a5a52") + rect(450, 120, 700, 50, "#c79a4a") + rect(530, 230, 540, 350, "#cfe4ec")
    shirt = path("M-70 -60 L-30 -80 Q0 -62 30 -80 L70 -60 L96 20 L62 32 L54 -10 L54 100 L-54 100 L-54 -10 L-62 32 L-96 20 Z", "#c85a48") + "".join(line(-50, y, 50, y, "#f0c8a8", 6) for y in (0, 30, 60))
    pic = rect(-90, -110, 180, 220, GOLD, 8) + rect(-76, -96, 152, 192, "#e8e0c8") + line(40, 96, 36, -30, "#6a4a30", 18) + circ(36, -48, 44, "#6a8a50") + g(woman("#e8a0b8", "#4a2c1c"), -26, 92, .38) + circ(48, 14, 14, SKIN) + rect(38, 28, 22, 54, NAVY)
    b += shop + g(shirt, 660, 390, 1.15) + g(pic, 930, 390, 1.15) + line(800, 230, 800, 580, "#3a5a52", 14)
    r = R(291)
    for i in range(12):
        x = 40 + i * 138 + r.uniform(-30, 30)
        c = r.choice(("#4a4a6a", "#6a3a30", "#3a5a40", "#7a6a48", "#31528a", "#7a3a5a"))
        if i % 3 == 1:
            b += g(woman(c, cap="#fbe8c0"), x, 850 + r.uniform(-15, 25), .82, 1 if x < 800 else -1)
        else:
            b += g(man(c, hat=r.choice(("top", "cap", "tricorn")), hands=((-60, -150), (80, -330)), mood=r.choice(("shock", "happy"))), x, 855 + r.uniform(-20, 30), .84, 1 if x < 800 else -1)
    return b


def p30():
    b = sky("#9cc8f0", "#f4ecd0")
    r = R(301)
    b += "".join(circ(r.uniform(0, W), r.uniform(300, 470), r.uniform(60, 130), r.choice(("#7aa860", "#94bc6c", "#6a9a5c"))) for _ in range(46))
    b += rect(0, 500, W, 400, "#8cb468") + path("M560 900 Q700 640 660 500 L900 500 Q900 660 1220 900 Z", "#e8d4a8")
    for x in (110, 1500):
        b += rect(x - 24, 300, 48, 360, "#7a5438") + "".join(circ(x + r.uniform(-90, 90), 250 + r.uniform(-90, 90), 80, "#5a8a50") for _ in range(10))
    b += g(nose_man(hands=((-80, -170), (50, -150)), mood="shut"), 800, 790, 1.0) + line(852, 636, 884, 800, INK, 10) + circ(852, 636, 12, GOLD)
    stu = man("#3a3a4a", hair="#c89a50", whiskers=False, glasses=True, mood="shock", hat="cap", hands=((-40, -220), (60, -230)))
    b += g(stu, 350, 840, 1.0) + paper(404, 606, 60, 76, 10, 4) + g(man("#4a3a4a", hair="#3a2418", whiskers=False, mood="shock", hat="cap", hands=((-60, -150), (120, -330))), 190, 870, .95)
    b += g(woman("#8a5aa0", cap="#fbf0e0", mood="calm", hands=((-70, -180), (130, -280))), 1200, 840, 1.05, -1)
    b += g(woman("#f0b8c0", "#c89a50", "shock"), 1330, 870, .62, -1) + g(man("#c8505a", hair="#8a5a30", whiskers=False, mood="shock", tails=False), 1420, 880, .55, -1)
    return b


def p31():
    b = room("#e0b878", "#8a5a3c", 660, "#f8ecc8")
    b += glow(1250, 250, 620, "#fff4c0", .75) + window(1150, 80, 320, 400, "#a8d4f4", "#fff4d8", "#c85a58", circ(1390, 170, 44, "#ffe484"))
    b += bed(60, 850)
    k = kovalyov("happy", True, coat="#f4f0e6", buttons="#f4f0e6", legs="#e8e0d0", hands=((-150, -420), (150, -410)))
    k += rect(-36, -30, 28, 26, SKIN) + rect(10, -30, 28, 26, SKIN) + ell(-16, -5, 34, 11, SKIN) + ell(34, -5, 34, 11, SKIN)
    b += g(k, 800, 830, 1.35, rot=-6)
    for x, y in ((560, 220), (1040, 200), (640, 130), (980, 110), (520, 420), (1080, 400)):
        b += g(poly([(0, -30), (8, -8), (30, 0), (8, 8), (0, 30), (-8, 8), (-30, 0), (-8, -8)], "#fff6c0"), x, y, 1.0)
    b += path("M640 872 q40 -26 80 0 M900 866 q40 -26 80 0", "none", CREAM, 8)
    return b


def p32():
    b = room("#7a9a88", "#6a3a2a", 670, "#e8d8b0")
    b += window(100, 100, 250, 340, "#b0d4f0", "#f8ecd4", "#a84a40") + mirror(1360, 300, 180, 250)
    b += g(chair(), 880, 860, 1.25, -1) + g(kovalyov("angry", True, hands=((-60, -170), (60, -170))), 850, 862, 1.25, -1)
    b += path("M778 502 Q836 540 900 500 L932 660 Q850 700 756 650 Z", "#fbfaf4")
    foam = "".join(circ(x, y, r, "#ffffff") for x, y, r in ((812, 466, 22), (836, 478, 24), (862, 464, 20), (790, 450, 16), (846, 456, 18)))
    b += foam
    b += g(barber("shock", hands=((100, -250), (170, -312))), 480, 866, 1.25)
    b += line(692, 476, 760, 478, "#d8dce8", 10) + line(668, 468, 696, 478, WOOD2, 14)
    b += table(1120, 690, 220, 180) + ell(1200, 668, 60, 22, "#cfd4dc") + "".join(circ(x, 648, 18, "#ffffff") for x in (1180, 1210, 1230)) + line(1270, 660, 1300, 590, WOOD, 12) + ell(1304, 580, 14, 22, "#e8e0d0")
    return b


def p33():
    b = street("#94c4f0", "#fcefd0", 600, 33, "#b0a8a8")
    b += circ(1400, 100, 62, "#ffe484") + glow(1400, 100, 220, "#ffe484", .7)
    mother = woman("#8a4a6a", "#8a7a6a", "happy", cap="#fbf4ec")
    b += g(mother, 1130, 820, 1.1, -1) + g(woman("#8ab4d8", "#a8702c", "happy", cap="#ffffff"), 1330, 840, 1.1, -1)
    k = kovalyov("happy", True, hat="plume", hands=((-90, -220), (36, -316)))
    b += g(k, 700, 860, 1.4) + g(rect(-30, -20, 60, 36, GOLD, 8) + rect(-22, -28, 44, 10, "#a8803c", 4), 560, 548, 1.3)
    r = R(331)
    b += "".join(circ(r.uniform(745, 800), r.uniform(380, 430), r.uniform(2, 5), "#6a4020", op(.8)) for _ in range(24))
    b += g(officer("sad", hat="tricorn"), 250, 820, .95) + circ(279, 495, 4, "#d8645c")
    return b


def p34():
    b = room("#3c3a64", "#33242c", 680, "#a89470")
    b += window(1100, 90, 320, 420, "#141c40", "#4a4c80", "#7a3a44", "".join(circ(1100 + R(i).uniform(10, 310), 90 + R(i + 50).uniform(10, 260), 3, CREAM) for i in range(26)) + little_nose(1330, 220, .45, -14))
    b += g(chair("#3a6a5a"), 520, 870, 1.25)
    author = man("#4a3430", hair="#3a2418", whiskers=False, mood="shock", hands=((-36, -420), (120, -224)))
    author += path("M-46 -380 Q-70 -300 -42 -276 Q-20 -300 -22 -330 Z", "#3a2418") + path("M10 -314 q14 -8 30 -2", "none", "#3a2418", 7)
    b += g(author, 590, 860, 1.3)
    b += table(660, 660, 520, 220) + candle(1090, 642, 1.2) + paper(850, 636, 220, 56, 3, 3) + paper(980, 648, 160, 44, -8, 3)
    b += path("M752 566 Q830 480 880 380 Q800 440 736 558 Z", CREAM)
    for x, y, s in ((420, 190, 1.0), (330, 280, .7), (760, 150, 1.25)):
        b += g(path("M-30 -40 Q-30 -80 8 -80 Q46 -80 40 -46 Q36 -26 8 -14 L8 8", "none", CREAM, 14) + circ(8, 38, 10, CREAM), x, y, s)
    return b


PICTURES = {
    "01_hot_bread": p01, "02_nose_in_loaf": p02, "03_wife_scolds": p03, "04_dropped_bundle": p04, "05_on_the_bridge": p05, "06_hand_mirror": p06,
    "07_major_nevsky": p07, "08_confectioners": p08, "09_nose_carriage": p09, "10_kazan_cathedral": p10, "11_talk_with_nose": p11, "12_young_lady": p12,
    "12b_nevsky_crowd": p12b, "13_cab_chase": p13, "14_newspaper_office": p14, "15_queue_notices": p15, "15b_mr_nosov": p15b, "15c_poodle_treasurer": p15c,
    "16_flat_as_pancake": p16, "17_snuffbox": p17, "18_police_inspector": p18, "19_ivan_ceiling": p19, "20_armchair_lament": p20, "21_scheming": p21,
    "22_officer_returns": p22, "23_stagecoach": p23, "24_nose_in_paper": p24, "25_will_not_stick": p25, "26_doctor": p26, "26b_doctor_advice": p26b,
    "27_letter": p27, "28_podtochina_reads": p28, "29_crowd_junker": p29, "30_tauride_garden": p30, "31_nose_is_back": p31, "32_barber_shaves": p32,
    "33_chocolate": p33, "34_author_wonders": p34}


def cover(title, tsize, author, sub):
    """3000x3000: a bright March morning on the embankment; the Nose in full uniform strolls past, the noseless major runs after him."""
    b = sky("#1f2c58", "#e8a878", 0, 0, 3000, 2450)
    b += circ(1500, 1700, 640, "#ffe0a0", op(.35)) + glow(1500, 1700, 1300, "#ffe0a0", .55)
    x = -40
    for i in range(12):
        r = R(900 + i)
        w, h = r.uniform(240, 330), r.uniform(300, 520)
        b += house(x, 2300, w, h, ("#7a5a6a", "#8a6260", "#6a5c74")[i % 3], 4, 4, 900 + i, .18, "#3a2c44")
        x += w + 6
    b += rect(0, 2300, 3000, 700, "#4a3844") + rect(0, 2300, 3000, 40, "#8a7078")
    b += g(lamp_post(0, 0), 330, 2600, 2.0) + g(lamp_post(0, 0), 2720, 2500, 1.6)
    b += g(nose_man(hands=((-90, -180), (86, -200))), 1760, 2650, 2.5)
    b += g(kovalyov("shock", False, hands=((60, -330), (150, -270))), 800, 2670, 1.9) + handkerchief(1100, 2150, 2.2)
    txt = '<g font-family="Lora, Georgia, serif" text-anchor="middle">'
    txt += f'<text x="1500" y="270" font-size="100" letter-spacing="30" fill="#f0c878">{author}</text>'
    txt += f'<text x="1500" y="{300 + tsize}" font-size="{tsize}" font-weight="700" fill="{CREAM}">{title}</text>'
    txt += rect(1270, 2750, 460, 6, GOLD) + rect(1370, 2780, 260, 3, GOLD) + f'<text x="1500" y="2910" font-size="84" letter-spacing="18" fill="{CREAM}">{sub}</text></g>'
    return svg(b + txt, 3000, 3000, vignette=False)


if __name__ == "__main__":
    os.makedirs("art", exist_ok=True)
    for name, f in PICTURES.items():
        _ids[0] = 0
        open(f"art/{name}.svg", "w", encoding="utf-8").write(svg(f()))
    _ids[0] = 0
    open("art/cover.svg", "w", encoding="utf-8").write(cover("The Nose", 430, "NIKOLAI GOGOL", "A TALE · 1836"))
    _ids[0] = 0
    open("art/cover_ru.svg", "w", encoding="utf-8").write(cover("Нос", 620, "НИКОЛАЙ ГОГОЛЬ", "ПОВЕСТЬ · 1836"))
    print(len(PICTURES), "pictures + 2 covers")
