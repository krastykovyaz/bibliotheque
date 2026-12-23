#!/usr/bin/env python3
"""The Frigate Pallada, block 4 (chapter II: the Atlantic, the Biscay storm). People scenes here; no-people scenes (Haiku) in art_4h.py."""
from fp_common import *
HT = 900

try:
    import art_4h as H
except ImportError:
    H = None


# ------------------------------------------------------------------ helpers (prefix b4_)
def b4_tilt(body, deg, sc=1.16, cx=800, cy=450):
    return f'<g transform="translate({cx} {cy}) rotate({deg}) scale({sc}) translate({-cx} {-cy})">{body}</g>'


def b4_hand(x, y, s, flip, dx, dy, tall=1.0, k=1.0):
    return x + flip * dx * s * k, y + (-262 * tall + dy) * s * k


def b4_glass(x, y, s=1.0):
    return g(path("M-10 -30 L10 -30 L7 -4 L-7 -4 Z", "#f4f0e8", e=op(.85)) + path("M-8 -18 L8 -18 L7 -4 L-7 -4 Z", "#b0323a") + line(0, -4, 0, 8, "#f4f0e8", 3) + line(-8, 8, 8, 8, "#f4f0e8", 3), x, y, s)


def b4_grey_sky(h=560, a="#8a96a3", b="#c9d0d6"):
    return vgrad(0, 0, W, h, a, b)


def b4_porthole(x, y, r=90, wave=True):
    cid = f"ph{int(x)}{int(y)}"
    b = circ(x, y, r + 14, "#6a4a24") + f'<defs><clipPath id="{cid}"><circle cx="{x}" cy="{y}" r="{r}"/></clipPath></defs>'
    inner = rect(x - r, y - r, 2 * r, 2 * r, "#a9b4bd") + rect(x - r, y, 2 * r, r, "#4d6e86")
    inner += path(f"M{x-r} {y+30} q{r/2} -40 {r} 0 t{r} 0 L{x+r} {y+r} L{x-r} {y+r} Z", "#6d93a8", e=op(.8))
    if wave:
        inner += path(f"M{x-r} {y+10} q{r*.5} -60 {r} -12 t{r} 10 L{x+r} {y+r} L{x-r} {y+r} Z", "#3f6a80", e=op(.6))
    b += f'<g clip-path="url(#{cid})">{inner}</g>'
    return b + circ(x, y, r, "none", 'stroke="#c79a4a" stroke-width="9"') + circ(x, y, r + 14, "none", 'stroke="#3a2812" stroke-width="5"')


def b4_hanging_lamp(x, y, s=1.0):
    return g(line(0, -400, 0, -50, "#2e2418", 3) + glow(0, 0, 260, "#ffcf70", .5) + path("M-22 -50 L22 -50 L34 0 L-34 0 Z", "#c8a04a") + rect(-18, -2, 36, 30, "#ffe29a", 6), x, y, s)


def b4_wardroom(window=True):
    b = cabin("#7a5a38", "#3e2a1a", window_sea=False)
    if window:
        b += b4_porthole(1180, 250, 100) + b4_porthole(420, 250, 100)
    b += rect(0, 30, W, 14, "#4a3320")
    return b


def b4_wardroom_table(cx=800, top=610, w=980):
    return rect(cx - w / 2, top, w, 18, "#e9e2d0") + path(f"M{cx-w/2} {top+18} L{cx+w/2} {top+18} L{cx+w/2-26} {top+150} L{cx-w/2+26} {top+150} Z", "#d9d0b8") + \
        rect(cx - w / 2, top + 10, w, 6, "#00000030")


def b4_rails(top, w, cx=800):
    return rect(cx - w / 2, top - 8, w, 8, "#5a3a1c") + "".join(rect(cx - w / 2 + i * w / 8, top - 12, 8, 14, "#5a3a1c") for i in range(9))


