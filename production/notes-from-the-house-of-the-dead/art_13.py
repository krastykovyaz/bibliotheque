#!/usr/bin/env python3
"""Notes from the House of the Dead, block 13 (II.4-II.5): Akulka's husband; the summer season."""
from dead_common import *
import math
try:
    import art_13h as HK
except ImportError:
    HK = None


# ------------------------------------------------------------------ helpers
def b13_shishkov(x, y, s=1.0, flip=1, **k):
    return convict(x, y, s, flip, **{**dict(hair="#5a3a22", moust="#5a3a22", wide=1.05), **k})


def b13_cherevin(x, y, s=1.0, flip=1, **k):
    return convict(x, y, s, flip, **{**dict(hair="#6a6a66", beard=("#7a7a76", 30), wide=1.1), **k})


def b13_sick(x, y, s=1.0, flip=1, **k):
    return man(x, y, s, flip, **{**dict(coat="#cfc8b8", trousers="#b8b0a0", hair="#3a2a1a", style="short", wide=1.0), **k})


def b13_akulka(x, y, s=1.0, flip=1, **k):
    return woman(x, y, s, flip, **{**dict(dress="#b86a6a", hair="#f0e6c8", style="long", wide=.95), **k})


def b13_filka(x, y, s=1.0, flip=1, **k):
    return man(x, y, s, flip, **{**dict(coat="#8a3a3a", trousers="#2a2a40", hair="#7a4a22", style="short", moust="#7a4a22", shirt="#e8d8a8", wide=1.1), **k})


def b13_ankudim(x, y, s=1.0, flip=1, **k):
    return man(x, y, s * 1.05, flip, **{**dict(coat="#a0683a", trousers="#3a2a20", hair="#d8d4cc", style="short", beard=("#d8d4cc", 44), wide=1.55, tall=1.0), **k})


def b13_mother(x, y, s=1.0, flip=1, **k):
    return woman(x, y, s * .96, flip, **{**dict(dress="#5a4a3a", hair="#bdb6aa", style="scarf", wide=1.0), **k})


def b13_ground(y, col="#8a7a5a", col2="#5a4a30"):
    return vgrad(0, y, W, H - y, col, col2)


def b13_log_wall(y0=0, y1=620, col="#8a5e34"):
    b = rect(0, y0, W, y1 - y0, col)
    for yy in range(y0, y1, 54):
        b += rect(0, yy, W, 6, "#00000030") + rect(0, yy + 6, W, 4, "#ffffff10")
    return b


def b13_cottage(lit=True, night=False):
    """interior of a poor izba: log wall, small window, bench, stove corner"""
    b = b13_log_wall(0, 640, "#7a5430" if not night else "#4a3220") + rect(0, 640, W, 260, "#3a2a1e") + rect(0, 626, W, 16, "#2a1c12")
    b += rect(1180, 150, 220, 170, "#3a2a1c") + rect(1192, 162, 196, 146, "#c0d0e0" if not night else "#1a2236") + rect(1288, 162, 8, 146, "#3a2a1c") + rect(1192, 232, 196, 8, "#3a2a1c")
    b += rect(60, 420, 340, 220, "#d8d0c0", 10) + rect(60, 410, 340, 22, "#c0b6a2", 6) + rect(140, 520, 100, 70, "#2a1a14", 8) + glow(190, 556, 90, "#ff8a30", .5)
    return b


def b13_sky(top="#9ab0cc", mid="#cddbe6", bot="#efe6d0", h=520):
    return vgrad(0, 0, W, h, top, mid, bot)


def b13_town_row(y, seed=4):
    r = R(seed)
    b = ""
    x = -40
    while x < W:
        w = r.uniform(130, 220)
        h = r.uniform(80, 130)
        b += rect(x, y - h, w, h, r.choice(["#8a6a48", "#7a5a3c", "#9a7a54"])) + path(f"M{x-10} {y-h} L{x+w/2} {y-h-48} L{x+w+10} {y-h} Z", r.choice(["#5a3a2a", "#4a4a44", "#6a4a34"]))
        b += rect(x + w * .3, y - h * .7, 30, 36, "#e0d0a0") if r.random() > .3 else ""
        x += w + 8
    return b


# ------------------------------------------------------------------ II.4
def narrator_listens():
    b = rect(0, 0, W, 640, "#6a6458") + rect(0, 640, W, 260, "#2e2620") + path(f"M0 0 L{W} 0 L{W} 110 Q800 30 0 110 Z", "#4a4438")
    b += window_barred(1240, 140, 170, 120, night=True) + glow(1330, 200, 140, "#6a86b8", .2)
    b += glow(150, 330, 380, "#ffc873", .38) + rect(140, 190, 20, 20, "#3a3028") + g(path("M0 0 L18 0 L10 -26 L8 -26 Z", "#d8c890") + circ(9, -34, 7, "#ffc83a"), 150, 250)
    def bed(x, y, w=420):
        return rect(x, y, w, 24, "#4a3a2a") + rect(x + 10, y + 24, 16, 84, "#2a2018") + rect(x + w - 26, y + 24, 16, 84, "#2a2018") + rect(x + 4, y - 14, w - 8, 18, "#b8b0a0", 6)
    b += bed(80, 590, 400) + bed(560, 590, 520) + bed(1120, 590, 440)
    # sitting figures: hip rests on the bed top (y = bed top + 100*s)
    b += b13_sick(780, 590 + 130, 1.3, 1, sit=True, arm=[(40, 20), (96, -10)], arm2=[(20, 60), (60, 90)]) 
    b += b13_sick(1330, 590 + 130, 1.3, -1, sit=True, arm=[(14, 70), (40, 100)], arm2=[(0, 60), (10, 100)], hair="#7a7a76", beard=("#7a7a76", 30))
    b += goryanchikov(260, 590 + 120, 1.2, 1, sit=True, chained=False, coat="#cfc8b8", arm=[(10, 70), (40, 100)], arm2=[(0, 60), (20, 90)])
    b += ell(800, 800, 520, 30, "#00000050")
    return b


