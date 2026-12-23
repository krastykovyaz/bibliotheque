#!/usr/bin/env python3
"""Block 2 of the illustrations of Hadji Murat: chapters IV, V, VI, VII (the night flight, the woodcutting and Hadji Murat's surrender, Vorontsov's house, Avdeev's death)."""
import math
import artlib
from artlib import *
from hmlib import *


# ---------------------------------------------------------------- local helpers
def lying(fn, x, y, s=1.0, flip=1, **k):
    """A man lying on his back, head to the left (flip=-1: head to the right); (x, y) = feet, body along the ground."""
    return f'<g transform="translate({x:.0f} {y:.0f}) scale({s*flip:.3f} {s:.3f}) rotate(-90)">{fn(0, 0, 1, 1, **k)}</g>'


def hadji_white(x, y, s=1.0, flip=1, **k):
    """Hadji Murat in the white cherkeska, a turban on the papakha, gold-trimmed weapons (chapter V)."""
    b = man(x, y, s, flip, **{**dict(coat="#efe9dc", trousers="#2a2220", hair="#5a3a22", style="short", beard=("#7a4a2a", 34), wide=1.0, tall=.98), **k})
    b += g(gazyrs(.98, "#8a6a30") + rect(-30, -150, 70, 8, GOLD) + rect(18, -154, 10, 26, GOLD), x, y, s, flip)
    b += g(path("M-44 -246 C-60 -200 -62 -120 -52 -70 L-30 -90 L-30 -240 Z", "#14100e"), x, y, s, flip)
    return b + g(papakha(.98, "#d9d4c6") + turban(.98, "#f6f2e8"), x, y, s, flip)


def hadji_in(x, y, s=1.0, flip=1, **k):
    return hadji(x, y, s, flip, **k)


def night(o=.45, col="#0a1030"):
    return rect(0, 0, W, H, col, 0, op(o))


def starfield(seed=7, n=90, y1=480, pleiades=None):
    r = R(seed)
    out = "".join(circ(r.uniform(0, W), r.uniform(0, y1), r.uniform(1, 2.8), "#f4ecd8", op(f"{r.uniform(.4, 1):.2f}")) for _ in range(n))
    if pleiades:
        px, py = pleiades
        for dx, dy in ((0, 0), (22, -10), (40, 6), (14, 22), (-16, 14), (-30, -6), (36, -26)):
            out += glow(px + dx, py + dy, 16, "#dfe8ff", .8) + circ(px + dx, py + dy, 3.4, "#ffffff")
    return out


def rifle(x1, y1, x2, y2, w=7):
    return line(x1, y1, x2, y2, "#2a1c14", w) + line(x1 + (x2 - x1) * .55, y1 + (y2 - y1) * .55, x2, y2, "#6a6a6e", w * .6)


def drum(x, y, s=1.0):
    return g(rect(-34, -50, 68, 50, "#cfc8b4", 4) + ell(0, -50, 34, 10, "#e8e2d0") + rect(-34, -40, 68, 6, "#8a3a2a") + rect(-34, -12, 68, 6, "#8a3a2a"), x, y, s)


def bottle(x, y, s=1.0, col="#2f5a3a"):
    return g(rect(-7, -34, 14, 34, col, 3) + rect(-3, -48, 6, 16, col), x, y, s)


def soldier_row(xs, y, s, flip=1, seed=1, **k):
    return "".join(soldier(x, y + (i % 2) * 8, s, flip, **k) for i, x in enumerate(xs))


def tiny_soldier(x, y, s=.3, flip=1):
    return soldier(x, y, s, flip, arm=[(30, 30), (60, 20)])


def far_riders(xs, y, s=.3, flip=1, col="#2a1e18"):
    return "".join(rider(x, y + (i % 3) * 6, s, flip, murid, col) for i, x in enumerate(xs))


def felled_log(x, y, w=260, s=1.0, tilt=0):
    return g(rect(-w / 2, -18, w, 36, "#5a4028", 18) + ell(w / 2, 0, 12, 18, "#c8a26a") + ell(w / 2, 0, 6, 10, "#8a6a40"), x, y, s, 1, f'transform-origin="0 0"') if not tilt else \
        f'<g transform="translate({x} {y}) rotate({tilt}) scale({s})">' + rect(-w / 2, -18, w, 36, "#5a4028", 18) + ell(w / 2, 0, 12, 18, "#c8a26a") + '</g>'


def door_frame(x, y, w, h, col="#2a1a12"):
    return rect(x, y, w, h, col, 3)


def sofa(x, y, w=380, col="#7a3a3a", back="#6a2e30", s=1.0):
    b = rect(-w / 2, -90, w, 56, col, 14) + rect(-w / 2 - 16, -150, w + 32, 80, back, 18) + rect(-w / 2 - 20, -100, 40, 70, back, 16) + rect(w / 2 - 20, -100, 40, 70, back, 16)
    b += rect(-w / 2 + 14, -34, 20, 34, "#2a1a12") + rect(w / 2 - 34, -34, 20, 34, "#2a1a12")
    return g(b, x, y, s)


def pillar_light(x, y, w, h, o=.3):
    return path(f"M{x} {y} L{x+w} {y} L{x+w*1.7:.0f} {y+h} L{x-w*.4:.0f} {y+h} Z", "#ffe6a8", e=op(o))


def tsar_portrait(x, y, w=150, h=200):
    return rect(x, y, w, h, GOLD, 4) + rect(x + 10, y + 10, w - 20, h - 20, "#3a4a44") + circ(x + w / 2, y + h * .38, 26, SKIN2) + path(f"M{x+22} {y+h-12} L{x+22} {y+h*.62} Q{x+w/2} {y+h*.5} {x+w-22} {y+h*.62} L{x+w-22} {y+h-12} Z", "#2a4030") + rect(x + 28, y + h * .6, 20, 8, GOLD) + rect(x + w - 48, y + h * .6, 20, 8, GOLD)


