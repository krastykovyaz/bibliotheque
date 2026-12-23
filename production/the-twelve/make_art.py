#!/usr/bin/env python3
"""Illustrations and covers for The Twelve: flat poster style, Petrograd in the winter of 1918: black, white and red.
No blood, no wounds and no body is shown. Run in this folder:  python3 make_art.py && python3 render.py"""
import math, os
import art_base
from art_base import *

BLK, NIGHT, SNOW, SH, RED, DRED = "#0d0f16", "#1b2030", "#eef0f4", "#b9c2d4", "#c22a24", "#7e1a1a"
COAT, COAT2, FAR, WARM = "#14151c", "#262a36", "#39415a", "#f2c46a"


def sky(a=BLK, b="#2a3044", w=W, h=H): return vgrad(0, 0, w, h, a, b)


def flakes(seed, n, w=W, h=H, k=1.0, o=(.35, .95)):
    r = R(seed)
    return "".join(circ(r.uniform(0, w), r.uniform(0, h), r.uniform(1.5, 5) * k, "#fff", op(f"{r.uniform(*o):.2f}")) for _ in range(n))


def streaks(seed, n, w=W, h=H, k=1.0, col="#e8ecf4"):
    r = R(seed)
    out = ""
    for _ in range(n):
        x, y, l = r.uniform(-200, w), r.uniform(0, h), r.uniform(60, 260) * k
        out += path(f"M{x:.0f} {y:.0f} q{l*.5:.0f} {-l*.02:.0f} {l:.0f} {l*.22:.0f}", "none", col, r.uniform(2, 6) * k, op(f"{r.uniform(.2, .7):.2f}"))
    return out


def city(base, seed, col="#10131c", lit=.12, w=W, k=1.0):
    r = R(seed)
    out, x = "", -20
    while x < w:
        bw, bh = r.uniform(130, 260) * k, r.uniform(150, 330) * k
        out += rect(x, base - bh, bw, bh + 4, col) + rect(x - 4, base - bh, bw + 8, 10 * k, SH, 3, op(".7"))
        for wy in range(int(base - bh + 34 * k), int(base - 50 * k), int(58 * k)):
            for wx in range(int(x + 22 * k), int(x + bw - 34 * k), int(46 * k)):
                out += rect(wx, wy, 18 * k, 30 * k, WARM if r.random() < lit else "#252b3c")
        x += bw + r.uniform(2, 14) * k
    return out


def ground(y, seed, col=SNOW, w=W, h=H, amp=18):
    r = R(seed)
    d = f"M0 {h} L0 {y} "
    for x in range(0, w + 200, 200):
        d += f"Q{x+100} {y + r.uniform(-amp, amp):.0f} {x+200} {y + r.uniform(-amp, amp)/2:.0f} "
    return path(d + f"L{w+200} {h} Z", col)


def drift(x, y, rx, ry): return path(f"M{x-rx} {y} C{x-rx*.6} {y-ry} {x-rx*.1} {y-ry*1.2} {x+rx*.25} {y-ry*.7} C{x+rx*.6} {y-ry*.5} {x+rx*.8} {y-ry*.1} {x+rx} {y} Z", SNOW) \
    + path(f"M{x-rx*.3} {y} C{x} {y-ry*.6} {x+rx*.5} {y-ry*.4} {x+rx} {y} Z", SH, e=op(".55"))


def lamp(x, y, s=1.0):
    return glow(x, y - 330 * s, 190 * s, o=.6) + line(x, y, x, y - 320 * s, COAT, 12 * s) + rect(x - 20 * s, y - 366 * s, 40 * s, 48 * s, WARM, 5) \
        + poly([(x - 30 * s, y - 366 * s), (x, y - 396 * s), (x + 30 * s, y - 366 * s)], COAT)


def man(x, y, s=1.0, rifle=True, lean=6, coat=COAT, hat="cap", flip=1, head=0):
    """A walking figure; (x, y) is the ground between the feet; about 300 px tall at s=1."""
    b = line(-18, -110, -52, -6, coat, 30) + line(14, -110, 46, -6, coat, 30) + line(-58, -6, -34, -6, BLK, 18) + line(40, -6, 68, -6, BLK, 18)
    if rifle:
        b += line(-52, -130, 26, -340, "#3b2a22", 13) + line(16, -314, 42, -384, "#8d96a8", 5)
    b += path("M-40 -232 Q0 -256 38 -232 L58 -86 Q0 -68 -56 -86 Z", coat) + (line(-30, -220, 36, -130, "#050608", 9) if rifle else "")
    b += line(-34, -216, -54, -132, coat, 22) + line(32, -216, 58, -146, coat, 22) + circ(-54, -126, 11, SKIN) + circ(58, -140, 11, SKIN)
    face = circ(4, -268, 28, SKIN)
    if hat == "cap":
        face += path("M-28 -276 Q2 -314 36 -282 L48 -274 L-28 -268 Z", "#2d303c") + circ(12, -286, 6, RED)
    elif hat == "fur":
        face += ell(4, -290, 36, 22, "#4a3428")
    elif hat == "scarf":
        face += path("M-32 -268 Q2 -326 38 -268 L34 -238 L-30 -238 Z", DRED)
    b += g(face, head * 22, head * 16)
    return g(path("M-70 2 Q0 14 80 2 Z", SH, e=op(".8")) + f'<g transform="rotate({lean})">{b}</g>', x, y, s, flip)


