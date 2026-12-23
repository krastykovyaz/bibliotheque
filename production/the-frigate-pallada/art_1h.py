from fp_common import *
import math


# ---------------------------------------------------------------- small local helpers
def _env(x, y, ang, col="#f1e6cc", w=96, h=62, seal="#b8282e"):
    """A letter lying on a surface: cream envelope with a V flap and a red wax seal."""
    b = rect(-w / 2, -h / 2, w, h, col, 3) + line(-w / 2, -h / 2, 0, h * .1, "#c8b48a", 3) + line(w / 2, -h / 2, 0, h * .1, "#c8b48a", 3)
    b += circ(0, h * .12, 8, seal) + circ(-1.5, h * .09, 3, "#e8806e", op(.6))
    return f'<g transform="translate({x} {y}) rotate({ang})">{b}</g>'


def _sheet(x, y, ang, w, h, seed, col="#fbf8ee"):
    """A loose manuscript page with faint lines of writing, turned by ang degrees."""
    r = R(seed)
    b = rect(-w / 2, -h / 2, w, h, col, 2)
    for i in range(6):
        yy = -h * .3 + i * h * .12
        b += line(-w * .38, yy, w * (.18 + .2 * r.random()), yy, "#7a7068", 2, op(.55))
    return f'<g transform="translate({x} {y}) rotate({ang})">{b}</g>'


def _palm(x, base, h, lean, col):
    tx, ty = x + lean, base - h
    b = path(f"M{x} {base} Q{x + lean * .1:.0f} {base - h * .5:.0f} {tx} {ty}", "none", col, 9)
    for a in (195, 165, 130, 55, 20, -15):
        rad = math.radians(a)
        dx, dy = math.cos(rad) * 96, math.sin(rad) * 96
        b += path(f"M{tx} {ty} Q{tx + dx * .5:.0f} {ty + dy * .5 - 26:.0f} {tx + dx:.0f} {ty + dy:.0f} "
                  f"Q{tx + dx * .5:.0f} {ty + dy * .5 + 16:.0f} {tx} {ty} Z", col)
    return b


def _small_sail(x, y, s, col="#e6dccb"):
    """A distant small sloop: dark hull, two sails."""
    return g(path("M-18 0 L18 0 L12 7 L-12 7 Z", "#2a2a30") + line(0, 0, 0, -44, "#2a2a30", 2)
             + path("M2 -40 L16 -4 L2 -4 Z", col) + path("M-2 -34 L-14 -4 L-2 -4 Z", col, e=op(.95)), x, y, s)


