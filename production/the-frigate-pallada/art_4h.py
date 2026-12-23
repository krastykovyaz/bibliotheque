#!/usr/bin/env python3
"""The Frigate Pallada, block 4 (II.1-II.20 at the Channel and the Atlantic): the illustrations WITHOUT people (art_4.py imports this module as H)."""
from fp_common import *


def b4h_wave(x0, x1, base, amp, col, skew=.5):
    """A rolling sea wave: crest at skew of its width, filled down to the bottom of the picture."""
    w = x1 - x0
    xm = x0 + w * skew
    d = (f"M{x0:.0f} {base:.0f} C{x0+w*.2:.0f} {base-amp*.25:.0f} {xm-w*.14:.0f} {base-amp:.0f} {xm:.0f} {base-amp:.0f} "
         f"C{xm+w*.16:.0f} {base-amp:.0f} {x1-w*.18:.0f} {base-amp*.3:.0f} {x1:.0f} {base:.0f} L{x1+w*.5:.0f} {H} L{x0-w*.5:.0f} {H} Z")
    return path(d, col)


def b4h_crest(x0, x1, base, amp, skew=.5, col="#f2f6f4", o=.9, sw=9):
    """White foam on the crest of a wave made by b4h_wave with the same arguments."""
    w = x1 - x0
    xm = x0 + w * skew
    return path(f"M{xm-w*.16:.0f} {base-amp*.95:.0f} Q{xm:.0f} {base-amp*1.1:.0f} {xm+w*.14:.0f} {base-amp*.9:.0f}", "none", col, sw, op(o))


def b4h_cypress(x, base, h, col="#2f4a34"):
    return path(f"M{x} {base} C{x-22} {base-h*.4:.0f} {x-18} {base-h*.8:.0f} {x} {base-h} C{x+18} {base-h*.8:.0f} {x+22} {base-h*.4:.0f} {x} {base} Z", col)


def b4h_boat(x, y, s=1.0):
    """A small lateen-rigged boat on the water, its base at y."""
    return (path(f"M{x:.0f} {y:.0f} L{x:.0f} {y-120*s:.0f} L{x+90*s:.0f} {y:.0f} Z", "#fbf6ea") +
            path(f"M{x-20*s:.0f} {y:.0f} L{x+100*s:.0f} {y:.0f} L{x+80*s:.0f} {y+18*s:.0f} L{x-6*s:.0f} {y+18*s:.0f} Z", "#7a4a2a"))


def b4h_mast(xb, xt, wb, wt):
    """A tapered mast from the deck (y=900) to the top of the picture (y=0), seen from low down."""
    return path(f"M{xb-wb/2:.0f} 900 L{xt-wt/2:.0f} 0 L{xt+wt/2:.0f} 0 L{xb+wb/2:.0f} 900 Z", "#2e2014")


# ------------------------------------------------------------------ II.2: the English coast, the Lizard, the Eddystone light
def eddystone_lizard():
    b = vgrad(0, 0, W, 480, "#9fb1b8", "#d4dedf", "#eef0ea")
    b += glow(1120, 430, 420, "#fff7e0", .55)
    b += cloud(260, 150, 2.2, "#f6f8f6", .75) + cloud(900, 90, 1.8, "#eef2f0", .7) + cloud(1400, 210, 2.0, "#f4f6f4", .65) + cloud(120, 300, 1.4, "#e8ecea", .5)
    b += ell(1000, 300, 330, 40, "#fbfdf6", op(.35)) + ell(420, 250, 240, 26, "#fbfdf6", op(.3))
    # the sea, grey-blue and murky
    b += sea(470, "#5f7d8a", "#2c4a5c", seed=17, waves=34, foam="#d8ece8")
    b += rect(0, 466, W, 6, "#dfe8e6", 0, op(.4))
    r = R(41)
    for _ in range(30):
        x, y = r.uniform(0, W), r.uniform(500, 880)
        l = r.uniform(30, 80) * (0.5 + (y - 470) / 400)
        b += path(f"M{x:.0f} {y:.0f} q{l/2:.0f} {-l*.3:.0f} {l:.0f} 0", "none", "#8fe0d0", 4, op(f"{r.uniform(.3, .6):.2f}"))
    # the Lizard: a long bare pale-green headland running out into the sea on the left
    b += path("M0 330 C140 340 260 390 360 440 C420 468 470 486 520 500 L540 522 C470 530 420 542 360 552 C230 562 120 574 0 602 Z", "#8ea58a")
    b += path("M0 470 C120 482 240 514 360 552 C230 562 120 574 0 602 Z", "#5d6c66")
    b += line(40, 380, 300, 470, "#4c5a54", 3, op(.4)) + line(120, 420, 380, 500, "#4c5a54", 3, op(.35)) + line(200, 360, 420, 470, "#4c5a54", 2, op(.3))
    b += ell(500, 582, 150, 34, "#c8ece6", op(.6)) + ell(490, 578, 90, 16, "#e6fff8", op(.5)) + glow(500, 580, 200, "#e6fff8", .35)
    # the Eddystone light on its rock, about three miles off
    b += path("M1078 514 C1096 482 1200 478 1224 512 L1244 544 L1058 544 Z", "#3a4248")
    b += ell(1150, 540, 120, 13, "#f4faf8", op(.55)) + ell(1150, 536, 80, 7, "#ffffff", op(.6))
    b += lighthouse(1150, 486, .55, lit=False)
    # a few distant sails
    b += distant_ship(520, 452, .3) + distant_ship(1420, 446, .24)
    return b


