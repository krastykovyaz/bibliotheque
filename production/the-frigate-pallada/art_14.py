#!/usr/bin/env python3
"""The Frigate Pallada, block 14 (IV.263-302: Stellenbosch to Cape Town, the hotel, Seyolo, the farewell to the Cape): the pictures with people (the no-people ones are in art_14h.py)."""
from fp_common import *

try:
    import art_14h as H14
except ImportError:
    H14 = None


def _h(name):
    f = getattr(H14, name, None)
    if f is None:
        def f():
            raise NotImplementedError(name)
    return f


# ---------------------------------------------------------------- helpers
def b14_gable_house(x, y, s=1.0, wall_="#f3ecd8", thatch="#b89a5a", shut="#3f6a4a", flip=1):
    """A white Cape-Dutch homestead with a curved gable; (x, y) = ground at the middle."""
    b = rect(-170, -150, 340, 150, wall_) + rect(-170, -150, 40, 150, "#000", 0, op(.07))
    b += path("M-186 -146 L-130 -216 L130 -216 L186 -146 Z", thatch) + path("M-130 -216 L130 -216", "none", "#8a7240", 4)
    b += path("M-66 -150 L-66 -236 Q-44 -254 -34 -240 Q0 -284 34 -240 Q44 -254 66 -236 L66 -150 Z", wall_) + rect(-12, -226, 24, 30, "#4a4a58")
    for dx in (-130, -96, 70, 104):
        b += rect(dx - 4, -112, 38, 56, shut) + rect(dx + 4, -104, 22, 40, "#3a3a48")
    b += rect(-20, -90, 40, 90, "#5a3a24") + path("M-20 -90 Q0 -108 20 -90", "none", "#5a3a24", 4)
    return g(b, x, y, s, flip)


def b14_aloe(x, y, s=1.0):
    b = ""
    for ang in (-70, -45, -20, 0, 20, 45, 70):
        a = math.radians(ang - 90)
        ex, ey = math.cos(a) * 110, math.sin(a) * 110
        b += path(f"M0 0 Q{ex*.45 - 12:.0f} {ey*.55:.0f} {ex:.0f} {ey:.0f} Q{ex*.5 + 12:.0f} {ey*.5 + 6:.0f} 0 0 Z", "#5c8a58" if ang % 40 else "#4a7a4c")
    b += path("M0 0 L0 -190", "none", "#7a6a4a", 6) + "".join(circ(dx, -190 - k * 10, 7, "#d8603a") for k, dx in enumerate((-8, 6, -2, 8)))
    return g(b, x, y, s)


def b14_wheel(x, y, r):
    b = circ(x, y, r, "none", f'stroke="#2a1c12" stroke-width="{r*.16:.0f}"') + circ(x, y, r * .16, "#2a1c12")
    for k in range(8):
        a = math.radians(k * 22.5)
        b += line(x - math.cos(a) * r, y - math.sin(a) * r, x + math.cos(a) * r, y + math.sin(a) * r, "#2a1c12", 3)
    return b


def b14_coach(x, y, s=1.0, flip=1, people="", hood=True, hood_col="#3a3a3e", body="#7a3a2a", holes=False, extra=""):
    """A Cape cart, bow right, (x, y) = the ground under the middle. People are drawn in coach-local coordinates (feet at y -6 on the floor, hip about -106)."""
    b = ell(0, 0, 200, 16, "#000", op(.2)) + b14_wheel(-92, -58, 58) + b14_wheel(98, -44, 44)
    b += line(-92, -58, 98, -44, "#2a1c12", 7)
    if hood:
        b += path("M-168 -112 C-176 -260 -40 -312 40 -200 L10 -150 C-30 -230 -110 -230 -140 -112 Z", hood_col)
        for k in range(4):
            b += line(-168 + k * 28, -112 - k * 6, -150 + k * 36, -240 + abs(k - 1.5) * 24, "#1a1a1e", 3, op(.6))
        if holes:
            b += ell(-76, -228, 14, 9, "#e8e2d0") + ell(-120, -190, 12, 8, "#e8e2d0")
    b += path("M-150 -108 L-140 -190 L-110 -190 L-110 -112 Z", body)           # back panel
    b += people + extra
    b += path("M-160 -108 L150 -108 L130 -52 L-150 -52 Z", body) + path("M-160 -108 L150 -108", "none", "#d9b24c", 5)
    b += path("M150 -108 L190 -144 L196 -134 L150 -90 Z", "#4a2a20")           # dash
    b += line(130, -66, 340, -88, "#4a3220", 7)                                  # shaft
    return g(b, x, y, s, flip)


def b14_cart_horses(x, y, s=1.0, flip=1, col="#e8e4dc", n=2):
    b = horse(0, 0, .46, 1, col)
    if n > 1:
        b += horse(-70, -8, .44, 1, "#6a3c24")
    return g(b, x, y, s, flip)


def b14_vandyk_sit(x, y, s=1.0, flip=1, **k):
    """vandyk() whose hat is put right on a seated man (the cast function puts it at standing height)."""
    b = tint(man(0, 0, 1.0, 1, **{**dict(coat="#8a7a5a", trousers="#4a4036", hair="#1c1410", style="short", wide=1.0, shirt="#d8d0b8"), **k, "sit": True}))
    sh = -222
    b += ell(8, sh - 60, 56, 9, "#5a4a38") + ell(8, sh - 74, 26, 14, "#4a3c2c")
    return g(b, x, y, s * .96, flip)


def b14_caroline(x, y, s=1.0, flip=1, **k):
    """Caroline, the pretty young Cape woman in the black dress with a net on her hair, seen in her 'picture frame' pose."""
    b = woman(0, 0, 1.0, 1, **{**dict(dress="#16141c", hair="#4a3020", style="bun", wide=1.0, collar="#efe9dc"), **k})
    b += path("M-18 -318 Q6 -340 30 -312 L24 -286 Q4 -300 -20 -290 Z", "#3a2a22", e=op(.55))
    return g(b, x, y, s, flip)


def b14_mrs_welch(x, y, s=1.0, flip=1, **k):
    return woman(x, y, s, flip, **{**dict(dress="#3a3a46", hair="#bcb8b0", style="bun", wide=1.35, collar="#f4f0e4"), **k})


def b14_richard(x, y, s=1.0, flip=1, **k):
    """Richard, the dark-skinned house servant with a tied kerchief on his head and a wide grimacing grin."""
    b = tint(man(0, 0, 1.0, 1, **{**dict(coat="#e8e2d0", trousers="#3a3a42", hair="#14100c", style="bald", wide=1.0, shirt="#f4ecd8", apron=True), **k}), "#6a4a34", "#573a28")
    b += path("M-18 -302 Q4 -334 32 -304 L30 -290 Q6 -304 -18 -286 Z", "#c8483a") + circ(26, -296, 7, "#c8483a")
    b += path("M18 -270 Q30 -262 36 -272", "none", "#fff", 4)
    return g(b, x, y, s, flip)


def b14_alice(x, y, s=1.0, flip=1, **k):
    return woman(x, y, s * .98, flip, **{**dict(dress="#7a8aa8", hair="#6a4a30", style="bun", wide=.95, collar="#ffffff"), **k})


