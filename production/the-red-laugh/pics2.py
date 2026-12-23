"""Episode 2: the field hospital, home, the brother, the manuscript, the empty house (fragments VI-XIII)."""
from redlib import *


def cot(x, y, s=1.0, sheet="#d9d0c0", frame="#2a2226", flat=False):
    """An iron hospital bed with a white sheet (empty or flat: no one is shown)."""
    b = rect(0, -46, 200, 10, frame) + rect(0, -46, 8, 50, frame) + rect(192, -46, 8, 50, frame) + rect(0, -96, 8, 52, frame) + path("M8 -62 Q100 -92 192 -62 L192 -46 L8 -46 Z", sheet) + rect(10, -80, 40, 18, "#efe8da", 5)
    return place(b, x, y, s)


@pic("own_uniforms")
def _():
    b = sky_red("#230a14", "#9a2a1e", "#f4a04a") + sun(800, 310, 150) + path("M0 560 Q400 600 800 640 Q1200 600 1600 560 L1600 900 L0 900 Z", "#1e0b10")
    b += "".join(soldier(80 + i * 62, 700 + (i % 3) * 20 - i * 3, .72, "#7c1a16", head_down=False, rot=2) for i in range(12)) + "".join(soldier(1520 - i * 62, 700 + (i % 3) * 20 - i * 3, .72, "#c4651c", head_down=False, rot=-2, flip=-1) for i in range(12))
    b += "".join(path(f"M{300 + k * 70} 420 Q800 {150 - k * 24} {1300 - k * 70} 440", "none", "#ffd9a0", 2.5, op(.4)) for k in range(4)) + circ(800, 770, 10, "#ffd9a0", op(.8))
    return b + dust_vignette()


@pic("ward_smoke")
def _():
    b = vgrad(0, 0, W, 640, "#5a5448", "#2e2a24") + vgrad(0, 640, W, 260, "#3a2c24", "#120c0a") + "".join(rect(120 + i * 300, 80, 150, 360, "#c8d4dc", e=op(.18)) for i in range(5))
    b += "".join(rect(120 + i * 300, 80, 150, 360, "none", 0, 'stroke="#1c1814" stroke-width="10"') for i in range(5))
    for i in range(6):
        b += cot(60 + i * 250, 640 + i * 4, .9 + .02 * i)
    b += cot(300, 880, 1.5) + place(man(0, 0, 1.0, "#0c0a0c"), 1180, 900, 1.45) + place(rect(-120, -24, 240, 12, "#0c0a0c"), 1180, 880)
    b += "".join(path(f"M{1130 + 24 * k} 520 c-60 -50 50 -80 10 -140 c-50 -60 70 -90 20 -150", "none", "#efe9f2", 14 - k * 3, op(.18)) for k in range(3)) + path("M1090 560 L1070 574", "none", "#c8a060", 5)
    return b + dust_vignette("#000", .5)


@pic("ward_whisper")
def _():
    b = room("#4a4238", "#201a16", "#1c1612", 660, False) + glow(520, 380, 560, "#ffd98a", .35) + lamp_green(520, 640, 1.2) + cot(180, 760, 2.4) + place(man(0, 0, 1.0, "#0b090b", beard=True), 940, 850, 1.55) + rect(0, 660, W, 4, "#0a0808")
    b += place(man(0, 0, 1.0, "#050405", beard=True), 1320, 700, 4.2, 0, 1).replace('<g ', '<g opacity="0.55" ', 1)
    b += path("M840 420 q-110 -20 -200 20 M860 450 q-130 6 -220 54", "none", "#f0e6c8", 3, op(.4))
    return b + dust_vignette("#000", .5)


@pic("wild_fires")
def _():
    b = sky_night("#0a0610", "#4a1218") + circ(1240, 200, 100, "#c8381f", op(.85)) + glow(1240, 200, 300, "#ff4a2a", .3) + hills(600, 40, "#10080c", 6) + ground(640, "#160a0e", "#050304")
    b += glow(700, 760, 520, "#ff7a2a", .7) + path("M640 800 q20 -90 60 -40 q20 -100 70 -20 q40 -60 50 60 Z", "#ffb23a") + path("M670 800 q10 -50 36 -20 q14 -50 40 0 q20 -30 24 30 Z", "#fff0a0")
    r = R(14)
    for i in range(8):
        a = i / 8 * 6.283
        x, y = 700 + 330 * math.cos(a), 800 + 70 * math.sin(a)
        b += place(path("M-24 0 L-14 -120 L14 -120 L24 0 Z", "#050304") + circ(0, -144, 22, "#050304") + path("M-14 -110 Q-70 -170 -60 -220 M14 -110 Q70 -190 50 -240", "none", "#050304", 16), x, y, .8 + .2 * math.sin(a), r.uniform(-8, 8))
    b += "".join(place(ell(0, 0, 52, 20, "#050304") + circ(46, -14, 14, "#050304") + path("M-44 -8 q-30 -20 -50 -6", "none", "#050304", 8), 1180 + i * 130, 860 - i * 20, .8, 0, 1 - 2 * (i % 2)) for i in range(3))
    return b + sparks(2, 40, 500, 900, 450, 800)


