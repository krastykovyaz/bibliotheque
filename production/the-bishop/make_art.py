#!/usr/bin/env python3
"""The illustrations of The Bishop: art/*.svg (1600x900) and the two covers (3000x3000). Flat storybook drawing: moonlit blue and candle gold for the
monastery nights, warm light for the memories of childhood and for Easter. Bishop Peter is always the same: black cassock, black klobuk, a gold
panagia, a thin pale face, a dark beard. Father Sisoy: old, lean, bulging crayfish eyes, a greenish beard, a faded skullcap. Run in this folder."""
import math, os, random

W, H = 1600, 900
INK, CREAM, GOLD = "#16131a", "#efe6d2", "#c79a4a"
SKIN, PALE, TAN = "#e6b792", "#e3d2bd", "#c78a62"
def R(s): return random.Random(s)
def rect(x, y, w, h, f, rx=0, e=""): return f'<rect x="{x:.0f}" y="{y:.0f}" width="{w:.0f}" height="{h:.0f}" rx="{rx}" fill="{f}" {e}/>'
def circ(x, y, r, f, e=""): return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{f}" {e}/>'
def ell(x, y, rx, ry, f, e=""): return f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{rx:.1f}" ry="{ry:.1f}" fill="{f}" {e}/>'
def path(d, f="none", s=None, w=0, e=""):
    if isinstance(s, str) and s.startswith("opacity="):
        s, e = None, s
    st = f' stroke="{s}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"' if s else ""
    return f'<path d="{d}" fill="{f}"{st} {e}/>'
def line(x1, y1, x2, y2, s, w, e=""): return path(f"M{x1:.0f} {y1:.0f} L{x2:.0f} {y2:.0f}", "none", s, w, e)
def g(inner, x=0, y=0, s=1.0, flip=1, e=""): return f'<g transform="translate({x:.0f} {y:.0f}) scale({s*flip:.3f} {s:.3f})" {e}>{inner}</g>'
def rot(inner, a, x, y): return f'<g transform="rotate({a} {x} {y})">{inner}</g>'
def op(o): return f'opacity="{o}"'


_ids = [0]
def _id():
    _ids[0] += 1
    return f"d{_ids[0]}"


def vgrad(x, y, w, h, *cols):
    i = _id()
    st = "".join(f'<stop offset="{k / (len(cols) - 1):.2f}" stop-color="{c}"/>' for k, c in enumerate(cols))
    return f'<defs><linearGradient id="{i}" x1="0" y1="0" x2="0" y2="1">{st}</linearGradient></defs>' + rect(x, y, w, h, f"url(#{i})")


def glow(x, y, r, col="#ffd27a", o=0.7):
    i = _id()
    return (f'<defs><radialGradient id="{i}"><stop offset="0" stop-color="{col}" stop-opacity="{o}"/><stop offset=".45" stop-color="{col}" stop-opacity="{o*.35:.2f}"/>'
            f'<stop offset="1" stop-color="{col}" stop-opacity="0"/></radialGradient></defs>' + circ(x, y, r, f"url(#{i})"))


def svg(body, w=W, h=H, vignette=True):
    v = ""
    if vignette:
        v = (f'<defs><radialGradient id="vig" cx=".5" cy=".48" r=".74"><stop offset=".6" stop-color="#000" stop-opacity="0"/>'
             f'<stop offset="1" stop-color="#0a0610" stop-opacity=".45"/></radialGradient></defs><rect width="{w}" height="{h}" fill="url(#vig)"/>')
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">{body}{v}</svg>'


# ---------------------------------------------------------------- people (feet at 0,0; facing right; about 360 high)
def limb(pts, col, w, hand=None, hr=15):
    d = f"M{pts[0][0]} {pts[0][1]} " + " ".join(f"L{x} {y}" for x, y in pts[1:])
    out = path(d, "none", "#000", w + 4, op(.28)) + path(d, "none", col, w)
    if hand:
        out += circ(pts[-1][0], pts[-1][1], hr, hand)
    return out


def face(skin=SKIN, brow="#3a2418", mouth="calm", cheeks=False, eyes=True):
    b = ""
    if eyes:
        b += circ(-4, -314, 3.6, INK) + circ(19, -314, 3.6, INK)
    b += path("M-13 -324 q9 -6 18 -1 M12 -325 q9 -5 17 1", "none", brow, 4)
    b += path("M8 -312 q9 12 -1 16", "none", "#9a6a50", 3)
    if cheeks:
        b += ell(-10, -298, 9, 7, "#d86a5a", op(.6)) + ell(25, -298, 8, 7, "#d86a5a", op(.6))
    if mouth == "calm":
        b += path("M-1 -286 q8 3 17 0", "none", "#7a3a30", 3.5)
    elif mouth == "smile":
        b += path("M-5 -290 q13 14 27 -1", "none", "#8a2e28", 4)
    elif mouth == "laugh":
        b += path("M-7 -292 q15 24 30 -1 Z", "#7a2420")
    elif mouth == "sad":
        b += path("M-3 -283 q10 -8 20 0", "none", "#7a3a30", 3.5)
    elif mouth == "shout":
        b += ell(8, -284, 10, 11, "#5a1a18")
    return b


def legs(col, shoe=INK, galosh=False, stride=0):
    b = limb([(-18, -150), (-22 - stride, -14)], col, 27) + limb([(18, -150), (24 + stride, -14)], col, 27)
    for x in (-22 - stride, 24 + stride):
        if galosh:
            b += path(f"M{x-20} -24 C{x-24} 0 {x-14} 4 {x+2} 3 L{x+40} 3 C{x+48} -14 {x+22} -22 {x+10} -24 Z", "#0b0a10")
            b += path(f"M{x-14} -10 q24 6 48 -2", "none", "#6a6a7a", 3)
        else:
            b += path(f"M{x-15} -20 L{x-16} 2 L{x+30} 2 C{x+32} -12 {x+16} -16 {x+12} -20 Z", shoe)
    return b
def stars(seed, n=90, h=380, w=W, k=1.0):
    r = R(seed)
    return "".join(circ(r.uniform(0, w), r.uniform(0, h), r.uniform(.8, 2.4) * k, "#eef2ff", op(f"{r.uniform(.2, .85):.2f}")) for _ in range(n))


def moon(x, y, r=56):
    return glow(x, y, r * 4.5, "#bccaf0", .5) + circ(x, y, r, "#f2f0e0") + circ(x - r * .3, y - r * .2, r * .22, "#d8d8cc") + circ(x + r * .25, y + r * .3, r * .15, "#d8d8cc")


def night(seed, mx=1320, my=150, h=900):
    return vgrad(0, 0, W, h, "#0a1030", "#1c2a58", "#3a4a78") + stars(seed, 130, 420) + moon(mx, my)

def tufts(seed, y0, y1, n, col, w=W):
    r = R(seed)
    out = ""
    for _ in range(n):
        x, y = r.uniform(0, w), r.uniform(y0, y1)
        out += "".join(path(f"M{x:.0f} {y:.0f} q{d*.3:.0f} -18 {d:.0f} {-r.uniform(18, 36):.0f}", "none", col, 3) for d in (-14, -3, 9, 18))
    return out


def room(wall="#b79a6a", stripe="#a8895a", floor="#6a4628", fy=700, seed=1):
    b = rect(0, 0, W, fy, wall) + "".join(rect(a, 0, 22, fy, stripe, 0, op(.6)) for a in range(30, W, 110))
    b += "".join(circ(a + 66, c, 7, stripe) for a in range(30, W, 110) for c in range(60, fy - 100, 110))
    b += rect(0, fy - 34, W, 34, "#5a3a24") + rect(0, fy, W, H - fy, floor)
    b += "".join(line(0, y, W, y, "#3a2416", 4, op(.55)) for y in range(fy + 40, H, 50)) + "".join(line(a, fy, a + (a - 800) * .35, H, "#3a2416", 3, op(.4)) for a in range(0, W + 200, 230))
    return b


def window(x, y, w=240, h=300, sky="#bfe0ee", curtain="#8a3a34"):
    b = rect(x - 16, y - 16, w + 32, h + 32, "#e8dcc0") + rect(x, y, w, h, sky) + path(f"M{x} {y+h} q{w*.3:.0f} -70 {w*.55:.0f} -40 q{w*.25:.0f} -40 {w*.45:.0f} -10 v50 Z", "#7a9a5a")
    b += line(x + w / 2, y, x + w / 2, y + h, "#e8dcc0", 10) + line(x, y + h * .36, x + w, y + h * .36, "#e8dcc0", 10)
    if curtain:
        for sx, d in ((x - 16, 1), (x + w + 16, -1)):
            b += path(f"M{sx} {y-30} h{d*90} C{sx+d*70} {y+h*.4:.0f} {sx+d*20} {y+h*.6:.0f} {sx+d*52} {y+h+60} L{sx} {y+h+60} Z", curtain)
        b += rect(x - 40, y - 46, w + 80, 20, "#5a3a24", 6)
    return b


def frame_pic(x, y, w=150, h=190, inner="#6a7458"):
    return rect(x, y, w, h, GOLD) + rect(x + 12, y + 12, w - 24, h - 24, inner) + circ(x + w / 2, y + h * .42, w * .17, "#d8b89a") + path(f"M{x+w*.22:.0f} {y+h-12} q{w*.28:.0f} {-h*.42:.0f} {w*.56:.0f} 0 Z", "#2a2430")


def table(x, y, w, col="#5a3420", h=150, cloth=None):
    b = ""
    if cloth:
        b += path(f"M{x} {y} L{x+w} {y} L{x+w+30} {y+h*.8:.0f} Q{x+w/2} {y+h*.95:.0f} {x-30} {y+h*.8:.0f} Z", cloth)
    else:
        b += rect(x + 30, y, 24, h, col) + rect(x + w - 54, y, 24, h, col)
    return b + rect(x - 14, y - 12, w + 28, 24, col, 6)


def blossom_tree(x, y, s=1.0, seed=4, leaf="#5a8a46"):
    r = R(seed)
    b = path("M-12 0 L-6 -170 L10 -170 L16 0 Z", "#4a3424")
    for _ in range(40):
        b += circ(r.uniform(-90, 90), r.uniform(-310, -170), r.uniform(26, 48), r.choice([leaf, "#6a9a52", "#4a7a3a"]))
    b += "".join(circ(r.uniform(-100, 100), r.uniform(-320, -170), 7, "#fbf0ee") for _ in range(26))
    return g(b, x, y, s)


# ---------------------------------------------------------------- the pictures


# ---------------------------------------------------------------- people (feet at 0,0; facing right; about 360 high)
BLACK, ROBE = "#14121a", "#1c1a24"


