"""Drawing helpers for the illustrations of Bezhin Meadow (flat storybook style, 1600x900). Imported by make_art.py."""
import math, random

W, H = 1600, 900
INK, CREAM, GOLD = "#0d1020", "#efe6d2", "#c79a4a"
SKIN = "#e9b98f"


def R(s): return random.Random(s)
def rect(x, y, w, h, f, rx=0, e=""): return f'<rect x="{x:.0f}" y="{y:.0f}" width="{w:.0f}" height="{h:.0f}" rx="{rx}" fill="{f}" {e}/>'
def circ(x, y, r, f, e=""): return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{f}" {e}/>'
def ell(x, y, rx, ry, f, e=""): return f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{rx:.1f}" ry="{ry:.1f}" fill="{f}" {e}/>'
def path(d, f="none", s=None, w=0, e=""):
    st = f' stroke="{s}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"' if s else ""
    return f'<path d="{d}" fill="{f}"{st} {e}/>'
def line(x1, y1, x2, y2, s, w, e=""): return path(f"M{x1:.0f} {y1:.0f} L{x2:.0f} {y2:.0f}", "none", s, w, e)
def g(inner, x=0, y=0, s=1.0, flip=1, e=""): return f'<g transform="translate({x:.0f} {y:.0f}) scale({s * flip:.3f} {s:.3f})" {e}>{inner}</g>'
def rot(inner, a, x=0, y=0): return f'<g transform="rotate({a} {x} {y})">{inner}</g>'
def op(o): return f'opacity="{o}"'


_ids = [0]
def _id():
    _ids[0] += 1
    return f"d{_ids[0]}"


def vgrad(x, y, w, h, *cols):
    i = _id()
    st = "".join(f'<stop offset="{k / (len(cols) - 1):.2f}" stop-color="{c}"/>' for k, c in enumerate(cols))
    return f'<defs><linearGradient id="{i}" x1="0" y1="0" x2="0" y2="1">{st}</linearGradient></defs>' + rect(x, y, w, h, f"url(#{i})")


def glow(x, y, r, col="#ffb050", o=0.6):
    i = _id()
    return (f'<defs><radialGradient id="{i}"><stop offset="0" stop-color="{col}" stop-opacity="{o}"/><stop offset=".45" stop-color="{col}" stop-opacity="{o * .35:.2f}"/>'
            f'<stop offset="1" stop-color="{col}" stop-opacity="0"/></radialGradient></defs>' + circ(x, y, r, f"url(#{i})"))


def svg(body, w=W, h=H, vignette=True):
    v = ""
    if vignette:
        v = (f'<defs><radialGradient id="vig" cx=".5" cy=".5" r=".75"><stop offset=".62" stop-color="#000" stop-opacity="0"/>'
             f'<stop offset="1" stop-color="#05060f" stop-opacity=".5"/></radialGradient></defs><rect width="{w}" height="{h}" fill="url(#vig)"/>')
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">{body}{v}</svg>'


# ---------------------------------------------------------------- sky, land, water
def stars(seed, n=120, h=500, w=W, k=1.0, x0=0):
    r = R(seed)
    return "".join(circ(x0 + r.uniform(0, w), r.uniform(0, h), r.uniform(.8, 2.6) * k, "#f2f4ff", op(f"{r.uniform(.25, .95):.2f}")) for _ in range(n))


def milky(seed=3, a=-24, cx=800, cy=250):
    r = R(seed)
    b = rot(ell(cx, cy, 1100, 70, "#aab8e8", op(.10)) + ell(cx, cy, 900, 38, "#c8d2f4", op(.12)), a, cx, cy)
    for _ in range(260):
        t = r.uniform(-1, 1)
        x, y = cx + t * 900 * math.cos(math.radians(a)) + r.gauss(0, 26), cy + t * 900 * math.sin(math.radians(a)) + r.gauss(0, 34)
        b += circ(x, y, r.uniform(.8, 2.2), "#f4f6ff", op(f"{r.uniform(.3, .9):.2f}"))
    return b


def moon(x, y, r=50, col="#f0eddc"):
    return glow(x, y, r * 4.5, "#bccaf0", .45) + circ(x, y, r, col) + circ(x - r * .3, y - r * .2, r * .2, "#d6d4c4") + circ(x + r * .28, y + r * .3, r * .14, "#d6d4c4")


