"""Pictures 18-25 and the covers: the night's end."""
from art_lib import *
from art_parts1 import *
from art_parts2 import *


def leshy(x, y, s=1.0):
    r = R(181)
    b = path("M-120 0 C-140 -160 -100 -300 -40 -380 C-10 -420 40 -420 70 -370 C130 -290 150 -150 124 0 Z", "#0a100e")
    b += "".join(path(f"M{r.uniform(-110, 110):.0f} {r.uniform(-300, -20):.0f} q{r.uniform(-14, 14):.0f} 40 {r.uniform(-8, 8):.0f} {r.uniform(50, 90):.0f}", "none", "#16201a", 6) for _ in range(40))
    b += path("M-110 -230 C-170 -250 -190 -330 -170 -400 M110 -230 C170 -250 200 -320 190 -390", "none", "#0a100e", 24)
    b += circ(-30, -330, 26, "#d8e8a0") + circ(36, -332, 26, "#d8e8a0") + ell(-30, -330, 6, 20, "#0a100e") + ell(36, -332, 6, 20, "#0a100e") + glow(3, -330, 120, "#c8e890", .25)
    return g(b, x, y, s)


def p18_leshy():
    b = vgrad(0, 0, W, H, "#050a14", "#0a1a26", "#10241e") + moon(1180, 170, 60) + stars(181, 50, 260)
    b += "".join(rect(x0, 0, w0, H, "#060c0c") for x0, w0 in ((40, 50), (190, 36), (1350, 54), (1500, 40)))
    r = R(182)
    for x0 in (60, 200, 1370, 1510):
        b += "".join(rect(x0 - 4 + r.uniform(0, 14), y0, r.uniform(8, 20), 5, "#d8d8d0", 0, op(.5)) for y0 in range(120, 800, 90))
    b += "".join(ell(r.uniform(0, W), r.uniform(0, 140), r.uniform(100, 200), r.uniform(50, 90), "#08181a") for _ in range(10))
    b += vgrad(0, 700, W, 200, "#0f1c18", "#060a08") + tufts(183, 720, 900, 80, "#1a2e20", s=1.6)
    b += rect(760, 80, 70, 800, "#08100f") + path("M760 300 C700 260 640 250 600 270 L610 290 C660 280 720 300 764 330 Z", "#08100f")
    b += leshy(900, 790, 1.35)
    b += ell(480, 850, 220, 28, "none", 'stroke="#2a3a2c" stroke-width="3" stroke-dasharray="14 10"') + peasant(300, 880, .6, 1, "stand", "#8a8a3a", "#5a4a30", None, "down", "sad", "open")
    return b


def p19_vanya():
    b = vgrad(0, 0, W, H, "#03050f", "#091030", "#1a2448") + milky(191, -18, 800, 300)
    r = R(192)
    for _ in range(14):
        cx, cy = r.uniform(100, 1500), r.uniform(60, 520)
        b += glow(cx, cy, 70, "#ffd870", .18)
        b += "".join(circ(cx + r.gauss(0, 26), cy + r.gauss(0, 20), r.uniform(1.8, 3.6), "#ffe28a", op(f"{r.uniform(.6, 1):.2f}")) for _ in range(26))
    b += stars(193, 80, 500)
    b += vgrad(0, 700, W, 200, "#141a14", "#080c08") + ridge(194, 690, 14, "#0b1216", bottom=900)
    b += fire(300, 830, .9, .8) + firelit(300, 830, 420, .22)
    b += vanya(830, 880, 1.8, 1, "up") + boy("fedya", 1180, 870, 1.0, -1, eyes="up", pose="recline") + boy("pavlusha", 1420, 890, .95, -1, eyes="up") + boy("kostya", 560, 890, .95, 1, eyes="up") + boy("ilyusha", 1030, 890, .95, -1, eyes="up")
    return b


def p20_river():
    b = night_sky(201, "#040716", "#0a1432", "#1e2f5c", 560, 160) + ridge(202, 530, 14, "#0a1216", bottom=600)
    b += water(540, 360, "#122042", "#060b1e", 8, True) + mist(620, 60, "#9ab0d8", .2, 9)
    b += vgrad(0, 700, W, 200, "#141c16", "#070b08") + path("M-40 900 L-40 700 C300 680 600 700 800 760 C1000 810 1300 840 1640 860 L1640 900 Z", "#101810")
    b += fire(260, 760, .55, .8) + boy("fedya", 190, 790, .35, 1, pose="recline") + boy("ilyusha", 130, 810, .32, 1, arms="chin") + boy("kostya", 360, 810, .3, -1)
    b += peasant(900, 850, .8, 1, "stand", "#b6a78a", None, None, "down", "calm", "open", "#e0b690", "#14110f") + path("M960 700 h50 q8 30 -6 46 h-40 q-14 -16 -4 -46 Z", "#2a2a32") + ell(985, 702, 25, 6, "#8a8a98")
    b += dog(1100, 830, .6, 1, "#e8e4d8", "#e8e4d8", "walk", True) + dog(1260, 850, .55, 1, "#e0dccf", "#e0dccf", "walk", True)
    b += reeds(203, 1250, 1600, 900, 40, "#050c0a", 300) + reeds(204, 0, 500, 900, 30, "#050c0a", 220)
    return b


