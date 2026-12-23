#!/usr/bin/env python3
"""We, block 7 (records 31-34): the illustrations. People scenes are drawn here; the no-people ones come from art_7h (Haiku) when it exists."""
from we_common import *
from artlib import _id

try:
    import art_7h as HM
except ImportError:
    HM = None


# ---------------------------------------------------------------- helpers
def b7_sheet(x, y, w=150, h=200, rot=0, col="#f4f1e8", rules=True, head=True):
    """A newspaper / manuscript sheet centred at (x, y)."""
    b = rect(-w / 2, -h / 2, w, h, col, 3) + rect(-w / 2, -h / 2, w, h, "none", 3, 'stroke="#a8a090" stroke-width="2"')
    if head:
        b += rect(-w / 2 + 10, -h / 2 + 10, w - 20, h * .12, "#1c1a22", 2)
    if rules:
        for k in range(int(h * .5 / 12)):
            yy = -h / 2 + h * .3 + k * 12
            b += line(-w / 2 + 10, yy, w / 2 - 10 - (k % 3) * 18, yy, "#6a6660", 3, op(.7))
    return f'<g transform="translate({x} {y}) rotate({rot})">{b}</g>'


def b7_clip(x, y, w, h, inner):
    i = _id()
    return f'<defs><clipPath id="{i}"><rect x="{x}" y="{y}" width="{w}" height="{h}"/></clipPath></defs><g clip-path="url(#{i})">{inner}</g>'


def b7_tint(col, o, y0=0, h=H):
    return rect(0, y0, W, h, col, 0, op(o))


def b7_helmet(cx, cy):
    """Winged listening helmet (for the radio room)."""
    b = path(f"M{cx-30} {cy-4} C{cx-34} {cy-52} {cx+34} {cy-52} {cx+30} {cy-4} L{cx+22} {cy-8} C{cx+14} {cy-30} {cx-14} {cy-30} {cx-22} {cy-8} Z", "#3a4a6a")
    b += circ(cx - 29, cy + 4, 11, "#2a3550") + circ(cx + 29, cy + 4, 11, "#2a3550")
    for sd in (-1, 1):
        b += path(f"M{cx+sd*30} {cy-20} C{cx+sd*62} {cy-48} {cx+sd*86} {cy-40} {cx+sd*98} {cy-62} C{cx+sd*90} {cy-24} {cx+sd*62} {cy-10} {cx+sd*34} {cy-6} Z", "#cfd8e6")
        b += path(f"M{cx+sd*40} {cy-18} C{cx+sd*64} {cy-34} {cx+sd*80} {cy-34} {cx+sd*90} {cy-48}", "none", "#8a9ab4", 2.5)
    return b


def b7_sparks(x, y, n=7, seed=3, col="#7ec8ff", r=70):
    rr = R(seed)
    b = ""
    for _ in range(n):
        a = rr.uniform(0, 6.28)
        d = rr.uniform(r * .4, r)
        x0, y0 = x + math.cos(a) * d, y + math.sin(a) * d
        b += path(f"M{x0:.0f} {y0:.0f} l{rr.uniform(-12, 12):.0f} {rr.uniform(-16, -4):.0f} l{rr.uniform(-6, 10):.0f} {rr.uniform(6, 14):.0f} l{rr.uniform(-10, 10):.0f} {rr.uniform(-16, -4):.0f}", "none", col, 3, op(.9))
    return b


