"""Dark Avenues, illustrator 1: stories I-VI (Dark Avenues, The Caucasus, Ballad, Styopa, Muza, A Late Hour)."""
import math
from props import *
from cast import stars, moon

# ================================================================ shared helpers
def cloudbank(seed, y0, y1, n, cols, rx=(120, 300), ry=(30, 70), o=1.0, x0=-100, x1=W + 100):
    r = R(seed)
    return "".join(ell(r.uniform(x0, x1), r.uniform(y0, y1), r.uniform(*rx), r.uniform(*ry), r.choice(cols), op(f"{o:.2f}")) for _ in range(n))


def lightning(x, y, seed, length=520, col="#ff6a5a", core="#fff2ea", w=7):
    r = R(seed)
    pts = [(x, y)]
    cx, cy = x, y
    while cy < y + length:
        cx += r.uniform(-46, 46)
        cy += r.uniform(40, 80)
        pts.append((cx, cy))
    d = "M" + " L".join(f"{a:.0f} {b:.0f}" for a, b in pts)
    out = path(d, "none", col, w * 2.6, op(.35)) + path(d, "none", col, w) + path(d, "none", core, w * .4)
    for k in (2, 4):
        if k < len(pts):
            bx, by = pts[k]
            bd = f"M{bx:.0f} {by:.0f} L{bx + r.uniform(-90, 90):.0f} {by + r.uniform(50, 100):.0f} L{bx + r.uniform(-120, 120):.0f} {by + r.uniform(110, 170):.0f}"
            out += path(bd, "none", col, w * .6) + path(bd, "none", core, w * .2)
    return out


def cypress(x, base, h, col="#10181a", w=None):
    w = w or h * .13
    return path(f"M{x} {base} C{x-w*1.6:.0f} {base-h*.35:.0f} {x-w:.0f} {base-h*.8:.0f} {x} {base-h} C{x+w:.0f} {base-h*.8:.0f} {x+w*1.6:.0f} {base-h*.35:.0f} {x} {base} Z", col)


def wheel(x, y, r, col="#2a1e18", spokes=10, w=None):
    w = w or max(3, r * .1)
    b = circ(x, y, r, "none", f'stroke="{col}" stroke-width="{w*1.4:.1f}"') + circ(x, y, r * .16, col)
    for k in range(spokes):
        a = math.pi * 2 * k / spokes
        b += line(x, y, x + math.cos(a) * r, y + math.sin(a) * r, col, w * .6)
    return b


def cap(x, y, s=1.0, flip=1, tall=1.0, col="#2a2622", dx=6):
    """A peaked cap on a man drawn by man() with the same x, y, s, flip, tall."""
    hy = -262 * tall - 40
    return g(path(f"M{dx-27} {hy-12} C{dx-30} {hy-50} {dx+30} {hy-50} {dx+27} {hy-12} Z", col) + path(f"M{dx+10} {hy-12} L{dx+44} {hy-8} L{dx+10} {hy-4} Z", col)
             + rect(dx - 27, hy - 14, 54, 6, "#00000055"), x, y, s, flip)


def hat_f(x, y, s=1.0, flip=1, col="#7a7a80", dx=5, hy=-290):
    """A small round hat on a woman drawn by woman()."""
    return g(ell(dx, hy - 20, 34, 9, col) + path(f"M{dx-24} {hy-22} C{dx-26} {hy-58} {dx+26} {hy-58} {dx+24} {hy-22} Z", col) + rect(dx - 24, hy - 28, 48, 6, "#00000040"), x, y, s, flip)


def back_fig(x, y, s=1.0, coat="#3a3a4a", hair="#7a3a22", dress=False, sit=True, hat=None):
    """A person seen from behind, sitting on a stool (no face); hip at -100."""
    b = ""
    if dress:
        b += path("M-44 -96 C-60 -40 -70 -10 -76 0 L76 0 C70 -10 60 -40 44 -96 Z", coat)
    else:
        b += rect(-34, -110, 68, 112, coat, 14)
    b += path("M-40 -104 C-48 -190 -40 -226 -22 -236 L22 -236 C40 -226 48 -190 40 -104 Z", coat)
    b += path("M-40 -190 C-70 -170 -62 -120 -40 -116", "none", coat, 24) + path("M40 -190 C70 -170 62 -120 40 -116", "none", coat, 24)
    b += rect(-9, -252, 18, 22, SKIN2)
    b += ell(0, -284, 25, 31, hair) + (path("M-24 -276 C-30 -250 -14 -236 0 -240 C14 -236 30 -250 24 -276 Z", hair, e=op(.9)) if dress else "")
    if hat:
        b += hat
    return g(b, x, y, s)


def pane_frost(x, y, w, h, seed, col="#dfe8f2"):
    r = R(seed)
    b = ""
    for _ in range(26):
        cx, cy = r.uniform(x, x + w), r.uniform(y, y + h)
        a = r.uniform(0, 6.28)
        for k in range(3):
            aa = a + k * 2.1
            b += line(cx, cy, cx + math.cos(aa) * r.uniform(20, 60), cy + math.sin(aa) * r.uniform(20, 60), col, 2, op(f"{r.uniform(.2, .55):.2f}"))
    # frost along the edges
    b += rect(x, y, w, 26, col, 0, op(.35)) + rect(x, y + h - 30, w, 30, col, 0, op(.45)) + rect(x, y, 22, h, col, 0, op(.3)) + rect(x + w - 22, y, 22, h, col, 0, op(.3))
    return b


def puddles(seed, y0, y1, n, col, sky, w=W):
    r = R(seed)
    out = ""
    for _ in range(n):
        x, y = r.uniform(0, w), r.uniform(y0, y1)
        k = (y - y0) / (y1 - y0 + 1)
        out += ell(x, y, 40 + 150 * k * r.uniform(.5, 1), 5 + 20 * k, col) + ell(x, y - 1, 30 + 120 * k, 3 + 13 * k, sky, op(.75))
    return out


# ================================================================ I  DARK AVENUES
def nikolai(x, y, s=1.0, flip=1, greatcoat=False, **k):
    # a slender old general: grey hair, white moustaches; grey Nicholas greatcoat or an uniform tunic
    return man(x, y, s, flip, coat="#575d68" if greatcoat else "#323c52", hair="#cfcfd0", style="short", moust="#ecebe8", wide=.9, tall=1.04, **k)


def nadezhda(x, y, s=1.0, flip=1, **k):
    return woman(x, y, s, flip, dress="#8a1f26", hair="#1a1214", style="bun", wide=1.2, **k)


def peasant_house(x, y, s=1.0, rain_=True):
    """A long low inn-house: whitewashed log wall, thatched/boarded roof, a porch with a post."""
    b = rect(-480, -190, 960, 190, "#c9bfa4") + rect(-480, -34, 960, 34, "#8c7e64") + path("M-520 -186 L-420 -300 L420 -300 L520 -186 Z", "#5a4a34") + path("M-520 -186 L520 -186 L520 -170 L-520 -170 Z", "#3a2e22")
    for dx in (-380, -250, 150, 290, 400):
        b += rect(dx, -140, 56, 70, "#33323c") + rect(dx - 5, -148, 66, 10, "#8c7e64") + line(dx + 28, -140, dx + 28, -70, "#c9bfa4", 4) + rect(dx, -140, 56, 70, "#9ab0c0", 0, op(.18))
    b += rect(-60, -200, 150, 26, "#6a5a40") + rect(-50, -174, 8, 174, "#6a5a40") + rect(76, -174, 8, 174, "#6a5a40")
    b += rect(-48, -120, 120, 120, "#3a2c20") + rect(-44, -116, 112, 116, "#4a3828") + glow(10, -80, 150, "#ffc873", .45) + rect(-60, 0, 150, 18, "#8a7a5a")
    b += rect(-100, -240, 36, 56, "#a89a80") + rect(-108, -250, 52, 14, "#6a5a40")   # chimney
    return g(b, x, y, s)


def tarantass(x, y, s=1.0, flip=1, hood=True, mud="#4a3a28"):
    b = ""
    b += path("M-190 -150 C-200 -110 -170 -84 -120 -84 L150 -84 C196 -84 214 -110 206 -150 Z", "#26302e") + rect(-190, -158, 400, 12, "#3a4642")
    b += path("M-60 -150 L-60 -190 L120 -190 L130 -150 Z", "#2a3432") + rect(130, -214, 74, 66, "#2a3432")   # driver's box
    if hood:
        b += path("M-186 -150 C-190 -270 -90 -310 20 -250 L40 -150 Z", "#201a16") + path("M-186 -150 C-170 -250 -90 -286 4 -240", "none", "#4a3e34", 6)
    b += wheel(-120, -66, 66, "#20201c", 12) + wheel(120, -52, 52, "#20201c", 10)
    b += ell(-120, -8, 82, 12, mud, op(.9)) + ell(120, -4, 66, 10, mud, op(.9)) + path("M-186 -100 C-120 -80 100 -76 196 -100 L196 -84 L-186 -84 Z", mud, e=op(.75))
    b += path("M206 -92 L380 -112", "none", "#3a2a20", 10) + path("M206 -78 L380 -96", "none", "#3a2a20", 10)
    return g(b, x, y, s, flip)


def horse_row(x, y, s, flip, cols=("#6a3c24", "#3a2a24", "#8a6a44")):
    """A troika: three horses, one slightly ahead of the other (facing right when flip=1)."""
    b = ""
    for i, (dx, dy, k, c) in enumerate(((60, -26, .92, cols[2]), (-30, 14, 1.0, cols[0]), (110, 40, .96, cols[1]))):
        b += horse(dx, dy, k, 1, c)
    return g(b, x, y, s, flip)


def pic_01a():
    b = vgrad(0, 0, W, 520, "#8e979b", "#bcc0bb") + cloudbank(11, 40, 380, 14, ["#7f888d", "#a4aaa9", "#6f787d"], (180, 380), (40, 80), .7)
    b += hill(470, "#7a7a62", 12, 14) + hill(500, "#6a6a52", 13, 12)
    b += tree(120, 520, 330, "#2a2018", ("#6a5a2a", "#8a6a2c", "#5a4e26"), 14) + tree(1500, 520, 290, "#2a2018", ("#7a5a2a", "#6a5a2a", "#8a6a34"), 15)
    b += vgrad(0, 500, W, 400, "#5a4a36", "#2a2018")
    b += path("M0 700 C300 640 800 610 1600 600 L1600 650 C1000 670 500 730 0 780 Z", "#3a2e24", e=op(.7))
    b += puddles(16, 560, 890, 14, "#2c2622", "#8a9090")
    # ruts leading away
    b += path("M300 900 C500 760 760 640 960 560", "none", "#1a1410", 20, op(.6)) + path("M520 900 C660 780 840 660 1000 570", "none", "#1a1410", 16, op(.6))
    b += peasant_house(1060, 560, .9)
    b += horse_row(380, 830, .8, -1)
    b += tarantass(900, 830, .9, -1)
    b += man(850, 690, .62, -1, coat="#4a4238", hair="#14110f", style="short", beard=("#14110f", 34), wide=1.25, sit=True) + cap(850, 690, .62, -1, 1.0, "#2a2622")
    b += man(1130, 790, .72, 1, coat="#575d68", hair="#cfcfd0", style="short", moust="#ecebe8", wide=.9, tall=1.04)
    b += rain(17, 160, .4, "#d5dde6")
    b += rect(0, 0, W, H, "#3a4650", 0, op(.12))
    return b


