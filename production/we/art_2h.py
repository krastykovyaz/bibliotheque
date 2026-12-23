#!/usr/bin/env python3
"""We (Zamyatin), block 2: the no-people pictures (from plan_2.json, people=false). Each function takes no arguments and returns the SVG body (no <svg> wrapper), 1600x900.
Built on the places of we_common (ancient_room, avenue, glass_city, lamp_post, glass_door, buddha, yellow_dress, sky, pavement ...). Helpers are prefixed b2h_. No people anywhere.
"""
from we_common import *
from we_common import _bldgs
import math

CURT_G, CURT_D = "#a6b6cc", "#697c97"


# ---------------------------------------------------------------- helpers
def b2h_stream(x0, y0, x1, y1, bend=0.0, w=16):
    """a glossy stream of amber juice from (x0, y0) to (x1, y1), bent sideways by bend."""
    mx, my = (x0 + x1) / 2 + bend, (y0 + y1) / 2
    d = f"M{x0:.0f} {y0:.0f} Q{mx:.0f} {my:.0f} {x1:.0f} {y1:.0f}"
    return path(d, "none", "#e8961e", w, op(.95)) + path(d, "none", "#fff0b0", max(2, w * .25), op(.55))


def b2h_cell(x, y, w, h, kind="clear"):
    """one glass cell of the sunlit house: 'clear' (sunlit glass with a glint) or 'curtain' (lowered grey-blue curtain with a soft white edge)."""
    if kind == "curtain":
        return rect(x, y, w, h, CURT_G, 3) + rect(x, y + h - 14, w, 14, CURT_D, 2) + rect(x, y, w, 5, "#ffffff", 0, op(.55))
    return (rect(x, y, w, h, "#e8f6ff", 3, op(.5)) + rect(x, y, w, h, "#fff6d8", 3, op(.22)) +
            path(f"M{x + 8:.0f} {y + h - 6:.0f} L{x + w * .55:.0f} {y + 4:.0f} L{x + w * .7:.0f} {y + 4:.0f} L{x + 20:.0f} {y + h - 6:.0f} Z", "#ffffff", e=op(.5)))


def b2h_crack(x0, y0, pts, col="#3a0606"):
    """a jagged crack from (x0, y0) through the points pts: dark edge with a thin white line on it."""
    d = f"M{x0} {y0} " + " ".join(f"L{x:.0f} {y:.0f}" for x, y in pts)
    return path(d, "none", col, 5, op(.8)) + path(d, "none", "#ffffff", 1.8, op(.85))


def b2h_paw(x, y, s=1.0):
    """a shaggy dark-brown paw pushing up: a pad, four fur-edged toes with claws; (x, y) = the centre of the pad."""
    fur, claw = "#3a2418", "#1a100a"
    b = ell(0, 0, 70, 42, fur)
    toes = [(-62, -30, 22), (-22, -58, 24), (22, -60, 24), (60, -36, 22)]
    for tx, ty, tr in toes:
        b += circ(tx, ty, tr, fur)
        for k in range(6):
            a = math.pi * (k / 5)
            b += circ(tx + math.cos(a) * tr, ty + math.sin(a) * tr * .6 - 4, 5, fur)
        b += line(tx - 4, ty - tr * .5, tx - 8, ty - tr * .9, claw, 4)
    for k in range(9):
        a = math.pi * (k / 8)
        b += circ(math.cos(a) * 70, math.sin(a) * 42 + 6, 7, fur)
    return g(b, x, y, s)


def _wave(y, dx=0.0):
    return f"M{-40 + dx:.0f} {y:.0f} Q160 {y - 34:.0f} 360 {y:.0f} T760 {y:.0f} T1160 {y:.0f} T1640 {y:.0f}"