def b7_cabin(sky_top="#5f6a7a", sky_bot="#a7aebb", ground=True):
    """The command cabin of the INTEGRAL: glass dome on three sides, struts, a long steel console in front (floor y ~ 700)."""
    b = vgrad(0, 0, W, 470, sky_top, "#7e8898", sky_bot)
    b += clouds_of(5, 7, 70, 330, "#4c5462", .7)
    if ground:
        b += vgrad(0, 470, W, 230, "#6f8a78", "#445a50")
        # blue veins of rivers on the grey-green land
        b += "".join(path(f"M{x} 470 Q{x+60*s} 540 {x+130*s} 600 T{x+240*s} 700", "none", "#4a78b8", 6, op(.8)) for x, s in ((300, -1), (800, 1), (1200, -1)))
    # glass frames
    for x in (0, 520, 1080, 1600):
        b += path(f"M{x-14} 0 L{x+14} 0 L{x+60-(x-800)*.06:.0f} 700 L{x-60-(x-800)*.06:.0f} 700 Z", "#556070")
    b += rect(0, 0, W, 34, "#4a5462") + rect(0, 666, W, 34, "#3a4452")
    # floor and console
    b += vgrad(0, 700, W, 200, "#8a95a4", "#4c5666") + "".join(line(800 + (x - 800) * .5, 700, x, H, "#2e3644", 3, op(.4)) for x in range(-400, 2000, 160))
    b += rect(120, 640, 1360, 80, "#6e7a8c", 14) + rect(120, 640, 1360, 12, "#a9b4c4", 6)
    for i in range(12):
        xx = 190 + i * 112
        b += circ(xx, 684, 26, "#1e2634") + circ(xx, 684, 20, "#e8eef6") + line(xx, 684, xx + 12 * math.cos(i), 684 - 14 * abs(math.sin(i * 1.7)) - 4, "#c8302a", 3)
        b += circ(xx + 40, 700, 6, "#e3b83c" if i % 3 else "#d84a3a")
    return b


def b7_room_glass(sky_kind="day", pink=False):
    """D-503's room as in glass_room, with an optional pink morning light."""
    b = glass_room(True)
    if pink:
        b += b7_tint("#f09ab8", .18, 0, 640) + glow(260, 210, 360, "#ffb0c8", .55)
    return b


# ---------------------------------------------------------------- 701
def gazette_morning():
    b = b7_room_glass(pink=True)
    b += b7_tint("#ffd0e0", .1)
    # D-503 holding the Gazette, relieved
    b += d503(640, 880, 1.55, 1, "arm_up")
    b += b7_sheet(740, 340, 170, 230, 14, "#f8f4ea")
    # sun rays through the glass
    b += "".join(path(f"M{x} 0 L{x+80} 0 L{x-200} 640 L{x-290} 640 Z", "#ffb6cc", e=op(.12)) for x in (420, 760, 1100))
    # a second Gazette folded on the table, a pink ticket
    b += b7_sheet(900, 520, 70, 50, 6, "#eee9de", False, False) + pink_ticket(1000, 508, .55, -6)
    return b


# ---------------------------------------------------------------- 703
def operation_window():
    b = sky("storm") + glass_city(560, "day")
    b += b7_tint("#4a5668", .5, 0, 640)
    # the white glass wall with the lit window
    b += rect(430, 90, 740, 590, "#aab8c8") + rect(470, 130, 660, 510, "#f7fbff") + rect(470, 130, 660, 510, "none", 0, 'stroke="#7a8898" stroke-width="10"')
    b += vgrad(470, 130, 660, 510, "#ffffff", "#e2eef8")
    b += ell(800, 150, 160, 24, "#fffdea") + glow(800, 160, 260, "#fff8d0", .6)
    # table with the figure under a white sheet, doctor, assistants
    b += rect(560, 520, 480, 22, "#dfe9f2") + rect(580, 542, 16, 98, "#c4d0dc") + rect(1004, 542, 16, 98, "#c4d0dc")
    b += path("M600 520 C610 480 640 470 700 474 L980 470 C1000 480 1010 500 1000 520 Z", "#ffffff") + path("M600 520 C610 480 640 470 700 474 L980 470", "none", "#c9d4e0", 3)
    b += ell(600, 470, 30, 26, "#eadacb") + path("M572 470 C575 440 622 440 628 470", "#d8c4b0")  # head on the table
    b += doctor(740, 640, .85, -1, "stand") + doctor(1000, 640, .8, 1, "stand")
    b += b7_tint("#ffffff", .08, 130, 510)
    # reflections on the glass
    b += path("M500 130 L640 130 L500 400 Z", "#ffffff", e=op(.2))
    # crowd of Joshuas, foreheads at the glass, from behind
    for i, xx in enumerate((150, 340, 1290, 1470)):
        b += number_man(xx, 980 - (i % 2) * 40, 1.55, 1, "stand", seed=i + 3, back=True)
    b += number_woman(1100, 1010, 1.5, 1, "stand", 5, True) + number_man(260, 1060, 1.7, 1, "stand", 8, True)
    b += wind(4, 24, "#ffffff", .35)
    return b