def pic_01c():
    b = wall("#8a7352", "#7a6444", "#4a3022", 700)
    b += rect(0, 0, W, 320, "#d9d0b8", 0, op(.0))
    b += window(120, 150, 300, 300, ("#a9b0b4", "#cfd2cc"), rain=False, curtain="#a89a82", garden=False)
    # icon corner, left of centre
    b += g(icons(0, 0, 1.0), 560, 360, 1.5) + glow(560, 330, 200, "#ffc873", .35)
    b += stove(1350, 700, 1.3) + rect(1250, 560, 200, 10, "#8a8a82", 0, op(.0))
    b += table(700, 560, 480, 190, "#f0e8d2") + samovar(780, 560, 1.0) + cup(660, 560) + cup(600, 548, .8) + plate(900, 560, "#c8903c", .5)
    # bench by the table
    b += rect(430, 640, 150, 18, "#9a7c52") + rect(440, 656, 14, 80, "#7a5c38") + rect(556, 656, 14, 80, "#7a5c38")
    # the general standing by the table
    b += nikolai(470, 800, 1.2, 1, greatcoat=False, arm=[(20, 70), (50, 100)])
    # the door and the woman
    b += rect(1000, 150, 220, 560, "#120c10") + rect(988, 138, 244, 14, "#3a2216") + rect(988, 138, 14, 574, "#3a2216") + rect(1218, 138, 14, 574, "#3a2216")
    b += rect(1010, 160, 200, 540, "#2a1c18") + glow(1110, 420, 280, "#e8a85a", .28)
    wf = woman(0, 0, 1.0, 1, dress="#8a1f26", hair="#1a1214", style="back", wide=1.15, arm=[(-10, 70), (-4, 112)], arm2=[(-14, 66), (-18, 108)])
    b += path("M-80 0 C-60 -50 -40 -90 -22 -154 L22 -154 C34 -86 52 -40 82 0 Z", "#1a1618")  # skirt over
    b += ""
    b += g(wf + path("M-70 0 C-48 -50 -38 -100 -22 -140 L22 -140 C34 -90 48 -44 74 0 Z", "#1a1618") + ell(-14, -2, 24, 9, "#8a1f26") + ell(30, -2, 24, 9, "#8a1f26"), 1110, 706, 1.12)
    b += glow(560, 560, 300, "#ffd89a", .15)
    return b


def pic_01e():
    b = vgrad(0, 0, W, 520, "#5e6670", "#d7b27a") + cloudbank(21, 60, 420, 12, ["#4e5560", "#6e6a6c", "#8a7a74"], (200, 420), (40, 90), .85)
    b += glow(800, 470, 520, "#ffe0a0", .8) + circ(800, 478, 44, "#fff0cc", op(.9))
    b += rect(0, 440, W, 40, "#e8c890", 0, op(.35))
    b += vgrad(0, 478, W, 422, "#6a5030", "#2e2218") + hill(480, "#5a4a2c", 22, 6)
    b += "".join(path(f"M{x} 490 L{x+r.uniform(-40,40):.0f} 900", "none", "#4a3a22", 3, op(.25)) for r in [R(3)] for x in range(-200, 1800, 70))
    # the highway: converging mud road with water-filled ruts catching the sunset
    b += path("M640 478 L960 478 L1560 900 L40 900 Z", "#4a3826") + path("M740 480 C700 600 520 760 320 900 L520 900 C640 780 760 640 790 480 Z", "#d7a064", e=op(.55))
    b += path("M860 480 C880 600 1000 760 1160 900 L1360 900 C1120 760 920 620 830 480 Z", "#d7a064", e=op(.55))
    b += puddles(23, 520, 880, 7, "#3a2a1c", "#e8b878")
    b += "".join(rect(x, y, 6, 26, "#2a2018") for x, y in ((520, 640), (1100, 600), (1380, 760)))
    # three horses trotting from behind, small
    def hr(x, y, s, c):
        return g(ell(0, -80, 46, 54, c) + ell(0, -150, 22, 26, c) + path("M-12 -166 L-20 -200 L-4 -170 Z M12 -166 L20 -200 L4 -170 Z", c) + path("M0 -30 C-10 10 -14 40 -20 60", "none", INK, 5) + path("M-14 -60 L-18 0 M14 -60 L20 0", "none", c, 18) + path("M0 -100 C-24 -60 -30 -20 -22 20", "none", INK, 12, op(.8)), x, y, s)
    b += hr(690, 520, .55, "#3a2820") + hr(910, 520, .55, "#4a3226") + hr(800, 510, .55, "#2a1e1a")
    # the tarantass from behind, its hood half raised, the coachman's back
    b += g(path("M-150 0 L-140 -110 L140 -110 L150 0 Z", "#2a2e2c") + path("M-130 -108 C-120 -230 120 -230 130 -108 Z", "#1c1814") + rect(-160, -14, 40, 14, "#3a3028") + rect(120, -14, 40, 14, "#3a3028")
           + ell(-148, -50, 14, 46, "#1c1c18") + ell(148, -50, 14, 46, "#1c1c18"), 800, 860, 1.25)
    b += g(path("M-34 0 C-42 -60 -38 -100 -20 -112 L20 -112 C38 -100 42 -60 34 0 Z", "#46402e") + ell(0, -138, 24, 28, "#1e1c1a") + path("M-30 -146 L30 -146 L26 -166 L-26 -166 Z", "#1e1c1a"), 800, 640, 1.0)
    b += rect(0, 0, W, H, "#d8a860", 0, op(.06))
    return b


# ================================================================ II  THE CAUCASUS
def pic_02a():
    b = wall("#7d7058", "#6e6250", "#3c2a20", 650)
    b += window(560, 100, 360, 360, ("#7e8a96", "#aab2ba"), rain=True, seed=7, curtain="#7a5a50", garden=False)
    b += rect(0, 0, W, H, "#445468", 0, op(.14))
    # iron bedstead and a washstand, a framed print
    b += bed(260, 650, 1.0, "#5a4a60", "#d8d2c4") + frame(1160, 170, 200, 150, "#6a6a60") + frame(1010, 520, 0, 0)
    # chair with a lady's umbrella thrown on it
    b += chair(1090, 740, 1.15, "#4a2e1c", 1)
    b += g(path("M-120 0 C-110 -100 110 -100 120 0 Q90 14 60 0 Q30 14 0 0 Q-30 14 -60 0 Q-90 14 -120 0 Z", "#1c1c26") + "".join(line(0, -80, k * 24, -2, "#3a3a4a", 3) for k in (-5, -3, -1, 1, 3, 5)) + path("M0 -2 L0 90", "none", "#2a1c14", 8) + path("M0 90 q0 22 -22 22", "none", "#2a1c14", 8), 1100, 595, 1.0, 1, 'transform-origin="0 0"').replace('scale(1.000 1.000)', 'rotate(-62) scale(1.000 1.000)')
    # table with a veil
    b += table(750, 600, 340, 190, "#9a8460")
    b += path("M610 596 C680 560 740 620 800 584 C850 566 900 600 930 624 C880 660 850 690 800 668 C760 650 690 676 630 640 Z", "#1e1a26", e=op(.7)) + path("M650 600 C700 612 760 600 820 640", "none", "#4a4458", 3, op(.6))
    b += ell(880, 592, 24, 6, "#cfc4a8") + rect(620, 570, 30, 24, "#c4b490", 3) + g(cup(0, 0, .8), 700, 590)
    b += lamp(650, 575, .6, "#a89060", False)
    b += rug(760, 840, 620, "#5a3a3c")
    b += rect(560, 100, 360, 360, "#9fb0c2", 0, op(.0))
    return b


def pic_02b():
    b = vgrad(0, 0, W, 620, "#10151f", "#2a2f3a")
    # the iron station roof
    b += path("M0 0 L1600 0 L1600 150 L0 250 Z", "#0c1018") + "".join(line(x, 0, x - 120 + (x / 1600) * 120, 220 - x / 16, "#1c222c", 6) for x in range(0, 1700, 160))
    b += path("M0 250 L1600 150", "none", "#232a36", 10)
    # distant carriages: a long dark train on the right
    b += rect(760, 300, 840, 400, "#1a1e24") + rect(760, 300, 840, 20, "#2a2e36")
    wins = ""
    for i, x in enumerate(range(800, 1600, 210)):
        lit = i != 2
        wins += rect(x, 360, 150, 130, "#ffcf6a" if lit else "#1a1e24", 8) + (rect(x + 4, 364, 142, 122, "#ffe3a0", 6, op(.35)) if lit else "") + (rect(x, 360, 150, 100, "#c8a060", 8) + line(x, 460, x + 150, 460, "#8a6a30", 4) if i == 2 else "")
        wins += rect(x - 6, 350, 162, 8, "#0c0e12") + glow(x + 75, 430, 200, "#ffbf5a", .22 if lit else .0)
    b += wins
    b += rect(760, 520, 840, 14, "#2a2e36") + "".join(wheel(x, 700, 38, "#0c0e12", 8) for x in range(820, 1600, 180))
    # the platform: wet black asphalt with reflections
    b += vgrad(0, 640, W, 260, "#14161c", "#08090c") + path("M0 640 L1600 640 L1600 668 L0 668 Z", "#2a2e34")
    for x in (180, 640, 1180):
        b += glow(x, 260, 340, "#ffbc4a", .5) + rect(x - 5, 250, 10, 400, "#12141a") + path(f"M{x-34} 250 L{x+34} 250 L{x+22} 218 L{x-22} 218 Z", "#12141a") + ell(x, 246, 24, 9, "#ffe08a") + circ(x, 236, 14, "#ffe9a8")
        b += rect(x - 14, 668, 28, 220, "#ffc060", 0, op(.2)) + ell(x, 800, 180, 36, "#ffbc4a", op(.22))
    # people with umbrellas, porters with trunks
    def umb(x, y, s, col, coat):
        return g(path("M-70 -240 C-60 -300 60 -300 70 -240 Z", col) + line(0, -270, 0, -140, "#14141a", 4) + path("M-70 -240 q18 14 35 0 q18 14 35 0 q18 14 35 0 q18 14 35 0", "none", "#14141a", 3) + man(0, 0, .5, 1, coat=coat, hair="#2a2020") + "", x, y, s)
    b += umb(330, 790, 1.0, "#1c2430", "#2a2e3a") + umb(470, 740, .8, "#38302a", "#3a2e30") + umb(980, 760, .86, "#1c1c26", "#2a2a38") + umb(1090, 720, .7, "#2e3a3a", "#2a2e38")
    for x, y, s in ((120, 880, 1.15), (560, 780, .9)):
        b += man(x, y, s, 1, coat="#2c3038", hair="#4a3a2a", style="short", beard=("#4a3a2a", 24), apron=True, wide=1.1, arm=[(26, 60), (50, 90)]) + cap(x, y, s, 1, 1.0, "#1a1a20")
        b += rect(x + 38 * s, y - 220 * s, 100 * s, 66 * s, "#6a4a2a", 4) + rect(x + 38 * s, y - 220 * s, 100 * s, 10 * s, "#8a6a3a") + rect(x + 60 * s, y - 156 * s, 60 * s, 44 * s, "#4a3020", 4)
    b += rain(31, 240, .5, "#cfd8e6")
    return b