# ------------------------------------------------------------------ II.4: the ocean seen from the poop
def ocean_from_poop():
    b = vgrad(0, 0, W, 430, "#4b545c", "#8f9ba0", "#b9c2c4")
    for x, y, s, col in ((180, 120, 2.6, "#6d767e"), (760, 70, 2.9, "#7a838a"), (1360, 140, 2.6, "#6a737b"),
                         (560, 300, 2.4, "#8a9298"), (1220, 310, 2.6, "#9aa2a6")):
        b += cloud(x, y, s, col, .9)
    b += glow(800, 430, 380, "#f4fbff", .7) + ell(800, 430, 260, 20, "#f0f6f8", op(.8))
    b += vgrad(0, 420, W, 480, "#4d6670", "#2a4450", "#1f3440")
    cols = ["#6b8a8e", "#5d7d82", "#50707a", "#44636e", "#3a5864", "#314e5a", "#2a4450", "#24404b", "#1e3640", "#192e38"]
    for k, col in enumerate(cols):
        b += hill(430 + k * k * 2.6 + k * 6, col, 30 + k, amp=5 + k * 2)
    r = R(5)
    for _ in range(60):
        x, y = r.uniform(0, W), r.uniform(430, 690)
        l = 10 + (y - 430) * .08
        b += path(f"M{x:.0f} {y:.0f} q{l/2:.0f} {-l*.4:.0f} {l:.0f} 0", "none", "#f2f6f4", 3, op(f"{r.uniform(.3, .6):.2f}"))
    # binnacle corner on the right, behind the rail
    b += rect(1380, 560, 150, 110, "#2a1e16") + rect(1370, 548, 170, 18, "#6b4a2a") + circ(1455, 540, 30, "#c9a24a") + circ(1455, 540, 22, "#2a2a30") + circ(1455, 540, 14, "#c9a24a")
    # the rail of the poop
    b += rect(0, 690, W, 210, "#3b2a1e")
    for x in range(0, W + 160, 160):
        b += line(x, 700, x + 60, 900, "#2a1c12", 3, op(.5))
    b += rect(0, 652, W, 22, "#7a5530") + rect(0, 652, W, 4, "#a57a48")
    for x in range(60, W, 140):
        b += rect(x - 4, 664, 8, 30, "#2a1e16") + circ(x, 662, 10, "#9a7a40")
    # coil of rope on a pin, left
    b += rect(296, 664, 8, 30, "#2a1e16") + circ(300, 662, 10, "#9a7a40")
    for i in range(5):
        b += ell(300, 712, 40 - i * 6, 16 - i * 2, "none", f'stroke="#c8b08a" stroke-width="6"')
    # brass telescope lying on the rail
    b += path("M560 646 L738 624 L742 640 L564 662 Z", "#2a1e16") + path("M716 630 L740 627 L744 640 L720 643 Z", "#c9a24a") + ell(560, 654, 7, 9, "#c9a24a")
    return b