def night_sky(seed=1, top="#050918", mid="#0e1a3e", bot="#26396a", h=H, n=150, band=True):
    return vgrad(0, 0, W, h, top, mid, bot) + stars(seed, n, h * .7) + (milky(seed + 1) if band else "")


def ridge(seed, y, amp, col, step=170, bottom=H, x0=-60):
    r = R(seed)
    pts = [(x0 + k * step, y + r.uniform(-amp, amp)) for k in range(int((W - x0) / step) + 3)]
    d = f"M{x0} {bottom} L{pts[0][0]} {pts[0][1]:.0f}"
    for (xa, ya), (xb, yb) in zip(pts, pts[1:]):
        d += f" C{(xa + xb) / 2:.0f} {ya:.0f} {(xa + xb) / 2:.0f} {yb:.0f} {xb} {yb:.0f}"
    return path(d + f" L{pts[-1][0]} {bottom} Z", col)


def tufts(seed, y0, y1, n, col, w=W, s=1.0):
    r = R(seed)
    out = ""
    for _ in range(n):
        x, y = r.uniform(0, w), r.uniform(y0, y1)
        out += "".join(path(f"M{x:.0f} {y:.0f} q{d * .3:.0f} {-18 * s:.0f} {d:.0f} {-r.uniform(18, 36) * s:.0f}", "none", col, 3) for d in (-14, -3, 9, 18))
    return out


def bush(x, y, s=1.0, col="#141c22", seed=1):
    r = R(seed)
    b = "".join(ell(r.uniform(-60, 60), r.uniform(-60, -10), r.uniform(34, 60), r.uniform(26, 44), col) for _ in range(7))
    return g(b, x, y, s)


def willow(x, y, s=1.0, col="#14202c", seed=3):
    r = R(seed)
    b = path("M-16 0 C-6 -60 -22 -100 -4 -160 L16 -158 C6 -100 22 -60 20 0 Z", "#0e1620")
    b += ell(4, -214, 100, 78, col)
    for _ in range(46):
        a = r.uniform(-104, 104)
        top = -214 - 70 * math.cos(a / 74) + r.uniform(0, 46)
        b += path(f"M{a:.0f} {top:.0f} q{a * .12:.0f} 30 {a * .1:.0f} {r.uniform(90, 150):.0f}", "none", r.choice([col, "#1c2e40", col]), 7)
    return g(b, x, y, s)


def tree(x, y, s=1.0, col="#0f1a1c", trunk="#0a1012", seed=5, r0=110):
    r = R(seed)
    b = path("M-14 0 C-8 -80 -16 -150 -4 -230 L12 -230 C6 -150 18 -80 16 0 Z", trunk)
    for _ in range(9):
        b += ell(r.uniform(-r0, r0) * .8, -230 - r.uniform(0, 150), r.uniform(60, 100), r.uniform(46, 76), col)
    return g(b, x, y, s)


def reeds(seed, x0, x1, y, n=40, col="#0c1816", h=120):
    r = R(seed)
    out = ""
    for _ in range(n):
        x = r.uniform(x0, x1); hh = r.uniform(.6, 1.0) * h; lean = r.uniform(-18, 18)
        out += path(f"M{x:.0f} {y:.0f} q{lean * .4:.0f} {-hh * .5:.0f} {lean:.0f} {-hh:.0f}", "none", col, r.choice([3, 4, 5]))
        if r.random() < .35:
            out += ell(x + lean, y - hh - 8, 5, 18, "#2a2218")
    return out


def water(y, h, top="#0f1c3c", bot="#050a1a", seed=2, sky_glints=True, w=W, x0=0):
    b = vgrad(x0, y, w, h, top, bot)
    if sky_glints:
        r = R(seed)
        for _ in range(26):
            b += rect(x0 + r.uniform(0, w - 120), y + r.uniform(6, h - 6), r.uniform(40, 150), 3, "#9db2e6", 2, f'opacity="{r.uniform(.12, .4):.2f}"')
    return b


def mist(y, h, col="#c4d0e8", o=.25, seed=4, w=W):
    r = R(seed)
    return "".join(ell(r.uniform(0, w), y + r.uniform(-h * .3, h * .5), r.uniform(160, 340), r.uniform(18, h * .5), col, op(f"{o * r.uniform(.5, 1):.2f}")) for _ in range(9))