# ---------------------------------------------------------------- 705
def u_at_the_table():
    b = glass_room(True)
    b += glass_chair(640, 770, 1.25, 1)
    b += u_monitor(650, 770, 1.3, 1, "sit")
    b += glass_table(780, 700, 1.4)
    b += b7_sheet(850, 524, 120, 80, 4, "#f4f1e8", True, False) + b7_sheet(930, 520, 90, 60, -8, "#f4f1e8", True, False)
    b += d503(1330, 880, 1.45, -1, "walk")
    b += b7_tint("#c8d6e4", .1)
    return b


# ---------------------------------------------------------------- 706
def at_her_feet():
    b = ancient_room()
    # the storm in the window
    b += rect(76, 106, 328, 298, "#3a4250") + b7_clip(76, 106, 328, 298, clouds_of(7, 5, 120, 380, "#222832", .9)) + path("M300 110 L270 210 L300 210 L250 330", "none", "#fff2a8", 6, op(.9))
    b += line(240, 106, 240, 404, "#f0e6c0", 8)
    b += b7_tint("#2a1a3a", .22)
    # armchair
    b += rect(690, 500, 230, 300, "#7a2a34", 20) + rect(660, 640, 290, 160, "#8e3440", 20) + rect(644, 600, 40, 200, "#6a2028", 14) + rect(926, 600, 40, 200, "#6a2028", 14)
    b += i330(805, 790, 1.6, 1, "sit", "yellow")
    # D on the floor at her feet, arms round her legs, head thrown back
    b += d503(640, 880, 1.5, 1, "sit", lean=-14)
    b += glow(500, 540, 280, "#ffd070", .25)
    return b


# ---------------------------------------------------------------- 707
def farewell_kiss():
    b = ancient_room()
    b += rect(76, 106, 328, 298, "#2e3442") + b7_clip(76, 106, 328, 298, clouds_of(9, 6, 120, 380, "#1a1e28", .95)) + path("M260 110 L228 220 L256 220 L206 360", "none", "#fff2a8", 6, op(.9)) + line(240, 106, 240, 404, "#f0e6c0", 8)
    b += b7_tint("#241432", .5)
    b += glow(1250, 300, 380, "#ffb0e0", .12)
    b += i330(1000, 1010, 1.9, -1, "point", "unif")
    b += d503(690, 1070, 2.35, 1, "stand")
    return b


