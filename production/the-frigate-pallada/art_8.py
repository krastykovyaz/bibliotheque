#!/usr/bin/env python3
"""The Frigate Pallada, block 8 (IV.18-55: from Simon's Bay to Cape Town, Welch's hotel, the town): the pictures with people (the no-people ones are in art_8h.py)."""
from fp_common import *

try:
    import art_8h as H8
except ImportError:
    H8 = None


def _h(name):
    f = getattr(H8, name, None)
    if f is None:
        def f():
            raise NotImplementedError(name)
    return f


NIGHT = 'style="filter:brightness(.55) saturate(.8)"'


# ---------------------------------------------------------------- helpers
def b8_table_mtn(x0, x1, base, top, cloud=0.0, col="#7c776c", seed=3):
    """Table Mountain: a huge flat-topped grey-brown block with vertical gullies; cloud = share of its height covered by the 'tablecloth' (0..1)."""
    r = R(seed)
    w = x1 - x0
    b = path(f"M{x0} {base} L{x0+w*.07:.0f} {top+30} L{x0+w*.12:.0f} {top} L{x1-w*.1:.0f} {top+4} L{x1-w*.03:.0f} {top+40} L{x1} {base} Z", col)
    b += path(f"M{x0+w*.55:.0f} {top+4} L{x1-w*.1:.0f} {top+4} L{x1-w*.03:.0f} {top+40} L{x1} {base} L{x0+w*.62:.0f} {base} Z", "#000", e=op(.14))
    b += path(f"M{x0} {base} L{x0+w*.07:.0f} {top+30} L{x0+w*.12:.0f} {top} L{x0+w*.2:.0f} {top} L{x0+w*.12:.0f} {base} Z", "#fff", e=op(.07))
    for i in range(9):
        gx = x0 + w * (.12 + i * .095) + r.uniform(-14, 14)
        b += path(f"M{gx:.0f} {top+6} L{gx+r.uniform(-14, 14):.0f} {top+(base-top)*.55:.0f} L{gx+r.uniform(-30, 30):.0f} {base-30}", "none", "#3f3c36", r.uniform(8, 16), op(.45))
        b += path(f"M{gx+10:.0f} {top+(base-top)*.45:.0f} q10 30 4 80", "none", "#5a7a48", 7, op(.5))
    b += rect(x0 - 10, base - 40, w + 20, 60, "#6a8050", 0, op(.5))
    if cloud > 0:
        cb = top + (base - top) * cloud
        t = (cb - top - 30) / (base - top - 30)
        xl = lambda yy: x0 + w * .07 * (1 - (yy - top - 30) / (base - top - 30)) - 10
        xr = lambda yy: x1 - w * .03 * (1 - (yy - top - 40) / (base - top - 40)) + 10 if False else x1 - w * .03 * ((yy - top - 40) / (base - top - 40) * -1 + 1) + (x1 - (x1 - w * .03)) * ((yy - top - 40) / (base - top - 40)) + 8
        n = max(4, int((xr(cb) - xl(cb)) / 70))
        d = f"M{xl(top+30)-6:.0f} {top-30} L{x1-w*.1+10:.0f} {top-30} L{xr(top+40):.0f} {top+40} L{xr(cb):.0f} {cb:.0f} "
        xa, xb = xr(cb), xl(cb)
        for i in range(1, n + 1):
            xx = xa + (xb - xa) * i / n
            d += f"Q{xx+(xa-xb)/n/2:.0f} {cb+26+r.uniform(0, 30):.0f} {xx:.0f} {cb+r.uniform(-12, 8):.0f} "
        d += f"L{xl(top+30)-6:.0f} {top+30} Z"
        b += path(d, "#fbfcff", e=op(.97)) + ell((x0 + x1) / 2 + w * .02, top - 14, w * .42, 26, "#fff", op(.95)) + ell((x0 + x1) / 2 + w * .1, top + 8, w * .35, 24, "#f2f6fc", op(.9))
    return b


def b8_lion(x0, x1, base, top, col="#6f7a58"):
    """Lion's Head: a long green ridge falling to the left with a small rounded 'lion cub' summit on the right."""
    w = x1 - x0
    b = path(f"M{x0} {base} C{x0+w*.2:.0f} {base-(base-top)*.4:.0f} {x0+w*.5:.0f} {top+30} {x1-w*.22:.0f} {top+18} C{x1-w*.14:.0f} {top-8} {x1-w*.06:.0f} {top-6} {x1-w*.02:.0f} {top+30} L{x1} {base} Z", col)
    b += path(f"M{x0+w*.6:.0f} {top+30} L{x1} {base} L{x0+w*.8:.0f} {base} Z", "#000", e=op(.15))
    return b + rect(x0, base - 30, w, 40, "#586a44", 0, op(.5))


def b8_devils(x0, x1, base, top, col="#6a665e"):
    w = x1 - x0
    return path(f"M{x0} {base} L{x0+w*.25:.0f} {top+110} L{x0+w*.42:.0f} {top+40} L{x0+w*.52:.0f} {top} L{x0+w*.62:.0f} {top+60} L{x0+w*.8:.0f} {top+130} L{x1} {base} Z", col) + \
        path(f"M{x0+w*.52:.0f} {top} L{x0+w*.62:.0f} {top+60} L{x0+w*.8:.0f} {top+130} L{x1} {base} L{x0+w*.55:.0f} {base} Z", "#000", e=op(.16))


def b8_cape_range(base, cloud=0.0, seed=3, tx=(520, 1450), tt=170):
    return (b8_lion(-60, 620, base, base - 330) + b8_table_mtn(tx[0], tx[1], base, tt, cloud, seed=seed) + b8_devils(1300, 1700, base, base - 360))


def b8_wheel(x, y, r=62):
    b = circ(x, y, r, "none", 'stroke="#3a2418" stroke-width="12"') + circ(x, y, 12, "#3a2418")
    for a in range(0, 180, 30):
        t = math.radians(a)
        b += line(x - r * math.cos(t), y - r * math.sin(t), x + r * math.cos(t), y + r * math.sin(t), "#4a2e1c", 6)
    return b


def b8_wagon(x, y, s=1.0, flip=1, pax="", horses=2, roof="#6a4a30", body="#6a3c24", pole=True):
    """A Cape 'fura': a covered wagon, leather on the sides, bow to the right. (x, y) = the ground under the wheels. pax: figures in wagon-local coords (bed floor at y -130)."""
    b = b8_wheel(-120, -62) + b8_wheel(130, -62)
    b += rect(-205, -172, 410, 54, body, 5) + rect(-205, -176, 410, 8, "#3a2418")
    b += pax
    b += rect(-205, -150, 410, 34, "#5a3220", 4) + rect(-205, -118, 410, 6, "#2e1a10")
    for px in (-190, -100, 0, 100, 190):
        b += rect(px - 4, -380, 8, 210, "#3a2418")
    b += path("M-230 -350 Q-200 -432 0 -438 Q200 -432 232 -350 L232 -340 Q0 -378 -230 -340 Z", roof) + path("M-230 -344 Q0 -380 232 -344", "none", "#2a1a10", 5)
    b += path("M-226 -344 L-200 -300 L-170 -340 Z", roof) + path("M232 -344 L206 -300 L176 -340 Z", roof)
    b += rect(190, -190, 62, 18, "#3a2418")
    if pole:
        b += line(206, -112, 420, -106, "#3a2418", 7)
    for i in range(horses):
        b += horse(430 + i * 90, -12 - i * 14, .78, 1, col=("#6a3c24", "#2e2420", "#8a5a34")[i % 3])
    return g(b, x, y, s, flip)


def b8_dust(x, y, n, seed, col="#d9b88a", spread=200):
    r = R(seed)
    return "".join(ell(x + r.uniform(-spread, spread), y + r.uniform(-20, 20), r.uniform(30, 80), r.uniform(10, 24), col, op(f"{r.uniform(.15, .4):.2f}")) for _ in range(n))


def b8_gull(x, y, s=1.0):
    return path(f"M{x-20*s:.0f} {y} Q{x-8*s:.0f} {y-14*s:.0f} {x:.0f} {y} Q{x+8*s:.0f} {y-14*s:.0f} {x+20*s:.0f} {y}", "none", "#f4f4f4", 3 * s)


def b8_oak(x, base, h, seed=1, dark=False):
    cols = ("#2f4a2a", "#3b5a30", "#2a4026") if not dark else ("#223a22", "#2a4426", "#1e3220")
    return tree(x, base, h, "#2a1c14", cols, seed)


