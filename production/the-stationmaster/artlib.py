"""Drawing helpers for the Stationmaster pictures (flat storybook style: limbs, faces, rooms, skies). Helpers adapted from the house style of the Bibliotheque art code."""
"""The illustrations of The Man in a Case: art/*.svg (1600x900) and the two covers (3000x3000). Flat storybook drawing: blue moonlight for the
frame (the hunters in the elder's barn), faded ochres and greens for Burkin's town. Belikov is always the same: dark overcoat with the collar up,
dark round spectacles, galoshes, an umbrella in its case. Run in this folder."""
import math, os, random

W, H = 1600, 900
INK, CREAM, GOLD = "#16131a", "#efe6d2", "#c79a4a"
SKIN, PALE, TAN = "#e6b792", "#e3d2bd", "#c78a62"


def R(s): return random.Random(s)
def rect(x, y, w, h, f, rx=0, e=""): return f'<rect x="{x:.0f}" y="{y:.0f}" width="{w:.0f}" height="{h:.0f}" rx="{rx}" fill="{f}" {e}/>'
def circ(x, y, r, f, e=""): return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{f}" {e}/>'
def ell(x, y, rx, ry, f, e=""): return f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{rx:.1f}" ry="{ry:.1f}" fill="{f}" {e}/>'
def path(d, f="none", s=None, w=0, e=""):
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



def man(x, y, s=1.0, flip=1, coat="#2f3a55", hair="#3a2a1c", beard=None, mouth="calm", arms="down", glasses=False, skin=SKIN):
    """A schoolmaster or official in a uniform frock coat."""
    b = legs("#22242e")
    b += path("M-40 -266 C-18 -282 20 -282 42 -266 L48 -112 L-48 -112 Z", coat) + "".join(circ(10, yy, 5, GOLD) for yy in (-236, -204, -172, -140))
    b += path("M-12 -276 L4 -256 L20 -276 Z", "#efe9da")
    b += circ(4, -312, 31, skin) + face(skin, hair, mouth)
    b += path("M-28 -310 C-36 -356 36 -362 36 -322 C18 -342 -10 -338 -28 -310 Z", hair)
    if beard:
        b += path("M-22 -298 C-18 -246 28 -246 34 -298 C20 -282 -6 -282 -22 -298 Z", beard) + path("M-6 -292 q13 -8 28 0", "none", beard, 7)
    if glasses:
        b += circ(-4, -314, 10, "none", 'stroke="#2a2a30" stroke-width="3"') + circ(19, -314, 10, "none", 'stroke="#2a2a30" stroke-width="3"')
    if arms == "down":
        b += limb([(-34, -252), (-52, -196), (-48, -146)], coat, 23, skin, 13) + limb([(34, -252), (52, -196), (48, -146)], coat, 23, skin, 13)
    elif arms == "clasp":
        b += limb([(-34, -252), (-46, -188), (4, -168)], coat, 23, skin, 13) + limb([(34, -252), (46, -188), (8, -168)], coat, 23, skin, 13)
    elif arms == "glass":
        b += limb([(-34, -252), (-52, -196), (-48, -146)], coat, 23, skin, 13) + limb([(34, -250), (60, -208), (88, -232)], coat, 23, skin, 13)
        b += path("M82 -272 h24 l-8 28 h-8 Z", "#e0b050") + line(94, -244, 94, -228, "#e8e8f0", 3)
    return g(b, x, y, s, flip)



def lady(x, y, s=1.0, flip=1, dress="#5a3e6a", hair="#5a4030", arms="clasp", mouth="smile", hat=None):
    b = path("M-40 -180 L40 -180 C62 -110 86 -50 92 0 L-92 0 C-84 -50 -62 -110 -40 -180 Z", dress) + path("M-80 -28 Q0 -8 80 -28", "none", "#00000040", 8)
    b += path("M-40 -262 C-16 -280 20 -280 42 -262 L38 -178 L-38 -178 Z", dress) + path("M-14 -274 L4 -250 L22 -274 Z", "#efe9da")
    b += circ(4, -312, 31, SKIN) + face(SKIN, hair, mouth)
    b += path("M-30 -306 C-42 -358 40 -366 38 -318 C20 -342 -8 -340 -30 -306 Z", hair) + circ(-10, -352, 19, hair)
    if hat:
        b += ell(4, -346, 56, 11, hat) + path("M-22 -350 C-20 -378 30 -378 32 -350 Z", hat) + path("M24 -366 q30 -22 34 6 q-18 -8 -34 -6 Z", "#d9c8b0")
    if arms == "clasp":
        b += limb([(-34, -250), (-50, -190), (2, -176)], dress, 22, SKIN, 11) + limb([(34, -250), (52, -190), (8, -174)], dress, 22, SKIN, 11)
    elif arms == "gasp":
        b += limb([(-34, -250), (-52, -200), (-18, -262)], dress, 22, SKIN, 11) + limb([(34, -250), (58, -200), (30, -262)], dress, 22, SKIN, 11)
    elif arms == "whisper":
        b += limb([(-34, -250), (-50, -190), (2, -176)], dress, 22, SKIN, 11) + limb([(34, -250), (68, -226), (38, -288)], dress, 22, SKIN, 11)
    return g(b, x, y, s, flip)