def ankudim_bazaar():
    b = b13_sky() + b13_town_row(520, 7) + b13_ground(520, "#a89878", "#6a5a3c")
    # stalls with honey jars
    for sx, col in ((190, "#a85a3a"), (1400, "#4a6a8a")):
        b += rect(sx - 130, 330, 260, 18, col) + path(f"M{sx-150} 346 L{sx+150} 346 L{sx+110} 400 L{sx-110} 400 Z", col) + rect(sx - 120, 470, 240, 14, "#5a3c22") + rect(sx - 110, 484, 12, 80, "#3a2616") + rect(sx + 98, 484, 12, 80, "#3a2616")
        b += "".join(path(f"M{sx-100+i*50} 470 l0 -34 q22 -8 44 0 l0 34 Z", "#d8a032") for i in range(4))
    b += ell(800, 640, 700, 60, "#6a5a3c", op(.5))
    # townsfolk bowing
    for x, y, s, fl in ((420, 620, 1.1, 1), (560, 650, 1.2, 1), (1070, 650, 1.2, -1), (1210, 620, 1.1, -1)):
        b += peasant(x, y, s, fl, arm=[(14, 70), (30, 60)], coat=["#6a5a44", "#7a6a50", "#5a6a54", "#8a6a50"][int(x) % 4])
    b += peasantwoman(700, 610, 1.0, 1) + peasantwoman(930, 600, 1.0, -1, dress="#6a7a8a")
    # bowing: tilt the figures slightly
    b += b13_ankudim(820, 760, 1.55, 1, arm=[(30, 60), (70, 80)], arm2=[(-16, 60), (-30, 100)])
    b += ell(820, 770, 150, 20, "#00000040")
    return b


def filka_demands():
    b = b13_sky("#a8b8cc", "#d0dce4", "#efe2c8") + b13_log_wall(240, 560, "#8a6a44") + hill(240, "#6a8a5a", 3, 10)
    b += b13_ground(560, "#a08a62", "#6a5a3c")
    b += rect(980, 250, 260, 330, "#6a4a2c") + rect(990, 260, 110, 320, "#7a5a38") + rect(1120, 260, 110, 320, "#7a5a38") + path("M960 252 L1110 190 L1260 252 Z", "#4a3a2c")
    b += rect(60, 440, 360, 140, "#7a5a38") + rect(70, 450, 340, 10, "#5a3c22") + circ(130, 430, 40, "#d9a850") + circ(200, 410, 36, "#c09030")
    # old Ankudim shaking with rage on the right, Filka on the left swaggering
    b += b13_filka(560, 800, 1.55, 1, arm=[(60, 10), (110, -30)], arm2=[(30, 60), (60, 60)])
    b += b13_ankudim(1010, 800, 1.55, -1, arm=[(50, -10), (90, -60)], arm2=[(-20, 60), (-10, 100)])
    # purse of money in Filka's hand: stack of coins on ground
    b += ell(800, 790, 40, 10, "#c8a030") + ell(800, 780, 34, 9, "#e0b840") + ell(800, 771, 28, 8, "#c8a030")
    b += path("M860 330 l16 -20 l8 22 l20 -14 l-6 26", "none", "#c04a3a", 4)
    return b


def mother_urges():
    b = b13_cottage()
    b += rect(520, 660, 640, 50, "#6a4a2c") + rect(520, 705, 18, 60, "#3a2616") + rect(1140, 705, 18, 60, "#3a2616")
    b += b13_sick(0, 0, 0.01)  # placeholder (zero-size) keeps palette
    # Shishkov sprawled on the bench, head on arm, mother standing over him
    b += path("M560 620 L1120 600 L1130 650 L560 664 Z", "#4a4036") + ell(620, 612, 60, 24, "#c8c0b0")
    b += b13_shishkov(1080, 640, 1.0, -1, sit=False, tilt=0) if False else ""
    b += g(b13_shishkov(0, 0, 1.0, 1, coat="#6a6258", arm=[(10, 60), (30, 90)]), 1120, 622, 1.0, 1, 'transform="rotate(0)"') if False else ""
    b += g(b13_shishkov(0, 0, 1.0, 1, arm=[(10, 40), (30, 70)]), 700, 640, 1.0, 1, "") if False else ""
    b += g(b13_shishkov(0, 0, 1.0, 1), 0, 0, 1) if False else ""
    # lying man: rotate a standing man by -90 about his hip
    lying = g(b13_shishkov(0, 0, 1.0, 1, hair="#5a3a22"), 0, 0, 1)
    b += f'<g transform="translate(1000 628) rotate(-88) scale(1.18)">{b13_shishkov(0, 0, 1.0, 1)}</g>'
    b += b13_mother(430, 840, 1.7, -1, arm=[(30, 30), (90, -20)], arm2=[(-20, 50), (-10, 100)])
    b += glow(1280, 230, 260, "#ffe9b0", .25)
    b += rect(1300, 560, 120, 80, "#d8b070") + ell(1360, 560, 60, 14, "#e8c890") + "".join(ell(1330 + i * 30, 540, 12, 8, "#c88a40") for i in range(3))  # gingerbread on a board
    return b


