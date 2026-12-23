#!/usr/bin/env python3
"""art_1h.py: the pictures of We, records 1-6, WITHOUT people (plan_1.json, entries with "people": false).
Each function takes no arguments and returns the SVG BODY (no <svg> wrapper), 1600x900. Imported by art_1.py as H."""
import math
from we_common import *
from artlib import _id


# ---------------------------------------------------------------- 102 integral_dock
def integral_dock():
    """the Integral on its slip, clear spring morning: dock() base without the ship, then haze, ship, glints, mirror image."""
    b = dock(ship=False)
    b += sunrays(0, 0, .22, "#fff8e0")                      # light from the upper left
    b += glow(1290, 500, 300, "#eef8ff", .55)               # pale sun haze behind the nose
    b += integral_ship(800, 650, 1.05)
    b += "".join(path(f"M{x-34} 650 L{x} 566 L{x+34} 650 Z", "#6e7884") + line(x, 566, x, 650, "#aab6c4", 6) for x in (420, 640, 960, 1180))
    # glints on the hull
    b += "".join(line(x, y, x + dx, y - 12, "#ffffff", 4, op(.85)) for x, y, dx in ((880, 520, 70), (1010, 486, 60), (1080, 560, 46), (700, 500, 40)))
    # faint blurred mirror image of the ship in the glass floor, flipped about the keel line y=650
    fid = _id()
    b += (f'<defs><filter id="{fid}" x="-10%" y="-10%" width="120%" height="120%"><feGaussianBlur stdDeviation="3"/></filter></defs>'
          f'<g opacity=".16" filter="url(#{fid})"><g transform="translate(0 1300) scale(1 -1)">{integral_ship(800, 650, 1.05)}</g></g>')
    # red warning lamps on the gantries and one thin trail of steam from the right gantry pipe
    for gx in (150, 1450):
        b += glow(gx, 300, 70, "#ff4a3a", .45) + circ(gx, 300, 6, "#e8362a") + circ(gx, 440, 6, "#e8362a")
    b += rect(1436, 250, 10, 390, "#8e9aa8")
    b += "".join(ell(1441 - i * 9 + math.sin(i * 1.7) * 6, 250 - i * 44, 14 + i * 5, 11 + i * 3, "#ffffff", op(f"{max(.12, .55 - i * .07):.2f}")) for i in range(7))
    return b


# ---------------------------------------------------------------- 103 spring_over_green_wall
def spring_green_wall():
    """the Green Wall on a windy spring afternoon: wind streaks, petals and leaves drifting over the wall into the city."""
    b = green_wall_scene("day")
    b += glow(800, 330, 700, "#ffe6a0", .22)                # faint golden haze above the wall
    b += wind(4, 26, "#ffffff", .55, 0, 460)                # streaks across the upper half
    b += birds(3, 4, 40, 110, INK, 300, 1300, .9)           # a few small birds high above the forest
    r = R(41)
    items = []
    for i in range(40):
        x = r.uniform(40, W - 40)
        y = r.uniform(250, 600) if i < 32 else r.uniform(640, 760)   # most in the middle band, some on the pavement
        kind = r.random()
        if kind < .45:
            el = ell(0, 0, r.uniform(7, 11), r.uniform(3.5, 5), "#78b85c" if r.random() < .6 else "#9ad06a")   # leaf
        elif kind < .8:
            el = ell(0, 0, r.uniform(4, 6), r.uniform(2.5, 3.5), "#ffffff", 'stroke="#d8e4ee" stroke-width="1"')  # petal
        else:
            el = circ(0, 0, r.uniform(2, 3), "#f2d64a")                                                            # pollen
        items.append(f'<g transform="translate({x:.0f} {y:.0f}) rotate({r.uniform(0, 360):.0f})" opacity="{r.uniform(.7, 1):.2f}">{el}</g>')
    b += "".join(items)
    # foreground: one stray tuft of grass pushing between two glass slabs on the right
    b += rect(1176, 760, 104, 14, "#e4f2fb", 2, op(.9)) + rect(1334, 760, 120, 14, "#e4f2fb", 2, op(.9))
    b += "".join(path(f"M1306 790 Q{1306+dx*.4:.0f} {790-h*.5:.0f} {1306+dx:.0f} {790-h:.0f}", "none", "#4f9a48", 4) for dx, h in ((-14, 46), (-4, 60), (6, 52), (14, 36)))
    return b