@pic("shadow_at_door")
def _():
    b = vgrad(0, 0, W, 620, "#3a352e", "#1c1814") + vgrad(0, 620, W, 280, "#2a201a", "#0c0807")
    b += door(560, 620, 480, 560, "#17120f", ajar=True) + glow(800, 330, 560, "#8a1a18", .35)
    b += path("M680 100 C620 160 700 260 760 300 C800 340 900 320 960 260 C1020 180 940 110 860 80 Z", "#020102") + path("M760 300 C700 440 760 520 800 560 C860 600 940 480 940 380 Z", "#020102", op(.92)) + ell(820, 170, 60, 22, "#7a1010", op(.7))
    for i in range(4):
        b += cot(40 + i * 160, 860 - i * 14, 1.15 - i * .12) if i < 2 else ""
    b += cot(1160, 780, 1.4) + cot(1340, 840, 1.25)
    return b + dust_vignette("#000", .55)


@pic("samovar_home")
def _():
    b = room(WALL_BLUE, WALL_BLUE2, "#2b1d19", 640) + "".join(path(f"M{x} 30 q22 60 0 120 q-22 60 0 120 q22 60 0 120", "none", "#c9d6ee", 3, op(.22)) for x in range(70, W, 160))
    b += glow(800, 420, 800, "#ffe9a8", .3) + table(800, 680, 760, "#e6dcc8") + samovar(800, 640, 1.9)
    b += "".join(cup(x, 660 + dy, 1.0, "#2e56a8") + ell(x, 650 + dy, 30, 6, "#f4f4f4") for x, dy in ((520, 12), (640, 30), (1000, 30), (1120, 12)))
    b += lamp_green(1380, 600, 1.2) + path("M780 330 c-40 -50 40 -90 0 -150 c-40 -60 50 -90 10 -140", "none", "#fffdf2", 14, op(.3))
    return b + dust_vignette("#2a0a08", .4)


@pic("silent_family")
def _():
    b = room("#5b78ad", "#2a3a62", "#241812", 650) + glow(500, 450, 600, "#ffe9a8", .22)
    wc = circ(0, -60, 60, "none", 'stroke="#0c0a0e" stroke-width="12"') + circ(0, -60, 8, "#0c0a0e") + rect(-90, -210, 18, 150, "#0c0a0e") + rect(-90, -150, 150, 18, "#0c0a0e") + path("M-96 -210 q-30 0 -30 30", "none", "#0c0a0e", 12)
    b += place(wc, 520, 860, 2.2)
    for i, (x, f) in enumerate(((1000, 1), (1150, -1), (1290, 1), (1430, -1))):
        b += woman(x, 800, .85, "#161220", f, kerchief=None) if i % 2 == 0 else man(x, 800, .85, "#161220", f)
    b += child(1100, 810, .55, "#161220") + path("M0 650 L1600 650", "none", "#0a0808", 4)
    return b + dust_vignette("#000", .5)


@pic("made_bed")
def _():
    b = room("#5a4a56", "#2a2230", "#241816", 640) + glow(900, 420, 700, "#ffe0a0", .25) + bed(380, 800, 1.7, "#7a2a32", "#efe9dd")
    wc = circ(0, -60, 60, "none", 'stroke="#0c0a0e" stroke-width="12"') + circ(0, -60, 8, "#0c0a0e") + rect(-90, -210, 18, 150, "#0c0a0e") + rect(-90, -150, 150, 18, "#0c0a0e")
    b += place(wc, 1300, 850, 1.7) + lamp_green(1380, 560, 1.0) + table(1380, 600, 200, "#4a2a1a")
    return b + dust_vignette("#000", .45)