# ================================================================ CHAPTER IV
def p201():
    """The guest room at night: Hadji Murat awake with the pistol, Eldar asleep, Sado crouching with news."""
    b = saklya_wall(640) + carpet_wall(980, 150, 360, 250) + kinzhal_on_wall(1020, 440) + g(path("M-34 0 Q-40 -50 0 -70 Q40 -50 34 0 Z", "#3a2a1e"), 300, 520)
    b += hearth(1380, 650, .8, lit=False) + glow(1380, 590, 160, "#ff7a2a", .55) + ell(1380, 600, 60, 14, "#ff9a3a", op(.8))
    # a niche with a night-light
    b += rect(110, 260, 130, 180, "#2a1c12", 8) + glow(175, 410, 130, "#ffb858", .6) + rect(170, 396, 10, 20, "#f4d9a0") + circ(175, 388, 6, "#ffd04a")
    b += rugs_floor(640)[0:0]
    b += rect(0, 700, W, 200, "#3a2418", 0, op(.55)) + "".join(rect(180 + k * 280, 720, 200, 150, ["#6a2a2a", "#3a4a6a", "#8a6a34"][k % 3], 8, op(.5)) for k in range(5))
    b += night(.38, "#100a1c")
    # red pillows and the sleeping Hadji Murat
    b += rect(520, 640, 180, 60, "#a02a2a", 20) + rect(470, 690, 190, 54, "#8a2222", 20)
    b += hadji(640, 772, 1.18, 1, sit=True, tilt=10, arm=[(20, 70), (40, 100)], arm2=[(-8, 70), (-4, 100)])
    # Eldar lying on his back by the wall, head on the left
    b += lying(man, 520, 808, 1.0, 1, coat="#efe9dc", trousers="#2a2220", hair="#2c3a5a", style="short", arm=[(10, 60), (20, 110)])
    b += glow(1380, 600, 380, "#ff8a30", .25) + glow(175, 410, 260, "#ffb858", .3)
    # Sado crouched by the master of the room, speaking quietly
    b += old_mountaineer(1000, 800, 1.12, -1, sit=True, beard=("#6a4a30", 40), coat="#5a4a3a", arm=[(10, 40), (-34, 56)])
    b += rect(0, 820, W, 80, "#000", 0, op(.15))
    return b


def p202():
    """The aul at night: the minaret, a gathering at the mosque, and Hadji Murat and Eldar riding out into the dark."""
    b = sky("night") + starfield(5, 110, 520) + mountains(640, ("#2a3558", "#222c4c", "#1a2240"), 3)
    b += hill(660, "#1a2238", 4, 20)
    b += aul(1010, 760, 1.25, lit=True, seed=6) + night(.30, "#0a0c28")
    # lanterns and a crowd by the mosque
    for lx, ly in ((1330, 585), (1370, 595), (1295, 600)):
        b += glow(lx, ly, 100, "#ffb858", .6)
    b += "".join(old_mountaineer(1290 + k * 34, 650 + (k % 2) * 6, .27, 1, beard=("#d8d6cc", 40), coat=["#4a4238", "#3a3430", "#5a4a3a"][k % 3]) for k in range(6))
    b += hill(790, "#101830", 9, 16) + rect(0, 800, W, 100, "#0e1428")
    # the road down the slope
    b += path("M1100 800 C800 790 500 820 -40 790 L-40 900 L1100 900 Z", "#2a2a3a", e=op(.6))
    b += boy(150, 878, 1.0, 1)
    b += rider(520, 872, .84, -1, eldar, "#6a3a24") + rider(300, 880, .92, -1, hadji, "#3a2a22")
    b += glow(1000, 660, 500, "#ffb858", .12)
    return b


def p203():
    """The hollow in the forest: the fire is being put out, Khanefi greets Hadji Murat, the horses stand tethered."""
    b = sky("night") + starfield(8, 70, 280)
    b += path("M-40 640 L-40 160 L120 220 L260 90 L340 340 L420 640 Z", "#101a24") + path("M1640 660 L1640 120 L1480 200 L1320 70 L1220 320 L1160 660 Z", "#101a24")
    b += "".join(pine(x, 650 + (x % 3) * 20, 380 + (x % 5) * 30, x, ("#0f2018", "#14281e", "#0b1a12")) for x in (60, 190, 300, 420, 1190, 1310, 1430, 1560, 1010, 140))
    b += rect(0, 640, W, 260, "#16241a") + hill(700, "#1c2c20", 4, 12) + vgrad(0, 700, W, 200, "#1a2a1c", "#0a140e")
    # the tethered horses
    b += horse(260, 770, .62, 1, "#4a3022") + horse(420, 790, .66, 1, "#2a1e18") + horse(1480, 780, .6, -1, "#5a3a26")
    # fire being trampled, murids throwing earth
    b += fire(800, 760, 1.0) + glow(800, 700, 420, "#ff9a3a", .35)
    b += murid(690, 800, 1.0, 1, arm=[(26, 70), (20, 130)]) + gamzalo(900, 800, 1.0, -1, sit=True)
    b += khanefi(1010, 840, 1.15, -1, arm=[(30, 50), (80, 30)])
    b += hadji(1220, 860, 1.12, -1, arm=[(20, 70), (30, 120)])
    b += rifle(1160, 760, 1200, 560) if False else ""
    b += night(.22, "#0a0c28") + glow(800, 700, 420, "#ff9a3a", .22)
    return b