# ---------------------------------------------------------------- 101: the grey post-office table
def lost_letters():
    b = vgrad(0, 0, W, 700, "#8a96a2", "#5a6470")
    # tall window with cool late light and a little rain
    b += rect(1000, 60, 340, 480, "#2a2630", 6) + vgrad(1022, 82, 296, 436, "#cfdbe4", "#8ea2b4")
    b += line(1170, 82, 1170, 518, "#2a2630", 10) + line(1022, 290, 1318, 290, "#2a2630", 10)
    r = R(4)
    for _ in range(26):
        x0, y0 = r.uniform(1030, 1310), r.uniform(90, 500)
        b += line(x0, y0, x0 - 8, y0 + r.uniform(14, 30), "#eef4f8", 2, op(f"{r.uniform(.2, .5):.2f}"))
    b += rect(978, 530, 384, 22, "#4a3828", 4)
    # wall of wooden pigeonholes, most of them stuffed with letters
    b += rect(70, 60, 820, 430, "#4a3424", 6) + rect(86, 76, 788, 398, "#2e2018", 4)
    r = R(9)
    for row in range(4):
        for col in range(8):
            cx, cy = 100 + col * 97, 92 + row * 94
            b += rect(cx, cy, 88, 84, "#3e2a1e", 2)
            if r.random() < .7:
                for k in range(r.randint(1, 3)):
                    b += rect(cx + 8 + k * 3, cy + 14 + k * 6, 72, 44, r.choice(["#efe4c8", "#e4d4ae", "#f6f0e0"]), 2)
    # floor with boards, and the light from the window
    b += vgrad(0, 700, W, 200, "#6a5038", "#2e2218")
    for x in range(-400, W + 400, 160):
        b += line(x, 700, x - 260, H, "#2a1e14", 3, op(.35))
    b += line(0, 716, W, 716, "#2a1e14", 3, op(.4))
    b += path("M1022 82 L1318 82 L1290 716 L880 716 Z", "#e8f0f6", None, 0, op(.10))
    # the sorting table
    b += rect(250, 592, 1000, 26, "#6a4a2e", 5) + rect(250, 616, 1000, 16, "#3e2a1a", 4)
    b += rect(272, 632, 28, 228, "#3e2a1a") + rect(1200, 632, 28, 228, "#3e2a1a")
    # a heap of letters with wax seals
    for x, y, ang, col in ((380, 566, -14, "#e4d4ae"), (420, 556, -8, "#f1e6cc"), (470, 548, 6, "#e4d4ae"), (520, 562, -3, "#f6f0e0"),
                           (560, 540, -5, "#f1e6cc"), (590, 552, 12, "#d8c09a"), (640, 570, 4, "#efe4c8"), (500, 578, 2, "#c8a878")):
        b += _env(x, y, ang, col)
    # stamp pad
    b += rect(800, 572, 120, 20, "#2a2a34", 4) + rect(806, 576, 108, 12, "#b8282e", 3)
    # brass letter scale
    b += rect(1040, 580, 80, 12, "#b08a3a", 4) + line(1080, 580, 1080, 470, "#b08a3a", 7) + line(990, 474, 1170, 474, "#b08a3a", 6)
    b += circ(1080, 468, 8, "#c9a24a")
    b += line(990, 474, 966, 526, "#8a6a30", 2) + line(990, 474, 1034, 526, "#8a6a30", 2)
    b += path("M966 526 Q1000 562 1034 526 Z", "#c9a24a") + line(1170, 474, 1146, 526, "#8a6a30", 2) + line(1170, 474, 1194, 526, "#8a6a30", 2)
    b += path("M1146 526 Q1170 562 1194 526 Z", "#c9a24a")
    # oil lamp, unlit
    b += ell(1230, 584, 30, 8, "#6a4a28") + ell(1230, 560, 24, 22, "#8a6a3a") + rect(1206, 498, 48, 12, "#6a4a28", 4)
    b += rect(1214, 508, 32, 52, "#d8e2e8", 10, op(.5))
    # the mail sack slumped open on the floor, letters spilling out
    b += path("M60 806 C54 770 120 748 190 752 C262 756 312 780 306 826 C300 868 286 884 262 890 L96 890 C72 880 64 846 60 806 Z", "#8a7650")
    b += ell(186, 756, 96, 18, "#2a2018") + path("M92 754 C120 742 250 740 282 756", "none", "#5a4a30", 6)
    b += line(80, 826, 300, 822, "#4a3a24", 5) + circ(80, 826, 7, "#4a3a24")
    for x, y, ang in ((150, 736, -22), (232, 728, 14), (196, 716, -4)):
        b += _env(x, y, ang, "#efe2c4", 80, 52)
    # one lonely letter fallen on the floor
    b += ell(1392, 866, 70, 12, "#000", op(.25)) + _env(1392, 846, 16, "#efe2c4", 110, 70)
    return b