# ---------------------------------------------------------------- 201 the night dream of D-503 (no people)
def dream_juice():
    """I-330's room under a blue-violet night, the copper-gold Buddha pouring thick amber juice; drips on the piano, the window and the yellow dress."""
    r = R(21)
    b = ancient_room()
    b += rect(0, 0, W, H, "#2a1a6a", 0, op(.35))
    # swimming, slightly tilted waves of colour
    for i in range(9):
        x, y = r.uniform(120, 1480), r.uniform(120, 760)
        col = r.choice(["#ff9a30", "#f0a040", "#7a3ab0", "#e05a20"])
        b += (f'<g transform="rotate({r.uniform(-14, 14):.1f} {x:.0f} {y:.0f})">' +
              path(f"M{x - 160:.0f} {y:.0f} C{x - 80:.0f} {y - 40:.0f} {x + 40:.0f} {y + 40:.0f} {x + 160:.0f} {y:.0f}", "none", col, r.uniform(18, 34), op(f"{r.uniform(.12, .26):.2f}")) + "</g>")
    b += glow(800, 540, 340, "#ff9a30", .55) + glow(1190, 380, 210, "#ff8a20", .35) + glow(1410, 520, 150, "#ffb040", .4)
    b += buddha(800, 700, 2.6)
    # thick amber streams from the statue
    b += b2h_stream(748, 584, 706, 700, -10, 18) + b2h_stream(852, 590, 896, 700, 10, 16) + b2h_stream(800, 660, 806, 800, 0, 22)
    b += b2h_stream(880, 560, 1010, 470, 40, 12) + b2h_stream(790, 560, 700, 500, -30, 8)
    # drips running down the window glass and off the yellow dress
    for x in range(120, 420, 46):
        y1 = 420 + r.uniform(40, 130)
        b += line(x, 420, x + r.uniform(-4, 4), y1, "#e8961e", 6, op(.8)) + circ(x, y1 + 6, 5, "#ffb040", op(.9))
    b += b2h_stream(1398, 470, 1394, 640, 0, 6) + b2h_stream(1452, 500, 1456, 660, 0, 5)
    b += ell(806, 806, 150, 16, "#ffb040", op(.7)) + ell(1220, 770, 96, 12, "#ffb040", op(.55))
    # floating drops, orange and amber, with white glints
    for _ in range(34):
        x, y, rr = r.uniform(80, 1520), r.uniform(100, 640), r.uniform(3, 9)
        if 560 < x < 1040 and 280 < y < 700:
            continue
        b += ell(x, y, rr, rr * 1.25, r.choice(["#ffb040", "#ff8a20", "#f2c060"]), op(f"{r.uniform(.7, .95):.2f}"))
        b += circ(x - rr * .35, y - rr * .4, max(1.2, rr * .25), "#ffffff", op(.85))
    return b


# ---------------------------------------------------------------- 209 the curtained houses (no people)
def curtained_houses():
    """looking up at a sunlit glass apartment block from the far side of the avenue; a dozen lowered curtains and one gold-lit cell on the seventh floor."""
    r = R(44)
    X0, FW, TOP, BOT = 540, 1060, 0, 660
    b = sky("day") + sunrays(1500, -40, .3) + clouds_of(8, 3, 60, 200, "#ffffff", .5)
    b += _bldgs(660, 14, 150, 330, 60, 120, "#cfe4f4", 24)
    # the facade
    b += rect(X0, TOP, FW, BOT - TOP, "#9cc8e8") + vgrad(X0, TOP, FW, BOT - TOP, "#bfe0f4", "#7fb4dc")
    cells = {}
    while len(cells) < 12:
        j, i = r.randrange(0, 10), r.randrange(0, 8)
        if (j, i) != (6, 3):
            cells[(j, i)] = True
    for j in range(10):
        for i in range(8):
            x = X0 + 14 + i * 131
            y = BOT - (j + 1) * 66 + 6
            if (j, i) == (6, 3):
                b += b2h_cell(x, y, 118, 56, "clear") + glow(x + 59, y + 28, 120, "#ffcf60", .7)
                b += rect(x, y, 118, 56, "#ffd060", 3, op(.35))
            elif (j, i) in cells:
                b += b2h_cell(x, y, 118, 56, "curtain")
            else:
                b += b2h_cell(x, y, 118, 56, "clear")
    # long reflected light streaks and sun glints on the glass
    b += "".join(line(X0 + k * 230, 0, X0 + k * 230 - 120, BOT, "#ffffff", 3, op(.28)) for k in (1, 3))
    b += "".join(circ(r.uniform(X0, X0 + FW), r.uniform(0, BOT), r.uniform(1.5, 3), "#ffffff", op(f"{r.uniform(.4, .8):.2f}")) for _ in range(20))
    # pavement and the lamps in front
    b += pavement(660, "#eaf6fd", "#9cc2e0")
    b += lamp_post(470, 760, 1.25) + lamp_post(120, 700, 0.9)
    return b