def p204():
    """Hadji Murat prays on his burka beneath the Pleiades, his men dozing at the edge of the clearing."""
    b = sky("night") + starfield(11, 150, 560, (980, 160)) + glow(980, 170, 200, "#9ab4ff", .22)
    b += mountains(720, ("#1a2240", "#141a34", "#0e1228"), 2, snow=False, amp=200)
    b += hill(760, "#0c1220", 5, 16)
    b += "".join(pine(x, 780 + (x % 4) * 14, 300 + (x % 7) * 25, x, ("#0a1812", "#0e1e16", "#08120c")) for x in (60, 170, 270, 1330, 1450, 1560, 1250))
    b += rect(0, 770, W, 130, "#0c140e") + vgrad(0, 770, W, 130, "#10201a", "#060a08")
    # the burka laid out and the praying man
    b += ell(800, 840, 190, 36, "#17110e") + ell(800, 836, 170, 28, "#241a14")
    b += hadji(780, 846, 1.18, 1, burka=True, arm=[(24, 36), (36, -2)], arm2=[(10, 44), (30, 6)])
    b += ell(740, 842, 22, 7, SKIN2) + ell(804, 842, 22, 7, SKIN2)
    b += g(path("M0 0 q20 -26 40 0 L30 8 Z", "#d4b838"), 1100, 850)
    # kumgan (water jug) and sleeping men
    b += g(path("M-14 0 L14 0 L12 -34 L-12 -34 Z", "#b58a42") + rect(-4, -48, 8, 16, "#b58a42") + path("M14 -26 q18 4 4 16", "none", "#b58a42", 5), 1010, 850)
    b += lying(murid, 360, 842, .74, 1, arm=[(10, 60), (20, 100)]) + lying(khanefi, 1360, 850, .74, -1)
    b += horse(1500, 760, .5, -1, "#2a1e18") + horse(200, 790, .5, 1, "#3a2a22")
    b += gamzalo(150, 790, .5, 1, arm=[(30, 60), (60, 70)]) + night(.12, "#08102a")
    return b


def p205():
    """The dream: Hadji Murat and his men gallop through a bright valley towards Shamil's aul."""
    b = vgrad(0, 0, W, H, "#f2c07a", "#fbe6bc") + glow(1180, 250, 520, "#fff0b8", .85) + circ(1180, 250, 70, "#fff6d0")
    b += mountains(560, ("#d8a8a0", "#b88ca0", "#8a7090"), 4, amp=190)
    b += aul(1130, 660, .62, lit=False, seed=9) + hill(690, "#b8b46a", 3, 20) + vgrad(0, 700, W, 200, "#c4be70", "#7e8a48") + tufts(4, 720, 880, 40, "#5a6a34")
    b += mist(690, 60, .35)
    b += rider(1200, 818, .44, 1, murid, "#5a3a26") + rider(1090, 830, .46, 1, khanefi, "#2a1e18")
    b += rider(620, 850, .74, 1, murid, "#6a3a24") + rider(900, 840, .82, 1, eldar, "#4a3022")
    b += rider(440, 880, 1.0, 1, hadji, "#3a2a22") + rider(150, 880, .92, 1, gamzalo, "#6a4a30")
    b += glow(800, 400, 700, "#ffe6a8", .15)
    return b


# ================================================================ CHAPTER V
def p206():
    """Dawn, the woodcutting party: axes ringing in the mist, smoking fires, officers on drums around the bottles."""
    b = sky("grey") + glow(1100, 300, 480, "#fff4d0", .7) + circ(1100, 300, 50, "#fff6e0", op(.8))
    b += forest(560, 7, 12, False, 330) + mist(560, 120, .5, 4)
    b += rect(0, 560, W, 340, "#6a7a50") + vgrad(0, 560, W, 340, "#74845a", "#3e4a30") + tufts(6, 600, 880, 40, "#4e5c3a")
    b += path("M300 600 C700 600 1000 640 1700 620 L1700 700 C1000 700 700 690 200 690 Z", "#8a7452", e=op(.7))     # the road
    b += felled_log(1050, 660, 380, 1, -5) + felled_log(620, 640, 300, .8, 8)
    b += "".join(smoke(x, y, 6, x, "#d8d4cc", .55) + g(path("M-26 0 L26 -4 L16 8 L-18 8 Z", "#2a1a10") + path("M-12 -4 C-18 -30 0 -36 2 -56 C12 -34 18 -24 10 -4 Z", "#ff8a1e"), x, y) for x, y in ((420, 670), (1260, 640)))
    b += soldier(880, 700, .62, 1, arm=[(40, -30), (62, -80)]) + g(line(60, -330, 44, -250, "#5a3a22", 6) + path("M52 -340 l30 14 l-12 20 Z", "#aab0b6"), 880, 700, .62)
    b += soldier(1180, 690, .56, -1, arm=[(40, -30), (62, -80)]) + g(line(60, -330, 44, -250, "#5a3a22", 6) + path("M52 -340 l30 14 l-12 20 Z", "#aab0b6"), 1180, 690, .56, -1)
    b += soldier(300, 760, .72, 1, arm=[(34, 30), (60, 20)]) + soldier(520, 740, .64, -1)
    # the officers around the drums
    b += drum(900, 860, 1.1) + drum(1120, 880, 1.1) + bottle(1000, 884, 1.0) + bottle(1030, 888, .9, "#6a4a22") + rect(980, 880, 24, 3, "#e8e2d0", 0, op(.7))
    b += poltoratsky(880, 836, 1.18, 1, sit=True, seat=None, arm=[(30, 50), (70, 40)]) if False else ""
    b += poltoratsky(1090, 856, 1.12, -1, sit=True, arm=[(22, 60), (40, 100)], arm2=[(-8, 60), (6, 110)])
    b += officer(780, 850, 1.1, 1, sit=True, hair="#7a5a3a", moust="#7a5a3a", cap=True, arm=[(30, 40), (66, 20)])
    b += officer(1300, 850, 1.1, -1, sit=True, coat="#2e4034", hair="#cfa868", moust="#cfa868")
    b += mist(540, 40, .3, 8)
    return b


