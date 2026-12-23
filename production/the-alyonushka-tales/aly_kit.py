"""Drawing kit for The Alyonushka Tales: the characters of the cycle, round and friendly, in the soft picture-book style of the other
children's books (animals and backgrounds reused from the Ushinsky, Scarlet Flower, Filipok and Frog Traveller kits, read only).
Creatures face right with their feet at (x, y); flip=-1 turns them."""
import math, os, random, sys
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "ushinsky-stories"))
from ush_kit import (svg, hills, tree, flowers, bush, face, sun, cloud, glow, sparkles, forest, water, lily, reeds, pine, birch, snowfall_ground,
                     cat, goat, hen, chick, fox, goose, crow, hedgehog, hare, bee, butterfly, mouse, bird, duck, frog, dog, izba, fence, person,
                     window, eye, smile, cheek, legs, G, SKIN, ROSE, INK, GOLD, RED, GREEN, BROWN)
from make_art_the_scarlet_flower import room, table
os.chdir(HERE)
R = random.Random
SUMMER = ("#bfe9ff", "#fff6e6")
NIGHT = ("#2c3a72", "#7a86c0")
DUSK = ("#f4b88a", "#ffe9c0")
SNOWSKY = ("#c4dcf2", "#f4f8fc")
REG = {}


def pic(name, alt, focus=None, fx=None):
    def deco(fn):
        REG[name] = (fn, alt, focus or [[.5, .55], [.3, .65], [.72, .6]], fx); return fn
    return deco


def g(x, y, s=1.0, flip=1, body="", rot=0):
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s*flip} {s})">{body}</g>'


def line(d, col, w, extra=""):
    return f'<path d="{d}" stroke="{col}" stroke-width="{w}" fill="none" stroke-linecap="round" stroke-linejoin="round" {extra}/>'


def path(d, col, extra=""):
    return f'<path d="{d}" fill="{col}" {extra}/>'


def circ(x, y, r, col, extra=""):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{col}" {extra}/>'


def ell(x, y, rx, ry, col, extra=""):
    return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{col}" {extra}/>'


def rect(x, y, w, h, col, rx=0, extra=""):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{col}" {extra}/>'


def zzz(x, y, s=1.0, col="#6a7ab8"):
    return g(x, y, s, 1, "".join(line(f"M{a} {b} h{w} l{-w} {w} h{w}", col, 7) for a, b, w in ((0, 0, 26), (44, -44, 34), (100, -100, 42))))


def notes(spots, col="#e08a2a"):
    return "".join(ell(x, y, 14, 11, col) + line(f"M{x+12} {y} v-48 q18 6 22 24", col, 6) for x, y in spots)


def moon(x=1360, y=170, r=80):
    return glow(x, y, r * 2.6, .55) + circ(x, y, r, "#fff3b0") + face(x, y, r * .7, "smile")


def stars(r, n=60, y1=520):
    return sparkles(r, n, 0, 1600, 20, y1, "#fff6c0", 16)


def meadow(y=640, seed=1, n=46):
    return hills(y, "#a8d878", "#8cc868", "#c4e8a0") + flowers(R(seed), n, 0, 1600, y + 130, 880)


def daysky(sx=1420):
    return cloud(300, 130, 1.2) + cloud(1050, 100, .9) + sun(sx, 130, 60)


def ground(y, col="#9ad070"):
    return path(f"M0 {y} Q800 {y-60} 1600 {y+10} V900 H0 Z", col)


def stump(x, y, s=1.0):
    return g(x, y, s, 1, rect(-90, -100, 180, 104, "#a8744a", 22) + ell(0, -100, 92, 26, "#e8c08a") + ell(0, -100, 56, 15, "none", 'stroke="#c8965a" stroke-width="6"')
             + path("M-90 -20 Q-130 -6 -146 6 H-84 Z", "#a8744a") + path("M90 -20 Q130 -6 146 6 H84 Z", "#a8744a"))


def mushroom(x, y, s=1.0, col="#e0584a"):
    return g(x, y, s, 1, rect(-14, -52, 28, 54, "#f4e8d0", 12) + path("M-48 -46 Q-44 -108 0 -108 Q44 -108 48 -46 Q0 -32 -48 -46 Z", col) + circ(-16, -80, 8, "#fff") + circ(18, -70, 6, "#fff"))


# ------------------------------------------------------------------------------------------------------------- forest folk
def wolf(x, y, s=1.0, flip=1, mood="smile"):
    C, W = "#8e96a8", "#e8ecf4"
    b = G(x, y, s, flip, 100)
    b += path("M-66 -76 Q-160 -90 -150 -150 Q-110 -130 -70 -100 Z", C) + legs((-46, -14, 26, 58), C, -58, 24, 60, "#5a6070")
    b += ell(0, -82, 78, 44, C) + ell(16, -66, 50, 26, W) + path("M40 -164 L46 -216 L78 -170 Z", C) + path("M74 -172 L110 -208 L108 -150 Z", C) + circ(76, -130, 44, C)
    b += path("M52 -112 Q92 -78 150 -108 Q132 -138 80 -138 Z", W) + ell(148, -112, 28, 18, C) + circ(168, -116, 10, INK) + eye(70, -142, 9) + eye(98, -142, 9) + cheek(56, -116)
    b += smile(130, -98, 14, 4) if mood == "smile" else ell(132, -94, 12, 9, "#b04a3a")
    return b + "</g>"


def bear(x, y, s=1.0, flip=1, mood="smile", pose="sit"):
    """Shaggy Misha. pose: sit (upright, paws free) or lie (asleep on the ground)."""
    C, D, M = "#a8743f", "#8a5a2c", "#e8c690"
    b = G(x, y, s, flip, 150)
    if pose == "lie":
        b += ell(-30, -90, 190, 100, C) + ell(-150, -20, 70, 34, D) + ell(40, -10, 76, 28, D) + circ(150, -110, 84, C) + circ(100, -178, 30, C) + circ(196, -176, 30, C) + circ(100, -178, 15, M) + circ(196, -176, 15, M)
        b += ell(176, -88, 48, 38, M) + ell(192, -102, 18, 13, INK) + face(150, -128, 66, "sleep").split("<path")[0]
        b += line("M108 -132 q16 12 32 0 M166 -132 q16 12 32 0", INK, 6) + line("M170 -72 q14 8 28 0", INK, 5) if mood == "sleep" else eye(124, -132, 11) + eye(182, -132, 11) + smile(180, -72, 16, 5)
        return b + "</g>"
    b += ell(-80, -30, 62, 40, D) + ell(80, -30, 62, 40, D) + ell(0, -130, 112, 128, C) + ell(0, -106, 68, 80, M)
    b += ell(-112, -150, 34, 66, D, 'transform="rotate(24 -112 -150)"') + ell(112, -150, 34, 66, D, 'transform="rotate(-24 112 -150)"')
    b += circ(0, -292, 90, C) + circ(-70, -362, 34, C) + circ(70, -362, 34, C) + circ(-70, -362, 18, M) + circ(70, -362, 18, M) + ell(0, -262, 50, 40, M) + ell(0, -278, 21, 15, INK)
    b += eye(-36, -312, 12) + eye(36, -312, 12) + cheek(-60, -276, 14) + cheek(60, -276, 14)
    if mood == "cross": b += line("M-58 -344 L-20 -330 M58 -344 L20 -330", INK, 7) + line("M-22 -238 q22 -14 44 0", INK, 6)
    elif mood == "open": b += ell(0, -238, 20, 17, "#b04a3a")
    else: b += line("M-22 -244 q22 18 44 0", INK, 6)
    return b + "</g>"


