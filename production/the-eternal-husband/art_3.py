"""Pictures for chapters VII, VIII, IX of The Eternal Husband (picture author 3)."""
from characters import *
from picreg import pic, scene

WN = ("#8fa89c", "#cfd8c8")      # white-night window sky


# ------------------------------------------------------------------ helpers (prefix n3_)
def n3_room(lampon=False, seed=1, dim=0.0, col="#7f8466", stripe="#73785c", sky_=WN, sofa_x=300):
    b = wall(col, stripe, "#3a251c", 640)
    b += window(1100, 110, 300, 360, sky_, rain=False, seed=seed, curtain="#4a5a58", garden=False)
    b += glow(1250, 290, 520, "#dfe8d0", .22) + frame(150, 150, 210, 160, "#5a4a60") + frame(430, 170, 150, 120, "#4a5a50")
    b += rug(760, 840, 700, "#5a2a3c") + sofa(sofa_x, 730, 380, "#5a2e34")
    if lampon:
        b += glow(900, 480, 520, "#ffc873", .3)
    if dim:
        b += rect(0, 0, W, H, "#0a1428", e=op(dim))
    return b


def n3_glass(x, y, s=1.0, wine="#e6d890"):
    return g(path("M-14 -56 L14 -56 L10 -22 Q0 -14 -10 -22 Z", "#e8eef0", e=op(.9)) + path("M-11 -48 L11 -48 L8 -24 Q0 -18 -8 -24 Z", wine) + rect(-2, -22, 4, 22, "#e8eef0") + ell(0, 0, 14, 4, "#e8eef0"), x, y, s)


def n3_bottle(x, y, s=1.0, col="#2f4a30", full=True):
    return g(rect(-17, -110, 34, 110, col, 8) + rect(-7, -150, 14, 44, col, 3) + rect(-9, -156, 18, 10, "#c79a4a", 2) + rect(-17, -70, 34, 30, "#e9e2d0"), x, y, s)


def n3_hat(x, y, s=1.0, flip=1):
    return g(ell(0, 0, 44, 8, "#17121a") + rect(-26, -34, 52, 34, "#17121a", 6) + rect(-27, -12, 54, 9, "#050507") + ell(0, -34, 26, 6, "#26262e"), x, y, s, flip)


def n3_clock(x, y, r=46):
    return circ(x, y, r + 6, "#3a261c") + circ(x, y, r, "#efe6d2") + line(x, y, x + 5, y - r * .7, INK, 4) + line(x, y, x + r * .55, y + 8, INK, 4) + circ(x, y, 4, INK)


def n3_tray(x, y, s=1.0):
    return g(ell(0, 0, 70, 10, "#b9bcc4") + n3_bottle(-20, -4, .5) + n3_glass(24, -4, .8) + n3_glass(46, -4, .8), x, y, s)


def n3_street(seed=2, tone="white"):
    """A Petersburg street in the white night: tall house fronts both sides, a lamp, cobbles."""
    b = vgrad(0, 0, W, 560, "#9db0a6", "#e4e6cc", "#f2e6c4")
    r = R(seed)
    for x0, w_, h, c in ((0, 420, 760, "#a8987c"), (420, 300, 640, "#8a9aa0"), (1180, 420, 780, "#b4a484"), (900, 300, 600, "#9a8c78")):
        b += rect(x0, 900 - h - 60, w_, h, c)
        for i in range(int(w_ / 90)):
            for j in range(int(h / 130)):
                b += rect(x0 + 24 + i * 90, 900 - h - 30 + j * 130, 44, 70, "#3a4650" if r.random() > .3 else "#d8c88a")
    b += vgrad(0, 640, W, 260, "#6e6a62", "#3e3a38") + "".join(line(300 + k * 150, 650, k * 280 - 300, 900, "#000", 3, op(.25)) for k in range(10))
    return b


