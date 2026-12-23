"""We, block 7, no-people pictures (Haiku module). Each function returns an SVG body (no <svg> wrapper) for 1600x900."""
from we_common import *
from we_common import _bldgs, _city_layers


def _star4(x, y, r, col="#ffffff", o=.9):
    k = .16
    return path(f"M{x:.1f} {y-r:.1f} Q{x+r*k:.1f} {y-r*k:.1f} {x+r:.1f} {y:.1f} Q{x+r*k:.1f} {y+r*k:.1f} {x:.1f} {y+r:.1f} Q{x-r*k:.1f} {y+r*k:.1f} {x-r:.1f} {y:.1f} Q{x-r*k:.1f} {y-r*k:.1f} {x:.1f} {y-r:.1f} Z", col, e=op(o))


def _cluster(cx, cy, s=1.0, col="#4a5262", o=.8):
    return "".join(ell(cx + dx * s, cy + dy * s, rx * s, ry * s, col, op(o)) for dx, dy, rx, ry in
                   ((0, 0, 120, 40), (-70, 12, 80, 30), (70, 8, 90, 34), (-20, -22, 70, 30), (90, -12, 60, 26)))


def _gantries():
    """the two steel gantries of the slip (same as dock())."""
    b = ""
    for sd, gx in ((-1, 150), (1, 1450)):
        b += rect(gx - 30, 160, 60, 480, "#8e9aa8") + path(f"M{gx-30} 160 L{gx+30} 640 M{gx+30} 160 L{gx-30} 640", "none", "#6e7884", 6)
        b += "".join(line(gx - 30, 160 + k * 60, gx + 30, 160 + k * 60, "#6e7884", 6) for k in range(0, 9))
    return b


def _struts():
    return "".join(path(f"M{x-34} 650 L{x} 566 L{x+34} 650 Z", "#6e7884") + line(x, 566, x, 650, "#aab6c4", 6) for x in (420, 640, 960, 1180))


_BODY = "M-380 -90 C-380 -190 100 -186 290 -146 C350 -128 420 -100 450 -90 C420 -80 350 -52 290 -34 C100 6 -380 10 -380 -90 Z"


def machines_without_dreams():
    """the great machine hall: symmetrical machines, pink morning light through high windows."""
    b = vgrad(0, 0, W, 660, "#c4d4e2", "#8ea2b8", "#5f7289")
    for wx in (110, 430, 750, 1070, 1390):
        b += rect(wx, 30, 130, 170, "#eef6fb", 4) + "".join(line(wx + k * 32.5, 30, wx + k * 32.5, 200, "#8ea2b8", 3) for k in range(1, 4)) + line(wx, 115, wx + 130, 115, "#8ea2b8", 3)
    for wx in (110, 430, 750, 1070, 1390):
        b += path(f"M{wx} 200 L{wx+130} 200 L{wx+230} 660 L{wx-30} 660 Z", "#f6c6d4", e=op(.2))
    b += vgrad(0, 660, W, 240, "#b8c8da", "#6a7d95")
    b += "".join(line(800 + (x - 800) * .35, 660, x, H, "#ffffff", 2, op(.25)) for x in range(-1000, 2600, 200))
    # rhythm: a back row of identical small machines, all at the same angle
    b += "".join(rect(x, 520, 46, 80, "#9aaec4", 4, op(.5)) for x in range(40, 1600, 130) if not 620 < x < 980)
    # steel rail with the cranes (symmetrical about x=800)
    b += rect(0, 210, W, 14, "#4e5e72")
    for cx in (520, 1080):
        b += rect(cx - 26, 210, 52, 26, "#5a6c80", 4) + line(cx, 236, cx, 350, "#5a6c80", 4) + path(f"M{cx-14} 350 Q{cx} 372 {cx+14} 350", "none", "#5a6c80", 5)
    # the dynamo on the left: copper-gold coil drum
    b += rect(180, 600, 240, 60, "#6e7884", 6) + rect(220, 380, 160, 224, "#c9963a", 18)
    b += "".join(line(222, 410 + k * 26, 378, 410 + k * 26, "#8a6420", 4) for k in range(7))
    b += ell(300, 380, 80, 22, "#e8c060") + rect(282, 330, 36, 52, "#6e7884", 4) + rect(240, 420, 12, 170, "#f6e2a0", 6, op(.6))
    b += circ(300, 316, 8, BADGE)
    # the pump in the centre with a round glass dial (blank, no eyes)
    b += rect(720, 600, 160, 60, "#6e7884", 6) + rect(740, 290, 120, 320, "#8e9aa8", 14) + ell(800, 290, 60, 16, "#b8c4d0")
    b += rect(756, 310, 10, 280, "#ffffff", 5, op(.4)) + rect(772, 300, 56, 40, "#6e7884", 6)
    b += circ(800, 450, 50, "#f2f8fd") + circ(800, 450, 50, "none", 'stroke="#5a6c80" stroke-width="6"') + circ(800, 450, 30, "#dfeef9")
    b += path("M780 432 Q800 412 820 428", "none", "#ffffff", 4, op(.9))
    # pistons and the crank wheel on the right
    b += rect(1180, 600, 240, 60, "#6e7884", 6) + rect(1200, 360, 60, 240, "#7e91ab", 8) + rect(1340, 360, 60, 240, "#7e91ab", 8)
    b += circ(1280, 530, 54, "none", 'stroke="#6e7884" stroke-width="16"') + circ(1280, 530, 14, "#4e5e72")
    b += line(1230, 480, 1280, 530, "#4e5e72", 10) + line(1370, 480, 1280, 530, "#4e5e72", 10)
    b += circ(1230, 352, 8, BADGE) + circ(1370, 352, 8, BADGE) + glow(1230, 352, 40, BADGE, .4) + glow(1370, 352, 40, BADGE, .4)
    return b