def tears(on=True):
    return "".join(path(f"M{x} {y} q-4 10 0 16 q4 -6 0 -16", "#bfe0f4", e=op(.9)) for x, y in ((-4, -300), (19, -300))) if on else ""


def bishop(x, y, s=1.0, flip=1, mode="black", arms="down", mouth="calm", weep=False, hat=True, ill=False):
    """Bishop Peter. mode: black (cassock, klobuk, panagia), gold (sakkos and mitre), plain (a simple grey coat and a cap)."""
    pale = "#e6d2bc" if not ill else "#d8d0c4"
    if mode == "plain":
        coat = "#6a6a62"
        b = legs("#3a3a34", "#241a12", stride=10)
        b += path("M-42 -266 C-20 -282 22 -282 44 -266 L52 -100 L-52 -100 Z", coat) + path("M2 -270 L4 -100", "none", "#4a4a44", 5)
        b += rect(-12, -292, 28, 22, pale) + circ(4, -314, 32, pale) + face(pale, "#3a2a20", "smile", cheeks=True)
        b += path("M-24 -300 C-20 -262 26 -262 32 -300 C20 -284 -6 -284 -24 -300 Z", "#4a3a30")
        b += path("M-32 -330 C-30 -362 38 -366 40 -334 L58 -330 L34 -326 C20 -340 -10 -340 -32 -330 Z", "#5a4a3a")
        b += limb([(-34, -252), (-60, -200), (-62, -150)], coat, 24, pale, 12) + limb([(34, -252), (80, -206), (118, -240)], coat, 24, pale, 12)
        b += line(112, -250, 150, 0, "#5a3c20", 9)
        return g(b, x, y, s, flip)
    if mode == "gold":
        robe, trim = "#caa54a", "#8a6420"
    else:
        robe, trim = ROBE, "#3a3644"
    b = path("M-12 -40 q-6 40 -4 44 h40 q4 -6 -2 -44 Z", BLACK)
    b += path("M-46 -266 C-20 -286 26 -286 48 -266 L82 0 L-82 0 Z", robe)
    b += path("M2 -270 L6 0", "none", trim, 7) + path("M-46 -266 C-20 -286 26 -286 48 -266", "none", trim, 7)
    if mode == "gold":
        b += "".join(path(f"M{xx} {yy} h22 M{xx+11} {yy-12} v26", "none", "#7a1c20", 6) for xx, yy in ((-36, -200), (20, -200), (-44, -120), (30, -120), (-30, -50), (22, -50)))
    else:
        b += path("M-36 -266 C-20 -230 28 -230 44 -266", "none", "#2c2a36", 6)
    b += rect(-10, -292, 28, 24, pale) + circ(4, -314, 32, pale) + face(pale, "#2a1c14", mouth) + tears(weep)
    b += path("M-24 -298 C-30 -250 -16 -214 6 -196 C30 -214 44 -250 34 -298 C20 -278 -4 -276 -24 -298 Z", "#2a2020") + path("M2 -218 q4 14 2 22", "none", "#8a8480", 4)
    b += path("M-10 -292 q15 -9 30 0", "none", "#2a2020", 6)
    if hat:
        if mode == "gold":
            b += path("M-30 -338 C-34 -396 40 -402 42 -340 Z", "#d8b450") + path("M-30 -338 L42 -340", "none", "#8a6420", 7) + path("M6 -394 v-24 M-4 -406 h20", "none", "#8a6420", 5)
            b += circ(6, -372, 7, "#b82a30") + circ(-14, -354, 5, "#2a8a5a") + circ(26, -354, 5, "#2a5aa8")
        else:
            b += path("M-26 -342 L-30 -392 C-4 -400 24 -400 40 -392 L38 -342 Z", BLACK) + ell(4, -342, 42, 9, BLACK) + path("M-20 -352 C-60 -330 -66 -280 -52 -236 C-40 -290 -34 -330 -20 -340 Z", BLACK)
    b += circ(8, -216, 13, "#d8b450", 'stroke="#8a6420" stroke-width="3"') + path("M-4 -228 L8 -216", "none", "#8a6420", 3) + path("M12 -236 L8 -258 M-4 -246 L8 -258", "none", "#8a6420", 3)
    sl = robe
    if arms == "down":
        b += limb([(-36, -252), (-62, -190), (-52, -128)], sl, 28, pale, 13) + limb([(36, -252), (64, -190), (54, -128)], sl, 28, pale, 13)
    elif arms == "read":
        b += limb([(-36, -252), (-70, -196), (-30, -168)], sl, 28, pale, 13) + limb([(36, -252), (74, -196), (38, -168)], sl, 28, pale, 13)
        b += rect(-34, -176, 80, 54, "#7a2028", 4) + rect(-28, -170, 68, 42, "#d8b450", 3) + path("M6 -168 v38 M-14 -149 h40", "none", "#7a2028", 5)
    elif arms == "hands":
        b += limb([(-36, -252), (-58, -190), (-6, -176)], sl, 28, pale, 13) + limb([(36, -252), (60, -190), (10, -174)], sl, 28, pale, 13)
    elif arms == "open":
        b += limb([(-36, -252), (-86, -222), (-112, -180)], sl, 28, pale, 13) + limb([(36, -252), (84, -226), (100, -184)], sl, 28, pale, 13)
    elif arms == "cross":
        b += limb([(-36, -252), (-58, -190), (-6, -176)], sl, 28, pale, 13) + limb([(36, -252), (80, -226), (92, -286)], sl, 28, pale, 13)
        b += line(92, -300, 92, -250, "#d8b450", 6) + line(80, -288, 104, -288, "#d8b450", 6)
    return g(b, x, y, s, flip)


def sisoy(x, y, s=1.0, flip=1, arms="candle", mouth="calm", lean=0, rub=False):
    """Old, lean, stooping; the eyes bulge like a crayfish's; a greenish thin beard; a faded skullcap; a worn cassock."""
    robe = "#3e3a42"
    body = path("M-40 -262 C-18 -278 24 -278 42 -262 L66 0 L-66 0 Z", robe) + path("M0 -266 L4 0", "none", "#2a2630", 5)
    body += path("M-10 -40 q-6 40 -4 44 h40 q4 -6 -2 -44 Z", BLACK)
    h = rect(-10, -290, 26, 24, "#d4b090") + circ(6, -312, 30, "#d4b090")
    h += circ(-4, -316, 10.5, "#f0e8e0") + circ(21, -316, 10.5, "#f0e8e0") + circ(-2, -316, 4.5, INK) + circ(23, -316, 4.5, INK)
    h += path("M-14 -318 q10 -6 20 -1 M12 -319 q10 -5 19 1", "none", "#8a8a80", 4) + path("M8 -310 q9 10 -1 14", "none", "#a8785a", 3)
    h += path("M-2 -288 q8 " + ("8" if mouth == "calm" else "-2") + " 16 0", "none", "#6a3a30", 3.5)
    h += path("M-20 -296 C-24 -258 -8 -232 8 -226 C28 -236 36 -262 30 -296 C20 -280 4 -284 -6 -290 C-12 -284 -16 -286 -20 -296 Z", "#a4b49a")
    h += path("M-24 -332 C-20 -350 30 -350 34 -332 C20 -340 -8 -340 -24 -332 Z", "#4a4650") + path("M-28 -328 C-26 -372 36 -376 38 -330 Z", "#2c2832")
    h += path("M-26 -330 L38 -332", "none", "#1c1a22", 5)
    ar = ""
    if arms == "candle":
        ar += limb([(-34, -250), (-50, -190), (-20, -150)], robe, 24, "#d4b090", 12) + limb([(34, -250), (70, -214), (96, -236)], robe, 24, "#d4b090", 12)
        ar += rect(88, -262, 14, 50, "#f4ecd0", 3) + path("M95 -264 q-9 -22 0 -40 q9 18 0 40", "#ffcf66") + glow(95, -280, 120, "#ffd27a", .55)
    elif arms == "rub":
        ar += limb([(-34, -250), (-24, -190), (50, -170)], robe, 24, "#d4b090", 12) + limb([(34, -250), (84, -212), (130, -176)], robe, 24, "#d4b090", 12)
    elif arms == "point":
        ar += limb([(-34, -250), (-50, -190), (-20, -150)], robe, 24, "#d4b090", 12) + limb([(34, -250), (84, -226), (116, -270)], robe, 24, "#d4b090", 12)
    else:
        ar += limb([(-34, -250), (-50, -190), (-20, -150)], robe, 24, "#d4b090", 12) + limb([(34, -250), (50, -190), (20, -150)], robe, 24, "#d4b090", 12)
    return g(rot(body + h + ar, lean, 0, 0), x, y, s, flip)


def mother(x, y, s=1.0, flip=1, arms="clasp", mouth="smile", kneel=False, kerchief="#7a3a3a"):
    """The old mother: dark dress, apron, a kerchief tied under her chin, kind tired eyes."""
    dress, apron = "#4a3a3a", "#d8d0c0"
    b = ""
    if kneel:
        b += path("M-50 -226 C-24 -246 20 -246 46 -226 L110 0 L-90 0 Z", dress) + path("M-30 -150 L40 -150 L56 -30 L-44 -30 Z", apron)
        top = 40
    else:
        b += path("M-44 -190 L44 -190 C60 -120 84 -50 88 0 L-88 0 C-84 -50 -62 -120 -44 -190 Z", dress) + path("M-30 -180 L30 -180 L40 -40 L-40 -40 Z", apron)
        top = 0
    t = path("M-40 -262 C-16 -280 20 -280 42 -262 L38 -180 L-38 -180 Z", dress) + path("M-14 -274 L4 -248 L22 -274 Z", "#cfc8b8")
    t += path("M-34 -308 C-46 -374 46 -380 42 -308 C42 -282 36 -262 28 -258 L-26 -258 C-34 -270 -34 -290 -34 -308 Z", kerchief)
    t += rect(-8, -290, 24, 24, "#dcb894") + circ(4, -312, 29, "#dcb894") + face("#dcb894", "#8a8a84", mouth)
    t += path("M-18 -300 q8 6 16 0 M20 -300 q6 6 12 0", "none", "#b88a6a", 2.5)
    t += path("M-30 -326 C-20 -352 30 -352 38 -322 C24 -338 -10 -342 -30 -326 Z", kerchief) + path("M-22 -272 L34 -268 L28 -250 L-14 -252 Z", kerchief)
    if arms == "clasp":
        t += limb([(-34, -250), (-50, -196), (2, -182)], dress, 22, "#dcb894", 11) + limb([(34, -250), (52, -196), (8, -180)], dress, 22, "#dcb894", 11)
    elif arms == "pray":
        t += limb([(-34, -250), (-44, -196), (4, -230)], dress, 22, "#dcb894", 11) + limb([(34, -250), (50, -196), (10, -232)], dress, 22, "#dcb894", 11)
    elif arms == "reach":
        t += limb([(-34, -250), (-80, -214), (-130, -190)], dress, 22, "#dcb894", 11) + limb([(34, -250), (52, -196), (8, -180)], dress, 22, "#dcb894", 11)
    elif arms == "cup":
        t += limb([(-34, -250), (-50, -196), (2, -182)], dress, 22, "#dcb894", 11) + limb([(34, -250), (70, -214), (62, -190)], dress, 22, "#dcb894", 11)
    b += g(t, 0, top)
    return g(b, x, y, s, flip)