def p207():
    """The skirmish seen from afar: a line of riflemen at the edge of the wood in white powder smoke, mountaineers in the field, the sun in the fog."""
    b = sky("grey") + glow(1180, 230, 420, "#fff0c0", .8) + circ(1180, 240, 56, "#fff2d0", op(.85))
    b += mountains(470, ("#c0c8d0", "#a0acb8", "#8090a4"), 6, snow=False, amp=120) + mist(470, 100, .6, 3)
    b += rect(0, 500, W, 400, "#6c7c54") + vgrad(0, 500, W, 400, "#7e8c60", "#4a5838") + tufts(3, 540, 860, 40, "#4a5a34")
    # far mountain horsemen
    b += far_riders((260, 340, 430, 500), 575, .17, -1) + far_riders((680, 740), 560, .16, -1)
    for sx, sy in ((260, 560), (420, 580), (600, 565)):
        b += glow(sx, sy, 60, "#ffffff", .6)
    # the skirmish line at the edge of the wood with powder smoke
    b += forest(640, 11, 9, False, 240, 800, W)
    for k, x in enumerate(range(840, 1500, 78)):
        y = 700 + (k % 3) * 22 + (k % 2) * 8
        b += soldier(x, y, .5, -1, arm=[(34, 40), (66, 30)]) + rifle(x - 28, y - 124, x - 80, y - 118, 5)
        b += ell(x - 90, y - 118, 26, 18, "#f2f2ee", op(.85)) + ell(x - 120, y - 140, 36, 22, "#ececea", op(.6))
    # Poltoratsky galloping to the line, the baron running in the smoke
    b += rider(1560, 840, .6, -1, poltoratsky, "#4a2e1c")
    b += officer(1200, 850, .62, -1, hair="#9a8a5a", moust="#9a8a5a", arm=[(26, 50), (50, 90)])
    b += mist(700, 70, .35, 5) + ell(760, 620, 140, 60, "#ececea", op(.6)) + ell(940, 600, 110, 50, "#f2f2ee", op(.5))
    return b


def p208():
    """Vorontsov on his red English stallion, with an adjutant, speaks with Poltoratsky on the forest road; soldiers rest by the road."""
    b = sky("grey") + glow(900, 260, 460, "#fff0c0", .5) + forest(540, 3, 10, False, 340) + mist(540, 120, .5, 2)
    b += rect(0, 540, W, 360, "#74845a") + vgrad(0, 540, W, 360, "#7c8a5c", "#46523a") + path("M-40 700 C500 680 1100 720 1700 700 L1700 800 C1100 810 500 790 -40 800 Z", "#8a7452", e=op(.75))
    # soldiers resting under a tree with Avdeev's group (small, far)
    b += tree(180, 640, 330, seed=3) + soldier(150, 690, .46, 1, arm=[(10, 60), (30, 90)]) + soldier(240, 700, .42, -1) + soldier(300, 690, .42, -1, arm=[(30, 50), (64, 40)])
    b += rider(1050, 810, .76, 1, officer, "#5a3a26", coat="#2e4034") + g("", 0, 0)
    b += rider(1270, 860, .96, -1, vorontsov, "#a8502a")
    b += rider(520, 880, .96, 1, poltoratsky, "#3a2a22", arm=[(40, 20), (78, -20)])
    b += rider(1500, 800, .6, -1, officer, "#2a1e18") + mist(760, 40, .2, 7)
    return b


def p209():
    """Hadji Murat in white on a white-maned horse, with four horsemen, rides up the road to Poltoratsky; Vorontsov waits on the far road."""
    b = sky("day") + glow(500, 200, 520, "#fff6d0", .55) + mountains(500, ("#a8b8cc", "#8898b4", "#6a7a98"), 7, amp=130) + forest(560, 4, 9, False, 280) + mist(560, 90, .45)
    b += rect(0, 570, W, 330, "#6e7e52") + vgrad(0, 570, W, 330, "#76865a", "#44503a") + path("M-40 700 C500 690 1100 720 1700 700 L1700 790 C1100 800 500 790 -40 790 Z", "#8a7452", e=op(.7))
    # Vorontsov and officers far off on the road
    b += rider(1460, 700, .3, -1, vorontsov, "#a8502a") + rider(1520, 706, .26, -1, officer, "#3a2a22") + rider(1380, 706, .26, -1, officer, "#5a3a26")
    # the suite behind Hadji Murat
    b += rider(80, 800, .74, 1, gamzalo, "#4a3022") + rider(300, 820, .8, 1, magoma, "#6a3a24")
    b += rider(520, 830, .86, 1, eldar, "#2a1e18") + horse(500, 804, .62, 1, "#7a5a3a") + rider(560, 850, .7, 1, khanefi, "#3a2a22") if False else ""
    b += rider(520, 850, .84, 1, eldar, "#2a1e18") + rider(740, 832, .8, 1, khanefi, "#3a2a22")
    b += rider(1010, 880, 1.0, 1, hadji_white, "#e8e2d4", arm=[(30, 60), (40, 110)])
    b += rider(1340, 850, .92, 1, poltoratsky, "#3a2a22", arm=[(50, 10), (110, 0)])
    return b


