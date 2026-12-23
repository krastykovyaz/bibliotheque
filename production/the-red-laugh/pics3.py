"""Episode 3: the theatre, the dreams, the letter of the dead man, the last night (fragments XIV-XIX)."""
from redlib import *


def stage(top="#4a0f18"):
    b = vgrad(0, 0, W, 480, "#2a0a12", "#7a1a1c") + path("M0 0 L260 0 Q220 200 120 480 L0 480 Z", "#5a0e16") + path("M1600 0 L1340 0 Q1380 200 1480 480 L1600 480 Z", "#5a0e16") + rect(0, 470, W, 18, "#2a1410")
    return b + rect(0, 488, W, 412, "#0a0508")


@pic("theatre_rows")
def _():
    b = stage() + glow(800, 300, 700, "#ff6a3a", .3)
    b += head_row(540, 0, 1640, 17, 1.0, "#5a1620", 3) + head_row(640, -30, 1660, 15, 1.35, "#3a0e18", 7) + head_row(760, 10, 1660, 12, 1.8, "#220912", 11) + head_row(890, -20, 1700, 9, 2.4, "#10050a", 13)
    b += "".join(place(rect(-3, -40, 6, 40, "#c79a4a"), 150 + i * 300, 130) for i in range(5))
    return b + dust_vignette("#000", .5)


@pic("fire_vision")
def _():
    b = stage() + vgrad(0, 0, W, 900, "#ff5a1a", "#ff5a1a").replace('stop-opacity="1"', 'stop-opacity=".0"') + glow(800, 380, 900, "#ff4a1a", .75)
    for i in range(14):
        x = 120 + i * 105
        b += path(f"M{x - 50} 500 C{x - 60} 380 {x - 10} 330 {x} 230 C{x + 20} 340 {x + 70} 380 {x + 50} 500 Z", "#ff7a2a", op(.85)) + path(f"M{x - 24} 500 C{x - 30} 420 {x} 390 {x + 4} 330 C{x + 16} 400 {x + 34} 430 {x + 26} 500 Z", "#ffd56a")
    b += head_row(640, 0, 1640, 15, 1.2, "#0a0407", 5) + head_row(780, -10, 1650, 12, 1.7, "#050204", 9)
    b += "".join(place(path("M0 0 L-30 -120 M0 0 L26 -130", "none", "#050204", 14), 90 + i * 140, 690 + (i % 2) * 30, .9) for i in range(11))
    b += place(soldier(0, 0, 1.3, "#07030a", rifle=False), 800, 560)
    return b


@pic("night_clouds_telegram")
def _():
    b = vgrad(0, 0, W, 560, "#2a2a3a", "#d8b04a") + "".join(ell(200 + i * 260, 250 + (i % 3) * 40, 230, 60, "#e0b850", op(.35)) for i in range(7))
    b += ground(560, "#1c1a22", "#08070a") + "".join(rect(x, 200, 20, 460, "#0a080c") + circ(x + 10, 190, 26, "#ffd070", op(.9)) + glow(x + 10, 190, 130, "#ffd070", .5) for x in (260, 1240))
    b += place(path("M-30 0 L-20 -90 L20 -90 L30 0 Z", "#050407") + circ(0, -112, 22, "#050407") + path("M-20 -80 L-80 -130", "none", "#050407", 14) + paper_sheet(-96, -146, 60, 80, -18), 640, 780, 1.7)
    b += place(paper_sheet(0, 0, 360, 460, -9) + "".join(rect(-150, -180 + k * 30, 300 - (k % 3) * 40, 12, "#3a3228") for k in range(10)) + rect(-150, -200, 300, 18, "#b3281f"), 1210, 740)
    return b + dust_vignette("#000", .5)