# ---------------------------------------------------------------- 108 table_of_hours
def table_of_hours_wall():
    """the Table of Hours on the wall of D-503's glass room, late afternoon: only a strip of glass wall and city at the far left."""
    b = glass_room(view=True)
    # the bed and the glass table from the base are removed: the whole floor is repainted below y=640
    b += rect(0, 596, 430, 44, "#b9cfe2")
    b += vgrad(0, 640, W, H - 640, "#dbeaf6", "#8aa8c6")
    b += "".join(line(800 + (x - 800) * .4, 640, x, H, "#ffffff", 2, op(.35)) for x in range(-800, 2400, 220))
    b += "".join(line(0, 640 + (H - 640) * (k / 5) ** 2, W, 640 + (H - 640) * (k / 5) ** 2, "#ffffff", 2, op(.3)) for k in range(1, 6))
    # the plain pale wall over the right two-thirds
    b += rect(430, 0, 1170, 640, "#cfdceb")
    # light shafts from the glass wall at the left, long soft blue shadows on the floor
    b += "".join(path(f"M{x0} 0 L{x0+110} 0 L{x0+440} 700 L{x0+330} 700 Z", "#ffffff", e=op(.15)) for x0 in (60, 200, 340))
    b += "".join(ell(cx, 770, rx, 22, "#4a6a92", op(.2)) for cx, rx in ((300, 220), (620, 180)))
    # the centrepiece and its golden glow
    b += glow(1000, 312, 520, "#ffe9a0", .5)
    b += table_of_hours(1000, 312, 1.6)
    # glass chair and the edge of the glass table in front, with a pad of paper and a pen
    b += glass_table(380, 860, 1.3)
    b += rect(330, 652, 130, 26, "#f6f4ec", 2) + line(346, 662, 440, 662, "#9a96a8", 3) + line(346, 672, 420, 672, "#9a96a8", 3)
    b += line(440, 652, 520, 640, "#2a2f78", 5)
    b += glass_chair(660, 884, 1.1, 1)
    return b