def p210():
    """Vorontsov offers his gloved hand to Hadji Murat; the suite and the staring soldiers on the road to the fortress."""
    b = sky("day") + glow(1250, 200, 400, "#fff0c8", .5) + hill(520, "#8aa07a", 3, 40) + forest(580, 6, 7, False, 260) + mist(580, 80, .35)
    b += rect(0, 590, W, 310, "#6e7e52") + vgrad(0, 590, W, 310, "#76865a", "#44503a") + path("M-40 720 C500 700 1100 740 1700 720 L1700 820 C1100 830 500 810 -40 820 Z", "#8a7452", e=op(.7))
    # soldiers on the verge staring
    b += "".join(soldier(x, 650 + (k % 3) * 18, .42, 1 if x < 800 else -1, arm=[(10, 60), (30, 90)]) for k, x in enumerate((70, 150, 230, 330, 1250, 1350, 1450, 1540)))
    b += rider(1080, 820, .6, -1, gamzalo, "#6a4a30") + rider(1330, 830, .6, -1, magoma, "#6a3a24") + rider(1480, 840, .56, -1, khanefi, "#2a1e18")
    b += rider(1190, 840, .56, -1, eldar, "#2a1e18")
    # the two principals, side by side, head to tail
    b += rider(690, 860, 1.0, 1, vorontsov, "#a8502a", arm=[(40, 40), (116, 38)])
    b += rider(940, 890, 1.0, -1, hadji_white, "#e8e2d4", arm=[(40, 40), (116, 38)])
    return b


# ================================================================ CHAPTER VI
def p211():
    """Vorontsov's house: Hadji Murat dismounts and Marya Vasilyevna with little Bulka welcomes him on the steps; Eldar and the men stand by the horses."""
    b = sky("day") + glow(300, 160, 450, "#fff6d8", .5) + mountains(430, ("#a8b8cc", "#8898b4", "#6a7a98"), 5, amp=130) + hill(500, "#6a8a5a", 3, 24)
    b += tree(160, 620, 380, seed=2) + tree(1480, 640, 420, seed=5, leaf=("#4a6a38", "#5a7a42", "#3a5a2c"))
    b += rect(0, 620, W, 280, "#a89a78") + vgrad(0, 620, W, 280, "#b0a280", "#7a6e52") + path("M0 760 L1600 740 L1600 770 L0 790 Z", "#c8bc9a", e=op(.6))
    b += house(920, 650, 2.0, "#e4d9ba", "#3f6a4a", lit=False)
    b += rect(780, 570, 280, 20, "#8a7a5a") + rect(770, 590, 300, 70, "#b8a888") + rect(760, 650, 320, 16, "#9a8a6a")
    b += marya(960, 600, .86, -1, arm=[(30, 54), (70, 36)], arm2=[(14, 60), (22, 100)]) + boy(1020, 600, .9, -1)
    b += voronts_scene(480, 880, 1.04)
    b += hadji(700, 880, 1.12, 1, arm=[(34, 54), (22, 40)])
    b += horse(1180, 850, .74, -1, "#3a2a22") + horse(1330, 870, .76, -1, "#6a3a24")
    b += murid(1440, 880, .96, -1, arm=[(10, 60), (24, 110)]) + eldar(1250, 888, .96, -1) + soldier(1560, 800, .7, -1)
    return b


def voronts_scene(x, y, s):
    return vorontsov(x, y, s, 1, arm=[(30, 60), (60, 90)])


def salon_bg():
    b = wall("#8a6a5a", "#7a5a4c", "#4a3226", 650)
    b += window(130, 150, 280, 330, ("#cfd8e4", "#f0eee4"), False, 6, "#3a4a6a") + window(1180, 150, 280, 330, ("#cfd8e4", "#f0eee4"), False, 8, "#3a4a6a")
    b += frame(640, 130, 300, 190, "#5a6a58") + rug(800, 800, 560, "#6e2a2c")
    return b


def p212():
    """The drawing room: little Bulka shows the dagger to his stepfather; Hadji Murat on the sofa, Marya beside them."""
    b = salon_bg() + sofa(1000, 760, 480, "#7a3a3a", "#5a2a2c")
    b += hadji(960, 740, 1.16, -1, sit=True, arm=[(24, 60), (56, 40)], arm2=[(10, 60), (40, 76)], tilt=-4)
    b += marya(1230, 728, 1.0, -1, sit=True, arm=[(20, 60), (36, 90)])
    b += boy(790, 780, 1.1, 1, "#8a3a4a") + g(path("M0 0 L8 -3 L60 0 L8 3 Z", "#cfd4d8") + rect(-18, -5, 22, 10, "#5a3a22", 3), 840, 640, 1, 1)
    b += vorontsov(440, 860, 1.12, 1, arm=[(40, 50), (96, 60)])
    b += table(300, 640, 220, 140, "#d8cfba") + cup(250, 636, 1.0) + cup(340, 640, 1.0)
    b += vorontsov(560, 880, 1.12, 1, arm=[(40, 50), (96, 40)]) if False else ""
    return b


def p213():
    """Dinner at the prince's table: Hadji Murat eats only pilaf, Vorontsov shows him the repeater watch, Marya leans in to whisper."""
    b = wall("#7a5a4c", "#6a4a3e", "#3a251c", 640) + window(1250, 140, 240, 300, ("#e8c88a", "#f6e6c0"), False, 4, "#6a2a34")
    b += lamp(800, 380, 1.2, "#e0b068") + g(rect(-4, -200, 8, 140, "#6a5a40"), 800, 380) if False else ""
    b += glow(800, 200, 500, "#ffc873", .45) + line(800, 0, 800, 170, "#3a2a20", 5) + g(path("M-70 0 L70 0 L50 -60 L-50 -60 Z", "#c8603c") + ell(0, 0, 70, 10, "#ffe6a8"), 800, 190)
    b += marya(1280, 700, 1.0, -1, sit=True, seat="#5a2a2c", arm=[(24, 50), (40, 80)])
    b += hadji(900, 700, 1.12, -1, sit=True, seat="#5a2a2c", arm=[(22, 70), (30, 112)])
    b += vorontsov(430, 700, 1.1, 1, sit=True, seat="#5a2a2c", arm=[(44, 20), (96, -14)])
    b += table(800, 620, 1060, 220) + plate(760, 628, "#d8a850", 1.0) + plate(1000, 628, "#c89048", 1.0) + plate(570, 630, "#b8602c", .9) + cup(1120, 630) + cup(430, 636)
    b += samovar(800, 612, .6)
    # the watch with its chain
    b += g(circ(0, 0, 16, "#e6c86a") + circ(0, 0, 11, "#f8f0d8") + path("M0 -16 Q-8 -50 -34 -60", "none", GOLD, 3), 630, 536, 1.0)
    return b


