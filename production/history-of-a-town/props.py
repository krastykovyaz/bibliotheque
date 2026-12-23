"""Props and backdrops (chairs, desks, stoves, rooms, roads, streets) kept from the picture set of The Diary of a Superfluous Man (same flat-colour style)."""
from artlib import *

def chair(x, y, s=1.0, col="#4a2e1c", flip=1):
    return g(rect(-40, -90, 80, 14, col, 5) + rect(-38, -76, 10, 76, col) + rect(28, -76, 10, 76, col) + rect(-42, -200, 12, 118, col, 5), x, y, s, flip)


def desk(x, y, w=520, top="#4a2e1c"):
    """y = the top surface."""
    b = rect(x - w / 2, y, w, 22, top, 4) + rect(x - w / 2 + 20, y + 22, 26, 150, top) + rect(x + w / 2 - 46, y + 22, 26, 150, top) + rect(x - w / 2 + 46, y + 22, w - 92, 60, "#3a2216")
    b += rect(x - w / 2 + 60, y - 6, 120, 8, "#efe6d2", 2) + rect(x - w / 2 + 66, y - 12, 112, 8, "#e0d4b8", 2) + line(x + 40, y - 4, x + 120, y - 40, "#e8e0cc", 4)
    return b


def notebook(x, y, s=1.0, torn=False):
    b = path("M-44 0 L0 -10 L44 0 L44 -24 L0 -34 L-44 -24 Z", "#efe6d2") + line(0, -34, 0, -10, "#a89878", 3)
    b += "".join(line(-36, -20 + i * 5, -6, -26 + i * 5, "#6a5a48", 1.5) + line(6, -26 + i * 5, 36, -20 + i * 5, "#6a5a48", 1.5) for i in range(3))
    if torn:
        b += path("M30 -30 L56 -52 L60 -36 L44 -26 Z", "#e6dcc0")
    return g(b, x, y, s)


def icons(x, y, s=1.0):
    return g(rect(-46, -76, 92, 118, "#3a2216", 4) + rect(-36, -66, 72, 98, "#a8802a") + circ(0, -46, 15, "#e4b89a") + rect(-18, -30, 36, 54, "#6e2a2c") + rect(-30, 56, 60, 6, "#6a4a2a")
             + glow(0, 70, 60, "#ffc873", .7) + path("M0 70 C6 62 4 58 0 56 C-4 58 -6 62 0 70 Z", "#ffd04a"), x, y, s)


def stove(x, y, s=1.0, fire=False):
    b = rect(-90, -330, 180, 330, "#d8cfba") + rect(-98, -340, 196, 18, "#c4b8a0", 3) + "".join(line(-90, -330 + i * 66, 90, -330 + i * 66, "#bfb39a", 3) for i in range(1, 5))
    b += rect(-34, -90, 68, 56, "#2a1a14", 5)
    if fire:
        b += glow(0, -60, 160, "#ff9a3a", .6) + path("M-18 -36 C-24 -60 -4 -66 0 -86 C14 -66 22 -52 14 -36 Z", "#ffb040")
    return g(b, x, y, s)


def bed(x, y, s=1.0, quilt="#6a2c34", sheet="#e6dfcf", flip=1):
    return g(rect(-180, -120, 360, 34, "#4a2e1c", 6) + rect(-190, -190, 16, 190, "#4a2e1c") + rect(174, -150, 16, 150, "#4a2e1c") + rect(-170, -150, 340, 70, sheet, 14)
             + path("M-60 -140 C-20 -170 140 -170 170 -140 L170 -86 L-60 -86 Z", quilt) + ell(-120, -154, 52, 20, "#f4efe2"), x, y, s, flip)


def snowfall(seed, n=140, o=.85, x0=0, x1=W, y0=0, y1=H):
    r = R(seed)
    return "".join(circ(r.uniform(x0, x1), r.uniform(y0, y1), r.uniform(2, 5.5), "#fff", op(f"{r.uniform(.4, o):.2f}")) for _ in range(n))


def bird(x, y, s=1.0, flip=1, breast="#c4503c", back="#3a3a44"):
    return g(ell(0, 0, 22, 14, back) + ell(6, 6, 14, 9, breast) + circ(20, -9, 10, back) + path("M28 -10 L38 -7 L28 -4 Z", "#d9a23a") + path("M-18 -2 L-42 6 L-38 -6 Z", back) + circ(23, -11, 2, "#fff"), x, y, s, flip)


def dog(x, y, s=1.0, flip=1, col="#9a7a52"):
    b = ell(0, -48, 62, 30, col) + ell(-52, -52, 18, 11, col, 'transform="rotate(-20 -52 -52)"') + circ(56, -76, 26, col) + path("M70 -92 L96 -72 L74 -64 Z", "#6a4a2c") + path("M44 -98 L40 -72 L58 -96 Z", "#6a4a2c")
    b += circ(66, -80, 3.5, INK) + circ(86, -72, 4, INK) + "".join(rect(a, -34, 14, 36, col, 5) for a in (-42, -18, 22, 44))
    return g(b, x, y, s, flip)