def katya(x, y, s=1.0, flip=1, mouth="calm", arms="down", cry=False):
    """A girl of eight: red hair standing like a halo, a snub nose, sly eyes, a blue dress with a pinafore."""
    sk = "#f0c8a8"
    b = ""
    b += circ(4, -318, 64, "#e0753a") + "".join(path(f"M{4 + 58 * math.cos(a):.0f} {-318 + 58 * math.sin(a):.0f} l{20 * math.cos(a):.0f} {20 * math.sin(a):.0f}", "none", "#e0753a", 8) for a in [k * .5 for k in range(13)])
    b += limb([(-12, -110), (-14, -10)], "#f4ecdc", 18) + limb([(16, -110), (18, -10)], "#f4ecdc", 18)
    b += path("M-14 -30 L-14 4 L30 4 L24 -30 Z M20 -30 L20 4 L-6 4", "#2a2020")
    b += path("M-34 -150 L38 -150 L56 -50 L-52 -50 Z", "#3a6aa8") + path("M-40 -250 C-18 -266 22 -266 44 -250 L38 -150 L-34 -150 Z", "#3a6aa8") + path("M-26 -240 L30 -240 L34 -150 L-24 -150 Z", "#f0e8d8")
    b += rect(-6, -280, 22, 20, sk) + circ(4, -306, 30, sk) + face(sk, "#8a4a20", mouth, True)
    b += path("M-12 -352 C-4 -372 24 -372 34 -352 C20 -358 4 -358 -12 -352 Z", "#e0753a") + path("M-26 -330 q-10 20 -4 40 M36 -330 q8 20 4 40", "none", "#e0753a", 9)
    b += rect(-26, -346, 60, 7, "#2a5aa8", 3)
    if cry:
        b += "".join(path(f"M{xx} {yy} q-4 10 0 16 q4 -6 0 -16", "#bfe0f4", e=op(.95)) for xx, yy in ((-4, -290), (19, -290))) + path("M-3 -278 q9 -9 18 0", "none", "#7a3a30", 3.5)
    if arms == "down":
        b += limb([(-34, -240), (-48, -190), (-40, -140)], "#3a6aa8", 18, sk, 10) + limb([(36, -240), (50, -190), (42, -140)], "#3a6aa8", 18, sk, 10)
    elif arms == "face":
        b += limb([(-34, -240), (-44, -190), (-6, -290)], "#3a6aa8", 18, sk, 10) + limb([(36, -240), (50, -190), (42, -140)], "#3a6aa8", 18, sk, 10)
    elif arms == "plead":
        b += limb([(-34, -240), (-30, -180), (-6, -180)], "#3a6aa8", 18, sk, 10) + limb([(36, -240), (44, -180), (14, -178)], "#3a6aa8", 18, sk, 10)
    return g(b, x, y, s, flip)


def boy(x, y, s=1.0, flip=1, mouth="smile"):
    """Pavlusha: barefoot and bareheaded, in a white shirt, a naive smile."""
    b = limb([(-14, -80), (-16, -6)], "#d8c8a8", 14) + limb([(14, -80), (16, -6)], "#d8c8a8", 14) + path("M-30 -140 L30 -140 L26 -62 L-26 -62 Z", "#e8e0d0") + path("M-34 -140 C-14 -156 18 -156 34 -140 Z", "#e8e0d0")
    b += rect(-5, -166, 14, 18, SKIN) + circ(2, -186, 22, SKIN) + path("M-18 -196 C-20 -224 26 -224 24 -196 C12 -208 -6 -208 -18 -196 Z", "#7a5a30")
    b += circ(-6, -188, 2.6, INK) + circ(12, -188, 2.6, INK) + path("M-6 -178 q9 10 18 0", "none", "#8a2e28", 3) + ell(-10, -176, 5, 3.5, "#e08a7a", op(.6)) + ell(16, -176, 5, 3.5, "#e08a7a", op(.6))
    b += limb([(-22, -134), (-34, -100), (-26, -70)], "#e8e0d0", 12, SKIN, 7) + limb([(22, -134), (34, -100), (26, -70)], "#e8e0d0", 12, SKIN, 7)
    return g(b, x, y, s, flip)


def attendant(x, y, s=1.0, flip=1, mouth="calm", arms="down"):
    """The bishop's young cell-attendant: black cassock, a soft black cap, a thin fair beard."""
    b = path("M-40 -262 C-18 -278 22 -278 40 -262 L66 0 L-66 0 Z", ROBE) + path("M0 -266 L4 0", "none", "#3a3644", 5) + path("M-10 -40 q-6 40 -4 44 h40 q4 -6 -2 -44 Z", BLACK)
    b += rect(-8, -290, 24, 24, SKIN) + circ(4, -312, 29, SKIN) + face(SKIN, "#5a3a20", mouth) + path("M-18 -296 C-14 -270 20 -270 28 -296 C16 -284 -2 -284 -18 -296 Z", "#a88a58")
    b += path("M-26 -330 C-24 -366 32 -368 34 -330 Z", BLACK) + path("M-28 -328 L36 -330", "none", "#0a0810", 6)
    if arms == "down":
        b += limb([(-34, -250), (-48, -190), (-34, -140)], ROBE, 24, SKIN, 12) + limb([(34, -250), (50, -190), (36, -140)], ROBE, 24, SKIN, 12)
    elif arms == "scared":
        b += limb([(-34, -250), (-60, -200), (-16, -230)], ROBE, 24, SKIN, 12) + limb([(34, -250), (58, -200), (18, -228)], ROBE, 24, SKIN, 12)
    return g(b, x, y, s, flip)


def doctor(x, y, s=1.0, flip=1):
    """Ivan Andreich: a stout old man, a long grey beard, a dark frock coat, a bag."""
    b = legs("#22242e")
    b += path("M-60 -262 C-24 -286 30 -286 64 -262 C86 -200 80 -130 62 -96 L-62 -96 C-82 -130 -84 -200 -60 -262 Z", "#2a2c3a") + path("M2 -270 L4 -100", "none", "#14141c", 5)
    b += path("M-14 -276 L4 -250 L22 -276 Z", "#efe9da")
    b += rect(-8, -292, 26, 24, SKIN) + circ(4, -314, 33, SKIN) + face(SKIN, "#d8d4cc", "sad") + path("M-30 -318 C-36 -352 42 -354 38 -320 C20 -336 -6 -336 -30 -318 Z", "#d4d0c8")
    b += path("M-26 -298 C-30 -240 -10 -190 8 -170 C30 -190 46 -240 36 -298 C20 -280 -4 -280 -26 -298 Z", "#dcdad4")
    b += path("M-18 -330 q10 -6 18 0", "none", "#d4d0c8", 5)
    b += limb([(-44, -250), (-62, -190), (-48, -134)], "#2a2c3a", 28, SKIN, 13) + limb([(44, -250), (80, -200), (104, -150)], "#2a2c3a", 28, SKIN, 13)
    b += rect(86, -154, 70, 54, "#4a3020", 6) + path("M96 -154 q26 -22 50 0", "none", "#2a1a10", 7)
    return g(b, x, y, s, flip)


def merchant(x, y, s=1.0, flip=1):
    """Yerakin, the young millionaire: a long coat, boots, a big black beard and a big gesture."""
    b = limb([(-22, -158), (-26, -10)], "#1c1a20", 34) + limb([(22, -158), (28, -10)], "#1c1a20", 34)
    b += "".join(path(f"M{xx-18} -30 L{xx-18} 2 L{xx+38} 2 C{xx+40} -16 {xx+20} -22 {xx+18} -30 Z", "#0c0a0c") for xx in (-26, 28))
    b += path("M-62 -262 C-26 -290 32 -290 64 -262 L84 -60 L-84 -60 Z", "#3a2c4a") + rect(-48, -170, 98, 16, "#c79a4a") + path("M6 -266 L8 -60", "none", "#1c1424", 6)
    b += path("M-38 -250 L40 -246 L36 -210 L-30 -212 Z", "#d8b450", e=op(.8))
    b += rect(-10, -296, 30, 26, "#d8a888") + circ(4, -322, 36, "#d8a888") + face("#d8a888", "#140e0a", "shout", True)
    b += path("M-30 -310 C-34 -250 -14 -224 6 -216 C34 -226 46 -256 40 -310 C26 -290 -6 -290 -30 -310 Z", "#17120f") + ell(8, -284, 11, 12, "#5a1a18")
    b += path("M-34 -336 C-30 -382 38 -386 44 -338 C24 -358 -8 -356 -34 -336 Z", "#17120f")
    b += limb([(-52, -258), (-100, -300), (-84, -372)], "#3a2c4a", 30, "#d8a888", 17) + limb([(52, -258), (112, -240), (156, -290)], "#3a2c4a", 30, "#d8a888", 17)
    return g(b, x, y, s, flip)


def monk(x, y, s=1.0, flip=1, mouth="calm", cap=True, beard="#2a2020", sing=False, held=None, hair="#2a2020"):
    """A monk of the choir."""
    b = path("M-40 -262 C-18 -278 22 -278 40 -262 L66 0 L-66 0 Z", ROBE) + path("M0 -266 L4 0", "none", "#3a3644", 5)
    b += rect(-8, -290, 24, 24, SKIN) + circ(4, -312, 29, SKIN) + face(SKIN, hair, "laugh" if sing else mouth)
    b += path("M-20 -296 C-22 -256 -2 -230 8 -226 C26 -234 34 -262 30 -296 C20 -282 4 -286 -6 -290 C-10 -284 -16 -286 -20 -296 Z", beard)
    if cap:
        b += path("M-26 -330 C-24 -368 32 -370 34 -330 Z", BLACK) + path("M-28 -328 L36 -330", "none", "#0a0810", 6)
    b += limb([(-34, -250), (-50, -190), (-14, -170)], ROBE, 24, SKIN, 12) + limb([(34, -250), (50, -190), (16, -170)], ROBE, 24, SKIN, 12)
    if held:
        b += rect(-30, -196, 62, 40, held, 3) + line(1, -196, 1, -156, "#2a1a10", 3)
    return g(b, x, y, s, flip)


