#!/usr/bin/env python3
"""Cathedral Folk, block 12 (V.2-V.8): the illustrations with people. The no-people scenes are in art_12h.py (Haiku)."""
from leskov_common import *

try:
    import art_12h as HK   # (not named H: H is the picture height of artlib)
except ImportError:
    HK = None


# ---------------------------------------------------------------- helpers
def b12_pt(x, y, s, flip, lx, ly):
    """World point of a local point (lx, ly) of a figure drawn by g(..., x, y, s, flip)."""
    return x + flip * s * lx, y + s * ly


def b12_icon(x, y, s=1.0):
    b = rect(-34, -50, 68, 100, GOLD, 4) + rect(-26, -42, 52, 84, "#5a3418") + circ(0, -12, 17, "#d9b058") + path("M-18 40 C-14 8 14 8 18 40 Z", "#7a2a2a")
    b += line(0, -90, 0, -52, "#3a2a1c", 3) + glow(0, -24, 120, "#ff7a3a", .5) + path("M-8 -50 L8 -50 L5 -34 L-5 -34 Z", "#8a1c1c") + circ(0, -40, 4, "#ffd04a")
    return g(b, x, y, s)


def b12_room(col="#5e4e3a", stripe="#52422e", floor="#2e1e14", fy=640, icon=True, night=True):
    b = wall(col, stripe, floor, fy)
    if icon:
        b += b12_icon(180, 230, 1.5)
    return b


def b12_willow(x, base, h, seed=1, col="#3e3a2e"):
    r = R(seed)
    b = path(f"M{x-16} {base} L{x-8} {base-h*.6:.0f} L{x+8} {base-h*.6:.0f} L{x+18} {base} Z", "#2a2218")
    for _ in range(22):
        a = r.uniform(-1, 1)
        sx, sy = x + a * 40, base - h * .6 + r.uniform(-30, 10)
        ex = sx + a * r.uniform(90, 170)
        b += path(f"M{sx:.0f} {sy:.0f} C{sx+a*70:.0f} {sy-70:.0f} {ex:.0f} {sy-40:.0f} {ex+a*10:.0f} {sy+h*.55:.0f}", "none", col, r.uniform(3, 5), op(.8))
    return b


def b12_cross(x, y, s=1.0, col="#4a3424"):
    return g(rect(-6, -130, 12, 130, col) + rect(-28, -104, 56, 11, col) + rect(-20, -122, 40, 6, col), x, y, s)


def b12_cstand(x, y, s=1.0, halo=True):
    b = (glow(0, -300, 260, "#ffc873", .55) if halo else "") + ell(0, 0, 30, 8, "#8a6a30") + rect(-5, -240, 10, 240, "#b58a42") + ell(0, -240, 24, 7, "#d9b058")
    b += rect(-8, -300, 16, 60, "#f4efe2") + path("M0 -338 C12 -318 8 -304 0 -302 C-8 -304 -12 -318 0 -338 Z", "#ffd04a")
    return g(b, x, y, s)


def b12_coffin(x, y, s=1.0, lid=False, flip=1):
    """Coffin on trestles, head to the left; (x, y) = floor under the middle."""
    b = rect(-210, -90, 14, 90, "#2a1a10") + rect(196, -90, 14, 90, "#2a1a10") + line(-196, -60, -80, 0, "#2a1a10", 8) + line(196, -60, 80, 0, "#2a1a10", 8)
    b += path("M-290 -170 L290 -170 L258 -88 L-258 -88 Z", "#5a3018") + path("M-290 -170 L290 -170", "none", "#c9a24a", 8)
    if lid:
        b += path("M-292 -172 L292 -172 L286 -190 L-286 -190 Z", "#6a3a20") + rect(-8, -230, 16, 120, "#c9a24a", 0, 'transform="translate(0 -10)"') + rect(-48, -206, 96, 14, "#c9a24a")
    else:
        b += path("M-282 -170 C-262 -204 -190 -206 -110 -198 L230 -190 L284 -170 Z", "#2e2622")
        b += path("M-282 -170 C-270 -208 -214 -210 -170 -200 L-170 -170 Z", "#c9a24a") + "".join(line(-278 + i * 20, -204 + abs(i - 3) * 3, -278 + i * 20, -172, "#8a6a2a", 3) for i in range(5))
        b += rect(-40, -214, 70, 22, "#7a2a2a", 3) + line(-30, -204, 20, -204, GOLD, 3) + hand(-60, -196) + hand(30, -194)
        b += path("M-290 -170 L290 -170", "none", "#f0e8d6", 6)
    return g(b, x, y, s, flip)


