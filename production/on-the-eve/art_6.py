#!/usr/bin/env python3
"""On the Eve, block 6: chapters XXVI-XXXI (Insarov's recovery, Elena's visit, the study, the confession to the parents, Uvar and Shubin, Anna's bargain)."""
from eve_common import *


# ---------------------------------------------------------------- helpers
def b6_bottle(x, y, s=1.0, col="#3a6a4a"):
    return g(rect(-12, -70, 24, 70, col, 4) + rect(-8, -92, 16, 28, col) + rect(-6, -98, 12, 8, "#c8b48a"), x, y, s)


def b6_clock(x, y, s=1.0):
    return g(rect(-40, -120, 80, 120, "#5a3a22", 8) + circ(0, -78, 28, "#efe6d2", 'stroke="#2a1a14" stroke-width="4"') + line(0, -78, 0, -98, "#17121a", 4) + line(0, -78, 14, -70, "#17121a", 4) + rect(-30, -34, 60, 30, "#3a2616", 5), x, y, s)


def b6_note(x, y, rot=-8, s=1.0):
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">' + rect(-34, -24, 68, 48, "#f4efe0", 3) + line(-22, -10, 20, -10, "#8a7a5a", 2) + line(-22, 0, 14, 0, "#8a7a5a", 2) + line(-22, 10, 8, 10, "#8a7a5a", 2) + "</g>"


def b6_curtain_window_dim(night=True, wx=1120):
    return window(wx, 100, 300, 360, ("#0e1230", "#2a2c58") if night else ("#aebcc8", "#dce0dc"), rain=False, curtain="#6a3040", garden=not night)


def b6_bureau(x, y, s=1.0):
    return g(rect(-130, -300, 260, 300, "#5a3a22", 6) + rect(-114, -284, 228, 60, "#6a4a2a", 4) + rect(-114, -210, 228, 50, "#6a4a2a", 4) + rect(-114, -146, 228, 50, "#6a4a2a", 4)
             + "".join(circ(dx, dy, 6, GOLD) for dx in (-60, 60) for dy in (-254, -186, -122)) + rect(-146, -318, 292, 22, "#4a2e1c", 5), x, y, s)


def b6_armchair(x, y, s=1.0, col="#6a3a40", flip=1):
    return g(rect(-70, -110, 140, 60, col, 18) + rect(-80, -190, 150, 100, col, 22) + rect(-88, -130, 34, 90, col, 14) + rect(54, -130, 34, 90, col, 14) + rect(-70, -52, 12, 52, "#2a1a14") + rect(58, -52, 12, 52, "#2a1a14"), x, y, s, flip)


def b6_bedroom(lit=True, night=True, bed_side=True):
    b = wall("#b0a0b0", "#a090a4", "#3a251c", 650) + b6_curtain_window_dim(night, 1180) + rug(700, 830, 620, "#5a2a3c")
    b += frame(260, 150, 160, 200, "#5a4a60") + frame(520, 190, 130, 110, "#4a5a50")
    if bed_side:
        b += bed(330, 700, 1.15, "#8a5a8a", "#f0e8de")
    if lit:
        b += glow(800, 460, 640, "#ffc873", .3)
    return b