def dog(x, y, s=1.0, flip=1, col="#2a2018"):
    b = path("M-70 0 L-62 -44 C-66 -74 -30 -80 20 -74 C36 -100 56 -118 70 -108 L100 -98 L96 -84 L72 -82 C68 -62 62 -50 52 -42 L56 0 L42 0 L34 -34 L-34 -34 L-48 0 Z", col)
    b += path("M62 -110 q-18 -6 -18 24 q10 -4 18 -14 Z", "#140e0a") + path("M-62 -62 q-30 -8 -34 -40", "none", col, 10) + circ(76, -100, 3, "#e8d8a0")
    return g(b, x, y, s, flip)



def stars(seed, n=90, h=380, w=W, k=1.0):
    r = R(seed)
    return "".join(circ(r.uniform(0, w), r.uniform(0, h), r.uniform(.8, 2.4) * k, "#eef2ff", op(f"{r.uniform(.2, .85):.2f}")) for _ in range(n))



def moon(x, y, r=56):
    return glow(x, y, r * 4.5, "#bccaf0", .5) + circ(x, y, r, "#f2f0e0") + circ(x - r * .3, y - r * .2, r * .22, "#d8d8cc") + circ(x + r * .25, y + r * .3, r * .15, "#d8d8cc")



def night(seed, mx=1320, my=150, h=900):
    return vgrad(0, 0, W, h, "#0a1030", "#1c2a58", "#3a4a78") + stars(seed, 130, 420) + moon(mx, my)



def hut(x, y, s=1.0, wall="#8a98b8", roof="#2c2c48", lit=False):
    b = rect(-90, -86, 180, 88, wall) + path("M-116 -80 C-70 -150 -30 -170 0 -170 C40 -170 80 -140 116 -80 Z", roof)
    b += "".join(path(f"M{a} -84 q8 -34 22 -52", "none", "#4a4a6a", 3) for a in range(-90, 80, 30))
    for a in (-56, 24):
        b += rect(a, -62, 32, 34, "#ffcc6a" if lit else "#232c4c") + path(f"M{a+16} -62 v34 M{a} -45 h32", "none", "#c8d0e4", 3)
    return g(b, x, y, s)



def willow(x, y, s=1.0, col="#17263c", seed=3):
    r = R(seed)
    b = path("M-16 0 C-6 -60 -22 -100 -4 -160 L16 -158 C6 -100 22 -60 20 0 Z", "#101a2c")
    b += ell(4, -214, 100, 78, col)
    for _ in range(54):
        a = r.uniform(-104, 104)
        top = -214 - 70 * math.cos(a / 74) + r.uniform(0, 46)
        b += path(f"M{a:.0f} {top:.0f} q{a*.12:.0f} 30 {a*.1:.0f} {r.uniform(90, 150):.0f}", "none", r.choice([col, "#223652", col]), 7)
    return g(b, x, y, s)



def haystack(x, y, s=1.0, col="#4a5070"):
    return g(path("M-100 0 C-92 -90 -40 -150 0 -158 C44 -148 96 -86 104 0 Z", col) + "".join(path(f"M{a} -8 q6 -60 {-a*.5:.0f} -110", "none", "#6a7090", 3) for a in range(-70, 90, 28)), x, y, s)



def tufts(seed, y0, y1, n, col, w=W):
    r = R(seed)
    out = ""
    for _ in range(n):
        x, y = r.uniform(0, w), r.uniform(y0, y1)
        out += "".join(path(f"M{x:.0f} {y:.0f} q{d*.3:.0f} -18 {d:.0f} {-r.uniform(18, 36):.0f}", "none", col, 3) for d in (-14, -3, 9, 18))
    return out