# ------------------------------------------------------------------------------------------------------------- insects
def mosquito(x, y, s=1.0, flip=1, mood="smile", cap=False):
    C = "#8a8ab0"
    b = g(x, y, s, flip, "")[:-4]
    b += ell(-26, -48, 22, 46, "#e8f4ff", 'opacity=".85" transform="rotate(-36 -26 -48)"') + ell(8, -56, 20, 48, "#e8f4ff", 'opacity=".85" transform="rotate(4 8 -56)"')
    b += line("M-18 8 l-18 34 l-10 18 M0 12 l-2 36 l8 20 M18 8 l22 28 l2 24", INK, 4)
    b += ell(-38, 6, 40, 15, C, 'transform="rotate(-16 -38 6)"') + circ(4, -4, 22, C) + circ(36, -22, 27, C)
    b += (line("M20 -30 q8 8 16 0 M42 -30 q8 8 16 0", INK, 4) if mood == "sleep" else eye(28, -30, 9) + eye(48, -30, 9)) + cheek(24, -12, 7) + line("M56 -14 Q84 -4 108 18", INK, 6)
    b += smile(40, -10, 9, 3) if mood in ("smile", "sleep") else (ell(40, -6, 7, 8, "#b04a3a") if mood == "open" else line("M18 -46 l18 8 M60 -46 l-18 8", INK, 4) + line("M34 -6 q8 -6 16 0", INK, 3))
    if cap: b += path("M16 -46 Q36 -78 58 -46 Z", RED) + circ(37, -66, 6, GOLD)
    return b + "</g>"


def swarm(seed, n, x0, x1, y0, y1, s=.6, mood="smile", flip=None):
    r = R(seed)
    return "".join(mosquito(r.randint(x0, x1), r.randint(y0, y1), s * r.uniform(.75, 1.15), flip or r.choice((1, -1)), mood) for _ in range(n))


def midge(x, y, s=1.0, flip=1, mood="smile", col="#7ac8a8", antennae=False, bow=True):
    """The Little Bug: a round little green insect."""
    b = g(x, y, s, flip, "")[:-4]
    b += ell(-34, -44, 26, 44, "#e8f4ff", 'opacity=".9" transform="rotate(-34 -34 -44)"') + ell(-4, -52, 22, 42, "#e8f4ff", 'opacity=".9" transform="rotate(4 -4 -52)"')
    b += line("M-22 26 l-10 22 M0 30 v24 M22 26 l12 22", INK, 6) + ell(-8, 0, 40, 32, col) + circ(30, -22, 32, col)
    b += line("M20 -50 q-10 -30 -24 -34 M42 -50 q8 -30 24 -34", INK, 4) + (circ(-6, -84, 9 if antennae else 6, INK) + circ(68, -84, 9 if antennae else 6, INK))
    b += eye(22, -28, 11) + eye(46, -28, 11) + cheek(14, -8, 8) + cheek(56, -8, 7)
    b += smile(36, -8, 11, 4) if mood == "smile" else (ell(36, -2, 8, 9, "#b04a3a") if mood == "open" else (line("M26 2 q10 -9 20 0", INK, 4) if mood == "sad" else line("M24 -6 q12 8 24 0", INK, 4)))
    if bow: b += path("M12 -56 l-18 -10 v24 Z M12 -56 l18 -10 v24 Z", "#ff8fa8")
    return b + "</g>"


def bumblebee(x, y, s=1.0, flip=1):
    return bee(x, y, 2.6 * s, flip) + line(f"M{x+flip*48*s} {y-40*s} l{flip*28*s} {10*s} M{x+flip*104*s} {y-40*s} l{-flip*24*s} {10*s}", INK, 7)


def caterpillar(x, y, s=1.0, flip=1, col="#b8d048"):
    b = g(x, y, s, flip, "")[:-4]
    b += "".join(circ(a, -30 - (14 if i % 2 else 0), 32, col) + line(f"M{a} {-62-(14 if i%2 else 0)} l-4 -18", "#7a8a2a", 5) + ell(a, 0 - (14 if i % 2 else 0), 10, 7, "#7a8a2a") for i, a in enumerate((-130, -88, -46, -4)))
    b += circ(46, -54, 42, col) + line("M30 -90 q-8 -24 -18 -28 M58 -92 q8 -24 20 -28", INK, 5) + eye(36, -62, 11) + eye(62, -62, 11) + cheek(26, -38, 8) + smile(52, -38, 12, 4)
    return b + "</g>"


def fly(x, y, s=1.0, flip=1, mood="smile", col="#7a86a8", bow=False, old=False):
    b = g(x, y, s, flip, "")[:-4]
    b += ell(-44, -42, 30, 52, "#e8f4ff", 'opacity=".9" transform="rotate(-42 -44 -42)" stroke="#a8c0e0" stroke-width="3"') + ell(-8, -54, 26, 50, "#e8f4ff", 'opacity=".9" transform="rotate(-4 -8 -54)" stroke="#a8c0e0" stroke-width="3"')
    b += line("M-24 28 l-12 24 l-10 4 M0 34 v26 l8 4 M24 28 l14 24 l10 2", INK, 6) + ell(-14, 4, 46, 36, col) + line("M-40 -18 q-8 24 4 46 M-18 -26 q-8 28 2 58", "#4a5478", 6) + circ(34, -16, 36, col)
    b += eye(26, -24, 14) + eye(56, -22, 14) + cheek(20, 4, 8) + line("M30 -50 q-6 -18 -16 -22 M48 -50 q6 -18 18 -20", INK, 4)
    b += smile(40, 4, 12, 4) if mood == "smile" else (ell(42, 8, 8, 9, "#b04a3a") if mood == "open" else (line("M30 12 q10 -9 20 0", INK, 4) if mood == "sad" else line("M30 8 q10 6 20 0", INK, 4) + line("M14 -46 l22 8 M70 -46 l-20 8", INK, 4)))
    if old: b += circ(26, -24, 18, "none", 'stroke="#8a5a3a" stroke-width="4"') + circ(58, -22, 18, "none", 'stroke="#8a5a3a" stroke-width="4"')
    if bow: b += path("M16 -52 l-18 -10 v24 Z M16 -52 l18 -10 v24 Z", "#ff8fa8")
    return b + "</g>"


