#!/usr/bin/env python3
"""Notes from the House of the Dead, block 16 (II.8): the illustrations WITHOUT people (fortress_ramparts, palisade_footprints, painted_rooms).
Each function returns the SVG body (1600x900) for artlib.svg(). No text, no people."""
from dead_common import *
import artlib
import math

TIMBER, TIMBER_LIT = "#2e231c", "#4e3c2e"
SNOW, SNOW_SH = "#eef3f8", "#b4c2d4"
SHADOW = "#5a6a8e"


def _gpath(d, *cols, e=""):
    """a filled path with a vertical gradient over its own bounding box"""
    i = artlib._id()
    st = "".join(f'<stop offset="{k / (len(cols) - 1):.2f}" stop-color="{c}"/>' for k, c in enumerate(cols))
    return f'<defs><linearGradient id="{i}" x1="0" y1="0" x2="0" y2="1">{st}</linearGradient></defs>' + path(d, f"url(#{i})", None, 0, e)


def _stake(x, base, h, w):
    """one pointed palisade stake (x = left edge), dark timber, lit on its left half, dusted with snow"""
    tip = base - h - .9 * w
    b = path(f"M{x:.1f} {base:.1f} L{x:.1f} {base-h:.1f} L{x+w/2:.1f} {tip:.1f} L{x+w:.1f} {base-h:.1f} L{x+w:.1f} {base:.1f} Z", TIMBER)
    b += path(f"M{x:.1f} {base:.1f} L{x:.1f} {base-h:.1f} L{x+w/2:.1f} {tip:.1f} L{x+w/2:.1f} {base:.1f} Z", TIMBER_LIT)
    b += path(f"M{x-1:.1f} {base-h*.8:.1f} Q{x+w/2:.1f} {base-h*.74:.1f} {x+w+1:.1f} {base-h*.8:.1f} L{x+w/2:.1f} {tip-2:.1f} Z", SNOW, None, 0, op(.95))
    return b


def _barrack(x, w, top, chim=()):
    """a long dark log barrack with snow on its roof; its wall runs down behind the palisade"""
    mid = x + w / 2
    roof_y = lambda cx: top + 50 * abs(cx - mid) / (w / 2 + 16)
    b = ""
    for cx in chim:
        ry = roof_y(cx)
        b += rect(cx - 8, ry - 34, 16, 44, "#4a3a30")
        for k in range(4):
            b += ell(cx + 4 + k * 14, ry - 46 - k * 22, 10 + k * 4, 7 + k * 2, "#d8dde6", op(f"{.5 - k * .09:.2f}"))
    b += rect(x, top + 46, w, 400 - (top + 46), "#3e2c22")
    b += "".join(line(x, yy, x + w, yy, "#2a1c14", 2, op(.5)) for yy in range(top + 62, 400, 16))
    b += path(f"M{x-16} {top+50} L{mid} {top} L{x+w+16} {top+50} Z", "#2e2428")
    b += path(f"M{x-16} {top+50} L{mid} {top} L{x+w+16} {top+50} L{x+w+16} {top+62} L{mid} {top+14} L{x-16} {top+62} Z", SNOW)
    for k, wx in enumerate(range(x + 20, x + w - 30, 44)):
        b += rect(wx, top + 100, 18, 26, "#ffc873" if k == 1 else "#1e1820", 0, op(.7) if k == 1 else "")
    return b


