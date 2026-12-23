#!/usr/bin/env python3
"""The illustrations of Twenty-six Men and a Girl: art/*.svg (1600x900) and the two covers (3000x3000). A cellar bakery lit by one great oven,
barred windows, a grey yard in the thaw. The workmen are dark figures; Tanya is the only light colour; the soldier is white, blue and gold.
Nothing improper or violent is shown. Run in this folder."""
import math, os, random

W, H = 1600, 900
INK, CREAM, GOLD, FIRE, ICE = "#0d0b12", "#efe6d2", "#c79a4a", "#ff9a45", "#cfdcec"
SKIN, HAIR, DOUGH, CRUST, WOOD = "#eec3a0", "#7a3f1f", "#e8d3a0", "#b8742f", "#5a3a24"


def R(s): return random.Random(s)
def rect(x, y, w, h, f, rx=0, e=""): return f'<rect x="{x:.0f}" y="{y:.0f}" width="{w:.0f}" height="{h:.0f}" rx="{rx}" fill="{f}" {e}/>'
def circ(x, y, r, f, e=""): return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{f}" {e}/>'
def ell(x, y, rx, ry, f, e=""): return f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{rx:.1f}" ry="{ry:.1f}" fill="{f}" {e}/>'
def path(d, f="none", s=None, w=0, e=""):
    st = f' stroke="{s}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"' if s else ""
    return f'<path d="{d}" fill="{f}"{st} {e}/>'
def poly(pts, f, e=""): return path("M" + " L".join(f"{x:.0f} {y:.0f}" for x, y in pts) + " Z", f, e=e)
def line(x1, y1, x2, y2, s, w, e=""): return path(f"M{x1:.0f} {y1:.0f} L{x2:.0f} {y2:.0f}", "none", s, w, e)
def g(inner, x=0, y=0, s=1.0, flip=1, e=""): return f'<g transform="translate({x:.0f} {y:.0f}) scale({s*flip:.3f} {s:.3f})" {e}>{inner}</g>'
def op(o): return f'opacity="{o}"'


_ids = [0]
def _id():
    _ids[0] += 1
    return f"d{_ids[0]}"


def vgrad(x, y, w, h, *cols):
    i = _id()
    st = "".join(f'<stop offset="{k / (len(cols) - 1):.2f}" stop-color="{c}"/>' for k, c in enumerate(cols))
    return f'<defs><linearGradient id="{i}" x1="0" y1="0" x2="0" y2="1">{st}</linearGradient></defs>' + rect(x, y, w, h, f"url(#{i})")


def glow(x, y, r, col=FIRE, o=0.8):
    i = _id()
    return (f'<defs><radialGradient id="{i}"><stop offset="0" stop-color="{col}" stop-opacity="{o}"/><stop offset=".45" stop-color="{col}" stop-opacity="{o*.35:.2f}"/>'
            f'<stop offset="1" stop-color="{col}" stop-opacity="0"/></radialGradient></defs>' + circ(x, y, r, f"url(#{i})"))


def svg(body, w=W, h=H, vignette=True):
    v = ""
    if vignette:
        v = (f'<defs><radialGradient id="vig" cx=".5" cy=".48" r=".74"><stop offset=".55" stop-color="#000" stop-opacity="0"/>'
             f'<stop offset="1" stop-color="#05030a" stop-opacity=".55"/></radialGradient></defs><rect width="{w}" height="{h}" fill="url(#vig)"/>')
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">{body}{v}</svg>'


def snow(seed, n=260, o=.8, w=W, h=H, k=1.0):
    r = R(seed)
    return "".join(circ(r.uniform(0, w), r.uniform(0, h), r.uniform(1.2, 4) * k, "#fff", op(f"{r.uniform(.2, o):.2f}")) for _ in range(n))


def drift(y, col, seed, amp=26, w=W, h=H):
    r = R(seed)
    xs = list(range(-100, w + 500, 300))
    ys = [y + r.uniform(-amp, amp) for _ in xs]
    d = f"M{xs[0]} {h} L{xs[0]} {ys[0]:.0f} "
    d += " ".join(f"C{xs[i]+110} {ys[i]-14:.0f} {xs[i+1]-110} {ys[i+1]-14:.0f} {xs[i+1]} {ys[i+1]:.0f}" for i in range(len(xs) - 1))
    return path(d + f" L{xs[-1]} {h} Z", col)


# ---------------------------------------------------------------- things
def pretzel(x, y, s=1.0, col=CRUST, e=""):
    d = "M-6 6 C-44 40 -66 -6 -40 -26 C-18 -42 0 -22 0 -8 C0 -22 18 -42 40 -26 C66 -6 44 40 6 6 M-14 14 L8 -6 M14 14 L-8 -6"
    return g(path(d, "none", col, 11) + path("M-44 -14 C-36 -30 -18 -32 -10 -22", "none", "#e0a95c", 4, op(.8)), x, y, s, e=e)