def b14_malay_cook(x, y, s=1.0, flip=1, **k):
    return malay(x, y, s, flip, coat="#f4f0e4", **k)


def b14_naturalist(x, y, s=1.0, flip=1, **k):
    """The naturalist: a lanky man in a brown travelling coat and round spectacles, always carrying a box."""
    b = man(0, 0, 1.0, 1, **{**dict(coat="#8a6a48", trousers="#5a4a38", hair="#3a2a1c", style="short", moust="#3a2a1c", wide=.92, tall=1.04), **k})
    b += circ(18, -330, 9, "none", 'stroke="#2a1a14" stroke-width="3"') if False else ""
    return g(b, x, y, s, flip)


def b14_colonel(x, y, s=1.0, flip=1, **k):
    return man(x, y, s, flip, **{**dict(coat="#2c3c5c", trousers="#3a3a42", hair="#d8d4cc", style="short", moust="#d8d4cc", wide=.85, tall=1.05), **k})


def b14_colonel_wife(x, y, s=1.0, flip=1, **k):
    return woman(x, y, s * 1.02, flip, **{**dict(dress="#6a6a74", hair="#d8c8a0", style="bun", wide=.95, collar="#efe9dc"), **k})


def b14_nabob(x, y, s=1.0, flip=1, **k):
    b = man(0, 0, 1.0, 1, **{**dict(coat="#2a2a30", trousers="#2a2a30", hair="#f0eee8", style="short", beard=("#f0eee8", 20), wide=1.05, shirt="#fbf8ef"), **k})
    return g(b, x, y, s, flip)


def b14_fat_lady(x, y, s=1.0, flip=1, **k):
    return woman(x, y, s, flip, **{**dict(dress="#9a4a6a", hair="#3a2a20", style="bun", wide=1.75, collar="#efe9dc"), **k})


def b14_shouter(x, y, s=1.0, flip=1, sit=False, **k):
    """The loud, tall Englishman who never takes his hat off."""
    b = man(0, 0, 1.0, 1, **{**dict(coat="#6a4a30", trousers="#4a4036", hair="#9a5a30", style="short", beard=("#9a5a30", 26), wide=1.15, tall=1.06, sit=sit), **k})
    sh = (-100 if sit else -140 * 1.06) - 122 * 1.06
    b += ell(8, sh - 62, 54, 10, "#2a2a30") + rect(-14, sh - 100, 44, 40, "#2a2a30", 4)
    return g(b, x, y, s, flip)


def b14_seat_man(**k):
    return k


def b14_stage(horizon, ground_col, far_cols=("#9ab0b0", "#7f9a98")):
    return ""


def b14_table_mtn(x, y, s=1.0, col="#7a8a98", top_cloud=False):
    b = path("M-420 0 L-380 -90 L-300 -150 L-200 -166 L-150 -176 L-130 -190 L180 -190 L220 -176 L300 -150 L380 -90 L430 0 Z", col)
    b += path("M-130 -190 L180 -190 L220 -176 L-150 -176 Z", "#000", e=op(.1))
    if top_cloud:
        b += ell(30, -190, 220, 22, "#f4f4f6", op(.9)) + ell(-120, -170, 120, 20, "#f4f4f6", op(.8)) + ell(230, -168, 110, 18, "#f4f4f6", op(.8))
    return g(b, x, y, s)


def b14_boat(x, y, s=1.0, flip=1, people="", hull="#c8b890", band="#7a3a2a", oars=True):
    b = ell(0, 26, 230, 14, "#0a2a4a", op(.28))
    if oars:
        b += line(-60, -46, -170, 34, "#7a5a38", 7) + line(70, -46, 170, 34, "#7a5a38", 7)
    b += people
    b += path("M-210 -48 Q-170 18 -20 26 Q150 24 230 -66 L212 -46 Z", hull) + path("M-210 -48 Q-170 18 -20 26 Q150 24 230 -66 L226 -52 Q130 -30 -20 -22 Q-160 -24 -204 -38 Z", band)
    b += path("M-210 -48 L226 -62", "none", "#7a5a38", 7)
    return g(b, x, y, s, flip)


def b14_room(col="#c8b890", stripe="#b8a47a", floor="#6a4a2c", fy=640):
    b = rect(0, 0, W, fy, col) + "".join(rect(x, 0, 10, fy, stripe, 0, op(.4)) for x in range(20, W, 90))
    b += rect(0, fy - 60, W, 60, "#000", 0, op(.14)) + rect(0, fy - 66, W, 8, "#7a5a38")
    b += vgrad(0, fy, W, H - fy, floor, "#2a1810")
    for x in range(-600, 2300, 140):
        b += line(800 + (x - 800) * .55, fy, x, H, "#000", 3, op(.25))
    return b


# ================================================================ 1401
def b14_return_hotel():
    b = sky_day("#8ab4d8", "#f4e6c8", 430)
    b += hill(300, "#7a8aa0", 3, 30)
    b += table_mountain_back()
    # the white hotel, wide and low, with a curved gable and a porch with vines
    b += rect(480, 250, 1000, 400, "#f6efdc") + rect(480, 250, 1000, 400, "#000", 0, op(.04))
    b += path("M440 256 L560 170 L1400 170 L1520 256 Z", "#b89a5a")
    b += path("M860 252 L860 130 Q900 100 930 126 Q990 40 1050 126 Q1080 100 1120 130 L1120 252 Z", "#f6efdc") + rect(960, 116, 40, 44, "#4a4a58")
    for x in (560, 680, 1230, 1350):
        b += rect(x, 330, 70, 120, "#3f6a4a") + rect(x + 8, 340, 54, 100, "#3a3a48")
    # open hall and a gilded frame with Caroline in it
    b += rect(880, 360, 200, 290, "#2a1a14") + rect(890, 372, 180, 278, "#6a4a2c")
    b += rect(920, 400, 120, 160, "#c79a4a", 4) + rect(932, 412, 96, 136, "#5a4a52")
    b += b14_caroline(980, 546, .46, 1, arm=[(14, 60), (30, 100)])
    # porch floor, steps, posts and vines
    b += rect(440, 640, 1100, 50, "#a89878") + rect(780, 690, 400, 28, "#9a8a6a") + rect(740, 718, 480, 28, "#8a7a5c")
    for x in (500, 800, 1180, 1480):
        b += rect(x, 340, 18, 310, "#5a3a24") + path(f"M{x-36} 340 Q{x+9} 410 {x+54} 340 Q{x+9} 450 {x-36} 340 Z", "#4a7a3a")
    b += path("M470 340 L1520 340", "none", "#5a3a24", 14) + "".join(circ(x, 366 + (x % 3) * 12, 9, "#7a3a6a") for x in range(560, 1500, 70))
    # ground
    b += rect(0, 744, W, 156, "#b89a72") + tufts(3, 760, 890, 30, "#8a7a52")
    # the people on the porch: Mrs Welch, Alice rushing, Richard grinning
    b += b14_mrs_welch(700, 690, 1.0, 1)
    b += b14_alice(1220, 690, 1.02, -1, arm=[(26, 40), (66, 36)])
    b += b14_richard(1100, 700, 1.0, -1, arm=[(16, 56), (26, 40)])
    # the cart with the dusty travellers
    b += b14_cart_horses(200, 800, 1.0, 1) if False else ""
    b += b14_coach(310, 850, 1.05, 1, people=goncharov(10, -8, 1.0, 1, kind="blue", sit=True, coat="#4a4a58") + b14_naturalist(-90, -8, 1.0, 1, sit=True) + posyet(-170, -8, 1.0, 1, sit=True) if False else
                   b14_naturalist(70, -8, 1.0, 1, sit=True) + goncharov(-30, -8, 1.0, 1, kind="blue", sit=True, coat="#5a5a66"))
    b += g(horse(0, 0, .62, 1, "#e8e4dc"), 660, 868)
    # the Hottentot boy on the white Stellenbosch horse trailing behind
    b += hottentot(110, 726, .64, 1)
    b += g(horse(0, 0, .5, 1, "#f0ece4"), 120, 770)
    # dust
    b += "".join(ell(60 + i * 90, 880 - (i % 2) * 14, 70, 14, "#d8c8a0", op(.35)) for i in range(5))
    return b


