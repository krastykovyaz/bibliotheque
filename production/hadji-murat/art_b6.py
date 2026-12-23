"""Block 6 of Hadji Murat: chapters XVIII (the fort at Grozny, Hadji Murat arrives), XIX (Shamil in Vedeno), XX (the farewell). Pictures 601-616."""
import random
from hmlib import *


# ---------------------------------------------------------------- local helpers
def hand_abs(x, y, s, flip, a, tall=1.0, ox=0, oy=0, sit=False):
    sh = (-100 - 122 * tall) if sit else -262 * tall
    return x + flip * s * (ox + a[1][0]), y + s * (oy + sh + a[1][1])


def seated(x, y, s, flip, hat="", deco="", **kw):
    """A sitting man (hip 100 above the feet): the hat and chest decoration are lowered by 40."""
    return man(x, y, s, flip, sit=True, **kw) + (g(g(hat + deco, 0, 40), x, y, s, flip) if (hat or deco) else "")


def closed_eye(x, y, s, flip, tall=1.0, sit=False):
    sh = (-100 - 122 * tall) if sit else -262 * tall
    return g(ell(18, sh - 44, 6.5, 6.5, SKIN) + path(f"M12 {sh-43} Q18 {sh-38} 24 {sh-43}", "none", INK, 2.6), x, y, s, flip)


def hadji_sit(x, y, s=1.0, flip=1, seat=None, **k):
    kw = {**dict(coat="#3b2c24", trousers="#2a2220", hair="#5a3a22", style="short", beard=("#7a4a2a", 34), wide=1.0, tall=.98), **k}
    return seated(x, y, s, flip, papakha(.98, "#6a6560"), gazyrs(.98), seat=seat, **kw)


def shamil_sit(x, y, s=1.0, flip=1, **k):
    kw = {**dict(coat="#4f5d4c", trousers="#2a2a26", hair="#3a2a20", style="short", beard=("#a8441f", 46), wide=1.05), **k}
    return seated(x, y, s, flip, turban(1.0), **kw)


def elder_sit(x, y, s=1.0, flip=1, beard="#d8d6ce", coat="#4a4238", hat="#8a847c", **k):
    return seated(x, y, s * .95, flip, papakha(.94, hat), "", coat=coat, trousers="#2a2622", hair="#6a5a4a", style="short", beard=(beard, 50), wide=.95, **k)


def jemal(x, y, s=1.0, flip=1, sit=False, **k):
    kw = dict(coat="#d6d0c0", trousers="#3a3630", hair="#eeeee6", style="short", beard=("#f4f4ee", 62), wide=.95, tall=1.04)
    kw.update(k)
    if sit:
        return seated(x, y, s, flip, turban(1.0), **kw)
    return man(x, y, s, flip, **kw) + g(turban(1.04), x, y, s, flip)


def ivan(x, y, s=1.0, flip=1, sit=False, **k):
    kw = dict(coat="#58626a", trousers="#34383e", hair="#9a8a6a", style="short", moust="#8a7a58", wide=1.3, tall=.97)
    kw.update(k)
    if sit:
        return seated(x, y, s, flip, "", "", **kw)
    return man(x, y, s, flip, **kw)


def maria(x, y, s=1.0, flip=1, **k):
    return woman(x, y, s, flip, **{**dict(dress="#c8a58a", hair="#7a4a2a", style="bun", wide=1.2), **k})


def arslan(x, y, s=1.0, flip=1, **k):
    return murid(x, y, s * .9, flip, beard=None, coat="#6a3a2c", hatcol="#1e1a18", moust="#161010", **k)


def yusuf(x, y, s=1.0, flip=1, **k):
    return man(x, y, s, flip, **{**dict(coat="#6e675c", trousers="#4a443c", hair="#1c120e", style="short", wide=.82, tall=1.0), **k}) + g(papakha(1.0, "#3a3632"), x, y, s, flip)


def hut(x, y, w=180, h=100, wall_="#efe9dc", roof="#8a7a52", door=True):
    b = rect(x, y - h, w, h, wall_) + rect(x, y - 10, w, 10, "#00000018")
    b += path(f"M{x-14} {y-h+4} L{x+w*.18:.0f} {y-h-48} L{x+w*.82:.0f} {y-h-48} L{x+w+14} {y-h+4} Z", roof)
    b += rect(x + w * .14, y - h * .6, 30, 34, "#3a3a44") + (rect(x + w * .62, y - h * .62, 34, h * .62, "#4a3a2c") if door else "")
    return b


def rifle(x, y, flip=1, ang=-70, s=1.0):
    return g(rect(-4, -4, 100, 8, "#2a1c14") + rect(-4, -8, 22, 14, "#5a3a22"), x, y, s, flip).replace("translate", "translate", 1) if False else \
        f'<g transform="translate({x:.0f} {y:.0f}) scale({flip} 1) rotate({ang})">' + rect(-30, -3, 120, 6, "#2a1c14") + rect(-34, -6, 26, 12, "#5a3a22") + "</g>"


def puff(x, y, n=4, s=1.0, o=.7):
    return "".join(ell(x + k * 12 * s, y - k * 10 * s, (16 + k * 5) * s, (13 + k * 4) * s, "#e8e6e0", op(f"{o*(1-k*.18):.2f}")) for k in range(n))