# ------------------------------------------------------------------ II.6: the cabin in the roll
def cabin_sliding():
    b = rect(-300, -300, 2200, 1500, "#1a120c")
    b += f'<g transform="rotate(6 800 450)">'
    b += cabin("#8a6a44", "#4a3220")
    # the porthole: a grey rising wave
    b += path("M1030 300 C1080 230 1140 200 1200 210 C1250 220 1290 245 1320 262 L1320 360 L1030 360 Z", "#5f7480")
    b += path("M1100 226 C1150 206 1200 214 1230 226", "none", "#e8f0f4", 6, op(.7))
    # writing table with the raised rail along its rim
    b += table(560, 520, 460, 170, cloth="#e8dcc0")
    b += rect(328, 500, 464, 12, "#5a3a20", 4) + rect(752, 470, 12, 42, "#5a3a20", 4)
    # tea things slid against the rail
    b += ell(690, 524, 46, 12, "#f8f6ee") + ell(690, 520, 38, 8, "#ffffff")
    b += cup(650, 528, .8) + cup(700, 530, .75)
    b += ell(676, 500, 34, 22, "#f3ead6") + ell(676, 478, 14, 6, "#f3ead6") + circ(676, 470, 4, "#f3ead6")
    b += path("M706 490 Q734 474 740 446 L748 448 Q740 486 712 502 Z", "#f3ead6") + path("M650 490 Q626 482 636 508 Q646 516 656 506", "none", "#f3ead6", 6)
    b += ell(620, 512, 44, 14, "#c08a44") + ell(618, 506, 38, 10, "#d9a860")
    b += path("M552 526 L588 526 L584 500 L556 500 Z", "#f8f4ea") + ell(570, 500, 20, 6, "#f8f4ea")
    # lamp swinging on its chain from the ceiling
    b += line(800, -60, 780, 200, "#b59a52", 4) + path("M770 200 L830 200 L852 240 L748 240 Z", "#c8603c") + ell(800, 240, 52, 10, "#fff0c0") + circ(800, 246, 12, "#ffe9a0")
    b += glow(800, 260, 520, "#ffc873", .45)
    # books and a tipped chair sliding across the floor on the low side
    b += f'<g transform="rotate(-12 1080 700)">' + rect(1020, 672, 130, 22, "#7a3a2a", 2) + rect(1032, 650, 110, 22, "#3a5a6a", 2) + rect(1042, 628, 90, 22, "#c9a24a", 2) + '</g>'
    b += f'<g transform="rotate(-78 1240 770)">' + rect(1200, 680, 14, 110, "#5a3a20") + rect(1280, 680, 14, 110, "#5a3a20") + rect(1200, 680, 94, 14, "#6a4428", 3) + rect(1200, 610, 14, 80, "#5a3a20") + rect(1200, 610, 60, 12, "#6a4428", 3) + '</g>'
    # boot, candlestick and a bottle rolled into the low corner
    b += path("M1440 640 L1470 640 L1474 710 L1510 720 L1510 744 L1438 744 Z", "#2a1e18") + rect(1438, 736, 74, 8, "#14100c", 3)
    b += candle(1400, 760, .8)
    b += f'<g transform="rotate(80 1530 740)">' + rect(1515, 700, 30, 70, "#2f5a3a", 8) + rect(1524, 670, 12, 34, "#2f5a3a") + '</g>'
    b += rect(0, 0, W, H, "#1a0f00", 0, op(.2))
    b += '</g>'
    return b


