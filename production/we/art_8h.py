#!/usr/bin/env python3
"""We, block 8: the pictures WITHOUT people (plan_8.json entries with "people": false).
Each function takes no arguments and returns the SVG body (no <svg> wrapper), 1600x900. No people, no text."""
from we_common import *


def _leaf(x, y, a, col, rx=14, ry=6):
    return f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{rx}" ry="{ry}" fill="{col}" transform="rotate({a:.0f} {x:.0f} {y:.0f})"/>'


def _aero(x, y, s=1.0, flip=1, col="#4a4c56"):
    """a Guardian aero: flat dark helicopter-like shape with a thin rotor line."""
    b = ell(0, 0, 46, 14, col) + path("M38 -4 L72 -20 L72 6 Z", col) + rect(-10, -22, 20, 10, col, 4)
    b += line(-64, -26, 64, -26, "#2e3038", 3) + line(0, -16, 0, -26, "#2e3038", 3) + ell(-22, 2, 8, 6, "#8a7a80", op(.5))
    return g(b, x, y, s, flip)


# ---------------------------------------------------------------- 808: Cube Square at dusk, empty
def empty_square_machine():
    """Cube Square at dusk/storm, deserted; the Machine (the Cube) dark in the centre; empty steps in front."""
    b = cube_square(crowd=False)
    b += rect(0, 0, W, H, "#1c2a46", 0, op(.42))
    b += rect(0, 0, W, 300, "#4a5668", 0, op(.5))
    r = R(12)
    for i in range(9):  # heavy cast-iron slab clouds
        x = -80 + i * 200 + r.uniform(-40, 40)
        y = r.uniform(30, 200)
        b += rect(x, y, r.uniform(200, 300), r.uniform(26, 44), "#3e4858", 6, op(.85)) + rect(x + 10, y - 8, 120, 10, "#6c7888", 4, op(.6))
    b += wind(seed=7, n=40, col="#cfd8e4", o=.4, y0=0, y1=420)
    b += glow(800, 250, 520, "#d9884a", .28) + rect(0, 262, W, 26, "#c07a48", 0, op(.22))  # dull orange slash at the horizon
    # the Machine: a dark bulk in the centre
    b += rect(740, 500, 120, 130, "#1a2236", 6, op(.9)) + rect(700, 540, 200, 96, "#161e30", 6, op(.85))
    b += rect(780, 470, 40, 40, "#26304a", 4, op(.9)) + line(800, 460, 800, 430, "#26304a", 6)
    for i, x in enumerate((110, 320, 1280, 1490)):  # sparse lit lamps on the tribune rim
        yy = 300 + (i % 2) * 20
        b += glow(x, yy, 90, "#ffd070", .45) + circ(x, yy, 6, "#fff0b0")
    r2 = R(14)
    for _ in range(90):  # faint rain
        x, y = r2.uniform(0, W), r2.uniform(0, 860)
        b += line(x, y, x - 6, y + 22, "#b8c8dc", 1.2, op(f"{r2.uniform(.15, .35):.2f}"))
    for x, y, rx, ry in ((520, 790, 80, 12), (1120, 830, 110, 14), (700, 880, 60, 9), (330, 860, 70, 10)):  # wet puddles
        b += ell(x, y, rx, ry, "#9fb4cc", op(.5)) + ell(x - rx * .2, y - 2, rx * .45, ry * .35, "#e8f0fa", op(.6))
    for k in range(5):  # empty steps leading up to the Machine, in the foreground
        yt = 720 + k * 36
        half = 330 - k * 52
        shade = mix("#8e9aae", "#5a6478", k / 5)
        b += path(f"M{800-half} {yt+30} L{800+half} {yt+30} L{800+half-30} {yt} L{800-half+30} {yt} Z", shade, e='stroke="#3a4458" stroke-width="2"')
        b += rect(800 - half + 30, yt, 2 * (half - 30), 6, "#b8c4d4", 0, op(.5))
    return b


# ---------------------------------------------------------------- 810: swarm of birds over the glass city
def sky_swarm_birds():
    """the glass city under a racing stormy-bright sky; a swarm of black birds pouring from the left; a few Guardian aeros."""
    b = glass_city(horizon=600, time="dusk")
    b += clouds_of(2, 14, 40, 420, "#ffb078", .6) + clouds_of(6, 8, 40, 300, "#7a5a98", .45) + wind(seed=2, n=30, y0=40, y1=420)
    b += birds(seed=11, n=60, y0=60, y1=520, col="#14101a", x0=0, x1=1000, size=1.3)
    b += birds(seed=12, n=40, y0=120, y1=480, col="#14101a", x0=0, x1=700, size=1.3)
    b += birds(seed=13, n=25, y0=200, y1=420, col="#14101a", x0=400, x1=1100, size=1.2)
    b += _aero(300, 150, 1.0) + _aero(1000, 96, .8, -1) + _aero(1350, 230, 1.1) + _aero(620, 262, .7) + _aero(1160, 400, .6, -1)
    return b