def snow_patches(seed, y0, y1, n):
    r = R(seed)
    return "".join(ell(r.uniform(0, W), r.uniform(y0, y1), r.uniform(50, 160), r.uniform(8, 20), "#f2f4f6", op(".85")) for _ in range(n))


def crowd(xs, y, s, seed=1, flip=1):
    r = R(seed)
    cols = ["#5a4a3c", "#3a3430", "#6a4a3a", "#4a4a44", "#7a6a58"]
    return "".join(man(x, y + r.uniform(-4, 4), s * r.uniform(.9, 1.1), flip if r.random() < .5 else -flip, coat=r.choice(cols), hair="#2a1c14", style="short") + g(papakha(1.0, r.choice(["#6a6560", "#3a3632", "#8a847c"])), x, y, s, flip) for x in xs)


def divan(x0, x1, fy, col="#5a2f2a"):
    return rect(x0, fy - 100 + 4, x1 - x0, 96, col) + rect(x0, fy - 108, x1 - x0, 16, "#8a4a38", 4) + "".join(rect(x0 + 40 + k * 110, fy - 104, 70, 4, "#d8b868", e=op(".55")) for k in range(int((x1 - x0) // 110)))


def parlor(fy=650, sunny=True):
    """A Russian officer's room: pale wall, window with light, plank floor."""
    b = wall("#e0d6bc", "#d6caac", "#9a7650", fy)
    b += window(110, 150, 230, 300, ("#a9c4de", "#e6efe6"), rain=False, curtain=None, garden=False) if sunny else ""
    return b


def sun_beam(x, y, w, h, o=.22):
    return path(f"M{x} {y} L{x+w} {y+40} L{x+w+260} {y+h} L{x-80} {y+h} Z", "#fff1c8", e=op(f"{o:.2f}"))


# ================================================================ XVIII
def street_morning():
    b = vgrad(0, 0, W, H, "#9cc0de", "#f1e8cf")
    b += circ(1290, 190, 60, "#fff6d8", op(".85")) + glow(1290, 190, 300, "#fff0c0", .35)
    b += mountains(520, cols=("#b3c2d4", "#4f6458", "#2f4638"), seed=6, amp=190)
    b += path("M0 540 C300 500 700 560 1100 530 C1300 520 1500 540 1600 535 L1600 900 L0 900 Z", "#3a4c3a")
    b += forest(560, 3, 7, h0=150)
    b += vgrad(0, 600, W, 300, "#9aa468", "#6c7a48")
    b += path("M1060 600 L1210 600 L1560 900 L120 900 Z", "#c9b88f") + path("M1090 600 L1150 600 L900 900 L520 900 Z", "#d6c8a2", e=op(".55"))
    # white mud huts of the right side, shrinking toward the end of the street
    for k, (hx, hy, sc) in enumerate([(1235, 640, .34), (1290, 664, .5), (1360, 696, .72), (1460, 740, 1.0)]):
        b += g(hut(0, 0, 200, 110, door=True), hx, hy, sc)
    b += tufts(4, 640, 880, 18, "#55663a")
    # a plane tree and fence on the left
    b += tree(150, 700, 330, seed=3) + "".join(rect(260 + k * 70, 650 - k * 3, 8, 50, "#6a5238") for k in range(7)) + line(260, 672, 700, 654, "#6a5238", 6)
    # the riders far away in the dust
    b += ell(1130, 660, 120, 20, "#e8dcc0", op(".55")) + ell(1060, 668, 80, 14, "#e8dcc0", op(".5"))
    for rx, ry, sc, who, col in ((1040, 668, .3, hadji, "#3a2a22"), (1100, 660, .27, eldar, "#6a3a24"), (1150, 654, .25, khanefi, "#2a2220"), (990, 676, .28, cossack, "#4a3a2c")):
        b += rider(rx, ry, sc, -1, who, col)
    # Butler, back to us, taking the air
    b += butler(360, 830, 1.2, 1, arm=[(10, 60), (-8, 100)], arm2=[(-6, 56), (-30, 90)])
    b += mist(610, 40, .18)
    return b


def porch_arrival():
    b = vgrad(0, 0, W, H, "#9cbede", "#e8e2c8")
    b += mountains(470, cols=("#b3c2d4", "#4f6458", "#2f4638"), seed=2, amp=170) + rect(0, 560, W, 340, "#b8a678")
    # the commanding officer's house: whitewashed wall, porch, door, window
    b += rect(0, 150, 760, 430, "#efe9dc") + path("M-30 160 L380 70 L790 160 Z", "#8a7a52") + rect(0, 520, 760, 60, "#00000018")
    b += rect(70, 280, 120, 130, "#2e3640") + line(130, 280, 130, 410, "#efe9dc", 8) + line(70, 345, 190, 345, "#efe9dc", 8) + rect(540, 290, 110, 130, "#2e3640") + line(595, 290, 595, 420, "#efe9dc", 8)
    b += rect(300, 270, 130, 250, "#5a4630", 4) + rect(290, 258, 150, 18, "#3a2a1c") + rect(320, 300, 90, 100, "#6a5236") + circ(412, 440, 7, GOLD)
    b += rect(250, 520, 230, 28, "#8a7a62") + rect(270, 548, 190, 28, "#7a6a52") + rect(290, 576, 150, 28, "#6a5a42")
    b += ground(600, "#b8a678", "#8a7a52")[:0] + vgrad(0, 604, W, 296, "#b8a678", "#8a7a52")
    b += ell(900, 810, 520, 40, "#00000022")
    b += butler(330, 520, 1.1, 1, arm=[(30, 40), (70, 28)], arm2=[(-8, 60), (4, 112)])
    # Hadji Murat on his horse, giving his hand with the whip on two fingers
    b += rider(1020, 790, .94, -1, hadji, "#3a2a22", arm=[(30, 40), (68, 50)])
    b += rider(1360, 780, .8, -1, khanefi, "#2a2220") + rider(660, 770, .72, 1, cossack, "#6a4a30") + rider(1500, 790, .82, -1, eldar, "#6a3a24")
    return b


def parlor_hadji():
    fy = 650
    b = parlor(fy)
    b += rect(1360, 190, 150, 460, "#2e2018") + rect(1376, 210, 118, 440, "#c9b896") + rect(0, 0, W, 0, "#000")  # open door to the kitchen side
    b += sun_beam(130, 170, 190, 600)
    b += table(790, 540, 330, 190, "#8a3a32") + rect(690, 520, 130, 12, "#f4efe2", 2) + rect(880, 514, 40, 22, "#2a2a30") + circ(910, 506, 8, "#2a2a30")
    b += ivan(480, 770, 1.12, 1, sit=True, seat="#6a4a30", arm=[(20, 40), (58, 8)])
    b += rect(560, 400, 76, 56, "#f4efe2", 2, 'transform="rotate(-8 598 428)"')  # the paper he reads
    b += hadji_sit(1130, 770, 1.12, -1, seat="#6a4a30", burka=False) if False else hadji_sit(1130, 770, 1.12, -1, seat="#6a4a30", arm=[(10, 56), (-22, 66)])
    b += butler(1260, 780, 1.1, -1, arm=[(10, 60), (4, 110)])
    b += maria(1445, 800, 1.1, -1)
    return b


def kitchen_marya():
    fy = 650
    b = rect(0, 0, W, fy, "#e6dcc4") + "".join(rect(x, 0, 6, fy, "#00000010") for x in range(0, W, 120)) + vgrad(0, fy, W, H - fy, "#8a6a48", "#4a3626")
    # the open back door, bright outside
    b += rect(980, 120, 300, 560, "#2e2018") + vgrad(996, 136, 268, 544, "#cfe4f2", "#f1e8c8") + rect(1010, 480, 240, 200, "#a8a068")
    b += mountains(560, cols=("#b3c2d4", "#6a8070"), seed=9, amp=120)[:0]
    b += hearth(330, 640, .9) + table(620, 560, 360, 180, "#c8b896") + ell(560, 540, 60, 14, "#f0e6cc") + ell(700, 536, 36, 10, "#d8c8a0") + rect(750, 470, 70, 56, "#8a5a3a", 6)
    b += rect(80, 100, 6, 120, "#3a2a1c") + "".join(circ(100 + k * 70, 230, 22, "#8a6a40") for k in range(3)) + line(60, 210, 300, 210, "#3a2a1c", 6)
    b += maria(900, 800, 1.18, -1, arm=[(0, 50), (-30, 70)], arm2=[(8, 56), (-14, 78)])
    b += butler(1500, 810, 1.1, -1, arm=[(10, 60), (-6, 90)]) if False else butler(1300, 810, 1.1, -1, arm=[(20, 50), (46, 44)])
    return b


def vedeno_entry_placeholder():
    return ""


# ================================================================ XIX
def vedeno_entry():
    b = vgrad(0, 0, W, H, "#8f9ca8", "#d8dcdc")
    b += mountains(520, cols=("#b8c2d0", "#6a7a94", "#46536c"), seed=11, amp=210)
    b += path("M0 560 C300 520 600 600 1000 540 C1300 500 1500 560 1600 540 L1600 900 L0 900 Z", "#8a8274")
    b += aul(380, 740, 1.15, seed=5, n=6) + snow_patches(3, 560, 700, 10)
    b += "".join(rect(0, 0, 0, 0, "#000") for _ in range(0))
    # people on the roofs and on the street, watching
    b += crowd([140, 205, 300, 520, 590, 670, 820], 600, .24, 4)
    b += crowd([250, 345, 430, 775], 535, .22, 6)
    b += vgrad(0, 700, W, 200, "#b4a88e", "#8a7e68") + snow_patches(8, 720, 860, 14)
    # the white-horse imam in plain dress, murids around him
    b += rider(520, 790, .78, 1, murid, "#4a2a1c", arm=[(30, -30), (62, -88)]) + rifle(*hand_abs(520 + 0, 790, .78, 1, [(30, -30), (62, -88)], ox=-6, oy=-58 * 0 - 58 / .78 * 0), ang=-60, s=.8) if False else ""
    b += rider(560, 790, .78, 1, murid, "#4a2a1c", arm=[(30, -30), (62, -88)])
    hx, hy = hand_abs(560, 790, .78, 1, [(30, -30), (62, -88)], ox=-6, oy=-58)
    b += rifle(hx - 10, hy + 6, 1, -72, .8) + puff(hx + 20, hy - 74, 4, .8)
    b += rider(1360, 790, .74, -1, khanefi, "#2a2220", arm=[(30, -30), (62, -88)])
    hx, hy = hand_abs(1360, 790, .74, -1, [(30, -30), (62, -88)], ox=-6, oy=-58)
    b += rifle(hx + 10, hy + 6, -1, -72, .75) + puff(hx - 20, hy - 70, 4, .75)
    b += rider(1060, 800, 1.0, 1, shamil, "#f1eee6")
    b += rider(1230, 780, .68, -1, eldar, "#3a2a22", arm=[(30, -30), (60, -80)]) if False else rider(1230, 786, .66, -1, bata, "#3a2a22")
    b += puff(300, 420, 5, 1.2, .35) + puff(680, 470, 4, 1, .3)
    return b


def courtyard():
    b = vgrad(0, 0, W, H, "#9bb4cc", "#dfe4e0")
    b += mountains(440, cols=("#b8c2d0", "#6a7a94"), seed=7, amp=150)
    b += rect(0, 330, W, 350, "#cfc4a8") + rect(0, 330, W, 22, "#8a7a5a") + "".join(rect(x, 352, 5, 328, "#00000010") for x in range(0, W, 110))
    # gate on the left with two armed Lezgins
    b += rect(70, 330, 260, 360, "#4a3a2a") + path("M70 330 Q200 200 330 330 Z", "#cfc4a8") + path("M110 330 Q200 250 290 330 L290 690 L110 690 Z", "#1c1612")
    b += vgrad(0, 680, W, 220, "#a89a7c", "#6a5e48") + snow_patches(5, 700, 840, 8)
    b += man(150, 790, 1.0, 1, coat="#3a4a40", trousers="#2a2622", hair="#2a1c14", beard=("#2a1c14", 24), arm=[(14, 60), (20, 108)]) + g(papakha(1.0, "#4a4642"), 150, 790, 1.0, 1)
    b += murid(310, 800, 1.0, 1, coat="#3a3a32")
    # the inner fence of planks: the women's side
    b += rect(1000, 330, 520, 360, "#8a6a48") + "".join(rect(1000 + k * 26, 330, 22, 360, ["#8a6a48", "#7a5a3a", "#9a7a54"][k % 3]) for k in range(20)) + rect(990, 320, 540, 18, "#4a3a28")
    b += rect(1220, 690, 120, 20, "#00000022")
    # Shamil comes in on foot from his white horse, tired, in thought
    b += rider(740, 790, .9, -1, murid, "#efece4", hat=None) if False else ""
    b += g(horse(0, 0, 1, 1, "#efece4"), 680, 780, .95)
    b += murid(870, 795, 1.0, -1, coat="#3a3028")
    b += shamil(520, 800, 1.2, 1, arm=[(8, 70), (6, 120)], arm2=[(-6, 60), (10, 100)], tilt=0)
    return b


def council():
    fy = 650
    b = saklya_wall(fy, "#9a8a70") + carpet_wall(180, 160, 300, 220) + carpet_wall(1120, 160, 300, 220) + kinzhal_on_wall(700, 250)
    b += rect(640, 150, 90, 120, "#2a2018") + vgrad(650, 160, 70, 100, "#cfe0ea", "#f1ead0") + path("M650 160 L-100 700 L40 700 Z", "#fff1c8", e=op(".0"))
    b += vgrad(0, fy, W, H - fy, "#6a2a2a", "#2a1214") + "".join(rect(120 + k * 260, fy + 40, 190, 120, ["#8a3a34", "#3a4a6a", "#8a6a34"][k % 3], 6, op(".55")) for k in range(6))
    b += divan(60, 1540, 760)
    b += glow(800, 520, 560, "#ffc873", .22)
    # elders face the imam; the white-bearded father-in-law next to him
    b += elder_sit(170, 760, 1.06, 1, beard="#8a8a86", coat="#4a4a42") + elder_sit(400, 760, 1.06, 1, beard="#b0a090", hat="#6a645c") + elder_sit(630, 760, 1.06, 1, beard="#c8683a", coat="#4a3a30")
    b += shamil_sit(1000, 760, 1.12, -1, arm=[(10, 56), (-18, 76)])
    b += jemal(1330, 760, 1.08, -1, sit=True)
    b += elder_sit(1500, 760, 1.0, -1, beard="#7a7a74", coat="#3a3a34")
    return b


def silence():
    b = rect(0, 0, W, H, "#2a1e16") + vgrad(0, 0, W, H, "#3a2a1c", "#150e0a")
    b += rect(0, 0, W, 90, "#1c130c") + "".join(rect(x, 90, 8, 560, "#00000026") for x in range(0, W, 150))
    b += glow(300, 440, 520, "#ffc873", .5) + lamp(260, 640, 1.4)[:0]
    b += rect(60, 640, 520, 20, "#5a3a26", 4) + lamp(300, 640, 1.2)
    # small elders waiting in the dim distance
    for ex, fl in ((620, 1), (820, 1), (1470, -1)):
        pass
    b += elder_sit(560, 800, .7, 1, beard="#8a8a86", coat="#3a3630") + elder_sit(720, 800, .7, 1, beard="#a09080", coat="#40382c") + elder_sit(1520, 800, .66, -1, beard="#7a7a74", coat="#3a3630")
    b += rect(0, 660, W, 240, "#1a100c", e=op(".6"))
    # the imam in the foreground, eyes closed, listening to the voice of the prophet
    b += shamil_sit(1020, 1050, 2.0, -1, arm=[(10, 56), (-30, 80)]) + closed_eye(1020, 1050, 2.0, -1, 1.0, True)
    b += glow(1000, 480, 300, "#fff1c8", .12)
    return b


def yusuf_before_shamil():
    fy = 650
    b = saklya_wall(fy, "#9a8a70") + carpet_wall(900, 150, 340, 230) + vgrad(0, fy, W, H - fy, "#6a2a2a", "#2a1214")
    b += "".join(rect(100 + k * 260, fy + 40, 190, 120, ["#8a3a34", "#3a4a6a", "#8a6a34"][k % 3], 6, op(".55")) for k in range(6))
    b += rect(140, 140, 120, 150, "#2a2018") + vgrad(152, 152, 96, 126, "#cfe0ea", "#f1ead0") + sun_beam(150, 260, 100, 440, .12)
    b += divan(900, 1560, 760)
    b += shamil_sit(1220, 760, 1.2, -1, arm=[(10, 56), (-18, 76)]) + jemal(1450, 760, 1.05, -1, sit=True)
    b += yusuf(560, 800, 1.18, 1, tilt=4, arm=[(8, 70), (6, 118)], arm2=[(-4, 66), (8, 114)])
    b += murid(330, 800, 1.1, 1, coat="#34302c", beard=("#2a1e16", 26))
    b += glow(1000, 500, 460, "#ffc873", .18)
    return b


def yusuf_pit():
    b = rect(0, 0, W, H, "#1c1612") + rect(0, 0, W, 560, "#3a3028")
    b += "".join(rect(x, y, 130, 66, c, 6) for x, y, c in [(40, 60, "#4a4034"), (240, 40, "#3a3228"), (420, 90, "#4a4034"), (1180, 70, "#4a4034"), (1340, 30, "#3a3228"), (1460, 110, "#4a4034"), (100, 240, "#3a3228"), (1300, 260, "#3a3228")])
    # a small slit under the roof with daylight and distant sounds of the feast
    b += rect(740, 40, 120, 60, "#cfe0ea") + path("M740 100 L860 100 L1100 760 L520 760 Z", "#fff1c8", e=op(".18")) + "".join(line(752 + k * 24, 40, 752 + k * 24, 100, "#2a2018", 6) for k in range(5))
    b += vgrad(0, 700, W, 200, "#6a5434", "#2a2012") + "".join(path(f"M{x} 780 l22 -34 M{x+14} 790 l30 -24", "none", "#c8a85a", 5) for x in range(60, 1560, 90))
    b += rect(600, 640, 240, 90, "#5a5248", 10) + rect(590, 626, 260, 24, "#6a6258", 8)
    b += seated(720, 726, 1.35, 1, papakha(1.0, "#3a3632"), "", seat=None, coat="#6e675c", trousers="#4a443c", hair="#1c120e", style="short", wide=.82, tilt=6, arm=[(20, 70), (50, 100)])
    b += glow(800, 400, 360, "#fff1c8", .2) + puff(1250, 300, 3, 1.4, .0)
    return b


def shamil_to_aminet():
    b = vgrad(0, 0, W, H, "#3a3c64", "#d79a78")
    b += mountains(430, cols=("#6a6a96", "#4a4a78", "#34345a"), seed=3, amp=140)
    b += stars(9, 40, 260)[:0]
    b += rect(0, 470, W, 430, "#e0e4ea") + vgrad(0, 640, W, 260, "#d8dce4", "#a8b0c0") + snow_patches(2, 650, 860, 14)
    # fence of the women's yard and Aminet's small house with a lit window
    b += rect(0, 450, 760, 200, "#8a6a48") + "".join(rect(k * 26, 450, 22, 200, ["#7a5a3a", "#6a4a2e"][k % 2]) for k in range(30)) + rect(0, 440, 780, 14, "#eef1f5")
    b += rect(900, 330, 460, 330, "#a89a82") + rect(880, 300, 500, 40, "#eef1f5") + rect(880, 330, 500, 12, "#6a5a48")
    b += rect(1040, 420, 90, 110, "#ffc873") + line(1085, 420, 1085, 530, "#3a2a1c", 6) + line(1040, 475, 1130, 475, "#3a2a1c", 6) + glow(1085, 475, 280, "#ffc873", .5)
    b += rect(1230, 470, 80, 190, "#3a2a1e", 4) + glow(1270, 640, 120, "#ffc873", .25)
    b += path("M1085 540 L1000 700 L1230 700 Z", "#ffc873", e=op(".18"))
    # Shamil, wrapped in a white fur coat, walks in the snow
    b += shamil(640, 805, 1.2, 1, coat="#f2eee4", arm=[(8, 70), (6, 120)], arm2=[(-6, 60), (10, 100)])
    b += snowfall(4, 90)
    return b


# ================================================================ XX
def song_evening():
    fy = 640
    b = saklya_wall(fy, "#7a6a54") + vgrad(0, 0, W, H, "#00000044", "#00000066")[:0]
    b += rect(0, 0, W, fy, "#7a6a54") + "".join(rect(x, 0, 6, fy, "#00000018") for x in range(0, W, 140)) + rect(0, 0, W, 90, "#2a1c12")
    b += carpet_wall(150, 150, 280, 190) + kinzhal_on_wall(1160, 260) + carpet_wall(1220, 330, 240, 160)[:0]
    b += vgrad(0, fy, W, H - fy, "#5a2a28", "#241012") + "".join(rect(60 + k * 220, fy + 50, 150, 150, ["#8a3a34", "#3a4a6a", "#8a6a34"][k % 3], 6, op(".5")) for k in range(8))
    b += hearth(800, 650, 1.2) + glow(800, 560, 640, "#ff9a3a", .35)
    b += seated(300, 790, 1.1, 1, papakha(1.0, "#4a4642"), "", seat="#4a3426", coat="#3a3028", trousers="#2a2420", hair="#16100c", style="short", beard=("#16100c", 44), wide=1.2, arm=[(22, 44), (46, 6)]) if False else \
        khanefi_sit(330, 790, 1.12, 1)
    b += seated(560, 790, 1.08, 1, forage_cap(1.0), "", seat="#4a3426", coat="#2e4034", trousers="#25282c", hair="#c9a468", moust="#c9a468", style="short", wide=.92, arm=[(16, 56), (24, 100)])
    b += hadji_sit(1180, 790, 1.12, -1, seat="#4a3426", arm=[(10, 56), (-20, 70)]) + closed_eye(1180, 790, 1.12, -1, .98, True)
    b += eldar(1400, 800, 1.05, -1, arm=[(14, 60), (20, 108)], sit=False) if False else ""
    b += glow(800, 420, 700, "#ff9a3a", .15)
    return b


def khanefi_sit(x, y, s, flip):
    b = seated(x, y, s * 1.04, flip, papakha(1.0, "#4a4642"), gazyrs(1.0, "#c9c2b0"), seat="#4a3426", coat="#3a3028", trousers="#2a2420", hair="#16100c", style="short", beard=("#16100c", 40), wide=1.2, arm=[(22, 44), (50, 0)])
    return b


def gift_burka():
    fy = 650
    b = parlor(fy)
    b += sun_beam(130, 170, 190, 600, .18)
    # tea table with the samovar, the officers sit behind
    b += table(560, 570, 340, 180, "#f0e8d4") + samovar(500, 548, .85) + cup(620, 560, .9) + cup(670, 566, .8)
    b += officer(330, 700, .82, 1, cap=False, sit=False) if False else ""
    b += ivan(1420, 780, 1.05, -1, arm=[(20, 50), (40, 42)])
    b += eldar(880, 790, 1.12, 1, arm=[(30, 20), (62, -10)], arm2=[(-4, 60), (6, 100)]) if False else ""
    b += eldar(560, 800, 1.1, 1, arm=[(14, 60), (20, 108)], arm2=[(-4, 60), (6, 100)])
    ha = [(40, 56), (96, 48)]
    b += hadji(820, 800, 1.18, 1, burka=False, arm=ha)
    hx, hy = hand_abs(820, 800, 1.18, 1, ha, tall=.98)
    b += path(f"M{hx-40:.0f} {hy-24:.0f} C{hx+10:.0f} {hy-36:.0f} {hx+54:.0f} {hy-24:.0f} {hx+74:.0f} {hy-6:.0f} C{hx+84:.0f} {hy+60:.0f} {hx+66:.0f} {hy+160:.0f} {hx+30:.0f} {hy+250:.0f} L{hx-60:.0f} {hy+256:.0f} C{hx-84:.0f} {hy+160:.0f} {hx-50:.0f} {hy+60:.0f} {hx-40:.0f} {hy-24:.0f} Z", "#16100e")
    b += maria(1100, 800, 1.1, -1, arm=[(18, 40), (-38, 4)] if False else [(10, 50), (-30, 20)])
    b += butler(1280, 800, 1.05, -1, arm=[(14, 60), (20, 108)]) if False else ""
    return b


def arslan_porch():
    b = vgrad(0, 0, W, H, "#a2c0de", "#e8e2c8")
    b += mountains(480, cols=("#b3c2d4", "#4f6458", "#2f4638"), seed=8, amp=170) + vgrad(0, 570, W, 330, "#b8a678", "#8a7a52")
    b += rect(0, 140, 620, 440, "#efe9dc") + path("M-30 150 L300 60 L650 150 Z", "#8a7a52") + rect(0, 510, 620, 60, "#00000018")
    b += rect(80, 270, 110, 120, "#2e3640") + line(135, 270, 135, 390, "#efe9dc", 8) + rect(250, 260, 130, 250, "#5a4630", 4) + rect(240, 248, 150, 18, "#3a2a1c") + rect(270, 290, 90, 100, "#6a5236")
    b += rect(200, 510, 270, 28, "#8a7a62") + rect(222, 538, 226, 28, "#7a6a52") + rect(244, 566, 182, 28, "#6a5a42")
    b += ivan(330, 510, 1.05, 1, arm=[(12, 56), (16, 100)])
    # horses of the guest wait at the rail
    b += g(horse(0, 0, 1, 1, "#2a2220"), 1480, 780, .85, -1) + g(horse(0, 0, 1, 1, "#6a3a24"), 1300, 700, .6, -1)
    # the prince on his horse, the pistol fires into the air; Hadji holds his arm
    aa = [(30, -26), (40, -108)]
    b += rider(1090, 790, .98, -1, arslan, "#4a4a46", arm=aa)
    px, py = hand_abs(1090, 790, .98, -1, aa, ox=-6, oy=-58)
    b += path(f"M{px-16:.0f} {py+10:.0f} L{px-6:.0f} {py-36:.0f} L{px+8:.0f} {py-32:.0f} L{px+8:.0f} {py+8:.0f} Z", "#2a2a2e") + puff(px - 4, py - 60, 5, 1.0, .7)
    b += hadji(790, 800, 1.1, 1, burka=True, arm=[(48, 20), (86, -30)], arm2=[(40, 44), (84, 6)])
    b += butler(540, 800, 1.05, 1, arm=[(30, 28), (60, 20)]) + eldar(420, 790, 1.0, 1, arm=[(30, 20), (62, 8)])
    return b


def departure():
    b = vgrad(0, 0, W, H, "#9aa8b6", "#d8d8cc")
    b += mountains(500, cols=("#b8c2d0", "#6a7a94", "#46536c"), seed=15, amp=200) + path("M0 560 C300 530 700 580 1100 548 C1300 536 1500 556 1600 550 L1600 900 L0 900 Z", "#4a5a46")
    b += vgrad(0, 600, W, 300, "#a8a07a", "#7a7250") + path("M880 600 L1010 600 L1280 900 L560 900 Z", "#cdbf98", e=op(".6"))
    b += rect(0, 160, 520, 440, "#efe9dc") + path("M-30 170 L260 80 L550 170 Z", "#8a7a52") + rect(130, 270, 120, 250, "#5a4630", 4) + rect(70, 300, 90, 100, "#2e3640")[:0] + rect(300, 300, 110, 120, "#2e3640") + line(355, 300, 355, 420, "#efe9dc", 8)
    b += rect(100, 520, 230, 26, "#8a7a62") + rect(122, 546, 186, 26, "#7a6a52")
    # the people on the porch wave: Marya with the burka, Butler, Ivan
    b += maria(250, 520, 1.0, 1, arm=[(18, 44), (36, 30)]) + butler(380, 546, 1.0, 1, arm=[(30, 20), (60, -40)]) + ivan(130, 520, 1.0, 1, arm=[(14, 56), (18, 100)])
    b += g(path("M-30 -30 C0 -40 30 -30 40 -10 C44 40 30 90 10 120 L-30 124 C-44 80 -34 20 -30 -30 Z", "#16100e"), 270, 380, .75)[:0]
    # the guests ride off toward the mountains
    b += rider(940, 800, 1.0, 1, hadji, "#3a2a22", arm=[(30, -6), (56, -62)])
    b += rider(1230, 730, .8, 1, eldar, "#6a3a24") + rider(1400, 720, .78, 1, khanefi, "#2a2220")
    b += rider(700, 800, .88, 1, cossack, "#6a4a30") if False else ""
    b += ell(1100, 800, 260, 18, "#e8dcc0", op(".35")) + mist(580, 50, .2)
    return b


def hadji_tea_window():
    fy = 650
    b = parlor(fy, sunny=False)
    b += window(1030, 150, 330, 330, ("#a9c4de", "#e6efe6"), rain=False, curtain="#5a6a7a", garden=False)
    b += rect(60, 0, 0, 0, "#000")
    b += sun_beam(1060, 200, 240, 560, .2)
    b += table(790, 600, 220, 170, "#e8dcc4") + cup(790, 590, 1.1) + plate(740, 596, "#b8602c", .5)
    b += hadji_sit(1010, 790, 1.18, -1, seat="#6a4a30", arm=[(10, 56), (-22, 68)])
    b += maria(560, 800, 1.1, 1, arm=[(30, 50), (80, 30)]) + ivan(300, 780, 1.1, 1, sit=True, seat="#6a4a30")
    return b


# ================================================================ contract
SCENES = [
    ("XVIII", 1, "601_street_morning"), ("XVIII", 7, "602_porch_arrival"), ("XVIII", 25, "603_parlor_hadji"),
    ("XIX", 1, "604_vedeno_entry"), ("XIX", 7, "605_courtyard"), ("XIX", 11, "606_council"), ("XIX", 18, "607_silence"), ("XIX", 25, "608_yusuf_before_shamil"),
    ("XX", 1, "609_song_evening"), ("XX", 12, "610_gift_burka"), ("XX", 37, "611_arslan_porch"), ("XX", 48, "612_departure"),
]

FUNCS = {
    "601_street_morning": street_morning, "602_porch_arrival": porch_arrival, "603_parlor_hadji": parlor_hadji,
    "604_vedeno_entry": vedeno_entry, "605_courtyard": courtyard, "606_council": council, "607_silence": silence, "608_yusuf_before_shamil": yusuf_before_shamil,
    "609_song_evening": song_evening, "610_gift_burka": gift_burka, "611_arslan_porch": arslan_porch, "612_departure": departure,
    "613_kitchen_marya": kitchen_marya, "614_yusuf_pit": yusuf_pit, "615_shamil_to_aminet": shamil_to_aminet, "616_hadji_tea_window": hadji_tea_window,
}

ALT = {
    "601_street_morning": "Butler takes the morning air on the dusty street of the fort, snow mountains beyond; far down the street a group of riders approaches in a cloud of dust.",
    "602_porch_arrival": "Hadji Murat on his horse before the commander's whitewashed house offers his hand to the young officer Butler on the porch step, murids waiting behind him.",
    "603_parlor_hadji": "In the officer's room Ivan Matveevich reads the general's order at the table while Hadji Murat sits opposite with a faint smile; Butler and Marya Dmitrievna look on.",
    "604_vedeno_entry": "Shamil on his white horse rides into the mountain aul of Vedeno among galloping murids firing into the air, while villagers crowd the flat roofs.",
    "605_courtyard": "Shamil, tired and thoughtful, walks into the inner courtyard past two armed guards at the gate; a plank fence of the women's quarters rises behind him.",
    "606_council": "Shamil sits with his white-bearded father-in-law and four elders on the carpeted bench of the guest room, holding council while they all face him.",
    "607_silence": "Shamil in the foreground with closed eyes listens in silence for the prophet's voice, while the elders wait quietly in the dim lamplit room behind him.",
    "608_yusuf_before_shamil": "Thin, ragged Yusuf stands with bowed head before seated Shamil and old Jemal-Eddin in the lit guest room, a guard behind him.",
    "609_song_evening": "By the fire at night Khanefi sings a mountain song, Hadji Murat listens with closed eyes and Butler sits beside, enchanted.",
    "610_gift_burka": "Hadji Murat holds out his black burka as a gift to Marya Dmitrievna in the parlor, Eldar behind him and Ivan Matveevich watching by the tea table.",
    "611_arslan_porch": "Before the porch Hadji Murat catches the arm of a mounted Kumyk prince whose pistol fires into the sky; Butler and Eldar hurry up as smoke drifts.",
    "612_departure": "Hadji Murat and his murids ride away toward the mountains; Marya Dmitrievna, Butler and Ivan Matveevich wave goodbye from the porch.",
    "613_kitchen_marya": "In the kitchen Marya Dmitrievna turns from her work toward the open back door where Butler stands in the morning sun and tells her the news.",
    "614_yusuf_pit": "Young Yusuf sits alone on straw in a dark stone pit, a ray of daylight falling through a small slit above him as he listens to distant singing.",
    "615_shamil_to_aminet": "At dusk Shamil in a white fur coat walks across the snowy yard toward Aminet's small house, its window glowing warmly.",
    "616_hadji_tea_window": "Hadji Murat sits by the window with a glass of tea set before him while Marya Dmitrievna offers a bun and Ivan Matveevich looks on.",
}

PART_ART = {"XVIII": "602_porch_arrival", "XIX": "606_council", "XX": "609_song_evening"}

FIGS = [
    ("613_kitchen_marya", "Butler brings the news to Marya Dmitrievna", "Бутлер приносит весть Марье Дмитриевне"),
    ("614_yusuf_pit", "Yusuf in the pit at Vedeno", "Юсуф в яме в Ведено"),
    ("615_shamil_to_aminet", "Shamil goes to Aminet at dusk", "Шамиль идёт к Аминет в сумерках"),
    ("616_hadji_tea_window", "Hadji Murat at the window with his tea", "Хаджи-Мурат у окна за чаем"),
]

FX = {"609_song_evening": "flicker", "607_silence": "flicker", "615_shamil_to_aminet": "snow", "614_yusuf_pit": "flicker"}

FOCUS = {
    "601_street_morning": [[0.22, 0.55], [0.7, 0.55], [0.5, 0.35]],
    "602_porch_arrival": [[0.6, 0.55], [0.22, 0.6], [0.85, 0.6]],
    "603_parlor_hadji": [[0.7, 0.62], [0.3, 0.6], [0.9, 0.7]],
    "604_vedeno_entry": [[0.66, 0.6], [0.3, 0.45], [0.85, 0.6]],
    "605_courtyard": [[0.32, 0.7], [0.15, 0.62], [0.7, 0.4]],
    "606_council": [[0.65, 0.62], [0.2, 0.62], [0.85, 0.62]],
    "607_silence": [[0.62, 0.45], [0.18, 0.62], [0.38, 0.8]],
    "608_yusuf_before_shamil": [[0.36, 0.62], [0.8, 0.62], [0.2, 0.7]],
    "609_song_evening": [[0.2, 0.62], [0.72, 0.62], [0.5, 0.55]],
    "610_gift_burka": [[0.55, 0.62], [0.7, 0.62], [0.35, 0.55]],
    "611_arslan_porch": [[0.65, 0.55], [0.5, 0.6], [0.3, 0.6]],
    "612_departure": [[0.6, 0.65], [0.2, 0.55], [0.85, 0.6]],
}