# ---------------------------------------------------------------- 213 the white night (no people)
def white_night():
    """the thin greenish glass city at dusk under a pale wash, a huge elderly moon with an inky smile, translucent domes of the Auditoriums and a gold-lit glass door."""
    r = R(60)
    b = glass_city(horizon=560, time="dusk", seed=5)
    b += '<g opacity="0.45">' + vgrad(0, 0, W, H, "#cfe9d8", "#7fb8a0") + "</g>"
    b += rect(0, 0, W, H, "#b8e8d0", 0, op(.3))
    # moon
    b += glow(1120, 250, 330, "#f4fbe8", .5) + circ(1120, 250, 130, "#f2f6e6") + circ(1120, 250, 130, "none", 'stroke="#c8d8c0" stroke-width="3"')
    b += ell(1080, 220, 22, 16, "#d8e0cc", op(.6)) + ell(1150, 292, 14, 10, "#d8e0cc", op(.6))
    b += path("M1036 290 Q1120 352 1204 290", "none", "#1f2a2a", 9, op(.8))
    # translucent domes of the Auditoriums rising in slow round smokes
    for x, rr in ((330, 120), (760, 160), (1010, 100)):
        b += ell(x, 560, rr, rr * .75, "#ffffff", op(.25)) + ell(x, 560, rr, rr * .75, "none", 'stroke="#ffffff" stroke-width="2" opacity=".35"')
        for k in range(4):
            b += ell(x + r.uniform(-14, 14), 470 - k * 60, rr * (.4 + k * .18), 14 + k * 4, "none", 'stroke="#ffffff" stroke-width="3" opacity=".22"')
    # many windows with curtains lowered
    for _ in range(18):
        x, y = r.uniform(0, W), r.uniform(380, 560)
        b += rect(x, y, 26, 36, CURT_G, 2, op(.85)) + rect(x, y, 26, 5, "#ffffff", 0, op(.4))
    # swirling crimson reflections on the glass pavement, as if something turns below
    for k in range(7):
        x, y = 360 + k * 170 + r.uniform(-30, 30), 740 + r.uniform(0, 110)
        b += path(f"M{x - 120:.0f} {y:.0f} C{x - 60:.0f} {y - 30:.0f} {x + 60:.0f} {y + 30:.0f} {x + 120:.0f} {y:.0f}", "none", "#c8283a", 6, op(.35))
        b += path(f"M{x - 70:.0f} {y + 26:.0f} C{x - 20:.0f} {y - 6:.0f} {x + 30:.0f} {y + 46:.0f} {x + 80:.0f} {y + 18:.0f}", "none", "#e0485a", 4, op(.25))
    # the glass door with golden numbers, lit
    b += glow(180, 640, 240, "#ffd060", .6)
    b += glass_door(180, 880, 1.3)
    b += rect(130, 520, 100, 14, BADGE, 2, op(.9)) + glow(180, 527, 110, "#ffd060", .5)
    return b


