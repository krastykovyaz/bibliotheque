"""Pictures for chapters V-VIII and the two covers."""
from kit import *
import math
from art_a import window_bars, window_frame, head_on_pillow, lantern

YEGOR = "#cfa95c"      # the bell-ringer is fair-haired


# ================================ chapter V
def old_estate():
    b = sky("#9ac4e8", "#f0e0c0") + beech(120, 660, 600, "#24442e") + beech(1500, 660, 640, "#24442e") + beech(380, 600, 420, "#2f5a3a")
    b += manor(800, 660, 1.2, wall="#d8cfb4", roof="#9a8448") + rect(0, 660, 1600, 240, "#8a9a58") + grass(70, 690, 890, 100, "#a0b064")
    return b + stable(1340, 720, .8, False) + iokhim(1340, 790, 1.4) + maxim(420, 860, 1.8)


def britzka():
    b = sky("#8ac4ee", "#f8ecc8") + sun(150, 130) + manor(1250, 560, .75) + rect(0, 560, 1600, 340, "#c2a874") + grass(71, 580, 890, 60, "#9a9a54") + birch(1500, 600, 380)
    b += horse(720, 760, 1.5, "#4a3024") + horse(660, 790, 1.55, "#6a4a30") + carriage(400, 780, 1.6)
    b += man(330, 640, 1.2, coat="#f4f0e4", hair=HAIR_P, cap="flat") + man(430, 650, 1.2, coat="#f4f0e4", hair=BROWN, cap="flat")
    b += man(990, 870, 2.2, coat="#6a2a2a", legs="#2e3a6a", hair=GREY, mous=WHITE, cap="lamb", arms="out") + maxim(1260, 870, 2.1, flip=True)
    return b


def evening_garden():
    b = sky("#3a3a78", "#e89868", mid="#a8708a") + beech(80, 700, 620, "#1c2e34", "#1c2224") + beech(1540, 700, 560, "#1c2e34", "#1c2224")
    b += manor(1120, 640, .95, lit=(0, 1, 3, 4, 5)) + rect(0, 640, 1600, 260, "#33482e") + grass(72, 660, 890, 90, "#4a6038")
    b += f'<g transform="translate(560 820) rotate(-80)">' + man(0, 0, 1.8, coat="#f4f0e4", hair=BROWN, cap="lamb") + "</g>"
    b += rect(620, 770, 520, 40, "#6a5a44") + man(660, 820, 1.4, coat="#4a5a7a", hair=BROWN) + eve(830, 840, 1.9, sit=True, arms="forward", seat=None) + ell(930, 695, 46, 46, WHITE) + man(1060, 820, 1.5, coat="#2e3a2e", hair=HAIR_P, cap="flat")
    b += rect(1260, 520, 190, 240, "#2a2028") + rect(1274, 534, 162, 200, GOLD, .85) + pyotr(1355, 760, 1.35) + rect(1250, 740, 210, 24, DWOOD)
    return b


def pyotr_portrait():
    b = sky("#33336a", "#c87a70") + stars(73, 20, 220) + beech(200, 900, 800, "#16262e", "#16222a") + beech(1450, 900, 700, "#16262e", "#16222a")
    return b + glow(800, 420, 520, .28, "#ffd8b0") + face(800, 420, 2.0, HAIR_P, "wide", "short", "#33405a", mouth="sad")


def beech_alley():
    b = sky("#b8dcee", "#e8f0d0")
    for k, (x, h) in enumerate(((620, 300), (980, 300), (500, 460), (1100, 460), (320, 660), (1280, 660), (90, 900), (1510, 900))):
        b += beech(x, 560 + k * 32, h, ["#6a9a6a", "#6a9a6a", "#4a8252", "#4a8252", "#356a42", "#356a42", "#24502f", "#24502f"][k])
    b += path("M560 900 L780 560 L820 560 L1040 900 Z", "#cdb688") + flowers(74, 760, 880, 36, ("#b49ad8", "#d8c4f0", "#fff"), 100, 520)
    b += pyotr(800, 840, 2.2) + rect(1190, 300, 240, 300, DWOOD) + rect(1206, 316, 208, 268, "#fff1c4") + anna(1270, 584, 1.2) + eve(1360, 584, 1.15)
    return b


def smoke_room():
    b = room("#7a6a5a", "#4a3428") + window(120, 90, 280, 380, "#cfe4f0", curtain="#6a3a32") + bookcase(1260, 130, 280, 540, 75)
    b += table(660, 960, 660, cloth="#d8ceb4") + maxim(1060, 880, 2.8, sit=True, flip=True) + eve(520, 880, 2.7)
    b += "".join(ell(x, y, rx, ry, "#e4e4ec", .3) for x, y, rx, ry in ((900, 280, 240, 60), (1060, 200, 200, 52), (760, 360, 200, 40), (1000, 120, 260, 40)))
    return b


def night_bench():
    b = sky("#080e2a", "#223058") + stars(76, 80, 340) + moon(800, 140, 40)
    for x, h in ((100, 800), (380, 560), (1220, 560), (1500, 800)):
        b += beech(x, 840, h, "#0f2426", "#101c20")
    b += rect(0, 780, 1600, 120, "#16242a") + path("M560 900 L760 640 L840 640 L1040 900 Z", "#2e3a48") + rect(520, 740, 560, 30, "#4a3a34") + rect(540, 770, 20, 90, "#2a2028") + rect(1040, 770, 20, 90, "#2a2028")
    b += anna(700, 860, 2.2, sit=True, arms="forward", seat=None) + maxim(940, 866, 2.3, sit=True, flip=True, pipe=False) + eve(230, 870, 2.0)
    return b


def _mill_night():
    b = sky("#070d28", "#26386a") + stars(77, 90, 360) + moon(220, 150, 50) + beech(1520, 700, 640, "#0c1e24", "#0c181c") + beech(80, 640, 400, "#10262c", "#10181c")
    b += mill(1000, 700, 1.35) .replace("#8a7058", "#3a3448").replace("#6a5a40", "#262032")
    b += water(700, "#1c2c4c", "#9ab4e0", 78) + "".join(line(x, 640, x - 6, 720, "#b8ccf0", 5, .7) for x in (1190, 1216, 1244, 1272))
    return b


def old_mill():
    b = _mill_night() + path("M0 900 L0 740 Q300 720 640 760 L700 900 Z", "#18262a") + grass(79, 760, 890, 60, "#2a4038")
    return b + pyotr(360, 840, 2.1)


def mill_hands():
    b = _mill_night() + path("M0 900 L0 730 Q400 700 900 760 L1000 900 Z", "#18262a") + rect(560, 740, 420, 36, "#4a3a34")
    b += glow(520, 500, 360, .22, "#dfe8ff") + pyotr(380, 850, 2.4, arms="forward") + eve(610, 850, 2.3, arms="face", flip=True, eyes="closed")
    b += "".join(circ(x, y, 6, "#bfe4f6") for x, y in ((592, 452), (634, 462), (636, 486)))
    return b


def embrace():
    b = sky("#0a1230", "#33487a") + stars(80, 110, 460) + moon(1300, 190, 64) + beech(100, 900, 760, "#0e2228", "#0e181c") + willow(1520, 900, 660) + water(760, "#1c2c4c", "#9ab4e0", 81)
    b += face(900, 520, 1.55, HAIR_E, "closed", "braid", "#4a74a4", SKIN, mouth="smile", turn=-16) + face(640, 430, 1.65, HAIR_P, "blind", "short", "#33405a", turn=12)
    b += notes(82, 120, 100, 300, 200, 5)
    return b