def table_mountain_back():
    return b14_table_mtn(300, 340, 1.1, "#8a9ab0") + b14_table_mtn(1500, 380, .6, "#9aa8bc")


# ================================================================ 1403
def b14_lion_head_road():
    b = sky_day("#9ac2e4", "#fbf3dc", 520) + sun(1380, 110, 60, "#fff8e0")
    b += sea(360, "#4a9ac0", "#2a6a98", seed=4, waves=26, h=560)
    b += hill(300, "#6a8a9a", 5, 20)
    # the green flank of Lion's Head
    b += path("M600 900 L560 420 Q820 120 1200 100 Q1500 120 1640 260 L1640 900 Z", "#4c7a3c") + path("M700 900 L680 560 Q900 380 1300 350 Q1500 360 1640 420 L1640 900 Z", "#3f6a34", e=op(.8))
    b += tree(1400, 560, 260, seed=7) + tree(1180, 500, 200, seed=9)
    # the winding road: pale, from bottom-left up to the right
    b += path("M-40 860 Q420 720 760 640 Q1100 560 1640 520 L1640 600 Q1100 640 800 730 Q430 830 -40 940 Z", "#d8c4a0")
    b += path("M-40 860 Q420 720 760 640 Q1100 560 1640 520", "none", "#9a8660", 5)
    # scorched villas with shut jalousies on the sea side
    for x, y, sc in ((180, 590, .42), (440, 560, .36)):
        b += b14_gable_house(x, y, sc, "#f3ecd8", "#a89460", "#5a6a4a")
    b += b14_aloe(60, 640, .9) + b14_aloe(270, 610, .7) + b14_aloe(620, 580, .6)
    b += rect(-20, 650, 700, 8, "#7a6a4a", 0, op(.0))
    # second carriage far up the road
    b += b14_coach(1050, 628, .5, 1, people=baron(0, -6, 1.0, 1, sit=True) + officer(-80, -6, 1.0, 1, sit=True)) + b14_cart_horses(1070, 628, .5, 1)
    # carriage with Goncharov in the foreground, hot and fanning himself
    b += b14_coach(600, 780, 1.05, 1, people=goncharov(0, -8, 1.0, 1, kind="white", sit=True, arm=[(40, 30), (74, -30)]) + b14_naturalist(-80, -8, 1.0, 1, sit=True))
    b += b14_cart_horses(1000, 830, 1.05, 1)
    # a black coachman (Bechuana) walking at the horses' heads, whispering to the boy
    b += tint(man(930, 890, 1.0, 1, coat="#8a6a40", trousers="#4a4036", hair="#14100c", wide=.95), "#6a4a34", "#573a28")
    # heat shimmer over the road
    b += "".join(path(f"M{x} 600 q20 -10 40 0 t40 0", "none", "#fff", 3, op(.25)) for x in range(500, 1500, 120))
    return b


# ================================================================ 1404
def b14_rotunda_tavern():
    b = sky_day("#7aa8d0", "#e4eef0", 480)
    b += sea(300, "#4a90b8", "#2a6a98", seed=3, waves=14, h=300) + hill(300, "#6a8a8a", 6, 20)
    b += distant_ship(1300, 330, .5) + distant_ship(1480, 316, .34)
    # foliage mass of oaks and cedars
    b += rect(0, 470, W, 430, "#3f6a38") + hill(470, "#3a6032", 8, 20)
    b += tree(120, 560, 620, trunk="#3a2a1c", leaf=("#2f5a2c", "#3a6a34", "#244a24"), seed=3) + tree(1500, 580, 560, trunk="#3a2a1c", leaf=("#2f5a2c", "#3a6a34", "#244a24"), seed=5)
    # the wooden rotunda: a round open gallery with a conical roof
    b += path("M640 280 L880 150 L1120 280 Z", "#7a4a34") + rect(660, 280, 440, 14, "#4a2a1c")
    for x in range(670, 1100, 60):
        b += rect(x, 294, 12, 210, "#d8c8a0")
    b += rect(650, 500, 460, 14, "#6a4a30") + rect(660, 514, 440, 60, "#5a3a24")
    b += rect(680, 420, 400, 8, "#a8885a") + "".join(rect(x, 420, 6, 80, "#a8885a") for x in range(690, 1080, 30))
    # the sunlit floor of the garden
    b += rect(0, 590, W, 310, "#a8a070") + tufts(4, 600, 880, 40, "#5a7a44")
    # round table with lemonade
    b += table(740, 700, 360, 120, "#f1ece0")
    b += "".join(g(path("M-9 0 L-11 -28 L11 -28 L9 0 Z", "#f8f2c8") + ell(0, -28, 11, 3, "#fff6a0"), x, 696) for x in (620, 690, 760, 830))
    b += g(path("M-14 0 L-16 -50 L16 -50 L14 0 Z", "#e8e0b8") + rect(-6, -66, 12, 16, "#e8e0b8"), 730, 690)
    # the party sits: Goncharov, the baron, an officer, the naturalist-ish friend
    b += goncharov(540, 840, 1.08, 1, kind="white", sit=True, arm=[(30, 40), (60, 20)])
    b += baron(1020, 850, 1.08, -1, sit=True, arm=[(26, 40), (50, 20)], arm2=[(8, 60), (24, 84)])
    b += officer(880, 880, 1.1, -1, sit=True, arm=[(30, 40), (50, 10)])
    # the Dutch landlady with a tray
    b += woman(1260, 860, 1.12, -1, dress="#6a7a98", hair="#c8c0b0", style="bun", wide=1.7, arm=[(26, 50), (52, 40)], collar="#fff")
    b += g(ell(0, 0, 54, 8, "#c9ced6") + "".join(path(f"M{dx-8} 0 L{dx-9} -26 L{dx+9} -26 L{dx+8} 0 Z", "#f4e8a0") for dx in (-22, 4, 28)), 1170, 760)
    # the two coachmen, a little sheepish, with their glasses of wine at the left
    b += tint(man(230, 880, 1.0, 1, coat="#7a5a3a", trousers="#4a4036", hair="#14100c", wide=.95, arm=[(20, 50), (46, 40)]), "#6a4a34", "#573a28")
    b += hottentot(350, 880, .96, 1, arm=[(20, 50), (46, 40)])
    b += glow(260, 560, 130, "#fff2c0", .25)
    return b