def banner_text(x, y, t, size, fill=DRED):
    return text(x, y, t, size, fill, 'text-anchor="middle" font-weight="700" letter-spacing="2"')


def dog(x, y, s=1.0, col="#8a7460", flip=1):
    b = path("M-90 -70 Q-30 -112 50 -92 L60 -52 Q-10 -36 -82 -48 Z", col) + path("M-86 -64 Q-118 -40 -84 -6", "none", col, 11)
    b += "".join(line(a, -52, a + d, 0, col, 13) for a, d in ((-70, -6), (-48, 8), (28, -4), (48, 10)))
    b += path("M42 -92 Q62 -130 96 -112 L132 -92 Q134 -76 108 -76 L66 -62 Z", col) + poly([(62, -116), (66, -146), (84, -118)], col) + circ(94, -102, 5, BLK) + circ(131, -89, 6, BLK)
    return g(path("M-100 4 Q0 14 90 4 Z", SH) + b, x, y, s, flip)


def flag(x, y, s=1.0, w=330, h=190, pole=True):
    p = line(x, y + 420 * s, x, y - 10, "#4a2c22", 13 * s) if pole else ""
    return p + path(f"M{x} {y} C{x+w*.3*s:.0f} {y-60*s:.0f} {x+w*.6*s:.0f} {y+55*s:.0f} {x+w*s:.0f} {y-5*s:.0f} L{x+(w-50)*s:.0f} {y+h*.55*s:.0f} L{x+w*s:.0f} {y+h*s:.0f} "
                    f"C{x+w*.6*s:.0f} {y+(h+60)*s:.0f} {x+w*.3*s:.0f} {y+(h-55)*s:.0f} {x} {y+h*s:.0f} Z", RED)


def p_wind():
    b = sky() + city(640, 1) + ground(640, 2) + flakes(3, 260)
    b += line(130, 110, 130, 660, COAT, 14) + line(1470, 140, 1470, 660, COAT, 14) + path("M130 130 Q800 230 1470 160", "none", SH, 5)
    b += path("M290 180 C600 130 940 270 1310 192 L1290 322 C950 395 610 262 312 310 Z", "#efe6d2") + banner_text(800, 275, "ВСЯ ВЛАСТЬ УЧРЕДИТЕЛЬНОМУ СОБРАНИЮ!", 32)
    b += man(520, 790, .9, False, 18, "#3a2e3c", "scarf") + man(1120, 830, 1.05, False, -10, "#2c2a30", "fur", -1) + drift(250, 900, 330, 130) + drift(1420, 900, 360, 110)
    return b + streaks(4, 90)


def p_twelve():
    b = sky(NIGHT, "#4a2a34") + city(560, 5) + ground(560, 6, "#d6dae4") + glow(260, 640, 260, "#ff8a3a", .85) + glow(1380, 620, 230, "#ff8a3a", .75)
    for x, s in ((260, 1.0), (1380, .85)):
        y = 680 if x == 260 else 650
        b += g(path("M-45 0 Q-55 -60 -15 -110 Q-10 -60 10 -90 Q55 -60 45 0 Z", "#e8602a") + path("M-22 0 Q-25 -40 0 -62 Q28 -38 22 0 Z", WARM) + line(-60, 6, 60, -8, COAT, 14), x, y, s)
    for i in range(6):
        b += man(330 + i * 185, 750, .82, True, 7)
    for i in range(6):
        b += man(230 + i * 200, 865, 1.02, True, 7, COAT2)
    return b + flakes(7, 200)


def p_guard():
    b = sky(BLK, "#3a1f28") + city(620, 8, lit=.2) + ground(620, 9)
    b += flag(820, 120, 1.0) + man(800, 800, 1.55, False, 4, "#2b2e26", "cap")
    b += man(420, 800, 1.3, True, 3, "#343228") + man(1190, 800, 1.3, True, 3, "#2a2c34", flip=-1)
    return b + flakes(10, 230)


