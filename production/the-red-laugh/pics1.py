"""Episode 1: the march, the battery, the wire, the tea under the tree, the hospital train (fragments I-V)."""
from redlib import *


@pic("march_sun")
def _():
    b = sky_red("#2a0b14", "#a6281e", "#f2893f") + sun(800, 330, 215, rays=True) + heat(380, 640, 12) + hills(560, 26, "#4a1418", 1) + hills(600, 22, "#2a0c12", 2)
    b += ground(620, "#3a1216", "#12070a") + marchers(690, 40, 1560, 17, .62, "#0d070b", 7, lean=2, rows=2) + marchers(770, 30, 1580, 9, 1.0, "#0b060a", 9, lean=3)
    return b + dust_vignette()


@pic("blue_wallpaper")
def _():
    b = room(WALL_BLUE, WALL_BLUE2, "#2b1d19", 650) + "".join(path(f"M{x} 40 q22 60 0 120 q-22 60 0 120 q22 60 0 120", "none", "#c9d6ee", 3, op(.28)) for x in range(70, W, 160))
    b += door(1180, 650, 200, 470, "#201417", ajar=True) + table(560, 640, 440, "#7a4a2a") + decanter(560, 622, 1.35)
    b += rect(530, 700, 56, 10, "#e9e0c8", e='transform="rotate(-8 558 705)"') + glow(560, 480, 380, "#fff3cf", .22)
    return b + dust_vignette("#b3270f", .62)


@pic("ghost_ranks")
def _():
    b = sky_red("#3a0d14", "#b0301f", "#f5a14a") + sun(1180, 230, 150) + heat(250, 600, 16, "#fff0c0", .16)
    for k, (y, s, o) in enumerate(((560, .5, .22), (620, .7, .35), (700, .95, .55))):
        b += f'<g opacity="{o}">' + marchers(y, 100 - k * 40, 1500, 12 - k * 2, s, "#f6d9bf", 20 + k, lean=1) + "</g>"
    b += ground(740, "#4c1a1c", "#190a0d") + ell(380, 840, 190, 54, "#241014") + place(soldier(380, 830, 1.35, "#09050a", rifle=False, head_down=True), 0, 0)
    return b + dust_vignette()


@pic("dark_pupils")
def _():
    b = vgrad(0, 0, W, H, "#120810", "#2a0c12") + glow(800, 450, 720, "#ff7a2a", .35)
    b += ell(800, 450, 560, 360, "#f3ead6") + circ(800, 450, 335, "#f08a1c") + circ(800, 450, 292, "#07040a") + circ(800, 450, 226, "#000")
    b += "".join(path(f"M{800 + 190 * math.cos(a)} {450 + 190 * math.sin(a)} L{800 + 280 * math.cos(a)} {450 + 280 * math.sin(a)}", "none", "#ff9a2c", 3, op(.5)) for a in [i / 18 * 6.283 for i in range(18)])
    b += circ(720, 360, 34, "#ffd9a0", op(.9)) + circ(900, 540, 16, "#ffd9a0", op(.7)) + path("M640 470 Q800 640 960 470", "none", "#ff5a2a", 5, op(.55))
    b += path("M240 450 Q500 120 800 90 Q1100 120 1360 450", "none", "#07040a", 14) + path("M240 450 Q500 790 800 810 Q1100 790 1360 450", "none", "#07040a", 14)
    return b + dust_vignette("#000000", .6)


@pic("battery")
def _():
    b = sky_red("#1f0912", "#8a1c1a", "#e56a2c") + sun(1230, 250, 130) + path("M0 560 Q400 520 800 560 T1600 540 L1600 900 L0 900 Z", "#1a0b10")
    for i, (x, f) in enumerate(((330, 1), (800, -1), (1250, 1))):
        b += cannon(x, 720 + i * 14, 1.25, BLK, f)
    b += "".join(path(f"M{x} 600 q{r_} -120 {-r_} -240 q{r_} -110 {r_} -230 q{-r_} -90 {r_} -200", "none", "#2a1418", 40, op(.5)) for x, r_ in ((150, 30), (960, -26), (1450, 22)))
    b += soldier(580, 790, 1.2, BLK, rifle=False, head_down=True) + soldier(1040, 800, 1.1, BLK, rifle=False) + sparks(5, 60, 0, W, 300, 760)
    return b + dust_vignette()