def p21_feklista():
    b = vgrad(0, 0, W, 560, "#3a3a78", "#c0788a", "#f4b878") + glow(300, 560, 480, "#ffd090", .5)
    b += ridge(211, 540, 14, "#4a4a58", bottom=600) + water(540, 360, "#6a6a98", "#1a1a3a", 12, True)
    b += "".join(rect(60 + k * 130, 620 + (k % 2) * 30, 100, 6, "#f0c8a0", 3, op(.35)) for k in range(12))
    b += path("M-40 900 L-40 680 C300 640 800 640 1100 700 C1300 740 1500 800 1640 840 L1640 900 Z", "#44502c")
    for hx, hy, hs in ((300, 690, .8), (520, 700, .6), (1500, 840, 1.2)):
        b += path("M-60 0 C-56 -80 -26 -120 0 -126 C26 -120 56 -80 60 0 Z", "#c8a24c", None, 0, "") .replace("<path", f'<path transform="translate({hx} {hy}) scale({hs})"')
    b += reeds(213, 0, 300, 700, 24, "#1a2a18", 160)
    # Feklista lies on the bank where he drowned; her trough stands on the ground; his little cap floats on the water
    b += ell(900, 840, 300, 20, "#000", op(.25)) + path("M640 830 C700 800 900 790 1100 810 C1180 820 1180 850 1100 856 L700 860 C640 860 620 846 640 830 Z", "#8a3a3a")
    b += circ(620, 806, 36, "#e4b890") + path("M584 802 Q586 764 626 766 Q660 770 656 806 Q636 788 584 802 Z", "#c8a0a0") + path("M600 812 q8 8 16 0", "none", INK, 3) + path("M610 830 q12 8 24 0", "none", "#8a3a2a", 3)
    b += limb([(1060, 816), (1180, 780), (1260, 760)], "#8a3a3a", 18, "#e4b890", 12) + rect(1320, 790, 120, 46, "#6a4a2a", 10) + ell(1380, 790, 56, 10, "#3a2616")
    b += ell(760, 640, 60, 10, "#9ab0f0", op(.5)) + g(path("M-28 0 C-28 -26 28 -26 28 0 Z", "#c8a070") + rect(-30, -2, 60, 7, "#8a5a30", 3), 760, 636)
    b += tufts(214, 850, 900, 40, "#2c3a20", s=2)
    return b


def p22_voice():
    b = night_sky(221, "#040716", "#0a1432", "#1e2f5c", 520, 170) + ridge(222, 500, 12, "#0a1216", bottom=560)
    b += water(520, 380, "#122042", "#060b1e", 13, True) + mist(600, 50, "#9ab0d8", .2, 14)
    # a pale face under the water, a boy's voice: gentle, not frightening
    b += circ(520, 700, 90, "#d0e0f8", op(.12)) + ell(494, 690, 8, 5, "#0a1020", op(.35)) + ell(546, 690, 8, 5, "#0a1020", op(.35)) + path("M500 730 q20 12 40 0", "none", "#0a1020", 4, op(.3))
    b += "".join(ell(520, 700, 60 + k * 50, 12 + k * 8, "none", f'stroke="#9ab8f0" stroke-width="3" opacity="{.45 - k * .13:.2f}"') for k in range(3))
    b += vgrad(0, 760, W, 140, "#141c16", "#070b08") + path("M700 900 L900 760 C1100 740 1300 770 1640 760 L1640 900 Z", "#101810")
    b += boy("pavlusha", 1130, 830, 1.5, -1, arms="hold", mouth="open", pose="crouch") + path("M900 690 h56 q8 30 -6 46 h-44 q-14 -16 -6 -46 Z", "#2a2a32") + ell(928, 692, 28, 6, "#8a8a98")
    b += dog(1400, 840, .7, -1, "#e8e4d8", "#e8e4d8", "walk", True) + reeds(223, 600, 880, 780, 30, "#050c0a", 200) + reeds(224, 1280, 1600, 900, 40, "#050c0a", 330) + reeds(225, 0, 400, 900, 40, "#050c0a", 300)
    return b