def b12_bed(x, y, s=1.0, flip=1, quilt="#6a2c34"):
    return bed(x, y, s, quilt=quilt, flip=flip)


def b12_bow(fn, x, y, s, ang, pivot=140, flip=1, **k):
    """A figure bent forward by ang degrees around its hips (pivot = hip height at s=1)."""
    return f'<g transform="translate({x:.0f} {y:.0f}) rotate({ang * flip}) translate({-x:.0f} {-y:.0f})">' + fn(x, y, s, flip, **k) + "</g>"


def b12_snow(y0=560, seed=3):
    r = R(seed)
    b = vgrad(0, y0, W, H - y0, "#dfe6ee", "#b4c2d4")
    for _ in range(30):
        x, y = r.uniform(-50, W), r.uniform(y0 + 10, H)
        b += path(f"M{x:.0f} {y:.0f} q70 -18 150 0", "none", "#f6f9fc", 5, op(.7)) + path(f"M{x+20:.0f} {y+10:.0f} q60 8 120 0", "none", "#9aaac0", 3, op(.4))
    return b


def b12_flakes(seed, n=60, o=.8):
    r = R(seed)
    return "".join(circ(r.uniform(0, W), r.uniform(0, H), r.uniform(1.5, 3.5), "#ffffff", op(f"{r.uniform(.3, o):.2f}")) for _ in range(n))


def b12_papers(x, y, n=6, seed=2):
    r = R(seed)
    return "".join(paper_sheet(x + r.uniform(-90, 90), y + r.uniform(-6, 6), r.uniform(80, 110), r.uniform(60, 80), r.uniform(-14, 14)) for _ in range(n))


def b12_desk(x, y, w=520):
    """Writing desk, y = top surface."""
    return rect(x - w / 2, y, w, 22, "#4a2e1c", 4) + rect(x - w / 2 + 14, y + 22, w - 28, 80, "#3a2414") + rect(x - w / 2 + 20, y + 100, 20, 120, "#3a2414") + rect(x + w / 2 - 40, y + 100, 20, 120, "#3a2414")


def b12_stove(x, y, s=1.0):
    return g(rect(-90, -330, 180, 330, "#ece6d8", 6) + rect(-70, -250, 140, 80, "#2a1c18", 8) + rect(-96, -340, 192, 16, "#d8d0c0"), x, y, s)


def b12_church_tower(x, base, s=1.0, col="#d8d0be"):
    b = rect(-60, -420, 120, 420, col) + rect(-50, -560, 100, 140, col) + path("M-62 -562 L0 -680 L62 -562 Z", "#3a5a48") + circ(0, -700, 16, GOLD) + rect(-3, -740, 6, 40, GOLD) + rect(-14, -728, 28, 5, GOLD)
    b += rect(-26, -540, 52, 80, "#3a3436", 20) + rect(-20, -380, 40, 70, "#3a3436", 16)
    return g(b, x, base, s)


def b12_sled_snow_bg(sky_="grey", seed=4):
    return sky(sky_) + hill(470, "#9aa4b0", seed, 20) + b12_snow(520, seed)


# ---------------------------------------------------------------- scenes
def cemetery_ninth_day():
    b = vgrad(0, 0, W, 560, "#8e949e", "#cfd2d4") + hill(470, "#a2aab2", 5, 16) + b12_snow(520, 6)
    b += b12_church_tower(1330, 520, .8, "#c8c4b8") + path("M0 540 L1600 540", "none", "#6a5a4a", 10) + "".join(rect(x, 480, 12, 60, "#5a4a38") for x in range(0, 1600, 60))
    b += b12_willow(220, 640, 380, 3) + b12_willow(1420, 680, 420, 4)
    for i, (cx, cy) in enumerate(((120, 700), (420, 760), (1180, 720), (1320, 790))):
        b += b12_cross(cx, cy, .8 + i * .05)
    b += ell(1000, 780, 180, 36, "#6a5a4a") + ell(1000, 770, 150, 26, "#7a6a58") + b12_cross(1000, 760, 1.7, "#5a4430")
    b += path("M860 780 C900 770 1100 770 1140 780", "none", "#cbb89a", 10, op(.7))
    b += dwarf(560, 820, 1.55, 1, coat="#3a5a8a") + tuberozov(740, 840, 1.55, 1, arm=[(10, 66), (20, 118)])
    b += b12_flakes(8, 40, .6)
    return b