def b4_captain_room():
    """Unkovsky's cabin: walnut wardrobe at the left, round sofa between it and the piano, desk, divan (no people)."""
    b = cabin("#8a6a44", "#4a3220", window_sea=False)
    b += b4_porthole(1330, 260, 95)
    b += rect(40, 60, 250, 620, "#5a381e", 6) + rect(60, 80, 100, 580, "#6a4426", 4) + rect(170, 80, 100, 580, "#6a4426", 4) + circ(158, 380, 7, GOLD) + circ(172, 380, 7, GOLD)
    b += rect(30, 50, 270, 22, "#4a2e18", 4)
    b += piano(760, 664, .95)
    b += rect(930, 430, 330, 18, "#4a2e18") + rect(950, 448, 14, 190, "#3a2412") + rect(1226, 448, 14, 190, "#3a2412") + rect(960, 410, 90, 20, "#e8e0cc") + rect(1080, 418, 40, 12, "#5a7a9a")
    b += rect(1010, 380, 18, 40, "#3a2a1a") + circ(1019, 372, 9, "#e8e0cc")
    # round sofa between wardrobe and piano
    b += path("M290 560 C290 420 480 400 620 470 L620 640 L290 640 Z", "#7a2a30") + path("M290 560 C300 470 450 440 600 490", "none", "#a04a50", 8)
    b += rect(280, 600, 350, 60, "#5e1f26", 8)
    return b


def b4_captain_light():
    return b4_hanging_lamp(980, 150, .8)


# ------------------------------------------------------------------ 402: the pilot says goodbye
def pilot_farewell():
    b = b4_grey_sky(470, "#8d98a4", "#d4d9dc") + cloud(300, 120, 1.3, "#e6e8ea", .7) + cloud(1200, 90, 1.5, "#dfe2e5", .7) + cloud(820, 220, 1.0, "#e8eaec", .6)
    b += sea(430, "#4f7c92", "#274a62", seed=11, waves=44)
    # fishing boat alongside, beyond the rail (left)
    b += g(path("M-120 0 L-96 40 L110 40 L150 -8 Z", "#4a3220") + rect(-96, 8, 206, 6, "#b8453a") + rect(-4, -190, 6, 190, "#3a2a1c") + path("M2 -184 L98 -20 L2 -20 Z", "#b9714a") + path("M-4 -170 L-66 -20 L-4 -20 Z", "#d6c3a0"), 300, 540, 1.1)
    b += b4_deck_foreground()
    # capstan
    b += rect(1040, 520, 90, 190, "#6a4a2a", 10) + ell(1085, 520, 52, 14, "#8a6a42") + ell(1085, 712, 56, 12, "#3a2814") + "".join(rect(1030 + i * 40, 508, 26, 8, "#4a3220", 2) for i in range(3))
    b += englishman(640, 840, 1.5, 1, coat="#2f4f82", arm=[(30, 60), (88, 112)], hair="#7a6a50")
    gx, gy = 860, 840
    b += goncharov(gx, gy, 1.5, -1, arm=[(30, 62), (86, 112)], arm2=[(-8, 62), (4, 112)])
    # the letter
    b += rect(714, 590, 34, 22, "#f6f1e4", 2, 'transform="rotate(-12 730 600)"')
    # sailors in the background
    for sx, f in ((1280, -1), (1400, -1), (1190, -1)):
        b += sailor(sx, 700, .75, f, arm=[(24, 62), (30, 112)])
    return b


def b4_deck_foreground(rail_y=560):
    b = rect(0, rail_y, W, HT - rail_y, "#9a7448") + vgrad(0, rail_y, W, HT - rail_y, "#a68050", "#6a4a2a")
    for i in range(-6, 24):
        b += line(800 + (i - 8) * 28, rail_y, 800 + (i - 8) * 150, HT, "#5a3c20", 3, op(.5))
    for k in range(6):
        yy = rail_y + 40 + k * k * 12
        b += line(0, yy, W, yy, "#5a3c20", 2, op(.3))
    b += rect(0, rail_y - 30, W, 16, "#4a3320") + "".join(rect(x, rail_y - 30, 10, 60, "#4a3320") for x in range(30, W, 120)) + rect(0, rail_y - 30, W, 5, "#6a4a2c")
    return b