@pic("bath")
def _():
    b = vgrad(0, 0, W, 640, "#7a9a98", "#4a6664") + "".join(line(x, 0, x, 640, "#9db8b4", 3, op(.4)) for x in range(0, W, 100)) + "".join(line(0, y, W, y, "#9db8b4", 3, op(.4)) for y in range(0, 640, 100))
    b += vgrad(0, 640, W, 260, "#4a3a30", "#1a1210") + place(path("M-420 0 Q-440 150 -300 160 L300 160 Q440 150 420 0 Z", "#e8e2d4") + path("M-390 8 Q0 -30 390 8 Q0 60 -390 8 Z", "#8fc0d4") + rect(-440, -14, 880, 26, "#f4efe4", 12), 800, 700, 1.5)
    b += place(rect(-10, 0, 20, 140, "#b99b5a") + path("M-10 0 Q0 -50 60 -50 L130 -50 L130 -34 L60 -34 Q16 -34 10 20 Z", "#c8a85a") + rect(110, -60, 40, 26, "#d8b868", 6), 1200, 360)
    b += "".join(path(f"M{560 + 80 * k} 640 c-50 -60 50 -90 8 -170 c-50 -70 60 -110 14 -190", "none", "#ffffff", 22 - k * 3, op(.22)) for k in range(4)) + rect(220, 460, 90, 30, "#f0e8d0", 8) + ell(1450, 820, 70, 22, "#e0c8a0")
    return b + dust_vignette("#102020", .4)


@pic("newspapers_knife")
def _():
    b = room("#30303a", "#14141a", "#1c1410", 620, False) + table(800, 700, 900, "#3a2a24")
    for i, (x, y, rot) in enumerate(((600, 700, -8), (760, 690, 5), (940, 700, -3), (1100, 706, 9))):
        b += place(rect(-110, -150, 220, 300, "#e8e0c8") + "".join(rect(-90, -130 + k * 22, 180, 8, "#7a7468") for k in range(10)) + rect(-90, -134, 180, 34, "#2a2622") + rect(-90, -134, 60, 34, "#b3281f"), x, y - 90, 1.0, rot)
    b += place(path("M-120 0 L120 -8 L130 8 L-120 20 Z", "#cfd8e0") + rect(-190, -2, 80, 24, "#2a1a12", 8) + path("M-100 4 L110 -2", "none", "#ffffff", 2, op(.8)), 800, 820, 1.2, -4)
    b += glow(1360, 300, 360, "#ffe0a0", .5) + lamp_green(1360, 640, 1.2)
    return b + dust_vignette("#000", .5)


@pic("books_desk")
def _():
    b = room("#4a3a2c", "#201812", "#2a1c14", 620, False) + glow(500, 380, 600, "#ffe0a0", .35) + rect(0, 640, W, 300, "#3a2618") + rect(0, 626, W, 20, "#5a3a22")
    cols = ["#d8b84a", "#3a56a0", "#7a4a2a", "#d8b84a", "#3a56a0", "#7a4a2a", "#3a56a0", "#d8b84a"]
    for i in range(8):
        b += place(rect(0, -30, 280, 30, cols[i]) + rect(14, -22, 252, 14, "#f3ecdb", 2) + rect(120, -26, 40, 8, "#fff", 2, op(.5)), 940 + (i % 2) * 14, 640 - i * 30, 1.2, (i % 3 - 1) * 2)
    b += lamp_green(420, 640, 1.5) + place(path("M0 0 L180 -26 L190 -18 L10 12 Z", "#1c1412") + path("M-6 4 l-26 14", "none", "#c79a4a", 4), 640, 760) + paper_sheet(600, 800, 220, 160, -8) + ell(260, 790, 50, 14, "#120c0a") + rect(232, 740, 56, 50, "#1c1c24", 8)
    return b + dust_vignette("#000", .45)


@pic("trembling_hand")
def _():
    b = vgrad(0, 0, W, H, "#32221a", "#140e0c") + glow(800, 450, 760, "#ffe9a8", .4) + paper_sheet(800, 470, 900, 640, -2)
    zz = "M200 520 " + " ".join(f"l{20 + (i % 3) * 10} {(-1) ** i * (40 + 10 * (i % 4))}" for i in range(34))
    b += path(zz, "none", "#1b1020", 6, op(.95)) + path("M380 640 q100 -140 200 20 q60 -110 160 10 q60 -90 170 30", "none", "#1b1020", 5, op(.85)) + "".join(circ(300 + i * 170, 700 - (i % 3) * 120, 9, "#1b1020") for i in range(7))
    for k, o in ((0, .9), (1, .35), (2, .2)):
        b += place(path("M0 0 L120 -90 L190 -80 L150 -10 Z", "#0e0a10") + path("M170 -86 L360 -200 L372 -184 L190 -60 Z", "#0e0a10") + rect(320, -230, 22, 70, "#c79a4a", 4), 900 + k * 26, 450 - k * 18, 1.0, k * 3, 1, f'opacity="{o}"')
    return b + dust_vignette("#000", .5)