# ---------------------------------------------------------------- fire
def fire(x, y, s=1.0, big=1.0):
    b = glow(x, y - 70 * s, 420 * s * big, "#ff8a2a", .5) + glow(x, y - 50 * s, 170 * s * big, "#ffd070", .55)
    f = rot(rect(-70, -14, 140, 22, "#3a2216", 8), -12, 0, 0) + rot(rect(-70, -14, 140, 22, "#2a190f", 8), 14, 0, 0)
    f += path("M-44 -6 C-62 -60 -22 -84 -24 -132 C-4 -100 24 -108 20 -150 C52 -100 66 -52 42 -6 Z", "#ff6a14")
    f += path("M-28 -8 C-40 -46 -8 -62 -8 -100 C10 -78 34 -64 26 -8 Z", "#ffa430")
    f += path("M-12 -8 C-18 -34 0 -44 0 -68 C12 -50 20 -34 12 -8 Z", "#ffe58a")
    sp = "".join(circ(a, -90 - b2, 2.5, "#ffc060", op(.8)) for a, b2 in ((-30, 100), (40, 140), (10, 180), (-8, 60), (54, 90)))
    return b + g(f + sp, x, y, s)


def firelit(x, y, r, o=.4):
    """A warm veil over the faces and the ground near a fire."""
    return glow(x, y, r, "#ff9a3a", o)


# ---------------------------------------------------------------- people
def face(hr, eyes="open", mouth="calm", lean=0):
    ey, ex = -hr * .05, hr * .36
    b = ""
    if eyes == "open":
        b += circ(-ex + lean, ey, hr * .085, INK) + circ(ex + lean, ey, hr * .085, INK)
    elif eyes == "squint":
        b += path(f"M{-ex - 7} {ey} h13 M{ex - 6} {ey} h13", "none", INK, 3)
    elif eyes == "big":
        for sx in (-ex, ex):
            b += ell(sx + lean, ey, hr * .15, hr * .2, "#0a0a12") + circ(sx + lean - 3, ey - 4, hr * .05, "#fff")
    elif eyes == "up":
        b += circ(-ex + lean, ey - 3, hr * .09, INK) + circ(ex + lean, ey - 3, hr * .09, INK) + path(f"M{-ex - 8} {ey - 12} q8 -6 16 0 M{ex - 8} {ey - 12} q8 -6 16 0", "none", "#5a3a28", 3)
    elif eyes == "closed":
        b += path(f"M{-ex - 7} {ey} q7 6 14 0 M{ex - 7} {ey} q7 6 14 0", "none", INK, 3)
    my = hr * .42
    if mouth == "calm":
        b += path(f"M{-hr * .2} {my} q{hr * .2} {hr * .08} {hr * .4} 0", "none", "#8a3a2a", 3)
    elif mouth == "smile":
        b += path(f"M{-hr * .28} {my - 3} q{hr * .28} {hr * .3} {hr * .56} 0", "none", "#8a3a2a", 3.5)
    elif mouth == "open":
        b += ell(0, my + 2, hr * .14, hr * .17, "#4a1414")
    elif mouth == "sad":
        b += path(f"M{-hr * .2} {my + 3} q{hr * .2} {-hr * .14} {hr * .4} 0", "none", "#8a3a2a", 3)
    return b


KIND = {
    "fedya": dict(hr=34, skin="#eebd96", shirt="#d9553a", pants="#3b3b56", foot="#2a1a12"),
    "pavlusha": dict(hr=42, skin="#e0b690", shirt="#b6a78a", pants="#5a4a34", foot="#2e2418"),
    "ilyusha": dict(hr=32, skin="#e0b48c", shirt="#25252f", pants="#3a2a22", foot="#8a7048"),
    "kostya": dict(hr=27, skin="#ecc3a0", shirt="#7e5e3c", pants="#3a2e2a", foot="#2a1a12"),
}