def storeroom_bride():
    b = rect(0, 0, W, 900, "#3a2a22") + b13_log_wall(0, 640, "#5a3c24") + rect(0, 640, W, 260, "#2a1c14")
    b += g(rect(-30, -230, 60, 230, "#4a3220") + rect(-24, -220, 48, 8, "#8a8a92"), 140, 640) + "".join(rect(1250 + i * 70, 340 + (i % 2) * 40, 54, 220, "#6a4a30", 6) + rect(1250 + i * 70, 340 + (i % 2) * 40, 54, 10, "#8a6a40") for i in range(3))
    b += glow(800, 360, 420, "#ffd590", .35) + tallow(300, 560, 1.4)
    # bed
    b += rect(520, 560, 620, 40, "#d8cdb8", 12) + rect(500, 590, 660, 26, "#6a4a2c") + rect(500, 616, 22, 60, "#3a2616") + rect(1138, 616, 22, 60, "#3a2616") + ell(640, 548, 90, 22, "#efe6d4")
    # whip beside the bed
    b += path("M1180 640 C1230 650 1250 700 1300 706", "none", "#2a1a10", 6) + line(1178, 640, 1160, 600, "#6a4a2c", 9)
    b += b13_akulka(850, 600, 1.4, -1, sit=True, arm=[(10, 60), (40, 20)], arm2=[(0, 60), (10, 90)], seat=None) if False else ""
    b += b13_akulka(860, 604, 1.45, -1, sit=True, arm=[(10, 56), (-10, 100)], arm2=[(-10, 56), (0, 96)])
    b += b13_shishkov(560, 790, 1.55, 1, chained=False, arm=[(20, 20), (64, -20)], arm2=[(18, 40), (60, -10)], coat="#6a6a68")
    b += path("M560 760 L560 770", "none", "#000", 1)
    return b


def bazaar_run():
    b = b13_sky("#a0b4d0", "#d2dce6", "#f0e2c4") + b13_town_row(470, 9) + b13_ground(470, "#a89878", "#6a5a3c")
    b += rect(60, 340, 240, 14, "#a85a3a") + rect(80, 354, 10, 130, "#5a3c22") + rect(270, 354, 10, 130, "#5a3c22") + rect(1300, 340, 240, 14, "#4a6a8a") + rect(1320, 354, 10, 130, "#5a3c22") + rect(1510, 354, 10, 130, "#5a3c22")
    b += "".join(ell(1360 + i * 40, 520, 18, 12, c) for i, c in enumerate(["#d86a3a", "#e0c040", "#6aa04a"]))
    # girls whispering
    b += peasantwoman(150, 720, 1.2, 1) + peasantwoman(260, 700, 1.1, -1, dress="#8a6a8a") + peasantwoman(1400, 700, 1.15, -1, dress="#6a8a7a")
    # drunk Shishkov rushing to the left, three men hauling him back to the right
    b += b13_shishkov(720, 800, 1.7, -1, arm=[(-50, 40), (-110, 10)], arm2=[(-40, 20), (-90, -40)], chained=False, coat="#8a6a50")
    b += peasant(1000, 790, 1.6, -1, arm=[(-40, 30), (-80, 30)]) + peasant(1160, 800, 1.55, -1, coat="#5a6a54", arm=[(-30, 30), (-70, 20)]) + peasant(880, 770, 1.5, -1, coat="#6a5a64", arm=[(-30, 20), (-60, 0)])
    b += "".join(ell(820 + i * 90, 790, 70, 12, "#00000030") for i in range(2))
    return b


def window_tears():
    b = b13_cottage(True, True)
    b += rect(200, 560, 14, 100, "#4a3220") + glow(1290, 240, 260, "#7a96c8", .25)
    # Akulka at the window, her back to us, head bowed
    b += b13_akulka(1230, 650, 1.65, -1, sit=True, arm=[(-10, 60), (-30, 100)], arm2=[(10, 56), (-20, 70)], seat="#6a4a2c", tilt=-8)
    b += rect(1140, 570, 220, 26, "#6a4a2c") + rect(1150, 596, 14, 70, "#3a2616") + rect(1330, 596, 14, 70, "#3a2616")
    # Shishkov: a dark brooding shape at the left, mother in the doorway
    b += tallow(640, 600, 1.2)
    b += g(b13_shishkov(0, 0, 1.0, 1, coat="#34302c", trousers="#24201c", hair="#241a12", moust="#241a12"), 520, 760, 1.65, 1) + glow(520, 560, 300, "#000000", .35)
    b += rect(820, 300, 170, 340, "#1a1410") + b13_mother(906, 640, 1.2, -1, dress="#3a302a", arm=[(10, 60), (30, 100)])
    return b