def folk(x, y, s=1.0, flip=1, kind="woman", col="#7a3a3a", mouth="calm", bow=0):
    """Plain villagers: a kerchief or a cap, a long dress or a coat."""
    skin = "#dcb894"
    if kind == "woman":
        b = path("M-40 -190 L40 -190 C58 -120 80 -50 84 0 L-84 0 C-80 -50 -58 -120 -40 -190 Z", "#4a3e48") + path("M-38 -262 C-16 -278 20 -278 40 -262 L36 -184 L-36 -184 Z", col)
        b += path("M-34 -308 C-46 -374 46 -380 42 -308 C42 -282 36 -262 28 -258 L-26 -258 C-34 -270 -34 -290 -34 -308 Z", col)
        b += rect(-8, -290, 24, 24, skin) + circ(4, -312, 28, skin) + face(skin, "#5a3a20", mouth)
        b += path("M-30 -326 C-20 -352 30 -352 38 -322 C24 -338 -10 -342 -30 -326 Z", col) + path("M-22 -272 L34 -268 L28 -250 L-14 -252 Z", col)
        b += limb([(-34, -250), (-50, -196), (2, -182)], col, 22, skin, 11) + limb([(34, -250), (52, -196), (8, -180)], col, 22, skin, 11)
    else:
        b = legs("#2a2830") + path("M-42 -262 C-20 -280 22 -280 44 -262 L52 -100 L-52 -100 Z", col)
        b += rect(-8, -290, 24, 24, skin) + circ(4, -312, 30, skin) + face(skin, "#3a2a20", mouth) + path("M-28 -328 C-26 -366 34 -368 36 -328 Z", "#3a3a40") + path("M-30 -326 L40 -328", "none", "#22222a", 6)
        b += path("M-22 -298 C-16 -260 22 -260 32 -298 C20 -282 -6 -284 -22 -298 Z", "#8a8478")
        b += limb([(-34, -250), (-52, -196), (-44, -146)], col, 23, skin, 12) + limb([(34, -250), (52, -196), (46, -146)], col, 23, skin, 12)
    return g(rot(b, bow, 0, 0), x, y, s, flip)


def head_only(x, y, r, skin, kerchief=None, sc=1.0):
    """A face in a crowd: head and shoulders, small."""
    b = ell(x, y + r * 1.9, r * 1.5, r * 1.1, kerchief or "#2a2630") + circ(x, y, r, skin)
    if kerchief:
        b += path(f"M{x-r*1.05:.0f} {y+r*.2:.0f} C{x-r*1.2:.0f} {y-r*1.5:.0f} {x+r*1.2:.0f} {y-r*1.5:.0f} {x+r*1.05:.0f} {y+r*.2:.0f} L{x+r*.7:.0f} {y-r*.3:.0f} L{x-r*.7:.0f} {y-r*.3:.0f} Z", kerchief)
    b += circ(x - r * .35, y + r * .05, r * .09, INK) + circ(x + r * .35, y + r * .05, r * .09, INK)
    return b


def crowd(seed, y0, y1, rows, per, sc, glow_col="#ffcf80", palette=None, x0=0, x1=W, women=.6, lit=.45):
    r = R(seed)
    pal = palette or ["#6a3a3a", "#3a4a6a", "#7a5a3a", "#4a6a4a", "#8a4a5a", "#5a4a6a", "#cfc4b0", "#2a2630"]
    out = ""
    for k in range(rows):
        yy = y0 + (y1 - y0) * k / max(1, rows - 1)
        rr = sc * (0.75 + 0.5 * k / max(1, rows - 1))
        for j in range(per):
            xx = x0 + (x1 - x0) * (j + r.uniform(.1, .9)) / per
            skin = r.choice(["#e0b896", "#d4a888", "#e8c4a4", "#c89a7c"])
            ker = r.choice(pal) if r.random() < women else None
            body = head_only(xx, yy, 19 * rr, skin, ker)
            out += f'<g opacity="{lit + .5 * k / max(1, rows - 1):.2f}">{body}</g>'
    return out


def flame(x, y, s=1.0, col="#ffcf66"):
    return path(f"M{x} {y} q{-7*s:.1f} {-12*s:.1f} 0 {-26*s:.1f} q{7*s:.1f} {14*s:.1f} 0 {26*s:.1f}", col) + glow(x, y - 12 * s, 26 * s, "#ffd27a", .5)


def candles(seed, n, x0, x1, y0, y1, s=1.0):
    r = R(seed)
    return "".join(flame(r.uniform(x0, x1), r.uniform(y0, y1), s * r.uniform(.7, 1.2)) for _ in range(n))


def willow_branch(x, y, ln=170, ang=-20, s=1.0):
    r = R(int(x + y))
    b = line(0, 0, ln, 0, "#6a4a30", 4 * s)
    for k in range(7):
        a = ln * (.25 + .11 * k)
        b += ell(a, -5 * s, 7 * s, 4 * s, "#e8e4d8") if k % 2 else ell(a, 5 * s, 7 * s, 4 * s, "#dcd6c8")
    return g(rot(b, ang, 0, 0), x, y, 1.0)


def horse(x, y, s=1.0, flip=1, col="#14121a", walk=0):
    """A carriage horse in profile, facing right, hooves at 0."""
    b = ell(0, -160, 108, 50, col) + path("M62 -184 L104 -272 L146 -258 L112 -150 Z", col) + path("M118 -268 L190 -226 L180 -200 L124 -228 Z", col)
    b += path("M-100 -176 C-150 -170 -160 -110 -146 -60 C-130 -100 -116 -130 -96 -140 Z", col) + path("M108 -268 C84 -248 62 -222 56 -186", "none", "#2a2430", 9)
    for lx, a1, a2 in ((72, 4, -4), (46, -6, 6), (-52, 6, -4), (-76, -4, 6)):
        b += limb([(lx, -130), (lx + a1, -64), (lx + a2, 0)], col, 20)
    b += path("M118 -258 l-6 -26 l16 8 Z", col) + circ(160, -224, 4, "#e8d8a0")
    return g(b, x, y, s, flip)


def birch(x, y, s=1.0, seed=1, leaf="#1c2e3c"):
    r = R(seed)
    b = path("M-12 0 C-8 -100 -14 -200 -6 -330 L8 -330 C14 -200 8 -100 12 0 Z", "#e4e6e8")
    b += "".join(path(f"M{r.uniform(-10, 4):.0f} {-a} l{r.uniform(6, 14):.0f} 0", "none", "#22262c", 4) for a in range(30, 320, 28))
    b += "".join(ell(r.uniform(-60, 70), r.uniform(-420, -300), r.uniform(26, 44), r.uniform(14, 24), leaf, op(.85)) for _ in range(9))
    return g(b, x, y, s)


def cross_grave(x, y, s=1.0, col="#e8ecf0"):
    return g(rect(-5, -70, 10, 70, col) + rect(-20, -54, 40, 9, col) + path("M-26 0 q26 -14 52 0 Z", "#3a3e4c"), x, y, s)


def dome(x, y, r, col="#d8b450", cross=True, lit=True):
    b = path(f"M{x-r} {y} C{x-r*1.2} {y-r*1.1} {x-r*.2} {y-r*1.7} {x} {y-r*2.1} C{x+r*.2} {y-r*1.7} {x+r*1.2} {y-r*1.1} {x+r} {y} Z", col)
    b += path(f"M{x-r*.5} {y-r*.2} C{x-r*.6} {y-r*1.0} {x-r*.2} {y-r*1.5} {x} {y-r*1.9}", "none", "#fff2b0", r * .09, op(.7)) + rect(x - r * .5, y, r, r * .55, "#efe8da")
    if cross:
        b += line(x, y - r * 2.1, x, y - r * 2.8, "#c79a4a", max(3, r * .07)) + line(x - r * .22, y - r * 2.55, x + r * .22, y - r * 2.55, "#c79a4a", max(3, r * .07)) + circ(x, y - r * 2.12, r * .08, "#c79a4a")
    return b


# ---------------------------------------------------------------- rooms
def iconostasis(y0=0, h=420, seed=2):
    r = R(seed)
    b = rect(0, y0, W, h, "#3a2210") + "".join(rect(a, y0 + 10, 4, h - 10, "#c79a4a", 0, op(.7)) for a in range(0, W, 200))
    for row, yy in enumerate((y0 + 24, y0 + 24 + h * .44)):
        for a in range(10, W - 120, 200):
            b += rect(a + 24, yy, 150, h * .38, "#1c1008", 18) + circ(a + 99, yy + h * .13, 34, "#7a4a2a") + circ(a + 99, yy + h * .13, 44, "none", 'stroke="#e0b450" stroke-width="4"') + path(f"M{a+60} {yy+h*.36:.0f} q39 -{h*.15:.0f} 78 0", "#7a2a28")
    return b


def lamp(x, y, s=1.0):
    return line(x, 0, x, y, "#8a6a30", 3) + circ(x, y + 10 * s, 12 * s, "#c8402c") + glow(x, y + 10 * s, 60 * s, "#ff9a50", .55) + circ(x, y + 10 * s, 5 * s, "#ffe090")


def bedroom(night=True, wall="#26304a", floor="#2a2028", shutters=False):
    b = rect(0, 0, W, 640, wall) + rect(0, 606, W, 34, "#161420") + rect(0, 640, W, 260, floor)
    b += "".join(line(0, y, W, y, "#12101a", 4, op(.5)) for y in range(690, 900, 46))
    return b


def bed(x, y, s=1.0, ill=False, cover="#e0d4bc"):
    b = rect(-30, -150, 20, 150, "#3a2418") + rect(430, -110, 20, 110, "#3a2418") + rect(-20, -100, 460, 80, "#4a3020")
    b += path("M-10 -100 C20 -150 400 -150 430 -96 L430 -20 L-10 -20 Z", cover) + path("M-10 -100 C20 -150 400 -150 430 -96", "none", "#bcae90", 6)
    b += path("M10 -130 C80 -160 130 -158 150 -124 L150 -92 L10 -92 Z", "#f0e8d8")
    return g(b, x, y, s)


def bishop_in_bed(x, y, s=1.0, mouth="calm", ill=False, weep=False):
    pale = "#ddd0c0" if ill else "#e6d2bc"
    b = circ(80, -150, 33, pale) + path("M62 -126 C66 -104 94 -104 100 -126 C94 -116 74 -116 62 -126 Z", "#2a2020") + face_lying(pale, mouth, weep)
    b += path("M52 -180 C56 -204 108 -206 112 -178 Z", "#f4ecdc", op(.0))
    return g(b, x, y, s)


def face_lying(pale, mouth, weep):
    b = circ(70, -154, 3.4, INK) + circ(92, -154, 3.4, INK) + path("M60 -164 q9 -5 16 0 M86 -164 q9 -4 15 1", "none", "#2a1c14", 4)
    b += path("M71 -134 q9 " + ("3" if mouth == "calm" else "-4") + " 18 0", "none", "#7a3a30", 3.5)
    if weep:
        b += "".join(path(f"M{xx} -148 q-4 10 0 16 q4 -6 0 -16", "#bfe0f4", e=op(.9)) for xx in (70, 92))
    return b