# ---------------------------------------------------------------- 109 ancient_night_street
def ancient_night_street():
    """a dim memory of the ancients' night street: one-point perspective, crooked brick houses, lit windows, lamps, smoke."""
    vx, vy, GR = 800, 420, 480          # vanishing point; ground line at depth k is vy + GR*k (k=1 is the bottom edge)

    def X(sd, k): return vx + sd * 800 * k

    def Y(k, hb, v): return vy + GR * k - (GR + hb) * k * v     # v: 0 = ground, 1 = roof line

    def Q(sd, ka, kb, va, vb, hb):                               # a trapezoid on a facade between depths ka..kb and heights va..vb
        p = [(X(sd, ka), Y(ka, hb, va)), (X(sd, kb), Y(kb, hb, va)), (X(sd, kb), Y(kb, hb, vb)), (X(sd, ka), Y(ka, hb, vb))]
        return "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in p) + " Z"

    b = vgrad(0, 0, W, 440, "#1a1420", "#3c2a40", "#7a4e4a") + stars(21, 22, 300)
    b += glow(vx, vy, 260, "#ffb060", .35)
    b += vgrad(0, vy, W, H - vy, "#4a3436", "#130e14")
    b += "".join(line(vx, vy, vx + d, H, "#2a1e24", 2, op(.7)) for d in range(-1600, 1800, 200))   # cobble lines

    ks = [0.03, 0.045, 0.065, 0.095, 0.135, 0.19, 0.26, 0.36, 0.5, 0.66, 0.84, 1.0]
    r = R(12)
    bricks = ["#6e2e26", "#5a3a30", "#4a3238", "#7a3a2a", "#3e2c36", "#62302e"]
    smoke_list = []
    for j in range(len(ks) - 1):
        k0, k1 = ks[j], ks[j + 1]
        for sd in (-1, 1):
            hb = r.uniform(380, 760)
            col = r.choice(bricks)
            b += path(Q(sd, k0, k1, 0, 1, hb), col, e='stroke="#1a1218" stroke-width="2"')
            b += path(Q(sd, k0, k1, .93, 1, hb), "#1e161c")                                             # cornice
            b += line(X(sd, k0), Y(k0, hb, .93), X(sd, k1), Y(k1, hb, .93), "#2a1a1e", 2, op(.6))
            for v in (.22, .42, .62, .8):                                                              # floor lines
                b += line(X(sd, k0), Y(k0, hb, v), X(sd, k1), Y(k1, hb, v), "#2a1a1e", 1.5, op(.45))
            n = max(1, min(5, round((k1 - k0) * 12)))
            # doorway on the ground floor
            if r.random() < .45:
                ka, kb = k0 + (k1 - k0) * .3, k0 + (k1 - k0) * .62
                b += path(Q(sd, ka, kb, 0, .24, hb), "#0b0709")
                lk = (ka + kb) / 2
                b += glow(X(sd, lk), Y(lk, hb, .3), 80 * lk + 20, "#ffc860", .4) + circ(X(sd, lk), Y(lk, hb, .3), 3 + 6 * lk, "#ffd870")
            # windows
            for i in range(n):
                ka = k0 + (k1 - k0) * (i + .2) / n
                kb = k0 + (k1 - k0) * (i + .7) / n
                for v in (.3, .46, .62, .78):
                    if r.random() < .35:
                        continue
                    if r.random() < .12:
                        b += path(Q(sd, ka, kb, v, v + .08, hb), "#120c12")              # a dark, empty window
                        continue
                    b += path(Q(sd, ka, kb, v, v + .08, hb), r.choice(["#ffd860", "#f2b84a", "#ffc46a", "#e8a040"]), e=op(f"{r.uniform(.8, 1):.2f}"))
                    if r.random() < .3:                                                     # curtain in orange or red
                        b += path(Q(sd, ka, kb, v + .045, v + .08, hb), r.choice(["#e0602a", "#b02828", "#e08a30"]))
            # chimney, with smoke added later
            if r.random() < .5:
                kc = (k0 + k1) / 2
                cx, ry = X(sd, kc), Y(kc, hb, 1)
                b += rect(cx - 13 * kc, ry - 70 * kc, 26 * kc, 78 * kc, "#2a2024")
                smoke_list.append((cx, ry - 70 * kc, .25 + .5 * kc))
    # the shop window with coloured goods, at the left
    hb = 520
    b += path(Q(-1, .4, .56, 0, .22, hb), "#ffb446", e=op(.92))
    for i, c in enumerate(["#e8423a", "#4aa8e8", "#f0e050", "#a050c0", "#e8423a"]):
        kx = .42 + i * .03
        b += circ(X(-1, kx), Y(kx, hb, .1 + (i % 2) * .06), 9 * kx * 4, c, op(.9))
    b += "".join(smoke(x, y, s, "#3a3038") for x, y, s in smoke_list)
    # power wires across the street, sagging
    for ka, ya, kb, yb, sag in ((.2, 300, .2, 320, 90), (.12, 250, .12, 270, 150), (.3, 360, .3, 350, 60), (.16, 280, .22, 300, 110)):
        b += path(f"M{X(-1, ka):.0f} {ya} Q{vx} {(ya + yb) / 2 + sag:.0f} {X(1, kb):.0f} {yb}", "none", "#15101a", 1.6, op(.9))
    # street lamps, on both sides, with reflections on the wet cobbles
    for sd in (-1, 1):
        for k in (.1, .22, .4, .62):
            gy = vy + GR * k
            lx, ly = X(sd, k) - sd * 14 * k, gy - 360 * k
            b += line(X(sd, k), gy, X(sd, k), ly, "#1e1a20", max(2, 10 * k))
            b += line(X(sd, k), ly, lx, ly, "#1e1a20", max(2, 6 * k))
            b += ell(lx, gy + 6, 60 * k + 10, 8 * k + 3, "#ffcc60", op(.35))
            b += glow(lx, ly, 200 * k + 40, "#ffc860", .5) + circ(lx, ly, 8 * k + 3, "#fff0a0")
    # a parked old car and a tram-like cart in dark shapes
    b += rect(930, 600, 230, 50, "#1c161c", 12) + rect(970, 556, 130, 50, "#1c161c", 18) + rect(982, 566, 106, 30, "#5a4a5a", 6, op(.5))
    b += circ(975, 652, 20, "#0a080a") + circ(1125, 652, 20, "#0a080a") + circ(1162, 618, 6, "#ffe070")
    b += rect(296, 606, 228, 16, "#15101a", 6) + rect(300, 620, 220, 84, "#241c24", 10) + line(410, 606, 410, 540, "#15101a", 3)
    b += "".join(rect(316 + k * 52, 634, 36, 28, "#ffd060", 3, op(.85)) for k in range(4)) + circ(330, 708, 16, "#0a080a") + circ(490, 708, 16, "#0a080a")
    b += glow(800, vy, 240, "#ffb060", .25)
    return b