@pic("children_play")
def _():
    b = vgrad(0, 0, W, 620, "#9ac8e8", "#f2d6a0") + sun(1280, 200, 90, "#ffcf5a", "#fff0b0") + "".join(rect(40 + i * 230, 180 + (i * 53) % 90, 190, 440 - (i * 53) % 90, ["#c88a6a", "#b8a0a8", "#9ab0a0"][i % 3]) + "".join(rect(70 + i * 230 + 56 * (j % 3), 230 + (i * 53) % 90 + 84 * (j // 3), 34, 48, "#fff0c0") for j in range(6)) for i in range(7))
    b += ground(620, "#8a7a64", "#4a3c30") + path("M1000 0 L1600 0 L1600 700 Q1300 500 1000 0 Z", "#a8281c", op(.18))
    r = R(8)
    for i in range(9):
        x = 120 + i * 170 + r.uniform(-20, 20)
        b += place(child(0, 0, 1.0, "#2a1a24", "#3a2a36") + line(24, -90, 90, -150, "#2a1a24", 7), x, 820 + (i % 3) * 20, .75 + (i % 3) * .08, r.uniform(-6, 6), 1 - 2 * (i % 2))
    b += circ(800, 840, 20, "#c8281f")
    return b


@pic("small_hands_wall")
def _():
    b = vgrad(0, 0, W, 900, "#e8e0d0", "#b8b0a0") + vgrad(0, 0, W, 900, "#0a0810", "#0a0810").replace('stop-opacity="1"', 'stop-opacity=".55"') + glow(1100, 300, 520, "#cfd8ff", .45)
    b += rect(1010, 110, 220, 340, "#12182e") + rect(1010, 110, 220, 340, "none", 0, 'stroke="#0a0810" stroke-width="14"') + line(1120, 110, 1120, 450, "#0a0810", 10) + line(1010, 280, 1230, 280, "#0a0810", 10)
    b += place(ell(0, 0, 30, 14, "#050407") + circ(30, -6, 14, "#050407") + path("M-26 0 q-70 -20 -110 20 q-50 40 -90 -10", "none", "#050407", 5) + "".join(line(8 * i, 4, 8 * i - 8, 36, "#050407", 4) for i in range(-2, 3)), 620, 400, 2.2, -62)
    b += place(path("M-30 0 Q0 -50 30 0", "none", "#050407", 10), 440, 330, 1.2) + ground(760, "#2a2028", "#050407") + "".join(circ(300 + i * 140, 520 + 50 * math.sin(i), 6, "#fff", op(.5)) for i in range(8))
    return b + dust_vignette("#000", .5)


@pic("red_laugh_over_bed")
def _():
    b = room("#241420", "#0a060c", "#120a0e", 640, False) + glow(800, 260, 900, "#ff2a1a", .5) + laugh(800, 220, 1100, 280, "#d6281a", 1.0) + bed(430, 840, 1.9, "#4a1a22", "#d8d0c4")
    b += ell(800, 900, 620, 60, "#000", op(.4))
    return b + dust_vignette("#400", .55)


@pic("eighth_day_storm")
def _():
    b = vgrad(0, 0, W, 560, "#08060e", "#4a1c28") + "".join(ell(150 + i * 230, 120 + (i % 2) * 70, 300, 110, "#0c0a14", op(.9)) for i in range(8)) + path("M1000 0 L940 200 L1010 210 L900 420", "none", "#fff0c0", 6, op(.9)) + glow(900, 420, 260, "#ffe0c0", .4)
    b += ground(560, "#1c0c12", "#050304") + "".join(soldier(60 + i * 54, 700 + (i % 2) * 14, .52, "#08040a", shoulder=True) for i in range(6)) + "".join(soldier(1540 - i * 54, 700 + (i % 2) * 14, .52, "#08040a", flip=-1, shoulder=True) for i in range(6))
    b += "".join(circ(560 + i * 90, 660 - 80 * abs(math.sin(i)), 7, "#ffb05a", op(.9)) for i in range(9))
    b += "".join(line(1300 + 30 * i, 830, 1300 + 30 * i, 880, "#e8d8b0", 7) for i in range(8)) + line(1290, 850, 1550, 870, "#e8d8b0", 6)
    return b + dust_vignette("#000", .5)


@pic("phantom_ranks")
def _():
    b = vgrad(0, 0, W, 560, "#08060e", "#5a1a26") + ground(560, "#120a10", "#050304") + glow(800, 560, 700, "#a02a1c", .3)
    for k, (y, s, o) in enumerate(((600, .5, .18), (680, .75, .28), (780, 1.05, .42), (890, 1.5, .6))):
        b += f'<g opacity="{o}">' + marchers(y, 60, 1540, 14 - 2 * k, s, "#cfe0ff", 30 + k, shoulder=True) + "</g>"
    b += "".join(path(f"M{x} 470 Q{x + 140} 400 {x + 280} 470", "none", "#ffcf9a", 3, op(.5)) for x in (180, 700, 1180)) + sparks(8, 30, 0, W, 300, 600, "#ffd9a0")
    return b


@pic("grey_officer_clocks")
def _():
    b = room("#4a3a34", "#1c1412", "#24160f", 700, False)
    r = R(17)
    for i in range(12):
        x, y, rr = 130 + (i % 6) * 250, 150 + (i // 6) * 250, 70 + (i % 3) * 14
        a1, a2 = r.uniform(0, 6.28), r.uniform(0, 6.28)
        b += circ(x, y, rr + 10, "#1c1210") + circ(x, y, rr, "#f1e8d0") + "".join(line(x + (rr - 12) * math.cos(k / 12 * 6.283), y + (rr - 12) * math.sin(k / 12 * 6.283), x + (rr - 4) * math.cos(k / 12 * 6.283), y + (rr - 4) * math.sin(k / 12 * 6.283), "#1c1210", 3) for k in range(12))
        b += line(x, y, x + rr * .55 * math.cos(a1), y + rr * .55 * math.sin(a1), "#1c1210", 6) + line(x, y, x + rr * .8 * math.cos(a2), y + rr * .8 * math.sin(a2), "#1c1210", 4) + line(x, y + rr + 10, x, y + rr + 70, "#1c1210", 3) + circ(x, y + rr + 70, 12, "#c79a4a")
    b += place(path("M-60 0 Q-50 -150 0 -160 Q50 -150 60 0 Z", "#07050a") + circ(0, -196, 36, "#07050a") + path("M-36 -200 Q0 -250 36 -200 Q0 -226 -36 -200 Z", "#e8e4e8"), 800, 900, 1.8) + rect(660, 760, 280, 30, "#07050a")
    return b + dust_vignette("#000", .45)


@pic("two_hands")
def _():
    b = vgrad(0, 0, W, H, "#e8d8c8", "#a89480") + glow(800, 300, 700, "#fff4d8", .7) + vgrad(0, 0, W, H, "#10080c", "#10080c").replace('stop-opacity="1"', 'stop-opacity=".3"')
    b += place(path("M-60 0 Q-70 -170 0 -190 Q70 -170 60 0 Z", "#150d12") + circ(0, -228, 40, "#150d12"), 640, 900, 2.0)
    b += place(path("M-70 0 L-50 -280 Q0 -340 50 -280 L70 0 Z", "#2a1a22") + circ(0, -330, 38, "#2a1a22") + path("M-40 -280 Q-90 -330 -30 -420 M40 -280 Q90 -330 30 -420", "none", "#2a1a22", 22) + circ(-30, -424, 18, "#e0c8b0") + circ(30, -424, 18, "#e0c8b0"), 840, 900, 1.9)
    b += glow(800, 300, 160, "#ffe9b0", .8)
    return b


@pic("pen_by_night")
def _():
    b = room("#28201e", "#0c0a0c", "#160e0c", 640, False) + glow(800, 420, 700, "#ffd080", .4) + rect(0, 640, W, 260, "#2a1810") + rect(0, 630, W, 18, "#4a2a18")
    b += place(path("M0 0 L340 -440", "none", "#2a1c14", 14) + path("M340 -440 L350 -470 L330 -452 Z", "#c79a4a") + path("M0 0 L-20 24 L24 8 Z", "#b3140f"), 760, 700) + circ(758, 706, 7, "#b3140f")
    b += rect(980, 600, 110, 90, "#14101a", 10) + ell(1035, 604, 40, 10, "#6a0f0c") + "".join(paper_sheet(430 + i * 36, 780 + (i % 2) * 14, 520, 340, -4 + i * 5) for i in range(3)) + "".join(line(700 + 22 * i, 770, 700 + 22 * i, 730, "#f3ecdb", 3, op(.4)) for i in range(0))
    b += candle(1270, 650, 1.1) + path("M590 560 q10 -30 40 -10 q18 -34 40 0", "none", "#ffd9a0", 3, op(.5))
    return b + dust_vignette("#000", .5)


@pic("envelope_road")
def _():
    b = vgrad(0, 0, W, 520, "#9ab0c8", "#e8d6b0") + hills(520, 30, "#6a8a6a", 3) + hills(580, 24, "#486a4a", 5) + ground(600, "#5a4a3a", "#1c1610") + poly([(760, 600), (840, 600), (1500, 900), (60, 900)], "#7a6a52")
    for i, (x, y, s) in enumerate(((280, 560, 1.0), (1180, 540, .8), (1380, 570, 1.2), (640, 560, .6))):
        b += tree(x, y + 60, s * .9, "#2a1c14", "#2a4a34", None, 7 + i)
    b += rect(1360, 380, 14, 220, "#2a1c14") + place(rect(-50, -40, 100, 80, "#b3281f", 8) + rect(-34, -2, 68, 8, "#0c0808"), 1366, 400)
    b += place(paper_sheet(0, 0, 440, 290, -10) + rect(-200, -110, 120, 120, "none", 0, 'stroke="#b3281f" stroke-width="5"') + rect(140, -120, 70, 86, "#c8402a") + circ(110, -70, 52, "none", 'stroke="#2a2a3a" stroke-width="4" opacity=".7"') + "".join(rect(-190, 0 + k * 28, 300 - k * 40, 6, "#3a3228") for k in range(3)), 800, 700)
    return b + dust_vignette("#000", .3)


@pic("crows_sky")
def _():
    b = sky_red("#1c0710", "#7a1620", "#e0562a") + sun(1100, 330, 140) + crows(3, 90, 0, W, 20, 560, .7, 1.4) + hills(640, 22, "#0a0508", 4) + ground(660, "#12080c", "#040203")
    b += place(g(ell(0, 0, 26, 18, "#050304") + circ(22, -14, 12, "#050304") + poly([(30, -18), (62, -10), (30, -6)], "#050304") + poly([(-20, -4), (-60, 10), (-18, 10)], "#050304") + line(-4, 14, -4, 30, "#050304", 4) + line(10, 14, 10, 30, "#050304", 4), 0, 0, 1.0), 360, 800, 3.2)
    return b


@pic("photograph_card")
def _():
    b = vgrad(0, 0, W, H, "#4a3a2e", "#241a14") + place(rect(-290, -330, 580, 660, "#efe6d2", 6, 'stroke="#c8bc9e" stroke-width="3"') + rect(-250, -290, 500, 400, "#b8a888") + path("M-110 110 Q-100 -40 0 -60 Q100 -40 110 110 Z", "#3a2a30") + circ(0, -120, 54, "#3a2a30") + path("M-60 -130 Q0 -230 60 -130", "none", "#3a2a30", 26) + "".join(path(f"M{-230 + k * 20} {170 + (k % 2) * 4} l12 -14 l10 14 l12 -14", "none", "#3a2a40", 3, op(.8)) for k in range(0, 23, 2)) + "".join(path(f"M{-230 + k * 24} 220 q10 -16 20 0 t20 0", "none", "#3a2a40", 3, op(.7)) for k in range(0, 18, 2)), 800, 450, 1.25, -5)
    b += "".join(circ(1240 + i * 18, 640 + i * 70, 10, "#8ab0d8", op(.55)) for i in range(3)) + place(circ(0, 0, 10, "#d8506a") + "".join(circ(16 * math.cos(a), 16 * math.sin(a), 11, "#f4a8c0") for a in [i / 5 * 6.283 for i in range(5)]) + circ(0, 0, 8, "#ffcf3a"), 1250, 330, 1.4) + path("M1250 350 q-10 90 20 150", "none", "#4a7a44", 7)
    return b + dust_vignette("#000", .5)


@pic("crows_accuse")
def _():
    b = sky_red("#220810", "#9a2020", "#f09a48") + sun(800, 440, 250) + ground(700, "#150a0e", "#050304") + "".join(line(0, y, W, y + 20 * (1 if y < 300 else 0), "#050304", 3, op(.9)) for y in (210, 250, 290)) + rect(180, 560, W, 14, "#050304") + rect(180, 700, W, 10, "#050304")
    r = R(31)
    for i in range(18):
        x = 120 + i * 82 + r.uniform(-10, 10)
        yy = 560 if i % 2 else 252
        b += place(ell(0, 0, 26, 18, "#030203") + circ(22, -14, 12, "#030203") + poly([(30, -18), (50, -12), (30, -9)], "#030203") + poly([(-20, -4), (-52, 10), (-18, 10)], "#030203") + line(-4, 14, -4, 28, "#030203", 4) + line(10, 14, 10, 28, "#030203", 4), x, yy, 1.5, 0, 1 - 2 * (i % 2 == 0 and i % 3 == 0))
    b += place(man(0, 0, 1.0, "#030203"), 1250, 880, 1.2)
    return b + dust_vignette("#000", .4)


@pic("banner_square")
def _():
    b = vgrad(0, 0, W, 600, "#5a4a6a", "#d8a070") + "".join(rect(i * 230 - 20, 140 + (i * 41) % 120, 200, 500, ["#3a2a34", "#2a2430", "#3a2c2a"][i % 3]) for i in range(8)) + ground(640, "#2a2024", "#08060a")
    b += head_row(740, 0, 1640, 18, 1.2, "#08060a", 4) + head_row(860, -10, 1650, 12, 1.9, "#040306", 8)
    b += rect(1000, 330, 14, 400, "#08060a") + place(rect(0, 0, 620, 270, "#f3ecdb") + rect(0, 112, 620, 46, "#b3281f") + path("M0 0 Q150 -34 310 0 T620 0 L620 270 Q470 304 310 270 T0 270 Z", "#f3ecdb", op(.0)), 380, 190, 1.0, -4)
    b += place(rect(-14, -120, 28, 120, "#08060a") + circ(0, -150, 26, "#08060a") + path("M-14 -110 L-60 -200 M14 -110 L50 -210", "none", "#08060a", 14), 1007, 700, 1.3)
    return b + dust_vignette("#000", .45)


@pic("log_stacks_red")
def _():
    b = sky_red("#1c0810", "#8a1c1c", "#f06a2a") + glow(900, 520, 800, "#ff5a2a", .5) + ground(560, "#1c0e10", "#050304")
    for k, (x, y, w, h, c) in enumerate(((60, 640, 420, 380, "#3a1e18"), (560, 600, 300, 340, "#2a1814"), (960, 660, 460, 420, "#3a1e18"), (1340, 560, 300, 360, "#2a1814"))):
        b += rect(x, y - h, w, h, c) + "".join(circ(x + 20 + (i % int(w / 36)) * 36, y - 20 - (i // int(w / 36)) * 36, 15, "#7a3a24", op(.8)) for i in range(int(w / 36) * int(h / 36)))
    b += poly([(660, 560), (900, 560), (1180, 900), (360, 900)], "#2a0e10", op(.6)) + path("M0 860 L1600 860", "none", "#050304", 6) + place(soldier(0, 0, .55, "#050304", rifle=False, head_down=True), 780, 820, 1.0, 8)
    b += sparks(12, 50, 200, 1500, 100, 700, "#ffb25a") + ell(800, 120, 900, 70, "#1a0a0c", op(.55))
    return b + dust_vignette("#000", .4)


@pic("blind_streets")
def _():
    b = vgrad(0, 0, W, H, "#06040a", "#1a0a10") + glow(800, 420, 560, "#c02a1a", .5) + poly([(0, 0), (500, 260), (500, 700), (0, 900)], "#0b070d") + poly([(1600, 0), (1100, 260), (1100, 700), (1600, 900)], "#0b070d")
    b += poly([(500, 700), (1100, 700), (1700, 900), (-100, 900)], "#0d080e") + rect(500, 260, 600, 440, "#a02416", op(.85))
    for k in range(5):
        b += rect(40 + k * 90, 140 + k * 36, 40, 56, "#17101c") if False else ""
    b += "".join(rect(60 + k * 70, 220 + k * 40, 50, 70, "#150e18") for k in range(5)) + "".join(rect(1490 - k * 70, 220 + k * 40, 50, 70, "#150e18") for k in range(5))
    b += place(soldier(0, 0, .6, "#050304", rifle=False, rot=5), 800, 740, 1.0) + sparks(4, 30, 300, 1300, 200, 700, "#ffb25a")
    return b


@pic("match_dark")
def _():
    b = vgrad(0, 0, W, H, "#030204", "#0a0608") + glow(800, 470, 640, "#ffb040", .7)
    b += place(rect(-210, -270, 420, 540, "none", 20, 'stroke="#6a4a2a" stroke-width="22"') + rect(-190, -250, 380, 500, "#2a2a34", 14, op(.7)) + path("M-190 -80 L-30 -10 L-110 120 M-30 -10 L120 -190 M-30 -10 L190 140", "none", "#0a0608", 3, op(.9)) + path("M-190 -250 L-60 -240", "none", "#ffffff", 2, op(.4)), 800, 420, 1.0, -4)
    b += place(rect(-5, 0, 10, 220, "#e8d8b0") + path("M0 -110 C-38 -50 -26 -6 0 0 C26 -6 38 -50 0 -110 Z", "#ffb02a") + path("M0 -60 C-14 -24 -10 -4 0 -2 C10 -4 14 -24 0 -60 Z", "#fff0b0"), 800, 660, 1.4, 14)
    return b


@pic("kennel_window")
def _():
    b = vgrad(0, 0, W, 560, "#2a0a16", "#c8401f") + ground(560, "#220e12", "#080406") + rect(900, 360, 460, 300, "#1c1012") + poly([(880, 370), (1130, 240), (1380, 370)], "#120a0c")
    b += place(rect(-70, -120, 140, 120, "#2a1a14") + poly([(-86, -120), (0, -190), (86, -120)], "#1a100c") + rect(-26, -80, 52, 80, "#050304"), 440, 700, 1.7) + path("M440 700 q20 20 50 10 t60 14", "none", "#a0a8b0", 5) + path("M540 724 l36 8 l8 -10", "none", "#d8dce0", 6)
    b += windowframe(60, 40, 1480, 820, "#0a0608", (2, 2), 40) + rect(0, 0, 60, 900, "#0a0608") + rect(1540, 0, 60, 900, "#0a0608") + rect(0, 860, W, 40, "#0a0608") + rect(0, 0, W, 40, "#0a0608")
    return b + dust_vignette("#000", .45)


@pic("figure_in_chair")
def _():
    b = room("#3a2028", "#100810", "#160c0e", 660, False) + "".join(path(f"M{x} 0 L{x - 40} 660 L{x + 220} 660 L{x + 160} 0 Z", "#8a1e1c", op(.4)) for x in (150, 1150)) + glow(800, 400, 800, "#ff3a2a", .3)
    b += table(1000, 700, 520, "#1c1012") + "".join(place(rect(0, -34, 230, 34, "#3a2a2a"), 880 + (i % 2) * 16, 690 - i * 34, 1.0, (i % 3 - 1) * 2) for i in range(5)) + place(chair(0, 0, 1.0, "#0a0608") + path("M-60 -130 Q-60 -330 0 -350 Q60 -330 60 -130 Z", "#050304") + circ(0, -410, 44, "#050304"), 500, 880, 1.7) + rect(540, 100, 8, 760, "#ff3a2a", op(.35))
    b += poly([(120, 900), (380, 760), (380, 900)], "#1c1012")
    return b + dust_vignette("#000", .5)


@pic("red_field_window")
def _():
    b = vgrad(0, 0, W, 520, "#a01a14", "#e8502a") + ground(520, "#6a0e12", "#2a0608")
    for k in range(9):
        t = k / 9
        y = 530 + 370 * t ** 1.5
        n = 8 + k * 3
        for i in range(n):
            x = 800 + (i - n / 2) * (60 + 130 * t) + (k % 2) * 20
            b += ell(x, y, 12 + 34 * t, 6 + 14 * t, "#f4c6b8", op(.45))
    b += windowframe(90, 60, 1420, 780, "#0a0608", (2, 2), 44) + rect(0, 0, 90, 900, "#0a0608") + rect(1510, 0, 90, 900, "#0a0608") + rect(0, 840, W, 60, "#0a0608") + rect(0, 0, W, 60, "#0a0608")
    return b


@pic("pink_light")
def _():
    b = room("#d8a8a0", "#8a5a5a", "#b88a84", 640, False) + glow(800, 420, 900, "#ffd8d0", .6)
    for k in range(8):
        t = k / 8
        y = 660 + 240 * t ** 1.4
        for i in range(10 + k * 2):
            x = 800 + (i - (10 + k * 2) / 2) * (80 + 110 * t)
            b += ell(x, y, 14 + 28 * t, 6 + 12 * t, "#f8d8d0", op(.8))
    b += rect(560, 120, 480, 380, "#a01a14") + windowframe(560, 120, 480, 380, "#2a0e10", (2, 2), 20) + place(soldier(0, 0, 1.0, "#2a1418", rifle=False), 1250, 700, 1.5) + place(woman(0, 0, .55, "#2a1418"), 300, 700, 1.1)
    return b + dust_vignette("#400", .35)


@pic("red_laugh_window")
def _():
    b = vgrad(0, 0, W, H, "#06030a", "#0a0408") + vgrad(300, 80, 1000, 740, "#8a1c18", "#e8502a") + glow(800, 450, 700, "#ff4a2a", .6) + laugh(800, 330, 980, 300, "#ffe0b8", 1.0, glowing=False) + laugh(800, 340, 980, 300, "#2a0306", 1.0)
    b += windowframe(300, 80, 1000, 740, "#030204", (2, 2), 34) + rect(0, 0, 300, 900, "#030204") + rect(1300, 0, 300, 900, "#030204") + rect(0, 830, W, 70, "#030204") + rect(0, 0, W, 80, "#030204")
    b += place(man(0, 0, 1, "#08040a"), 170, 900, 1.5) + place(woman(0, 0, 1, "#08040a"), 1440, 900, 1.35) + place(child(0, 0, 1, "#08040a"), 1290, 900, 1.1)
    return b