# ---------------------------------------------------------------- the pictures
def p01_vigil():
    b = vgrad(0, 0, W, H, "#160c08", "#4a2a16", "#a06a38") + iconostasis(0, 360)
    b += lamp(300, 380) + lamp(800, 400, 1.3) + lamp(1300, 380) + ell(800, 420, 780, 120, "#ffd9a0", op(.14))
    b += candles(11, 46, 40, 1560, 400, 560, 1.0)
    b += crowd(5, 560, 900, 6, 17, 1.0, lit=.55)
    # the old mother, smiling, with a willow branch, in a glow
    b += glow(1160, 640, 190, "#ffe6a0", .6) + folk(1160, 900, 1.35, 1, "woman", "#7a3a3a", "smile") + willow_branch(1150, 700, 130, -50, 1.4)
    # the bishop in gold, in tears
    b += bishop(420, 905, 1.55, 1, "gold", "cross", "calm", weep=True) + willow_branch(520, 690, 120, -60, 1.4)
    b += rect(0, 0, W, H, "#ffe8c0", 0, op(.05))
    return b


def p02_carriage():
    b = night(21, 1240, 170) + vgrad(0, 560, W, 340, "#26304c", "#3a4466", "#4a506e")
    b += "".join(cross_grave(120 + k * 90, 640 + (k % 3) * 28, .8 + (k % 3) * .15) for k in range(5)) + rect(0, 650, 560, 4, "#55608a", 0, op(.5))
    b += birch(70, 760, 1.15, 3) + birch(560, 660, .8, 4) + birch(1500, 780, 1.2, 5) + birch(1340, 650, .7, 6)
    b += path("M0 700 C500 650 1100 770 1600 690 L1600 900 L0 900 Z", "#b0a68c", op(.9)) + path("M0 790 C500 750 1100 850 1600 780 L1600 900 L0 900 Z", "#8a8068", op(.9))
    b += tufts(22, 840, 890, 30, "#3a4258")
    # the carriage
    c = rect(-110, -170, 250, 140, "#1a1822", 18) + path("M-110 -170 C-100 -214 100 -214 140 -170 Z", "#12101a") + rect(-80, -150, 80, 70, "#e8b860", 6) + rect(14, -150, 80, 70, "#c89a50", 6)
    c += circ(-58, -112, 20, "#f4d890") + glow(-40, -110, 90, "#ffcf70", .6) + circ(-60, -22, 40, "none", 'stroke="#2a2630" stroke-width="12"') + circ(80, -22, 40, "none", 'stroke="#2a2630" stroke-width="12"')
    c += "".join(line(-60, -22, -60 + 36 * math.cos(a), -22 + 36 * math.sin(a), "#2a2630", 3) for a in [k * .79 for k in range(8)])
    b += g(c, 470, 830, 1.5) + horse(950, 836, 1.15, -1, "#1a1620") + horse(1180, 842, 1.1, -1, "#14121a")
    for i, (xx, yy, ff) in enumerate(((120, 880, 1), (300, 890, 1), (1480, 880, -1), (1380, 892, -1))):
        b += folk(xx, yy, .62, ff, "woman" if i % 2 == 0 else "man", ["#3a3a4a", "#4a3a3a"][i % 2])
    return b


def p03_monastery():
    b = night(31, 1180, 170) + rect(0, 540, W, 360, "#101a30")
    b += rect(0, 520, W, 140, "#e6e8ee") + "".join(rect(a, 490, 46, 40, "#e6e8ee") for a in range(0, W, 92)) + rect(0, 650, W, 12, "#9aa0b4")
    b += rect(660, 160, 190, 500, "#eceef4") + rect(640, 150, 230, 30, "#d8dbe6") + "".join(rect(690 + k * 62, 220, 36, 90, "#6a7090", 14) for k in range(2))
    b += rect(680, 330, 150, 14, "#c9ccda") + glow(755, 400, 280, "#fff0b0", .35)
    b += dome(755, 150, 62) + dome(1010, 520, 70) + dome(1150, 520, 50) + dome(880, 520, 44) + dome(1300, 520, 58) + rect(950, 520, 400, 30, "#efe8da")
    b += rect(240, 560, 220, 110, "#2a2c40") + path("M240 560 C240 500 460 500 460 560 Z", "#2a2c40") + path("M265 668 L265 590 C265 540 435 540 435 590 L435 668 Z", "#ffcf70") + glow(350, 610, 200, "#ffcf70", .5)
    b += rect(0, 662, W, 238, "#34384e") + path("M0 700 C500 690 1100 720 1600 700 L1600 900 L0 900 Z", "#6a6a80", op(.7))
    b += monk(1250, 842, .78, -1) + monk(1350, 880, .9, -1) + monk(150, 890, 1.0, 1) + folk(640, 872, .7, 1, "woman", "#4a4a5a")
    b += g(rect(-100, -180, 200, 130, "#1a1822", 16) + path("M-100 -180 C-90 -220 90 -220 100 -180 Z", "#12101a") + circ(-40, -120, 22, "#f4d890") + circ(-50, -20, 34, "none", 'stroke="#2a2630" stroke-width="10"') + circ(60, -20, 34, "none", 'stroke="#2a2630" stroke-width="10"'), 520, 870, 1.0)
    return b


def p04_lesopolye():
    b = vgrad(0, 0, W, 560, "#9ad0ee", "#f2e8c4", "#ffe0a0") + glow(250, 150, 320, "#fff4c0", .8) + circ(250, 150, 54, "#fffbe0")
    b += "".join(ell(a, c, 130, 30, "#fffaf0", op(.8)) + ell(a + 60, c - 18, 80, 30, "#fffaf0", op(.8)) for a, c in ((780, 120), (1300, 190)))
    b += path("M0 520 C300 470 700 530 1100 480 C1400 450 1500 500 1600 490 L1600 900 L0 900 Z", "#7aa05a") + path("M0 640 C400 600 900 680 1600 620 L1600 900 L0 900 Z", "#8ab464")
    # church
    b += rect(980, 330, 220, 190, "#f4eee0") + rect(1060, 420, 60, 100, "#8a5a3a", 8) + path("M960 330 L1090 250 L1220 330 Z", "#4a7a5a") + rect(1050, 160, 80, 100, "#f4eee0") + dome(1090, 160, 46, "#4a8a6a") + rect(1065, 190, 50, 50, "#6a7a8a", 20)
    b += "".join(path(f"M{a} 520 q-6 -60 6 -90 M{a+10} 520 q6 -70 -4 -110", "none", "#6a8a4a", 6) for a in range(1240, 1560, 40))
    # huts
    b += rect(120, 400, 190, 110, "#c8a870") + path("M96 404 L215 320 L334 404 Z", "#8a6a3a") + rect(150, 430, 36, 36, "#4a6a7a") + rect(430, 420, 150, 90, "#b89860") + path("M410 424 L505 360 L600 424 Z", "#7a5a30")
    # gypsy wagon
    b += rect(560, 540, 250, 130, "#c8503a", 12) + path("M545 540 C560 470 810 470 825 540 Z", "#e8d8b0") + rect(590, 570, 70, 56, "#f0c850", 6) + circ(620, 690, 46, "none", 'stroke="#4a2c1a" stroke-width="12"') + circ(770, 690, 46, "none", 'stroke="#4a2c1a" stroke-width="12"')
    b += folk(880, 780, 1.0, -1, "woman", "#c0453a", "smile") + horse(430, 760, .7, 1, "#6a4a30")
    # sheep
    for sx, sy in ((1180, 740), (1300, 790), (1430, 730), (1500, 810)):
        b += ell(sx, sy, 56, 38, "#f4f0e4") + circ(sx + 52, sy - 8, 17, "#3a3430") + "".join(line(sx + dx, sy + 30, sx + dx, sy + 62, "#3a3430", 6) for dx in (-30, -10, 20, 38))
    # the boy Pavlusha, barefoot and bareheaded
    b += boy(700, 880, 1.7)
    return b


def p05_obnino():
    b = vgrad(0, 0, W, 520, "#8cc8f0", "#fff0c8") + glow(1300, 110, 300, "#fff4c0", .8) + circ(1300, 110, 50, "#fffbe0")
    b += path("M0 480 C400 440 900 500 1600 450 L1600 900 L0 900 Z", "#86ac5a") + path("M0 640 C500 600 1100 680 1600 640 L1600 900 L0 900 Z", "#c8b080") + path("M0 760 C500 720 1100 800 1600 760 L1600 900 L0 900 Z", "#b49a68")
    b += "".join(birch(a, 620 + (k % 3) * 20, .8 + (k % 2) * .25, 40 + k, "#5a8a46") for k, a in enumerate((90, 330, 1100, 1450, 1560)))
    # belfry with bells
    b += rect(70, 280, 14, 250, "#5a3a20") + rect(250, 280, 14, 250, "#5a3a20") + rect(60, 270, 214, 16, "#5a3a20") + path("M40 272 L167 190 L294 272 Z", "#7a5a3a") + path("M130 286 q-20 40 -20 72 h110 q0 -32 -20 -72 Z", "#d8b450") + circ(167, 366, 8, "#7a5a20")
    # procession (moving right to left? the icon leads) : icon on poles
    b += g(rect(-50, -230, 100, 150, "#d8b450", 10) + rect(-38, -218, 76, 126, "#6a3a28", 8) + circ(0, -170, 24, "#e0b890") + circ(0, -170, 36, "none", 'stroke="#ffe090" stroke-width="5"') + line(-40, -80, -40, 40, "#5a3a20", 8) + line(40, -80, 40, 40, "#5a3a20", 8), 760, 700, 1.1)
    b += folk(660, 890, 1.0, 1, "man", "#5a4a3a") + folk(880, 890, 1.0, -1, "man", "#6a5040") + folk(1020, 880, .9, -1, "woman", "#8a4a5a", "smile") + folk(1140, 870, .85, -1, "woman", "#3a5a8a") + folk(1250, 860, .8, -1, "man", "#5a5a4a") + folk(1360, 850, .75, -1, "woman", "#c0a050")
    b += boy(520, 890, 1.9)
    b += g(path("M0 0 L0 -150", "none", "#5a3a20", 6) + path("M0 -150 L-40 -150 L-40 -100 L0 -90 Z", "#c8402c") + circ(-20, -125, 8, "#ffd070"), 400, 880, 1.2)
    return b