# ------------------------------------------------------------------ 404: congratulations on the ocean
def toast_to_ocean():
    b = b4_wardroom()
    b += b4_hanging_lamp(800, 190, 1.0)
    px, py = 800, 720
    s = 1.3
    # people behind the table
    b += officer(250, py, s, 1, arm=[(26, 60), (50, 108)]) + baron(430, py, s, 1, arm=[(18, 62), (28, 114)])
    dx = 900
    b += ded(dx, py, s, -1, arm=[(40, 22), (74, -22)]) + goncharov(1220, py, s, -1, arm=[(36, 40), (62, 4)])
    b += unkovsky(1450, py, s * .95, -1, arm=[(18, 62), (24, 114)])
    b += b4_wardroom_table(800, 640, 1200)
    b += b4_rails(640, 1200)
    # glasses at the raised hands
    hx, hy = b4_hand(dx, py, s * .97, -1, 74, -22)
    b += b4_glass(hx - 4, hy + 4, 1.4)
    hx2, hy2 = b4_hand(1220, py, s, -1, 62, 4)
    b += b4_glass(hx2 - 4, hy2 + 4, 1.4)
    b += rect(560, 618, 120, 22, "#d8d0b8", 6) + rect(1060, 600, 20, 40, "#3e6a3a", 4) + plate(480, 640, "#b8602c", .9) + cup(1300, 632, 1.0)
    return b_wash(b)


def b_wash(b):
    return b


# ------------------------------------------------------------------ 408: the captain's cabin
def captains_cabin_sofa():
    b = b4_captain_room() + b4_captain_light()
    b += goncharov(480, 640, 1.65, 1, sit=True, seat=None, arm=[(30, 60), (70, 100)], arm2=[(-30, 50), (-50, 90)], tilt=-4)
    b += rect(250, 590, 120, 120, "#5e1f26", 4, 'opacity="0"')
    # cushion behind him
    b += rect(318, 470, 60, 90, "#8a3a40", 14)
    # a book sliding off the table
    b += path("M1150 426 l60 -14 l6 24 l-60 14 Z", "#2e4a6a") + path("M1180 410 l50 22", "none", "#e8e0cc", 4)
    return b4_tilt(b, 3.5)


# ------------------------------------------------------------------ 409: the captain dances in
def captain_dances_in():
    b = b4_captain_room() + b4_captain_light()
    b += rect(1400, 120, 160, 520, "#d6dde2") + rect(1396, 116, 8, 528, "#4a2e18")
    b += goncharov(470, 640, 1.65, 1, sit=True, arm=[(24, 60), (46, 104)], arm2=[(-30, 50), (-46, 92)], tilt=3)
    b += unkovsky(1010, 840, 1.6, -1, arm=[(50, 24), (96, -30)], arm2=[(-60, 30), (-100, -6)], tilt=-6)
    b += path("M880 840 q-40 12 -80 0", "none", "#00000030", 10)
    # motion marks
    b += path("M1180 640 q40 -20 80 0", "none", "#f0ead8", 4, op(.4)) + path("M1210 600 q30 -16 60 0", "none", "#f0ead8", 4, op(.3))
    return b4_tilt(b, -4)


# ------------------------------------------------------------------ 410: Faddeev with fresh linen
def faddeev_with_linen():
    b = b4_captain_room()
    b += rect(0, 0, W, HT, "#a9b4bd", 0, op(.12))
    b += goncharov(470, 640, 1.65, 1, sit=True, arm=[(20, 60), (10, 106)], arm2=[(-26, 50), (-40, 90)], tilt=2)
    fx, fy = 1030, 800
    b += faddeev(fx, fy, 1.6, -1, arm=[(44, 60), (80, 40)], arm2=[(-8, 62), (4, 112)], tilt=-3)
    # pile of linen on his raised arm
    lx, ly = b4_hand(fx, fy, 1.6 * .96, -1, 80, 40, 1.0)
    b += rect(lx - 50, ly - 38, 100, 40, "#f6f2ea", 8) + rect(lx - 44, ly - 62, 88, 30, "#ffffff", 8) + line(lx - 40, ly - 48, lx + 40, ly - 48, "#d8d2c4", 3)
    return b4_tilt(b, 3)