# ------------------------------------------------------------------ CHAPTER VII
@pic("07_01_chancery")
def _():
    b = wall("#8a8668", "#7e7a5e", "#3a2a1c", 640) + window(120, 90, 240, 340, ("#a8b8b0", "#dfe4d4"), rain=False, curtain=None, garden=False) + n3_clock(820, 150)
    b += frame(1250, 120, 200, 150, "#6a5a48") + servant(1200, 700, 1.5, -1, arm=[(-30, 40), (-70, 70)])
    b += rect(760, 560, 780, 40, "#4a3420") + rect(780, 600, 740, 160, "#5a4028")
    b += "".join(paper_sheet(900 + i * 130, 550, 90, 50, (i * 7) % 20 - 10) for i in range(5)) + books(1330, 560, 5)
    b += velchaninov(560, 890, 1.5, 1, arm=[(50, 20), (120, 20)]) + paper_sheet(780, 480, 120, 80, -8)
    return b


@pic("07_02_pavel_arrives")
def _():
    b = n3_room(True, 2) + g(table(0, 0, 300, 140, "#6a4a30"), 880, 690, 1.0) + lamp(900, 690, .8, "#d89a40") + n3_hat(800, 692, .8, -1)
    b += velchaninov(480, 890, 1.55, 1, arm=[(10, 70), (30, 40)]) + pavel(1150, 890, 1.55, -1, sit=True, seat="#4a2e1c", arm=[(-10, 60), (-40, 80)])
    return b


@pic("07_03_horns")
def _():
    s = 2.5
    px, py = 760, 905
    s2 = s * .93
    hx, hy = px + 16 * s2, py + (-246.3 - 84) * s2
    b = n3_room(True, 3, 0.15) + velchaninov(1230, 880, 1.3, -1, arm=[(-20, 60), (-50, 50)])
    b += pavel(px, py, s, 1, arm=[(46, -20), (16, -84)], tilt=-4)
    b += line(hx - 6, hy - 6, hx - 22, hy - 44, SKIN, 11) + line(hx + 6, hy - 6, hx + 22, hy - 44, SKIN, 11)
    return b


@pic("07_04_thersites")
def _():
    b = n3_room(True, 4) + g(table(0, 0, 340, 140, "#6a4a30"), 800, 690, 1.0) + lamp(700, 690, .8, "#d89a40") + n3_bottle(900, 690, .8) + n3_glass(960, 690, 1.0)
    b += velchaninov(380, 890, 1.6, 1, arm=[(30, 70), (-30, 60)]) + pavel(1160, 890, 1.6, -1, sit=True, seat="#4a2e1c", arm=[(-30, 40), (-14, 28)])
    return b


@pic("07_05_toast_the_dead")
def _():
    b = n3_room(True, 5) + g(table(0, 0, 320, 140, "#6a4a30"), 840, 690, 1.0) + n3_bottle(740, 690, .9, "#2f4a30") + n3_glass(850, 690) + n3_glass(910, 690)
    b += mavra(330, 890, 1.3, 1, arm=[(30, 50), (80, 62)]) + n3_tray(120 + 330 + 40 - 120, 890 + (-140 - 112 + 62) * 1.25 * .96 - 0, 1.0) + pavel(1060, 890, 1.65, -1, arm=[(50, 20), (70, -40)]) + velchaninov(1400, 890, 1.55, -1, arm=[(10, 60), (-10, 50)])
    b += n3_glass(1060 - 70 * 1.53, 890 + (-246.3 - 40) * 1.53 + 22, 1.0)
    return b


@pic("07_06_casket")
def _():
    b = wall("#4e5058", "#444650", "#2a1c14", 640) + window(1150, 130, 260, 320, ("#5a6e68", "#98a8a0"), rain=False, curtain="#3a3a48", garden=False) + bed(330, 780, 1.1, "#4a4a5a", "#bdb8aa")
    b += rect(620, 520, 700, 40, "#4a3020") + rect(640, 560, 660, 180, "#3a2416") + "".join(rect(660 + i * 220, 580, 200, 70, "#4a3020", 4) + circ(760 + i * 220, 615, 6, GOLD) for i in range(3))
    b += g(rect(-90, -70, 180, 70, "#15110f", 6) + path("M-90 -70 L-70 -110 L70 -110 L90 -70 Z", "#241c18") + "".join(circ(-70 + i * 20, -34, 3, "#d8e0e0") for i in range(8)) + rect(-8, -62, 16, 14, "#c0c4c8"), 960, 520, 1.3)
    b += "".join(paper_sheet(780 + i * 36, 505 - i * 4, 90, 60, -20 + i * 14) for i in range(4)) + candle(1230, 520, 1.1) + glow(1100, 400, 520, "#ffc873", .28)
    b += pavel(470, 890, 1.65, 1, sit=True, seat="#3a2a1c", arm=[(40, 50), (100, 30)])
    return b