def horse(x, y, s):
    c = "#2a1e1c"
    b = "".join(path(d, "none", c, 24) for d in ("M-80 -130 L-150 -60 L-130 0", "M-50 -130 L-70 -55 L-20 -12", "M90 -135 L160 -90 L215 -125", "M70 -130 L120 -50 L190 -30"))
    b += ell(10, -150, 118, 62, c) + path("M70 -190 Q120 -290 190 -300 L245 -250 Q225 -228 186 -250 Q165 -190 110 -125 Z", c)
    b += path("M95 -215 Q130 -300 190 -305 Q140 -270 128 -200 Z", BLK) + path("M-100 -175 Q-190 -200 -230 -125 Q-170 -160 -105 -130 Z", BLK) + circ(205, -275, 6, SNOW)
    b += path("M100 -210 Q190 -360 250 -250", "none", RED, 12)
    return g(b, x, y, s)


def sleigh(x, y, s):
    b = path("M-430 -40 Q-260 10 -20 -20 Q30 -28 20 -80", "none", "#8d96a8", 14)
    b += man(-120, -92, .62, False, -8, COAT, "cap") + man(-300, -86, .78, False, -12, "#4a4636") + man(-215, -86, .72, False, -12, DRED, "scarf")
    b += path("M-420 -170 Q-390 -60 -300 -60 L-70 -60 Q-20 -90 -10 -150 L-70 -120 L-340 -110 Z", "#3c1f22") + line(-60, -110, 230, -150, "#4a2c22", 10)
    b += glow(-12, -165, 110, o=.9) + circ(-12, -165, 15, WARM) + horse(230, 0, 1.0)
    return g(b, x, y, s)


def p_sleigh():
    b = sky(NIGHT, "#343c5a") + city(600, 11, lit=.25) + lamp(1480, 690, 1.0) + ground(600, 12)
    b += streaks(13, 60) + sleigh(880, 800, 1.3)
    return b + path("M0 815 Q200 760 420 812 L360 840 Q180 800 0 860 Z", SH) + flakes(14, 240)