def integral_dock_icy():
    """the Integral on its dock, low, icy and glittering, a storm gathering over it."""
    b = dock(ship=False)
    b += glow(800, 440, 520, "#dff2ff", .85) + rect(0, 0, W, 640, "#cfe9ff", 0, op(.12))
    b += _cluster(150, 90, 1.0) + _cluster(1450, 80, 1.1) + _cluster(60, 40, .7, "#3f4758", .85) + _cluster(1560, 30, .8, "#3f4758", .85)
    b += wind(seed=6, n=22, col="#ffffff", o=.5, y0=40, y1=520)
    # ice-blue reflections on the glass floor
    b += ell(800, 720, 430, 26, "#cfeaff", op(.45)) + "".join(line(x, 700 + k * 18, x + 90 - k * 10, 702 + k * 18, "#e8f6ff", 3, op(.6)) for k, x in enumerate((420, 620, 900, 1080, 760)))
    b += integral_ship(800, 650, 1.05) + _struts()
    # sparkles on the hull and the struts
    rr = R(14)
    for _ in range(16):
        b += _star4(rr.uniform(440, 1150), rr.uniform(460, 600), rr.uniform(8, 16), "#ffffff", rr.uniform(.6, 1))
    # warm porthole row along the keel (hum of the dynamo)
    b += "".join(circ(800 + px * 1.05, 650 - 58 * 1.05, 6, "#ffd84a") + glow(800 + px * 1.05, 650 - 58 * 1.05, 22, "#ffd84a", .5) for px in range(-300, 300, 60))
    # coil of heavy cables on the floor, right
    b += "".join(ell(1320, 812, r * 2.2, r * .7, "none", 'stroke="#3a4450" stroke-width="9"') for r in (30, 40, 50))
    b += path("M180 800 Q260 760 340 800 T500 800", "none", "#3a4450", 8)
    return b


