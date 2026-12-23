"""Block 7 of Hadji Murat: chapters XXI, XXII, XXIII (the farewell dinner in the camp, Nukha, the night before the flight)."""
import math
from artlib import *
from hmlib import *


# ---------------------------------------------------------------- local helpers
def kozlovsky(x, y, s=1.0, flip=1, **k):
    b = man(x, y, s, flip, **{**dict(coat="#2e4034", trousers="#25282c", hair="#a8a8a0", style="bald", moust="#a8a8a0", wide=1.12, tall=.98), **k})
    return b + g(rect(-34, -256, 20, 8, GOLD) + rect(20, -256, 20, 8, GOLD), x, y, s, flip)


def young_voront(x, y, s=1.0, flip=1, **k):
    return officer(x, y, s, flip, **{**dict(hair="#cdb88a", moust=None, coat="#2c3a30"), **k})


def baryat(x, y, s=1.0, flip=1, **k):
    return officer(x, y, s, flip, **{**dict(hair="#7a5a3a", moust="#7a5a3a", coat="#34445a", cap=False), **k})


def kirillov(x, y, s=1.0, flip=1, **k):
    return man(x, y, s, flip, **{**dict(coat="#50505e", trousers="#2a2a30", hair="#6a6a66", style="bald", moust="#6a6a66", wide=.95), **k})


def pristav(x, y, s=1.0, flip=1, **k):
    return officer(x, y, s, flip, **{**dict(coat="#3a4a5a", hair="#6a4a2a", moust="#6a4a2a", cap=False), **k})


def prop(x, y, s, flip, inner):
    return g(inner, x, y, s, flip)


def glass(x, y, s=1.0, col="#e8f0f6"):
    return g(path("M-8 -26 L8 -26 L5 -8 L-5 -8 Z", col, e=op(.9)) + rect(-1, -8, 2, 12, col) + rect(-7, 4, 14, 3, col), x, y, s)


def bottle(x, y, s=1.0, col="#2e5a3a"):
    return g(rect(-9, -52, 18, 52, col, 4) + rect(-4, -76, 8, 26, col, 2) + rect(-5, -78, 10, 5, "#c8a050"), x, y, s)


def coin_stack(x, y, n, s=1.0):
    return "".join(ell(x, y - k * 6 * s, 15 * s, 5 * s, GOLD if k % 2 else "#e0b858", 'stroke="#8a6a28" stroke-width="1"') for k in range(n))


def striped_tent_wall(col="#e6dcc4", fy=640):
    b = rect(0, 0, W, fy, col)
    for x in range(0, W, 110):
        b += rect(x, 0, 55, fy, "#00000010")
    b += "".join(path(f"M{x} 0 q55 90 110 0 Z", "#b8a888") for x in range(0, W, 110))
    return b


def moon_window(x, y, w, h, col=("#1a2440", "#3a4a78"), moon=True):
    b = rect(x - 12, y - 12, w + 24, h + 24, "#2a1a14", 6) + vgrad(x, y, w, h, *col)
    b += circ(x + w * .7, y + h * .3, 22, "#f2e8d0") + glow(x + w * .7, y + h * .3, 120, "#f0e0c0", .35) if moon else ""
    b += rect(x, y + h - 36, w, 36, "#10162a")
    b += line(x + w / 2, y, x + w / 2, y + h, "#2a1a14", 8) + line(x, y + h * .5, x + w, y + h * .5, "#2a1a14", 6)
    return b


def plank_floor(fy, c1="#6a4a30", c2="#2a1a10"):
    return vgrad(0, fy, W, H - fy, c1, c2) + "".join(line(800 + (x - 800) * .5, fy, x, H, "#00000040", 3) for x in range(-500, 2200, 150))


