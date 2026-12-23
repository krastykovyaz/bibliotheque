#!/usr/bin/env python3
"""The illustrations of The Toupee Artist: art/*.svg (1600x900) and the two covers (3000x3000). No violence is shown. Run in this folder."""
from art_base import *
from art_base import _ids


# a young, beardless man: art_base has no such head, so the hair is drawn here over a plain face
HEAD["young"], BUILD["young"] = 25, dict(sh=34, hip=28, leg=118, torso=104, belly=0)


def young(x, y, s=1.0, flip=1, coat="#3a4a6a", legs="#2d2b30", arm="down", hair="#3a2418"):
    hy = -(BUILD["young"]["leg"] + BUILD["young"]["torso"]) - 21
    b = man(0, 0, 1, 1, "young", coat, legs, "#1d1a1c", arm)
    b += path(f"M-21 {hy+8} C-32 {hy-42} 34 {hy-46} 31 {hy-6} C20 {hy-22} 2 {hy-12} -2 {hy-4} C-8 {hy-10} -14 {hy} -21 {hy+8} Z", hair)
    return g(b, x, y, s, flip)


def stars(seed, n=80, h=420, w=W, k=1.0):
    r = R(seed)
    return "".join(circ(r.uniform(0, w), r.uniform(0, h), r.uniform(1, 2.6) * k, "#f3ecd0", op(f"{r.uniform(.3, .9):.2f}")) for _ in range(n))


def snow(seed, n=300, w=W, h=H, k=1.0):
    r = R(seed)
    return "".join(circ(r.uniform(0, w), r.uniform(0, h), r.uniform(2, 5) * k, "#f2f4f8", op(f"{r.uniform(.35, .9):.2f}")) for _ in range(n))


def candle(x, y, s=1.0):
    return g(glow(0, -86, 150, "#ffc873", .7) + rect(-18, -10, 36, 10, "#a9812f", 4) + rect(-7, -62, 14, 54, "#f4efe0") + path("M0 -96 C12 -80 10 -68 0 -64 C-10 -68 -12 -80 0 -96 Z", "#ffd76a"), x, y, s)


def cross(x, y, s=1.0, col="#6a5238"):
    return g(rect(-9, -170, 18, 170, col) + rect(-48, -136, 96, 16, col) + rect(-26, -168, 52, 12, col) + poly([(-30, -72), (30, -52), (30, -40), (-30, -60)], col), x, y, s)


def pistol(x, y, s=1.0):
    return g(rect(0, -10, 110, 16, "#3a3a40", 4) + path("M0 -10 L-6 8 C-14 40 -36 46 -48 34 L-24 -10 Z", "#5a3a22") + path("M4 6 q14 22 30 0", "none", "#3a3a40", 4), x, y, s)