def pic_02c():
    b = rect(0, 0, W, H, "#2a1c1a") + rect(0, 0, W, 130, "#3a2a22") + rect(0, 760, W, 140, "#1e1614")
    # wood panelling and plush sofa
    for x in range(0, W, 120):
        b += rect(x, 130, 118, 640, "#4a3024" if (x // 120) % 2 == 0 else "#442b20") + line(x + 118, 130, x + 118, 770, "#241610", 3)
    b += rect(0, 130, W, 10, GOLD, 0, op(.4)) + rect(0, 740, W, 24, "#2a1a14")
    # the dark window with rain, centre
    b += rect(560, 190, 480, 330, "#0e1218") + rect(560, 190, 480, 330, "#2a3a52", 0, op(.35)) + rect(548, 178, 504, 14, "#5a3a24") + rect(548, 520, 504, 14, "#5a3a24")
    r = R(5)
    for _ in range(30):
        x = r.uniform(580, 1030)
        b += line(x, r.uniform(200, 440), x - 40, r.uniform(450, 510), "#9fb2cc", 2, op(f"{r.uniform(.2, .5):.2f}"))
    for x, y in ((700, 330), (900, 400), (1000, 250)):
        b += circ(x, y, 3, "#ffd27a", op(.8))
    # folding table under the window with a bottle and a glass
    b += path("M520 590 L1080 590 L1060 640 L540 640 Z", "#6a4a2c") + rect(520, 580, 560, 14, "#8a6238") + rect(780, 640, 14, 120, "#3a2616") + rect(800, 640, 8, 120, "#2a1a10")
    b += path("M640 580 L640 480 C640 468 660 466 660 456 L660 420 L676 420 L676 456 C676 466 696 468 696 480 L696 580 Z", "#4a8a6a", e=op(.85)) + rect(660, 410, 16, 14, "#c8c8c8") + rect(644, 500, 48, 50, "#e8efd8", 0, op(.8))
    b += path("M860 580 L866 520 L914 520 L920 580 Z", "#d8e4ec", e=op(.55)) + ell(890, 580, 32, 6, "#aab8c4", op(.7)) + path("M868 560 L912 560 L908 576 L872 576 Z", "#cfe0e8", e=op(.6))
    # sofa with a lady in a hat, seen in three-quarter from behind-left
    b += rect(0, 580, 540, 190, "#5a2234", 22) + rect(0, 500, 540, 130, "#6a2a3c", 26) + path("M0 590 C150 560 400 560 540 590 L540 640 L0 640 Z", "#7a3446")
    for x in range(30, 520, 70):
        b += circ(x, 540, 5, "#c79a4a")
    b += woman(230, 720, 1.5, 1, dress="#3a3a56", hair="#4a3020", style="bun", sit=True, arm=[(30, 60), (90, 94)], arm2=[(10, 60), (60, 80)], tilt=-4)
    b += hat_f(230, 720, 1.5, 1, "#2a2230", 5, -258)
    # the lamp turned low: a brass lamp in the wall, a small amber glow
    b += glow(1280, 320, 420, "#ffa84a", .55) + rect(1260, 270, 40, 100, "#8a6a2a", 6) + path("M1250 270 C1250 220 1310 220 1310 270 Z", "#e8a850") + ell(1280, 322, 12, 22, "#ffd88a")
    b += glow(300, 120, 300, "#ffb860", .15)
    b += path("M1200 250 L1560 250 L1560 330 L1200 330 Z", "#2a1c18", e=op(.6)) + "".join(line(x, 250, x, 330, "#5a4030", 2) for x in range(1200, 1560, 24)) + rect(1330, 180, 160, 90, "#5a3a24", 10) + rect(1330, 180, 160, 14, "#7a5230", 6)
    b += rect(1180, 600, 420, 170, "#4a1c2c", 18) + rect(1180, 540, 420, 90, "#5a2434", 22)
    return b


def pic_02e():
    # sunset over the sea seen through a small window; the dark room with a couch in the foreground
    b = vgrad(0, 0, W, 560, "#3a2a5a", "#d9764a", "#f4b668")
    b += cloudbank(41, 80, 420, 18, ["#f2a050", "#c8603c", "#8a3a4a", "#ffd890"], (160, 360), (36, 90), .9)
    b += cloudbank(42, 40, 300, 12, ["#4a2e5a", "#6a3a62"], (140, 300), (30, 70), .8)
    b += glow(1000, 430, 500, "#ffc060", .6)
    b += vgrad(0, 440, W, 200, "#6a4a9a", "#2e2458") + path("M700 470 L1300 470 L1260 520 L760 520 Z", "#ffbe70", e=op(.55))
    for k in range(10):
        b += line(100 + k * 90, 470 + k * 9, 400 + k * 90, 470 + k * 9, "#ffd8a0", 2, op(.35))
    # cypress slope
    b += path("M0 520 L0 900 L1000 900 L1000 640 C700 620 400 560 0 520 Z", "#0e1414")
    for x, h in ((80, 360), (200, 440), (330, 330), (470, 400), (610, 300), (760, 340), (880, 280)):
        b += cypress(x, 640 + (x / 10), h, "#0a1012")
    b += path("M0 700 C300 660 700 700 1000 760 L1000 900 L0 900 Z", "#08100e")
    # the dark interior around the window
    inner = rect(0, 0, W, H, "#120e12")
    b += f'<defs><mask id="m02e"><rect width="1600" height="900" fill="#fff"/><rect x="330" y="120" width="940" height="460" rx="6" fill="#000"/></mask></defs>' + g(rect(0, 0, W, H, "#16111a"), 0, 0, 1, 1, 'mask="url(#m02e)"')
    b += rect(318, 108, 964, 20, "#2a1c1e") + rect(318, 572, 964, 24, "#2a1c1e") + rect(318, 108, 20, 488, "#2a1c1e") + rect(1262, 108, 20, 488, "#2a1c1e") + line(800, 126, 800, 574, "#2a1c1e", 12) + line(336, 340, 1264, 340, "#2a1c1e", 10)
    b += rect(318, 108, 964, 488, "#ff9a50", 0, op(.05))
    # the couch with a woman lying (a long shape with a gauze scarf over her face), warm light on the edge
    b += vgrad(0, 700, W, 200, "#1c1418", "#0e090c")
    b += rect(120, 668, 1360, 36, "#3a2226", 14) + path("M120 704 L1480 704 L1480 800 L120 800 Z", "#2a181c") + rect(120, 640, 60, 70, "#3a2226", 18)
    b += ell(260, 646, 70, 26, "#4a3236")   # pillow
    b += path("M330 664 C380 612 520 600 600 596 C700 586 780 620 900 636 C1000 646 1100 650 1180 664 Z", "#2e2e54") + path("M400 640 C520 604 700 590 900 640", "none", "#d08a62", 4, op(.5))
    b += ell(1196, 660, 34, 12, "#140e12") + path("M1000 662 L1180 662", "none", "#e8e0d4", 5, op(.35))
    b += ell(262, 626, 40, 30, "#c89a80") + path("M222 616 C226 586 300 586 304 618 C296 640 250 650 222 616 Z", "#2a1c1c") + path("M214 622 C232 600 296 600 312 622 C310 650 240 662 218 640 Z", "#f0ece4", e=op(.75)) + path("M214 640 C240 660 300 656 330 646", "none", "#f0ece4", 5, op(.55))
    b += path("M420 640 C470 640 500 650 530 652", "none", "#d9c2a8", 9, op(.4))
    b += glow(800, 340, 640, "#ff9a50", .12)
    return b


# ================================================================ III  BALLAD
def pic_03a():
    # a one-point view down a line of low rooms, doors thrown open one after another, candles and icon-lamps in the corners
    cx, cy = 800, 440
    ws = [2300, 1250, 820, 570, 410, 300, 225, 175]
    fr = [(cx - w / 2, cy - w * .26, w, w * .5) for w in ws]
    b = rect(0, 0, W, H, "#2a1810")
    x, y, w, h = fr[-1]
    b += rect(x, y, w, h, "#e8b86a") + glow(cx, cy, 200, "#fff0b8", .6)
    # the far icon corner
    b += rect(cx - 30, cy - 40, 28, 42, "#c79a4a") + rect(cx - 26, cy - 36, 20, 34, "#7a2c24") + glow(cx - 16, cy - 20, 50, "#ff8a3a", .7)
    wallc = ["#c28a48", "#b57b3e", "#a46e38", "#935f31", "#84532c", "#744827", "#643d22"]
    for k in range(6, -1, -1):
        x0, y0, w0, h0 = fr[k]
        x1, y1, w1, h1 = fr[k + 1]
        c = wallc[k]
        b += path(f"M{x0} {y0} L{x1} {y1} L{x1} {y1+h1} L{x0} {y0+h0} Z", c)                                       # left wall
        b += path(f"M{x0+w0} {y0} L{x1+w1} {y1} L{x1+w1} {y1+h1} L{x0+w0} {y0+h0} Z", c)                      # right wall
        b += path(f"M{x0} {y0} L{x0+w0} {y0} L{x1+w1} {y1} L{x1} {y1} Z", "#6a4428")                            # ceiling
        b += path(f"M{x0} {y0+h0} L{x0+w0} {y0+h0} L{x1+w1} {y1+h1} L{x1} {y1+h1} Z", "#b4a690")              # floor of clean blankets
        b += path(f"M{x0+w0*.35:.0f} {y0+h0} L{x1+w1*.35:.0f} {y1+h1}", "none", "#8a7c68", max(2, w1 * .02)) + path(f"M{x0+w0*.65:.0f} {y0+h0} L{x1+w1*.65:.0f} {y1+h1}", "none", "#8a7c68", max(2, w1 * .02))
        b += path(f"M{x0} {y0+h0*.75:.0f} L{x1} {y1+h1*.75:.0f}", "none", "#00000040", max(2, w1 * .015)) + path(f"M{x0+w0} {y0+h0*.75:.0f} L{x1+w1} {y1+h1*.75:.0f}", "none", "#00000040", max(2, w1 * .015))
        # door jamb ring of the next opening
        b += rect(x1 - w1 * .03, y1 - w1 * .03, w1 * 1.06, h1 + w1 * .03, "none", 0, f'stroke="#3a2214" stroke-width="{max(3, w1 * .045):.0f}"')
        # icon lamp on the left wall, candles on the right wall
        if k % 2 == 0:
            ix, iy = x1 + w1 * .0 - w1 * .05, y1 + h1 * .2
            b += glow(ix + w1 * .1, iy + w1 * .1, w1 * .5, "#ff7a3a", .55) + rect(ix, iy, w1 * .09, w1 * .12, "#c79a4a", 2) + rect(ix + w1 * .012, iy + w1 * .012, w1 * .066, w1 * .096, "#7a2c24") + circ(ix + w1 * .045, iy + w1 * .14, max(2, w1 * .012), "#ffd04a")
        else:
            lx, ly = x1 + w1 * 1.0, y1 + h1 * .3
            b += glow(lx, ly, w1 * .55, "#ffc060", .6) + rect(lx - w1 * .012, ly, w1 * .024, w1 * .05, "#f4efe2") + circ(lx, ly - w1 * .01, max(2, w1 * .014), "#ffd04a")
    b += glow(cx, cy, 420, "#ffd89a", .18)
    b += rect(0, 0, W, 60, "#1c0f0a", 0, op(.7))
    return b


def pic_03b():
    b = rect(0, 0, W, H, "#16100e")
    for x in range(0, 1000, 90):
        b += rect(x, 0, 88, 740, "#2a1c16" if (x // 90) % 2 else "#241812") + line(x + 88, 0, x + 88, 740, "#0e0908", 3)
    b += vgrad(0, 700, W, 200, "#2a1a14", "#0c0706") + rect(0, 690, W, 16, "#0e0908")
    # felt boots by the wall, a coat hung, a lantern
    b += ell(140, 770, 40, 12, "#3a2e26") + rect(112, 710, 40, 58, "#4a3a2e", 8) + rect(160, 722, 36, 46, "#4a3a2e", 8)
    b += path("M300 200 L420 200 L440 560 L280 560 Z", "#3a2e28", e=op(.9)) + line(280, 200, 450, 200, "#8a6a3a", 6) + circ(310, 200, 6, "#8a6a3a") + circ(430, 200, 6, "#8a6a3a")
    # the doorway into the lit rooms, right
    b += rect(1010, 80, 570, 630, "#e0a458") + glow(1300, 360, 520, "#ffcc70", .6)
    b += rect(1060, 140, 360, 560, "#c8803c") + rect(1110, 190, 260, 510, "#e4ac5a")
    b += glow(1240, 330, 240, "#ffd890", .6) + rect(1200, 250, 80, 110, "#d4a050") + rect(1208, 258, 64, 94, "#7a2c24") + circ(1240, 300, 14, "#ffd04a") + glow(1240, 300, 120, "#ff8a3a", .4)
    b += path("M1000 70 L1580 70 L1580 98 L1000 98 Z", "#2a1810") + rect(990, 70, 30, 650, "#2a1810") + rect(1560, 70, 30, 650, "#2a1810")
    b += path("M1010 700 L1580 700 L1580 760 L1010 730 Z", "#9a8c78", e=op(.7))
    # the black chest
    b += rect(560, 580, 380, 134, "#0a0708", 10) + rect(560, 570, 380, 26, "#16100e", 8) + rect(580, 580, 22, 134, "#3a3028") + rect(898, 580, 22, 134, "#3a3028") + rect(740, 620, 24, 30, "#8a6a3a", 3)
    b += glow(900, 560, 400, "#ffb860", .22)
    # Mashenka: tiny, grey-haired, grey shawl, woollen stockings, hands crossed on her breast
    m = woman(0, 0, 1.0, 1, dress="#4a4440", hair="#d4d0ca", style="scarf", sit=True, arm=[(8, 40), (-2, 74)], arm2=[(-6, 40), (6, 78)], tilt=3)
    m += path("M-34 -128 C-60 -170 -30 -250 0 -262 C30 -250 54 -170 34 -128 Z", "#6a6258", e=op(.8))        # shawl
    m += path("M30 -60 L60 -10 L92 -6", "none", "#c8c0b0", 18) + ell(100, -6, 22, 10, "#c8c0b0") + path("M10 -60 L38 -8 L64 0", "none", "#c8c0b0", 18)  # woollen stockings
    b += g(m, 740, 690, 1.2)
    b += glow(740, 420, 300, "#ffb860", .18)
    return b


def pic_03d():
    b = rect(0, 0, W, H, "#1a100c")
    for x in range(0, W, 110):
        b += rect(x, 0, 108, 760, "#22150f" if (x // 110) % 2 else "#2a1a12") + line(x + 108, 0, x + 108, 760, "#0e0806", 3)
    # frosted windows black with night, left
    for wx in (60, 360):
        b += rect(wx - 12, 90, 244, 400, "#3a2a22") + rect(wx, 102, 220, 376, "#0a1020") + pane_frost(wx, 102, 220, 376, wx) + line(wx + 110, 102, wx + 110, 478, "#3a2a22", 8) + line(wx, 290, wx + 220, 290, "#3a2a22", 8)
        b += stars(wx, 14, 400).replace('<circle', '<circle').replace('cx="', 'cx="') if False else ""
    # the icon corner: a tall shelf with big old icons, a red lamp, candles in silver sockets
    b += glow(1100, 330, 560, "#ffb860", .45)
    b += rect(820, 110, 600, 22, "#3a2216") + rect(840, 120, 560, 12, "#6a4a2a")
    for k, (ix, iy, iw, ih) in enumerate(((860, 160, 150, 210), (1030, 130, 190, 260), (1240, 160, 150, 210))):
        b += rect(ix - 6, iy - 6, iw + 12, ih + 12, "#c79a4a", 3) + rect(ix, iy, iw, ih, ["#6a3a28", "#8a6a2a", "#4a3a5a"][k]) + circ(ix + iw / 2, iy + ih * .3, iw * .17, "#e4b89a") + circ(ix + iw / 2, iy + ih * .3, iw * .26, "none", f'stroke="{GOLD}" stroke-width="4"') + rect(ix + iw * .22, iy + ih * .5, iw * .56, ih * .45, ["#9a2c2c", "#6e2a2c", "#2c4a6a"][k], 6)
    b += rect(780, 400, 680, 20, "#4a2e1c") + rect(790, 420, 14, 90, "#4a2e1c") + rect(1436, 420, 14, 90, "#4a2e1c")
    b += path("M1116 130 L1116 90", "none", "#c79a4a", 4) + path("M1096 90 L1136 90 L1130 128 L1102 128 Z", "#a8321c") + glow(1116, 116, 70, "#ff5a3a", .7)
    for i, x in enumerate((840, 930, 1190, 1290, 1390)):
        b += rect(x, 340, 22, 12, "#cfd2d8") + rect(x + 7, 352, 8, 50, "#cfd2d8") + ell(x + 11, 402, 22, 7, "#cfd2d8") + rect(x + 5, 312, 12, 30, "#f4efe2") + path(f"M{x+11} 292 C{x+22} 306 {x+17} 312 {x+11} 314 C{x+5} 312 {x} 306 {x+11} 292 Z", "#ffd04a") + glow(x + 11, 310, 60, "#ffc060", .6)
    # a fallen candle on the floor / table edge, little old woman standing on a chair to relight it
    b += rect(900, 760, 600, 140, "#2e1c14") + vgrad(0, 760, W, 140, "#2a1a12", "#0e0806")
    b += chair(1010, 830, 1.35, "#5a381f", 1)
    b += g(woman(0, 0, 1.0, 1, dress="#4a4440", hair="#d4d0ca", style="scarf", arm=[(34, -34), (70, -84)], arm2=[(18, -6), (34, -26)], tilt=-4), 1010, 708, .85)
    b += rect(1052, 330, 12, 30, "#f4efe2") + path("M1058 312 C1068 324 1064 330 1058 332 C1052 330 1048 324 1058 312 Z", "#ffd04a") + glow(1058, 322, 80, "#ffd27a", .8)
    b += rect(1180, 388, 56, 10, "#f4efe2", 4) + path("M1236 386 C1244 380 1244 376 1240 372", "none", "#ffd04a", 4) + glow(1236, 380, 50, "#ffc060", .5)
    return b


def pic_03e():
    b = vgrad(0, 0, W, 620, "#0c1228", "#27345a") + stars(7, 120, 420) + moon(1260, 160, 52)
    b += hill(560, "#cdd6e4", 31, 20) + path("M0 900 L0 640 C300 600 700 560 1100 600 C1300 620 1500 590 1600 570 L1600 900 Z", "#e2e8f2")
    b += path("M0 780 C300 740 700 700 1100 740 C1300 750 1500 730 1600 720 L1600 900 L0 900 Z", "#b4c0d6") + path("M0 640 C300 600 700 560 1100 600", "none", "#8a98b8", 4, op(.5))
    # frozen river below the hill
    b += path("M0 690 C400 640 800 700 1200 650 L1600 660 L1600 720 C1200 730 800 770 400 760 L0 780 Z", "#6a7ea2", e=op(.8))
    # distant black firs
    for i, x in enumerate(range(40, 1600, 85)):
        b += path(f"M{x} 600 L{x-22} 660 L{x+22} 660 Z M{x} 570 L{x-18} 618 L{x+18} 618 Z", "#10182a", e=op(.8))
    # the bare hilltop manor: three storeys, tall, severe
    hx, hy = 520, 650
    b += rect(hx - 280, hy - 400, 560, 400, "#8a8e9a") + path(f"M{hx-310} {hy-396} L{hx-220} {hy-470} L{hx+220} {hy-470} L{hx+310} {hy-396} Z", "#2a2e3c") + rect(hx - 280, hy - 400, 560, 14, "#6a6e7a")
    b += rect(hx - 280, hy - 400, 560, 400, "#0c1228", 0, op(.38))
    for r in range(3):
        for c in range(7):
            wx, wy = hx - 244 + c * 76, hy - 360 + r * 118
            lit = (r, c) in ((1, 3), (2, 1), (0, 5), (1, 5), (2, 5), (0, 1))
            b += rect(wx, wy, 34, 66, "#ffc060" if lit else "#1c2234", 3) + (glow(wx + 17, wy + 33, 90, "#ffb040", .4) if lit else "") + line(wx + 17, wy, wx + 17, wy + 66, "#4a3a2a" if lit else "#2a3044", 3)
    b += rect(hx - 40, hy - 100, 80, 100, "#4a3020") + rect(hx - 60, hy - 112, 120, 14, "#6a6e7a") + glow(hx, hy - 50, 120, "#ffb040", .35)
    # the old prince at the lit window: a stern silhouette
    b += rect(hx + 36 - 4, hy - 244 - 4, 42, 74, "#ffcc70") + ell(hx + 57, hy - 202, 28, 18, "#ffe0a0", op(.5)) + path(f"M{hx+38} {hy-174} C{hx+36} {hy-210} {hx+78} {hy-210} {hx+76} {hy-174} Z", "#2a1c1c") + circ(hx + 57, hy - 218, 12, "#cfc8c0") + path(f"M{hx+44} {hy-226} C{hx+50} {hy-240} {hx+66} {hy-240} {hx+70} {hy-226}", "none", "#e8e4e0", 4)
    b += glow(hx + 57, hy - 200, 120, "#ffb040", .5)
    # the troika waiting in the snowy yard, a sleigh with a lantern
    for k, (dx, dy, c) in enumerate(((1060, 800, "#3a2a24"), (1180, 770, "#6a4630"), (1300, 800, "#2a2020"))):
        b += horse(dx, dy, .62, -1, c)
    b += path("M1360 800 C1440 790 1520 770 1560 750 L1560 800 C1500 840 1420 850 1360 830 Z", "#2a2e3a") + path("M1340 830 C1440 850 1540 850 1580 800", "none", "#8a98b8", 6) + path("M1380 760 L1560 740 L1560 770 L1380 790 Z", "#5a2a30")
    b += g(man(0, 0, 1, 1, coat="#4a4238", hair="#14110f", style="short", beard=("#14110f", 34), wide=1.25, sit=True), 1500, 810, .5)
    b += glow(1380, 740, 180, "#ffc060", .45) + rect(1372, 720, 16, 24, "#ffc060")
    b += path("M600 770 L1000 790 L1060 830", "none", "#9fb0cc", 10, op(.6)) + path("M400 800 L900 830 L1000 860", "none", "#9fb0cc", 8, op(.5))
    b += "".join(circ(r.uniform(0, W), r.uniform(0, H), r.uniform(1.5, 3.4), "#fff", op(f"{r.uniform(.3, .7):.2f}")) for r in [R(8)] for _ in range(50))
    return b


# ================================================================ IV  STYOPA
def pic_04a():
    b = vgrad(0, 0, W, 560, "#0a0a12", "#2a2a38", "#4a3a44") + cloudbank(51, 40, 380, 16, ["#16161e", "#22222e", "#2e2a38"], (220, 420), (50, 100), .9)
    b += lightning(1040, 20, 5, 460, "#ff5a5a", "#ffe8e0", 8) + lightning(420, 40, 9, 300, "#ff5a5a", "#ffe8e0", 5)
    b += glow(1040, 200, 520, "#ff6a5a", .2)
    b += hill(520, "#1c2418", 52, 14) + vgrad(0, 540, W, 360, "#2a2a2a", "#10100e")
    b += path("M0 700 L1600 640 L1600 740 L0 820 Z", "#4a4844", e=op(.8)) + path("M0 760 L1600 690", "none", "#6a6862", 3, op(.4)) + puddles(53, 580, 880, 12, "#16161a", "#a0a4b0")
    b += "".join(line(x, 560, x + 6, 640, "#2a3a22", 4) for x in range(40, 1600, 90))
    # the racing gig: two big wheels, a narrow seat, the horse at full gallop
    b += g(horse(0, 0, 1, 1, "#4a2a1c"), 780, 800, .8)
    b += wheel(500, 770, 98, "#12121a", 14) + path("M500 770 L520 660 L640 660 L700 740", "none", "#2a1c18", 10) + path("M360 770 L360 760", "none", "#2a1c18", 6)
    b += rect(430, 640, 230, 18, "#2a1c18", 6) + path("M690 780 L900 740", "none", "#2a1c18", 10) + path("M690 764 L900 724", "none", "#2a1c18", 10)
    m = man(0, 0, 1, 1, coat="#2a3a4a", hair="#5a3a24", style="short", sit=True, arm=[(60, 50), (110, 40)], arm2=[(40, 54), (96, 48)], wide=1.0)
    b += g(m, 540, 652, .68) + cap(540, 652, .68, 1, 1.0, "#14161c") if False else ""
    b += g(man(0, 0, 1, 1, coat="#2a3040", hair="#5a3a24", style="short", sit=True, arm=[(60, 50), (110, 60)], arm2=[(40, 54), (96, 70)]), 550, 652, .9)
    b += g(path("M-27 -312 C-30 -352 30 -352 27 -312 Z", "#14161c") + path("M-14 -318 L38 -312 L10 -306 Z", "#14161c"), 550, 652, .9)
    b += dog(700, 840, .85, 1, "#6a4228")
    b += rain(54, 420, .55, "#b8c8e0") + rect(0, 0, W, H, "#10142a", 0, op(.2))
    return b


def pic_04b():
    b = vgrad(0, 0, W, 560, "#14121c", "#5a3a44", "#c8805a") + cloudbank(61, 40, 360, 14, ["#14121a", "#221a26", "#3a2630"], (220, 420), (50, 100), .95)
    b += lightning(1180, 100, 6, 200, "#ff5a4a", "#ffd8c8", 6) + glow(1180, 220, 360, "#ff5a4a", .22) + glow(500, 460, 700, "#e8885a", .3)
    b += hill(520, "#1c2618", 62, 8) + "".join(tree(x, 540, h, "#10140e", ("#1c2a1a", "#16241a", "#223220"), 62 + i) for i, (x, h) in enumerate(((60, 180), (200, 150), (1380, 170), (1520, 200), (1300, 130))))
    b += vgrad(0, 520, W, 380, "#3a3028", "#14100e") + puddles(63, 640, 890, 12, "#241c1c", "#d89060")
    # the inn: rusty iron roof, grey boards, a porch of three steps
    hx, hy = 780, 700
    b += rect(hx - 340, hy - 230, 680, 230, "#6a5a48") + "".join(line(x, hy - 230, x, hy, "#4a3e30", 3, op(.6)) for x in range(hx - 340, hx + 340, 28))
    b += path(f"M{hx-390} {hy-226} L{hx-260} {hy-340} L{hx+260} {hy-340} L{hx+390} {hy-226} Z", "#8a3a20") + "".join(line(x, hy - 336, x + (x - hx) * .2, hy - 228, "#5a2414", 4, op(.7)) for x in range(hx - 250, hx + 260, 36)) + path(f"M{hx-390} {hy-226} L{hx+390} {hy-226}", "none", "#b8603a", 6, op(.6))
    b += rect(hx - 330, hy - 220, 680, 0, "#000")
    for wx in (hx - 280, hx - 200, hx + 150, hx + 240):
        b += rect(wx, hy - 160, 54, 62, "#1c1a22") + rect(wx - 4, hy - 166, 62, 8, "#4a3e30") + rect(wx, hy - 160, 54, 62, "#ffb860", 0, op(.1))
    b += rect(hx - 50, hy - 170, 130, 170, "#3a2a1e") + rect(hx - 36, hy - 156, 102, 156, "#1a1210") + glow(hx + 15, hy - 70, 110, "#ffb860", .35)
    b += rect(hx - 80, hy - 210, 190, 18, "#4a3a2a") + rect(hx - 70, hy - 192, 10, 192, "#4a3a2a") + rect(hx + 90, hy - 192, 10, 192, "#4a3a2a")
    b += rect(hx - 90, hy, 210, 14, "#5a4a38") + rect(hx - 74, hy + 14, 178, 14, "#4a3c2e") + rect(hx - 58, hy + 28, 146, 14, "#3a2e22")
    # the muddy mad-eyed dog on the steps
    b += g(dog(0, 0, 1, 1, "#4a3a2c") + circ(66, -80, 7, "#fff") + circ(68, -80, 3, INK), hx + 260, hy + 30, .8, -1) if False else ""
    b += g(dog(0, 0, 1.0, 1, "#4a3a2e") + ell(0, -40, 50, 14, "#2a2018", op(.5)) + circ(66, -80, 6, "#e8e4d0") + circ(68, -80, 3, INK), hx - 20, hy + 20, 1.1, -1)
    # a lantern lit at the roof edge and a trough
    b += rect(hx + 270, hy - 30, 100, 30, "#4a3a2a", 4) + ell(hx + 320, hy - 28, 44, 8, "#2a3a4a")
    return b


def hut_walls(col="#4a3220", fy=650, seed=2):
    b = rect(0, 0, W, fy, col)
    r = R(seed)
    for k in range(13):
        y = k * 52
        b += rect(0, y, W, 52, r.choice(["#523823", "#47301d", "#4e3622"])) + line(0, y, W, y, "#1c110a", 4) + path(f"M0 {y+26} L{W} {y+26}", "none", "#00000022", 8)
    b += vgrad(0, fy, W, H - fy, "#2e1e14", "#100a07") + rect(0, fy - 8, W, 10, "#1c110a")
    return b


def pic_04c():
    b = hut_walls()
    # the window with distant lightning
    b += rect(1090, 150, 280, 220, "#1a120c") + rect(1104, 164, 252, 192, "#2a3a62") + glow(1230, 250, 160, "#cfd8ff", .7) + path("M1180 164 L1220 230 L1196 244 L1250 330", "none", "#f0f4ff", 5) + line(1230, 164, 1230, 356, "#1a120c", 8) + line(1104, 260, 1356, 260, "#1a120c", 8)
    b += rect(1104, 164, 252, 192, "#cfd8ff", 0, op(.1))
    # stove (a big plain brick one), icon corner, bench
    b += stove(230, 700, 1.25) + g(icons(0, 0, .9), 640, 290, 1.0)
    b += rect(80, 720, 380, 20, "#2a1c12", 0, op(.0))
    # table, bench, a lamp hanging
    b += rect(540, 520, 520, 26, "#6a4a2c", 4) + rect(580, 546, 24, 150, "#4a3220") + rect(1000, 546, 24, 150, "#4a3220") + rect(520, 640, 560, 20, "#5a3e26", 5) + rect(540, 660, 18, 80, "#4a3220") + rect(1040, 660, 18, 80, "#4a3220")
    b += rect(780, 150, 6, 130, "#2a2018") + glow(783, 300, 380, "#ffc060", .6)
    b += path("M754 282 L812 282 L826 330 L740 330 Z", "#b8b8bc") + rect(756, 330, 56, 10, "#8a8a90") + ell(783, 340, 14, 22, "#ffd88a") + glow(783, 340, 90, "#ffe9b0", .8)
    b += g(cup(0, 0, 1.0), 640, 520) + g(plate(0, 0, "#c8a050", .6), 900, 520)
    # the slight girl in a yellow cotton dress on tiptoe reaching up to the lamp
    gl = woman(0, 0, 1.0, 1, dress="#e0b83a", hair="#6a4a2c", style="long", arm=[(24, -44), (36, -104)], arm2=[(18, -30), (30, -92)], wide=.7)
    gl += ell(-10, 0, 20, 7, "#e4b89a") + path("M-40 0 L-34 -30 M36 0 L30 -26", "none", "#e4b89a", 8)
    b += g(gl, 920, 645, .72)
    # the tall figure of a man behind her, seen as a dark shape with a face half-turned
    b += man(1020, 760, 1.0, -1, coat="#2c2a30", hair="#2a1c18", style="short", moust="#2a1c18", tall=1.08, wide=1.1) + glow(980, 520, 220, "#000", .15)
    b += rect(0, 0, W, H, "#0a0c18", 0, op(.14))
    return b


def pic_04e():
    b = hut_walls("#563a24")
    # a window with a blazing low sun
    b += rect(430, 110, 740, 440, "#1a0e08") + vgrad(450, 130, 700, 400, "#f4c87a", "#ffa84a") + circ(820, 470, 120, "#fff2c0") + glow(820, 470, 520, "#ffe090", .9) + glow(820, 460, 900, "#ff9a40", .5)
    b += path("M450 480 C600 440 700 470 820 450 C960 430 1050 470 1150 440 L1150 530 L450 530 Z", "#7a4a2a") + path("M450 500 C600 480 700 500 900 490 L1150 500 L1150 530 L450 530 Z", "#4a2a1a")
    b += line(810, 130, 810, 530, "#1a0e08", 14) + line(450, 330, 1170, 330, "#1a0e08", 12) + rect(410, 540, 780, 24, "#3a2416")
    b += rect(0, 0, W, H, "#ffb050", 0, op(.14))
    # sleeping-bench (a wide plank bed along the wall) with a rumpled cloth
    b += rect(140, 620, 760, 40, "#4a2e1c") + rect(170, 660, 18, 140, "#3a2216") + rect(840, 660, 18, 140, "#3a2216") + path("M240 620 C300 580 420 590 520 604 L620 620 Z", "#a89a88", e=op(.9)) + rect(160, 590, 100, 34, "#d8d0c0", 12, op(.9))
    # the girl kneeling on it, in profile, hands pressed together, a yellow cotton dress
    kg = ell(0, -60, 70, 44, "#e0b83a") + path("M-30 -50 C-40 -110 -20 -170 10 -186 C30 -180 44 -140 40 -100 C40 -80 50 -66 40 -52 Z", "#e0b83a") + ell(26, -216, 26, 30, "#e4b89a") + path("M0 -222 C-20 -250 40 -260 54 -230 C70 -190 60 -166 28 -160 C10 -184 0 -206 0 -222 Z", "#6a4a2c") + path("M30 -168 C60 -170 90 -190 104 -214", "none", "#e0b83a", 18) + circ(108, -220, 10, "#e4b89a") + path("M-60 -40 L-110 -36", "none", "#e4b89a", 14)
    b += g(kg, 380, 628, 1.0, -1) if False else g(kg, 400, 628, 1.05, 1)
    # the man, from behind against the light: cap and long jacket
    b += man(1000, 870, 1.35, 1, coat="#161214", hair="#14110f", style="back", wide=1.1, arm=[(18, 70), (22, 120)], arm2=[(-14, 70), (-10, 124)], tall=1.0) + cap(1000, 870, 1.35, 1, 1.0, "#0e0c0e")
    b += glow(820, 460, 700, "#ffc060", .25)
    return b


# ================================================================ V  MUZA
def pic_05a():
    b = wall("#8a7a5a", "#7a6a4c", "#4a3524", 660)
    # a big north window with snow
    b += rect(980, 70, 500, 470, "#2a1c14") + vgrad(996, 86, 468, 438, "#cfd6e0", "#eef0f2") + snowfall(5, 110, .95, 1000, 1460, 90, 520) + line(1230, 86, 1230, 524, "#2a1c14", 14) + line(996, 280, 1464, 280, "#2a1c14", 12)
    b += rect(1010, 440, 440, 80, "#f4f6f8", 0, op(.7)) + rect(960, 540, 540, 24, "#3a261a")
    b += glow(1230, 300, 700, "#dfe8f4", .25)
    # dusty props: a plaster head on a stool, a draped cloth, a jug, a skull-like vase, canvases against the wall
    b += rect(80, 510, 100, 12, "#3a2616") + rect(110, 522, 12, 140, "#3a2616") + rect(140, 522, 12, 140, "#3a2616") + ell(130, 470, 40, 52, "#ddd8cc") + path("M110 500 L150 500 L146 520 L114 520 Z", "#ddd8cc") + circ(120, 466, 6, "#a8a49a") + circ(142, 466, 6, "#a8a49a") + path("M130 470 L128 488", "none", "#a8a49a", 4)
    b += path("M260 320 C300 350 340 360 360 640 L190 640 C210 520 230 380 260 320 Z", "#6a2c3c", e=op(.85)) + rect(250, 310, 20, 20, GOLD)
    for k, (cx, cy, cw, ch, col) in enumerate(((600, 380, 190, 270, "#5a6a4a"), (780, 400, 150, 240, "#7a5a42"), (470, 430, 130, 220, "#4a5a72"))):
        b += rect(cx, cy, cw, ch, col) + rect(cx, cy, cw, ch, "#000", 0, op(.15)) + path(f"M{cx+10} {cy+ch*.7:.0f} Q{cx+cw*.4:.0f} {cy+ch*.3:.0f} {cx+cw-10} {cy+ch*.6:.0f} L{cx+cw-10} {cy+ch-10} L{cx+10} {cy+ch-10} Z", "#00000028") + line(cx, cy + ch, cx + 10, cy + ch + 2, "#2a1c14", 4)
    # the easel with a half-finished canvas
    b += line(1020, 640, 1060, 220, "#3a2616", 14) + line(1180, 640, 1140, 220, "#3a2616", 14) + line(1100, 640, 1100, 330, "#3a2616", 12) + rect(960, 560, 280, 14, "#3a2616") + rect(980, 240, 240, 320, "#e8e0cc", 4)
    b += path("M990 440 C1060 400 1140 420 1210 380 L1210 550 L990 550 Z", "#8aa0a8") + path("M990 500 C1060 470 1140 490 1210 470 L1210 550 L990 550 Z", "#6a7a5a") + path("M1030 520 C1050 440 1070 440 1090 520 Z", "#8a3a3a") + path("M990 250 L1210 250 L1210 360 L990 360 Z", "#e8e0cc", e=op(.0)) + "".join(line(1000 + k * 40, 270, 1020 + k * 40, 300, "#c8bca0", 3) for k in range(5))
    # a divan with a Persian blanket
    b += rect(80, 640, 400, 80, "#5a3a3c", 20) + rect(80, 590, 400, 70, "#6a4a4c", 24) + path("M100 650 L460 650 L450 700 L110 700 Z", "#8a5a3a", e=op(.8)) + "".join(rect(120 + k * 70, 660, 36, 28, "#c79a4a", 3, op(.6)) for k in range(5))
    b += rug(760, 840, 720, "#6a3a3a") if False else rug(660, 850, 760, "#4a2c3c")
    # the stout painter: garnet velvet jacket, grey gaiters, long greasy curls, a pipe
    p = man(0, 0, 1, 1, coat="#7a1f38", hair="#2a1c18", style="long", wide=1.5, tall=.98, shirt="#e8dcc4", arm=[(40, 60), (80, 40)], arm2=[(-10, 70), (-4, 120)])
    p += rect(-44, -48, 52, 34, "#8a8884", 8) + rect(10, -48, 52, 34, "#8a8884", 8) + line(48, -332 + 30, 100, -338 + 36, "#3a2616", 7) + ell(104, -340 + 42, 12, 10, "#2a1c14") + path("M106 -362 q10 -22 -4 -40", "none", "#c8c4bc", 5, op(.4))
    b += g(p, 700, 800, 1.3)
    b += glow(500, 300, 260, "#ffcf80", .0)
    b += stove(1420, 700, 0.9) if False else ""
    return b


def pic_05b():
    # a doorway seen from inside the small room: the young man holds the door, the girl is on the threshold, the corridor behind her
    b = wall("#7a6a54", "#6a5a46", "#3c2a20", 700)
    b += rect(560, 120, 480, 620, "#150e0e") + rect(540, 100, 520, 24, "#3a2216") + rect(540, 100, 24, 650, "#3a2216") + rect(1036, 100, 24, 650, "#3a2216")
    b += vgrad(568, 128, 464, 600, "#3a3a46", "#2a2a34") + glow(800, 280, 420, "#8a96a8", .35)
    # corridor: a dim wall lamp, a far stair
    b += rect(568, 128, 464, 80, "#2a2a34", 0, op(.5)) + rect(580, 180, 90, 520, "#2c2a36") + rect(930, 180, 90, 520, "#2c2a36") + glow(700, 240, 160, "#ffbf70", .4) + rect(690, 220, 20, 34, "#ffd88a")
    b += vgrad(568, 700, 464, 40, "#2a2024", "#150e0e")
    # the girl: tall, grey winter hat, straight grey coat, grey overshoes; rain and snow drops on her face and hair
    gl = woman(0, 0, 1.0, 1, dress="#8a8a90", hair="#5a3a22", style="bun", wide=.95, arm=[(-4, 70), (-2, 114)], arm2=[(-10, 70), (-8, 112)])
    gl += path("M-34 -150 L34 -150 L50 0 L-50 0 Z", "#8a8a90") + path("M-34 -150 L34 -150", "none", "#6a6a70", 6) + ell(-22, -4, 26, 12, "#4a4a50") + ell(26, -4, 26, 12, "#4a4a50") + line(0, -250, 0, -150, "#6a6a70", 3, op(.5))
    gl += hat_f(0, 0, 1.0, 1, "#8e8e94", 5, -290).replace('transform="translate(0 0) scale(1.000 1.000)"', '')
    gl += "".join(circ(x, y, 2.4, "#eaf0f8", op(.9)) for x, y in ((-6, -306), (12, -296), (20, -284), (-2, -280), (-14, -288), (18, -312), (-18, -318), (6, -270)))
    b += g(gl, 800, 740, 1.15)
    # the young man (the narrator) at the left, holding the door: a plain dark jacket, seen three-quarter from the back
    b += man(430, 800, 1.12, 1, coat="#3a3a52", hair="#5a3a24", style="short", wide=1.0, arm=[(70, 60), (112, 20)], arm2=[(10, 70), (4, 122)])
    b += path("M1060 100 L1000 130 L1000 720 L1060 740 Z", "#4a2e1c") + circ(1022, 440, 8, GOLD)
    b += rect(0, 0, W, H, "#0a0c18", 0, op(.12)) + glow(430, 330, 360, "#ffcf80", .2)
    # a lamp inside the room, left, giving warm light
    b += lamp(190, 560, .9, "#c8603c", True) + rect(100, 560, 180, 16, "#4a2e1c") + rect(112, 576, 14, 130, "#3a2216") + rect(256, 576, 14, 130, "#3a2216")
    return b


def pic_05c():
    b = wall("#6a5a48", "#5c4c3a", "#33211a", 640)
    b += rect(0, 0, W, H, "#0a0a14", 0, op(.2))
    # a divan with the grey hat laid on it
    b += rect(0, 600, 640, 180, "#4a2a34", 20) + rect(0, 520, 640, 110, "#5a3440", 24) + path("M0 610 C160 580 460 580 640 610 L640 660 L0 660 Z", "#6a4250")
    b += g(ell(0, 0, 110, 22, "#7e7e84") + path("M-70 0 C-72 -70 72 -70 70 0 Z", "#7e7e84") + rect(-70, -22, 140, 12, "#5a5a62") + path("M-30 -64 C-10 -80 20 -80 40 -62", "none", "#9a9aa2", 4), 320, 590, 1.2)
    b += g(path("M-40 20 C-20 -40 40 -40 60 20 Z", "#6a6a70"), 100, 590, 1.0, 1, op(.0))
    # a small table with the samovar, glasses, a paper bag of rennet apples
    b += table(1000, 560, 640, 220, "#e4dcc8") + samovar(1180, 556, 1.25)
    b += g(cup(0, 0, 1.2), 830, 560) + g(cup(0, 0, 1.1), 910, 548) + plate(740, 560, "#d8c880", .9)
    b += path("M640 600 L720 520 L810 560 L760 632 Z", "#c8a86a") + path("M650 596 L720 528 L790 556", "none", "#a8884a", 4) + path("M690 596 q40 -30 70 -10", "none", "#8a6a3a", 3)
    for (x, y, c) in ((660, 590, "#c4c870"), (700, 570, "#a8b85a"), (740, 596, "#d4cc80")):
        pass
    b += circ(690, 540, 24, "#c8cc78") + circ(730, 528, 22, "#b0bc62") + circ(772, 546, 24, "#d8d088") + path("M690 526 q4 -14 12 -16 M731 514 q4 -12 12 -14", "none", "#5a4a2a", 3) + circ(684, 534, 5, "#e8ecb0", op(.6)) + circ(766, 540, 5, "#f0eac0", op(.6))
    b += path("M610 560 L690 512 L790 540 L760 600 L650 610 Z", "#c8a86a", e=op(.0))
    # a lamp just lit on the shelf above, glow, and the window with March dusk
    b += window(1160, 120, 260, 300, ("#2a3a5a", "#4a5a7a"), rain=False, curtain="#4a3a50", garden=False)
    b += lamp(640, 400, .9, "#c8603c", True) + rect(520, 400, 240, 14, "#4a2e1c")
    b += glow(900, 460, 520, "#ffc873", .28)
    b += rug(760, 850, 880, "#4a2c3c")
    return b


def pic_05e():
    b = wall("#6a4a38", "#5c3e2e", "#3a2418", 680)
    # frosted windows, deep blue evening snow outside
    for wx in (110, 1180):
        b += rect(wx - 14, 100, 328, 420, "#3a2216") + rect(wx, 114, 300, 392, "#1a2848") + pane_frost(wx, 114, 300, 392, wx) + line(wx + 150, 114, wx + 150, 506, "#3a2216", 10) + line(wx, 300, wx + 300, 300, "#3a2216", 8) + rect(wx - 20, 506, 340, 20, "#3a2216")
        b += "".join(circ(R(wx + k).uniform(wx, wx + 300), R(wx + 99 + k).uniform(120, 500), 3, "#fff", op(.5)) for k in range(22))
    # the piano against the back wall (frontal), a lamp on it
    b += rect(520, 270, 520, 400, "#241418", 8) + rect(500, 250, 560, 26, "#34242a", 6) + rect(540, 300, 480, 90, "#34242a", 6) + rect(530, 480, 500, 30, "#f0e8d8") + "".join(rect(540 + k * 20, 480, 10, 20, INK) for k in range(0, 24, 1) if k % 7 not in (2, 6)) + rect(500, 500, 560, 26, "#34242a") + rect(520, 526, 40, 170, "#241418") + rect(1000, 526, 40, 170, "#241418")
    b += rect(560, 308, 130, 76, "#f0e8d8", 2) + "".join(line(570, 322 + k * 14, 680, 322 + k * 14, "#6a5a52", 2) for k in range(4)) + rect(820, 310, 120, 76, "#f0e8d8", 2) + "".join(line(830, 324 + k * 14, 930, 324 + k * 14, "#6a5a52", 2) for k in range(4))
    b += lamp(780, 260, .75, "#d86a3a", True)
    # a stool; the two players seen from behind: a meek red-haired gentleman and a young woman in a plum dress
    b += rect(560, 700, 440, 22, "#3a2216", 6) + rect(580, 722, 16, 100, "#3a2216") + rect(960, 722, 16, 100, "#3a2216")
    b += back_fig(690, 740, 1.12, "#4a5a42", "#b8542a", dress=False)
    b += back_fig(870, 740, 1.05, "#5a2a4a", "#4a2c1c", dress=True)
    b += path("M668 470 C660 460 650 450 640 450", "none", "#4a5a42", 18, op(.0))
    # the dining table with a samovar, right, and tea things; the room is warm and snow-quiet
    b += table(1370, 640, 380, 200, "#e8dec8") + samovar(1400, 640, 1.25) + g(cup(0, 0, 1.0), 1290, 640) + g(cup(0, 0, 1.0), 1340, 650) + plate(1500, 640, "#c8903c", .5)
    b += glow(780, 300, 500, "#ffc060", .38) + glow(1400, 500, 400, "#ffb860", .2)
    b += rug(800, 860, 900, "#5a2a3c")
    b += rect(0, 0, W, H, "#0a0c1c", 0, op(.1))
    return b


# ================================================================ VI  A LATE HOUR
def moonsky(seed, n=90, top="#0c1124", bot="#2c3a62", mx=1150, my=170, mr=70, stars_=True):
    b = vgrad(0, 0, W, 640, top, bot)
    if stars_:
        b += "".join(circ(r.uniform(0, W), r.uniform(0, 400), r.uniform(1, 2.4), "#f4efd8", op(f"{r.uniform(.3, .8):.2f}")) for r in [R(seed)] for _ in range(n))
    b += glow(mx, my, mr * 7, "#cfd8f0", .38) + circ(mx, my, mr, "#f4efd4") + circ(mx - mr * .3, my - mr * .2, mr * .16, "#e0d8b8", op(.6)) + circ(mx + mr * .25, my + mr * .3, mr * .22, "#e0d8b8", op(.5))
    return b


def pic_06a():
    b = moonsky(71, 110, mx=1180, my=190, mr=78)
    b += cloudbank(72, 80, 360, 5, ["#2a3558", "#34426a"], (160, 320), (14, 28), .45)
    # far land and the river with the moon path, the humped old bridge
    b += vgrad(0, 520, W, 380, "#12182a", "#0a0e1a")
    b += path("M0 560 L1600 560 L1600 640 C1100 670 500 650 0 660 Z", "#2a3a60") + path("M1060 560 L1300 560 L1330 640 L1030 640 Z", "#dfe4ee", e=op(.35))
    b += "".join(line(1060 + k * 14, 562 + k * 5, 1200 + k * 12, 562 + k * 5, "#f4efd8", 2, op(.35)) for k in range(14))
    b += path("M0 600 C200 560 420 520 640 560 L700 566 L700 640 L0 660 Z", "#0a0f1c")
    b += path("M300 640 C420 560 560 556 660 640 Z", "#1a2236") + path("M300 640 L660 640", "none", "#0a0e18", 8)
    # the town on the rise: dark gardens, a fire tower, a cathedral with a pale bell tower
    b += path("M0 560 C200 500 400 470 700 480 L700 560 Z", "#0c1018") + rect(430, 380, 18, 110, "#0c1018") + path("M420 380 L439 340 L458 380 Z", "#0c1018") + rect(432, 396, 14, 14, "#c8a860", 2, op(.4))
    b += "".join(ell(60 + k * 80, 500 + (k % 3) * 6, 70, 40, "#0a0e18") for k in range(10)) + rect(520, 410, 60, 70, "#2a3250") + path("M510 410 L550 360 L590 410 Z", "#2a3250") + circ(550, 350, 6, "#c8a860", op(.6))
    # the road toward the viewer from the bridge to the old man at the edge of the town
    b += path("M600 900 C660 800 700 700 680 640 L720 640 C760 700 900 800 1120 900 Z", "#3a3e50") + path("M690 900 C700 800 704 720 700 640", "none", "#5a6078", 3, op(.4))
    b += puddles(73, 700, 880, 0, "#000", "#fff")
    # the late traveller: seen from behind, a long overcoat, a hat, a stick; small beside the town edge
    b += man(900, 830, 1.15, 1, coat="#1c2030", hair="#c8c4bc", style="back", wide=1.1, arm=[(10, 70), (14, 120)], arm2=[(-14, 70), (-12, 118)]) + g(path("M-30 -326 C-32 -362 34 -362 32 -326 Z", "#10121a") + ell(0, -326, 42, 8, "#10121a"), 900, 830, 1.15)
    b += line(930, 830, 950, 690, "#4a3a2a", 6)
    b += g(ell(0, 0, 60, 10, "#000"), 905, 836, 1.0, 1, op(.4))
    b += rect(0, 0, W, H, "#0a1030", 0, op(.08))
    return b


def moon_street_shadows(x0, x1, y, seed, n=30):
    r = R(seed)
    return "".join(ell(r.uniform(x0, x1), y + r.uniform(0, 160), r.uniform(20, 70), r.uniform(5, 18), "#0a0e18", op(f"{r.uniform(.3, .6):.2f}")) for _ in range(n))


def pic_06c():
    b = moonsky(81, 60, mx=800, my=190, mr=84)
    # the street receding between white houses (left lit by the moon) and dark garden fences (right)
    b += rect(0, 400, W, 500, "#202a44")
    b += path("M0 900 L560 520 L1040 520 L1600 900 Z", "#7e86a0")
    b += path("M600 900 C640 760 690 640 760 520 L840 520 C900 640 980 760 1180 900 Z", "#9aa2bc", e=op(.55))
    # left: white house fronts in perspective with dark windows and a shuttered gate
    b += path("M0 80 L560 400 L560 540 L0 760 Z", "#dfe4ee") + path("M0 80 L560 400 L560 440 L0 150 Z", "#9aa2b8")
    for k in range(5):
        t = k / 5
        x = 40 + k * 100 - 4 * k
        b += path(f"M{x} {200+k*40} L{x+60-k*6} {220+k*40} L{x+60-k*6} {320+k*50} L{x} {300+k*55} Z", "#1c2238")
    b += path("M0 0 L560 400 L560 360 L0 0 Z", "#9aa2b8", e=op(.0))
    b += rect(470, 330, 90, 210, "#c8d0e0") + path("M470 330 L470 540 L440 560 L440 350 Z", "#a8b0c8")
    # right: a long dark fence with garden trees, one white house far off
    b += path("M1600 120 L1040 400 L1040 540 L1600 800 Z", "#0e1222")
    b += "".join(tree(1200 + k * 110, 470 + k * 30, 380 - k * 40, "#10141c", ("#1a2230", "#223044", "#1c2a38"), 82 + k) for k in range(4)) + path("M1040 480 L1600 640 L1600 800 L1040 540 Z", "#1a1e30")
    b += "".join(rect(1040 + k * 70, 480 + k * 16, 10, 80 + k * 6, "#2a3048") for k in range(8))
    # trees overhanging, a branch silhouette crossing the moon, lace shadows on the pavement
    b += path("M-40 90 C200 120 360 30 640 60 C720 66 760 40 840 30", "none", "#080c18", 14) + path("M840 30 C920 40 1000 80 1200 60 C1350 44 1500 80 1700 40", "none", "#080c18", 12)
    r = R(83)
    for _ in range(46):
        cx = r.choice([r.uniform(500, 1100)]); cy = r.uniform(30, 150)
        b += ell(cx, cy, r.uniform(26, 56), r.uniform(10, 22), "#0a1020", op(f"{r.uniform(.8, 1):.2f}"))
    b += glow(800, 190, 460, "#cfd8f0", .12)
    b += moon_street_shadows(200, 900, 640, 84, 34) + path("M560 900 C700 820 760 700 800 560", "none", "#080c18", 30, op(.28))
    b += "".join(path(f"M{x} {y} q30 -20 60 0 q-30 20 -60 0", "none", "#0a0e18", 3, op(.4)) for x, y in ((380, 760), (520, 700), (640, 840), (720, 640), (440, 640), (320, 700)))
    b += rect(0, 0, W, H, "#0a1030", 0, op(.05))
    return b


def pic_06d():
    b = moonsky(91, 80, mx=1260, my=150, mr=66)
    # the empty Old Street receding behind him, a long line of sleeping houses
    b += rect(0, 380, W, 520, "#1c2440") + path("M0 900 L440 440 L1160 440 L1600 900 Z", "#6a7292")
    b += path("M620 900 C660 760 700 600 790 440 L850 440 C910 580 1000 760 1160 900 Z", "#8a92ae", e=op(.4))
    b += path("M0 400 L440 440 L440 470 L0 600 Z", "#9aa2bc") + path("M1600 360 L1160 440 L1160 470 L1600 620 Z", "#10162a")
    b += "".join(rect(x, 330 + (x / 1600) * 100, 50, 80, c) for x, c in ((60, "#10162a"), (200, "#2a3250"), (330, "#10162a"))) + "".join(path(f"M{x} {y} L{x+70} {y} L{x+60} {y+20} Z", "#0e1226") for x, y in ((1040, 380), (1120, 392)))
    # the locked merchant's house with heavy gates, tall plaster wall, shutters, a stone gate
    hx, hy = 400, 860
    b += rect(hx - 340, hy - 560, 700, 560, "#a8a4a8") + path(f"M{hx-370} {hy-556} L{hx-300} {hy-640} L{hx+320} {hy-640} L{hx+390} {hy-556} Z", "#241c28") + rect(hx - 340, hy - 560, 700, 560, "#0a1030", 0, op(.3))
    for k in range(3):
        b += rect(hx - 290 + k * 130, hy - 460, 70, 130, "#10121e") + line(hx - 255 + k * 130, hy - 460, hx - 255 + k * 130, hy - 330, "#303450", 4) + rect(hx - 304 + k * 130, hy - 468, 98, 10, "#7a7a84")
    b += rect(hx + 90, hy - 470, 220, 470, "#3a2c24") + rect(hx + 100, hy - 460, 200, 450, "#4a382c") + "".join(line(hx + 100 + k * 40, hy - 460, hx + 100 + k * 40, hy - 10, "#2a1e16", 4) for k in range(1, 5)) + "".join(rect(hx + 100, hy - 440 + k * 100, 200, 10, "#1c1410") for k in range(4)) + rect(hx + 190, hy - 280, 22, 40, "#8a8a92", 3) + circ(hx + 160, hy - 220, 12, "#1c1c22") + circ(hx + 240, hy - 220, 12, "#1c1c22") + path(f"M{hx+90} {hy-470} Q{hx+200} {hy-540} {hx+310} {hy-470}", "none", "#2a2420", 14)
    b += rect(hx - 340, hy - 10, 700, 14, "#7a7a84")
    # the hitching post and the old man sitting on it, in an overcoat and hat, seen from three-quarter behind
    b += rect(670, 700, 62, 190, "#3a2a1e", 8) + ell(701, 700, 34, 10, "#5a4430") + rect(662, 770, 78, 12, "#2a1e14")
    om = man(0, 0, 1, 1, coat="#1c2030", hair="#c8c4bc", style="short", beard=("#c8c4bc", 26), wide=1.05, sit=True, arm=[(14, 60), (46, 90)], arm2=[(0, 64), (22, 96)])
    om += path("M-30 -286 C-32 -322 34 -322 32 -286 Z", "#10121a") + ell(0, -286, 42, 8, "#10121a")
    b += g(om, 706, 812, 1.1, -1)
    b += ell(700, 892, 120, 16, "#000", op(.35))
    b += moon_street_shadows(300, 1200, 800, 92, 14)
    b += path("M1180 900 L1600 620 L1600 900 Z", "#10162a", e=op(.5))
    return b


def pic_06e():
    b = moonsky(101, 70, "#0a0f20", "#26345a", 480, 140, 66)
    b += cloudbank(102, 120, 300, 4, ["#2a3658"], (140, 260), (12, 22), .35)
    # the house behind: a roof of scales gleaming in the moon, a green low star above the neighbouring garden
    b += vgrad(0, 440, W, 460, "#0e1526", "#06090f")
    b += path("M1000 520 L1180 380 L1500 380 L1600 520 Z", "#4a5a7a")
    for row in range(5):
        for col in range(14):
            x = 1020 + col * 40 + (row % 2) * 20 - row * 28
            y = 392 + row * 28
            if 1000 < x + 20 < 1600:
                b += path(f"M{x} {y} q20 28 40 0", "none", "#a8b8d4", 2, op(.55))
    b += rect(1030, 520, 540, 160, "#202c44") + rect(1090, 560, 40, 56, "#ffd890", 2, op(.0)) + rect(1190, 560, 40, 56, "#10162a") + rect(1390, 560, 40, 56, "#10162a")
    b += glow(930, 330, 120, "#8ae8a0", .6) + circ(930, 330, 9, "#b8ffc8") + path("M916 330 L944 330 M930 316 L930 344", "none", "#cfffd8", 2, op(.8))
    b += path("M0 500 C300 470 560 490 820 480 C1000 474 1100 500 1300 490 L1600 500 L1600 900 L0 900 Z", "#0a1020")
    # old apple trees: thick trunks, crowns as clouds of leaves, a few apples
    def apple(x, base, h, seed):
        r = R(seed)
        b = path(f"M{x-30} {base} C{x-20} {base-h*.5:.0f} {x-40} {base-h*.7:.0f} {x-60} {base-h*.85:.0f} L{x+60} {base-h*.85:.0f} C{x+30} {base-h*.6:.0f} {x+40} {base-h*.3:.0f} {x+34} {base} Z", "#10141a")
        b += path(f"M{x-6} {base-h*.6:.0f} C{x-80} {base-h*.8:.0f} {x-140} {base-h*.78:.0f} {x-200} {base-h*.9:.0f}", "none", "#10141a", 22) + path(f"M{x+6} {base-h*.6:.0f} C{x+90} {base-h*.74:.0f} {x+150} {base-h*.8:.0f} {x+220} {base-h*.92:.0f}", "none", "#10141a", 20)
        for _ in range(34):
            b += ell(x + r.uniform(-260, 260), base - h * r.uniform(.78, 1.1), r.uniform(46, 90), r.uniform(28, 52), r.choice(["#16221e", "#1c2c26", "#122018", "#223228"]))
        for _ in range(16):
            b += ell(x + r.uniform(-240, 240), base - h * r.uniform(.78, 1.1), r.uniform(10, 20), r.uniform(6, 10), "#4a6a5a", op(.5))
        return b + "".join(circ(x + r.uniform(-200, 200), base - h * r.uniform(.8, 1.0), 5, "#c8c8a0", op(.5)) for _ in range(5))
    b += apple(260, 900, 700, 3) + apple(1340, 900, 760, 4)
    # a young couple on a bench seen from behind, sitting close
    b += rect(560, 676, 480, 22, "#3a2a1e", 6) + rect(580, 698, 18, 130, "#2a1c14") + rect(1010, 698, 18, 130, "#2a1c14") + rect(560, 590, 480, 16, "#3a2a1e", 6) + rect(580, 600, 14, 90, "#2a1c14") + rect(1010, 600, 14, 90, "#2a1c14")
    b += back_fig(760, 690, .9, "#2a3a52", "#3a2a1c", dress=False) + back_fig(850, 690, .86, "#9aa4bc", "#5a3a22", dress=True)
    b += ell(805, 894, 380, 16, "#000", op(.3)) + glow(805, 520, 240, "#a8b8e0", .1)
    b += "".join(ell(R(105 + k).uniform(300, 1300), R(205 + k).uniform(800, 890), 40, 7, "#4a5a7a", op(.18)) for k in range(12))
    b += rect(0, 0, W, H, "#0a1030", 0, op(.06))
    return b


def pic_06g():
    b = moonsky(111, 80, "#080c1c", "#1e2a4e", 1260, 140, 64)
    b += vgrad(0, 430, W, 470, "#0e1424", "#080a12")
    # the back wall at the end of the avenue, a low green star above it
    b += rect(500, 400, 600, 70, "#4a5068") + rect(500, 396, 600, 10, "#6a7290") + rect(500, 470, 600, 8, "#10162a")
    b += glow(900, 340, 120, "#8ae8a0", .6) + circ(900, 340, 8, "#c8ffd0") + glow(900, 340, 40, "#cfffd8", .7)
    # path (dry, pale) in one-point perspective, the avenue of old elms, limes, birches
    b += path("M800 470 L870 470 L1300 900 L300 900 Z", "#3a4260", e=op(.8)) + path("M820 470 L850 470 L980 900 L680 900 Z", "#5a6288", e=op(.4))
    def trunk(x, base, h, w, bark, birch=False):
        t = path(f"M{x-w} {base} L{x-w*.7:.0f} {base-h} L{x+w*.7:.0f} {base-h} L{x+w} {base} Z", bark)
        if birch:
            t += "".join(rect(x - w * .6, base - h + k * h / 9, w * 1.2, 6, "#1a1a22") for k in range(1, 9))
        return t
    seq = [(760, 500, 180, 7), (870, 500, 180, 7), (700, 530, 250, 9), (930, 530, 250, 9), (620, 580, 380, 14), (1010, 580, 380, 14), (500, 680, 520, 22), (1140, 680, 520, 22), (330, 820, 700, 36), (1330, 820, 700, 36), (60, 900, 900, 70), (1580, 900, 900, 70)]
    for i, (x, base, h, w) in enumerate(seq):
        birch = (i % 4 == 2)
        b += trunk(x, base, h, w, "#d8d6d0" if birch else ("#1c1e2c" if i % 2 else "#1a1c28"), birch)
    # canopy: dark leafy shapes overhead on both sides, the moon sky between
    r = R(113)
    for _ in range(60):
        side = r.choice([0, 1])
        x = r.uniform(-60, 520) if side == 0 else r.uniform(1080, 1660)
        y = r.uniform(-60, 360 if abs(x - 800) < 500 else 300)
        b += ell(x, y, r.uniform(60, 140), r.uniform(34, 70), r.choice(["#0a1018", "#0e1620", "#12202a", "#0a0e18"]))
    # crosses scattered between the trees, small and large
    for k, (x, y, h) in enumerate(((560, 560, 90), (1040, 560, 90), (700, 590, 56), (900, 590, 56), (430, 700, 150), (1180, 700, 150), (180, 760, 190), (1450, 780, 220), (360, 600, 100), (1260, 610, 100))):
        w = h * .5
        b += line(x, y, x, y - h, "#2a2e44", max(3, h * .05)) + line(x - w / 2, y - h * .68, x + w / 2, y - h * .68, "#2a2e44", max(3, h * .05)) + line(x - w / 2.5, y - h * .88, x + w / 2.5, y - h * .88, "#2a2e44", max(2, h * .03)) if False else \
            line(x, y, x, y - h, "#222642", max(4, h * .06)) + line(x - w / 2, y - h * .7, x + w / 2, y - h * .7, "#222642", max(4, h * .06)) + line(x - w * .6, y - h * .5, x + w * .6, y - h * .5, "#222642", 0.01)
    # the narrow stone slab in dry grass beside the back wall
    b += path("M300 440 L1300 440 L1300 470 L300 470 Z", "#1a2236", e=op(.0)) + path("M560 470 L640 470 L630 478 L570 478 Z", "#00000040")
    b += rect(850, 440, 80, 44, "#aab0c0", 2) + rect(850, 440, 80, 6, "#e8ecf4") + glow(890, 462, 120, "#cfd8f0", .18)
    b += tufts(115, 440, 500, 22, "#6a6a48", W) .replace('stroke="#6a6a48"', 'stroke="#7a7a56"')
    b += ell(900, 900, 700, 50, "#000", op(.2)) + rect(0, 0, W, H, "#0a1030", 0, op(.06))
    return b


PICS = {"01a_tula_road_inn": pic_01a, "01c_the_innkeeper": pic_01c, "01e_road_at_sunset": pic_01e,
        "02a_rooms_near_arbat": pic_02a, "02b_moscow_station_rain": pic_02b, "02c_compartment_night": pic_02c, "02e_sunset_clouds": pic_02e,
        "03a_christmas_house": pic_03a, "03b_masha_on_the_chest": pic_03b, "03d_candles_in_the_hall": pic_03d, "03e_old_prince_at_krutye_gory": pic_03e,
        "04a_storm_on_the_highway": pic_04a, "04b_pronin_inn_yard": pic_04b, "04c_lamp_in_the_dark_hut": pic_04c, "04e_sunrise_farewell": pic_04e,
        "05a_painters_studio": pic_05a, "05b_girl_at_the_door": pic_05b, "05c_tea_and_apples": pic_05c, "05e_winter_in_the_country": pic_05e,
        "06a_late_traveller": pic_06a, "06c_sleeping_town_gardens": pic_06c, "06d_sitting_on_a_post": pic_06d, "06e_garden_bench_apple_trees": pic_06e, "06g_the_cemetery_grave": pic_06g}
FX = {"01a_tula_road_inn": "rain", "02b_moscow_station_rain": "rain", "04a_storm_on_the_highway": "rain",
      "03a_christmas_house": "flicker", "03b_masha_on_the_chest": "flicker", "03d_candles_in_the_hall": "flicker"}