# ---------------------------------------------------------------- 217 the crimson glass (no people)
def crimson_glass():
    """a view from above: a pale glass shell over a seething crimson sea of fire, cracks spreading from the centre, shaggy paws pushing up through one crack."""
    r = R(77)
    b = rect(0, 0, W, H, "#7a0f10") + vgrad(0, 260, W, 640, "#ff9a30", "#e0301a", "#7a0f10")
    # the sea: many wavy bands
    cols = ["#ffd060", "#ff7a20", "#ffb040", "#e0301a", "#7a0f10"]
    for k in range(16):
        y = 330 + k * 40 + r.uniform(-8, 8)
        b += path(_wave(y, r.uniform(-60, 60)), "none", r.choice(cols), r.uniform(6, 14), op(f"{r.uniform(.45, .9):.2f}"))
    b += glow(800, 360, 380, "#ff7a20", .9) + glow(980, 720, 400, "#e0301a", .6)
    # the glass shell over it: pale translucent panels with white grid lines
    b += '<g opacity="0.8">' + vgrad(0, 0, W, 340, "#f2fbff", "#b8dcf2") + "</g>"
    b += "".join(line(x, 0, 800 + (x - 800) * .6, 360, "#ffffff", 2, op(.7)) for x in range(-200, 1800, 160))
    b += "".join(line(0, yy, W, yy + 10, "#ffffff", 2, op(.6)) for yy in (80, 170, 250))
    b += '<g opacity="0.4">' + glass_cube(180, 330, 200, 210) + glass_cube(1240, 320, 180, 170) + "</g>"
    b += "".join(path(f"M{x} {y} l120 -40 l30 20 l-120 40 Z", "#ffffff", e=op(.35)) for x, y in ((420, 140), (1040, 210), (240, 280)))
    # cracks from the centre of the glass
    b += glow(800, 360, 160, "#ffffff", .5)
    cr = R(91)
    for ang in (-168, -140, -116, -92, -66, -40, -18):
        pts, x, y, a = [], 800.0, 360.0, math.radians(ang)
        for _ in range(cr.randint(4, 6)):
            a += math.radians(cr.uniform(-16, 16))
            step = cr.uniform(60, 110)
            x, y = x + math.cos(a) * step, y + math.sin(a) * step
            pts.append((x, y))
        b += b2h_crack(800, 360, pts)
    # paws pushing up through one crack
    b += glow(850, 380, 150, "#ff5a20", .5)
    b += b2h_paw(850, 420, 1.0) + b2h_paw(1000, 470, .55)
    return b


# ---------------------------------------------------------------- 218 the badge on the pavement (no people)
def badge_pavement():
    """an empty glass avenue after the curfew: dark blue-green night, lamps along both sides, a gold badge on the pavement, and a long stooped shadow stretching toward it."""
    r = R(71)
    b = avenue(time="dusk")
    b += rect(0, 0, W, H, "#0c1a3a", 0, op(.55))
    # some lit windows in the houses
    for _ in range(22):
        sd = r.choice((-1, 1))
        x = 800 + sd * r.uniform(260, 760)
        y = r.uniform(150, 420)
        b += rect(x, y, 22, 26, "#ffd868", 2, op(f"{r.uniform(.5, .9):.2f}"))
    # lamp posts along both sides, nearer ones larger
    for k, s in ((0.22, .3), (0.4, .45), (0.7, .8)):
        for sd in (-1, 1):
            b += lamp_post(800 + sd * 1100 * k, 400 + 500 * k, s)
    # the long, thin, stooped shadow on the pavement and the wall
    b += path("M520 420 C470 450 420 470 450 520 C480 570 560 560 530 620 C500 680 600 720 780 790", "none", "#050914", 20, op(.85))
    # the gold badge
    b += glow(800, 800, 170, "#ffd860", .5)
    b += ell(800, 806, 36, 23, "#c9a02e") + ell(800, 800, 32, 20, BADGE) + ell(800, 800, 27, 16, "none", 'stroke="#a07c1c" stroke-width="2.5"')
    b += ell(790, 792, 7, 4, "#fff6c8", op(.9))
    return b