def filka_substitute():
    b = b13_cottage(True, False)
    b += glow(800, 360, 520, "#ffe0a0", .3) + table(800, 540, 560, 200, "#e9dfc6")
    b += "".join(plate(640 + i * 110, 540, c, .7) for i, c in enumerate(["#b8602c", "#c89048", "#6a8a4a"])) + cup(960, 536) + samovar(1080, 548, .9)
    # Filka lording at the head of the table, hat askew; torban on the bench; hosts serving
    b += b13_filka(800, 880, 1.45, 1, sit=True, arm=[(60, 30), (110, 0)], arm2=[(40, 40), (60, 0)], seat="#6a4a2c") if False else ""
    b += b13_filka(800, 860, 1.5, 1, sit=True, arm=[(50, 30), (110, -10)], arm2=[(40, 50), (30, 30)], seat="#6a4a2c")
    b += peasantwoman(380, 800, 1.5, 1, arm=[(20, 50), (60, 20)]) + peasant(1260, 820, 1.55, -1, arm=[(10, 60), (-30, 40)], coat="#7a6a50")
    # torban
    b += g(ell(0, 0, 36, 26, "#8a5a2a") + circ(0, 0, 9, "#2a1a10") + rect(20, -6, 130, 10, "#6a4220") + circ(158, -4, 8, "#4a2a14"), 1360, 640, 1.0, 1, 'transform-origin="0 0"')
    b += rect(1330, 640, 160, 14, "#4a3220") + rect(1340, 654, 10, 60, "#3a2616")
    return b


# ------------------------------------------------------------------ II.5
def palisade_chink():
    b = b13_sky("#7aa0d0", "#a8c8e4", "#e4ecf0", 520) + "".join(ell(x, y, w, 26, "#ffffff", op(.7)) for x, y, w in ((300, 130, 160), (800, 90, 220), (1300, 160, 140)))
    b += hill(430, "#7aa46a", 4, 12) + rect(0, 440, W, 460, "#7a9a5a") + tufts(5, 460, 540, 30, "#4a7a3a")
    # rampart with fresh green seen through a gap
    b += palisade(-20, 1640, 880, 760, "#4a3a2c", 6)
    b += rect(560, 300, 190, 580, "#7ab0d8") + rect(560, 440, 190, 440, "#7aa05a") + path("M560 560 Q650 500 750 540 L750 880 L560 880 Z", "#6a9048") + tufts(6, 600, 840, 14, "#3a6a2c", 750) 
    b += rect(540, 290, 16, 600, "#3a2c20") + rect(752, 290, 16, 600, "#3a2c20")
    b += b13_sick(0, 0, .01) if False else ""
    b += goryanchikov(420, 900, 2.3, 1, arm=[(20, 60), (60, 70)], arm2=[(10, 50), (70, 20)], coat=CONV)
    b += glow(660, 520, 260, "#ffffff", .22)
    return b


def easter_priest():
    b = b13_sky("#9cc0e0", "#d4e4ee", "#f4eed8") + palisade(-10, 1620, 520, 250, "#4a3a2c", 3) + b13_ground(520, "#c8bea0", "#8a7a5a")
    b += rect(40, 280, 420, 240, "#e4dcc8") + rect(40, 270, 420, 20, "#6a5a48") + "".join(window_barred(70 + i * 130, 330, 100, 80) for i in range(3))
    b += ell(800, 800, 760, 60, "#a89870", op(.4))
    # convicts in clean jackets in two rows
    for i, x in enumerate(range(230, 1450, 150)):
        b += convict(x, 700 + (i % 2) * 40, 1.0 + (i % 2) * .12, 1 if x < 800 else -1, hair=["#3a2a1a", "#241a14", "#b0602a", "#c8a860"][i % 4])
    # priest, deacon with censer, cross
    b += man(800, 880, 1.65, 1, coat="#e8dcb0", trousers="#b8a878", hair="#5a4a3a", style="long", beard=("#5a4a3a", 46), arm=[(20, 60), (50, 10)], arm2=[(10, 50), (40, 40)])
    b += g(rect(-5, -90, 10, 150, "#d9a850") + rect(-28, -66, 56, 10, "#d9a850"), 880, 560, 1.3) + glow(880, 480, 120, "#fff0b0", .4)
    b += man(660, 880, 1.5, 1, coat="#3a3a50", trousers="#2a2a3a", hair="#3a2a1a", style="long", arm=[(20, 70), (50, 60)])
    b += officer(1100, 880, 1.5, -1, arm=[(10, 60), (20, 90)])
    # egg and bread on a cloth
    b += rect(1260, 760, 200, 18, "#f4f0e4") + ell(1310, 752, 20, 26, "#c0382c") + ell(1360, 752, 20, 26, "#e0b040") + ell(1420, 758, 36, 18, "#d8a860")
    return b


def clay_pit():
    b = b13_sky("#a8c4e0", "#dfe8e8", "#f6eacc") + hill(430, "#8aa070", 5, 18) + rect(0, 520, W, 380, "#9a6a40") + vgrad(0, 540, W, 360, "#a8744a", "#6a4428")
    b += ell(800, 640, 900, 120, "#7a5030", op(.8)) + ell(520, 700, 300, 50, "#8a5a38") + ell(1180, 720, 260, 40, "#8a5a38")
    # drying bricks in rows
    b += "".join(rect(60 + i * 50, 560 + (j % 2) * 6, 42, 20, "#c0623c") for i in range(5) for j in range(2)) + "".join(rect(1250 + i * 50, 580 + j * 24, 42, 20, "#c8683c") for i in range(5) for j in range(3))
    b += rect(0, 420, W, 30, "#a8c8de") + path("M0 420 Q400 410 800 420 T1600 420", "none", "#e8f0f6", 3)
    # figures: treading clay, carrying water, moulding bricks
    clay = dict(coat="#9a9288", trousers="#7a6a58")
    b += convict(450, 740, 1.4, 1, arm=[(30, 40), (60, 20)], arm2=[(10, 50), (30, 30)], **clay) + convict(640, 760, 1.4, -1, chained=True, arm=[(10, 60), (-10, 90)], **clay)
    b += g(path("M-30 0 L-22 -50 L22 -50 L30 0 Z", "#8a5a2a") + rect(-28, -50, 56, 8, "#5a3a1a") + path("M-60 -70 L-24 -40 M60 -70 L24 -40", "none", "#3a2a1a", 5), 1000, 840, 1.0)
    b += convict(1020, 800, 1.5, -1, arm=[(30, 10), (-30, 40)], arm2=[(-20, 30), (-40, 10)], **clay) + convict(1290, 800, 1.5, 1, arm=[(40, 30), (80, 80)], arm2=[(30, 50), (60, 100)], **clay)
    b += g(rect(-60, 0, 120, 16, "#a8744a") + rect(-50, -22, 100, 22, "#c0623c"), 1280, 880)
    return b