# ================================================================ 1405
def b14_boy_falls_out():
    b = sky_day("#8ab4d8", "#f6ecd0", 480)
    b += hill(300, "#7a8aa0", 5, 20) + b14_table_mtn(1300, 380, .9, "#8a9ab0")
    b += rect(0, 440, W, 460, "#d0b98a") + hill(450, "#c4a870", 3, 18)
    b += tufts(5, 460, 880, 70, "#8a9a4c")
    # the sea shining at the left under the dunes
    b += path("M0 440 L420 440 Q260 520 0 540 Z", "#4a9ac0")
    # the Simonstown road with the tracks of wheels
    b += path("M-40 760 Q500 700 1100 740 Q1400 756 1640 740 L1640 840 Q1300 850 1000 830 Q500 800 -40 860 Z", "#e2cfa4")
    # the coach with the cover up and holes in the cover
    b += b14_cart_horses(1130, 790, 1.15, 1)
    people = b14_vandyk_sit(150, -6, 1.0, 1, arm=[(30, 40), (70, 10)]) + goncharov(-6, -8, 1.0, 1, kind="blue", sit=True, arm=[(30, 40), (70, 60)], tilt=-5) + b14_naturalist(-100, -8, 1.0, 1, sit=True, arm=[(26, 40), (70, 20)])
    b += b14_coach(740, 820, 1.2, 1, people=people, holes=True)
    # the little boy tumbling out of the cover head-first: dark skin, small figure, rotated
    boy = tint(man(0, 0, 1.0, 1, coat="#c8483a", trousers="#4a4036", hair="#14100c", style="short", wide=.9, tall=.8, arm=[(20, 70), (50, 30)], arm2=[(10, 60), (40, 10)]), "#a8704a", "#8a5a3c")
    b += f'<g transform="rotate(130 360 600)">{g(boy, 360, 600, .62)}</g>'
    # dust cloud and a startled puff where he lands
    b += "".join(ell(300 + i * 40, 810 - (i % 3) * 10, 50, 22, "#e8dcc0", op(.5)) for i in range(5))
    b += "".join(line(430 + i * 20, 540 - (i % 2) * 20, 420 + i * 28, 500 - (i % 2) * 20, "#fff", 4, op(.5)) for i in range(4))
    return b


# ================================================================ 1406
def b14_shutters_mist():
    b = b14_room("#c8b894", "#b4a07a", "#5a3a22", 640)
    # a big window opened: grey mist and rain, flung wooden shutters
    b += rect(560, 80, 520, 460, "#2a1a14", 6) + vgrad(580, 100, 480, 420, "#9aa0a8", "#c8ccd0", "#d8dadc")
    r = R(5)
    for _ in range(90):
        a, c = r.uniform(590, 1050), r.uniform(110, 500)
        b += line(a, c, a - 12, c + r.uniform(20, 44), "#fff", 2, op(f"{r.uniform(.3, .8):.2f}"))
    b += ell(760, 470, 160, 26, "#8a9a90", op(.5)) + ell(950, 430, 120, 20, "#8a9a90", op(.4))   # the ghost of the garden
    b += rect(560, 300, 520, 8, "#2a1a14") + rect(816, 100, 10, 420, "#2a1a14")
    b += path("M540 90 L430 120 L430 560 L540 540 Z", "#6a4a2c") + path("M1100 90 L1210 120 L1210 560 L1100 540 Z", "#6a4a2c")
    b += rect(520, 540, 580, 22, "#3a2a1c")
    # the sill is wet and a spray of drops flies in
    b += "".join(circ(600 + (i * 53) % 480, 548 + (i % 3) * 8, 3, "#cfd8e4", op(.8)) for i in range(14))
    # a small table with tea tray and a book
    b += table(250, 640, 280, 160, "#efe8d6") + cup(190, 636) + cup(250, 640) + g(rect(-24, -40, 48, 40, "#f4f0e6") + rect(-20, -66, 40, 28, "#c8a050"), 330, 638)
    # a rack of coats on the wall, a bed edge
    b += rect(1260, 160, 300, 400, "#8a6a44", 6) + rect(1272, 172, 276, 376, "#bfb090")
    b += g(rect(-24, 0, 48, 200, "#e8e2d0") + path("M-24 0 L24 0 L0 -40 Z", "#c8c0a0"), 1410, 300) if False else ""
    # Goncharov flinging the shutters wide with a flourish; Father Avvakum next to him peering out
    b += goncharov(1160, 810, 1.28, -1, kind="blue", arm=[(-40, 20), (-96, -20)], arm2=[(-10, 70), (-70, 30)])
    b += avvakum(400, 800, 1.3, 1, arm=[(18, 50), (44, 20)], arm2=[(-4, 58), (6, 100)])
    b += rect(0, 0, W, H, "#9aa0a8", 0, op(.06))
    return b


# ================================================================ 1408
def b14_dinner_table():
    b = b14_room("#d8c8a4", "#c4b088", "#6a4a2c", 600)
    # a big window with a rainy dusk, a hanging lamp
    b += window(1280, 150, 200, 310, ("#8a909a", "#b4b8c0"), rain=True, seed=4, curtain="#7a2a34", garden=False)
    b += window(110, 150, 200, 310, ("#8a909a", "#b4b8c0"), rain=True, seed=7, curtain="#7a2a34", garden=False)
    b += glow(800, 140, 420, "#ffd88a", .5) + line(800, 0, 800, 110, "#2a1a14", 5) + path("M740 160 L860 160 L830 110 L770 110 Z", "#d8a04a") + rect(780, 156, 40, 6, "#ffe9a0")
    # the table across the room; the seated people behind it
    ppl = ""
    ppl += g(b14_colonel(0, 0, 1.0, 1, sit=True, arm=[(20, 60), (60, 70)], arm2=[(-4, 60), (20, 100)]), 200, 700)
    ppl += g(b14_colonel_wife(0, 0, 1.0, -1, sit=True, arm=[(14, 60), (40, 80)]), 480, 700)
    ppl += g(b14_nabob(0, 0, 1.0, 1, sit=True, arm=[(30, 60), (70, 80)]), 640, 700)
    ppl += g(goncharov(0, 0, 1.0, -1, kind="blue", sit=True, arm=[(30, 60), (70, 76)]), 920, 700)
    ppl += g(avvakum(0, 0, 1.0, 1, sit=True, arm=[(20, 30), (50, 0)]), 1070, 700)
    ppl += g(b14_fat_lady(0, 0, 1.0, -1, sit=True, arm=[(20, 60), (50, 70)]), 1360, 700)
    ppl += g(officer(0, 0, 1.0, 1, sit=True, coat="#2a2a40", arm=[(22, 60), (60, 70)]), 1480, 720)
    b += ppl
    b += rect(60, 650, 1500, 30, "#f1ece0") + path("M40 640 L1560 640 L1590 740 L10 740 Z", "#f6f1e4") + rect(10, 740, 1580, 70, "#e8e2d0") + rect(10, 744, 1580, 10, "#000", 0, op(.1)) + rect(0, 810, W, 90, "#3a2418") + "".join(line(100 + i * 160, 740, 100 + i * 160, 808, "#c8c0a8", 3, op(.7)) for i in range(10))
    b += rect(40, 636, 1520, 14, "#fff", 0, op(.8))
    # decanters of port and sherry between the nabob and Goncharov, plates and bread
    b += g(path("M-14 0 L-18 -64 L18 -64 L14 0 Z", "#7a2a3a") + rect(-5, -92, 10, 28, "#7a2a3a"), 770, 650)
    b += g(path("M-14 0 L-18 -64 L18 -64 L14 0 Z", "#d8a040") + rect(-5, -92, 10, 28, "#d8a040"), 830, 650)
    b += "".join(plate(x, 700 + (x % 3) * 8, "#b8602c", .62) for x in (230, 480, 610, 960, 1130, 1380, 1500))
    b += "".join(g(path("M-9 0 L-11 -26 L11 -26 L9 0 Z", "#f8f6ee", e=op(.8)), x, 690) for x in (310, 560, 870, 1040, 1240))
    b += g(ell(0, 0, 66, 12, "#d8c8a0") + ell(0, -12, 50, 18, "#b8802a") + ell(-14, -22, 12, 8, "#d83a3a") + ell(16, -22, 12, 8, "#6a8a3a"), 1220, 692)
    return b


