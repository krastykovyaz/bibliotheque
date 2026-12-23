"""Extra figures and the first pictures (day, dusk, the wandering)."""
from art_lib import *


def lying(kind, x, y, s=1.0, flip=1, eyes="closed", shirt=None):
    k = KIND[kind]; hr = k["hr"]
    b = ell(60, -16, 70, 20, k["pants"]) + ell(122, -10, 20, 10, k["foot"]) + path("M-40 -2 C-50 -36 -30 -56 0 -58 L60 -44 L60 -2 Z", shirt or k["shirt"])
    b += g(circ(0, 0, hr, k["skin"]) + hair_for(kind, hr) + face(hr, eyes, "calm") + face_extras(kind, hr), -50, -44)
    return g(b, x, y, s, flip)


def peasant(x, y, s=1.0, flip=1, pose="sit", shirt="#a8402e", beard="#6a4a30", hat=None, arms="down", mouth="calm", eyes="open", skin="#d9a984", hairc="#3a2a1c"):
    b = ""
    if pose == "sit":
        b += ell(-30, -18, 52, 20, "#3a3430") + ell(34, -18, 52, 20, "#3a3430") + ell(-66, -8, 22, 11, "#241a12") + ell(70, -8, 22, 11, "#241a12")
        top = -26
    else:
        b += limb([(-18, -130), (-22, -12)], "#3a3430", 28) + limb([(18, -130), (22, -12)], "#3a3430", 28) + path("M-32 -12 L-34 4 L10 4 L8 -12 Z M10 -12 L10 4 L52 4 L48 -12 Z", "#1c1410")
        top = -120
    b += path(f"M-40 {top} C-44 {top - 60} -38 {top - 110} -28 {top - 130} L28 {top - 130} C38 {top - 110} 44 {top - 60} 40 {top} Z", shirt) + rect(-41, top - 44, 82, 9, "#e8d8a0")
    if arms == "down":
        b += limb([(-34, top - 118), (-56, top - 70), (-40, top - 20)], shirt, 20, skin, 12) + limb([(34, top - 118), (56, top - 70), (40, top - 20)], shirt, 20, skin, 12)
    elif arms == "up":
        b += limb([(-34, top - 118), (-70, top - 150), (-62, top - 200)], shirt, 20, skin, 12) + limb([(34, top - 118), (60, top - 70), (40, top - 20)], shirt, 20, skin, 12)
    elif arms == "wide":
        b += limb([(-34, top - 118), (-84, top - 100), (-110, top - 60)], shirt, 20, skin, 12) + limb([(34, top - 118), (84, top - 100), (110, top - 60)], shirt, 20, skin, 12)
    hy = top - 130 - 24
    hh = circ(0, 0, 32, skin) + path("M-34 -4 Q-40 -42 0 -42 Q40 -42 34 -4 Q20 -22 0 -22 Q-20 -22 -34 -4 Z", (beard or hairc) if hat is None else hairc)
    if beard:
        hh += path("M-28 6 C-26 52 26 52 28 6 C14 22 -14 22 -28 6 Z", beard)
    hh += face(32, eyes, mouth)
    if hat:
        hh += path("M-38 -14 L-30 -50 L30 -50 L38 -14 Z", hat) + rect(-44, -20, 88, 10, hat, 4)
    b += g(hh, 0, hy)
    return g(b, x, y, s, flip)


def rider(x, y, s=1.0, flip=1, shirt="#a8402e", hair="#3a2a1c", horse_col="#4a3226", arms="wave", mane="#16100c"):
    """A bareheaded village boy on a galloping horse (feet y at the hooves)."""
    b = horse(0, 0, 1, 1, horse_col, "gallop", mane)
    t = path("M-20 -196 C-30 -250 -18 -290 0 -300 L30 -296 C34 -260 26 -220 20 -194 Z", shirt)
    t += limb([(8, -280), (50, -310), (80, -340)], shirt, 14, SKIN, 9) + limb([(-8, -280), (-60, -300), (-84, -330)], shirt, 14, SKIN, 9) if arms == "wave" else limb([(8, -280), (50, -250), (70, -200)], shirt, 14, SKIN, 9)
    t += circ(12, -322, 24, SKIN) + path("M-12 -326 Q-12 -352 14 -350 Q40 -348 38 -322 Q22 -336 -12 -326 Z", hair) + circ(20, -322, 3, INK) + path("M18 -308 q8 6 16 -2", "none", "#8a3a2a", 3) + limb([(-6, -200), (-30, -168)], "#3a3430", 18)
    return g(b + t, x, y, s, flip)


