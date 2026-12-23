"""Illustrations of The Duel, chapters VI-VII (module art_03)."""
from cast import *
from cast import _officer
from art_01 import nco_row, dust_ground, town_band, lowbuild, poplar, poplar_row


def long_shadow(x, y, s, dx=170, o=.22):
    return path(f"M{x-14*s:.0f} {y} L{x+14*s:.0f} {y} L{x+dx*s+30:.0f} {y+26*s:.0f} L{x+dx*s-10:.0f} {y+30*s:.0f} Z", "#2a1c10", None, 0, op(o))


def parade(sky=None, seed=3, hy=420):
    b = (sky or vgrad(0, 0, W, 470, "#8fa6bc", "#e8d2a0", "#f4c88a")) + glow(1500, 340, 520, "#ffd890", .5)
    b += rect(0, hy - 30, W, 40, "#9a9c7a") + town_band(hy - 6, seed, "#cfc3a8", "#8a5a44", x0=-40, x1=1700)
    b += poplar_row(hy + 20, 40, 1700, 130, 250, seed)
    b += dust_ground(hy + 20, seed=seed)
    b += rect(0, hy + 20, W, 70, "#a08a64", 0, op(.5)) + line(0, hy + 60, W, hy + 60, "#c4ae84", 3, op(.4))
    return b
import random, math

GREY_JACKET = "#7a7a80"


# ------------------------------------------------------------------ shared pieces
def rom_sit(x, y, s=1.0, flip=1, **k):
    """Romashov seated (the cast specs are placed for a standing figure, so they are moved down)."""
    return _officer(x, y, s, flip, hair="#6a4a30", hat=False, wide=.85, tall=.98, sit=True, **k) + specs(x, y + 37 * s, s, flip, .98)

def blossom_tree(x, base, h, seed=1, white=True):
    r = R(seed)
    b = rect(x - 7, base - h * .55, 14, h * .55, "#3a2a22") + line(x, base - h * .4, x - h * .2, base - h * .65, "#3a2a22", 7) + line(x, base - h * .45, x + h * .22, base - h * .7, "#3a2a22", 7)
    for _ in range(14):
        b += ell(x + r.uniform(-h * .34, h * .34), base - h * r.uniform(.55, .95), r.uniform(h * .1, h * .17), r.uniform(h * .08, h * .13), r.choice(["#f4eef0", "#ece0e4", "#fbf6f4", "#e6d4da"]) if white else "#7a8a4a")
    return b


def small_room(light="morning", seed=2, win_open=False, whatnot=520, bedx=250):
    """Romashov's tiny rented room: pale wall, iron bed on the left, whatnot, window on the right with a cherry garden."""
    col, stripe = ("#b4aa8a", "#a69c7e") if light != "evening" else ("#8a7a68", "#7c6c5c")
    b = wall(col, stripe, "#6a4a30", 650)
    wx, wy, ww, wh = 1010, 90, 360, 400
    b += rect(wx - 16, wy - 16, ww + 32, wh + 32, "#3a2a20", 4) + vgrad(wx, wy, ww, wh, "#aac4dc", "#e6eef0")
    for c, (cx, cy, rx, ry) in enumerate(((wx + 70, wy + 250, 80, 70), (wx + 190, wy + 230, 90, 80), (wx + 300, wy + 260, 70, 70), (wx + 130, wy + 330, 90, 50), (wx + 270, wy + 340, 90, 56))):
        b += ell(cx, cy, rx, ry, ["#f4eef2", "#ede0e6", "#f8f2f2", "#e8d8de", "#f2e8ea"][c])
    for px in (wx + 30, wx + 330):
        b += rect(px - 5, wy + 110, 10, 280, "#4a5a3a") + ell(px, wy + 120, 24, 70, "#5a6a3a")
    b += rect(wx, wy + wh - 40, ww, 40, "#5a5a42") + rect(wx + 250, wy + wh - 110, 100, 60, "#2a2018", 0, op(.7))
    if not win_open:
        b += line(wx + ww / 2, wy, wx + ww / 2, wy + wh, "#3a2a20", 10) + line(wx, wy + 140, wx + ww, wy + 140, "#3a2a20", 8)
        b += rect(wx, wy, ww, wh, "#ffffff", 0, op(.08))
    else:
        b += rect(wx - 4, wy, 40, wh, "#d8d0bc", 0, op(.9)) + rect(wx + ww - 36, wy, 40, wh, "#d8d0bc", 0, op(.9))
    b += rect(wx - 30, wy + wh + 16, ww + 60, 18, "#4a3426")
    b += path(f"M{wx} {wy+wh+34} L{wx+ww} {wy+wh+34} L{wx+ww-300} 900 L{wx-420} 900 Z", "#fff0c0", None, 0, op(.16 if light == "morning" else .1))
    b += g(rect(-170, -110, 340, 16, "#26262c") + rect(-176, -190, 8, 190, "#26262c") + rect(168, -150, 8, 150, "#26262c") + rect(-166, -150, 332, 56, "#d8d4c8", 10)
           + path("M-50 -140 C-10 -160 120 -160 164 -140 L164 -96 L-50 -96 Z", "#5a6a6c") + ell(-110, -152, 46, 18, "#eeeae0"), bedx, 700, 1.0)
    if whatnot is not None:
        d = whatnot - 60
        b += g(rect(60, 380, 150, 12, "#4a2e1c") + rect(60, 460, 150, 12, "#4a2e1c") + rect(64, 380, 8, 290, "#4a2e1c") + rect(198, 380, 8, 290, "#4a2e1c") + rect(60, 540, 150, 12, "#4a2e1c")
               + rect(86, 346, 26, 34, "#8a6a4a") + rect(150, 428, 30, 32, "#d8d0bc") + rect(100, 510, 40, 30, "#6a7a8a"), d, 0)
    b += rect(80, 150, 100, 130, "#6a5a40") + rect(90, 160, 80, 110, "#9a8a74")
    return b