# ---------------------------------------------------------------- 709
def fuel_drawing():
    b = rect(0, 0, W, 640, "#dfe9f2") + rect(0, 0, W, 40, "#9aa8b8")
    # big window with the INTEGRAL far away
    b += vgrad(110, 90, 520, 220, "#4f94e0", "#bcdcf6") + rect(110, 310, 520, 140, "#a8c0d8")
    b += g(integral_ship(0, 0, 1), 370, 330, .5) + line(370, 90, 370, 450, "#9aa8b8", 8) + rect(110, 90, 520, 360, "none", 0, 'stroke="#8e9aa8" stroke-width="10"')
    # floor
    b += vgrad(0, 640, W, 260, "#c4d4e4", "#8aa4c0") + "".join(line(800 + (x - 800) * .5, 640, x, H, "#ffffff", 2, op(.35)) for x in range(-600, 2400, 220))
    # drafting table with the projection
    b += path("M440 640 L1160 640 L1240 540 L520 540 Z", "#e8f2fa") + path("M440 640 L1160 640 L1160 668 L440 668 Z", "#9aa8b8") + "".join(rect(x, 668, 16, 130, "#aab6c4") for x in (470, 1120))
    b += path("M520 548 L1190 548 L1140 626 L476 626 Z", "#274a8a")
    for k in range(7):
        b += line(520 + k * 40, 548, 476 + k * 40, 626, "#6a92d0", 1.6, op(.6))
    b += path("M560 618 Q760 520 1120 590", "none", "#ffffff", 3, op(.9)) + path("M580 600 Q780 570 1100 612", "none", "#ffffff", 2.5, op(.7))
    # the logarithmic dial, bright, hung over the table
    b += rect(760, 420, 10, 130, "#8e9aa8") + circ(765, 380, 112, "#dfe9f2") + circ(765, 380, 112, "none", 'stroke="#8e9aa8" stroke-width="10"') + circ(765, 380, 94, "#162038")
    for k in range(25):
        a = math.pi * (.8 + 1.4 * k / 24)
        r1 = 94 if k % 4 else 80
        b += line(765 + math.cos(a) * 94, 380 + math.sin(a) * 94, 765 + math.cos(a) * (r1 - 10), 380 + math.sin(a) * (r1 - 10), "#9bd0ff", 3)
    a = math.pi * 1.28
    b += line(765, 380, 765 + math.cos(a) * 74, 380 + math.sin(a) * 74, "#ff5a40", 5) + circ(765, 380, 9, "#ff5a40") + glow(765, 380, 150, "#9bd0ff", .35)
    # people
    b += second_builder(1310, 860, 1.55, -1, "point")
    b += d503(330, 880, 1.55, 1, "point")
    # trembling hand: little motion arcs
    b += "".join(path(f"M{x} {y} q10 -10 20 0", "none", "#17121a", 3, op(.6)) for x, y in ((520, 548), (528, 566), (516, 584)))
    return b


# ---------------------------------------------------------------- 710
def auditorium_chain():
    b = avenue("day")
    b += b7_tint("#3a4558", .55, 0, 900) + b7_tint("#1c2434", .15)
    # far chain of Guardians curling in, wings forward
    for i in range(9):
        t = (i - 4) / 4
        xx = 800 + t * 480
        yy = 600 + abs(t) * 70
        b += guard(xx, yy, .5 + abs(t) * .12, 1, "walk", num=None)
    # the Auditorium door, wide open, far left
    b += rect(60, 250, 190, 380, "#cfdcea") + rect(80, 270, 150, 360, "#1a2030") + glow(155, 540, 200, "#ffe9a0", .25)
    b += wind(3, 40, "#ffffff", .45)
    # fleeing crowd, from behind and sideways
    seeds = [(250, 880, 1.25, "arm_up"), (460, 900, 1.35, "arms_up"), (690, 870, 1.3, "walk"), (930, 890, 1.35, "arms_up"), (1170, 880, 1.3, "arm_up"), (1390, 900, 1.4, "walk")]
    for i, (xx, yy, ss, pz) in enumerate(seeds):
        b += (number_woman if i % 3 == 1 else number_man)(xx, yy, ss, 1 if i % 2 else -1, pz, i + 11, True)
    b += b7_tint("#0a0e1a", .25, 700, 200)
    return b