def irtysh_bricks():
    b = b13_sky("#7aa8d8", "#b8d4ec", "#f2ecd8", 460)
    b += rect(0, 420, W, 200, "#a8c8dc") + "".join(path(f"M{x} {y} q30 -8 60 0", "none", "#f0f6fa", 3) for x, y in ((120, 450), (420, 500), (800, 470), (1180, 520), (1440, 460)))
    b += rect(0, 380, W, 40, "#b8b890") + hill(380, "#c4b880", 11, 12) + b13_ground(600, "#a89870", "#6a5a3c")
    b += rect(0, 580, W, 40, "#c0a870") + ell(1200, 560, 150, 24, "#00000020")
    b += rect(1180, 300, 240, 140, "#c8c0a8") + path("M1160 300 L1300 230 L1440 300 Z", "#7a4a3a") + rect(1210, 340, 36, 50, "#3a2c3a") + rect(1360, 340, 36, 50, "#3a2c3a")
    # the narrator with bricks on a rope, bent under load, climbing the bank
    b += goryanchikov(560, 860, 1.5, 1, arm=[(-20, 60), (-50, 100)], arm2=[(-10, 60), (-40, 100)], coat="#8a8478")
    b += g(rect(-48, -4, 96, 30, "#c0623c") + rect(-36, -34, 72, 30, "#b85a34") + rect(-26, -62, 52, 28, "#c8683c") + path("M10 -70 Q60 -120 110 -150 M-30 -10 Q-10 40 40 90", "none", "#8a7a5a", 5), 470, 560, 1.0, 1)
    b += convict(1000, 780, 1.1, -1, arm=[(0, 60), (-10, 90)]) + convict(1130, 760, 1.0, -1, coat="#807a70") + soldier(960, 800, 1.2, -1)
    b += g(rect(0, 0, 120, 14, "#6a5a40"), 820, 640)
    return b


def b13_group(xs, y, s, specs):
    return "".join(fn(x, y + dy, s * sc, fl, **kw) for x, (fn, dy, sc, fl, kw) in zip(xs, specs))


def dispute_steps():
    b = b13_sky("#c0b890", "#e4c890", "#f6d8a0", 520) + palisade(-10, 1620, 470, 200, "#4a3a2c", 2) + b13_ground(470, "#b8a47c", "#7a6a48")
    # barrack steps and wall on the right
    b += rect(850, 180, 800, 440, "#e0d8c4") + rect(850, 170, 800, 20, "#6a5a48") + window_barred(940, 280, 150) + window_barred(1220, 280, 150)
    b += rect(880, 560, 700, 24, "#8a6a3a") + rect(880, 584, 700, 24, "#7a5a2e") + rect(880, 608, 700, 24, "#6a4a22")
    b += glow(1200, 300, 600, "#ffb860", .18)
    # disputer in the middle, shouting; gloomy grey man eating in the corner; balalaika player sitting
    b += convict(420, 760, 1.55, 1, arm=[(50, 20), (110, -20)], arm2=[(-20, 40), (-40, 70)], hair="#5a3a22", moust="#5a3a22", wide=1.1)
    b += convict(240, 790, 1.5, 1, arm=[(40, 20), (70, 40)], hair="#241a14")
    b += convict(640, 770, 1.45, -1, arm=[(30, 40), (50, 20)], hair="#8a6a3a")
    b += convict(1000, 640, 1.4, -1, sit=True, arm=[(40, 60), (90, 70)], arm2=[(10, 60), (60, 90)], hair="#d8d4cc", beard=("#d8d4cc", 32), seat=None)
    b += g(ell(0, 0, 40, 30, "#d8c8a0") + path("M0 0 L110 -50", "none", "#6a4a2c", 6) + circ(0, 0, 10, "#2a1a10"), 1060, 700, 1.0, 1)
    b += convict(1330, 770, 1.45, -1, sit=False, arm=[(40, 70), (60, 40)], hair="#3a2a1a", beard=("#3a2a1a", 24))
    b += ell(800, 840, 700, 40, "#00000020")
    b += g(ell(0, 0, 40, 12, "#9a8a70") + path("M-34 0 Q0 24 34 0", "#6a5a3c"), 1180, 706)
    return b


def b13_yardbg(sky=("#b0c4dc", "#dce4e8", "#f2e8cc")):
    return b13_sky(*sky) + palisade(-10, 1620, 450, 190, "#4a3a2c", 2) + b13_ground(450, "#c0b48c", "#8a7a5a") + rect(0, 140, 480, 320, "#e0d8c4") + rect(0, 130, 480, 20, "#6a5a48") + window_barred(60, 240, 130) + window_barred(260, 240, 130)