def p214():
    """General Meller-Zakomelsky's study: the angry general faces Vorontsov, who stays calm; Marya enters from the lit drawing room."""
    b = rect(0, 0, W, 660, "#4a5a50") + "".join(rect(x, 0, 6, 660, "#00000018") for x in range(0, W, 120)) + vgrad(0, 660, W, 240, "#3a2a1e", "#160e08")
    b += tsar_portrait(660, 100, 170, 230) + window(160, 120, 250, 330, ("#8a98a8", "#c0c8d0"), False, 7, "#2a3a34")
    b += rect(1180, 130, 280, 520, "#2a1c14", 6) + rect(1196, 146, 248, 504, "#f2d9a0") + pillar_light(1190, 640, 230, 260, .3)
    b += rect(900, 520, 200, 140, "#2a1c14") + rect(880, 500, 240, 26, "#4a3226") + rect(930, 470, 60, 30, "#e8e2d0") + rect(1000, 478, 40, 20, "#cfc8b0")
    b += marya(1320, 800, .96, -1, arm=[(30, 54), (64, 40)]) + woman(1440, 810, .84, -1, dress="#6a6a74", hair="#cfcfcf", style="bun")
    b += kamenev(500, 880, 1.2, 1, coat="#3a3f4a", hair="#7a7a78", moust="#7a7a78", cap=False, arm=[(50, 30), (110, 60)])
    b += vorontsov(840, 880, 1.1, -1, arm=[(20, 70), (24, 120)])
    b += glow(1320, 700, 360, "#ffd88a", .3)
    return b


# ================================================================ CHAPTER VII
def p215():
    """The military hospital ward: a doctor with an orderly looks over the wounded private Avdeev on a plain cot; other cots stand empty."""
    b = rect(0, 0, W, 640, "#d4d0c0") + "".join(rect(x, 0, 6, 640, "#00000010") for x in range(0, W, 100)) + vgrad(0, 640, W, 260, "#8a7658", "#3e3224")
    b += window(120, 120, 220, 300, ("#cfe0ec", "#f2f2ea"), False, 3, None) + window(1230, 120, 220, 300, ("#cfe0ec", "#f2f2ea"), False, 9, None)
    b += pillar_light(120, 440, 220, 420, .18) + pillar_light(1230, 440, 220, 420, .18)
    # far cots
    for cx in (200, 420, 1260, 1440):
        b += rect(cx - 90, 560, 180, 30, "#cfc8b0", 6) + rect(cx - 90, 590, 8, 60, "#3a2e22") + rect(cx + 82, 590, 8, 60, "#3a2e22") + rect(cx - 90, 530, 50, 36, "#e8e4d6", 8)
    b += soldier(1350, 640, .42, -1, sit=True, arm=[(10, 40), (20, 80)]) if False else ""
    # Avdeev's cot (foreground)
    b += rect(520, 720, 560, 40, "#cfc8b0", 8) + rect(520, 760, 12, 90, "#3a2e22") + rect(1068, 760, 12, 90, "#3a2e22")
    b += lying(soldier, 960, 700, 1.0, -1, arm=[(10, 60), (14, 100)], coat="#8a8478") if False else ""
    b += g(ell(0, 0, 70, 22, "#f2eee2"), 580, 690)
    b += lying(man, 900, 706, 1.0, -1, coat="#e4e0d2", trousers="#cfc8b8", hair="#6a4a2a", style="short", moust="#6a4a2a", arm=[(10, 60), (14, 90)])
    b += rect(620, 640, 460, 80, "#7a7468", 18) + path("M620 650 C700 636 900 636 1080 650", "none", "#9a9488", 6)
    b += ell(570, 656, 52, 36, SKIN, "") if False else ""
    # the doctor and the orderly
    b += officer(1180, 880, 1.18, -1, coat="#ece8dc", hair="#8a7a5a", moust="#8a7a5a", cap=False, arm=[(20, 60), (34, 110)])
    b += soldier(400, 880, 1.1, 1, coat="#a8a496", arm=[(20, 60), (40, 100)])
    return b


def p216():
    """Dusk in the ward: a candle in the dying soldier's hand, Panov and Seregin at his side, Poltoratsky with bowed head."""
    b = rect(0, 0, W, 660, "#6a665c") + "".join(rect(x, 0, 6, 660, "#00000018") for x in range(0, W, 100)) + vgrad(0, 660, W, 240, "#3a3024", "#150f0a")
    b += window(1200, 110, 220, 330, ("#4a5a8a", "#a8a4b0"), False, 2, None) + night(.28, "#1a1428")
    b += rect(400, 730, 640, 40, "#8a8470", 8) + rect(400, 770, 12, 100, "#2a2018") + rect(1028, 770, 12, 100, "#2a2018")
    b += g(ell(0, 0, 70, 22, "#e4e0d2"), 470, 700) + lying(man, 830, 716, 1.0, -1, coat="#cfc8b8", trousers="#b8b2a2", hair="#6a4a2a", style="short", moust="#6a4a2a", arm=[(10, 60), (14, 90)])
    b += rect(520, 650, 450, 80, "#7a7468", 18)
    b += candle(760, 664, 1.1) + glow(760, 630, 340, "#ffc873", .5)
    b += soldier(250, 890, 1.14, 1, arm=[(26, 60), (40, 110)]) + soldier(1110, 890, 1.12, -1, arm=[(14, 50), (28, 90)], coat="#7a766a")
    b += poltoratsky(1330, 890, 1.14, -1, arm=[(12, 70), (14, 110)], tilt=8)
    b += glow(760, 640, 260, "#ffc873", .25)
    return b


