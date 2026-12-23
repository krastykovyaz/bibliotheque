#!/usr/bin/env python3
"""Block 3 of Spring Torrents: chapters XVII-XXII (the challenge, the seconds, the night window, the duel near Hanau)."""
from make_art_base import *
from artlib import *


# ---------------------------------------------------------------- helpers
def b3_hp(x, y, s, flip, tall, dx, dy):
    """Where the hand of a man (arm point dx, dy from the shoulder) lands; s is the effective scale."""
    return x + flip * s * dx, y + s * (-262 * tall + dy)


def b3_clip(inner, x, y, w, h):
    i = artlib._id()
    return f'<defs><clipPath id="{i}"><rect x="{x}" y="{y}" width="{w}" height="{h}"/></clipPath></defs><g clip-path="url(#{i})">{inner}</g>'


def b3_at_table(figs, tab, top):
    """Seated figures behind a table: draw them, the table over, then the upper bodies again over the table."""
    return figs + tab + b3_clip(figs, 0, 0, W, top + 6)


def b3_room(wx=1150, seed=21, day=True, rug="#4a3028"):
    b = wallroom("#8a7a60", "#7a6a50", lit=False, night=not day, seed=seed, rugcol=rug, curtain="#4a3a3a", wx=wx)
    if day:
        b += glow(wx + 150, 300, 560, "#fff0c8", .28)
    return b


def b3_door(x, y=250, w=150, h=390, col="#4a3020", open_=False):
    b = rect(x - 12, y - 12, w + 24, h + 12, "#2a1a14", 4)
    b += rect(x, y, w, h, "#1a120e") if open_ else rect(x, y, w, h, col, 3) + rect(x + 16, y + 24, w - 32, h * .36, "#00000030", 4) + rect(x + 16, y + h * .5, w - 32, h * .4, "#00000030", 4) + circ(x + w - 20, y + h * .55, 7, GOLD)
    return b


def b3_street(time="day", seed=31, fy=640):
    b = sky(time) + hill(470, "#8a8a8a" if time != "night" else "#1a2038", seed, 12)
    cols = (("#d8c4a0", "#7a4a3a"), ("#c8d0b4", "#5a4a50"), ("#e0cfa8", "#4a5a68"))
    for i, (x, hs) in enumerate(((120, 1.4), (560, 1.2), (1020, 1.5), (1460, 1.3))):
        w_, r_ = cols[i % 3]
        b += house(x, fy - 20, hs, w_, r_)
    b += vgrad(0, fy, W, H - fy, "#a89c88", "#6e6558") + "".join(line(800 + (x - 800) * .5, fy, x, H, "#00000030", 3) for x in range(-400, 2200, 160))
    return b


def b3_roadscene(time="day", seed=41, fy=560):
    b = sky(time) + hill(450, "#7a8a6a", seed, 20) + grass(fy, seed=seed) + path(f"M700 {fy} L900 {fy} L1500 {H} L100 {H} Z", "#c8b48a", e=op(.9))
    for i, x in enumerate((90, 330, 1250, 1500)):
        b += tree(x, fy + 60 + (i % 2) * 80, 380 + (i % 3) * 80, seed=seed + i)
    return b


def b3_woodglade(seed=51):
    b = sky("day") + vgrad(0, 300, W, 360, "#5a7a50", "#7a9a5a") + grass(520, ("#7aa05a", "#4a7a3c"), seed, 40)
    for i, x in enumerate((60, 250, 430, 1180, 1370, 1540)):
        b += tree(x, 560 + (i % 3) * 50, 520 + (i % 3) * 80, seed=seed + i, leaf=("#3a5a30", "#4e7038", "#2e4a28"))
    b += glow(800, 360, 700, "#fff4c0", .25)
    r = R(seed)
    for _ in range(90):
        x, y = r.uniform(30, W - 30), r.uniform(580, 880)
        b += circ(x, y, r.uniform(4, 8), r.choice(["#f4e060", "#f8f4ee", "#e07088", "#8aa0e0"]))
    return b