# ================================================================ 1409
def b14_burning_matches():
    b = b14_room("#b8a47e", "#a89268", "#5a3a22", 600)
    # long corridor: doors along the left, a lamp on the wall
    for i, x in enumerate((140, 420)):
        b += rect(x, 150, 160, 450, "#5a3a24", 6) + rect(x + 14, 164, 132, 200, "#6a4a30") + rect(x + 14, 384, 132, 200, "#6a4a30") + circ(x + 138, 400, 8, GOLD)
    b += g(rect(-4, -40, 8, 40, "#4a3a22") + path("M-20 -40 L20 -40 L12 -90 L-12 -90 Z", "#e8d4a0"), 700, 330) + glow(700, 270, 220, "#ffd88a", .45)
    # the open door of Goncharov's room at the right with warm candle light and the washstand with water
    b += rect(1000, 110, 330, 500, "#2a1a14") + rect(1014, 124, 302, 486, "#c8a860") + glow(1160, 400, 300, "#ffe2a0", .4)
    b += rect(1180, 410, 120, 20, "#6a4a30") + rect(1190, 430, 14, 170, "#5a3a24") + rect(1280, 430, 14, 170, "#5a3a24") + ell(1240, 408, 50, 10, "#e8e8f0") + path("M1214 408 q0 -70 26 -70 q26 0 26 70 Z", "#9ec8e0") + ell(1240, 338, 22, 8, "#c0e0f0")
    b += rect(1040, 480, 110, 14, "#6a4a30")
    # Goncharov at the door in a white jacket, pen in hand, wide-eyed
    b += goncharov(1090, 850, 1.28, -1, kind="white", arm=[(-30, 40), (-70, 60)], arm2=[(-6, 70), (-30, 40)], tilt=-3)
    b += g(line(0, 0, 40, -30, "#3a2a1c", 5) + path("M40 -30 L52 -40 L48 -26 Z", "#c0b080"), 1010, 700, .9)
    # Father Avvakum running out of the dark with a thousand matches in his fists
    b += avvakum(500, 880, 1.3, 1, arm=[(50, 50), (92, 80)], arm2=[(40, 70), (80, 100)], tilt=7)
    r = R(8)
    for _ in range(40):
        x, y = 720 + r.uniform(-10, 110), 540 + r.uniform(-60, 70)
        a = r.uniform(-1, 1)
        b += line(x, y, x + math.cos(a) * 36, y + math.sin(a) * 36, r.choice(["#ffd23a", "#ff8a2a", "#fff2a0"]), 3, op(.9))
    b += glow(740, 580, 120, "#ff9a3a", .6)
    # the smoke rolling along the ceiling and back over his head
    for i in range(10):
        b += ell(620 + i * 70, 460 - i * 20 + (i % 3) * 20, 90 + i * 8, 46 + i * 4, "#8a8a90", op(.28))
    b += ell(500, 250, 200, 90, "#6a6a72", op(.3)) + ell(380, 180, 160, 70, "#7a7a80", op(.25))
    return b


# ================================================================ 1410
def b14_breakfast_yes():
    b = b14_room("#d4c4a0", "#c0ac84", "#6a4a2c", 580)
    b += window(1180, 130, 280, 330, ("#9aa4ae", "#c4c8cc"), rain=False, seed=3, curtain="#7a2a34", garden=True)
    b += rect(80, 120, 260, 180, "#4a3a2c", 4) + rect(94, 134, 232, 152, "#9ab0b0") + path("M94 286 L200 200 L260 250 L326 190 L326 286 Z", "#5a7a58")  # a landscape on the wall
    ppl = ""
    ppl += g(b14_colonel_wife(0, 0, 1.05, 1, sit=True, arm=[(30, 40), (86, 60)]), 380, 690)
    ppl += g(b14_colonel(0, 0, 1.0, -1, sit=True, arm=[(20, 60), (50, 80)]), 640, 690)
    ppl += g(b14_shouter(0, 0, 1.0, -1, sit=True, arm=[(24, 50), (60, 20)]), 1180, 690)
    ppl += g(avvakum(0, 0, 1.0, -1, sit=True, arm=[(22, 60), (60, 90)]), 1000, 690)
    ppl += g(goncharov(0, 0, 1.0, 1, kind="blue", sit=True, arm=[(26, 60), (60, 70)]), 770, 700)
    b += ppl
    b += path("M180 640 L1380 640 L1410 740 L150 740 Z", "#f6f1e4") + rect(150, 740, 1260, 70, "#e8e2d0") + rect(0, 810, W, 90, "#3a2418") + ell(780, 640, 600, 20, "#fff")
    # tea service, tall pot being poured, plates
    b += g(path("M-30 0 C-40 -50 -30 -78 0 -78 C30 -78 40 -50 30 0 Z", "#d8d8e0") + rect(-8, -96, 16, 18, "#d8d8e0") + path("M30 -60 q28 -4 18 -34", "none", "#d8d8e0", 8) + path("M-30 -50 q-24 -4 -30 -32", "none", "#d8d8e0", 8), 520, 640, 1.1)
    b += path("M450 574 q-8 20 -16 60", "none", "#c08a4a", 4, op(.8))
    b += cup(430, 650, 1.0) + cup(740, 650, 1.0) + cup(1100, 650, 1.0)
    # the single big dish of scrambled eggs is hauled to Avvakum's plate
    b += g(ell(0, 0, 100, 18, "#d8d8e0") + ell(0, -10, 84, 24, "#f2d86a") + ell(-20, -22, 30, 12, "#fff0a0") + ell(26, -20, 26, 10, "#e8c040"), 930, 654)
    b += plate(1030, 700, "#d8a040", .8) + plate(640, 704, "#d8a040", .8)
    b += g(path("M-30 0 L-24 -28 L24 -28 L30 0 Z", "#c88a3a") + ell(0, -28, 24, 6, "#e8b060"), 840, 640)
    return b