@pic("07_07_predatory_type")
def _():
    b = n3_room(True, 7) + g(table(0, 0, 300, 140, "#6a4a30"), 1060, 690, 1.0) + n3_bottle(1010, 690, .8, "#2f4a30") + n3_glass(1110, 690, 1.0) + lamp(1160, 690, .7, "#d89a40")
    b += velchaninov(520, 900, 1.95, 1, arm=[(60, 10), (130, -30)], arm2=[(30, 50), (50, 20)]) + pavel(1330, 890, 1.35, -1, sit=True, seat="#4a2e1c", arm=[(-20, 50), (-30, 40)])
    return b


@pic("07_08_hand_kiss")
def _():
    b = n3_room(True, 8, 0.1) + glow(800, 520, 500, "#ffc873", .25)
    b += velchaninov(560, 905, 1.95, 1, arm=[(50, 30), (110, 60)]) + pavel(900, 905, 1.95, -1, arm=[(40, 30), (75, 15)], tilt=18)
    b += n3_glass(1310, 690, 1.0) + g(table(0, 0, 220, 140, "#6a4a30"), 1360, 690, 1.0)
    return b


@pic("07_09_the_kiss")
def _():
    b = n3_room(False, 9, 0.35) + rect(1180, 0, 420, 900, "#0a1428", e=op(.15))
    b += chair(1360, 890, 1.2) + n3_hat(1360, 700, .9, 1)
    b += '<g transform="rotate(6 640 905)">' + velchaninov(640, 905, 1.95, 1, tilt=12, arm=[(10, 70), (30, 120)]) + "</g>" + pavel(890, 905, 1.95, -1, tilt=-10, arm=[(-10, 70), (-20, 120)])
    return b


scene("VII", 1, "07_01_chancery", "Velchaninov hurries from desk to desk in a government chancery with his lawsuit papers, restless and distracted.")
scene("VII", 4, "07_02_pavel_arrives", "In his room at nine in the evening Velchaninov at last greets Pavel Pavlovich, who sits down with his crape hat tossed on the table.")
scene("VII", 21, "07_03_horns", "Pavel Pavlovich grins and holds two fingers like horns over his bald forehead while Velchaninov watches from the back of the room.", fx="flicker")
scene("VII", 34, "07_04_thersites", "Over a bottle of champagne Pavel Pavlovich jabs a finger at his own chest and quotes verses about Thersites while Velchaninov stands stiff and angry.", fx="flicker")
scene("VII", 51, "07_05_toast_the_dead", "Mavra brings the champagne and Pavel Pavlovich raises his glass to the dead Bagautov, which Velchaninov refuses to drink.", fx="flicker")
scene("VII", 74, "07_06_casket", "In memory, Pavel Pavlovich sits at his dead wife's bureau beside the open black casket with mother-of-pearl, reading her bundle of old love letters.", fx="flicker")
scene("VII", 77, "07_07_predatory_type", "Velchaninov, red in the face, paces and shouts that Pavel Pavlovich is a predatory type while the little man sits grinning at the table.", fx="flicker")
scene("VII", 105, "07_08_hand_kiss", "Suddenly serious and tipsy, Pavel Pavlovich seizes Velchaninov's hand and kisses it.", fx="flicker")
scene("VII", 120, "07_09_the_kiss", "At the door, in the dim white night, Velchaninov bends down to the smaller, drunken Pavel Pavlovich and kisses him on the lips.")