def hair_for(kind, hr):
    if kind == "fedya":
        r = R(9)
        return "".join(circ(r.uniform(-hr * .9, hr * .9), -hr * .55 - r.uniform(0, hr * .55) + abs(r.uniform(-.3, .3)) * hr * .4, r.uniform(9, 14), "#ecd08a") for _ in range(22)) + path(f"M{-hr} -5 Q{-hr} {-hr * 1.1} 0 {-hr * 1.05} Q{hr} {-hr * 1.1} {hr} -5 Q{hr * .5} {-hr * .6} 0 {-hr * .62} Q{-hr * .5} {-hr * .6} {-hr} -5 Z", "#ecd08a")
    if kind == "pavlusha":
        return path(f"M{-hr * 1.02} -4 Q{-hr * 1.2} {-hr * .9} {-hr * .5} {-hr * 1.15} L{-hr * .35} {-hr * 1.35} L{-hr * .1} {-hr * 1.1} L{hr * .2} {-hr * 1.38} L{hr * .4} {-hr * 1.1} Q{hr * 1.2} {-hr * .9} {hr * 1.02} -4 Q{hr * .6} {-hr * .5} 0 {-hr * .55} Q{-hr * .6} {-hr * .5} {-hr * 1.02} -4 Z", "#14110f")
    if kind == "ilyusha":
        return path(f"M{-hr * 1.05} {-hr * .1} Q{-hr * 1.1} {-hr * 1.05} 0 {-hr * 1.1} Q{hr * 1.1} {-hr * 1.05} {hr * 1.05} {-hr * .1} L{hr * .9} {hr * .1} Q{hr * .8} {-hr * .5} 0 {-hr * .55} Q{-hr * .8} {-hr * .5} {-hr * .9} {hr * .1} Z", "#8a8a96") + path(f"M{-hr} {hr * .1} q-6 {hr * .5} {hr * .3} {hr * .5} M{hr} {hr * .1} q6 {hr * .5} {-hr * .3} {hr * .5}", "#8a8a96", None) + path(f"M{-hr * 1.02} {-hr * .05} L{-hr * 1.25} {hr * .28} L{-hr * .95} {hr * .3} Z M{hr * 1.02} {-hr * .05} L{hr * 1.25} {hr * .28} L{hr * .95} {hr * .3} Z", "#d8d0a0")
    return path(f"M{-hr} -3 Q{-hr * 1.1} {-hr * 1.05} 0 {-hr * 1.05} Q{hr * 1.1} {-hr * 1.05} {hr} -3 Q{hr * .5} {-hr * .55} 0 {-hr * .55} Q{-hr * .5} {-hr * .55} {-hr} -3 Z", "#4a3222")


def face_extras(kind, hr):
    if kind == "pavlusha":
        r = R(2)
        return "".join(circ(r.uniform(-hr * .6, hr * .6), r.uniform(-hr * .1, hr * .6), 1.8, "#a07458") for _ in range(14))
    if kind == "kostya":
        r = R(3)
        return "".join(circ(r.uniform(-hr * .6, hr * .6), r.uniform(hr * .05, hr * .4), 1.6, "#b08060") for _ in range(12))
    if kind == "ilyusha":
        return path(f"M2 {-hr * .05} l{hr * .2} {hr * .35} l-{hr * .3} {hr * .06}", "none", "#9a6a4a", 3)
    return ""