def clerk_inspector():
    b = b13_yardbg()
    b += ell(800, 800, 760, 60, "#8a7a5a", op(.3))
    b += convict(640, 800, 1.65, 1, arm=[(40, 20), (90, -60)], arm2=[(0, 50), (30, 70)], hair="#5a3a22", moust="#5a3a22", wide=.9, coat="#a09a8c")
    b += g(rect(-4, -60, 90, 70, "#e8e0cc", 4) + path("M2 -50 l70 0 M2 -40 l70 0 M2 -30 l56 0", "none", "#8a7a6a", 3), 830, 620, 1.0, 1)
    b += convict(380, 800, 1.5, 1, arm=[(30, 40), (50, 30)], hair="#241a14") + convict(960, 790, 1.5, -1, arm=[(20, 50), (40, 40)], hair="#8a6a3a") + convict(1150, 820, 1.55, -1, arm=[(30, 40), (60, 30)], hair="#3a2a1a", beard=("#3a2a1a", 30))
    b += man(1360, 810, 1.45, -1, coat="#e8e4da", trousers="#8a8478", hair="#7a6a58", style="cook", arm=[(20, 60), (40, 60)], apron=True)
    b += convict(160, 830, 1.4, 1, hair="#c8a860", arm=[(10, 60), (20, 90)])
    return b


def kvasov_major():
    b = b13_yardbg(("#a8b8cc", "#d0dce4", "#ece0c4"))
    b += ell(800, 800, 760, 60, "#8a7a5a", op(.3))
    b += convict(780, 820, 1.55, 1, arm=[(50, 30), (100, -30)], arm2=[(30, 50), (50, 30)], hair="#b0602a", moust="#b0602a", wide=.8, tall=.9, coat="#8a7a62")
    b += skuratov(1060, 820, 1.5, -1, arm=[(20, 60), (30, 90)]) + convict(500, 810, 1.5, 1, arm=[(20, 40), (50, 20)], hair="#3a2a1a") + convict(330, 830, 1.5, 1, hair="#d8d4cc", beard=("#d8d4cc", 30)) + convict(1280, 820, 1.5, -1, hair="#241a14", arm=[(30, 40), (50, 30)])
    # the Major's house in the distance
    b += rect(900, 190, 260, 180, "#c8c0a8") + path("M880 190 L1030 130 L1180 190 Z", "#6a3a2a")
    b += g(line(0, 0, 0, 0, "#000", 1), 0, 0)
    return b


def baklushin_kvasov():
    b = b13_yardbg(("#b0b4c8", "#e0d8d0", "#f4e0c0"))
    b += ell(800, 800, 760, 60, "#8a7a5a", op(.3))
    b += baklushin(520, 830, 1.65, 1, arm=[(50, 10), (110, -40)], arm2=[(-10, 50), (10, 90)], coat="#8a8478")
    b += convict(1050, 840, 1.45, -1, arm=[(20, 60), (10, 100)], hair="#b0602a", moust="#b0602a", wide=.8, tall=.88, coat="#7a6e5c")
    b += convict(780, 800, 1.4, 1, arm=[(30, 40), (60, 20)], hair="#241a14") + convict(260, 810, 1.45, 1, hair="#3a2a1a") + convict(1330, 810, 1.5, -1, hair="#8a6a3a", beard=("#8a6a3a", 24)) + convict(1470, 830, 1.35, -1, hair="#c8a860")
    return b


def kulikov_dogmatic():
    b = b13_yardbg(("#9cb4d4", "#d4e0ea", "#efe6d0"))
    b += ell(800, 800, 760, 60, "#8a7a5a", op(.3))
    b += convict(780, 830, 1.7, 1, hair="#4a3a2a", beard=("#4a3a2a", 34), wide=1.1, tall=1.05, arm=[(40, 40), (70, 20)], arm2=[(20, 60), (30, 100)], coat="#837c70")
    b += convict(1120, 830, 1.35, -1, hair="#9a9a96", beard=("#8a8a86", 26), arm=[(30, 40), (60, 20)], wide=.95) + convict(450, 830, 1.5, 1, hair="#241a14", arm=[(10, 60), (20, 80)]) + convict(290, 820, 1.45, 1, hair="#c8a860") + convict(1330, 810, 1.5, -1, hair="#5a3a22") + convict(1470, 830, 1.4, -1, hair="#241a14")
    b += g(rect(-12, -8, 24, 8, "#4a3a2a"), 780, 840)
    return b