# ------------------------------------------------------------------ CHAPTER VIII
@pic("08_01_waiting_morning")
def _():
    b = n3_room(False, 11, 0, "#8a8c6c", "#7e8062", ("#bcd0e0", "#f2eedc")) + g(table(0, 0, 300, 140, "#6a4a30"), 960, 690, 1.0) + samovar(900, 688, .75) + cup(1030, 692, 1.1) + n3_clock(760, 160)
    b += velchaninov(540, 895, 1.7, 1, arm=[(30, 60), (60, 30)], arm2=[(20, 50), (40, 20)])
    return b


@pic("08_02_pokrov_lodging")
def _():
    b = wall("#706850", "#625a44", "#3a2a1c", 640) + rect(60, 100, 170, 540, "#3a2a1c") + rect(70, 110, 150, 520, "#5a4430") + circ(200, 380, 8, GOLD) + rect(110, 140, 60, 36, "#d8cfa8")
    b += rect(1180, 100, 240, 540, "#2a1c14") + rect(1195, 115, 210, 525, "#3c2a1e") + bed(1300, 650, .6, "#6a4a4a", "#d0c8b8") + glow(1300, 400, 300, "#ffc873", .2)
    b += rect(500, 120, 150, 260, "#3a2a1c") + rect(512, 132, 126, 236, "#6a5238") + circ(620, 280, 8, GOLD)
    b += velchaninov(420, 895, 1.7, 1, arm=[(40, 40), (90, 20)]) + maid(860, 890, 1.6, -1, dress="#5a6a52", wide=1.3, arm=[(-30, 50), (-50, 40)])
    return b


@pic("08_03_funeral_bridge")
def _():
    b = vgrad(0, 0, W, 520, "#a8b8c0", "#e4e4d0") + "".join(rect(x, 520 - h, w_, h, c) for x, w_, h, c in ((0, 300, 360, "#8a8478"), (300, 240, 280, "#a89c88"), (1300, 300, 320, "#8a8c88"))) + rect(0, 520, W, 140, "#5a6c70") + "".join(line(100 + k * 200, 560 + (k * 37) % 60, 230 + k * 200, 560 + (k * 37) % 60, "#aebcc0", 3, op(.4)) for k in range(8))
    b += path("M0 640 Q800 520 1600 640 L1600 900 L0 900 Z", "#6a6258") + path("M0 640 Q800 520 1600 640", "none", "#3a342e", 14)
    for k in range(5):
        b += carriage_wheel(160 + k * 130, 600 - k * 4, 30, "#4a3a2a") + rect(110 + k * 130, 520 - k * 4, 100, 70, "#1c1a20", 8) + rect(120 + k * 130, 506 - k * 4, 80, 14, "#17121a")
    b += pavel(1140, 790, 1.2, 1, sit=True, arm=[(60, -30), (110, -120)]) + n3_hat(1148, 486, 1.1)
    b += rect(880, 270, 560, 90, "#16151a", 14) + rect(880, 570, 560, 230, "#16151a", 10) + rect(880, 340, 120, 250, "#16151a") + rect(1260, 340, 180, 250, "#16151a") + rect(1000, 332, 260, 14, "#c79a4a") + carriage_wheel(1000, 810, 70, "#4a3a2a") + carriage_wheel(1350, 810, 70, "#4a3a2a")
    b += velchaninov(560, 905, 1.6, 1, arm=[(50, 10), (130, -30)])
    return b


@pic("08_04_klavdia_corridor")
def _():
    b = wall("#b0a284", "#a49678", "#4a3626", 640) + window(100, 120, 240, 340, ("#c8d4cc", "#f2eedc"), rain=False, curtain="#7a5a82", garden=True) + rect(1100, 110, 230, 530, "#4a3020") + rect(1115, 125, 200, 515, "#8a6a4a") + rect(1230, 140, 70, 480, "#ffc873", e=op(.55)) + glow(1290, 420, 380, "#ffc873", .25)
    b += rect(560, 140, 150, 110, "#6a5a48") + frame(520, 150, 140, 100, "#4a5a50") + rug(700, 820, 620, "#6a3a3c")
    b += klavdia(760, 895, 1.7, 1, arm=[(30, 60), (50, 40)]) + velchaninov(480, 895, 1.7, 1, arm=[(10, 70), (30, 120)])
    return b