def church(x, y, s=1.0, col="#d8d4c8", roof="#3a4a4a", lit=False):
    b = rect(-90, -150, 180, 150, col) + rect(-34, -250, 68, 110, col) + path("M-44 -250 C-44 -310 44 -310 44 -250 Z", roof) + path("M0 -330 v40 M-14 -314 h28", "none", "#c8b070", 5)
    b += path("M-96 -150 L0 -200 L96 -150 Z", roof) + rect(-18, -90, 36, 90, "#2a2a30") + path("M-18 -90 C-18 -116 18 -116 18 -90 Z", "#2a2a30")
    for a in (-66, 46):
        b += rect(a, -112, 20, 36, "#ffd070" if lit else "#3a3a50", 6)
    return g(b, x, y, s)


def hut(x, y, s=1.0, wall="#8a7a64", roof="#4a4036", lit=False):
    b = rect(-80, -70, 160, 70, wall) + path("M-104 -66 C-60 -130 -26 -146 0 -146 C34 -146 70 -120 104 -66 Z", roof) + rect(-14, -46, 28, 46, "#3a2a20")
    b += rect(30, -56, 30, 26, "#ffd070" if lit else "#3a3a50") + rect(-62, -56, 26, 24, "#ffd070" if lit else "#3a3a50")
    return g(b, x, y, s)


def bat(x, y, s=1.0):
    return g(path("M-24 0 q10 -16 24 -4 q14 -12 24 4 q-12 -4 -24 8 q-12 -12 -24 -8 Z", "#0a0a14"), x, y, s)


def bird(x, y, s=1.0, col="#12141e", flip=1):
    return g(path("M-30 -4 q16 -26 30 0 q14 -26 30 0 q-16 -8 -30 4 q-14 -12 -30 -4 Z", col), x, y, s, flip)


def ghost(x, y, s=1.0, flip=1, col="#a8c0e8", o=.5, hunch=True):
    """A pale see-through figure in a long coat."""
    b = path("M-40 0 C-50 -80 -42 -150 -20 -190 L24 -190 C46 -150 56 -80 46 0 C26 -12 10 6 0 -8 C-12 6 -28 -12 -40 0 Z", col)
    b += circ(4, -216, 28, col) + limb([(-20, -170), (-44, -110), (-30, -50)], col, 16) + limb([(22, -170), (54, -120), (70, -70)], col, 16)
    b += circ(-4, -218, 4, "#1a2038") + circ(14, -218, 4, "#1a2038") + ell(4, -202, 5, 8, "#1a2038")
    return g(b, x, y, s, flip, op(o))


# ------------------------------------------------------------------ pictures
def p01_july_day():
    b = vgrad(0, 0, W, 620, "#4f9ed6", "#9ccbe6", "#f7e9c2")
    b += glow(340, 470, 520, "#fff2b8", .8) + circ(340, 470, 74, "#fff7d0")
    b += ell(330, 400, 400, 15, "#fff4e0", op(.9)) + ell(330, 392, 360, 6, "#ffffff") + ell(350, 410, 420, 12, "#c8b4e0", op(.7))
    r = R(5)
    for (cx, cy, k) in ((1080, 190, 1.2), (1320, 290, 1.0), (860, 130, .9), (1480, 140, .8), (1180, 380, .7), (640, 270, .7)):
        b += "".join(ell(cx + r.uniform(-90, 90) * k, cy + r.uniform(-22, 22) * k, r.uniform(70, 120) * k, r.uniform(26, 44) * k, "#e6d8b0", op(.95)) for _ in range(4))
        b += "".join(ell(cx + r.uniform(-80, 80) * k, cy - 14 * k + r.uniform(-12, 12), r.uniform(60, 100) * k, r.uniform(14, 24) * k, "#fffaf0", op(.9)) for _ in range(3))
    b += ridge(11, 560, 22, "#a8c8b4") + ridge(12, 610, 20, "#d4b868") + ridge(13, 660, 18, "#b8a050")
    # strips of fields: ripe rye, buckwheat in bloom, green oats
    for k, (c, x0) in enumerate((("#d9bb62", 80), ("#f1e4e6", 420), ("#8fb05a", 760), ("#d9bb62", 1100), ("#f1e4e6", 1380))):
        b += path(f"M{x0} 640 L{x0 + 300} 640 L{x0 + 420 + k * 20} 900 L{x0 - 120 - k * 20} 900 Z", c, None, 0, op(.85))
    b += path("M760 640 C700 720 560 780 440 900 L700 900 C760 780 860 720 860 640 Z", "#d8c49a")
    # a whirl of dust on the road, the sign of settled weather
    for k in range(9):
        b += ell(1210 + 8 * math.sin(k), 640 - k * 28, 14 + k * 3, 16, "#f4ead0", op(.5))
    b += tufts(21, 740, 900, 60, "#6a8a3a", s=1.4) + tufts(22, 840, 900, 30, "#4a6a2a", s=1.8)
    b += hunter(520, 880, .6, 1) + dog(690, 880, .55, -1, pose="walk")
    return b