# ------------------------------------------------------------------ II.9: night, all reefs taken
def night_reefed_sails():
    b = vgrad(0, 0, W, H, "#050a1c", "#0f1a3a", "#1e2c4e")
    r = R(9)
    for _ in range(70):
        b += circ(r.uniform(0, W), r.uniform(0, 520), r.uniform(1.0, 2.6), "#f4efe0", op(f"{r.uniform(.4, 1):.2f}"))
    b += glow(300, 140, 320, "#c9d6ff", .5) + circ(300, 140, 44, "#e8ecf8", op(.55))
    b += cloud(260, 150, 2.0, "#2a3556", .85) + cloud(560, 60, 2.2, "#1c2440", .85) + cloud(1040, 150, 2.4, "#222c4a", .8) + cloud(1450, 80, 2.0, "#1c2440", .8)
    b += cloud(900, 330, 1.6, "#2b3658", .6)
    # the three masts converging upward, with yards and reefed sails
    masts = ((430, 640, 26, 12), (800, 800, 34, 16), (1170, 960, 26, 12))
    for xb, xt, wb, wt in masts:
        b += b4h_mast(xb, xt, wb, wt)
    for y in (620, 440, 300, 170):
        for xb, xt, wb, wt in masts:
            xm = xb + (xt - xb) * (900 - y) / 900
            hw = 90 + (y - 150) * .36
            b += rect(xm - hw, y - 6, 2 * hw, 12, "#2e2014", 3)
            b += rect(xm - hw + 10, y + 6, 2 * hw - 20, 30, "#e6d9b8", 2)
            b += line(xm - hw + 10, y + 20, xm + hw - 10, y + 20, "#b7a888", 2, op(.8))
    # rigging lines running from the masthead to the deck
    for xb, xt, wb, wt in masts:
        for dx in (-520, -300, -120, 120, 300, 520):
            b += line(xt, 10, xt + dx, 780, "#1a1410", 2, op(.55))
    # deck, wet and tilted, with its rail
    b += f'<g transform="rotate(-7 800 800)">'
    b += rect(-200, 760, W + 400, 340, "#3a2c22")
    for x in range(-200, W + 200, 90):
        b += line(x, 760, x - 80, 1100, "#2a1f18", 3, op(.6))
    b += ell(700, 830, 520, 22, "#8a7a68", op(.3)) + ell(1000, 860, 300, 10, "#a89a88", op(.22))
    b += line(1700, 640, 1130, 800, "#5a3e24", 16) + line(1700, 610, 1130, 772, "#7a5630", 4)
    for x in range(1180, 1700, 110):
        yr = 640 + (1700 - x) * 160 / 570
        b += line(x, yr, x, yr + 46, "#3a2818", 6)
    b += '</g>'
    # white spray over the bulwark on the right
    r = R(21)
    for _ in range(40):
        x, y = r.uniform(1250, 1600), r.uniform(560, 720)
        b += ell(x, y, r.uniform(20, 56), r.uniform(10, 24), "#e8f0f4", op(f"{r.uniform(.5, .85):.2f}"))
    # the swinging deck lantern on the lower left and its warm pool of light
    b += glow(300, 780, 520, "#ffcf70", .3)
    b += lantern(300, 740, 1.8)
    return b


# ------------------------------------------------------------------ II.11: the frigate in the storm of 12-13 January
def frigate_in_storm():
    b = vgrad(0, 0, W, 520, "#252b33", "#4c555e", "#7b848a")
    for y, amp, col, sw, o in ((150, 40, "#3a4149", 70, .7), (260, 30, "#4a525a", 50, .6), (60, 20, "#2c3339", 44, .7), (380, 20, "#6e777e", 26, .5)):
        b += path(f"M-40 {y} C300 {y-amp} 520 {y+amp} 820 {y-amp*.4:.0f} S1320 {y-amp*1.6:.0f} 1640 {y-amp*.6:.0f}", "none", col, sw, op(o))
    b += rect(0, 452, W, 26, "#c9d3d0", 0, op(.35)) + glow(1000, 462, 500, "#d8e4e0", .25)
    b += vgrad(0, 466, W, 434, "#3d5a54", "#1b302f")
    # back row of long waves
    for x0 in range(-200, W + 200, 260):
        b += b4h_wave(x0, x0 + 340, 560, 70, "#4f6d65")
        b += b4h_crest(x0, x0 + 340, 560, 70, col="#e4ece8", o=.75)
    # middle row, steep and green-grey with foam
    for x0 in range(-120, W + 200, 330):
        b += b4h_wave(x0, x0 + 420, 690, 130, "#33504b")
        b += b4h_crest(x0, x0 + 420, 690, 130, col="#f2f6f4", o=.9, sw=12)
    # the frigate, under storm sails, lifting its bow over a wave
    ship = frigate(1000, 600, s=.8, flip=1, sails=True, sail_col="#9aa0a4", hull="#17191d", stripe="#8a8f92")
    b += f'<g transform="rotate(-8 1000 600)">{ship}</g>'
    # spray flying from the bow
    r = R(12)
    for _ in range(45):
        x, y = r.uniform(1240, 1380), r.uniform(430, 600)
        b += circ(x, y, r.uniform(2, 8), "#f2f6f4", op(f"{r.uniform(.4, .9):.2f}"))
    b += path("M1250 590 Q1300 520 1360 500 Q1330 540 1300 600 Z", "#e8f0f4", e=op(.6))
    # a wave partly hiding the hull
    b += b4h_wave(880, 1240, 690, 150, "#2a4642") + b4h_crest(880, 1240, 690, 150, col="#f2f6f4", o=.85, sw=12)
    # foreground wave in the lower third with streaks of foam
    b += b4h_wave(-100, 900, 840, 80, "#1e3431") + b4h_crest(-100, 900, 840, 80, col="#eef4f2", o=.8, sw=10)
    b += b4h_wave(600, 1800, 900, 120, "#172a28") + b4h_crest(600, 1800, 900, 120, skew=.4, col="#f6f9f8", o=.85, sw=12)
    r = R(33)
    for _ in range(26):
        x, y = r.uniform(0, W), r.uniform(760, 880)
        l = r.uniform(60, 160)
        b += path(f"M{x:.0f} {y:.0f} q{l/2:.0f} {-l*.12:.0f} {l:.0f} {-l*.05:.0f}", "none", "#f6f9f8", r.uniform(3, 6), op(f"{r.uniform(.3, .65):.2f}"))
    return b