# ---------------------------------------------------------------- II.8 (para 9): the fortress seen from outside
def fortress_ramparts():
    b = vgrad(0, 0, W, 560, "#7f93b3", "#b8c6d8", "#ece2d6")
    # the low pale sun behind thin cloud, just above the barrack roofs
    b += glow(1300, 292, 330, "#ffd6b8", .6) + circ(1300, 292, 30, "#f6c4a4") + circ(1300, 292, 19, "#ffe6d6")
    for x, y, rx, ry, o in ((300, 170, 340, 13, .35), (900, 214, 430, 11, .3), (1420, 150, 270, 9, .3), (760, 330, 300, 8, .28), (1450, 350, 200, 7, .25)):
        b += ell(x, y, rx, ry, "#f7ece8", op(o))
    b += ell(1300, 300, 150, 5, "#f7ece8", op(.55))
    # the grey-violet steppe, the plain, and the frozen Irtysh to the left
    b += hill(468, "#9896b0", 4, amp=8)
    b += vgrad(0, 486, W, 120, "#b4c2d4", "#cdd8e4")
    b += path("M0 462 C180 452 400 458 620 470 L620 490 C420 482 200 486 0 498 Z", "#c9d9e8")
    b += line(40, 476, 300, 474, "#8fa6c0", 2, op(.8)) + line(340, 486, 560, 484, "#8fa6c0", 2, op(.7)) + line(120, 492, 230, 490, "#f4f8fc", 3)
    # the snow ground in front of the rampart (drawn before it, so its drifts do not cover the earthwork)
    b += snow_ground(y=600, seed=7)
    # the barracks behind the rampart, snow on the roofs, smoke from the chimneys
    for args in ((600, 190, 300, (690,)), (820, 150, 262, (880, 930)), (996, 200, 292, (1120,)), (1222, 150, 274, ()), (1398, 220, 306, (1490,))):
        b += _barrack(*args)
    # the long earthen rampart, its crest under snow
    crest = "M180 600 C300 520 420 450 560 414 L1600 388"
    b += _gpath(crest + " L1600 600 L180 600 Z", "#9a8c7c", "#6a5c50", "#4e4238")
    b += path(crest + " L1600 402 L560 426 C420 462 300 530 200 606 Z", SNOW, None, 0, op(.92))
    for x, y, rx, ry in ((700, 468, 90, 8), (900, 450, 120, 7), (500, 530, 60, 6), (1250, 434, 140, 7), (1450, 418, 100, 5)):
        b += ell(x, y, rx, ry, SNOW, op(.55))
    b += ell(1280, 440, 300, 18, "#f0c890", op(.14))
    # the palisade on the crest: rails, then the stakes (none where the gate is)
    cross = lambda x: 414 - (x - 560) * .025
    b += line(560, cross(560) - 50, 1600, cross(1600) - 50, "#2a1e16", 7) + line(560, cross(560) - 18, 1600, cross(1600) - 18, "#2a1e16", 6)
    r = R(11)
    x = 560.0
    while x < 1600:
        if not 958 < x < 1142:
            b += _stake(x, cross(x + 13), 70 + r.uniform(-6, 6), 26)
        x += 26
    # the closed gate in the rampart, two heavy leaves with iron straps, and its little roof
    b += path("M948 420 L1040 362 L1132 420 Z", "#4a3a2c") + path("M948 420 L1040 362 L1132 420 L1132 428 L1040 372 L948 428 Z", SNOW)
    b += rect(966, 404, 20, 196, "#3a2a1e") + rect(1094, 404, 20, 196, "#3a2a1e")
    b += rect(958, 418, 164, 22, "#4a3828", 3)
    b += rect(986, 440, 54, 160, "#4e3a26") + rect(1040, 440, 54, 160, "#5a4430")
    b += line(1040, 440, 1040, 600, "#1a1410", 4)
    b += rect(986, 470, 108, 6, "#2a2018") + rect(986, 540, 108, 6, "#2a2018")
    b += circ(1030, 520, 4, "#8a8a92") + circ(1050, 520, 4, "#8a8a92")
    b += "".join(circ(x, y, 2.5, "#8a8a92") for x, y in ((996, 473), (1080, 473), (996, 543), (1080, 543)))
    # the striped sentry post on the palisade
    tx = 762
    b += rect(tx - 8, 290, 56, 8, "#3a2c20")
    for k in range(8):
        b += rect(tx, 298 + 14 * k, 40, 14, "#f2eee6" if k % 2 == 0 else "#1e1a1e")
    b += rect(tx + 12, 318, 16, 22, "#1a1418")
    b += line(tx - 8, 290, tx - 8, 272, "#3a2c20", 4) + line(tx + 48, 290, tx + 48, 272, "#3a2c20", 4) + line(tx - 8, 274, tx + 48, 274, "#3a2c20", 4)
    b += path(f"M{tx-12} 276 L{tx+20} 246 L{tx+52} 276 Z", "#2e2428") + path(f"M{tx-12} 276 L{tx+20} 246 L{tx+52} 276 L{tx+52} 282 L{tx+20} 254 L{tx-12} 282 Z", SNOW)
    # the long blue shadows of the rampart and the tower on the snow in front
    b += path("M180 600 L1600 600 L1600 668 C1200 648 600 646 180 612 Z", SHADOW, None, 0, op(.22))
    b += path("M760 606 L700 632 L712 640 L782 610 Z", SHADOW, None, 0, op(.35))
    # the road with its cart ruts, running from the foreground to the gate
    b += _gpath("M330 900 L1010 602 L1074 602 L1500 900 Z", "#d6e0ec", "#b8c6d8")
    b += path("M500 900 L1016 606", "none", "#7c8eab", 16, op(.85)) + path("M1290 900 L1068 606", "none", "#7c8eab", 16, op(.85))
    b += path("M508 900 L1018 612", "none", "#56688a", 5, op(.7)) + path("M1282 900 L1066 612", "none", "#56688a", 5, op(.7))
    b += ell(560, 760, 110, 10, "#f4d49a", op(.3)) + ell(1480, 840, 150, 12, "#f4d49a", op(.25))
    # the leaning milestone post on the right, a tiny snow-heaped bush on the left
    b += ell(1392, 796, 40, 9, SHADOW, op(.45))
    b += ('<g transform="rotate(-7 1392 790)">' + rect(1378, 650, 28, 146, "#ece6da", 3) + rect(1378, 690, 28, 16, "#2a2024")
          + rect(1378, 730, 28, 16, "#2a2024") + path("M1378 650 L1392 630 L1406 650 Z", "#d8d2c6") + ell(1392, 648, 18, 5, SNOW) + '</g>')
    b += ell(230, 800, 96, 14, SHADOW, op(.35))
    b += ell(206, 778, 44, 28, "#3a4644") + ell(252, 770, 40, 30, "#34403e") + ell(230, 752, 34, 24, "#425250")
    b += ell(206, 760, 30, 11, SNOW) + ell(252, 748, 28, 10, SNOW) + ell(230, 734, 20, 7, SNOW)
    b += snowfall(21, n=40, o=.45)
    return b