def spider(x, y, s=1.0):
    b = g(x, y, s, 1, "")[:-4]
    b += "".join(line(f"M0 0 q{a*50} {k-30} {a*82} {k}", "#5a4a6a", 8) for a in (-1, 1) for k in (-30, 0, 28, 54))
    b += circ(0, 0, 46, "#7a6a90") + eye(-16, -8, 13) + eye(16, -8, 13) + cheek(-28, 14, 8) + cheek(28, 14, 8) + smile(0, 18, 14, 4)
    return b + "</g>"


def web(x, y, r=220):
    b = "".join(line(f"M{x} {y} L{x+r*math.cos(i*math.pi/6):.0f} {y+r*math.sin(i*math.pi/6):.0f}", "#fff", 4) for i in range(12))
    for k in (.3, .55, .8, 1):
        b += line("M" + " L".join(f"{x+r*k*math.cos(i*math.pi/6):.0f} {y+r*k*math.sin(i*math.pi/6):.0f}" for i in range(13)), "#fff", 4)
    return b


def cockroach(x, y, s=1.0, flip=1):
    b = g(x, y, s, flip, "")[:-4]
    b += "".join(line(f"M{a} -20 l{a*.3} 26", INK, 6) for a in (-36, -6, 26)) + ell(-6, -30, 52, 30, "#5a4038") + line("M-40 -42 Q0 -62 30 -44", "#8a6a58", 6) + circ(48, -36, 24, "#5a4038")
    b += line("M52 -58 q14 -46 54 -52 M42 -60 q-2 -46 30 -66", "#5a4038", 5) + eye(46, -42, 8) + eye(64, -40, 8) + smile(56, -26, 8, 3)
    return b + "</g>"


def ladybird(x, y, s=1.0, flip=1, wings=False):
    b = g(x, y, s, flip, "")[:-4]
    if wings:
        b += ell(-110, -80, 120, 44, "#e8f4ff", 'opacity=".85" transform="rotate(24 -110 -80)"') + ell(-40, -110, 44, 96, "#e8f4ff", 'opacity=".85" transform="rotate(-24 -40 -110)"')
    b += line("M-70 20 l-16 30 M-10 30 v32 M56 20 l18 30", INK, 12) + path("M-120 16 Q-108 -112 10 -112 Q118 -108 108 16 Z", "#e8483a")
    b += line("M-4 -108 Q-14 -50 -6 14", INK, 7) + "".join(circ(a, c, d, INK) for a, c, d in ((-72, -42, 18), (-38, -80, 13), (-52, -2, 12), (44, -68, 16), (34, -14, 13), (82, -22, 11)))
    b += circ(122, -22, 50, "#3a3040") + line("M118 -68 q0 -36 -20 -46 M146 -62 q16 -32 40 -34", INK, 7) + circ(98, -114, 9, INK) + circ(186, -96, 9, INK)
    b += eye(112, -34, 14) + eye(144, -32, 14) + cheek(102, -6, 10) + cheek(158, -6, 10) + line("M118 -4 q12 12 26 0", "#fff", 5)
    return b + "</g>"


# ------------------------------------------------------------------------------------------------------------- water and birds
def fish(x, y, s=1.0, flip=1, col="#c8b070", mood="smile", spines=True):
    """Ruff Ruffovich and the other fish; (x, y) is the middle."""
    b = g(x, y, s, flip, "")[:-4]
    if spines: b += path("M-50 -34 L-44 -86 L-22 -56 L-8 -96 L10 -60 L30 -88 L40 -40 Z", "#a88a50")
    b += path("M-76 0 L-140 -48 Q-120 0 -140 48 Z", "#a88a50" if spines else col) + ell(0, 0, 90, 52, col) + ell(14, 18, 60, 26, "#fff0d0", 'opacity=".8"')
    b += "".join(circ(a, c, 7, "#8a6a3a", 'opacity=".5"') for a, c in ((-40, -10), (-16, -24), (-6, 2), (-48, 14))) + eye(46, -14, 15) + cheek(40, 14, 9)
    b += smile(72, 12, 11, 4) if mood == "smile" else (ell(76, 14, 8, 10, "#b04a3a") if mood == "open" else line("M62 18 q10 -8 20 0", INK, 4))
    b += path("M-6 22 Q-26 62 16 48 Z", "#a88a50" if spines else col)
    return b + "</g>"


def pike(x, y, s=1.0, flip=1):
    b = g(x, y, s, flip, "")[:-4]
    b += path("M-150 0 L-220 -46 Q-196 0 -220 46 Z", "#5a8a58") + ell(0, 0, 164, 42, "#7aaa68") + path("M120 -30 Q220 -14 224 4 Q180 28 120 30 Z", "#7aaa68") + ell(10, 16, 130, 18, "#e4f0c0")
    b += "".join(ell(a, -12, 16, 9, "#e4f0c0", 'opacity=".7"') for a in (-100, -50, 0, 50)) + eye(128, -14, 13) + line("M150 18 q36 4 66 -10", INK, 4)
    return b + "</g>"


def sparrow(x, y, s=1.0, flip=1, ruffled=False, song=False):
    b = bird(x, y, 2.2 * s, flip, "#b8804a", "#f0dcc0", "#5a4a3a", song=song)
    b += g(x, y, 2.2 * s, flip, ell(16, -72, 14, 7, "#7a4a2a") + ell(24, -50, 7, 9, "#5a3a2a") + line("M-18 -40 q10 8 24 4", "#7a4a2a", 4))
    if ruffled:
        b += g(x, y, 2.2 * s, flip, path("M-6 -72 l-6 -18 l12 10 l2 -20 l10 18 l10 -16 l0 20 Z", "#b8804a") + path("M-28 -44 l-18 -6 l12 12 l-16 8 l20 2 Z", "#b8804a") + line("M8 -74 l20 8", INK, 3))
    return b


def snipe(x, y, s=1.0, flip=1):
    b = g(x, y, s, flip, "")[:-4]
    b += line("M-10 -50 l-4 50 M14 -50 l6 50 M-26 0 h18 M12 0 h22", "#a87a4a", 6) + path("M-34 -76 L-80 -66 L-40 -54 Z", "#a89070") + ell(0, -70, 44, 30, "#b89a78") + ell(8, -60, 30, 18, "#fff4e0")
    b += circ(32, -104, 22, "#b89a78") + line("M50 -102 L108 -88", "#6a5040", 7) + eye(36, -110, 7) + cheek(28, -92, 6)
    return b + "</g>"


def tit(x, y, s=1.0, flip=1):
    return bird(x, y, 1.8 * s, flip, "#7aa8c8", "#ffe27a", "#4a4a4a", song=True) + g(x, y, 1.8 * s, flip, ell(16, -72, 15, 7, "#2a2a38") + circ(24, -56, 7, "#fff"))