@pic("lamp_decanter")
def _():
    b = room(WALL_BLUE2, "#1c2850", "#241812", 650) + glow(700, 420, 560, "#ffe9a8", .22)
    b += nightwin(1130, 150, 300, 330, view="".join(line(1130 + i * 70, 180, 1430 - i * 50, 440 + i * 14, "#ff7a2a", 7, op(.8)) for i in range(4)), sk=("#0a0610", "#241020"))
    b += table(640, 640, 520, "#7a4a2a") + lamp_green(520, 612, 1.3) + decanter(740, 612, 1.5) + glow(740, 480, 130, "#ffd98a", .5)
    return b + dust_vignette("#000", .5)


@pic("first_rain")
def _():
    b = vgrad(0, 0, W, 620, "#46525e", "#8c97a3") + ground(600, "#4d4a47", "#1e1c1c") + hills(590, 20, "#39434c", 4)
    b += cannon(380, 760, 1.4, "#14141a") + cannon(1180, 720, 1.1, "#14141a", -1) + place(soldier(0, 0, 1.0, "#101015", rifle=False, head_down=True), 760, 840)
    b += place(rect(-150, -4, 300, 16, "#101015") + circ(-110, 34, 34, "none", 'stroke="#101015" stroke-width="8"') + circ(110, 34, 34, "none", 'stroke="#101015" stroke-width="8"'), 770, 700)
    b += sleet(8, 340) + ell(1000, 880, 220, 16, "#c8d0d8", op(.35)) + circ(1370, 300, 10, "#e8f0f8", op(.9))
    return b


@pic("red_laugh_born")
def _():
    b = sky_red("#1a0710", "#7c1620", "#e0502a") + sun(800, 360, 260) + laugh(800, 400, 900, 230, "#b3140f", .95) + hills(700, 18, "#210a10", 6) + ground(720, "#240b11", "#0a0408")
    b += marchers(790, 220, 1380, 14, .75, BLK, 3, lean=0) + soldier(790, 850, 1.35, BLK, rifle=False) + path("M760 770 L790 744", "none", BLK, 9)
    return b + dust_vignette("#400", .5)


@pic("wire_coils")
def _():
    b = sky_red("#220a14", "#a2281d", "#f08a3c") + sun(1180, 300, 150) + hills(600, 25, "#2a0b11", 8) + ground(620, "#30101a", "#0b0508")
    for i in range(7):
        b += line(120 + i * 230, 760, 120 + i * 230, 540, "#0b0508", 12) + line(120 + i * 230, 540, 150 + i * 230, 520, "#0b0508", 6)
    for k, (y0, y1, amp) in enumerate(((620, 640, 55), (710, 690, 70), (790, 790, 85), (860, 850, 70))):
        b += wire(-20, y0, 1620, y1, "#0a0509", 26, amp, 11 + k)
    return b + dust_vignette()


@pic("medal_cot")
def _():
    b = vgrad(0, 0, W, H, "#4a3a2a", "#241812") + "".join(line(x, 0, x - 60, H, "#2f2318", 4, op(.5)) for x in range(80, W, 160))
    b += glow(800, 360, 520, LAMP, .5) + line(800, 0, 800, 210, "#1a1208", 3) + lampada(800, 230, 1.0)
    b += place(rect(-190, -24, 380, 18, "#2a1f16") + rect(-180, -140, 14, 140, "#2a1f16") + rect(166, -140, 14, 140, "#2a1f16") + path("M-170 -140 Q0 -190 170 -140 L170 -90 L-170 -90 Z", "#6d6a5c"), 360, 780, 1.4)
    b += line(1140, 130, 1140, 300, "#c79a4a", 6) + path("M1100 300 L1140 360 L1180 300 Z", "#a1241b") + circ(1140, 400, 40, "#e6b84c") + circ(1140, 400, 26, "#c79a4a") + path("M1140 372 L1148 392 L1170 394 L1152 406 L1158 428 L1140 414 L1122 428 L1128 406 L1110 394 L1132 392 Z", "#f6dc8c")
    b += glow(1140, 400, 150, "#ffe08a", .45)
    b += ell(1100, 860, 80, 14, "#150f0a") + rect(1056, 790, 90, 70, "#6a6a6a", 6)
    return b + dust_vignette("#000", .5)