# ------------------------------------------------------------------ chapter VI
def p06a():
    b = parade(sky=vgrad(0, 0, W, 470, "#9cc0e0", "#e8e8d8", "#f6e4b8"), seed=11, hy=400)
    b += glow(1250, 300, 500, "#fff0c0", .4)
    # distant companies in rows
    for k, (y, s, n) in enumerate(((520, .24, 14), (545, .27, 13), (575, .3, 12))):
        b += nco_row([120 + i * (88 - k * 5) for i in range(n)], y, s, 20 + k)
    # figures: officers and NCOs hurrying
    r = R(5)
    for x, y, s, fl in ((330, 760, .6, 1), (680, 700, .5, -1), (1010, 790, .66, -1), (1290, 700, .5, 1), (1450, 760, .62, -1)):
        b += long_shadow(x, y, s) + officer(x, y, s, flip=fl, hair=r.choice(["#3a2a1c", "#6a4a30"]), moust="#3a2a1c")
    b += long_shadow(520, 840, .76) + soldier(520, 840, .76, 1, hair="#3a2a1c", arm=[(30, 40), (60, 10)])
    b += long_shadow(860, 860, .8) + sliva(860, 860, .8, -1, arm=[(20, 60), (10, 110)])
    # flags and a stand
    b += line(1060, 500, 1060, 400, "#4a3424", 5) + path("M1060 400 L1120 412 L1060 428 Z", "#b0262c")
    b += rect(1180, 500, 180, 14, "#6a4a30") + rect(1190, 514, 8, 40, "#4a3424") + rect(1340, 514, 8, 40, "#4a3424")
    return svg(b)


def p06b():
    b = small_room("morning", 2, whatnot=760, bedx=250)
    b += glow(1190, 400, 480, "#fff0c0", .28)
    b += table(520, 580, 280, 170, "#a08a68") + cup(480, 580, 1.0)
    b += long_shadow(1000, 850, 1.1, -240, .16)
    b += romashov(1020, 860, 1.12, 1, hat=False, coat=GREY_JACKET, arm=[(14, 60), (20, 108)], tilt=-6)
    return svg(b)


def p06c():
    # nursery memory: warm, bright, slightly dreamy
    b = wall("#e6d8b8", "#dccca8", "#9a7a56", 640)
    b += rect(0, 0, W, H, "#fff6dc", 0, op(.06))
    wx, wy = 1040, 110
    b += rect(wx - 16, wy - 16, 332, 392, "#d8cdb4", 4) + vgrad(wx, wy, 300, 360, "#bcd4ea", "#f2ead0")
    b += rect(wx + 20, wy + 220, 90, 140, "#8a5a44") + rect(wx + 120, wy + 250, 120, 110, "#9a6a4c") + path(f"M{wx+10} {wy+220} L{wx+65} {wy+180} L{wx+130} {wy+220} Z", "#6a4034") + rect(wx + 190, wy + 190, 24, 60, "#a8a094")
    b += line(wx + 150, wy, wx + 150, wy + 360, "#d8cdb4", 10) + line(wx, wy + 130, wx + 300, wy + 130, "#d8cdb4", 8)
    b += path(f"M{wx-20} {wy+376} L{wx+320} {wy+376} L{wx+80} 900 L{wx-480} 900 Z", "#fff8d8", None, 0, op(.2))
    # open door left
    b += rect(70, 120, 200, 520, "#d0c0a0", 4) + rect(100, 150, 140, 460, "#2a2a30") + rect(104, 154, 60, 450, "#8a8a98", 0, op(.5))
    # bed with boy
    b += g(rect(-190, -120, 380, 20, "#8a5a3a") + rect(-196, -200, 18, 200, "#8a5a3a") + rect(176, -170, 18, 170, "#8a5a3a") + rect(-180, -160, 360, 66, "#f2ece0", 12)
           + path("M-30 -150 C20 -176 150 -176 176 -150 L176 -100 L-30 -100 Z", "#a8808a"), 600, 790, 1.0)
    b += child(520, 684, 1.5, 1, col="#6a8aa8", hair="#8a6a40")
    # the thread from the ankle to the bedpost
    b += path("M548 672 C620 700 700 716 780 700", "none", "#fffdf4", 3)
    b += glow(1100, 400, 520, "#ffe8a8", .35)
    # the small toy
    b += rect(930, 780, 50, 40, "#a8484a") + ell(955, 780, 25, 8, "#c86a68")
    # faint inset: grown Romashov looking at the crack (small, in the corner of the floor)
    b += ell(1240, 800, 260, 60, "#9a7a56", op(.5)) + path("M1100 826 L1220 816 L1280 840 L1380 828", "none", "#2a1c14", 6)
    b += romashov(1200, 830, .8, 1, hat=False, coat=GREY_JACKET, tilt=22, arm=[(8, 60), (10, 108)])
    return svg(b)