def hawk(x, y, s=1.0, flip=1):
    b = g(x, y, s, flip, "")[:-4]
    b += path("M-20 -10 Q-110 -110 -190 -90 Q-130 -60 -110 -10 Q-60 10 -20 14 Z", "#8a6a50") + path("M10 -10 Q60 -130 170 -130 Q130 -90 120 -40 Q80 0 20 14 Z", "#8a6a50")
    b += path("M-50 0 L-120 40 L-70 44 Z", "#6a4a38") + ell(0, 6, 62, 30, "#a8825e") + circ(58, -8, 28, "#a8825e") + path("M80 -16 Q112 -14 106 14 Q96 0 80 4 Z", "#f2a626") + eye(62, -14, 9) + line("M48 -32 l26 8", INK, 4)
    return b + "</g>"


def turkey(x, y, s=1.0, flip=1, fan=True, mood="smile"):
    b = G(x, y, s, flip, 110)
    if fan:
        for i in range(11):
            b += f'<g transform="translate(-24 -130) rotate({-100+i*20})">{ell(0, -96, 30, 100, "#8a5a48" if i % 2 else "#a8705a")}{ell(0, -170, 24, 20, "#4a8a8a")}{ell(0, -188, 19, 9, "#fff0d0")}</g>'
    b += line("M-20 -40 v40 M20 -40 v40 M-38 2 h28 M12 2 h30", "#e0a020", 9) + ell(0, -100, 80, 70, "#7a4a3c") + ell(-22, -100, 44, 36, "#5a3a30") + line("M-44 -96 q22 14 48 4 M-34 -76 q20 12 40 2", "#a8705a", 6)
    b += path("M34 -140 Q44 -220 72 -226 L100 -200 Q84 -190 80 -130 Z", "#d86a6a") + circ(84, -222, 30, "#e88a80") + path("M104 -232 L142 -214 L104 -204 Z", "#f2c040")
    b += path("M102 -232 Q128 -226 124 -178 Q112 -176 112 -192 Q112 -214 94 -226 Z", "#e0364a") + path("M72 -200 Q96 -186 88 -146 Q66 -156 72 -200 Z", "#e0364a") + eye(84, -232, 8)
    b += cheek(72, -212, 7) + (line("M76 -252 q10 -6 18 2", INK, 3) if mood == "proud" else "")
    return b + "</g>"


def turkeyhen(x, y, s=1.0, flip=1, mood="smile"):
    b = G(x, y, s, flip, 80)
    b += line("M-14 -30 v30 M16 -30 v30 M-28 2 h22 M10 2 h24", "#e0a020", 8) + path("M-60 -80 L-110 -96 L-90 -50 Z", "#8a7060") + ell(0, -70, 70, 50, "#a8907c") + ell(-10, -72, 40, 26, "#8a7060")
    b += line("M40 -96 Q66 -130 60 -164", "#d89a8a", 24) + circ(66, -176, 27, "#e8b0a0") + path("M86 -184 L116 -170 L86 -162 Z", "#f2c040") + path("M52 -200 Q70 -222 90 -196 Q70 -206 52 -200 Z", "#6a9ad8")
    b += eye(70, -182, 7.5) + cheek(58, -164, 7)
    return b + "</g>"


def gander(x, y, s=1.0, flip=1):
    return goose(x, y, s, flip, "#e8e4dc", proud=True)


def starling(x, y, s=1.0, flip=1, song=True):
    return bird(x, y, 2 * s, flip, "#4a4a68", "#6a6a8a", "#f2c040", song=song) + g(x, y, 2 * s, flip, "".join(circ(a, b, 2.4, "#fff") for a, b in ((-14, -40), (-2, -48), (6, -22), (-10, -26), (16, -36), (10, -70))))


def canary(x, y, s=1.0, flip=1, song=False):
    return bird(x, y, 1.8 * s, flip, "#ffd830", "#fff09a", "#f08a1a", song=song) + g(x, y, 1.8 * s, flip, cheek(14, -54, 5))


def cage(x, y, s=1.0, open_=False, inside=""):
    b = path("M-120 0 V-190 Q-120 -300 0 -300 Q120 -300 120 -190 V0", "#fff8e0", 'opacity=".55"') + inside
    b += "".join(line(f"M{a} 0 V{-190-int(100*(1-(a/120)**2)**.5)}", GOLD, 7) for a in (-120, -80, -40, 0, 40, 80, 120) if not (open_ and a == 40))
    b += line("M-120 -190 Q-120 -300 0 -300 Q120 -300 120 -190", "#e0a020", 10) + rect(-140, -10, 280, 30, "#e0a020", 10) + circ(0, -316, 14, "none", 'stroke="#e0a020" stroke-width="8"')
    if open_: b += g(40, 0, 1, 1, rect(0, -120, 64, 108, "none", 8, 'stroke="#e0a020" stroke-width="8"'))
    return g(x, y, s, 1, b)


# ------------------------------------------------------------------------------------------------------------- people
def alyonushka(x, y, s=1.0, mood="smile", dress="#ff9cb0", flip=1, lh=(-62, -84), rh=(62, -84)):
    b = person(x, y, s, dress, skirt=True, hair="#d8a040", mood=mood, lh=lh, rh=rh, flip=flip)
    return b + g(x, y, s, flip, path("M-48 -216 Q-70 -170 -56 -132 Q-40 -170 -36 -214 Z", "#d8a040") + path("M48 -216 Q70 -170 56 -132 Q40 -170 36 -214 Z", "#d8a040") + path("M-30 -256 l-22 -12 v28 Z M-30 -256 l22 -12 v28 Z", "#6a9ad8"))


def cot(x, y, s=1.0, mood="sleep"):
    """Alyonushka in her little bed; (x, y) is the middle of the bed on the floor."""
    b = rect(-310, -250, 44, 250, "#b8784a", 16) + rect(266, -170, 44, 170, "#b8784a", 16) + rect(-280, -120, 560, 74, "#d89a62", 14)
    b += ell(-180, -168, 96, 48, "#fff", 'stroke="#e4d8f0" stroke-width="5"')
    b += circ(-166, -208, 62, SKIN) + path("M-232 -214 Q-232 -290 -160 -280 Q-98 -276 -104 -212 Q-128 -254 -170 -248 Q-212 -250 -232 -214 Z", "#d8a040") + path("M-228 -210 Q-262 -170 -232 -140 Q-214 -172 -212 -206 Z", "#d8a040") + face(-162, -202, 60, mood)
    b += path("M-120 -170 Q60 -230 276 -150 L280 -60 H-130 Q-150 -130 -120 -170 Z", "#8fb4f0") + path("M-120 -170 Q60 -230 276 -150", "none", 'stroke="#fff" stroke-width="22"')
    b += "".join(circ(a, c, 13, "#fff", 'opacity=".75"') + circ(a, c, 5, GOLD) for a, c in ((-40, -128), (50, -100), (130, -136), (210, -100), (20, -170), (-70, -86)))
    return g(x, y, s, 1, b)