# ================================================================ 1412
def b14_farewell_porch():
    b = sky_day("#a8c4e0", "#f6dca8", 480) + sun(1260, 200, 58, "#fff0c0") + glow(1260, 200, 500, "#ffd890", .3)
    b += hill(330, "#7a8aa0", 4, 20)
    b += table_mountain_back() if False else b14_table_mtn(1180, 420, .8, "#9a9aa8")
    # the white wall and porch with grapevine on posts, golden evening light
    b += path("M520 170 L640 60 L1660 60 L1660 170 Z", "#b89a5a") + rect(560, 160, 1100, 520, "#f6ecd2") + rect(560, 160, 1100, 520, "#ffd890", 0, op(.12))
    b += rect(700, 300, 160, 240, "#3a2a22") + rect(714, 314, 132, 226, "#8a6a3a")
    b += rect(1200, 270, 140, 200, "#3f6a4a") + rect(1214, 284, 112, 172, "#4a5060")
    b += rect(560, 670, 1100, 40, "#b8a888") + rect(600, 710, 800, 30, "#a89878") + rect(640, 740, 760, 30, "#988868")
    for x in (600, 900, 1180):
        b += rect(x, 280, 22, 390, "#5a3a24")
    b += path("M580 290 L1260 290", "none", "#5a3a24", 18)
    r = R(3)
    for _ in range(46):
        b += ell(r.uniform(570, 1260), r.uniform(290, 380), r.uniform(26, 44), r.uniform(18, 30), r.choice(["#4a7a3a", "#5a8a42", "#3a6a30"]))
    b += "".join(circ(r.uniform(600, 1240), r.uniform(330, 400), 8, "#5a2a6a") for _ in range(16))
    b += rect(0, 770, W, 130, "#b89a72") + tufts(3, 780, 890, 30, "#8a7a52")
    # the hosts see the travellers off: Mrs Welch, Caroline, Richard, Alice, the Malay cook and the pockmarked servant
    b += b14_mrs_welch(660, 700, 1.15, -1, arm=[(14, 50), (30, 20)])
    b += b14_caroline(820, 710, 1.15, -1, arm=[(18, 40), (60, 10)])
    b += b14_richard(990, 720, 1.12, -1)
    b += b14_alice(1130, 730, 1.12, -1, arm=[(26, 40), (66, 20)])
    b += b14_malay_cook(1330, 760, 1.1, -1)
    b += man(1460, 780, 1.1, -1, coat="#6a6458", trousers="#3a3630", hair="#6a4c34", wide=1.0)
    # the coach and the travellers on the left, the farewell handshake
    b += b14_coach(210, 880, .95, 1, people=b14_naturalist(40, -8, 1.0, 1, sit=True) + vandyk(160, -6, 1.0, 1, sit=True) if False else b14_naturalist(50, -8, 1.0, 1, sit=True))
    b += b14_cart_horses(560, 880, .95, 1) if False else ""
    b += goncharov(440, 830, 1.2, 1, kind="blue", arm=[(30, 30), (74, 8)], arm2=[(-4, 60), (-8, 110)])
    b += hand_wave(520, 626)
    return b


def hand_wave(x, y):
    return ""


# ================================================================ 1413
def b14_overloaded_coach():
    b = sky_day("#8ab4d8", "#f2ead2", 440)
    b += hill(350, "#7a8aa0", 4, 24)
    b += rect(0, 470, W, 430, "#a8a070")
    b += path("M-40 700 L1640 660 L1640 900 L-40 900 Z", "#d8c49c") + "".join(line(-40 + i * 160, 740, 160 + i * 160, 740 + 6, "#b8a47c", 2, op(.5)) for i in range(10))
    # an avenue of old oaks and dappled shade, white garden walls and villa gates
    b += rect(0, 540, W, 130, "#f1ead4") + rect(0, 540, W, 130, "#000", 0, op(.05)) + "".join(rect(x, 540, 18, 150, "#e0d6b8") for x in range(60, W, 200))
    for x, s in ((60, 580), (520, 600), (1000, 560), (1480, 590)):
        b += tree(x, 660, s, trunk="#3a2a1c", leaf=("#2f5a2c", "#3a6a34", "#244a24"), seed=int(x) % 9 + 1)
    b += "".join(ell(200 + i * 250, 790 + (i % 2) * 30, 150, 16, "#2a4a2a", op(.2)) for i in range(7))
    # the coach is jammed full: boxes, a bird cage, a jar with a snake, branches with leaves
    extra = ""
    extra += rect(-170, -158, 90, 60, "#8a6a3a", 4) + rect(-160, -190, 70, 36, "#9a7a48", 4)           # boxes behind
    extra += g(rect(-24, -50, 48, 50, "#d8e8f0", 0, op(.5)) + path("M-18 -30 q14 -26 36 0", "none", "#6a8a3a", 6), 120, -110)  # snake jar
    extra += g(circ(0, -40, 30, "none", 'stroke="#6a5a3a" stroke-width="4"') + line(-30, -40, 30, -40, "#6a5a3a", 3) + line(0, -70, 0, -10, "#6a5a3a", 3) + ell(0, -26, 8, 7, "#f2c040") + line(0, -70, 0, -90, "#6a5a3a", 3), 60, -190)
    extra += "".join(path(f"M-180 -170 Q{-200 + i * 30} {-260 - i * 10} {-150 + i * 40} {-290}", "none", "#4a3a22", 4) + ell(-150 + i * 40, -290, 24, 12, "#4a7a3a") for i in range(4))
    people = goncharov(-6, -6, 1.0, 1, kind="blue", sit=True, arm=[(30, 30), (74, 10)], arm2=[(10, 50), (60, 40)]) + g(rect(-24, -40, 70, 44, "#c8a860", 3), 90, -60)
    b += b14_coach(640, 840, 1.45, 1, people=people + b14_naturalist(-100, -6, 1.0, 1, sit=True, arm=[(26, 40), (66, 30)]) + b14_vandyk_sit(170, -6, 1.0, 1, arm=[(30, 30), (70, 8)]), extra=extra, hood=False)
    b += b14_cart_horses(1250, 870, 1.45, 1, col="#6a3c24")
    return b