# ------------------------------------------------------------------ 411: dinner on the sofa
def dinner_on_sofa():
    b = b4_captain_room() + b4_captain_light()
    b += rect(1360, 200, 170, 240, "#4a3220", 4)  # door bowing
    gx, gy = 480, 640
    b += goncharov(gx, gy, 1.65, 1, sit=True, arm=[(30, 80), (80, 70)], arm2=[(-10, 70), (40, 80)], tilt=3)
    # plate on his knees
    b += plate(570, 560, "#b8602c", 1.2) + cup(640, 520, 1.0)
    fx, fy = 1000, 800
    b += faddeev(fx, fy, 1.6, -1, arm=[(36, 56), (70, 70)], arm2=[(-14, 60), (-10, 100)], tilt=-14)
    hx, hy = b4_hand(fx, fy, 1.6 * .96, -1, 70, 70)
    b += g(path("M-44 0 C-40 30 40 30 44 0 Z", "#e8eef2") + ell(0, 0, 44, 8, "#f8f8f4") + ell(0, 0, 36, 5, "#c07a3a") + path("M0 -14 q8 -20 0 -36 M16 -12 q8 -18 0 -30", "none", "#ffffff", 4, op(.5)), hx - 20, hy + 6, 1.1)
    return b4_tilt(b, -5)


# ------------------------------------------------------------------ 412: who invented journeys?
def wardroom_complaint():
    b = b4_wardroom(window=True) + b4_hanging_lamp(800, 190, 1.0)
    py = 740
    s = 1.3
    b += goncharov(470, py, s, 1, arm=[(30, 30), (66, -2)], arm2=[(-20, 60), (-4, 108)], tilt=2) + officer(1050, py, s, -1, arm=[(8, 70), (60, 80)], arm2=[(10, 76), (56, 86)], moust="#5a3c26", tilt=-3)
    b += ded(1300, py, s, -1, arm=[(16, 62), (26, 114)], tilt=2)
    b += b4_wardroom_table(800, 650, 1000)
    b += b4_rails(650, 1000) + cup(640, 646, 1.1) + cup(960, 646, 1.1) + b4_glass(780, 650, 1.4)
    return b4_tilt(b, -3)


# ------------------------------------------------------------------ 413: on the quarterdeck, the emerald wave
def quarterdeck_wave():
    b = b4_grey_sky(430, "#6f7d8a", "#bfc7cc") + cloud(260, 110, 1.5, "#cfd4d8", .8) + cloud(900, 180, 1.8, "#c0c7cc", .7) + cloud(1400, 80, 1.3, "#d4d9dc", .7)
    b += sea(430, "#2f6a66", "#16403f", seed=19, waves=40)
    # huge wave
    b += path("M980 560 C1060 330 1220 200 1420 210 C1500 210 1560 260 1600 330 L1600 640 L980 640 Z", "#1f8a6a") + path("M1010 560 C1100 360 1230 260 1400 250 C1480 252 1540 290 1600 350 L1600 400 C1500 340 1380 330 1270 400 C1160 460 1080 520 1010 580 Z", "#43b58c", e=op(.7))
    b += path("M1300 214 C1360 190 1440 196 1500 230 C1470 236 1430 250 1400 268 C1360 250 1320 238 1300 214 Z", "#eef6f2")
    b += "".join(path(f"M{x} {y} q18 -22 40 -4", "none", "#f4faf8", 4, op(.7)) for x, y in ((1220, 300), (1350, 340), (1460, 310), (1150, 400), (1290, 420)))
    b += b4_deck_foreground(600)
    # cannon with tackle
    b += rect(150, 650, 320, 56, "#26262c", 18) + circ(168, 678, 28, "#1a1a1e") + circ(460, 678, 32, "#26262c") + rect(170, 706, 270, 14, "#4a3220") + circ(220, 735, 34, "#3a2814") + circ(380, 735, 34, "#3a2814")
    py = 800
    b += ded(560, py, 1.45, 1, arm=[(34, 62), (70, 90)], arm2=[(-8, 62), (4, 112)])
    b += goncharov(780, py, 1.45, 1, arm=[(-20, 28), (-48, -30)], arm2=[(30, 80), (84, 150)], tilt=-6)
    # lee rail he holds
    b += rect(840, 640, 300, 12, "#6a4a2c", 4) + rect(850, 640, 8, 70, "#3a2814") + rect(1120, 640, 8, 70, "#3a2814")
    return b4_tilt(b, -4, 1.12)