def dwarf_sickbed():
    b = wall("#8a7a5e", "#7a6a4e", "#4a2e1c", 640) + window(1130, 140, 260, 320, ("#6a7898", "#aab4c4"), rain=False, curtain="#6a4a5a", garden=False) + b12_icon(400, 230, 1.4)
    b += b12_stove(150, 650, 1.0) + rug(640, 800, 600, "#5a3a3c")
    b += bed(560, 720, 1.5, quilt="#3a5a7a")
    b += head(448, 526, "#d8d8d4", "short") + path("M425 530 L540 560 L540 600 L425 600 Z", "#e6dfcf", e=op(0)) + ell(480, 586, 100, 38, "#f4efe2", op(0))
    b += g(table(0, 0, 150, 120, "#7a5a3a"), 1040, 640, 1.0) + cup(1000, 640) + rect(1050, 600, 20, 40, "#6a8aa0", 4)
    b += tuberozov(1020, 840, 1.35, -1, sit=True, seat="#4a2e1c", arm=[(14, 66), (22, 116)]) if False else ""
    b += g(chair(0, 0, 1.5, "#4a2e1c"), 900, 840, 1.0, -1) + tuberozov(930, 840, 1.3, -1, sit=True, arm=[(30, 62), (-60, 80)])
    b += glow(1000, 450, 520, "#ffc873", .18)
    return b


def demanded_petition():
    b = b12_room("#6a5840", "#5a4830", "#2e1e14", 640) + window(1150, 140, 240, 300, ("#9aa4b4", "#d0d4d8"), rain=False, curtain="#3a4a3a", garden=False)
    b += tuberozov(560, 860, 1.35, 1, sit=True, seat="#4a2e1c", arm=[(40, 80), (110, 118)], arm2=[(-4, 66), (60, 130)])
    b += dwarf(1130, 830, 1.9, -1, arm=[(20, 70), (40, 30)])
    b += b12_desk(880, 590, 600) + paper_sheet(860, 578, 160, 100, -4, "#f6f0dc") + line(930, 560, 1000, 500, "#e8e0cc", 6) + path("M928 566 L1000 500 L1008 510 L936 574 Z", "#e8e0cc") + cup(1030, 592) + b12_papers(740, 580, 3)
    b += lamp(1060, 590, .8, "#e0a04a") + g(rect(-18, -50, 36, 50, "#2a2a30", 4), 700, 592, 1.0) + glow(860, 500, 520, "#ffc873", .25)
    return b


def road_home():
    b = vgrad(0, 0, W, 480, "#9aa0ac", "#e6d8c4") + glow(1300, 400, 500, "#ffe0b0", .5) + hill(440, "#6a7684", 11, 20)
    b += "".join(path(f"M{x} 470 L{x+22} 380 L{x+44} 470 Z M{x+4} 430 L{x+22} 340 L{x+40} 430 Z", "#34443c") for x in range(-30, 1640, 52)) + b12_snow(466, 7)
    b += path("M0 800 C400 700 900 640 1600 600 L1600 700 C900 760 400 840 0 900 Z", "#c0c6d2", e=op(.9)) + path("M0 860 C400 760 900 700 1600 660", "none", "#8a96aa", 5, op(.6))
    b += horse(1180, 690, 1.15, 1, "#4a2e1e") + tarantass(540, 780, 1.45)
    b += tuberozov(480, 820, .78, 1, sit=True, arm=[(10, 40), (50, 90)], arm2=[(30, 70), (70, 100)]) + dwarf(590, 820, 1.7, 1, sit=True, arm=[(30, 50), (60, 20)])
    b += tarantass(540, 780, 1.45) if False else ""
    b += b12_flakes(3, 40, .6)
    return b