def lomov_family():
    b = b13_sky("#a8c4dc", "#dce6e8", "#f4ecd2") + b13_ground(560, "#a89870", "#6a5a3c") + hill(430, "#7a9a64", 3, 14)
    # big log house and gate
    b += rect(980, 260, 600, 340, "#8a6a44") + "".join(rect(980, 260 + k * 40, 600, 5, "#00000030") for k in range(8)) + path("M950 262 L1280 150 L1610 262 Z", "#5a4a3a") + rect(1060, 340, 90, 120, "#e0d0a0") + rect(1060, 340, 90, 8, "#4a3a2c") + rect(1380, 330, 90, 120, "#e0d0a0")
    b += g(circ(0, -30, 26, "#c8c0b0") + rect(-30, -26, 60, 26, "#d8d0c0") + path("M-30 -10 q-16 -4 -14 10 M30 -10 q16 -4 14 10", "none", "#8a7a5a", 5), 1280, 600, 1.4, 1) if False else ""
    b += samovar(1280, 640, 1.2) + table(1290, 590, 220, 120, "#e9dfc6") if False else ""
    # hides stretched on frames
    for hx in (140, 340):
        b += rect(hx - 6, 380, 12, 200, "#4a3220") + rect(hx + 120, 380, 12, 200, "#4a3220") + rect(hx - 6, 380, 138, 10, "#4a3220") + path(f"M{hx+6} 394 L{hx+120} 394 L{hx+110} 540 L{hx+14} 540 Z", "#c8a070") + path(f"M{hx+30} 420 q40 20 60 0", "none", "#a8804a", 5)
    # the family: old father, three sons, uncle
    b += orlov(720, 830, 1.8, 1, hair="#d8d4cc", beard=("#d8d4cc", 56), coat="#4a3a30", trousers="#2a2420", arm=[(20, 60), (30, 100)]) if False else ""
    b += peasant(760, 840, 1.7, 1, coat="#5a4638", beard=("#c8c0b0", 56), hair="#c8c0b0", arm=[(30, 50), (60, 70)])
    b += peasant(560, 850, 1.6, 1, coat="#6a5a44", arm=[(30, 40), (70, 20)]) + peasant(930, 850, 1.6, -1, coat="#7a5a44", beard=("#3a2a1a", 40), hair="#3a2a1a") + peasant(380, 840, 1.55, 1, coat="#506a54", hair="#8a6a3a", beard=("#8a6a3a", 36))
    b += peasant(1130, 820, 1.55, -1, coat="#3a3a50", beard=("#241a14", 44), hair="#241a14", arm=[(10, 60), (-10, 100)])
    # vagrant stranger at the gate, a hunched silhouette with a bundle
    b += peasant(1500, 800, 1.3, -1, coat="#4a4a44", trousers="#3a3a34", hair="#3a2a1a", beard=("#3a2a1a", 36), arm=[(10, 60), (20, 70)]) + g(circ(0, 0, 26, "#6a5a40") + path("M0 -26 L0 -60", "none", "#4a3a2a", 5), 1420, 700, 1.0, 1)
    b += "".join(ell(x, 880, 120, 18, "#00000025") for x in (380, 560, 760, 930, 1130))
    return b


def major_gallops():
    b = b13_sky("#b8c0cc", "#e0dcd0", "#f0e2c0") + palisade(-10, 1620, 470, 200, "#4a3a2c", 2) + b13_ground(470, "#b8a47c", "#7a6a48")
    b += vgrad(0, 470, W, 60, "#a89870", "#a89870") + "".join(ell(300 + i * 220, 760 + (i % 2) * 40, 130, 14, "#8a7a5a", op(.35)) for i in range(5))
    # dust trail behind the droshky
    b += "".join(ell(1000 - i * 100, 700 + i * 8, 80 + i * 14, 40 + i * 6, "#c8b890", op(max(.1, .5 - i * .07))) for i in range(6))
    # droshky and horse galloping
    b += horse(340, 760, .85, -1, "#4a3220") if False else ""
    b += horse(1260, 770, 1.0, -1, "#5a3a26")
    b += g(rect(-120, -90, 240, 20, "#2a2a30") + rect(-110, -150, 200, 62, "#3a3a44") + circ(-80, -30, 46, "#2a2a30") + circ(80, -30, 46, "#2a2a30") + circ(-80, -30, 12, "#8a8a92") + circ(80, -30, 12, "#8a8a92") + line(100, -100, 190, -130, "#2a2a30", 6), 950, 770, 1.05, 1)
    b += major(950, 700, 1.15, -1, sit=True, arm=[(-50, 40), (-120, 20)], arm2=[(-30, 50), (-60, 80)]) if False else ""
    b += major(910, 700, 1.3, -1, arm=[(-50, 40), (-110, 0)], arm2=[(-20, 60), (-30, 100)])
    # Gavrilka: a convict standing at the left bent a little, hand to his side, sergeant beside
    b += convict(300, 830, 1.65, 1, arm=[(10, 60), (40, 80)], arm2=[(30, 70), (60, 50)], hair="#3a2a1a", moust="#3a2a1a", coat="#827c70")
    b += sergeant(520, 830, 1.6, 1, arm=[(20, 60), (50, 80)]) + convict(110, 850, 1.45, 1, hair="#c8a860", arm=[(10, 60), (20, 90)])
    b += g(rect(-40, 0, 80, 8, "#8a6a3a") + line(-40, 8, -50, 40, "#3a2a1a", 6), 700, 850)
    b += soldier(1500, 830, 1.55, -1)
    return b