# ================================================================ extra PDF pictures
def p217():
    """The chase: Hadji Murat gallops down the dark road, the mountaineers of the aul trailing far behind with torches."""
    b = sky("night") + starfield(21, 90, 420) + mountains(600, ("#2a3558", "#222c4c", "#1a2240"), 11) + hill(700, "#141c30", 3, 22)
    b += "".join(pine(x, 740, 300 + (x % 5) * 20, x, ("#0a1812", "#0e1e16", "#08120c")) for x in (1360, 1470, 1570, 1250))
    b += vgrad(0, 740, W, 160, "#101a20", "#060a0c") + path("M1700 770 C1200 760 800 800 -40 800 L-40 900 L1700 900 Z", "#2a2a3a", e=op(.6))
    b += "".join(rider(1200 + k * 52, 740 + (k % 3) * 8, .2, -1, murid, "#2a1e18") + glow(1200 + k * 52, 640, 36, "#ffa040", .6) for k in range(6))
    b += rider(700, 876, 1.0, -1, hadji, "#3a2a22") + rifle(760, 580, 820, 440) + glow(830, 430, 70, "#fff2c8", .5)
    b += night(.2, "#0a0c28")
    return b


def p218():
    """The wounded private sits on the grass in the fog, a greatcoat over his shoulders; his comrades crouch beside him and an officer leans down."""
    b = sky("grey") + forest(500, 4, 10, False, 320) + mist(500, 120, .55, 5) + rect(0, 500, W, 400, "#6c7c54") + vgrad(0, 500, W, 400, "#76865a", "#3e4a30") + tufts(2, 560, 880, 40, "#4a5a34")
    b += smoke(1330, 600, 6, 3, "#d8d4cc", .5) + g(path("M-26 0 L26 -4 L16 8 L-18 8 Z", "#2a1a10"), 1330, 600)
    b += soldier(760, 840, 1.2, 1, sit=True, arm=[(14, 60), (6, 50)], arm2=[(-4, 50), (-30, 20)]) + g(path("M-60 -250 L40 -250 L60 -120 L-70 -120 Z", "#6a665a"), 740, 800, .9)
    b += soldier(460, 880, 1.08, 1, arm=[(30, 50), (62, 60)]) + soldier(1010, 880, 1.06, -1, arm=[(20, 60), (30, 120)])
    b += poltoratsky(1210, 880, 1.15, -1, arm=[(20, 60), (34, 100)], tilt=5)
    b += g(path("M-9 -50 L9 -50 L7 -4 L-7 -4 Z", "#c8c0b0") + rect(-4, -62, 8, 14, "#8a8a8a"), 600, 860, 1.0)
    return b


def p219():
    """Hadji Murat alone in the room that was given to him, dusk at the window, hand at his chin; Eldar waits at the door."""
    b = wall("#7a6a58", "#6a5a4a", "#3a2a1e", 650) + window(1000, 130, 340, 380, ("#5a6a9a", "#e8b890"), False, 12, "#4a3a3a")
    b += rect(150, 560, 480, 120, "#8a3a3a", 16) + rect(150, 520, 480, 60, "#9a4a42", 14) + rect(150, 680, 12, 100, "#2a1a12") + rect(618, 680, 12, 100, "#2a1a12")
    b += rug(760, 820, 520, "#3a4a6a") + lamp(1150, 640, 1.0, "#c8603c", False) if False else rug(760, 820, 520, "#3a4a6a")
    b += hadji(520, 700, 1.2, 1, sit=True, burka=False, arm=[(40, 40), (30, -20)], tilt=6)
    b += glow(1170, 300, 480, "#ffb890", .35)
    b += eldar(1360, 900, 1.1, -1, arm=[(10, 60), (24, 110)]) + rect(1240, 360, 80, 540, "#2a1a12", 4) * 0
    return b


def p220():
    """First grey light in the forest camp: cheerful Khan-Magoma and Bata back from the embassy tell Hadji Murat how the prince received them."""
    b = vgrad(0, 0, W, H, "#7a82aa", "#f2c8a0") + glow(1000, 300, 460, "#fff0c8", .5)
    b += "".join(pine(x, 700 + (x % 4) * 20, 400 + (x % 5) * 40, x, ("#1a2e24", "#22382c", "#142218")) for x in (40, 180, 330, 480, 1280, 1400, 1520, 1620, 900, 1100))
    b += rect(0, 700, W, 200, "#2a3828") + vgrad(0, 700, W, 200, "#34443a", "#1a241a") + mist(690, 80, .35, 2)
    b += horse(1480, 790, .6, -1, "#4a3022") + horse(210, 790, .6, 1, "#2a1e18")
    b += ell(800, 840, 220, 36, "#17110e") + hadji(740, 850, 1.14, 1, sit=True, burka=True, arm=[(24, 60), (36, 100)])
    b += magoma(1080, 880, 1.1, -1, sit=True, arm=[(30, 40), (70, 20)]) + bata(1250, 890, 1.05, -1, arm=[(30, 50), (80, 40)])
    b += lying(murid, 400, 860, .7, 1) + glow(900, 760, 400, "#ffd8a0", .15)
    return b