def akhilla_at_window():
    b = vgrad(0, 0, W, 560, "#aeb4be", "#e0dcd6") + b12_snow(560, 9) + tree(1500, 640, 420, leaf=("#4a5a4a", "#3a4a3a", "#5a6a54"), seed=3)
    b += rect(-20, 120, 640, 460, "#d8cdb0") + rect(-20, 560, 660, 60, "#8a7a64") + path("M-40 130 L320 20 L680 130 Z", "#6a4a3a")
    b += rect(150, 230, 300, 250, "#2a1810") + rect(160, 240, 280, 230, "#d89a50") + b12_icon(380, 340, .55)
    b += dwarf(250, 470, 1.75, 1, arm=[(20, 50), (60, 30)]) + glow(300, 380, 260, "#ffc873", .3)
    b += rect(150, 230, 300, 250, "none", 0, 'stroke="#f0e8d4" stroke-width="16"') + line(300, 230, 300, 480, "#f0e8d4", 12) + rect(125, 480, 350, 18, "#b8a888", 3)
    # open pane: slanted
    b += path("M450 230 L520 260 L520 450 L450 480 Z", "#e6d8b8", e=op(.85)) + path("M450 230 L520 260 L520 450 L450 480 Z", "none", "#f0e8d4", 8)
    hs = (1.5, -1)
    b += horse(1010, 830, 1.55, -1, "#6a3c24")
    ak = akhilla(1010, 830, 1.0, -1, sit=True, arm=[(60, -10), (110, -78)], arm2=[(-4, 60), (10, 100)]) if False else ""
    b += g(man(0, 0, 1, 1, coat="#1e1c22", trousers="#16141a", hair="#2a1c14", style="short", beard=("#2a1c14", 40), wide=1.55, tall=1.04, sit=True, arm=[(60, -20), (118, -92)], arm2=[(-4, 60), (10, 100)]), 1010, 700, 1.15 * 1.18 * .7 + .3, -1)
    px, py = b12_pt(1010, 700, 1.15 * 1.18 * .7 + .3, -1, 118, -222 - 92)
    b += g(ell(0, 0, 20, 13, "#b88a52") + circ(16, -8, 10, "#a87842") + path("M12 -16 L20 -30 L24 -14 Z", "#6a4a2a") + circ(20, -9, 2, INK), px + 6, py - 6, 1.1, -1)
    return b


def gate_embrace():
    b = vgrad(0, 0, W, 520, "#3a4a7a", "#e0986a", "#f4cc88") + hill(500, "#4a5a64", 14, 18) + b12_snow(560, 12)
    b += house(1200, 580, 1.1, "#c8bca0", "#4a6a50", lit=True) + glow(1200, 480, 500, "#ffc873", .25)
    b += fence(0, 460, 620) + rect(300, 330, 14, 290, "#3a2a1c") + rect(100, 330, 14, 290, "#3a2a1c") + rect(100, 330, 214, 20, "#3a2a1c") + circ(200, 470, 14, "#17121a", 'stroke="#6a5a4a" stroke-width="5"')
    b += path("M0 900 L0 700 C600 690 1000 700 1600 720 L1600 900 Z", "#b9c4d4", e=op(.9))
    b += tarantass(840, 840, 1.9) + horse(1420, 800, .95, 1, "#4a2e1e")
    b += tuberozov(930, 860, .95, -1, sit=True, arm=[(10, 40), (-52, 70)], arm2=[(20, 80), (-30, 90)]) + akhilla(640, 860, .95, 1, arm=[(40, 30), (84, 8)], arm2=[(30, 50), (70, 18)])
    b += dwarf(420, 880, 1.7, 1, arm=[(20, 50), (36, 18)]) + g(ell(0, 0, 22, 12, "#c8b090") + circ(18, -8, 10, "#b8a080") + path("M12 -16 L18 -26 L22 -14 Z", "#7a6a50"), 560, 880, 1.2, 1)
    return b