def b8_aloe(x, y, s=1.0, flower=True):
    b = ""
    for a in (-70, -40, -12, 12, 40, 70):
        t = math.radians(a - 90)
        b += path(f"M0 0 Q{math.cos(t)*40:.0f} {math.sin(t)*60:.0f} {math.cos(t)*86:.0f} {math.sin(t)*104:.0f} Q{math.cos(t)*34+8:.0f} {math.sin(t)*50:.0f} 0 0 Z", "#6f9a6a")
    if flower:
        b += line(0, -10, 6, -160, "#7a5a3a", 6) + "".join(ell(6 + dx, -150 + dy, 10, 16, "#d8602c") for dx, dy in ((0, -22), (-4, 0), (4, 16), (-3, 30), (3, 44)))
    return g(b, x, y, s)


def b8_ground(y, c1="#c9a070", c2="#a8805a"):
    return vgrad(0, y, W, H - y, c1, c2)


def b8_awning(x, y, w, h=70, c1="#d8d0b8", c2="#a04a3a"):
    b = ""
    n = int(w / 40)
    for i in range(n):
        b += rect(x + i * w / n, y, w / n + 1, h, c1 if i % 2 == 0 else c2)
    return b + path(f"M{x} {y+h} " + " ".join(f"q{w/n/2:.0f} 16 {w/n:.0f} 0" for _ in range(n)), c2)


def b8_boy(x, y, s=.62, flip=1, shirt="#d88a40", skin=None, hair="#14100c"):
    f = man(0, 0, 1, 1, coat=shirt, trousers="#6a5a44", hair=hair, style="short", wide=.8, arm=[(24, 40), (70, 30)], arm2=[(0, 50), (20, 60)])
    f += ell(10, -322, 26, 8, "#d9c07a") + ell(10, -330, 14, 8, "#c8ac62")
    if skin: f = tint(f, *skin)
    return g(f, x, y, s, flip)


def b8_porter(x, y, s=1.0, flip=1):
    fig = tint(man(0, 0, 1, 1, coat="#8a6a3a", trousers="#3a3a44", hair="#14100c", style="short", wide=.95, arm=[(10, -4), (16, -66)], arm2=[(-2, -4), (-6, -64)]), "#5a3a28", "#4a2e20")
    fig += rect(-52, -384, 104, 56, "#c8b890", 4) + rect(-52, -358, 104, 6, "#8a7a5a")
    return g(fig, x, y, s, flip)


def b8_ox(x, y, s=1.0, flip=1, col="#7a4a2c"):
    b = ""
    for a in (-84, -56, 56, 86):
        b += path(f"M{a} -78 L{a+4} -34 L{a} 0", "none", col, 18) + ell(a, -2, 12, 6, INK)
    b += ell(0, -118, 124, 54, col) + ell(-96, -130, 40, 46, col) + path("M110 -140 C140 -150 168 -138 190 -112 L190 -86 L150 -82 L110 -104 Z", col)
    b += path("M150 -146 C140 -176 160 -186 176 -176", "none", "#e8dcc0", 8) + path("M164 -142 C168 -178 190 -184 204 -170", "none", "#e8dcc0", 7)
    b += circ(176, -116, 4, INK) + ell(190, -100, 10, 8, "#4a2c1c") + path("M-130 -130 C-160 -110 -156 -80 -160 -60", "none", INK, 8)
    return g(b, x, y, s, flip)


def b8_bird(x, y, s=1.0, rot=0, body="#2fb8a0", wing="#d83a8a"):
    b = ell(0, 0, 16, 7, body) + circ(14, -2, 6, "#1fa088") + path("M18 -2 L50 -8", "none", "#222", 2.4) + path("M-14 0 L-34 6 L-30 -4 Z", "#e8a838")
    b += path("M-2 -4 Q-14 -34 -34 -38 Q-18 -20 -8 -2 Z", wing, e=op(.85)) + path("M2 -2 Q4 -30 -10 -44 Q8 -24 10 -2 Z", wing, e=op(.7))
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">{b}</g>'


def b8_candlestick(x, y, s=1.0, lit=False):
    b = ell(0, 0, 18, 5, "#a8782e") + rect(-4, -52, 8, 52, "#c8963e") + ell(0, -26, 9, 6, "#c8963e") + rect(-12, -58, 24, 8, "#c8963e", 3) + rect(-5, -92, 10, 36, "#e8dcb0")
    if lit:
        b += glow(0, -110, 70, "#ffd27a", .6) + path("M0 -118 C7 -106 4 -98 0 -96 C-4 -98 -6 -106 0 -118 Z", "#ffd04a")
    return g(b, x, y, s)


def b8_cape_houses(base, y0=0, seed=2, x0=-20, x1=1620, mute="#00000000"):
    return quay_houses(x0, x1, base, seed, cols=("#efe8d6", "#e4d2b0", "#d8c8a8", "#f0e4c8", "#c8b890"), roofs=("#6a5a4a", "#7a6a5a", "#8a4a38"))


# ---------------------------------------------------------------- 801 wagons leave Simon's Bay
def b8_wagons_leave():
    b = sky_day("#8fb4dc", "#e4eef0", 520)
    b += cloud(1250, 120, 1.1) + cloud(450, 200, .8, o=.7)
    b += sea(330, "#3f7aa6", "#235a86", seed=12, waves=26, h=260)
    b += path("M0 560 L0 70 L330 20 L640 160 L780 420 L840 560 Z", "#7a7a7e") + path("M0 560 L0 70 L330 20 L460 160 L420 560 Z", "#8d8d90")
    for i in range(8):
        b += path(f"M{40+i*90} {60+i*22} L{70+i*95} {250+i*15} L{120+i*90} {540}", "none", "#55555a", 10, op(.35))
    b += hill(40, "#8aa070", 5, 18, 700) if False else ""
    r = R(8)
    for _ in range(40):
        b += ell(r.uniform(20, 760), r.uniform(50, 120) + 0, r.uniform(16, 40), r.uniform(8, 18), "#6a7e4a")
    for _ in range(24):
        xx = r.uniform(10, 780); yy = r.uniform(180, 560)
        b += ell(xx, yy, r.uniform(14, 34), r.uniform(8, 16), r.choice(["#5f7a48", "#7a8c58", "#6a6a50"]), op(.8))
    b += b8_ground(560, "#d6b47e", "#a8845a")
    b += path("M0 880 Q500 640 1100 600 Q1500 585 1600 590 L1600 650 Q1300 650 900 700 Q500 780 120 900 L0 900 Z", "#c49a6a") + path("M0 880 Q500 640 1100 600 Q1500 585 1600 590", "none", "#e4c898", 6, op(.6))
    b += b8_dust(1000, 690, 6, 3)
    b += "".join(b8_gull(x, y, s) for x, y, s in ((1020, 210, 1.6), (1160, 160, 1.2), (900, 290, 1.0), (1320, 250, 1.1)))
    far = b8_wagon(1290, 612, .42, 1, goncharov(-30, -130, .6, 1, sit=True) + baron(60, -130, .6, 1, sit=True), horses=2)
    b += far
    pax = goncharov(-80, -130, .62, 1, sit=True, arm=[(24, 50), (60, 70)]) + baron(40, -130, .62, 1, sit=True) + officer(-170, -130, .62, 1, sit=True) + tint(malay(220, -172, .62, 1, sit=True), "#a8704a", "#8a5a3c")
    b += b8_wagon(560, 840, .85, 1, pax, horses=2)
    for xx, yy in ((1180, 640), (1420, 700)):
        b += tufts(int(xx), yy, yy + 40, 4, "#6a7a44")
    b += b8_aloe(1480, 800, .9)
    return b