def b6_street_night():
    b = sky("night") + path("M0 560 L1600 540 L1600 900 L0 900 Z", "#3a3844") + path("M0 640 L1600 620", "none", "#2a2830", 4)
    for x, w, h in ((0, 300, 520), (320, 250, 440), (1130, 280, 460), (1330, 270, 560)):
        b += rect(x, 560 - h + 40, w, h, "#2a2630") + "".join(rect(x + 30 + (i % 3) * 78, 560 - h + 80 + (i // 3) * 110, 40, 60, "#f0c070" if (i * 7 + x) % 4 == 0 else "#4a4658") for i in range(9 if w > 260 else 6))
    return b



def b6_uvar_bed(x, y, s=1.2):
    """Uvar Ivanovich lying propped on a pillow, big belly under a tobacco blanket."""
    b = bed(0, 0, 1.0, "#8a7648", "#e6dfcf")
    b += g(head(0, 0, "#c8b878", "bald", tilt=-8), -118, -176, 1.1)
    b += ell(-96, -118, 62, 34, "#efe9dc") + path("M-130 -104 C-100 -96 -60 -104 -40 -100", "none", GOLD, 5)
    b += ell(10, -118, 170, 48, "#8a7648") + path("M-120 -128 C-60 -170 120 -170 170 -120", "#8a7648")
    return g(b, x, y, s)

# ---------------------------------------------------------------- XXVI
def b6_sickroom():
    b = wall("#8a8070", "#7a7060", "#3a251c", 660) + window(1160, 110, 280, 340, ("#0e1230", "#2a2c58"), rain=False, curtain="#4a3a3a", garden=False) + rug(700, 840, 640, "#4a3028")
    b += frame(240, 150, 190, 150, "#5a4a60") + glow(700, 520, 560, "#ffc873", .33)
    b += bed(560, 760, 1.35, "#6a4a58", "#e6dfcf") + g(table(0, 0, 150, 90, "#7a5a3a"), 1000, 600, 1.0) + b6_bottle(960, 600, .9) + b6_bottle(1010, 600, .8, "#6a4a2a") + lamp(1060, 596, .7, "#d89a40")
    b += insarov(520, 640, 1.2, 1, sit=False, arm=[(18, 40), (26, 80)]) if False else ""
    b += ell(520, 612, 52, 40, SKIN2) + path("M468 600 C470 560 570 560 574 600 C570 590 480 588 468 600 Z", "#14100e")
    b += bersenev(960, 880, 1.45, -1, sit=True, seat="#4a2e1c", arm=[(-24, 60), (-44, 90)])
    return b


def b6_drawing_whisper():
    b = drawing_room(False, 61)
    b += anna(560, 870, 1.45, 1, sit=True, seat="#5a2e34", arm=[(24, 50), (40, 70)])
    b += elena(900, 880, 1.5, -1, arm=[(-22, 40), (-50, 20)], arm2=[(-14, 40), (-26, 20)], tilt=-4)
    b += bersenev(1180, 880, 1.5, -1, arm=[(-20, 40), (-30, 14)])
    return b


def b6_elena_prays():
    b = b6_bedroom(True, True)
    b += elena(560, 870, 1.5, 1, sit=True, arm=[(30, 40), (60, 70)], tilt=8) if False else ""
    b += chair(560, 880, 1.5, "#4a2e1c", 1) + elena(580, 890, 1.55, 1, sit=True, seat="#4a2e1c", arm=[(30, 20), (50, -16)], arm2=[(14, 30), (40, -4)], tilt=22)
    b += g(rect(-14, -170, 28, 8, GOLD) + rect(-4, -190, 8, 48, GOLD), 440, 400, 1.0)
    b += lamp(1050, 700, .9, "#d89a40", halo=True) + g(table(0, 0, 200, 110, "#7a5a3a"), 1050, 710, 1.0)
    return b


# ---------------------------------------------------------------- XXVII
def b6_garden_talk():
    b = garden_alley("day", 62, bench=True)
    b += elena(900, 760, 1.6, -1, sit=True, seat="#4a2e1c", arm=[(-26, 50), (-50, 70)], tilt=-6) if False else ""
    b += elena(520, 880, 1.6, 1, arm=[(12, 50), (20, 80)], arm2=[(-8, 50), (6, 90)], tilt=4) + bersenev(860, 880, 1.6, -1, arm=[(-20, 50), (-40, 74)], tilt=-4)
    return b


def b6_bersenev_workshop():
    b = study(True, 63) + glow(840, 520, 500, "#ffc873", .35)
    b += bersenev(780, 800, 1.5, -1, sit=True, seat="#4a2e1c", arm=[(-26, 50), (-60, 62)]) if False else ""
    b += chair(620, 800, 1.5, "#4a2e1c", -1) + bersenev(640, 840, 1.5, -1, sit=True, seat="#4a2e1c", arm=[(-30, 60), (-80, 66)], arm2=[(-24, 60), (-70, 70)], tilt=8)
    b += books(700, 640, 5) + paper_sheet(900, 622, 110, 70, -4) + candle(980, 640, 1.2)
    return b


def b6_morning_note():
    b = wall("#8f8670", "#7f7660", "#3a251c", 650) + window(1050, 110, 300, 360, ("#c8d4dc", "#f0eadc"), rain=False, curtain="#6a3a3a", garden=True, seed=64) + rug(600, 840, 560, "#4a3028")
    b += glow(1100, 360, 520, "#ffe9b0", .3) + sofa(380, 790, 380, "#4a3a2a") + g(table(0, 0, 220, 120, "#6a4a30"), 1050, 700, 1.0) + b6_bottle(1020, 700, .8)
    b += insarov(760, 880, 1.6, 1, coat="#5a4a5a", arm=[(20, 60), (50, 40)], arm2=[(10, 50), (46, 28)], tilt=6)
    b += b6_note(834, 560, -10, 1.3)
    return b


# ---------------------------------------------------------------- XXVIII
def b6_waiting():
    b = wall("#8f8670", "#7f7660", "#3a251c", 650) + window(1130, 100, 300, 340, ("#c8d4dc", "#f0eadc"), rain=False, curtain="#6a3a3a", garden=True, seed=65) + rug(620, 840, 600, "#4a3028")
    b += g(rect(-60, -300, 120, 300, "#4a3a2a") + rect(-48, -288, 96, 80, "#6a5a48"), 160, 640, 1.2) if False else ""
    b += b6_clock(300, 560, 1.4) + sofa(720, 790, 380, "#4a3a2a")
    b += insarov(720, 840, 1.6, 1, coat="#2c2c34", sit=True, arm=[(10, 50), (50, 40)], arm2=[(6, 50), (30, 64)], tilt=-4)
    b += g(table(0, 0, 200, 110, "#6a4a30"), 1180, 700, 1.0) + glow(1130, 360, 480, "#ffe9b0", .25)
    return b


def b6_embrace():
    b = wall("#8f8670", "#7f7660", "#3a251c", 650) + window(1130, 100, 300, 340, ("#c8d4dc", "#f0eadc"), rain=False, curtain="#6a3a3a", garden=True, seed=65) + rug(700, 840, 640, "#4a3028")
    b += glow(1130, 360, 480, "#ffe9b0", .3) + sofa(760, 800, 420, "#4a3a2a")
    b += insarov(740, 850, 1.6, 1, sit=True, arm=[(20, 50), (46, 20)], tilt=6)
    b += elena(580, 880, 1.6, 1, dress="#e8e4d8", arm=[(24, 20), (80, 10)], arm2=[(10, 30), (70, -20)], tilt=-8)
    b += b6_door(210, 650)
    return b


def b6_door(x, y):
    return g(rect(-70, -330, 140, 330, "#5a3a22", 6) + rect(-56, -314, 112, 130, "#6a4a2a", 4) + rect(-56, -170, 112, 140, "#6a4a2a", 4) + circ(48, -160, 8, GOLD), x, y, 1.0)


def b6_sofa_close(elena_pose="hand"):
    b = wall("#948a74", "#847a64", "#3a251c", 650) + window(1180, 110, 260, 320, ("#c8d4dc", "#f0eadc"), rain=False, curtain="#6a3a3a", garden=True, seed=66) + rug(680, 850, 600, "#4a3028")
    b += glow(1100, 380, 500, "#ffe9b0", .28) + sofa(700, 810, 520, "#4a3a2a")
    return b


def b6_sofa_together():
    b = b6_sofa_close()
    b += insarov(800, 850, 1.7, -1, sit=True, arm=[(-10, 60), (-30, 60)], tilt=-4)
    b += elena(600, 850, 1.7, 1, sit=True, arm=[(30, 20), (70, -40)], arm2=[(10, 40), (50, 60)], tilt=6)
    return b


def b6_duty():
    b = wall("#948a74", "#847a64", "#3a251c", 650) + window(820, 100, 360, 400, ("#c8d4dc", "#f0eadc"), rain=False, curtain="#6a3a3a", garden=True, seed=67) + rug(700, 850, 640, "#4a3028")
    b += glow(1000, 380, 520, "#ffe9b0", .3) + sofa(1280, 810, 360, "#4a3a2a")
    b += elena(560, 880, 1.7, -1, arm=[(-16, 50), (-4, 90)], arm2=[(-10, 60), (6, 96)], tilt=2)
    b += insarov(1250, 850, 1.6, 1, sit=True, arm=[(8, 50), (32, 70)], tilt=8)
    return b


def b6_bowed():
    b = b6_sofa_close()
    b += elena(560, 850, 1.7, 1, sit=True, arm=[(30, 40), (80, 36)], arm2=[(10, 50), (62, 62)], tilt=-2)
    b += insarov(840, 850, 1.7, -1, sit=True, arm=[(-14, 60), (-52, 50)], arm2=[(-4, 66), (-40, 76)], tilt=18)
    return b


def b6_finger():
    b = b6_sofa_close()
    b += insarov(860, 850, 1.7, -1, sit=True, arm=[(-10, 60), (-26, 70)], tilt=-2)
    b += elena(480, 880, 1.75, 1, arm=[(30, 20), (50, -40)], arm2=[(10, 50), (14, 90)], tilt=-6)
    return b


def b6_sendaway():
    b = b6_sofa_close()
    b += insarov(780, 850, 1.7, -1, sit=True, arm=[(-4, 40), (-22, 8)], arm2=[(-6, 50), (-28, 70)], tilt=4)
    b += elena(600, 850, 1.7, 1, sit=True, arm=[(20, 30), (50, 20)], arm2=[(-6, 40), (30, 6)], tilt=24)
    return b


# ---------------------------------------------------------------- XXIX
def b6_study_pacing():
    b = study(False, 68)
    b += nikolai(560, 880, 1.6, 1, arm=[(10, 70), (30, 100)], arm2=[(-2, 60), (14, 40)], tilt=-3)
    b += g(table(0, 0, 200, 110, "#6a4a30"), 1180, 700, 0.0) if False else ""
    b += chair(1250, 880, 1.4, "#4a2e1c", -1) + shubin(1230, 880, 1.5, -1, sit=True, seat="#4a2e1c", arm=[(-30, 60), (-60, 36)], arm2=[(-14, 60), (-30, 40)])
    b += path("M1118 560 C1112 530 1130 520 1126 490", "none", "#d8d8e0", 4, op(.5))
    return b


def b6_study_jest():
    b = study(False, 69)
    b += chair(1130, 880, 1.4, "#4a2e1c", -1) + b6_armchair(1180, 880, 1.2, "#5a3a40", -1)
    b += nikolai(560, 880, 1.6, 1, arm=[(20, 50), (60, 30)], arm2=[(-2, 60), (6, 100)], tilt=-5)
    b += shubin(980, 880, 1.55, -1, arm=[(-24, 50), (-60, 20)], arm2=[(-10, 60), (-6, 100)], tilt=6)
    b += path("M846 590 C840 570 860 560 854 540", "none", "#d8d8e0", 4, op(.5))
    return b


def b6_coffee():
    b = study(False, 70)
    b += g(table(0, 0, 260, 120, "#6a4a30"), 900, 680, 1.0) + cup(880, 664, 1.4) + plate(960, 664, "#c8a060", 1.0)
    b += nikolai(560, 880, 1.6, 1, arm=[(20, 50), (60, 20)], arm2=[(-2, 60), (6, 100)])
    b += footman(1230, 880, 1.5, -1, arm=[(-20, 60), (-50, 30)], arm2=[(-12, 60), (-30, 40)]) + shubin(1000, 880, 1.45, -1, sit=False, arm=[(-14, 60), (-20, 100)]) if False else ""
    b += footman(1250, 880, 1.5, -1, arm=[(-20, 60), (-60, 36)], arm2=[(-12, 60), (-34, 56)]) + g(rect(-60, -8, 120, 10, "#b8b0a0", 4) + cup(-20, -8, .9) + circ(30, -18, 12, "#d8d0c0"), 1160, 640, 1.0)
    b += shubin(380, 880, 1.5, 1, arm=[(14, 60), (20, 100)]) if False else ""
    return b


def b6_mirror():
    b = study(False, 71)
    b += g(ell(0, -170, 100, 150, "#c8d2d8", 'stroke="#6a4a2a" stroke-width="16"') + ell(-26, -200, 24, 70, "#e8eef0", op(.4)), 760, 560, 1.4)
    b += b6_bureau(430, 700, 1.1)
    b += nikolai(780, 880, 1.7, 1, arm=[(20, 60), (36, 14)], arm2=[(-2, 60), (6, 100)], tilt=5)
    b += footman(1220, 880, 1.5, 1, arm=[(10, 70), (20, 100)])
    return b


# ---------------------------------------------------------------- XXX
def b6_elena_sewing():
    b = wall("#9a90a8", "#8a8098", "#3a251c", 650) + window(1180, 110, 280, 340, ("#0e1230", "#2a2c58"), rain=True, curtain="#6a3040", garden=False, seed=72) + rug(700, 840, 620, "#5a2a3c")
    b += bed(260, 700, 1.0, "#8a5a8a", "#f0e8de") + glow(700, 500, 520, "#ffc873", .3)
    b += g(table(0, 0, 280, 130, "#7a5a3a"), 760, 640, 1.0) + lamp(780, 636, .9, "#e0a04a") + paper_sheet(700, 624, 90, 60, 6, "#f4efe0") + paper_sheet(860, 626, 80, 56, -8, "#ecdfc8")
    b += chair(580, 880, 1.5, "#4a2e1c", 1) + elena(600, 890, 1.55, 1, sit=True, seat="#4a2e1c", arm=[(30, 40), (70, 60)], arm2=[(10, 50), (56, 80)], tilt=8)
    b += maid(1060, 880, 1.45, -1, arm=[(-10, 60), (-14, 100)])
    b += rain(73, 80, .35)
    return b


def b6_parents_bedroom():
    b = b6_bedroom(True, True, False)
    b += bed(240, 720, 1.1, "#8a5a8a", "#f0e8de")
    b += anna(560, 880, 1.5, 1, sit=True, seat="#5a2e34", arm=[(30, 30), (60, 8)], arm2=[(10, 40), (50, 6)], tilt=18) + g(rect(-40, -100, 80, 100, "#5a2e34", 14), 520, 880, 0.0) if False else ""
    b += b6_armchair(540, 880, 1.45, "#6a3a40", 1) + anna(540, 870, 1.45, 1, sit=True, arm=[(30, 30), (60, 4)], arm2=[(10, 40), (48, 2)], tilt=16)
    b += nikolai(1000, 880, 1.7, -1, arm=[(-26, 50), (-8, 70)], arm2=[(-8, 60), (-28, 80)], tilt=-3)
    b += elena(1340, 880, 1.55, -1, sit=True, seat="#4a2e1c", arm=[(-10, 60), (-6, 90)], tilt=4) if False else ""
    b += chair(1330, 880, 1.4, "#4a2e1c", -1) + elena(1310, 880, 1.5, -1, sit=True, seat="#4a2e1c", arm=[(-10, 60), (-30, 70)], arm2=[(-4, 60), (-22, 80)], tilt=2)
    return b


def b6_nikolai_speech():
    b = b6_bedroom(True, True, False)
    b += bed(240, 720, 1.1, "#8a5a8a", "#f0e8de") + b6_armchair(520, 880, 1.45, "#6a3a40", 1) + anna(520, 870, 1.45, 1, sit=True, arm=[(30, 30), (60, 4)], arm2=[(10, 40), (48, 2)], tilt=16)
    b += nikolai(960, 880, 1.8, -1, arm=[(-30, 30), (-70, -20)], arm2=[(-8, 60), (-28, 80)], tilt=-4)
    b += elena(1330, 880, 1.5, -1, arm=[(-12, 60), (-20, 100)], tilt=0)
    return b


def b6_accusation():
    b = b6_bedroom(True, True, False)
    b += bed(240, 720, 1.1, "#8a5a8a", "#f0e8de") + b6_armchair(500, 880, 1.45, "#6a3a40", 1) + anna(500, 870, 1.45, 1, sit=True, arm=[(30, 30), (60, 4)], arm2=[(10, 40), (48, 2)], tilt=18)
    b += nikolai(940, 880, 1.8, -1, arm=[(-30, 80), (-60, 50)], arm2=[(-30, 80), (-60, 50)], tilt=-4)
    b += elena(1330, 880, 1.55, -1, arm=[(-12, 60), (-20, 100)], arm2=[(-8, 60), (-12, 100)], tilt=-4)
    return b


def b6_faint():
    b = b6_bedroom(True, True, False)
    b += bed(240, 720, 1.1, "#8a5a8a", "#f0e8de")
    b += b6_armchair(560, 880, 1.45, "#6a3a40", 1) + anna(560, 870, 1.45, 1, sit=True, arm=[(20, 60), (10, 100)], arm2=[(10, 60), (-6, 100)], tilt=-26)
    b += elena(780, 880, 1.6, 1, arm=[(30, 40), (50, 72)], arm2=[(14, 50), (30, 84)], tilt=16)
    b += nikolai(1000, 880, 1.7, -1, arm=[(-30, 40), (-66, 20)], arm2=[(-10, 60), (-30, 90)], tilt=-6)
    b += g(rect(-60, -330, 120, 330, "#5a3a22", 6) + rect(-46, -314, 92, 120, "#6a4a2a", 4) + rect(-46, -176, 92, 140, "#6a4a2a", 4), 1470, 650, 1.0)
    b += shubin(1450, 880, 1.45, -1, arm=[(-30, 40), (-60, -10)]) if False else ""
    b += g(head(0, 0, "#b08a52", "long"), 1450, 440, 1.5)
    return b


def b6_uvar_room():
    b = wall("#6e6248", "#5e5238", "#2a1c12", 660) + rug(760, 850, 560, "#4a3028")
    b += b6_uvar_bed(500, 800, 1.45) # BEDDONE
    b += g(table(0, 0, 160, 100, "#6a4a30"), 1060, 660, 1.0) + candle(1020, 662, 1.5) + g(rect(-14, -44, 28, 44, "#c8a860", 4) + rect(-10, -52, 20, 10, "#e8d8a0"), 1100, 662, 1.0) + glow(1030, 560, 420, "#ffc873", .45)
    b += shubin(780, 870, 1.45, -1, sit=True, seat="#5a3a24", arm=[(-30, 70), (-44, 40)], arm2=[(-10, 60), (-30, 20)], tilt=10)
    return b


def b6_shubin_pacing():
    b = wall("#6e6248", "#5e5238", "#2a1c12", 660) + rug(760, 850, 560, "#4a3028")
    b += b6_uvar_bed(480, 800, 1.45) # BEDDONE
    b += g(table(0, 0, 160, 100, "#6a4a30"), 1180, 680, 1.0) + candle(1140, 682, 1.5) + glow(1150, 580, 440, "#ffc873", .45)
    b += shubin(860, 880, 1.7, -1, arm=[(-40, 30), (-80, -20)], arm2=[(-10, 60), (-14, 100)], tilt=4)
    return b


def b6_groat():
    b = wall("#6e6248", "#5e5238", "#2a1c12", 660) + rug(760, 850, 560, "#4a3028") + glow(1000, 560, 460, "#ffc873", .45)
    b += g(table(0, 0, 220, 110, "#6a4a30"), 1000, 660, 1.0) + candle(930, 662, 1.5) + circ(1080, 654, 12, "#b8703a") + circ(1080, 654, 7, "#d08a4a") + g(rect(-14, -44, 28, 44, "#c8a860", 4), 1030, 662, 1.0)
    b += b6_uvar_bed(430, 800, 1.45) # BEDDONE
    b += shubin(820, 880, 1.7, -1, arm=[(-20, 50), (-50, 36)], arm2=[(-10, 70), (-30, 20)], tilt=-8)
    return b


# ---------------------------------------------------------------- XXXI
def b6_anna_bed():
    b = b6_bedroom(True, False, False)
    b += g(rect(-200, -60, 400, 60, "#4a2e1c", 8) + rect(-210, -230, 24, 230, "#4a2e1c") + rect(190, -150, 24, 150, "#4a2e1c") + rect(-190, -130, 380, 100, "#f0e8de", 22) + path("M-30 -110 C0 -150 140 -150 190 -110 L190 -40 L-30 -40 Z", "#8a5a8a") + ell(-130, -140, 60, 26, "#f4efe2") + circ(-130, -170, 32, SKIN) + path("M-162 -176 C-156 -216 -106 -216 -98 -178 C-120 -190 -148 -186 -162 -176 Z", "#c8a064"), 560, 800, 1.5)
    b += zoya(1000, 880, 1.7, -1, arm=[(-30, 40), (-60, 58)], arm2=[(-10, 60), (-14, 100)]) + g(table(0, 0, 130, 90, "#7a5a3a"), 1200, 700, 1.0) + b6_bottle(1180, 700, .8, "#6a4a2a") + cup(1230, 686, 1.0)
    return b


def b6_elena_hands():
    b = b6_bedroom(True, False, False)
    b += g(rect(-200, -60, 400, 60, "#4a2e1c", 8) + rect(-210, -230, 24, 230, "#4a2e1c") + rect(190, -150, 24, 150, "#4a2e1c") + rect(-190, -130, 380, 100, "#f0e8de", 22) + path("M-30 -110 C0 -150 140 -150 190 -110 L190 -40 L-30 -40 Z", "#8a5a8a") + ell(-130, -140, 60, 26, "#f4efe2") + circ(-130, -170, 32, SKIN) + path("M-162 -176 C-156 -216 -106 -216 -98 -178 C-120 -190 -148 -186 -162 -176 Z", "#c8a064"), 540, 800, 1.5)
    b += chair(900, 880, 1.4, "#4a2e1c", -1) + elena(900, 890, 1.65, -1, sit=True, seat="#4a2e1c", arm=[(-30, 30), (-70, 6)], arm2=[(-20, 40), (-56, 30)], tilt=10)
    return b


def b6_corridor():
    b = wall("#8a7e70", "#7a6e60", "#3a251c", 700) + rect(520, 200, 360, 500, "#4a3024", 8) + rect(540, 220, 320, 220, "#5a3e2a", 4) + rect(540, 460, 320, 220, "#5a3e2a", 4) + circ(840, 460, 12, GOLD)
    b += glow(700, 700, 300, "#ffc873", .35) + rect(530, 690, 340, 8, "#ffd88a", e=op(.8)) + rect(0, 700, W, 200, "#3a251c") + rug(700, 840, 640, "#5a2a3c")
    b += lamp(1330, 600, .8, "#d89a40", True) + g(table(0, 0, 160, 100, "#7a5a3a"), 1330, 610, 1.0)
    b += shubin(1000, 880, 1.5, 1, arm=[(10, 60), (6, 100)], tilt=-8) + zoya(300, 880, 1.6, -1, arm=[(-4, 50), (-4, 28)]) + maid(1180, 880, 1.45, 1, arm=[(10, 60), (0, 30)])
    b += g(ell(0, 0, 14, 8, "#00000030"), 0, 0, 0.0)
    return b


def b6_club():
    b = wall("#4a5a48", "#3e4e3c", "#2a1c12", 650) + rug(800, 840, 760, "#3a4a38") + glow(800, 600, 640, "#ffc873", .35)
    b += g(path("M-220 -20 L220 -20 L240 60 L-240 60 Z", "#2e5a3e") + ell(0, -20, 240, 40, "#3a6a48") + rect(-200, 60, 18, 130, "#2a1a14") + rect(182, 60, 18, 130, "#2a1a14"), 800, 640, 1.3)
    b += "".join(rect(700 + i * 36, 630 + (i % 2) * 8, 26, 36, "#f4efe0", 3) for i in range(5)) + lamp(800, 640, .7, "#d89a40", True)
    b += nikolai(480, 880, 1.7, 1, arm=[(20, 60), (60, 40)], arm2=[(-2, 60), (6, 100)], tilt=-4)
    b += man(1180, 880, 1.6, -1, coat="#3a3a48", hair="#d0ccc4", style="bald", beard=None, moust="#d0ccc4", wide=1.2, arm=[(-30, 60), (-80, 40)]) + specs(1180, 880, 1.6, -1, hy=-292, hx=14)
    return b


# ---------------------------------------------------------------- export
SCENES_6 = [
    ("XXVI", 1, "601_sickroom_vigil", b6_sickroom),
    ("XXVI", 3, "602_whisper_in_drawing_room", b6_drawing_whisper),
    ("XXVI", 5, "603_elena_prays", b6_elena_prays),
    ("XXVII", 1, "604_garden_talk", b6_garden_talk),
    ("XXVII", 16, "605_bersenev_workbench", b6_bersenev_workshop),
    ("XXVII", 17, "606_morning_note", b6_morning_note),
    ("XXVIII", 1, "607_waiting_for_twelve", b6_waiting),
    ("XXVIII", 2, "608_she_comes_in", b6_embrace),
    ("XXVIII", 13, "609_on_the_sofa", b6_sofa_together),
    ("XXVIII", 23, "610_duty", b6_duty),
    ("XXVIII", 37, "611_bowed_head", b6_bowed),
    ("XXVIII", 52, "612_raised_finger", b6_finger),
    ("XXVIII", 60, "613_leave_me", b6_sendaway),
    ("XXIX", 1, "614_study_pacing", b6_study_pacing),
    ("XXIX", 17, "615_shubin_jests", b6_study_jest),
    ("XXIX", 25, "616_coffee_and_rusks", b6_coffee),
    ("XXIX", 43, "617_mirror_and_footman", b6_mirror),
    ("XXX", 1, "618_elena_hemming", b6_elena_sewing),
    ("XXX", 2, "619_parents_bedroom", b6_parents_bedroom),
    ("XXX", 9, "620_nikolai_speech", b6_nikolai_speech),
    ("XXX", 21, "621_one_word", b6_accusation),
    ("XXX", 28, "619_parents_bedroom", b6_parents_bedroom),
    ("XXX", 38, "622_anna_faints", b6_faint),
    ("XXX", 45, "623_uvar_in_bed", b6_uvar_room),
    ("XXX", 51, "624_shubin_pacing", b6_shubin_pacing),
    ("XXX", 59, "625_copper_groat", b6_groat),
    ("XXXI", 1, "626_anna_in_bed", b6_anna_bed),
    ("XXXI", 2, "627_elena_kisses_hands", b6_elena_hands),
    ("XXXI", 11, "628_house_hushed", b6_corridor),
    ("XXXI", 16, "629_at_the_club", b6_club),
]

PART_ART_6 = {
    "XXVI": "603_elena_prays",
    "XXVII": "604_garden_talk",
    "XXVIII": "609_on_the_sofa",
    "XXIX": "615_shubin_jests",
    "XXX": "621_one_word",
    "XXXI": "626_anna_in_bed",
}

FIGURES_6 = [
    {"part": "XXVI", "after": 3, "art": "601_sickroom_vigil", "caption": "Bersenev keeps the night watch at Insarov's bedside", "caption_ru": "Берсенев у постели больного Инсарова"},
    {"part": "XXVIII", "after": 22, "art": "610_duty", "caption": "Elena by the window: \"I know no other duty\"", "caption_ru": "Елена у окна: «Я не знаю другого долга»"},
    {"part": "XXIX", "after": 24, "art": "616_coffee_and_rusks", "caption": "Coffee and rusks in Nikolai Artemyevich's study", "caption_ru": "Кофе и сухарики в кабинете Николая Артемьевича"},
    {"part": "XXX", "after": 8, "art": "620_nikolai_speech", "caption": "Nikolai Artemyevich begins his sermon", "caption_ru": "Николай Артемьевич читает наставление"},
    {"part": "XXX", "after": 50, "art": "624_shubin_pacing", "caption": "Shubin and Uvar Ivanovich in the night", "caption_ru": "Шубин и Увар Иванович ночью"},
    {"part": "XXXI", "after": 10, "art": "627_elena_kisses_hands", "caption": "Elena beside her mother's bed", "caption_ru": "Елена у постели матери"},
]