@pic("08_05_lisa_sickbed")
def _():
    b = wall("#5a5e62", "#4e5256", "#2e2018", 640) + window(130, 110, 240, 330, ("#4a5e6e", "#9aa8a4"), rain=False, curtain="#3a4458", garden=False) + glow(1250, 350, 440, "#ffc873", .25)
    b += bed(820, 780, 1.6, "#6a6a82", "#e0dccf") + ell(660, 640, 62, 24, "#f4efe2") + circ(668, 602, 36, "#ecd9a6") + path("M628 620 Q690 660 730 624", "none", "#d8c18a", 6) + rect(1180, 560, 180, 20, "#4a3020") + candle(1260, 560, 1.0) + cup(1330, 560, .9)
    b += velchaninov(1130, 895, 1.55, -1, sit=True, seat="#4a2e1c", arm=[(-30, 80), (-80, 60)], tilt=-14) + doctor(300, 890, 1.55, 1, arm=[(30, 60), (50, 40)])
    return b


@pic("08_06_night_drive")
def _():
    b = vgrad(0, 0, W, 520, "#7e968e", "#d0cfae", "#f0d8b0") + "".join(rect(100 + i * 130, 410 - (i * 53) % 90, 100, 130 + (i * 53) % 90, "#6a6c72") for i in range(11)) + rect(0, 520, W, 120, "#5e6866")
    b += vgrad(0, 560, W, 340, "#6a665c", "#2e2c2a") + path("M600 560 L1000 560 L1500 900 L100 900 Z", "#85806f", e=op(.5)) + lamp_light(240, 440) + line(240, 640, 240, 300, "#1c1a20", 8) + circ(240, 290, 18, "#ffe6a0") + line(1380, 640, 1380, 300, "#1c1a20", 8) + circ(1380, 290, 18, "#ffe6a0")
    b += horse(500, 800, 1.5, -1) + droshky(1000, 830, 2.2, -1) + servant(1180, 700, 1.3, -1, sit=True, arm=[(-30, 50), (-80, 40)]) + velchaninov(900, 745, 1.35, -1, sit=True, arm=[(20, 70), (40, 100)], tilt=14)
    return b


scene("VIII", 1, "08_01_waiting_morning", "Next morning Velchaninov paces his sunlit room with coffee, watching the clock for Pavel Pavlovich, who has not come.")
scene("VIII", 6, "08_02_pokrov_lodging", "In the corridor of the Pokrov lodgings Velchaninov rattles the locked door of Pavel Pavlovich while the landlady Marya Sysoyevna tells him about the little girl's life there.")
scene("VIII", 11, "08_03_funeral_bridge", "By a canal bridge Velchaninov runs up to a carriage in a rich funeral train, where Pavel Pavlovich in a crape hat grins and waves from the window.")
scene("VIII", 20, "08_04_klavdia_corridor", "At the dacha Klavdia Petrovna warns Velchaninov in the hall outside the door of the sick Lisa's room.")
scene("VIII", 28, "08_05_lisa_sickbed", "Lisa lies feverish in bed, her face turned to the wall, while Velchaninov sits at her side and the doctor stands grave in the evening light.", fx="flicker")
scene("VIII", 34, "08_06_night_drive", "Late at night in a white-night Petersburg Velchaninov rides back in a cab through empty streets, looking for Pavel Pavlovich.")


# ------------------------------------------------------------------ CHAPTER IX
@pic("09_01_pavel_comfortable")
def _():
    b = n3_room(False, 21, 0, "#867f60", "#797356") + g(table(0, 0, 320, 140, "#6a4a30"), 800, 690, 1.0) + n3_bottle(720, 690, .8, "#2f4a30") + n3_glass(850, 690, 1.0, "#e6d890") + cup(920, 692, 1.0) + chair(1020, 890, 1.0)
    b += pavel(690, 895, 1.65, 1, sit=True, seat="#4a2e1c", coat="#3a3836", arm=[(60, 30), (90, 10)]) + velchaninov(1330, 895, 1.7, -1, arm=[(-30, 70), (-50, 40)], tilt=-4)
    b += rect(985, 690, 60, 130, "#1c1c22", 10)
    return b