# ---------------------------------------------------------------- 802 Halfway inn
def b8_halfway_inn():
    b = rect(0, 0, W, 620, "#a8825a")
    for x in range(0, W, 110):
        b += rect(x, 0, 4, 620, "#6a4a2c", 0, op(.35))
    b += rect(0, 590, W, 40, "#6a4a2c") + vgrad(0, 630, W, 270, "#5a3a24", "#2e1c12") + "".join(line(800 + (x - 800) * .5, 630, x, H, "#000", 3, op(.25)) for x in range(-500, 2200, 150))
    # window with the big cedar outside
    b += rect(1070, 90, 340, 330, "#4a2e1c", 6) + vgrad(1086, 106, 308, 298, "#9ec6e4", "#d9e8ec") + b8_oak(1240, 400, 300, 4) + rect(1086, 330, 308, 74, "#5a8a46") + line(1240, 106, 1240, 404, "#4a2e1c", 9) + line(1086, 250, 1394, 250, "#4a2e1c", 9)
    # trophies: buffalo horns, deer head, stuffed birds, pictures
    for hx, dr in ((330, 1), (690, -1)):
        b += path(f"M{hx} 210 C{hx+dr*70} 170 {hx+dr*190} 160 {hx+dr*226} 60 C{hx+dr*150} 130 {hx+dr*60} 130 {hx} 170 Z", "#2a1c14") + path(f"M{hx} 210 C{hx-dr*70} 170 {hx-dr*190} 160 {hx-dr*226} 60 C{hx-dr*150} 130 {hx-dr*60} 130 {hx} 170 Z", "#2a1c14") + path(f"M{hx-30} 170 L{hx+30} 170 L{hx+24} 230 L{hx-24} 230 Z", "#5a3a22")
    b += rect(470, 90, 120, 150, "#6a4a2c", 6) + ell(530, 150, 42, 50, "#b0804a") + path("M510 112 L490 54 M550 112 L572 54 M500 100 L476 76 M560 100 L584 76", "none", "#5a3a22", 6) + ell(530, 188, 26, 32, "#c89a64") + circ(520, 170, 4, INK) + circ(548, 170, 4, INK) + ell(534, 196, 8, 6, "#3a2418")
    b += frame(760, 110, 150, 110, "#6a7a50") + frame(930, 140, 100, 78, "#7a6a52")
    b += rect(150, 300, 560, 12, "#4a2e1c")
    for i, c in enumerate(("#c85a3a", "#3a7a8a", "#e8c050", "#8a5a9a", "#f0e8d8", "#3a7a5a")):
        b += ell(190 + i * 88, 280, 22, 20, c) + path(f"M{170+i*88} 296 q20 -12 40 0", "none", "#00000040", 4)
    # table with breakfast
    people = goncharov(500, 640, .92, 1, sit=True, arm=[(26, 60), (60, 90)]) + baron(1010, 650, .92, -1, sit=True, arm=[(24, 60), (50, 90)]) + officer(760, 600, .88, 1, sit=True)
    b += people
    b += table(780, 520, 800, 190, "#efe6d0")
    b += plate(520, 536, "#f0d04a", .9) + plate(700, 540, "#b8603a", .9) + plate(880, 538, "#d98a7a", .9) + plate(1030, 534, "#f0d04a", .85)
    b += rect(760, 478, 30, 52, "#3a6a8a", 4) + rect(768, 462, 14, 20, "#3a6a8a")
    b += tint(man(1370, 900, 1.0, -1, coat="#6a5a3a", trousers="#2a2a30", hair="#14100c", style="short", arm=[(20, 50), (40, 80)]), "#5a3a28", "#4a2e20")
    return b


# ---------------------------------------------------------------- 803 oak avenue
def b8_oak_avenue():
    b = sky_day("#8fb4dc", "#e8f0ea", 560)
    b += b8_lion(-100, 700, 520, 300, "#7a8c70") + b8_table_mtn(800, 1700, 520, 250, 0, "#8a8a88", 5)
    b += rect(0, 440, W, 120, "#7a9a5a", 0, op(.5))
    b += vgrad(0, 520, W, 380, "#7a9a5a", "#4a6a3a") + path("M0 900 L700 520 L900 520 L1600 900 Z", "#cda57a") + path("M700 520 L900 520 L1050 900 L560 900 Z", "#d8b88c", e=op(.5))
    for k, (xl, bl, h, sd) in enumerate(((-30, 910, 800, 1), (250, 760, 600, 2), (480, 640, 430, 3), (640, 580, 270, 4))):
        b += b8_oak(xl + 0, bl, h, sd, dark=k < 2) + b8_oak(W - xl, bl, h, sd + 9, dark=k < 2)
    b += path("M0 0 L1600 0 L1600 140 Q1200 220 800 150 Q400 220 0 140 Z", "#2a4026") + "".join(ell(x, 140 + (60 if 300 < x < 1300 else 0) * 0, 120, 70, "#34502c") for x in range(-40, 1700, 160))
    r = R(11)
    for _ in range(50):
        b += ell(r.uniform(480, 1120), r.uniform(560, 890), r.uniform(18, 60), r.uniform(4, 10), "#fff2c0", op(f"{r.uniform(.12, .3):.2f}"))
    pax = goncharov(-70, -130, .62, 1, sit=True, arm=[(24, 50), (56, 66)]) + baron(50, -130, .62, 1, sit=True) + tint(malay(220, -172, .62, 1, sit=True), "#a8704a", "#8a5a3c")
    b += b8_wagon(800, 700, .5, 1, pax, horses=2)
    b += b8_dust(1000, 705, 4, 7, spread=120)
    # a cabriolet and a rider coming the other way
    b += b8_wagon(1180, 880, .0001) if False else ""
    b += horse(1180, 800, .5, -1, "#6a3c24") + man(1180, 800 - 90 * .5, .5, -1, sit=True, coat="#3a3a4a", hair="#4a3a28")
    return b


# ---------------------------------------------------------------- 805 Welch's hotel: hall, Caroline in the buffet window
def b8_welch_hotel():
    b = rect(0, 0, W, 640, "#e9e0c8") + vgrad(0, 0, W, 90, "#ffffff", "#e9e0c8", "#e9e0c8")
    b += rect(0, 640, W, 260, "#8a6a44") + "".join(line(800 + (x - 800) * .45, 640, x, H, "#3a2418", 3, op(.4)) for x in range(-500, 2200, 140))
    # skylight shaft
    b += path("M560 0 L1040 0 L1160 640 L440 640 Z", "#fff6d0", e=op(.35))
    # staircase left
    b += path("M0 250 L420 640 L420 700 L0 700 Z", "#5a3a22") + path("M0 250 L420 640", "none", "#2e1c12", 14)
    for i in range(10):
        b += line(i * 42, 270 + i * 38, i * 42, 330 + i * 38, "#2e1c12", 6)
    # courtyard door at the right with vine trellis
    b += rect(1240, 160, 300, 480, "#2e2a22", 6) + rect(1254, 174, 272, 466, "#a8c88a") + rect(1254, 174, 272, 120, "#cfe0d4")
    for i in range(7):
        b += line(1254 + i * 40, 174, 1254 + i * 40 + 20, 640, "#6a4a2a", 5)
    b += "".join(circ(1270 + (i * 53) % 250, 230 + (i * 71) % 300, 11, "#d8b04a") for i in range(14))
    # buffet window with Caroline
    b += rect(520, 270, 520, 360, "#2e1c12", 8) + rect(540, 290, 480, 340, "#4a3a34")
    
    b += ell(780, 560, 130, 160, "#3a2a26", op(.0))
    b += woman(640, 530, .62, 1, dress="#4a4048", hair="#9a9488", style="bun", sit=True, wide=1.3, seat="#3a2a26") if False else ""
    b += rect(560, 430, 130, 110, "#6a2a36", 12) + rect(548, 500, 160, 60, "#7a3a46", 10) + woman(630, 520, .58, 1, dress="#4a4048", hair="#9a9488", style="bun", sit=True, wide=1.3)
    b += woman(820, 600, .86, 1, dress="#cfd6e8", hair="#c89a54", style="bun", arm=[(10, 70), (-20, 118)], arm2=[(0, 70), (36, 118)])
    b += rect(540, 560, 480, 56, "#5a3a22") + rect(528, 552, 504, 14, "#7a5a38")
    b += path("M610 330 Q670 380 640 470 L560 470 Z", "#a8483a", e=op(.0))
    b += woman(900, 650, .88, -1, dress="#4a4048", hair="#9a9488", style="bun", sit=True, wide=1.4, seat="#3a2a26") if False else ""
    b += rect(1010, 300, 24, 330, "#2e1c12") + rect(526, 262, 508, 18, "#2e1c12")
    # round table with candlesticks in the hall
    b += ell(980, 760, 130, 26, "#3a2418") + rect(960, 700, 40, 60, "#2e1c12") + "".join(b8_candlestick(900 + i * 36, 756, .6) for i in range(5))
    # the arrivals and the staff
    b += tint(man(130, 900, 1.0, 1, coat="#2a2a34", trousers="#2a2a34", shirt="#f4ecd8", hair="#14100c", arm=[(20, 50), (40, 90)]), "#5a3a28", "#4a2e20")
    b += tint(man(250, 900, 1.0, 1, coat="#c85a48", trousers="#efe6d0", shirt="#f4ecd8", hair="#14100c"), "#a8704a", "#8a5a3c") + rect(222, 520, 56, 24, "#c8302a", 8)
    b += goncharov(360, 900, 1.0, 1, arm=[(30, 40), (66, 56)], kind="blue") if False else ""
    # the crowd of officers pressing to the window
    b += baron(380, 900, 1.05, 1, arm=[(18, 60), (46, 90)]) + officer(500, 900, 1.05, 1) + posyet(600, 900, 1.05, 1) + goncharov(1210, 900, 1.08, -1, arm=[(20, 50), (24, 80)])
    b += officer(1330, 900, 1.05, -1, arm=[(18, 60), (40, 100)])
    b += woman(1410, 900, 1.0, -1, dress="#4a4048", hair="#9a9488", style="bun", wide=1.4)
    return b