def general_visit():
    b = b13_sky("#a8c8e8", "#e0ecf2", "#f8f0dc") + palisade(-10, 1620, 460, 190, "#4a3a2c", 2) + b13_ground(460, "#d0c4a0", "#9a8a68")
    b += rect(40, 150, 360, 320, "#f0ece0") + rect(40, 140, 360, 20, "#6a5a48") + window_barred(80, 240, 110) + window_barred(240, 240, 110)
    b += ell(800, 850, 800, 50, "#8a7a5a", op(.3))
    white = dict(coat="#f0eee4", trousers="#e4e0d2", hair="#3a2a1a")
    # two rows of convicts in white linen with black circle on the back, standing like idols
    for i, x in enumerate(range(140, 760, 130)):
        b += convict(x, 640, 1.0, 1, **{**white, "hair": ["#3a2a1a", "#241a14", "#b0602a", "#c8a860", "#5a3a22"][i % 5]}) + circ(x - 4, 520, 20, "#1a1a1e", op(.0))
    for i, x in enumerate(range(200, 800, 130)):
        b += convict(x, 770, 1.15, 1, **{**white, "hair": ["#241a14", "#5a3a22", "#8a6a3a", "#3a2a1a", "#c8a860"][i % 5]})
    # the big general with the suite, civilian in tail-coat
    b += man(1130, 860, 1.75, -1, coat="#2c3650", trousers="#1e2236", hair="#cfcac0", style="short", moust="#cfcac0", wide=1.45, chain=True, arm=[(10, 60), (-20, 70)], arm2=[(-10, 60), (-30, 70)])
    b += officer(1360, 830, 1.55, -1, hair="#3a2a20") + officer(1500, 790, 1.45, -1, hair="#7a6a4a") + man(1000, 800, 1.5, -1, coat="#1a1a22", trousers="#2a2a32", hair="#5a3c22", style="short", moust="#5a3c22", arm=[(10, 60), (20, 80)], shirt="#f4f0e4")
    b += major(1250, 760, 1.15, -1, coat="#3a3f66", hair="#2a2018", arm=[(10, 60), (20, 100)])
    b += glow(1200, 360, 400, "#ffe9b0", .12)
    return b


def b13_missing():
    return ""


# ------------------------------------------------------------------ the master lists
def _h(n):
    return getattr(HK, n) if HK is not None and hasattr(HK, n) else b13_missing


SCENES_13 = [
    ("II.4", 2, "1301_ward_night", _h("ward_night")),
    ("II.4", 3, "1302_narrator_listens", narrator_listens),
    ("II.4", 7, "1303_ankudim_bazaar", ankudim_bazaar),
    ("II.4", 9, "1304_filka_demands", filka_demands),
    ("II.4", 16, "1305_tarred_gate", _h("tarred_gate")),
    ("II.4", 18, "1306_mother_urges", mother_urges),
    ("II.4", 22, "1307_storeroom_bride", storeroom_bride),
    ("II.4", 28, "1308_bazaar_run", bazaar_run),
    ("II.4", 33, "1309_window_tears", window_tears),
    ("II.4", 35, "1310_filka_substitute", filka_substitute),
    ("II.4", 37, "1311_forest_cart", _h("forest_cart")),
    ("II.4", 43, "1312_bathhouse_night", _h("bathhouse_night")),
    ("II.5", 1, "1313_spring_yard", _h("spring_yard")),
    ("II.5", 2, "1314_palisade_chink", palisade_chink),
    ("II.5", 4, "1315_easter_priest", easter_priest),
    ("II.5", 5, "1316_clay_pit", clay_pit),
    ("II.5", 7, "1317_irtysh_bricks", irtysh_bricks),
    ("II.5", 8, "1318_dispute_steps", dispute_steps),
    ("II.5", 18, "1319_clerk_inspector", clerk_inspector),
    ("II.5", 22, "1320_kvasov_major", kvasov_major),
    ("II.5", 33, "1321_baklushin_kvasov", baklushin_kvasov),
    ("II.5", 44, "1322_kulikov_dogmatic", kulikov_dogmatic),
    ("II.5", 51, "1323_night_barrack", _h("night_barrack")),
    ("II.5", 54, "1324_lomov_family", lomov_family),
    ("II.5", 57, "1325_major_gallops", major_gallops),
    ("II.5", 61, "1326_yard_aftermath", _h("yard_aftermath")),
    ("II.5", 63, "1327_general_visit", general_visit),
]

PART_ART_13 = {"II.4": "1302_narrator_listens", "II.5": "1313_spring_yard"}

FIGURES_13 = [
    {"part": "II.4", "after": 3, "art": "1302_narrator_listens", "caption": "Shishkov tells his story in the night ward", "caption_ru": "Шишков рассказывает свою историю в ночной палате"},
    {"part": "II.4", "after": 9, "art": "1304_filka_demands", "caption": "Filka Morozov and old Ankudim", "caption_ru": "Филька Морозов и старик Анкудим"},
    {"part": "II.4", "after": 17, "art": "1305_tarred_gate", "caption": "The tarred gate", "caption_ru": "Вымазанные дёгтем ворота"},
    {"part": "II.4", "after": 25, "art": "1307_storeroom_bride", "caption": "The wedding night in the store-room", "caption_ru": "Брачная ночь в клети"},
    {"part": "II.4", "after": 38, "art": "1311_forest_cart", "caption": "The cart in the pine forest", "caption_ru": "Телега в сосновом лесу"},
    {"part": "II.5", "after": 2, "art": "1314_palisade_chink", "caption": "Through a chink in the palisade", "caption_ru": "В щель острожного частокола"},
    {"part": "II.5", "after": 8, "art": "1317_irtysh_bricks", "caption": "Carrying bricks on the Irtysh bank", "caption_ru": "С кирпичами на берегу Иртыша"},
    {"part": "II.5", "after": 32, "art": "1321_baklushin_kvasov", "caption": "Talk of the inspector in the yard", "caption_ru": "Толки о ревизоре во дворе"},
    {"part": "II.5", "after": 56, "art": "1325_major_gallops", "caption": "The Major gallops up", "caption_ru": "Майор прискакал"},
    {"part": "II.5", "after": 63, "art": "1327_general_visit", "caption": "The inspector general in the prison", "caption_ru": "Генерал-ревизор в остроге"},
]