def p06_sisoy():
    b = bedroom() + window(1040, 130, 280, 340, "#0e1838", None).replace("#e8dcc0", "#8a7a60") + moon(1180, 250, 40)
    b += path("M1010 640 L1350 640 L1480 900 L880 900 Z", "#9ab0e0", op(.3)) + "".join(path(f"M{1180 + k*40} 640 L{1180+k*40+(k-2)*20} 900", "none", "#12101a", 5, op(.5)) for k in range(-3, 4))
    b += frame_pic(130, 150, 120, 150, "#2a2a40") + path("M180 300 v110", "none", "#6a5a3a", 3) + circ(180, 440, 14, "#c8402c") + glow(180, 440, 90, "#ff9a50", .5)
    b += bed(80, 740, 1.3, cover="#cfc8d8")
    # the bishop sitting on the bed in a white shirt
    sit = (rect(-40, -250, 100, 170, "#ece6dc", 28) + circ(10, -290, 33, "#e6d2bc") + g(face("#e6d2bc", "#2a1c14", "sad"), 6, 24)
           + path("M-14 -276 C-20 -230 -4 -206 12 -200 C32 -210 44 -236 36 -276 C24 -260 4 -262 -14 -276 Z", "#2a2020") + limb([(-30, -230), (-50, -160), (0, -130)], "#ece6dc", 22, "#e6d2bc", 12))
    b += g(sit, 560, 740, 1.15) + sisoy(980, 880, 1.3, -1, "candle", lean=-3)
    b += glow(880, 640, 260, "#ffd27a", .35)
    return b


def table_scene(sun=True):
    return ""


def p07_dinner():
    b = room("#d6c29a", "#c8b088", "#7a5a38", 660) + window(120, 120, 300, 380, "#b4e0f4", "#9a4a40") + window(1180, 120, 300, 380, "#b4e0f4", "#9a4a40")
    b += path("M130 500 C200 440 260 470 300 430 C340 400 380 470 410 430 L410 490 L130 490 Z", "#5a8a46", op(.7)) + "".join(path(f"M{250 + k*30} {200 + k*22} l10 -8 l8 10 z", INK) for k in range(4))
    b += path("M180 520 L420 520 L760 900 L420 900 Z", "#ffe9a8", op(.4)) + path("M1180 520 L1480 520 L1300 900 L920 900 Z", "#ffe9a8", op(.35))
    b += frame_pic(720, 130, 150, 190, "#7a8458") + rect(720, 500, 180, 14, "#5a3a24")
    # diners (bodies above the table)
    b += bishop(800, 790, 1.2, 1, "black", "hands", "calm", hat=False) + mother(470, 790, 1.2, 1, "clasp", "smile") + katya(1190, 800, 1.2, -1, "calm", "down")
    b += table(220, 640, 1160, cloth="#f6f0e2", h=250) + rect(210, 630, 1180, 30, "#fffaf0") + ell(780, 632, 540, 22, "#f6f0e2")
    b += "".join(ell(a, 640, 56, 14, "#e8e2d4", 'stroke="#c8c0b0" stroke-width="2"') for a in (440, 740, 1040)) + circ(1000, 618, 20, "#fff", op(.9)) + path("M1010 600 l12 -40 l12 40 Z", "#d8c8a8")
    b += rect(620, 600, 70, 40, "#c8dcec", 8) + ell(655, 600, 35, 8, "#e8f0f8") + circ(560, 622, 16, "#c0453a")
    b += path("M0 900 L0 780 L1600 780 L1600 900 Z", "#7a5a38", op(.0))
    return b


def p08_voices():
    b = bedroom() + window(100, 120, 250, 330, "#0e1838", None).replace("#e8dcc0", "#8a7a60") + moon(225, 235, 34)
    b += path("M80 640 L380 640 L520 900 L-60 900 Z", "#9ab0e0", op(.25))
    b += bed(40, 800, 1.1, cover="#cfc8d8") + bishop_in_bed(40, 800, 1.1, "sad", True)
    # the lit doorway to the drawing room
    b += rect(900, 100, 560, 640, "#1a1018") + rect(920, 120, 520, 620, "#e8b868") + rect(920, 120, 520, 620, "#ffe0a0", 0, op(.35)) + glow(1180, 420, 420, "#ffd27a", .5)
    b += rect(920, 650, 520, 90, "#8a5a30") + frame_pic(960, 160, 110, 140, "#7a8458") + rect(1300, 140, 100, 200, "#6a3a28", 6)
    b += sisoy(1080, 740, .8, 1, "point", "calm") + mother(1320, 745, .78, -1, "cup", "smile") + katya(1230, 750, .6, -1)
    b += table(1020, 600, 380, "#5a3420", 150, "#f6f0e2") + g(rect(-34, -90, 68, 90, "#c8a860", 12) + rect(-8, -118, 16, 30, "#a8883c") + rect(-44, -28, 88, 18, "#a8883c"), 1210, 596, 1.0) + path("M1210 460 q-12 -30 8 -50 q-6 -18 4 -34", "none", "#fff", 8, op(.5))
    b += path("M0 0 L1600 0 L1600 900 L0 900 Z", "none")
    b += rect(880, 80, 30, 700, "#161420") + rect(1450, 80, 30, 700, "#161420") + rect(870, 70, 620, 36, "#161420")
    return b


def p09_abroad():
    b = vgrad(0, 0, W, 560, "#58b0e8", "#bce8f8", "#f6f2d8") + glow(1300, 150, 340, "#fff4c0", .8) + circ(1300, 150, 54, "#fffbe0")
    b += rect(0, 440, W, 200, "#2a8ac8") + "".join(path(f"M{a} {470 + k*26} q40 -14 80 0 t80 0", "none", "#bce8f8", 4, op(.7)) for k in range(6) for a in range(-40 + (k % 2) * 60, W, 160))
    b += path("M0 640 C300 560 700 600 1100 560 C1300 540 1500 580 1600 560 L1600 900 L0 900 Z", "#e8d8a8")
    # the white little church
    b += rect(930, 340, 220, 230, "#fbf8f0") + rect(1020, 440, 44, 130, "#6a8aa8", 20) + dome(1040, 340, 74, "#e8e0d0", False) + dome(1040, 340, 74, "#d8b450") + rect(960, 380, 40, 70, "#6a8aa8", 18) + rect(1100, 380, 30, 70, "#6a8aa8", 14)
    b += g(rect(-14, -330, 28, 330, "#2a5a3a") + "".join(ell(0, -80 - k * 70, 36 - k * 4, 36, "#2a6a46") for k in range(5)), 1300, 640, .9) + g(rect(-14, -330, 28, 330, "#2a5a3a") + "".join(ell(0, -80 - k * 70, 36 - k * 4, 36, "#2a6a46") for k in range(5)), 800, 650, .7)
    # the window above, and the bishop
    b += rect(0, 0, 560, 900, "#e8dcc0") + rect(40, 40, 480, 820, "#e8dcc0", 0, 'stroke="#c8b890" stroke-width="6"')
    b += path("M60 60 L500 60 L500 520 L60 520 Z", "#b8e0f4") + path("M60 520 C200 450 340 480 500 440 L500 520 Z", "#2a8ac8")
    b += rect(30, 520, 500, 40, "#c8b890")
    b += g(bishop(0, 0, 1.0, 1, "black", "down", "sad", hat=False), 290, 910, 1.15)
    b += rect(0, 700, 560, 200, "#e8dcc0") + rect(20, 690, 520, 32, "#c8b890") + rect(0, 722, 560, 178, "#c8b890", 0, op(.5))
    # the blind beggar woman with her guitar, far below
    b += g(path("M-60 0 L60 0 L40 -90 L-40 -90 Z", "#6a4a5a") + circ(0, -120, 30, "#dcb894") + path("M-34 -130 C-40 -180 44 -184 40 -128 Z", "#3a3a4a") + circ(-10, -122, 8, "#2a2a30") + circ(14, -122, 8, "#2a2a30") + path("M-8 -100 q10 10 20 0", "none", "#7a3a30", 3.5)
           + ell(60, -50, 38, 26, "#a8602a") + ell(60, -50, 12, 10, "#2a1a10") + line(30, -60, -40, -100, "#5a3418", 8) + limb([(-30, -80), (0, -60), (40, -50)], "#6a4a5a", 18, "#dcb894", 9), 1130, 880, 1.7)
    b += g(path("M0 0 L0 -140", "none", "#6a4a2a", 8), 1300, 860, 1.0)
    return b


def p10_petitions():
    b = room("#6a5a4a", "#5a4a3a", "#3a2a1c", 640) + rect(0, 0, W, 640, "#1a141c", 0, op(.2)) + window(1220, 110, 260, 340, "#9ab8d0", "#4a2a2a") + frame_pic(120, 100, 160, 200, "#4a4a40")
    b += lamp(760, 240, 1.2) + rect(740, 130, 40, 6, "#c79a4a")
    # stacks of papers (tens of thousands)
    for k in range(6):
        b += rect(180 + k * 30, 540 - k * 6, 130, 90, "#efe6d0", 3) + path(f"M{180+k*30} {580-k*6} h130 M{180+k*30} {560-k*6} h130", "none", "#bdb094", 3)
    b += rect(150, 470, 120, 170, "#efe6d0", 3) + rect(150, 430, 120, 40, "#e8dcc0", 3) + rect(160, 395, 100, 36, "#efe6d0", 3)
    b += rect(420, 720, 780, 40, "#5a3a22") + "".join(rect(a, 750, 30, 150, "#4a2e1a") for a in (440, 1140))
    b += bishop(800, 760, 1.55, -1, "black", "hands", "sad", hat=True) 
    b += rect(380, 600, 880, 40, "#6a4428") + rect(380, 640, 880, 100, "#4a2e1a") + rect(400, 590, 120, 10, "#efe6d0") + ell(1100, 590, 80, 12, "#efe6d0", op(.9))
    # frightened petitioners bowing deep, and papers flung on the floor
    b += folk(250, 900, 1.3, 1, "woman", "#5a5a6a", "sad", bow=26) + folk(1420, 905, 1.25, -1, "man", "#4a3a3a", "sad", bow=24) + folk(1250, 900, 1.0, -1, "woman", "#3a5a4a", "sad", bow=16)
    b += "".join(path(f"M{a} {y} l36 -14 l14 30 l-38 12 Z", "#efe6d0") for a, y in ((620, 860), (700, 880), (860, 870), (960, 890), (540, 885)))
    return b