def bandurist():
    r = R(83)
    b = sky("#e8b868", "#f4e0b0") + church(1340, 520, 1.0) + thatch_house(220, 540, 1.2) + willow(480, 560, 420) + rect(0, 560, 1600, 340, "#b89a68")
    for x in (200, 380, 1180, 1360):
        b += woman(x, 760, 1.6, dress=r.choice(("#8a3a4a", "#3a5a7a", "#4a6a3a")), scarf="#e8d070")
    for x in (100, 520, 1060, 1480):
        b += man(x, 790, 1.65, coat=r.choice(("#e8e0cc", "#6a5a48")), cap="lamb", mous=BROWN)
    b += pyotr(790, 860, 2.5, sit=True, arms="hold", coat="#e8e0cc") + bandura(840, 640, 1.25) + notes(84, 640, 180, 380, 200, 10, "#7a3a2a")
    return b


def bandura(x, y, s=1.0):
    return (f'<g transform="translate({x} {y}) scale({s}) rotate(28)">' + rect(-14, -170, 28, 150, "#7a4a22", rx=10) + ell(0, 30, 78, 92, "#a86a30") + circ(0, 20, 20, DWOOD)
            + "".join(line(k, -150, k * 3, 100, PAPER, 2) for k in range(-9, 10, 3)) + "</g>")


def lamp_room():
    b = room("#4a2e3e", "#33221e") + rect(90, 90, 300, 600, "#101a3a") + stars(85, 14, 400, 370) + window_frame(90, 90, 300, 600)
    b += eve(260, 690, 2.0) + pyotr(150, 700, 2.0) + table(700, 1220, 650, cloth="#a8322a") + lamp(960, 650, "#3f7a52", 520)
    b += anna(640, 880, 2.4, sit=True, flip=True) + maxim(1330, 880, 2.5, sit=True, flip=True) + man(1130, 650, 1.4, coat="#6a2a2a", hair=GREY, mous=WHITE)
    b += rect(1440, 560, 120, 300, "#6a2e2a", rx=30) + man(1500, 880, 2.0, coat="#3a3a4a", hair=GREY, eyes="closed")
    return b


def piano_lamp():
    b = room("#33263e", "#241818") + window(70, 80, 300, 440, "#0e1634", curtain="#4a2838") + "".join(ell(x, y, 40, 22, "#4a7a3a", .8, a) for x, y, a in ((100, 140, 30), (150, 120, -20), (340, 180, 50), (310, 140, 0)))
    b += piano(780, 790, 1.55) + lamp(1040, 258, "#c8803a", 420) + pyotr(760, 890, 2.5, sit=True, arms="forward") + eve(1300, 870, 2.0) + notes(86, 500, 40, 460, 190, 9)
    return b


def fingers_music():
    b = rect(0, 0, 1600, 900, "#6a4630") + "".join(line(0, y, 1600, y + 24, "#5a3a26", 4) for y in range(40, 900, 90))
    b += rect(260, 90, 1080, 720, PAPER, rx=14, extra='transform="rotate(-3 800 450)"')
    r = R(87)
    for row in range(7):
        y = 190 + row * 86
        b += "".join(circ(340 + k * 34, y - k * 1.6 + r.choice((-10, 0, 10)), 7, "#c9bc98") + circ(338 + k * 34, y - k * 1.6 - 3, 4, WHITE) for k in range(28) if r.random() < .8)
    return b + hand(620, 560, 1.5, 14) + hand(1100, 520, 1.5, -20) + glow(800, 300, 600, .25)


def table_debate():
    b = room("#5a3a34", "#3a281e") + window(660, 80, 280, 360, "#101a3a", curtain="#6a2a2a") + table(440, 1160, 640, cloth="#d8ceb4") + lamp(800, 640, "#3f7a52", 480)
    b += man(330, 880, 2.8, coat="#6a2a2a", legs="#2e3a6a", hair=GREY, mous=WHITE, arms="reach") + maxim(1240, 880, 2.8, sit=True, flip=True) + eve(1490, 860, 1.8)
    b += "".join(ell(x, y, rx, 36, "#e4e4ec", .28) for x, y, rx in ((1120, 260, 200), (1260, 180, 170)))
    return b


def music_vision():
    r = R(88)
    b = sky("#0a0e2a", "#3a2a5a") + stars(89, 80, 400)
    for k, c in enumerate(("#1c3a5a", "#24507a", "#2e6a92", "#4a8aaa")):
        y = 380 + k * 70
        b += path(f"M0 {y} " + " ".join(f"Q{x+100} {y + r.randint(-130, 70)} {x+200} {y + r.randint(-30, 30)}" for x in range(0, 1600, 200)) + " L1600 900 L0 900 Z", c, o=.85)
    b += "".join(pine(r.randint(40, 1560), r.randint(430, 520), r.randint(150, 250), "#10202e") for _ in range(10)) + leaves(90, 30, ("#d8a038", "#c8722e"))
    b += "".join(path(f"M800 700 q{r.randint(-500,500)} {r.randint(-300,-60)} {r.randint(-700,700)} {r.randint(-650,-350)}", stroke=GOLD, sw=4, o=.55) for _ in range(12))
    b += piano(800, 960, 1.3) + pyotr(800, 990, 2.0, sit=True, arms="forward", seat=None) + notes(91, 200, 80, 1200, 380, 26)
    return b


def hand_on_keys():
    b = rect(0, 0, 1600, 900, "#241a2e") + glow(900, 200, 800, .45) + keys(520, 300)
    return b + hand(660, 560, 1.7, 8) + hand(840, 540, 1.35, -52, SKIN, "#6a94c4") + notes(92, 200, 80, 1200, 260, 12)


# ================================ chapter VI
def morning_bed():
    b = room("#c8a890", "#8a6a4a") + rect(880, 70, 540, 500, "#fff0c8") + sun(1220, 220, 64) + beech(1000, 570, 360, "#5a8a4a") + willow(1330, 570, 300) + rect(880, 520, 540, 50, "#8ab04a")
    b += flowers(93, 540, 560, 20, x0=900, x1=1400) + window_bars(880, 70, 540, 500) + path("M890 100 L200 760 L620 860 Z", PALE, o=.3)
    b += bed(130, 740, 640, "#7a9ac0") + head_on_pillow(240, 606, HAIR_P, "open") + notes(94, 880, 120, 400, 240, 6, "#b07a2a")
    return b


def mill_morning():
    b = sky("#8ac8f0", "#f8f4d8") + sun(240, 160) + beech(1520, 700, 600, "#356a42") + mill(1000, 700, 1.35) + water(700, "#5a92b0", WHITE, 95)
    b += "".join(line(x, 640, x - 6, 720, WHITE, 5, .85) for x in (1190, 1216, 1244, 1272)) + path("M0 900 L0 730 Q300 700 660 760 L720 900 Z", "#7aa648")
    b += crown(130, 700, 150, 90, "#3a7a3a") + "".join(circ(40 + (k * 37) % 200, 640 + (k * 53) % 90, 8, WHITE) for k in range(40)) + grass(96, 750, 890, 70)
    return b + pyotr(430, 840, 2.1) + birch(300, 720, 420)