# ------------------------------------------------------------------ 414: Losev slides across the floor
def losev_slides():
    b = b4_wardroom(window=False) + b4_porthole(1240, 250, 95)
    # sofa on the high side at the right
    b += path("M1060 470 C1150 430 1380 430 1480 470 L1480 640 L1060 640 Z", "#7a2a30") + rect(1050, 610, 440, 50, "#5e1f26", 8)
    # sloped floor lines (down towards the right)
    b += "".join(line(0, 640 + i * 70, W, 660 + i * 70, "#2e1e12", 3, op(.35)) for i in range(4))
    b += b4_hanging_lamp(560, 200, .9)
    # Goncharov on the floor, back against the sofa
    b += goncharov(1220, 890, 1.4, -1, sit=True, arm=[(30, 70), (80, 120)], arm2=[(8, 70), (60, 120)], tilt=4)
    # Losev sliding in from left
    b += officer(560, 860, 1.4, 1, sit=True, arm=[(50, 20), (96, -40)], arm2=[(-40, 20), (-70, -40)], moust="#5a3c26", tilt=-8)
    b += "".join(path(f"M{300+i*26} {640+i*50} l-110 0", "none", "#f0ead8", 5, op(.35)) for i in range(3))
    b += rect(920, 860, 90, 14, "#2e4a6a", 2, 'transform="rotate(8 960 860)"') + circ(380, 860, 22, "#c8b27a")
    return b4_tilt(b, 6, 1.18)


# ------------------------------------------------------------------ 415: Grandad: excellent!
def ded_excellent():
    b = b4_wardroom(window=False) + rect(0, 0, W, HT, "#0a1030", 0, op(.2))
    b += b4_porthole(1330, 250, 90) + b4_hanging_lamp(700, 190, 1.0)
    # chart on the wall
    b += rect(150, 120, 380, 280, "#e6d8b0", 4) + path("M170 330 C250 260 330 300 400 220 C440 190 480 200 500 160", "none", "#4a6a8a", 5) + path("M180 160 l320 0 M180 220 l320 0 M180 280 l320 0", "none", "#a8946a", 2) + path("M360 300 l70 -50", "none", "#b0323a", 6) + circ(430, 250, 8, "#b0323a")
    py = 760
    b += ded(560, py, 1.45, 1, arm=[(26, 24), (68, -34)], arm2=[(-10, 62), (-2, 112)], tilt=-3)
    b += goncharov(1130, py - 5, 1.45, -1, sit=True, seat="#7a2a30", arm=[(20, 66), (46, 104)], arm2=[(0, 68), (24, 108)], tilt=5)
    b += path("M1000 640 q70 -30 140 0 v70 h-140 Z", "#7a2a30", e=op(0))
    b += rect(780, 656, 120, 16, "#e9e2d0") + cup(840, 650, 1.0)
    return b4_tilt(b, 2.5)