# ---------------------------------------------------------------- 711
def o_at_the_door():
    b = sky("dusk") + glass_city(560, "dusk")
    b += b7_tint("#2a3248", .5)
    # house front with a glass door
    b += rect(560, 160, 640, 520, "#8a9cb4") + rect(580, 180, 600, 500, "#b8c8dc") + "".join(line(580 + k * 100, 180, 580 + k * 100, 680, "#8a9cb4", 4) for k in range(7))
    b += glass_door(880, 680, 1.5) + glow(880, 460, 220, "#ffe49a", .3)
    b += rect(0, 680, W, 220, "#59677c") + vgrad(0, 680, W, 220, "#68788e", "#323a4c")
    b += ell(400, 820, 220, 26, "#9fb0c8", op(.35)) + ell(1300, 800, 160, 20, "#9fb0c8", op(.3))
    # O sunk down against the door-post
    b += o90(1120, 880, 1.6, -1, "sit")
    b += line(1068, 640, 1090, 570, UNIF, 20) + line(1176, 640, 1150, 570, UNIF, 20) + circ(1094, 548, 18, "#f4d4c0") + circ(1146, 548, 18, "#f4d4c0")
    b += d503(560, 900, 1.65, 1, "point", lean=6)
    b += wind(5, 24, "#ffffff", .3) + lamp_post(260, 700, 1.4) + glow(256, 360, 130, "#ffe49a", .5)
    return b


# ---------------------------------------------------------------- 712
def three_in_the_dusk():
    b = avenue("dusk")
    b += b7_tint("#27304a", .5)
    # puddles
    for x, y, rx in ((560, 800, 150), (1060, 830, 170), (800, 700, 90)):
        b += ell(x, y, rx, rx * .12, "#9fb4d4", op(.55))
    b += lamp_post(260, 690, 1.8) + lamp_post(1340, 690, 1.8) + glow(250, 300, 160, "#ffe49a", .5) + glow(1340, 300, 160, "#ffe49a", .5)
    b += s4711(800, 640, .62, 1, "walk")
    b += d503(630, 890, 1.55, 1, "walk")
    b += o90(940, 890, 1.55, 1, "walk")
    b += wind(8, 30, "#ffffff", .3)
    return b


# ---------------------------------------------------------------- 713
def vestibule_shadow():
    b = night_city()
    # the glass wall with the shadow outside
    b += s4711(1350, 700, 1.4, -1, "stand")
    b += rect(1150, 60, 400, 640, "#16203a", 0, op(.55)) + "".join(path(f"M{x} 60 l60 0 l-120 640 l-60 0 Z", "#9fb4e0", e=op(.08)) for x in (1250, 1400))
    b += rect(0, 0, W, 90, "#8e9aa8") + rect(0, 0, W, 90, "#0a1020", 0, op(.4))
    b += "".join(rect(x, 0, 24, 700, "#8a98aa") for x in (1120, 700 - 400, 1580))
    # interior floor
    b += vgrad(0, 700, W, 200, "#6a7a90", "#26303e") + b7_tint("#0a0e1e", .2, 700, 200)
    # U's control table, left, with a lamp
    b += rect(60, 580, 380, 22, "#d7e3ee") + rect(80, 602, 340, 120, "#8fa2b8") + circ(150, 520, 40, "#fff3c0", op(.8)) + glow(150, 520, 150, "#ffe9a0", .5) + rect(146, 560, 8, 24, "#8a98aa")
    b += b7_sheet(300, 575, 100, 20, 0, "#f4f1e8", False, False)
    # O in a chair, sunk
    b += glass_chair(850, 800, 1.35, 1) + o90(850, 790, 1.5, 1, "sit", lean=8)
    # D with the note
    b += d503(480, 890, 1.55, 1, "point")
    b += b7_sheet(660, 668, 70, 40, -10, "#fffdf2", True, False)
    return b