# ---------------------------------------------------------------- 807 botanical garden
def b8_botanical_garden():
    b = sky_day("#8fb4dc", "#e4eef0", 480)
    b += hill(430, "#6f8a5a", 3, 20) + b8_table_mtn(620, 1520, 470, 150, 0, "#7f7a70", 4) + b8_lion(-200, 700, 480, 250, "#6f8056")
    b += rect(0, 470, W, 430, "#8ab25a") + vgrad(0, 470, W, 430, "#7ca852", "#56803c")
    b += path("M600 900 Q720 700 960 560 L1040 560 Q860 700 960 900 Z", "#e2d2b0")
    # tall pines/firs at the sides, a pear tree in the middle
    b += tree(120, 760, 520, "#2a1c14", ("#2f4a2a", "#3b5a30"), 3) + tree(1500, 780, 540, "#2a1c14", ("#2f4a2a", "#3b5a30"), 5)
    b += tree(1000, 640, 280, "#3a2a1c", ("#6a8a3a", "#7a9a44", "#5c7a34"), 8)
    b += "".join(ell(990 + dx, 520 + dy, 12, 16, "#c8b84a") for dx, dy in ((-60, 30), (10, 60), (70, 10), (-20, -20)))
    # the broom tree: only long green rods hanging down
    for k in range(34):
        x0 = 300 + (k * 17) % 160
        b += path(f"M{x0} 420 Q{x0+(k%5-2)*40} 560 {x0+(k%7-3)*14} {640+(k%4)*18}", "none", "#5f8a3a", 5, op(.9))
    b += path("M360 450 L350 700", "none", "#3a2a1c", 18) + ell(370, 420, 130, 52, "#6f9a44")
    # dahlia bed and aloes and cacti
    for i in range(26):
        b += circ(1090 + (i * 41) % 380, 760 + (i * 29) % 90, 18, ("#d8302a", "#e8c030", "#c84a8a", "#f0f0e0")[i % 4]) + circ(1090 + (i * 41) % 380, 760 + (i * 29) % 90, 7, "#f4e08a")
    for x, y, s in ((1000, 860, .9), (1560, 860, 1.1), (180, 870, 1.0)):
        b += b8_aloe(x, y, s)
    for i in range(7):
        x, y = 640 + i * 55, 800 + (i % 3) * 20
        b += path(f"M{x} {y} q-6 -60 6 -90 q14 14 4 90 Z", "#4f8a4a") + (circ(x + 4, y - 96, 6, "#e85a8a") if i % 2 else "")
    # Goncharov and the baron walking, looking at the plants
    b += goncharov(780, 880, 1.1, 1, arm=[(24, 70), (66, 94)]) + baron(660, 860, 1.0, 1, arm=[(12, 70), (14, 112)]) + posyet(890, 840, .92, -1)
    return b


# ---------------------------------------------------------------- 809 villa terrace
def b8_villa_terrace():
    b = sky_day("#7ea8d6", "#dce8ec", 440)
    b += b8_table_mtn(1000, 1700, 470, 90, 0, "#7f7a70", 6) + b8_lion(300, 1100, 470, 230, "#6f8056")
    b += rect(0, 440, W, 120, "#8aa062")
    # the city below: rows of roofs, the bay and the Tiger hills
    b += rect(0, 400, W, 60, "#4a7aa6") + path("M0 400 Q400 340 800 380 Q1200 340 1600 390 L1600 420 L0 420 Z", "#8a98b8", e=op(.6))
    b += b8_cape_houses(500, seed=9, x0=-20, x1=1620)
    b += "".join(path(f"M{x} 420 l8 -40 l8 40 Z", "#fff", e=op(.9)) for x in (300, 520, 760))
    b += tree(180, 560, 260, "#2a1c14", ("#3b5a30", "#4e6a3a"), 3)
    # stone terrace wall and bench
    b += rect(0, 560, W, 70, "#b8aa8e") + "".join(line(x, 560, x, 630, "#8a7e68", 3) for x in range(0, W, 90)) + rect(0, 548, W, 16, "#d4c8aa")
    b += rect(0, 630, W, 270, "#a89878") + "".join(line(0, 650 + k * 40, W, 650 + k * 40, "#8a7a5a", 2, op(.5)) for k in range(6))
    # vine pergola
    b += rect(60, 0, 40, 620, "#4a3a2a") + rect(1500, 0, 40, 620, "#4a3a2a") + rect(0, 0, W, 50, "#4a3a2a")
    for i in range(26):
        b += ell(60 + i * 62, 60 + (i % 3) * 18, 50, 30, "#4a7a38") + (circ(70 + i * 62, 120 + (i % 4) * 10, 9, "#7a3a6a") if i % 2 else "")
    # benches and the three men; the servant brings water
    b += rect(300, 770, 520, 22, "#c8bca0") + rect(300, 792, 24, 90, "#a89a80") + rect(796, 792, 24, 90, "#a89a80")
    b += goncharov(420, 880, 1.0, 1, sit=True, arm=[(20, 56), (46, 90)]) + baron(560, 880, 1.0, 1, sit=True) + officer(700, 880, 1.0, -1, sit=True)
    ser = woman(1090, 900, 1.08, -1, dress="#a8503a", hair="#f4f0e4", style="scarf", arm=[(30, 60), (-30, 70)], arm2=[(20, 70), (-34, 76)])
    ser = tint(ser, "#b88a64", "#9a7048")
    b += ser + rect(1020, 650, 40, 36, "#d8d0b8", 4) + ell(1040, 650, 20, 6, "#8a8678") + ell(1040, 622, 18, 5, "#bcd8ea")
    return b


# ---------------------------------------------------------------- 810 the tablecloth falls
def b8_tablecloth():
    b = sky_day("#6f9ccc", "#cfe0ea", 560)
    b += b8_lion(-80, 600, 600, 340, "#6f8056") + b8_table_mtn(540, 1560, 600, 120, .42, "#7f7a70", 7)
    b += path("M600 120 Q1000 70 1500 130 L1500 210 Q1000 330 600 230 Z", "#ffffff", e=op(.0))
    b += rect(0, 600, W, 300, "#c8a878") + b8_cape_houses(640, seed=6, x0=-20, x1=1620)
    b += vgrad(0, 640, W, 260, "#c9a070", "#9a7650")
    b += path("M0 900 L0 780 L1600 700 L1600 900 Z", "#a8845a")
    # houses of the street in the foreground left and right
    b += rect(-20, 380, 360, 520, "#e4d6b4") + path("M-30 380 L160 300 L350 380 Z", "#7a5a48") + rect(40, 480, 70, 100, "#4a4450") + rect(190, 480, 70, 100, "#4a4450")
    b += rect(1280, 420, 360, 480, "#d8c8a4") + path("M1270 420 L1460 340 L1650 420 Z", "#6a5a4a") + rect(1330, 520, 70, 100, "#4a4450") + rect(1480, 520, 70, 100, "#4a4450")
    # the travellers: seen from behind-right, all looking up at the mountain
    pts = [(360, 880, goncharov, dict(kind="blue", arm=[(18, 10), (40, -30)])), (500, 860, baron, dict(arm=[(18, 20), (30, -20)])),
           (640, 850, officer, dict()), (790, 870, posyet, dict(arm=[(20, 10), (50, -40)])), (930, 860, avvakum, dict())]
    for x, y, f, kw in pts:
        b += f(x, y, 1.0, 1, **kw)
    b += b8_dust(1000, 800, 4, 4, spread=150)
    return b


