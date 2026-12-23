#!/usr/bin/env python3
"""The illustrations of A Gentle Creature: art/*.svg (1600x900) and the two covers (3000x3000). Flat colour figures, lamp-lit Petersburg rooms of the 1870s.
The same people look the same everywhere: the narrator (the pawnbroker) tall, lean, dark-haired, dark moustache, a dark frock coat; the Gentle One slight, fair-haired,
in a soft blue-grey dress; Lukerya the servant in a head-scarf; the aunts (one stout, one thin and old), the stout shopkeeper, the officer Yefimovich, Dr Schroeder.
The suicide is never shown: only an open window, an icon on a table, an empty room, a crowd seen from behind. Run in this folder: it writes art/*.svg (render.py makes the PNGs)."""
import math, os
import artlib
from artlib import *

# ---------------------------------------------------------------- the people
def narr(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#2c2c38")
    return man(x, y, s, flip, hair="#2e2420", style="short", moust="#2e2420", tall=1.04, wide=.92, **k)


def girl(x, y, s=1.0, flip=1, **k):
    k.setdefault("dress", "#74829c")
    return woman(x, y, s * .93, flip, hair="#e4cf94", style="long", **k)


def lukerya(x, y, s=1.0, flip=1, **k):
    k.setdefault("dress", "#7a5a44")
    return woman(x, y, s, flip, hair="#4a3a30", style="scarf", wide=1.15, **k)


def aunt_stout(x, y, s=1.0, flip=1, **k):
    k.setdefault("dress", "#5a3a52")
    return woman(x, y, s, flip, hair="#5a4a42", style="bun", wide=1.5, **k)


def aunt_thin(x, y, s=1.0, flip=1, **k):
    k.setdefault("dress", "#2e2e3a")
    return woman(x, y, s, flip, hair="#a8a8a8", style="bun", wide=.85, tilt=-3, **k)


def merchant(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#33432f")
    return man(x, y, s, flip, hair="#3a2a1c", style="short", beard=("#3a2a1c", 70), wide=1.55, **{"chain": True, **k})


def yefim(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#2a3a6a")
    return man(x, y, s, flip, hair="#4a3020", style="short", moust="#4a3020", wide=.98, **k)


def doctor(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#26262c")
    return man(x, y, s, flip, hair="#d0d0c8", style="bald", beard=("#d0d0c8", 60), wide=1.14, **k)


def hussar(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#7a2230")
    return man(x, y, s, flip, hair="#2a1c18", style="short", moust="#2a1c18", wide=.95, **k)


def widow(x, y, s=1.0, flip=1, **k):
    k.setdefault("dress", "#202026")
    return woman(x, y, s, flip, hair="#9a9a9a", style="scarf", wide=1.1, tilt=3, **k)


def nurse(x, y, s=1.0, flip=1, **k):
    k.setdefault("dress", "#e4e4e0")
    return woman(x, y, s, flip, hair="#6a5040", style="scarf", wide=1.05, **k)


def child_(x, y, s=1.0, flip=1, col="#9a5a4a"):
    return child(x, y, s, flip, col, "#c8a060")


# ---------------------------------------------------------------- things
def chair(x, y, s=1.0, col="#4a2e1c", flip=1):
    return g(rect(-40, -90, 80, 14, col, 5) + rect(-38, -76, 10, 76, col) + rect(28, -76, 10, 76, col) + rect(-42, -200, 12, 118, col, 5), x, y, s, flip)

def sea(y, h=H, cols=("#2f78a8", "#1a4a78"), seed=3, foam=.5, calm=True):
    r = R(seed)
    b = vgrad(0, y, W, h - y, *cols)
    for i in range(26):
        yy = r.uniform(y + 8, h - 6)
        x = r.uniform(-40, W)
        L = r.uniform(40, 140) * (1 + (yy - y) / 200)
        b += path(f"M{x:.0f} {yy:.0f} q{L/4:.0f} {-6 if calm else -16} {L/2:.0f} 0 t{L/2:.0f} 0", "none", "#e8f2f8", 3, op(f"{foam * r.uniform(.4, 1):.2f}"))
    return b

def cypress(x, base, h, col="#2f4a34"):
    return path(f"M{x} {base} C{x-h*.16:.0f} {base-h*.4:.0f} {x-h*.1:.0f} {base-h*.8:.0f} {x} {base-h} C{x+h*.1:.0f} {base-h*.8:.0f} {x+h*.16:.0f} {base-h*.4:.0f} {x} {base} Z", col)

def vine(seed, x0=0, x1=W, y0=0, y1=600):
    r = R(seed)
    b = ""
    for _ in range(90):
        b += ell(r.uniform(x0, x1), r.uniform(y0, y1), r.uniform(40, 80), r.uniform(26, 48), r.choice(["#3f5e34", "#56743c", "#34502c", "#6a8a44"]))
    for _ in range(14):
        x, y = r.uniform(x0 + 60, x1 - 60), r.uniform(y0 + 160, y1 - 40)
        b += line(x, y - 30, x, y, "#3a2a1c", 4) + "".join(circ(x + dx * 9 + (j % 2) * 4, y + j * 11, 11, "#2c1e3c") + circ(x + dx * 9 + (j % 2) * 4 - 3, y + j * 11 - 3, 3, "#6a5a88", op(.7)) for j, dx in enumerate((-1, 1, -1, 1, 0)))
    return b

def bed(x, y, s=1.0, quilt="#6a2c34", sheet="#e6dfcf", flip=1):
    return g(rect(-180, -120, 360, 34, "#4a2e1c", 6) + rect(-190, -190, 16, 190, "#4a2e1c") + rect(174, -150, 16, 150, "#4a2e1c") + rect(-170, -150, 340, 70, sheet, 14)
             + path("M-60 -140 C-20 -170 140 -170 170 -140 L170 -86 L-60 -86 Z", quilt) + ell(-120, -154, 52, 20, "#f4efe2"), x, y, s, flip)


def sofa(x, y, w=380, col="#5a2e34", flip=1):
    return g(rect(-w / 2, -150, w, 120, col, 22) + rect(-w / 2 - 22, -118, 52, 118, col, 18) + rect(w / 2 - 30, -118, 52, 118, col, 18) + rect(-w / 2 + 20, -60, w - 40, 56, "#6e3a40", 14), x, y, 1, flip)


def counter(x, y, w, grille=True):
    b = rect(x, y, w, 300, "#5a3a24") + rect(x - 14, y - 16, w + 28, 26, "#7a5230") + "".join(rect(x + 16 + i * 140, y + 24, 108, 230, "#4a2e1c", 4) for i in range(int(w // 140)))
    if grille:
        b += rect(x - 6, y - 270, w + 12, 12, "#2a1a10") + "".join(line(x + 20 + i * 44, y - 260, x + 20 + i * 44, y - 16, "#2a1a10", 5) for i in range(int(w // 44)))
    return b


def shelves(x, y, w, h, seed=2):
    r = R(seed)
    b = rect(x, y, w, h, "#3a281c")
    for k in range(4):
        yy = y + k * h / 4
        b += rect(x, yy, w, 12, "#6a4a2c")
        for j in range(int(w // 70)):
            cx = x + 20 + j * 70 + r.uniform(-6, 6)
            b += rect(cx, yy - r.uniform(34, 62), r.uniform(38, 58), 52, r.choice(["#8a7a5a", "#6a5a4a", "#9a6a4a", "#7a8a8a", "#a89870"]), 4) if k > 0 else ""
    return b


def shrine(x, y, s=1.0, lit=True):
    """The icon-case with its little red lamp; (x, y) = bottom centre."""
    b = rect(-110, -330, 220, 330, "#3a2414", 8) + rect(-96, -316, 192, 290, "#5a3a1c")
    for i, (ix, iy) in enumerate(((-52, -270), (52, -270), (0, -170))):
        b += rect(ix - 38, iy - 10, 76, 100, "#c8a050", 6) + rect(ix - 30, iy - 2, 60, 84, "#6a4a30") + circ(ix, iy + 30, 14, "#d8b090") + path(f"M{ix-26} {iy+84} C{ix-20} {iy+50} {ix+20} {iy+50} {ix+26} {iy+84} Z", "#2a3a6a")
    b += line(0, -330, 0, -380, "#8a6a30", 3) + path("M-14 -378 L14 -378 L8 -352 L-8 -352 Z", "#a02830") + circ(0, -362, 5, "#ffd070")
    return (glow(x, y - 360 * s, 280 * s, "#ff7a50", .45) if lit else "") + g(b, x, y, s)


def madonna(x, y, s=1.0, rot=0):
    b = rect(-70, -90, 140, 180, "#c8b06a", 10) + rect(-56, -76, 112, 152, "#5a3a24") + circ(0, -34, 22, "#d8b090") + circ(0, -34, 30, "none", f'stroke="{GOLD}" stroke-width="3"')
    b += path("M-34 76 C-30 6 30 6 34 76 Z", "#2a3a6a") + circ(8, 22, 11, "#e0b898") + path("M-56 -76 L56 -76 L56 76 L-56 76 Z", "none", GOLD, 3)
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">{b}</g>'


def newspaper(x, y, w=220, h=280, rot=0, title="ГОЛОС"):
    b = rect(0, 0, w, h, "#ece4cc", 3, 'stroke="#b8ac8a" stroke-width="2"') + rect(12, 12, w - 24, 38, "#2a2420") + \
        f'<text x="{w/2}" y="42" font-size="30" font-weight="700" text-anchor="middle" fill="#ece4cc" font-family="Georgia, serif">{title}</text>'
    b += "".join(line(14, 66 + i * 14, w - 14 - (i % 4) * 18, 66 + i * 14, "#5a5046", 2, op(.65)) for i in range(int((h - 80) / 14)))
    b += rect(w * .1, h * .52, w * .8, h * .28, "none", 0, 'stroke="#2a2420" stroke-width="2"')
    return f'<g transform="translate({x} {y}) rotate({rot})">{b}</g>'


def coins(x, y, n=3):
    return "".join(ell(x + i * 22, y - (i % 2) * 6, 17, 6, "#d8b050") + ell(x + i * 22, y - (i % 2) * 6 - 3, 17, 6, "#f0d070") for i in range(n))


def revolver(x, y, s=1.0, flip=1):
    return g(path("M-40 -4 L26 -4 L26 -22 L-14 -22 L-14 -30 L-44 -30 L-44 -12 Z M-12 -4 L-4 28 L18 28 L12 -4 Z", INK) + rect(-44, -30, 70, 6, "#4a4a52"), x, y, s, flip)


def hat_(x, y, s=1.0, col="#1c1c22"):
    return g(ell(0, 0, 54, 10, col) + rect(-30, -44, 60, 44, col, 6) + rect(-30, -14, 60, 8, "#3a3a44"), x, y, s)


def clock(x, y, s=1.0, pend=True):
    b = rect(-60, -10, 120, 360, "#4a2e1c", 10) + circ(0, 70, 48, "#efe6d2") + circ(0, 70, 48, "none", 'stroke="#2a1a10" stroke-width="6"')
    b += line(0, 70, 0, 38, INK, 5) + line(0, 70, 24, 78, INK, 4)
    b += "".join(line(40 * math.sin(a * math.pi / 6), 70 - 40 * math.cos(a * math.pi / 6), 46 * math.sin(a * math.pi / 6), 70 - 46 * math.cos(a * math.pi / 6), INK, 2) for a in range(12))
    if pend:
        b += rect(-34, 150, 68, 170, "#2a1a10", 6) + line(0, 130, 6, 280, "#c8a050", 5) + circ(6, 290, 22, "#d8b050")
    return g(b, x, y, s)


def stove(x, y, s=1.0):
    return g(rect(-90, -330, 180, 330, "#d8d4c4", 6) + rect(-90, -330, 180, 18, "#b8b4a4") + rect(-40, -200, 80, 90, "#3a3a3a", 8) + "".join(rect(-90, -330 + k * 66, 180, 5, "#b8b4a4") for k in range(1, 5)), x, y, s)


def snow_fall(seed, n=90, w=W, h=H):
    r = R(seed)
    return "".join(circ(r.uniform(0, w), r.uniform(0, h), r.uniform(2, 5), "#f4f6fa", op(f"{r.uniform(.4, .9):.2f}")) for _ in range(n))


def bedc(x, y, s=1.0, flip=1, quilt="#6a6a7a", sheet="#cfc9bc"):
    """An iron cot."""
    b = rect(-160, -110, 320, 24, "#2a2a30") + rect(-170, -170, 10, 170, "#2a2a30") + rect(160, -150, 10, 150, "#2a2a30") + rect(-150, -130, 300, 40, sheet, 10)
    b += path("M-40 -138 C0 -158 120 -158 150 -134 L150 -92 L-40 -92 Z", quilt) + ell(-110, -142, 42, 16, "#efe9dc")
    return g(b, x, y, s, flip)


def table_cloth(x, y, w, cloth="#e9e2d0", h=190):
    return table(x, y, w, h, cloth)


def stool(x, y, s=1.0, col="#4a2e1c"):
    return g(rect(-34, -80, 68, 12, col, 4) + rect(-30, -68, 8, 68, col) + rect(22, -68, 8, 68, col), x, y, s)


def door_(x, y, w, h, col="#4a3024", open_=False):
    b = rect(x, y, w, h, "#2a1a14", 4) + rect(x + 10, y + 10, w - 20, h - 10, col)
    if open_:
        b = rect(x, y, w, h, "#2a1a14", 4) + rect(x + 10, y + 10, w - 20, h - 10, "#ffd890") + glow(x + w / 2, y + h * .6, w * 1.4, "#ffd890", .4) + path(f"M{x+10} {y+10} L{x+w*.28:.0f} {y+30} L{x+w*.28:.0f} {y+h} L{x+10} {y+h} Z", col)
    else:
        b += rect(x + 22, y + 24, w - 44, h * .36, "none", 0, 'stroke="#2a1a14" stroke-width="4"') + circ(x + w - 24, y + h * .55, 7, GOLD)
    return b


def lamp_wall(x, y, s=1.0):
    return glow(x, y, 380 * s, "#ffc873", .5) + g(path("M-20 30 L20 30 L26 -20 L-26 -20 Z", "#c8603c") + circ(0, 0, 12, "#ffe8a0") + rect(-4, 30, 8, 30, "#8a6a30"), x, y, s)


def ledger(x, y, s=1.0):
    return g(rect(-60, -10, 120, 18, "#3a2a1c", 3) + rect(-56, -20, 112, 14, "#e8e0c8", 2) + line(-30, -14, 50, -14, "#5a4a3a", 2), x, y, s)


# ---------------------------------------------------------------- the pawnshop
def pawn_bg(night=False, lampon=True):
    b = wall("#58583f", "#4e4e38", "#3a2a20", 640)
    b += shelves(60, 250, 360, 330, 4) + shrine(1380, 640, 1.0)
    if night:
        b += rect(0, 0, W, H, "#0a0a18", e=op(.35))
    b += lamp_wall(760, 220, 1.2) if lampon else ""
    return b


def pawn_scene(item="earrings", flare=False, widow_=False):
    b = pawn_bg()
    b += narr(1060, 880, 1.7, -1, arm=[(-20, 70), (-60, 100)]) + counter(700, 640, 760)
    if item == "earrings":
        b += circ(780, 622, 9, "#d8d0b0") + circ(812, 622, 9, "#d8d0b0") + circ(850, 624, 13, "#c8a050") + line(850, 624, 880, 618, "#c8a050", 3)
    elif item == "jacket":
        b += path("M760 626 q40 -34 90 -6 q30 8 50 -4 l8 12 l-148 8 Z", "#8a7050")
    elif item == "amber":
        b += rect(770, 612, 80, 14, "#c88a2a", 6) + rect(846, 616, 24, 10, "#e8e0c0", 3)
    elif item == "icon":
        b += madonna(840, 560, .75)
    elif item == "paper":
        b += newspaper(760, 340, 250, 300, -4)
    pg = girl(480, 900, 1.75, 1, arm=[(30, 60), (70, 40)], tilt=3 if not flare else -6)
    b += pg
    if flare:
        b += ell(585, 450, 30, 22, "#e87a6a", op(.35))
    return b


def pawn_earrings():
    return pawn_scene("earrings")


def pawn_jacket():
    return pawn_scene("jacket", flare=True)


def pawn_amber():
    return pawn_scene("amber", flare=True)


def pawn_voice():
    b = pawn_bg()
    b += narr(560, 900, 1.7, 1, arm=[(30, 60), (90, 40)]) + newspaper(780, 380, 260, 320, 6) + girl(1160, 900, 1.75, -1, arm=[(-20, 60), (-40, 80)], tilt=8)
    b += ell(1150, 470, 30, 22, "#e87a6a", op(.35))
    return b


def pawn_icon():
    b = pawn_bg()
    b += narr(1070, 880, 1.7, -1, arm=[(-20, 70), (-50, 90)]) + counter(700, 640, 760) + madonna(900, 540, 1.1)
    b += girl(470, 900, 1.75, 1, arm=[(30, 60), (70, 50)], tilt=2) + shrine(1380, 640, 1.0)
    return b


def lukerya_bribed():
    b = rect(0, 0, W, H, "#2a2420") + vgrad(0, 0, W, 700, "#2e2a24", "#4a3c2c") + stove(300, 700, 1.3) + door_(1180, 160, 220, 520) + rect(0, 700, W, 200, "#2a1c14")
    b += lamp_wall(760, 260, 1.0) + g(rect(-30, -60, 60, 60, "#6a6a70", 6) + rect(-34, -66, 68, 8, "#8a8a90"), 540, 760, 1.2)
    b += narr(560, 900, 1.7, 1, arm=[(40, 60), (110, 70)]) + lukerya(980, 900, 1.65, -1, arm=[(-30, 60), (-90, 70)]) + coins(818, 600, 3)
    return b


# ---------------------------------------------------------------- the aunts, the gate
def aunts_shopkeeper():
    b = wall("#6a5a4a", "#5c4c3c", "#3a281e", 640) + window(1180, 140, 260, 340, ("#8a98a8", "#c8ccd0"), rain=False, seed=7, curtain="#7a5a50", garden=False)
    b += table_cloth(720, 600, 640, "#d8cfba") + samovar(900, 590, 1.0) + g(rect(-40, -10, 80, 30, "#e8d8a0", 4) + rect(-30, -24, 60, 18, "#c88a4a", 3), 620, 590, 1.2) + glow(720, 440, 520, "#ffc873", .25)
    b += merchant(380, 900, 1.8, 1, sit=True, seat="#5a3a24", arm=[(40, 60), (110, 50)]) + girl(1010, 900, 1.7, -1, sit=True, seat="#5a3a24", tilt=10, arm=[(-20, 60), (-40, 80)])
    b += aunt_stout(1330, 900, 1.6, -1, arm=[(-20, 60), (-30, 100)]) + child_(110, 900, 2.4) + child_(220, 900, 2.0, col="#5a7a8a") + aunt_thin(1480, 900, 1.5, -1)
    return b


def gate_bg(dusk=True):
    b = vgrad(0, 0, W, 620, "#2a2e4a", "#6a5a6a") if dusk else vgrad(0, 0, W, 620, "#8aa0b8", "#d8d0c0")
    b += rect(0, 0, 400, 900, "#5a4a42") + rect(1200, 0, 400, 900, "#5a4a42") + path("M400 900 L400 330 Q800 60 1200 330 L1200 900 Z", "#1c1620")
    b += "".join(rect(8 + (i % 2) * 40, 40 + i * 70, 180, 8, "#3a2e2a", e=op(.6)) for i in range(12)) + "".join(rect(1210 + (i % 2) * 40, 40 + i * 70, 180, 8, "#3a2e2a", e=op(.6)) for i in range(12))
    b += rect(0, 770, W, 130, "#3a342e") + "".join(path(f"M{x} 770 l60 130", "none", "#2a2420", 3) for x in range(0, W, 140))
    b += glow(800, 200, 460, "#ffd890", .5) + g(rect(-20, 0, 40, 60, "#ffd890", 4) + rect(-26, -8, 52, 10, "#3a2a1c") + line(0, -8, 0, -60, "#3a2a1c", 4), 800, 200, 1.0)
    b += "".join(circ(x, 560, 3, "#3a2e2a") for x in range(0, 0))
    return b


def gate_proposal():
    b = gate_bg()
    b += narr(560, 900, 1.8, 1, arm=[(30, 60), (90, 40)]) + girl(940, 900, 1.75, -1, arm=[(-10, 60), (-30, 90)], tilt=4) + lukerya(1190, 900, 1.5, -1, arm=[(-20, 70), (-30, 100)])
    return b


def wait_thinking():
    b = gate_bg()
    b += girl(760, 980, 2.7, 1, arm=[(20, 70), (60, 20)], tilt=-5) + narr(1250, 900, 1.5, -1, arm=[(-20, 70), (-30, 100)], tilt=4)
    b += "".join(circ(1010 + i * 22, 300 - i * 34, 6 + i * 4, "none", 'stroke="#f4efe0" stroke-width="3" opacity=".6"') for i in range(3))
    return b


def aunts_roubles():
    b = wall("#6a5a4a", "#5c4c3c", "#3a281e", 640) + frame(180, 160, 190, 150, "#5a4a60") + rect(1120, 170, 220, 300, "#2a1c14", 4)
    b += table_cloth(800, 620, 520, "#d8cfba") + lamp(700, 612, 1.0, "#c8603c")
    b += aunt_stout(450, 900, 1.7, 1, arm=[(30, 60), (90, 40)]) + aunt_thin(1240, 900, 1.6, -1, arm=[(-30, 60), (-90, 50)]) + narr(880, 900, 1.75, -1, arm=[(-30, 60), (-90, 60)])
    b += coins(560, 540, 3) + coins(1040, 550, 3) + child_(120, 900, 2.0) + child_(1480, 900, 2.2, col="#5a7a8a")
    return b


def system_money():
    b = wall("#58583f", "#4e4e38", "#3a2a20", 640) + shrine(1400, 640, .9) + lamp_wall(760, 200, 1.1)
    b += table_cloth(800, 620, 700, "#4a3a2a") + ledger(640, 616, 1.4) + coins(900, 600, 7) + coins(960, 580, 5)
    b += narr(380, 900, 1.8, 1, arm=[(30, 70), (90, 20)]) + girl(1180, 980, 2.5, -1, arm=[(-10, 60), (-30, 90)], tilt=4)
    return b


def the_smile():
    b = wall("#58583f", "#4e4e38", "#3a2a20", 640) + door_(660, 150, 300, 560, "#4a3024", True) + shrine(260, 640, .9) + lamp_wall(1250, 250, 1.0)
    b += narr(1130, 900, 1.8, -1, arm=[(-20, 70), (-60, 90)]) + girl(560, 900, 1.8, 1, arm=[(20, 60), (50, 90)], tilt=-3)
    b += path("M560 345 q14 10 28 0", "none", "#8a4a3a", 4)
    return b


def marriage_rooms():
    b = wall("#58583f", "#4e4e38", "#3a2a20", 640) + rect(790, 0, 20, 660, "#2a1a14")
    b += counter(120, 640, 460) + shrine(700, 640, .85) + girl(310, 900, 1.6, 1, arm=[(30, 60), (60, 40)])
    b += rect(900, 160, 280, 420, "#4a3020", 6) + rect(912, 172, 256, 396, "#5a3a24") + line(1040, 172, 1040, 568, "#2a1a10", 4) + circ(1020, 380, 6, GOLD) + circ(1060, 380, 6, GOLD)
    b += bed(1400, 800, 1.0, quilt="#5a5a6a") + table_cloth(1120, 640, 220, "#cfc6b0", 150) + narr(1000, 900, 1.7, 1, sit=True, seat="#4a2e1c", arm=[(30, 60), (70, 40)])
    b += glow(1100, 400, 500, "#ffc873", .25)
    return b


def silent_table():
    b = wall("#58583f", "#4e4e38", "#3a2a20", 640) + clock(1380, 320, 1.0) + lamp_wall(760, 200, 1.0)
    b += table_cloth(800, 640, 900, "#e9e2d0", 200) + samovar(800, 630, 1.2) + cup(520, 630, 1.4) + cup(1080, 630, 1.4) + glow(800, 520, 520, "#ffc873", .3)
    b += narr(260, 900, 1.75, 1, sit=True, seat="#4a2e1c", arm=[(30, 60), (80, 50)]) + girl(1360, 900, 1.7, -1, sit=True, seat="#4a2e1c", tilt=-6, arm=[(-30, 60), (-60, 50)])
    return b


def crimea_dream():
    b = vgrad(0, 0, W, 600, "#9ac8e8", "#f6e8c0") + sea(380, 560, cols=("#6ab0d0", "#3a88b0"), seed=12) + hill(520, "#9aa860", 13, 24) + hill(600, "#7a9050", 14, 20) + vgrad(0, 600, W, 300, "#7a9050", "#4a5a2c")
    b += path("M0 330 C240 190 520 260 780 150 C1000 80 1220 180 1600 90 L1600 330 Z", "#8a98a0", e=op(.8))
    b += house(1100, 640, 1.2, "#efe6d0", "#b05a3a", lit=False) + "".join(line(x, 700, x + 80, 870, "#5a7a30", 6) for x in range(60, 1000, 60)) + vine(21, 40, 960, 700, 880)
    b += cypress(840, 700, 260) + cypress(900, 700, 220) + tree(1420, 730, 200, leaf=("#6a8a44", "#7a9a4a", "#5a7a38"))
    b += path("M0 0 L1600 0 L1600 900 L0 900 Z M60 60 L60 840 L1540 840 L1540 60 Z", "#14100e", e='fill-rule="evenodd" opacity=".85"')
    b += g(narr(0, 0, 1, 1, arm=[(10, 70), (30, 60)]), 120, 840, .55) + g(girl(0, 0, 1, 1), 1480, 840, .5, -1)
    return b


def pacing_blame():
    b = wall("#4a4a38", "#404034", "#2a2018", 660) + window(1060, 120, 320, 440, ("#0e1230", "#2a2c58"), rain=False, seed=31, curtain="#5a2a34", garden=False) + clock(250, 300, 1.0)
    b += circ(1220, 240, 34, "#f4ecd0") + glow(1220, 240, 240, "#f4ecd0", .3) + lamp(800, 640, 1.0, "#c8603c") + table_cloth(800, 640, 280, "#3a3a44", 200)
    b += narr(560, 900, 1.9, 1, tilt=8, arm=[(20, 20), (24, -34)], arm2=[(-20, 50), (-40, 20)])
    b += g(narr(0, 0, 1, 1, coat="#000"), 1060, 900, 1.9, -1, op(.0)) if False else ""
    return b


# ---------------------------------------------------------------- the quarrels
def captains_widow():
    b = pawn_bg()
    b += girl(1050, 880, 1.7, -1, arm=[(-20, 70), (-60, 100)]) + counter(700, 640, 760) + widow(430, 900, 1.7, 1, arm=[(30, 60), (80, 40)])
    b += circ(800, 612, 16, "#d8b050") + circ(800, 612, 16, "none", 'stroke="#8a6a30" stroke-width="3"') + path("M830 624 q30 -20 60 0", "none", "#d8b050", 6) + circ(900, 622, 8, "#c0392b")
    return b


def aunt_bribed():
    b = vgrad(0, 0, W, H, "#26242c", "#3a3030") + "".join(rect(x, 0, 14, 700, "#1e1c22", 0, op(.6)) for x in range(40, W, 160))
    b += "".join(path(f"M{100 + k * 40} {760 - k * 60} L{900 + k * 40} {760 - k * 60} L{900 + k * 40} {780 - k * 60} L{100 + k * 40} {780 - k * 60} Z", "#5a4e44") for k in range(4))
    b += rect(0, 760, W, 140, "#2a2420") + lamp_wall(1180, 260, 1.1)
    b += narr(520, 900, 1.8, 1, arm=[(30, 60), (100, 70)]) + aunt_thin(1000, 900, 1.65, -1, arm=[(-30, 60), (-100, 70)]) + coins(752, 590, 3)
    return b


def foot_on_rug():
    b = wall("#58583f", "#4e4e38", "#3a2a20", 640) + window(1130, 110, 260, 340, ("#aab4c0", "#d8dcd8"), rain=False, seed=33, curtain="#5a3a44", garden=False) + frame(200, 160, 180, 140, "#5a4a60")
    b += rug(620, 840, 600, "#6a2a2c") + bed(560, 790, 1.3, quilt="#6a6a7a") + glow(700, 400, 480, "#ffc873", .2)
    b += girl(600, 880, 1.65, 1, sit=True, seat="#4a2e1c", tilt=-4, arm=[(30, 40), (70, 30)]) + narr(1160, 900, 1.8, -1, arm=[(-20, 70), (-30, 100)])
    b += ell(760, 890, 26, 8, "#1c1c22")
    return b


def behind_door():
    b = rect(0, 0, W, H, "#14121a") + rect(0, 560, W, 340, "#1a1612")
    b += rect(880, 90, 560, 700, "#6a5a48") + rect(900, 110, 520, 660, "#c8a870") + glow(1160, 440, 560, "#ffd890", .45) + rect(900, 110, 520, 660, "#e8c890", e=op(.3))
    b += table_cloth(1160, 600, 300, "#e9e2d0", 160) + girl(1010, 760, 1.15, 1, sit=True, seat="#4a2e1c", arm=[(30, 40), (70, 30)]) + yefim(1330, 770, 1.15, -1, arm=[(-20, 70), (-50, 40)])
    b += path("M860 90 L900 110 L900 790 L860 790 Z", "#2a1a14") + path("M860 90 L760 130 L760 830 L860 790 Z", "#3a2418")
    b += narr(420, 900, 1.95, 1, tilt=-4, arm=[(20, 60), (60, 70)]) + rect(0, 0, 700, H, "#0a0810", e=op(.35))
    return b


def revolver_table():
    b = wall("#3e3e34", "#363630", "#241c14", 640) + window(1130, 110, 260, 340, ("#10163a", "#2a3868"), rain=False, seed=34, curtain="#4a2a34", garden=False)
    b += table_cloth(560, 640, 520, "#3a3a44", 190) + candle(430, 630, 1.4) + revolver(670, 616, 1.6) + glow(560, 500, 520, "#ffc873", .3)
    b += girl(420, 900, 1.75, 1, sit=True, seat="#4a2e1c", tilt=4, arm=[(30, 50), (70, 40)]) + bed(1200, 800, 1.3, quilt="#4a4a5a")
    b += narr(1130, 870, 1.5, 1, coat="#6a6a7a", sit=True, tilt=-8, arm=[(20, 50), (40, 80)]) if False else ""
    b += g(ell(0, 0, 70, 24, "#2c2c38") + circ(-90, -10, 26, "#e4b89a"), 1250, 640, 1.3)
    return b


def waking_morning():
    b = wall("#7a7460", "#6e6854", "#4a3a2c", 620) + window(1080, 90, 300, 440, ("#d8e2e8", "#f6ecd2"), rain=False, seed=35, curtain="#7a5a50", garden=False)
    b += path("M1080 530 L1380 530 L1100 900 L700 900 Z", "#fff0c8", e=op(.18)) + bed(480, 800, 1.5, quilt="#5a5a6a")
    b += g(circ(0, 0, 30, "#e4b89a") + path("M-32 -4 C-34 -40 30 -42 34 -6 C14 -20 -12 -18 -32 -4 Z", "#2e2420") + path("M-12 4 q10 -6 20 0", "none", INK, 3), 332, 556, 1.4)
    b += table_cloth(1010, 640, 300, "#cfc6b0", 150) + girl(1180, 880, 1.75, -1, tilt=-4, arm=[(-10, 70), (-14, 106)])
    return b


def eyes_closed():
    b = rect(0, 0, W, H, "#4a4a58") + vgrad(0, 0, W, H, "#5a5a68", "#2c2c38")
    b += path("M0 560 C400 500 1200 520 1600 580 L1600 900 L0 900 Z", "#d8d2c4") + ell(560, 560, 420, 130, "#efe9dc")
    b += ell(580, 520, 190, 150, "#e4b89a") + path("M400 470 C420 340 700 340 760 470 C700 420 520 430 400 470 Z", "#2e2420") + path("M470 500 q40 -18 80 0", "none", INK, 5) + path("M620 500 q40 -18 80 0", "none", INK, 5)
    b += path("M600 560 l-14 40 l32 4", "none", "#c8987a", 4) + path("M540 640 q50 20 100 0", "none", "#a8685a", 5)
    b += path("M1600 0 L1180 0 C1100 160 1000 280 900 340 C1000 420 1100 620 1050 900 L1600 900 Z", "#08060c", e=op(.55)) + circ(1220, 180, 70, "#08060c", op(.55))
    return b


def iron_bed_screen():
    b = wall("#58583f", "#4e4e38", "#3a2a20", 640) + counter(120, 640, 420, False) + shrine(660, 640, .8)
    sc = "".join(rect(980 + i * 120, 220, 114, 520, c, 4, 'stroke="#2a1a10" stroke-width="5"') + rect(996 + i * 120, 240, 82, 150, "#8a6a4a", 3, op(.4)) for i, c in enumerate(("#a07a4a", "#a88050", "#a07a4a")))
    b += bedc(1160, 880, 1.2, quilt="#6a6a7a") + sc + glow(800, 400, 520, "#ffc873", .22)
    b += narr(840, 900, 1.8, 1, arm=[(20, 70), (24, 114)], tilt=3) + girl(420, 900, 1.65, 1, sit=True, seat="#4a2e1c", arm=[(30, 50), (60, 40)], tilt=-3)
    return b


# ---------------------------------------------------------------- the illness, the winter
def nurse_bedside():
    b = wall("#6a6a5a", "#5e5e50", "#3a2a22", 640) + window(1130, 120, 260, 340, ("#aab4c0", "#d8dcd8"), rain=False, seed=36, curtain="#5a3a44", garden=False) + frame(200, 160, 180, 140, "#5a4a60")
    b += bedc(560, 800, 1.7, quilt="#8a7a9a") + g(circ(0, 0, 36, "#e4b89a") + path("M-40 -6 C-40 -50 36 -50 40 -6 C20 -20 -16 -20 -40 -6 Z", "#e4cf94"), 372, 528, 1.35)
    b += table_cloth(1000, 640, 200, "#cfc6b0", 150) + g(rect(-14, -50, 28, 50, "#8ab07a", 5) + rect(-8, -62, 16, 14, "#cfc6b0"), 960, 630, 1.0)
    b += nurse(860, 900, 1.7, 1, arm=[(20, 60), (50, 70)]) + lukerya(1230, 900, 1.65, -1, arm=[(-20, 70), (-30, 100)]) + narr(1450, 900, 1.7, -1, tilt=6, arm=[(-10, 70), (-20, 100)])
    return b


def theatre_buffet():
    b = wall("#6a3a3a", "#5c3030", "#2e1c18", 620) + "".join(g(rect(-8, -80, 16, 80, "#c8a050") + circ(0, -90, 22, "#ffe8a0") + glow(0, -90, 150, "#ffe8a0", .5), x, 300, 1.0) for x in (260, 800, 1340))
    b += "".join(g(table(0, 0, 220, 150, "#e9e2d0") + "".join(rect(-70 + i * 50, -34, 18, 34, "#9ab0a8", 3) for i in range(3)), x, 700, 1.0) for x in (420, 1180))
    b += hussar(700, 900, 1.8, 1, arm=[(30, 60), (110, 20)], tilt=-3) + hussar(1000, 900, 1.7, -1, coat="#2a3a6a", arm=[(-20, 70), (-30, 100)]) + hussar(1330, 900, 1.7, -1, coat="#7a2230", arm=[(-20, 70), (-30, 100)])
    b += narr(260, 900, 1.8, 1, coat="#2a3a5a", arm=[(20, 70), (30, 100)], tilt=-4) + hussar(1480, 900, 1.7, -1, coat="#3a4a2a", arm=[(-20, 70), (-30, 100)])
    return b


def her_little_table():
    b = wall("#58583f", "#4e4e38", "#3a2a20", 640) + window(1000, 100, 320, 440, ("#7a8aa0", "#c8d0d8"), rain=False, seed=37, curtain="#5a3a44", garden=False)
    b += snow_fall(5, 70, 1600, 560).replace('<circle', '<circle clip-path="none"') if False else ""
    b += g(snow_fall(5, 60, 320, 440), 1000, 100, 1.0) + shelves(80, 200, 300, 380, 6)
    b += table_cloth(1130, 640, 380, "#cfc6b0", 150) + lamp(1200, 630, 0.9, "#c8603c") + g(path("M0 0 q40 -20 90 0 l-10 16 l-80 0 Z", "#efe9dc"), 1000, 620, 1.0)
    b += girl(1060, 880, 1.75, 1, sit=True, seat="#4a2e1c", tilt=12, arm=[(30, 50), (80, 70)]) + table_cloth(380, 660, 360, "#3a3a44", 180) + ledger(380, 650, 1.4)
    b += narr(330, 900, 1.75, 1, sit=True, seat="#4a2e1c", tilt=-10, arm=[(30, 40), (50, 20)])
    return b


def april_sun():
    b = wall("#7a7460", "#6e6854", "#4a3a2c", 640) + window(560, 70, 480, 460, ("#bcd8f0", "#fff4d8"), rain=False, seed=38, curtain=None, garden=False)
    b += "".join(path(f"M{600 + i * 90} 520 L{680 + i * 90} 520 L{300 + i * 250} 900 L{120 + i * 250} 900 Z", "#fff0c0", e=op(.16)) for i in range(5)) + rug(800, 840, 640, "#6a2a2c")
    b += table_cloth(1280, 660, 280, "#cfc6b0", 150) + counter(60, 640, 360, False) + girl(1180, 900, 1.65, 1, sit=True, seat="#4a2e1c", tilt=10, arm=[(30, 50), (70, 70)]) + narr(300, 900, 1.8, 1, arm=[(30, 70), (60, 100)])
    return b


# ---------------------------------------------------------------- the last days
def dr_schroeder():
    b = wall("#58583f", "#4e4e38", "#3a2a20", 640) + window(1130, 110, 260, 340, ("#aab4c0", "#d8dcd8"), rain=False, seed=39, curtain="#5a3a44", garden=False) + frame(200, 160, 180, 140, "#5a4a60")
    b += rug(760, 840, 700, "#6a2a2c") + g(rect(-30, -40, 60, 40, "#26262c", 6) + rect(-40, -50, 80, 12, "#26262c", 4), 340, 640, 1.0) + table_cloth(340, 650, 300, "#cfc6b0", 150)
    b += doctor(700, 900, 1.85, 1, arm=[(20, 60), (50, 70)], tilt=2) + girl(1030, 900, 1.7, -1, sit=True, seat="#4a2e1c", tilt=-6, arm=[(-30, 50), (-60, 40)]) + narr(1380, 900, 1.8, -1, arm=[(-20, 70), (-30, 100)])
    return b


def she_sings():
    b = rect(0, 0, W, H, "#2a2420") + rect(0, 0, 760, H, "#3e3a30") + counter(60, 640, 440, False) + ledger(260, 630, 1.4) + lamp(540, 640, .8, "#c8603c")
    b += narr(300, 900, 1.9, 1, tilt=6, arm=[(30, 60), (70, 50)]) + rect(760, 0, 840, H, "#6a604a") + rect(790, 90, 780, 700, "#8a7a5a") + glow(1180, 420, 620, "#fff0c0", .35)
    b += table_cloth(1180, 640, 360, "#cfc6b0", 150) + girl(1130, 900, 1.75, 1, sit=True, seat="#4a2e1c", tilt=10, arm=[(30, 50), (80, 70)])
    b += "".join(f'<text x="{x}" y="{y}" font-size="{f}" fill="#f4efe0" opacity=".6" font-family="Georgia, serif">{c}</text>' for x, y, f, c in ((1040, 330, 56, "♪"), (1120, 270, 44, "♫"), (1260, 300, 52, "♪"), (1340, 380, 40, "♫")))
    b += rect(740, 0, 40, H, "#1c1814")
    return b


def street_cab():
    b = vgrad(0, 0, W, 560, "#a8c8e8", "#f2ead0") + "".join(rect(x, 140 + (x % 3) * 20, 200, 460, c, e=op(.9)) for x, c in ((0, "#d8c8a0"), (200, "#c8b890"), (1200, "#d0c098"), (1400, "#c0b088")))
    b += "".join(rect(x + 30, 200 + (x % 3) * 20 + k * 110, 40, 60, "#6a7a90") for x in (0, 200, 1200, 1400) for k in range(3))
    b += rect(0, 560, W, 340, "#8a8470") + "".join(path(f"M{x} 560 L{x - 160 + (x // 10) % 3 * 40} 900", "none", "#6a6454", 4) for x in range(0, 1700, 170))
    b += path("M500 540 C700 470 1100 470 1300 540 L1300 580 L500 580 Z", "#4a5a6a") + rect(500, 560, 800, 18, "#6a6a70") + "".join(rect(x, 480, 10, 90, "#4a5a6a") for x in range(520, 1300, 90))
    b += horse(1100, 880, 1.15, -1) + g(rect(-100, -120, 200, 80, "#2a2a30", 12) + circ(-60, -30, 40, "#1c1c22") + circ(60, -30, 40, "#1c1c22") + rect(-60, -190, 120, 80, "#3a3a44", 10), 1360, 880, 1.2, -1)
    b += man(1030, 900, 1.6, -1, coat="#4a3a2a", hair="#6a5a40", style="short", beard=("#6a5a40", 60), arm=[(-20, 70), (-60, 90)]) if False else ""
    b += narr(520, 900, 1.85, 1, tilt=-3, arm=[(30, 60), (90, 50)], arm2=[(10, 60), (40, 40)]) + hat_(640, 720, .9) if False else narr(520, 900, 1.85, 1, tilt=-3, arm=[(30, 60), (90, 50)])
    b += coins(760, 700, 1)
    return b


def at_her_feet():
    b = wall("#7a7460", "#6e6854", "#4a3a2c", 640) + window(1090, 90, 300, 440, ("#bcd8f0", "#fff4d8"), rain=False, seed=40, curtain="#7a5a50", garden=False)
    b += path("M1090 530 L1390 530 L1100 900 L700 900 Z", "#fff0c0", e=op(.16)) + rug(760, 850, 650, "#6a2a2c")
    b += table_cloth(1330, 660, 260, "#cfc6b0", 150) + girl(760, 880, 1.8, 1, sit=True, seat="#4a2e1c", tilt=-6, arm=[(30, 40), (70, 60)], arm2=[(0, 60), (20, 90)]) + g(path("M0 0 q50 -26 110 0 l-10 18 l-100 0 Z", "#efe9dc"), 880, 872, 1.0)
    b += narr(520, 940, 1.7, 1, tilt=40, sit=True, arm=[(60, 40), (130, 40)], arm2=[(40, 20), (110, 24)])
    return b


def night_cot():
    b = rect(0, 0, W, H, "#10101c") + vgrad(0, 0, W, 640, "#161626", "#241e2a") + rect(0, 640, W, 260, "#141018")
    b += bedc(560, 820, 1.9, quilt="#5a5a6a") + g(circ(0, 0, 34, "#e4b89a") + path("M-38 -6 C-38 -46 34 -46 38 -6 C18 -18 -16 -18 -38 -6 Z", "#e4cf94"), 352, 520, 1.5)
    b += glow(960, 560, 560, "#ffc873", .5) + candle(1000, 700, 1.0) + narr(980, 920, 1.85, -1, tilt=14, arm=[(-30, 50), (-80, 60)], arm2=[(-20, 70), (-40, 100)])
    b += door_(1320, 200, 190, 500, "#3a2418", True) + lukerya(1420, 900, 1.5, -1, arm=[(-20, 70), (-30, 100)]) if False else door_(1320, 200, 190, 500, "#3a2418", True) + lukerya(1420, 900, 1.4, -1, arm=[(-20, 70), (-30, 100)])
    return b


def confession():
    b = wall("#7a7460", "#6e6854", "#4a3a2c", 640) + window(1080, 90, 300, 440, ("#d8e2e8", "#f6ecd2"), rain=False, seed=41, curtain="#7a5a50", garden=False) + stove(260, 660, 1.2)
    b += table_cloth(800, 650, 560, "#e9e2d0", 190) + samovar(880, 640, 1.1) + cup(600, 640, 1.4) + cup(1000, 640, 1.4)
    b += narr(480, 900, 1.8, 1, sit=True, seat="#4a2e1c", tilt=8, arm=[(50, 40), (130, 10)], arm2=[(40, 50), (120, 40)]) + girl(1100, 900, 1.7, -1, sit=True, seat="#4a2e1c", tilt=-4, arm=[(-30, 50), (-90, 60)])
    return b


def boulogne_gil_blas():
    b = wall("#58583f", "#4e4e38", "#3a2a20", 640) + lamp_wall(800, 200, 1.0)
    b += rect(1090, 150, 340, 260, "#e8e0c8", 4) + rect(1100, 160, 320, 240, "#7ab0d0") + rect(1100, 290, 320, 110, "#e8d8a8") + "".join(path(f"M{1130 + i * 60} 330 q20 -20 40 0", "none", "#fff", 3) for i in range(4)) + '<text x="1260" y="215" font-size="34" font-weight="700" text-anchor="middle" fill="#fff" font-family="Georgia, serif">BOULOGNE</text>'
    b += sofa(620, 800, 620, "#5a3a3a") + table_cloth(1180, 700, 280, "#cfc6b0", 150) + g(rect(-50, -12, 100, 12, "#3a2a1c") + rect(-46, -20, 92, 10, "#e8e0c8", 2), 1180, 690, 1.0)
    b += narr(520, 880, 1.7, 1, sit=True, tilt=4, arm=[(30, 50), (60, 70)]) + girl(760, 880, 1.65, -1, sit=True, tilt=-12, arm=[(-20, 40), (-30, 60)]) + g(rect(-22, -34, 44, 34, "#8a5a3a", 3) + rect(-16, -30, 32, 26, "#e8e0c8"), 650, 600, 1.0)
    b += path("M744 360 q14 14 28 0", "none", "#8a4a3a", 4) + path("M722 330 q8 -8 16 0 M760 330 q8 -8 16 0", "none", INK, 3)
    return b


def samovar_vow():
    b = wall("#7a7460", "#6e6854", "#4a3a2c", 640) + window(1130, 100, 280, 400, ("#d8e2e8", "#f6ecd2"), rain=False, seed=42, curtain="#7a5a50", garden=False)
    b += table_cloth(400, 650, 560, "#e9e2d0", 190) + samovar(380, 640, 1.1) + glow(700, 500, 520, "#fff0c0", .22)
    b += girl(760, 900, 1.85, 1, arm=[(26, 60), (46, 80)], arm2=[(10, 60), (40, 76)], tilt=2) + narr(1180, 900, 1.85, -1, tilt=-8, arm=[(-50, 40), (-100, 30)], arm2=[(-40, 50), (-90, 60)])
    return b


def window_open():
    b = wall("#58583f", "#4e4e38", "#3a2a20", 660) + rect(520, 70, 560, 600, "#2a1a14", 6) + vgrad(540, 90, 520, 560, "#e8c890", "#f6ecd2") + circ(900, 300, 50, "#fff4d8") + hill(560, "#6a7a60", 51, 20, 1600, 900).replace('<path', '<path clip-path="none"')
    b += rect(520, 70, 20, 600, "#2a1a14") + path("M540 90 C600 200 560 400 640 640 L540 640 Z", "#f4f0e8", e=op(.95)) + path("M1060 90 C1000 220 1040 380 960 560 C940 600 900 640 880 640 L1060 640 Z", "#e8e4d8", e=op(.9))
    b += table_cloth(300, 640, 300, "#cfc6b0", 150) + madonna(300, 510, .85) + chair(1250, 860, 1.4, "#4a2e1c", -1) + rug(800, 850, 640, "#6a2a2c") + glow(800, 400, 700, "#ffd890", .22)
    b += lukerya(1450, 900, 1.5, -1, tilt=-4, arm=[(-30, 60), (-30, 20)])
    return b


def crowd_at_gate():
    b = gate_bg()
    r = R(9)
    for i, x in enumerate(range(380, 1260, 70)):
        yy = 900 - (i % 2) * 24
        b += g(ell(0, -300, 34, 38, "#1c1620") + path("M-48 0 C-52 -140 -40 -260 0 -270 C40 -260 52 -140 48 0 Z", "#" + r.choice(["241c28", "2a2a34", "30242a", "1c2430"])), x, yy, 1.0 + (i % 3) * .06)
    b += merchant(1050, 900, 1.6, -1, coat="#4a3a2a", arm=[(-50, 20), (-110, 90)]) + narr(1450, 900, 1.8, -1, tilt=4, arm=[(-20, 70), (-30, 100)])
    return b


# ---------------------------------------------------------------- the end
def hall_candle(close=False):
    b = wall("#4a4a38", "#404034", "#2a2018", 650) + window(1180, 100, 280, 420, ("#0e1230", "#2a2c58"), rain=False, seed=52, curtain="#4a2a34", garden=False)
    b += rug(760, 850, 780, "#4a2a34")
    for dx in (-190, 190):
        b += table(760 + dx, 660, 360, 200, "#f2eee4")
    b += candle(470, 640, 1.2) + candle(1050, 640, 1.2) + glow(760, 520, 760, "#ffc873", .3) + lamp_wall(250, 280, .9)
    b += narr(1320, 900, 1.9, -1, tilt=10, arm=[(-20, 20), (-30, -30)], arm2=[(-10, 60), (-20, 100)])
    return b


def pendulum():
    b = wall("#3e3e34", "#363630", "#241c14", 660) + clock(1260, 200, 1.7) + shelves(70, 220, 420, 340, 8) + shrine(660, 660, .8)
    b += table_cloth(1000, 760, 380, "#3a3a44", 190) + lamp(950, 740, .9, "#c8603c") + ledger(1070, 744, 1.4) + glow(900, 560, 540, "#ffc873", .25)
    b += narr(420, 900, 1.9, 1, sit=True, seat="#4a2e1c", tilt=12, arm=[(30, 40), (46, 20)]) if False else narr(420, 900, 1.9, 1, tilt=10, arm=[(20, 20), (24, -34)], arm2=[(-10, 60), (-20, 100)])
    return b


def boots_by_cot():
    b = rect(0, 0, W, H, "#10101c") + vgrad(0, 0, W, 620, "#161828", "#2a2438") + rect(0, 620, W, 280, "#14101a")
    b += path("M1150 0 L1500 0 L1500 560 L1150 560 Z", "#2a3868", e=op(.5)) + circ(1330, 200, 46, "#f4ecd0") + glow(1330, 200, 300, "#f4ecd0", .3) + line(1150, 280, 1500, 280, "#10101c", 8) + line(1325, 0, 1325, 560, "#10101c", 8)
    b += path("M1150 560 L1500 560 L1300 900 L760 900 Z", "#b8c4e0", e=op(.08))
    b += bedc(560, 800, 1.9, quilt="#4a4a5a", sheet="#bcb6aa") + g(rect(-18, -40, 36, 40, "#4a3a50", 5) + path("M-18 0 L-30 22 L18 22 L18 0 Z", "#4a3a50") + line(-12, -30, 12, -30, "#8a7a8a", 3), 400, 872, 3.0)
    b += g(rect(-18, -40, 36, 40, "#4a3a50", 5) + path("M-18 0 L-30 22 L18 22 L18 0 Z", "#4a3a50") + line(-12, -30, 12, -30, "#8a7a8a", 3), 520, 880, 3.0)
    b += narr(1060, 900, 1.8, -1, sit=True, seat="#3a2a1c", tilt=20, arm=[(-30, 40), (-40, 10)], arm2=[(-20, 60), (-50, 80)])
    return b


def authors_desk():
    b = wall("#3e4438", "#363c32", "#241c14", 640) + shelves(80, 200, 380, 400, 9) + window(1150, 120, 280, 420, ("#10163a", "#2a3868"), rain=False, seed=53, curtain="#3a2a3a", garden=False) + g(snow_fall(7, 50, 280, 420), 1150, 120, 1.0)
    b += table(760, 620, 800, 220, "#2e4a38") + lamp(560, 610, 1.3, "#2a6a3a") + glow(760, 480, 700, "#ffd890", .3)
    b += "".join(path(f"M{x} {y} l150 -{20 + i * 4} l8 100 l-150 20 Z", "#f4efe0", e=f'transform="rotate({r} {x} {y})"') for i, (x, y, r) in enumerate(((700, 600, -6), (860, 590, 5), (780, 570, -2))))
    b += "".join(line(710 + k * 3, 560 + i * 12, 840, 556 + i * 12, "#6a5a46", 2, op(.6)) for k in range(1) for i in range(5)) + g(path("M0 0 L110 -150 L120 -146 L10 4 Z", "#efe6d2") + path("M0 0 L-6 -24 L14 -4 Z", "#2a2a30"), 1000, 620, 1.0) + g(rect(-24, -30, 48, 30, "#2a2a34", 6) + rect(-18, -38, 36, 10, "#5a5a66"), 1100, 620, 1.0)
    b += g(rect(0, 0, 130, 36, "#6a2a2a", 3) + rect(6, 4, 118, 28, "#efe6d2", 2) + rect(0, 36, 130, 6, "#4a1a1a"), 460, 580, 1.0) if False else ""
    b += chair(300, 880, 1.6, "#4a2e1c", 1)
    return b


def vigil_hall():
    return hall_candle()


# ---------------------------------------------------------------- covers (3000x3000)
def cover(lang="en"):
    S = 3000
    b = f'<rect width="{S}" height="{S}" fill="#0e0c14"/>' + vgrad(0, 0, S, 2300, "#0e1020", "#1c2038", "#3a3048")
    r = R(401)
    b += "".join(circ(r.uniform(0, S), r.uniform(0, 1500), r.uniform(2, 5), "#f4e8d8", op(f"{r.uniform(.3, .9):.2f}")) for _ in range(120))
    b += circ(2620, 1080, 150, "#f2e6cc") + glow(2620, 1080, 640, "#f0d8b0", .25)
    b += rect(800, 1450, 1400, 970, "#17121c") + rect(840, 1490, 1320, 890, "#2a3050") + circ(1500, 1790, 170, "#f2e6cc", op(.9)) + glow(1500, 1790, 480, "#f2e6cc", .25)
    b += line(1500, 1490, 1500, 2380, "#17121c", 36) + line(840, 1960, 2160, 1960, "#17121c", 32)
    b += rect(780, 2420, 1440, 60, "#3a2a22") + rect(760, 2480, 1480, 40, "#2a1c16")
    b += path("M840 1490 C960 1700 920 2000 1040 2380 L840 2380 Z", "#efe9dc", e=op(.92)) + path("M2160 1490 C2040 1680 2080 1900 1960 2150 C1920 2250 1880 2330 1850 2380 L2160 2380 Z", "#e2dccc", e=op(.9))
    b += g(rect(-120, -150, 240, 300, "#c8b06a", 20) + rect(-96, -126, 192, 252, "#5a3a24") + circ(0, -50, 38, "#d8b090") + circ(0, -50, 52, "none", f'stroke="{GOLD}" stroke-width="6"') + path("M-60 126 C-52 10 52 10 60 126 Z", "#2a3a6a") + circ(14, 40, 20, "#e0b898"), 1500, 2410, 1.15) + glow(1500, 2290, 600, "#ffb060", .4)
    b += path("M0 2700 C700 2640 1400 2700 3000 2640 L3000 3000 L0 3000 Z", "#0a0810")
    if lang == "ru":
        a, t, sub = "ФЁДОР ДОСТОЕВСКИЙ", [("Кроткая", 380)], ["ФАНТАСТИЧЕСКИЙ РАССКАЗ · 1876"]
    else:
        a, t, sub = "FYODOR DOSTOEVSKY", [("A Gentle", 330), ("Creature", 330)], ["A FANTASTIC STORY · 1876"]
    txt = f'<g font-family="Lora, Georgia, serif" text-anchor="middle"><text x="1500" y="230" font-size="100" letter-spacing="24" fill="{GOLD}">{a}</text>'
    y = 540
    for w, fs in t:
        txt += f'<text x="1500" y="{y}" font-size="{fs}" font-weight="700" fill="{CREAM}">{w}</text>'; y += fs + 10
    txt += f'<rect x="1270" y="{y - 130 if False else y}" width="460" height="6" fill="{GOLD}"/>'
    for k, w in enumerate(sub):
        txt += f'<text x="1500" y="{y + 110 + k * 110}" font-size="74" letter-spacing="12" fill="{CREAM}" opacity=".88">{w}</text>'
    return svg(b + txt + "</g>", S, S, False)


NAMES = {"00_authors_desk": authors_desk, "01_vigil_hall": vigil_hall, "02_pawn_counter": pawn_earrings, "04_amber_holder": pawn_amber, "05_voice_adverts": pawn_voice, "06_icon_shrine": pawn_icon,
         "07_lukerya_bribed": lukerya_bribed, "08_aunts_shopkeeper": aunts_shopkeeper, "09_gate_proposal": gate_proposal, "11_wait_thinking": wait_thinking, "14_aunts_roubles": aunts_roubles,
         "15_system_money": system_money, "16_the_smile": the_smile, "17_marriage_rooms": marriage_rooms, "18_silent_table": silent_table, "19_crimea_dream": crimea_dream, "20_pacing_blame": pacing_blame,
         "21_captains_widow": captains_widow, "22_aunt_bribed": aunt_bribed, "23_foot_on_rug": foot_on_rug, "24_behind_the_door": behind_door, "26_revolver_table": revolver_table,
         "27_waking_morning": waking_morning, "28_eyes_closed": eyes_closed, "29_iron_bed_screen": iron_bed_screen, "31_nurse_bedside": nurse_bedside, "32_theatre_buffet": theatre_buffet,
         "34_her_little_table": her_little_table, "35_april_sun": april_sun, "36_dr_schroeder": dr_schroeder, "37_she_sings": she_sings, "38_street_cab": street_cab, "39_at_her_feet": at_her_feet,
         "40_night_cot": night_cot, "41_confession": confession, "42_boulogne_gil_blas": boulogne_gil_blas, "43_samovar_vow": samovar_vow, "44_window_open": window_open,
         "45_crowd_at_gate": crowd_at_gate, "46_hall_candle": lambda: hall_candle(True), "47_pendulum": pendulum, "48_boots_by_cot": boots_by_cot}
if __name__ == "__main__":
    import sys
    os.makedirs("art", exist_ok=True)
    for n, fn in NAMES.items():
        if len(sys.argv) > 1 and n not in sys.argv[1:] and "covers" not in sys.argv[1:] or (len(sys.argv) > 1 and sys.argv[1:] == ["covers"]):
            continue
        artlib._ids[0] = 0
        open(f"art/{n}.svg", "w").write(svg(fn()))
    if len(sys.argv) == 1 or "covers" in sys.argv:
        artlib._ids[0] = 0
        open("art/cover.svg", "w").write(cover("en"))
        artlib._ids[0] = 0
        open("art/cover_ru.svg", "w").write(cover("ru"))
    print(len(NAMES), "pictures + covers")