def coins(x, y, n, s=1.0):
    return "".join(ell(x + (k % 5) * 30 * s, y - (k // 5) * 9 * s, 16 * s, 7 * s, "#e8bc4a", 'stroke="#9a7420" stroke-width="2"') for k in range(n))


def count(x, y, s=1.0, flip=1, coat="#2f4a3a", arm="down"):
    b = man(0, 0, 1, 1, "stout", coat, "#e8e0d0", "#1d1a1c", arm)
    b += path("M-30 -200 L44 -112", "none", "#a03a34", 14) + circ(46, -186, 12, GOLD) + rect(-46, -204, 34, 12, GOLD, 4) + rect(30, -204, 30, 12, GOLD, 4)
    return g(b, x, y, s, flip)


def churchyard():
    b = vgrad(0, 0, W, H, "#8fb0c8", "#d8d8c4", "#e8cf9a") + clouds(3, 8, 30, 220, cols=("#f4efe0", "#e6e6e0"))
    # the grey ruins of the estate far off, and the church
    b += g(rect(-200, -120, 400, 120, "#8e8a84") + "".join(rect(x, -90, 30, 50, "#3a3634") for x in range(-170, 170, 60)) + poly([(-210, -118), (-150, -160), (60, -150), (90, -118)], "#6e6a66"), 1320, 560, 1.0)
    b += hill(560, "#8a9a68", 4) + rect(100, 300, 190, 300, "#ded6c4") + ell(195, 290, 80, 62, "#4a6a7a") + line(195, 232, 195, 180, GOLD, 8) + line(174, 204, 216, 204, GOLD, 8)
    b += rect(0, 620, W, 280, "#7d8f55") + "".join(cross(x, y, s, "#7a6a58") for x, y, s in ((470, 660, .6), (640, 640, .45), (1180, 670, .65), (1440, 720, .8)))
    b += willow(1360, 700, 1.7, 6) + ell(820, 800, 250, 52, "#6a7e44") + cross(1030, 800, 1.6)
    b += woman(760, 824, 1.25, 1, "#44485a", "#cfc9bc", "#e8e4da", arm="down", old=True) + man(580, 850, 1.35, 1, "boy", "#6a3b46", "#2d2b30") + flowers(9, 700, 980, 790, 830, 26)
    return b


def flowers(seed, x0, x1, y0, y1, n, cols=("#e8607a", "#f0d24a", "#efe6d2", "#b45aa8")):
    r = R(seed)
    out = ""
    for _ in range(n):
        x, y, c = r.uniform(x0, x1), r.uniform(y0, y1), r.choice(cols)
        out += line(x, y, x, y + 20, "#4f6c44", 3) + circ(x, y, 7, c) + circ(x, y, 3, "#8a5a1e")
    return out


def dressing_room():
    b = rect(0, 0, W, H, "#4a2e3a") + floor(730, "#4a3020", "#2e1d14")
    b += ell(1000, 360, 190, 250, "#a9812f") + ell(1000, 360, 166, 226, "#8aa0a8") + ell(960, 300, 50, 120, "#c4d4d8", op(.45))
    b += rect(780, 590, 460, 30, "#5a3a22", 6) + rect(800, 618, 22, 150, "#3a2414") + rect(1200, 618, 22, 150, "#3a2414")
    b += candle(830, 590, 1.3) + candle(1190, 590, 1.3) + "".join(rect(x, 560, 34, 30, c, 8) for x, c in ((900, "#d9556a"), (950, "#efe6d2"), (1000, "#c79a4a")))
    b += woman(640, 800, 1.5, 1, "#e8e0d4", None, None, "#8a6a44", arm="down")
    b += young(480, 850, 1.65, 1, arm="front")
    b += path("M596 505 l52 -18", "none", "#e8dcc0", 9) + rect(640, 478, 30, 14, "#3a2418", 3)
    b += rect(160, 180, 190, 420, "#8a3a42", 90, op(.9)) + path("M180 300 q75 50 150 0 M180 400 q75 50 150 0", "none", "#c79a4a", 6)
    return b


def theatre():
    b = rect(0, 0, W, H, "#2a1c2c") + rect(280, 100, 1040, 560, "#3a5a6a") + hill(520, "#4f7a5a", 7, 30, W, 660) + glow(800, 260, 360, "#fff0c0", .5)
    b += floor(660, "#8a6238", "#5a3a1c")
    for d, x in ((1, 250), (-1, 1350)):
        b += path(f"M{x} 60 L{x+d*230} 60 C{x+d*190} 340 {x+d*60} 420 {x+d*110} 700 L{x} 700 Z", "#8a2430")
    b += rect(200, 40, 1200, 80, "#8a2430") + "".join(path(f"M{x} 118 q60 60 120 0", "#8a2430") for x in range(200, 1390, 120)) + line(200, 116, 1400, 116, GOLD, 6)
    b += woman(780, 690, 1.5, 1, "#d8c8e0", None, None, "#c8a058", arm="down") + woman(1020, 670, 1.15, -1, "#e8a0a0", None, None, arm="down")
    b += rect(0, 700, W, 200, "#1c1018") + "".join(candle(x, 712, .8) for x in range(300, 1400, 180))
    b += "".join(circ(x, 860, 50, "#2e1e26") + ell(x, 940, 90, 60, "#2e1e26") for x in range(100, 1600, 190))
    return b


def pistols():
    b = rect(0, 0, W, H, "#54463a") + floor(720, "#3f2e1f", "#261a10")
    b += window(120, 110, 260, 330, vgrad(120, 110, 260, 330, "#1c2448", "#5a5a7a") + stars(11, 20, 300, 400), "#c9b795", "#6a2630")
    b += ell(1240, 330, 130, 180, "#a9812f") + ell(1240, 330, 110, 158, "#8aa0a8")
    b += armchair(740, 790, 1.6, 1) + seated(720, 800, 1.6, 1, "stout", "#4a5a3a", "#3a3430", "down")
    b += young(510, 862, 1.6, 1, arm="front") + path("M640 586 l60 -10", "none", "#e8e8ee", 10) + rect(612, 578, 36, 14, "#3a2418", 3)
    b += rect(1010, 620, 440, 28, "#6a4228", 6) + rect(1040, 646, 24, 170, "#3a2414") + rect(1400, 646, 24, 170, "#3a2414")
    b += pistol(1090, 602, 1.1) + pistol(1270, 602, 1.1) + coins(1070, 618, 4) + coins(1250, 618, 6) + candle(1420, 620, 1.3) + candle(930, 440, .1)
    return b


def horse(x, y, s=1.0, col="#4a3830", phase=0):
    dark = "#2e221c"
    legs = ((-90, -70, dark), (60, 80, dark), (-60, -30, col), (90, 120, col)) if phase == 0 else ((-90, -50, dark), (60, 100, dark), (-60, -90, col), (90, 70, col))
    b = "".join(line(a, -140, a + d, -30, c, 17) for a, d, c in legs) + path("M-120 -180 C-180 -200 -220 -160 -250 -176", "none", dark, 24)
    b += ell(-6, -160, 120, 52, col) + path("M58 -190 L124 -288 L160 -272 L120 -140 Z", col) + path("M124 -292 C158 -304 196 -262 212 -234 C202 -212 178 -218 158 -236 L130 -252 Z", col) + circ(158, -264, 5, "#e8e0d0") + path("M130 -288 l-4 -36 l26 28 Z", dark) + path("M66 -196 C40 -240 80 -280 126 -296", "none", dark, 18)
    return g(b, x, y, s)


def sledge_flight():
    b = vgrad(0, 0, W, H, "#0c1230", "#24346a", "#6a7aa4") + stars(21, 130, 460) + glow(1340, 150, 260, "#cfe0f0", .5) + circ(1340, 150, 48, "#f1f0de")
    b += hill(600, "#8a9ac0", 22) + "".join(fir(x, 620 + (x % 5) * 8, s, "#1c3038") for x, s in ((80, 1.3), (190, .9), (300, 1.1), (1380, 1.0), (1500, 1.4)))
    b += rect(0, 650, W, 250, "#c4d0e6") + hill(760, "#dce4f2", 23)
    b += horse(1220, 790, .95, "#3a2c26", 1) + horse(1110, 815, 1.05, "#5a4234") + horse(1180, 850, 1.1, "#4a3830", 1)
    b += path("M330 800 L880 800 C930 796 950 766 920 744", "none", "#1d1a1c", 12) + path("M360 640 C340 750 400 776 480 776 L820 776 C868 764 878 700 862 662 L780 668 L750 716 L470 718 C420 708 400 660 404 634 Z", "#6e2a2c")
    b += young(500, 800, .95, 1, "#6a5a48", arm="front") + circ(596, 640, 24, SKIN) + path("M560 640 C556 590 634 590 634 640 C610 620 580 624 578 660 Z", "#8a2c3a") + path("M556 660 C560 630 640 640 650 700 L660 776 L540 776 Z", "#8a6a48")
    b += man(790, 780, 1.0, 1, "peasant", "#33363c", arm="up", hat="cap") + path("M866 560 Q980 520 1200 570", "none", "#241a16", 5) + line(880, 740, 1090, 700, "#3a2418", 8)
    b += "".join(ell(x, y, 46, 16, "#eef2fa", op(.8)) for x, y in ((300, 790), (240, 760), (180, 800), (960, 830), (380, 830))) + snow(24, 240)
    return b


def clock_case():
    b = rect(0, 0, W, H, "#8a6a48") + "".join(line(0, y, W, y, "#6a4e32", 8) for y in range(80, 700, 90)) + floor(720, "#5a4028", "#38261a")
    b += window(90, 130, 250, 250, vgrad(90, 130, 250, 250, "#101a3a", "#40587a") + snow(31, 40, 400, 400, .7), "#c9b795")
    # the case of the tall clock, with its lattice
    b += rect(660, 90, 260, 700, "#4a2c18", 14) + rect(640, 74, 300, 40, "#5a3a22", 8) + circ(790, 200, 70, "#efe6d2") + line(790, 200, 790, 150, INK, 8) + line(790, 200, 826, 212, INK, 8)
    b += rect(694, 320, 192, 420, "#1c120c") + ell(790, 450, 46, 56, SKIN) + path("M744 440 C740 380 842 380 838 444 C820 410 760 410 744 440 Z", "#7a5632") + circ(774, 446, 6, INK) + circ(808, 446, 6, INK) + path("M778 478 q12 6 24 0", "none", "#a0503e", 4)
    b += "".join(line(x, 320, x + 60, 740, "#8a6438", 6, op(.85)) + line(x + 60, 320, x, 740, "#8a6438", 6, op(.85)) for x in range(694, 830, 48))
    b += man(1100, 862, 1.45, -1, "nikolai", "#2a2a34", arm="up") + path("M1060 512 C1046 570 1096 600 1130 560 C1120 540 1080 540 1060 512 Z", "#cfcbc4")
    b += rect(1280, 650, 280, 90, "#c9bda2", 30) + rect(1270, 730, 300, 40, "#5a3a22", 6) + table(400, 830, 1.6, "#cfc4a8", 220) + candle(400, 662, 1.2)
    return b


def calf(x, y, s=1.0, flip=1, col="#b4763e"):
    b = "".join(line(a, -70, a, -4, c, 15) for a, c in ((-46, "#8a5a2e"), (34, "#8a5a2e"), (-24, col), (56, col))) + ell(0, -84, 76, 40, col) + ell(-20, -94, 26, 18, "#efe6d2")
    b += path("M46 -100 L82 -144 L108 -124 L76 -74 Z", col) + ell(104, -142, 34, 24, col, 'transform="rotate(24 104 -142)"') + ell(124, -132, 16, 14, "#e8c8b0") + circ(104, -152, 4, INK) + ell(72, -154, 18, 8, col, 'transform="rotate(30 72 -154)"')
    return g(b, x, y, s, flip)


def calf_house():
    b = rect(0, 0, W, H, "#6a4e34") + "".join(rect(x, 0, 8, 700, "#543c28") for x in range(0, 1600, 140)) + floor(700, "#7a6030", "#54421e")
    b += window(1150, 120, 260, 260, vgrad(1150, 120, 260, 260, "#f0b060", "#ffe0a0") + circ(1240, 330, 50, "#fff4d0"), "#8a6a44") + glow(1280, 260, 460, "#ffcf80", .5)
    r = R(32)
    b += "".join(line(x := r.uniform(0, 1600), y := r.uniform(720, 890), x + r.uniform(-60, 60), y - r.uniform(2, 26), r.choice(("#dcbc64", "#c9a24a")), 4) for _ in range(380))
    b += woman(560, 838, 1.55, 1, "#4a6a9a", "#8aa0c4", "#c4d0e4", arm="down", old=True)
    b += woman(250, 850, 1.4, 1, "#4a5a7a", "#cfc9bc", None, "#ded8d0", arm="down")
    b += rect(432, 604, 22, 40, "#e8f0f0", 7, op(.9)) + calf(860, 850, 1.5, -1) + calf(1200, 860, 1.35, -1, "#8a5630") + calf(1440, 830, 1.1, -1, "#c9955a")
    return b


def the_letter():
    b = rect(0, 0, W, H, "#5a4430") + floor(730, "#5a4626", "#3a2c16")
    b += window(820, 90, 480, 480, vgrad(820, 90, 480, 480, "#6a5a8a", "#e88a5a", "#ffd080") + circ(1060, 500, 70, "#fff0c0") + rect(820, 470, 480, 100, "#4a3a2e") + "".join(rect(x, 420, 16, 150, "#4a3a2e") for x in range(830, 1300, 46)), "#c9b795")
    b += glow(1060, 420, 520, "#ffcf80", .4)
    b += woman(640, 850, 2.0, 1, "#4a6a9a", "#8aa0c4", None, "#ded8d0", arm="tray") if False else woman(640, 850, 2.0, 1, "#4a6a9a", "#8aa0c4", None, "#ded8d0", arm="down")
    b += path("M652 468 L740 500", "none", "#4a6a9a", 30) + poly([(722, 460), (830, 446), (846, 530), (738, 546)], "#f4efe0") + "".join(line(744, y, 818, y - 8, "#5a4a3a", 4) for y in (478, 496, 514)) + circ(736, 510, 18, SKIN)
    b += rect(1370, 520, 26, 260, "#5a3a22") + ell(1383, 520, 70, 18, "#8a6438") + "".join(line(1330 + k * 14, 510, 1440 - k * 8, 528, "#efe6d2", 4) for k in range(7)) + calf(240, 860, 1.2, 1)
    return b


def night_flacon():
    out = vgrad(880, 90, 420, 480, "#0c1430", "#2c4468") + stars(41, 40, 480, 1300) + circ(1200, 180, 38, "#f1f0de") + rect(880, 470, 420, 100, "#dce4f2")
    b = rect(0, 0, W, H, "#24202e") + floor(730, "#2a2228", "#161016") + window(880, 90, 420, 480, out, "#8a7a68")
    b += poly([(900, 730), (1280, 730), (1100, 900), (640, 900)], "#cfe0f0", op(.13))
    b += woman(780, 848, 1.9, 1, "#8a8ca4", None, "#d8d4ca", arm="down", old=True) + path("M790 470 L850 420", "none", "#8a8ca4", 30) + rect(842, 366, 30, 58, "#dceaea", 10, op(.9)) + rect(849, 350, 16, 20, "#8a6a44") + circ(850, 414, 17, SKIN)
    b += rect(120, 660, 440, 70, "#c9c6bd", 30) + rect(106, 720, 470, 30, "#30343f", 8) + ell(220, 646, 80, 36, "#e3e0d6") + circ(236, 622, 32, SKIN) + path("M204 620 C200 578 272 576 270 616 C250 600 224 602 204 620 Z", "#7a5632") + path("M230 622 q8 0 14 0", "none", INK, 4)
    b += path("M260 660 C360 620 470 636 560 668 L560 730 L262 730 Z", "#6a3b46")
    return b


PICTURES = {"01_grave": churchyard, "02_dressing": dressing_room, "03_theatre": theatre, "04_pistols": pistols, "05_flight": sledge_flight,
            "06_clock": clock_case, "07_calves": calf_house, "08_letter": the_letter, "09_night": night_flacon}


def cover(title, author, sub, size):
    """A candle-lit oval mirror, the hairdresser and the actress."""
    b = rect(0, 0, 3000, 3000, "#3a1e2e") + glow(1500, 2000, 1500, "#ffb060", .45)
    b += ell(1500, 1980, 700, 830, "#a9812f") + ell(1500, 1980, 640, 770, "#53708a") + ell(1300, 1650, 150, 420, "#9ab4c4", op(.3))
    b += woman(1640, 2900, 5.4, -1, "#e8e0d4", None, None, "#8a6a44", arm="down") if False else woman(1650, 2980, 4.6, -1, "#e8e0d4", None, None, "#8a6a44", arm="down")
    b += young(990, 3060, 4.7, 1, "#2f4068", arm="front") + rect(0, 2800, 3000, 200, "#2a1418") + candle(380, 2800, 5) + candle(2620, 2800, 5)
    txt = '<g font-family="Lora, Georgia, serif" text-anchor="middle">'
    txt += f'<text x="1500" y="300" font-size="100" letter-spacing="30" fill="#e3c27a">{author}</text>'
    txt += f'<text x="1500" y="690" font-size="{size}" font-weight="700" fill="{CREAM}">{title}</text>'
    txt += rect(1270, 790, 460, 7, GOLD) + rect(1370, 822, 260, 3, GOLD) + f'<text x="1500" y="960" font-size="88" letter-spacing="18" fill="{CREAM}" opacity=".85">{sub}</text></g>'
    return svg(b + txt, 3000, 3000, vignette=False)


if __name__ == "__main__":
    os.makedirs("art", exist_ok=True)
    for name, f in PICTURES.items():
        _ids[0] = 0
        open(f"art/{name}.svg", "w", encoding="utf-8").write(svg(f()))
    for fn, a in (("cover", ("The Toupee Artist", "NIKOLAI LESKOV", "A STORY · 1883", 270)), ("cover_ru", ("Тупейный художник", "НИКОЛАЙ ЛЕСКОВ", "РАССКАЗ · 1883", 240))):
        _ids[0] = 0
        open(f"art/{fn}.svg", "w", encoding="utf-8").write(cover(*a))
    print(len(PICTURES), "pictures + 2 covers")
