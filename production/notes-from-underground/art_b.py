#!/usr/bin/env python3
"""Notes from Underground, pictures 16-30 (Part One: the narrator's arguments, the crystal palace, the cellar, the closing window)."""
from art_common import *
from artlib import _id


# ---------------------------------------------------------------- small helpers of this module
def rg(inner, x=0, y=0, s=1.0, rot=0, flip=1):
    return f'<g transform="translate({x:.0f} {y:.0f}) rotate({rot:.1f}) scale({s*flip:.3f} {s:.3f})">{inner}</g>'


def sil(inner, col="#140a0e", o=1.0):
    i = _id()
    return (f'<defs><filter id="{i}" x="-30%" y="-30%" width="160%" height="160%"><feFlood flood-color="{col}"/>'
            f'<feComposite in2="SourceAlpha" operator="in"/></filter></defs><g filter="url(#{i})" opacity="{o}">{inner}</g>')


def face(x, y, s=1.0, flip=1, kind="smile", tall=1.0, sit=False, woman_=False):
    """a mouth (and brows) on a man()/woman() drawn with the same x, y, s, flip."""
    if woman_:
        hx, hy = 5, (-108 if sit else -140) - 112 - 38
    else:
        hip = -100 if sit else -140 * tall
        hx, hy = 6, hip - 122 * tall - 40
    m = "#6a2a2a"
    if kind == "smile":
        b = path(f"M{hx+5} {hy+15} Q{hx+11} {hy+21} {hx+18} {hy+13}", "none", m, 3)
    elif kind == "sly":
        b = path(f"M{hx+6} {hy+18} Q{hx+12} {hy+19} {hx+18} {hy+12}", "none", m, 3) + line(hx + 7, hy - 14, hx + 18, hy - 11, "#3a2a24", 3)
    elif kind == "laugh":
        b = path(f"M{hx+4} {hy+13} Q{hx+11} {hy+28} {hx+19} {hy+12} Z", "#4a1616") + line(hx + 6, hy - 13, hx + 18, hy - 16, "#3a2a24", 3)
    elif kind == "jeer":
        b = path(f"M{hx+4} {hy+15} Q{hx+12} {hy+25} {hx+19} {hy+10} Q{hx+12} {hy+16} {hx+4} {hy+15} Z", "#4a1616") + line(hx + 5, hy - 10, hx + 18, hy - 17, "#2a1a14", 3)
    elif kind == "shock":
        b = ell(hx + 12, hy + 18, 4, 5.5, "#4a1616") + line(hx + 6, hy - 17, hx + 18, hy - 17, "#2a1a14", 3)
    else:
        b = line(hx + 6, hy + 16, hx + 17, hy + 16, m, 3)
    return g(b, x, y, s, flip)


def column(x, top, bot, w=80, col="#cfc4a8", shade="#a89c80"):
    b = rect(x - w / 2, top, w, bot - top, col) + "".join(line(x - w / 2 + k * w / 6, top + 10, x - w / 2 + k * w / 6, bot - 10, shade, 3) for k in range(1, 6))
    b += rect(x - w / 2 - 16, top - 26, w + 32, 26, col, 3) + rect(x - w / 2 - 8, top - 10, w + 16, 10, shade) + rect(x - w / 2 - 14, bot, w + 28, 24, shade, 3)
    return b


def ant(x, y, s=1.0, rot=0, col="#1c100c"):
    b = ell(-7, 0, 5, 3.5, col) + circ(0, 0, 2.6, col) + circ(6, 0, 3, col) + "".join(line(d, 0, d - 2, k * 6, col, 1.2) for d in (-2, 1, 4) for k in (-1, 1))
    return rg(b, x, y, s, rot)


def hen(x, y, s=1.0, flip=1):
    b = ell(0, -30, 34, 24, "#c89a64") + path("M-30 -36 L-52 -66 L-40 -30 Z", "#8a5a34") + circ(28, -58, 13, "#c89a64") + path("M22 -72 Q28 -82 34 -72 Q38 -78 40 -68 Z", "#c0382c")
    b += path("M40 -58 L50 -54 L40 -51 Z", "#d9a23a") + circ(32, -61, 2.2, INK) + path("M34 -48 Q38 -40 33 -40 Z", "#c0382c") + line(-6, -8, -8, 0, "#c8902a", 3) + line(8, -8, 10, 0, "#c8902a", 3)
    b += path("M-14 -40 Q4 -22 22 -36", "none", "#a87a48", 4)
    return g(b, x, y, s, flip)


def boot_legs(x, y, s=1.0, step=0, trousers="#26222a"):
    b = limb(f"M-10 -160 L{-18-step} 0", trousers, 30) + limb(f"M16 -160 L{22+step} 0", trousers, 30)
    b += path(f"M{-34-step} 0 L{-34-step} -14 L{-6-step} -16 L{6-step} -2 L{8-step} 4 L{-34-step} 4 Z", "#14100e") + path(f"M{8+step} 0 L{8+step} -14 L{36+step} -16 L{48+step} -2 L{50+step} 4 L{8+step} 4 Z", "#14100e")
    return g(b, x, y, s)


def ysnow(seed, n, x0, x1, y0, y1, col="#e6d68e", o=.85):
    r = R(seed)
    return "".join(circ(r.uniform(x0, x1), r.uniform(y0, y1), r.uniform(2.5, 6.5), col, op(f"{r.uniform(.35, o):.2f}")) for _ in range(n))


def palace(cx, base, w, h, seed=1):
    """the crystal palace: glass and iron, lit from within; (cx, base) = middle of its foot."""
    x0 = cx - w / 2
    b = glow(cx, base - h * .45, w * .75, "#ffe6a0", .55)
    gid = _id()
    b += f'<defs><linearGradient id="{gid}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#d8eef4"/><stop offset=".5" stop-color="#fff2c0"/><stop offset="1" stop-color="#ffd27a"/></linearGradient></defs>'
    vw, vh = w * .15, h * .34
    shape = (f"M{x0} {base} L{x0} {base-h*.42:.0f} L{x0+w*.1:.0f} {base-h*.42:.0f} L{x0+w*.1:.0f} {base-h*.6:.0f} L{cx-vw:.0f} {base-h*.6:.0f} L{cx-vw:.0f} {base-h*.66:.0f} "
             f"A{vw:.0f} {vh:.0f} 0 0 1 {cx+vw:.0f} {base-h*.66:.0f} L{cx+vw:.0f} {base-h*.6:.0f} L{x0+w*.9:.0f} {base-h*.6:.0f} L{x0+w*.9:.0f} {base-h*.42:.0f} L{x0+w} {base-h*.42:.0f} L{x0+w} {base} Z")
    b += path(shape, f"url(#{gid})")
    grid = ""
    for k in range(1, 48):
        xx = x0 + k * w / 48
        grid += line(xx, base, xx, base - h * (.42 if (xx < x0 + w * .1 or xx > x0 + w * .9) else .6 if abs(xx - cx) > vw else .66), "#4a5a6a", 2, op(.55))
    for fy in (.14, .28, .42, .51):
        grid += line(x0 if fy < .43 else x0 + w * .1, base - h * fy, x0 + w if fy < .43 else x0 + w * .9, base - h * fy, "#3a4a5a", 3, op(.6))
    for k in range(1, 6):
        grid += path(f"M{cx-vw*k/6:.0f} {base-h*.66:.0f} A{vw*k/6:.0f} {vh*k/6:.0f} 0 0 1 {cx+vw*k/6:.0f} {base-h*.66:.0f}", "none", "#4a5a6a", 2, op(.5))
    for k in range(-5, 6):
        a = math.pi / 2 + k * math.pi / 12
        grid += line(cx, base - h * .66, cx + vw * math.cos(a), base - h * .66 - vh * math.sin(a), "#4a5a6a", 2, op(.5))
    b += grid + path(shape, "none", "#2a3644", 4)
    b += glow(cx, base - h * .7, vw * 1.6, "#ffffff", .5) + rect(cx - 4, base - h * .66 - vh - 50, 8, 52, "#2a3644") + path(f"M{cx+4} {base-h*.66-vh-48:.0f} l30 8 l-30 8 Z", "#a8a8b0")
    r = R(seed)
    for _ in range(int(w / 12)):
        px, ph = r.uniform(x0 + 20, x0 + w - 20), r.uniform(12, 18) * w / 1200
        b += rect(px - ph * .2, base - ph * 1.6, ph * .4, ph * 1.6, "#3a2a2a", 2) + circ(px, base - ph * 1.8, ph * .28, "#3a2a2a")
    return b