def midnight_clock():
    """D-503's glass room at night, empty; a big clock on the glass table close to midnight."""
    b = night_city()
    fy = 640
    # searchlight beams across the sky
    b += path("M620 640 L560 0 L700 0 Z", "#e8f4ff", e=op(.1)) + path("M1080 640 L1250 0 L1330 0 Z", "#e8f4ff", e=op(.1))
    # the room: dark glass frame, dark floor
    b += rect(0, 0, W, fy, "#8fb8e0", 0, op(.06))
    b += "".join(rect(x - 6, 0, 12, fy, "#2a3550") for x in (0, 380, 790, 1200, 1594)) + rect(0, 0, W, 26, "#2a3550")
    b += vgrad(0, fy, W, H - fy, "#2a3a62", "#0a1126")
    b += "".join(line(800 + (x - 800) * .4, fy, x, H, "#8ab0e0", 2, op(.25)) for x in range(-800, 2400, 220))
    b += table_of_hours(1170, 260, 1.0) + glass_bed(250, 730, 1.15) + glass_table(780, 700, 1.4) + folding_chair(1050, 706, 1.0, -1)
    # the whole room dimmed, the table of hours darker still
    b += rect(0, 0, W, H, "#0a0f2a", 0, op(.5)) + rect(1000, 50, 340, 400, "#0a0f2a", 0, op(.35))
    # wind scraps of paper across the glass
    rr = R(21)
    for _ in range(14):
        b += rect(rr.uniform(0, W), rr.uniform(40, 600), rr.uniform(14, 26), rr.uniform(8, 14), "#f4f4fa", 1, f'transform="rotate({rr.uniform(-60, 60):.0f})" opacity=".55"')
    # the lamp and the notebook, the clock, a pink ticket
    b += glow(720, 380, 360, "#eaf6ff", .35)
    b += rect(620, 470, 150, 34, "#f4f2ea", 3) + line(695, 470, 695, 504, "#9aa8b8", 2) + line(640, 480, 690, 480, "#7e91ab", 2)
    b += glow(720, 420, 130, "#eef8ff", .65) + circ(720, 420, 52, "#f2f6fb") + circ(720, 420, 46, "#14182a")
    b += "".join(line(720 + math.cos(a) * 38, 420 + math.sin(a) * 38, 720 + math.cos(a) * 42, 420 + math.sin(a) * 42, "#eef8ff", 2) for a in [k * math.pi / 6 for k in range(12)])
    b += line(720, 420, 720, 382, "#05060c", 4)
    b += pink_ticket(900, 500, .9, rot=6)
    return b


def last_room():
    """the last morning in the glass room, left in a hurry; uneasy grey-pink light."""
    fy = 640
    b = sky("day") + _city_layers(430, 9) + pavement(560, "#e4f2fb", "#9ec0dc", grid=False)
    b += rect(0, 0, W, fy, "#ffffff", 0, op(.2))
    b += "".join(rect(x - 6, 0, 12, fy, "#9aa8b8") for x in (0, 380, 790, 1200, 1594)) + rect(0, 0, W, 26, "#9aa8b8") + rect(0, fy - 20, W, 20, "#8a98a8")
    b += "".join(path(f"M{x} 0 L{x+120} 0 L{x-120} {fy} L{x-240} {fy} Z", "#ffffff", e=op(.1)) for x in (300, 800, 1300))
    b += vgrad(0, fy, W, H - fy, "#dbeaf6", "#8aa8c6") + "".join(line(800 + (x - 800) * .4, fy, x, H, "#ffffff", 2, op(.35)) for x in range(-800, 2400, 220))
    # the uneasy grey-violet light and a pale sick sun
    b += rect(0, 0, W, fy, "#6e6a86", 0, op(.35)) + glow(1260, 150, 200, "#f0ecc8", .5) + circ(1260, 150, 36, "#f6f2d2")
    # the Table of Hours and the bed, the table, the door ajar
    b += table_of_hours(1170, 260, 1.0) + glass_bed(250, 730, 1.15) + glass_table(780, 700, 1.4)
    # the bookshelf of gold-bound Gazette volumes on the left wall
    b += rect(30, 170, 200, 300, "#7a5a3e", 4)
    for k in range(4):
        y0 = 170 + k * 75
        b += "".join(rect(40 + j * 16, y0 + 12, 12, 56, ("#d4a43a", "#e9c24e", "#b98a2a")[j % 3]) for j in range(11))
        b += rect(30, y0 + 70, 200, 8, "#5a402a")
    # the door slightly ajar, a bright corridor behind it
    b += rect(1440, 330, 130, 310, "#ffffff") + path("M1440 330 L1530 350 L1530 650 L1440 640 Z", "#d8ecf8", "#8e9aa8", 4)
    # the knocked-over chair
    b += f'<g transform="translate(1150 870) rotate(-80)">{folding_chair(0, 0, 1.0, 1)}</g>'
    # the drawer and paper on the table
    b += rect(650, 520, 160, 40, "#cfe6f6", 3) + line(660, 540, 800, 540, "#9ec0dc", 2) + rect(690, 500, 40, 26, "#ffffff", 2)
    # the crumpled Gazette on the floor in the foreground
    b += f'<g transform="translate(800 830) rotate(8)">' + path("M-120 -40 L-60 -70 L20 -58 L110 -66 L120 -10 L70 50 L-10 62 L-100 46 Z", "#f4f1e8", "#a8a090", 2) + rect(-90, -52, 170, 22, "#1c1a22", 2) + "".join(line(-90, -14 + k * 14, 40 - k * 20, -14 + k * 14, "#6a6660", 3, op(.7)) for k in range(4)) + "</g>"
    # scattered manuscript pages on the floor
    for x, y, r in ((560, 760, -14), (1000, 790, 22), (1260, 720, 8), (420, 860, 30)):
        b += f'<g transform="translate({x} {y}) rotate({r})">' + rect(-40, -28, 80, 56, "#fbfaf4", 2, 'stroke="#b8b4a8" stroke-width="1.5"') + "".join(line(-28, -14 + k * 10, 28, -14 + k * 10, "#8a8680", 1.6, op(.6)) for k in range(4)) + "</g>"
    # a pink ticket under the table
    b += pink_ticket(930, 690, .8, rot=-12)
    return b