# ---------------------------------------------------------------- 112 pink_ticket_blinds
def pink_ticket_blinds():
    """D-503's glass room at 21:00: blinds down, dim blue-grey room, the pink tickets on the glass table in a warm pool of lamp light."""
    b = glass_room(view=True)
    b += rect(0, 0, W, 26, "#4a3a6a")                                    # the only sky left: dusk violet at the very top
    # blinds over the glass wall and back wall, y 26..620
    for i in range(int((620 - 26) / 18)):
        y0 = 26 + i * 18
        b += rect(0, y0, W, 16, "#7e91ab" if i % 2 == 0 else "#a6b6cc", 0, op(.92)) + line(0, y0 + 16, W, y0 + 16, "#4f6280", 2, op(.6))
    b += table_of_hours(1170, 260, 1.0)                                    # the Table of Hours on the wall, darkened below
    b += glass_table(780, 700, 1.4)                                        # the glass table stands in front of the blinds
    b += rect(0, 0, W, H, "#1a2040", 0, op(.35))                           # dim the whole room
    b += glow(780, 560, 420, "#ffe2a0", .55)                               # warm pool of lamp light over the table
    # the pink tickets and a white certificate card
    b += g(rect(-60, -38, 120, 76, "#fbfaf2", 3) + rect(-60, -38, 120, 76, "none", 3, 'stroke="#b8b4a6" stroke-width="2"') + rect(-42, -24, 84, 6, "#c8b060") + rect(-42, -8, 64, 4, "#9a96a8") + rect(-42, 6, 74, 4, "#9a96a8"), 640, 500, 1.0)
    b += pink_ticket(740, 500, 1.0, rot=-8)
    b += pink_ticket(850, 508, .8, rot=12, num="O-90")
    return b


# ---------------------------------------------------------------- 115 cube_square_eve
def cube_square_eve():
    """Cube Square empty on the eve of the Festival, golden-pink late light, flagpoles, searchlights, the Cube on its platform."""
    cx, cy = 800, 620
    b = cube_square(crowd=False)
    b += rect(0, 0, W, 620, "#ffb88a", 0, op(.14))                         # late-afternoon warmth
    b += glow(1200, 260, 700, "#ffd49a", .5)                              # low sun on the horizon
    # long soft violet shadows of the tribunes, falling away from the sun
    b += path(f"M{cx-60} {cy} L{cx-820} {cy+150} L{cx-600} {cy+210} L{cx-30} {cy+20} Z", "#4a3c7a", e=op(.16))
    b += path(f"M{cx+60} {cy} L{cx+700} {cy+120} L{cx+520} {cy+180} L{cx+30} {cy+20} Z", "#4a3c7a", e=op(.12))
    # six slender flagpoles with long white pennants around the outer ring
    for x, y in ((120, 700), (300, 650), (470, 625), (1130, 625), (1300, 650), (1480, 700)):
        b += line(x, y, x, y - 240, "#8a94a6", 4) + path(f"M{x} {y-238} L{x+86} {y-222} L{x} {y-206} Z", "#f8f8fa", e='stroke="#c8ccd4" stroke-width="1.5"')
    # the Cube: a tall pale glass platform with a short stair, a small glass pedestal on top
    b += path(f"M{cx-150} {cy} L{cx+150} {cy} L{cx+175} {cy+44} L{cx-175} {cy+44} Z", "#e8f6fc", "#9ec4e4", 2, op(.92))
    b += rect(cx - 60, cy + 44, 120, 10, "#d4e8f6") + rect(cx - 80, cy + 54, 160, 10, "#c4dcef") + rect(cx - 100, cy + 64, 200, 10, "#b4d0e6")
    b += rect(cx - 22, cy - 150, 44, 52, "#eaf6fd", 0, op(.92)) + rect(cx - 30, cy - 154, 60, 8, "#ffffff", 0, op(.9))
    b += glow(cx, cy - 60, 230, "#ffd49a", .35)
    # two or three slender searchlight beams crossing above the Cube
    def beam(x0, y0, x1, y1, w):
        return path(f"M{x0-6} {y0} L{x0+6} {y0} L{x1+w} {y1} L{x1-w} {y1} Z", "#ffffff", e=op(.14))
    b += beam(330, 900, 700, 40, 60) + beam(1270, 900, 900, 40, 60) + beam(800, 900, 830, 0, 40)
    return b
