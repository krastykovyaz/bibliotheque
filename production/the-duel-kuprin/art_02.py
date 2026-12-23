from cast import *

GREATCOAT = "#4c5248"
LAMPY = "#e8b440"


def night_wall(col="#5a4a40", stripe="#4e3f36", fy=650, dark=.42, lx=800, ly=380, lr=700):
    return wall(col, stripe, "#2e1e18", fy) + rect(0, 0, W, H, "#0a0618", op(dark)) + glow(lx, ly, lr, "#ffc873", .38)


def tent_lamp(x, y, s=1.0):
    """Lamp with a yellow tent-shaped silk shade standing on a surface at y."""
    out = glow(x, y - 120 * s, 460 * s, "#ffc060", .55)
    b = ell(0, 0, 32, 8, "#8a6a30") + rect(-6, -70, 12, 70, "#b58a42") + ell(0, -34, 16, 12, "#b58a42")
    b += path("M-6 -150 L6 -150 L66 -66 L-66 -66 Z", LAMPY) + path("M0 -150 L-30 -66 M0 -150 L30 -66", "none", "#c8902c", 3) + ell(0, -66, 66, 9, "#fff0b8")
    return out + g(b, x, y, s)


def doily(x, y, rx=50):
    return ell(x, y, rx, rx * .16, "#f6f0e0") + ell(x, y, rx * .7, rx * .1, "none", 'stroke="#d8cfba" stroke-width="2"')


def books(x, y, n=5, seed=1):
    r = R(seed)
    out, cx = "", x
    for _ in range(n):
        w, h = r.uniform(18, 30), r.uniform(44, 70)
        out += rect(cx, y - h, w, h, r.choice(["#5a3028", "#2c3c4c", "#6a5a30", "#3a4a38"]), 2)
        cx += w + 2
    return out


def atlas(x, y, w=120):
    return rect(x, y - 14, w, 14, "#d8cba8", 2) + rect(x + 6, y - 26, w - 12, 12, "#e6dcc0", 2) + line(x + 20, y - 20, x + w - 20, y - 20, "#7a8a9a", 2)


def desk(x, y, w, h=140, col="#6a4a30"):
    """a plain table; y = top"""
    return rect(x - w / 2, y, w, 16, col, 4) + rect(x - w / 2 + 14, y + 16, 14, h, "#3e2a1c") + rect(x + w / 2 - 28, y + 16, 14, h, "#3e2a1c")


def stool(x, y, s=1.0):
    return g(rect(-30, -60, 60, 10, "#8a6a44", 3) + line(-22, -50, -28, 0, "#5a3e28", 8) + line(22, -50, 28, 0, "#5a3e28", 8), x, y, s)


def mudground(y0, seed=2, col1="#2a2220", col2="#14100f"):
    b = vgrad(0, y0, W, H - y0, col1, col2)
    r = R(seed)
    for _ in range(34):
        x, y = r.uniform(0, W), r.uniform(y0 + 20, H - 10)
        b += ell(x, y, r.uniform(40, 150), r.uniform(4, 11), "#6a7a96", op(f"{r.uniform(.08, .26):.2f}"))
    return b


def poplar(x, base, h, col="#14161c", bare=True):
    b = path(f"M{x-8} {base} L{x-3} {base-h} L{x+3} {base-h} L{x+8} {base} Z", col)
    r = R(int(x))
    for i in range(9):
        yy = base - h * (.25 + i * .09)
        b += line(x, yy, x + r.choice([-1, 1]) * r.uniform(30, 60), yy - r.uniform(30, 70), col, 4)
    return b


def lightband(x1, y1, x2, y2, ground_y, col="#ffc873", o=.3):
    """a slanted band of lamplight from a window falling to the street"""
    return path(f"M{x1} {y1} L{x2} {y2} L{x2+260} {ground_y+60} L{x1-140} {ground_y+60} Z", col, e=op(o))