def p11_yerakin():
    b = room("#6a5a4a", "#5a4a3a", "#3a2a1c", 640) + rect(0, 0, W, 640, "#1a141c", 0, op(.2)) + window(120, 110, 260, 340, "#9ab8d0", "#4a2a2a") + lamp(900, 230, 1.2)
    b += merchant(1060, 900, 1.55, -1) + glow(900, 520, 400, "#ffe0a0", .22)
    b += g(bishop(0, 0, 1.0, 1, "black", "hands", "sad", hat=True), 480, 900, 1.45)
    b += "".join(path(f"M{1240 + k*40} {330 + k*30} l30 -10 M{1250 + k*40} {290 + k*30} l30 -20", "none", "#c79a4a", 5, op(.8)) for k in range(3))
    b += path("M1250 330 q40 -40 80 0 M1280 290 q50 -50 100 0", "none", "#c79a4a", 5, op(.0))
    return b


def p12_vespers():
    b = vgrad(0, 0, W, H, "#07050c", "#1c1020", "#2a1a1c") + iconostasis(0, 330, 7).replace("#3a2210", "#160e0e") + rect(0, 0, W, 330, "#000", 0, op(.35))
    b += lamp(400, 350) + lamp(1200, 350) + candles(41, 18, 100, 1500, 360, 520, 1.1)
    # the choir of monks with candles
    for k, xx in enumerate(range(420, 1260, 130)):
        b += monk(xx, 640 + (k % 2) * 16, .9, 1 if xx < 840 else -1, sing=True, beard=["#2a2020", "#6a6a68", "#17120f"][k % 3], held="#e8dcc0" if k % 2 == 0 else None)
    b += rect(380, 560, 900, 12, "#c79a4a", 0, op(.6)) + glow(840, 620, 500, "#ffc060", .22)
    b += rect(0, 700, W, 200, "#0c080c")
    # the bishop sits in the dark sanctuary, weeping
    b += rect(0, 540, 330, 360, "#0a060a") + rect(-20, 700, 380, 40, "#2a1a14") + g(bishop(0, 0, 1.0, 1, "black", "hands", "calm", weep=True, hat=False), 190, 760, 1.5)
    b += glow(250, 460, 160, "#ffb860", .35)
    b += rect(0, 0, W, H, "#000", 0, op(.15))
    return b


def p13_spring():
    b = vgrad(0, 0, W, 600, "#6ab4ee", "#bce4fa", "#f6f0d8") + "".join(ell(a, c, 150, 34, "#fff", op(.85)) + ell(a + 70, c - 20, 90, 34, "#fff", op(.85)) for a, c in ((300, 120), (1050, 90), (1400, 220)))
    # larks
    b += "".join(path(f"M{a} {c} q14 -14 28 0 q14 -14 28 0", "none", "#3a3040", 4) for a, c in ((560, 80), (700, 150), (860, 60), (1180, 170)))
    # the cathedral
    b += rect(60, 290, 420, 330, "#f4eee0") + "".join(rect(90 + k * 90, 380, 44, 150, "#6a8aa8", 20) for k in range(4)) + rect(190, 530, 100, 90, "#8a5a3a", 8)
    b += rect(190, 190, 100, 110, "#f4eee0") + dome(240, 190, 52) + dome(110, 290, 40) + dome(420, 290, 40) + rect(200, 215, 80, 56, "#6a8aa8", 24)
    b += path("M0 620 C500 590 1100 650 1600 610 L1600 900 L0 900 Z", "#c8b890") + path("M0 760 C500 730 1100 800 1600 760 L1600 900 L0 900 Z", "#b0a078")
    # water in the ditch
    b += path("M0 700 C400 690 900 740 1600 700 L1600 740 C900 780 400 730 0 744 Z", "#8ac8e8") + "".join(path(f"M{a} {712 + (a % 3) * 8} q30 -8 60 0", "none", "#e8f8ff", 4) for a in range(30, 1600, 130))
    b += blossom_tree(820, 640, 1.3, 7, "#8ac060") + blossom_tree(1200, 650, 1.0, 8, "#7ab050") + blossom_tree(1480, 640, 1.2, 9, "#9acc68")
    b += "".join(path(f"M{a} 620 q-3 -50 4 -80 M{a+12} 620 q4 -40 -4 -70", "none", "#8aba58", 5) for a in range(500, 780, 30))
    # people going home, in their Sunday best
    b += folk(600, 870, 1.0, 1, "woman", "#c0453a") + folk(800, 890, 1.1, 1, "man", "#4a5a7a") + folk(1000, 860, .95, -1, "woman", "#3a7a5a", "smile") + folk(1300, 880, 1.05, -1, "man", "#6a4a3a") + folk(1450, 900, 1.15, -1, "woman", "#c8a040")
    b += bishop(340, 880, 1.2, 1, "black", "down", "calm")
    return b


def p14_katya():
    b = bedroom(wall="#2a2a3c", floor="#1c1822")
    # shutters: stripes of daylight
    b += rect(980, 90, 460, 440, "#15121c") + "".join(rect(990, 100 + k * 30, 440, 6, "#ffe9a8", 0, op(.85)) for k in range(14)) + rect(960, 70, 500, 28, "#3a2a22") + rect(960, 520, 500, 28, "#3a2a22")
    b += "".join(path(f"M{990 + k*10} {110 + k*30} L{480 + k*60} 900 L{560 + k*60} 900 L{1430} {130 + k*30} Z", "#ffd88a", op(.05)) for k in range(0, 14, 3))
    b += frame_pic(120, 120, 120, 150, "#2a2a40") + circ(180, 380, 14, "#c8402c") + glow(180, 380, 80, "#ff9a50", .45) + path("M180 288 v78", "none", "#6a5a3a", 3)
    b += bed(380, 790, 1.3, cover="#cfc8d8") + bishop_in_bed(380, 790, 1.3, "calm", True, True)
    b += katya(1000, 900, 1.5, -1, "calm", "plead", cry=True) + glow(1000, 480, 200, "#ffb870", .3)
    b += mother(1380, 900, .9, -1, "pray", "calm")
    return b


def p15_gospels():
    b = vgrad(0, 0, W, H, "#0a060c", "#2a1a12", "#5a3820") + iconostasis(0, 340, 4).replace("#3a2210", "#1a0e08") + rect(0, 0, W, 340, "#000", 0, op(.3))
    # a sea of lights: the people, only candles
    b += "".join(ell(a, 520 + (k % 3) * 8, 14, 10, "#2a1a10") for k, a in enumerate(range(20, 1600, 50)))
    r = R(51)
    b += "".join(flame(r.uniform(0, W), r.uniform(430, 880), r.uniform(.7, 1.5)) for _ in range(150))
    b += glow(800, 560, 500, "#ffb860", .3)
    # the lectern, the bishop reading the first Gospel
    b += rect(560, 640, 480, 14, "#c79a4a") + g(bishop(0, 0, 1.0, 1, "gold", "read", "calm"), 800, 900, 1.5)
    b += glow(800, 700, 260, "#ffe090", .5) + candles(52, 8, 560, 1040, 600, 650, 1.6)
    return b


def p16_vinegar():
    b = bedroom(wall="#2a2a3c", floor="#1c1822") + rect(0, 0, W, 120, "#1a1620") + rect(0, 100, W, 18, "#2a2430")
    b += rect(1100, 120, 330, 380, "#15121c") + "".join(rect(1110, 130 + k * 28, 310, 8, "#4a4a6a", 0, op(.5)) for k in range(12))
    b += frame_pic(150, 160, 120, 150, "#2a2a40") + circ(210, 390, 14, "#c8402c") + glow(210, 390, 80, "#ff9a50", .45) + path("M210 318 v58", "none", "#6a5a3a", 3)
    b += bed(260, 800, 1.5, cover="#cfc8d8") + g(rect(-40, -20, 150, 40, "#cfc8d8", 16), 330, 700, 1.0)
    b += bishop_in_bed(260, 800, 1.5, "sad", True)
    b += sisoy(1020, 900, 1.5, -1, "rub", lean=6) + g(rect(-24, -34, 48, 34, "#efe8dc", 10) + ell(0, -34, 24, 7, "#8a5a30") + path("M24 -24 q16 0 12 14", "none", "#efe8dc", 5), 1230, 730, 1.0)
    b += g(rect(-9, -64, 18, 64, "#f4ecd0", 3) + path("M0 -66 q-9 -22 0 -42 q9 18 0 42", "#ffcf66"), 1380, 640, 1.4) + glow(1380, 560, 300, "#ffd27a", .5) + rect(1330, 636, 100, 100, "#4a2e1a", 4)
    return b


def p17_doctor():
    b = bedroom(wall="#8a8a98", floor="#4a4650") + rect(0, 606, W, 34, "#5a5662") + rect(0, 0, W, H, "#cfd4e0", 0, op(.15))
    b += rect(1080, 100, 360, 420, "#d8e4f0") + rect(1070, 90, 380, 14, "#c8b890") + rect(1070, 516, 380, 16, "#c8b890") + line(1260, 100, 1260, 520, "#e8dcc0", 10) + line(1080, 260, 1440, 260, "#e8dcc0", 10)
    b += frame_pic(160, 140, 120, 150, "#4a5a5a") + path("M220 296 v72", "none", "#6a5a3a", 3) + circ(220, 390, 12, "#c8402c")
    b += bed(100, 800, 1.35, cover="#e8e2d4") + bishop_in_bed(100, 800, 1.35, "sad", True)
    b += doctor(980, 900, 1.5, -1) + attendant(1380, 900, 1.35, -1, "calm", "scared")
    b += path("M600 700 C640 640 700 640 720 700", "none", "#9a2a2a", 6, op(.0))
    return b


def p18_mother():
    b = bedroom(wall="#3a3040", floor="#2a2028") + frame_pic(1180, 130, 120, 150, "#2a2a40") + circ(1240, 390, 14, "#c8402c") + glow(1240, 390, 90, "#ff9a50", .5) + path("M1240 298 v78", "none", "#6a5a3a", 3)
    b += glow(500, 520, 500, "#ffcf90", .25)
    b += bed(240, 800, 1.5, cover="#e8e2d4") + bishop_in_bed(240, 800, 1.5, "calm", True)
    b += mother(380, 920, 1.35, 1, "reach", "sad", kneel=True) + katya(1020, 900, 1.45, -1, "calm", "down")
    return b