def nightroom(moon_x=1220, seed=3):
    b = rect(0, 0, 1600, 900, "#5a64a0") + rect(0, 690, 1600, 210, "#8a6a58") + line("M0 690 H1600", "#6a4a3a", 10)
    b += rect(moon_x - 170, 90, 340, 380, "#27326a", 170, 'stroke="#c8935a" stroke-width="18"') + sparkles(R(seed), 14, moon_x - 120, moon_x + 120, 170, 440, "#fff6c0", 14)
    b += moon(moon_x + 20, 230, 66) + line(f"M{moon_x} 90 V470 M{moon_x-170} 310 H{moon_x+170}", "#c8935a", 9)
    return b


def sweep(x, y, s=1.0, mood="smile", lh=(-62, -80), rh=(70, -130), brush=True, flip=1):
    b = person(x, y, s, "#4a4a58", pants="#3a3a46", hair="#6a4a2a", mood=mood, lh=lh, rh=rh, scarf="#e0364a", flip=flip)
    b += g(x, y, s, flip, rect(-40, -302, 80, 60, "#2a2a34", 8) + ell(0, -246, 60, 11, "#2a2a34") + rect(-40, -266, 80, 12, "#e0364a") + ell(-30, -196, 10, 6, "#6a6a70", 'opacity=".5"'))
    if brush:
        b += g(x, y, s, flip, line(f"M{rh[0]} {rh[1]+90} L{rh[0]+10} {rh[1]-120}", "#a8744a", 10) + "".join(line(f"M{rh[0]+10} {rh[1]-120} l{a} -46", "#3a3a46", 7) for a in (-34, -17, 0, 17, 34)))
    return b


def cook(x, y, s=1.0, mood="smile", lh=(-66, -90), rh=(66, -90), flip=1):
    b = person(x, y, s, "#d86a58", skirt=True, hat="kerchief", hat_col="#fff", mood=mood, lh=lh, rh=rh, flip=flip)
    return b + g(x, y, s, flip, path("M-30 -130 H30 L44 -30 Q0 -18 -44 -30 Z", "#fff") + line("M-30 -130 L-12 -156 M30 -130 L12 -156", "#fff", 7))


def frost(x, y, s=1.0, mood="smile", lh=(-70, -80), rh=(76, -120), flip=1):
    """The kind old man of Christmas: red fur coat, long white beard."""
    b = person(x, y, s, "#d84a50", skirt=True, mood=mood, lh=lh, rh=rh, hair="#fff", flip=flip)
    b += g(x, y, s, flip, line("M-72 -26 Q0 -6 72 -26", "#fff", 18) + line("M0 -150 V-22", "#fff", 14) + path("M-46 -202 Q-60 -90 0 -76 Q60 -90 46 -202 Q24 -170 0 -172 Q-24 -170 -46 -202 Z", "#fff") + line("M-22 -188 q22 -12 44 0", "#e8ecf4", 8) + line("M-10 -178 q10 8 20 0", "#b04a3a", 5)
             + path("M-52 -238 Q-46 -316 0 -312 Q46 -316 52 -238 Z", "#d84a50") + rect(-58, -250, 116, 24, "#fff", 12))
    return b


# ------------------------------------------------------------------------------------------------------------- toys
def vanka(x, y, s=1.0, mood="smile", lh=(-66, -100), rh=(66, -100), flip=1, hold=""):
    b = person(x, y, s, "#e0364a", pants="#3f7fb5", hair="#f2d078", mood=mood, lh=lh, rh=rh, hold=hold, flip=flip)
    return b + g(x, y, s, flip, "".join(circ(a, c, 13, "#f2d078") for a, c in ((-44, -240), (-28, -256), (-6, -264), (18, -260), (36, -248), (46, -230), (-50, -220))))


def doll(x, y, s=1.0, dress="#6a9ad8", eyes="#3f7fd0", hair="#f2c860", mood="smile", arm=True, lh=(-62, -80), rh=(62, -80), nose=False):
    b = person(x, y, s, dress, skirt=True, hair=hair, mood=mood, lh=lh if arm else (-38, -146), rh=rh)
    b += g(x, y, s, 1, circ(-46, -214, 18, hair) + circ(46, -214, 18, hair) + path("M0 -262 l-30 -16 v32 Z M0 -262 l30 -16 v32 Z", RED) + circ(-17, -208, 7, eyes) + circ(17, -208, 7, eyes))
    if nose: b += g(x, y, s, 1, line("M-4 -198 l10 8 M6 -198 l-10 8", "#c8886a", 4))
    return b


def clown(x, y, s=1.0, mood="smile"):
    b = g(x, y, s, 1, "")[:-4]
    b += ell(0, 4, 70, 11, "#000", 'opacity=".08"') + rect(4, -70, 28, 70, "#6cbf72", 11) + ell(26, -6, 30, 14, "#e0364a")
    b += line("M-40 -146 L-74 -112 M40 -146 L74 -112", "#ffd36b", 24) + path("M-48 -152 Q0 -176 48 -152 L56 -56 Q0 -40 -56 -56 Z", "#ffd36b") + "".join(circ(a, c, 10, RED) for a, c in ((0, -130), (0, -100), (0, -72)))
    b += circ(-80, -108, 30, "#f2b830", 'stroke="#c8861a" stroke-width="6"') + circ(80, -108, 30, "#f2b830", 'stroke="#c8861a" stroke-width="6"')
    b += circ(0, -212, 46, "#fff4e8") + circ(-46, -222, 22, "#f08a34") + circ(46, -222, 22, "#f08a34") + path("M-34 -250 L6 -328 L36 -248 Z", "#6a9ad8") + circ(6, -330, 12, RED) + face(0, -208, 46, mood) + circ(0, -202, 11, RED)
    b += circ(18, -214, 13, "none", 'stroke="#8a6aa8" stroke-width="5"')
    return b + "</g>"


def petrushka(x, y, s=1.0, mood="smile", lh=(-66, -100), rh=(66, -100)):
    b = person(x, y, s, "#e8483a", pants="#6a4a9a", mood=mood, lh=lh, rh=rh, belt="#ffd36b")
    return b + g(x, y, s, 1, path("M-48 -232 Q-40 -300 20 -306 Q76 -300 84 -250 Q50 -280 48 -232 Z", RED) + circ(84, -248, 12, GOLD) + path("M-6 -222 Q42 -206 36 -188 Q14 -184 -4 -200 Z", "#f4b090"))


def matryona(x, y, s=1.0, mood="smile", lh=(-62, -80), rh=(62, -80)):
    b = person(x, y, s, "#8a5aa8", skirt=True, hat="kerchief", hat_col="#e0364a", mood=mood, lh=lh, rh=rh)
    return b + g(x, y, s, 1, "".join(circ(a, c, 6, "#ffd36b") for a, c in ((-30, -90), (0, -112), (30, -90), (-46, -52), (0, -66), (46, -52))))