def low_house(x, base, w, h, wall_="#9aa0aa", roof="#262a34", lit=()):
    b = rect(x, base - h, w, h, wall_) + path(f"M{x-14} {base-h} L{x+30} {base-h-50} L{x+w-30} {base-h-50} L{x+w+14} {base-h} Z", roof)
    n = max(2, int(w // 110))
    for i in range(n):
        wx = x + 40 + i * (w - 80) / max(1, n - 1) - 20
        on = i in lit
        b += rect(wx, base - h * .75, 40, 50, "#ffc873" if on else "#1a1c28") + line(wx + 20, base - h * .75, wx + 20, base - h * .75 + 50, "#3a2a20", 3)
    return b


# ------------------------------------------------------------------ chapter IV
def p04a():
    b = vgrad(0, 0, W, 520, "#0a0c1c", "#232844")
    r = R(4)
    b += "".join(ell(r.uniform(0, W), r.uniform(40, 330), r.uniform(120, 260), r.uniform(14, 30), "#1a1e36", op(.5)) for _ in range(9))
    b += rect(0, 440, W, 40, "#12141e")
    for x in (60, 470, 930, 1450):
        b += poplar(x, 560, r.uniform(380, 460))
    b += low_house(130, 540, 460, 120, "#8c93a2", lit=(1, 3)) + low_house(960, 520, 520, 112, "#848c9c", lit=(0, 2))
    b += glow(300, 470, 300, "#ffc873", .45) + glow(1260, 450, 320, "#ffc873", .4)
    b += mudground(520, 7)
    b += lightband(270, 480, 320, 480, 520, o=.22) + lightband(1210, 460, 1260, 460, 520, o=.2)
    b += lightband(560, 480, 600, 480, 520, o=.0)
    # fence along the near side
    b += rect(0, 590, W, 8, "#1a1412") + "".join(rect(x, 540, 12, 110, "#241a16") for x in range(0, W, 70)) + rect(0, 610, W, 6, "#1a1412")
    b += g(romashov(0, 0, 1.0, 1, hat=True, coat=GREATCOAT, arm=[(14, 60), (22, 110)]) + ell(-8, -4, 34, 14, "#1a1416") + ell(34, -4, 34, 14, "#1a1416"), 760, 800, .78)
    b += ell(760, 806, 70, 12, "#6a7a96", op(.2))
    b += rect(0, 0, W, H, "#0a0c20", op(.12))
    return svg(b)


def p04b():
    b = rect(0, 0, W, H, "#1c2030") + vgrad(0, 0, W, H, "#10121e", "#262a3c")
    # clapboard wall
    b += "".join(rect(0, y, W, 4, "#00000050") for y in range(0, 700, 38))
    b += rect(0, 700, W, 200, "#1a1612") + vgrad(0, 700, W, 200, "#241c18", "#0e0a0a")
    # window, lit, with a brown curtain and a chink
    wx, wy, ww, wh = 800, 140, 360, 420
    b += glow(wx + ww / 2, wy + wh / 2, 520, "#ffc873", .35)
    b += rect(wx - 18, wy - 18, ww + 36, wh + 36, "#2a1c14", 4)
    # interior seen through the chink: sofa, Shurochka sewing
    b += rect(wx, wy, ww, wh, "#d89a4a") + rect(wx, wy + wh * .55, ww, wh * .45, "#a8703a")
    b += g(sofa(0, 0, 230, "#3f6a3c"), wx + 190, wy + wh - 20, .8)
    b += g(shurochka(0, 0, 1.0, 1, dress="#8d9bb4", sit=True, arm=[(26, 50), (48, 78)]), wx + 190, wy + wh - 20, .72)
    b += glow(wx + 280, wy + 130, 150, "#fff0c0", .6)
    # curtain (brown) over most of the window with a gap
    gx = wx + 150
    b += path(f"M{wx} {wy} L{gx} {wy} C{gx-12} {wy+140} {gx+8} {wy+260} {gx-6} {wy+wh} L{wx} {wy+wh} Z", "#5a3a28")
    b += path(f"M{gx+46} {wy} L{wx+ww} {wy} L{wx+ww} {wy+wh} L{gx+40} {wy+wh} C{gx+56} {wy+260} {gx+36} {wy+140} {gx+46} {wy} Z", "#4e3222")
    b += "".join(line(wx + i * 36, wy + 4, wx + i * 36 - 4, wy + wh, "#00000030", 3) for i in range(1, 10) if wx + i * 36 < gx - 10 or wx + i * 36 > gx + 50)
    b += line(wx + ww / 2 - 10, wy - 18, wx + ww / 2 - 10, wy + wh + 18, "#2a1c14", 8)
    b += rect(wx - 34, wy + wh + 18, ww + 68, 20, "#3a2a20", 3)
    b += glow(gx + 20, wy + 250, 160, "#ffc873", .25)
    # Romashov bent toward the chink
    b += g(romashov(0, 0, 1.0, 1, hat=True, coat=GREATCOAT, tilt=14, arm=[(14, 60), (40, 90)]), 570, 880, 1.28)
    b += rect(0, 0, W, H, "#0a0818", op(.15))
    return svg(b)


def _doorway_room():
    """a lit drawing-room seen through a door: returns SVG centred at (0,0)=door bottom-left"""
    return ""


def p04c():
    # warm kitchen foreground, lit drawing room through a doorway at the right
    b = rect(0, 0, W, 640, "#6a5240") + "".join(rect(x, 0, 12, 640, "#5a4434", 0, op(.5)) for x in range(20, 1000, 90))
    b += vgrad(0, 640, W, 260, "#4a3424", "#1c120e") + rect(0, 560, 1000, 90, "#00000028")
    # stove
    b += rect(60, 250, 300, 400, "#d8d0b8") + rect(60, 250, 300, 28, "#a89c80") + rect(120, 400, 100, 120, "#2a1c16", 6) + glow(170, 460, 180, "#ff9a40", .45) + circ(170, 460, 28, "#ffb050")
    b += rect(380, 190, 14, 460, "#5a4030") + "".join(circ(450, 300 + i * 70, 22 + i * 3, "#b88a44") for i in range(3)) + rect(430, 190, 40, 6, "#3a281c")
    # shelf with pots
    b += rect(560, 260, 340, 12, "#3a281c") + "".join(path(f"M{600+i*90} 260 l-16 -50 l52 0 l-12 50 Z", "#a8723a") for i in range(3))
    b += glow(500, 350, 480, "#ffb860", .3)
    # doorway
    dx, dy, dw = 1010, 120, 430
    b += rect(dx - 24, dy - 24, dw + 48, 640 - dy + 24, "#3a281c")
    b += rect(dx, dy, dw, 640 - dy, "#caa268")
    b += rect(dx, dy, dw, 560 - dy, "#b99060") + "".join(rect(x, dy, 8, 560 - dy, "#a98050", 0, op(.5)) for x in range(dx + 20, dx + dw, 60))
    b += vgrad(dx, 560, dw, 80, "#6a4630", "#3a261a")
    b += glow(dx + 290, dy + 200, 300, "#fff0c0", .5)
    b += desk(dx + 260, 470, 320, 100) + books(dx + 150, 470, 6, 3) + atlas(dx + 290, 470, 100) + tent_lamp(dx + 360, 470, .55)
    b += g(nikolaev(0, 0, 1, -1, hat=False, sit=True, seat="#4a3020", coat="#2e3a34"), dx + 200, 600, .74)
    b += g(shurochka(0, 0, 1, 1, dress="#8d9bb4"), dx + 90, 635, .86)
    # kitchen foreground: orderly with boots, Romashov wiping spectacles
    b += g(gaynan(0, 0, 1, 1, arm=[(14, 60), (40, 100)]), 360, 880, 1.15)
    b += g(romashov(0, 0, 1, 1, hat=False, coat=GREEN, arm=[(30, 50), (36, -22)], arm2=[(-6, 62), (4, 110)]), 760, 880, 1.2)
    b += g(path("M-30 -8 l-8 -44 l36 0 l4 44 Z", "#14100e") + ell(-12, -4, 30, 8, "#14100e"), 560, 876, 1.0)
    b += rect(0, 0, W, H, "#1a0c08", op(.08))
    return svg(b)


def _drawing_room(lx=800):
    b = wall("#7a6048", "#6e5440", "#3a251c", 650)
    b += rect(0, 0, W, H, "#1a0a10", op(.28)) + glow(lx, 380, 780, "#ffc873", .42)
    # curtains and lace
    b += path("M1280 0 L1600 0 L1600 600 L1520 600 C1500 400 1460 200 1280 0 Z", "#8a6a50", op(.6)) + path("M1300 20 C1320 300 1380 460 1400 600 L1330 600 C1330 400 1290 200 1300 20 Z", "#e6dcc4", op(.55))
    b += frame(110, 120, 190, 150, "#4a5a50") + frame(330, 150, 130, 100, "#5a4a60")
    b += rug(820, 840, 760, "#5a3a44") + "".join(rect(100 + i * 70, 842, 40, 10, c, 0, op(.4)) for i, c in enumerate(["#8a5a3a", "#3a5a4a", "#8a3a4a", "#5a4a7a", "#3a5a4a"]))
    return b


def p04d():
    b = _drawing_room(800)
    # study table with Nikolaev at the left
    b += desk(260, 520, 360, 150) + books(120, 520, 7, 4) + atlas(250, 520, 130) + atlas(300, 504, 100) + candle(400, 520, .0) if False else ""
    b += desk(250, 520, 360, 150) + books(120, 520, 7, 4) + atlas(250, 520, 130) + atlas(290, 506, 100)
    b += g(nikolaev(0, 0, 1, 1, hat=False, sit=True, seat="#3a2a22", coat="#2e3a34", arm=[(40, 60), (70, 40)]), 250, 790, 1.0)
    # the sofa and Shurochka, Romashov in armchair
    b += sofa(1130, 780, 430, "#3f6a3c")
    b += g(shurochka(0, 0, 1, -1, dress="#8d9bb4", sit=True, arm=[(30, 56), (50, 70)], arm2=[(10, 56), (36, 76)]), 1180, 780, 1.0)
    b += doily(1010, 700, 40) + doily(1300, 690, 50)
    # her lace
    b += path("M1090 640 q-30 20 -60 10 q-20 -10 -40 10", "none", "#f6f0e0", 6)
    b += g(romashov(0, 0, 1, 1, hat=False, sit=True, seat="#5a3a2a", coat=GREEN, arm=[(40, 60), (90, 70)]), 640, 790, 1.0)
    b += path("M760 690 q60 -20 120 -4", "none", "#f6f0e0", 4)
    # lamp on small table
    b += rect(790, 640, 100, 12, "#4a3020", 4) + rect(836, 652, 8, 140, "#3a281c") + ell(840, 794, 44, 10, "#3a281c") + tent_lamp(840, 640, .95)
    b += rect(0, 0, W, H, "#1a0c08", op(.06))
    return svg(b)


def p04i():
    b = wall("#8a7a60", "#7c6c52", "#3a2820", 640)
    b += rect(0, 0, W, H, "#10080c", op(.14)) + glow(800, 250, 900, "#fff0c8", .35)
    b += frame(150, 160, 200, 150, "#4a5a50") + frame(1250, 180, 160, 130, "#5a4a60")
    b += rect(300, 330, 220, 330, "#6a5038", 4) + rect(312, 342, 196, 100, "#caa860", 3) + rect(312, 460, 196, 190, "#4a3626", 3)  # buffet
    # hanging lamp
    b += line(800, 0, 800, 150, "#3a3030", 5) + glow(800, 210, 480, "#fff4d8", .6) + path("M740 220 C740 150 860 150 860 220 Z", "#fbf6e8") + ell(800, 222, 60, 10, "#f0e6c8")
    # people: Nikolaev stretching at the back, then Romashov left, Shurochka right
    b += g(nikolaev(0, 0, 1, -1, hat=False, coat="#2e3a34", arm=[(30, -30), (40, -92)], arm2=[(-30, -30), (-40, -92)]), 800, 700, .96)
    b += g(romashov(0, 0, 1, 1, hat=False, sit=True, seat="#6a4a30", coat=GREEN, arm=[(30, 70), (90, 90)]), 520, 860, 1.0)
    b += g(shurochka(0, 0, 1, -1, dress="#8d9bb4", sit=True, seat="#6a4a30", arm=[(20, 70), (60, 92)], tilt=-4), 1090, 860, 1.0)
    # table in front
    b += rect(430, 660, 740, 24, "#f2ecda", 6) + path("M440 684 L1160 684 L1180 880 L420 880 Z", "#eae3cf") + path("M430 684 L1170 684 L1180 720 L420 720 Z", "#00000010")
    b += plate(600, 664, "#b8602c", .7) + plate(1000, 664, "#c89048", .7) + plate(800, 662, "#7a8a4a", .7)
    # decanter and glasses
    b += path("M660 664 L664 624 L672 606 L672 590 L684 590 L684 606 L692 624 L696 664 Z", "#cfe0e0", op(.85)) + rect(660, 662, 36, 5, "#9fb0b0")
    b += "".join(path(f"M{x} 664 l-6 -26 l22 0 l-6 26 Z", "#e8eef0", op(.8)) for x in (880, 930)) + path("M730 664 l-4 -30 l22 0 l-4 30 Z", "#e8eef0", op(.8))
    b += rect(0, 0, W, H, "#10080c", op(.08))
    return svg(b)


# ------------------------------------------------------------------ chapter V
def p05a():
    b = vgrad(0, 0, W, 560, "#05060e", "#171a32")
    r = R(9)
    b += "".join(circ(r.uniform(0, W), r.uniform(0, 300), r.uniform(1, 2), "#e8e4d0", op(f"{r.uniform(.2, .6):.2f}")) for _ in range(40))
    b += rect(0, 470, W, 200, "#0b0b12") + low_house(840, 600, 760, 150, "#2a2c3c", "#12131c", lit=())
    # lit kitchen door + strip of light on the ground
    b += rect(1180, 480, 90, 130, "#ffc873") + glow(1225, 540, 380, "#ffc873", .4)
    b += path("M1180 610 L1270 610 L1500 900 L900 900 Z", "#ffc873", op(.22))
    b += mudground(600, 11, "#1a1612", "#0c0a0a")
    b += path("M1180 610 L1270 610 L1500 900 L900 900 Z", "#ffc873", op(.2))
    # wattle fence (woven)
    b += rect(0, 520, W, 12, "#2a1c14")
    for i in range(0, W, 46):
        b += line(i, 440, i + 6, 700, "#3a281c", 7)
    for k in range(6):
        yy = 470 + k * 38
        b += path("M0 {0} ".format(yy) + "".join(f"Q{x+23} {yy+(10 if (x//46)%2 else -10)} {x+46} {yy} " for x in range(0, W, 46)), "none", "#4a3424", 8, op(.9))
    b += rect(0, 0, W, H, "#06060e", op(.22))
    b += g(romashov(0, 0, 1, 1, hat=True, coat=GREATCOAT, tilt=-8, arm=[(10, 70), (4, 116)]), 520, 880, 1.15)
    b += glow(1225, 600, 400, "#ffc873", .12)
    return svg(b)


def p05b():
    b = vgrad(0, 0, W, 520, "#080a1a", "#1c2040") + rect(0, 0, W, H, "none")
    b += "".join(circ(x, y, 1.6, "#e8e4d0", op(.5)) for x, y in ((80, 60), (240, 140), (520, 40), (1380, 90), (1500, 200), (1200, 30)))
    # house front
    b += rect(380, 200, 880, 520, "#8e8f98") + path("M340 210 L440 120 L1200 120 L1300 210 Z", "#2a2c36") + "".join(rect(380, y, 880, 3, "#00000030") for y in range(230, 720, 30))
    b += rect(430, 360, 160, 250, "#2e2a30") + rect(1120, 360, 100, 250, "#2e2a30")  # other windows dark
    # lit window with Zegrzht
    wx, wy, ww, wh = 690, 330, 340, 290
    b += glow(wx + ww / 2, wy + wh / 2, 560, "#ffc873", .4)
    b += rect(wx - 14, wy - 14, ww + 28, wh + 28, "#241a14") + rect(wx, wy, ww, wh, "#d8a050") + rect(wx, wy + wh * .7, ww, wh * .3, "#8a5a30")
    b += g(table(0, 0, 150, 90, "#e6dcc4"), wx + 160, wy + 195, 1.0) + tent_lamp(wx + 160, wy + 200, .55) if False else ""
    b += ell(wx + 170, wy + 232, 120, 14, "#e6dcc4") + rect(wx + 160, wy + 238, 20, 50, "#4a3020")
    b += g(officer(0, 0, 1, -1, hair="#b8a888", moust=None, hat=False, style="bald", beard=("#9a8a70", 22), sit=True, coat="#6a6454", wide=.8, arm=[(30, 70), (60, 90)]), wx + 230, wy + wh - 6, .5)
    b += line(wx + 120, wy + 70, wx + 120, wy + 104, "#3a2a20", 3) + path(f"M{wx+90} {wy+104} C{wx+90} {wy+60} {wx+150} {wy+60} {wx+150} {wy+104} Z", "#f2e6c0") + glow(wx + 120, wy + 112, 90, "#fff0c0", .5)
    b += line(wx + ww / 2, wy, wx + ww / 2, wy + wh, "#241a14", 8) + line(wx, wy + wh * .3, wx + ww, wy + wh * .3, "#241a14", 6)
    # the ventilation pane open at the top, small; a pale bald head with sparse beard leans out
    b += rect(wx + 10, wy - 10, 110, 46, "#241a14", 2) + rect(wx + 16, wy - 4, 98, 34, "#e0b068")
    b += rect(wx - 30, wy + wh + 14, ww + 60, 20, "#3a2a20", 3)
    # front garden
    b += mudground(720, 13, "#1c1814", "#0c0a0a")
    b += rect(0, 770, W, 8, "#2a1c14") + "".join(path(f"M{x} 790 L{x} 730 L{x+16} 712 L{x+32} 730 L{x+32} 790 Z", "#3a281c") for x in range(30, W, 90))
    b += "".join(ell(x, 760, 60, 40, "#16241c") for x in (200, 1380, 1480)) + "".join(ell(x, 740, 40, 30, "#1a2a20") for x in (330, 1300))
    b += path("M860 620 L960 620 L1200 900 L700 900 Z", "#ffc873", op(.18))
    b += g(romashov(0, 0, 1, 1, hat=True, coat=GREATCOAT, arm=[(20, 70), (36, 110)]), 560, 890, 1.12)
    b += g(ell(-8, -4, 34, 14, "#12100e") + ell(34, -4, 34, 14, "#12100e"), 560, 888, 1.12)
    b += rect(0, 0, W, H, "#06060e", op(.14))
    return svg(b)


def _bare_room(win_night=True, lx=640):
    b = wall("#6a6458", "#5e584c", "#2a1c16", 660)
    b += rect(0, 0, W, H, "#08060e", op(.4)) + glow(lx, 360, 760, "#ffc873", .45)
    # window open on the night
    b += rect(1180, 110, 300, 400, "#241a14", 4) + vgrad(1194, 124, 272, 372, "#05061a", "#14183a")
    r = R(8)
    b += "".join(circ(r.uniform(1204, 1456), r.uniform(134, 330), r.uniform(1, 2.2), "#f0ecd8", op(f"{r.uniform(.4, .9):.2f}")) for _ in range(24))
    b += ell(1250, 490, 90, 40, "#0c1a14") + ell(1380, 494, 100, 36, "#0a1612") + rect(1180, 510, 300, 14, "#3a2a20")
    return b


def _cupboard(x, y):
    return rect(x, y, 130, 150, "#6a4a2c", 4) + rect(x + 10, y + 12, 110, 126, "#2a1810") + rect(x + 10, y + 78, 110, 8, "#6a4a2c") + path(f"M{x+36} {y+76} l-4 -26 l22 0 l-4 26 Z", "#cfe0e0", op(.8)) + ell(x + 82, y + 70, 16, 8, "#c8a040")


def _suitcase(x, y, s=1.0, open_=False):
    b = rect(-90, -64, 180, 64, "#8a3a2a", 8) + rect(-90, -64, 180, 10, "#6a2a1e", 4) + rect(-70, -64, 8, 64, "#5a2a1e") + rect(62, -64, 8, 64, "#5a2a1e")
    b += rect(-52, -46, 26, 18, "#e8dcc0", 2) + rect(-10, -38, 22, 16, "#7aa0b0", 2) + rect(28, -50, 22, 20, "#d8b060", 2) + rect(-4, -66, 14, 10, GOLD)
    if open_:
        b = path("M-90 -64 L-70 -130 L90 -130 L90 -64 Z", "#7a3022") + path("M-90 -64 L90 -64 L90 -20 L-90 -20 Z", "#3a2018") + rect(-70, -62, 60, 40, "#e8e0c8", 2) + rect(0, -58, 70, 34, "#d8cfb4", 2) + rect(-90, -26, 180, 26, "#8a3a2a", 6)
    return g(b, x, y, s)


def p05c():
    b = _bare_room()
    b += bed(260, 790, 1.15, "#d08aa0", "#e8e0cc") + _cupboard(520, 330) + desk(780, 590, 400, 110, "#a88a60") + stool(1020, 790, 1.2) + stool(560, 800, 1.1)
    b += _suitcase(1090, 800, 1.3) + lamp(780, 590, .8, "#c8603c") + cup(660, 590, .7)
    b += g(nazansky(0, 0, 1, 1, shirt="#efe9dc", coat="#e4dcc6", arm=[(40, 50), (100, 70)]), 640, 860, 1.12)
    b += g(romashov(0, 0, 1, -1, hat=False, coat=GREEN, arm=[(40, 50), (100, 70)]), 900, 860, 1.12)
    return svg(b)


def p05h():
    b = _bare_room(lx=360)
    b += bed(250, 780, 1.1, "#d08aa0", "#e8e0cc") + desk(560, 590, 320, 110, "#a88a60") + lamp(560, 590, .8, "#c8603c") + _cupboard(60, 300)
    # sill seat: Romashov sitting on the sill (back to the frame), Nazansky leaning at the wall by the window
    b += g(romashov(0, 0, 1, 1, hat=False, coat=GREEN, sit=True, arm=[(30, 70), (70, 80)]), 1290, 830 - 20, 1.0)
    b += rect(1160, 500, 360, 24, "#3a2a20", 3)
    b += g(nazansky(0, 0, 1, 1, shirt="#efe9dc", coat="#e4dcc6", tilt=8, arm=[(20, 60), (36, 40)]), 1100, 880, 1.2)
    b += rect(0, 0, W, H, "#06060e", op(.1))
    return svg(b)


def p05j():
    b = _bare_room(lx=800)
    b += _suitcase(300, 800, 1.5, True) + stool(1180, 800, 1.2)
    b += desk(800, 600, 360, 100, "#a88a60") + lamp(800, 600, .9, "#c8603c") + _cupboard(60, 300)
    b += g(romashov(0, 0, 1, 1, hat=False, coat=GREEN, tilt=6, arm=[(30, 40), (90, 40)]), 560, 880, 1.2)
    b += g(nazansky(0, 0, 1, -1, shirt="#efe9dc", coat="#e4dcc6", arm=[(40, 50), (100, 40)]), 1000, 880, 1.2)
    # the sheet of letter paper held up between them, in lamplight, with lines of writing
    b += g(rect(-52, -70, 104, 134, "#f4ecd4", 3) + "".join(line(-38, -50 + i * 16, 36 - (i % 3) * 10, -50 + i * 16, "#4a4a6a", 2.5, op(.7)) for i in range(7)), 690, 500, 1.0, 1, 'transform-origin="center" ')
    b += glow(690, 480, 160, "#fff0c0", .4)
    return svg(b)


def p05f():
    b = vgrad(0, 0, W, 900, "#d8c8a0", "#c8b088")
    # big window with the flood
    b += rect(180, 110, 1240, 520, "#4a3a2c", 6) + vgrad(200, 130, 1200, 480, "#cfd8d8", "#e8dcb8", "#9ab0b4")
    b += rect(200, 330, 1200, 280, "#8fb0b4") + "".join(ell(300 + i * 110, 370 + (i % 3) * 40, 120, 5, "#e8f0f0", op(.5)) for i in range(11))
    b += hill(330, "#8a9a78", 21, 12, 1500) if False else ""
    b += rect(200, 318, 1200, 20, "#7a8a6a") + "".join(ell(280 + i * 150, 326, 40, 26, "#6a7c58") for i in range(8))
    # flooded trees and a boat
    b += "".join(line(x, 600, x, 430, "#4a3a2c", 6) + ell(x, 420, 40, 30, "#7a8e5e") for x in (420, 760, 1180)) + path("M900 520 l80 0 l-16 22 l-48 0 Z", "#3a2a22") + line(940, 520, 940, 460, "#3a2a22", 4)
    b += line(800, 130, 800, 630, "#4a3a2c", 12) + rect(190, 630, 1220, 20, "#5a4636")
    b += glow(800, 360, 700, "#fff4d0", .4)
    # back wall under window: counter with the girl behind; clerk in front
    b += rect(0, 650, W, 250, "#8a6c4c") + rect(0, 650, W, 14, "#6a4e34")
    b += g(lady(0, 0, 1, -1, hair="#1c1412", dress="#7a5a54", sit=False, arm=[(0, 60), (-40, 90)]), 1080, 790, 1.0)
    b += rect(300, 700, 1000, 22, "#b89870", 4) + rect(300, 722, 1000, 180, "#6a4a32") + "".join(rect(320 + i * 160, 740, 140, 140, "#5a3e2a", 3) for i in range(6))
    b += g(man(0, 0, 1, 1, coat="#3a4458", trousers="#2a2c36", hair="#d8bc80", style="short", wide=.8, arm=[(26, 48), (60, 42)], arm2=[(10, 60), (50, 48)]), 660, 900, .86)
    b += g(cup(0, 0, 1) + ell(30, -6, 30, 8, "#e8e0cc"), 900, 700, .8) + g(samovar(0, 0, 1), 400, 700, .62)
    b += rect(0, 0, W, H, "#e8d4a0", op(.16))
    return svg(b, vignette=True)


def p05l():
    b = wall("#5a5448", "#4e483c", "#2a1c16", 640)
    b += rect(0, 0, W, H, "#06040c", op(.5)) + glow(900, 520, 520, "#ffc873", .4)
    # one small window, night
    b += rect(1160, 130, 240, 300, "#241a14", 4) + vgrad(1174, 144, 212, 272, "#06061a", "#161a3a") + line(1280, 144, 1280, 416, "#241a14", 8)
    b += "".join(circ(x, y, 1.8, "#f0ecd8", op(.7)) for x, y in ((1210, 190), (1330, 240), (1240, 330), (1350, 170)))
    b += bed(430, 800, 1.35, "#7a8a9a", "#e0d8c4")
    b += desk(980, 590, 320, 130, "#8a6a44") + candle(1020, 590, 1.0) + rect(1090, 572, 64, 18, "#f4ecd4", 2) + "".join(line(1098, 580, 1146, 580, "#6a6a8a", 1.5) for _ in range(1))
    # chair with uniform
    b += rect(1280, 640, 130, 14, "#5a3e28", 4) + rect(1284, 654, 12, 150, "#3a281c") + rect(1394, 654, 12, 150, "#3a281c") + rect(1396, 480, 12, 170, "#3a281c")
    b += path("M1300 640 L1300 500 C1330 480 1380 484 1396 500 L1396 640 Z", GREEN) + path("M1300 640 L1290 790 L1330 790 L1340 640 Z", TROUS) + rect(1306, 504, 18, 6, GOLD)
    b += g(romashov(0, 0, 1, 1, hat=False, coat="#e4dcc6", sit=True, tilt=12, arm=[(30, 70), (60, 120)]), 540, 850, 1.1)
    b += ell(800, 868, 460, 36, "#00000060")
    return svg(b)


def p05m():
    # bright Moscow street, domes, a running boy; at the far horizon a grey dark little town
    b = vgrad(0, 0, W, 520, "#a8c8e8", "#f4e8c8", "#fbe6b0")
    b += glow(1200, 330, 700, "#fff4c0", .5)
    # far dark town shadow on the horizon
    b += rect(1050, 410, 520, 110, "#4a4c56", op(.85)) + "".join(rect(1060 + i * 46, 380 - (i * 17 % 30), 38, 70 + (i * 17 % 30), "#3a3c46", 0, op(.8)) for i in range(11))
    b += path("M1070 380 L1090 330 L1110 380 Z", "#3a3c46") + vgrad(1000, 470, 600, 80, "#6a6c78", "#a0a4a8")
    # Moscow houses both sides (perspective)
    b += path("M0 80 L560 300 L560 600 L0 760 Z", "#e8c890") + path("M0 80 L560 300 L520 290 L0 40 Z", "#f4e0b0")
    for i in range(5):
        b += path(f"M{60+i*100} {170+i*30} L{110+i*100} {194+i*30} L{110+i*100} {260+i*30} L{60+i*100} {240+i*30} Z", "#6a8aa8")
    b += path("M1600 40 L1300 300 L1300 600 L1600 760 Z", "#d8b0b0") + path("M1600 40 L1300 300 L1330 290 L1600 0 Z", "#f0d8c8")
    # domes of a church
    b += rect(620, 290, 80, 200, "#f6f0e0") + path("M608 290 Q660 200 712 290 Z", "#f0c850") + circ(660, 212, 14, "#f0c850") + line(660, 190, 660, 160, GOLD, 5)
    b += rect(760, 330, 60, 150, "#e8c8c8") + path("M752 330 Q790 270 828 330 Z", "#6a9ac8")
    # street, sunlit cobbles
    b += path("M560 600 L1300 600 L1600 900 L0 900 L0 760 Z", "#d8c8a0") + path("M560 520 L1300 520 L1300 600 L560 600 Z", "#e8dcb8")
    b += path("M560 520 L1050 520 L1600 900 L0 900 Z", "#e6d8b0")
    for i in range(10):
        b += line(800, 520, i * 180 - 100, 900, "#c8b88c", 3, op(.6))
    for k in range(6):
        b += path(f"M{360+k*90} {600+k*50} Q800 {590+k*52} {1240-k*90} {600+k*50}", "none", "#c8b88c", 2, op(.5))
    # the boy running
    b += g(child(0, 0, 1, 1, "#4a6aa8", FAIR, arm=[(30, 50), (60, 30)]), 760, 880, 2.6)
    b += ell(760, 886, 90, 14, "#a89870", op(.5))
    # light dust motes
    r = R(5)
    b += "".join(circ(r.uniform(200, 1400), r.uniform(100, 700), r.uniform(2, 5), "#fff8d8", op(.5)) for _ in range(30))
    return svg(b)


PIC = {"04a_muddy_street": p04a, "04b_lit_window": p04b, "04c_nikolaev_kitchen": p04c, "04d_crochet_lesson": p04d,
       "04i_supper_table": p04i, "05a_nikolaev_fence": p05a, "05b_zegrzht_house": p05b, "05c_nazansky_room": p05c,
       "05f_ryazan_station": p05f, "05h_window_corner": p05h, "05j_letter_read": p05j, "05l_romashov_room": p05l,
       "05m_boyhood_dream": p05m}
ALIAS = {"04e_study_table": "04d_crochet_lesson", "04f_lamplit_evening": "04d_crochet_lesson", "04g_duel_talk": "04d_crochet_lesson",
         "04h_unser_game": "04d_crochet_lesson", "04j_leaving_house": "04c_nikolaev_kitchen",
         "05d_nazansky_pacing": "05c_nazansky_room", "05e_window_sill_night": "05h_window_corner", "05g_nazansky_lamp": "05c_nazansky_room",
         "05i_letter_trunk": "05j_letter_read", "05k_night_road": "05a_nikolaev_fence"}

if __name__ == "__main__":
    import os, sys
    out = sys.argv[1] if len(sys.argv) > 1 else "art"
    os.makedirs(out, exist_ok=True)
    for k, f in PIC.items(): open(f"{out}/{k}.svg", "w", encoding="utf-8").write(f())