# ---------------------------------------------------------------- 716
def corridor_glimpse():
    vx, vy = 800, 440
    b = rect(0, 0, W, H, "#4a5260")
    b += path(f"M0 0 L{vx-120} {vy-90} L{vx+120} {vy-90} L{W} 0 Z", "#5a6474") + path(f"M0 {H} L{vx-120} {vy+120} L{vx+120} {vy+120} L{W} {H} Z", "#2e3644")
    b += path(f"M0 0 L{vx-120} {vy-90} L{vx-120} {vy+120} L0 {H} Z", "#6c7686") + path(f"M{W} 0 L{vx+120} {vy-90} L{vx+120} {vy+120} L{W} {H} Z", "#626c7c")
    b += rect(vx - 120, vy - 90, 240, 210, "#c8d4e0")
    for k in range(1, 8):
        t = k / 8
        xl, yt = vx - 120 - (vx - 120) * (1 - t) ** 1.4 * 1.0, 0
    for k in range(7):
        t = 1 - k / 7
        z = t ** 1.6
        yy = vy - 90 - (vy - 90) * z
        b += rect(vx - 90 - (1 - (1 - z)) * 0 - 520 * z, yy - 4, 180 + 1040 * z, 12 + 16 * z, "#f2f6ff", 3, op(.85))
    for sd in (-1, 1):
        for k in range(8):
            z = (k / 8) ** 1.6
            xx = vx + sd * (120 + (vx - 120) * z)
            b += line(xx, vy - 90 - (vy - 90) * z, xx + sd * 0, vy + 120 + (H - vy - 120) * z, "#3a4252", 3 + 8 * z, op(.7))
    # the grey crew in the corridor
    pos = [(700, 560, .62, 1), (880, 570, .62, -1), (630, 600, .78, -1), (980, 610, .8, 1), (560, 700, 1.05, 1), (1090, 720, 1.1, -1)]
    for i, (x, y, s, fl) in enumerate(pos):
        b += (number_woman if i == 3 else number_man)(x, y, s, fl, "walk", i + 21, False, unif="#7f8794")
    # I-330 glimpsed, face lit
    b += glow(810, 440, 150, "#fff0d8", .4)
    b += i330(810, 640, .98, 1, "walk")
    b += d503(250, 900, 1.6, 1, "walk")
    b += b7_tint("#6c7686", .22)
    return b


# ---------------------------------------------------------------- 717
def command_cabin_up():
    b = b7_cabin()
    # the crew: grey, rayless faces
    b += number_man(300, 720, 1.2, 1, "stand", 31, False, unif="#7f8794") + number_man(1300, 720, 1.2, -1, "stand", 32, False, unif="#7f8794")
    b += second_builder(560, 720, 1.2, 1, "stand", unif="#7f8794")
    b += number_man(1060, 720, 1.2, -1, "stand", 34, False, unif="#7f8794")
    b += d503(800, 900, 1.9, 1, "point", back=True)
    b += b7_tint("#4a5462", .14)
    return b