def p02_dusk_hill():
    b = vgrad(0, 0, W, 620, "#1a2756", "#6a5a86", "#e89a62", "#f6c98a") + stars(8, 40, 260)
    b += glow(380, 560, 600, "#ffb070", .45)
    b += ridge(31, 560, 20, "#2c3a56", bottom=700)
    # the dense aspen wood like a wall
    r = R(32)
    wood = rect(930, 190, 700, 760, "#0d1a1c") + "".join(ell(r.uniform(930, 1640), r.uniform(150, 330), r.uniform(60, 110), r.uniform(40, 70), "#122224") for _ in range(16))
    wood += "".join(line(x, 330, x, 760, "#1c2c2c", 5) for x in range(950, 1640, 38))
    b += wood
    # the damp valley, white with grass, and the hill the hunter stands on
    b += vgrad(0, 640, 940, 260, "#2a3a44", "#16222a") + mist(720, 90, "#dfe8f4", .5, 6, 940) + mist(790, 90, "#dfe8f4", .4, 7, 940)
    b += path("M-40 900 L-40 560 C120 500 340 520 520 600 C660 660 760 760 820 900 Z", "#1f3022") + tufts(33, 540, 760, 50, "#2e4a2c", w=600)
    b += hunter(210, 590, .72, 1) + dog(330, 612, .6, 1, pose="sit")
    b += bat(1010, 160, 1) + bat(1180, 120, .8) + bat(840, 250, .7) + bat(1320, 210, 1.1) + bird(1500, 60, .5, "#201826")
    b += tufts(34, 800, 900, 40, "#0c1814", s=2)
    return b


def p03_hollow():
    b = night_sky(41, "#040716", "#0b1636", "#1c2c58", 640, 130)
    b += ridge(42, 520, 18, "#0c1418", bottom=900) + ridge(43, 590, 14, "#101a16", bottom=900)
    # the shallow cauldron of ploughed land
    b += path("M180 640 C380 600 1220 600 1420 640 C1500 700 1420 840 1200 880 L420 880 C190 840 110 700 180 640 Z", "#1a2218") + path("M300 660 C520 630 1100 630 1300 660 C1380 720 1290 830 1100 850 L520 850 C330 830 250 720 300 660 Z", "#10170f")
    for k in range(18):
        b += path(f"M{260 + k * 62} 880 C{300 + k * 62} 760 {420 + k * 40} 700 {560 + k * 30} 670", "none", "#222c1c", 3, op(.55))
    # white stones that seem to have crept together for a secret council
    for (sx, sy, sw, sh, a) in ((640, 760, 64, 90, -8), (730, 740, 50, 80, 6), (820, 768, 78, 100, -4), (930, 744, 54, 84, 10), (1010, 766, 60, 88, -10), (780, 806, 56, 52, 0)):
        b += rot(ell(sx, sy, sw / 2, sh / 2, "#d9dce2") + ell(sx - 8, sy - 12, sw / 4, sh / 4, "#f4f6fa", op(.6)), a, sx, sy)
    b += glow(820, 700, 300, "#b8c8f0", .12)
    b += circ(1050, 800, 3, "#ffd080") + circ(1062, 800, 3, "#ffd080")
    # the mound with the hunter and Dianka looking down
    b += path("M1120 560 C1200 470 1420 470 1520 560 L1600 900 L1080 900 Z", "#0e1610") + hunter(1300, 520, .6, -1) + dog(1410, 540, .5, -1, pose="sit")
    b += stars(44, 20, 100, 400, 1.2, 100) + tufts(45, 860, 900, 40, "#0a100c", s=2)
    return b


