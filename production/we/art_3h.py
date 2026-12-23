#!/usr/bin/env python3
"""We, block 3 (Haiku): the no-people pictures of records 12-16, from plan_3.json. Each function takes no arguments and returns the SVG body (no <svg> wrapper), 1600x900.
Built on we_common (base scenes: musical_factory, ancient_room, gas_bell_room, dock, avenue; props: gas_bell, glass_table, glass_cube, yellow_dress, funnel, buddha, yellow_lamp)."""
from we_common import *
from artlib import _id
import math


def musical_factory_hall():
    """the Institute of State Poets: morning-light version of the Musical Factory, empty desks, gold multiplication table, laurel bust."""
    b = musical_factory()
    # pale morning sun through the glass roof, long diagonal beams and motes
    b += glow(180, -40, 700, "#fff4d0", .45)
    b += "".join(path(f"M{x} -20 L{x+150} -20 L{x+520} 900 L{x+330} 900 Z", "#fff6d8", e=op(.12)) for x in (60, 520, 1000))
    r = R(12)
    b += "".join(circ(r.uniform(100, 1500), r.uniform(120, 760), r.uniform(1.5, 3.2), "#ffffff", op(f"{r.uniform(.35, .8):.2f}")) for _ in range(40))
    # row of empty glass desks along the left wall, each with a tablet and a gold-edged book
    for i in range(4):
        dx = 190 + i * 92
        b += rect(dx, 640, 80, 8, "#e4f4fc", 3, op(.9)) + rect(dx, 640, 80, 8, "none", 3, 'stroke="#9ec0dc" stroke-width="2"')
        b += rect(dx + 6, 648, 6, 52, "#c8d8e8", 0, op(.8)) + rect(dx + 68, 648, 6, 52, "#c8d8e8", 0, op(.8))
        b += rect(dx + 22, 622, 34, 18, "#2a3a60", 3) + rect(dx + 22, 622, 34, 18, "none", 3, 'stroke="#c8d8e8" stroke-width="1.5"')
        b += rect(dx + 8, 624, 10, 16, "#e9c24e", 2) + rect(dx + 58, 626, 12, 16, "#e9c24e", 2)
    # the big golden multiplication table on the back wall: 4x4 blank gold squares
    b += glow(800, 210, 280, "#ffd860", .45)
    for ry in range(4):
        for cx in range(4):
            x = 647 + cx * 78
            y = 60 + ry * 78
            b += rect(x, y, 72, 72, "#e9c24e", 6) + rect(x, y, 72, 72, "none", 6, 'stroke="#a07a18" stroke-width="3"')
    # laurel bust on a pedestal, left
    b += g(rect(-34, -92, 68, 92, "#e8e4da", 4) + rect(-44, -102, 88, 12, "#d8d4ca", 3)
           + path("M-26 -150 C-30 -200 30 -200 26 -150 C24 -130 -24 -128 -26 -150 Z", "#f6f4ee")
           + rect(-14, -132, 28, 34, "#f6f4ee", 4)
           + path("M-40 -160 Q-46 -120 -20 -96 M40 -160 Q46 -120 20 -96", "none", "#c8a040", 6)
           + "".join(circ(sx * 38 + (k - 2) * .5, -150 + k * 14, 6, "#c8a040") for sx in (-1, 1) for k in range(4)), 100, 700, 1.0)
    # a last sunlit edge on the floor
    b += rect(0, 640, W, 6, "#fff6d8", 0, op(.5))
    return b


def ancient_room_after():
    """I-330's room in the half-dark afternoon, after the storm: violet dimming, warm lamp and Buddha, golden-pink light through the curtain."""
    b = ancient_room()
    # the golden-pink light from the orange curtain, drawn before the dimming
    b += glow(170, 330, 400, "#ffb8a0", .35)
    b += "".join(path(f"M{x} 70 L{x+80} 70 L{x+260} 900 L{x+120} 900 Z", "#ffd0a0", e=op(.1)) for x in (20, 120))
    # dim the room with a dark-violet veil
    b += rect(0, 0, W, H, "#2a1638", 0, op(.35))
    # the glow of the lamp and the Buddha's gold stay bright
    b += glow(500, 620, 260, "#ffd860", .5) + yellow_lamp(500, 690, 1.15) + buddha(650, 380, 1.0)
    # a dark-green leather couch in the middle, a blue-grey unif jacket thrown on its arm
    couch = (rect(-170, -130, 340, 64, "#1f4a30", 20) + rect(-170, -70, 340, 70, "#2a5a3a", 12)
             + rect(-200, -110, 36, 110, "#24503a", 14) + rect(164, -110, 36, 110, "#24503a", 14)
             + line(-150, -60, 150, -60, "#3e7a54", 3, op(.5)) + rect(-40, -58, 80, 6, "#3e7a54", 2, op(.6)))
    b += g(couch, 760, 720, 1.0)
    b += path("M554 610 L600 600 L612 690 L562 712 Z", UNIF, e=op(.95)) + line(564, 640, 606, 630, UNIF_D, 3) + line(568, 682, 606, 672, UNIF_L, 2)
    # a tall mirror on the right wall with a glimmer of light
    b += rect(1470, 120, 110, 300, "#7a6a80", 8) + rect(1480, 130, 90, 280, "#c8d8e8", 6, op(.7))
    b += path("M1488 140 L1520 140 L1482 290 Z", "#ffffff", e=op(.5)) + path("M1530 150 L1548 150 L1510 240 Z", "#ffffff", e=op(.3))
    return b