def boarding_the_integral():
    """the Integral before the trial flight: cast-iron sky, a gangway, lit cells, a red lamp."""
    b = vgrad(0, 0, W, 640, "#6b7584", "#aab2bf")
    b += clouds_of(21, 7, 40, 300, "#5a6272", .75) + _bldgs(600, 12, 40, 120, 60, 120, "#7d8694", 22)
    b += pavement(636, "#c4cad4", "#7a8492")
    b += wind(seed=4, n=18, col="#ffffff", o=.4, y0=200, y1=800)
    b += _gantries()
    # water ballast pools with grey reflections
    b += ell(560, 800, 260, 26, "#8e9aa8", op(.55)) + ell(1180, 780, 200, 20, "#8e9aa8", op(.5))
    b += integral_ship(800, 650, 1.05)
    # all glass cells lit yellow-white
    b += g(path(_BODY, "#ffe98a", e=op(.45)), 800, 650, 1.05)
    b += g("".join(circ(-300 + i * 60, -118, 9, "#fff7b0") for i in range(10)), 800, 650, 1.05)
    b += _struts()
    # the gangway from the lower left up into the hull
    b += path("M60 900 L392 598 L424 620 L100 900 Z", "#8e9aa8", "#5a6c80", 3)
    b += "".join(line(90 + k * 40, 900 - k * 25, 125 + k * 40, 900 - k * 25 - 12, "#5a6c80", 4) for k in range(7))
    # a thin blue vein of water in the foreground
    b += path("M0 860 Q400 826 800 884 T1600 846", "none", "#4a78b8", 10, op(.8))
    # the red signal lamp near the stern
    b += glow(420, 582, 60, "#ff4030", .7) + circ(420, 582, 7, "#d84a3a")
    return b


def black_sunny_night():
    """in space: a black starry sky, a blinding sun with spikes, the Integral flying up, the thin earth below."""
    sx, sy = 1260, 140
    b = rect(0, 0, W, H, "#05060c") + stars(seed=3, n=260, h=900)
    b += glow(sx, sy, 420, "#ffe9a0", .9) + glow(sx, sy, 160, "#fff8dc", 1)
    for k in range(6):
        a = k * 1.05 + .3
        b += path(f"M{sx} {sy} L{sx+math.cos(a-.03)*600:.0f} {sy+math.sin(a-.03)*600:.0f} L{sx+math.cos(a+.03)*600:.0f} {sy+math.sin(a+.03)*600:.0f} Z", "#fff4c4", e=op(.5))
        a2 = a + .5
        b += path(f"M{sx} {sy} L{sx+math.cos(a2-.04)*260:.0f} {sy+math.sin(a2-.04)*260:.0f} L{sx+math.cos(a2+.04)*260:.0f} {sy+math.sin(a2+.04)*260:.0f} Z", "#fff4c4", e=op(.45))
    b += circ(sx, sy, 58, "#fffbea") + circ(sx, sy, 44, "#ffffff")
    # the thin earth below: cast-iron cloud layer, pale blue rim, a grey patch of the city
    b += ell(800, 1180, 1210, 360, "#3c4658", op(.95)) + ell(800, 1180, 1200, 350, "none", 'stroke="#9fd8ff" stroke-width="12"')
    b += ell(800, 1180, 1212, 366, "none", 'stroke="#bfe8ff" stroke-width="34" opacity=".18"')
    b += clouds_of(8, 6, 830, 880, "#4a5262", .85)
    b += rect(560, 862, 40, 10, "#8a9098") + rect(606, 868, 22, 6, "#8a9098")
    # the Integral, lower left centre, with a silver wake
    b += path("M560 800 Q380 830 0 790", "none", "#e8eef6", 4, op(.5)) + path("M540 780 Q360 800 40 770", "none", "#e8eef6", 2, op(.35))
    b += integral_ship(560, 760, .8, tilt=-8, flames=True)
    return b
