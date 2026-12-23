#!/usr/bin/env python3
"""The illustrations of Gambrinus: art/*.svg (1600x900) and the two covers (3000x3000). A warm amber cellar against the blue of the port.
The war and the pogrom are shown with restraint: no wounds, no blows landing, nothing of the little dog's death. Run in this folder."""
import math, os, random

W, H = 1600, 900
INK, CREAM, GOLD, SKIN, RED = "#150f12", "#f1e6cc", "#d3a446", "#d9a883", "#a63a2e"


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
def g(inner, x=0, y=0, s=1.0, flip=1, rot=0): return f'<g transform="translate({x:.0f} {y:.0f}) rotate({rot}) scale({s*flip:.3f} {s:.3f})">{inner}</g>'


_ids = [0]
def _id():
    _ids[0] += 1
    return f"d{_ids[0]}"


def vgrad(x, y, w, h, *cols):
    i = _id()
    st = "".join(f'<stop offset="{k / (len(cols) - 1):.2f}" stop-color="{c}"/>' for k, c in enumerate(cols))
    return f'<defs><linearGradient id="{i}" x1="0" y1="0" x2="0" y2="1">{st}</linearGradient></defs>' + rect(x, y, w, h, f"url(#{i})")


def glow(x, y, r, col="#ffb85c", o=0.8):
    i = _id()
    return (f'<defs><radialGradient id="{i}"><stop offset="0" stop-color="{col}" stop-opacity="{o}"/><stop offset=".45" stop-color="{col}" stop-opacity="{o*.35:.2f}"/>'
            f'<stop offset="1" stop-color="{col}" stop-opacity="0"/></radialGradient></defs>' + circ(x, y, r, f"url(#{i})"))


def svg(body, w=W, h=H, vignette=True):
    v = ""
    if vignette:
        v = (f'<defs><radialGradient id="vig" cx=".5" cy=".48" r=".74"><stop offset=".56" stop-color="#000" stop-opacity="0"/>'
             f'<stop offset="1" stop-color="#080406" stop-opacity=".55"/></radialGradient></defs><rect width="{w}" height="{h}" fill="url(#vig)"/>')
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">{body}{v}</svg>'


# ------------------------------------------------------------------ things
def barrel(x, y, s=1.0, col="#6b4428"):
    """(x, y): the floor under the middle; 150 high."""
    b = path("M-70 -150 C-96 -105 -96 -45 -70 0 L70 0 C96 -45 96 -105 70 -150 Z", col) + ell(0, -150, 70, 16, "#8a5c36") + ell(0, -150, 56, 11, "#7a4f2f")
    b += "".join(line(i, -146 + abs(i) * .05, i * 1.22, -4, "#4a2d1a", 4, op(.7)) for i in (-42, -14, 14, 42))
    b += path("M-86 -112 Q0 -94 86 -112", "none", "#2d2a2c", 11) + path("M-87 -42 Q0 -24 87 -42", "none", "#2d2a2c", 11)
    return g(b, x, y, s)


def mug(x, y, s=1.0, foam=True):
    b = path("M24 -46 C52 -46 52 -10 24 -12", "none", "#c9d2cf", 9) + rect(-26, -58, 52, 58, "#e0a437", 5) + rect(-26, -58, 52, 58, "none", 5, 'stroke="#e8efe9" stroke-width="5"')
    b += line(-12, -46, -12, -10, "#fbe7a8", 5, op(.8))
    if foam:
        b += circ(-17, -60, 13, "#fbf5e6") + circ(2, -66, 17, "#fbf5e6") + circ(19, -60, 12, "#fbf5e6") + path("M20 -56 q10 18 2 30", "none", "#fbf5e6", 8)
    return g(b, x, y, s)


def bottle(x, y, s=1.0, col="#2f6a4a"):
    return g(rect(-17, -80, 34, 80, col, 9) + rect(-7, -118, 14, 42, col, 4) + line(-8, -70, -8, -14, "#a8e0c0", 4, op(.55)), x, y, s)


def lamp(x, y, s=1.0, o=.6):
    """A gas jet on a bracket."""
    return (glow(x, y - 20 * s, 260 * s, "#ffbf62", o) + g(path("M-34 30 Q0 44 0 6", "none", "#b8893c", 8) + rect(-10, -2, 20, 12, "#b8893c", 3)
            + path("M0 -2 C-16 -16 -12 -34 0 -54 C12 -34 16 -16 0 -2 Z", "#ffd77a") + path("M0 -4 C-6 -14 -5 -22 0 -32 C5 -22 6 -14 0 -4 Z", "#fff6d8"), x, y, s))


def sawdust(y, seed=3, n=600):
    r = R(seed)
    return "".join(line(a, b, a + r.uniform(-9, 9), b + r.uniform(-3, 3), r.choice(["#c7a164", "#a98248", "#dcbf86"]), r.uniform(2, 4), op(f"{r.uniform(.25, .7):.2f}"))
                   for a, b in ((r.uniform(0, W), r.uniform(y + 6, H)) for _ in range(n)))


def cellar(fy=680, wall=("#2a1a18", "#6a432f"), arches=True, seed=1, damp=True):
    """The low vaulted hall: painted stone, two shallow vaults, damp streaks, a floor strewn with sawdust."""
    out = vgrad(0, 0, W, fy, *wall)
    r = R(seed)
    for j in range(2, 12):
        y = j * 62
        for i in range(-1, 12):
            if y < fy:
                out += rect(i * 150 + (j % 2) * 75, y, 144, 56, r.choice(["#000", "#fff"]), 10, op(f"{r.uniform(.015, .06):.3f}"))
    if damp:
        out += "".join(path(f"M{x:.0f} {y:.0f} q{r.uniform(-8, 8):.0f} {l/2:.0f} 0 {l:.0f}", "none", "#e8f0ee", 3, op(".22"))
                       for x, y, l in ((r.uniform(40, 1560), r.uniform(150, 480), r.uniform(40, 130)) for _ in range(22)))
    if arches:
        out += path("M0 0 H1600 V250 C1500 90 1000 60 800 250 C600 60 100 90 0 250 Z", "#190f10")
        out += path("M0 250 C100 90 600 60 800 250 C1000 60 1500 90 1600 250", "none", "#8a5f42", 16)
    out += vgrad(0, fy, W, H - fy, "#6c4a2c", "#24160f") + line(0, fy, W, fy, "#1c100c", 8) + sawdust(fy, seed + 5)
    return out