def gas_bell_hall():
    """the cold clinical room: the Gas Bell with instruments, an air pump and a bluish lamp, a mouse inside the bell, the city behind."""
    b = gas_bell_room()
    # second glass table with instruments and bottles of gas, left
    b += glass_table(230, 720, 1.25)
    for x, col in ((90, "#b8d848"), (150, "#8a5ac8"), (210, "#48a868"), (270, "#b8d848")):
        b += rect(x - 12, 480, 24, 62, col, 10, op(.75)) + rect(x - 5, 466, 10, 16, "#8a9aa8", 2)
    b += "".join(line(x, 540, x + 46, 532, "#dfe8f0", 4) + circ(x + 46, 532, 3, "#ffffff") for x in (80, 120, 160, 200, 240, 280))
    # the air pump: glass cylinder with piston, dial, steel base, connected to the bell
    b += rect(1370, 430, 60, 210, "#dff0fa", 10, op(.75)) + rect(1370, 430, 60, 210, "none", 10, 'stroke="#8e9aa8" stroke-width="4"')
    b += rect(1374, 470, 52, 12, "#8e9aa8", 3) + rect(1392, 380, 14, 90, "#8e9aa8", 4) + rect(1372, 368, 56, 14, "#6e7884", 4)
    b += circ(1400, 540, 17, "#f4f8fb") + circ(1400, 540, 17, "none", 'stroke="#6e7884" stroke-width="3"') + line(1400, 540, 1409, 530, "#d84a3a", 3)
    b += rect(1340, 640, 120, 18, "#6e7884", 6)
    b += path("M1400 368 C1360 300 1200 270 1047 250", "none", "#c8d4e0", 12) + path("M1400 368 C1360 300 1200 270 1047 250", "none", "#ffffff", 3, op(.7))
    # the mouse sitting calmly inside the bell
    b += ell(800, 420, 22, 14, "#8a8e96") + circ(784, 404, 8, "#8a8e96") + circ(806, 404, 8, "#8a8e96") + circ(806, 418, 2, "#17121a")
    b += path("M820 424 q34 -4 34 -22", "none", "#8a8e96", 3)
    # the bluish ceiling lamp and its cold cone of light on the bell
    b += rect(770, 0, 60, 26, "#8a9ab0", 4) + glow(800, 40, 130, "#bfe4ff", .6)
    b += path("M780 30 L820 30 L1010 640 L590 640 Z", "#9ad0ff", e=op(.16))
    # long cold shadows on the floor
    b += path("M780 436 L1000 640 L950 640 L740 436 Z", "#4a6a8a", e=op(.18)) + path("M330 540 L240 640 L220 640 L316 540 Z", "#4a6a8a", e=op(.15))
    return b


def integral_sunrise():
    """the Integral on its slip at a pink-golden early morning: recoloured dock sky, glowing pink hull, gold reflections on the glass floor."""
    b = dock(ship=True)
    b = b.replace("#2f86e0", "#f0a0b8").replace("#7cbcf0", "#f8c49a").replace("#cfe8f8", "#fde8b8").replace("#cfe4f4", "#f2c8d6")
    # low sun at the left with its rays, thin pink haze
    b += sunrays(120, 400, .32, "#ffe8b0") + glow(120, 400, 260, "#ffd87a", .6)
    b += rect(0, 380, W, 260, "#ffc0d8", 0, op(.16))
    # the hull glows pink from within
    b += glow(800, 560, 460, "#ff8ab8", .3)
    # long gold reflections on the glass floor
    r = R(15)
    b += "".join(line(x, y, x + r.uniform(120, 280), y, "#ffd060", r.uniform(3, 6), op(f"{r.uniform(.35, .7):.2f}")) for x, y in [(r.uniform(200, 1300), 690 + k * 34) for k in range(6) for _ in range(2)])
    return b


def glass_desert():
    """a glass desert at late afternoon: the empty avenue flooded with yellow-orange sun, inverted reflections on the glass, lonely distant funnels."""
    hz = 400
    b = avenue("dusk")
    # yellow-orange sky to pale blue
    b = b.replace("#34508f", "#9ccbf0").replace("#c4788a", "#f7a45a")
    # glass houses on the horizon line
    for x, w, h in ((90, 170, 320), (290, 130, 230), (1130, 150, 270), (1330, 180, 320)):
        b += glass_cube(x, hz, w, h, .3)
    # long shadows across the glass
    b += "".join(path(f"M{x} 900 L{x+300} 480 L{x+330} 480 L{x+40} 900 Z", "#2a2040", e=op(.1)) for x in (120, 700, 1200))
    # the inverted reflection: the whole scene flipped about the horizon, below it only, faint
    cid = _id()
    b += (f'<defs><clipPath id="{cid}"><rect x="0" y="{hz}" width="{W}" height="{H - hz}"/></clipPath></defs>'
          f'<g clip-path="url(#{cid})"><g transform="translate(0 {2 * hz}) scale(1 -1)" opacity=".28">{avenue("dusk").replace("#34508f", "#9ccbf0").replace("#c4788a", "#f7a45a")}'
          + "".join(glass_cube(x, hz, w, h, .3) for x, w, h in ((90, 170, 320), (290, 130, 230), (1130, 150, 270), (1330, 180, 320))) + '</g></g>')
    # glints on the glass pavement
    r = R(5)
    b += "".join(circ(r.uniform(0, W), r.uniform(hz + 20, 880), r.uniform(1.5, 3), "#ffffff", op(f"{r.uniform(.4, .9):.2f}")) for _ in range(30))
    # faint silhouette of the Musical Factory funnels far away
    b += f'<g opacity=".3">{funnel(1010, 420, .42, 1)}{funnel(600, 420, .36, -1)}</g>'
    return b