def boy(kind, x, y, s=1.0, flip=1, mouth="calm", eyes=None, pose="sit", arms="knees", lean=0):
    """A village boy sitting on the ground (feet at y). pose: sit | recline (propped on an elbow, Fedya) | crouch"""
    k = KIND[kind]; hr = k["hr"]
    eyes = eyes or {"fedya": "open", "pavlusha": "open", "ilyusha": "squint", "kostya": "big"}[kind]
    b = ""
    if pose == "recline":
        b += ell(70, -16, 90, 20, k["pants"]) + ell(150, -14, 20, 12, k["foot"])
        up = path("M-36 -4 C-44 -50 -30 -90 -14 -110 L38 -100 C52 -70 52 -30 40 -4 Z", k["shirt"])
        up += path("M-30 -100 C-60 -90 -80 -50 -86 -14 L-60 -10 C-52 -50 -34 -70 -4 -84 Z", "#8fa6b8")      # the coat thrown over the shoulders
        up += rect(-34, -42, 74, 10, "#4f8fd8") + path("M-4 -34 l16 0 l0 14 l-16 0 Z", "#e8e0c0")
        up += limb([(-26, -92), (-70, -60), (-84, -6)], k["shirt"], 18, k["skin"])
        h = g(circ(0, 0, hr, k["skin"]) + hair_for(kind, hr) + face(hr, eyes, mouth, lean) + face_extras(kind, hr), 8, -140)
        b += rot(up + h, -18, 0, 0)
        return g(b, x, y, s, flip)
    b += ell(-32, -18, 46, 19, k["pants"]) + ell(36, -18, 46, 19, k["pants"]) + ell(-62, -9, 20, 10, k["foot"]) + ell(66, -9, 20, 10, k["foot"])
    if pose == "crouch":
        b += limb([(-20, -20), (-44, -66), (-6, -76)], k["pants"], 26) + limb([(20, -20), (46, -66), (10, -76)], k["pants"], 26)
    torso = path("M-38 -26 C-42 -80 -36 -118 -26 -134 L26 -134 C36 -118 42 -80 38 -26 Z", k["shirt"])
    if kind == "fedya":
        torso += path("M-26 -134 C-52 -126 -62 -92 -58 -56 L-40 -54 C-40 -84 -34 -110 -14 -126 Z M26 -134 C52 -126 62 -92 58 -56 L40 -54 C40 -84 34 -110 14 -126 Z", "#8fa6b8")
        torso += rect(-38, -60, 76, 10, "#4f8fd8") + rect(-38, -30, 76, 6, "#e8c24a")
    if kind == "pavlusha":
        torso += ell(20, -20, 14, 10, "#7a6240") + path("M-30 -100 q10 -4 20 0", "none", "#8a7a5e", 3)
    if kind == "ilyusha":
        torso += path("M-38 -64 q38 12 76 0", "none", "#c8b078", 6) + path("M-38 -54 q38 12 76 0", "none", "#c8b078", 5) + path("M-38 -44 q38 12 76 0", "none", "#c8b078", 5)
    b += torso
    if arms == "knees":
        b += limb([(-32, -122), (-58, -80), (-34, -46)], k["shirt"], 19, k["skin"]) + limb([(32, -122), (58, -80), (36, -46)], k["shirt"], 19, k["skin"])
    elif arms == "chin":
        b += limb([(-32, -122), (-52, -84), (-12, -112)], k["shirt"], 19, k["skin"]) + limb([(32, -122), (56, -80), (38, -46)], k["shirt"], 19, k["skin"])
    elif arms == "hold":
        b += limb([(-32, -122), (-64, -86), (-70, -56)], k["shirt"], 19, k["skin"]) + limb([(32, -122), (62, -92), (70, -62)], k["shirt"], 19, k["skin"])
    elif arms == "pointing":
        b += limb([(-32, -122), (-60, -80), (-36, -46)], k["shirt"], 19, k["skin"]) + limb([(32, -122), (84, -150), (130, -160)], k["shirt"], 19, k["skin"], 12)
    hy = -134 - hr * .72
    b += g(circ(0, 0, hr, k["skin"]) + hair_for(kind, hr) + face(hr, eyes, mouth, lean) + face_extras(kind, hr), 0, hy)
    if kind == "kostya":
        b += path(f"M{-hr * .8} {hy + hr * .15} L0 {hy + hr * 1.25} L{hr * .8} {hy + hr * .15} Z", k["skin"])
    return g(b, x, y, s, flip)


def limb(pts, col, w, hand=None, hr=11):
    d = f"M{pts[0][0]} {pts[0][1]} " + " ".join(f"L{x} {y}" for x, y in pts[1:])
    out = path(d, "none", "#000", w + 3, op(.25)) + path(d, "none", col, w)
    if hand:
        out += circ(pts[-1][0], pts[-1][1], hr, hand)
    return out


def vanya(x, y, s=1.0, flip=1, look="up"):
    """Seven years old, curled up under an angular rush mat; only the curly head shows."""
    b = path("M-90 0 L-70 -70 L10 -96 L96 -60 L110 0 Z", "#b79a62") + "".join(line(-80 + k * 16, -4, -64 + k * 16 * .8, -80 + abs(k - 5) * 4, "#8a6e3a", 3, op(.7)) for k in range(12))
    b += path("M-60 -50 L90 -34 M-50 -24 L100 -14", "none", "#8a6e3a", 3)
    h = circ(0, 0, 24, "#f0c8a4") + path("M-26 -2 Q-30 -30 0 -30 Q30 -30 26 -2 Q16 -16 0 -16 Q-16 -16 -26 -2 Z", "#8a6a44") + "".join(circ(a, -22 - c, 7, "#8a6a44") for a, c in ((-14, 0), (-2, 6), (10, 2), (18, -4), (-20, -6)))
    h += face(24, "big" if look == "up" else "closed", "calm")
    return g(b + g(h, 8, -84), x, y, s, flip)