def autumn_steppe():
    b = sky("#8ab8e0", "#f4e0b0") + sun(1300, 180, 64, "#fff0c0") + hills(520, "#a8905a", 18, 20)
    b += "".join(path(f"M{x} 520 Q{x+60} {y} {x+120} 520 Z", "#7a6a3a") for x, y in ((120, 430), (1040, 450), (1380, 470)))
    b += hills(580, "#c8a45a", 24, 21) + "".join(line(x, y, x + 4, y - 18, "#a8843a", 4) for x in range(10, 1600, 34) for y in range(630, 900, 52))
    b += "".join(path(f"M{x} {y} q90 {d} 200 -10", stroke=WHITE, sw=2, o=.8) for x, y, d in ((200, 300, 40), (700, 360, -30), (1100, 330, 36), (500, 450, 24)))
    b += horse(1030, 760, 1.4, "#4a3024") + horse(960, 790, 1.45, "#8a5a36") + carriage(680, 780, 1.55) + woman(600, 644, 1.1, dress="#5a3a66") + eve(700, 650, 1.1) + maxim(780, 660, .95)
    return b


def riders():
    b = sky("#8ab4dc", "#f0dcb0") + hills(560, "#a8905a", 20, 22) + church(1180, 540, 1.2, "#d8ceb8", "#6a8a7a") + belltower(1420, 540, .7) + rect(900, 480, 700, 80, "#c8bc9c") + "".join(rect(x, 462, 30, 24, "#c8bc9c") for x in range(900, 1600, 70))
    b += hills(640, "#c8a45a", 20, 23) + path("M0 900 Q500 820 1000 560 L1060 560 Q720 820 500 900 Z", "#d8bc88")
    b += horse(560, 800, 1.7, "#6a4630") + pyotr(550, 690, 1.2, sit=True, arms="forward", seat=None) + horse(220, 840, 1.6, "#3a2a24") + man(212, 740, 1.1, coat="#f4f0e4", cap="flat", arms="forward")
    b += "".join(ell(x, y, 90, 26, "#e8d4a8", .6) for x, y in ((100, 840), (440, 830), (800, 820))) + carriage(1000, 840, 1.2) + leaves(97, 16)
    return b


def wattle_fence():
    b = sky("#a8cce8", "#f8e8c0") + thatch_house(1120, 600, 1.7) + beech(1500, 640, 460, "#a8863a") + beech(780, 600, 320, "#8a9a3a")
    b += "".join(circ(780 + (k * 67) % 150 - 70, 360 + (k * 41) % 90, 9, "#c4432e") for k in range(14)) + rect(0, 600, 1600, 300, "#a8a050")
    b += line(960, 640, 920, 260, DWOOD, 14) + line(840, 200, 1060, 360, DWOOD, 9) + rect(920, 600, 90, 60, "#6a4a30") + stork(1180, 205, .8)
    b += "".join(line(x, 700, x, 860, "#5a3e28", 12) for x in range(560, 1640, 90)) + "".join(path(f"M540 {y} " + "q45 -22 90 0 t90 0 " * 6, stroke="#8a6038", sw=11) for y in (730, 765, 800, 835))
    return b + horse(300, 840, 1.7, "#6a4630") + pyotr(292, 730, 1.25, sit=True, arms="face", seat=None) + rings(310, 450, 3, 50) + leaves(98, 20)


def old_grave():
    r = R(99)
    b = sky("#9ab8d0", "#e8d8b8") + rect(0, 440, 1600, 460, "#8a8a4a") + belltower(1420, 470, .7) + beech(110, 520, 360, "#a8863a")
    b += path("M520 760 L580 640 L1060 650 L1120 770 L1080 800 L560 800 Z", "#8a877e") + path("M580 640 L1060 650 L1120 770 L520 760 Z", "#a8a498")
    b += line(820, 670, 820, 748, "#6a665e", 12) + line(780, 692, 862, 694, "#6a665e", 12) + "".join(line(610 + k * 8, 690 + k * 20, 740, 692 + k * 20, "#7a766c", 5) + line(900, 694 + k * 20, 1030 + k * 8, 696 + k * 20, "#7a766c", 5) for k in range(3))
    for x, y in ((440, 760), (500, 840), (1170, 780), (1230, 700), (460, 660), (1110, 860)):
        b += line(x, y, x + 6, y - 90, "#5a7a3a", 6) + circ(x + 6, y - 96, 18, "#c4508a") + ell(x - 20, y - 6, 44, 16, "#5a7a3a", 1, -14)
    b += pyotr(330, 860, 2.0) + eve(180, 860, 1.8) + maxim(1360, 870, 2.0, flip=True) + man(1500, 840, 1.7, coat="#e8e0cc", cap="straw", mous=GREY)
    return b + anna(760, 620, 1.35) + man(900, 628, 1.4, coat="#f4f0e4", hair=BROWN) + leaves(100, 14)


def reading_stone():
    b = sky("#c89868", "#6a5048") + glow(700, 200, 700, .35)
    b += path("M0 900 L120 520 L1500 480 L1600 900 Z", "#9a968a") + path("M120 520 L1500 480 L1480 450 L150 490 Z", "#b8b4a6")
    b += "".join(path(f"M{x} {y} q14 -20 28 0 m10 -18 l0 36 m12 -34 q20 8 0 18 q22 8 0 16", stroke="#5a564c", sw=7) for x in range(230, 1400, 100) for y in (640, 740, 830))
    b += face(1060, 250, 1.35, HAIR_P, "blind", "short", "#33405a", turn=-10) + hand(720, 660, 1.3, -14)
    return b + "".join(line(x, 520, x + 8, 430, "#5a7a3a", 7) + circ(x + 8, 424, 20, "#c4508a") for x in (150, 240, 1470))


def monastery_gate():
    b = sky("#a878a0", "#f8c880") + sun(180, 380, 70, "#ffd890") + belltower(800, 620, 1.05) + church(1180, 620, 1.3, "#d8ceb8", "#5a7a6a")
    b += rect(0, 500, 560, 200, "#c8bc9c") + rect(1040, 540, 560, 160, "#c8bc9c") + "".join(rect(x, 480, 34, 26, "#c8bc9c") for x in range(0, 560, 80)) + rect(280, 560, 150, 140, "#4a3428") + path("M280 560 Q355 470 430 560 Z", "#4a3428")
    b += rect(0, 700, 1600, 200, "#c2a068") + carriage(300, 850, 1.4) + maxim(300, 760, 1.0, sit=True) + horse(760, 850, 1.6, "#6a4630") + man(750, 748, 1.15, coat="#f4f0e4", hair=BROWN, cap="flat", arms="forward")
    return b + pyotr(1050, 860, 1.9) + eve(1180, 860, 1.7) + leaves(101, 16)


def novice():
    b = sky("#8a6898", "#f8b870") + sun(1360, 480, 70, "#ffd890") + rect(380, 0, 640, 760, "#d8cdb4") + "".join(line(380, y, 1020, y, "#b8ac94", 4) for y in range(70, 760, 70))
    b += path("M560 760 L560 360 Q700 220 840 360 L840 760 Z", "#4a3428") + "".join(line(x, 330, x, 760, "#2e2018", 5) for x in (630, 700, 770)) + rect(656, 520, 96, 84, "#2a2228", rx=8) + path("M676 520 q0 -44 28 -44 q28 0 28 44", stroke="#2a2228", sw=14)
    b += rect(0, 760, 1600, 140, "#a8906a") + man(900, 870, 2.7, coat="#1c1822", legs="#1c1822", hair=YEGOR, eyes="closed", cap="pointed", arms="left", skin="#e8d0bc", flip=False)
    for x, c, a in ((180, "#c8503a", "up"), (320, "#5a7a9a", "out"), (1260, "#e8d070", "reach"), (1430, "#6a8a4a", "up")):
        b += man(x, 860, 1.35, coat=c, hair=BROWN, arms=a)
    return b