def p23_night():
    b = night_sky(231, "#030510", "#080f28", "#18264a", 640, 220) + moon(260, 520, 26, "#e8dcc0")
    b += ridge(232, 600, 14, "#0a1216", bottom=900) + vgrad(0, 640, W, 260, "#141c16", "#070b08")
    b += "".join(bird(450 + k * 170, 200 + (k % 3) * 60 - k * 8, .55 + (k % 2) * .15, "#9aa4c8", 1) for k in range(7))
    b += horse(1300, 700, .8, -1, "#2a2018", "lie") + horse(190, 690, .7, 1, "#33281e", "lie")
    b += fire(800, 790, .6, .7) + firelit(800, 790, 420, .2)
    b += lying("fedya", 560, 840, 1.15, 1, "closed") + lying("ilyusha", 1010, 860, 1.1, -1, "closed") + lying("pavlusha", 1220, 840, 1.1, -1, "closed") + boy("kostya", 700, 870, 1.0, 1, eyes="closed", mouth="sad", arms="knees") + vanya(900, 890, 1.0, 1, "closed")
    b += dog(1120, 820, .55, -1, "#e8e4d8", "#e8e4d8", "walk", True) + tufts(233, 880, 900, 30, "#0a100a", s=2)
    return b


def p24_dawn():
    b = vgrad(0, 0, W, 620, "#222c58", "#6a7aa8", "#e8c4b8") + stars(241, 24, 200) + glow(1200, 600, 520, "#ffd8b8", .35)
    b += ridge(242, 570, 16, "#4a5a78", bottom=700) + ridge(243, 620, 14, "#3a4a58", bottom=900) + vgrad(0, 640, W, 260, "#3a4a46", "#1c2420") + mist(650, 80, "#e8eef8", .38, 15) + mist(720, 80, "#e8eef8", .25, 16)
    b += horse(1180, 690, .7, -1, "#3a2a22", "lie") + horse(260, 700, .6, 1, "#2a2018") + willow(100, 640, .9, "#26323a", 9)
    b += path("M780 800 q-14 -50 12 -90 q26 -40 4 -90", "none", "#b8bcc8", 14, op(.4)) + ell(790, 826, 90, 22, "#241a14") + ell(790, 822, 60, 12, "#7a3a20", op(.7)) + circ(770, 818, 6, "#ff8a2a", op(.8))
    b += lying("fedya", 460, 860, 1.15, 1, "closed") + lying("ilyusha", 640, 880, 1.0, 1, "closed") + lying("kostya", 1020, 880, 1.0, -1, "closed") + vanya(1130, 890, .95, -1, "closed")
    b += boy("pavlusha", 880, 870, 1.4, -1, arms="hold", mouth="calm", pose="sit")
    b += hunter(1440, 880, 1.0, -1) + dog(1330, 880, .6, -1) + tufts(244, 880, 900, 30, "#1c2a1c", s=2)
    return b


def p25_morning():
    b = vgrad(0, 0, W, 620, "#6aa0d8", "#f4c890", "#ffe0a0") + glow(1150, 600, 700, "#fff0b8", .85) + circ(1150, 590, 76, "#fff8d8")
    for k in range(9):
        a = math.radians(-170 + k * 20)
        b += path(f"M1150 590 L{1150 + 1400 * math.cos(a):.0f} {590 + 1400 * math.sin(a):.0f} L{1150 + 1400 * math.cos(a + .06):.0f} {590 + 1400 * math.sin(a + .06):.0f} Z", "#fff4c0", None, 0, op(.10))
    b += ridge(251, 580, 18, "#8a9a78", bottom=700) + church(300, 600, .8, "#f2eee0", "#4a6a62") + ridge(252, 630, 14, "#6a8a50", bottom=900)
    b += vgrad(0, 640, W, 260, "#7aa052", "#3a5a2c") + path("M-40 700 C300 660 700 670 1000 710 L1000 790 C600 760 200 770 -40 800 Z", "#8ab8e0") + mist(700, 60, "#fff", .5, 18, 1000)
    r = R(253)
    b += "".join(circ(r.uniform(0, W), r.uniform(700, 900), r.uniform(1.6, 3.4), "#fffbe8", op(f"{r.uniform(.5, 1):.2f}")) for _ in range(140))
    b += tufts(254, 760, 900, 70, "#4a7a30", s=1.5)
    b += rider(1480, 780, .6, -1, "#c44a36", "#3a2a1c", "#7a4a2a") + rider(1330, 810, .65, -1, "#4a7ab0", "#d8c070", "#2a2018") + rider(1160, 840, .7, -1, "#e0d0a0", "#14110f", "#8a5a30") + horse(1000, 860, .6, -1, "#b4642e", "gallop", "#e6c47a")
    b += ell(1250, 860, 420, 30, "#f8e8b8", op(.35))
    b += hunter(330, 900, 1.0, 1) + dog(500, 900, .7, 1, pose="walk")
    return b