# ---------------------------------------------------------------- II.8 (para 19): the footprints along the palisade
def _walk(pts, step):
    """points every `step` px along the polyline pts, with the unit direction (ux, uy) at each"""
    res, carry = [], 0.0
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        L = math.hypot(x1 - x0, y1 - y0)
        ux, uy = (x1 - x0) / L, (y1 - y0) / L
        s = step - carry
        while s <= L:
            res.append((x0 + ux * s, y0 + uy * s, ux, uy))
            s += step
        carry = L - (s - step)
    return res


def palisade_footprints():
    r = R(5)
    b = vgrad(0, 0, W, 470, "#5a6276", "#9aa2b0", "#cfd0cf")
    b += glow(200, 440, 420, "#f2dcc0", .35)
    for x, y, rx, ry, o in ((200, 60, 420, 40, .35), (900, 40, 520, 36, .3), (1400, 110, 360, 30, .3), (600, 170, 480, 24, .25), (1300, 230, 300, 20, .2)):
        b += ell(x, y, rx, ry, "#4a5264", op(o))
    # the barrack wall beyond the stakes: the barred window with the candle lit inside
    b += rect(500, 190, 580, 300, "#8a7a64") + ell(560, 330, 60, 30, "#9c8c74", op(.3)) + ell(960, 260, 80, 40, "#9c8c74", op(.3))
    b += path("M480 196 L790 120 L1100 196 Z", "#3a2c22") + path("M480 196 L790 120 L1100 196 L1100 210 L790 138 L480 210 Z", SNOW)
    b += rect(664, 196, 124, 92, "#2a1e16", 3) + rect(672, 204, 108, 76, "#ffc65a")
    b += glow(726, 246, 170, "#ffcc66", .75)
    b += "".join(line(672 + 27 * k, 204, 672 + 27 * k, 280, "#1a1418", 5) for k in (1, 2, 3)) + line(672, 244, 780, 244, "#1a1418", 5)
    b += rect(718, 254, 9, 28, "#f4efe2") + path("M722 254 C728 244 719 238 724 228 C733 238 730 248 726 254 Z", "#fff2a0")
    b += rect(860, 226, 64, 50, "#3a3e4a", 3) + line(892, 226, 892, 276, "#1a1418", 4) + line(860, 252, 924, 252, "#1a1418", 4)
    # the grey snow ground
    b += vgrad(0, 470, W, 430, "#dde5ee", "#aebcd0")
    b += "".join(ell(r.uniform(0, W), r.uniform(480, H), r.uniform(50, 130), r.uniform(5, 12), "#ffffff", op(f"{r.uniform(.3, .6):.2f}")) for _ in range(16))
    # the palisade: a long wall along the back to the corner, then turning toward the viewer
    stakes = []
    x = 0.0
    while x < 1080:
        stakes.append((x, 470.0, 150 + r.uniform(-8, 8), 26.0))
        x += 26
    t = 0.0
    while t < 1.0:
        w = 26 + 18 * t
        cx, base = 1080 + 520 * t, 470 + 230 * t
        stakes.append((cx - w / 2, base, 150 + 170 * t + r.uniform(-6, 6), w))
        t += (w + 2) / 569
    # long blue shadows toward the right, then the rails, then the stakes
    for x, base, h, w in stakes:
        b += line(x + w / 2, base + 2, x + w / 2 + .6 * h, base + .2 * h, SHADOW, w * .6, op(.22))
    b += line(0, 365, 1080, 365, "#2a1e16", 7) + line(0, 432, 1080, 432, "#2a1e16", 6)
    b += line(1080, 365, 1600, 476, "#2a1e16", 7) + line(1080, 432, 1600, 620, "#2a1e16", 6)
    for x, base, h, w in stakes:
        b += _stake(x, base, h, w)
    # a drift piled against the foot of the wall
    b += ell(300, 478, 200, 26, SNOW) + ell(300, 492, 170, 16, SNOW_SH, op(.55))
    b += path("M150 560 C156 530 160 500 152 470", "none", "#3a3228", 3) + path("M146 520 C132 506 124 494 118 480", "none", "#3a3228", 2)
    # the trodden trail along the inside of the wall, turning at the corner
    pts = [(40, 536), (560, 512), (1064, 496)]
    pts += [(1069 + 520 * t, 496 + 230 * t) for t in [k * .02 for k in range(1, 40)]]
    b += path("M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in pts), "none", "#aab6c8", 26, op(.5))
    for i, (x, y, ux, uy) in enumerate(_walk(pts, 44)):
        side = 7 if i % 2 == 0 else -7
        cx, cy = x - uy * side, y + ux * side
        ang = math.degrees(math.atan2(uy, ux))
        b += (f'<g transform="rotate({ang:.1f} {cx:.1f} {cy:.1f})">' + ell(cx, cy + 2.5, 12, 6, "#ffffff", op(.35))
              + ell(cx, cy, 11, 6, "#5e6e90") + ell(cx, cy, 6, 3.5, "#3e4e70", op(.6)) + '</g>')
    # dry grass stalks standing up through the snow in the foreground
    gr = R(17)
    for _ in range(14):
        gx, gy = gr.uniform(60, 1540), gr.uniform(760, 890)
        b += path(f"M{gx:.0f} {gy:.0f} C{gx + gr.uniform(-10, 10):.0f} {gy - 30:.0f} {gx + gr.uniform(-16, 16):.0f} {gy - 60:.0f} {gx + gr.uniform(-22, 22):.0f} {gy - gr.uniform(56, 92):.0f}",
                  "none", "#3a3228", 3)
    # the lone crow on the tip of the stake at x 598
    sx, sb, sh, sw = [s for s in stakes if abs(s[0] - 598) < .1][0]
    cx, tipy = sx + sw / 2, sb - sh - .9 * sw
    b += line(cx, tipy - 5, cx, tipy + 2, "#2a2420", 2)
    b += path(f"M{cx-12} {tipy-12} L{cx-34} {tipy-2} L{cx-30} {tipy-6} L{cx-36} {tipy-8} L{cx-12} {tipy-18} Z", "#16141b")
    b += ell(cx - 3, tipy - 13, 15, 9, "#16141b") + ell(cx - 2, tipy - 14, 9, 5, "#25222c")
    b += circ(cx + 11, tipy - 24, 8, "#16141b") + path(f"M{cx+18} {tipy-26} L{cx+29} {tipy-22} L{cx+18} {tipy-20} Z", "#2e2a2a")
    b += circ(cx + 13, tipy - 26, 1.8, "#9a9aa0")
    b += snowfall(31, n=30, o=.4)
    return b


# ---------------------------------------------------------------- II.8 (para 26): the Major's freshly painted parlour
def _rosette(x, y, r):
    b = ell(x, y, r, r * .4, "#8a6a2a") + ell(x, y, r * .86, r * .34, "#d8a84a") + ell(x, y, r * .6, r * .24, "#f0d080")
    b += ell(x, y, r * .3, r * .14, "#fff4c8")
    for k in range(12):
        a = 2 * math.pi * k / 12
        b += ell(x + r * .74 * math.cos(a), y + r * .3 * math.sin(a), r * .1, r * .06, "#8a6a2a")
    return b


def _garland(p0, c, p1, seed, n=12):
    """a painted festoon of leaves and flowers along a quadratic curve"""
    r = R(seed)
    pts = []
    for i in range(n + 1):
        t = i / n
        pts.append(((1 - t) ** 2 * p0[0] + 2 * (1 - t) * t * c[0] + t * t * p1[0], (1 - t) ** 2 * p0[1] + 2 * (1 - t) * t * c[1] + t * t * p1[1]))
    b = path("M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in pts), "none", "#4a7040", 6)
    for i, (x, y) in enumerate(pts):
        b += ell(x + r.uniform(-8, 8), y + r.uniform(-4, 4), 10, 5, r.choice(["#4a7a44", "#5a8a50"]), f'transform="rotate({r.uniform(-40, 40):.0f} {x:.1f} {y:.1f})"')
        if i % 2 == 0:
            b += circ(x, y, 9, r.choice(["#f08aa0", "#f4f0e8", "#e04a5a", "#f6c0c8"])) + circ(x, y, 3, "#e0b040")
    return b


def _ladder(x0, y0, x1, y1):
    b = line(x0, y0, x1, y1, "#b08a50", 10) + line(x0 + 26, y0 + 2, x1 + 26, y1 + 2, "#b08a50", 10)
    for k in range(1, 10):
        t = k / 10
        px, py = x0 + (x1 - x0) * t, y0 + (y1 - y0) * t
        b += line(px, py, px + 26, py + 2, "#7a5a30", 5)
    return b


def _pot(x, y, col):
    return (rect(x - 22, y - 54, 44, 54, col, 4) + ell(x, y - 54, 22, 6, "#dfe3ea")
            + path(f"M{x-18} {y-54} Q{x} {y-76} {x+18} {y-54}", "none", "#5a5a60", 3) + ell(x, y, 24, 6, "#4a3a2c", op(.5)))


def painted_rooms():
    r = R(9)
    # the painted blue ceiling with gold rosettes, the chandelier, the garlands in the corners
    b = _gpath("M0 0 L1600 0 L1340 120 L260 120 Z", "#5a86bc", "#3a62a0")
    b += _rosette(800, 58, 96) + _rosette(470, 60, 44) + _rosette(1130, 60, 44)
    b += line(800, 96, 800, 118, "#8a6a2a", 3)
    b += glow(800, 150, 380, "#ffe6a0", .18)
    b += ell(800, 140, 96, 20, "none", 'stroke="#d8a84a" stroke-width="6"')
    for k in range(8):
        a = 2 * math.pi * k / 8
        cx, cy = 800 + 96 * math.cos(a), 140 + 20 * math.sin(a)
        b += rect(cx - 3, cy - 16, 6, 16, "#f4efe2") + glow(cx, cy - 20, 34, "#ffe6a0", .6) + circ(cx, cy - 20, 3.5, "#ffd04a")
    # the side walls, soft green, with their gilded mouldings
    b += _gpath("M0 0 L260 120 L260 640 L0 900 Z", "#a8c89e", "#8fb38a")
    b += _gpath("M1600 0 L1340 120 L1340 640 L1600 900 Z", "#94b690", "#7ea27a")
    b += line(0, 0, 260, 120, "#d4a846", 8) + line(1600, 0, 1340, 120, "#d4a846", 8)
    b += line(260, 120, 260, 640, "#d4a846", 8) + line(1340, 120, 1340, 640, "#d4a846", 8)
    b += _garland((30, 40), (110, 118), (248, 110), 2) + _garland((1570, 40), (1490, 118), (1352, 110), 3)
    # the back wall, imitation marble in soft green, with the gilded border
    b += _gpath("M260 120 L1340 120 L1340 640 L260 640 Z", "#a8d0aa", "#8dbb8c")
    for _ in range(22):
        x0, y0 = r.uniform(320, 1280), r.uniform(170, 600)
        d = (f"M{x0:.0f} {y0:.0f} C{x0 + r.uniform(-90, 90):.0f} {y0 + r.uniform(-50, 50):.0f} "
             f"{x0 + r.uniform(-90, 90):.0f} {y0 + r.uniform(-50, 50):.0f} {x0 + r.uniform(-130, 130):.0f} {y0 + r.uniform(-70, 70):.0f}")
        b += path(d, "none", "#eaf6e8", r.uniform(1.5, 4), op(f"{r.uniform(.2, .45):.2f}"))
    b += rect(280, 150, 1040, 470, "none", 0, 'stroke="#c9a040" stroke-width="10"')
    b += rect(256, 108, 1088, 16, "#e0b860") + rect(256, 124, 1088, 6, "#8a6a2a", 0, op(.6))
    b += rect(260, 616, 1080, 24, "#7a5a32") + line(260, 616, 1340, 616, "#e0b860", 3)
    # the painting, the door with the ladders and paint pots beside it
    b += rect(436, 206, 128, 150, "#d4a846", 3) + rect(448, 218, 104, 126, "#4a6a5a")
    b += path("M448 330 C480 280 520 300 552 262 L552 344 L448 344 Z", "#3a5a48") + circ(520, 248, 11, "#f0d080")
    b += rect(292, 322, 100, 324, "#c9a040", 3) + rect(300, 330, 84, 310, "#5a3a20")
    b += rect(312, 350, 60, 120, "#6a4a2a", 4) + rect(312, 490, 60, 140, "#6a4a2a", 4) + circ(372, 500, 6, "#d8a840")
    # the window with the late golden light and the muddy yard
    b += rect(990, 170, 264, 312, "#f0e4c8", 6)
    b += vgrad(1006, 186, 232, 150, "#fbe2a0", "#f0b868") + vgrad(1006, 336, 232, 130, "#8a6a44", "#5a4430")
    b += rect(1006, 330, 232, 8, "#6a5030") + "".join(rect(px, 306, 6, 30, "#5a4228") for px in range(1020, 1240, 36))
    b += ell(1060, 420, 40, 6, "#e8d8a8", op(.8)) + ell(1170, 452, 30, 5, "#e8d8a8", op(.7))
    b += line(1122, 186, 1122, 466, "#f0e4c8", 8) + line(1006, 300, 1238, 300, "#f0e4c8", 6)
    b += glow(1150, 240, 120, "#fff0c0", .5)
    b += rect(982, 474, 280, 14, "#fbf4e2", 4)
    b += path("M962 150 C1000 260 982 380 1004 500 L1032 500 C1012 380 1026 260 1000 150 Z", "#7a2a2e")
    b += path("M1282 150 C1244 260 1262 380 1240 500 L1212 500 C1232 380 1218 260 1248 150 Z", "#7a2a2e")
    b += rect(950, 140, 340, 18, "#d4a846", 6) + circ(1018, 330, 6, "#d4a846") + circ(1226, 330, 6, "#d4a846")
    # the polished boards, with the plank lines converging to the back wall
    b += _gpath("M0 900 L260 640 L1340 640 L1600 900 Z", "#a47444", "#7a4e2e", "#5a3620")
    for xb in range(0, 1601, 160):
        b += line(xb, 900, 260 + xb * .675, 640, "#3a2212", 3, op(.45))
    b += ell(1140, 780, 240, 30, "#ffe6b0", op(.16)) + ell(800, 700, 200, 12, "#ffe6b0", op(.12))
    b += path("M1010 480 L1240 480 L1420 850 L1100 800 Z", "#ffd27a", None, 0, op(.16))
    # the ladders leaning by the door, the paint pots and brushes on the floor
    b += _ladder(90, 900, 250, 430) + _ladder(150, 904, 300, 452)
    b += _pot(340, 760, "#3a7ac0") + _pot(402, 792, "#c83a3a") + _pot(296, 812, "#f0ece0")
    b += line(344, 712, 404, 644, "#8a5a2a", 6) + ell(410, 638, 9, 13, "#e8e0c0", 'transform="rotate(35 410 638)"')
    b += line(440, 772, 470, 712, "#8a5a2a", 6) + ell(476, 706, 8, 12, "#e8e0c0", 'transform="rotate(20 476 706)"')
    b += ell(360, 830, 40, 8, "#3a7ac0", op(.6))
    # the round table under its crimson cloth, decanter and glass
    b += path("M600 520 L920 520 L950 660 Q760 684 570 660 Z", "#7a2c34") + path("M576 660 Q760 684 944 660", "none", "#d4a846", 4)
    b += ell(760, 520, 170, 40, "#8a3a40") + ell(760, 516, 162, 34, "#9a4a50") + ell(760, 500, 90, 10, "#ffffff", op(.12))
    b += path("M700 470 C688 440 688 420 698 404 L724 404 C734 420 734 440 722 470 Z", "#c8e4d4", None, 0, op(.85))
    b += path("M692 476 C688 452 690 444 704 438 L718 438 C730 446 728 456 722 476 Z", "#b8661a")
    b += rect(702, 384, 18, 22, "#d8b060", 4) + line(706, 420, 706, 452, "#ffffff", 3, op(.6))
    b += path("M808 440 L836 440 L832 486 L812 486 Z", "#d8ece8", None, 0, op(.8)) + path("M810 470 L834 470 L832 486 L812 486 Z", "#d89a40")
    b += ell(822, 440, 14, 4, "#f4f8f6", op(.8))
    # the dust sheets: over a chair by the wall, and a heap on the right floor
    b += path("M430 640 L428 556 C430 512 522 512 524 556 L524 640 Z", "#eeeadf")
    b += line(470, 600, 470, 530, "#c8c2b2", 2, op(.6)) + line(490, 610, 496, 540, "#c8c2b2", 2, op(.5))
    b += path("M1300 900 C1320 800 1420 770 1500 800 C1540 818 1560 858 1580 900 Z", "#ece8dc")
    b += line(1340, 890, 1384, 832, "#c8c2b2", 3, op(.6)) + line(1440, 880, 1470, 816, "#c8c2b2", 3, op(.6))
    return b