# ---------------------------------------------------------------- 105: the open southern sea at sunrise
def sea_beckons():
    b = vgrad(0, 0, W, 470, "#e88f9e", "#f7b48e", "#ffdf9a")
    b += glow(1100, 462, 620, "#ffe6a6", .75)
    for x, y, rx, ry, o in ((300, 130, 260, 9, .55), (760, 220, 180, 7, .45), (1400, 120, 260, 10, .55),
                            (1220, 300, 140, 6, .4), (120, 300, 120, 5, .35)):
        b += ell(x, y, rx, ry, "#fff2ea", op(o))
    b += sun(1100, 462, 64, "#fff6d4")
    # the sea: turquoise at the horizon, deep blue below, with long swells
    b += vgrad(0, 470, W, 430, "#4cc4b8", "#2a86a6", "#17486f", "#0c2550")
    for y, amp, seed, col in ((512, 10, 41, "#3aa8b0"), (566, 14, 42, "#2c8ea6"), (640, 18, 43, "#21729a"), (736, 22, 44, "#1a5c88")):
        b += g(hill(y, col, seed, amp), 0, 0, 1, 1, op(.45))
    b += ell(1100, 520, 130, 10, "#fff4cc", op(.35))
    # the glittering sun path on the water
    r = R(12)
    for i in range(70):
        yy = 478 + i * 6.2
        spread = (yy - 470) * .22 + 6
        xx = 1100 + r.uniform(-spread, spread) * .9
        b += ell(xx, yy, 2 + r.uniform(1, 8) * (yy - 470) / 260, 1.6 + (yy - 470) / 240, "#fff8dc", op(f"{r.uniform(.45, .95):.2f}"))
    # a small white ship on the horizon, and the haze of the tropical coast at right
    b += distant_ship(330, 470, .9, "#fdfbf4")
    b += path("M1140 472 C1260 440 1380 430 1600 452 L1600 472 Z", "#7aa4c4", None, 0, op(.75))
    b += path("M1240 472 C1340 452 1460 448 1600 466 L1600 472 Z", "#5a8aae", None, 0, op(.6))
    b += _palm(1420, 476, 150, -20, "#2a5464") + _palm(1490, 478, 220, -44, "#1e4252") + _palm(1566, 482, 176, 30, "#1e4252")
    # high thin clouds are already in the sky; foam lines on the near swells
    r = R(21)
    for _ in range(30):
        x, y = r.uniform(0, W), r.uniform(700, 880)
        b += path(f"M{x:.0f} {y:.0f} q{r.uniform(40, 90):.0f} -{r.uniform(6, 12):.0f} {r.uniform(90, 160):.0f} 0", "none", "#e8f6f4", 3, op(f"{r.uniform(.2, .45):.2f}"))
    return b


# ---------------------------------------------------------------- 106: the writer's desk by the window
def travel_writer_desk():
    b = vgrad(0, 0, W, 840, "#efe3c9", "#d9c6a0")
    # window with pale view of the roofs of St Petersburg
    b += rect(70, 70, 500, 440, "#4a3424", 8) + vgrad(90, 90, 460, 400, "#b8c8d6", "#dfe6ea")
    b += '<clipPath id="wclip_rw"><rect x="90" y="90" width="460" height="400"/></clipPath><g clip-path="url(#wclip_rw)">'
    b += cloud(300, 170, .6, "#ffffff", .8) + cloud(480, 220, .45, "#ffffff", .7)
    b += quay_houses(80, 560, 500, 21, cols=("#e8dcc4", "#d8c8a8", "#c8b898", "#e0d0b0"), roofs=("#7a5a4a", "#6a4a3e", "#8a6a58"))
    b += path("M250 300 A46 46 0 0 1 342 300 Z", "#6fa88a") + line(296, 300, 296, 236, "#4a3424", 4) + path("M290 236 L296 210 L302 236 Z", "#6fa88a")
    b += '</g>'
    b += line(320, 90, 320, 490, "#4a3424", 10) + line(90, 260, 550, 260, "#4a3424", 8) + rect(50, 510, 540, 22, "#4a3424", 4)
    b += frame(1140, 110, 300, 220, "#6a7a8a")
    # the morning light across the desk
    b += path("M90 90 L550 90 L640 640 L200 640 Z", "#fff6dc", None, 0, op(.12))
    # the desk
    b += rect(120, 640, 1360, 30, "#7a5234", 6) + rect(120, 668, 1360, 22, "#5a3a24", 4)
    b += rect(160, 690, 34, 170, "#4a2e1c") + rect(1406, 690, 34, 170, "#4a2e1c")
    b += rect(0, 846, W, 16, "#5a4030") + vgrad(0, 862, W, 38, "#5a3e28", "#2e1e14")
    # a stack of thick books with gold bands
    for x, y, w, h, col in ((180, 580, 260, 60, "#6e2a2a"), (200, 530, 220, 50, "#2f4a3a"), (214, 488, 180, 42, "#3a3a6a")):
        b += rect(x, y, w, h, col, 3) + rect(x + 6, y + 6, w - 12, 4, "#d8b048", 0, op(.9)) + rect(x + 6, y + h - 10, w - 12, 4, "#d8b048", 0, op(.9))
    # the inkwell with the quill
    b += rect(538, 604, 50, 36, "#3a6a9a", 10, op(.9)) + rect(546, 596, 34, 10, "#8a6a30", 3)
    b += path("M566 598 Q612 470 704 380 Q646 470 590 602 Z", "#f6f2e6") + line(566, 598, 704, 380, "#c8b890", 2)
    # loose manuscript pages and the globe on its stand
    b += _sheet(760, 622, -6, 150, 96, 3) + _sheet(860, 618, 9, 140, 92, 4) + _sheet(930, 630, -2, 120, 80, 5, "#f6f0dc")
    b += rect(455, 612, 30, 28, "#6a4a28") + ell(470, 640, 40, 8, "#6a4a28")
    b += line(470, 500, 470, 520, "#c9a24a", 4) + circ(470, 568, 46, "#3a7ab0") + ell(470, 568, 46, 14, "none", 'stroke="#c9a24a" stroke-width="4"')
    b += ell(452, 556, 16, 20, "#6f9a5a") + ell(486, 580, 14, 10, "#6f9a5a") + ell(478, 548, 8, 6, "#8ab070")
    # an open atlas
    b += path("M1000 640 L1000 572 Q1080 556 1160 574 L1160 644 Q1080 630 1000 640 Z", "#f2ead2") + path("M1160 574 Q1240 556 1320 572 L1320 640 Q1240 630 1160 644 Z", "#f0e6cc")
    b += ell(1060, 600, 40, 16, "#9ab88a", op(.8)) + ell(1240, 604, 36, 14, "#8ab0c8", op(.8)) + line(1100, 580, 1140, 620, "#8a7050", 2, op(.6))
    b += line(1000, 572, 1000, 640, "#5a3a24", 4) + line(1320, 572, 1320, 640, "#5a3a24", 4)
    # brass candlestick with a stub of candle
    b += ell(1400, 640, 26, 7, "#b08a3a") + rect(1394, 560, 12, 80, "#c9a24a", 4) + ell(1400, 556, 18, 6, "#c9a24a")
    b += rect(1390, 520, 20, 36, "#f4efe2", 2) + path("M1400 520 L1400 506", "none", "#2a2018", 2) + path("M1390 540 q-4 8 0 14", "none", "#f4efe2", 3)
    return b