# ---------------------------------------------------------------- 812 the street crowd
def b8_street_crowd():
    b = sky_day("#86b0da", "#e8eef0", 400)
    b += b8_table_mtn(420, 1420, 470, 70, 0, "#8d8a84", 3) + b8_lion(-60, 520, 470, 260, "#6f8056") + b8_cape_houses(520, seed=21)
    b += b8_table_mtn(1100, 1700, 330, 160, 0, "#8d8a84", 3) if False else ""
    b += vgrad(0, 520, W, 380, "#d2ae7c", "#a8845a")
    b += "".join(line(800 + (x - 800) * .3, 520, x, H, "#8a6a44", 3, op(.25)) for x in range(-400, 2200, 220))
    b += b8_awning(40, 360, 280) + b8_awning(1300, 380, 280, 70, "#e8e0c8", "#3a6a8a")
    # far figures
    b += man(1180, 640, .38, -1, coat="#2e3a8a", trousers="#e8e8ec", hair="#6a4a30", style="short", sit=False) + man(1250, 650, .38, 1, coat="#e8e8ec", trousers="#ece7d8", hair="#6a4a30") + sailor(1120, 650, .38, 1)
    # the ox wagon with a Malay driver on the left, yellow-red dust
    b += b8_dust(380, 700, 6, 6, "#d8a068", 220)
    b += b8_ox(660, 780, .72, 1, "#7a4a2c") + b8_ox(430, 790, .72, 1, "#9a6a3c")
    b += line(120, 720, 590, 700, "#3a2418", 7)
    b += b8_wheel(190, 800, 58) + rect(40, 640, 280, 70, "#6a3c24", 4) + rect(40, 626, 280, 10, "#4a2a18")
    b += g(tint(man(0, 0, 1, 1, coat="#c85a48", trousers="#efe6d0", hair="#14100c", wide=.92, arm=[(30, 20), (74, 60)]), "#a8704a", "#8a5a3c") + rect(-6, -264, 26, 16, "#f4f4ec") + path("M-40 -300 L8 -350 L56 -300 Z", "#d9c07a"), 160, 650, .6, 1)
    # the porter with a bundle, a "kuli"
    b += b8_porter(980, 820, .95, 1)
    # the Englishman on the right, giving orders coldly, and an English lady
    b += englishman(1300, 890, 1.05, -1, arm=[(30, 30), (66, 40)])
    b += englishwoman(1470, 890, 1.0, -1, dress="#6a7aa8", arm=[(30, 40), (20, 60)])
    # a black old woman with a scarf selling something, a coloured coachman
    b += tint(woman(780, 900, 1.0, 1, dress="#6a4a3a", hair="#f0eee6", style="scarf"), "#5a3a28", "#4a2e20")
    b += rect(740, 760, 90, 20, "#c89a54", 4) + "".join(circ(755 + i * 22, 752, 11, c) for i, c in enumerate(("#a83a4a", "#c8a030", "#a83a4a", "#7a3a8a")))
    # children
    b += tint(child(560, 880, 1.0, 1, "#d8a040", "#14100c"), "#8a5a3c", "#744a30") + child(520, 900, 1.0, -1, "#6a8a5a", "#e2b45c") + tint(child(880, 900, 1.0, 1, "#a8484a", "#14100c"), "#5a3a28", "#4a2e20")
    return b


# ---------------------------------------------------------------- 814 Richard rings the dinner bell
def b8_richard(x, y, s=1.0, flip=1, tilt=0, bell=True, **k):
    a1 = k.pop("arm", [(34, 20), (24, -38)])
    sh = -140 - 122
    fig = tint(man(0, 0, 1, 1, coat="#2e2e3a", trousers="#2e2e3a", shirt="#f4ecd8", hair="#14100c", style="short", wide=.92, arm=a1, tilt=tilt, **k), "#a8704a", "#8a5a3c")
    fig += path(f"M-24 {sh-52} Q6 {sh-86} 34 {sh-50} L22 {sh-40} Q6 {sh-58} -14 {sh-40} Z", "#c8302a")
    if bell:
        hx, hy = a1[1][0], sh + a1[1][1]
        fig += path(f"M{hx-16} {hy-4} Q{hx-16} {hy-34} {hx} {hy-38} Q{hx+16} {hy-34} {hx+16} {hy-4} Z", GOLD) + circ(hx, hy, 5, "#8a6a28") + rect(hx - 4, hy - 52, 8, 16, "#8a6a28")
    return g(fig, x, y, s, flip)


def b8_richard_bell():
    b = rect(0, 0, W, 640, "#e9e0c8") + path("M520 0 L1080 0 L1200 640 L400 640 Z", "#fff6d0", e=op(.4))
    b += rect(0, 640, W, 260, "#7a5a38") + "".join(line(800 + (x - 800) * .45, 640, x, H, "#3a2418", 3, op(.4)) for x in range(-500, 2200, 140))
    b += ell(800, 640, 380, 26, "#c8a870", op(.25))
    b += path("M0 200 L450 660 L450 730 L0 730 Z", "#5a3a22") + path("M0 200 L450 660", "none", "#2e1c12", 14)
    for i in range(10):
        b += line(i * 45, 230 + i * 42, i * 45, 292 + i * 42, "#2e1c12", 6)
    b += rect(1280, 120, 260, 520, "#3a3228", 4) + rect(1292, 132, 236, 508, "#aac88c") + "".join(line(1292 + i * 40, 132, 1292 + i * 40 + 18, 640, "#6a4a2a", 5) for i in range(6))
    b += "".join(circ(1310 + (i * 47) % 200, 190 + (i * 61) % 360, 11, "#d8b04a") for i in range(12))
    b += rect(580, 160, 160, 280, "#4a3a2a", 5) + rect(592, 172, 136, 256, "#3a2e26")
    b += ell(780, 720, 180, 40, "#3a2418") + rect(740, 600, 80, 120, "#2e1c12") + ell(780, 600, 200, 36, "#5a3a22")
    b += "".join(b8_candlestick(640 + i * 46, 600, .9) for i in range(7))
    b += b8_richard(1000, 880, 1.2, -1, tilt=-4, arm=[(38, 18), (30, -44)])
    b += goncharov(260, 880, 1.15, 1, arm=[(16, 70), (30, 116)])
    b += tint(woman(1180, 780, .9, -1, dress="#9a8a8a", hair="#c89a54", style="bun"), SKIN, SKIN2)
    return b


# ---------------------------------------------------------------- 815 dinner, roast beef
def b8_dinner_table():
    b = rect(0, 0, W, 560, "#9a2e36") + "".join(rect(x, 0, 16, 560, "#7a1e28", 0, op(.5)) for x in range(20, W, 90)) + rect(0, 520, W, 40, "#4a2418") + rect(0, 560, W, 340, "#4a2e1c")
    b += rect(200, 60, 270, 330, "#3a2418", 6) + rect(216, 76, 238, 298, "#8aa0b8") + "".join(rect(216, 76 + i * 30, 238, 12, "#3a2418", 0, op(.35)) for i in range(10))
    b += frame(1100, 90, 260, 180, "#6a6a50") + frame(1400, 120, 110, 140, "#5a6a50")
    b += glow(800, 120, 400, "#ffd890", .55) + rect(790, 0, 20, 80, "#3a2418") + ell(800, 90, 70, 18, "#c8963e") + path("M740 90 L860 90 L840 130 L760 130 Z", "#f4e8c0") + ell(800, 130, 40, 7, "#ffe8a0")
    ppl = goncharov(330, 735, 1.0, 1, sit=True, arm=[(24, 60), (60, 84)]) + englishman(640, 735, 1.0, -1, hat=False, sit=True, hair="#8a8478", beard=None, moust="#8a8478", arm=[(30, 50), (80, 90)], coat="#2a2a30") + baron(1010, 735, 1.0, -1, sit=True) + posyet(1180, 735, 1.0, -1, sit=True) + officer(1350, 735, 1.0, -1, sit=True) + officer(1500, 735, 1.0, -1, sit=True, hair="#2a1c14")
    b += ppl
    b += table(800, 640, 1560, 220, "#f2ecda")
    b += path("M440 640 Q500 560 600 560 Q700 560 760 640 Z", "#8a8a8e") + ell(600, 570, 18, 12, "#cfcfd4")
    b += ell(580, 640, 120, 22, "#cfcfd4") + ell(580, 628, 92, 28, "#8a3a2a") + ell(540, 618, 40, 12, "#b8604a") + ell(620, 616, 40, 12, "#b8604a")
    b += line(640, 590, 700, 640, "#cfcfd4", 7) + path("M560 580 L760 590 L750 600 L560 596 Z", "#d8d8e0")
    for x in (790, 900, 1010, 1150, 1290, 1420):
        b += ell(x, 650, 64, 14, "#bfc4cc") + path(f"M{x-50} 646 Q{x} 570 {x+50} 646 Z", "#d8dce4") + circ(x, 576, 8, "#aab0ba")
    for x, y in ((270, 650), (1500, 650)):
        b += rect(x - 12, y - 66, 24, 70, "#3a1c22", 4) + rect(x - 6, y - 90, 12, 28, "#3a1c22")
    b += b8_richard(1480, 900, 1.05, -1, bell=False, arm=[(30, 80), (44, 120)])
    return b