def piano(x, y, s=1.0):
    b = rect(-170, -300, 340, 300, "#21120f", 8) + rect(-184, -312, 368, 26, "#3a211a", 6) + rect(-150, -264, 300, 100, "#331c16", 6)
    b += rect(-184, -140, 368, 40, "#2a1712", 4) + rect(-170, -136, 340, 24, CREAM, 3) + "".join(rect(i, -136, 9, 15, INK) for i in range(-158, 160, 22) if (i // 22) % 7 not in (0, 4))
    return g(b + line(-108, -100, -108, -6, "#3a211a", 18) + line(108, -100, 108, -6, "#3a211a", 18), x, y, s)


# ------------------------------------------------------------------ people
def person(x, y, s=1.0, coat="#2f3a55", hat="", arm="down", flip=1, skin=SKIN, trousers="#201a22", hair="#3a2418", beard="", stripes=False, apron="", boots=False):
    """A standing figure about 300 high, facing right; (x, y) is the floor between the feet."""
    b = path("M-30 -106 L-36 0 L-8 0 L0 -90 L10 0 L38 0 L30 -106 Z", trousers)
    if boots:
        b += path("M-40 -70 L-40 0 L0 0 L-6 -70 Z M6 -70 L6 0 L46 0 L36 -70 Z", "#131014")
    b += ell(-20, -4, 24, 9, "#0f0c10") + ell(28, -4, 24, 9, "#0f0c10")
    b += path("M-40 -224 C-22 -244 22 -244 40 -224 L46 -100 L-46 -100 Z", coat)
    if stripes:
        b += "".join(line(-36, -216 + i * 18, 38, -216 + i * 18, CREAM, 7) for i in range(6))
    if apron:
        b += path("M-28 -168 L28 -168 L38 -48 L-38 -48 Z", apron)
    arms = {"down": ["M-34 -218 Q-60 -170 -52 -116", "M34 -218 Q60 -170 52 -116"],
            "mug": ["M-34 -218 Q-60 -170 -52 -116", "M34 -214 Q72 -176 78 -236"],
            "up": ["M-34 -218 Q-80 -250 -70 -320", "M34 -218 Q80 -250 70 -320"],
            "reach": ["M-34 -218 Q-60 -170 -52 -116", "M34 -214 Q66 -200 108 -214"],
            "fold": ["M-34 -216 Q-60 -168 24 -176", "M34 -216 Q60 -160 -24 -166"],
            "hips": ["M-34 -216 L-76 -174 L-38 -132", "M34 -216 L76 -174 L38 -132"],
            "one_up": ["M-34 -218 Q-74 -180 -92 -204", "M34 -218 Q86 -246 66 -318"],
            "clap": ["M-34 -214 Q10 -170 62 -196", "M34 -214 Q70 -180 68 -204"]}[arm]
    for d in arms:
        b += path(d, "none", coat, 21)
        ex, ey = d.split()[-2], d.split()[-1]
        b += circ(float(ex.lstrip("ML")), float(ey), 12, skin)
    if arm == "mug":
        b += mug(86, -222, .75)
    b += rect(-11, -250, 22, 18, skin) + circ(0, -272, 30, skin)
    if hair:
        b += path("M-31 -272 C-36 -310 24 -318 31 -282 C10 -294 -10 -292 -18 -276 L-22 -258 Z", hair)
    if beard:
        b += path("M-14 -262 Q6 -214 30 -264 Q12 -252 -14 -262 Z", beard)
    b += circ(14, -276, 3.5, INK) + line(10, -258, 22, -258, "#7a3b30", 4)
    if hat == "cap":
        b += path("M-34 -288 C-30 -322 28 -324 34 -292 Z", "#171b29") + path("M20 -292 L56 -286", "none", "#0c0e16", 8)
    elif hat == "papakha":
        b += path("M-34 -288 L-30 -338 Q0 -350 32 -336 L34 -288 Z", "#2b2326") + "".join(circ(-26 + i * 10, -334 + (i % 2) * 5, 7, "#3c3236") for i in range(7))
    elif hat == "sailor":
        b += ell(0, -300, 40, 12, CREAM) + rect(-28, -300, 56, 12, CREAM) + rect(-29, -292, 58, 8, "#1c2440") + path("M-30 -288 q-20 12 -26 32", "none", "#1c2440", 6)
    elif hat == "police":
        b += path("M-34 -290 L-38 -314 Q0 -332 38 -314 L34 -290 Z", "#e9e4d4") + rect(-34, -296, 68, 10, "#1b2440") + circ(6, -306, 6, GOLD) + path("M22 -288 L52 -282", "none", "#0c0e16", 7)
    elif hat == "kerchief":
        b += path("M-34 -268 C-44 -322 36 -326 32 -278 C8 -298 -14 -294 -20 -266 L-36 -240 Z", "#b8413a")
    elif hat == "scarf":
        b += path("M-34 -268 C-44 -322 36 -326 32 -278 C8 -298 -14 -294 -20 -266 L-36 -240 Z", "#e0b04a")
    return g(b, x, y, s, flip)


def woman(x, y, s=1.0, dress="#7a2f45", hat="kerchief", flip=1, arm="down"):
    b = path("M-30 -150 C-42 -90 -66 -40 -70 -4 L70 -4 C66 -40 42 -90 30 -150 Z", dress)
    return g(b, x, y, s, flip) + person(x, y, s, dress, hat, arm, flip, trousers=dress, hair="#2a1712")


def seated(x, y, s=1.0, coat="#3c4a42", hat="cap", flip=1, arm="mug", beard="", stripes=False):
    """A drinker on a keg; (x, y) is the floor under the keg."""
    keg = barrel(x, y, .55 * s)
    top = person(x, y + 26 * s, s, coat, hat, arm, flip, trousers="rgba(0,0,0,0)", beard=beard, stripes=stripes)
    legs = g(path("M-10 -84 L52 -84 L52 -6", "none", "#201a22", 26) + ell(64, -6, 22, 9, "#0f0c10"), x, y, s, flip)
    return keg + f'<svg x="0" y="0" width="{W}" height="{y - 72 * s:.0f}" viewBox="0 0 {W} {y - 72 * s:.0f}">{top}</svg>' + legs


def dog(x, y, s=1.0, flip=1, bark=False):
    """Belochka: a small white dog sitting; (x, y) is where she sits."""
    c = "#f4efe4"
    b = path("M-34 0 C-50 -34 -30 -62 0 -64 L14 -64 C30 -50 30 -20 30 0 Z", c) + path("M-34 -8 q-30 -6 -24 -34", "none", c, 11)
    b += rect(10, -22, 12, 22, c, 5) + rect(24, -20, 11, 20, c, 5) + circ(16, -80, 25, c)
    b += path("M28 -90 C48 -86 56 -74 50 -66 L30 -64 Z", c) + circ(51, -73, 5, INK) + circ(24, -86, 4, INK)
    b += path("M2 -98 L-8 -128 L18 -102 Z", c) + path("M20 -102 L34 -124 L36 -94 Z", "#e6ddcc")
    if bark:
        b += path("M32 -64 L48 -52 L32 -56 Z", "#c85a55")
    return g(b, x, y, s, flip)


def violin(x=0, y=0, s=1.0, rot=0, bow=True):
    """Centre of the body at (x, y), neck to the right."""
    col = "#a4532a"
    b = path("M-58 0 C-60 -40 -20 -44 -8 -22 C0 -12 8 -12 14 -22 C26 -36 48 -30 46 0 C48 30 26 36 14 22 C8 12 0 12 -8 22 C-20 44 -60 40 -58 0 Z", col)
    b += rect(30, -7, 90, 14, "#2a160f", 4) + circ(128, 0, 12, "#6b3418") + line(-40, 0, 120, 0, CREAM, 2.5) + rect(-40, -9, 10, 18, "#2a160f")
    b += path("M-22 -16 q8 10 0 24 M8 -12 q-8 10 0 26", "none", "#3a1c10", 4)
    if bow:
        b += line(-34, -76, 20, 70, "#e9d9b0", 5) + line(-30, -76, 24, 70, "#5a3018", 4)
    return g(b, x, y, s, 1, rot)


def sashka(x, y, s=1.0, pose="play", flip=1, beard=False, seat=False, wink=False):
    """Bald, big-eared, a monkey's lively face; a rumpled brown jacket and a red neckcloth. (x, y) is the floor between the feet."""
    coat, skin = "#4d3a52", "#dcab84"
    b = ""
    if seat:
        b += rect(-46, -92, 92, 18, "#5a3018", 6) + line(-38, -76, -44, 0, "#5a3018", 12) + line(38, -76, 44, 0, "#5a3018", 12)
        b += path("M-14 -96 L52 -92 L54 -6 M-28 -94 L24 -78 L20 -4", "none", "#241c26", 26) + ell(66, -5, 22, 9, "#0f0c10") + ell(32, -4, 22, 9, "#0f0c10")
        d = 18
    else:
        b += path("M-26 -106 L-34 0 L-8 0 L0 -90 L10 0 L36 0 L26 -106 Z", "#241c26") + ell(-20, -4, 24, 9, "#0f0c10") + ell(26, -4, 24, 9, "#0f0c10")
        d = 0
    t = path("M-38 -218 C-20 -240 20 -240 38 -218 L42 -96 L-42 -96 Z", coat) + poly([(-14, -230), (16, -230), (2, -150)], CREAM) + poly([(-10, -228), (14, -228), (2, -204)], RED)
    t += rect(-10, -250, 20, 20, skin)
    # head
    t += ell(-30, -268, 11, 16, skin) + ell(-30, -268, 5, 8, "#b97f60")
    t += path("M-28 -272 C-34 -330 30 -336 32 -286 C34 -262 40 -252 30 -240 C20 -228 -6 -230 -16 -240 C-26 -250 -26 -260 -28 -272 Z", skin)
    t += path("M-14 -312 Q4 -322 20 -312", "none", "#fbe4c8", 6, op(.7))
    t += path("M-2 -298 q12 -6 24 -1 M0 -306 q10 -5 20 -1", "none", "#9a654c", 3)
    t += path("M-28 -268 q-6 18 8 28", "none", "#4a2c20", 8)
    t += path("M2 -286 q8 -6 14 -1 M20 -287 q6 -4 12 1", "none", "#3a2016", 4) + circ(10, -278, 3.8, INK)
    t += (path("M22 -278 q5 3 10 -1", "none", INK, 3.5) if wink else circ(27, -278, 3.8, INK))
    t += path("M22 -274 q14 12 4 18", "none", "#b97f60", 4) + path("M6 -246 q14 10 26 -4", "none", "#7a3b30", 4.5)
    if beard:
        t += path("M-18 -258 C-14 -232 0 -208 14 -210 C30 -214 36 -236 34 -254 C26 -240 18 -250 6 -248 C-4 -246 -10 -252 -18 -258 Z", "#6a5a55")
    hand = lambda hx, hy: circ(hx, hy, 12, skin)
    if pose == "play":
        t += violin(48, -222, .9, -8, False) + path("M-30 -210 Q-2 -150 64 -186", "none", coat, 22) + path("M32 -214 Q96 -170 138 -228", "none", coat, 22) + hand(140, -232)
        t += line(40, -252, 92, -138, "#e9d9b0", 5) + hand(68, -190)
    elif pose == "stand":
        t += path("M-32 -212 Q-56 -166 -48 -112", "none", coat, 22) + path("M32 -212 Q56 -166 48 -112", "none", coat, 22) + hand(-48, -110) + hand(48, -110)
    elif pose == "lowered":      # holding the lowered violin by the neck
        t += path("M-32 -212 Q-56 -166 -48 -112", "none", coat, 22) + path("M32 -212 Q60 -170 66 -122", "none", coat, 22) + hand(-48, -110) + violin(78, -52, .85, -96, False) + hand(68, -120)
    elif pose == "neck":         # only the neck of the broken violin, held high
        t += path("M-32 -212 Q-62 -170 -66 -118", "none", coat, 22) + path("M30 -214 Q84 -250 66 -326", "none", coat, 22) + hand(-66, -116)
        t += rect(60, -396, 13, 82, "#2a160f", 4) + circ(66, -400, 13, "#6b3418") + path("M60 -316 l-12 20 M72 -318 l10 24 M66 -316 q8 20 -2 40", "none", CREAM, 2.5) + hand(66, -326)
    elif pose == "mug":
        t += path("M-32 -212 Q-56 -166 -48 -112", "none", coat, 22) + path("M32 -212 Q70 -176 76 -232", "none", coat, 22) + hand(-48, -110) + mug(86, -212, .7) + hand(76, -232)
    elif pose == "ocarina":      # the left arm is crooked and held to the side
        t += path("M-34 -208 L-50 -160 L-20 -204", "none", coat, 23) + hand(-18, -214) + path("M32 -214 Q76 -190 56 -240", "none", coat, 22)
        t += path("M26 -250 C44 -268 90 -262 98 -244 C92 -226 52 -224 30 -238 Z", "#17141a") + rect(26, -248, 18, 9, "#17141a", 3) + circ(60, -246, 4, "#8a8590") + circ(76, -244, 4, "#8a8590") + hand(62, -232)
    elif pose == "hold_dog":
        t += path("M-32 -212 Q-50 -150 10 -150", "none", coat, 22) + dog(14, -138, .85) + path("M32 -212 Q60 -150 30 -142", "none", coat, 22) + hand(10, -150) + hand(30, -142)
    return g(b + f'<g transform="translate(0 {d})">{t}</g>', x, y, s, flip)


def madame(x, y, s=1.0, flip=1, paper=False, smoke=True):
    """Madame Ivanova: stout, pale, grey bun, a cigarette in the corner of her mouth. Drawn from the waist up; (x, y) is the counter top."""
    skin = "#e6d3c4"
    b = path("M-84 0 C-86 -80 -56 -130 -20 -140 L22 -140 C58 -130 88 -80 86 0 Z", "#3d4a52") + path("M-26 -140 L0 -100 L28 -140", "none", CREAM, 9) + circ(0, -92, 8, GOLD)
    b += circ(0, -178, 42, skin) + path("M-42 -178 C-52 -234 46 -240 42 -188 C20 -214 -16 -214 -30 -184 Z", "#a9a2a0") + circ(-24, -222, 18, "#a9a2a0")
    b += circ(-10, -178, 3.5, INK) + path("M12 -179 l16 0", "none", INK, 3.5) + line(4, -156, 22, -157, "#9a5a55", 4)
    if smoke:
        b += line(20, -156, 48, -150, CREAM, 6) + circ(49, -150, 3.5, "#ff8a3a") + path("M52 -156 q16 -18 2 -38 q-14 -22 6 -48", "none", CREAM, 4, op(.45))
    if paper:
        b += poly([(34, -150), (150, -166), (158, -66), (42, -52)], "#e7dfc9") + "".join(line(52, -132 + i * 14, 140, -142 + i * 14, "#6b6258", 3) for i in range(5))
        b += path("M70 -60 Q40 -30 -20 -40", "none", "#3d4a52", 24) + circ(44, -66, 12, skin)
        b += circ(-10, -178, 12, "none", 'stroke="#3a2c20" stroke-width="3"') + circ(20, -178, 12, "none", 'stroke="#3a2c20" stroke-width="3"')
    else:
        b += path("M-60 -60 Q-10 -6 30 -8", "none", "#3d4a52", 26) + circ(32, -8, 13, skin)
    return g(b, x, y, s, flip)


def counter(x, y, w, h=200):
    out = rect(x, y, w, h, "#4a2a1a") + rect(x - 14, y - 6, w + 28, 26, "#8a5a32", 6)
    return out + "".join(rect(i, y + 40, 90, h - 66, "#3a1f13", 6) for i in range(int(x) + 24, int(x + w) - 90, 118))


def shelves(x, y, w, seed=7):
    r = R(seed)
    out = ""
    for k in range(2):
        yy = y + k * 110
        out += rect(x, yy, w, 12, "#7a4e2c", 3) + "".join(bottle(i, yy, r.uniform(.5, .7), r.choice(["#2f6a4a", "#6b3b22", "#3d5a6a", "#4a6a2c"])) for i in range(int(x) + 26, int(x + w) - 10, 40))
    return out


def crowd_back(y, n, seed, s=.7, cols=("#3a2a30", "#2c2f3c", "#45302a", "#303a34")):
    """Far heads and shoulders in the smoke."""
    r = R(seed)
    out = ""
    for i in range(n):
        x = (i + r.uniform(.1, .9)) * W / n
        yy = y + r.uniform(-26, 26)
        c = r.choice(cols)
        out += g(path("M-56 90 C-56 0 -30 -20 0 -20 C30 -20 56 0 56 90 Z", c) + circ(0, -46, 28, c) + (path("M-32 -62 C-26 -92 26 -92 32 -64 Z", "#181a26") if r.random() < .5 else ""), x, yy, s)
    return out


def smoke(seed, n=16, y0=180, y1=460, o=.07):
    r = R(seed)
    return "".join(ell(r.uniform(0, W), r.uniform(y0, y1), r.uniform(100, 260), r.uniform(18, 44), CREAM, op(o)) for _ in range(n))


def table(x, y, s=1.0, bottles=0, mugs=2, seed=1):
    r = R(seed)
    out = barrel(x, y, s)
    out += "".join(mug(x + (i - (mugs - 1) / 2) * 58 * s, y - 150 * s, .8 * s) for i in range(mugs))
    out += "".join(bottle(x + r.uniform(-56, 56) * s, y - r.uniform(138, 156) * s, .8 * s, r.choice(["#2f6a4a", "#3d7a50", "#25543c"])) for _ in range(bottles))
    return out


# ------------------------------------------------------------------ outdoors
def sky(*cols, y=620): return vgrad(0, 0, W, y, *cols)


def sea(y, c1="#25506a", c2="#0d2234", seed=11, n=120):
    r = R(seed)
    out = vgrad(0, y, W, H - y, c1, c2)
    return out + "".join(path(f"M{a:.0f} {b:.0f} q{l/2:.0f} -8 {l:.0f} 0", "none", "#bcd8e0", 3, op(f"{r.uniform(.12, .45):.2f}"))
                         for a, b, l in ((r.uniform(0, W), r.uniform(y + 12, H), r.uniform(30, 110)) for _ in range(n)))


def stars(seed, n=140, h=380):
    r = R(seed)
    return "".join(circ(r.uniform(0, W), r.uniform(0, h), r.uniform(.8, 2.4), "#fff", op(f"{r.uniform(.25, .9):.2f}")) for _ in range(n))


def steamer(x, y, s=1.0, hull="#252a33", funnel="#e0b23e"):
    b = path("M-260 -60 L270 -60 L230 20 L-220 20 Z", hull) + rect(-250, -4, 490, 12, RED) + rect(-120, -112, 230, 52, "#d9d2c0", 4)
    b += "".join(rect(i, -180, 46, 80, funnel, 6) + rect(i, -180, 46, 18, INK) for i in (-80, 20)) + "".join(circ(i, -34, 6, "#f5d98a") for i in range(-200, 220, 44))
    b += line(-190, -60, -190, -220, "#2a2226", 7) + line(190, -60, 190, -220, "#2a2226", 7) + path("M-190 -218 L-140 -204 L-190 -190 Z", RED)
    return g(b, x, y, s)


def schooner(x, y, s=1.0, sail="#f4efe2", hull="#3a2a24", masts=3):
    b = path("M-190 -30 L200 -30 L160 16 L-160 16 Z", hull) + line(180, -30, 260, -72, hull, 8)
    for k in range(masts):
        mx = -110 + k * 115
        b += line(mx, -30, mx, -330, "#2a2226", 8)
        for j in range(3):
            top, w = -312 + j * 92, 40 + j * 12
            b += path(f"M{mx-w} {top} Q{mx} {top+16} {mx+w} {top} Q{mx+w+22} {top+44} {mx+w+4} {top+76} Q{mx} {top+96} {mx-w-4} {top+76} Q{mx-w+14} {top+40} {mx-w} {top} Z", sail)
    return g(b, x, y, s)


def lighthouse(x, y, s=1.0):
    return glow(x, y - 262 * s, 130 * s, "#fff0b0", .7) + g(poly([(-34, 0), (-20, -240), (20, -240), (34, 0)], CREAM) + rect(-26, -170, 52, 40, RED) + rect(-24, -282, 48, 42, "#f9dd8a")
                                                           + poly([(-32, -282), (0, -316), (32, -282)], RED) + rect(-60, -6, 120, 20, "#4a4a52", 5), x, y, s)


def house(x, y, w, h, col, lit=.35, seed=1, roof=True):
    r = R(seed)
    out = rect(x, y - h, w, h, col)
    if roof:
        out += poly([(x - 10, y - h), (x + w * .14, y - h - 34), (x + w * .86, y - h - 34), (x + w + 10, y - h)], "#15121a")
    for i in range(int((w - 30) // 56)):
        for j in range(int((h - 40) // 74)):
            a, b = x + 22 + i * 56, y - h + 26 + j * 74
            on = r.random() < lit
            out += rect(a, b, 30, 44, "#f6c464" if on else "#141722", 3) + line(a + 15, b, a + 15, b + 44, col, 4)
    return out


def street_lamp(x, y, s=1.0, on=True):
    out = glow(x, y - 300 * s, 240 * s, "#ffca70", .65) if on else ""
    return out + g(line(0, 0, 0, -280, "#12101a", 12) + poly([(-24, -280), (-32, -330), (32, -330), (24, -280)], "#ffd988" if on else "#3a3a44") + poly([(-40, -330), (0, -352), (40, -330)], "#12101a"), x, y, s)


def cobbles(y, seed=9, c="#3a3440"):
    r = R(seed)
    out = rect(0, y, W, H - y, c)
    yy, k = y + 8, 0
    while yy < H:
        h = 14 + k * 4
        x = -r.uniform(0, 60)
        while x < W:
            w = h * r.uniform(1.8, 2.6)
            out += rect(x, yy, w - 5, h - 4, r.choice(["#fff", "#000"]), 7, op(f"{r.uniform(.04, .13):.2f}"))
            x += w
        yy, k = yy + h, k + 1
    return out


def skyline(y, col, seed, lit=.3):
    r = R(seed)
    out, x = "", -20
    while x < W:
        w, h = r.uniform(90, 180), r.uniform(90, 210)
        out += house(x, y, w, h, col, lit, seed + int(x), r.random() < .7)
        x += w + 4
    return out


def flag(x, y, s=1.0, rot=0):
    return g(line(0, 0, 0, -230, "#3a2418", 8) + path("M2 -228 C40 -250 80 -206 130 -224 L126 -150 C84 -132 44 -176 2 -154 Z", "#c0302a"), x, y, s, 1, rot)


# ------------------------------------------------------------------ the pictures
def p_street_door():
    b = sky("#24365c", "#8a6f86", "#e6a56a") + house(-20, 700, 420, 520, "#5b4756", .35, 3) + house(1180, 700, 440, 480, "#4a4058", .4, 4)
    b += rect(400, 130, 780, 570, "#7a5648") + rect(380, 110, 820, 34, "#4a3030")
    for x in (450, 590, 960, 1090):
        b += rect(x - 6, 190, 82, 130, "#3a2428", 4) + rect(x, 196, 70, 118, "#e8b866", 3) + line(x + 35, 196, x + 35, 314, "#3a2428", 6)
    b += rect(450, 440, 210, 260, "#2a2230", 6) + rect(466, 456, 178, 180, "#caa060", 4) + rect(930, 440, 210, 260, "#2a2230", 6) + rect(946, 456, 178, 180, "#b88d55", 4)
    b += glow(795, 640, 280, "#ffb552", .8) + path("M700 700 L700 470 Q795 400 890 470 L890 700 Z", "#25140f")
    for i in range(7):
        w = 170 - i * 16
        b += rect(795 - w / 2, 690 - i * 22, w, 18, "#8a6a52", 3, op(f"{1 - i * .1:.2f}"))
    b += lamp(795, 520, .8, .5) + cobbles(700)
    b += street_lamp(300, 760, 1.1) + person(1000, 790, .95, "#25324f", "cap", "down", -1, stripes=True) + person(1110, 786, .9, "#4a2f28", "cap", "down", -1) + person(520, 780, .85, "#352c40", "cap", "hips")
    return b


def king(x, y, s=1.0):
    """King Gambrinus in high relief: crown, ermine, red doublet, the foaming tankard raised."""
    b = path("M-190 0 C-190 -190 -140 -300 -60 -320 L70 -320 C150 -300 190 -180 196 0 Z", "#8c2f2a")
    b += path("M-130 -280 C-210 -220 -250 -80 -250 0 L-160 0 C-160 -110 -130 -200 -80 -290 Z", CREAM) + path("M140 -280 C190 -230 220 -120 226 0 L170 0 C164 -120 140 -200 90 -292 Z", CREAM)
    r = R(21)
    b += "".join(path(f"M{a:.0f} {c:.0f} l5 16 l-10 0 Z", INK) for a, c in [(-210, -80), (-180, -160), (-135, -230), (-215, -20), (170, -180), (200, -90), (205, -30), (150, -240)])
    b += path("M-90 -300 Q0 -250 96 -300", "none", CREAM, 40) + rect(-170, -76, 360, 30, GOLD, 8) + circ(0, -61, 22, "#e7c05e")
    b += circ(0, -400, 96, "#d9976f") + circ(-34, -415, 9, INK) + circ(34, -415, 9, INK) + ell(0, -380, 20, 28, "#c47a58") + circ(-58, -378, 22, "#c0604c", op(.6)) + circ(58, -378, 22, "#c0604c", op(.6))
    beard = "#c7bba4"
    b += "".join(circ(a, c, rr, beard) for a, c, rr in [(-78, -350, 36), (-52, -316, 40), (-10, -296, 46), (38, -306, 42), (72, -340, 38), (-30, -344, 26), (28, -346, 26), (0, -266, 34)])
    b += path("M-44 -356 Q-20 -372 0 -356 Q20 -372 44 -356 Q20 -340 0 -348 Q-20 -340 -44 -356 Z", "#e6dcc8")
    b += path("M-96 -464 L-112 -556 L-64 -508 L-34 -580 L0 -512 L36 -580 L66 -508 L114 -556 L96 -464 Z", GOLD) + rect(-100, -478, 200, 32, "#e7c05e", 8)
    b += "".join(circ(a, -462, 9, c) for a, c in [(-60, RED), (0, "#2f6a8a"), (60, RED)]) + "".join(circ(a, c, 11, "#e7c05e") for a, c in [(-112, -558), (-34, -582), (36, -582), (114, -558)])
    b += path("M140 -230 Q250 -190 262 -330", "none", "#8c2f2a", 54) + mug(270, -318, 2.3) + circ(246, -366, 30, "#d9976f")
    b += path("M-150 -240 Q-210 -110 -90 -100", "none", "#8c2f2a", 54) + circ(-84, -100, 28, "#d9976f")
    r = R(22)
    b += "".join(circ(r.uniform(-180, 190), r.uniform(-540, -20), r.uniform(2, 6), "#2a1410", op(".18")) for _ in range(220))
    return g(b, x, y, s)


def p_king():
    b = cellar(760, ("#241614", "#5e3d2c"), True, 2)
    b += path("M500 760 L500 300 Q800 60 1100 300 L1100 760 Z", "#3a2720") + path("M500 760 L500 300 Q800 60 1100 300 L1100 760", "none", "#8a5f42", 22)
    b += lamp(330, 360, 1.2) + lamp(1280, 360, 1.2) + king(780, 730, 1.05) + rect(540, 730, 520, 40, "#7a5238", 8)
    for i in range(5):
        b += rect(-40 + i * 40, 900 - (5 - i) * 46, 300 - i * 24, 46, "#5a4034", 4) + line(-40 + i * 40, 900 - (5 - i) * 46, 260 + i * 16, 900 - (5 - i) * 46, "#a98264", 6)
    b += person(180, 700, .8, "#2c3552", "sailor", "one_up", 1, stripes=True) + barrel(1350, 840, 1.1) + barrel(1480, 880, .9)
    return b


def frog(x, y, s=1.0, extra="", flip=1):
    c = "#6e9a3c"
    b = ell(0, -30, 36, 32, c) + ell(0, -22, 22, 20, "#d9d28a") + ell(0, -66, 34, 24, c) + circ(-18, -86, 13, c) + circ(18, -86, 13, c)
    b += circ(-18, -88, 6, CREAM) + circ(18, -88, 6, CREAM) + circ(-17, -88, 3.5, INK) + circ(19, -88, 3.5, INK) + path("M-20 -60 Q0 -48 20 -60", "none", "#2c3a18", 4)
    b += path("M-30 -26 Q-62 -6 -30 0 M30 -26 Q62 -6 30 0", "none", c, 11)
    return g(b + extra, x, y, s, flip)


def frame(x, y, w, h):
    return rect(x - 16, y - 16, w + 32, h + 32, "#8a6233", 8) + rect(x - 6, y - 6, w + 12, h + 12, "#c79a4a", 4)


def p_murals():
    b = cellar(700, ("#33211b", "#7a5238"), True, 3)
    # the huntsmen
    b += frame(70, 250, 420, 300) + vgrad(70, 250, 420, 300, "#a9c4c0", "#d8cf9c") + rect(70, 470, 420, 80, "#6e8a4a")
    for i, x in enumerate((150, 270, 390)):
        b += person(x, 555, .72, "#35603e", "", "mug", 1 if i < 2 else -1, trousers="#4a3a28") + path(f"M{x-22} 347 L{x-14} 316 L{x+22} 318 L{x+26} 347 Z", "#2c4c32") + path(f"M{x-12} 318 q-24 -24 -30 -40", "none", INK, 6) + line(x - 46, 470, x + 10, 350, "#4a2c18", 7)
    # the frogs
    b += frame(590, 270, 420, 270) + vgrad(590, 270, 420, 270, "#c6d9b8", "#5d8a6a")
    b += "".join(line(x, 540, x + (x % 3 - 1) * 12, 330 + (x * 7) % 90, "#3f6a38", 6) + ell(x + (x % 3 - 1) * 12, 330 + (x * 7) % 90, 8, 24, "#6b4326") for x in range(604, 1000, 36))
    b += ell(800, 520, 200, 24, "#3f6f78") + frog(670, 510, 1.1, mug(46, -34, .55)) + frog(800, 520, 1.15, violin(6, -34, .55, -20)) + frog(932, 508, 1.05, line(30, -40, 80, -92, "#dfe6ea", 6) + line(24, -52, 46, -34, "#6b4326", 7), -1)
    b += path("M860 330 q20 -14 40 0 M862 342 q18 12 36 0", "none", "#2f6a8a", 5) + circ(880, 336, 6, INK)
    # the marquises by the swans
    b += frame(1110, 250, 420, 300) + vgrad(1110, 250, 420, 300, "#b8d0e0", "#f0dcb4") + ell(1320, 530, 230, 40, "#6a97ad") + path("M1480 250 q-90 20 -110 120 M1500 250 q-40 60 -30 170 M1450 250 q-80 40 -70 190", "none", "#5d8a4a", 8)
    b += woman(1180, 520, .7, "#d98aa0", "", 1) + path("M1160 300 C1140 280 1160 262 1182 270 C1206 262 1220 286 1200 304 Z", "#eeeae2") + person(1270, 518, .7, "#4a6aa0", "", "reach", 1, hair="#eeeae2", trousers="#e0d4b8")
    for x in (1380, 1465):
        b += ell(x, 512, 34, 16, "#fff") + path(f"M{x+22} 508 c22 -12 -6 -42 12 -52", "none", "#fff", 8) + path(f"M{x+34} 456 l12 3", "none", "#d98a30", 6)
    b += lamp(540, 380, 1.0) + lamp(1060, 380, 1.0)
    b += table(260, 800, 1.1, 1, 2, 31) + table(1320, 820, 1.15, 2, 1, 32) + barrel(120, 860, .6) + barrel(1470, 870, .6) + barrel(430, 870, .6)
    return b


def stage(y, x0=800, w=760):
    return rect(x0, y, w, 60, "#5a3520") + rect(x0 - 12, y - 8, w + 24, 18, "#9a6a3c", 4) + "".join(line(i, y + 14, i, y + 56, "#3a2014", 5) for i in range(int(x0) + 50, int(x0 + w), 90))


def p_stage():
    b = cellar(690, ("#2c1b18", "#74482f"), True, 4) + lamp(820, 350, 1.2, .7) + lamp(1500, 350, 1.0)
    b += stage(760) + piano(1260, 752, 1.15) + person(1370, 756, .9, "#2e2a36", "", "reach", -1)
    b += sashka(1000, 752, 1.25, "play", seat=True) + dog(1070, 652, .7)
    b += table(250, 830, 1.1, 2, 2, 41) + seated(110, 870, 1.0, "#2c3552", "sailor", stripes=True) + seated(430, 850, .95, "#4a3328", "cap", -1)
    b += barrel(620, 880, .7) + mug(620, 772, .8) + smoke(4, 10, 150, 420)
    return b


def p_port():
    b = sky("#3f78b0", "#9cc6d8", "#f1dcae", y=470) + circ(1260, 150, 54, "#fff4cc") + glow(1260, 150, 260, "#fff0c0", .6)
    b += skyline(420, "#8f8aa0", 5, .05) + rect(0, 416, W, 60, "#7d7890") + sea(466, "#4f8a96", "#17394a", 12)
    b += lighthouse(1500, 500, .9) + schooner(300, 560, .85) + schooner(1150, 520, .55, masts=2) + steamer(700, 610, 1.05) + schooner(1400, 700, .75, "#e8d8b8", "#5a2c24", 2)
    r = R(13)
    b += "".join(path(f"M{a:.0f} {c:.0f} q14 -14 28 0 q14 -14 28 0", "none", "#fff", 4) for a, c in ((r.uniform(60, 1500), r.uniform(60, 330)) for _ in range(14)))
    b += rect(0, 770, W, 130, "#6a5648") + rect(0, 756, W, 22, "#8d7560") + "".join(line(x, 780, x - 40, 900, "#3d3028", 4, op(.5)) for x in range(60, 1700, 130))
    b += poly([(520, 650), (560, 650), (760, 770), (690, 776)], "#8a6a44")
    for x, y, c, h in ((190, 868, "#7a4a30", ""), (360, 852, "#46605a", "cap"), (590, 720, "#6b3b30", ""), (1060, 866, "#34445c", "papakha")):
        b += person(x, y, .72, c, h, "reach", 1) + g(path("M-30 18 C-52 -8 -34 -38 0 -34 C30 -30 34 4 18 24 Z", "#8f774e") + path("M-24 -26 q-10 -14 6 -18", "none", "#6d5836", 6), x - 42, y - 174, 1)
    b += "".join(rect(x, y, 96, 70, "#a8814e", 4) + line(x, y, x + 96, y + 70, "#6d4e28", 5) + line(x + 96, y, x, y + 70, "#6d4e28", 5) for x, y in ((1250, 790), (1355, 790), (1300, 720))) + barrel(1520, 870, .8)
    return b


def p_city_lights():
    b = sky("#0b1330", "#203560", "#6a5578", y=640) + stars(61, 150, 300)
    r = R(62)
    for k, (base, col, lit) in enumerate(((300, "#232a48", .55), (390, "#1d2340", .5), (480, "#171c34", .45), (565, "#12162a", .4))):
        b += poly([(0, base + 80), (260, base - 30), (700, base - 130 + k * 26), (1100, base - 40), (1600, base + 40), (1600, 700), (0, 700)], col)
        b += "".join(rect(x, base - 110 * math.exp(-((x - 700) / 420) ** 2) + r.uniform(0, 80) + k * 12, 8, 11, r.choice(["#ffd578", "#ffe8b0", "#f2a24c"]), 2) for x in (r.uniform(20, 1580) for _ in range(int(130 * lit))))
    b += poly([(640, 190), (668, 120), (696, 190)], "#2a3050") + circ(668, 112, 13, GOLD) + glow(700, 260, 300, "#ffd070", .35)
    b += sea(620, "#172c48", "#060d18", 63, 70)
    b += "".join(line(x, y, x + r.uniform(-4, 4), y + r.uniform(14, 40), "#ffd578", 5, op(f"{r.uniform(.2, .6):.2f}")) for x, y in ((r.uniform(300, 1200), r.uniform(630, 780)) for _ in range(90)))
    b += path("M0 780 L900 760 L1000 900 L0 900 Z", "#0a0a12") + line(1200, 140, 1200, 720, "#08080f", 12) + line(1080, 250, 1320, 250, "#08080f", 8) + path("M1200 140 L1000 720 M1200 140 L1420 720", "none", "#08080f", 4)
    b += path("M1010 720 L1440 720 L1390 790 L1060 790 Z", "#08080f")
    b += person(300, 808, 1.1, "#0d1020", "sailor", "down", 1, skin="#0d1020", hair="", trousers="#0d1020") + person(430, 812, 1.18, "#0b0d1a", "cap", "hips", 1, skin="#0b0d1a", hair="", trousers="#0b0d1a") + person(560, 806, 1.05, "#10142a", "papakha", "down", 1, skin="#10142a", hair="", trousers="#10142a")
    return b


def p_lanes():
    b = sky("#0c0f22", "#2a2440", y=900) + stars(71, 50, 200)
    b += poly([(560, 120), (1040, 120), (900, 520), (700, 520)], "#322c4a")
    b += poly([(0, 0), (430, 0), (680, 560), (0, 900)], "#241c2c") + poly([(1600, 0), (1170, 0), (920, 560), (1600, 900)], "#1d1a2a")
    b += poly([(680, 560), (920, 560), (1600, 900), (0, 900)], "#2e2833")
    for i in range(14):
        y = 575 + i * i * 1.75
        b += path(f"M{680 - (y - 560) * 2.0:.0f} {y:.0f} Q800 {y+14:.0f} {920 + (y - 560) * 2.0:.0f} {y:.0f}", "none", "#4a4050", 3 + i * .4, op(.8))
    for x, y, w, h, sk in ((70, 230, 120, 170, 22), (270, 270, 90, 140, 28), (430, 330, 62, 100, 30), (1450, 220, 110, 170, -22), (1270, 270, 90, 140, -28), (1130, 330, 60, 100, -30)):
        b += poly([(x, y), (x + w, y + sk), (x + w, y + h + sk * .5), (x, y + h)], "#e9ad52") + "".join(line(x + w * k / 4, y + sk * k / 4, x + w * k / 4, y + h - (h - sk * .5 - h + 0) * 0, "#1a1216", 5) for k in range(1, 4)) + glow(x + w / 2, y + h / 2, 150, "#ffb050", .3)
    b += rect(330, 520, 130, 220, "#100b12") + glow(395, 640, 210, "#ff7a50", .55) + rect(346, 540, 98, 200, "#7a2c30") + woman(395, 760, .85, "#b03a56", "scarf", 1, "hips")
    b += lamp(1240, 520, 1.1, .6) + rect(1090, 430, 190, 56, "#6b4a30", 8) + mug(1130, 482, .6) + mug(1236, 482, .6) + line(1150, 458, 1215, 458, GOLD, 6)
    b += person(770, 690, .6, "#12101c", "sailor", "down", 1, skin="#12101c", hair="", trousers="#12101c") + person(840, 700, .62, "#0f0d18", "cap", "mug", -1, skin="#0f0d18", hair="", trousers="#0f0d18")
    b += person(1020, 850, 1.1, "#16121f", "cap", "hips", -1, stripes=True) + line(560, 100, 1040, 150, "#0a0810", 4) + rect(640, 112, 60, 86, "#4a4458", 6) + rect(760, 124, 90, 70, "#5a4450", 6)
    return b


def p_afternoon():
    b = cellar(700, ("#1c1316", "#4a3330"), True, 8) + glow(180, 330, 460, "#cfe0ff", .22) + poly([(80, 220), (300, 220), (760, 900), (260, 900)], "#cfd8f0", op(.08))
    b += lamp(1130, 360, 1.2, .55) + shelves(1230, 240, 340, 81) + madame(1370, 640, 1.2, -1) + counter(1150, 640, 450, 260) + mug(1230, 634, .9)
    b += piano(760, 800, 1.1) + sashka(430, 832, 1.45, "play", seat=True) + dog(500, 704, .8)
    for i, (x, y) in enumerate(((590, 360), (690, 290), (820, 340), (930, 270))):
        b += g(ell(0, 0, 14, 10, GOLD) + path("M12 0 L12 -50 q20 6 20 26", "none", GOLD, 5), x, y, 1 - i * .08)
    b += table(1010, 880, .8, 0, 0)
    return b


def p_evening_hall():
    b = cellar(640, ("#341f18", "#9a6038"), True, 9)
    b += lamp(160, 330, 1.1) + lamp(560, 300, 1.0) + lamp(1040, 300, 1.0) + lamp(1450, 330, 1.1)
    b += crowd_back(540, 13, 91, .85)
    b += stage(640, 920, 560) + piano(1330, 636, .9) + sashka(1090, 636, 1.2, "play", wink=True) + dog(1200, 636, .7)
    b += table(230, 830, 1.15, 3, 2, 92) + table(660, 870, 1.05, 2, 3, 93) + table(1380, 880, 1.0, 2, 2, 94)
    b += seated(70, 860, 1.1, "#2c3552", "sailor", stripes=True) + seated(430, 850, 1.05, "#5a3a28", "cap", -1, beard="#4a2c18") + woman(500, 890, .82, "#8a2f4a", "kerchief")
    b += seated(860, 880, 1.1, "#38503f", "papakha", -1) + seated(1180, 890, 1.1, "#6b3328", "cap", beard="#2a1a14")
    return b + smoke(9, 18, 140, 520)


def p_serenade():
    b = cellar(690, ("#2e1a16", "#8a5232"), True, 10) + lamp(300, 330, 1.2) + lamp(1300, 330, 1.2) + crowd_back(560, 11, 101, .9)
    b += sashka(800, 860, 1.75, "mug", wink=True)
    b += g(path("M24 -46 C52 -46 52 -10 24 -12", "none", "#c9d2cf", 9), 0, 0)
    for x, y, c, h, f, sc in ((380, 870, "#2c3552", "sailor", 1, 1.2), (190, 900, "#5a3a28", "cap", 1, 1.3), (1220, 870, "#38503f", "papakha", -1, 1.2), (1420, 900, "#6b3328", "cap", -1, 1.3)):
        b += person(x, y, sc, c, h, "mug", f, beard="#3a2216" if h == "cap" else "")
    b += woman(1050, 900, 1.15, "#9a3050", "scarf", -1, "reach") + woman(570, 910, 1.0, "#3a6a6a", "kerchief", 1, "clap")
    r = R(102)
    b += "".join(circ(x, y, 13, "#e8e4d4", 'stroke="#8a8a80" stroke-width="3"') for x, y in ((r.uniform(620, 1000), r.uniform(120, 420)) for _ in range(12)))
    return b + smoke(10, 12, 120, 420)


def p_many_nations():
    b = cellar(690, ("#261718", "#7a4a34"), True, 15) + lamp(220, 340, 1.1) + lamp(1390, 340, 1.1)
    b += piano(800, 740, 1.2) + sashka(660, 790, 1.2, "play", flip=1, seat=True) + dog(570, 800, .8)
    b += person(260, 840, 1.15, "#7a3a2c", "", "up", 1, skin="#8a5a3c", hair="#150c08", stripes=False) + person(410, 860, 1.12, "#dfd6c0", "sailor", "clap", 1, skin="#6a3f2a", stripes=True)
    b += seated(1100, 850, 1.15, "#4a3a58", "", -1, "mug", beard="#1c100a") + path("M1072 486 q28 -40 66 -8 l4 24 l-74 0 Z", "#8c2f2a")
    b += seated(1330, 870, 1.15, "#35586a", "cap", -1, beard="#1c100a") + table(1215, 890, .95, 1, 2, 151)
    for x, y in ((480, 330), (1010, 280), (1180, 390), (390, 230)):
        b += g(ell(0, 0, 14, 10, CREAM) + path("M12 0 L12 -50 q20 6 20 26", "none", CREAM, 5), x, y, 1)
    return b


def longboat(x, y, s=1.0, rot=0, men=3):
    b = "".join(g(path("M-26 0 C-30 -60 -10 -76 8 -74 C30 -70 30 -30 28 0 Z", "#1a1f2a") + circ(8, -90, 19, "#c9976f") + path("M-16 -92 C-8 -126 34 -118 30 -92 L40 -82 L-24 -80 Z", "#b8862e") + line(10, -46, 66, 10, "#1a1f2a", 13) + line(66, 10, 130, 96, "#5a3a24", 8), -130 + i * 108, -36, 1) for i in range(men))
    b += path("M-260 -50 C-120 -20 130 -20 270 -70 C230 30 120 56 0 56 C-130 56 -220 30 -260 -50 Z", "#4a2c1e") + path("M-260 -50 C-120 -20 130 -20 270 -70", "none", "#8a5a36", 12)
    return g(b, x, y, s, 1, rot)


def wave(y, col, seed, amp=70, foam=True):
    r = R(seed)
    d = f"M-100 {H} L-100 {y}"
    x, tops = -100, []
    while x < W + 100:
        w = r.uniform(240, 380)
        h = r.uniform(.5, 1) * amp
        d += f" C{x+w*.35:.0f} {y-h*.2:.0f} {x+w*.55:.0f} {y-h:.0f} {x+w*.7:.0f} {y-h:.0f} C{x+w*.76:.0f} {y-h*.4:.0f} {x+w*.88:.0f} {y:.0f} {x+w:.0f} {y}"
        tops.append((x + w * .7, y - h))
        x += w
    out = path(d + f" L{x:.0f} {H} Z", col)
    if foam:
        out += "".join(path(f"M{a-60:.0f} {b+22:.0f} Q{a-20:.0f} {b-6:.0f} {a+4:.0f} {b:.0f} q10 10 4 24", "none", "#e8f4f6", 9, op(.8)) for a, b in tops)
    return out


def p_winter_sea():
    b = sky("#121a2c", "#34485e", "#7a8a94", y=900) + "".join(ell(x, y, 300, 60, "#0e1422", op(.45)) for x, y in ((200, 90), (800, 160), (1350, 60), (1100, 220)))
    b += wave(480, "#2c4a5e", 111, 90) + longboat(790, 590, 1.15, -11, 3) + wave(660, "#1c3548", 112, 110) + wave(790, "#0e2030", 113, 90)
    r = R(114)
    b += "".join(line(a, c, a - 34, c + 22, "#eef6fa", r.uniform(1.5, 4), op(f"{r.uniform(.2, .75):.2f}")) for a, c in ((r.uniform(0, 1700), r.uniform(0, 880)) for _ in range(260)))
    return b


def fisher(x, y, s=1.0, flip=1, col="#a67c35", arm="mug", beard="#3a2216"):
    out = person(x, y, s, col, "", arm, flip, trousers="#4a3426", boots=True, beard=beard)
    return out + g(path("M-34 -286 C-30 -326 30 -328 34 -288 L52 -276 L-52 -272 Z", "#8a6a2a"), x, y, s, flip)


def p_fishermen():
    b = cellar(680, ("#241618", "#6e4430"), True, 12) + lamp(1330, 330, 1.2) + lamp(560, 300, 1.0)
    b += path("M40 680 L40 330 Q170 220 300 330 L300 680 Z", "#101828") + "".join(circ(a, c, 4, "#e8f4f6", op(.8)) for a, c in ((R(121 + i).uniform(60, 280), R(221 + i).uniform(300, 660)) for i in range(50)))
    b += fisher(190, 800, 1.15, 1, "#7a6a3a", "down") + fisher(420, 860, 1.4, 1, "#b0802e") + fisher(650, 830, 1.3, -1, "#8a6034", "mug", "#6a4a30")
    b += sashka(1140, 790, 1.2, "play", flip=-1) + piano(1420, 790, 1.0) + table(870, 870, 1.15, 3, 2, 122) + fisher(1010, 900, 1.2, -1, "#6a5a40", "reach", "#2a1a10")
    return b + smoke(12, 10, 140, 400)


def sailor(x, y, s=1.0, flip=1, arm="down", hair="#c79a4a"):
    return person(x, y, s, CREAM, "sailor", arm, flip, trousers="#232d4a", hair=hair) + g(path("M-30 -234 L0 -196 L30 -234 L40 -214 L0 -180 L-40 -214 Z", "#2b3f6a"), x, y, s, flip)


def p_english():
    b = cellar(690, ("#2a1a18", "#86553a"), True, 13) + lamp(250, 330, 1.2) + lamp(1360, 330, 1.2) + king(1450, 640, .5)
    for x, y, sc, h in ((240, 840, 1.2, "#c79a4a"), (380, 855, 1.25, "#8a4a2a"), (520, 838, 1.2, "#e0c070"), (665, 852, 1.22, "#6a3a1c")):
        b += sailor(x, y, sc, 1, "down", h)
    b += path("M260 590 Q380 650 500 590 M400 600 Q520 660 650 590", "none", CREAM, 20, op(.9))
    b += stage(780, 880, 640) + sashka(1060, 772, 1.3, "play", flip=-1) + piano(1340, 772, .9) + dog(940, 772, .75, -1)
    for x, y in ((330, 250), (520, 210), (720, 270), (880, 220)):
        b += g(ell(0, 0, 14, 10, GOLD) + path("M12 0 L12 -50 q20 6 20 26", "none", GOLD, 5), x, y, 1)
    return b


def dancer(x, y, s=1.0, flip=1, col=CREAM):
    b = path("M-6 -120 L-40 -62 L-26 -8", "none", "#232d4a", 28) + path("M8 -120 L54 -84 L72 -126", "none", "#232d4a", 28) + ell(-30, -6, 24, 10, "#0f0c10") + ell(80, -134, 22, 11, "#0f0c10")
    b += path("M-38 -226 C-22 -244 22 -244 38 -226 L28 -108 L-28 -108 Z", col) + path("M-30 -236 L0 -198 L30 -236", "none", "#2b3f6a", 14)
    b += path("M-34 -214 Q-48 -160 30 -172 M34 -214 Q48 -150 -30 -160", "none", col, 22) + circ(30, -172, 11, SKIN) + circ(-30, -160, 11, SKIN)
    b += circ(0, -270, 30, SKIN) + circ(14, -274, 3.5, INK) + path("M6 -258 q10 8 20 -2", "none", "#7a3b30", 4) + ell(0, -298, 40, 12, CREAM) + rect(-28, -298, 56, 12, CREAM) + rect(-29, -290, 58, 8, "#1c2440")
    return g(b, x, y, s, flip)


def p_jig():
    b = cellar(640, ("#321e18", "#94603c"), True, 14) + lamp(240, 310, 1.2) + lamp(800, 270, 1.1) + lamp(1370, 310, 1.2) + crowd_back(540, 12, 141, .9)
    b += sashka(1300, 660, 1.0, "play", flip=-1) + rect(1240, 660, 130, 22, "#5a3018", 5) + line(1260, 682, 1250, 780, "#5a3018", 12) + line(1350, 682, 1362, 780, "#5a3018", 12)
    b += ell(740, 850, 380, 36, "#000", op(.28)) + dancer(600, 842, 1.5, 1) + dancer(900, 836, 1.45, -1, "#e4dcc4")
    b += sailor(170, 860, 1.2, 1, "clap") + sailor(320, 800, 1.0, 1, "clap", "#8a4a2a") + sailor(1180, 850, 1.15, -1, "clap") + sailor(1470, 890, 1.2, -1, "clap", "#e0c070")
    for x, y in ((540, 420), (940, 450), (760, 380)):
        b += path(f"M{x-40} {y} q16 -22 0 -44 M{x+40} {y} q-16 -22 0 -44", "none", CREAM, 5, op(.7))
    return b


def p_lezginka():
    b = cellar(660, ("#2e1b1a", "#8a5436"), True, 16) + lamp(280, 320, 1.2) + lamp(1330, 320, 1.2) + crowd_back(560, 11, 161, .85)
    # a dancer in a tall cap and a long Circassian coat, on tiptoe
    d = path("M-22 -90 L-30 -4 M18 -90 L44 -8", "none", "#1a1418", 20) + path("M-42 -226 C-24 -244 24 -244 42 -226 L28 -156 L80 -60 L-80 -60 L-28 -156 Z", "#7a1f2c")
    d += rect(-34, -162, 68, 14, "#2a1a14") + "".join(rect(a, -216, 8, 34, GOLD, 3) for a in (-30, -17, 9, 22))
    d += path("M-38 -222 Q-110 -240 -92 -318", "none", "#7a1f2c", 22) + path("M38 -222 Q96 -190 140 -214", "none", "#7a1f2c", 22) + circ(-92, -320, 12, SKIN) + circ(142, -216, 12, SKIN)
    d += circ(0, -272, 30, SKIN) + circ(14, -276, 3.5, INK) + path("M0 -258 q16 -6 30 0", "none", INK, 6) + path("M-36 -290 L-32 -348 Q0 -362 34 -346 L36 -290 Z", "#e8e0cc")
    b += ell(660, 855, 220, 28, "#000", op(.3)) + g(d, 660, 850, 1.55)
    b += person(260, 870, 1.15, "#35304a", "papakha", "clap", 1, beard="#150c08") + person(400, 820, 1.0, "#2f4a3a", "papakha", "up", 1)
    b += stage(790, 1000, 520) + sashka(1160, 782, 1.35, "play", flip=-1) + dog(1360, 782, .75, -1, True)
    return b


def p_war_news():
    b = cellar(680, ("#1f161c", "#5c403a"), True, 17) + lamp(470, 330, 1.1) + lamp(1220, 330, 1.1) + crowd_back(560, 9, 171, .8)

    def paper(x, y, s=1.0, rot=0):
        return g(rect(-90, -60, 180, 120, "#e6dec6", 3) + rect(-76, -50, 152, 18, "#2a2420") + "".join(line(-76, -20 + i * 14, -8, -20 + i * 14, "#6b6258", 3) + line(8, -20 + i * 14, 76, -20 + i * 14, "#6b6258", 3) for i in range(5)), x, y, s, 1, rot)
    b += table(780, 850, 1.55, 0, 2, 172) + paper(780, 602, 1.1, -4)
    b += seated(500, 870, 1.4, "#46505c", "cap", 1, "reach", "#3a2216") + seated(1080, 870, 1.4, "#5a3a2c", "cap", -1, "fold", "#8a8076")
    b += person(250, 860, 1.2, "#3c4a3a", "", "reach", 1) + paper(430, 580, .8, 12) + person(1360, 870, 1.2, "#2c3552", "sailor", "fold", -1, stripes=True)
    b += table(100, 890, .9, 2, 1, 173) + table(1520, 890, .9, 1, 2, 174)
    return b + smoke(17, 12, 140, 440)


def p_called_up():
    b = cellar(700, ("#1d1418", "#4e3634"), True, 18) + glow(170, 330, 440, "#cfe0ff", .2) + poly([(80, 220), (300, 220), (720, 900), (240, 900)], "#cfd8f0", op(.07))
    b += lamp(1080, 340, 1.25, .6) + shelves(1190, 230, 380, 181) + madame(1210, 620, 1.55, -1) + counter(900, 620, 700, 280) + mug(1000, 616, 1.1)
    b += sashka(640, 880, 1.85, "stand") + dog(900, 618, .9, -1)
    b += poly([(748, 590), (792, 620), (776, 660), (734, 632)], "#e7dfc9") + line(750, 612, 776, 628, "#6b6258", 3) + line(746, 622, 770, 640, "#6b6258", 3)
    b += table(190, 890, .9, 0, 0) + table(380, 820, .7, 0, 0)
    return b


def p_farewell():
    b = cellar(700, ("#231618", "#654034"), True, 19) + lamp(420, 330, 1.2) + lamp(1250, 330, 1.2)
    b += path("M60 700 L60 330 Q190 220 320 330 L320 700 Z", "#131a30")
    for i in range(5):
        b += rect(80 + i * 22, 660 - i * 54, 220 - i * 30, 16, "#7a5a48", 3)
    b += woman(930, 868, 1.6, "#3d4a52", "", -1, "one_up") + madame_head(930, 868, 1.6)
    b += sashka(640, 868, 1.65, "hold_dog")
    b += g(rect(-60, -90, 120, 90, "#6a4a30", 10) + path("M-30 -90 q30 -34 60 0", "none", "#3a2418", 10) + line(-60, -50, 60, -50, "#3a2418", 7), 420, 880, 1.15)
    b += g(violin(0, 0, 1.0, -90, False), 1250, 560, 1.1) + counter(1160, 640, 440, 260)
    return b


def madame_head(x, y, s):
    """The grey bun and cigarette over a standing figure of Madame Ivanova."""
    b = path("M-34 -270 C-44 -324 36 -330 32 -284 C12 -304 -14 -302 -24 -270 Z", "#a9a2a0") + circ(-24, -306, 17, "#a9a2a0")
    return g(b, x, y, s, -1)


def p_empty_hall():
    b = cellar(680, ("#15121c", "#3c3440"), True, 20) + lamp(1180, 340, 1.0, .35)
    b += stage(720, 900, 600) + piano(1300, 714, 1.05) + line(1050, 714, 1040, 620, "#5a3018", 12) + line(1130, 714, 1140, 620, "#5a3018", 12) + rect(1030, 610, 130, 20, "#6a3a20", 5)
    # the stray comedian in checks, hissed off
    c = path("M-30 -110 L-38 0 M20 -110 L40 0", "none", "#a89a70", 24) + path("M-40 -224 C-22 -242 22 -242 40 -224 L40 -100 L-40 -100 Z", "#8a8060")
    c += "".join(line(i, -222, i, -102, "#4a4030", 4) for i in range(-30, 40, 20)) + "".join(line(-40, i, 40, i, "#4a4030", 4) for i in range(-210, -100, 26))
    c += circ(0, -270, 28, SKIN) + path("M-28 -276 q-14 30 10 38 M28 -276 q14 30 -10 38", "none", "#c05a2a", 14) + ell(24, -266, 20, 11, "#c0504a") + rect(-22, -250, 44, 18, "#fff", 3)
    c += path("M-36 -214 Q-70 -170 -20 -150 M36 -214 Q80 -230 96 -280", "none", "#8a8060", 20) + ell(-4, -150, 36, 22, "#8a5a30") + line(20, -158, 84, -196, "#5a3a20", 9)
    b += g(c, 960, 718, .95)
    r = R(201)
    b += "".join(f'<g transform="translate({x:.0f} {y:.0f}) rotate({r.uniform(-60, 60):.0f})">' + rect(-20, -8, 40, 16, "#a8553e", 8) + "</g>" for x, y in ((r.uniform(640, 880), r.uniform(430, 720)) for _ in range(7)))
    b += table(220, 840, 1.15, 0, 1, 202) + table(560, 800, .9, 0, 0) + seated(380, 860, 1.1, "#3a3a4a", "cap", 1, "fold") + barrel(90, 880, .6) + barrel(740, 880, .6) + barrel(1540, 890, .6)
    return b


def p_newspaper():
    b = cellar(700, ("#17121a", "#443438"), True, 21) + lamp(520, 320, 1.4, .75) + shelves(1100, 230, 440, 211)
    b += madame(800, 620, 1.9, 1, True, False) + counter(420, 620, 800, 280) + dog(1060, 618, 1.35, -1) + mug(520, 616, 1.0, False)
    b += table(180, 880, 1.0, 0, 0) + table(1440, 880, 1.0, 1, 0, 212)
    return b


def p_manchuria():
    b = sky("#3a3052", "#a0584c", "#e8b070", y=640) + circ(1180, 450, 78, "#ffd08a") + glow(1180, 450, 380, "#ffb870", .55)
    b += poly([(0, 520), (260, 360), (520, 500), (800, 400), (1120, 540), (1380, 430), (1600, 500), (1600, 640), (0, 640)], "#5a3a48")
    b += poly([(0, 620), (340, 500), (720, 610), (1060, 540), (1600, 630), (1600, 900), (0, 900)], "#3a2832")
    r = R(221)
    b += "".join(path(f"M{x:.0f} {y:.0f} q{r.uniform(-6, 6):.0f} -30 {r.uniform(-16, 16):.0f} -{r.uniform(40, 90):.0f}", "none", "#c8a060", 4, op(.7)) for x, y in ((r.uniform(0, 1600), r.uniform(790, 900)) for _ in range(260)))
    for i in range(9):   # the battalion behind, far off
        x, y, s = 130 + i * 90, 700 - (i % 3) * 18, .55 + (i % 3) * .05
        b += person(x, y, s, "#241a24", "cap", "down", 1, skin="#241a24", hair="", trousers="#241a24") + line(x - 20, y - 90, x + 30, y - 230, "#241a24", 6)
    b += sashka(1130, 868, 1.5, "stand") + g(path("M-30 -250 C20 -240 40 -230 140 -236", "none", "#c7ccd2", 13) + circ(60, -236, 3, INK) + circ(88, -237, 3, INK) + circ(112, -238, 3, INK)
                                             + path("M-36 -212 Q-30 -190 56 -234 M32 -214 Q70 -180 108 -236", "none", "#6a6248", 22) + circ(56, -234, 11, SKIN) + circ(108, -236, 11, SKIN)
                                             + path("M-36 -300 C-30 -338 28 -340 34 -306 L52 -298 L-40 -296 Z", "#4a4430") + path("M-40 -220 C-22 -240 20 -240 40 -220 L44 -100 L-44 -100 Z", "#6a6248", 0, e=op(0)), 1130, 868, 1.5)
    b += "".join(ell(x, y, 120, 40, "#d9c8c0", op(.3)) for x, y in ((340, 380), (440, 350), (1420, 340), (860, 300)))
    return b


def p_return():
    b = cellar(690, ("#3a2018", "#a8683a"), True, 22) + lamp(170, 330, 1.2) + lamp(580, 280, 1.0) + lamp(1040, 280, 1.0) + lamp(1430, 330, 1.2)
    b += glow(800, 340, 420, "#ffd080", .5) + crowd_back(590, 14, 221, .95)
    b += g(sashka(0, 160, 1.0, "stand", wink=True), 760, 330, 1.25, 1, 58)
    for x, y, c, h, sc in ((330, 900, "#2c3552", "sailor", 1.3), (580, 890, "#6b3328", "cap", 1.4), (850, 900, "#a67c35", "", 1.38), (1100, 890, "#38503f", "papakha", 1.4), (1340, 905, "#4a3a58", "cap", 1.3)):
        b += person(x, y, sc, c, h, "up", 1 if x < 800 else -1, beard="#3a2216" if h in ("", "cap") else "")
    b += person(90, 880, 1.2, "#3c4a5c", "cap", "one_up", 1) + woman(1520, 895, 1.1, "#9a3050", "kerchief", -1, "clap")
    r = R(222)
    b += "".join(circ(a, c, r.uniform(4, 10), "#fbf0d0", op(f"{r.uniform(.4, .9):.2f}")) for a, c in ((r.uniform(150, 1450), r.uniform(200, 560)) for _ in range(60)))
    return b + mug(300, 360, 1.0) + mug(1300, 330, 1.0)


def p_freedom():
    b = sky("#5f9fd0", "#b8dcec", "#fbe6bc", y=640) + glow(800, 120, 520, "#fff4c8", .7)
    b += house(-20, 640, 380, 470, "#c9a27e", .1, 231) + house(370, 640, 300, 380, "#b98a78", .1, 232) + house(930, 640, 320, 410, "#c2956a", .1, 233) + house(1260, 640, 360, 500, "#a98474", .1, 234)
    b += cobbles(640, 235, "#8a7a74")
    r = R(236)
    for row, (y, s, n) in enumerate(((700, .55, 22), (760, .7, 17), (850, .9, 12))):
        for i in range(n):
            x = (i + r.uniform(.2, .8)) * W / n
            c = r.choice(["#2c3552", "#4a3328", "#38503f", "#6b3328", "#4a3a58", "#2e2a36"])
            wm = r.random() < .3
            arm = r.choice(["down", "down", "one_up", "up"])
            yy = y + r.uniform(-14, 14)
            b += (woman(x, yy, s, r.choice(["#7a4a6a", "#35586a", "#5a5a70"]), "scarf", 1, arm) + circ(x + 8 * s, yy - 200 * s, 10 * s, "#d8302a")) if wm else person(x, yy, s, c, r.choice(["cap", "cap", ""]), arm)
        if row < 2:
            b += "".join(flag(x, y - 130, .9 + row * .3, r.uniform(-8, 12)) for x in ((240, 760, 1330) if row == 0 else (470, 1090)))
    b += "".join(f'<g transform="translate({x:.0f} {y:.0f}) rotate({r.uniform(-50, 50):.0f})">' + rect(-18, -13, 36, 26, "#fffaf0", 2) + line(-11, -4, 11, -4, "#6b6258", 2) + line(-11, 4, 7, 4, "#6b6258", 2) + "</g>"
                 for x, y in ((r.uniform(40, 1560), r.uniform(60, 520)) for _ in range(46)))
    return b


def p_officer():
    b = cellar(690, ("#231618", "#6c4232"), True, 24) + lamp(330, 330, 1.1) + lamp(1260, 330, 1.1)
    b += seated(170, 850, 1.05, "#3a3a4a", "cap", 1, "fold") + seated(400, 830, 1.0, "#2c3552", "sailor", 1, "fold", stripes=True) + table(285, 880, .9, 1, 2, 241)
    # the assistant inspector: short, round, tomato-red, finger raised
    o = path("M-42 -80 L-46 0 M30 -80 L44 0", "none", "#1b2440", 40) + ell(-46, -6, 30, 12, INK) + ell(50, -6, 30, 12, INK)
    o += ell(0, -140, 80, 90, "#e6e0d0") + rect(-80, -112, 160, 20, "#4a2a18") + circ(8, -102, 11, GOLD) + "".join(circ(10, y, 6, GOLD) for y in (-196, -170, -144)) + path("M-60 -200 q-20 4 -22 18 M60 -200 q22 4 22 18", "none", GOLD, 12)
    o += circ(0, -262, 48, "#b9392e") + circ(8, -268, 12, "#fff") + circ(34, -266, 11, "#fff") + circ(11, -268, 5, INK) + circ(35, -266, 5, INK) + ell(24, -240, 15, 20, "#4a0f0c") + path("M-4 -248 q26 -14 56 -2", "none", "#3a1a10", 9)
    o += path("M-48 -292 L-52 -322 Q0 -344 52 -322 L48 -292 Z", "#e9e4d4") + rect(-48, -300, 96, 12, "#1b2440") + circ(8, -312, 8, GOLD)
    o += path("M-62 -180 Q-110 -150 -84 -110", "none", "#e6e0d0", 28) + path("M58 -182 Q110 -160 134 -206", "none", "#e6e0d0", 28) + circ(136, -212, 17, "#d9706a") + line(142, -222, 152, -266, "#d9706a", 13)
    b += g(o, 730, 850, 1.45)
    b += stage(790, 960, 600) + sashka(1120, 782, 1.45, "lowered", flip=-1) + piano(1420, 782, .85) + dog(1260, 782, .85, -1)
    return b


def p_dark_city():
    b = sky("#07090f", "#1c2030", y=900) + stars(251, 40, 200) + house(-20, 700, 360, 520, "#262436", .03, 252) + house(1260, 700, 380, 480, "#22202f", .03, 253)
    b += rect(360, 140, 880, 560, "#35303e") + rect(340, 120, 920, 34, "#1c1a26")
    for x in (420, 700, 980):
        b += rect(x, 200, 200, 120, "#121420", 4) + rect(x - 10, 390, 220, 310, "#151218", 6)
        for i in range(6):
            b += rect(x + i * 34, 396, 31, 298, "#6b4e38", 2) + circ(x + i * 34 + 15, 416, 3, INK) + circ(x + i * 34 + 15, 674, 3, INK)
        b += line(x - 4, 450, x + 204, 620, "#3a2a20", 14) + line(x + 204, 450, x - 4, 620, "#3a2a20", 14)
    b += cobbles(700, 254, "#242230") + street_lamp(240, 780, 1.2)
    for i, x in enumerate((640, 760, 880)):
        b += person(x, 830 - i * 8, 1.0, "#11131d", "cap", "down", 1, skin="#2a2830", hair="", trousers="#11131d") + line(x - 26, 790 - i * 8 - 100, x + 20, 790 - i * 8 - 290, "#0a0a10", 8) + line(x + 20, 500 - i * 8, x + 28, 470 - i * 8, "#9aa4b4", 5)
    # a cannon in a yard gateway
    b += path("M1320 700 L1320 520 Q1400 450 1480 520 L1480 700 Z", "#0c0a10") + rect(1300, 660, 190, 44, "#3a4040", 20) + circ(1420, 710, 52, "#14161a") + circ(1420, 710, 40, "none", 'stroke="#4a4e58" stroke-width="8"') + circ(1420, 710, 9, "#6a6e78")
    return b


def p_pogrom_street():
    """Restraint: the empty street after the crowd; broken panes, a shutter hanging, feathers from torn bedding, a dropped shoe; a red glow far off."""
    b = sky("#3a2a34", "#8a4a40", "#d08a60", y=700) + glow(820, 470, 420, "#ff8040", .45) + skyline(600, "#4a3038", 261, .02)
    b += "".join(ell(x, y, r, r * .5, "#1c141a", op(.35)) for x, y, r in ((760, 280, 150), (880, 190, 190), (1010, 110, 230)))
    b += poly([(0, 0), (480, 140), (620, 640), (0, 900)], "#3d323c") + poly([(1600, 0), (1130, 140), (990, 640), (1600, 900)], "#332b38")
    b += poly([(620, 640), (990, 640), (1600, 900), (0, 900)], "#4a4048")
    for x, y, w, h, sk in ((90, 260, 130, 190, 30), (300, 300, 100, 160, 34), (1380, 260, 130, 190, -30), (1200, 300, 100, 160, -34)):
        b += poly([(x, y), (x + w, y + sk), (x + w, y + h + sk * .6), (x, y + h)], "#14121a")
        cx, cy = x + w * .5, y + h * .5
        b += "".join(line(cx, cy, cx + math.cos(a) * w * .5, cy + math.sin(a) * h * .45, "#c9d6de", 3, op(.75)) for a in (.3, 1.4, 2.5, 3.6, 4.4, 5.5))
    b += f'<g transform="rotate(17 520 330)">' + rect(515, 330, 56, 190, "#6b4e38", 3) + "".join(line(521, 350 + i * 28, 565, 350 + i * 28, "#3a2a20", 7) for i in range(6)) + "</g>"
    r = R(262)
    b += "".join(poly([(x, y), (x + r.uniform(14, 40), y + r.uniform(-8, 8)), (x + r.uniform(0, 20), y + r.uniform(8, 22))], "#cfe0ea", op(f"{r.uniform(.35, .8):.2f}")) for x, y in ((r.uniform(120, 1450), r.uniform(720, 880)) for _ in range(60)))
    b += "".join(f'<g transform="translate({x:.0f} {y:.0f}) rotate({r.uniform(-80, 80):.0f})">' + path("M-16 0 Q0 -9 18 0 Q0 7 -16 0 Z", "#f6f0e8", e=op(.9)) + "</g>" for x, y in ((r.uniform(80, 1520), r.uniform(240, 880)) for _ in range(140)))
    b += path("M560 790 C560 760 600 756 612 772 L650 776 C668 780 664 798 646 798 L566 798 Z", "#18121a")
    b += g(rect(-60, -50, 110, 12, "#5a3a24") + line(-55, -42, -66, 0, "#5a3a24", 9) + line(40, -42, 52, 0, "#5a3a24", 9) + line(46, -48, 58, -120, "#5a3a24", 9), 1080, 820, 1.0, 1, 62)
    return b


def p_by_the_wall():
    """Sashka flat against a wall while the shadows of the crowd pour past; Belochka at his feet."""
    b = vgrad(0, 0, W, 760, "#6a4a42", "#a87a60")
    rr = R(271)
    for j in range(13):
        for i in range(-1, 12):
            b += rect(i * 150 + (j % 2) * 75, j * 58, 144, 52, rr.choice(["#000", "#fff"]), 3, op(f"{rr.uniform(.02, .09):.3f}"))
    for i, (x, s) in enumerate(((140, 1.9), (330, 2.1), (520, 1.7), (1150, 1.8), (1330, 2.2), (1520, 1.9))):
        arm = "one_up" if i % 2 else "reach"
        b += f'<g opacity=".42">' + person(x, 800 + (i % 3) * 12, s, "#1c0f14", "cap" if i % 2 else "", arm, -1 if x > 800 else 1, skin="#1c0f14", hair="", trousers="#1c0f14") + "</g>"
    b += cobbles(760, 272, "#4a3e44") + glow(800, 500, 300, "#ffe0b0", .45)
    b += sashka(790, 850, 1.55, "stand") + dog(930, 850, 1.05, -1)
    return b


def sign(x, y, w, col):
    """The fiery sign of a café-chantant: lamps and stars, no lettering."""
    out = glow(x + w / 2, y, w * .8, col, .55) + rect(x, y - 40, w, 80, "#150e16", 12) + rect(x + 6, y - 34, w - 12, 68, "none", 10, f'stroke="{col}" stroke-width="5"')
    out += "".join(circ(x + 22 + i * 30, y - 40, 7, "#ffe8b0") + circ(x + 22 + i * 30, y + 40, 7, "#ffe8b0") for i in range(int((w - 20) // 30)))
    for i in range(int((w - 40) // 56)):
        cx = x + 48 + i * 56
        pts = [(cx + (20 if k % 2 == 0 else 8) * math.sin(k * math.pi / 5), y - (20 if k % 2 == 0 else 8) * math.cos(k * math.pi / 5)) for k in range(10)]
        out += poly(pts, col)
    return out


def p_night_signs():
    b = sky("#05070d", "#151826", y=900) + house(-20, 700, 520, 520, "#1b1a28", 0, 281) + house(510, 700, 560, 430, "#201d2a", 0, 282) + house(1080, 700, 540, 540, "#191826", 0, 283)
    b += sign(120, 460, 300, "#ff6a50") + sign(1180, 420, 300, "#ffb040") + rect(650, 460, 280, 230, "#f2b250", 6) + "".join(line(x, 460, x, 690, "#2a1a14", 8) for x in (743, 836)) + glow(790, 580, 330, "#ffb050", .45)
    b += cobbles(700, 284, "#211f2c")
    for x, s, f in ((420, 1.25, 1), (580, 1.35, 1), (1000, 1.3, -1)):
        b += person(x, 870, s, "#2c2630", "papakha", "hips" if x == 580 else "down", f, boots=True) + g(path("M-4 -214 l18 30 M12 -214 l-16 30", "none", "#e08a2a", 10) + path("M-1 -208 l14 24 M9 -208 l-13 24", "none", INK, 3), x, 870, s, f)
    b += person(1260, 840, .95, "#4a4452", "cap", "down", -1) + bottle(1080, 730, .8)
    return b


def thug(x, y, s=1.0, flip=1, arm="fold", col="#3a2e30"):
    return person(x, y, s, col, "papakha", arm, flip, boots=True) + g(path("M-4 -216 l18 30 M12 -216 l-16 30", "none", "#e08a2a", 9), x, y, s, flip)


def motka(x, y, s=1.0, flip=1, arm="reach"):
    return person(x, y, s, "#4a3a30", "papakha", arm, flip, boots=True, hair="#c0562a") + g(path("M-30 -286 q-8 20 6 36", "none", "#c0562a", 10) + path("M18 -278 q18 6 8 20 l-8 2", "none", "#b0604c", 6) + path("M4 -252 q14 -8 26 2", "none", "#c0562a", 7) + path("M-4 -216 l18 30 M12 -216 l-16 30", "none", "#e08a2a", 9), x, y, s, flip)


def p_ten_men():
    b = cellar(680, ("#1f1318", "#5a3430"), True, 29) + lamp(300, 320, 1.1) + lamp(1300, 320, 1.1) + crowd_back(560, 8, 291, .75, ("#2a1c22", "#22202c"))
    b += stage(760, 940, 600) + sashka(1090, 752, 1.4, "lowered", flip=-1) + piano(1380, 752, .95) + dog(1230, 752, .8, -1)
    b += table(280, 820, 1.1, 2, 2, 292) + seated(130, 860, 1.15, "#3a2e30", "papakha") + seated(450, 850, 1.1, "#2e3440", "papakha", -1) + thug(560, 840, 1.15, 1, "hips")
    b += motka(800, 880, 1.5)
    return b + smoke(29, 10, 140, 420)


def p_violin_neck():
    """The moment after: the violin in pieces in the air, its neck raised; the man in the tall cap only staggering back."""
    b = cellar(690, ("#2a1618", "#7a4434"), True, 30) + lamp(240, 320, 1.1) + lamp(1360, 320, 1.1) + glow(820, 260, 360, "#ffd090", .5)
    b += crowd_back(600, 13, 301, 1.0)
    b += stage(790, 520, 560) + sashka(760, 782, 1.5, "neck")
    r = R(302)
    for i in range(12):
        x, y = 960 + r.uniform(-60, 220), 300 + r.uniform(-110, 190)
        b += f'<g transform="translate({x:.0f} {y:.0f}) rotate({r.uniform(0, 360):.0f})">' + poly([(-26, -8), (22, -18), (12, 14), (-14, 10)], r.choice(["#a4532a", "#c06a34", "#6b3418"])) + "</g>"
    b += path("M980 250 q70 30 110 90 M1010 200 q90 10 150 80", "none", CREAM, 4, op(.6))
    b += g(motka(0, 0, 1.2, -1, "up"), 1250, 890, 1.0, 1, 12)
    b += person(250, 900, 1.35, "#2c3552", "sailor", "one_up", 1, stripes=True) + fisher(440, 900, 1.3, 1, "#8a6034", "reach") + person(1470, 910, 1.25, "#38503f", "cap", "reach", -1)
    return b


def p_night_street():
    b = sky("#080c18", "#222a44", y=900) + stars(311, 70, 240) + house(-20, 690, 440, 480, "#252036", .08, 312) + house(1180, 690, 440, 500, "#1f1c30", .1, 313)
    b += rect(420, 200, 760, 490, "#33283a") + glow(640, 640, 240, "#ffb050", .55) + path("M570 690 L570 520 Q640 450 710 520 L710 690 Z", "#d99a48")
    b += cobbles(690, 314, "#28263a") + street_lamp(900, 800, 1.3)
    b += sashka(760, 850, 1.25, "stand")
    dark = "#0e0c16"
    for x, s, f, h in ((470, 1.3, 1, "papakha"), (1040, 1.35, -1, "cap"), (1200, 1.25, -1, "papakha")):
        b += person(x, 870, s, dark, h, "reach", f, skin="#1c1822", hair="", trousers=dark)
    b += person(1420, 860, 1.2, "#1b2440", "police", "down", -1, boots=True)
    return b


def p_bearded():
    b = cellar(690, ("#241a1c", "#7a5238"), True, 32) + lamp(1100, 330, 1.2) + lamp(1470, 360, 1.0)
    b += path("M90 690 L90 260 Q300 80 510 260 L510 690 Z", "#2a3a5a") + glow(300, 330, 380, "#cfe4ff", .35)
    for i in range(8):
        b += rect(110 + i * 14, 660 - i * 46, 380 - i * 28, 18, "#8a6a52", 3)
    b += circ(380, 250, 30, "#f6f0d8") + path("M130 270 q60 30 70 90 M150 262 q20 50 10 110", "none", "#6a8a50", 6) + "".join(circ(a, c, 9, "#f0e4e8") for a, c in ((190, 320), (204, 350), (170, 330), (160, 372)))
    b += sashka(360, 770, 1.45, "stand", beard=True)
    b += person(800, 850, 1.3, "#2c3552", "sailor", "up", -1, stripes=True) + fisher(1010, 870, 1.35, -1, "#a67c35", "reach") + woman(1180, 870, 1.2, "#8a2f4a", "scarf", -1, "clap")
    b += seated(1370, 880, 1.2, "#38503f", "cap", -1) + table(1500, 890, .9, 1, 1, 321) + table(640, 900, .8, 0, 2, 322)
    return b


def p_ocarina():
    b = cellar(700, ("#2c1b18", "#8a5636"), True, 33) + glow(800, 400, 520, "#ffca70", .55) + lamp(260, 330, 1.2) + lamp(1340, 330, 1.2) + crowd_back(630, 12, 331, .85)
    b += sashka(760, 890, 2.15, "ocarina", beard=True)
    for i, (x, y) in enumerate(((1050, 320), (1160, 250), (1240, 380), (1090, 180), (470, 260), (370, 360))):
        b += g(ell(0, 0, 18, 13, CREAM) + path("M15 0 L15 -62 q26 8 26 32", "none", CREAM, 6), x, y, 1 - i * .06)
    return b


def p_dance():
    b = cellar(640, ("#3a2018", "#b4743c"), True, 34) + lamp(160, 310, 1.2) + lamp(1440, 310, 1.2) + glow(800, 300, 520, "#ffd484", .55)
    b += king(800, 500, .55) + crowd_back(560, 14, 341, .8)
    b += sashka(1060, 770, 1.35, "ocarina", flip=-1, beard=True)
    b += dancer(420, 860, 1.4, 1) + woman(640, 870, 1.25, "#b03a56", "scarf", 1, "up") + fisher(230, 880, 1.3, 1, "#b0802e", "up") + woman(1280, 880, 1.25, "#3a6a6a", "kerchief", -1, "one_up")
    b += person(1460, 885, 1.3, "#4a3a58", "cap", "hips", -1) + dancer(840, 880, 1.2, -1, "#e4dcc4")
    r = R(342)
    b += "".join(g(ell(0, 0, 11, 8, r.choice([CREAM, GOLD])) + path("M9 0 L9 -38 q16 5 16 20", "none", CREAM, 4), r.uniform(80, 1520), r.uniform(110, 390), 1) for _ in range(18))
    return b


# ------------------------------------------------------------------ the covers
def cover(title, author, size=300):
    S = 3000
    b = vgrad(0, 0, S, S, "#141a34", "#3a2230", "#1d100c")
    b += glow(1500, 1620, 1450, "#ffb04c", .62)
    r = R(401)
    b += "".join(circ(r.uniform(0, S), r.uniform(0, 700), r.uniform(2, 6), "#fff", op(f"{r.uniform(.2, .7):.2f}")) for _ in range(90))
    # the arch of the cellar
    b += path("M330 2560 L330 1500 C330 840 860 620 1500 620 C2140 620 2670 840 2670 1500 L2670 2560", "none", "#8a5f42", 90)
    b += path("M410 2560 L410 1500 C410 900 900 700 1500 700 C2100 700 2590 900 2590 1500 L2590 2560", "none", GOLD, 14)
    b += lamp(640, 1500, 2.4, .7) + lamp(2360, 1500, 2.4, .7)
    b += g(barrel(0, 0, 1.0), 620, 2640, 2.6) + g(barrel(0, 0, 1.0), 2390, 2640, 2.6) + g(mug(0, 0, 1.0), 620, 2250, 2.4) + g(mug(0, 0, 1.0), 2390, 2250, 2.4)
    b += rect(420, 2560, 2160, 70, "#7a4a2a", 16) + ell(1500, 2570, 620, 46, "#000", op(.3))
    b += g(sashka(0, 0, 1.0, "play", wink=True), 1370, 2565, 4.4) + g(dog(0, 0, 1.0, -1), 2010, 2565, 3.0)
    f = "font-family:Lora,Georgia,serif;text-anchor:middle"
    b += f'<text x="1500" y="330" style="{f};font-size:{size}px;font-weight:700;letter-spacing:.04em" fill="{CREAM}">{title}</text>'
    b += line(1180, 420, 1820, 420, GOLD, 8) + line(1320, 450, 1680, 450, GOLD, 4)
    b += f'<text x="1500" y="2850" style="{f};font-size:112px;letter-spacing:.26em" fill="#e8c87e">{author}</text>'
    return b


PICTURES = {
    "01_street_door": p_street_door, "02_king": p_king, "03_murals": p_murals, "04_stage": p_stage, "05_port": p_port, "06_city_lights": p_city_lights,
    "07_lanes": p_lanes, "08_afternoon": p_afternoon, "09_evening_hall": p_evening_hall, "10_serenade": p_serenade, "10b_many_nations": p_many_nations,
    "11_winter_sea": p_winter_sea, "12_fishermen": p_fishermen, "13_english": p_english, "14_jig": p_jig, "15_lezginka": p_lezginka, "16_war_news": p_war_news,
    "17_called_up": p_called_up, "18_farewell": p_farewell, "19_empty_hall": p_empty_hall, "20_newspaper": p_newspaper, "21_manchuria": p_manchuria,
    "22_return": p_return, "23_freedom": p_freedom, "24_officer": p_officer, "25_dark_city": p_dark_city, "26_pogrom_street": p_pogrom_street,
    "27_by_the_wall": p_by_the_wall, "28_night_signs": p_night_signs, "29_ten_men": p_ten_men, "30_violin_neck": p_violin_neck, "31_night_street": p_night_street,
    "32_bearded": p_bearded, "33_ocarina": p_ocarina, "34_dance": p_dance,
}

if __name__ == "__main__":
    os.makedirs("art", exist_ok=True)
    for name, fn in PICTURES.items():
        open(f"art/{name}.svg", "w", encoding="utf-8").write(svg(fn()))
    open("art/cover.svg", "w", encoding="utf-8").write(svg(cover("GAMBRINUS", "ALEXANDER KUPRIN"), 3000, 3000))
    open("art/cover_ru.svg", "w", encoding="utf-8").write(svg(cover("ГАМБРИНУС", "АЛЕКСАНДР КУПРИН", 290), 3000, 3000))
    print(len(PICTURES), "pictures and 2 covers")