def bricks(x, y, w, h, col="#4a2b26", mortar="#2c1a19", seed=3, bw=74, bh=32):
    r = R(seed)
    out = rect(x, y, w, h, mortar)
    for j in range(int(h // bh) + 1):
        for i in range(-1, int(w // bw) + 1):
            a, b = x + i * bw + (j % 2) * bw / 2, y + j * bh
            x1, x2, y2 = max(a + 3, x), min(a + bw - 3, x + w), min(b + bh - 4, y + h)
            if x2 > x1 and y2 > b:
                out += rect(x1, b, x2 - x1, y2 - b, col, 3, op(f"{r.uniform(.65, 1):.2f}"))
    return out


def grille(x, y, w, h, back, col="#15101a", step=46):
    out = back
    out += "".join(line(a, y, a, y + h, col, 6) for a in range(int(x + step), int(x + w), step))
    out += "".join(line(x, b, x + w, b, col, 6) for b in range(int(y + step), int(y + h), step))
    return out + rect(x - 9, y - 9, w + 18, h + 18, "none", 0, f'stroke="{col}" stroke-width="18"')


def steam(x, y, seed, n=26, s=1.0, o=.14, col="#efe9e0"):
    r = R(seed)
    return "".join(circ(x + r.gauss(0, 44) * s + math.sin(i / 3) * 40 * s, y - i * 13 * s, r.uniform(20, 52) * s, col, op(f"{r.uniform(.03, o):.2f}")) for i in range(n))


def sack(x, y, s=1.0, col="#b9a584"):
    return g(path("M-86 0 C-106 -60 -78 -140 -46 -158 L-60 -192 C-20 -178 20 -178 60 -192 L46 -158 C78 -140 106 -60 86 0 Z", col)
             + path("M-46 -158 Q0 -146 46 -158", "none", "#6a543a", 9) + path("M-52 -110 C-66 -70 -60 -34 -50 -14", "none", "#8d7a5c", 6), x, y, s)


def table(x, y, w, s=1.0, col="#6a4328"):
    return rect(x, y, w, 30 * s, col, 6) + rect(x + 6, y + 6, w - 12, 5, "#8d5e38", 2) + "".join(rect(a, y + 28 * s, 26 * s, 150 * s, "#3d2517", 4) for a in (x + 30, x + w - 56 * s))


def peel(x1, y1, x2, y2, s=1.0):
    ang = math.degrees(math.atan2(y2 - y1, x2 - x1))
    return line(x1, y1, x2, y2, "#a87a45", 13 * s) + g(f'<g transform="rotate({ang:.1f})">' + rect(-10, -34, 112, 68, "#a87a45", 20) + "</g>", x2, y2, s)


# ---------------------------------------------------------------- people
def worker(x, y, s=1.0, col=INK, flip=1, head=0, arms="down", apron=False, rim=None):
    """One of the twenty-six, standing, facing right; head = tilt back (-) or hung (+); (x, y) is the floor under him."""
    b = rect(-36, -92, 28, 92, col, 8) + rect(8, -92, 28, 92, col, 8)
    b += path("M-46 -224 C-30 -252 28 -252 46 -224 L52 -84 L-52 -84 Z", col)
    if apron:
        b += path("M-26 -186 L26 -186 L36 -80 L-36 -80 Z", "#8c8478", e=op(.55))
    hx, hy = 6 + head * .5, -272 + abs(head) * .35
    b += circ(hx, hy, 29, col) + path(f"M{hx-27} {hy-8} C{hx-30} {hy-44} {hx+22} {hy-46} {hx+30} {hy-12} L{hx+16} {hy-18} L{hx-8} {hy-14} Z", col)
    b += circ(hx + 27, hy + 6 + head * .4, 7, col) + path(f"M{hx} {hy+16} L{hx+22} {hy+22+head*.4:.0f} L{hx+8} {hy+40} Z", col)
    d = {"down": "M30 -214 C50 -180 54 -140 48 -108", "reach": "M26 -210 L70 -164 L116 -166", "up": "M26 -214 L78 -240 L92 -300", "back": "M20 -210 C0 -170 -6 -140 -30 -120",
         "point": "M26 -214 L72 -206 L128 -222"}[arms]
    b += path(d, "none", col, 21) + (path("M-30 -214 C-50 -180 -52 -140 -48 -108", "none", col, 21) if arms != "reach" else path("M-20 -206 L30 -150 L104 -150", "none", col, 21))
    if rim:
        b += path(f"M{hx+20} {hy-20} Q{hx+36} {hy} {hx+22} {hy+22}", "none", rim, 4, op(.7)) + path("M40 -228 C52 -190 56 -140 54 -96", "none", rim, 4, op(.55))
    return g(b, x, y, s, flip)


def seated(x, y, s=1.0, col=INK, flip=1, head=0):
    """At the table, only what shows above it: shoulders, head, two forearms rolling dough; (x, y) is the table top."""
    b = path("M-56 10 C-60 -70 -40 -108 0 -112 C40 -108 62 -70 58 10 Z", col)
    hx, hy = 10 + head, -138 + abs(head) * .5
    b += circ(hx, hy, 30, col) + circ(hx + 27, hy + 7, 8, col) + path(f"M{hx-4} {hy+18} L{hx+24} {hy+24} L{hx+6} {hy+42} Z", col)
    b += path("M24 -68 L62 -26 L100 -10", "none", col, 21) + path("M-22 -62 L18 -18 L58 -6", "none", col, 21)
    return g(b + ell(88, -2, 38, 9, DOUGH), x, y, s, flip)


def tanya(x, y, s=1.0, flip=1, pose="apron", face="smile", e=""):
    """Sixteen, chestnut plait over the shoulder, blue dress, white apron; (x, y) is the floor under her."""
    pale = face in ("pale", "proud")
    sk = "#f3d9c6" if pale else SKIN
    b = ell(-18, -8, 17, 9, "#2a1a18") + ell(18, -8, 17, 9, "#2a1a18")
    b += path("M-34 -178 L34 -178 C46 -120 66 -60 70 -14 L-70 -14 C-66 -60 -46 -120 -34 -178 Z", "#6f93c4")
    b += path("M-34 -244 C-18 -260 18 -260 34 -244 L32 -172 L-32 -172 Z", "#7ea2d2") + rect(-9, -272, 18, 24, sk, 6)
    if pose == "apron":
        b += path("M-26 -176 L26 -176 L46 -134 C30 -104 -30 -104 -46 -134 Z", "#f4efe2") + "".join(pretzel(i * 24 - 24, -136 - (i % 2) * 9, .36) for i in range(3))
        b += path("M-30 -236 C-58 -200 -60 -160 -44 -138", "none", "#7ea2d2", 17) + path("M30 -236 C58 -200 60 -160 44 -138", "none", "#7ea2d2", 17) + circ(-44, -134, 10, sk) + circ(44, -134, 10, sk)
    else:
        b += path("M-28 -172 L28 -172 L38 -48 L-38 -48 Z", "#f4efe2")
        if pose == "hair":
            b += path("M-30 -236 C-82 -226 -78 -290 -38 -312", "none", "#7ea2d2", 17) + path("M30 -236 C82 -226 78 -290 38 -312", "none", "#7ea2d2", 17) + circ(-36, -312, 10, sk) + circ(36, -312, 10, sk)
        else:
            b += path("M-30 -236 C-46 -200 -48 -170 -46 -136", "none", "#7ea2d2", 17) + path("M30 -236 C46 -200 48 -170 46 -136", "none", "#7ea2d2", 17) + circ(-46, -132, 10, sk) + circ(46, -132, 10, sk)
    b += circ(0, -298, 37, HAIR) + ell(2, -290, 29, 33, sk)
    b += path("M-34 -300 C-30 -346 34 -346 36 -298 C22 -316 6 -322 0 -324 C-8 -312 -22 -306 -34 -300 Z", HAIR)
    for i in range(9):   # the plait over her shoulder
        b += ell(-28 + i * 1.6 + (i % 2) * 6, -268 + i * 17, 13 - i * .6, 13, HAIR if i % 2 else "#8f4c27")
    b += circ(-12, -110, 7, "#c8443a")
    if face == "proud":
        b += path("M-16 -294 L-6 -295 M10 -295 L20 -294", "none", "#33518c", 5) + path("M-6 -273 L12 -273", "none", "#9a4a40", 3.5)
    elif face == "pale":
        b += circ(-9, -293, 4.5, "#33518c") + circ(14, -293, 4.5, "#33518c") + path("M-4 -270 Q4 -275 12 -270", "none", "#9a5a50", 3)
    else:
        b += circ(-9, -293, 4, "#33518c") + circ(14, -293, 4, "#33518c") + path("M-8 -277 Q3 -264 15 -277", "none", "#a8443a", 4) + circ(-17, -280, 6, "#e8927c", op(.45)) + circ(21, -280, 6, "#e8927c", op(.45))
    return g(b, x, y, s, flip, e)


def soldier(x, y, s=1.0, flip=1, pose="stand", laugh=False):
    """The new bun baker: starched white cap, fair twirled moustache, flowered blue waistcoat with red buttons, gold chain, clean apron, bright boots."""
    sit_ = pose in ("sit", "laugh")
    drop = 62 if sit_ else 0
    if sit_:
        legs = path(f"M-24 {-96} L56 -104 L62 -10", "none", "#33323e", 36) + path("M10 -96 L96 -102 L106 -10", "none", "#3c3b48", 36)
        legs += path("M50 -14 L100 -8", "none", "#0c0a0e", 22) + path("M96 -14 L148 -8", "none", "#0c0a0e", 22) + line(70, -16, 90, -13, "#fff", 4, op(.6))
    else:
        legs = rect(-38, -108, 32, 100, "#33323e", 8) + rect(8, -108, 32, 100, "#3c3b48", 8)
        legs += path("M-40 -40 L-6 -40 L-4 0 L-56 0 Z", "#0c0a0e") + path("M8 -40 L40 -40 L60 0 L6 0 Z", "#0c0a0e") + line(14, -30, 16, -8, "#fff", 4, op(.55))
    b = path("M-50 -236 C-32 -262 32 -262 50 -236 L44 -112 L-44 -112 Z", "#f3efe6")
    b += path("M-46 -236 C-34 -250 -22 -254 -14 -254 L0 -206 L14 -254 C24 -254 36 -248 46 -236 L42 -130 L-42 -130 Z", "#2d5fae")
    b += "".join(circ(a, c, 5, "#f0c05a") + circ(a + 9, c + 7, 3, "#f4f0e8") for a, c in ((-30, -214), (-20, -178), (-32, -150), (24, -218), (28, -150), (18, -190)))
    b += "".join(circ(0, -196 + i * 20, 5, "#d8362c") for i in range(4)) + path("M2 -176 C14 -156 28 -158 38 -170", "none", "#ffcf4a", 4.5)
    b += path("M-40 -136 L40 -136 L52 -52 L-52 -52 Z", "#fbf8f0") + rect(-44, -142, 88, 11, "#e4ded0", 3)
    b += rect(-11, -270, 22, 22, SKIN, 5) + ell(0, -292, 30, 33, SKIN) + circ(-13, -276, 8, "#e48a74", op(.5)) + circ(17, -276, 8, "#e48a74", op(.5))
    b += path("M-31 -292 C-36 -322 34 -328 31 -292 C20 -312 -18 -312 -31 -292 Z", "#d9a94e")
    b += path("M-34 -312 L-30 -354 C-14 -368 24 -366 36 -350 L34 -312 Z", "#fdfbf6") + rect(-35, -318, 70, 11, "#d9d4c8", 4)
    b += circ(-9, -297, 4, "#3a6aa8") + circ(13, -297, 4, "#3a6aa8")
    if laugh:
        b += path("M-11 -276 Q2 -250 17 -276 Z", "#6a2420") + rect(-8, -276, 21, 6, "#f0d98a", 2)
    b += path("M2 -281 C-8 -270 -28 -270 -34 -288 M2 -281 C12 -270 32 -270 38 -288", "none", "#d9a94e", 7)
    arm = lambda d: path(d, "none", "#f3efe6", 22)
    if pose == "arm":
        b += arm("M-42 -230 C-60 -200 -58 -160 -40 -132") + arm("M42 -230 L92 -196") + path("M92 -196 L112 -272", "none", SKIN, 22) + circ(113, -280, 17, SKIN) + path("M90 -198 L104 -246", "none", "#d9a94e", 4, op(.8))
    elif pose == "laugh":
        b += arm("M-42 -230 L-58 -170 L-6 -112") + arm("M42 -230 L74 -170 L52 -116") + circ(-2, -110, 13, SKIN) + circ(52, -112, 13, SKIN)
    elif pose == "back":
        b += arm("M-42 -230 L-84 -206 L-96 -262") + arm("M42 -230 L84 -196 L108 -236") + circ(-98, -268, 13, SKIN) + circ(112, -242, 13, SKIN)
    else:
        b += arm("M-42 -230 C-64 -196 -60 -170 -36 -140") + arm("M42 -230 C64 -196 60 -170 36 -140")
    return g(legs + g(b, 0, drop), x, y, s, flip)


def baker(x, y, s=1.0, flip=1, col="#241a1c", head=0, arms="reach"):
    b = worker(0, 0, 1.0, col, 1, head, arms, rim=FIRE)
    b += path("M-24 -190 L28 -190 L38 -80 L-34 -80 Z", "#cfc6b4", e=op(.9)) + path("M-20 -296 C-10 -310 24 -310 36 -290 L34 -278 L-22 -280 Z", "#b9482f")
    b += path("M8 -256 C20 -248 34 -252 36 -262 C42 -236 26 -224 12 -232 Z", "#3a2a24")
    return g(b, x, y, s, flip)


def lady(x, y, s=1.0, flip=1, coat="#6a2f4a", trim="#d8cdbb"):
    b = path("M-30 -206 C-14 -224 16 -224 30 -206 L34 -130 C52 -90 66 -40 70 0 L-62 0 C-54 -50 -38 -100 -30 -130 Z", coat) + path("M-62 -4 L70 -4", "none", trim, 16) + rect(-26, -216, 52, 18, trim, 8)
    b += circ(0, -244, 25, SKIN) + path("M-27 -244 C-34 -282 28 -286 28 -252 C12 -266 -10 -262 -14 -240 Z", "#4a2c1c") + ell(2, -270, 36, 13, coat) + ell(2, -280, 22, 14, coat) + circ(20, -286, 8, "#e0b04a")
    b += circ(10, -244, 3, "#2a1a1a") + path("M24 -196 C44 -170 48 -150 38 -128", "none", coat, 16) + ell(34, -120, 24, 17, trim)
    return g(b, x, y, s, flip)


# ---------------------------------------------------------------- places
def cellar(floor_y=690, wall="#3a2723", dark="#1b1113"):
    """The low stone workshop: sooty vault, stained wall, flour-dusted floor."""
    r = R(11)
    out = vgrad(0, 0, W, floor_y, dark, wall)
    out += "".join(ell(r.uniform(0, W), r.uniform(140, floor_y - 40), r.uniform(30, 120), r.uniform(18, 70), r.choice(["#000", "#26301f", "#000"]), op(f"{r.uniform(.07, .17):.2f}")) for _ in range(34))
    out += vgrad(0, floor_y, W, H - floor_y, "#35231c", "#150d0c")
    out += "".join(line(0, floor_y + i * i * 9 + i * 18, W, floor_y + i * i * 9 + i * 18, "#000", 3, op(.3)) for i in range(1, 6))
    out += path("M0 0 L1600 0 L1600 170 C1300 60 1050 40 800 40 C550 40 300 60 0 170 Z", "#0e0a0d")
    web = lambda x, y, k: "".join(path(f"M{x} {y} q{k*a} {20+a*.2} {k*(150-a)} {a}", "none", "#cfc6bd", 1.5, op(.2)) for a in (10, 50, 95, 140))
    return out + web(10, 165, 1) + web(1590, 165, -1)


def oven(x, y, s=1.0, fire=1.0):
    """The monster's head: a brick dome risen from under the floor, jaws full of fire, two black vents for eyes. (x, y) = floor under its middle."""
    out = glow(x, y - 170 * s, 640 * s, FIRE, .55 * fire)
    b = path("M-330 0 L-330 -240 C-320 -440 -170 -520 0 -520 C170 -520 320 -440 330 -240 L330 0 Z", "#6a362a")
    r = R(7)
    for j in range(15):
        for i in range(-6, 6):
            a, c = i * 62 + (j % 2) * 31, -28 - j * 33
            if (a + 28) ** 2 / 320 ** 2 + (c + 200) ** 2 / 315 ** 2 < .93 or c > -200 and abs(a + 28) < 290:
                b += rect(a, c, 56, 26, r.choice(["#7d4130", "#5c2e24", "#74392a"]), 4, op(.8))
    b += path("M-170 -40 L-170 -170 C-150 -290 150 -290 170 -170 L170 -40 Z", "#1c0806")
    b += path("M-148 -46 L-148 -164 C-128 -262 128 -262 148 -164 L148 -46 Z", "#d94e1c", e=op(fire))
    b += path("M-136 -46 Q-130 -170 -86 -112 Q-60 -240 -18 -140 Q12 -230 44 -128 Q92 -200 98 -104 Q134 -140 136 -46 Z", "#ffab3d", e=op(fire))
    b += path("M-80 -46 Q-66 -130 -30 -82 Q0 -170 30 -80 Q70 -120 78 -46 Z", "#ffe08a", e=op(fire))
    b += "".join(path(f"M{k*150-40} -372 Q{k*150} -420 {k*150+40} -372 Q{k*150} -348 {k*150-40} -372 Z", "#0a0507") + path(f"M{k*150-62} -398 L{k*150+52*(1 if k<0 else -1)} -{414 if True else 0}", "none", "#3a1a14", 17) for k in (-1, 1))
    b += rect(-215, -42, 430, 30, "#3a2420", 6)
    return out + g(b, x, y, s)


def cauldron(x, y, s=1.0):
    b = path("M-110 -130 L110 -130 C116 -40 70 0 0 0 C-70 0 -116 -40 -110 -130 Z", "#211d24") + ell(0, -130, 110, 24, "#403a46") + ell(0, -130, 90, 16, "#c9bfae")
    b += "".join(ell(i * 38, -131 + (i % 2) * 5, 17, 7, "none", f'stroke="{DOUGH}" stroke-width="6"') for i in (-1, 0, 1))
    return g(b, x, y, s) + steam(x, y - 140 * s, 12, 28, s, .2)


def steps_door(x, y, s=1.0, open_=True, light="#d9dcd2", w=250, cloud=False):
    """The door from the passage, four steps above the floor; (x, y) = floor under the middle of the lowest step."""
    b = rect(-w / 2 - 20, -570, w + 40, 410, "#120b0b", 6)
    if open_:
        b += vgrad(-w / 2, -550, w, 390, light, "#9a9a90")
        b += path(f"M{w/2} -550 L{w/2+92} -576 L{w/2+92} -140 L{w/2} -160 Z", WOOD) + "".join(line(w / 2 + i, -554 - i * .27, w / 2 + i, -158 + i * .2, "#2a1a10", 4) for i in (30, 62))
    else:
        b += rect(-w / 2, -550, w, 390, WOOD) + "".join(line(a, -550, a, -160, "#2a1a10", 5) for a in range(int(-w / 2 + 50), int(w / 2), 50))
    for i in range(4):
        wd = w + 70 + (3 - i) * 62
        b += rect(-wd / 2, -160 + i * 40, wd, 40, "#5a463c") + rect(-wd / 2, -160 + i * 40, wd, 8, "#8a7262")
    return g(b, x, y, s)


def yard(snow_roofs=True, sky=("#7c8590", "#b4b9bb"), ground="#4a423c"):
    """The courtyard in the thaw: the big three-storey house, snow still on the roofs, mud and puddles."""
    out = vgrad(0, 0, W, 620, *sky)
    def house(x, w, top, col, seed):
        r = R(seed)
        o = rect(x, top, w, 640 - top, col)
        o += path(f"M{x-24} {top} L{x+40} {top-64} L{x+w-40} {top-64} L{x+w+24} {top} Z", "#454048")
        if snow_roofs:
            o += path(f"M{x-24} {top} L{x+40} {top-64} L{x+w-40} {top-64} L{x+w+24} {top} C{x+w*.8} {top-28} {x+w*.6} {top+8} {x+w*.4} {top-20} C{x+w*.25} {top-38} {x+w*.12} {top+4} {x-24} {top} Z", "#d6d6d0")
        for a in range(int(x + 34), int(x + w - 60), 108):
            for c in range(int(top + 34), 520, 128):
                o += rect(a - 5, c - 5, 62, 88, "#cfc6b4", 3, op(.5)) + rect(a, c, 52, 78, r.choice(["#262c38", "#2f3642", "#262c38"]), 2) + line(a + 26, c, a + 26, c + 78, "#8a8478", 4) + line(a, c + 30, a + 52, c + 30, "#8a8478", 4)
        return o
    out += house(-30, 430, 170, "#8a6a5a", 31) + house(400, 680, 110, "#7a6e66", 32) + house(1180, 450, 210, "#82655a", 33)
    out += vgrad(0, 610, W, 290, "#6a625a", ground)
    r = R(34)
    out += "".join(ell(r.uniform(0, W), r.uniform(650, 890), r.uniform(40, 150), r.uniform(8, 24), "#99a2a8", op(.65)) for _ in range(17))
    out += "".join(ell(r.uniform(0, W), r.uniform(625, 880), r.uniform(30, 90), r.uniform(8, 18), "#cfd0ca", op(.55)) for _ in range(9))
    return out


def rain(seed=41, n=420, o=.45):
    r = R(seed)
    out = ""
    for _ in range(n):
        x, y = r.uniform(0, W), r.uniform(0, H)
        out += line(x, y, x - 8, y + 30, "#e4eaf0", 2, op(f"{r.uniform(.15, o):.2f}"))
    return out + "".join(ell(r.uniform(0, W), r.uniform(660, 890), r.uniform(8, 22), 4, "none", f'stroke="#dfe6ee" stroke-width="2" opacity=".5"') for _ in range(36))


def flour(seed, n=130, o=.45):
    r = R(seed)
    return "".join(circ(r.uniform(0, W), r.uniform(120, H), r.uniform(1, 3), "#efe3cc", op(f"{r.uniform(.1, o):.2f}")) for _ in range(n))


# ---------------------------------------------------------------- the pictures
def p01_cellar_window():
    out = vgrad(0, 0, W, H, "#262c42", "#4a4a58")
    out += bricks(180, 0, 1240, 650, "#6a4a42", "#3a2a2a", 51)
    for fx in (270, 560, 850, 1140):
        for fy, lit in ((60, 0), (310, 1)):
            glass = "#d9a862" if (lit and fx in (560, 1140)) else "#222a3e"
            out += rect(fx - 10, fy - 10, 190, 200, "#b5aa98", 4) + rect(fx, fy, 170, 180, glass) + line(fx + 85, fy, fx + 85, fy + 180, "#4a3a34", 8) + line(fx, fy + 70, fx + 170, fy + 70, "#4a3a34", 8)
            out += rect(fx - 22, fy + 188, 214, 18, "#d6d6d0", 6, op(.85))
    # the pit before the cellar window, lined with brick green with damp
    out += rect(0, 620, W, 280, "#5a5a62") + drift(628, "#cfd4dc", 52, 8) + rect(390, 560, 820, 340, "#101014")
    out += bricks(400, 580, 800, 320, "#43563a", "#1f2a1e", 53)
    glass = rect(540, 610, 520, 230, "#2a1612") + glow(800, 760, 300, FIRE, .95)
    glass += seated(640, 840, .85, "#140c0e") + seated(800, 840, .8, "#140c0e", -1) + seated(960, 840, .85, "#140c0e", -1)
    out += grille(540, 610, 520, 230, glass)
    out += rect(380, 556, 840, 28, "#8a8680", 6) + rect(380, 548, 840, 14, "#e0e2e4", 7) + "".join(ell(x, 862, 46, 18, "#c4cad2", op(.6)) for x in (450, 1150, 700))
    return out + snow(54, 200, .8)


def p02_oven():
    out = cellar() + oven(800, 760, 1.18) + cauldron(1320, 800, 1.15)
    out += baker(330, 830, 1.55) + peel(430, 590, 690, 650, 1.1)
    out += "".join(rect(1450 + (i % 2) * 18, 840 - i * 34, 130, 30, "#6b4428", 14) for i in range(5))
    return out + flour(2)


def p03_table():
    out = cellar() + glow(1500, 520, 620, FIRE, .75)
    out += grille(690, 200, 220, 150, rect(690, 200, 220, 150, "#6a7060"))
    for i, x in enumerate((190, 450, 710, 970, 1230)):
        out += seated(x + 60, 560, 1.05, "#140e12", 1, (i % 3) * 5)
    out += poly([(150, 548), (1450, 548), (1560, 700), (40, 700)], "#7a4e2e") + poly([(190, 560), (1410, 560), (1500, 680), (100, 680)], "#8d6039")
    r = R(61)
    for i in range(9):
        out += pretzel(200 + i * 150 + r.uniform(-20, 20), 628 + r.uniform(-28, 30), .8, DOUGH)
    out += "".join(ell(300 + i * 270, 576, 90, 9, DOUGH) for i in range(5))
    for i, x in enumerate((130, 420, 710, 1000, 1290)):
        out += seated(x + 40, 790 + (i % 2) * 8, 1.4, "#08060a", 1 if i % 2 == 0 else -1, 6)
    return out + rect(40, 780, 1520, 34, "#3d2517", 8) + flour(3)


def p04_song():
    i = _id()
    out = cellar() + oven(1380, 780, .72)
    out += glow(640, 240, 460, "#ffe6a0", .75) + circ(640, 190, 62, "#fff2c4")
    out += (f'<defs><linearGradient id="{i}" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stop-color="#e8c47a" stop-opacity=".05"/><stop offset="1" stop-color="#ffe9b0" stop-opacity=".85"/></linearGradient></defs>'
            + path("M300 640 C520 520 820 500 720 400 C660 330 590 320 622 262 L660 262 C660 310 780 330 860 400 C990 510 780 600 760 660 Z", f"url(#{i})"))
    out += man_far(645, 360, .45)
    for k, (x, y, s) in enumerate(((120, 820, 1.2), (300, 850, 1.45), (530, 880, 1.35), (790, 860, 1.5), (1010, 880, 1.3), (210, 960, 1.6), (680, 980, 1.7))):
        out += worker(x, y, s, "#150e12" if k < 5 else "#08060a", 1 if x < 640 else -1, -18, "down", rim="#ff9a45")
    return out


def man_far(x, y, s):
    return g(circ(0, -150, 22, "#4a2c22") + path("M-26 -124 L26 -124 L34 -50 L12 -50 L26 0 L6 0 L-4 -46 L-18 0 L-38 0 L-22 -60 Z", "#4a2c22"), x, y, s)


def p05_little_window():
    out = vgrad(0, 0, W, H, "#1b1113", "#3a2620")
    out += rect(330, 40, 940, 860, "#150d0b", 8) + rect(360, 70, 880, 830, WOOD) + "".join(line(x, 70, x, 900, "#2f1d12", 9) for x in range(470, 1240, 146))
    out += rect(360, 760, 880, 40, "#2a1a14") + rect(360, 150, 880, 36, "#2a1a14") + circ(1160, 640, 22, GOLD)
    glass = vgrad(560, 220, 480, 440, "#b9cbd8", "#e6dcc6")
    face = tanya(800, 1180, 2.35)
    i = _id()
    out += glass + f'<defs><clipPath id="{i}"><rect x="560" y="220" width="480" height="440"/></clipPath></defs><g clip-path="url(#{i})">{face}</g>'
    out += ell(822, 512, 15, 9, "#d99a7c") + path("M580 240 L690 240 L580 380 Z", "#fff", e=op(.22)) + path("M1030 420 L1030 520 L930 650 L870 650 Z", "#fff", e=op(.14))
    out += rect(545, 205, 510, 470, "none", 6, 'stroke="#3a2416" stroke-width="34"') + rect(520, 676, 560, 26, "#7a5236", 5)
    out += glow(200, 800, 560, FIRE, .45) + worker(150, 1010, 1.9, "#0a0709", 1, -14, rim=FIRE) + worker(1460, 1030, 1.8, "#0a0709", -1, -14)
    return out + flour(5, 80, .35)


def p06_doorway():
    out = cellar() + glow(800, 320, 480, "#e8e6d4", .5) + steps_door(800, 760, 1.0)
    out += tanya(800, 600, 1.12)
    out += worker(300, 840, 1.3, "#140e12", 1, -20, "reach", True, FIRE) + worker(490, 800, 1.05, "#1c1317", 1, -22) + worker(1130, 805, 1.1, "#1c1317", -1, -22)
    out += worker(1300, 850, 1.35, "#140e12", -1, -20, "down", True) + baker(110, 880, 1.45, 1, head=-16) + peel(210, 640, 500, 520, .9)
    out += "".join(pretzel(515 + i * 44, 505 - (i % 2) * 18, .55) for i in range(3))
    return out + flour(6, 80)


def p07_stairs():
    out = yard(sky=("#9fb0c2", "#e0d8c8"))
    out += poly([(650, 800), (1220, 322), (1340, 322), (1340, 800)], "#4a3224") + "".join(line(x, 800 - (x - 650) * .82 if x < 1220 else 340, x, 800, "#2f1f16", 6) for x in range(760, 1340, 74))
    for i in range(10):
        out += rect(640 + i * 60, 770 - i * 50, 130 if i < 9 else 190, 24, "#8a5e3a", 4) + rect(640 + i * 60, 770 - i * 50, 130 if i < 9 else 190, 6, "#b58a5c", 3)
    out += rect(1210, 100, 120, 222, "#2a1a14", 6) + rect(1198, 90, 144, 16, "#cfc6b4", 4)
    out += tanya(905, 572, .92, 1, "free")
    out += "".join(rect(920 + (i % 2) * 10, 406 + i * 17, 92, 15, "#8a5c36", 8) + ell(920 + (i % 2) * 10 + 92, 413 + i * 17, 6, 8, "#d8b888") for i in range(5)) + line(962, 400, 966, 492, "#d8c8a0", 5)
    out += worker(380, 850, 1.1, "#241a1c", 1, -16, "point", True) + worker(230, 860, 1.05, "#1a1216", 1, -18, "down")
    return out + "".join(rect(1380 + (i % 3) * 60, 790 - (i // 3) * 40, 56, 36, "#8a5c36", 16) for i in range(8))


def p08_shirt():
    out = cellar() + oven(1460, 780, .62) + steps_door(1050, 760, .9)
    out += tanya(1010, 662, 1.18, 1, "free", "proud")
    out += worker(480, 840, 1.5, "#1a1216", 1, -6, "reach", False, FIRE)
    out += path("M640 560 L700 540 L740 570 L780 540 L850 566 L820 620 L790 604 L800 760 L760 736 L735 770 L700 740 L670 762 L690 606 L660 622 Z", "#b9ae98")
    out += ell(722, 665, 18, 26, "#3a2620") + rect(748, 700, 30, 26, "#8d7a5c", 3) + circ(742, 590, 5, "#5a4a3a") + circ(744, 620, 5, "#5a4a3a")
    out += worker(190, 870, 1.35, "#0c0809", 1, 0) + worker(1420, 870, 1.3, "#0c0809", -1, 0)
    return out + flour(8, 80)


def p09_bun_bakery():
    out = vgrad(0, 0, 780, 700, "#f1e2be", "#dcc490") + vgrad(0, 700, 780, 200, "#a8845a", "#7a5c3e")
    out += grille(90, 110, 220, 240, vgrad(90, 110, 220, 240, "#bfe0f0", "#eaf4f4"), "#8a6a4a", 110) + grille(420, 110, 220, 240, vgrad(420, 110, 220, 240, "#bfe0f0", "#eaf4f4"), "#8a6a4a", 110)
    def white(x, y, s, flip, arms):
        return worker(x, y, s, "#f6f2e8", flip, 0, arms) + g(circ(8, -274, 26, SKIN) + path("M-22 -292 L-18 -330 C0 -342 26 -340 36 -324 L36 -290 Z", "#fff") + circ(20, -278, 3.5, "#2a1a1a") + path("M16 -262 Q24 -256 32 -264", "none", "#8a4a3a", 3), x, y, s, flip)
    out += white(190, 780, 1.15, 1, "reach") + white(600, 790, 1.18, -1, "reach")
    out += table(220, 630, 360) + "".join(ell(260 + i * 66, 620, 33, 24, "#d28c3c") + path(f"M{242+i*66} 612 Q{260+i*66} 596 {278+i*66} 612", "none", "#f0c070", 6) for i in range(5))
    out += cellar_half() + rect(762, 0, 40, 900, "#2a1c18") + bricks(766, 0, 32, 900, "#5a3a30", "#2a1c18", 91, 40, 28)
    return out


def cellar_half():
    out = vgrad(800, 0, 800, 700, "#150e10", "#3a2723") + vgrad(800, 700, 800, 200, "#2a1b16", "#120b0a") + glow(1540, 560, 420, FIRE, .8)
    out += grille(1060, 120, 180, 110, rect(1060, 120, 180, 110, "#4a5242"), "#0c080c", 30)
    out += seated(950, 660, 1.1, "#0e090c", 1, 14) + seated(1180, 650, 1.0, "#160e12", 1, 18) + seated(1450, 665, 1.12, "#0e090c", -1, 14)
    out += table(850, 664, 700, col="#4a2e1c") + "".join(pretzel(900 + i * 130, 652, .5, DOUGH) for i in range(5))
    return out + "".join(circ(880 + i * 23 % 700, 150 + (i * 137) % 640, 2, "#efe3cc", op(.35)) for i in range(60))


def p10_soldier_door():
    out = cellar() + glow(800, 320, 520, "#dfe9f2", .5) + steps_door(800, 760, 1.05, True, "#e6eef6", 300)
    out += soldier(800, 592, 1.17)
    out += steam(720, 640, 101, 18, 1.3, .3) + steam(900, 660, 102, 16, 1.2, .26) + steam(800, 700, 103, 10, 1.7, .22)
    out += worker(240, 850, 1.35, "#140e12", 1, -20, "down", True, FIRE) + worker(420, 880, 1.2, "#0c0809", 1, -18) + worker(1220, 870, 1.25, "#0c0809", -1, -18) + worker(1400, 850, 1.4, "#140e12", -1, -20)
    return out + flour(10, 60)


def p11_flour_sack():
    out = cellar() + oven(1420, 780, .7) + glow(760, 520, 380, "#f0d8a8", .3)
    out += sack(720, 800, 1.55) + sack(920, 810, 1.0, "#a08c6c") + soldier(730, 740, 1.4, 1, "arm")
    out += worker(180, 850, 1.3, "#140e12", 1, -8, "down", True) + worker(370, 880, 1.2, "#0c0809", 1, -6, "back") + seated(1120, 760, 1.4, "#160f13", -1)
    out += table(1000, 760, 300) + worker(1300, 890, 1.3, "#0c0809", -1, -8, rim=FIRE)
    return out + flour(11, 90)


def p12_embroideresses():
    out = yard(sky=("#8d9cb4", "#d2d2d0"), ground="#9aa0a8")
    out += drift(660, "#d9dde4", 121, 10) + grille(1230, 760, 240, 110, rect(1230, 760, 240, 110, "#2a1612") + glow(1350, 830, 120, FIRE, .8), "#15101a", 34)
    out += seated(1300, 880, .55, "#100a0c") + seated(1400, 882, .55, "#100a0c", -1)
    out += lady(530, 812, 1.2, 1) + soldier(740, 815, 1.22) + lady(960, 818, 1.18, -1, "#2f5a56") + lady(240, 790, .95, 1, "#4a4a7a")
    return out + snow(122, 220, .85)


def p13_soldier_laughs():
    out = cellar() + oven(220, 780, .75)
    out += rect(640, 702, 420, 30, "#6a4328", 6) + rect(660, 728, 26, 110, "#3d2517") + rect(1010, 728, 26, 110, "#3d2517")
    out += soldier(820, 800, 1.5, 1, "laugh", True)
    out += worker(1230, 860, 1.35, "#150f13", -1, 24, "down", True) + worker(1420, 890, 1.3, "#0c0809", -1, 20) + baker(400, 850, 1.45, 1, head=10) + peel(500, 640, 270, 580, .9)
    for x, y in ((650, 270), (1010, 230), (1040, 330)):
        out += path(f"M{x} {y} l26 -20 M{x+8} {y+26} l34 -6 M{x-16} {y-16} l8 -30", "none", CREAM, 6, op(.5))
    return out + flour(13, 70)


def p14_peel():
    out = cellar() + oven(300, 780, .85)
    out += baker(560, 850, 1.65, 1, "#1c1316", -8, "up") + peel(590, 500, 940, 250, 1.35)
    out += soldier(1100, 850, 1.38, -1, "back")
    out += worker(1390, 870, 1.25, "#0c0809", -1, -10) + seated(1470, 700, 1.0, "#160f13", -1)
    out += "".join(pretzel(640 + i * 74, 862 - (i % 3) * 14, .55) for i in range(5))
    return out + flour(14, 110)


def p15_argument():
    out = cellar() + glow(800, 600, 600, FIRE, .55)
    for x, y, s, f, a in ((330, 700, 1.7, 1, "up"), (1260, 700, 1.75, -1, "point"), (800, 640, 1.45, 1, "up")):     # shadows thrown up the wall
        out += g(worker(0, 0, 1.0, "#12090a", f, -6, a), x, y, s, 1, op(.45))
    out += worker(330, 800, 1.2, "#1c1317", 1, -6, "point", rim=FIRE) + worker(620, 790, 1.15, "#1c1317", 1, -10, "up", True) + worker(980, 790, 1.18, "#1c1317", -1, 0, "point", rim=FIRE)
    out += worker(1230, 805, 1.2, "#1c1317", -1, -8, "up", True)
    out += table(420, 700, 760) + "".join(pretzel(480 + i * 105, 686, .55, DOUGH) for i in range(7))
    out += worker(150, 960, 1.55, "#08060a", 1, -4, "point") + worker(810, 1010, 1.5, "#08060a", -1, -12, "down") + worker(1450, 970, 1.55, "#08060a", -1, -4, "up")
    return out + flour(15)


def p16_waiting():
    out = cellar(wall="#33262a")
    glass = vgrad(690, 190, 220, 200, "#9fb2c6", "#d8d4c8")
    out += rect(640, 130, 320, 560, "#150d0b", 6) + rect(664, 154, 272, 536, WOOD) + grille(715, 200, 170, 150, glass, "#2a1a10", 85)
    out += glow(800, 280, 330, "#dce8f4", .4) + oven(180, 780, .72) + oven_glow()
    out += baker(400, 850, 1.4, 1, head=-20) + peel(500, 660, 250, 630, .9)
    for x, f in ((590, 1), (1010, -1), (1200, -1)):
        out += seated(x, 700, 1.15, "#130c10", f, -12)
    out += table(500, 700, 820) + "".join(pretzel(560 + i * 118, 686, .55, DOUGH) for i in range(7))
    out += worker(1440, 870, 1.35, "#0c0809", -1, -20, "down", True)
    return out + flour(16, 80)


def oven_glow():
    return glow(180, 640, 420, FIRE, .35)


def p17_silence():
    out = cellar(wall="#2e2224") + steps_door(800, 760, 1.0, True, "#b9c2c8", 260)
    out += glow(800, 540, 300, "#cdd8e6", .45) + tanya(800, 790, 1.3, 1, "free", "pale")
    for x, y, s, f in ((150, 860, 1.35, 1), (320, 830, 1.3, 1), (480, 800, 1.2, 1), (1120, 800, 1.2, -1), (1280, 830, 1.3, -1), (1450, 860, 1.35, -1)):
        out += worker(x, y, s, "#0b0709", f, 4, "down", rim="#5a4038")
    out += baker(580, 880, 1.5, 1, "#140d0f", 2, "down")
    return out + worker(60, 960, 1.5, "#050406", 1) + worker(1560, 960, 1.5, "#050406", -1)


def p18_cracks():
    r = R(181)
    out = rect(0, 0, W, H, "#1a110d")
    x = 0
    slits = []
    while x < W:
        w = r.uniform(130, 190)
        out += rect(x, 0, w - 6, H, r.choice(["#2f1e13", "#37241a", "#291a11"])) + "".join(path(f"M{x+r.uniform(15,w-25):.0f} {r.uniform(0,700):.0f} q8 60 -2 {r.uniform(100,260):.0f}", "none", "#150c07", 4, op(.7)) for _ in range(4))
        x += w
        slits.append(x - 6)
    for s in slits[:-1]:
        w = r.uniform(9, 22)
        out += vgrad(s, 0, w, H, "#c9d0d6", "#8a8880") + glow(s + w / 2, 430, 130, "#cfdae4", .28)
    out += rect(0, 190, W, 54, "#20140d") + "".join(circ(a, 217, 8, "#6a6460") for a in range(80, 1600, 168))
    for k, (x, y, s) in enumerate(((190, 960, 2.1), (520, 1030, 2.2), (1100, 1040, 2.25), (1420, 970, 2.1), (810, 1110, 2.2), (350, 820, 1.4), (1280, 810, 1.4))):
        out = out + worker(x, y, s, "#070405", 1 if x < 800 else -1, 8, "down", rim="#b9c4cc")
    return out


def p19_rain():
    out = yard(sky=("#69737f", "#a6acaf"))
    out += rect(1180, 460, 220, 230, "#4a3a34") + path("M1160 462 L1290 400 L1420 462 Z", "#4a444c") + path("M1160 462 L1290 400 L1420 462 C1340 446 1250 470 1160 462 Z", "#cfd0ca")
    out += rect(1232, 500, 116, 190, "#0e0a0a") + path("M1348 500 L1400 516 L1400 704 L1348 690 Z", WOOD)
    out += soldier(760, 810, 1.15, -1) + ell(760, 816, 110, 14, "#2a2624", op(.45))
    out += "".join(ell(1170 - i * 62, 730 + i * 15, 16, 6, "#2a2420", op(.6)) for i in range(6))
    return out + rain()


def ring(far=True):
    out = ""
    for x, y, s, f, a in ((330, 640, .85, 1, "point"), (500, 600, .78, 1, "up"), (680, 585, .74, 1, "down"), (930, 585, .74, -1, "up"), (1100, 605, .8, -1, "point"), (1280, 645, .88, -1, "up")):
        out += worker(x, y, s, "#241d20", f, 4, a)
    return out


def p20_ring():
    out = yard(sky=("#626b78", "#98a0a6")) + ring() + ell(800, 790, 110, 18, "#2a2422", op(.5))
    out += tanya(800, 788, 1.05, 1, "free", "pale")
    out += worker(190, 830, 1.2, "#140f12", 1, 4, "point") + worker(1420, 830, 1.2, "#140f12", -1, 4, "up") + worker(390, 960, 1.45, "#09070a", 1, 2, "up") + worker(1200, 965, 1.45, "#09070a", -1, 2, "point")
    out += worker(70, 1000, 1.5, "#09070a", 1, 0) + worker(1545, 1000, 1.5, "#09070a", -1, 0)
    return out + rain(201, 380)


def p21_walks_away():
    out = yard(sky=("#6a737e", "#b9bec0")) + glow(800, 520, 360, "#e8eef4", .45)
    out += worker(420, 690, .92, "#2a2226", -1, 20) + worker(560, 650, .82, "#2a2226", -1, 22) + worker(1040, 650, .82, "#2a2226", 1, 22) + worker(1190, 690, .92, "#2a2226", 1, 20)
    out += ell(800, 806, 130, 20, "#2a2422", op(.4)) + tanya(800, 800, 1.32, 1, "hair", "proud")
    out += worker(180, 880, 1.3, "#120d10", -1, 24, "down", True) + worker(1430, 880, 1.3, "#120d10", 1, 24, "down", True) + worker(330, 1010, 1.5, "#09070a", 1, 22) + worker(1290, 1010, 1.5, "#09070a", -1, 22)
    return out + rain(211, 320)


def p22_pit():
    out = cellar(wall="#241c20", dark="#100b0e") + oven(1430, 780, .62, .65)
    out += rect(560, 150, 480, 520, "#150d0b", 6) + rect(590, 180, 420, 490, "#4a2f1e") + "".join(line(x, 180, x, 670, "#241610", 7) for x in (695, 800, 905))
    glass = vgrad(690, 240, 220, 190, "#4a525e", "#6a7078") + "".join(line(700 + i * 29, 250 + (i * 53) % 90, 694 + i * 29, 290 + (i * 53) % 90, "#c8d0da", 2, op(.6)) for i in range(8))
    out += grille(690, 240, 220, 190, glass, "#1a1010", 110)
    for x, f, h in ((250, 1, 22), (520, 1, 20), (1100, -1, 22), (1330, -1, 18)):
        out += seated(x, 690, 1.25, "#0e090c", f, h)
    out += table(150, 690, 1300, col="#4a2e1c") + "".join(pretzel(250 + i * 160, 676, .6, DOUGH) for i in range(8))
    return out + flour(22, 90, .3)


PICTURES = {n[1:]: f for n, f in list(globals().items()) if n.startswith("p") and n[1:3].isdigit()}


def cover(lines, size, author, sub):
    """3000x3000: the door above four steps, Tanya with her apron of pretzels, and below the dark heads turned up to her."""
    b = vgrad(0, 0, 3000, 3000, "#150e14", "#24161a", "#4a2a22", "#1a0f0f")
    room_ = glow(800, 560, 520, "#ffe9b8", .6) + steps_door(800, 790, 1.0, True, "#f3e6c4", 280)
    room_ += tanya(800, 630, 1.22) + glow(80, 700, 520, FIRE, .6) + glow(1520, 700, 520, FIRE, .45)
    for x, y, s, f in ((150, 880, 1.25, 1), (330, 860, 1.1, 1), (500, 900, 1.05, 1), (1100, 900, 1.05, -1), (1270, 860, 1.1, -1), (1450, 880, 1.25, -1), (700, 1010, 1.15, 1), (930, 1020, 1.15, -1)):
        room_ += worker(x, y, s, "#0b0709", f, -20, "down", rim=FIRE)
    b += g(room_, 0, 1313, 1.875)
    txt = '<g font-family="Lora, Georgia, serif" text-anchor="middle">'
    txt += f'<text x="1500" y="260" font-size="100" letter-spacing="30" fill="{GOLD}">{author}</text>'
    y = 600
    for t in lines:
        txt += f'<text x="1500" y="{y}" font-size="{size}" font-weight="700" fill="{CREAM}">{t}</text>'
        y += int(size * 1.12)
    y -= int(size * 1.12)
    txt += rect(1270, y + 110, 460, 7, GOLD) + rect(1370, y + 142, 260, 3, GOLD) + f'<text x="1500" y="{y+270}" font-size="88" letter-spacing="18" fill="{CREAM}" opacity=".85">{sub}</text></g>'
    return svg(b + txt, 3000, 3000, vignette=False)


if __name__ == "__main__":
    os.makedirs("art", exist_ok=True)
    for name, f in PICTURES.items():
        _ids[0] = 0
        open(f"art/{name}.svg", "w", encoding="utf-8").write(svg(f()))
    for fn, a in (("cover", (["Twenty-six Men", "and a Girl"], 270, "MAXIM GORKY", "A POEM IN PROSE · 1899")),
                  ("cover_ru", (["Двадцать шесть", "и одна"], 270, "МАКСИМ ГОРЬКИЙ", "ПОЭМА · 1899"))):
        _ids[0] = 0
        open(f"art/{fn}.svg", "w", encoding="utf-8").write(cover(*a))
    print(len(PICTURES), "pictures + 2 covers")