def divan(x, y, w, col="#8a3a34", h=100):
    return rect(x, y - h, w, h, col, 8) + rect(x, y - h, w, 14, "#d0a860", 6) + "".join(rect(x + 20 + k * 90, y - h + 24, 60, 30, "#00000022", 8) for k in range(int(w // 90)))


# ---------------------------------------------------------------- 701 the camp
def p701():
    b = sky("day") + mountains(470, seed=4, amp=150)
    b += hill(540, "#6f8556", 3, 20) + forest(560, 5, 13, h0=170)
    b += hill(620, "#75904f", 9, 18) + ground(650, "#7c9255", "#566a3a")
    # felled timber and stumps
    for k, (lx, ly) in enumerate([(140, 700), (330, 730), (560, 690)]):
        b += rect(lx, ly, 160, 22, "#6a4a2e", 10) + ell(lx + 160, ly + 11, 11, 11, "#c8a070") + ell(lx, ly + 11, 11, 11, "#c8a070")
    b += "".join(ell(sx, sy, 30, 12, "#c8a070") + rect(sx - 30, sy, 60, 26, "#5a3c24") for sx, sy in [(700, 690), (1480, 680), (60, 765)])
    # small white tents
    b += tent(220, 640, .9) + tent(430, 615, .7) + tent(1420, 610, .75) + tent(1230, 640, .6)
    # Vorontsov's grand cloth tent
    tx = 960
    b += path(f"M{tx-210} 700 L{tx-180} 470 L{tx} 420 L{tx+180} 470 L{tx+210} 700 Z", "#e2d8bc") + path(f"M{tx-180} 470 L{tx} 420 L{tx+180} 470 L{tx} 500 Z", "#c8bc9c")
    b += path(f"M{tx-70} 700 L{tx-50} 520 L{tx+50} 520 L{tx+70} 700 Z", "#2a2018") + path(f"M{tx-210} 700 L{tx-170} 560 L{tx-90} 560 L{tx-70} 700 Z", "#00000018")
    b += rect(tx - 214, 690, 428, 10, "#a8987a") + line(tx, 420, tx, 380, "#5a4a38", 6) + path(f"M{tx} 384 L{tx+60} 396 L{tx} 410 Z", "#f4f0e0")
    b += path(f"M{tx-210} 700 L{tx-178} 480", "none", GOLD, 5) + path(f"M{tx+210} 700 L{tx+178} 480", "none", GOLD, 5)
    # a campfire and smoke
    b += fire(640, 740, .7) + smoke(640, 700, 5, 3)
    # distant gun puff on the far ridge
    b += ell(1450, 470, 26, 14, "#f0f0ec", op(.7)) + ell(1470, 450, 20, 12, "#f0f0ec", op(.5))
    # people
    b += marya(870, 772, 1.0, 1, arm=[(8, 60), (-6, 98)])
    b += young_voront(1010, 772, 1.0, -1)
    b += soldier(300, 790, 1.0, 1, arm=[(34, -6), (58, -52)], arm2=[(18, -20), (44, -62)]) + prop(300, 790, 1.0, 1, line(52, -300, 100, -230, "#c0c4c8", 6) + line(40, -312, 54, -296, "#6a4a2a", 8))
    b += soldier(520, 780, 1.0, -1, arm=[(30, 40), (50, 10)])
    b += rider(1290, 800, .62, -1, who=butler, horse_col="#6a3c24")
    return b


# ---------------------------------------------------------------- 702 the farewell dinner
def p702():
    b = striped_tent_wall("#ebe2cb", 640)
    b += rect(560, 100, 480, 300, "#00000012") + vgrad(600, 130, 400, 250, "#9cc0de", "#d6e4d8") + hill(350, "#6f8556", 4, 12, 1000, 420)
    b += rect(590, 120, 420, 8, "#6a5030") + rect(590, 380, 420, 8, "#6a5030") + rect(590, 120, 8, 268, "#6a5030") + rect(1002, 120, 8, 268, "#6a5030")
    b += tent(700, 375, .35) + tent(880, 370, .3)
    b += vgrad(0, 640, W, H - 640, "#9c8a64", "#5a4a30")
    b += flagstaff(110, 660, 1.2, "#3a5a8a") + flagstaff(1500, 660, 1.2, "#c8c0a8")
    b += marya(520, 790, 1.2, 1, arm=[(8, 70), (24, 100)], arm2=[(10, 76), (38, 102)])
    b += baryat(260, 790, 1.12, 1, arm=[(24, 66), (46, 24)])
    b += young_voront(1090, 790, 1.12, -1)
    b += butler(1350, 790, 1.08, -1, hair="#d8b868")
    b += kozlovsky(800, 790, 1.3, 1, arm=[(26, 40), (34, -20)], arm2=[(14, 50), (40, 36)])
    b += prop(800, 790, 1.3, 1, glass(34, -262 * .98 - 24, 1.6))
    b += rect(40, 668, 1520, 30, "#f4efe2") + ell(800, 668, 760, 16, "#fbf8ee") + rect(40, 694, 1520, 94, "#e9e2d0") + "".join(path(f"M{x} 694 q30 40 60 0", "none", "#d2c9b0", 3) for x in range(40, 1560, 60))
    for x in range(120, 1520, 150):
        b += plate(x, 690, "#b8602c", .7)
    for x in range(200, 1500, 290):
        b += bottle(x + 40, 682, .9) + glass(x - 20, 686, 1.3) + glass(x + 90, 688, 1.3)
    return b


# ---------------------------------------------------------------- 703 Butler loses at cards
def p703():
    b = rect(0, 0, W, 660, "#2a2430") + "".join(rect(x, 0, 50, 660, "#00000018") for x in range(0, W, 100))
    b += "".join(path(f"M{x} 0 q50 80 100 0 Z", "#1c1820") for x in range(0, W, 100))
    b += vgrad(0, 660, W, H - 660, "#3a2c20", "#140e0a")
    b += rect(130, 160, 220, 330, "#1c1820", 4) + path("M130 490 L350 490 L300 400 L180 400 Z", "#00000030")   # a camp bed behind
    b += rect(1180, 340, 300, 20, "#4a3a2a") + rect(1230, 360, 12, 300, "#3a2a1c") + rect(1420, 360, 12, 300, "#3a2a1c")
    b += glow(800, 480, 640, "#ffb860", .45)
    # table and the players
    b += butler(560, 780, 1.0, 1, sit=True, seat="#4a3a2a", arm=[(40, 76), (86, 92)], arm2=[(30, 70), (70, 96)], tilt=8)
    b += kirillov(1060, 780, 1.0, -1, sit=True, seat="#4a3a2a", hair="#2a1c14", moust="#2a1c14", coat="#4a3a52")
    b += rect(600, 620, 440, 24, "#2f5a3c") + ell(820, 620, 220, 14, "#3a6a48") + rect(610, 640, 420, 130, "#244a30")
    b += rect(630, 644, 12, 120, "#2a1a10") + rect(1000, 644, 12, 120, "#2a1a10")
    b += path("M640 618 L720 612 L730 626 L650 632 Z", "#e8e0c8") + "".join(line(656 + k * 14, 620 - k, 660 + k * 14, 626 - k, "#7a7a78", 2) for k in range(5))
    b += "".join(rect(760 + k * 30, 604 + (k % 2) * 6, 22, 30, "#f4efe2", 2, f'transform="rotate({-12 + k * 9} {770 + k * 30} 620)"') for k in range(4))
    b += "".join(line(880 + k * 18, 612, 896 + k * 18, 630, "#f4f4ee", 3) for k in range(4)) + coin_stack(940, 618, 3, .8)
    b += lamp(820, 610, .85, shade="#c8603c")
    b += candle(1330, 360, .7)
    return b


# ---------------------------------------------------------------- 704 Hadji Murat before Vorontsov in Tiflis
def p704():
    b = wall("#b8a47c", "#a89468", "#4a3224", 640)
    b += window(1080, 130, 340, 380, ("#9cbcd8", "#e0e8e8"), rain=False, seed=2, curtain="#5a2a34", garden=False)
    b += mountains(470, seed=7, amp=110, w=340).replace("<path", "<path") if False else ""
    b += frame(150, 150, 260, 190, "#5a6a5a") + frame(470, 170, 160, 130, "#6a5a4a")
    b += rug(800, 760, 520, "#6a2a2c") + rug(800, 760, 380, "#2a3a5a")
    b += vorontsov(520, 706, 1.08, 1, arm=[(26, 70), (66, 90)])
    # the desk
    b += rect(260, 560, 560, 26, "#3a2418", 6) + rect(280, 586, 520, 170, "#4a2e1e") + rect(300, 600, 230, 120, "#3a2418", 4) + rect(560, 600, 220, 120, "#3a2418", 4)
    b += rect(330, 538, 150, 22, "#e8e2d0", 2) + rect(420, 522, 120, 16, "#d8d0b8", 2) + line(640, 540, 700, 480, "#e8e2d0", 4) + circ(700, 480, 5, "#e8e2d0")
    b += lamp(700, 562, .55, shade="#4a7a5a")
    # Vorontsov seated behind the desk, Hadji Murat standing before it
    b += rect(260, 540, 560, 8, "#00000030")
    b += hadji(1010, 790, 1.22, -1, arm=[(10, 62), (28, 80)], arm2=[(-14, 60), (-4, 96)])
    b += vorontsov(0, 0, 0, 1) if False else ""
    return b


# ---------------------------------------------------------------- 705 Nukha: the gold on the table
def p705():
    b = wall("#d2c4a0", "#c0b088", "#5a3a28", 640)
    b += rect(150, 130, 260, 400, "#2a1a14", 4) + path("M170 530 L170 250 Q280 130 390 250 L390 530 Z", "#8cb0d0") + path("M170 530 L170 250 Q280 130 390 250 L390 530 Z", "none", "#4a2a1a", 8)
    b += line(280, 170, 280, 530, "#4a2a1a", 8) + rect(150, 520, 260, 18, "#4a3024")
    b += carpet_wall(1100, 160, 360, 230) + kinzhal_on_wall(1160, 440)
    b += rugs_floor(640).replace("<rect", "<rect", 1) if False else vgrad(0, 640, W, H - 640, "#7a3a30", "#2a1214")
    b += rug(760, 760, 560, "#3a4a6a")
    # table with seven columns of gold
    b += rect(430, 540, 640, 26, "#6a4630", 6) + rect(450, 566, 600, 14, "#4a2e1e") + rect(480, 580, 22, 150, "#4a2e1e") + rect(998, 580, 22, 150, "#4a2e1e")
    for k in range(7):
        b += coin_stack(500 + k * 72, 538, 6)
    b += g(path("M0 0 L50 0 L42 -34 L8 -34 Z", "#5a3a22") + rect(8, -42, 34, 10, "#3a2418"), 520, 536, 1.2)
    b += kirillov(400, 780, 1.0, 1, arm=[(30, 50), (80, 62)], arm2=[(10, 62), (30, 102)])
    b += hadji(1180, 780, 1.1, -1, arm=[(-20, 66), (-40, 52)], arm2=[(6, 60), (30, 90)], burka=True)
    b += pristav(800, 740, .95, 1, arm=[(10, 70), (34, 104)])
    b += lamp(1000, 540, .5, shade="#c8603c", halo=False)
    b += glow(800, 440, 520, "#ffe0a0", .22)
    return b


# ---------------------------------------------------------------- 706 the night of thought
def p706():
    b = rect(0, 0, W, 660, "#241c20") + "".join(rect(x, 0, 14, 660, "#ffffff08") for x in range(40, W, 96))
    b += rect(0, 580, W, 80, "#00000040") + vgrad(0, 660, W, H - 660, "#3a1e1e", "#120a0c")
    b += moon_window(1010, 110, 300, 380)
    # a falcon against the moonlit mountains
    b += path("M1160 220 q30 -26 60 -4 q-26 -2 -36 14 q-14 -4 -24 -10 Z", "#0a0e1c")
    b += path("M1060 330 L1120 250 L1170 320 L1220 240 L1300 360 L1300 450 L1060 450 Z", "#2a3658") 
    b += rug(760, 790, 640, "#6a2a2c") + rug(760, 790, 480, "#2a3a5a")
    b += divan(220, 700, 640, "#7a3030", 110)
    b += carpet_wall(240, 100, 340, 230) + kinzhal_on_wall(140, 330)
    # Hadji sits with elbows on his knees
    b += hadji(470, 700, 1.14, 1, sit=True, arm=[(52, 56), (84, 20)], arm2=[(40, 80), (74, 60)], burka=True)
    b += candle(740, 660, 1.1) + rect(700, 662, 90, 10, "#3a2418", 4)
    b += glow(560, 440, 480, "#ffb860", .3)
    # the two spies leaving through the door
    b += rect(1260, 360, 170, 340, "#080608", 6) + rect(1272, 372, 146, 328, "#14161e")
    b += hadji(1330, 700, .84, 1, coat="#34302c", beard=None, burka=False) if False else murid(1340, 700, .8, 1, coat="#2a2824", hatcol="#2a2724") + murid(1400, 700, .76, 1, coat="#34302c", hatcol="#2a2724")
    b += rect(1240, 690, 220, 20, "#00000040")
    return b


# ---------------------------------------------------------------- 707 the nukers' room, moonlit
def p707():
    b = rect(0, 0, W, 640, "#1c2030") + "".join(rect(x, 0, 12, 640, "#ffffff06") for x in range(30, W, 90))
    b += vgrad(0, 640, W, H - 640, "#2a2230", "#0c0a10")
    b += moon_window(560, 100, 300, 360)
    # light from the window falls on the floor
    b += path("M560 460 L860 460 L1180 790 L420 790 Z", "#cfd8f0", e=op(.18))
    # sleepers: bundles of felt on the floor
    for sx, sw in ((120, 190), (1240, 200)):
        b += ell(sx + sw / 2, 740, sw / 2, 52, "#4a3a3a") + ell(sx + sw / 2 - 20, 716, sw / 2 - 40, 30, "#5a4848") + circ(sx + sw - 12, 722, 24, "#d8aa8c") + ell(sx + sw - 14, 706, 28, 14, "#2a1c14")
    # Eldar sits in the moonlight and unpicks a lining; Gamzalo rises on his bed
    b += rect(620, 640, 330, 16, "#3a2a30") 
    b += eldar(790, 760, 1.0, 1, sit=True, seat=None, arm=[(30, 80), (62, 96)], arm2=[(40, 74), (74, 100)], tilt=0) if False else ""
    b += rug(800, 752, 330, "#4a3250")
    b += divan(640, 770, 300, "#52405a", 100)
    b += eldar(790, 730, 1.0, 1, sit=True, arm=[(30, 80), (62, 98)], arm2=[(40, 74), (74, 96)], tilt=0)
    b += prop(790, 730, 1.0, 1, circ(80, -122 + 98 - 260 * .96 + 262 * .96 - 98 + 0, 0, "none") + glow(70, -166, 60, "#f2c860", .5) + coin_stack(76, -150, 3, 1.2))
    b += gamzalo(300, 790, 1.0, 1, sit=True, arm=[(30, 76), (60, 100)])
    b += rect(150, 650, 330, 14, "#4a3a3a") if False else ""
    b += hadji(1050, 790, 1.12, -1, arm=[(14, 62), (30, 100)], arm2=[(-10, 70), (6, 110)])
    b += rect(1020, 300, 130, 340, "#00000044") if False else ""
    return b


# ---------------------------------------------------------------- 708 before dawn in the passage
def p708():
    b = vgrad(0, 0, W, 700, "#2a3a64", "#e8b488")
    b += mountains(560, seed=12, cols=("#7a82a8", "#5a6288", "#3e4670"), amp=120, snow=False)
    b += hill(640, "#2a3a34", 5, 14)
    # poplars with nightingales
    for px, ph in ((1260, 420), (1420, 360), (1130, 300)):
        b += ell(px, 610 - ph * .45, 36, ph * .5, "#1c2c26") + rect(px - 5, 580, 10, 60, "#2a2018")
    b += path("M1250 480 q14 -16 26 -2 q-10 0 -14 8 Z", "#6a4a34") + circ(1282, 470, 6, "#6a4a34")
    # the passage: a dark frame with a porch rail
    b += rect(0, 0, 420, H, "#1e1a1c") + rect(980, 0, 160, H, "#1e1a1c") + rect(0, 0, W, 70, "#16121a") + rect(0, 640, W, 260, "#2a1e1c")
    b += rect(420, 620, 560, 22, "#3a2a22") + "".join(rect(440 + k * 70, 560, 14, 62, "#3a2a22") for k in range(8)) + rect(420, 556, 560, 10, "#4a3a2c")
    b += vgrad(0, 640, W, H - 640, "#2a1e1c", "#0e0a0a") if False else ""
    # a doorway on the left into the nukers' room, a warm glimmer and two singers
    b += rect(40, 180, 340, 600, "#3a2a22") + rect(70, 210, 280, 570, "#2a1c14") + glow(210, 500, 300, "#ffb860", .45)
    b += khanefi(150, 780, .8, 1, arm=[(26, 60), (48, 30)]) + magoma(290, 780, .8, 1)
    # Hadji with a jug, deep in thought
    b += hadji(740, 790, 1.12, 1, arm=[(34, 62), (56, 60)], arm2=[(-4, 66), (6, 108)])
    jug = path("M0 -26 C-22 -26 -24 4 -16 18 L16 18 C24 4 22 -26 0 -26 Z", "#b8884a") + rect(-8, -42, 16, 18, "#b8884a") + path("M20 -20 q22 4 12 28", "none", "#b8884a", 6)
    b += g(jug, 805, 790 - 262 * .98 * 1.12 + 62 * 1.12 - 8, 1.2, 1, 'transform-origin="center"') if False else prop(805, 590, 1.1, 1, g(jug, 0, 0, 1, 1))
    b += path("M822 616 L828 700", "none", "#cfe4f4", 4, op(.8)) + ell(828, 704, 10, 4, "#cfe4f4", op(.6))
    return b


# ---------------------------------------------------------------- 709 the mother's song on the roof
def p709():
    b = sky("night") + stars(11, 90, 480)
    b += mountains(640, seed=21, cols=("#4a5880", "#364468", "#242e50"), amp=170)
    b += aul(900, 760, .9, lit=True, seed=6, n=5) if False else aul(1100, 820, .62, lit=True, seed=6, n=6)
    b += rect(0, 700, W, 200, "#3a2e28")
    # the roof of the saklya
    b += path("M-40 640 L1640 640 L1700 900 L-100 900 Z", "#6a584a") + rect(-40, 626, 1700, 22, "#8a7864") + "".join(rect(40 + k * 120, 646, 60, 18, "#00000020") for k in range(14))
    b += rect(980, 520, 300, 120, "#8a7c68") + rect(960, 508, 340, 16, "#6a5a48")
    # bedding of felt and a sheepskin coat
    b += ell(620, 715, 330, 54, "#5a2a30") + ell(640, 700, 290, 42, "#a8483a") + ell(640, 690, 230, 28, "#7a3a2c")
    b += ell(680, 640, 190, 52, "#6a4a2e") + ell(700, 628, 150, 34, "#8a6a40")
    # the boy under the coat, the mother sitting and singing, the old fur over them
    b += g(head(0, 0, "#2a1c14", "short"), 800, 612, 1.15, -1) 
    b += mountain_woman(560, 706, 1.3, 1, sit=True, arm=[(20, 70), (60, 86)], arm2=[(30, 80), (70, 92)], dress="#7a4a5a", seat=None)
    b += ell(700, 646, 170, 38, "#9a7a4a", op(.95)) + path("M540 646 C600 614 760 612 860 650 L860 670 L540 670 Z", "#9a7a4a")
    b += glow(700, 560, 520, "#ffcf8a", .22)
    b += stars(3, 20, 200)
    return b


# ---------------------------------------------------------------- 710 Yusuf and the decision
def p710():
    b = rect(0, 0, W, 640, "#d8cbaa") + "".join(rect(x, 0, 12, 640, "#00000010") for x in range(30, W, 96))
    b += rect(0, 0, W, 80, "#4a3a2a") + vgrad(0, 640, W, H - 640, "#6a4a38", "#2a1a14")
    # the open door to the morning yard
    b += rect(980, 130, 400, 520, "#2a1a14") + vgrad(996, 146, 368, 500, "#f4c898", "#a8c0d4")
    b += hill(480, "#8a9a68", 2, 12, 400, 700).replace("<path", "<path") if False else ""
    b += mountains(560, seed=31, cols=("#a8b0c8", "#8a94b4", "#6a7498"), amp=70, snow=False)[:0]
    b += rect(996, 540, 368, 106, "#7a8c5c") + ell(1180, 500, 140, 40, "#9aa07a")
    b += rug(540, 780, 520, "#6a2a2c")
    # the thought: Yusuf, a proud young man, in a pale round vision
    b += ell(330, 330, 230, 190, "#f4ecd8", op(.82)) + ell(330, 330, 230, 190, "none", 'stroke="#d8c8a0" stroke-width="5" stroke-dasharray="8 12"')
    b += eldar(330, 438, .62, 1, coat="#6a3a2a", hatcol="#4a4642", arm=[(14, 70), (30, 60)]) + hadji(450, 438, .56, -1, burka=False, arm=[(20, 50), (34, 30)])
    # Hadji gets up and calls Eldar
    b += hadji(820, 790, 1.14, 1, arm=[(46, 40), (84, 28)], arm2=[(-12, 62), (0, 104)])
    b += eldar(1180, 700, .9, -1, arm=[(10, 60), (20, 98)])
    return b


SCENES = [
    ("XXI", 1, "701_camp_day"), ("XXI", 5, "702_farewell_dinner"), ("XXI", 13, "703_butler_cards"),
    ("XXII", 1, "704_tiflis_study"), ("XXII", 3, "705_nukha_gold"), ("XXII", 15, "706_night_thinking"),
    ("XXIII", 1, "707_nukers_moon"), ("XXIII", 9, "708_before_dawn"), ("XXIII", 13, "709_mothers_song"), ("XXIII", 19, "710_yusuf_decision"),
]
FUNCS = {"701_camp_day": p701, "702_farewell_dinner": p702, "703_butler_cards": p703, "704_tiflis_study": p704, "705_nukha_gold": p705,
         "706_night_thinking": p706, "707_nukers_moon": p707, "708_before_dawn": p708, "709_mothers_song": p709, "710_yusuf_decision": p710}
ALT = {
    "701_camp_day": "A sunny Russian army camp on a cleared hillside: felled logs, soldiers chopping, white tents, the young Vorontsov and his wife at a large cloth tent, an officer riding in.",
    "702_farewell_dinner": "Officers at a long dinner table in a row of tents, glasses and bottles, an old colonel standing with a raised glass at the centre as a young couple and officers listen.",
    "703_butler_cards": "At night in a tent a young officer sits flushed at a green card table beside a lamp, scribbling a note of debt while a dark-clad partner opposite holds the cards.",
    "704_tiflis_study": "In a study in Tiflis Hadji Murat in his burka stands with a hand to his chest, pleading before old Prince Vorontsov, who stands behind a desk with papers.",
    "705_nukha_gold": "In a plain room in Nukha seven small stacks of gold coins stand on a table while an official pushes them across to Hadji Murat as a police officer looks on.",
    "706_night_thinking": "At night Hadji Murat sits on a divan with his elbows on his knees, head bowed, a candle burning, while two hooded messengers leave by the door and a falcon flies past the moonlit window.",
    "707_nukers_moon": "In a dim room lit by moonlight Eldar sits unpicking a coat lining to sew in gold coins, Gamzalo wakes on his bed, and Hadji Murat stands by watching.",
    "708_before_dawn": "In a porch before dawn Hadji Murat tips a jug of water, lost in thought; two singing men glow in a lit doorway, and poplars and nightingales stand against a pink sky.",
    "709_mothers_song": "A memory under the stars: on a flat mountain roof a mother sits singing, her small son wrapped in a sheepskin coat on her lap, the village glowing below the dark ridges.",
    "710_yusuf_decision": "Hadji Murat rises in the morning room, sure of his decision; in a pale round memory his proud young son Yusuf stands, while Eldar waits by the sunlit door.",
}
PART_ART = {"XXI": "702_farewell_dinner", "XXII": "705_nukha_gold", "XXIII": "709_mothers_song"}
FIGS = [("701_camp_day", "The camp of Baryatinsky's detachment", "Лагерь отряда Барятинского"),
        ("706_night_thinking", "The night of thinking in Nukha", "Ночь раздумий в Нухе"),
        ("708_before_dawn", "Before dawn, in the porch", "Перед рассветом, в сенях")]
FX = {"703_butler_cards": "flicker", "706_night_thinking": "flicker", "709_mothers_song": "flicker"}
FOCUS = {
    "701_camp_day": [[.66, .62], [.26, .78], [.8, .72]], "702_farewell_dinner": [[.5, .5], [.4, .6], [.7, .6]], "703_butler_cards": [[.36, .62], [.52, .72], [.66, .62]],
    "704_tiflis_study": [[.64, .6], [.33, .55], [.5, .4]], "705_nukha_gold": [[.45, .65], [.25, .65], [.74, .55]], "706_night_thinking": [[.3, .65], [.47, .73], [.85, .62]],
    "707_nukers_moon": [[.5, .75], [.2, .72], [.66, .75]], "708_before_dawn": [[.48, .65], [.14, .6], [.8, .55]], "709_mothers_song": [[.4, .7], [.45, .68], [.7, .6]],
    "710_yusuf_decision": [[.52, .65], [.22, .4], [.73, .72]],
}