def dark_stair():
    b = rect(0, 0, 1600, 900, "#171220")
    for k in range(9):
        b += rect(k * 130 - 40, 880 - k * 90, 700, 40, "#3a3242") + rect(k * 130 - 40, 920 - k * 90, 700, 50, "#241e2e")
    b += rect(1300, 80, 60, 170, "#fff0c0") + path("M1300 90 L1360 90 L760 900 L400 900 Z", "#fff0c0", o=.17) + glow(700, 520, 460, .25)
    b += man(660, 700, 2.4, coat="#1c1822", legs="#1c1822", hair=YEGOR, eyes="closed", cap="pointed", arms="face", skin="#e8d0bc") + rect(590, 322, 140, 66, "#8ab08a", rx=6, extra='transform="rotate(-12 660 355)"')
    return b + anna(1010, 610, 2.2, arms="face", shawl="#c9c0b0") + pyotr(220, 880, 2.1)


def wall_verse():
    b = rect(0, 0, 1600, 900, "#2e2830") + "".join(rect(x + (y // 90 % 2) * 80, y, 156, 86, "#4a424c", rx=6) for x in range(-80, 1600, 160) for y in range(0, 900, 90))
    b += "".join(path(f"M{x} {y} q14 -22 24 0 m8 -20 l0 36 m12 -34 q18 8 0 18 q20 8 0 16", stroke="#b8aca8", sw=6) for x in range(420, 1060, 92) for y in (230, 330, 430, 530))
    b += glow(700, 380, 480, .25) + hand(660, 640, 1.2, 12) + face(1330, 480, 1.45, YEGOR, "closed", "short", "#1c1822", "#e8d0bc", mouth="sad")
    return b + path("M1180 330 Q1300 20 1350 10 Q1440 100 1490 330 Q1330 240 1180 330 Z", "#17141c")


def _arch_view(cloud=True):
    b = sky("#4a5a98", "#f8c070", mid="#c8909a") + sun(240, 470, 66, "#ffd890")
    if cloud:
        b += "".join(ell(x, y, rx, ry, "#3a3450", .95) for x, y, rx, ry in ((1350, 220, 220, 100), (1480, 300, 180, 90), (1250, 300, 140, 60)))
    b += hills(560, "#5a6a80", 24, 24) + hills(620, "#7a7a4a", 20, 25)
    b += "".join(thatch_house(x, y, s) for x, y, s in ((460, 640, .35), (560, 660, .3), (1040, 630, .35), (1240, 660, .3))) + path("M0 760 Q500 650 800 700 T1600 640", stroke="#8aa4c0", sw=16)
    return b + belltower(1130, 640, .25)


def belfry_view():
    b = _arch_view()
    b += rect(0, 0, 150, 900, "#3a3036") + rect(1450, 0, 150, 900, "#3a3036") + path("M0 0 L1600 0 L1600 170 Q800 -60 0 170 Z", "#3a3036") + rect(0, 780, 1600, 120, "#3a3036") + rect(150, 760, 1300, 26, DWOOD)
    return b + bell(560, 150, 1.2) + bell(1010, 120, .85) + eve(330, 890, 1.7) + anna(1300, 890, 1.7)


def bell(x, y, s=1.0):
    return (f'<g transform="translate({x} {y}) scale({s})">' + line(0, -120, 0, 0, DWOOD, 10) + path("M-70 110 Q-56 80 -52 30 Q-44 -8 0 -10 Q44 -8 52 30 Q56 80 70 110 Z", "#a87c34")
            + rect(-76, 104, 152, 18, "#c89a48", rx=8) + circ(0, 132, 14, "#6a4a20") + path("M-34 28 Q-40 60 -42 92", stroke="#d8b060", sw=8) + "</g>")


def two_blind():
    b = _arch_view()
    for x in (0, 740, 1480):
        b += rect(x, 0, 120, 900, "#33282e")
    b += path("M120 0 L740 0 L740 170 Q430 -40 120 170 Z", "#33282e") + path("M860 0 L1480 0 L1480 170 Q1170 -40 860 170 Z", "#33282e") + rect(0, 790, 1600, 110, "#33282e")
    b += bell(300, 120, .75) + bell(1310, 120, .75) + line(230, 280, 250, 790, "#8a7a5a", 6) + line(1380, 280, 1370, 790, "#8a7a5a", 6)
    b += glow(560, 450, 300, .3) + glow(1040, 450, 300, .3)
    b += man(520, 870, 2.7, coat="#1c1822", legs="#1c1822", hair=YEGOR, eyes="closed", cap="pointed", arms="left", skin="#e8d0bc") + pyotr(1080, 870, 2.7, arms="left")
    return b


def small_bells():
    b = _arch_view(False) + rect(0, 0, 220, 900, "#33282e") + rect(1380, 0, 220, 900, "#33282e") + rect(0, 0, 1600, 70, "#33282e") + rect(0, 800, 1600, 100, "#33282e")
    b += bell(760, 190, 1.25) + bell(1060, 190, 1.05) + line(760, 350, 640, 520, "#c9b48a", 7) + line(1060, 330, 680, 520, "#c9b48a", 7)
    return b + man(520, 880, 2.8, coat="#1c1822", legs="#1c1822", hair=YEGOR, eyes="closed", cap="pointed", arms="forward", skin="#e8d0bc") + notes(102, 700, 80, 500, 120, 8)


def roman():
    b = sky("#8a6898", "#f8b870") + belltower(420, 780, 1.4) + rect(0, 760, 1600, 140, "#a8906a")
    b += man(880, 870, 2.9, coat="#2a2632", legs="#2a2632", hair="#8a5a30", eyes="closed", cap="pointed", arms="out", skin="#e0b898")
    b += "".join(circ(x, y, 5, "#a87058") for x, y in ((860, 352), (905, 366), (872, 380), (890, 338), (854, 372)))
    b += man(1250, 870, 2.4, coat="#1c1822", legs="#1c1822", hair=YEGOR, eyes="closed", arms="up", skin="#e8d0bc")
    for x, c, a in ((1420, "#c8503a", "up"), (1520, "#5a7a9a", "reach"), (640, "#e8d070", "out")):
        b += man(x, 880, 1.2, coat=c, hair=BROWN, arms=a)
    return b


def ride_home():
    b = sky("#1c2a60", "#c8707a", mid="#6a5088") + stars(103, 40, 260) + belltower(180, 590, .55) + hills(580, "#2e3450", 24, 26) + hills(660, "#33402e", 24, 27)
    b += path("M0 700 Q600 660 1600 860 L1600 900 L900 900 Q500 760 0 760 Z", "#6a5a50") + horse(1180, 800, 1.45, "#241a1c") + horse(1110, 826, 1.5, "#3a2a24") + carriage(830, 818, 1.6)
    b += anna(740, 672, 1.1) + eve(840, 676, 1.1) + maxim(940, 690, 1.0, sit=True, pipe=False) + pyotr(520, 850, 1.2) + moon(1380, 160, 36)
    return b


def family_evening():
    b = room("#4a3040", "#33221e") + window(90, 80, 260, 360, "#0e1634", curtain="#4a2838") + piano(520, 760, 1.2) + table(880, 1240, 650, cloth="#a8322a") + candle(1060, 650, 120, 420)
    b += pyotr(510, 880, 2.2, sit=True, arms="forward") + anna(870, 880, 2.2, sit=True, arms="face") + eve(1260, 880, 2.2, sit=True, arms="forward", flip=True) + maxim(1460, 880, 2.2, flip=True)
    return b + rings(520, 440, 3, 100, "#c8b0e0", .5)


def maxim_comfort():
    b = room("#7a5a50", "#4a3428") + window(940, 70, 440, 480, "#f0c890", curtain="#6a3a32") + rect(920, 548, 480, 26, DWOOD)
    b += maxim(660, 890, 3.0, sit=True, pipe=False) + eve(900, 890, 2.5, sit=True, flip=True, arms="lap", seat=None) + path("M690 560 Q760 500 868 462", stroke="#4a4438", sw=34) + circ(870, 462, 22, SKIN)
    b += path("M1100 536 l90 -6", stroke=DWOOD, sw=10) + rect(1180, 500, 30, 40, DWOOD) + smoke(1196, 496, 1.3, .6)
    return b


def snow_estate():
    b = sky("#8a98b8", "#d8dcea") + beech(150, 660, 520, "#e8ecf6", "#5a5058") + beech(1470, 660, 560, "#e8ecf6", "#5a5058") + manor(800, 660, 1.1, lit=(1, 3, 4), roof="#e4e8f4")
    b += rect(0, 660, 1600, 240, "#e8ecf6") + path("M0 700 Q500 640 900 720 T1600 700 L1600 900 L0 900 Z", "#dfe4f2") + smoke(547, 300, 1.2, .8) + smoke(1075, 300, 1.2, .8) + glow(800, 560, 200, .3)
    return b + pine(330, 700, 260, "#3a5a52") + pine(1260, 710, 300, "#3a5a52") + snow(104, 150)


def winter_mill():
    b = sky("#8a90a8", "#c8ccd8") + beech(1500, 700, 560, "#dfe4f0", "#4a4450") + mill(1000, 700, 1.3, True) + path("M752 400 L974 206 L1210 400 Z", "#e8ecf6")
    b += water(700, "#26303e", "#6a7a92", 105) + path("M0 900 L0 640 Q400 620 720 720 L820 900 Z", "#e4e8f4") + path("M1300 900 Q1360 740 1600 720 L1600 900 Z", "#e4e8f4")
    b += "".join(ell(x, y, 22, 9, "#b8c0d8") for x, y in ((90, 860), (160, 836), (230, 820), (300, 796), (370, 786)))
    return b + pyotr(460, 800, 2.1, coat="#3a3a4a") + rect(432, 760, 24, 46, INK) + rect(468, 760, 24, 46, INK) + snow(106, 60, .7)


def sunbeam():
    b = room("#4a5070", "#33282e") + window(1180, 60, 300, 420, "#e8eefc", curtain="#4a3050") + path("M1190 120 L1480 260 L420 640 L330 560 Z", "#ffe9a8", o=.4)
    b += bed(130, 700, 720, "#5a4a6a") + head_on_pillow(250, 566, HAIR_P, "closed") + glow(300, 560, 160, .55) + anna(1000, 880, 2.6, arms="face", shawl="#c9c0b0", flip=True)
    return b


def moon_yard():
    b = sky("#060c2a", "#2c4070") + stars(107, 110, 460) + moon(1180, 200, 90) + manor(380, 700, .85, lit=(4,), roof="#9aa8cc", wall="#8a90b0") + rect(0, 700, 1600, 200, "#a8b4d8")
    b += path("M0 750 Q500 700 900 770 T1600 740 L1600 900 L0 900 Z", "#9aa6cc") + beech(1520, 720, 460, "#3a4464", "#202438")
    b += path("M1180 280 L760 860 L1000 860 Z", "#fff4d8", o=.14) + pyotr(860, 860, 2.4, arms="out", coat="#242c44")
    return b + snow(108, 50, .6)


def colour_talk():
    b = room("#5a3a30", "#3a2418") + rect(1080, 230, 400, 460, "#d9cfb8") + rect(1060, 200, 440, 40, "#b8ac94") + path("M1180 690 L1180 440 Q1280 360 1380 440 L1380 690 Z", "#1a1210")
    b += glow(1280, 580, 520, .6, "#ff9a40") + path("M1200 690 q30 -170 80 -90 q20 -110 70 -10 q30 40 20 100 Z", "#f08030") + path("M1240 690 q20 -90 44 -44 q24 -50 40 44 Z", GOLD)
    b += pyotr(420, 880, 2.7, sit=True) + maxim(840, 880, 2.7, sit=True, flip=True) + window(120, 90, 220, 320, "#8a98c0")
    return b + "".join(circ(x, y, 26, c, .85) for x, y, c in ((560, 140, "#c4432e"), (660, 200, "#e8a030"), (760, 130, "#f4d27a"), (860, 210, "#5a9a4a"), (960, 140, "#4a8ac4"))) + rings(760, 170, 3, 90, "#fff", .3)


def piano_peal():
    b = room("#6a4a5a", "#4a3028") + window(80, 80, 280, 380, "#cfd8ec", curtain="#7a3a3a") + "".join(circ(100 + (k * 67) % 250, 100 + (k * 91) % 330, 4, "#fff") for k in range(30))
    b += piano(640, 780, 1.4) + pyotr(620, 890, 2.3, sit=True, arms="forward") + bell(420, 90, .6) + bell(640, 60, .8) + bell(880, 90, .6) + notes(109, 400, 190, 560, 110, 10)
    return b + table(1060, 1500, 650, cloth="#a8322a") + maxim(1180, 880, 2.3, sit=True, flip=True) + eve(1420, 860, 2.0)


def late_autumn():
    r = R(110)
    b = sky("#7a8094", "#c8c0b8") + rect(0, 640, 1600, 260, "#2e2420") + "".join(line(x, 640, x - 60, 900, "#4a3a30", 9) for x in range(60, 1700, 110))
    for x, h in ((300, 560), (1240, 520)):
        b += line(x, 660, x, 660 - h, "#3a2e2c", 28)
        b += "".join(line(x, 660 - h * k, x + sg * h * .3, 660 - h * (k + .22), "#3a2e2c", 11) for k, sg in ((.45, -1), (.6, 1), (.75, -1), (.85, 1)))
        b += "".join(circ(x + r.randint(-150, 150), 660 - r.randint(int(h * .5), int(h * 1.05)), 11, "#a82a22") for _ in range(9))
        b += "".join(circ(x + r.randint(-220, 220), r.randint(680, 860), 13, "#b0302a") for _ in range(16))
    return b + leaves(111, 24, ("#8a4a2a", "#a86a2e")) + snow(112, 90)


def outburst():
    b = room("#4a3444", "#33221e") + window(620, 60, 380, 440, "#7a88a8", curtain="#4a2838") + "".join(line(640 + (k * 47) % 340, 70 + (k * 83) % 380, 626 + (k * 47) % 340, 100 + (k * 83) % 380, "#fff", 4, .85) for k in range(60))
    b += window_bars(620, 60, 380, 440) + candle(1440, 600, 100, 380) + table(1370, 1520, 600)
    return b + pyotr(520, 880, 3.0, arms="up") + eve(900, 880, 2.6, arms="face") + maxim(1220, 880, 2.8, flip=True, pipe=False)


def pilgrim_church():
    r = R(113)
    b = sky("#a8c4dc", "#e8e4d4") + church(800, 560, 1.9) + belltower(1240, 560, .95) + "".join(birch(x, 580, h, "#a8c868") for x, h in ((130, 380), (280, 300), (1450, 360)))
    b += rect(0, 560, 1600, 340, "#b8a482") + carriage(220, 740, 1.1) + carriage(1360, 730, 1.0)
    for row, (y, s) in enumerate(((690, 1.0), (770, 1.2), (870, 1.45))):
        for x in range(380 - row * 130, 1260 + row * 130, int(110 * s)):
            b += (woman(x, y + r.randint(-12, 12), s, dress=r.choice(("#8a3a4a", "#3a5a7a", "#4a6a3a", "#6a4a6a")), scarf=r.choice(("#e8d070", "#d86a4a", "#f4f0e8"))) if r.random() < .5
                  else man(x, y + r.randint(-12, 12), s, coat=r.choice(("#4a4a5a", "#6a5a48", "#e8e0cc")), cap=r.choice(("flat", "lamb", None))))
    return b


def _pillar():
    b = sky("#8a94a8", "#d8ccb4") + church(1360, 520, 1.1) + rect(0, 520, 1600, 380, "#b09c7a")
    b += rect(380, 120, 110, 640, "#c8bca4") + rect(360, 740, 150, 40, "#a89c84") + rect(358, 110, 154, 30, "#a89c84") + icon(393, 170, 84, 112) + lantern(435, 340).replace(f'<path d="M435 0', "<path d=\"M435 330")
    return b + "".join(path(f"M{x} {y} q120 -30 240 0", stroke="#e8dcc0", sw=5, o=.7) for x, y in ((620, 380), (900, 470), (150, 470), (1100, 300)))


def bowl(x, y):
    return path(f"M{x-40} {y} Q{x} {y+46} {x+40} {y} Z", "#8a5a30") + ell(x, y, 40, 9, "#5a3a20")


def blind_beggars():
    b = _pillar()
    for i, (x, c, old) in enumerate(((560, "#6a5c4a", True), (820, "#5a5a52", False), (1080, "#7a644a", True))):
        b += beggar(x, 860, 2.4, sit=True, c=c, old=old, arms="forward") + bowl(x + 140, 600)
    return b + leaves(114, 8, ("#a89868",)) + notes(115, 560, 200, 700, 130, 6, "#5a4a5a")


def maxim_blaze():
    b = _pillar() + beggar(620, 860, 2.1, sit=True, old=True, arms="forward") + bowl(740, 630) + beggar(820, 865, 1.9, sit=True, c="#5a5a52")
    return b + pyotr(1080, 870, 2.5, arms="face") + iokhim(1250, 870, 2.4, flip=True, arms="reach") + maxim(1470, 870, 2.6, flip=True, pipe=False) + path("M1000 120 L960 220 L1000 220 L950 320", stroke="#a83a2a", sw=9)


def alms():
    b = _pillar() + beggar(640, 860, 2.4, sit=True, old=True, arms="forward") + bowl(782, 600) + beggar(430, 870, 2.1, sit=True, c="#5a5a52")
    b += pyotr(950, 860, 2.7, arms="left", flip=False, coat="#2a3a6a") + circ(800, 555, 12, GOLD) + circ(812, 530, 9, GOLD)
    return b + woman(1290, 840, 1.9, dress="#3a5a7a", scarf="#e8d070") + man(1450, 850, 1.9, coat="#6a5a48", cap="lamb", mous=BROWN)


def sickroom():
    b = room("#8a7a8a", "#4a3430") + window(1220, 60, 280, 400, "#e8f0fc", curtain=WHITE) + path("M1230 110 L1500 250 L420 640 L330 540 Z", "#fff1c4", o=.4)
    b += anna(620, 730, 2.1, arms="forward", flip=True, shawl="#c9c0b0") + eve(820, 740, 2.1, arms="face", flip=True) + bed(150, 700, 760, "#7a8aa8") + head_on_pillow(270, 566, HAIR_P, "closed") + table(1010, 1190, 640) + "".join(rect(x, 560, 34, 80, c, rx=8) for x, c in ((1040, "#8a5a2a"), (1090, "#4a7a6a"), (1140, "#e8e0d0")))
    return b


def convalescent():
    b = room("#7a6a70", "#4a3430") + window(1050, 70, 400, 450, "#f4ecd8", curtain="#8a5a52") + beech(1250, 520, 300, "#8ab06a") + window_bars(1050, 70, 400, 450)
    b += rect(200, 360, 90, 500, "#6a2e2a", rx=30) + pyotr(360, 880, 2.8, sit=True, arms="forward", coat="#c8bcb0") + rect(260, 740, 420, 100, "#7a8aa8", rx=24)
    return b + maxim(760, 880, 2.8, sit=True, flip=True, pipe=False)


def piano_dusk():
    b = room("#332a4a", "#201820") + window(1120, 80, 340, 440, "#c87a70", curtain="#33203a") + piano(560, 790, 1.5) + rect(780, 800, 150, 30, DWOOD) + rect(800, 828, 18, 70, DWOOD) + rect(890, 828, 18, 70, DWOOD)
    return b + pyotr(900, 880, 2.9, arms="face") + anna(1330, 880, 2.0, arms="face", flip=True) + rings(560, 450, 4, 90, "#c8b0e0", .45)


def july_dawn():
    b = sky("#5a6aa8", "#ffd098", mid="#e8a0a0") + sun(220, 520, 80, "#ffe0a0") + hills(560, "#7a6a8a", 24, 28) + hills(640, "#8a9a58", 18, 29) + "".join(beech(x, 660, h, "#3a5a42") for x, h in ((1280, 420), (1420, 500), (1550, 400), (1160, 300)))
    b += path("M0 760 Q800 690 1600 760 L1600 860 Q800 780 0 860 Z", "#cdb488") + horse(1130, 800, 1.2, "#4a3024") + carriage(900, 806, 1.3) + maxim(870, 700, .9, sit=True, pipe=False) + eve(940, 690, .85)
    return b + beggar(360, 860, 1.9, old=True) + beggar(520, 864, 1.8, c="#5a5a52", arms="forward") + hurdy(578, 668, 1.0) + notes(116, 380, 300, 280, 100, 5, "#5a3a4a")


def hurdy(x, y, s=1.0):
    return (f'<g transform="translate({x} {y}) scale({s})">' + ell(0, 0, 62, 36, "#8a5a2a") + rect(-20, -16, 100, 30, "#a8743a", rx=6) + circ(-44, 0, 14, DWOOD) + line(-44, 0, -74, 22, DWOOD, 7) + circ(-74, 22, 7, DWOOD) + "</g>")


def _road(c1="#6aa8e0", c2="#f4ecc8"):
    b = sky(c1, c2) + sun(1300, 150, 70) + hills(540, "#a8a468", 14, 30) + hills(600, "#c8b05a", 16, 31) + path("M480 900 L760 590 L830 590 L1200 900 Z", "#d8bc88")
    b += "".join(line(x, 680 - k * 30, x, 380 + k * 40, DWOOD, 12 - k * 2) + line(x - 30 + k * 6, 390 + k * 40, x + 30 - k * 6, 390 + k * 40, DWOOD, 8 - k) for k, x in enumerate((1380, 1130, 990)))
    return b + "".join(line(a, b1, c, d, "#5a4a4a", 2) for a, b1, c, d in ((1380, 390, 1130, 430), (1130, 430, 990, 470))) + grass(117, 640, 890, 120, "#a89438")


def three_blind():
    b = _road() + beggar(480, 860, 2.4, old=True, c="#6a5c4a") + path("M446 500 L500 488", stroke="#8a4a3a", sw=6)
    b += beggar(720, 840, 2.15, c="#5a5a52", arms="forward") + hurdy(790, 590, 1.0) + pyotr(920, 815, 1.95, coat="#e8dcc0", eyes="closed") + line(865, 600, 800, 580, "#5a5a52", 10)
    return b + path("M890 530 L960 640", stroke="#3a2c22", sw=9)


def coin_road():
    b = _road("#78b0e4", "#f8ecc0") + carriage(1230, 740, 1.15) + horse(1450, 740, 1.0, "#4a3024") + maxim(1190, 650, .95, sit=True, pipe=False) + line(1150, 480, 1140, 640, "#a8784a", 9) + line(1180, 470, 1196, 640, "#a8784a", 9)
    b += beggar(420, 870, 2.5, old=True, arms="forward") + pyotr(700, 872, 2.3, coat="#e8dcc0", eyes="closed") + ell(520, 862, 34, 11, GOLD) + ell(520, 858, 22, 7, PALE) + rings(520, 860, 3, 40)
    return b


def fair_band():
    r = R(118)
    b = sky("#8ac4ee", "#f8ecc8") + church(1420, 500, .9)
    for x, c in ((60, "#c4503a"), (330, "#3a6a8a"), (1050, "#6a8a3a")):
        b += rect(x, 450, 220, 130, "#8a6038") + path(f"M{x-20} 450 L{x+240} 450 L{x+210} 370 L{x+10} 370 Z", c)
    b += rect(0, 570, 1600, 330, "#c2a470") + ox_cart(760, 650, 1.2)
    for x in (100, 270, 1210, 1380, 1520):
        b += man(x, 780, 1.6, coat=r.choice(("#e8e0cc", "#6a5a48")), cap=r.choice(("lamb", "straw")), mous=BROWN) if r.random() < .5 else woman(x, 780, 1.6, dress=r.choice(("#8a3a4a", "#3a5a7a")), scarf="#e8d070")
    b += beggar(530, 860, 2.2, old=True, arms="hold") + bandura(540, 590, .9) + beggar(760, 862, 2.1, c="#5a5a52", sit=True) + hurdy(836, 686, 1.1) + pyotr(1000, 862, 2.2, coat="#e8dcc0", eyes="closed", arms="hold") + pipe_flute(1004, 560, 1.5, 62)
    return b + path("M820 870 q60 40 120 0 Z", "#3a322e") + "".join(circ(x, 866, 9, GOLD) for x in (850, 872, 894)) + notes(119, 480, 200, 640, 140, 14, "#7a3a2a")


def bandura(x, y, s=1.0):
    return (f'<g transform="translate({x} {y}) scale({s}) rotate(28)">' + rect(-14, -170, 28, 150, "#7a4a22", rx=10) + ell(0, 30, 78, 92, "#a86a30") + circ(0, 20, 20, DWOOD)
            + "".join(line(k, -150, k * 3, 100, PAPER, 2) for k in range(-9, 10, 3)) + "</g>")


def night_camp():
    b = sky("#050a22", "#1c2c50") + stars(120, 200, 600) + hills(620, "#171e30", 14, 32) + hills(700, "#1c2226", 14, 33)
    b += ox_cart(200, 700, 1.4, "#0c0a12") + ox_cart(470, 670, 1.0, "#0c0a12") + ox_cart(1380, 710, 1.5, "#0c0a12")
    b += glow(840, 740, 480, .75, "#ff9a40") + path("M780 790 q24 -130 56 -60 q20 -90 50 0 q30 30 12 60 Z", "#f08030") + path("M812 790 q18 -70 34 -30 q18 -40 30 30 Z", GOLD) + line(760, 804, 920, 786, DWOOD, 14) + line(760, 786, 920, 804, DWOOD, 14)
    b += beggar(560, 870, 2.0, sit=True, old=True) + pyotr(1090, 870, 2.1, sit=True, coat="#c8b89c", eyes="closed", flip=True, seat="rock") + beggar(1300, 880, 1.9, sit=True, c="#5a5a52", flip=True)
    return b


def snow_return():
    b = sky("#5a6488", "#b8b8c8") + manor(1180, 640, .95, lit=(0, 1, 3, 4)) + beech(1520, 660, 500, "#c8ccdc", "#3a3440") + rect(0, 640, 1600, 260, "#dfe4f2") + path("M420 900 Q800 700 1160 650", stroke="#c4cce2", sw=70)
    b += glow(1180, 560, 320, .4) + beggar(240, 880, 2.0, old=True) + pyotr(450, 870, 2.2, coat="#8a7a62", eyes="closed") + line(402, 640, 360, 880, DWOOD, 9) + beggar(640, 850, 1.8, c="#5a5a52")
    return b + eve(990, 730, 1.0, arms="up") + snow(121, 190)


# ================================ chapter VII and the epilogue
def decision():
    b = room("#d8ccb0", "#7a5a3c", dado=False) + icon(1300, 90, 150, 200) + icon(1130, 150, 90, 120) + candle(1375, 400, 60, 260) + rect(1290, 400, 170, 14, DWOOD) + window(130, 120, 240, 300, "#c8a878", curtain="#8a3a2a") + leaves(122, 0)
    b += eve(560, 880, 2.7) + woman(870, 880, 2.4, dress="#6a5a4a", hair=GREY, scarf="#d8d0c0", arms="face", flip=True) + man(1240, 880, 2.5, coat="#5a5a6a", hair=GREY, mous=GREY, arms="face", flip=True)
    return b


def kandyba_cottage():
    b = sky("#6a5a90", "#f0a868") + thatch_house(1120, 680, 2.0, lit=True) + beech(1500, 720, 520, "#c8722e", "#3a2a2c") + beech(140, 700, 420, "#d89a38", "#4a3a30") + rect(0, 680, 1600, 220, "#7a6a3a") + glow(900, 520, 200, .4)
    b += rect(520, 770, 420, 30, WOOD) + beggar(660, 870, 2.3, sit=True, old=True, arms="hold") + bandura(730, 640, 1.0) + pyotr(960, 874, 2.3, sit=True, flip=True)
    return b + man(1290, 860, 1.7, coat="#e8e0cc", hair="#8a5a30", eyes="closed") + "".join(circ(x, y, 3, "#a87058") for x, y in ((1278, 556), (1298, 566), (1290, 548))) + leaves(123, 34) + notes(124, 560, 280, 280, 120, 6)


def doctor_infant():
    b = room("#3a3248", "#2a1e24") + rect(1060, 60, 380, 480, "#fff6d8") + window_bars(1060, 60, 380, 480) + path("M1040 40 L1130 40 Q1100 300 1060 560 L1020 560 Z", "#5a2a3a")
    b += path("M1070 100 L1440 220 L640 640 L560 520 Z", "#fff1c4", o=.5) + table(520, 860, 620, cloth=WHITE) + baby(640, 596, 2.0, "open") + glow(660, 570, 200, .6)
    return b + man(940, 880, 2.6, coat="#1e1e28", hair=BROWN, arms="forward", flip=True) + circ(800, 556, 24, "#c9d4e0") + rect(793, 576, 14, 70, "#8a8f9a") + pyotr(250, 880, 2.4, sit=True, arms="face") + eve(1260, 880, 2.2, arms="face", flip=True)


def radiance():
    b = rect(0, 0, 1600, 900, "#2a2040") + glow(800, 300, 900, .9, "#fff1c4")
    b += "".join(path(f"M800 300 L{800 + 1200 * math.cos(a / 24 * 6.283):.0f} {300 + 1200 * math.sin(a / 24 * 6.283):.0f} L{800 + 1200 * math.cos((a + .45) / 24 * 6.283):.0f} {300 + 1200 * math.sin((a + .45) / 24 * 6.283):.0f} Z", "#fff1c4", o=.2) for a in range(24))
    return b + face(800, 430, 2.0, HAIR_P, "wide", "short", "#33405a", mouth="open", eyec="#3a8ac4") + notes(125, 60, 100, 380, 600, 12) + notes(126, 1160, 100, 380, 600, 12)


def vision():
    b = sky("#5a9ae0", "#fff0c8") + sun(800, 200, 110) + moon(1370, 150, 50) + hills(520, "#6a8aa8", 30, 34) + path("M0 660 Q500 560 900 650 T1600 600", stroke="#5a9ac0", sw=60)
    b += mill(260, 660, .55) + path("M0 900 L0 780 Q500 700 900 640 Q1200 600 1600 700 L1600 900 Z", "#7aa648") + path("M700 900 Q900 760 1250 660", stroke="#d8bc88", sw=60) + flowers(127, 780, 880, 50, x1=600)
    b += ox_cart(1060, 740, .7) + ox_cart(1240, 690, .55) + "".join(beggar(x, y, s, old=i % 2 == 0, c=("#6a5c4a", "#5a5a52")[i % 2]) for i, (x, y, s) in enumerate(((1480, 860, 1.5), (1340, 870, 1.6), (1190, 880, 1.7))))
    return b + stork(700, 300, .9, False) + girl(470, 760, 1.0) + boy(560, 760, .9)


def _hall():
    r = R(128)
    b = rect(0, 0, 1600, 900, "#3a1e2a") + "".join(rect(x, 0, 90, 600, "#e8dcc0", .12) for x in (60, 380, 1130, 1450)) + rect(0, 80, 1600, 24, "#b08a48")
    for x in (260, 800, 1340):
        b += line(x, 0, x, 110, "#b08a48", 6) + glow(x, 160, 300, .5) + path(f"M{x-90} 150 Q{x} 230 {x+90} 150", stroke="#d8b058", sw=9) + "".join(rect(x + k - 4, 120 + abs(k) * .3, 8, 30, PAPER) + ell(x + k, 112 + abs(k) * .3, 6, 10, GOLD) for k in (-90, -45, 0, 45, 90))
    return b + rect(0, 600, 1600, 60, "#6a4630")


def _crowd(rows=((760, 58), (840, 70), (940, 86)), seed=129, c=("#241824", "#33202c", "#1c1420")):
    r = R(seed)
    b = ""
    for i, (y, s) in enumerate(rows):
        for x in range(int(s * (i % 2)), 1640, int(s * 1.9)):
            yy = y + r.randint(-10, 10)
            b += ell(x, yy + s * .9, s, s * .8, c[i % 3]) + circ(x, yy, s * .55, r.choice(("#4a2e26", "#241a1c", "#8a8480", "#6a4a30", "#a8885a")))
    return b


def kiev_hall():
    b = _hall() + rect(0, 560, 1600, 100, "#8a6038") + piano(980, 580, .9) + eve(520, 600, 1.7, arms="reach", dress="#e8e4f0") + pyotr(660, 600, 1.9, coat="#17141c")
    return b + _crowd(((700, 40), (770, 52), (860, 66)))


def maxim_back():
    b = _hall() + piano(800, 610, .75) + pyotr(800, 640, 1.1, sit=True, arms="forward", coat="#17141c") + _crowd(((690, 38), (750, 46)))
    return b + rect(1260, 300, 260, 600, "#1c1018") + rect(1284, 322, 212, 578, "#6a4a3a") + maxim(1390, 890, 3.0, pipe=False, hairc=WHITE, flip=True, coat="#26222c")


def beggars_music():
    b = _hall() + rect(0, 0, 1600, 660, "#140c18", .62)
    b += glow(800, 520, 420, .6)
    for i, x in enumerate((90, 220, 350, 1250, 1380, 1510)):
        b += f'<g opacity=".5">' + beggar(x, 580, 1.7 + (i % 2) * .15, old=i % 2 == 0, c="#b8b0c8", arms="forward") + "</g>"
    b += piano(800, 650, 1.15) + pyotr(780, 690, 1.9, sit=True, arms="forward", coat="#17141c") + notes(130, 480, 100, 640, 200, 20)
    return b + _crowd(((740, 48), (820, 62), (930, 80)), 131)


def maxim_tears():
    b = _hall() + rect(0, 0, 1600, 900, "#140c18", .5) + _crowd(((560, 30), (640, 38)), 132) + glow(620, 440, 520, .35)
    return b + face(780, 440, 2.1, WHITE, "closed", "short", "#26222c", "#d8b090", mous=WHITE, mouth="sad", tears=True, turn=10)


# ================================ covers: the young man at the keys, lit by a sound he cannot see
def _cover(author, title_lines, size, sub):
    r = R(133)
    b = sky("#0b1030", "#4a2e58", 3000, 3000)
    b += glow(1500, 2050, 1500, .75) + "".join(f'<circle cx="1500" cy="2050" r="{rr}" fill="none" stroke="{GOLD}" stroke-width="{w}" opacity="{o}"/>' for rr, w, o in ((560, 12, .5), (780, 9, .35), (1020, 7, .22), (1280, 5, .14)))
    b += "".join(circ(r.uniform(0, 3000), r.uniform(0, 3000), r.uniform(3, 7), PAPER, round(r.uniform(.2, .6), 2)) for _ in range(150))
    b += face(1500, 1850, 3.6, HAIR_P, "wide", "short", "#26304a", eyec="#6a8aaa", turn=-4)
    b += rect(0, 2640, 3000, 360, WHITE) + "".join(rect(k * 170, 2640, 8, 360, "#9a948c") for k in range(18)) + "".join(rect(k * 170 + 112, 2640, 110, 210, INK, rx=12) for k in range(17) if k % 7 not in (2, 6)) + rect(0, 2580, 3000, 70, "#2c1c18")
    b += notes(134, 200, 1300, 600, 900, 9).replace('opacity=".9"', 'opacity=".75"') + notes(135, 2200, 1300, 600, 900, 9)
    b += f'<text x="1500" y="330" text-anchor="middle" font-family="Georgia, serif" font-size="96" letter-spacing="30" fill="#e3c27a">{author}</text>'
    for i, t in enumerate(title_lines):
        b += f'<text x="1500" y="{680 + i * (size + 40)}" text-anchor="middle" font-family="Georgia, serif" font-weight="bold" font-size="{size}" fill="{PAPER}">{t}</text>'
    b += rect(1200, 1150, 600, 8, "#e3c27a") + rect(1330, 1182, 340, 5, "#e3c27a")
    return b


def cover():
    return _cover("VLADIMIR KOROLENKO", ("The Blind", "Musician"), 310, "")


def cover_ru():
    return _cover("ВЛАДИМИР КОРОЛЕНКО", ("Слепой", "музыкант"), 310, "")


FILES_B = {f.__name__: f for f in (
    old_estate, britzka, evening_garden, pyotr_portrait, beech_alley, smoke_room, night_bench, old_mill, mill_hands, embrace, bandurist, lamp_room, piano_lamp, fingers_music, table_debate,
    music_vision, hand_on_keys,
    morning_bed, mill_morning, autumn_steppe, riders, wattle_fence, old_grave, reading_stone, monastery_gate, novice, dark_stair, wall_verse, belfry_view, two_blind, small_bells, roman,
    ride_home, family_evening, maxim_comfort, snow_estate, winter_mill, sunbeam, moon_yard, colour_talk, piano_peal, late_autumn, outburst, pilgrim_church, blind_beggars, maxim_blaze, alms,
    sickroom, convalescent, piano_dusk, july_dawn, three_blind, coin_road, fair_band, night_camp, snow_return,
    decision, kandyba_cottage, doctor_infant, radiance, vision, kiev_hall, maxim_back, beggars_music, maxim_tears)}
COVERS = {"cover": cover, "cover_ru": cover_ru}