@pic("samovar_dusk")
def _():
    b = vgrad(0, 0, W, 640, "#d9b84a", "#7a6a3a") + path("M0 0 L1600 0 L1600 280 Q1000 200 400 300 Q150 340 0 260 Z", "#1c1814") + ground(640, "#3a3a28", "#14140c")
    b += tree(260, 700, 1.9, "#14100c", "#1d221a", None, 4) + table(900, 700, 420, "#6a3a2a") + samovar(900, 650, 1.5) + cup(760, 670, 1.0) + cup(1030, 668, 1.0) + circ(1080, 650, 16, "#e8d04a")
    for x, s, f in ((470, 1.15, 1), (1250, 1.25, -1), (1420, 1.0, -1)):
        b += soldier(x, 860, s, "#0d0a08", rifle=False, flip=f, head_down=True)
    b += path("M0 880 Q800 780 1600 880 L1600 900 L0 900 Z", "#0b0907", op(.6))
    return b


@pic("dark_circle")
def _():
    b = vgrad(0, 0, W, H, "#0d0d12", "#22201c") + ground(640, "#1c1a16", "#08080a") + samovar(800, 650, 1.35, False) + glow(800, 480, 300, "#c8b040", .12)
    r = R(9)
    for i in range(9):
        a = i / 9 * 6.283
        x, y = 800 + 420 * math.cos(a), 590 + 150 * math.sin(a)
        b += place(ell(0, -130, 40, 52, "#d9c64c", op(.55)) + path("M-52 0 Q-50 -80 0 -84 Q50 -80 52 0 Z", "#0a0a0c"), x, y, 1.0 + .25 * math.sin(a))
    b += path("M0 0 L1600 0 L1600 160 Q800 40 0 180 Z", "#050507") + ell(800, 130, 700, 60, "#050507", op(.8))
    return b


@pic("shadow_over_world")
def _():
    b = sky_night("#07050c", "#3a1218") + ground(700, "#150a0e", "#050304")
    b += path("M-50 -20 L1650 -20 L1650 360 C1500 250 1320 400 1120 330 C930 240 720 470 520 330 C340 220 170 380 -50 280 Z", "#020103") + path("M120 -20 L1480 -20 C1400 330 1100 560 800 470 C500 560 200 330 120 -20 Z", "#030204", op(.9))
    b += glow(800, 700, 700, "#c03018", .38) + tent(250, 740, 1.0, "#1a1218") + tent(560, 770, .9, "#1a1218") + tent(1340, 750, 1.05, "#1a1218", True)
    b += place(soldier(0, 0, 1.2, "#e07a3a", rifle=False), 880, 800) + path("M900 668 l50 -34 l12 14 l-48 36 Z", "#f0b24a") + sparks(4, 40, 600, 1200, 500, 800, "#ffb25a")
    return b


@pic("sleeping_tent")
def _():
    b = sky_night("#07060f", "#1c1530") + stars(5, 120, 480) + ground(640, "#1a1420", "#07050a") + tent(1000, 760, 2.4, "#1e1626", True)
    b += place(man(0, 0, 1.0, BLK), 650, 850) + lantern(730, 640, 1.3) + path("M700 560 L1020 520", "none", "#ffcf7a", 2, op(.3))
    b += place(soldier(0, 0, .6, "#0a0710", rifle=False), 360, 770) + tent(260, 800, .8, "#141018") + path("M0 880 L1600 880", "none", BLK, 4)
    return b


@pic("dark_train")
def _():
    b = sky_night("#060510", "#2a1018") + glow(800, 680, 760, "#a8301a", .26) + hills(560, 20, "#0e060b", 3) + ground(700, "#120a0d", "#050304")
    b += rect(0, 780, W, 10, "#2a1820") + train(180, 780, 1.55, 3, "#050304") + "".join(soldier(1020 + i * 90, 880, .65 + i * .03, "#050304", rifle=False, head_down=True) for i in range(5))
    b += glow(500, 770, 150, "#ff4a2a", .6) + rect(430, 772, 150, 14, "#c0301a", op(.7))
    return b