def b3_coach(x, y, s=1.0, flip=1, pass_=True, cab="#35503f"):
    """A closed carriage, side view (faces right); two passengers in the window: Sanin and Pantaleone."""
    b = rect(-230, -240, 420, 170, cab, 22) + path("M-240 -236 C-210 -290 130 -290 200 -236 Z", "#1e2a22") + rect(-200, -70, 380, 22, "#2a2018", 6)
    b += rect(-170, -218, 290, 100, "#26303a", 10)
    if pass_:
        b += circ(-90, -150, 0, "none") + g(ell(0, 58, 52, 40, "#3a4a62") + head(0, 0, "#7a5232", "short"), -80, -166, .8) + g(ell(0, 58, 52, 40, "#7a3e2c") + head(0, 0, "#e4e4de", "short") + rect(-10, 24, 30, 16, "#fff"), 30, -164, .8)
    b += rect(-170, -218, 290, 100, "none", 10, 'stroke="#c8a860" stroke-width="7"') + line(-30, -218, -30, -118, "#c8a860", 6)
    b += line(-230, -50, 200, -50, "#c8a860", 3) + carriage_wheel(-120, -52, 62, "#8a6a3a") + carriage_wheel(110, -52, 62, "#8a6a3a")
    b += rect(150, -250, 80, 20, "#2a2018", 6)
    return g(b, x, y, s, flip)


def b3_pistol(x, y, ang=0, flip=1):
    return f'<g transform="translate({x:.0f} {y:.0f}) rotate({ang}) scale({flip} 1)">' + rect(-4, -6, 46, 10, "#2a2a30", 3) + path("M-6 -6 L-20 14 L-4 14 Z", "#5a3a22") + "</g>"


def b3_smoke(x, y, r=26):
    return circ(x, y, r, "#f2f0ec", op(.85)) + circ(x + r * .9, y - r * .5, r * .7, "#f2f0ec", op(.7)) + circ(x + r * 1.7, y - r * .9, r * .5, "#f2f0ec", op(.5))


def b3_card_note(x, y, rot=-8):
    return paper_sheet(x, y, 70, 46, rot)


def b3_lying(x, y, coat="#3a4a62", trousers="#2a2a34", hair="#7a5232"):
    """A man asleep on his back, head on the left (x,y = the middle of the body on the surface)."""
    b = ell(-160, -20, 62, 26, "#d8c8b0") + path("M-200 -30 C-190 -52 -150 -64 -120 -44 C-60 -64 80 -64 150 -32 L150 0 L-200 0 Z", coat)
    b += path("M130 -34 L260 -32 L262 -2 L130 0 Z", trousers) + ell(274, -16, 28, 14, INK)
    b += circ(-176, -62, 34, SKIN) + path("M-212 -66 C-216 -104 -170 -108 -146 -80 C-164 -84 -184 -78 -196 -56 Z", hair) + circ(-166, -66, 2.6, INK) + path("M-150 -74 L-136 -60 L-150 -56 Z", SKIN)
    b += path("M-60 -50 C-30 -20 0 -10 40 -26", "none", coat, 26) + circ(46, -22, 11, SKIN)
    return g(b, x, y)