def wheelbarrow(x, y, s=1.0, flip=1, load=True):
    b = circ(80, -22, 22, "#3a2a1c") + circ(80, -22, 8, "#6a5a40") + path("M-60 -40 L70 -40 L90 -90 L-80 -90 Z", "#6a4a2c") + line(-80, -88, -150, -60, "#4a3020", 8) + line(-40, -40, -50, 0, "#4a3020", 8)
    if load:
        b += "".join(ell(-50 + k * 26, -96 - (k % 2) * 8, 18, 12, c) for k, c in enumerate(("#9a948a", "#7a766e", "#aaa49a", "#8a847a", "#9a948a")))
    return g(b, x, y, s, flip)


def hat2(x, y, s=1.0, flip=1):
    return hat_on(x, y, s, flip, dy=-328)


# ---------------------------------------------------------------- 16
def p16_cleopatra_pins():
    b = rect(0, 0, W, 660, "#4e1614") + rect(0, 0, W, 60, "#2a0c0c") + rect(0, 60, W, 30, GOLD) + "".join(rect(x, 66, 22, 18, "#2a5a66") for x in range(8, W, 54))
    b += rect(0, 90, W, 8, "#7a4a22") + "".join(path(f"M{x} 600 Q{x+20} 560 {x+40} 600 Z", "#7a2a20") for x in range(0, W, 40)) + rect(0, 600, W, 60, "#3a100e")
    b += vgrad(0, 660, W, 240, "#6a3a1c", "#1e0e08") + "".join(line(800 + (x - 800) * .5, 660, x, 900, "#000", 3, op(.25)) for x in range(-600, 2300, 140))
    # drapes
    for cx in (630, 970):
        b += path(f"M{cx-170} 98 Q{cx} 250 {cx+170} 98 Z", "#8a1c1c") + path(f"M{cx-170} 98 Q{cx} 210 {cx+170} 98", "none", GOLD, 5)
    # pillars with lotus capitals
    for x in (90, 410, 1190, 1510):
        b += rect(x - 55, 150, 110, 480, "#c8a06a") + "".join(rect(x - 55, 210 + k * 100, 110, 12, c) for k, c in enumerate(("#2a5a66", "#8a2a20", "#2a5a66", "#8a2a20")))
        b += path(f"M{x-55} 150 C{x-96} 100 {x-70} 96 {x-46} 100 L{x+46} 100 C{x+70} 96 {x+96} 100 {x+55} 150 Z", GOLD) + "".join(line(x + d, 104, x + d * .8, 148, "#8a5a22", 3) for d in (-40, -20, 0, 20, 40))
        b += rect(x - 70, 628, 140, 28, "#8a6a3a", 3) + rect(x - 55, 150, 22, 480, "#00000022")
    # torches
    for x in (250, 1350):
        b += glow(x, 250, 300, "#ffa040", .6) + rect(x - 6, 270, 12, 120, "#3a2216") + path(f"M{x-30} 270 L{x+30} 270 L{x+18} 300 L{x-18} 300 Z", GOLD)
        b += path(f"M{x-26} 270 C{x-34} 230 {x-8} 220 {x} 180 C{x+10} 210 {x+36} 228 {x+26} 270 Z", "#ff9a30") + path(f"M{x-12} 270 C{x-14} 246 {x} 236 {x+2} 214 C{x+10} 240 {x+16} 252 {x+12} 270 Z", "#ffe07a")
    # dais
    b += rect(400, 800, 560, 26, "#9a7a44", 4) + rect(380, 826, 600, 20, "#7a5a30", 4)
    # feather fan on a stand behind her
    b += line(480, 830, 500, 300, "#2a1a10", 9)
    for k in range(-4, 5):
        a = math.radians(-90 + k * 15)
        b += path(f"M500 300 Q{500+90*math.cos(a)-20:.0f} {300+90*math.sin(a):.0f} {500+150*math.cos(a):.0f} {300+150*math.sin(a):.0f} Q{500+90*math.cos(a)+20:.0f} {300+90*math.sin(a):.0f} 500 300 Z",
                  "#e8e2d0" if k % 2 else "#2a6a6a")
    b += circ(500, 300, 14, GOLD)
    # banquet on the right: guests behind a low table
    b += man(1240, 770, 1.0, -1, sit=True, coat="#7a2626", hair="#1a1210", shirt=GOLD, arm=[(30, 40), (60, 20)])
    b += woman(1430, 770, 1.0, -1, sit=True, dress="#2a5a66", hair="#120c0c", style="long", collar=GOLD)
    b += rect(1060, 640, 500, 22, "#6a3a1c", 4) + rect(1060, 662, 500, 70, "#4a2412") + "".join(rect(1080 + k * 120, 732, 18, 70, "#3a1c0c") for k in range(4)) + rect(1060, 660, 500, 8, GOLD)
    for k, x in enumerate((1110, 1230, 1350, 1470)):
        b += ell(x, 640, 46, 10, GOLD) + ell(x, 634, 34, 8, "#e0b860")
        if k % 2 == 0:
            b += "".join(circ(x - 14 + (j % 3) * 12, 624 - (j // 3) * 10, 7, "#5a2a5a") for j in range(7))
        else:
            b += circ(x - 10, 622, 14, "#b02a2a") + circ(x + 12, 624, 12, "#d88a2a")
    b += path("M1170 640 L1160 580 Q1180 560 1200 580 L1190 640 Z", GOLD) + path("M1410 640 L1404 590 Q1420 572 1436 590 L1430 640 Z", GOLD)
    # Cleopatra
    cx, cy, s = 660, 802, 1.55
    b += woman(cx, cy, s, 1, dress="#f2eee2", hair="#140c10", style="long", collar=GOLD, arm=[(36, 50), (86, 76)], arm2=[(-12, 58), (4, 100)])
    b += face(cx, cy, s, 1, "flat", woman_=True)
    b += g(rect(-22, -312, 50, 9, GOLD, 3) + path("M26 -316 Q38 -326 34 -306 Z", GOLD) + circ(30, -316, 4, "#2a8a7a") + path("M-24 -246 Q4 -214 30 -246 L30 -232 Q4 -196 -24 -232 Z", GOLD)
           + rect(-23, -156, 48, 9, GOLD) + line(-4, -146, 6, -40, GOLD, 5) + line(86, -176, 116, -146, GOLD, 4) + circ(86, -178, 6, "#ffe07a"), cx, cy, s)
    b += glow(cx + 90 * s, cy - 176 * s, 40, "#fff0a0", .9)
    # the kneeling slave girl, face turned away, head bowed
    b += woman(930, 872, 1.15, 1, sit=True, dress="#a87850", hair="#2a1a14", style="long", tilt=28, arm=[(34, 36), (40, -6)], arm2=[(24, 48), (40, 20)], collar="#a87850")
    return b


# ---------------------------------------------------------------- 17
def p17_conquerors():
    b = vgrad(0, 0, W, 620, "#2a0a14", "#7a1c1c", "#c8401c", "#f09a44") + glow(820, 600, 420, "#ffd08a", .7) + circ(820, 600, 80, "#ffd890")
    r = R(17)
    for _ in range(14):
        x, y = r.uniform(-100, W), r.uniform(80, 420)
        b += ell(x, y, r.uniform(120, 300), r.uniform(8, 18), r.choice(["#4a1420", "#5a1a1c", "#3a0e18"]), op(".75"))
    b += rect(0, 590, W, 310, "#3a1612") + hill(620, "#4a1c14", 171, 14) + hill(690, "#341210", 172, 20)
    # tiny armies and smoke
    for k, (ax, ay) in enumerate(((180, 700), (560, 650), (1040, 680), (1360, 640))):
        for j in range(5):
            for i in range(16):
                b += rect(ax + i * 9 + j * 4, ay + j * 9, 3, 8, "#1a0a08") + line(ax + i * 9 + j * 4 + 1, ay + j * 9, ax + i * 9 + j * 4 + 1, ay + j * 9 - 8, "#1a0a08", 1)
        for j in range(7):
            b += circ(ax + 60 + j * 14 + r.uniform(-10, 10), ay - 20 - j * 34, 26 + j * 9, "#6a5a5a", op(f"{.42 - j*.05:.2f}"))
        b += glow(ax + 60, ay + 10, 70, "#ff8a3a", .5)
    # the hill in front
    b += path("M0 900 L0 760 C220 690 420 660 640 650 C860 640 1100 650 1300 690 C1440 720 1540 760 1600 780 L1600 900 Z", "#140a0c")
    # silhouettes: Attila on horseback, Stenka Razin with a cloak, Napoleon
    hsx = horse(0, 0, 1.0, 1, "#000") + man(30, -110, 1.0, 1, sit=True, arm=[(30, 40), (80, 20)]) + path("M14 -392 L38 -440 L50 -390 Z", "#000") + line(110, -250, 150, -560, "#000", 8) + path("M144 -560 L150 -600 L160 -560 Z", "#000")
    b += glow(390, 460, 260, "#ff9a50", .25) + sil(g(hsx, 390, 668, 1.0))
    raz = man(0, 0, 1, 1, arm=[(40, 50), (16, 112)], arm2=[(-30, 40), (-60, 120)]) + path("M-20 -260 C-120 -230 -220 -160 -250 -40 C-180 -60 -90 -40 -30 -10 L0 -250 Z", "#000") + rect(-20, -362, 52, 30, "#000", 8)
    b += glow(840, 420, 240, "#ffb060", .25) + sil(g(raz, 830, 648, 1.18, -1))
    nap = man(0, 0, 1, 1, wide=1.1, arm=[(-28, 60), (-24, 100)], arm2=[(-30, 60), (-28, 100)]) + path("M-60 -318 Q6 -370 72 -318 Q6 -340 -60 -318 Z", "#000") + path("M-50 -322 Q6 -400 62 -322 Z", "#000")
    b += glow(1220, 430, 240, "#ffb060", .25) + sil(g(nap, 1220, 668, 1.12, -1))
    return b


# ---------------------------------------------------------------- 18
def p18_gentleman_kicks_tables():
    b = drawing_room(18, warm=False) + glow(800, 300, 800, "#fff6d8", .35)
    # overturned table with flying logarithm books
    b += rg(rect(-170, -14, 340, 26, "#5a3a24", 4) + rect(-150, 12, 20, 140, "#3a2216") + rect(130, 12, 20, 140, "#3a2216"), 1050, 760, 1.0, 62)
    books = ((980, 420, -30, "#6a2a2a"), (1130, 330, 25, "#2a3a5a"), (1240, 470, 70, "#5a4a2a"), (900, 300, -60, "#3a4a3a"), (1080, 560, 15, "#6a2a2a"), (1200, 640, -10, "#2a3a5a"))
    for x, y, a, c in books:
        b += rg(rect(-60, -40, 120, 80, c, 4) + rect(-54, -34, 108, 68, "#efe6d2", 3) + rect(-60, -40, 14, 80, c), x, y, 1, a)
    r = R(18)
    for _ in range(22):
        x, y = r.uniform(820, 1380), r.uniform(160, 760)
        b += rg(rect(-20, -26, 40, 52, "#f4efe2") + "".join(line(-14, -18 + k * 8, 14, -18 + k * 8, "#9a9080", 1.5) for k in range(5)), x, y, 1, r.uniform(-70, 70))
    b += "".join(rg(rect(-60, -40, 120, 80, c, 4) + rect(-60, -40, 14, 80, c), x, 850, 1, a) for x, a, c in ((960, 8, "#5a4a2a"), (1160, -12, "#3a4a3a")))
    # the jeering gentleman, hands on hips, one foot still raised
    b += GENT(720, 845, 1.45, 1, n=0, arm=[(46, 60), (18, 118)], arm2=[(-44, 60), (-14, 118)]) + face(720, 845, 1.45, 1, "jeer", tall=.98)
    b += g(path("M-2 -10 L28 -34 L50 -40 L54 -24 L34 -18 L6 6 Z", "#14100e"), 760, 845, 1.45)
    # shocked gentlemen
    for x, n in ((1330, 1), (1490, 2)):
        b += GENT(x, 850, 1.25, -1, n=n, arm=[(34, 30), (42, -26)], arm2=[(30, 60), (40, 100)]) + face(x, 850, 1.25, -1, "shock", tall=.98 + .03 * n)
    # the narrator smiling at the edge
    b += UMO(150, 860, 1.3, 1, arm=[(14, 60), (30, 108)]) + face(150, 860, 1.3, 1, "sly")
    return b


# ---------------------------------------------------------------- 19
def p19_piano_key():
    b = vgrad(0, 0, W, 540, "#1a1410", "#3a2c22")
    for k in range(5):
        y = 120 + k * 80
        b += path(f"M-50 {y+40} Q800 {y-60} 1650 {y+40} L1650 {y+70} Q800 {y-30} -50 {y+70} Z", "#2a1e16" if k % 2 else "#33251a")
        for j in range(26):
            x = 40 + j * 60 + (k % 2) * 30
            yy = y + 40 - 100 * (1 - ((x - 800) / 850) ** 2)
            b += circ(x, yy + 2, 9, "#7a6a5a", op(".55")) + rect(x - 10, yy + 10, 20, 20, "#14100e", 4, op(".6"))
    b += glow(800, 420, 360, "#ffd890", .3) + line(800, 0, 800, 300, "#2a2018", 3) + path("M760 300 L840 300 L870 330 L730 330 Z", "#4a3a2a") + glow(800, 340, 160, "#fff0c0", .5)
    b += rect(650, 450, 300, 20, "#5a4a3a", 3) + rect(680, 470, 14, 60, "#3a2a1e") + rect(906, 470, 14, 60, "#3a2a1e") + path("M670 452 C700 420 900 420 930 452 Z", "#d8d0c0")
    b += GENT(560, 530, .42, 1, n=1) + GENT(1020, 530, .42, -1, n=2) + GENT(1110, 530, .42, -1, n=3)
    # skeleton on a stand
    sk = line(0, 0, 0, -330, "#5a4a3a", 5) + rect(-40, -4, 80, 8, "#5a4a3a") + circ(0, -300, 26, "#d8d0bc") + circ(-8, -302, 5, "#2a2018") + circ(10, -302, 5, "#2a2018")
    sk += line(0, -274, 0, -140, "#d8d0bc", 6) + "".join(path(f"M0 {-250+k*16} Q-34 {-244+k*16} -30 {-230+k*16} M0 {-250+k*16} Q34 {-244+k*16} 30 {-230+k*16}", "none", "#d8d0bc", 4) for k in range(6))
    sk += path("M-30 -140 Q0 -120 30 -140 L24 -122 L-24 -122 Z", "#d8d0bc") + path("M-36 -262 L-46 -190 L-42 -120 M36 -262 L46 -190 L42 -120 M-16 -126 L-20 -60 L-18 -10 M16 -126 L20 -60 L18 -10", "none", "#d8d0bc", 5)
    b += g(sk, 280, 540, 1.0) + glow(280, 400, 160, "#fff0d0", .15)
    # the fallboard and the keyboard in perspective
    b += rect(0, 500, W, 70, "#1a0e0c") + rect(0, 506, W, 10, "#3a2420") + rect(0, 560, W, 8, GOLD, 0, op(".6"))
    vx, vy, yf, yn = 800, -900, 568, 900
    k = (yf - vy) / (yn - vy)
    wk, x0 = 130, -45
    for i in range(13):
        xa, xb = x0 + i * wk, x0 + (i + 1) * wk
        fa, fb = vx + (xa - vx) * k, vx + (xb - vx) * k
        col = "#bfb59a" if i == 8 else "#f2ecdc"
        b += path(f"M{fa:.0f} {yf} L{fb:.0f} {yf} L{xb:.0f} {yn} L{xa:.0f} {yn} Z", col, "#8a8070", 3)
    for i in range(13):
        if i % 7 in (2, 6):
            continue
        xc = x0 + i * wk
        xa, xb = xc - wk * .3, xc + wk * .3
        t = .55
        ya = yf + (yn - yf) * t
        ka = (ya - vy) / (yn - vy)
        fa, fb = vx + (xa - vx) * k, vx + (xb - vx) * k
        na, nb = vx + (xa - vx) * ka, vx + (xb - vx) * ka
        b += path(f"M{fa:.0f} {yf} L{fb:.0f} {yf} L{nb:.0f} {ya:.0f} L{na:.0f} {ya:.0f} Z", "#16100e") + path(f"M{na:.0f} {ya:.0f} L{nb:.0f} {ya:.0f} L{nb:.0f} {ya+18:.0f} L{na:.0f} {ya+18:.0f} Z", "#2a201c")
    b += path(f"M{vx+(x0+8*wk-vx)*k:.0f} {yf} L{x0+8*wk:.0f} {yn} L{x0+8*wk+14:.0f} {yn} L{vx+(x0+8*wk-vx)*k+6:.0f} {yf} Z", "#00000040")
    # the tiny man on the pressed key
    b += ell(1066, 872, 60, 10, "#00000040") + UMO(1060, 870, .5, -1, arm=[(30, 20), (40, -30)], arm2=[(-30, 20), (-40, -30)]) + face(1060, 870, .5, -1, "shock")
    # a large cuffed hand from above
    hnd = rect(-110, -1100, 200, 760, "#1c1c26", 20) + rect(-120, -380, 220, 70, "#f4efe2", 10) + circ(-10, -345, 8, GOLD)
    hnd += ell(-40, -230, 100, 95, SKIN) + rect(-22, -190, 44, 196, SKIN, 22) + ell(-80, -160, 30, 50, SKIN) + ell(-122, -170, 26, 44, SKIN) + ell(-150, -200, 22, 36, SKIN)
    hnd += path("M40 -260 C90 -250 100 -200 80 -170 C60 -190 40 -200 30 -220 Z", SKIN2) + ell(0, -6, 14, 8, "#f6dcc8") + line(-14, -120, 14, -120, SKIN2, 3)
    b += ell(1000, 610, 80, 14, "#00000050") + rg(hnd, 1002, 600, 1.15, 22)
    return b


# ---------------------------------------------------------------- 20
def p20_caprice_gingerbread():
    b = drawing_room(20, warm=True, lamp_on=True)
    # the door on the left, with the narrator in it
    b += rect(40, 190, 260, 480, "#2a1a12", 4) + rect(56, 206, 228, 464, "#1a100c") + glow(170, 440, 200, "#ffc873", .15) + path("M284 206 L380 170 L380 700 L284 670 Z", "#6a4430")
    b += UMO(170, 860, 1.25, 1, arm=[(26, 40), (90, -10)]) + face(170, 860, 1.25, 1, "laugh") + rect(380, 170, 0, 0, "none")
    # neat bureau with ledgers and coins on the right
    b += rect(1280, 470, 280, 220, "#4a2e1c", 6) + rect(1296, 500, 248, 40, "#5a3a24", 3) + rect(1296, 556, 248, 40, "#5a3a24", 3) + rect(1296, 612, 248, 40, "#5a3a24", 3)
    for k in range(4):
        b += rect(1310, 436 - k * 26, 110, 24, ("#2a3a4a", "#3a2a2a", "#2a3a4a", "#4a3a2a")[k], 3) + rect(1318, 444 - k * 26, 94, 4, GOLD)
    b += "".join(ell(1470, 462 - k * 6, 26, 7, GOLD) for k in range(6)) + lamp(1500, 470, .55, "#c8a05a", halo=False)
    # the table with gingerbread being swept off
    b += table(760, 600, 440, 200, "#e6dfcf")
    r = R(20)
    for i in range(14):
        x, y = 640 + (i % 5) * 32 + r.uniform(-8, 8), 594 - (i // 5) * 18
        b += ell(x, y, 26, 14, "#a8642c") + path(f"M{x-14} {y-2} q7 -6 14 0 q7 6 14 0", "none", "#f4e8d0", 3)
    flying = ((560, 560, "#a8642c"), (500, 640, "#b8743a"), (440, 600, "#a8642c"), (520, 720, "#c8443a"), (470, 760, "#4a7a5a"), (590, 690, "#e8c84a"), (420, 700, "#b8743a"))
    for x, y, c in flying:
        b += rg(ell(0, 0, 24, 13, c) + path("M-12 -2 q6 -6 12 0 q6 6 12 0", "none", "#f4e8d0", 3), x, y, 1, r.uniform(-50, 50))
    for _ in range(20):
        x = r.uniform(380, 700)
        b += ell(x, r.uniform(800, 880), r.uniform(8, 18), r.uniform(5, 8), r.choice(["#a8642c", "#c8443a", "#e8c84a", "#4a7a5a", "#f4e8d0"]))
    for _ in range(9):
        b += ell(r.uniform(720, 1200), r.uniform(820, 890), 10, 4, GOLD)
    # the gentleman sweeping them away
    b += GENT(1010, 860, 1.4, -1, n=3, arm=[(54, 50), (130, 70)], arm2=[(40, 70), (60, 116)]) + face(1010, 860, 1.4, -1, "sly", tall=.98)
    return b


# ---------------------------------------------------------------- 21
def p21_colossus_motley():
    b = vgrad(0, 0, W, 600, "#2a1a3a", "#7a3a4a", "#d8703a", "#f4b060") + glow(1100, 560, 420, "#ffd890", .6)
    r = R(21)
    for _ in range(18):
        x, y = r.uniform(-100, W), r.uniform(40, 460)
        b += path(f"M{x:.0f} {y:.0f} q{r.uniform(80, 160):.0f} {-r.uniform(20, 50):.0f} {r.uniform(240, 420):.0f} {r.uniform(-10, 10):.0f} q-140 30 -{r.uniform(240, 400):.0f} 0 Z", r.choice(["#4a2a44", "#6a3040", "#8a4a4a", "#3a2240"]), e=op(".8"))
    b += vgrad(0, 580, W, 320, "#6a4a5a", "#2a2236") + "".join(line(1100 - w, 600 + k * 22, 1100 + w, 600 + k * 22, "#ffd890", 4, op(".45")) for k, w in enumerate((140, 120, 160, 90, 130, 70, 100, 60, 80, 40, 60, 30, 40)))
    # pyramid right
    b += path("M1180 600 L1420 270 L1700 600 Z", "#a8785a") + path("M1180 600 L1420 270 L1440 600 Z", "#d8a870") + "".join(line(1180 + k * 26, 600 - k * 36, 1440 + k * 2, 600 - k * 36, "#b8885a", 2, op(".5")) for k in range(1, 9))
    # moles and pedestals
    b += rect(360, 690, 290, 40, "#6a5a5a") + rect(950, 690, 300, 40, "#6a5a5a") + rect(560, 610, 110, 84, "#a89a88", 4) + rect(930, 610, 110, 84, "#a89a88", 4)
    # ships
    for x, y, s in ((800, 740, 1.0), (1330, 780, .7), (300, 800, .8)):
        b += g(path("M-90 0 L90 0 L70 30 L-70 30 Z", "#3a2418") + line(0, 0, 0, -150, "#3a2418", 5) + path("M4 -140 Q60 -90 4 -30 Z", "#e8dcc0") + path("M-4 -120 Q-50 -80 -4 -40 Z", "#d8ccb0"), x, y, s)
    # the colossus
    bz, lt = "#6a4a2a", "#b8844a"
    c = limb("M615 612 L700 470 L780 330", bz, 60) + limb("M985 612 L900 470 L820 330", bz, 60)
    c += path("M740 340 L860 340 L880 180 C860 160 740 160 720 180 Z", bz) + path("M740 340 L860 340 L850 300 L750 300 Z", "#5a3a20")
    c += limb("M860 190 L930 120 L960 30", bz, 36) + limb("M740 190 L700 260 L690 340", bz, 34) + line(690, 340, 690, 600, "#4a3220", 8)
    c += circ(800, 130, 38, bz) + rect(784, 160, 32, 24, bz) + "".join(line(800 + 40 * math.cos(math.radians(a)), 130 - 40 * math.sin(math.radians(a)), 800 + 70 * math.cos(math.radians(a)), 130 - 70 * math.sin(math.radians(a)), bz, 8) for a in range(30, 160, 22))
    c += path("M940 40 L980 40 L970 10 L950 10 Z", bz) + glow(960, 0, 120, "#ffb040", .9) + path("M944 10 C940 -20 958 -30 960 -50 C966 -30 982 -20 976 10 Z", "#ffc040")
    c += limb("M640 600 L705 475", lt, 10) + limb("M875 200 L945 125", lt, 8) + path("M860 340 L880 180 L868 176 L848 340 Z", lt)
    b += c
    # roman column on the left with a statue
    b += column(180, 170, 760, 90, "#d8ccb0", "#b0a488") + sil(man(0, 0, 1, 1, arm=[(30, 20), (50, -40)]), "#5a4a3a") .replace("<g filter", "<g transform=\"translate(180 146) scale(.3)\" filter", 1)
    # the quay and a tiny motley crowd
    b += rect(0, 840, W, 60, "#2a1e22") + crowd(21, [60 + k * 62 for k in range(9)] + [1060 + k * 62 for k in range(9)], 872, .2)
    return b


# ---------------------------------------------------------------- 22
def p22_free_will_signpost():
    b = vgrad(0, 0, W, 520, "#141626", "#3a3048", "#a8706a") + glow(800, 520, 600, "#ffb0a0", .35)
    b += vgrad(0, 520, W, 380, "#3a3630", "#14120e")
    cx, cy = 800, 720
    for tx, place in ((260, 0), (800, 1), (1340, 2)):
        b += path(f"M{cx-70} {cy} L{tx-10} 522 L{tx+10} 522 L{cx+70} {cy} Z", "#9a968c") + path(f"M{cx-70} {cy} L{tx-10} 522 M{cx+70} {cy} L{tx+10} 522", "none", "#c8c2b4", 4)
        for k in range(1, 7):
            t = k / 7
            xa, xb = cx - 70 + (tx - 10 - cx + 70) * t, cx + 70 + (tx + 10 - cx - 70) * t
            b += line(xa, cy + (522 - cy) * t, xb, cy + (522 - cy) * t, "#7a766c", 2)
        b += glow(tx, 505, 130, "#ffb8a8", .7)
        if place == 0:
            b += rect(tx - 30, 470, 60, 50, "#e8b8b0") + path(f"M{tx-38} 472 L{tx} 440 L{tx+38} 472 Z", "#c88a8a")
        elif place == 1:
            b += rect(tx - 50, 480, 100, 40, "#f0c8c0") + path(f"M{tx-30} 480 A30 30 0 0 1 {tx+30} 480 Z", "#f4d8d0") + rect(tx - 4, 430, 8, 22, "#c88a8a")
        else:
            b += rect(tx - 20, 450, 40, 70, "#e8b8b0") + rect(tx + 20, 480, 40, 40, "#f0c8c0") + path(f"M{tx-26} 452 L{tx} 424 L{tx+26} 452 Z", "#c88a8a")
    # the crossing
    b += ell(cx, cy + 20, 140, 30, "#8a867c")
    # tiny gentlemen on the neat roads looking back aghast
    for x, y, s, n in ((720, 620, .34, 0), (770, 600, .3, 1), (540, 626, .32, 2), (980, 640, .34, 3)):
        b += GENT(x, y, s, 1, n=n, arm=[(30, 20), (40, -30)]) + top_hat(x, y, s, 1, dy=-326)
    # the muddy path, his own way, into the dark
    b += path("M840 750 C960 780 1000 820 1120 830 C1260 842 1360 880 1450 900 L1660 900 C1520 860 1400 830 1280 812 C1140 790 1020 760 900 738 Z", "#4a3422")
    r = R(22)
    for _ in range(26):
        b += ell(r.uniform(940, 1560), r.uniform(790, 890), r.uniform(10, 26), r.uniform(3, 6), "#2a1e14")
    b += glow(1560, 860, 620, "#040408", .85)
    b += UMO(1260, 850, 1.1, 1, arm=[(10, 60), (-6, 112)], arm2=[(8, 60), (24, 110)]) + hat2(1260, 850, 1.1, 1)
    # signpost
    sp = rect(-8, -330, 16, 330, "#3a2a1c") + rg(path("M0 -18 L150 -18 L180 0 L150 18 L0 18 Z", "#6a5038"), 0, -290, 1, 200) + rg(path("M0 -16 L130 -16 L156 0 L130 16 L0 16 Z", "#5a4430"), 0, -250, 1, -90)
    sp += rg(path("M0 -18 L150 -18 L180 0 L150 18 L0 18 Z", "#6a5038"), 0, -210, 1, -20) + path("M-14 -340 L14 -340 L0 -360 Z", "#3a2a1c")
    b += g(sp, 700, 760, 1.0)
    return b


# ---------------------------------------------------------------- 23
def p23_road_builder():
    b = vgrad(0, 0, W, 480, "#2e2440", "#a8482a", "#f0a040") + glow(800, 470, 500, "#ffd080", .6) + vgrad(0, 480, W, 420, "#7a5430", "#2e2014")
    r = R(23)
    for _ in range(10):
        x, y = r.uniform(-100, W), r.uniform(60, 380)
        b += ell(x, y, r.uniform(140, 260), r.uniform(10, 18), r.choice(["#6a2e3a", "#8a3a34", "#4a2a3a"]), op(".7"))
    b += tufts(23, 520, 900, 70, "#4a3a1c")
    # the laid road
    yb = 790
    t = (yb - 480) / (900 - 480)
    b += path(f"M796 482 L804 482 L{800+260*t:.0f} {yb} L{800-260*t:.0f} {yb} Z", "#8a8478") + path(f"M796 482 L{800-260*t:.0f} {yb} M804 482 L{800+260*t:.0f} {yb}", "none", "#5a5248", 4)
    for k in range(1, 14):
        tt = (k / 14) ** 1.6 * t
        y = 480 + (900 - 480) * tt
        b += line(800 - 260 * tt, y, 800 + 260 * tt, y, "#6a645a", 2)
    # unfinished cottage at the far end
    b += rect(782, 462, 36, 20, "#8a6a4a") + path("M780 462 L800 446 L820 462", "none", "#5a3a20", 3) + line(800, 446, 800, 462, "#5a3a20", 2)
    # pegs along the line still to build
    for k in range(4):
        b += line(800 - 290 - k * 80, 800 + k * 34, 800 - 290 - k * 80, 772 + k * 34, "#d8c8a0", 4) + line(800 + 290 + k * 80, 800 + k * 34, 800 + 290 + k * 80, 772 + k * 34, "#d8c8a0", 4)
    b += path("M600 900 C620 830 680 800 800 796 C920 800 980 830 1000 900 Z", "#5a4028")
    for _ in range(40):
        b += ell(r.uniform(560, 1040), r.uniform(800, 890), r.uniform(10, 20), r.uniform(7, 11), r.choice(["#9a948a", "#7a766e", "#aaa49a", "#8a847a"]))
    # surveyor's stick
    b += "".join(rect(520, 470 + k * 40, 12, 40, "#c8302a" if k % 2 else "#f0e8d8") for k in range(7)) + path("M526 750 L490 800 M526 750 L560 800", "none", "#3a2a1c", 5)
    # the worker in shirtsleeves, bending to set a stone
    b += man(740, 860, 1.3, 1, coat="#e6dfcf", trousers="#4a3a2a", hair=BROWN, shirt="#e6dfcf", tilt=14, arm=[(40, 70), (70, 120)], arm2=[(24, 72), (50, 118)])
    b += g(rect(-10, -230, 26, 110, "#6a4a2c") + rect(-22, -330, 56, 14, "#4a3a2a", 6) + rect(-18, -350, 46, 24, "#4a3a2a", 8), 740, 860, 1.3)
    b += ell(740 + 70 * 1.3, 860 - 262 * 1.3 + 130 * 1.3, 22, 14, "#9a948a")
    b += wheelbarrow(1040, 880, 1.1, -1)
    # the narrator at the side, smiling
    b += UMO(1400, 870, 1.25, -1, arm=[(-20, 60), (-30, 100)], arm2=[(-24, 60), (-30, 100)]) + face(1400, 870, 1.25, -1, "sly") + hat2(1400, 870, 1.25, -1)
    return b


# ---------------------------------------------------------------- 24
def p24_anthill():
    b = vgrad(0, 0, W, 760, "#6a6a64", "#b8ae94", "#d8ccaa") + vgrad(0, 760, W, 140, "#4a5230", "#2a2e1a") + tufts(24, 770, 900, 60, "#3a4224")
    out = "M240 770 C420 520 640 170 800 160 C960 170 1180 520 1360 770 Z"
    b += path(out, "#9a7048") + path("M800 160 C960 170 1180 520 1360 770 L800 770 Z", "#4a2e1c") + path("M800 160 C960 170 1180 520 1360 770", "none", "#b88a5a", 10)
    b += line(800, 160, 800, 770, "#b88a5a", 8)
    # galleries
    rows = [(260, ((880, 40),)), (360, ((860, 50), (990, 44))), (470, ((870, 56), (1020, 60), (1150, 40))), (590, ((880, 60), (1030, 66), (1180, 56))), (700, ((880, 56), (1040, 70), (1200, 60), (1310, 30)))]
    tun = ""
    for y, cs in rows:
        for x, rx in cs:
            b += ell(x, y, rx, 26, "#22140c")
    for (y1, c1), (y2, c2) in zip(rows, rows[1:]):
        for i, (x2, _) in enumerate(c2):
            x1 = c1[min(i, len(c1) - 1)][0]
            tun += line(x1, y1, x2, y2, "#22140c", 14)
    for y, cs in rows:
        for (xa, _), (xb, _) in zip(cs, cs[1:]):
            tun += line(xa, y, xb, y, "#22140c", 12)
    b += tun
    for y, cs in rows:
        for x, rx in cs:
            for j in range(int(rx / 12)):
                b += ant(x - rx * .7 + j * 14, y + 8 - (j % 2) * 10, .9, 0 if j % 2 else 180, "#c8a070")
    # ants marching on the surface
    for k in range(30):
        t = k / 30
        x = 260 + 530 * t
        y = 770 - 600 * (t ** 1.1)
        b += ant(x + 30, y + 22, 1.0, -55)
    # tiny people in coats walking in lines up and down the mound
    for k in range(9):
        t = .06 + k * .1
        x = 300 + 470 * t
        y = 760 - 580 * (t ** 1.15)
        b += CLK(x, y, .1, 1, n=k) + CLK(x + 90, y + 50, .1, -1, n=k + 2)
    # a line of ants from the hill toward the magnifier
    for k in range(18):
        b += ant(300 + k * 26 + (k % 2) * 4, 790 + k * 2 + (k % 3) * 3, 1.2, 175)
    # the narrator lying on his belly with a magnifying glass
    lying = UMO(0, 0, 1, 1, arm=[(30, -40), (44, -110)], arm2=[(20, -30), (30, -90)])
    b += rg(lying, 80, 840, 1.0, 90)
    mx, my = 80 + 382, 840 + 46
    b += line(mx - 30, my, mx + 20, my - 30, "#3a2216", 10) + circ(mx + 50, my - 52, 40, "#cfe0e4", op(".45")) + circ(mx + 50, my - 52, 40, "none", 'stroke="#8a6a2a" stroke-width="7"')
    return b


# ---------------------------------------------------------------- 25
def p25_laughing_on_ruins():
    b = vgrad(0, 0, W, 620, "#4a4a5a", "#a88a98", "#e8b8ae", "#f4d0b0") + glow(1200, 600, 400, "#ffe0c0", .5) + vgrad(0, 620, W, 280, "#5a5450", "#2a2624")
    # broken brick wall of the half-built house
    w = "M40 900 L40 260 L120 230 L170 300 L230 250 L300 330 L330 290 L400 380 L420 900 Z"
    b += path(w, "#8a5a48") + "".join(line(40, 280 + k * 30, 420, 280 + k * 30, "#6a4234", 2, op(".7")) for k in range(21))
    b += rect(140, 420, 90, 130, "#3a2a2a") + rect(270, 470, 70, 110, "#3a2a2a") + path(w, "none", "#5a3a2e", 4)
    # scaffold on the right
    for x in (1240, 1400, 1540):
        b += line(x, 900, x, 200, "#5a4430", 12)
    for y in (360, 520, 680):
        b += rect(1220, y, 360, 16, "#7a5a3a") + line(1240, y + 160, 1400, y, "#5a4430", 6)
    b += column(1320, 300, 680, 70, "#c8beb0", "#a8a090") + path("M1280 300 L1300 250 L1330 280 L1360 240 L1362 300 Z", "#c8beb0")
    # rubble heap with broken columns
    b += path("M360 900 C460 720 640 650 800 640 C980 640 1160 720 1300 900 Z", "#6a625a")
    r = R(25)
    for _ in range(46):
        b += rg(rect(-18, -10, 36, 20, r.choice(["#8a5a48", "#7a726a", "#9a928a", "#5a524a"]), 3), r.uniform(430, 1230), r.uniform(700, 890), r.uniform(.8, 1.6), r.uniform(-40, 40))
    for x, y, a in ((560, 790, -18), (1030, 770, 24)):
        b += rg(rect(-110, -32, 220, 64, "#cfc4b0", 6) + "".join(line(-100, -20 + k * 14, 100, -20 + k * 14, "#a8a090", 3) for k in range(3)) + ell(110, 0, 12, 32, "#b8ae9a"), x, y, 1, a)
    b += column(940, 520, 640, 60, "#c8beb0", "#a8a090") * 0
    # tools: pick and shovel
    b += line(470, 880, 560, 700, "#5a3a20", 8) + path("M520 690 Q570 700 610 740 L602 746 Q566 714 520 700 Z", "#6a6a72")
    b += line(1120, 700, 1180, 880, "#5a3a20", 8) + path("M1100 640 L1132 636 L1140 700 L1112 706 Z", "#7a7a82")
    b += wheelbarrow(1420, 880, .9, -1, load=False)
    # the narrator laughing with arms spread
    b += UMO(800, 660, 1.3, 1, tilt=-12, arm=[(54, -16), (108, -60)], arm2=[(-50, -14), (-104, -56)]) + face(800, 660, 1.3, 1, "laugh")
    return b


# ---------------------------------------------------------------- 26
def p26_crystal_palace():
    b = vgrad(0, 0, W, 580, "#070a18", "#141a34", "#2a2a44") + palace(920, 560, 1240, 470, 26)
    b += vgrad(0, 560, W, 340, "#1a1e2c", "#0a0c14")
    r = R(26)
    for _ in range(60):
        x = r.uniform(320, 1540)
        b += line(x, 580 + r.uniform(0, 60), x, 640 + r.uniform(40, 220), "#ffd890", r.uniform(3, 9), op(f"{r.uniform(.08, .3):.2f}"))
    b += "".join(ell(r.uniform(100, 1500), r.uniform(700, 880), r.uniform(60, 160), r.uniform(6, 12), "#ffe0a0", op(".14")) for _ in range(10))
    b += lampost(150, 860, 1.25) + rain(26, 260, .45)
    b += UMO(430, 880, .95, 1, tilt=-14, arm=[(10, 64), (14, 110)], arm2=[(6, 64), (20, 108)], coat="#3a3438") + hat2(430, 880, .95, 1)
    b += ell(440, 884, 70, 8, "#000", op(".4"))
    return b


# ---------------------------------------------------------------- 27
def p27_fig_in_pocket():
    b = vgrad(0, 0, W, 560, "#070a18", "#161c36", "#2a2a44") + palace(820, 540, 900, 330, 27)
    b += vgrad(0, 540, W, 360, "#1e1e24", "#0c0a0c")
    r = R(27)
    for _ in range(40):
        x = r.uniform(380, 1260)
        b += line(x, 560, x, 600 + r.uniform(30, 160), "#ffd890", r.uniform(3, 8), op(f"{r.uniform(.08, .25):.2f}"))
    # the poor hen-house
    hh = rect(-170, -250, 340, 250, "#5a4630")
    for k in range(9):
        hh += line(-170 + k * 40, -250, -170 + k * 40, 0, "#3a2c1e", 4)
    hh += path("M-210 -236 L0 -330 L210 -236 L210 -216 L0 -304 L-210 -216 Z", "#3a2c22") + rect(-40, -140, 80, 140, "#120c0a") + rect(80, -200, 50, 40, "#120c0a") + line(-170, -60, 170, -50, "#3a2c1e", 6)
    b += g(hh, 1360, 860, 1.0) + glow(1360, 760, 160, "#ffc873", .12)
    b += hen(1360, 860, 1.1, -1)
    b += ell(1300, 880, 260, 18, "#2a2420") + "".join(ell(r.uniform(1000, 1560), r.uniform(840, 900), r.uniform(30, 70), 5, "#4a4a5a", op(".5")) for _ in range(8))
    # the narrator, hand in his pocket on a fig, sly
    x, y, s = 560, 900, 1.6
    b += UMO(x, y, s, 1, arm=[(18, 62), (20, 112)], coat="#4a3c42") + face(x, y, s, 1, "sly") + hat2(x, y, s, 1)
    b += g(path("M2 -158 L44 -158 L42 -120 L4 -120 Z", "#3a2e34") + line(2, -158, 44, -158, "#2a2024", 4), x, y, s)
    b += rain(27, 300, .45)
    return b


# ---------------------------------------------------------------- 28
def p28_forty_years_cellar():
    b = rect(0, 0, W, 700, "#2e2a24") + "".join(rect(x, 0, 120, 700, "#00000014") for x in range(0, W, 240)) + vgrad(0, 700, W, 200, "#24201a", "#0e0c0a")
    # the barred window at pavement level, with boots going by
    b += rect(560, 30, 440, 160, "#1a1612") + vgrad(580, 46, 400, 128, "#8a909a", "#5a5e66") + rect(580, 140, 400, 34, "#6a6a6e")
    b += boot_legs(680, 150, .55, 8) + boot_legs(880, 152, .55, -6, "#3a3030")
    b += rect(580, 30, 400, 16, "#5a5e66", 0, op(".9")) + "".join(rect(600 + k * 52, 46, 10, 128, "#14100e") for k in range(8))
    b += path("M580 174 L980 174 L1120 760 L380 760 Z", "#c8ccd4", "none", 0, op(".07"))
    # tally marks: forty years
    r = R(28)
    for gy in range(7):
        for gx in range(8):
            if gy * 8 + gx > 52:
                continue
            x0, y0 = 50 + gx * 56, 120 + gy * 72
            b += "".join(line(x0 + k * 9, y0, x0 + k * 9 + r.uniform(-2, 2), y0 + 42, "#9a907c", 2.5, op(".7")) for k in range(4)) + line(x0 - 4, y0 + 34, x0 + 34, y0 + 6, "#9a907c", 2.5, op(".7"))
    # the stairs down on the right with light and the shadows of gentlemen above
    b += glow(1460, 120, 300, "#e8dcb0", .35)
    for k in range(9):
        b += rect(1120 + k * 52, 700 - k * 64, 600, 64, "#3e382e" if k % 2 else "#48402f") + rect(1120 + k * 52, 700 - k * 64, 600, 6, "#5a5040")
    b += path("M1120 760 L1600 140 L1600 200 L1160 760 Z", "#1e1a14")
    b += sil(GENT(0, 0, 1, -1, n=1, tilt=20) + top_hat(0, 0, 1, -1, dy=-326), "#0a0808", .6).replace("<g filter", '<g transform="translate(1500 196) scale(.5)" filter', 1)
    b += path("M1250 340 L1560 170 L1600 210 L1300 420 Z", "#0a0808", "none", 0, op(".25"))
    # cobwebs
    for cx, cy, d in ((0, 0, 1), (W, 0, -1)):
        b += "".join(line(cx, cy, cx + d * 160 * math.cos(math.radians(a)), cy + 160 * math.sin(math.radians(a)), "#8a8478", 1.5, op(".5")) for a in (10, 35, 60, 85))
        b += "".join(path(f"M{cx+d*rr} {cy+rr*.17:.0f} Q{cx+d*rr*.8:.0f} {cy+rr*.6:.0f} {cx+d*rr*.1:.0f} {cy+rr:.0f}", "none", "#8a8478", 1.5, op(".45")) for rr in (50, 90, 130))
    # table, candle burnt low, papers, dust
    b += table_(700, 640, 440) + rect(530, 630, 120, 10, "#d8ceb4", 2) + rect(560, 622, 100, 8, "#c8bea4", 2)
    b += glow(820, 610, 200, "#ffd27a", .55) + rect(806, 622, 28, 18, "#e8e0cc", 3) + ell(820, 640, 34, 8, "#8a6a30") + path("M820 584 C832 600 828 616 820 620 C812 616 808 600 820 584 Z", "#ffd04a")
    b += "".join(circ(r.uniform(0, W), r.uniform(200, 900), r.uniform(1, 2.6), "#d8ccb0", op(f"{r.uniform(.15, .45):.2f}")) for _ in range(120))
    # the old white-haired man at the table
    b += man(560, 860, 1.4, 1, sit=True, seat="#2a1a12", coat="#5a4a50", hair="#ece8e0", style="short", beard=("#e4e0d8", 40), wide=.84, shirt="#cfc8b6", arm=[(40, 54), (90, 70)], arm2=[(30, 60), (80, 80)])
    b += glow(620, 500, 160, "#ffd27a", .2)
    return b


# ---------------------------------------------------------------- 29
def p29_writing_desk():
    b = rect(0, 0, W, 540, "#2e2620") + window(880, 50, 560, 400, ("#5a5848", "#9a8a5a"), rain=False, curtain="#3a2a28", garden=False)
    b += ysnow(29, 110, 890, 1430, 60, 440, "#e8d890") + rect(880, 400, 560, 50, "#b8a870", 0, op(".5"))
    b += vgrad(0, 520, W, 380, "#5a3a24", "#2a1a10") + rect(0, 516, W, 10, "#3a2216")
    # candle stub
    b += glow(1240, 560, 260, "#ffd27a", .55) + ell(1240, 600, 50, 12, "#8a6a30") + rect(1222, 566, 36, 32, "#efe6d2", 4) + path("M1222 568 q6 14 2 30", "none", "#dcd2bc", 6) + path("M1240 510 C1256 532 1250 554 1240 560 C1230 554 1226 532 1240 510 Z", "#ffd04a")
    # bundle of old papers tied with string
    b += "".join(rect(1330 - k * 3, 640 - k * 16, 240, 18, ("#d8ceb0", "#c8bc98", "#e0d6bc", "#bcb090")[k % 4], 3) for k in range(7)) + line(1450, 530, 1450, 660, "#8a5a3a", 4) + line(1320, 596, 1574, 596, "#8a5a3a", 4)
    # loose sheets
    r = R(29)
    for x, y, a in ((560, 690, -8), (760, 720, 6), (900, 800, -14)):
        sheet = rect(-150, -100, 300, 200, "#efe6d2", 3) + "".join(path(f"M-120 {-70+k*22} q20 -6 40 0 t40 0 t40 0 t40 0 t40 0 t40 0", "none", "#5a4a40", 2, op(".7")) for k in range(7 if a != -14 else 4))
        b += rg(sheet, x, y, 1, a)
    # the mouse nibbling a corner
    b += g(ell(0, 0, 34, 20, "#8a8078") + circ(30, -8, 16, "#8a8078") + circ(26, -24, 10, "#a8988e") + circ(26, -24, 5, "#d0a0a0") + circ(40, -10, 2.6, INK) + path("M-30 4 C-70 10 -80 40 -110 30", "none", "#8a8078", 4), 1060, 880, 1.0, -1)
    b += path("M1030 856 l-18 -6 l6 10 l-12 4 l14 6 Z", "#2a1a10")
    # inkwell
    b += ell(1060, 640, 54, 12, "#14100e") + path("M1020 640 L1024 590 L1096 590 L1100 640 Z", "#1c2228") + rect(1046, 570, 28, 22, "#2a3038", 4) + ell(1060, 572, 14, 4, "#0a0808")
    # his face in profile, half out of the picture on the left
    b += path("M-40 900 L-40 560 C40 520 180 540 260 600 L300 900 Z", "#5a4a50") + path("M150 560 L200 580 L180 640 Z", "#cfc8b6")
    b += g(head(0, 0, "#8a847c", "short", tilt=22), 30, 340, 4.4) + g(path("M14 18 Q20 20 24 16", "none", "#6a2a2a", 1.2), 30, 340, 4.4) * 0
    # his writing hand and the quill
    b += limb("M220 900 L420 780 L640 700", "#5a4a50", 70) + rect(0, 0, 0, 0, "none") + rg(rect(-28, -38, 56, 76, "#efe9dc", 10), 640, 700, 1, -30)
    b += ell(700, 676, 58, 36, SKIN) + ell(742, 694, 20, 13, SKIN2) + ell(724, 656, 24, 14, SKIN)
    b += line(740, 698, 900, 420, "#e8e0d0", 4) + path("M800 590 C820 510 870 440 920 380 C900 460 880 520 836 600 Z", "#d8d2c4") + path("M820 560 L900 420", "none", "#b8b0a0", 2)
    return b


# ---------------------------------------------------------------- 30
def p30_yellow_snow_window():
    b = rect(0, 0, W, H, "#0c0a10")
    wx, wy, ww, wh = 430, 80, 740, 600
    b += vgrad(wx, wy, ww, wh, "#24243a", "#4a4636", "#7a6a3c")
    b += rect(wx, wy + 120, 300, wh - 120, "#23202a") + rect(wx + 440, wy + 60, 300, wh - 60, "#1e1c26")
    for k, (x, y) in enumerate(((wx + 40, wy + 170), (wx + 160, wy + 170), (wx + 40, wy + 300), (wx + 500, wy + 120), (wx + 620, wy + 250), (wx + 500, wy + 380))):
        lit = k in (1, 3, 5)
        b += rect(x, y, 60, 84, "#e8c060" if lit else "#16141c") + (glow(x + 30, y + 42, 80, "#ffc873", .35) if lit else "")
    b += glow(wx + 370, wy + 360, 260, "#ffd060", .65) + g(rect(-5, -260, 10, 260, "#14121a") + rect(-16, -290, 32, 30, "#f4d070", 4) + rect(-22, -298, 44, 10, "#14121a"), wx + 370, wy + wh - 20, 1.0)
    b += rect(wx, wy + wh - 50, ww, 50, "#8a7e56")
    b += ysnow(30, 300, wx, wx + ww, wy, wy + wh, "#e0cc80", .9)
    # melting snow on the glass
    r = R(301)
    for _ in range(26):
        x, y = r.uniform(wx + 20, wx + ww - 20), r.uniform(wy + 40, wy + wh - 80)
        ln = r.uniform(20, 70)
        b += line(x, y, x + r.uniform(-3, 3), y + ln, "#d8d0a8", 3, op(".35")) + circ(x, y + ln, 4, "#e8e0b8", op(".5"))
    b += rect(wx, wy + wh - 30, ww, 30, "#d8cc98", 0, op(".35"))
    # frame and mullions
    b += path(f"M{wx-30} {wy-30} L{wx+ww+30} {wy-30} L{wx+ww+30} {wy+wh+30} L{wx-30} {wy+wh+30} Z M{wx} {wy} L{wx} {wy+wh} L{wx+ww} {wy+wh} L{wx+ww} {wy} Z", "#1c1612", e='fill-rule="evenodd"')
    b += line(wx + ww / 2, wy, wx + ww / 2, wy + wh, "#1c1612", 14) + line(wx, wy + wh * .38, wx + ww, wy + wh * .38, "#1c1612", 12) + rect(wx - 50, wy + wh + 20, ww + 100, 22, "#241c16")
    # the dim room: the cold light on the floor, a chair, the bed's edge
    b += path(f"M{wx} {wy+wh+42} L{wx+ww} {wy+wh+42} L{wx+ww+220} 900 L{wx-220} 900 Z", "#8a7e56", e=op(".08"))
    b += g(chair(0, 0, 1.0, "#1a1410"), 1320, 860, 1.0) + rect(0, 640, 260, 120, "#16121a", 10) + rect(0, 620, 220, 50, "#1e1a22", 14)
    # the narrator, small and shadowy, at the window
    b += sil(UMO(0, 0, 1, 1, arm=[(10, 60), (20, 110)]), "#06050a").replace("<g filter", '<g transform="translate(560 820) scale(.75)" filter', 1)
    b += glow(620, 600, 120, "#e0cc80", .08)
    return b


PIC = {
    "16_cleopatra_pins": p16_cleopatra_pins,
    "17_conquerors": p17_conquerors,
    "18_gentleman_kicks_tables": p18_gentleman_kicks_tables,
    "19_piano_key": p19_piano_key,
    "20_caprice_gingerbread": p20_caprice_gingerbread,
    "21_colossus_motley": p21_colossus_motley,
    "22_free_will_signpost": p22_free_will_signpost,
    "23_road_builder": p23_road_builder,
    "24_anthill": p24_anthill,
    "25_laughing_on_ruins": p25_laughing_on_ruins,
    "26_crystal_palace": p26_crystal_palace,
    "27_fig_in_pocket": p27_fig_in_pocket,
    "28_forty_years_cellar": p28_forty_years_cellar,
    "29_writing_desk": p29_writing_desk,
    "30_yellow_snow_window": p30_yellow_snow_window,
}