@pic("09_02_bedding")
def _():
    b = n3_room(True, 22, 0.1, sofa_x=980)
    b += n3_hat(1130, 705, .7, 1) + velchaninov(500, 900, 1.8, 1, arm=[(70, 20), (150, 30)])
    b += pavel(920, 895, 1.7, -1, arm=[(-50, 40), (-70, 30)], arm2=[(-40, 40), (-70, 20)]) + g(rect(-60, -50, 120, 70, "#efeadc", 12) + rect(-60, -10, 120, 20, "#cfc9b8", 6), 840, 560, 1.0)
    return b


@pic("09_03_wrath")
def _():
    b = n3_room(True, 23, 0.2, "#6e7460", "#636a56", ("#789088", "#b4c4b4")) + g(table(0, 0, 260, 130, "#6a4a30"), 1230, 700, 1.0) + lamp(1260, 700, .75, "#d89a40") + n3_glass(1190, 700, 1.0)
    b += velchaninov(640, 910, 2.15, 1, arm=[(70, -10), (130, -70)], arm2=[(10, 70), (60, 60)], tilt=-6) + pavel(1340, 900, 1.35, -1, sit=True, seat="#4a2e1c", arm=[(-20, 40), (-30, 36)])
    return b


@pic("09_04_wedding_story")
def _():
    b = vgrad(0, 0, W, 900, "#2a2430", "#4a3a3a") + "".join(rect(x, 0, 90, 700, "#6a5a52") + rect(x - 14, 650, 118, 40, "#7a6a5e") for x in (80, 520, 1020, 1430))
    b += path("M0 120 Q400 -80 800 120 Q1200 -80 1600 120 L1600 0 L0 0 Z", "#3a3040") + rect(560, 160, 480, 440, "#8a6a2a", 6) + rect(580, 180, 440, 400, "#b88a3a") + rect(740, 240, 120, 200, "#5a3a5a") + circ(800, 220, 60, "#d8b050") + "".join(rect(600 + k * 120, 380 + (k % 2) * 40, 60, 160, "#6a4a22") for k in (0, 3))
    b += "".join(candle(300 + k * 180, 800, .9) for k in (0, 5, 6)) + vgrad(0, 700, W, 200, "#4a4038", "#201a1a") + glow(800, 400, 700, "#ffc873", .25)
    b += stranger(640, 900, 1.5, 1, coat="#30343c", hair="#2a1e18", moust="#2a1e18") + lady(870, 900, 1.5, -1, dress="#ece6d8", hair="#6a4a30")
    b += man(1120, 900, 1.5, -1, coat="#26262e", hair="#a0683a", arm=[(30, -20), (60, -80)]) + g(circ(0, 0, 30, "none", 'stroke="#d8b050" stroke-width="9"') + path("M-30 0 L30 0", "none", "#d8b050", 6), 1120 - 60 * 1.5, 900 + (-262 - 80) * 1.5 - 20, 1.0)
    return b


@pic("09_05_boot")
def _():
    b = n3_room(True, 25, 0.15, sofa_x=400)
    b += pavel(500, 895, 1.75, 1, sit=True, seat="#4a2e1c", coat="#3a3836", arm=[(30, 60), (60, 70)], tilt=6) + g(ell(0, 0, 40, 12, "#17121a") + path("M-24 0 L-20 -60 L20 -60 L34 0 Z", "#201a18"), 604, 700, 1.1)
    b += velchaninov(1150, 895, 1.75, 1, arm=[(10, 70), (20, 60)], arm2=[(20, 60), (30, 50)]) + n3_bottle(820, 690, .7, "#2f4a30") + g(table(0, 0, 260, 130, "#6a4a30"), 840, 690, 1.0)
    return b