# ---------------------------------------------------------------- 811: I-330's room after the search
def room_overturned():
    """the glass room wrecked: an overturned chair, a tilted table, a blanket on the floor, pink tickets everywhere, slanting light."""
    b = glass_room()
    b = b.replace(folding_chair(1050, 706, 1.0, -1), "").replace(glass_table(780, 700, 1.4), "")
    b += f'<g transform="translate(1060 712) rotate(180)">' + folding_chair(0, 0, 1.0, -1) + "</g>"
    b += f'<g transform="translate(860 712) rotate(-13)">' + glass_table(0, 0, 1.3) + "</g>"
    b += path("M270 700 q40 -36 110 -14 q56 14 40 56 q-30 22 -100 8 q-56 -10 -50 -50 Z", "#a6b6cc", e='stroke="#7e91ab" stroke-width="3"')
    b += path("M300 690 q30 -20 60 -6", "none", "#7e91ab", 3)
    b += rect(0, 0, W, 900, "#6c7888", 0, op(.12))
    r = R(21)
    for i in range(44):  # pink tickets across the floor
        x, y = r.uniform(120, 1520), r.uniform(690, 870)
        b += pink_ticket(x, y, s=r.uniform(.4, .6), rot=r.uniform(-180, 180))
    for x, y in ((820, 520), (880, 530), (760, 522), (900, 514)):  # a few on the table
        b += pink_ticket(x, y, s=.45, rot=r.uniform(-40, 40))
    b += path("M0 0 L520 0 L120 900 L0 900 Z", "#ffffff", e=op(.16)) + path("M0 0 L260 0 L-60 900 L-200 900 Z", "#ffffff", e=op(.12))
    b += glow(60, 180, 320, "#cfe8ff", .35)
    return b


# ---------------------------------------------------------------- 815: the city on the morning after the storm
def _branch(x0, y0, x1, y1, bend, seed):
    r = R(seed)
    mx, my = (x0 + x1) / 2, (y0 + y1) / 2 + bend
    b = path(f"M{x0} {y0} Q{mx:.0f} {my:.0f} {x1} {y1}", "none", "#6a4a2a", 10)
    for k in range(7):
        t = (k + .5) / 7
        px = (1 - t) ** 2 * x0 + 2 * (1 - t) * t * mx + t * t * x1
        py = (1 - t) ** 2 * y0 + 2 * (1 - t) * t * my + t * t * y1
        side = 1 if k % 2 else -1
        for c in ("#5a9a3c", "#d99a2c", "#8a5a2a"):
            if r.random() < .6:
                b += _leaf(px + side * r.uniform(8, 22), py + r.uniform(-10, 10), r.uniform(-60, 60) + (90 if side > 0 else -90), c)
    return b


def empty_city_morning():
    """the glass city after the storm: deserted clean avenue, fallen branches, glass shards, an overturned lamp, cracked cubes, long violet shadows."""
    b = avenue(time="day")
    b += "".join(path(f"M{x} 900 L{x+360} 640 L{x+402} 640 L{x+60} 900 Z", "#4a4e8a", e=op(.2)) for x in (60, 520, 1040, 1380))
    b += glass_cube(1250, 600, 230, 280, .3) + glass_cube(40, 640, 170, 220, .3)
    b += "".join(line(x0, y0, x1, y1, "#ffffff", 2.5, op(.9)) for x0, y0, x1, y1 in ((1290, 340, 1330, 410), (1330, 410, 1310, 470), (1330, 410, 1385, 445), (80, 700, 120, 760), (120, 760, 100, 800)))
    b += _branch(300, 720, 700, 760, -30, 3) + _branch(860, 800, 1300, 740, 40, 4) + _branch(1000, 880, 1420, 820, -20, 5)
    r = R(9)
    for _ in range(26):  # scattered leaves
        x, y = r.uniform(80, 1520), r.uniform(640, 890)
        b += _leaf(x, y, r.uniform(0, 180), r.choice(["#5a9a3c", "#d99a2c", "#8a5a2a", "#c8a050"]), 9, 4)
    for _ in range(14):  # glass shards glinting at the kerb
        x, y = r.uniform(60, 1540), r.uniform(630, 700)
        s = r.uniform(6, 14)
        b += path(f"M{x:.0f} {y:.0f} L{x+s:.0f} {y-s*.6:.0f} L{x+s*.4:.0f} {y+s*.8:.0f} Z", "#ffffff", "#9ec4e4", 1, op(.9))
    b += rect(560, 640, 1040, 6, "#8aa8c6", 0, op(.6))
    b += f'<g transform="translate(420 760) rotate(84)">' + lamp_post(0, 0, 1.0) + "</g>"  # overturned lamp across the pavement
    b += smoke(1420, 420, .6, "#9aa8b8") + smoke(1500, 540, .4, "#a8b4c4")
    return b


# ---------------------------------------------------------------- 820: the Gas Chamber, after the hour
def gas_bell_chamber():
    """the white glass room, the Gas Bell at the centre with a violet-pink gas inside, two empty chairs at the right, a small cigarette end."""
    b = gas_bell_room()
    b = b.replace(gas_bell(800, 440, 1.3), gas_bell(800, 440, 1.3, gas=False))
    b += f'<g transform="translate(800 440) scale(1.3)">'
    b += path("M-100 -8 L-100 -168 C-96 -206 -40 -226 0 -214 C40 -232 96 -206 100 -168 L100 -8 Z", "#c25aa8", e=op(.45))
    b += ell(-40, -90, 40, 16, "#f08ac8", op(.4)) + ell(30, -150, 36, 14, "#e070b8", op(.35)) + ell(0, -40, 60, 12, "#d050a0", op(.3))
    b += '</g>'
    b += glow(800, 300, 230, "#c060c0", .22)
    b += folding_chair(1400, 760, 1.0, -1)
    b += rect(980, 800, 14, 4, "#2a2a2e", 1) + path("M994 800 Q1010 786 1024 790", "none", "#9aa0aa", 2, op(.7))
    b += smoke(1000, 790, .22, "#9aa0aa")
    return b