# ---------------------------------------------------------------- 107: the steamer and the modern prose
def steamer_poetry():
    b = vgrad(0, 0, W, 620, "#2d2a5e", "#6e3f78", "#c86a5a", "#f59a4a")
    b += glow(1230, 596, 540, "#ffc070", .7) + sun(1230, 596, 58, "#ffe2a0")
    b += vgrad(0, 600, W, 300, "#2c3a6a", "#0c1838")
    r = R(17)
    for i in range(44):
        yy = 612 + i * 6.5
        spread = (yy - 600) * .2 + 5
        xx = 1230 + r.uniform(-spread, spread)
        b += ell(xx, yy, 2 + r.uniform(1, 6) * (yy - 600) / 200, 1.5, "#f8d070", op(f"{r.uniform(.4, .9):.2f}"))
    # distant sailing ships on the horizon
    for x, y, s in ((300, 596, .9), (380, 604, .7), (1450, 598, 1.1), (1520, 606, .8)):
        b += _small_sail(x, y, s)
    # the wake: a band of white foam behind the stern
    b += path("M548 628 L262 648 L262 654 L548 646 Z", "#f0f6fa", None, 0, op(.7))
    for x in range(300, 520, 36):
        b += path(f"M{x} {646 + (x % 3) * 3} q 18 -6 36 0", "none", "#ffffff", 3, op(.8))
    # the smoke: a long thick trail from the funnel, streaming back and drifting up into the sky
    r = R(5)
    for i in range(16):
        t = i / 15
        cx = 885 - t * 640 + r.uniform(-18, 18)
        cy = 292 - t * 190 + math.sin(t * 5) * 18
        rad = 34 + t * 64
        b += circ(cx, cy, rad, "#2c2634" if t < .5 else "#4a3c58", op(f"{.62 - .34 * t:.2f}"))
    # the steamship: black hull, white deckhouses, one tall funnel, two masts
    b += path("M470 560 L1190 560 L1130 650 L540 650 Z", "#14141a") + path("M500 618 L1162 618 L1140 634 L520 634 Z", "#7a2a24")
    b += rect(700, 500, 260, 60, "#e8e2d4", 4) + rect(760, 460, 160, 40, "#e8e2d4", 4) + rect(790, 440, 100, 20, "#e8e2d4", 4)
    for x in range(716, 950, 34):
        b += rect(x, 514, 16, 16, "#2a2a34")
    b += path("M840 470 L848 300 L930 300 L938 470 Z", "#1a1a20") + rect(842, 300, 92, 14, "#d6402e") + ell(885, 298, 46, 8, "#2a2a30")
    b += line(640, 560, 640, 250, "#222", 6) + line(1040, 560, 1040, 250, "#222", 6)
    b += line(600, 300, 680, 300, "#222", 4) + line(1000, 300, 1080, 300, "#222", 4) + line(600, 340, 680, 340, "#222", 3) + line(1000, 340, 1080, 340, "#222", 3)
    b += line(640, 250, 480, 560, "#222", 2, op(.6)) + line(1040, 250, 1200, 560, "#222", 2, op(.6))
    return b