def doctor(x, y, s=1.0, mood="smile", lh=(-62, -80), rh=(62, -110)):
    b = person(x, y, s, "#f4f6fa", pants="#4a4a58", mood=mood, lh=lh, rh=rh, belt="#a8b8d0")
    return b + g(x, y, s, 1, ell(0, -250, 34, 18, SKIN) + circ(-44, -228, 14, "#b8b0a8") + circ(44, -228, 14, "#b8b0a8") + circ(-17, -208, 14, "none", 'stroke="#4a3326" stroke-width="4"') + circ(17, -208, 14, "none", 'stroke="#4a3326" stroke-width="4"') + line("M-3 -208 h6", INK, 4))


def gypsy(x, y, s=1.0, mood="smile"):
    b = person(x, y, s, "#3f8a68", pants="#4a3a58", hair="#2a2028", mood=mood, belt=RED, scarf="#ffd36b", beard="#3a2a30")
    return b + g(x, y, s, 1, path("M-50 -240 Q-30 -292 20 -282 Q56 -274 50 -238 Q10 -262 -50 -240 Z", "#2a2028") + ell(4, -200, 11, 14, "#e8b898") + circ(48, -196, 9, "none", 'stroke="#ffd36b" stroke-width="5"'))


def top(x, y, s=1.0, mood="smile", tilt=8):
    b = line("M-130 -30 q-30 22 -6 46 M130 -60 q34 16 14 52", "#b8a0e0", 7) + path("M-12 -6 L0 22 L12 -6 Z", "#8a5a3a") + path("M-96 -100 Q-60 -10 0 0 Q60 -10 96 -100 Q60 -180 0 -184 Q-60 -180 -96 -100 Z", "#6a9ad8")
    b += path("M-94 -108 Q0 -76 94 -108 L96 -92 Q0 -58 -96 -92 Z", "#ffd36b") + path("M-74 -146 Q0 -122 74 -146 L66 -156 Q0 -138 -66 -156 Z", RED) + rect(-10, -226, 20, 46, "#c8864a", 8) + circ(0, -230, 18, RED)
    b += face(0, -74, 44, mood)
    return g(x, y, s, 1, b, tilt)


def spoon(x, y, s=1.0, mood="smile", tilt=10):
    C = "#d8e0ec"
    b = rect(-13, -140, 26, 140, C, 13, 'stroke="#a8b4c8" stroke-width="5"') + ell(0, -196, 54, 68, C, 'stroke="#a8b4c8" stroke-width="6"') + face(0, -196, 40, mood) + line("M-13 -100 L-52 -128 M13 -100 L52 -128", "#a8b4c8", 8)
    return g(x, y, s, 1, b, tilt)


def broom(x, y, s=1.0, mood="smile", tilt=-8):
    b = rect(-11, -270, 22, 160, "#c8864a", 10) + path("M-26 -120 H26 L70 0 H-70 Z", "#f2c860") + "".join(line(f"M{a*.35:.0f} -110 L{a} -4", "#c8a040", 5) for a in (-52, -26, 0, 26, 52)) + rect(-30, -128, 60, 22, RED, 8)
    b += circ(0, -160, 36, "#f6dcb0") + face(0, -158, 36, mood) + path("M0 -194 l-26 -14 v28 Z M0 -194 l26 -14 v28 Z", "#ff8fa8")
    return g(x, y, s, 1, b, tilt)


def shoe(x, y, s=1.0, flip=1, mood="smile"):
    b = g(x, y, s, flip, "")[:-4]
    b += ell(0, 2, 130, 12, "#000", 'opacity=".08"') + path("M-110 -110 Q-124 -20 -100 -4 H100 Q150 -10 134 -48 Q110 -80 40 -76 Q20 -80 0 -116 Q-60 -90 -110 -110 Z", "#c8704a") + line("M-102 -14 H120", "#8a4a30", 14)
    b += ell(-55, -106, 52, 15, "#7a3a28") + circ(112, -36, 12, "#5a2a1a") + line("M-4 -92 L30 -66 M18 -104 L8 -62", GOLD, 6) + eye(36, -48, 11) + eye(70, -46, 11) + cheek(22, -28, 9) + (smile(56, -26, 14, 4) if mood == "smile" else line("M44 -22 q10 -8 22 0", INK, 4))
    return b + "</g>"


def block(x, y, s=1.0, col="#ff9c5a", mark="o", tilt=0):
    b = rect(-45, -90, 90, 90, col, 10) + rect(-33, -78, 66, 66, "#fff4d8", 8)
    b += {"o": circ(0, -45, 20, col), "t": path("M0 -68 L22 -26 H-22 Z", col), "s": rect(-18, -63, 36, 36, col)}[mark]
    return g(x, y, s, 1, b, tilt)


# ------------------------------------------------------------------------------------------------------------- things
def milkpot(x, y, s=1.0, mood="smile", boil=False):
    b = path("M-80 -150 Q-120 -60 -76 0 H76 Q120 -60 80 -150 Z", "#d8885a") + rect(-86, -170, 172, 30, "#b86a40", 12) + line("M82 -126 q64 6 4 80", "#b86a40", 20) + line("M-90 -62 q90 26 180 0", "#f2c08a", 10)
    b += ell(0, -170, 74, 18, "#fff")
    if boil: b += "".join(circ(a, c, d, "#fff") for a, c, d in ((-46, -196, 36), (0, -222, 48), (48, -196, 36), (-80, -170, 24), (84, -160, 26))) + path("M-80 -166 Q-100 -90 -80 -70 Q-66 -100 -60 -150 Z", "#fff")
    b += face(0, -80, 52, mood)
    return g(x, y, s, 1, b)


def porridgepan(x, y, s=1.0, mood="smile", boil=False, lid=True):
    b = path("M-110 -110 Q-116 -10 -80 0 H80 Q116 -10 110 -110 Z", "#a8684a") + rect(-118, -128, 236, 28, "#8a5038", 12) + line("M-116 -80 h-40 M116 -80 h40", "#8a5038", 18)
    b += ell(0, -128, 100, 20, "#f2d890")
    if lid: b += g(0, -150 - (30 if boil else 0), 1, 1, path("M-112 0 Q0 -74 112 0 Z", "#c8805a") + circ(0, -44, 20, "#8a5038"), -7 if boil else 0)
    if boil: b += "".join(circ(a, c, d, "#f2d890") for a, c, d in ((-80, -140, 24), (-30, -150, 18), (40, -146, 26), (94, -128, 18), (116, -90, 14)))
    b += face(0, -56, 48, mood)
    return g(x, y, s, 1, b)