def pistol(x, y, s=1.0, flip=1):
    return g(path("M0 0 L60 -8 L64 0 L18 14 L16 30 L2 28 Z", "#3a2e28") + rect(46, -10, 70, 8, "#9a9aa6", 2), x, y, s, flip)


def mirror(x, y, w, h):
    return rect(x - 18, y - 18, w + 36, h + 36, GOLD, 10) + rect(x - 6, y - 6, w + 12, h + 12, "#8a6a2a", 6) + vgrad(x, y, w, h, "#8da0a8", "#4d5e64")


def sofa(x, y, w=380, col="#5a2e34", flip=1):
    return g(rect(-w / 2, -150, w, 120, col, 22) + rect(-w / 2 - 22, -118, 52, 118, col, 18) + rect(w / 2 - 30, -118, 52, 118, col, 18) + rect(-w / 2 + 20, -60, w - 40, 56, "#6e3a40", 14), x, y, 1, flip)


def lion(x, y, s=1.0):
    b = rect(-48, -40, 96, 40, "#bdb09a", 3) + path("M-34 -40 C-40 -88 -20 -118 0 -118 C26 -118 40 -90 34 -40 Z", "#d4c8b0") + circ(2, -120, 28, "#d4c8b0") + circ(2, -120, 40, "none", 'stroke="#bdb09a" stroke-width="12"')
    b += path("M14 -120 L46 -112 L36 -100 Z", "#d4c8b0") + circ(10, -128, 3, INK) + path("M-18 -40 L-18 -70 M18 -40 L18 -70", "none", "#bdb09a", 14)
    return g(b, x, y, s)


def drawing_room(seed=1, warm=False, lamp_on=False):
    b = wall("#8a8460" if not warm else "#8c6a4c", "#7c7656" if not warm else "#7e5e42", "#3a251c", 640)
    b += window(1090, 100, 300, 360, ("#aebcc8", "#dce0dc"), rain=False, seed=seed, curtain="#6a3040", garden=False) + frame(160, 150, 210, 160, "#5a4a60") + frame(430, 170, 150, 120, "#4a5a50")
    b += rug(760, 830, 700, "#5a2a3c")
    if lamp_on:
        b += glow(800, 420, 560, "#ffc873", .35)
    return b


def study_base(sky=("#9aa2aa", "#c8ccd0"), snow=False, rain_=False, warm=False, curtain="#4a3a50", seed=2, fire=True):
    b = wall("#6a5c48" if not warm else "#7a6040", "#5e5040" if not warm else "#6c5236", "#33211a", 650)
    b += window(520, 90, 460, 400, sky, rain=rain_, seed=seed, curtain=curtain, garden=False)
    b += rect(520, 380, 460, 110, "#d8d8d4" if sky[0] != "#6a88b0" else "#7a8a6a") if snow else ""
    if snow:
        b += snowfall(seed, 90, .9, 530, 970, 100, 480)
    b += stove(190, 700, 1.15, fire) + icons(1290, 330, 1.2) + bookshelf(1430, 700)
    return b


def bookshelf(x, y):
    b = rect(-90, -420, 180, 420, "#3a2216", 4)
    r = R(int(x))
    for k in range(5):
        b += rect(-80, -410 + k * 82, 160, 6, "#2a180e")
        cx = -78
        while cx < 70:
            w = r.uniform(12, 24)
            b += rect(cx, -405 + k * 82 + r.uniform(0, 10), w - 3, 70, r.choice(["#7a2c34", "#3a4a6a", "#5a5a3a", "#8a6a3a", "#4a3a5a"]))
            cx += w
    return g(b, x, y, 1)



def road_bg():
    b = vgrad(0, 0, W, 520, "#a8c0d4", "#e6e2cc") + hill(480, "#8a9a6a", 71, 20) + vgrad(0, 520, W, 380, "#7a6a4a", "#3a2c1c")
    b += path("M0 780 C400 700 900 660 1600 640 L1600 760 C1000 790 500 850 0 900 Z", "#9a8a68") + tufts(72, 560, 700, 60, "#4a5a30")
    b += "".join(tree(x, 560, h, trunk="#e8e4da", leaf=("#6a9a4a", "#7ab05a", "#4e8038"), seed=73 + i) for i, (x, h) in enumerate(((100, 420), (230, 330), (1480, 400), (1360, 320))))
    return b


def street_bg(sky=("#b8c4d0", "#e4e0d0"), ground="#8a8a7a", snow=False):
    b = vgrad(0, 0, W, 480, *sky) + hill(430, "#9aa088" if not snow else "#c8ccd0", 301, 16) + vgrad(0, 460, W, 440, ground, "#3a3a34")
    for k, (x, c) in enumerate(((100, "#cdb98a"), (420, "#b8a67a"), (1180, "#cdb98a"), (1480, "#a89a74"))):
        b += g(rect(-100, -150, 200, 150, c) + path("M-114 -148 L0 -230 L114 -148 Z", "#6a4a34") + rect(-20, -90, 40, 90, "#4a3428") + rect(40, -120, 40, 40, "#4a4450") + rect(-84, -120, 40, 40, "#4a4450"), x, 520 + (k % 2) * 30, 1.0)
    return b