def hunter(x, y, s=1.0, flip=1, pose="stand", bag=True):
    """The narrator: a hunter in a cap and a brown coat, a game-bag and a gun."""
    b = ""
    if pose == "lie":
        b += ell(0, -18, 130, 24, "#4f4a34") + ell(124, -12, 20, 12, "#241a12") + ell(-60, -34, 70, 26, "#6a6040")
        b += circ(-110, -38, 28, SKIN) + path("M-136 -44 Q-134 -78 -104 -72 Q-82 -64 -84 -46 Q-110 -58 -136 -44 Z", "#3a3028") + path("M-134 -50 q-8 14 8 12", "none", "#3a3028", 4)
        b += path("M-150 -10 L130 -22", "none", "#2a2018", 8)
        return g(b, x, y, s, flip)
    b += limb([(-20, -140), (-24, -14)], "#3e3a2c", 30) + limb([(20, -140), (24, -14)], "#3e3a2c", 30)
    b += path("M-34 -14 L-36 4 L16 4 C18 -10 4 -14 -2 -14 Z M10 -14 L8 4 L58 4 C60 -10 40 -14 30 -14 Z", "#1c1410")
    b += path("M-40 -270 C-16 -286 18 -286 42 -270 L48 -130 L-48 -130 Z", "#6a6a42") + rect(-46, -150, 94, 10, "#3a2a1a")
    if bag:
        b += path("M-32 -262 L50 -150 L40 -130 L-44 -240 Z", "none") + path("M-34 -266 L44 -136", "none", "#2a1c10", 6) + path("M20 -180 C50 -190 70 -170 62 -120 L22 -118 Z", "#8a6a3a")
    b += path("M-14 -112 L110 -330", "none", "#2a1a10", 7) + path("M-14 -112 L-4 -100", "none", "#5a3a20", 9)
    b += limb([(-34, -250), (-52, -190), (-24, -150)], "#6a6a42", 22, SKIN, 12) + limb([(34, -250), (60, -200), (20, -138)], "#6a6a42", 22, SKIN, 12)
    b += circ(4, -312, 31, SKIN) + circ(-4, -314, 3.4, INK) + circ(18, -314, 3.4, INK) + path("M-4 -296 q8 4 16 0", "none", "#8a3a2a", 3) + path("M-24 -318 C-24 -356 36 -356 34 -318 Z", "#3a3028") + rect(-32, -322, 70, 10, "#2a221c", 4)
    return g(b, x, y, s, flip)


def dog(x, y, s=1.0, flip=1, col="#e8e0cc", spots="#c89a50", pose="sit", shaggy=False):
    b = ""
    if pose == "sit":
        b += path("M-50 0 C-60 -70 -40 -110 -10 -124 L40 -124 C56 -100 50 -40 40 0 Z", col) + ell(-6, -170, 34, 28, col) + path("M10 -172 q40 0 50 14 q-14 18 -48 8 Z", col)
        b += path("M-34 -186 q-30 14 -26 54 q22 -4 30 -30 Z", spots) + circ(14, -172, 4, INK) + circ(58, -160, 5, INK) + path("M-58 -14 q-34 -14 -40 -50", "none", col, 12)
    else:
        b += ell(0, -64, 88, 36, col) + ell(-92, -64, 30, 24, col) + ell(-120, -72, 22, 17, col) + path("M-106 -86 q-30 16 -24 40 q20 -6 24 -28 Z", spots) + circ(-116, -76, 3.5, INK)
        b += "".join(line(a, -40, a + 4, -2, col, 12) for a in (-60, -34, 40, 66)) + path("M86 -76 q40 -14 44 -46", "none", col, 11)
    if shaggy:
        r = R(4)
        b += "".join(path(f"M{r.uniform(-50, 40):.0f} {r.uniform(-120, -20):.0f} q-6 12 -2 22", "none", "#c8c0aa", 3) for _ in range(20))
    return g(b, x, y, s, flip)