def editorial_office():
    b = wall("#7a7a6a", "#6a6a5a", "#3a2a20", 640) + window(1180, 120, 260, 340, ("#4a5a8a", "#e0a870"), rain=False, curtain=None, garden=False)
    b += rect(60, 90, 330, 520, "#3a2616") + "".join(rect(76 + (i % 5) * 62, 106 + (i // 5) * 100, 50, 84, ["#6a2a2a", "#2a4a5a", "#8a6a2a", "#3a3a5a", "#5a3a2a"][(i * 2) % 5]) for i in range(20))
    b += b12_papers(540, 600, 8, 5) + b12_papers(1000, 610, 7, 6) + rug(800, 850, 640, "#3a3a4a")
    b += varnava(620, 790, 1.35, 1, sit=True, seat="#4a2e1c", arm=[(30, 70), (100, 120)], arm2=[(0, 60), (70, 120)]) if False else ""
    b += varnava(620, 800, 1.3, 1, sit=True, arm=[(30, 80), (110, 126)], arm2=[(0, 60), (70, 130)])
    b += b12_desk(900, 620, 700) + b12_papers(780, 612, 5, 8) + lamp(1040, 620, .9, "#d89a40") + g(rect(-14, -70, 28, 70, "#2a3a2a", 4), 1130, 622, 1.0) + glow(900, 500, 560, "#ffc873", .3)
    b += akhilla(1340, 850, 1.1, -1, arm=[(10, 70), (-30, 110)], arm2=[(-14, 60), (-4, 112)])
    return b


def samovar_talk():
    b = b12_room("#5a4a36", "#4e3e2c", "#2a1c12", 640, icon=True) + rect(1100, 120, 320, 440, "#2e2018") + "".join(rect(1100 + i * 80, 120, 8, 440, "#1a1010") for i in range(1, 4)) + rect(1100, 330, 320, 12, "#1a1010")
    b += rug(800, 850, 700, "#4a2c30") + glow(800, 420, 700, "#ffc873", .35)
    b += akhilla(520, 860, 1.05, 1, sit=True, seat="#4a2e1c", arm=[(30, 70), (90, 36)], arm2=[(10, 80), (70, 126)])
    b += tuberozov(1120, 860, 1.05, -1, sit=True, seat="#4a2e1c", arm=[(10, 70), (-60, 96)], arm2=[(14, 70), (-24, 110)])
    b += g(table(0, 0, 420, 170, "#7a5a3a"), 820, 600, 1.0) + samovar(840, 612, 1.1) + cup(700, 606) + cup(980, 606) + plate(740, 618, "#c89048", .7)
    return b


def flact_dispute():
    b = b12_room("#5a4a36", "#4e3e2c", "#2a1c12", 640, icon=True) + lamp(1350, 560, 1.0, "#c8603c") + rect(1260, 560, 180, 20, "#4a2e1c") + rect(1274, 580, 20, 200, "#4a2e1c") + rect(1410, 580, 20, 200, "#4a2e1c")
    b += glow(800, 400, 700, "#ffc873", .3) + rug(800, 860, 700, "#4a2c30")
    b += akhilla(520, 900, 1.35, 1, arm=[(20, 90), (30, 120)], arm2=[(-4, 60), (56, 84)], tilt=-6) + tuberozov(1030, 900, 1.35, -1, arm=[(-14, 40), (-50, -60)], arm2=[(-8, 62), (-20, 110)])
    b += circ(640, 790, 6, "#17121a") if False else ""
    return b


def prostrations_snow():
    b = starsky(11, 80, 560, "#0a0e2a", "#2a3460") + moon(1180, 150, 58) + hill(540, "#2a3450", 21, 18) + b12_snow(560, 21)
    b += b12_church_tower(1200, 600, .9, "#8a90a8") + rect(0, 620, W, 10, "#24283e", 0, op(.5))
    b += path("M0 560 L1600 560", "none", "#3a3e50", 8) + "".join(rect(x, 520, 10, 50, "#3a3e50") for x in range(0, 1600, 54))
    b += tree(220, 700, 400, leaf=("#2a3a4a", "#344454", "#223240"), seed=5) + tree(1500, 720, 380, leaf=("#2a3a4a", "#344454", "#223240"), seed=6)
    b += rect(30, 520, 300, 200, "#5a5a68") + path("M10 530 L180 440 L350 530 Z", "#3a3e50") + rect(60, 640, 250, 70, "#7a7a88") + rect(90, 600, 160, 50, "#5a5a68")
    b += tuberozov(190, 800, 1.2, 1, sit=True, coat="#6a6a70", arm=[(10, 70), (50, 100)], arm2=[(0, 66), (30, 114)]) if False else ""
    b += g(chair(0, 0, 1, "#3a3a46", 1), 150, 740, 0.01)
    b += tuberozov(250, 800, 1.1, 1, sit=True, coat="#706c72", arm=[(14, 70), (40, 110)], arm2=[(4, 66), (34, 116)])
    b += ell(780, 790, 330, 40, "#d0d8e8") + ell(860, 800, 420, 50, "#c8d0e0", op(.5))
    b += b12_bow(akhilla, 780, 880, 1.25, 52, flip=1, coat="#1e1c22") + ell(880, 876, 130, 30, "#dde4f0", op(.9)) + ell(760, 880, 160, 40, "#dde4f0", op(.9))
    b += b12_flakes(2, 16, .5) if False else ""
    return b


def sickbed():
    b = wall("#7a6a52", "#6a5a42", "#3a241a", 640) + window(1160, 140, 240, 320, ("#4a5a8a", "#a8b4d0"), rain=False, curtain="#5a3a4a", garden=False) + b12_icon(400, 260, 1.6)
    b += rug(800, 850, 700, "#4a2c30") + glow(700, 520, 600, "#ffc873", .25)
    b += bed(620, 760, 1.6, quilt="#6a2c34")
    b += head(472, 540, "#ece8e0", "long", beard=("#d4d0cc", 96))
    b += path("M440 600 L650 590 L700 640 L440 650 Z", "#e6dfcf") if False else ""
    b += g(chair(0, 0, 1.4, "#4a2e1c"), 1020, 860, 1.0, -1) + akhilla(1040, 860, 1.1, -1, sit=True, arm=[(40, 76), (-40, 96)], arm2=[(10, 80), (-20, 120)])
    b += g(table(0, 0, 130, 120, "#7a5a3a"), 1250, 740, 1.0) + cup(1230, 740) + rect(1260, 700, 18, 40, "#6a8aa0", 4) + candle(1290, 740, .7)
    return b


def last_confession():
    b = wall("#5a4a3a", "#4a3a2c", "#2a1a12", 640) + b12_icon(1250, 250, 1.8) + glow(1250, 300, 380, "#ff7a3a", .25) + rug(800, 860, 700, "#3a2830")
    b += bed(720, 780, 1.7, quilt="#5a2a30") + head(516, 556, "#ece8e0", "long", beard=("#d4d0cc", 96))
    b += zakhary(330, 860, 1.7, 1, tilt=14, arm=[(30, 50), (80, 36)], arm2=[(20, 70), (70, 90)]) + path("M310 640 L350 640 L352 780 L316 780 Z", "#c9a24a", e=op(.9)) if False else ""
    b += zakhary(360, 860, 1.65, 1, tilt=14, arm=[(30, 50), (84, 34)], arm2=[(10, 70), (50, 100)])
    b += path("M338 596 C348 640 350 700 340 760", "none", "#c9a24a", 12) + path("M338 596 C348 640 350 700 340 760", "none", "#7a1a2a", 5)
    b += candle(1060, 740, 1.0) + g(table(0, 0, 150, 120, "#6a4a2a"), 1060, 740, 1.0)
    b += g(rect(-20, -90, 40, 90, "#4a2e1c") , 1300, 860, 1.0) if False else ""
    b += akhilla(1340, 880, 1.2, -1, sit=True, seat="#3a2a1c", tilt=22, arm=[(30, 70), (10, 20)], arm2=[(10, 60), (30, 14)])
    return b


def death():
    b = wall("#5a4a3a", "#4a3a2c", "#2a1a12", 640) + glow(800, 420, 800, "#ffc873", .3) + b12_icon(300, 220, 1.6) + rug(800, 870, 760, "#3a2830")
    b += bed(800, 800, 2.0, quilt="#5a2a30") + head(560, 540, "#ece8e0", "long", beard=("#d4d0cc", 96)) + path("M500 540 L560 540", "none", INK, 0)
    b += b12_bow(akhilla, 1070, 880, 1.15, 62, flip=-1, arm=[(30, 60), (-60, 40)], arm2=[(20, 70), (-40, 120)])
    b += zakhary(330, 880, 1.8, 1, arm=[(30, 40), (70, 0)], arm2=[(10, 70), (30, 112)]) + glow(1000, 420, 200, "#fff0c0", .15)
    b += candle(1360, 700, 1.1) + g(table(0, 0, 150, 120, "#6a4a2a"), 1360, 700, 1.0)
    return b


def reading_gospel():
    b = rect(0, 0, W, 900, "#14100e") + wall("#2a1e18", "#241a14", "#1a100c", 680) + b12_icon(800, 260, 2.2) + glow(800, 300, 400, "#ff7a3a", .25)
    b += glow(800, 500, 760, "#ffc873", .3)
    b += b12_cstand(330, 800, 1.0) + b12_cstand(1270, 800, 1.0) + b12_cstand(560, 800, .8, False) + b12_cstand(1060, 800, .8, False)
    b += b12_coffin(780, 790, 1.4) + g(rect(-12, -240, 24, 240, "#3a2a1c") + rect(-70, -250, 140, 20, "#4a3624", 4) + path("M-70 -250 L70 -250 L50 -300 L-50 -300 Z", "#5a4430"), 1200, 800, 1.2)
    b += akhilla(1100, 880, 1.2, -1, coat="#d8cba0", trousers="#e4dcc0", arm=[(10, 40), (-34, 80)], arm2=[(-6, 70), (-4, 120)])
    b += paper_sheet(1170, 548, 70, 50, 14, "#f1ead6") if False else ""
    return b


def dawn_coffin():
    b = vgrad(0, 0, W, 640, "#3a2e3a", "#d8a070") + wall("#4a3a30", "#40322a", "#241610", 680) + rect(1080, 100, 300, 340, "#e8b878") + vgrad(1090, 110, 280, 320, "#f2c488", "#f8e0b0")
    b += rect(1070, 90, 320, 20, "#2a1a14") + rect(1070, 430, 320, 20, "#2a1a14") + line(1230, 100, 1230, 440, "#2a1a14", 8) + glow(1230, 270, 520, "#ffd8a0", .45)
    b += b12_cstand(260, 800, 1.0, False) + b12_cstand(1350, 800, 1.0, False) + glow(260, 560, 160, "#ffc873", .4)
    b += b12_coffin(720, 800, 1.55)
    b += b12_bow(akhilla, 560, 880, 1.25, 42, flip=1, coat="#d8cba0", trousers="#e4dcc0", arm=[(20, 70), (80, 130)], arm2=[(10, 70), (60, 130)]) if False else ""
    b += g(b12_bow(akhilla, 0, 0, 1.0, 36, flip=1, coat="#d8cba0", trousers="#e4dcc0", arm=[(30, 80), (96, 150)], arm2=[(10, 80), (60, 140)]), 560, 880, 1.25, 1)
    b += b12_coffin(720, 800, 1.55) if False else ""
    return b


def funeral_procession():
    b = sky("grey") + hill(430, "#9aa4b0", 31, 18) + b12_snow(500, 31)
    b += "".join(house(x, 520, .9, "#cbc0a4", "#4a6a50") for x in (150, 1050, 1470)) + b12_church_tower(620, 520, 1.0, "#d4cdbc")
    b += path("M0 640 L1600 620 L1600 900 L0 900 Z", "#d0d6e2") + path("M0 700 C500 680 1000 700 1600 690", "none", "#a8b4c8", 6, op(.5))
    # crowd in the back
    for i, x in enumerate((130, 260, 960, 1090, 1220, 1360, 1500)):
        b += (townswoman if i % 2 else townsman)(x, 740 + (i % 3) * 14, .82, 1, **({"dress": "#4a4046"} if i % 2 else {"coat": "#3a3a42"}))
    # procession moving left: priest with cross, banner, coffin bearers
    b += zakhary(420, 800, 1.2, -1, coat="#7a6a50") + g(rect(-4, -380, 8, 330, "#6a4a2a") + rect(-26, -350, 52, 8, "#6a4a2a") + circ(0, -396, 6, GOLD), 330, 800, 1.1)
    for x in (610, 1160):
        b += townsman(x, 800, 1.0, -1, coat="#2a2a32", arm=[(0, 40), (-30, -40)], arm2=[(-10, 40), (-34, -40)])
    b += g(rect(-250, -110, 500, 90, "#6a3a22", 6) + rect(-250, -118, 500, 14, "#c9a24a", 4) + rect(-8, -106, 16, 80, "#c9a24a") + rect(-44, -86, 88, 14, "#c9a24a"), 880, 640, 1.0)
    b += akhilla(780, 860, 1.2, -1, arm=[(0, 70), (-60, 40)], arm2=[(0, 60), (-20, 112)], tilt=10) + dwarf(1000, 860, 1.5, -1) + b12_flakes(5, 30, .6)
    b += natalya(1260, 870, 1.0, -1) if False else ""
    return b


def graveside_speech():
    b = vgrad(0, 0, W, 560, "#868c96", "#c8cacc") + hill(480, "#9aa2ac", 41, 16) + b12_snow(520, 41)
    b += b12_willow(160, 560, 420, 7) + b12_willow(1500, 560, 440, 8) + b12_cross(380, 600, .7) + b12_cross(1260, 590, .7) + b12_cross(1360, 620, .6)
    # crowd behind the grave
    for i, x in enumerate((230, 330, 440, 1010, 1130, 1260, 1390)):
        b += (peasantwoman if i % 2 else townsman)(x, 640 + (i % 2) * 20, .92, 1)
    b += ell(780, 840, 420, 76, "#2a1c14") + ell(780, 826, 380, 56, "#1a0e0a") + ell(560, 850, 190, 30, "#d8dee8", op(.9)) + ell(1000, 850, 190, 30, "#d8dee8", op(.9))
    b += rect(520, 770, 520, 12, "#6a4a2a") if False else ""
    b += peasant(1160, 900, 1.2, -1, coat="#4a3a2a", arm=[(0, 40), (-30, 60)], arm2=[(-10, 60), (-4, 100)]) + peasant(1300, 900, 1.2, -1, coat="#4a3a2a")
    b += zakhary(430, 880, 1.7, 1, coat="#7a6a50", arm=[(40, 20), (90, -60)], arm2=[(6, 70), (30, 112)])
    b += akhilla(700, 900, 1.4, 1, arm=[(50, 40), (110, 0)], arm2=[(10, 60), (40, 94)], tilt=-8)
    b += dwarf(580, 900, 1.9, 1, arm=[(10, 70), (20, 40)]) + b12_flakes(6, 36, .5)
    return b


SCENES_12 = [
    ("V.2", 1, "1201_cemetery_ninth_day", cemetery_ninth_day),
    ("V.2", 17, "1202_dwarf_sickbed", dwarf_sickbed),
    ("V.2", 42, "1203_demanded_petition", demanded_petition),
    ("V.3", 1, "1204_road_home", road_home),
    ("V.3", 13, "1205_akhilla_at_window", akhilla_at_window),
    ("V.3", 26, "1206_town_from_hill", HK.town_from_hill if HK else None),
    ("V.3", 30, "1207_gate_embrace", gate_embrace),
    ("V.4", 1, "1208_empty_bed", HK.empty_bed if HK else None),
    ("V.4", 13, "1209_petersburg_street", HK.petersburg_street if HK else None),
    ("V.4", 15, "1210_editorial_office", editorial_office),
    ("V.4", 18, "1211_samovar_talk", samovar_talk),
    ("V.4", 50, "1212_flact_dispute", flact_dispute),
    ("V.4", 77, "1213_prostrations_snow", prostrations_snow),
    ("V.4", 90, "1214_garden_dawn", HK.garden_dawn if HK else None),
    ("V.5", 1, "1215_sickbed", sickbed),
    ("V.5", 22, "1216_last_confession", last_confession),
    ("V.5", 33, "1217_death", death),
    ("V.6", 1, "1218_house_of_the_dead", HK.house_of_the_dead if HK else None),
    ("V.7", 1, "1219_reading_gospel", reading_gospel),
    ("V.7", 16, "1220_dawn_coffin", dawn_coffin),
    ("V.8", 1, "1221_funeral_procession", funeral_procession),
    ("V.8", 4, "1222_cemetery_gate", HK.cemetery_gate if HK else None),
    ("V.8", 5, "1223_graveside_speech", graveside_speech),
]
if HK is None:
    SCENES_12 = [s for s in SCENES_12 if s[3] is not None]

PART_ART_12 = {"V.2": "1201_cemetery_ninth_day", "V.3": "1206_town_from_hill", "V.4": "1213_prostrations_snow", "V.5": "1215_sickbed",
               "V.6": "1218_house_of_the_dead", "V.7": "1219_reading_gospel", "V.8": "1222_cemetery_gate"}

FIGURES_12 = [
    {"part": "V.2", "after": 44, "art": "1203_demanded_petition", "caption": "Tuberozov writes the \"Demanded Most Humble Petition\"", "caption_ru": "Туберозов пишет «Требуемую покорнейшую просьбу»"},
    {"part": "V.3", "after": 32, "art": "1207_gate_embrace", "caption": "At the gate: Akhilla and Tuberozov embrace in the britzka", "caption_ru": "У ворот: Ахилла и Туберозов обнялись в бричке"},
    {"part": "V.4", "after": 82, "art": "1213_prostrations_snow", "caption": "Night prostrations in the snow of the kitchen garden", "caption_ru": "Ночные поклоны на снегу огорода"},
    {"part": "V.5", "after": 34, "art": "1217_death", "caption": "The death of Archpriest Tuberozov", "caption_ru": "Кончина протопопа Туберозова"},
    {"part": "V.8", "after": 8, "art": "1223_graveside_speech", "caption": "Akhilla's word at the grave", "caption_ru": "Слово Ахиллы над могилой"},
]