# ------------------------------------------------------------------ II.17: the imagined Spanish and Portuguese coast
def spain_in_mind():
    b = vgrad(0, 0, W, 560, "#f6d6a0", "#f0a08c", "#c86f8c")
    b += glow(400, 300, 420, "#ffd9a0", .4)
    r = R(8)
    for _ in range(14):
        y = r.uniform(60, 420)
        x = r.uniform(-100, 900)
        b += path(f"M{x:.0f} {y:.0f} C{x+200:.0f} {y-30:.0f} {x+400:.0f} {y+20:.0f} {x+700:.0f} {y-10:.0f}", "none", "#fff2d0", r.uniform(5, 12), op(f"{r.uniform(.2, .4):.2f}"))
    # the sunlit town on its terraces along the harbour
    b += quay_houses(0, 1200, 640, 4, cols=("#f4ecdc", "#ece2cc", "#f8f2e4", "#e8dcc4"), roofs=("#b8603a", "#c4704a", "#a85030"))
    b += rect(380, 330, 60, 310, "#f2e8d6") + rect(392, 360, 36, 40, "#4a4a5a") + path("M374 332 L410 270 L446 332 Z", "#b8603a") + circ(410, 262, 5, "#d8b048")
    b += b4h_cypress(560, 650, 230) + b4h_cypress(600, 650, 180, "#3a5a3c")
    b += rect(0, 640, W, 22, "#d6c39a") + rect(0, 656, W, 6, "#a89670", 0, op(.6))
    # the sea, calm and turquoise, with golden reflections
    b += vgrad(0, 662, W, 238, "#49c2c0", "#1b7f98", "#145a78")
    r = R(19)
    for _ in range(40):
        x, y = r.uniform(0, 1200), r.uniform(680, 880)
        b += line(x, y, x + r.uniform(40, 120), y, "#ffd98a", r.uniform(3, 6), op(f"{r.uniform(.3, .6):.2f}"))
    b += b4h_boat(520, 770, 1.0) + b4h_boat(830, 820, .8)
    # the lighthouse, lit, on a sandy headland at the right
    b += path("M1180 672 C1220 640 1290 634 1336 656 L1410 676 L1430 900 L1150 900 Z", "#b89a6a")
    b += lighthouse(1250, 632, .8, lit=True)
    # grey weather closing in from the right
    b += cloud(1450, 200, 3.0, "#4a5058", .9) + cloud(1520, 420, 3.0, "#5a6068", .9) + cloud(1400, 560, 2.2, "#5a6068", .8)
    r = R(44)
    for _ in range(60):
        x, y = r.uniform(1420, 1600), r.uniform(0, 640)
        b += line(x, y, x - 14, y + r.uniform(24, 46), "#dfe6ee", 2, op(f"{r.uniform(.2, .45):.2f}"))
    b += distant_ship(1470, 600, .5, "#b8c0c8")
    return b