# ---------------------------------------------------------------- 108: the frigate leaving Kronstadt
def frigate_leaves_kronstadt():
    b = vgrad(0, 0, W, 600, "#4a5660", "#7c878f", "#aab4ba")
    # heavy grey cloud banks with slanting sleet
    for x, y, rx, ry, col, o in ((300, 90, 420, 70, "#3e4850", .6), (1100, 60, 480, 80, "#3a444c", .55), (760, 200, 520, 52, "#6a747c", .5),
                                 (180, 260, 300, 36, "#8a949a", .4), (1400, 230, 360, 46, "#7a848a", .45)):
        b += ell(x, y, rx, ry, col, op(o))
    r = R(33)
    for _ in range(200):
        x, y = r.uniform(0, W), r.uniform(0, 560)
        b += line(x, y, x - 14, y + 30, "#dfe9ef", 2, op(f"{r.uniform(.2, .45):.2f}"))
    # Kronstadt: a low line of stone forts and the lighthouse, in haze
    b += rect(0, 528, 640, 34, "#6a7478")
    for x in range(0, 640, 46):
        b += rect(x, 520, 40, 10, "#6a7478")
    for cx in (70, 230, 420, 560):
        b += path(f"M{cx - 50} 528 L{cx - 50} 500 Q{cx} 468 {cx + 50} 500 L{cx + 50} 528 Z", "#78828a")
    b += path("M330 528 L330 470 Q360 430 390 470 L390 528 Z", "#7a8288") + line(360, 430, 360, 396, "#7a8288", 4)
    b += lighthouse(250, 530, .7, lit=False)
    for x in (520, 556, 596):
        b += line(x, 528, x, 420, "#3a4448", 2, op(.6)) + line(x - 16, 440, x + 16, 440, "#3a4448", 2, op(.6))
    b += rect(0, 500, 640, 60, "#c6cdd0", 0, op(.45))
    # the grey choppy sea
    b += sea(560, "#6f8786", "#243a40", seed=8, waves=50, foam="#e8f2f0")
    # the frigate in profile, heeled a little, with the wake behind her stern
    b += path("M744 596 C690 606 640 612 520 624 L540 634 C650 626 700 622 744 618 Z", "#f4f8f8", None, 0, op(.85))
    b += '<g transform="rotate(-3 1000 612)">' + frigate(1000, 612, 1.0, 1, sails=True) + '</g>'
    return b