def p_katya():
    b = sky("#2a1014", "#54242a")
    for x in range(60, 1600, 130):
        b += "".join(circ(x + (y // 130 % 2) * 65, y, 9, "#6e3036") for y in range(70, 900, 130))
    b += rect(1050, 110, 380, 470, "#101522", 6) + g(flakes(15, 70, 380, 470), 1050, 110) + line(1240, 110, 1240, 580, "#c79a4a", 12) + line(1050, 330, 1430, 330, "#c79a4a", 12) + rect(1040, 100, 400, 490, "none", 6, 'stroke="#c79a4a" stroke-width="18"')
    b += rect(0, 760, 1600, 140, "#3a2418") + glow(330, 520, 330, o=.85) + rect(300, 560, 60, 200, "#c79a4a", 8) + path("M230 560 L430 560 L390 440 L270 440 Z", WARM)
    face = path("M620 300 Q640 130 800 140 Q980 130 985 330 Q1010 480 930 540 L660 530 Q590 460 620 300 Z", "#3a2016")
    face += path("M610 900 Q630 620 800 590 Q970 620 1000 900 Z", RED) + rect(765, 500, 70, 120, SKIN) + path("M700 610 Q800 690 900 610 Q860 590 800 590 Q740 590 700 610 Z", SKIN)
    face += ell(800, 390, 138, 165, SKIN) + path("M660 350 Q690 190 820 205 Q940 210 945 370 Q880 260 790 265 Q720 270 660 350 Z", "#3a2016")
    face += path("M725 370 Q750 352 775 370", "none", INK, 8) + path("M825 370 Q850 352 875 370", "none", INK, 8) + circ(750, 388, 9, INK) + circ(850, 388, 9, INK)
    face += circ(715, 440, 30, "#e07a6a", op(".55")) + circ(885, 440, 30, "#e07a6a", op(".55")) + path("M755 470 Q800 505 848 468", "none", DRED, 14) + circ(682, 462, 12, WARM) + circ(918, 462, 12, WARM)
    face += "".join(circ(800 + 100 * math.cos(a), 590 + 75 * math.sin(a), 10, SNOW) for a in [math.pi * k / 14 for k in range(1, 14)])
    return b + face


def p_shots():
    b = sky(BLK, "#353c58") + city(580, 16) + ground(580, 17)
    b += sleigh(1430, 690, .62) + streaks(18, 160, k=1.3)
    for x, s in ((230, 1.25), (460, 1.12), (660, .98)):
        b += man(x, 860 - (x - 230) * .25, s, False, 12) + line(x + 10 * s, 640 - (x - 230) * .25, x + 190 * s, 575 - (x - 230) * .25, "#3b2a22", 12 * s)
        b += glow(x + 205 * s, 570 - (x - 230) * .25, 70 * s, "#ffd27a", .95)
    return b + flakes(19, 320, k=1.3)


def p_killer():
    b = sky(NIGHT, "#3b4058") + city(560, 20, "#171b28") + ground(560, 21, "#d3d8e4")
    for i in range(11):
        b += man(470 + i * 105, 660 - (i % 2) * 14, .58, True, 7, "#1d2130")
    b += man(330, 880, 1.75, True, 14, COAT, "cap", head=1) + path("M330 450 Q390 490 440 455 L455 505 Q390 535 325 495 Z", "#6c6f7c")
    return b + flakes(22, 240)


def p_dreary():
    b = sky("#12141c", "#2c2a34") + rect(0, 0, 1600, 900, "#241c1e", 0, op(".55"))
    b += rect(980, 90, 420, 450, "#141a2a") + g(flakes(23, 90, 420, 450), 980, 90) + line(1190, 90, 1190, 540, "#5a3a26", 16) + line(980, 300, 1400, 300, "#5a3a26", 16) + rect(970, 80, 440, 470, "none", 0, 'stroke="#5a3a26" stroke-width="24"')
    b += rect(0, 760, 1600, 140, "#2b1d16") + glow(330, 500, 360, o=.7) + rect(316, 520, 28, 110, "#e8dcc0") + path("M330 520 Q310 490 330 455 Q352 492 330 520 Z", WARM)
    b += path("M520 900 Q530 560 720 520 Q900 560 930 900 Z", "#2b2e26") + ell(725, 430, 88, 100, SKIN) + path("M630 400 Q660 290 760 310 Q840 320 838 390 L870 410 L640 400 Z", "#2d303c")
    b += path("M675 430 L715 436", "none", INK, 9) + path("M750 436 L790 430", "none", INK, 9) + path("M695 492 Q730 478 765 492", "none", INK, 8)
    b += path("M560 700 Q500 620 600 520 L660 455", "none", "#2b2e26", 62) + circ(655, 462, 30, SKIN)
    b += rect(200, 640, 1100, 40, "#6b4630", 6) + rect(250, 680, 30, 100, "#4a2c22") + rect(1220, 680, 30, 100, "#4a2c22")
    r = R(24)
    b += "".join(ell(r.uniform(820, 1100), r.uniform(626, 640), 9, 5, BLK) for _ in range(60)) + rect(360, 628, 140, 14, "#4a2c22", 6)
    return b


def p_old_world():
    b = sky(BLK, "#283048") + city(600, 25, lit=.04)
    b += rect(1180, 200, 110, 400, "#1a1f2e") + poly([(1170, 200), (1235, 50), (1300, 200)], "#1a1f2e") + circ(1235, 270, 34, "#d8d2bc")
    b += ground(600, 26) + lamp(280, 760, 1.2)
    b += man(760, 800, 1.55, False, 2, "#262028", "fur") + rect(728, 395, 100, 46, "#4a3428", 20) + dog(1010, 830, 1.15, "#77685a", -1)
    return b + flakes(27, 160)


def p_blizzard():
    b = sky("#3a4258", "#aab2c4") + g(city(620, 28, "#2c3348"), e=op(".55")) + ground(640, 29)
    for i, (x, s) in enumerate(((250, .7), (480, .95), (760, 1.3), (1060, .9), (1330, .75))):
        b += g(man(x, 820 if s > 1 else 720 + 60 * s, s, True, 16), e=op("1" if s > 1 else ".6"))
    for k in range(5):
        b += path(f"M{-100+k*60} {200+k*130} C500 {20+k*150} 1000 {480+k*60} 1700 {120+k*160}", "none", "#fff", 46 - k * 5, op(".22"))
    return b + streaks(30, 260, k=1.4, col="#fff") + flakes(31, 420, k=1.3)


def p_forward():
    b = sky(NIGHT, "#4c2b36") + city(520, 32) + ground(520, 33, "#dfe3ec")
    b += poly([(690, 520), (910, 520), (1500, 900), (100, 900)], "#c6cdde")
    for i in range(4):
        b += man(720 + i * 55, 580, .42, True, 6) + man(640 + i * 105, 680, .68, True, 6)
    b += man(330, 880, 1.25, True, 8) + man(1270, 880, 1.25, True, 8, flip=-1) + flag(770, 160, .75) + man(775, 860, 1.15, False, 6, COAT2)
    return b + streaks(34, 90) + flakes(35, 200)


def rose(x, y, r, col="#fbfaf4"):
    return "".join(circ(x + r * .65 * math.cos(a), y + r * .65 * math.sin(a), r * .6, col, 'stroke="#c9cfdd" stroke-width="2"') for a in [k * 2 * math.pi / 5 for k in range(5)]) + circ(x, y, r * .45, "#e9e4d2")


def figure(x, y, s):
    """The one who walks ahead: a pale shape in the blizzard, seen from behind, with a red flag and a small crown of white roses."""
    b = glow(0, -250, 260, "#ffffff", .75) + flag(62, -470, .72, pole=False) + line(62, -475, 62, -110, "#4a2c22", 9)
    b += path("M-26 -282 Q0 -298 26 -282 Q70 -150 80 -6 Q0 14 -80 -6 Q-70 -150 -26 -282 Z", "#f7f6f0", e=op(".93")) + path("M22 -262 Q55 -235 64 -255", "none", "#f7f6f0", 22)
    b += circ(0, -322, 36, "#e8dfd2") + path("M-36 -322 Q0 -372 36 -322 Q48 -275 22 -268 L-22 -268 Q-48 -275 -36 -322 Z", "#b59a7c")
    b += "".join(rose(dx, dy, 13) for dx, dy in ((-34, -340), (-17, -354), (3, -359), (22, -353), (36, -339)))
    return g(b, x, y, s)


def p_ahead():
    b = sky("#1c2236", "#8d97b0") + g(city(560, 36, "#252c42", .05), e=op(".7")) + ground(560, 37, "#dde2ee")
    b += figure(980, 640, .95)
    for x, y, s in ((250, 850, 1.1), (430, 820, .98), (590, 795, .86)):
        b += man(x, y, s, True, 9)
    b += dog(130, 885, .8, "#5d5048") + drift(1430, 900, 380, 130)
    return b + streaks(38, 150, col="#fff") + flakes(39, 360)


PICTURES = {"01_wind": p_wind, "02_twelve": p_twelve, "03_guard": p_guard, "04_sleigh": p_sleigh, "05_katya": p_katya, "06_shots": p_shots,
            "07_killer": p_killer, "08_dreary": p_dreary, "09_old_world": p_old_world, "10_blizzard": p_blizzard, "11_forward": p_forward, "12_ahead": p_ahead}


def cover(title, author, sub, size):
    """3000x3000: twelve dark figures walk through the snow of Petrograd behind a red flag."""
    b = vgrad(0, 0, 3000, 3000, "#0d0f16", "#141826", "#3c2430", "#8a2a28") + flakes(40, 700, 3000, 2900, 2.0)
    b += city(2250, 41, "#0f121b", .08, 3000, 1.8) + ground(2250, 42, SNOW, 3000, 3000, 40)
    b += flag(1500, 1250, 1.7, 360, 210)
    for i in range(7):
        b += man(420 + i * 360, 2460, 1.4, True, 6, "#232838")
    for i in range(5):
        b += man(520 + i * 480, 2830, 1.85, True, 6)
    b += streaks(43, 130, 3000, 2900, 2.0)
    t = '<g font-family="Lora, Georgia, serif" text-anchor="middle">'
    t += f'<text x="1500" y="300" font-size="100" letter-spacing="30" fill="#e3c27a">{author}</text>'
    t += f'<text x="1500" y="720" font-size="{size}" font-weight="700" fill="#efe6d2">{title}</text>'
    t += rect(1270, 830, 460, 7, "#c79a4a") + rect(1370, 862, 260, 3, "#c79a4a") + f'<text x="1500" y="1000" font-size="88" letter-spacing="18" fill="#efe6d2" opacity=".85">{sub}</text></g>'
    return svg(b + t, 3000, 3000, vignette=False)


if __name__ == "__main__":
    os.makedirs("art", exist_ok=True)
    for name, f in PICTURES.items():
        art_base._ids[0] = 0
        open(f"art/{name}.svg", "w", encoding="utf-8").write(svg(f()))
    for fn, a in (("cover", ("The Twelve", "ALEXANDER BLOK", "A POEM · 1918", 380)), ("cover_ru", ("Двенадцать", "АЛЕКСАНДР БЛОК", "ПОЭМА · 1918", 360))):
        art_base._ids[0] = 0
        open(f"art/{fn}.svg", "w", encoding="utf-8").write(cover(*a))
    print(len(PICTURES), "pictures + 2 covers")