def stove(y=560):
    b = rect(0, 0, 1600, 900, "#ffe9c9") + "".join(rect(a, c, 118, 78, "#fff6e0", 6, 'stroke="#e8c89a" stroke-width="4"') for c in range(60, y - 100, 82) for a in range(2, 1600, 122))
    b += rect(200, y, 1200, 340, "#e8ecf2", 18) + rect(180, y - 18, 1240, 46, "#6a6a78", 14) + rect(300, y + 90, 300, 190, "#8a8e9a", 20) + rect(340, y + 130, 220, 110, "#ffb04a", 14) + path(f"M370 {y+240} q30 -90 70 -20 q30 -90 60 -10 q20 -50 40 30 Z", "#ff7a3a")
    b += rect(0, 840, 1600, 60, "#d99a5e")
    return b


def saucer(x, y, s=1.0, col="#e0e8ff"):
    return g(x, y, s, 1, ell(0, 0, 90, 22, "#fff", 'stroke="#9ab0e0" stroke-width="6"') + ell(0, -4, 54, 11, col))


def jar(x, y, s=1.0, col="#d8486a"):
    return g(x, y, s, 1, rect(-50, -120, 100, 120, "#e8f4ff", 18, 'stroke="#a8c8e0" stroke-width="5"') + rect(-42, -92, 84, 84, col, 12) + path("M-56 -122 Q0 -160 56 -122 L50 -106 H-50 Z", "#fff") + line("M-50 -112 h100", RED, 8))


def glassdome(x, y, s=1.0):
    return g(x, y, s, 1, saucer(0, 0, 1.1, "#f2b830") + path("M-84 -4 Q-90 -200 0 -200 Q90 -200 84 -4 Z", "#dff2ff", 'opacity=".55" stroke="#8ab8d8" stroke-width="6"') + circ(0, -210, 16, "#8ab8d8") + line("M-54 -130 q8 -40 36 -50", "#fff", 10))


def flowerface(x, y, kind="daisy", s=1.0, mood="smile"):
    """A flower with a face on a stem; the head is at (x, y - 170 s)."""
    b = line("M0 0 Q-14 -80 0 -150", "#4a9a52", 13) + ell(-34, -70, 38, 14, "#6cbf72", 'transform="rotate(30 -34 -70)"') + ell(30, -42, 34, 13, "#6cbf72", 'transform="rotate(-30 30 -42)"')
    ring = lambda n, r, d, col: "".join(circ(f"{r*math.cos(2*math.pi*i/n):.0f}", f"{-170+r*math.sin(2*math.pi*i/n):.0f}", d, col) for i in range(n))
    if kind == "rose": b += ring(7, 48, 32, "#e0486a") + circ(0, -170, 50, "#ff8fa8")
    elif kind == "dandelion": b += ring(16, 56, 15, "#ffc820") + ring(10, 38, 20, "#ffd840") + circ(0, -170, 42, "#ffe870")
    elif kind == "cornflower": b += "".join(path(f"M0 -170 L{86*math.cos(a-.22):.0f} {-170+86*math.sin(a-.22):.0f} L{62*math.cos(a):.0f} {-170+62*math.sin(a):.0f} L{86*math.cos(a+.22):.0f} {-170+86*math.sin(a+.22):.0f} Z", "#4a7ae0") for a in (i * math.pi / 4 for i in range(8))) + circ(0, -170, 38, "#bcd0ff")
    elif kind == "pink": b += ring(11, 46, 22, "#ff7ab0") + circ(0, -170, 42, "#ffc0d8")
    elif kind == "forget": b += ring(5, 40, 30, "#7ab8f0") + circ(0, -170, 32, "#fff2a8")
    elif kind == "violet": b += ring(5, 40, 32, "#9a6ad8") + circ(0, -170, 34, "#e8d0ff")
    elif kind == "bell": b = line("M0 0 Q-20 -130 24 -214", "#4a9a52", 13) + ell(-30, -60, 36, 13, "#6cbf72", 'transform="rotate(30 -30 -60)"') + path("M-34 -146 Q-34 -230 24 -222 Q82 -230 82 -146 L92 -118 L68 -132 L52 -112 L28 -132 L4 -112 L-14 -132 L-42 -118 Z", "#7a9af0") + face(24, -168, 40, mood)
    elif kind == "tulip": b += path("M-56 -220 L-28 -194 L0 -228 L28 -194 L56 -220 Q64 -112 0 -112 Q-64 -112 -56 -220 Z", "#ff7a4a")
    elif kind == "lily": b += "".join(ell(0, -226, 24, 66, "#fff", f'stroke="#e0d0f0" stroke-width="4" transform="rotate({a} 0 -170)"') for a in range(0, 360, 60)) + circ(0, -170, 40, "#fff8e0")
    elif kind == "valley": b = line("M0 0 Q-10 -150 60 -220", "#4a9a52", 11) + ell(-30, -80, 30, 100, "#6cbf72", 'transform="rotate(-24 -30 -80)"') + "".join(path(f"M{a-26} {c} Q{a-26} {c-48} {a} {c-48} Q{a+26} {c-48} {a+26} {c} Q{a} {c-12} {a-26} {c} Z", "#fff", 'stroke="#c8d8c8" stroke-width="4"') for a, c in ((4, -92), (34, -146), (66, -176))) + face(34, -170, 24, mood)
    elif kind == "hyacinth": b += "".join(circ(a, c, 21, col) for a, c, col in ((0, -246, "#c890e0"), (-22, -222, "#a86ad0"), (22, -220, "#a86ad0"), (-34, -190, "#c890e0"), (34, -188, "#c890e0"), (-30, -152, "#a86ad0"), (30, -150, "#a86ad0"), (0, -128, "#c890e0"))) + circ(0, -180, 38, "#e8c8f4")
    elif kind == "narcissus": b += "".join(ell(0, -222, 26, 56, "#fff", f'stroke="#e8e0c0" stroke-width="4" transform="rotate({a} 0 -170)"') for a in range(0, 360, 60)) + circ(0, -170, 40, "#ffd830", 'stroke="#f08a1a" stroke-width="6"')
    else: b += ring(12, 52, 20, "#fff") + circ(0, -170, 40, "#ffd830")
    if kind not in ("bell", "valley"): b += face(0, -170, 38, mood)
    return g(x, y, s, 1, b)


def rowan(x, y, s=1.0):
    return "".join(circ(x + a * s, y + c * s, 15 * s, "#e0483a") + circ(x + a * s - 4 * s, y + c * s - 4 * s, 4 * s, "#ffb0a0") for a, c in ((0, 0), (24, 8), (-22, 10), (8, 28), (-12, 34), (30, 32)))


def net(x, y, w=420, h=110):
    b = "".join(line(f"M{x-w/2+i*w/10} {y-h} L{x-w/2+i*w/10-40} {y+20}", "#8a7a5a", 4) for i in range(11))
    b += "".join(line(f"M{x-w/2-j*10} {y-h+j*h/4} H{x+w/2-j*10}", "#8a7a5a", 4) for j in range(5))
    return b