# ================================================================ 1414
def b14_tobacco_hut():
    b = sky_day("#8ab4d8", "#f6ecd0", 480) + hill(330, "#7a8aa0", 5, 20) + hill(420, "#6a8a58", 8, 20)
    b += rect(0, 470, W, 430, "#c8b080") + tufts(6, 480, 880, 50, "#8a9a4c")
    b += path("M-40 790 Q500 740 1000 780 L1640 800 L1640 900 L-40 900 Z", "#e0cca0")
    b += tree(1450, 560, 520, trunk="#3a2a1c", leaf=("#2f5a2c", "#3a6a34", "#244a24"), seed=6)
    # the open shed: posts, a thick reed-thatch roof, shelves in the back
    b += path("M300 330 L700 240 L1180 250 L1260 340 L320 360 Z", "#b89a5a") + path("M300 330 L700 240 L1180 250", "none", "#8a7240", 6)
    for x in (340, 700, 1180):
        b += rect(x, 350, 22, 380, "#5a3a24")
    b += rect(340, 380, 860, 340, "#3a2a22", op(.6)) if False else rect(362, 370, 820, 320, "#4a3a2c", 0, op(.35))
    for yy in (460, 560):
        b += rect(362, yy, 820, 14, "#8a6a3a")
    for i in range(7):
        b += g(path("M-18 0 L-22 -42 L22 -42 L18 0 Z", "#a85a3a") + ell(0, -42, 22, 6, "#6a3a22"), 400 + i * 60, 560)
    for i in range(6):
        b += rect(850 + i * 40, 418, 14, 42, "#f4efe0") + circ(857 + i * 40, 414, 4, "#ffd04a") if False else rect(830 + i * 40, 420, 14, 40, "#f4efe0")
    for i in range(5):
        b += rect(380 + i * 70, 504, 56, 56, "#c8a860") + rect(380 + i * 70, 504, 56, 56, "#000", 0, op(.08))
    b += rect(900, 520, 240, 40, "#b8c0c8") + "".join(rect(910 + i * 40, 498, 28, 22, "#e8e2d0") for i in range(5))
    b += rect(362, 650, 820, 26, "#6a4a2c") + rect(362, 676, 820, 10, "#4a3220")    # counter
    # the tall, tidy English shopkeeper holding out the black pressed tobacco plank
    b += englishman(560, 730, 1.15, 1, hat=False, coat="#6a5a48", trousers="#4a4036", hair="#7a6048", beard=None, wide=1.0, tall=1.12, arm=[(40, 40), (90, 30)], arm2=[(0, 60), (-6, 108)])
    b += rect(670, 654, 62, 12, "#1a1412") + rect(670, 650, 62, 6, "#2a2018")
    # Goncharov in a blue coat puffing a miserable cigar, grimacing; Vandyk waits by the coach
    b += goncharov(880, 860, 1.22, -1, kind="blue", arm=[(30, 40), (66, 10)], arm2=[(0, 60), (10, 100)])
    b += line(836, 640, 870, 628, "#6a4a2a", 8) + path("M842 626 q-6 -30 8 -52 q-8 -24 8 -44", "none", "#d8d8dc", 8, op(.5))
    b += b14_cart_horses(1230, 800, 1.0, -1) + vandyk(1060, 840, 1.0, -1, arm=[(20, 50), (36, 80)])
    b += b14_coach(1560, 900, .8, -1, hood=True) if False else ""
    return b


# ================================================================ 1415
def b14_seyolo_yard():
    b = sky_day("#6aa4dc", "#c8dcec", 300)
    # a white building and a high stone wall round a small sandy yard, strong sun
    b += rect(0, 280, W, 300, "#e8e0cc") + rect(0, 280, W, 300, "#fff", 0, op(.1))
    b += "".join(rect(i * 120, 430 + (i % 2) * 60, 112, 52, "#d8cdb0", 0, op(.6)) for i in range(14))
    b += rect(0, 250, W, 40, "#b8aa88") + path("M-20 250 L1620 250 L1620 270 L-20 270 Z", "#8a7a5c")
    b += rect(980, 120, 560, 160, "#f4ecd8") + path("M960 124 L1260 40 L1560 124 Z", "#b0603a") + rect(1180, 168, 70, 112, "#3a2a22") + rect(1050, 170, 56, 60, "#4a5060") + rect(1390, 170, 56, 60, "#4a5060")
    # the yellow sand, a shed with beds in the left corner
    b += rect(0, 570, W, 330, "#e6c878") + tufts(5, 600, 880, 18, "#b8984a") + "".join(ell(200 + i * 180, 640 + (i % 4) * 70, 60, 6, "#c8a458", op(.6)) for i in range(9))
    b += path("M0 330 L330 330 L360 570 L0 570 Z", "#6a4a2c", e=op(.0)) + rect(0, 300, 340, 270, "#4a3a2c") + path("M-10 300 L350 300 L330 250 L-10 250 Z", "#7a5a38")
    b += rect(30, 470, 130, 60, "#f0ece0") + rect(180, 470, 130, 60, "#c8b8a0")
    # the gate with the iron grille at the right front where the English gentlemen and a sentry stand
    b += rect(1370, 330, 12, 250, "#2a2a30") + "".join(rect(1380 + i * 40, 330, 8, 250, "#2a2a30") for i in range(5)) + rect(1370, 320, 240, 12, "#2a2a30") + rect(1370, 570, 240, 10, "#2a2a30")
    b += man(1500, 700, 1.0, -1, coat="#b83a2a", trousers="#e8e4dc", hair="#3a2a1c", wide=.95, arm=[(20, 60), (22, 100)]) + line(1540, 360, 1546, 700, "#3a2a1c", 5)
    b += englishman(1250, 640, .95, -1, hat=False, hair="#b8a888", beard=None, coat="#3a3a48", arm=[(20, 60), (30, 100)]) + englishman(1110, 650, .95, -1, hat=False, hair="#6a5848", beard=None, coat="#4a4a50")
    # two mattresses on the sand in the sun, apart
    b += ell(480, 720, 220, 46, "#2a1a10", op(.18)) + ell(480, 712, 210, 40, "#f2ece0") + ell(480, 706, 190, 30, "#e6dcc6")
    b += ell(980, 700, 200, 40, "#2a1a10", op(.18)) + ell(980, 692, 190, 36, "#e8d8b0") + ell(980, 688, 172, 26, "#d8c8a0")
    # Seyolo: tall, athletic, dark brown, bare chest, open jacket, blue trousers, bare feet; he sits up and offers a hand
    seyolo = tint(man(0, 0, 1.0, 1, coat="#3a4a6a", trousers="#2a3a6a", hair="#14100c", style="short", wide=1.2, tall=1.1, shirt="#6a4a34", sit=True, arm=[(40, 40), (90, 20)], arm2=[(0, 60), (20, 100)]), "#6a4a34", "#573a28")
    b += g(seyolo, 440, 720, 1.15, -1)
    # his wife: lighter, yellow-brown, in a chintz dress, stockings, a headscarf, laughing at the portrait
    wife = tint(woman(0, 0, 1.0, 1, dress="#c46a5a", hair="#e8c860", style="scarf", sit=True, wide=1.0, arm=[(30, 30), (66, 4)], arm2=[(10, 56), (24, 84)]), "#b88a5a", "#9a7048")
    b += g(wife, 990, 710, 1.15, -1)
    b += g(rect(0, 0, 40, 54, "#f0ece0", 2) + rect(5, 5, 30, 44, "#6a6a70"), 930, 580, 1.0, 1, e='transform="rotate(-10)"') if False else ""
    b += g(rect(-16, -22, 36, 48, "#f4f0e4", 2) + rect(-11, -17, 26, 38, "#5a5a62") + ell(2, -4, 8, 11, "#a88a6a"), 910, 590)
    # the visitors: Goncharov and the naturalist with the packet of tobacco on the sand
    b += goncharov(110, 880, 1.22, 1, kind="blue", arm=[(30, 40), (70, 34)], arm2=[(0, 60), (10, 100)])
    b += b14_naturalist(280, 880, 1.2, 1, arm=[(24, 50), (60, 60)])
    b += g(rect(-26, -8, 52, 16, "#1a1412") + rect(-26, -10, 52, 5, "#2a2018"), 1370, 842) if False else g(rect(-26, -8, 52, 16, "#1a1412"), 640, 790)
    b += glow(1000, 180, 380, "#fff6d0", .2)
    return b