@pic("09_06_the_shadow")
def _():
    b = wall("#3a4650", "#323e48", "#1e1612", 640) + window(1150, 140, 260, 330, ("#4a6a68", "#8ca8a0"), rain=False, curtain=None, garden=False) + rect(0, 0, W, H, "#0a1428", e=op(.45))
    b += rect(520, 130, 340, 510, "#16202a") + rect(540, 150, 300, 480, "#a8bcb0", e=op(.35)) + line(690, 150, 690, 630, "#16202a", 10) + glow(690, 380, 340, "#cfdccc", .15)
    b += bed(1170, 800, 1.5, "#30384a", "#9aa0a0") + sofa(330, 790, 400, "#2e2a36") + g(rect(-160, -36, 320, 36, "#bfbfb4", 10), 330, 700, 1.0, 1)
    b += head(1070, 590, "#a98a5a", "short", ("#b79a68", 70), None, 0)
    b += pavel(340, 880, 1.8, 1, sit=True, coat="#c4c4bc", trousers="#a8a8a0", arm=[(10, 70), (30, 120)])
    return b


@pic("09_07_white_figure")
def _():
    b = wall("#34424c", "#2e3a44", "#1a1210", 640) + window(1200, 140, 240, 320, ("#486866", "#889e98"), rain=False, curtain=None, garden=False) + rect(0, 0, W, H, "#0a1428", e=op(.4))
    b += bed(430, 840, 1.9, "#30384a", "#9aa0a0") + head(280, 540, "#a98a5a", "short", ("#b79a68", 70), None, -6) + path("M250 590 Q330 560 400 600 L400 700 L250 700 Z", "#cfcbc0")
    b += glow(1000, 500, 460, "#d8e4d0", .18) + pavel(980, 900, 1.9, -1, coat="#e4e2da", trousers="#d4d2ca", hair="#c9bfa0", arm=[(-20, 60), (-40, 110)])
    return b


@pic("09_08_empty_bed")
def _():
    b = n3_room(False, 28, 0, "#8c8c70", "#807f64", ("#c8dcea", "#f6f0dc")) + sofa(430, 760, 400, "#5a2e34") + g(path("M-140 -50 C-60 -110 60 -90 130 -40 L130 0 L-150 0 Z", "#e6e0d0") + ell(-90, -30, 56, 22, "#f4efe2"), 430, 700, 1.0) + glow(1250, 300, 560, "#fff0c0", .25)
    b += velchaninov(1000, 900, 1.8, -1, coat="#e9e4da", trousers="#cfcac0", arm=[(-40, -5), (-14, -52)], arm2=[(-10, 50), (0, 100)], tilt=-6)
    return b


scene("IX", 1, "09_01_pavel_comfortable", "Velchaninov returns late and finds Pavel Pavlovich at ease in his waistcoat with a bottle, tea and cigarettes on the table.")
scene("IX", 20, "09_02_bedding", "Velchaninov flings a sheet, blanket and pillow into Pavel Pavlovich's arms and orders him to make up the sofa and stay the night.", fx="flicker")
scene("IX", 34, "09_03_wrath", "Velchaninov, red-faced and raging, explains what a predatory type is while Pavel Pavlovich listens from his chair.", fx="flicker")
scene("IX", 39, "09_04_wedding_story", "In Pavel Pavlovich's anecdote a groomsman holds the wedding crown over a bride and groom in a candlelit church.", fx="flicker")
scene("IX", 42, "09_05_boot", "After Velchaninov's outburst and apology, Pavel Pavlovich sits pulling off one boot, wondering whether it would not be better not to stay the night.", fx="flicker")
scene("IX", 54, "09_06_the_shadow", "In the dark room Velchaninov lies in bed while Pavel Pavlovich sits up on the sofa and whispers about a shadow in the pale next room.")
scene("IX", 66, "09_07_white_figure", "Waking in the dark Velchaninov sits up and sees a white figure in a nightshirt standing in the middle of the room.")
scene("IX", 78, "09_08_empty_bed", "Next morning Velchaninov, in his nightshirt, strikes his forehead beside the empty, rumpled sofa from which Pavel Pavlovich has slipped away.")