def p04_cliff():
    b = night_sky(51, "#050918", "#0e1a3e", "#2a3d70", 520, 140)
    b += vgrad(0, 440, W, 460, "#1f2c52", "#0d1530", "#070b1c") + ridge(52, 450, 10, "#18234a", bottom=520)
    # the broad river curving round the plain: steel gleams
    b += path("M1500 470 C1200 520 940 600 780 740 C700 800 760 880 900 900", "none", "#6a86c0", 16, op(.35)) + path("M1500 470 C1200 520 940 600 780 740 C700 800 760 880 900 900", "none", "#b8ccf0", 4, op(.6))
    # the steep hill: black against the blue emptiness
    b += path("M-40 900 L-40 250 C60 240 150 300 220 330 C330 400 420 560 520 700 C600 780 700 850 800 900 Z", "#05070f") + tufts(53, 300, 600, 14, "#0a0f1a", w=500, s=2)
    b += hunter(150, 330, .8, 1) + dog(290, 350, .6, 1, pose="sit")
    # two little fires at the foot of the hill, people stirring, a curly head lit
    for fx, fy in ((900, 760), (1010, 780)):
        b += glow(fx, fy - 10, 90, "#ff8a2a", .6) + path(f"M{fx - 10} {fy} C{fx - 14} {fy - 20} {fx} {fy - 26} {fx} {fy - 40} C{fx + 8} {fy - 24} {fx + 14} {fy - 14} {fx + 10} {fy} Z", "#ffb040")
    for k, (px, py) in enumerate(((880, 770), (930, 784), (990, 790), (1040, 772), (960, 770))):
        b += ell(px, py, 7, 11, "#1a1018") + circ(px, py - 14, 5.5, "#c88a60" if k == 2 else "#2a1a18")
    b += glow(900, 780, 150, "#ff9a3a", .25) + mist(850, 40, "#8aa0d0", .15, 8)
    return b


def p05_herd():
    b = vgrad(0, 0, W, 640, "#5b86c8", "#e2a77a", "#ffd890") + glow(1230, 600, 520, "#fff0b0", .7) + circ(1230, 610, 60, "#fff7d0")
    b += ridge(61, 590, 18, "#c89a5a", bottom=700) + vgrad(0, 640, W, 260, "#a8844c", "#6a5230")
    b += path("M0 780 C400 740 1000 740 1600 790 L1600 900 L0 900 Z", "#b39058")
    for k in range(12):
        b += ell(130 + k * 70, 770 - k * 4, 130 + k * 36, 34 + k * 3, "#f0d890", op(.30))
    b += ell(900, 700, 560, 100, "#f6e0a0", op(.35)) + ell(500, 640, 360, 80, "#f6e0a0", op(.3))
    b += rider(1150, 840, .72, -1, "#c44a36", "#3a2a1c", "#7a4a2a") + rider(880, 860, .84, -1, "#4a7ab0", "#d8c070", "#2a2018") + rider(610, 880, .9, -1, "#e0d0a0", "#14110f", "#8a5a30")
    b += horse(340, 890, .8, -1, "#b4642e", "gallop", "#e6c47a")
    b += tufts(62, 820, 900, 40, "#6a5a2a", s=1.8)
    return b