@pic("inspiration_sun")
def _():
    b = vgrad(0, 0, W, H, "#1a1020", "#4a1a22") + glow(800, 360, 900, "#ffb040", .6) + sun(800, 330, 210, "#ffb02a", "#fff0b0", True)
    b += place(path("M-150 0 Q-150 -150 0 -160 Q150 -150 150 0 Z", "#0b070d"), 800, 900, 2.0) + rect(560, 760, 480, 140, "#0b070d")
    r = R(40)
    for i in range(34):
        x, y = r.uniform(120, 1480), r.uniform(60, 700)
        if i % 2:
            b += "".join(circ(x + 14 * math.cos(a), y + 14 * math.sin(a), 8, "#ffd9e0", op(.85)) for a in [j / 5 * 6.283 for j in range(5)]) + circ(x, y, 7, "#ffcf3a")
        else:
            b += circ(x, y, 9, "#fff0c0", op(.9)) + line(x + 8, y, x + 8, y - 44, "#fff0c0", 4, op(.9)) + path(f"M{x + 8} {y - 44} q22 6 22 24", "none", "#fff0c0", 4, op(.9))
    return b


@pic("writing_night")
def _():
    b = room("#3a2a30", "#120c12", "#1c1210", 640, False) + rect(300, 60, 360, 480, "#241a20") + rect(960, 60, 360, 480, "#241a20") + path("M300 60 L660 60 L640 540 L320 540 Z", "#4a2a2a", op(.7)) + path("M960 60 L1320 60 L1300 540 L980 540 Z", "#4a2a2a", op(.7))
    b += glow(800, 560, 560, "#ffd080", .55) + lamp_green(1060, 640, 1.3) + table(800, 680, 600, "#3a2418")
    b += place(man(0, 0, 1.0, "#07050a"), 700, 840, 1.1) + place(path("M0 0 L110 -30", "none", "#07050a", 22), 700 + 40, 840 - 290)
    r = R(6)
    for i in range(40):
        b += paper_sheet(r.uniform(150, 1450), r.uniform(760, 880), 120, 90, r.uniform(-40, 40), "#ece2cc") if i % 1 == 0 else ""
    b += "".join(path(f"M{1000 + 30 * k} 560 c-40 -40 40 -70 6 -120", "none", "#efe9f2", 8, op(.25)) for k in range(2))
    return b + dust_vignette("#000", .5)


@pic("fly_window")
def _():
    b = vgrad(0, 0, W, H, "#b8a890", "#6a5a4a") + rect(150, 60, 1300, 780, "#8a9aa8", op(.9))
    b += vgrad(180, 90, 1240, 720, "#9aa8b0", "#d4c8b0") + windowframe(150, 60, 1300, 780, "#1a1210", (3, 2), 26) + windowframe(190, 100, 1220, 700, "#2a1e18", (3, 2), 12)
    b += "".join(path(f"M{x} 90 L{x + 40} 810", "none", "#ffffff", 3, op(.3)) for x in (400, 700, 1100)) + place(g(ell(0, 0, 26, 12, "#0c0a0c") + ell(-22, -22, 40, 12, "#2a2a30", op(.55)) + ell(18, -26, 40, 12, "#2a2a30", op(.55)) + circ(26, -2, 8, "#0c0a0c") + "".join(line(x_, 8, x_ + 6, 30, "#0c0a0c", 3) for x_ in (-12, 0, 12)), 0, 0, 3.2), 800, 440, 1.0, -22)
    b += path("M980 300 q60 -60 120 -20 t140 40", "none", "#0c0a0c", 3, op(.5), ) if False else ""
    return b + dust_vignette("#200", .4)


@pic("prisoners_gate")
def _():
    b = vgrad(0, 0, W, 600, "#a8a490", "#6a6a60") + ground(600, "#3a3830", "#16140f") + rect(1100, 160, 420, 480, "#4a443c") + rect(1180, 300, 150, 340, "#0d0a08") + rect(1100, 140, 420, 30, "#2a2620")
    b += "".join(soldier(200 + i * 110, 790 + (10 if i % 2 else 0), 1.3, "#2a2e3a", rifle=False, head_down=True) for i in range(7))
    b += head_row(930, 30, 1570, 22, 1.5, "#0a0709", 5, rows=1) + place(soldier(0, 0, 1.5, "#16120f", rifle=False), 1020, 800)
    b += "".join(soldier(180 + i * 60, 790, .75, "#0a0709", rifle=True, shoulder=True) for i in range(0))
    return b + dust_vignette("#000", .5)