# ---------------------------------------------------------------- 114: Gotland from the sea
def gotland_rock():
    b = vgrad(0, 0, W, 560, "#4e5a62", "#7f8a90", "#b9c1c4")
    for x, y, rx, ry, col, o in ((260, 120, 420, 90, "#3a444c", .6), (1060, 90, 480, 80, "#424c54", .55),
                                 (760, 260, 520, 60, "#6c767e", .5), (180, 300, 300, 40, "#8a949a", .4), (1400, 260, 360, 46, "#7a848a", .45)):
        b += ell(x, y, rx, ry, col, op(o))
    # the thin line of light at the horizon
    b += rect(0, 514, W, 10, "#f4f0d8", 0, op(.75)) + rect(0, 506, W, 8, "#f4f0d8", 0, op(.25))
    # the island: a long flat-topped rock with sheer pale limestone cliffs
    b += path("M120 524 L168 372 Q180 318 250 316 L1340 314 Q1412 318 1432 376 L1484 524 Z", "#c4c4bc")
    b += path("M1484 524 L1432 376 Q1412 318 1340 314 L1300 314 L1336 524 Z", "#9a9c96", None, 0, op(.55))
    for k in range(7):
        yy = 380 + k * 22
        b += line(150 + k * 6, yy, 1460 - k * 6, yy + (k % 2) * 6, "#8e9088", 3, op(.4))
    # green-brown grass along the top
    b += path("M226 318 Q260 292 300 306 Q380 282 460 300 Q560 280 660 298 Q780 282 880 300 Q1000 280 1100 298 Q1220 282 1310 304 Q1360 300 1380 318 Z", "#7a8a4a")
    b += rect(230, 314, 1120, 10, "#6a7a40")
    # the small white lighthouse at the top of the cliff
    b += lighthouse(1040, 312, .45, lit=False)
    # sea, dark and rough, with white foam at the base of the cliffs
    b += vgrad(0, 522, W, 378, "#4a5a5e", "#26353a", "#17242a")
    r = R(31)
    for _ in range(60):
        x, y = r.uniform(-20, W), r.uniform(540, 880)
        b += path(f"M{x:.0f} {y:.0f} q{r.uniform(20, 50):.0f} -{r.uniform(6, 12):.0f} {r.uniform(60, 110):.0f} 0", "none", "#8a9a9a", 3, op(f"{r.uniform(.2, .5):.2f}"))
    for x in range(110, 1500, 22):
        b += ell(x + r.uniform(-6, 6), 528 + r.uniform(-4, 4), r.uniform(12, 26), 4, "#eef4f4", op(.7))
    # a copper coin floating on the water, with ripples
    b += ell(1330, 790, 96, 22, "none", 'stroke="#d8f0f0" stroke-width="3" opacity=".35"')
    b += ell(1330, 790, 64, 15, "none", 'stroke="#d8f0f0" stroke-width="3" opacity=".45"')
    b += ell(1330, 796, 34, 11, "#8a4e22") + ell(1330, 792, 34, 11, "#b86a36") + ell(1326, 789, 22, 6, "#dc9060")
    b += ell(1318, 786, 10, 2.5, "#fff4e0", op(.7))
    return b


# ---------------------------------------------------------------- 118: the Sound, Kronborg and the merchant ships
def sound_kronborg():
    b = vgrad(0, 0, W, 600, "#c9d4d8", "#e6ebe8", "#f4f1e6")
    b += glow(800, 300, 340, "#fff8e0", .55)
    # Swedish shore: hills in layers, each one fading into the mist
    for y, col, seed, amp in ((430, "#e4dfc8", 61, 18), (478, "#d8c878", 62, 20), (520, "#b8a6c4", 63, 18), (560, "#8e9aa2", 64, 12)):
        b += hill(y, col, seed, amp) + rect(0, y - 12, W, 26, "#f0f0ea", 0, op(.28))
    # Danish shore with Kronborg at the water's edge: pale stone, green copper spires
    b += path("M940 600 C1020 566 1080 556 1160 560 C1280 552 1420 544 1600 566 L1600 600 Z", "#7f8e7a")
    b += rect(1110, 500, 420, 96, "#e8e4d6") + rect(1100, 584, 440, 20, "#c8c4b6")
    b += rect(1120, 490, 60, 100, "#ebe7dc") + path("M1112 492 L1150 432 L1188 492 Z", "#3f8a72")
    b += rect(1268, 360, 64, 226, "#ebe7dc") + path("M1258 362 L1300 268 L1342 362 Z", "#4f9a7e") + circ(1300, 262, 5, "#d8b048")
    b += rect(1410, 452, 60, 134, "#ebe7dc") + path("M1400 454 L1440 396 L1480 454 Z", "#3f8a72")
    for x in range(1150, 1510, 56):
        b += rect(x, 530, 14, 26, "#5a6a72", 6)
    b += rect(1110, 604, 420, 26, "#e8e4d6", 0, op(.25))
    # the Sound: pewter water, mist on the horizon, and the merchant ships
    b += rect(0, 576, W, 12, "#f0f0ea", 0, op(.5))
    b += vgrad(0, 580, W, 320, "#9aa8b2", "#6a7a86", "#56666f")
    for x, y, s, col in ((420, 628, .62, "#f4f0e2"), (640, 612, .36, "#efe6d0"), (790, 668, .8, "#f6f2e6"),
                         (930, 640, .48, "#efe6d0"), (1300, 664, .66, "#f4f0e2"), (1520, 628, .4, "#efe6d0")):
        b += ell(x, y + 14 * s, 60 * s, 5 * s, "#dfe4e6", op(.35)) + distant_ship(x, y, s, col)
    b += rect(0, 600, W, 30, "#eef0ea", 0, op(.2))
    return b