def p06_fire():
    b = night_sky(71, "#040716", "#0b1636", "#1e2f5c", 640, 150)
    b += ridge(72, 600, 25, "#0b1418", bottom=700) + water(570, 60, "#14224a", "#0a1230", 9, True, 700, 0) + water(570, 60, "#14224a", "#0a1230", 10, True, 600, 1000)
    b += vgrad(0, 640, W, 260, "#141c16", "#0b100c") + tufts(73, 660, 900, 70, "#1c2a1a", s=1.3)
    # horses' heads out of the dark, some bay with a winding blaze, one all white
    b += horse_head(1180, 610, .55, -1, "#3a2a22") + horse_head(1330, 595, .6, 1, "#c8c0b0") + horse_head(960, 620, .5, 1, "#4a3426", True) + horse_head(250, 620, .5, 1, "#33261f")
    b += willow(1500, 660, .9, "#101a22", 3) + bush(80, 700, 1.1, "#0e161a", 4)
    for fx, fy, k in ((620, 740, .85), (1030, 760, 1.0)):
        b += fire(fx, fy, k, .9)
    b += dog(740, 800, .7, 1, "#e8e4d8", "#e8e4d8", shaggy=True) + dog(930, 820, .65, -1, "#e0dccf", "#e0dccf", shaggy=True)
    # the boys, small, around the two fires
    b += boy("fedya", 500, 790, .5, 1, pose="recline") + boy("ilyusha", 470, 830, .45, 1, arms="chin") + boy("kostya", 700, 840, .45, -1)
    b += boy("pavlusha", 1130, 820, .48, -1, arms="hold") + vanya(960, 850, .5)
    b += hunter(250, 850, .55, 1, "lie") + dog(390, 868, .5, 1, pose="sit")
    b += firelit(620, 760, 380, .25) + firelit(1030, 780, 380, .25) + tufts(74, 870, 900, 30, "#0a100a", s=2)
    return b


def p07_boys():
    b = night_sky(81, "#040716", "#0b1636", "#1a2a54", 700, 110)
    b += ridge(82, 560, 20, "#0b1418", bottom=700) + vgrad(0, 600, W, 300, "#161e16", "#0a0e0a")
    b += horse_head(1320, 540, .6, -1, "#c8c0b0") + horse_head(120, 580, .5, 1, "#3a2a22") + bush(1500, 640, 1.1, "#0d1519", 6) + bush(60, 640, 1.2, "#0d1519", 7)
    b += fire(690, 700, 1.7, 1.1)
    # kettle on a stick tripod with potatoes
    b += line(600, 330, 690, 560, "#2a1a10", 7) + line(790, 330, 700, 560, "#2a1a10", 7) + line(690, 340, 690, 500, "#2a1a10", 5) + path("M650 480 h80 q10 40 -10 60 h-60 q-20 -20 -10 -60 Z", "#2a2a32") + ell(690, 482, 40, 9, "#8a8a98")
    b += boy("fedya", 330, 780, 1.4, 1, pose="recline", mouth="smile") + boy("ilyusha", 470, 880, 1.2, 1, arms="chin") + boy("kostya", 880, 880, 1.2, -1, arms="knees")
    b += boy("pavlusha", 1020, 760, 1.35, -1, arms="pointing", mouth="open", pose="crouch") + vanya(1370, 850, 1.45, -1)
    b += dog(1180, 860, .9, -1, "#e8e4d8", "#e8e4d8", shaggy=True)
    b += firelit(690, 720, 600, .3) + tufts(83, 870, 900, 30, "#0a100a", s=2)
    return b


def p08_mill():
    b = night_sky(91, "#040716", "#0b1636", "#1e2f5c", 600, 90, False) + moon(1330, 150, 54)
    b += ridge(92, 560, 22, "#0b1418", bottom=700) + vgrad(0, 640, W, 260, "#17201a", "#0a0e0a")
    # the paper-mill: dark planks, a big wheel, the sluice and the pond above
    b += rect(260, 330, 560, 420, "#3a2a24") + "".join(line(x, 330, x, 750, "#241812", 4) for x in range(290, 820, 36))
    b += path("M230 340 L540 220 L850 340 Z", "#2a2028") + rect(560, 480, 100, 270, "#0c0a10") + rect(330, 410, 90, 80, "#ffd070") + path("M376 410 v80 M330 450 h90", "none", "#3a2a24", 6)
    b += ghost(376, 492, .42, 1, "#d8e4ff", .8)
    b += circ(960, 590, 190, "none", 'stroke="#3a281e" stroke-width="22"') + circ(960, 590, 28, "#2a1c14") + "".join(line(960, 590, 960 + 186 * math.cos(a * math.pi / 6), 590 + 186 * math.sin(a * math.pi / 6), "#3a281e", 12) for a in range(12))
    b += "".join(rect(960 + 176 * math.cos(a * math.pi / 6) - 16, 590 + 176 * math.sin(a * math.pi / 6) - 8, 34, 16, "#4a3426") for a in range(12))
    b += path("M860 330 C940 340 1020 360 1060 400 L1060 410 C990 394 920 380 860 380 Z", "#2c4a6a", None, 0, op(.9)) + rect(790, 420, 300, 22, "#241812")
    b += vgrad(700, 760, 900, 140, "#14264a", "#08102a") + "".join(rect(700 + 40 * k, 790 + (k % 3) * 20, 100, 4, "#a8c0f0", 2, 'opacity=".35"') for k in range(18))
    for k in range(6):
        b += path(f"M{790 + k * 16} {660} q-8 40 -4 90", "none", "#8aa8e0", 5, op(.4))
    for px, hc in ((556, "#3a2a24"), (592, "#e8d070"), (628, "#14110f")):
        b += circ(px, 548, 17, "#e4b690") + path(f"M{px - 18} 546 Q{px - 18} 524 {px} 526 Q{px + 18} 524 {px + 18} 546 Q{px} 534 {px - 18} 546 Z", hc) + circ(px - 6, 550, 2.4, INK) + circ(px + 6, 550, 2.4, INK) + ell(px, 560, 3, 4, "#6a1a14")
    b += tufts(93, 800, 900, 40, "#0a100a", s=2)
    return b