# ---------------------------------------------------------------- 719
def radio_room_i330():
    b = rect(0, 0, W, 900, "#3a4a58") + rect(0, 0, W, 900, "#0a1a2a", 0, op(.35))
    for i in range(6):
        b += rect(60 + i * 260, 120, 220, 160, "#26323f", 8) + "".join(circ(100 + i * 260 + (k % 3) * 70, 160 + (k // 3) * 70, 26, "#101820") + circ(100 + i * 260 + (k % 3) * 70, 160 + (k // 3) * 70, 20, "#dfe9f2") + line(100 + i * 260 + (k % 3) * 70, 160 + (k // 3) * 70, 110 + i * 260 + (k % 3) * 70, 150 + (k // 3) * 70, "#d84a3a", 3) for k in range(6))
    b += rect(0, 700, W, 200, "#222c38") + rect(100, 620, 1400, 40, "#5a6a7c", 8) + rect(100, 620, 1400, 8, "#93a6bc", 4)
    b += glow(800, 400, 460, "#5aa8ff", .25)
    for x, ss, sd, fl in ((310, 1.1, 41, 1), (1300, 1.1, 42, -1)):
        b += number_man(x, 900, ss, fl, "stand", sd, False, cap=b7_helmet)
    b += i330(850, 960, 1.72, 1, "stand", cap=b7_helmet, unif="#3a4258", sheen=True)
    b += b7_sparks(850, 420, 12, 4, "#8ad0ff", 220) + b7_sparks(850, 520, 8, 9, "#ffffff", 160)
    b += d503(180, 930, 1.5, 1, "walk")
    return b


# ---------------------------------------------------------------- 720
def green_desert_rail():
    b = vgrad(0, 0, W, 380, "#7a8aa0", "#b4bfcc", "#e0d8cc") + clouds_of(2, 5, 40, 240, "#ffffff", .5)
    b += vgrad(0, 380, W, 400, "#8aa850", "#4f8a3a", "#2a6030")
    # texture of the green desert: dim wavy bands, rivers of darker green
    b += "".join(path(f"M0 {400 + k * 38} Q{300+k*20} {392 + k * 38} 700 {400 + k * 38} T{W} {404 + k * 38}", "none", "#2a6a30", 5, op(.28)) for k in range(9))
    # the brown swift spot with a streak
    b += path("M700 440 L980 420 L970 440 Z", "#a85a22", e=op(.45)) + ell(690, 440, 34, 16, "#7a3a1a") + path("M700 434 L740 412 L730 440 Z", "#7a3a1a")
    # the deck: glass rail
    b += vgrad(0, 640, W, 260, "#aeb8c4", "#6a7684")
    seeds = [(200, 1.5), (480, 1.6), (780, 1.55), (1080, 1.6), (1380, 1.5)]
    for i, (x, ss) in enumerate(seeds):
        pz = "point" if i in (1, 3) else "stand"
        b += (number_woman if i == 2 else number_man)(x, 1040, ss, 1 if i != 3 else -1, pz, i + 51, True)
    b += d503(1240, 1060, 1.5, -1, "stand", back=True)
    b += rect(0, 600, W, 14, "#e6eef6", 0, op(.85)) + rect(0, 614, W, 90, "#dfe9f2", 0, op(.35)) + "".join(rect(x, 600, 10, 120, "#b8c4d2") for x in range(0, W, 200))
    b += rect(0, 700, W, 200, "#6a7684", 0, op(.0))
    return b


# ---------------------------------------------------------------- 721
def dinner_hall_ranks():
    vx = 800
    b = rect(0, 0, W, 900, "#cfdbe8") + vgrad(0, 0, W, 560, "#e6eff7", "#b8c8d8")
    b += path("M0 560 L1600 560 L1600 900 L0 900 Z", "#9db2c8") + "".join(line(vx + (x - vx) * .25, 560, x, H, "#ffffff", 2, op(.4)) for x in range(-1600, 3200, 200))
    for k in range(1, 7):
        b += line(0, 560 + 340 * (k / 7) ** 2, W, 560 + 340 * (k / 7) ** 2, "#ffffff", 2, op(.35))
    b += "".join(rect(60 + k * 250, 0, 16, 560, "#9aa8b8") for k in range(7)) + rect(0, 0, W, 40, "#8e9aa8")
    # the big clock
    b += circ(800, 190, 110, "#f4f1e8") + circ(800, 190, 110, "none", 'stroke="#2a2f3a" stroke-width="10"') + "".join(line(800 + math.cos(k * .5236) * 92, 190 + math.sin(k * .5236) * 92, 800 + math.cos(k * .5236) * 104, 190 + math.sin(k * .5236) * 104, "#2a2f3a", 5) for k in range(12))
    b += line(800, 190, 800 - 3, 190 - 92, "#17121a", 7) + line(800, 190, 800 - 5, 190 - 60, "#17121a", 10) + circ(800, 190, 9, "#d84a3a")
    # rows of numbers at long tables, in fours
    b += crowd(800, 760, 6, 5, .8, False, 140, 56, .9, True, 4, .4, 800)
    # the Guardian raised on shoulders above the heads
    b += guard(1010, 480, .72, 1, "arm_up")
    # D and I-330 in front, from behind, hand in hand
    b += i330(1250, 960, 1.55, 1, "stand", back=True, unif=UNIF) + d503(1090, 940, 1.5, 1, "stand", back=True)
    return b


# ---------------------------------------------------------------- 722
def the_fall():
    cab = b7_cabin("#44505e", "#8e98a6")
    # the land rushing up
    cab += rect(0, 380, W, 320, "#3f7a40", 0, op(.55))
    cab += "".join(line(0, 470 + k * 36, W, 440 + k * 36, "#2a5a30", 4, op(.4)) for k in range(7))
    cab += wind(5, 40, "#ffffff", .5, 80, 600)
    people = second_builder(1180, 900, 1.9, -1, "arms_up") + d503(520, 950, 1.7, 1, "arm_up", lean=-28)
    return f'<g transform="translate(800 450) rotate(-9) scale(1.18) translate(-800 -450)">{cab}{people}</g>' + b7_tint("#d84a3a", .04)


# ---------------------------------------------------------------- placeholders for the Haiku pictures
def _plain():
    return rect(0, 0, W, H, "#3a5a8a")


def _h(name):
    return getattr(HM, name) if HM is not None and hasattr(HM, name) else _plain


SCENES_7 = [
    ("31", 1, "701_gazette_morning", gazette_morning),
    ("31", 14, "702_machines_without_dreams", _h("machines_without_dreams")),
    ("31", 31, "703_operation_window", operation_window),
    ("31", 36, "704_integral_dock_icy", _h("integral_dock_icy")),
    ("31", 43, "705_u_at_the_table", u_at_the_table),
    ("31", 55, "706_at_her_feet", at_her_feet),
    ("31", 66, "707_farewell_kiss", farewell_kiss),
    ("32", 1, "708_midnight_clock", _h("midnight_clock")),
    ("32", 4, "709_fuel_drawing", fuel_drawing),
    ("32", 18, "710_auditorium_chain", auditorium_chain),
    ("32", 24, "711_o_at_the_door", o_at_the_door),
    ("32", 32, "712_three_in_the_dusk", three_in_the_dusk),
    ("32", 38, "713_vestibule_shadow", vestibule_shadow),
    ("33", 1, "714_last_room", _h("last_room")),
    ("34", 1, "715_boarding_the_integral", _h("boarding_the_integral")),
    ("34", 12, "716_corridor_glimpse", corridor_glimpse),
    ("34", 15, "717_command_cabin_up", command_cabin_up),
    ("34", 18, "718_black_sunny_night", _h("black_sunny_night")),
    ("34", 32, "719_radio_room_i330", radio_room_i330),
    ("34", 46, "720_green_desert_rail", green_desert_rail),
    ("34", 55, "721_dinner_hall_ranks", dinner_hall_ranks),
    ("34", 75, "722_the_fall", the_fall),
]

PART_ART_7 = {"31": "701_gazette_morning", "32": "712_three_in_the_dusk", "33": "714_last_room", "34": "718_black_sunny_night"}

FIGURES_7 = [
    {"part": "31", "after": 34, "art": "703_operation_window", "caption": "Foreheads pressed to the glass: the Operation, seen from the street", "caption_ru": "Лбы у стекла: Операция, увиденная с улицы"},
    {"part": "31", "after": 58, "art": "706_at_her_feet", "caption": "On the floor beside her chair, to look into her eyes", "caption_ru": "На полу у её кресла, чтобы смотреть ей в глаза"},
    {"part": "32", "after": 28, "art": "711_o_at_the_door", "caption": "O in the doorway, in the wind", "caption_ru": "О у двери, на ветру"},
    {"part": "34", "after": 20, "art": "718_black_sunny_night", "caption": "The black, starry, sunny night beyond the atmosphere", "caption_ru": "Чёрная, звёздная, солнечная ночь за пределами атмосферы"},
    {"part": "34", "after": 62, "art": "721_dinner_hall_ranks", "caption": "The bell for dinner: the clock is about to strike twelve", "caption_ru": "Звонок к обеду: часы сейчас пробьют двенадцать"},
]