def p19_field():
    b = vgrad(0, 0, W, 560, "#4aa4ee", "#a8dcf8", "#f8f0d0") + "".join(f'<path d="M800 520 L{800 + 1100 * math.cos(a):.0f} {520 + 1100 * math.sin(a):.0f}" stroke="#fff6c8" stroke-width="30" opacity=".12"/>' for a in [k * .22 - 3.3 for k in range(16)])
    b += glow(1150, 140, 380, "#fff4c0", .9) + circ(1150, 140, 66, "#fffbe0")
    b += "".join(ell(a, c, 170, 36, "#fff", op(.9)) + ell(a + 80, c - 22, 100, 36, "#fff", op(.9)) for a, c in ((260, 150), (760, 90), (1400, 260)))
    b += path("M0 540 C300 480 700 560 1100 500 C1400 470 1500 520 1600 500 L1600 900 L0 900 Z", "#8ac060") + path("M0 640 C400 580 900 690 1600 620 L1600 900 L0 900 Z", "#e8d070") + path("M0 760 C500 700 1100 820 1600 740 L1600 900 L0 900 Z", "#7ab050")
    b += path("M300 900 C500 780 800 760 900 640 C960 580 1040 560 1100 540 L1140 556 C1060 590 1010 620 960 690 C880 800 620 840 460 900 Z", "#d8c08a")
    r = R(61)
    b += "".join(path(f"M{r.uniform(0, W):.0f} {r.uniform(580, 890):.0f} q-4 -28 6 -44", "none", r.choice(["#6a9a40", "#a8b848", "#e0c050"]), 5) for _ in range(160))
    b += "".join(path(f"M{a} {c} q16 -16 32 0 q16 -16 32 0", "none", "#2a2430", 4) for a, c in ((400, 250), (600, 330), (900, 220), (300, 400), (1300, 360)))
    b += bishop(790, 760, 1.0, 1, "plain") + glow(800, 520, 180, "#fff0a0", .35)
    return b


def p20_easter():
    b = vgrad(0, 0, W, 560, "#58b0f0", "#c4e8fa", "#fbf4d8") + glow(1400, 120, 360, "#fff4c0", .9) + circ(1400, 120, 60, "#fffbe0")
    # bell tower and church
    b += rect(1180, 190, 180, 430, "#f4eee0") + rect(1150, 182, 240, 22, "#e0d8c8") + "".join(rect(1210 + k * 70, 250, 44, 120, "#4a5a7a", 20) for k in range(2)) + dome(1270, 190, 70) + rect(1050, 400, 160, 220, "#f4eee0") + dome(1130, 400, 46) 
    b += g("".join(path(f"M{k*30} 0 q{-4} -30 0 -60", "none", "#c8a040", 4, op(.0)) for k in range(1)), 0, 0, 1)
    b += "".join(path(f"M{1240 + dx} 300 q-30 -26 -4 -52 M{1300 + dx} 300 q30 -26 4 -52", "none", "#c79a4a", 5, op(.55)) for dx in (-40, 20))
    b += path("M0 620 L1600 620 L1600 900 L0 900 Z", "#c8b080") + path("M0 760 C500 730 1100 800 1600 760 L1600 900 L0 900 Z", "#b49a68")
    # swings
    for sx in (160, 520):
        b += line(sx - 80, 640, sx, 330, "#6a4a2a", 10) + line(sx + 80, 640, sx, 330, "#6a4a2a", 10) + line(sx - 90, 650, sx + 90, 650, "#6a4a2a", 10) + rect(sx - 110, 316, 220, 18, "#8a5a3a", 6)
        b += line(sx - 50, 334, sx - 80, 590, "#4a3020", 4) + line(sx + 50, 334, sx + 80, 590, "#4a3020", 4) + rect(sx - 96, 586, 192, 14, "#c0453a", 4)
    b += folk(160, 590, .6, 1, "woman", "#3a7a5a", "laugh") + folk(540, 600, .6, -1, "woman", "#c8a040", "laugh")
    # flags and stalls
    b += path("M0 350 L1600 360", "none", "#6a4a2a", 3, op(.0)) + "".join(path(f"M{a} {330 + (a % 3) * 8} l36 18 l-36 18 Z", ["#c0453a", "#3a6aa8", "#e8c040", "#4a8a5a"][k % 4]) for k, a in enumerate(range(700, 1060, 52)))
    b += line(700, 330, 1060, 336, "#6a4a2a", 3) + rect(720, 600, 200, 100, "#a8602a", 4) + path("M700 600 L820 540 L940 600 Z", "#c0453a")
    b += "".join(ell(a, 690, 14, 18, c) for a, c in ((750, "#c0453a"), (790, "#e8c040"), (830, "#3a7a5a"), (870, "#c0453a")))
    b += crowd(62, 770, 900, 3, 11, 1.0, lit=.9, x0=560, x1=1600, women=.7)
    b += folk(1000, 900, 1.25, -1, "man", "#6a4a3a", "laugh") + folk(1210, 900, 1.2, 1, "woman", "#c0453a", "smile") + folk(1420, 900, 1.3, -1, "man", "#3a5a8a", "laugh")
    return b


def p21_cow():
    b = vgrad(0, 0, W, 600, "#3a5a98", "#e8a068", "#ffd890") + glow(300, 560, 420, "#ffe0a0", .8) + circ(300, 560, 70, "#fff0c0")
    b += path("M0 560 C400 530 900 580 1600 540 L1600 900 L0 900 Z", "#6a8a4a") + path("M0 700 C500 660 1100 740 1600 690 L1600 900 L0 900 Z", "#5a7a3e")
    # a remote little town: a fence, low huts, a church far off
    b += "".join(rect(a, 470, 130, 76, "#8a6a4a") + path(f"M{a-14} 474 L{a+65} 420 L{a+144} 474 Z", "#5a4030") for a in (720, 1000, 1280)) + rect(1500, 380, 40, 170, "#f4eee0") + dome(1520, 380, 36)
    b += "".join(rect(a, 640, 8, 70, "#4a3020") for a in range(0, 1600, 60)) + rect(0, 656, W, 8, "#4a3020") + rect(0, 682, W, 8, "#4a3020")
    # the cow
    c = ell(0, -120, 120, 70, "#f4f0e8") + ell(-40, -130, 40, 36, "#3a2a20") + ell(40, -90, 36, 30, "#3a2a20") + path("M100 -150 C140 -170 160 -150 170 -110 C160 -90 130 -100 100 -100 Z", "#f4f0e8") + circ(158, -118, 5, INK) + path("M120 -160 l-4 -26 M146 -166 l8 -24", "none", "#e8e0c8", 6) + ell(150, -96, 16, 10, "#e8a8a0")
    c += "".join(rect(a, -66, 18, 66, "#f4f0e8") for a in (-90, -50, 40, 80)) + path("M-118 -150 q-30 20 -24 70", "none", "#3a2a20", 8) + ell(-10, -62, 22, 14, "#e8a8a0")
    b += g(c, 1180, 840, 1.15, -1)
    b += mother(520, 900, 1.45, 1, "clasp", "smile", kerchief="#5a5a7a") + folk(820, 880, 1.15, -1, "woman", "#7a3a3a", "calm") + folk(960, 880, 1.1, -1, "woman", "#3a5a6a")
    b += glow(520, 560, 200, "#ffe0a0", .3)
    return b


PICTURES = {"01_vigil": p01_vigil, "02_carriage": p02_carriage, "03_monastery": p03_monastery, "04_lesopolye": p04_lesopolye, "05_obnino": p05_obnino,
            "06_sisoy": p06_sisoy, "07_dinner": p07_dinner, "08_voices": p08_voices, "09_abroad": p09_abroad, "10_petitions": p10_petitions,
            "11_yerakin": p11_yerakin, "12_vespers": p12_vespers, "13_spring": p13_spring, "14_katya": p14_katya, "15_gospels": p15_gospels,
            "16_vinegar": p16_vinegar, "17_doctor": p17_doctor, "18_mother": p18_mother, "19_field": p19_field, "20_easter": p20_easter, "21_cow": p21_cow}


def cover(title_lines, size, author, sub):
    """3000x3000: the monastery under the Palm Sunday moon, five golden domes, a willow branch in the corner."""
    b = vgrad(0, 0, 3000, 3000, "#0c1230", "#1c2a58", "#3a4a78", "#6a6a8a")
    b += stars(81, 220, 1500, 3000, 2.2)
    b += glow(640, 1470, 700, "#bccaf0", .5) + circ(640, 1470, 150, "#f2f0e0") + circ(640 - 44, 1470 - 30, 34, "#d8d8cc") + circ(640 + 40, 1470 + 44, 24, "#d8d8cc")
    k = 1.5
    b += g(rect(-800, 520, 2500, 140, "#e6e8ee") + "".join(rect(a, 490, 46, 40, "#e6e8ee") for a in range(-800, 1700, 92)) + rect(660, 160, 190, 500, "#eceef4") + rect(640, 150, 230, 30, "#d8dbe6")
           + "".join(rect(690 + j * 62, 220, 36, 90, "#6a7090", 14) for j in range(2)) + dome(755, 150, 62) + dome(1010, 520, 70) + dome(1150, 520, 50) + dome(880, 520, 44) + dome(1300, 520, 58) + rect(950, 520, 400, 30, "#efe8da")
           + glow(755, 400, 280, "#fff0b0", .35), 1167, 1160, k)
    b += rect(0, 2150, 3000, 850, "#0c1426") + path("M0 2300 C800 2250 1800 2380 3000 2300 L3000 3000 L0 3000 Z", "#1c2640")
    b += g(bishop(0, 0, 1.0, 1, "black", "down", "calm"), 900, 2900, 3.3)
    b += g(willow_branch(0, 0, 640, 0, 3.0), 1500, 2780, 1.0) + g(willow_branch(0, 0, 560, 0, 3.0), 2250, 2640, 1.0)
    b += rect(0, 0, 3000, 1180, "#0c1230", 0, op(.0))
    b += rect(110, 110, 2780, 2780, "none", 24, f'stroke="{GOLD}" stroke-width="10"') + rect(150, 150, 2700, 2700, "none", 16, f'stroke="{GOLD}" stroke-width="3"')
    t = '<g font-family="Lora, Georgia, serif" text-anchor="middle">'
    t += f'<text x="1500" y="340" font-size="100" letter-spacing="30" fill="{GOLD}">{author}</text>'
    for j, line_ in enumerate(title_lines):
        t += f'<text x="1500" y="{640 + j * (size + 20)}" font-size="{size}" font-weight="700" fill="{CREAM}">{line_}</text>'
    t += rect(1270, 1050, 460, 7, GOLD) + rect(1370, 1082, 260, 3, GOLD) + f'<text x="1500" y="1210" font-size="80" letter-spacing="16" fill="{CREAM}" opacity=".85">{sub}</text></g>'
    return svg(b + t, 3000, 3000, vignette=False)


if __name__ == "__main__":
    os.makedirs("art", exist_ok=True)
    for name, f in PICTURES.items():
        _ids[0] = 0
        open(f"art/{name}.svg", "w", encoding="utf-8").write(svg(f()))
    for fn, a in (("cover", (["The", "Bishop"], 340, "ANTON CHEKHOV", "A STORY · 1902")),
                  ("cover_ru", (["Архиерей"], 340, "АНТОН ЧЕХОВ", "РАССКАЗ · 1902"))):
        _ids[0] = 0
        open(f"art/{fn}.svg", "w", encoding="utf-8").write(cover(*a))
    print(len(PICTURES), "pictures + 2 covers")