# ================================================================ 1417
def b14_night_boat():
    b = sky_night(520, 6, 90) + moon(1240, 150, 54) + glow(1240, 150, 480, "#dfe8ff", .22)
    b += cloud(420, 190, 1.3, "#6a78a0", .35) + cloud(900, 120, .9, "#7a88b0", .3)
    # the dark hills of the bay, half in moonlight, half in shadow
    b += path("M0 520 L0 400 Q160 340 320 420 Q500 330 700 440 L700 520 Z", "#1a2236") + path("M1100 520 L1100 420 Q1300 360 1600 410 L1600 520 Z", "#23304a")
    # the water
    b += vgrad(0, 500, W, 400, "#1a2a50", "#0c1630")
    b += path("M1130 520 L1350 520 L1500 900 L1040 900 Z", "#c8d8f0", e=op(.18))
    r = R(8)
    for _ in range(40):
        x, y = r.uniform(1040, 1500), r.uniform(530, 890)
        b += path(f"M{x:.0f} {y:.0f} q18 -6 36 0", "none", "#e8f0ff", 3, op(.4))
    # the schooner Vostok at anchor, small steam from her funnel, lit by the moon
    b += g(path("M-120 0 L-100 22 L140 22 L170 -4 Z", "#14161c") + rect(-60, -240, 5, 240, "#3a2a1c") + rect(60, -210, 5, 210, "#3a2a1c") + path("M-54 -230 L-4 -230 L-14 -50 L-54 -50 Z", "#c8c8c0") + path("M66 -200 L118 -200 L112 -50 L66 -50 Z", "#c8c8c0") + rect(10, -80, 24, 70, "#2a2a30") + path("M22 -80 q-20 -50 20 -80 q-4 -30 36 -50", "none", "#9aa8c0", 12, op(.5)) + rect(-100, -4, 30, 10, "#ffd978") if False else
              path("M-120 0 L-100 22 L140 22 L170 -4 Z", "#14161c") + rect(-60, -240, 5, 240, "#3a2a1c") + rect(60, -210, 5, 210, "#3a2a1c") + path("M-54 -230 L-4 -230 L-14 -50 L-54 -50 Z", "#c8c8c0") + path("M66 -200 L118 -200 L112 -50 L66 -50 Z", "#c8c8c0") + rect(10, -80, 24, 70, "#2a2a30") + path("M22 -80 q-20 -50 20 -80 q-4 -30 36 -50", "none", "#9aa8c0", 12, op(.5)) + rect(-100, -6, 18, 12, "#ffd978"), 450, 585, .8)
    b += ell(450, 600, 160, 8, "#6a88c0", op(.3))
    # the rowing boat in the foreground, glowing wake
    for k, (xx, yy, rr) in enumerate(((560, 790, 60), (900, 800, 74), (1130, 770, 90))):
        pass
    for dx in (0, 1):
        pass
    b += ell(880, 830, 330, 46, "#6af0d8", op(.14)) + ell(880, 830, 250, 26, "#aaf8ec", op(.16))
    for ox, ang in ((705, -18), (1060, 18)):
        b += ell(ox + (-30 if ang < 0 else 20), 888, 74, 14, "#88f4e0", op(.5)) + "".join(circ(ox + (-80 + i * 22), 880 + (i % 3) * 7, 5, "#d8fff4", op(.8)) for i in range(7))
    ppl = ""
    ppl += unkovsky(40, -18, 1.0, -1, sit=True, arm=[(30, 40), (60, 30)])
    ppl += posyet(-100, -18, 1.0, -1, sit=True, arm=[(20, 50), (40, 70)])
    ppl += goncharov(-210, -18, 1.0, 1, kind="grey", sit=True, arm=[(20, 50), (50, 70)])
    ppl += sailor(170, -18, 1.0, -1, sit=True, arm=[(30, 20), (70, 50)])
    ppl += sailor(-310, -18, 1.0, 1, sit=True, arm=[(30, 20), (70, 50)])
    b += b14_boat(880, 800, 1.0, 1, ppl, hull="#8a7a5a", band="#2a3a5a")
    b += "".join(circ(r.uniform(80, 1500), r.uniform(560, 890), r.uniform(2, 4), "#88f4e0", op(f"{r.uniform(.2, .7):.2f}")) for _ in range(60))
    return b


# ---------------------------------------------------------------- the no-people pictures (Haiku module)
b14_window_without_glass = _h("b14_window_without_glass")
b14_breakers = _h("b14_breakers")
b14_mountain_unveiled = _h("b14_mountain_unveiled")
b14_farm_on_fire = _h("b14_farm_on_fire")
b14_pallada_sails = _h("b14_pallada_sails")

SCENES_14 = [
    ("IV", 263, "1401_return_to_welchs_hotel", b14_return_hotel),
    ("IV", 266, "1402_window_without_glass", b14_window_without_glass),
    ("IV", 268, "1403_lion_head_road_aloes", b14_lion_head_road),
    ("IV", 269, "1404_rotunda_tavern_garden", b14_rotunda_tavern),
    ("IV", 272, "1405_vandyk_boy_falls_out", b14_boy_falls_out),
    ("IV", 275, "1406_avvakum_shutters_mist", b14_shutters_mist),
    ("IV", 277, "1407_breakers_at_green_point", b14_breakers),
    ("IV", 278, "1408_dinner_colonel_and_nabob", b14_dinner_table),
    ("IV", 279, "1409_avvakum_burning_matches", b14_burning_matches),
    ("IV", 280, "1410_breakfast_yes_yes", b14_breakfast_yes),
    ("IV", 282, "1411_table_mountain_unveiled", b14_mountain_unveiled),
    ("IV", 284, "1412_farewell_on_the_porch", b14_farewell_porch),
    ("IV", 287, "1413_overloaded_coach_oak_avenue", b14_overloaded_coach),
    ("IV", 290, "1414_tobacco_hut_on_the_road", b14_tobacco_hut),
    ("IV", 291, "1415_seyolo_in_the_yard", b14_seyolo_yard),
    ("IV", 294, "1416_border_farm_on_fire", b14_farm_on_fire),
    ("IV", 297, "1417_boat_in_the_phosphorescence", b14_night_boat),
    ("IV", 300, "1418_pallada_puts_to_sea", b14_pallada_sails),
]

PART_ART_14 = {}

FIGURES_14 = [
    {"part": "IV", "after": 271, "art": "1404_rotunda_tavern_garden", "caption": "The rotunda tavern in the forest above the sea", "caption_ru": "Трактир-ротонда в лесу над морем"},
    {"part": "IV", "after": 281, "art": "1409_avvakum_burning_matches", "caption": "Father Avvakum and the thousand burning matches", "caption_ru": "Отец Аввакум и тысяча горящих спичек"},
    {"part": "IV", "after": 293, "art": "1415_seyolo_in_the_yard", "caption": "Seyolo and his wife look at the photograph", "caption_ru": "Сейоло с женой разглядывают портрет"},
]