PICTURES = {"01_july_day": p01_july_day, "02_dusk_hill": p02_dusk_hill, "03_hollow": p03_hollow, "04_cliff": p04_cliff, "05_herd": p05_herd, "06_fire": p06_fire,
            "07_boys": p07_boys, "08_mill": p08_mill, "09_rusalka": p09_rusalka, "10_potatoes": p10_potatoes, "11_lamb": p11_lamb, "12_wolf": p12_wolf,
            "13_barin": p13_barin, "14_porch": p14_porch, "15_dove": p15_dove, "16_trishka": p16_trishka, "17_heron": p17_heron, "18_leshy": p18_leshy,
            "19_vanya": p19_vanya, "20_river": p20_river, "21_feklista": p21_feklista, "22_voice": p22_voice, "23_night": p23_night, "24_dawn": p24_dawn, "25_morning": p25_morning}


def cover(title_lines, size, author, sub):
    """3000x3000: the boys round the fire under the summer stars, framed like the other covers."""
    b = vgrad(0, 0, 3000, 3000, "#03050f", "#0a1232", "#1c2850", "#10161a")
    r = R(301)
    b += "".join(circ(r.uniform(0, 3000), r.uniform(0, 2000), r.uniform(1.4, 4.4), "#f4f6ff", op(f"{r.uniform(.3, 1):.2f}")) for _ in range(380))
    b += g(milky(302, -26, 800, 380), 700, 520, 1.9)
    b += g(ridge(303, 1900, 40, "#0a1216", bottom=3000, step=300), 0, 0, 1)
    b += rect(0, 2060, 3000, 940, "#121a14")
    b += g(horse_head(0, 0, 1.0, 1, "#3a2a22"), 420, 1960, 1.9) + g(horse_head(0, 0, 1.0, -1, "#c8c0b0"), 2620, 1940, 1.9)
    b += fire(1500, 2450, 4.2, 3.2)
    b += line(1250, 1580, 1470, 2180, "#2a1a10", 18) + line(1750, 1580, 1530, 2180, "#2a1a10", 18) + path("M1390 2020 h220 q26 100 -26 150 h-170 q-52 -50 -24 -150 Z", "#2a2a32") + ell(1500, 2024, 112, 22, "#8a8a98")
    b += boy("fedya", 620, 2640, 3.3, 1, pose="recline", mouth="smile") + boy("ilyusha", 980, 2860, 3.0, 1, arms="chin") + boy("kostya", 1980, 2880, 3.0, -1) + boy("pavlusha", 2300, 2640, 3.2, -1, arms="pointing", mouth="open", pose="crouch") + vanya(2700, 2840, 2.8, -1)
    b += firelit(1500, 2450, 1100, .16)
    b += vgrad(0, 0, 3000, 1180, "#03050f", "#080e28")
    b += ('<defs><linearGradient id="fade" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#080e28"/><stop offset="1" stop-color="#080e28" stop-opacity="0"/></linearGradient></defs>' + rect(0, 1176, 3000, 440, "url(#fade)"))
    b += "".join(circ(r.uniform(150, 2850), r.uniform(150, 1100), r.uniform(1.4, 4.2), "#f4f6ff", op(f"{r.uniform(.3, 1):.2f}")) for _ in range(160))
    b += rect(110, 110, 2780, 2780, "none", 24, f'stroke="{GOLD}" stroke-width="10"') + rect(150, 150, 2700, 2700, "none", 16, f'stroke="{GOLD}" stroke-width="3"')
    t = '<g font-family="Lora, Georgia, serif" text-anchor="middle">'
    t += f'<text x="1500" y="340" font-size="100" letter-spacing="30" fill="{GOLD}">{author}</text>'
    for k, line_ in enumerate(title_lines):
        t += f'<text x="1500" y="{640 + k * (size + 20)}" font-size="{size}" font-weight="700" fill="{CREAM}">{line_}</text>'
    t += rect(1270, 1050, 460, 7, GOLD) + rect(1370, 1082, 260, 3, GOLD) + f'<text x="1500" y="1210" font-size="80" letter-spacing="16" fill="{CREAM}" opacity=".85">{sub}</text></g>'
    return svg(b + t, 3000, 3000, vignette=False)