# ---------------------------------------------------------------- 816 Richard grimaces
def b8_richard_grimace():
    b = rect(0, 0, W, 560, "#b8884a") + "".join(rect(x, 0, 10, 560, "#8a5a2a", 0, op(.35)) for x in range(0, W, 120)) + rect(0, 560, W, 340, "#4a2e1c")
    b += glow(300, 140, 420, "#ffd890", .45)
    b += rect(150, 120, 190, 300, "#3a2418", 6) + rect(164, 134, 162, 272, "#2a2a30") + "".join(ell(190 + (i % 3) * 52, 190 + (i // 3) * 66, 22, 14, ("#c8c8d0", "#d8a050", "#c85a3a")[i % 3]) for i in range(9))
    b += englishman(300, 800, .95, 1, hat=False, sit=True, hair="#7a6a52", beard=None) if False else ""
    b += posyet(300, 725, 1.0, 1, sit=True, arm=[(26, 50), (60, 70)]) + goncharov(560, 735, 1.0, 1, sit=True, arm=[(24, 56), (50, 80)])
    b += table(700, 620, 1100, 200, "#f2ecda")
    for x in (400, 600, 880, 1100):
        b += ell(x, 622, 56, 12, "#bfc4cc") + rect(x - 22, 586, 44, 36, "#d8d0b8", 5)
    b += b8_richard(1040, 900, 1.45, -1, tilt=-9, bell=False, arm=[(20, 60), (8, 6)])
    b += g(path("M-30 0 L30 0", "none", INK, 0), 0, 0)
    return b


# ---------------------------------------------------------------- 818 the pier at night, the moon rises
def b8_pier_moonrise():
    b = sky_night(520, 14, 110)
    b += moon(520, 250, 62) + glow(520, 250, 360, "#cfd8ff", .3)
    b += hill(470, "#1a2040", 8, 30) + path("M900 520 L1100 360 L1260 330 L1400 400 L1600 380 L1600 540 Z", "#141a38")
    b += sea(520, "#1e2c5c", "#0c1230", seed=18, waves=26, foam="#9aa8d8")
    b += path("M440 540 L600 540 L660 900 L330 900 Z", "#cfe0ff", e=op(.16)) + "".join(line(470 + i * 8, 560 + i * 36, 560 - i * 8, 560 + i * 36, "#e8f0ff", 3, op(.4)) for i in range(8))
    b += ell(1380, 566, 330, 24, "#9aa0b8", op(.3))
    b += distant_ship(1020, 600, .42, "#6a7090") + frigate(1250, 600, .26, 1, sails=False, hull="#0a0c18") + lantern(1250, 540, .6)
    b += "".join(circ(x, y, 4, "#ffd27a") for x, y in ((120, 520), (180, 530), (240, 525), (300, 535)))
    b += rect(0, 700, W, 200, "#10122a") + path("M0 760 Q200 690 520 730 Q760 760 980 720 Q1300 690 1600 750 L1600 900 L0 900 Z", "#1c2038")
    b += rocks(5, 770, 5, "#252a48") + path("M240 810 Q300 730 520 740 Q760 740 880 810 L900 900 L200 900 Z", "#2e3454") + path("M300 780 Q520 740 800 780", "none", "#5a6490", 4, op(.5))
    f = f'<g {NIGHT}>' + goncharov(420, 850, 1.0, 1, sit=True, arm=[(22, 56), (40, 100)]) + baron(560, 850, 1.0, 1, sit=True) + officer(700, 852, 1.0, 1, sit=True) + '</g>'
    b += f
    b += path("M0 900 L0 820 Q200 800 360 860 L400 900 Z", "#10122a")
    return b


# ---------------------------------------------------------------- 819 the two women yawn
def b8_yawning():
    b = rect(0, 0, W, 640, "#d8c8a4") + "".join(rect(x, 0, 8, 640, "#b8a47c", 0, op(.5)) for x in range(10, W, 70)) + rect(0, 640, W, 260, "#6a4a2e")
    b += "".join(line(800 + (x - 800) * .45, 640, x, H, "#2e1c12", 3, op(.4)) for x in range(-500, 2200, 140))
    # the buffet window: a dark room lit by one lamp, a sofa, two women
    b += rect(330, 140, 800, 440, "#2e1c12", 8) + rect(348, 158, 764, 404, "#5a3a2e") + glow(740, 330, 360, "#ffc873", .5)
    b += rect(348, 520, 764, 42, "#3a2418") + path("M388 380 Q388 320 440 320 L1020 320 Q1072 320 1072 380 L1072 530 L388 530 Z", "#7a2e3a") + rect(380, 470, 700, 70, "#8a3a46", 14)
    b += rect(348, 560, 764, 20, "#6a4a2a")
    mrs = woman(600, 540, 1.0, 1, dress="#4a4048", hair="#a8a49c", style="bun", sit=True, wide=1.45, arm=[(28, 30), (32, -30)], arm2=[(0, 60), (10, 90)])
    car = woman(900, 540, 1.0, -1, dress="#c8d4e8", hair="#d8a85a", style="bun", sit=True, arm=[(24, 30), (30, -28)], arm2=[(0, 60), (10, 90)])
    b += mrs + car
    b += lamp(1010, 330, .7, "#d8703c")
    b += rect(348, 158, 764, 18, "#2e1c12")
    # the hall table with a row of candlesticks (brass and tallow), the traveller yawning
    b += ell(1250, 780, 190, 30, "#3a2418") + rect(1226, 720, 48, 60, "#2e1c12") + ell(1250, 720, 210, 34, "#5a3a22")
    b += "".join(b8_candlestick(1100 + i * 48, 716, 1.0, lit=(i == 4)) for i in range(7))
    b += goncharov(300, 890, 1.1, 1, kind="blue", arm=[(26, 20), (28, -34)]) if False else ""
    b += goncharov(1450, 900, 1.15, -1, arm=[(26, 20), (28, -34)], tilt=-4)
    return b


# ---------------------------------------------------------------- 820 mosquito night
def b8_mosquito():
    b = rect(0, 0, W, 660, "#6a5a4c") + "".join(rect(x, 0, 22, 660, "#5a4a3c", 0, op(.5)) for x in range(0, W, 110))
    b += path("M0 660 L1600 660 L1600 900 L0 900 Z", "#2e2018") + rect(0, 650, W, 16, "#1e1410")
    b += ell(420, 90, 120, 44, "#4a3e34", op(.8)) + path("M60 300 L140 380 M1480 200 L1540 330", "none", "#3a2e24", 6, op(.6))
    # the shutter and the window with a broken pane, moonlight
    b += rect(1180, 120, 300, 420, "#2e1c12", 6) + vgrad(1196, 136, 268, 388, "#16204a", "#2a3a6a") + moon(1300, 230, 34) + line(1330, 136, 1330, 524, "#2e1c12", 10) + line(1196, 340, 1404, 340, "#2e1c12", 10)
    b += path("M1224 380 L1290 330 L1300 420 L1250 470 Z", "#16204a") + path("M1224 380 L1290 330 L1300 420 L1250 470 Z", "none", "#8a9ac8", 3, op(.6))
    b += path("M1060 130 L1480 130 L1520 660 L1020 660 Z", "#c8d8ff", e=op(.08))
    # the wide bed with a curtain
    b += rect(200, 180, 760, 40, "#4a2a2a") + path("M200 220 Q240 400 220 520 L300 520 Q300 400 300 220 Z", "#7a3a3a") + path("M960 220 Q920 400 940 520 L860 520 Q860 400 860 220 Z", "#7a3a3a")
    b += rect(220, 430, 740, 150, "#5a3a24", 8) + rect(220, 400, 40, 260, "#3a2418") + rect(920, 460, 40, 200, "#3a2418")
    b += rect(240, 540, 700, 40, "#e8e0cc") + rect(260, 580, 660, 80, "#4a2e1c")
    figs = goncharov(480, 560, 1.0, 1, sit=True, coat="#efe9dc", shirt="#efe9dc", arm=[(20, 20), (36, -34)], arm2=[(8, 70), (30, 80)], tilt=-8)
    b += figs
    b += path("M520 500 L930 520 L930 600 L500 600 Z", "#e4d8bc", e=op(.97)) + path("M520 500 L930 520", "none", "#b8a888", 6)
    b += path("M500 460 Q620 440 760 470 L800 520 L520 540 Z", "#e4d8bc", e=op(.0))
    # the mosquitoes, tiny dark specks with whirling trails near his ear
    r = R(31)
    for k in range(9):
        x, y = 560 + r.uniform(-130, 120), 250 + r.uniform(-60, 110)
        b += ell(x, y, 5, 2.6, "#1c1410") + path(f"M{x:.0f} {y:.0f} q{r.uniform(-30,30):.0f} {r.uniform(-30,30):.0f} {r.uniform(-60,60):.0f} {r.uniform(-30,30):.0f}", "none", "#1c1410", 1.4, op(.5)) + path(f"M{x-4:.0f} {y-3:.0f} l-8 -8 M{x+2:.0f} {y-3:.0f} l4 -10", "none", "#8a8a98", 1.6)
    # a table with a candle and the little mirror, the mean chair
    b += rect(1080, 600, 240, 14, "#4a3020") + rect(1100, 614, 14, 120, "#3a2418") + rect(1290, 614, 14, 120, "#3a2418") + candle(1180, 600, .9) + rect(1230, 540, 60, 60, "#5a4030", 3) + rect(1238, 548, 44, 44, "#9aaab8")
    b += ell(620, 800, 420, 60, "#5a2a2e", op(.7)) + ell(620, 800, 360, 44, "none", 'stroke="#c79a4a" stroke-width="4" opacity=".4"') + rect(60, 660, 50, 10, "#3a2418") + rect(70, 520, 14, 140, "#3a2418") + rect(120, 560, 14, 100, "#3a2418") + rect(50, 520, 100, 12, "#3a2418")
    b += rect(40, 700, 100, 40, "#6a5a3a", 14) + rect(60, 690, 60, 16, "#8a7a52", 6)
    return b


# ---------------------------------------------------------------- 821 the bookshop
def b8_bookshop():
    b = sky_day("#8fb4dc", "#e8eef0", 260)
    b += rect(0, 150, W, 560, "#d8c8a8") + rect(0, 150, W, 22, "#6a4a38") + "".join(rect(x, 172, 4, 540, "#b8a888") for x in range(0, W, 140))
    b += rect(0, 700, W, 200, "#c4a078") + rect(0, 700, W, 14, "#8a6a48") + "".join(line(800 + (x - 800) * .35, 714, x, H, "#8a6a48", 3, op(.3)) for x in range(-400, 2200, 220))
    b += b8_awning(150, 240, 1300, 90, "#f0e8d0", "#8a3a3a")
    for x0, w in ((190, 520), (860, 520)):
        b += rect(x0, 350, w, 330, "#3a2418", 6) + rect(x0 + 14, 364, w - 28, 302, "#2a1e1c")
        for k in range(3):
            yy = 372 + k * 96
            b += rect(x0 + 14, yy + 80, w - 28, 8, "#6a4a2a")
            xx = x0 + 22
            r = R(x0 + k)
            while xx < x0 + w - 40:
                bw = r.uniform(18, 32)
                bh = r.uniform(54, 76)
                b += rect(xx, yy + 80 - bh, bw, bh, r.choice(["#8a3a3a", "#3a5a8a", "#c8a050", "#4a7a5a", "#e0d8c0", "#6a3a6a", "#a85a2a"]), 2)
                xx += bw + 2
    b += rect(730, 350, 110, 340, "#4a2e1c", 4) + rect(742, 364, 86, 326, "#2a1e1c") + circ(810, 540, 6, GOLD)
    b += glow(785, 560, 120, "#ffd890", .35)
    b += tint(man(785, 690, .9, 1, coat="#2a2a34", trousers="#2a2a34", hair="#14100c", apron=True, arm=[(20, 40), (36, 66)]), "#a8704a", "#8a5a3c")
    b += goncharov(330, 880, 1.15, 1, arm=[(28, 40), (60, 20)]) + officer(560, 890, 1.1, -1) + baron(1020, 880, 1.15, -1, arm=[(26, 56), (50, 70)]) + posyet(1180, 890, 1.1, -1)
    b += b8_porter(1400, 900, .95, -1)
    return b


# ---------------------------------------------------------------- 823 the hummingbirds
def b8_hummingbirds():
    b = sky_day("#a8c8e4", "#e8f0e4", 400)
    b += glow(1200, 80, 500, "#fff2c0", .55)
    b += b8_table_mtn(900, 1620, 380, 130, 0, "#8a8680", 8)
    b += rect(0, 380, W, 520, "#7ca852") + vgrad(0, 380, W, 520, "#86b058", "#4e7a3a")
    b += tree(200, 500, 420, "#2a1c14", ("#2f4a2a", "#3b5a30"), 4) + tree(1450, 520, 360, "#3a2a1c", ("#4e6a3a", "#5a7a40"), 9)
    for k, (x, y, rr) in enumerate(((820, 640, 190), (1060, 700, 150), (1260, 620, 200), (640, 740, 130))):
        r = R(k + 3)
        for _ in range(30):
            b += ell(x + r.uniform(-rr, rr), y + r.uniform(-rr * .5, rr * .5), r.uniform(18, 34), r.uniform(14, 26), r.choice(["#3f6a34", "#5a8a3c", "#4a7a30", "#6a9a44"]))
        for _ in range(16):
            b += circ(x + r.uniform(-rr, rr), y + r.uniform(-rr * .55, rr * .4), r.uniform(4, 8), r.choice(["#e8402a", "#f0d040", "#e870a0", "#f4f0e0"]))
    b += path("M0 900 Q500 760 1000 840 Q1300 880 1600 820 L1600 900 Z", "#e2d2b0")
    for x, y, s_, rot, bc, wc in ((900, 520, 1.7, -14, "#2fb8a0", "#d83a8a"), (1010, 470, 1.4, 12, "#d83a8a", "#2f9ad8"), (780, 590, 1.2, -30, "#3a8ad8", "#e8a838"),
                                  (1180, 560, 1.5, 6, "#2fb8a0", "#d83a8a"), (700, 480, 1.1, -10, "#e8a838", "#2fb8a0"), (1340, 500, 1.0, 20, "#d83a8a", "#2f9ad8"), (980, 650, 1.3, -6, "#3a8ad8", "#d83a8a")):
        b += b8_bird(x, y, s_, rot, bc, wc)
    b += goncharov(420, 890, 1.35, 1, arm=[(30, 40), (76, 18)])
    return b


# ---------------------------------------------------------------- 824 the pier and the fishing boys
def b8_pier_fishing():
    b = sky_day("#7ea8d6", "#e4eef0", 380)
    b += cloud(300, 120, 1.0) + cloud(1200, 180, .8, o=.7)
    b += sea(380, "#3a86b0", "#1e5a86", seed=15, waves=34, h=520)
    b += path("M200 380 Q600 340 1000 372 Q1400 346 1600 380 L1600 400 L200 400 Z", "#c8b890") + path("M0 380 L260 300 L520 360 L700 330 L900 380 Z", "#7a8aa0", e=op(.7))
    for x, y, s in ((300, 400, .35), (460, 420, .28), (1120, 410, .36), (1340, 420, .26), (1250, 440, .4)):
        b += distant_ship(x, y, s)
    b += frigate(840, 440, .34, 1, sails=True)
    b += path("M520 900 L760 560 L1000 560 L1600 640 L1600 900 Z", "#8a7e6a") + path("M600 900 L790 580 L1000 580 L1500 650 L1500 700 L1000 640 Z", "#a89a7e", e=op(.5))
    b += line(540, 900, 820, 574, "#2a2a30", 7) + line(660, 900, 880, 574, "#2a2a30", 7) + line(760, 900, 920, 574, "#2a2a30", 7) if False else ""
    b += path("M0 900 L0 770 Q300 700 800 640 L1600 620 L1600 900 Z", "#9a8a72") + path("M0 770 Q300 700 800 640 L1600 620", "none", "#c8b894", 6, op(.6))
    for k in range(2):
        b += path(f"M{-60 + k*80} 900 Q{400+k*40} {760-k*30} 1600 {690-k*10}", "none", "#2a2a30", 7)
    b += rect(930, 680, 150, 70, "#6a4a2c", 4) + b8_wheel(960, 760, 22) + b8_wheel(1050, 760, 22)
    # boys fishing at the edge, in colourful clothes, rods bent over the water
    r_ = lambda x, y, dx, dy: line(x, y, x + dx, y + dy, "#6a4a2a", 4) + line(x + dx, y + dy, x + dx + 14, y + dy + 150, "#e8e8e8", 1.6)
    ds = ("#8a5a3c", "#744a30")
    b += b8_boy(1000, 672, .62, -1, "#d88a40", ds) + r_(960, 590, -120, -90)
    b += b8_boy(1240, 692, .62, -1, "#4a8a8a", ("#b88a5a", "#9a7048")) + r_(1200, 610, -140, -80)
    b += b8_boy(1430, 722, .62, -1, "#a8484a", None, "#e2b45c") + r_(1390, 640, -140, -70)
    # a boy has a catch
    b += circ(1180, 700, 3, "#fff") if False else ""
    # sailors of many nations and a skipper, city loafers
    b += sailor(300, 880, 1.15, 1, arm=[(24, 40), (60, 20)], hair="#d8b868") + sailor(460, 860, 1.1, -1, coat="#2a3a6a", trousers="#2a3a6a", shirt="#efe9dc") + man(620, 840, 1.0, 1, coat="#6a2a2a", trousers="#e8e0cc", hair="#4a3a28", moust="#4a3a28", beard=None, wide=1.1)
    b += englishman(760, 800, .9, -1, hat=True) + sailor(180, 900, 1.2, 1, hair="#2a1c14", coat="#c8c8d0")
    b += tint(man(1500, 900, 1.15, -1, coat="#8a7a5a", trousers="#4a4036", hair="#14100c", shirt="#d8d0b8"), "#8a5a3c", "#744a30")
    return b


# ---------------------------------------------------------------- 825 riders
def b8_rider(x, y, s=1.0, flip=1, col="#6a3c24", coat="#3a3a4a", hair="#4a3a28", lady=False):
    inner = horse(0, 0, 1, 1, col)
    if lady:
        inner += woman(-4, -92, 1.0, 1, dress="#4a6aa0", hair="#c89a54", style="bun", sit=True)
        inner += ell(-4, -366, 40, 8, "#4a6aa0") + path("M-26 -370 Q-4 -408 20 -370 Z", "#4a6aa0")
    else:
        inner += man(-4, -92, 1.0, 1, sit=True, coat=coat, hair=hair, trousers="#d8d0b8") + ell(2, -384, 40, 8, "#2a2a30") + rect(-16, -424, 36, 40, "#2a2a30", 4)
    return g(inner, x, y, s, flip)


def b8_riders():
    b = sky_day("#8fb4dc", "#e8eef0", 460)
    b += cloud(1250, 120, 1.0) + b8_lion(-100, 700, 470, 240, "#6f8056") + b8_table_mtn(800, 1700, 470, 120, 0, "#8a8680", 9)
    b += rect(0, 440, W, 80, "#7a9a5a", 0, op(.5))
    b += b8_ground(470, "#d6b47e", "#a8845a")
    b += rect(-20, 250, 460, 330, "#e4d6b4") + path("M-30 250 L210 170 L450 250 Z", "#7a5a48") + rect(-20, 560, 460, 40, "#8a6a48")
    for i in range(3):
        b += rect(30 + i * 130, 390, 100, 170, "#5a3a22") + rect(34 + i * 130, 394, 92, 80, "#2a1a14") + rect(34 + i * 130, 474, 92, 82, "#6a4a2c")
    b += horse(120, 500, .3, 1, "#8a5a34") + horse(250, 500, .3, -1, "#3a2a22")
    # the omnibus office: the omnibus itself (no letters)
    b += rect(1240, 330, 360, 220, "#3a6a8a", 10) + rect(1250, 340, 340, 90, "#4a8aaa", 6) + "".join(rect(1264 + i * 80, 354, 56, 62, "#e8f0f4", 3) for i in range(4)) + b8_wheel(1330, 560, 46) + b8_wheel(1520, 560, 46) + rect(1240, 440, 360, 12, "#e8c040")
    b += path("M0 900 Q500 700 1000 720 Q1400 730 1600 700 L1600 900 Z", "#c49a6a") + b8_dust(600, 800, 8, 4, spread=500)
    b += b8_rider(520, 740, .62, 1, "#6a3c24", "#3a3a4a") + b8_rider(840, 760, .66, 1, "#2e2420", "#6a2a2a", "#2a1c14") + b8_rider(1100, 790, .7, 1, "#8a5a34", lady=True)
    b += b8_rider(1450, 900, .9, -1, "#a8844a", "#2a4a3a", "#d8b868")
    b += b8_rider(200, 860, 1.0, 1, "#4a3224", "#6a5a3a", "#6a4a2a")
    return b


SCENES_8 = [
    ("IV", 18, "801_wagons_leave_simons_bay", b8_wagons_leave),
    ("IV", 19, "802_halfway_inn_breakfast", b8_halfway_inn),
    ("IV", 20, "803_oak_avenue_to_town", b8_oak_avenue),
    ("IV", 22, "804_three_mountains", _h("b8_three_mountains")),
    ("IV", 25, "805_welch_hotel_caroline", b8_welch_hotel),
    ("IV", 26, "806_hottentot_square_firs", _h("b8_hottentot_square")),
    ("IV", 28, "807_botanical_garden", b8_botanical_garden),
    ("IV", 29, "808_table_mountain_cloud", _h("b8_table_cloud")),
    ("IV", 30, "809_villa_terrace_water", b8_villa_terrace),
    ("IV", 33, "810_tablecloth_falls", b8_tablecloth),
    ("IV", 34, "811_cape_town_houses_verandas", _h("b8_houses_verandas")),
    ("IV", 36, "812_street_crowd_cape_town", b8_street_crowd),
    ("IV", 37, "813_curio_shop_window", _h("b8_curio_shop")),
    ("IV", 40, "814_richard_rings_dinner_bell", b8_richard_bell),
    ("IV", 41, "815_dinner_roast_beef", b8_dinner_table),
    ("IV", 43, "816_richard_listens_grimaces", b8_richard_grimace),
    ("IV", 44, "817_dessert_grapes", _h("b8_dessert")),
    ("IV", 45, "818_night_pier_moonrise", b8_pier_moonrise),
    ("IV", 46, "819_caroline_mrs_welch_yawn", b8_yawning),
    ("IV", 47, "820_mosquito_night", b8_mosquito),
    ("IV", 49, "821_bookshop_street", b8_bookshop),
    ("IV", 50, "822_noon_shuttered_street", _h("b8_noon_street")),
    ("IV", 51, "823_hummingbirds_garden", b8_hummingbirds),
    ("IV", 53, "824_pier_boys_fishing", b8_pier_fishing),
    ("IV", 55, "825_cavalcade_riders", b8_riders),
]

PART_ART_8 = {}

FIGURES_8 = [
    {"part": "IV", "after": 25, "art": "805_welch_hotel_caroline", "caption": "Welch's Hotel and the beauty in the buffet window", "caption_ru": "Отель Вельча и красавица в окне буфета"},
    {"part": "IV", "after": 33, "art": "810_tablecloth_falls", "caption": "The table is being laid with its cloth", "caption_ru": "Стол накрывается скатертью"},
    {"part": "IV", "after": 42, "art": "815_dinner_roast_beef", "caption": "An English dinner at Welch's", "caption_ru": "Английский обед у Вельча"},
    {"part": "IV", "after": 54, "art": "824_pier_boys_fishing", "caption": "On the pier of Cape Town", "caption_ru": "На пристани в Капштате"},
]