@pic("black_eyes_window")
def _():
    b = vgrad(0, 0, W, H, "#16121a", "#050408") + door(560, 860, 480, 780, "#0a080c") + rect(560, 80, 480, 780, "#030204")
    b += place(path("M-110 0 Q-100 -300 0 -330 Q100 -300 110 0 Z", "#08060a"), 800, 860, 1.3) + glow(800, 420, 220, "#ff5a2a", .12)
    for dx in (-80, 80):
        b += ell(800 + dx, 400, 78, 52, "#f3ead6") + circ(800 + dx, 400, 46, "#e07a1c") + circ(800 + dx, 400, 36, "#000") + circ(800 + dx - 12, 388, 8, "#ffd9a0", op(.9))
    return b


@pic("empty_chair")
def _():
    b = room("#3a2c30", "#14101a", "#1c120e", 660, False) + rect(180, 100, 360, 440, "#08060e") + glow(1100, 420, 600, "#ffd080", .3)
    b += table(1050, 680, 640, "#3a2418") + chair(1060, 850, 1.7) + candle(1330, 690, 1.0)
    b += place(path("M-70 0 Q-60 -200 0 -220 Q60 -200 70 0 Z", "#0a0710") + circ(0, -260, 40, "#0a0710"), 1060, 850, 1.7).replace("<g ", '<g opacity="0.28" ', 1)
    b += "".join(place(rect(0, -34, 250, 34, ["#d8b84a", "#3a56a0", "#7a4a2a"][i % 3]), 850 + (i % 2) * 18, 668 - i * 34, 1.0, (i % 3 - 1) * 2) for i in range(4))
    return b + dust_vignette("#000", .5)


@pic("black_carriages")
def _():
    b = vgrad(0, 0, W, 560, "#7a6a4a", "#caa860") + "".join(rect(60 + i * 270, 60 + (i % 2) * 60, 210, 440 - (i % 2) * 60, "#14100e") + "".join(rect(80 + i * 270 + 40 * (j % 3), 100 + 90 * (j // 3) + (i % 2) * 60, 26, 40, "#2a2418") for j in range(6)) for i in range(6))
    b += ground(560, "#2a2420", "#0a0807") + poly([(660, 560), (940, 560), (1500, 900), (100, 900)], "#1a1614")
    for k, (x, y, s) in enumerate(((330, 800, 1.0), (1150, 780, .85), (560, 690, .6), (1010, 680, .55), (760, 620, .38), (830, 600, .3))):
        b += place(rect(0, -200, 380, 170, "#050404", 14) + rect(14, -170, 90, 60, "#1c1a1c", 6) + circ(70, -22, 34, "#050404") + circ(300, -22, 34, "#050404") + rect(-30, -40, 60, 12, "#050404"), x, y, s)
    b += "".join(rect(x, 300 - k * 16, 8, 260 + k * 16, "#0a0807") + circ(x + 4, 296 - k * 16, 18, "#ffcf7a", op(.8)) for k, x in enumerate((40, 1560)))
    return b + dust_vignette("#000", .4)


@pic("six_in_line")
def _():
    b = vgrad(0, 0, W, 560, "#9a948a", "#d4cdbc") + "".join(rect(40 + i * 200, 120 + (i * 37) % 110, 170, 420 - (i * 37) % 110, ["#6a5a4a", "#7a6a5a", "#5a4a3c"][i % 3]) + "".join(rect(60 + i * 200 + 50 * (j % 3), 170 + (i * 37) % 110 + 80 * (j // 3), 30, 44, "#e8d8a0", op(.8)) for j in range(9)) for i in range(8))
    b += ground(560, "#4a4640", "#14120f") + path("M0 700 L1600 700", "none", "#2a2620", 3)
    for i in range(6):
        b += place(path("M-30 0 L-26 -150 Q0 -170 26 -150 L30 0 Z", "#5a4a3a") + circ(0, -190, 24, "#5a4a3a") + rect(-3, -250, 6, 6, "#5a4a3a"), 200 + i * 130 + (0 if i < 5 else 0), 850, 1.15, 12 if i == 5 else (-2 if i != 0 else 0))
    for i in range(3):
        b += soldier(300 + i * 270, 870 - (0 if i != 1 else 10), 1.25, "#0b0a10", rifle=True, shoulder=False)
    b += "".join(place(ell(0, 0, 30, 6, "#000", op(.4)), 200 + i * 130, 868) for i in range(6))
    return b + dust_vignette("#000", .4)