def hay(x0, y0, w, h, seed, n=260):
    r = R(seed)
    out = path(f"M{x0} {y0+h} C{x0+w*.1} {y0} {x0+w*.5} {y0-h*.25} {x0+w} {y0+h*.4} L{x0+w} {y0+h} Z", "#8a6c30")
    for _ in range(n):
        a, c = x0 + r.uniform(.05, .95) * w, y0 + r.uniform(.2, .95) * h
        out += line(a, c, a + r.uniform(-50, 50), c + r.uniform(-16, 16), r.choice(["#c8a450", "#a8863c", "#e0c070"]), 3, op(.7))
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



def house(x, y, w, h, wall, roof, n=3, door=False):
    b = rect(x, y - h, w, h, wall) + path(f"M{x-20} {y-h} L{x+40} {y-h-76} L{x+w-40} {y-h-76} L{x+w+20} {y-h} Z", roof) + rect(x, y - h, w, 12, "#f0e6cc") + rect(x, y - 26, w, 26, "#7a6a5a")
    step = w / n
    for k in range(n):
        a = x + k * step + step / 2 - 30
        if door and k == n // 2:
            b += rect(a, y - 150, 60, 150, "#4a2c1c") + circ(a + 48, y - 74, 5, GOLD)
        else:
            b += rect(a - 8, y - h + 50, 76, 106, "#f0e6cc") + rect(a, y - h + 58, 60, 90, "#4a5a6a") + line(a + 30, y - h + 58, a + 30, y - h + 148, "#f0e6cc", 6) + line(a, y - h + 90, a + 60, y - h + 90, "#f0e6cc", 6)
    return b



def street(sky=("#9ac4dc", "#e8e4cc"), ground="#a8926a", pave="#8a7a62", gy=640):
    b = vgrad(0, 0, W, gy, *sky)
    b += "".join(ell(a, c, 130, 30, "#fbf6e8", op(.7)) + ell(a + 60, c - 18, 80, 30, "#fbf6e8", op(.7)) for a, c in ((260, 110), (1180, 80)))
    b += house(-40, gy, 420, 300, "#d8b46a", "#4a6a52") + house(430, gy, 380, 250, "#c8d0c0", "#8a4a3a") + house(870, gy, 330, 330, "#e0c8a0", "#4a6a52", 3, True) + house(1260, gy, 420, 260, "#b8a0a0", "#5a5a66")
    b += rect(0, gy, W, H - gy, ground) + rect(0, gy, W, 56, pave) + "".join(line(a, gy, a - 24, gy + 56, "#6a5a46", 3) for a in range(40, W + 60, 90))
    r = R(8)
    b += "".join(ell(r.uniform(0, W), r.uniform(gy + 80, H - 10), r.uniform(10, 30), r.uniform(4, 9), "#8a7452", op(.6)) for _ in range(60))
    return b



def blossom_tree(x, y, s=1.0, seed=4, leaf="#5a8a46"):
    r = R(seed)
    b = path("M-12 0 L-6 -170 L10 -170 L16 0 Z", "#4a3424")
    for _ in range(40):
        b += circ(r.uniform(-90, 90), r.uniform(-310, -170), r.uniform(26, 48), r.choice([leaf, "#6a9a52", "#4a7a3a"]))
    b += "".join(circ(r.uniform(-100, 100), r.uniform(-320, -170), 7, "#fbf0ee") for _ in range(26))
    return g(b, x, y, s)



def umbrella_open(x, y, r, col="#17151e"):
    return line(x, y, x, y + r * 1.5, "#0a0810", 6) + path(f"M{x-r} {y} C{x-r*.8:.0f} {y-r*.9:.0f} {x+r*.8:.0f} {y-r*.9:.0f} {x+r} {y} q{-r*.25:.0f} {-r*.14:.0f} {-r*.5:.0f} 0 q{-r*.25:.0f} {-r*.14:.0f} {-r*.5:.0f} 0 q{-r*.25:.0f} {-r*.14:.0f} {-r*.5:.0f} 0 q{-r*.25:.0f} {-r*.14:.0f} {-r*.5:.0f} 0 Z", col) + line(x, y - r * .68, x, y - r * .86, col, 6)