# ------------------------------------------------------------------ 416: Goshkevich with the pillow
def goshkevich_pillow():
    # the battery (gun) deck, dim, with a hammock by the hatch
    b = rect(0, 0, W, HT, "#2a2018") + rect(0, 0, W, 120, "#1a130e") + vgrad(0, 120, W, 520, "#3a2c20", "#2a1e14")
    b += rect(0, 640, W, 260, "#4a3220") + "".join(line(800 + (x - 800) * .5, 640, x, HT, "#2a1a10", 3, op(.5)) for x in range(-400, 2200, 150))
    for i, cx in enumerate((200, 560, 1330)):
        b += rect(cx - 90, 480, 220, 60, "#1c1c22", 24) + circ(cx - 90, 510, 32, "#121216") + rect(cx - 70, 540, 190, 16, "#4a3220") + circ(cx - 40, 590, 34, "#2a1a10") + circ(cx + 80, 590, 34, "#2a1a10") + rect(cx - 112, 380, 12, 140, "#3a2814")
    # hatch with grey light
    b += rect(1000, 0, 200, 150, "#8a96a2") + glow(1100, 360, 400, "#cfd8de", .35) + path("M960 150 L1240 150 L1360 700 L880 700 Z", "#cfd8de", e=op(.12))
    b += rect(995, 0, 10, 150, "#2a1a10") + rect(1195, 0, 10, 150, "#2a1a10")
    b += path("M640 280 C700 380 860 380 920 280", "none", "#d6cfbc", 40) + circ(640, 276, 12, "#8a8a90") + circ(920, 276, 12, "#8a8a90") + path("M650 300 C720 410 840 410 910 300 L910 292 C840 360 720 360 650 292 Z", "#cdc6b2", e=op(.4))
    b += lantern(380, 280, .9)
    py = 850
    b += sailor(1180, py, 1.5, -1, arm=[(30, 60), (50, 100)]) + sailor(700, py, 1.5, 1, arm=[(30, 50), (66, 80)])
    # Goshkevich between them: grey civilian coat, dark hair, bent, pillow in arms
    b += man(940, py, 1.5, 1, coat="#4a4a58", trousers="#2a2a34", hair="#2a1c14", style="short", moust="#2a1c14", wide=.95, tilt=-9, arm=[(10, 70), (44, 82)], arm2=[(0, 66), (36, 92)])
    b += rect(940 + 6, py - 270, 120, 76, "#f6f2ea", 24, 'transform="rotate(-8 1000 580)"') + path("M960 586 q40 -10 100 -4", "none", "#d8d2c4", 3)
    return b


# ------------------------------------------------------------------ scenes, figures
SCENES_4 = [
    ("II", 1, "401_eddystone_lizard", getattr(H, "eddystone_lizard", None)),
    ("II", 3, "402_pilot_farewell", pilot_farewell),
    ("II", 4, "403_ocean_from_the_poop", getattr(H, "ocean_from_poop", None)),
    ("II", 5, "404_toast_to_the_ocean", toast_to_ocean),
    ("II", 7, "405_cabin_things_sliding", getattr(H, "cabin_sliding", None)),
    ("II", 9, "406_night_reefed_sails", getattr(H, "night_reefed_sails", None)),
    ("II", 11, "407_frigate_in_storm", getattr(H, "frigate_in_storm", None)),
    ("II", 13, "408_captains_cabin_sofa", captains_cabin_sofa),
    ("II", 15, "409_captain_dances_in", captain_dances_in),
    ("II", 16, "410_faddeev_with_linen", faddeev_with_linen),
    ("II", 19, "411_dinner_on_the_sofa", dinner_on_sofa),
    ("II", 20, "412_wardroom_complaint", wardroom_complaint),
    ("II", 25, "413_quarterdeck_green_wave", quarterdeck_wave),
    ("II", 31, "414_losev_slides_on_floor", losev_slides),
    ("II", 39, "415_grandad_all_excellent", ded_excellent),
    ("II", 44, "416_goshkevich_with_pillow", goshkevich_pillow),
    ("II", 45, "417_spain_in_the_mind", getattr(H, "spain_in_mind", None)),
]

PART_ART_4 = {"II": "407_frigate_in_storm"}

FIGURES_4 = [
    {"part": "II", "after": 5, "art": "404_toast_to_the_ocean", "caption": "\"Congratulations on the ocean,\" says the Grandad over the wine.", "caption_ru": "«Поздравляю с океаном», — сказал дед."},
    {"part": "II", "after": 14, "art": "407_frigate_in_storm", "caption": "The frigate in the January gale.", "caption_ru": "Фрегат в январский шторм."},
    {"part": "II", "after": 25, "art": "413_quarterdeck_green_wave", "caption": "Out on the quarterdeck: an emerald mountain strewn with blue waves.", "caption_ru": "Изумрудная гора, усыпанная голубыми волнами."},
    {"part": "II", "after": 35, "art": "414_losev_slides_on_floor", "caption": "Losev, teaching how to sit on the floor, slides down to the narrator.", "caption_ru": "Лосев, учивший садиться на пол, стремительно докатился до меня."},
]