SCENES = [
    ("IV", 1, "201_guest_room_night"), ("IV", 8, "202_aul_night_flight"), ("IV", 15, "203_hollow_camp"), ("IV", 23, "204_night_prayer"), ("IV", 28, "205_dream_gallop"),
    ("V", 1, "206_woodcutting_dawn"), ("V", 4, "207_skirmish_smoke"), ("V", 8, "208_vorontsov_road"), ("V", 36, "209_hadji_murat_arrives"), ("V", 40, "210_handshake_road"),
    ("VI", 1, "211_house_welcome"), ("VI", 5, "212_bulka_dagger"), ("VI", 21, "213_dinner_watch"), ("VI", 36, "214_meller_study"),
    ("VII", 1, "215_hospital_ward"), ("VII", 10, "216_candle_bedside"),
]
FUNCS = {"201_guest_room_night": p201, "202_aul_night_flight": p202, "203_hollow_camp": p203, "204_night_prayer": p204, "205_dream_gallop": p205,
         "206_woodcutting_dawn": p206, "207_skirmish_smoke": p207, "208_vorontsov_road": p208, "209_hadji_murat_arrives": p209, "210_handshake_road": p210,
         "211_house_welcome": p211, "212_bulka_dagger": p212, "213_dinner_watch": p213, "214_meller_study": p214, "215_hospital_ward": p215, "216_candle_bedside": p216,
         "217_chase_night": p217, "218_avdeev_fog": p218, "219_hadji_alone": p219, "220_khan_magoma_dawn": p220}
ALT = {
    "201_guest_room_night": "Night in a mountain guest room: Hadji Murat sits up on red pillows with his pistol, young Eldar sleeps on the floor, and the host Sado crouches to speak quietly.",
    "202_aul_night_flight": "A starlit mountain village with a minaret and a crowd gathering with lanterns, while Hadji Murat and Eldar ride away along the dark road.",
    "203_hollow_camp": "In a dark forest hollow his murids stamp out a campfire as Hadji Murat arrives and Khanefi steps forward to greet him; horses stand tethered to trees.",
    "204_night_prayer": "Under a sky full of stars and the Pleiades, Hadji Murat prays on his spread burka in a forest clearing while his men sleep nearby.",
    "205_dream_gallop": "A golden dream: Hadji Murat and his murids gallop across a sunlit valley towards a distant mountain village under a glowing sun.",
    "206_woodcutting_dawn": "Misty dawn in the Chechen forest: soldiers with axes fell trees by the smoking fires while young officers sit on drums with bottles and talk.",
    "207_skirmish_smoke": "From afar, a line of Russian riflemen at the forest edge in white powder smoke, mountain horsemen in the misty field, and Poltoratsky galloping to the line.",
    "208_vorontsov_road": "Prince Vorontsov on his red English stallion, with an adjutant, talks to Poltoratsky on the forest road, soldiers resting under a tree behind.",
    "209_hadji_murat_arrives": "Hadji Murat in a white cherkeska on a white-maned horse rides up the road with four horsemen behind him, while Poltoratsky welcomes him and the prince waits far ahead.",
    "210_handshake_road": "Vorontsov extends his gloved hand to Hadji Murat as they ride side by side, murids behind them and soldiers staring from the roadside.",
    "211_house_welcome": "At the governor's house Hadji Murat dismounts and the princess in a pale-blue gown with little Bulka greets him on the porch, his men holding the horses.",
    "212_bulka_dagger": "In the drawing room, little Bulka shows his stepfather Vorontsov the dagger that Hadji Murat gave him, while Hadji Murat sits quietly on the sofa beside the princess.",
    "213_dinner_watch": "At the prince's dinner table Vorontsov holds out his repeater watch as a gift to Hadji Murat, who eats only pilaf, and the princess smiles beside them.",
    "214_meller_study": "In General Meller-Zakomelsky's study the angry general faces calm Prince Vorontsov, while the princess and the general's wife come in from the lit drawing room.",
    "215_hospital_ward": "A plain military hospital ward: a doctor and an orderly stand by the cot of the wounded soldier Avdeev, with empty cots and tall windows behind.",
    "216_candle_bedside": "At dusk in the hospital, comrades Panov and Seregin and Lieutenant Poltoratsky stand by Avdeev's cot, a lit candle glowing in his hand.",
    "217_chase_night": "Hadji Murat gallops alone down a dark mountain road under the stars, rifle raised to the sky, while torch-bearing villagers trail far behind.",
    "218_avdeev_fog": "In the forest fog a wounded soldier sits on the grass with a greatcoat over him while comrades and Poltoratsky stand around him.",
    "219_hadji_alone": "Alone in the room given to him, Hadji Murat sits thoughtful on a divan at dusk, hand at his chin, while Eldar waits at the door.",
    "220_khan_magoma_dawn": "At first light in the forest camp, cheerful Khan-Magoma and Bata tell Hadji Murat about their visit to the prince, horses tethered behind.",
}
FX = {"201_guest_room_night": "flicker", "203_hollow_camp": "flicker", "213_dinner_watch": "flicker", "216_candle_bedside": "flicker"}
FOCUS = {
    "201_guest_room_night": [[0.42, 0.78], [0.62, 0.86], [0.85, 0.7]],
    "204_night_prayer": [[0.5, 0.74], [0.61, 0.18], [0.3, 0.88]],
    "209_hadji_murat_arrives": [[0.63, 0.7], [0.4, 0.8], [0.85, 0.75]],
    "210_handshake_road": [[0.5, 0.72], [0.6, 0.8], [0.3, 0.75]],
    "212_bulka_dagger": [[0.5, 0.72], [0.62, 0.78], [0.3, 0.8]],
    "213_dinner_watch": [[0.4, 0.62], [0.55, 0.65], [0.78, 0.6]],
    "216_candle_bedside": [[0.47, 0.76], [0.2, 0.72], [0.8, 0.7]],
}
PART_ART = {"IV": "204_night_prayer", "V": "209_hadji_murat_arrives", "VI": "212_bulka_dagger", "VII": "216_candle_bedside"}
FIGS = [
    ("217_chase_night", "The night chase", "Ночная погоня"),
    ("218_avdeev_fog", "Avdeev in the fog", "Авдеев в тумане"),
    ("219_hadji_alone", "Alone in the prince's house", "Один в доме князя"),
    ("220_khan_magoma_dawn", "Khan-Magoma's report", "Рассказ Хана-Магомы"),
]