def p06e():
    b = small_room("morning", 2, win_open=True, whatnot=None, bedx=250)
    b += glow(1190, 380, 520, "#fff4c8", .3)
    # cap and sabre on a nail
    b += circ(380, 170, 6, "#2a2a2a") + g(path("M-26 -8 C-30 -32 -14 -42 4 -42 C22 -42 32 -30 28 -8 Z", GREEN2) + rect(-27, -10, 56, 10, RED), 380, 220, 1.0)
    b += line(380, 176, 392, 470, "#2a2a30", 9) + line(378, 440, 396, 440, "#c79a4a", 7) + path("M376 176 L392 470", "none", "#9a9aa2", 2)
    # chair with jacket
    b += rect(840, 640, 90, 14, "#4a3426") + rect(846, 654, 10, 180, "#4a3426") + rect(914, 654, 10, 180, "#4a3426") + rect(834, 520, 10, 130, "#4a3426") + path("M836 520 L930 530 L920 650 L840 650 Z", GREEN)
    b += long_shadow(480, 870, 1.0, 200, .14)
    b += table(720, 650, 380, 190, "#a08a68") + cup(850, 652, 1.05) + rect(660, 626, 90, 26, "#e2d8b8")
    b += rom_sit(470, 868, 1.05, 1, seat="#4a3426", coat=GREY_JACKET, arm=[(58, 20), (30, -40)], arm2=[(78, 26), (46, -28)], tilt=10)
    return svg(b)



def p06g():
    b = small_room("morning", 2, win_open=True, whatnot=None, bedx=250)
    b += glow(1190, 380, 520, "#fff4c8", .3)
    b += table(690, 650, 340, 190, "#a08a68") + rect(640, 626, 50, 24, "#a8743c") + rect(644, 630, 42, 6, "#d8b070")
    b += long_shadow(470, 880, .9, 200, .14)
    b += gaynan(470, 880, 1.2, 1, arm=[(30, 40), (70, 74)], arm2=[(0, 60), (6, 110)])
    b += rom_sit(980, 868, 1.05, -1, seat="#4a3426", coat=GREY_JACKET, arm=[(50, 40), (60, -10)], arm2=[(40, 60), (66, 70)], tilt=-4)
    # cigarette and smoke curling in the sunlight
    b += line(925, 645, 912, 641, "#f4f0e4", 4) + circ(909, 640, 3, "#ff9a4a")
    for k in range(3):
        b += path(f"M909 636 C{880-k*10} {580-k*40} {940+k*14} {540-k*50} {900+k*10} {470-k*50}", "none", "#9ab0cc", 5, op(".45"))
    return svg(b)