@pic("glow_beyond_hills")
def _():
    b = vgrad(0, 0, W, 560, "#140810", "#d8502a") + glow(800, 520, 900, "#ff5a2a", .6) + hills(520, 40, "#0a0408", 2) + hills(580, 30, "#050204", 6) + ground(600, "#0a0508", "#040203")
    b += rails(600, 560, -200, 1900, 800)
    b += "".join(circ(200 + i * 300, 560 + (i % 3) * 14, 120 + i * 8, "#ff4a1a", op(.12)) for i in range(5)) + train(1130, 700, .35, 2, "#030203", False)
    return b


@pic("groaning_sky")
def _():
    b = sky_red("#2a0c18", "#7a1620", "#d63c28") + ground(640, "#1a0a10", "#050304") + hills(640, 24, "#0c0509", 2)
    for k in range(7):
        r_ = 150 + k * 110
        b += path(f"M{800 - r_} 560 Q800 {560 - r_ * .75} {800 + r_} 560", "none", "#ffb08a", 5 - k * .4, op(f"{.5 - k * .06:.2f}"))
    b += path("M0 420 " + " ".join(f"q40 -30 80 0 t80 0" for _ in range(10)), "none", "#ffd9c0", 3, op(.25)) + path("M0 330 " + " ".join(f"q60 -40 120 0 t120 0" for _ in range(7)), "none", "#ffd9c0", 3, op(.18))
    b += lantern(520, 780, 1.5) + lantern(1080, 830, 1.2) + place(soldier(0, 0, 1.0, "#050304", rifle=False, head_down=True), 780, 800)
    return b + dust_vignette()


@pic("lanterns_field")
def _():
    b = vgrad(0, 0, W, 520, "#0a0610", "#7a1c1a") + hills(520, 20, "#09040a", 3) + ground(530, "#0e070b", "#030203")
    r = R(21)
    for i in range(26):
        x, y = r.uniform(80, 1520), r.uniform(560, 860)
        b += lantern(x, y, .6 + (y - 540) / 500, glo=.9) + (soldier(x + 24, y + 4, .5 + (y - 540) / 540, "#030203", rifle=False, head_down=True) if i % 3 == 0 else "")
    b += train(40, 580, .5, 3, "#050304", False)
    return b + dust_vignette("#400", .4)


@pic("raised_finger")
def _():
    b = sky_red("#22080f", "#8e1e1c", "#d9552a") + sun(420, 380, 190) + ground(700, "#220b10", "#08040a")
    s_ = place(man(0, 0, 1.0, BLK), 1050, 880, 1.9)
    b += s_ + place(path("M0 0 L80 -170", "none", BLK, 30) + path("M80 -170 L88 -270", "none", BLK, 16) + circ(80, -176, 20, BLK), 1050 + 36 * 1.9, 880 - 190 * 1.9, 1.5)
    b += place(soldier(0, 0, 1.15, "#0d0709", rifle=False, head_down=True), 560, 890)
    return b + dust_vignette()


@pic("alone_in_field")
def _():
    b = vgrad(0, 0, W, 560, "#0c0610", "#b8401f") + glow(1100, 540, 620, "#ff6a2a", .45) + ground(560, "#190a0e", "#050304") + hills(560, 12, "#0a0408", 7)
    b += train(100, 590, .3, 4, "#030203", False) + "".join(circ(140 + i * 28, 580, 4, "#ffcf7a", op(.9)) for i in range(9))
    b += "".join(path(f"M{x} 640 q60 -22 120 0", "none", "#2a1216", 3, op(.7)) for x in range(100, 1500, 220)) + place(soldier(0, 0, .75, "#030203", rifle=False, head_down=True), 1120, 760)
    b += path("M0 860 Q800 760 1600 860 L1600 900 L0 900 Z", "#030203", op(.5)) + path("M520 800 L1000 770", "none", "#2a1216", 5, op(.5))
    return b