def b3_facade(x, y, w, h, col="#c9b896", win=None, night=True):
    return rect(x, y, w, h, col) + rect(x, y, w, 24, "#00000025") + "".join(rect(x + 30 + i * 150, y + 120 + (j * 220), 70, 110, "#1a2038" if night else "#5a6a7a") for i in range(int(w // 150)) for j in range(2) if True)


# ---------------------------------------------------------------- scenes
def s_richter():
    """XVII 1: young second-lieutenant von Richter, stammering, trips over his sabre."""
    b = b3_room(wx=1180) + g(table(0, 0, 320, 150, "#7a5a3a"), 420, 690, 1.0) + g(rect(-12, -70, 24, 70, "#3a4a5a", 6), 360, 690) + g(rect(-24, -14, 48, 14, "#e8e0d0", 4), 420, 678)
    b += chair(1400, 840, 1.4, flip=-1)
    b += b3_door(110, 250, 150, 390)
    b += sanin(560, 880, 1.8, 1, arm=[(18, 60), (30, 120)])
    b += richter(1080, 880, 1.55, -1, moust=None, arm=[(10, 70), (-10, 130)])
    px, py = b3_hp(1080, 880, 1.7, -1, 1.0, -20, 120)
    b += g(path("M0 0 L-30 150", "none", "#c8c8d0", 8) + rect(-14, -8, 28, 18, GOLD, 4), 1050, 700, 1.0) + g(path("M0 0 C-60 60 -140 120 -190 150", "none", "#c8c8d0", 8), 1090, 700, 1.0)
    return b


def s_note():
    """XVII 9: Pantaleone brings Gemma's note."""
    b = b3_room(wx=300) + g(table(0, 0, 340, 150, "#7a5a3a"), 1180, 690, 1.0) + chair(1400, 850, 1.4, flip=-1)
    b += sanin(500, 890, 1.9, 1, arm=[(30, 70), (70, 100)], arm2=[(-10, 70), (0, 120)])
    b += pantaleone(900, 890, 1.9, -1, arm=[(40, 62), (80, 92)])
    px, py = b3_hp(900, 890, 1.9 * .84, -1, .95, 80, 92)
    b += paper_sheet(px - 6, py - 6, 54, 38, -12)
    return b


def s_talk():
    """XVII 21: Sanin asks Pantaleone to be his second; the old man's eyebrows rise."""
    b = b3_room(wx=760, day=True) + g(table(0, 0, 300, 140, "#7a5a3a"), 1260, 700, 1.0) + g(paper_sheet(0, 0, 90, 60, 6), 1260, 696)
    b += sanin(560, 890, 1.9, 1, arm=[(40, 40), (90, 20)])
    b += pantaleone(1000, 890, 1.9, -1, arm=[(24, 50), (10, 30)], tilt=-6)
    return b


def s_card():
    """XVIII 1: Pantaleone in his best clothes, with the calling card, offers himself as second."""
    b = b3_room(wx=1180) + g(table(0, 0, 360, 150, "#7a5a3a"), 360, 690, 1.0)
    b += g(paper_sheet(0, 0, 54, 34, -6) + rect(-20, -6, 40, 3, INK), 360, 676)
    b += sanin(560, 890, 1.9, 1, arm=[(20, 60), (36, 118)])
    b += pantaleone(1000, 890, 1.9, -1, arm=[(30, 56), (62, 40)], tilt=-8)
    b += g(path("M0 0 L0 -130", "none", "#c8a050", 7) + circ(0, -136, 11, GOLD), 1130, 890, 1.0) + dress_coat_hat(1000, 890, 1.9 * .84, -1, "#2a2a30") * 0
    # top hat held in the other hand
    hx, hy = b3_hp(1000, 890, 1.9 * .84, -1, .95, -8, 62)
    b += g(rect(-22, -6, 48, 8, "#1e1e24") + rect(-14, -48, 34, 44, "#1e1e24"), hx, hy, 1.1)
    return b


def s_seconds():
    """XVIII 6: the seconds begin; Sanin bows himself out into the bedroom."""
    b = b3_room(wx=1180) + b3_door(100, 250, 150, 390)
    tab = g(table(0, 0, 360, 150, "#7a5a3a"), 820, 700, 1.0) + g(paper_sheet(0, 0, 90, 60, 4), 780, 694) + g(paper_sheet(0, 0, 70, 50, -10) , 880, 698) + g(rect(-6, -36, 12, 36, "#2a3a2a", 5), 960, 700)
    b += tab
    b += sanin(330, 880, 1.7, -1, arm=[(26, 56), (50, 70)], arm2=[(-8, 70), (-20, 120)])
    b += pantaleone(630, 890, 1.9, 1, arm=[(30, 70), (60, 80)])
    b += richter(1090, 880, 1.7, -1, arm=[(10, 70), (-4, 126)])
    return b


def s_walk():
    """XVIII 16: Sanin and Pantaleone walk to Roselli's confectionery, finger on lips."""
    b = b3_street("day")
    # confectioner's shop front at right
    b += rect(1020, 330, 480, 320, "#d9c9a0") + path("M1000 330 L1520 330 L1480 270 L1040 270 Z", "#a03a3a") + "".join(path(f"M{1040 + i * 60} 270 L{1070 + i * 60} 270 L{1060 + i * 60} 330 L{1030 + i * 60} 330 Z", "#f0e8d8") for i in range(0, 8, 2))
    b += rect(1070, 380, 230, 170, "#3a2a22", 6) + rect(1080, 390, 210, 150, "#f0c070", 4) + "".join(ell(1110 + i * 50, 520, 20, 12, c) for i, c in enumerate(("#c8603c", "#e8c870", "#a05030", "#f0e0b0"))) + rect(1330, 400, 100, 250, "#5a3a24", 4) + circ(1340, 530, 7, GOLD)
    b += circ(1210, 330, 0, "none") + g(ell(0, 0, 40, 24, "#f4efe2") + path("M-26 -4 L26 -4 L18 30 L-18 30 Z", "#f8f6ee"), 1210, 300, 1.0)
    b += sanin(500, 880, 1.8, 1, arm=[(26, 70), (50, 118)])
    b += pantaleone(800, 880, 1.8, 1, arm=[(30, 50), (36, -10)], arm2=[(-8, 62), (0, 110)])
    return b


def s_lenore():
    """XIX 1: Frau Lenore, low and tearful, in the shop; Sanin comforts her; Tartaglia at her feet."""
    b = wall("#a29470", "#948660", "#5a3a28", 640) + window(1130, 110, 300, 340, ("#aebcc8", "#dce0dc"), rain=False, seed=7, curtain="#6a3040", garden=True)
    b += rect(80, 180, 600, 18, "#4a3020") + rect(80, 330, 600, 18, "#4a3020") + rect(80, 480, 600, 18, "#4a3020")
    for r_, y_ in ((0, 180), (1, 330), (2, 480)):
        b += "".join(rect(100 + i * 70, y_ - 78, 52, 78, c, 8) + rect(106 + i * 70, y_ - 92, 40, 14, "#d8c890", 3) for i, c in enumerate(("#c8603c", "#e8c870", "#a05030", "#f0e0b0", "#7a9a6a", "#d08a8a", "#9a7a5a", "#e0d4a8")[r_:r_ + 8]))
    b += rect(500, 600, 560, 60, "#6a4a30", 6) + rect(500, 590, 560, 16, "#e0d0a8", 4)
    b += g(ell(0, -12, 40, 14, "#f4efe2") + ell(0, -26, 28, 14, "#f8f2e0") + circ(0, -40, 7, "#c03a3a"), 640, 590) + g(ell(0, -10, 36, 12, "#f4efe2") + ell(0, -22, 24, 12, "#d8a870"), 760, 590)
    b += poodle(620, 880, 1.2, 1)
    b += lenore(1000, 890, 1.9, -1, arm=[(18, 40), (4, 10)], tilt=8) + sanin(560, 890, 1.9, 1, arm=[(34, 50), (80, 66)])
    return b


def s_tresette():
    """XIX 11: lamplit evening: tresette with Frau Lenore; Pantaleone gravely joins; Gemma sits apart."""
    b = wallroom("#9a8e70", "#8a7e60", lit=True, night=True, seed=3, rugcol="#5a2a3c", wx=1220) + g(piano(0, 0, 1.0), 160, 660, 1.0)
    top = 640
    back = pantaleone(800, 790, 1.6, 1, sit=True, seat="#4a2e1c", arm=[(40, 60), (70, 90)])
    b += back
    figs = lenore(520, 880, 1.5, 1, sit=True, seat="#4a2e1c", arm=[(30, 56), (70, 50)]) + sanin(1100, 880, 1.5, -1, sit=True, seat="#4a2e1c", arm=[(30, 50), (60, 40)])
    tab = g(table(0, 0, 440, 170, "#6a3a3c"), 800, top, 1.0) + g("".join(rect(-30 + i * 22, -3, 16, 22, "#f6f0e0", 2) for i in range(4)) + rect(70, -3, 16, 22, "#f6f0e0", 2) + rect(-110, -3, 16, 22, "#f6f0e0", 2), 780, top - 12) + lamp(930, top - 10, .6, "#e0a04a", halo=True)
    b += b3_at_table(figs, tab, top)
    b += gemma(1380, 760, 1.5, -1, sit=True, seat="#4a2e1c", arm=[(10, 60), (-14, 90)], tilt=-6) + embroidery_frame(1260, 640) * 0
    return b


def s_farewell():
    """XIX 20: evening farewell in the doorway; Sanin presses her hand, Gemma turns her face away."""
    b = wall("#8a7e60", "#7a7050", "#3a251c", 640) + b3_door(1150, 220, 190, 420, open_=True) + glow(1245, 450, 360, "#2a3a6a", .35)
    b += lamp(380, 330, .7, "#e0a04a", halo=True) + rect(340, 330, 80, 10, "#3a2a1c") + glow(450, 400, 560, "#ffc873", .3)
    b += sanin(660, 890, 1.9, 1, arm=[(46, 66), (100, 108)])
    b += gemma(960, 890, 1.9, -1, arm=[(-30, 72), (-62, 100)], tilt=-14)
    # joined hands
    hx, hy = b3_hp(660, 890, 1.9, 1, 1.04, 100, 108)
    b += circ(hx + 4, hy, 11, SKIN)
    return b


def b3_nightwindow(wx=720, sill=430, ww=300, wh=340):
    b = starsky(61, 150, 900, "#080c24", "#222a58") + rect(0, 0, W, H, "#0a1030", e=op(.0))
    b += rect(wx - 360, 60, ww + 720, 840, "#6a6a62") + rect(wx - 360, 60, ww + 720, 30, "#58584e") + "".join(rect(wx - 330 + i * 230, 130, 80, 110, "#10142a") for i in (0, 1) ) + "".join(rect(wx + ww + 60 + i * 230, 130, 80, 110, "#10142a") for i in (0, 1))
    b += rect(wx - 20, 80, ww + 40, wh + 30, "#3a2a22", 6) + rect(wx, 100, ww, wh, "#0a0a14") + rect(wx - 40, 100 + wh + 8, ww + 80, 24, "#8a8a7a", 4)
    return b


def s_stars():
    """XX 1: the starry night; Gemma at the dark window of the Roselli house, Sanin below."""
    wx, ww, wh, sill = 720, 300, 330, 430
    b = b3_nightwindow(wx, sill, ww, wh)
    b += vgrad(0, 640, W, 260, "#3a3a44", "#1a1a22")
    for i in range(6):
        b += circ(60 + i * 300 + (i % 2) * 90, 180 + (i % 3) * 120, 5 + i % 3, "#f6e8a0", op(.9))
    gem = b3_clip(gemma(wx + 150, sill + 190, 1.3, -1, arm=[(-20, 70), (-36, 100)], arm2=[(-30, 50), (-50, 70)]) , wx, 100, ww, wh + 8)
    b += gem + rect(wx - 40, sill + 8, ww + 80, 24, "#8a8a7a", 4) + glow(wx + 150, 250, 300, "#f0e8d0", .08)
    b += sanin(1000, 890, 1.7, -1, arm=[(26, 60), (36, 40)])
    return b


def s_wind():
    """XX 6: the gust of wind; Gemma's hair flies, her arms rest on Sanin's shoulders."""
    wx, ww, wh, sill = 650, 360, 380, 450
    b = b3_nightwindow(wx, sill, ww, wh)
    b += vgrad(0, 700, W, 200, "#3a3a44", "#1a1a22") + rect(wx - 50, 650, ww + 100, 250, "#58584e", 10)
    gem = gemma(wx + 215, sill + 240, 1.5, -1, arm=[(-34, 56), (-80, 100)], arm2=[(-30, 54), (-70, 96)], tilt=-8)
    b += b3_clip(gem, wx, 100, ww, wh + 8)
    # hair blown outward
    for k in range(5):
        b += path(f"M{wx + 220} {230 + k * 12} C{wx + 300} {200 + k * 30} {wx + 420} {250 + k * 10} {wx + 520 + k * 20} {200 + k * 36}", "none", "#15101a", 11 - k)
    b += rect(wx - 40, sill + 8, ww + 80, 24, "#8a8a7a", 4)
    b += sanin(wx + 170, 860, 1.5, 1, arm=[(12, -30), (-18, -100)], arm2=[(8, -40), (-30, -90)])
    b += "".join(path(f"M{x} {y} q40 -20 80 0", "none", "#e8e0c0", 4, op(.5)) for x, y in ((120, 360), (260, 500), (1300, 300), (1180, 520), (1420, 440)))
    b += "".join(ell(x, y, 14, 6, "#5a7a40", f'transform="rotate({a} {x} {y})" opacity=".8"') for x, y, a in ((200, 420, 30), (1250, 400, -20), (1340, 560, 50), (420, 560, 10)))
    return b


def s_rose():
    """XX 11-15: the window shuts; Sanin below with the rose; his hat lies forgotten on the pavement."""
    wx, ww, wh, sill = 720, 300, 340, 430
    b = b3_nightwindow(wx, sill, ww, wh)
    b += rect(wx, 100, ww, wh, "#0a0a14") + line(wx + ww / 2, 100, wx + ww / 2, 100 + wh, "#3a2a22", 8) + line(wx, 100 + wh / 2, wx + ww, 100 + wh / 2, "#3a2a22", 6) + rect(wx - 40, sill + 8, ww + 80, 24, "#8a8a7a", 4)
    b += vgrad(0, 640, W, 260, "#3a3a44", "#1a1a22") + g(ell(0, 0, 54, 10, "#1e1e24") + rect(-30, -40, 60, 40, "#1e1e24", 8), 1220, 850, 1.0)
    b += sanin(760, 900, 1.9, 1, arm=[(30, 40), (46, 4)], arm2=[(-8, 62), (4, 112)])
    hx, hy = b3_hp(760, 900, 1.9, 1, 1.04, 46, 4)
    b += g(circ(0, 0, 10, "#c4283a") + circ(-6, -6, 7, "#d84050") + circ(6, -5, 7, "#b82032") + path("M0 8 L-6 34", "none", "#3a7a3a", 4), hx + 4, hy - 6, 1.3)
    b += glow(hx, hy, 70, "#ff8090", .35)
    return b


def s_pacing():
    """XXI 2: night in his room; Sanin at the table, torn sheets, a candle; he cannot write."""
    b = wallroom("#8a7a60", "#7a6a50", lit=True, night=True, seed=9, rugcol="#4a3028", curtain="#4a3a3a", wx=1180) + sofa(260, 760, 400, "#4a3a2a")
    b += g(table(0, 0, 380, 150, "#5a4a3a"), 800, 660, 1.0) + candle(930, 656, 1.1)
    b += paper_sheet(700, 650, 70, 46, -12) + paper_sheet(780, 656, 70, 44, 8, "#e8e0cc") + g(ell(0, 0, 16, 12, "#f0e8d6") + ell(14, 6, 12, 9, "#e8e0cc"), 640, 700)
    b += sanin(560, 890, 1.9, 1, sit=True, seat="#4a2e1c", arm=[(40, 60), (90, 50)], tilt=10)
    return b


def s_wake():
    """XXI 5: dawn; Sanin asleep dressed on the sofa; Pantaleone touches his shoulder."""
    b = wallroom("#8a7a60", "#7a6a50", lit=False, night=False, seed=11, rugcol="#4a3028", curtain="#4a3a3a", wx=1120)
    b += rect(0, 0, W, H, "#8a9ad0", e=op(.12)) + glow(1260, 280, 520, "#ffd8a0", .28)
    b += sofa(760, 800, 560, "#4a3a2a") + b3_lying(740, 700)
    b += pantaleone(1200, 890, 1.9, -1, arm=[(-30, 80), (-130, 150)], tilt=6)
    b += g(path("M0 0 L0 -60", "none", "#c8a050", 7), 1340, 890)
    return b


def s_carriage():
    """XXI 13: the closed carriage rolls through the early streets; Pantaleone has lost his courage."""
    b = b3_street("dawn", 33) + glow(1300, 300, 700, "#fff0c0", .25)
    b += b3_coach(560, 840, 1.45, 1) + horse(1200, 860, 1.25, 1, "#5a3420") + line(780, 780, 1020, 740, "#17121a", 10)
    b += g(coachman(0, 0, 1.0, 1, sit=True, arm=[(40, 70), (100, 40)], seat=None), 700, 560, 1.1)
    return b


def s_emil_road():
    """XXI 24: on the road, Emil, trembling, runs to Sanin; Sanin sends him home."""
    b = b3_roadscene("day", 43) + b3_coach(380, 800, 1.2, 1) * 0
    b += b3_coach(330, 780, 1.1, 1)
    b += g(coachman(0, 0, 1.0, 1, sit=True, arm=[(40, 70), (80, 80)]), 580, 520, 1.0)
    b += sanin(780, 890, 1.9, 1, arm=[(50, 70), (110, 90)])
    b += emilio(1140, 890, 1.9, -1, arm=[(-30, 60), (-80, 90)], arm2=[(-24, 66), (-60, 96)], tilt=10)
    return b


def s_wood():
    """XXII 1: the little wood near Hanau; Sanin whispers his last request to Pantaleone."""
    b = b3_woodglade(52)
    b += b3_coach(1250, 800, .9, -1, pass_=False) * 1
    b += pantaleone(760, 890, 1.9, -1, arm=[(26, 70), (40, 108)], tilt=8)
    b += sanin(430, 890, 1.9, 1, arm=[(34, 70), (70, 90)])
    return b


def s_duel():
    """XXII 15: the clearing; the two shots; Pantaleone hides in the bush; seconds and the doctor wait."""
    b = b3_woodglade(53)
    b += ell(800, 640, 100, 40, "#3a5a30") + "".join(ell(760 + i * 36, 620 + (i % 2) * 16, 50, 36, c) for i, c in enumerate(("#3a6a34", "#4a7a3c", "#2e5a2c", "#4a7a3c"))) + g(pantaleone(0, 0, 1.0, 1, arm=[(10, -60), (4, -90)], arm2=[(10, -60), (18, -92)]), 800, 660, 1.0) * 0
    b += pantaleone(800, 730, 1.1, 1, arm=[(30, 20), (14, -60)], arm2=[(20, 24), (6, -64)], tilt=12) + ell(800, 730, 120, 44, "#3a6a34") + ell(740, 700, 60, 40, "#4a7a3c") + ell(870, 706, 56, 36, "#2e5a2c")
    b += sanin(260, 840, 1.9, 1, arm=[(40, 20), (110, -10)]) + b3_pistol(*b3_hp(260, 840, 1.9, 1, 1.04, 110, -10), 0, 1) + b3_smoke(*[v + o for v, o in zip(b3_hp(260, 840, 1.9, 1, 1.04, 110, -10), (70, -30))])
    b += donhof(1340, 840, 1.9, -1, arm=[(40, -80), (60, -150)]) + b3_pistol(*b3_hp(1340, 840, 1.9 * 1.02, -1, 1.06, 60, -150), -60, -1)
    b += g(rect(-3, -60, 6, 60, "#c8b070"), 330, 900) + g(rect(-3, -60, 6, 60, "#c8b070"), 1270, 900)
    b += richter(1080, 730, 1.1, -1) + g(ell(0, -50, 34, 40, "#2a2a34") + circ(0, -110, 20, SKIN) + rect(-22, -134, 44, 14, "#1e1e24", 6), 560, 700, 1.0)
    return b


def s_peace():
    """XXII 24-26: both pistols on the grass, the young men shake hands; Pantaleone bursts out applauding."""
    b = b3_woodglade(54)
    b += g(b3_pistol(0, 0, 10, 1), 600, 820) + g(b3_pistol(0, 0, -170, 1), 980, 830)
    b += sanin(660, 860, 1.9, 1, arm=[(50, 70), (100, 90)]) + donhof(960, 860, 1.9, -1, arm=[(-50, 70), (-100, 92)])
    b += richter(1300, 760, 1.2, -1, arm=[(30, 40), (8, -40)])
    b += pantaleone(260, 800, 1.4, 1, arm=[(34, 20), (50, -30)], arm2=[(30, 24), (44, -26)], tilt=-8)
    b += g(ell(0, -40, 34, 40, "#2a2a34") + circ(0, -100, 20, SKIN) + rect(-22, -124, 44, 14, "#1e1e24", 6), 1480, 720, 1.0)
    return b


def s_emil_joy():
    """XXII 34: Emil leaps out from behind a tree, overjoyed; the old singer sits proudly in the carriage."""
    b = b3_roadscene("day", 44)
    b += b3_coach(560, 800, 1.25, 1) + g(path("M0 0 L-20 -60", "none", "#e4b89a", 14) + circ(-22, -66, 12, SKIN), 720, 600, 1.0)
    b += g(coachman(0, 0, 1.0, 1, sit=True), 780, 540, 1.05)
    b += emilio(1160, 890, 2.0, -1, arm=[(-40, 20), (-80, -60)], arm2=[(-30, 24), (-70, -50)], tilt=6)
    return b


def s_veil():
    """XXII 39: on the stairs of Sanin's hotel a veiled woman, Gemma, hurries past him and runs down."""
    b = wall("#6e6248", "#5e5238", "#3a2a1c", 640) + rect(0, 0, W, H, "#1a120e", e=op(.25))
    # stairs rising to the right
    b += path("M0 900 L0 760 L300 760 L300 680 L600 680 L600 600 L900 600 L900 520 L1200 520 L1200 440 L1600 440 L1600 900 Z", "#7a5a3a")
    b += path("M0 760 L300 760 L300 680 L600 680 L600 600 L900 600 L900 520 L1200 520 L1200 440 L1600 440", "none", "#a88050", 10)
    b += path("M0 520 L1200 -80", "none", "#3a2a1c", 16) + "".join(line(x, 520 - x * .5, x, 760 - x * .267, "#3a2a1c", 8) for x in range(60, 1200, 180))
    b += rect(1200, 120, 400, 320, "#1a120e") + glow(1380, 300, 300, "#ffc873", .15)
    b += sanin(880, 600, 1.7, 1, arm=[(20, 60), (30, 118)]) + emilio(520, 680, 1.6, 1) + pantaleone(240, 760, 1.5, 1, arm=[(40, -20), (60, -70)])
    gem = gemma(1180, 520, 1.7, -1, arm=[(-20, 60), (-30, 104)], tilt=-12)
    b += gem + path("M1130 148 C1110 190 1100 260 1120 330 C1150 300 1170 230 1180 150 Z", "#8a8a96", e=op(.55)) + g("", 0, 0)
    return b


SCENES = [
    ("XVII", 1, "b3_01_richter", s_richter),
    ("XVII", 9, "b3_02_note", s_note),
    ("XVII", 21, "b3_03_second", s_talk),
    ("XVIII", 1, "b3_04_card", s_card),
    ("XVIII", 6, "b3_05_seconds", s_seconds),
    ("XVIII", 16, "b3_06_walk", s_walk),
    ("XIX", 1, "b3_07_lenore", s_lenore),
    ("XIX", 11, "b3_08_tresette", s_tresette),
    ("XIX", 20, "b3_09_farewell", s_farewell),
    ("XX", 1, "b3_10_stars", s_stars),
    ("XX", 6, "b3_11_wind", s_wind),
    ("XX", 11, "b3_12_rose", s_rose),
    ("XXI", 2, "b3_13_pacing", s_pacing),
    ("XXI", 5, "b3_14_wake", s_wake),
    ("XXI", 13, "b3_15_carriage", s_carriage),
    ("XXI", 24, "b3_16_emil_road", s_emil_road),
    ("XXII", 1, "b3_17_wood", s_wood),
    ("XXII", 15, "b3_18_duel", s_duel),
    ("XXII", 24, "b3_19_peace", s_peace),
    ("XXII", 34, "b3_20_emil_joy", s_emil_joy),
    ("XXII", 39, "b3_21_veil", s_veil),
]

ALT = {
    "b3_01_richter": "A very young officer, Richter, stammering and tripping over his sabre, delivers the duel challenge to Sanin in his hotel room.",
    "b3_02_note": "Old Pantaleone hands Sanin a folded note from Gemma in the sunny hotel room.",
    "b3_03_second": "Sanin asks old Pantaleone to be his second; the old Italian raises his eyebrows, chin buried in his cravat.",
    "b3_04_card": "Pantaleone, dressed in his finest with a top hat and cane, bows and offers himself as Sanin's second.",
    "b3_05_seconds": "At a table the old singer and the young lieutenant negotiate the duel while Sanin retreats to the bedroom door.",
    "b3_06_walk": "Sanin and Pantaleone, finger raised for secrecy, walk along the street toward the Roselli confectionery.",
    "b3_07_lenore": "In the shop Frau Lenore dabs her tearful eyes while Sanin gently comforts her; the white poodle waits at her feet.",
    "b3_08_tresette": "By lamplight Sanin, Frau Lenore and solemn Pantaleone play cards while Gemma sits apart, watching.",
    "b3_09_farewell": "In the evening doorway Sanin presses Gemma's hand as she turns her face away.",
    "b3_10_stars": "Under a sky full of stars Sanin looks up at Gemma, who has opened a dark window of the house.",
    "b3_11_wind": "A sudden gust blows her hair as Gemma leans from the window and rests her arms on Sanin's shoulders.",
    "b3_12_rose": "The window has closed; Sanin stands in the dark street holding the withered rose, his hat forgotten on the ground.",
    "b3_13_pacing": "Late at night Sanin sits by a candle among crumpled sheets of paper, unable to write.",
    "b3_14_wake": "At dawn old Pantaleone touches the shoulder of Sanin, who sleeps dressed on the sofa.",
    "b3_15_carriage": "The closed carriage rolls through the quiet morning streets of Frankfurt, Sanin and a gloomy Pantaleone inside.",
    "b3_16_emil_road": "Emil, trembling, has run out onto the road; Sanin tells him to go home as the carriage waits.",
    "b3_17_wood": "In the little wood near Hanau Sanin quietly gives Pantaleone his last request.",
    "b3_18_duel": "In a flowery clearing Sanin and Baron Donhof stand far apart with pistols raised, while Pantaleone hides in a bush.",
    "b3_19_peace": "Both pistols lie on the grass as Sanin and the baron shake hands, and Pantaleone rushes out applauding.",
    "b3_20_emil_joy": "Emil leaps out beside the carriage, overjoyed that Sanin is unhurt, while Pantaleone beams inside.",
    "b3_21_veil": "On the hotel stairs a veiled woman, Gemma, hurries past astonished Sanin, Emil and Pantaleone and runs down.",
}

FX = {"b3_08_tresette": "flicker", "b3_09_farewell": "flicker", "b3_13_pacing": "flicker"}