def p06h():
    b = vgrad(0, 0, W, 520, "#5a6068", "#808890", "#9aa0a2")
    b += rect(0, 300, W, 330, "#8a8478") + rect(0, 290, W, 20, "#5a554c")
    for x in range(40, 1600, 150):
        b += rect(x, 380, 70, 120, "#3a3a40") + rect(x + 6, 386, 58, 108, "#e8c070" if (x // 150) % 3 == 0 else "#4a4c54", 0, op(.85))
    b += rect(0, 620, W, 20, "#6a6458")
    b += vgrad(0, 640, W, 260, "#5a5a5a", "#2a2c30")
    r = R(8)
    for _ in range(14):
        b += ell(r.uniform(100, 1500), r.uniform(680, 880), r.uniform(60, 160), r.uniform(8, 16), "#9aa4b0", op(".4"))
    # recruits huddled
    groups = [(300, 790, "#7a6a54", "#c8c0a8"), (390, 810, "#4a4a52", "#3a3028"), (470, 790, "#8a7a64", "#2a2018"), (560, 815, "#5a5448", "#6a5a40"), (350, 850, "#6a5c48", "#3a2a1c"),
              (450, 860, "#44444c", "#8a7a5a"), (540, 865, "#7a7060", "#1c1410"), (630, 800, "#5a564c", "#7a5a3a"), (250, 840, "#4a4034", "#a89870"), (680, 850, "#6a6a62", "#2a2018")]
    for i, (x, y, coatc, hair) in enumerate(sorted(groups, key=lambda t: t[1])):
        b += man(x, y, .78, 1 if i % 3 else -1, coat=coatc, trousers="#3a3630", hair=hair, style="short", arm=[(10, 70), (14, 112)])
        if i % 2 == 0:
            b += cap(x, y, .78, 1 if i % 3 else -1, 1.0, col="#3a3228", band="#3a3228")
    b += rect(0, 0, W, 900, "#2a3040", 0, op(".18"))
    b += romashov(1130, 860, 1.0, -1, hat=True, coat="#5c5e58", arm=[(10, 70), (14, 112)])
    b += glow(1230, 450, 300, "#ffd890", .25)
    return svg(b)


def _facade(x0, x1, base, wall_="#e8e0cc"):
    """House front with eaves, whitewashed, seen square-on."""
    return rect(x0, 120, x1 - x0, base - 120, wall_) + rect(x0 - 20, 90, x1 - x0 + 40, 40, "#6a4a3c") + rect(x0, base - 20, x1 - x0, 20, "#a89c84")


def _yard(base=740, spring=True):
    b = vgrad(0, 0, W, 600, "#a4c8e8", "#ecf0e8")
    b += rect(0, 560, W, base - 560, "#8aa070") + rect(0, 600, W, 14, "#b8a888")
    for fx in range(0, W, 40):
        b += rect(fx, 600, 22, 130, "#c4b496")
    b += _facade(380, 1260, base)
    b += vgrad(0, base, W, H - base, "#8c7a5a", "#5a4a34")
    r = R(9)
    for _ in range(30):
        b += ell(r.uniform(0, W), r.uniform(base + 20, H), r.uniform(40, 120), r.uniform(4, 8), "#4a3c2a", op(".3"))
    return b


def p06i():
    base = 740
    b = _yard(base)
    wx, wy, ww, wh = 690, 230, 330, 340
    b += rect(wx - 14, wy - 14, ww + 28, wh + 28, "#f4efe0") + rect(wx, wy, ww, wh, "#4a3a34") + rect(wx, wy, ww, 90, "#6a5a50")
    b += romashov(wx + 170, wy + 400, 1.0, 1, hat=False, coat=GREY_JACKET, tilt=12, arm=[(14, 60), (20, 108)], arm2=[(30, 70), (58, 40)])
    # wall below the sill hides his legs
    b += rect(380, wy + wh + 10, 880, base - wy - wh - 30, "#e8e0cc") + rect(wx - 30, wy + wh + 10, ww + 60, 22, "#c8bca0") + rect(wx, wy + wh - 4, ww, 14, "#f4eee0")
    for k in range(5):
        b += ell(wx + 40 + k * 60, wy + wh + 6, 18, 5, "#fff8ec", op(".7"))  # plaster dust
    # open casements
    b += path(f"M{wx} {wy} L{wx-110} {wy+30} L{wx-110} {wy+wh-10} L{wx} {wy+wh} Z", "#f0ebdc", "#c8bca0", 4, op(".95")) + path(f"M{wx+ww} {wy} L{wx+ww+110} {wy+30} L{wx+ww+110} {wy+wh-10} L{wx+ww} {wy+wh} Z", "#f0ebdc", "#c8bca0", 4, op(".95"))
    # cherry trees in front of the wall
    b += blossom_tree(480, 790, 520, 1) + blossom_tree(1210, 800, 560, 2) + blossom_tree(120, 830, 560, 3) + blossom_tree(1480, 830, 600, 4)
    b += glow(900, 360, 520, "#fff4c8", .2)
    # Stepan with the basket and Nikolaev
    b += long_shadow(1090, 840, .8, 160, .18) + man(1090, 840, .8, -1, coat="#4a5a7a", trousers="#2a2a30", hair="#7a5a3a", moust="#7a5a3a", arm=[(20, 60), (36, 70)], arm2=[(10, 60), (16, 100)])
    b += g(path("M-30 -30 L30 -30 L24 0 L-24 0 Z", "#b88a4a") + path("M-26 -30 Q0 -66 26 -30", "none", "#8a6a34", 5) + ell(0, -32, 28, 6, "#e8d098"), 1036, 790, .9)
    b += long_shadow(1290, 850, .86, 170, .18) + nikolaev(1290, 850, .86, -1, hat=True, arm=[(20, 60), (10, 108)])
    # Shurochka in front, reaching to the window
    b += long_shadow(760, 900, 1.2, 200, .2) + shurochka(760, 900, 1.28, 1, dress="#9aa8a0", arm=[(34, -34), (62, -84)], arm2=[(-6, 58), (14, 98)])
    b += ell(760 + 62 * 1.28, 900 + (-252 - 84) * 1.28, 14, 12, "#7a4a2c") + ell(760 + 14 * 1.28, 900 + (-252 + 98) * 1.28, 12, 10, "#7a4a2c")
    return svg(b)



# ------------------------------------------------------------------ chapter VII
def p07a():
    b = small_room("afternoon", 4, whatnot=None, bedx=250)
    b += glow(1190, 380, 520, "#ffe8b0", .25)
    # the adjutant sits stiffly on a chair, overcoat and gloves, hands on sabre hilt
    b += rect(1040, 650, 110, 14, "#4a3426") + rect(1046, 664, 10, 170, "#4a3426") + rect(1134, 664, 10, 170, "#4a3426")
    b += long_shadow(660, 850, 1.0, -200, .0)
    b += table(620, 640, 300, 180, "#a08a68") + cup(560, 642, 1.0)
    b += officer(1090, 850, 1.08, -1, hair="#2a2018", moust="#2a2018", hat=False, coat="#5a6258", sit=True, seat="#4a3426", tall=1.08, wide=.92, arm=[(30, 80), (56, 120)], arm2=[(20, 84), (50, 120)])
    b += g(line(0, 0, 0, 0, "#000", 0) + path("M-10 -200 L-18 -20", "none", "#9a9aa2", 6) + rect(-24, -214, 22, 10, "#c79a4a"), 1018, 840, 1.0)
    b += g(path("M-26 -8 C-30 -32 -14 -42 4 -42 C22 -42 32 -30 28 -8 Z", GREEN2) + rect(-27, -10, 56, 10, RED) + path("M12 -4 L48 0 L12 6 Z", "#14100e"), 1090 - 6 * 1.08, 850 - (100 + 178 * 1.08) * 1.08, 1.08, -1)
    b += ell(1042, 740, 12, 10, "#e8e2d2") + ell(1008, 742, 12, 10, "#e8e2d2")
    # Romashov flustered, dressing
    b += long_shadow(440, 880, 1.1, 180, .14)
    b += romashov(430, 880, 1.12, 1, hat=False, coat=GREEN, arm=[(30, 20), (50, -30)], arm2=[(10, 30), (30, -20)], tilt=6)
    return svg(b)


def hall(night=False):
    """Colonel's antechamber: dim polished interior."""
    b = wall("#5a4a3a", "#4e3e30", "#3a2418", 680)
    b += rect(0, 560, W, 20, "#2a1c14") + rect(0, 600, W, 80, "#46362a")
    b += path("M1060 20 L1420 20 L1420 700 L1060 700 Z", "#201812")
    # study door at the end
    b += rect(1090, 120, 300, 560, "#2e2018", 6) + rect(1110, 144, 120, 240, "#3c2a1e") + rect(1250, 144, 120, 240, "#3c2a1e") + rect(1110, 410, 120, 240, "#3c2a1e") + rect(1250, 410, 120, 240, "#3c2a1e")
    b += circ(1240, 410, 9, GOLD) + rect(1070, 96, 340, 28, "#4a3426")
    b += rect(1040, 120, 50, 560, "#3a281c") + rect(1390, 120, 50, 560, "#3a281c")
    # window light in the corner, late afternoon
    b += path("M60 120 L330 120 L330 560 L60 560 Z", "#c8a070", None, 0, op(".35")) + glow(180, 380, 360, "#ffc873", .3)
    b += rect(70, 130, 250, 420, "#d8a868", 0, op(".4")) + line(195, 130, 195, 550, "#3a281c", 8) + line(70, 300, 320, 300, "#3a281c", 8)
    b += path("M140 680 L330 680 L620 900 L-120 900 Z", "#e8b070", None, 0, op(".1"))
    # chairs and a console
    for cx in (780, 940):
        b += rect(cx, 540, 90, 14, "#2a1c14") + rect(cx + 4, 554, 9, 130, "#2a1c14") + rect(cx + 78, 554, 9, 130, "#2a1c14") + rect(cx, 410, 10, 140, "#2a1c14") + rect(cx, 410, 90, 100, "#6a2c34", 6, op(".6"))
    b += rect(700, 300, 6, 0, "#000")
    return b


def p07b():
    b = hall()
    # pier-glass of light ash
    mx, my, mw, mh = 470, 90, 200, 600
    b += rect(mx - 26, my - 26, mw + 52, mh + 52, "#c8b894", 6) + rect(mx, my, mw, mh, "#40485a") + vgrad(mx, my, mw, mh, "#4a566a", "#8a96a2") + rect(mx - 26, my + mh + 22, mw + 52, 40, "#a89874")
    b += g(rect(-60, 0, 120, 14, "#a89874"), mx + mw / 2, my + mh + 40, 1)
    # reflection
    b += romashov(mx + 90, my + mh - 20, .82, 1, hat=False, coat="#2e3430", tilt=-4, arm=[(14, 60), (20, 108)]) + rect(mx, my, mw, mh, "#a0aab4", 0, op(".22"))
    b += path(f"M{mx+20} {my+10} L{mx+60} {my+10} L{mx+20} {my+250} Z", "#ffffff", None, 0, op(".12"))
    b += long_shadow(720, 880, 1.2, 180, .18)
    b += romashov(760, 884, 1.22, -1, hat=False, coat="#2e3430", tilt=4, arm=[(14, 60), (20, 108)])
    return svg(b)


def study_room(window_cold=True):
    b = wall("#3e463e", "#363e36", "#3a2a22", 640)
    b += rect(0, 560, W, 18, "#1e1812")
    # bookcase at the right, heavy
    b += rect(1180, 60, 380, 600, "#2a1c14", 6)
    for k in range(5):
        b += rect(1200, 90 + k * 110, 340, 8, "#4a3426")
        for i in range(10):
            b += rect(1206 + i * 33, 104 + k * 110, 24, 70, ["#6a2c34", "#2a3a4a", "#5a4a2c", "#3a3a2a"][i % 4])
    # window at the left, cold light
    b += rect(90, 110, 300, 400, "#2a2218") + vgrad(110, 130, 260, 360, "#a8bccc", "#d6dfe0") + line(240, 130, 240, 490, "#2a2218", 8) + line(110, 280, 370, 280, "#2a2218", 8)
    b += path("M110 490 L370 490 L700 900 L-200 900 Z", "#cfdbe6", None, 0, op(".1"))
    return b


def p07d():
    b = study_room()
    # Colonel's table in the left corner and a wooden chair
    b += table(520, 620, 420, 190, "#4a3a2a") + rect(420, 560, 80, 60, "#c8bca0") + rect(470, 540, 14, 80, "#2a2a30")
    b += shulgovich(440, 830, 1.12, 1, hat=False, sit=True, seat="#5a4030", coat="#7a7c7e", beard=("#a8a8a2", 30), arm=[(40, 74), (80, 78)], arm2=[(30, 80), (70, 84)])
    b += ell(440 + (6 - 18) * 1.12 + 6, 830 - 275 * 1.12, 5, 7, "#d8dce0")
    b += table(520, 620, 420, 190, "#4a3a2a") if False else ""
    b += long_shadow(1010, 890, 1.18, 200, .16)
    b += romashov(1010, 890, 1.18, 1, hat=False, coat=GREEN, arm=[(8, 70), (10, 118)], arm2=[(-6, 70), (-4, 118)])
    b += lamp(1130, 640, .0) if False else ""
    return svg(b)


def dining(evening=False):
    if evening:
        b = wall("#7a5a48", "#6a4a3a", "#3a2418", 640)
    else:
        b = wall("#b49a78", "#a48a68", "#4a3020", 640)
    b += rect(0, 570, W, 14, "#2a1c14")
    wx = 100
    if evening:
        b += rect(wx, 110, 330, 400, "#3a2418") + vgrad(wx + 14, 124, 302, 372, "#e8683a", "#f6b060", "#ffd890") + line(wx + 165, 124, wx + 165, 496, "#3a2418", 8) + line(wx + 14, 300, wx + 316, 300, "#3a2418", 8)
        b += path("M100 510 L430 510 L1100 900 L-300 900 Z", "#ff8a3a", None, 0, op(".22")) + glow(260, 300, 700, "#ff9a4a", .35)
    else:
        b += rect(wx, 110, 330, 400, "#4a3020") + vgrad(wx + 14, 124, 302, 372, "#bcd0e0", "#f0ead0") + line(wx + 165, 124, wx + 165, 496, "#4a3020", 8) + line(wx + 14, 300, wx + 316, 300, "#4a3020", 8)
        b += path("M100 510 L430 510 L900 900 L-300 900 Z", "#ffe8b0", None, 0, op(".14"))
    # sideboard with majolica
    b += rect(1240, 600, 290, 24, "#4a3020") + rect(1250, 624, 270, 230, "#5a3a28") + rect(1250, 820, 270, 30, "#4a3020")
    b += path("M1420 600 C1400 560 1410 530 1436 520 L1464 520 C1492 530 1500 560 1480 600 Z", "#3a6a98") + rect(1438, 508, 22, 14, "#3a6a98") + ell(1450, 556, 18, 24, "#e8d8a0", op(".5"))
    b += circ(1280, 586, 14, "#d8dce4") + rect(1274, 570, 12, 30, "#d8dce4", 4) + circ(1330, 586, 14, "#d8dce4")
    b += frame(660, 150, 220, 150, "#5a4a3a") + frame(940, 170, 160, 120, "#6a5a48")
    return b


def p07f():
    b = dining(False)
    b += glow(800, 450, 700, "#ffd890", .18)
    # table set with white cloth
    b += long_shadow(860, 850, 1.0, 0, 0)
    b += shulgovich(400, 860, 1.1, 1, hat=False, coat="#7a7c7e", beard=("#a8a8a2", 30), arm=[(10, 40), (28, -20)], arm2=[(20, 60), (40, 100)])
    b += woman(640, 850, 1.1, 1, dress="#4a3a4a", hair="#8a8a88", style="bun", wide=1.6, sit=True, seat="#5a3a28") + g(circ(0, 0, 8, "none", 'stroke="#cfc9c0" stroke-width="2.5"'), 655, 568, 1)
    b += table(850, 650, 520, 190, "#f0ebdc") + plate(740, 646, "#b8602c", .8) + plate(980, 650, "#b8602c", .8) + rect(1060, 590, 22, 54, "#2a5a3a", 4) + cup(860, 644, 1)
    b += woman(1000, 850, .78, -1, dress="#3a3a42", hair="#d8d6d0", style="bun", sit=True, seat="#5a3a28", arm=[(0, 30), (-30, 20)], arm2=[(0, 60), (-10, 80)]) if False else ""
    b += romashov(1200, 880, 1.1, -1, hat=False, coat=GREEN, tilt=8, arm=[(-4, 60), (-40, 80)])
    b += woman(1060, 810, .78, -1, dress="#3a3a42", hair="#d8d6d0", style="bun", sit=True, seat="#5a3a28", arm=[(8, 40), (-24, 50)], arm2=[(0, 60), (-10, 80)]) if False else ""
    # the tiny ancient deaf mother, seated at the table's end
    b += g(woman(0, 0, 1, -1, dress="#2a2a32", hair="#e0ded8", style="bun", sit=True, seat="#5a3a28", arm=[(30, 40), (70, 30)], arm2=[(0, 60), (-10, 80)]), 1070, 850, .72)
    b += fedorovsky_pouring()
    return svg(b)


def fedorovsky_pouring():
    b = officer(1390, 880, 1.08, -1, hair="#2a2018", moust="#2a2018", tall=1.08, wide=.9, arm=[(30, 50), (60, 20)], arm2=[(0, 60), (10, 110)])
    b += rect(1316, 556, 16, 40, "#d8dce4", 4, op(".9")) + rect(1320, 544, 8, 14, "#d8dce4")
    return b


def p07g():
    b = dining(True)
    # Colonel and Romashov at the dinner table
    b += shulgovich(430, 850, 1.08, 1, hat=False, coat="#7a7c7e", sit=True, seat="#4a2e20", arm=[(40, 70), (70, 40)], arm2=[(30, 80), (50, 60)]) + rect(405, 595, 60, 50, "#f4efe2", 0, op(".0"))
    b += rom_sit(1100, 850, 1.08, -1, coat=GREEN, seat="#4a2e20", arm=[(10, 100), (20, 150)], arm2=[(10, 100), (20, 150)], tilt=6)
    b += table(790, 640, 640, 190, "#f0ebdc")
    b += plate(600, 640, "#c88a4a", .9) + plate(1000, 646, "#b8602c", .85) + plate(790, 636, "#8a5a2c", 1.0)
    for x, col in ((700, "#e8d8a0"), (860, "#8a2030"), (910, "#e8d8a0")):
        b += rect(x - 10, 560, 20, 76, col, 5) + rect(x - 4, 546, 8, 16, "#c8c8d0")
    b += ell(660, 628, 14, 16, "#fff0d0", op(".6")) + glow(790, 560, 460, "#ff9a4a", .22)
    b += ell(1000, 760, 80, 8, "#000", op(".0"))
    return svg(b)


def p07h():
    b = vgrad(0, 0, W, 560, "#4a5878", "#d08a62", "#f6b868")
    b += glow(900, 470, 900, "#ffb050", .55)
    r = R(7)
    for cx, cy, rx, ry, col in ((260, 170, 340, 80, "#566078"), (760, 120, 420, 90, "#4e586f"), (1280, 190, 380, 85, "#5a6078"), (520, 300, 380, 60, "#6a6a80"), (1100, 330, 360, 60, "#725f6e"), (1500, 80, 300, 70, "#4a5470")):
        b += ell(cx, cy, rx, ry, col, op(".9"))
    # fantastic city on the horizon
    for i in range(11):
        x = 560 + i * 48
        h = r.uniform(50, 120)
        b += rect(x, 470 - h, 34, h, "#8a6a7a", 0, op(".55")) + path(f"M{x-4} {470-h} L{x+17} {470-h-34} L{x+38} {470-h} Z", "#8a6a7a", None, 0, op(".55"))
    b += rect(0, 468, W, 12, "#9a7a68", 0, op(".5"))
    b += vgrad(0, 470, W, 430, "#a88868", "#6a5440")
    b += path("M600 470 L900 470 L1500 900 L-100 900 Z", "#c8a878", None, 0, op(".35"))  # highway
    for x in (-40, 200, 1280, 1500):
        b += lowbuild(x, 520 + (x % 3) * 8, 220, 80, "#c8baa0", "#6a4a40", s=1)
    for x in range(30, 600, 140):
        b += poplar(x, 540, 200, 3 + x)
    b += rect(0, 540, 560, 8, "#4a3a2c") + rect(1100, 540, 500, 8, "#4a3a2c")
    for x in range(10, 560, 40):
        b += rect(x, 520, 8, 40, "#4a3a2c")
    for x in range(1110, 1600, 40):
        b += rect(x, 520, 8, 40, "#4a3a2c")
    # children running, small
    for x, y, s, fl, col in ((1180, 640, .5, -1, "#3a3a42"), (1260, 680, .45, -1, "#4a3a34"), (1350, 720, .55, 1, "#2e2e36")):
        b += long_shadow(x, y, s, -140, .2) + child(x, y, s * 1.5, fl, col=col, hair="#241c18", arm=[(10, 40), (30, 20)])
    b += long_shadow(640, 880, 1.1, -260, .24)
    b += romashov(600, 880, 1.12, 1, hat=True, coat="#4c4a44", arm=[(14, 60), (20, 108)])
    return svg(b)


def p07i():
    b = rect(0, 0, W, H, "#16101a")
    b += wall("#2a2028", "#241a22", "#1a1216", 640)
    b += rect(0, 0, W, H, "#0a0410", 0, op(".35"))
    # shelf with the bust of Pushkin
    b += rect(260, 420, 340, 18, "#4a3426") + rect(290, 438, 8, 60, "#3a2a1c") + rect(560, 438, 8, 60, "#3a2a1c")
    b += glow(430, 340, 360, "#ffc873", .6)
    b += g(path("M-46 0 C-50 -26 -30 -44 0 -44 C30 -44 50 -26 46 0 Z", "#b8a888") + rect(-14, -64, 28, 26, "#c8b898") + ell(0, -100, 34, 44, "#c8b898") + path("M-34 -110 C-40 -150 -10 -158 6 -150 C30 -156 40 -128 34 -108 C26 -126 -4 -132 -34 -110 Z", "#9a8a6a") + ell(8, -96, 10, 22, "#e8c880", op(".35")) + ell(-16, -92, 14, 30, "#6a5a3c", op(".25")), 430, 420, 1.0)
    b += candle(500, 420, .9)
    # three boards on the floor
    b += rect(300, 780, 560, 34, "#5a4430") + rect(300, 746, 560, 34, "#6a5038") + rect(300, 712, 560, 34, "#7a5a40") + ell(580, 870, 400, 24, "#000", op(".3"))
    b += glow(500, 640, 560, "#ffc873", .22)
    b += gaynan(560, 812, 1.18, 1, sit=True, tilt=-6, arm=[(30, 60), (56, 66)], arm2=[(20, 70), (40, 78)])
    # doorway on the right with Romashov
    b += rect(1020, 80, 400, 720, "#3a2418") + rect(1040, 100, 360, 700, "#c89a58") + glow(1220, 420, 460, "#ffd890", .45) + rect(1040, 100, 360, 700, "#e8c078", 0, op(".3"))
    b += long_shadow(1130, 800, 1.15, -300, .22)
    b += romashov(1130, 800, 1.15, -1, hat=False, coat=GREEN, arm=[(30, 60), (60, 60)], arm2=[(0, 60), (4, 110)])
    return svg(b)


PIC = {"06a_review_preparations": p06a, "06b_window_garden": p06b, "06c_nursery_thread": p06c, "06e_desk_thoughts": p06e, "06g_orderly_cigarettes": p06g, "06h_recruits_in_yard": p06h, "06i_window_shurochka": p06i, "07a_adjutant_visit": p07a, "07b_colonel_antechamber": p07b, "07d_colonel_study": p07d, "07f_colonel_dining_room": p07f, "07g_colonel_dinner": p07g, "07h_evening_street": p07h, "07i_gaynan_prayer": p07i}
ALIAS = {"06d_self_in_room": "06g_orderly_cigarettes", "06f_desk_war_thoughts": "06e_desk_thoughts", "06j_the_basket_and_goodbye": "06i_window_shurochka", "07c_colonel_antechamber_captain": "07b_colonel_antechamber", "07e_colonel_study_outburst": "07d_colonel_study"}
if __name__ == "__main__":
    import os, sys
    out = sys.argv[1] if len(sys.argv) > 1 else "art"
    os.makedirs(out, exist_ok=True)
    for k, f in PIC.items(): open(f"{out}/{k}.svg", "w", encoding="utf-8").write(f())