def cottage(x, y, s=1.0, roof="#c8523a", snow=False):
    b = rect(-150, -170, 300, 170, "#d89a58", 10) + "".join(line(f"M-150 {c} H150", "#b87a42", 5) for c in (-130, -90, -50)) + path("M-184 -160 L0 -290 L184 -160 Z", "#fff" if snow else roof) + rect(-52, -126, 80, 76, "#ffe27a", 10, 'stroke="#fff" stroke-width="9"') + line("M-12 -126 v76 M-52 -88 h80", "#fff", 6)
    b += rect(60, -108, 62, 108, "#8a5a3a", 10) + rect(80, -290, 40, 80, "#a8583a", 4) + (ell(100, -292, 30, 12, "#fff") + ell(0, -4, 200, 22, "#fff") if snow else "")
    return g(x, y, s, 1, b)


def drum(x, y, s=1.0):
    return g(x, y, s, 1, rect(-80, -110, 160, 100, "#e0483a", 18) + ell(0, -110, 80, 24, "#fff4d8", 'stroke="#e0a020" stroke-width="8"') + line("M-76 -96 L-40 -22 L0 -96 L40 -22 L76 -96", GOLD, 6) + line("M-70 -190 L-20 -118 M70 -190 L20 -118", "#a8744a", 10) + circ(-72, -192, 12, "#a8744a") + circ(72, -192, 12, "#a8744a"))


def trumpet(x, y, s=1.0, flip=1):
    return g(x, y, s, flip, line("M0 0 H100 M30 0 q0 40 36 30", "#f2b830", 16) + path("M96 -8 L160 -42 V42 L96 8 Z", "#f2b830") + "".join(rect(a, -26, 10, 20, "#c8861a", 4) for a in (30, 50, 70)))


def toyroom(seed=1):
    b = room("#fde2ea", "#d9a066", 690, True, 1180)
    r = R(seed)
    return b + "".join(circ(r.randint(0, 1100), r.randint(60, 560), 9, "#fff", 'opacity=".7"') for _ in range(40))


def bunting(y=70):
    b = line(f"M0 {y} Q400 {y+90} 800 {y} T1600 {y}", "#a8744a", 5)
    for i, x in enumerate(range(80, 1600, 150)):
        t = (x % 800) / 800
        yy = y + (1 if x < 800 else -1) * 180 * t * (1 - t)
        b += path(f"M{x-34} {yy:.0f} H{x+34} L{x} {yy+70:.0f} Z", ("#ff8fa8", "#ffd36b", "#6cbf72", "#8fb4f0")[i % 4])
    return b


def sofa(x, y, s=1.0, col="#6cbf9a"):
    return g(x, y, s, 1, rect(-240, -230, 480, 150, col, 50) + rect(-260, -130, 520, 90, "#5aa886", 30) + rect(-286, -170, 70, 150, col, 30) + rect(216, -170, 70, 150, col, 30) + rect(-230, -44, 28, 44, "#8a5a3a", 6) + rect(202, -44, 28, 44, "#8a5a3a", 6))


def river(y=560, bank=True):
    b = water(y, "#8ccde0", "#5aaac8")
    if bank: b += path(f"M0 {y+190} Q300 {y+140} 520 {y+210} Q640 {y+260} 620 900 H0 Z", "#a8d878")
    return b


def rooftop(y=620):
    b = path(f"M-20 {y+60} L800 {y-120} L1620 {y+60} V900 H-20 Z", "#c8624a") + "".join(line(f"M{a} {y+80+(i%2)*40} q50 34 100 0", "#a84a38", 7) for i, c in enumerate(range(0, 2)) for a in range(0, 1600, 110))
    return b + line(f"M-20 {y+60} L800 {y-120} L1620 {y+60}", "#8a3a2a", 22)


def chimney(x, y, s=1.0):
    return g(x, y, s, 1, rect(-60, -170, 120, 190, "#d8886a", 6) + "".join(line(f"M-60 {c} H60", "#a85a42", 5) for c in (-130, -88, -46)) + rect(-76, -196, 152, 34, "#8a4a38", 8) + ell(0, -250, 44, 30, "#fff", 'opacity=".8"') + ell(30, -310, 56, 36, "#fff", 'opacity=".6"'))


def bread(x, y, s=1.0):
    return g(x, y, s, 1, path("M-80 0 Q-96 -90 0 -92 Q96 -90 80 0 Z", "#b8783a") + path("M-60 -6 Q-70 -68 0 -70 Q70 -68 60 -6 Z", "#e8c080") + "".join(circ(a, c, 5, "#c89050") for a, c in ((-24, -36), (8, -50), (30, -26), (-4, -18))))


def crumbs(seed, n, x0, x1, y0, y1, col="#f2d078"):
    r = R(seed)
    return "".join(circ(r.randint(x0, x1), r.randint(y0, y1), r.randint(5, 11), col, 'stroke="#c89040" stroke-width="2"') for _ in range(n))


def kitchen(seed=1, wx=1160):
    b = room("#fff0d0", "#d99a5e", 690, True, wx)
    return b + rect(90, 230, 460, 22, "#a8744a", 6) + jar(160, 230, .8) + jar(290, 230, .8, "#f2a830") + jar(420, 230, .8, "#8a5ac8")


def snowbg(seed=5, y=640):
    r = R(seed)
    b = path(f"M0 {y-60} Q400 {y-160} 800 {y-60} T1600 {y-80} V900 H0 Z", "#dce8f6")
    b += "".join(pine(x, y + r.randint(-30, 20), r.randint(240, 380), "#4a8a6a", True) for x in (90, 260, 1340, 1500))
    return b + snowfall_ground(y + 40) + "".join(circ(r.randint(0, 1600), r.randint(0, 640), r.randint(4, 9), "#fff") for _ in range(90))


def pyramid(x, y, s=1.0):
    return g(x, y, s, 1, path("M-170 0 L0 -200 L170 0 Z", "#e8c070") + path("M0 -200 L170 0 L40 0 Z", "#c89a50"))


def palm(x, y, h=300):
    b = line(f"M{x} {y} q30 {-h*.6} 6 {-h}", "#a8744a", 24)
    return b + "".join(line(f"M{x+6} {y-h} q{a*.6} {c-50} {a} {c}", "#4aa968", 22) for a, c in ((-130, 30), (-100, -30), (-20, -80), (90, -50), (130, 20)))


def monkey(x, y, s=1.0, flip=1):
    C, M = "#a8704a", "#f2d0a8"
    b = line("M-30 10 Q-120 60 -100 -20 Q-90 -50 -70 -30", C, 16) + ell(0, 0, 46, 54, C) + ell(4, 8, 28, 36, M) + line("M-20 -30 L-60 -90 M24 -30 L50 -100 M-20 44 l-24 40 M20 44 l24 40", C, 18)
    b += circ(10, -84, 42, C) + circ(-34, -86, 17, M) + circ(54, -86, 17, M) + ell(10, -76, 30, 28, M) + eye(0, -88, 8) + eye(24, -88, 8) + smile(12, -68, 12, 4)
    return g(x, y, s, flip, b)