def horse(x, y, s=1.0, flip=1, col="#3a2a22", pose="stand", mane="#16100c", rider=False):
    """A horse in profile facing right; feet at y."""
    b = ""
    if pose == "gallop":
        b += limb([(60, -120), (130, -80), (172, -40)], col, 20) + limb([(80, -120), (140, -60), (190, -30)], col, 20)
        b += limb([(-60, -120), (-124, -70), (-170, -30)], col, 20) + limb([(-80, -120), (-150, -90), (-190, -70)], col, 20)
    elif pose == "lie":
        b += ell(0, -50, 120, 42, col) + path("M90 -64 C120 -90 150 -100 160 -96 C170 -80 150 -56 120 -40 Z", col) + ell(168, -92, 30, 18, col) + path("M-110 -60 C-150 -50 -160 -20 -150 0", "none", mane, 10)
        return g(b, x, y, s, flip)
    else:
        b += "".join(line(a, -110, a + d, -4, col, 17) for a, d in ((-80, -4), (-50, 4), (50, -4), (80, 4)))
    b += ell(0, -140, 118, 48, col) + path("M88 -164 C108 -196 126 -222 148 -240 L182 -230 C176 -204 156 -172 134 -128 Z", col)
    b += path("M150 -240 L198 -214 C212 -208 214 -190 198 -186 L170 -198 Z", col) + circ(172, -228, 4, "#e8e0d0")
    b += path("M146 -244 C122 -224 108 -196 100 -168", "none", mane, 12) + path("M-112 -150 C-160 -140 -170 -90 -160 -40", "none", mane, 14)
    if rider:
        pass
    return g(b, x, y, s, flip)


def horse_head(x, y, s=1.0, flip=1, col="#6a4a38", blaze=False):
    """A horse's head and neck coming out of the dark (origin at the base of the neck), looking to the right."""
    b = path("M-70 130 C-60 60 -40 -10 -10 -50 L40 -64 C58 -50 60 -20 46 0 L40 130 Z", col)
    b += rot(ell(50, -24, 82, 32, col), 34, 50, -24) + path("M-14 -62 L-4 -100 L14 -66 Z M10 -66 L24 -102 L36 -62 Z", col)
    b += path("M-40 -40 C-66 0 -78 50 -80 110", "none", "#1a120e", 12) + path("M-4 -64 L26 -66", "none", "#1a120e", 8)
    b += circ(34, -34, 7, "#12100c") + circ(32, -36, 2.6, "#e8e0d0") + ell(116, 20, 8, 6, "#0a0806")
    if blaze:
        b += path("M40 -34 C70 -18 96 0 112 14", "none", "#efe6d2", 8)
    return g(b, x, y, s, flip)


def bust(x, y, s=1.0, flip=1, shirt="#a8402e", skin="#d9a984", hat="#3a2a1c", beard="#6a4a30", mouth="calm", eyes="open", arms="front"):
    """A grown man seen from the waist up (for a rider)."""
    b = path("M-44 0 C-48 -50 -40 -96 -28 -120 L30 -120 C42 -96 50 -50 46 0 Z", shirt) + rect(-45, -34, 90, 9, "#e8d8a0")
    if arms == "front":
        b += limb([(-34, -108), (-60, -60), (-20, -30)], shirt, 22, skin, 12) + limb([(34, -108), (66, -60), (26, -30)], shirt, 22, skin, 12)
    b += g(circ(0, 0, 32, skin) + (path("M-28 6 C-26 52 26 52 28 6 C14 22 -14 22 -28 6 Z", beard) if beard else "") + face(32, eyes, mouth) + path("M-38 -14 L-30 -52 L30 -52 L38 -14 Z", hat) + rect(-44, -20, 88, 10, hat, 4), 0, -150)
    return g(b, x, y, s, flip)


def lamb(x, y, s=1.0, flip=1, grin=True):
    b = ell(0, -40, 60, 42, "#f6f0e2") + "".join(circ(a, c, 18, "#f6f0e2") for a, c in ((-40, -70), (-18, -84), (6, -80), (30, -70), (-52, -40), (-44, -14), (40, -16), (50, -44)))
    b += ell(62, -58, 22, 28, "#f4e8d4") + path("M70 -82 q30 -16 34 6 q-16 8 -30 6 Z", "#f4e8d4") + circ(64, -64, 7, "#ffd84a") + circ(64, -64, 2.6, INK) + circ(82, -66, 6, "#ffd84a") + circ(82, -66, 2.4, INK)
    if grin:
        b += path("M70 -42 q20 14 40 -2 Z", "#5a1a22") + "".join(path(f"M{74 + k * 8} -42 l3 8 l3 -8", "#fff") for k in range(4))
    b += "".join(line(a, -8, a, 20, "#6a5a4a", 7) for a in (-34, -12, 20, 38))
    return g(b, x, y, s, flip)