def mermaid(x, y, s=1.0, flip=1):
    b = path("M-30 0 C-34 -50 -22 -90 0 -106 C22 -90 34 -50 30 0 Z", "#cfe6ec")
    b += path("M-30 -6 C-60 20 -50 60 -10 72 C20 78 50 64 52 30 C38 52 6 50 -4 28 C10 10 20 0 30 -6 Z", "#6ab0a8") + "".join(path(f"M{-30 + k * 14} {20 + (k % 2) * 8} q8 8 16 0", "none", "#3a8a84", 2.5) for k in range(5))
    b += circ(0, -128, 26, "#d8eef0") + path("M-30 -128 C-60 -90 -52 -30 -40 40 M30 -128 C58 -90 54 -40 42 36 M-14 -150 C-30 -120 -28 -60 -24 20", "none", "#3f9a5a", 11) + path("M-26 -134 C-28 -160 28 -160 26 -134 C14 -148 -14 -148 -26 -134 Z", "#3f9a5a")
    b += circ(-9, -130, 3.5, INK) + circ(9, -130, 3.5, INK) + path("M-10 -116 q10 14 20 0 Z", "#7a2a34")
    b += limb([(-18, -96), (-50, -120), (-70, -158)], "#cfe6ec", 12, "#d8eef0", 8) + limb([(18, -96), (46, -110), (54, -88)], "#cfe6ec", 12, "#d8eef0", 8)
    return g(b, x, y, s, flip)


def p09_rusalka():
    b = vgrad(0, 0, W, H, "#06101a", "#0c2030", "#10282c") + moon(800, 190, 90) + glow(800, 330, 700, "#b8d0f0", .2)
    r = R(95)
    for x0 in (60, 250, 1330, 1500):
        b += rect(x0, 0, 46 + r.uniform(0, 20), H, "#050c10") + ell(x0 + 28, 80, 150, 90, "#071418")
    b += "".join(ell(r.uniform(0, W), r.uniform(0, 160), r.uniform(80, 170), r.uniform(40, 80), "#08181c") for _ in range(10))
    b += path("M360 140 C420 160 560 300 640 400 L700 380 C600 260 480 130 400 110 Z", "#0c1618")
    b += path("M1010 480 C1100 470 1200 500 1300 540 L1300 566 C1200 540 1100 520 1010 520 Z", "#0a1214") + path("M640 400 C700 420 800 440 1010 480 L1010 522 C800 480 700 470 640 440 Z", "#0a1214")
    b += rect(560, 380, 90, 520, "#08100f")
    b += mermaid(930, 500, 1.1, -1) + glow(930, 380, 180, "#a8f0e0", .25)
    b += vgrad(0, 760, W, 140, "#0f1c18", "#060a08") + tufts(96, 800, 900, 60, "#1a2e20", s=1.5)
    b += peasant(460, 850, 1.05, 1, "sit", "#a8402e", "#6a4a30", None, "down", "calm", "closed") + path("M600 840 q36 -40 80 0 Z", "#8a6a3a") + circ(630, 830, 8, "#6a4a22") + circ(650, 826, 8, "#7a5a2a")
    b += path("M345 780 l-6 -100 l22 -4 l8 104 Z", "#3a2a1c") + path("M338 680 l38 -26 l12 24 Z", "#8a8a92")
    b += glow(800, 400, 260, "#e0f0ff", .12)
    return b
