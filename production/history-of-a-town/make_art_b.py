import sys, json, os
sys.dont_write_bytecode = True
import artlib
from artlib import *
from props import *

# ---------- helpers
def person(x, y, s=1.0, flip=1, kind=man, extra="", **kw):
    """man() with overlays (hat, epaulettes, face) drawn in the same local frame."""
    return kind(x, y, s, flip, **kw) + g(extra, x, y, s, flip)

def shy(sit=False, tall=1.0): return (-100 if sit else -140 * tall) - 122 * tall   # shoulder y
def epaul(sh, ww=40):
    out = ""
    for ex in (-ww * .72, ww * .76):
        out += ell(ex, sh + 6, 22, 9, GOLD) + "".join(line(ex - 16 + i * 8, sh + 10, ex - 16 + i * 8, sh + 26, GOLD, 4) for i in range(5))
    return out
def buttons(sh, n=5): return "".join(circ(17, sh + 40 + i * 19, 5, GOLD) for i in range(n))
def tricorn(sh, col="#1c141a"):
    y = sh - 64
    return path(f"M-42 {y+6} C-30 {y-6} -20 {y-34} 6 {y-32} C30 {y-34} 40 {y-8} 54 {y+2} C28 {y-6} -10 {y-4} -42 {y+6} Z", col) + path(f"M-36 {y+3} C-6 {y-7} 26 {y-9} 50 {y+1}", "none", GOLD, 4)
def shako(sh, col="#2a2630"):
    y = sh - 62
    return rect(-22, y - 46, 52, 48, col, 5) + rect(-24, y - 4, 58, 9, INK, 3) + circ(14, y - 26, 8, GOLD) + ell(4, y - 52, 9, 13, "#b83a34")
def frown(sh): return line(8, sh - 56, 29, sh - 47, INK, 5)
def raised(sh): return path(f"M6 {sh-54} Q16 {sh-66} 27 {sh-56}", "none", INK, 3.5)
def mouth(sh, kind="smile"):
    y = sh - 22
    if kind == "smile": return path(f"M12 {y} Q20 {y+7} 27 {y-2}", "none", "#7a2c2c", 4)
    if kind == "o": return ell(22, y + 1, 5, 7, "#5a2020")
    return line(12, y + 2, 27, y, "#7a2c2c", 4)
def blush(sh): return ell(14, sh - 32, 8, 5, "#d8706a", op(.55))

def cloud(x, y, s=1.0, col="#f6f2e8", o=.9):
    return g(ell(0, 0, 90, 30, col) + ell(-55, 10, 60, 22, col) + ell(60, 10, 70, 24, col) + ell(15, -18, 55, 30, col), x, y, s, 1, op(o))

def izba(x, y, s=1.0, wall_="#9a6a42", roof="#5a4a3a", win="#4a4450"):
    b = rect(-150, -170, 300, 170, wall_) + "".join(line(-150, -170 + i * 24, 150, -170 + i * 24, "#00000045", 4) for i in range(1, 7))
    b += path("M-178 -164 L0 -290 L178 -164 Z", roof) + path("M-130 -170 L0 -262 L130 -170 Z", wall_) + rect(-16, -228, 32, 30, "#3a2a22")
    b += path("M-178 -164 L0 -290 L178 -164", "none", "#d8c8a0", 10)
    for dx in (-112, -24, 64):
        b += rect(dx - 7, -125, 62, 76, "#d8e0d8") + rect(dx, -118, 48, 62, win) + line(dx + 24, -118, dx + 24, -56, "#d8e0d8", 4) + path(f"M{dx-10} -128 L{dx+24} -148 L{dx+58} -128 Z", "#4f6f9c")
    return g(b, x, y, s)

def fence(x0, x1, y, h=170, col="#8a6844"):
    out = line(x0, y - h * .72, x1, y - h * .72, "#5a4028", 14) + line(x0, y - h * .25, x1, y - h * .25, "#5a4028", 14)
    r = R(int(x0) + 5)
    x = x0
    while x < x1 - 20:
        hh = h + r.uniform(-10, 10)
        out += path(f"M{x:.0f} {y} L{x:.0f} {y-hh:.0f} L{x+14:.0f} {y-hh-20:.0f} L{x+28:.0f} {y-hh:.0f} L{x+28:.0f} {y} Z", col)
        x += 40
    return out

def dung(x, y, s=1.0):
    b = path("M-90 0 C-70 -30 -50 -30 -34 -52 C-14 -82 18 -74 32 -50 C52 -46 70 -22 92 0 Z", "#5a4222")
    b += "".join(line(a, c, a + 26, c - 12, "#d8b456", 4) for a, c in ((-52, -18), (-8, -48), (28, -24), (-24, -30), (44, -10)))
    return g(b, x, y, s)

def wheel(x, y, r, col="#8a2c28"):
    return "".join(line(x, y, x + r * math.cos(a * math.pi / 6), y + r * math.sin(a * math.pi / 6), col, 7) for a in range(12)) + circ(x, y, r, "none", f'stroke="{INK}" stroke-width="16"') + circ(x, y, r - 9, "none", f'stroke="{GOLD}" stroke-width="5"') + circ(x, y, 15, GOLD)

def quill(x, y, s=1.0):
    return g(path("M0 0 C10 -40 40 -80 70 -96 C66 -60 40 -30 0 0 Z", "#f4efe2") + line(-4, 6, 56, -78, "#a89878", 3), x, y, s)


# ---------- 08b
def alenka():
    b = vgrad(0, 0, W, 640, "#8fb4d0", "#f2dcae") + cloud(1180, 130, 1.1) + cloud(420, 90, .8) + hill(560, "#8a9a5a", 3, 18)
    b += house(1400, 590, .9, "#b89a6a", "#6a4a34") + tree(1190, 610, 300, seed=4)
    b += vgrad(0, 600, W, 300, "#9a8058", "#5a442c")
    b += izba(380, 700, 1.9) + tree(820, 700, 430, seed=9, leaf=("#4e6a3a", "#5f7a40", "#3f5a34"))
    b += fence(0, 640, 770, 190) + fence(960, 1600, 770, 190)
    for px in (660, 940):
        b += rect(px - 22, 480, 44, 300, "#6a4a30") + path(f"M{px-32} 482 L{px} 440 L{px+32} 482 Z", "#4a3422")
    b += path("M682 560 L752 590 L752 760 L682 790 Z", "#7a5a3a") + line(690, 590, 744, 740, "#4a3422", 10)
    # Alenka in the gateway: hands on hips
    sh = -252
    b += person(805, 830, 1.35, 1, kind=woman, dress="#b8403a", hair="#c9903e", style="scarf", wide=1.12,
                arm=[(46, 46), (14, 94)], arm2=[(-44, 46), (-14, 92)],
                extra=path(f"M-20 -150 L24 -150 L42 -26 L-36 -26 Z", "#efe6d2") + line(-34, -48, 40, -48, "#4f6f9c", 7)
                + "".join(circ(8 + dx, sh - 2 + dy, 6, "#d24a3a") for dx, dy in ((-10, 0), (0, 7), (11, 0))) + blush(sh) + frown(sh) + mouth(sh, "o"))
    b += dog(590, 850, 1.0, 1, "#8a6a48")
    sh = shy(tall=.96)
    br = person(0, 0, 1, 1, coat="#2f5a48", trousers="#e0d6bc", hair=GREY, style="bald", wide=1.35, tall=.96, moust="#b8b0a4",
                arm=[(56, 36), (42, 16)], arm2=[(-42, 60), (-56, 104)],
                extra=epaul(sh, 54) + buttons(sh) + blush(sh) + raised(sh) + mouth(sh)
                + g(path("M-44 0 C-26 -36 26 -36 44 0 C20 -8 -20 -8 -44 0 Z", INK) + path("M-36 -5 Q0 -22 36 -5", "none", GOLD, 4), -58, sh + 118))
    b += f'<g transform="translate(1085 848) scale(-1.33 1.33) rotate(7)">{br}</g>'
    b += tufts(8, 800, 895, 30, "#5a6a30")
    return b


# ---------- 10
def journey():
    b = vgrad(0, 0, W, 520, "#9ab8d0", "#eee2bc") + cloud(300, 130, 1.2) + cloud(1150, 90, .9) + circ(1420, 140, 60, "#f8e29a")
    b += hill(500, "#a8a466", 12, 12)
    b += g(house(0, 0, .5, "#c8b48a", "#6a4a34") + house(230, 4, .4, "#b8a07a", "#4a5a40"), 130, 500)
    b += rect(215, 380, 34, 90, "#d9cdb0") + path("M208 382 L232 330 L256 382 Z", "#3f6a4a") + circ(232, 324, 7, GOLD)
    b += vgrad(0, 505, W, 395, "#b09a5c", "#6e5830")
    b += path("M0 760 C400 700 1000 790 1600 700 L1600 800 C1000 880 500 790 0 850 Z", "#9a8454")
    b += dung(600, 560, .7) + dung(1500, 610, .9) + dung(130, 640, 1.1) + tufts(31, 540, 690, 34, "#7a7430")
    # horses + carriage, moving right
    b += horse(1040, 770, 1.0, 1, "#4a2c1c") + horse(1100, 805, 1.08, 1, "#8a5a34")
    b += path("M700 660 L1000 640", "none", "#4a2e1c", 9) + path("M780 700 Q900 690 1030 620", "none", INK, 4)
    sh = shy(True)
    b += path("M496 520 C490 440 530 400 640 396 C740 400 786 440 780 520 Z", "#3a2a2e")
    b += rect(540, 432, 200, 150, "#e8dcc0", 12)
    b += person(640, 700, 1.0, 1, coat="#2f5a48", hair=GREY, style="bald", wide=1.3, moust="#b8b0a4", sit=True,
                arm=[(70, 0), (92, -62)], arm2=[(20, 70), (60, 80)], extra=epaul(sh, 52) + buttons(sh, 4) + tricorn(sh) + blush(sh) + mouth(sh))
    b += path("M490 560 L800 560 C790 660 740 710 660 712 L590 712 C530 706 494 660 490 560 Z", "#8a2c28") + path("M490 560 L800 560", "none", GOLD, 12)
    b += path("M560 590 C600 640 690 640 730 590", "none", GOLD, 6) + circ(645, 622, 20, GOLD) + rect(780, 540, 60, 20, "#4a2e1c", 4)
    b += wheel(545, 705, 90) + wheel(775, 725, 70)
    # escort
    sh = shy()
    for x, s in ((390, .82), (290, .8)):
        b += line(x + 36, 800 - 330 * s, x + 10, 800 - 80 * s, "#5a3a24", 9)
        b += person(x, 800, s, 1, coat="#4a5a78", trousers="#d8d0bc", moust="#4a3424", arm=[(36, 50), (40, 8)], extra=shako(sh) + buttons(sh, 4) + mouth(sh, "flat"))
    # welcomers: four townsfolk with basins and a tambourine
    for x, y, s, c, kind in ((1365, 790, .9, "#6a4a7a", "basin"), (1455, 840, 1.0, "#8a5a34", "tamb"), (1555, 780, .88, "#3a5a6a", "basin")):
        extra = blush(sh) + mouth(sh, "o")
        prop = ell(62, sh + 62, 34, 34, "#c89a4a") + ell(62, sh + 62, 22, 22, "#dcb466") + line(40, sh + 20, 66, sh + 52, "#5a3a24", 7)
        if kind == "tamb":
            prop = circ(56, sh - 8, 34, "#e8d4a0", f'stroke="#7a4a24" stroke-width="10"') + "".join(circ(56 + 34 * math.cos(a), sh - 8 + 34 * math.sin(a), 6, GOLD) for a in (0, 1.6, 3.1, 4.7))
        b += g(man(0, 0, coat=c, trousers="#4a3a2c", style="long", beard=("#7a5a34", 62), arm=[(34, 40), (56, 60 if kind == "basin" else -4)], arm2=[(40, 30), (50, 30)]) + prop + extra, x, y, s, -1)
    b += g(woman(0, 0, dress="#b8603a", style="scarf", hair="#8a5a2a", arm=[(30, 20), (40, -40)]) + blush(-252) + mouth(-252), 1290, 868, .95, -1)
    b += tufts(33, 840, 895, 26, "#6a6428")
    return b


# ---------- 11
def tin_man(x, y, s=1.0, k=0):
    """A tin soldier on its stand, facing left."""
    sh = shy()
    c = ["#5a7090", "#62789a", "#546a88"][k % 3]
    body = ell(8, -2, 72, 15, "#7a8088") + rect(-64, -12, 144, 12, "#9aa0a8", 5)
    body += line(34, -330, 40, -90, "#6a4a30", 10) + line(34, -330, 32, -384, "#b8bec6", 6)
    body += man(0, -6, coat=c, trousers="#c8ccd0", hair="#3a3a44", arm=[(30, 56), (38, 40)], arm2=[(-6, 60), (-4, 116)], shirt="#c8ccd0")
    y0 = sh - 6
    body += g(shako(y0, "#3a4050") + buttons(y0, 5) + path(f"M-30 {y0+10} L26 {y0+112}", "none", "#e8e8e8", 10) + circ(18, y0 - 44, 5, "#fff") + circ(19, y0 - 44, 3, INK)
              + circ(14, y0 - 30, 8, "#d06a60") + path(f"M16 {y0-22} L40 {y0-30} M20 {y0-20} L2 {y0-10}", "none", INK, 6) + line(12, y0 - 18, 28, y0 - 19, "#a8403c", 4))
    body += path(f"M-22 {y0+20} C-30 {y0+60} -26 {y0+90} -24 {y0+110}", "none", "#ffffff", 6, op(.55)) + path("M-20 -130 L-22 -40", "none", "#ffffff", 5, op(.55))
    return g(body, x, y, s, -1)

def tin_soldiers():
    b = vgrad(0, 0, W, 520, "#8fa6bc", "#e8d8b8") + cloud(350, 120, 1.0) + cloud(1250, 170, .8) + hill(500, "#8a8a58", 17, 20)
    b += izba(170, 560, .75) + izba(420, 540, .55, "#8a6a4a") + izba(1520, 560, .7, "#8a5a3a")
    b += vgrad(0, 545, W, 355, "#8a7450", "#4a3822") + tufts(41, 570, 680, 40, "#6a6a30")
    for i, (x, y, s) in enumerate(((1560, 700, .78), (1430, 725, .86), (1290, 755, .95), (1135, 790, 1.06), (955, 835, 1.2))):
        b += tin_man(x, y, s, i)
    sh = shy()
    br = person(0, 0, 1, 1, coat="#2c3a5a", trousers="#e6dec8", hair="#6a3a22", moust="#6a3a22", wide=1.05,
                arm=[(54, 40), (112, 26)], arm2=[(-44, 56), (-14, 104)],
                extra=epaul(sh, 42) + buttons(sh) + tricorn(sh) + raised(sh) + mouth(sh, "o") + circ(12, sh - 44, 5, INK)
                + path(f"M-34 {sh+10} L30 {sh+116}", "none", "#b83a34", 16))
    b += f'<g transform="translate(470 858) scale(1.55) rotate(6)">{br}</g>'
    b += tufts(43, 850, 895, 30, "#5a5a28")
    return b


# ---------- 11b
def campaign():
    b = vgrad(0, 0, W, 520, "#86a4c4", "#f4d8b0") + circ(1360, 180, 62, "#fbe6a8") + cloud(520, 110, .9) + hill(480, "#9a9a8a", 23, 18)
    for x, s, c in ((1120, .7, "#8a6444"), (1330, .9, "#9a6a42"), (1520, .75, "#7a5a40")):
        b += izba(x, 590, s, c, "#c8b47a")
        b += path(f"M{x+40*s:.0f} {590-290*s:.0f} q-30 -40 6 -70 q30 -30 0 -70", "none", "#e8e4de", 16, op(.6))
    b += vgrad(0, 575, W, 325, "#9a8660", "#524028") + path("M0 800 C500 740 1100 720 1600 640 L1600 720 C1100 820 500 850 0 900 Z", "#b0a084")
    b += fence(1200, 1600, 650, 90) + dung(1240, 690, .9) + dung(1480, 740, 1.3) + tufts(51, 600, 700, 26, "#d8dccc")
    sh = shy()
    # soldiers
    for x, y, s in ((90, 745, .78), (200, 760, .8), (310, 750, .78)):
        b += line(x - 6, y - 270 * s, x + 26, y - 430 * s, "#5a3a24", 9) + line(x + 26, y - 430 * s, x + 34, y - 475 * s, "#c8ccd4", 5)
        b += person(x, y, s, 1, coat="#3a5a48", trousers="#d8d0bc", moust="#3a2a1c", arm=[(34, 54), (14, 34)], extra=shako(sh) + buttons(sh, 4) + path(f"M-30 {sh+10} L28 {sh+110}", "none", "#efe6d2", 9) + mouth(sh, "flat"))
    # cannon
    b += line(260, 800, 420, 790, "#4a2e1c", 20) + path("M390 742 L560 706 L568 746 L398 792 Z", "#3a3a44") + ell(564, 726, 12, 22, "#24242c") + circ(394, 768, 28, "#3a3a44") + wheel(450, 815, 72, "#5a6a40")
    # Borodavkin on a white horse
    b += horse(805, 835, 1.45, 1, "#e8e4da")
    hipx, hipy = 770, 590
    b += path(f"M{hipx-66} {hipy-4} Q{hipx} {hipy-18} {hipx+66} {hipy-6} L{hipx+54} {hipy+62} L{hipx-50} {hipy+62} Z", "#9a2c2c") + path(f"M{hipx-50} {hipy+56} L{hipx+54} {hipy+56}", "none", GOLD, 7)
    rsh = -222
    b += person(hipx, hipy + 100, 1.0, 1, coat="#2c3a5a", trousers="#e6dec8", hair="#6a3a22", moust="#6a3a22", sit=True,
                arm=[(52, 24), (86, -44)], arm2=[(20, 66), (76, 80)],
                extra=epaul(rsh, 42) + buttons(rsh, 4) + tricorn(rsh) + frown(rsh) + mouth(rsh, "o")
                + line(86, -266, 148, -376, "#d8dce4", 9) + line(70, -270, 102, -258, GOLD, 9))
    b += path(f"M{hipx+80} {hipy+86} l16 30", "none", INK, 22) + path("M900 510 Q875 560 845 565", "none", "#5a3a24", 5)
    # drummer
    b += person(1130, 868, 1.0, 1, coat="#8a3430", trousers="#d8d0bc", hair="#c9903e", arm=[(40, 52), (70, 74)], arm2=[(10, 54), (50, 60)],
                extra=shako(sh) + blush(sh) + mouth(sh, "o")
                + rect(30, sh + 92, 104, 70, "#b84a34", 8) + path(f"M34 {sh+96} L56 {sh+158} L82 {sh+96} L108 {sh+158} L130 {sh+96}", "none", "#efe6d2", 4) + ell(82, sh + 92, 52, 13, "#efe6d2") + rect(30, sh + 154, 104, 12, GOLD, 4)
                + line(70, sh + 74, 106, sh + 90, "#efe6d2", 6) + line(50, sh + 60, 66, sh + 90, "#efe6d2", 6))
    # onlookers
    b += g(woman(0, 0, dress="#4f6f9c", style="scarf", arm=[(34, 30), (56, -10)]) + mouth(-252, "o"), 1420, 835, .9, -1)
    b += g(man(0, 0, coat="#7a5a3a", style="long", beard=("#8a6a44", 66), arm=[(40, 10), (58, -46)]) + mouth(sh), 1530, 860, .95, -1)
    b += child(1340, 872, 1.15, -1, "#a8844a", arm=[(40, 20), (60, -30)])
    return b


# ---------- 12
def laws():
    b = wall("#3e3a50", "#353146", "#2a1c18", 660)
    b += window(1010, 110, 360, 380, ("#141c3a", "#36467a"), rain=False, curtain="#4a2438", garden=False)
    b += circ(1270, 190, 40, "#f4ecc8") + circ(1288, 178, 36, "#1a2344") + "".join(circ(x, y, 3, "#f4ecc8") for x, y in ((1060, 160), (1120, 240), (1150, 140), (1330, 280), (1040, 300)))
    b += g(rect(-80, -90, 160, 90, "#10101c") + path("M-92 -88 L0 -150 L92 -88 Z", "#0c0c16") + rect(-20, -60, 24, 26, "#ffc873"), 1090, 490) + rect(1010, 488, 360, 8, "#10101c")
    b += frame(150, 140, 200, 240, "#2e3040") + bookshelf(480, 660) + stove(1500, 690, 1.0, True)
    b += glow(800, 500, 620, "#ffc873", .45)
    sh = shy(True)
    b += person(640, 838, 1.6, 1, coat="#30483e", trousers="#22202a", hair="#8a6a40", sit=True, seat="#4a2a20",
                arm=[(46, 68), (108, 68)], arm2=[(30, 82), (86, 82)],
                extra=buttons(sh, 4) + raised(sh) + mouth(sh) + circ(18, sh - 44, 13, "none", f'stroke="{GOLD}" stroke-width="3"') + line(5, sh - 46, -14, sh - 40, GOLD, 3))
    b += rect(700, 640, 640, 30, "#5a3820", 5) + rect(730, 670, 30, 190, "#3a2216") + rect(1280, 670, 30, 190, "#3a2216") + rect(760, 670, 520, 74, "#4a2c1a")
    b += path("M770 640 L920 640 L936 616 L790 616 Z", "#f4ecd4") + "".join(line(800 + i * 3, 622 + i * 6, 904 + i * 3, 622 + i * 6, "#6a5a48", 3) for i in range(3))
    b += quill(815, 625, 1.2) + rect(948, 606, 36, 36, "#1c141a", 6)
    b += "".join(rect(1020 - i * 3, 628 - i * 11, 120, 10, "#e8dfc4" if i % 2 else "#f4ecd4", 2) for i in range(5))
    b += candle(995, 640, 1.5) + plate(1230, 628, "#c8883c", 1.2) + ell(1222, 612, 40, 20, "#d89a48") + path("M1192 610 q30 -18 60 0", "none", "#8a5a24", 4)
    for x, y, a in ((420, 850, -12), (1120, 825, 18), (1360, 865, -6), (880, 870, 9)):
        b += f'<g transform="translate({x} {y}) rotate({a})">{rect(-50,-18,100,36,"#e8dfc4",3)}{line(-36,-6,34,-6,"#6a5a48",3)}{line(-36,6,20,6,"#6a5a48",3)}</g>'
    return b


# ---------- 12b
def mousetrap(x, y, s=1.0, a=0):
    bb = path("M-44 0 L-30 -22 L46 -22 L36 0 Z", "#b8844a") + path("M-44 0 L36 0 L36 10 L-44 10 Z", "#7a5028") + path("M-18 -18 L-4 -44 L26 -44 L14 -18", "none", "#c8ccd4", 5) + line(-24, -10, 30, -10, "#e0e4ea", 3) + path("M4 -6 L22 -6 L16 -18 Z", "#f0c84a")
    return f'<g transform="translate({x} {y}) rotate({a}) scale({s})">{bb}</g>'

def stuffed_head():
    b = wall("#6e7a58", "#62704e", "#3a251c", 640)
    b += window(110, 110, 300, 340, ("#a8bcc8", "#e0e0d4"), rain=False, curtain="#7a3438", garden=False) + frame(560, 130, 240, 180, "#5a4a60") + bookshelf(940, 640)
    b += rect(1300, 150, 240, 510, "#2a1a14", 6) + rect(1322, 172, 196, 488, "#4a3428") + rect(1322, 172, 80, 488, "#171016")
    b += rug(700, 800, 640, "#6e2a2c")
    # sofa and sleeper
    b += rect(280, 500, 800, 170, "#5a2e34", 40) + rect(250, 560, 90, 190, "#6e3a40", 34) + rect(1020, 560, 90, 190, "#6e3a40", 34) + rect(300, 640, 760, 80, "#7a4248", 24) + rect(300, 715, 760, 30, "#4a2430")
    b += rect(320, 745, 20, 30, "#2a1a14") + rect(1020, 745, 20, 30, "#2a1a14")
    b += ell(420, 600, 96, 52, "#efe6d2")
    # body lying: head at left
    b += path("M490 590 C560 520 720 540 780 600 L780 660 L490 660 Z", "#3a4a6a") + path("M740 610 C820 590 920 606 990 628 L990 662 L740 662 Z", "#d8d0bc") + ell(1006, 640, 42, 24, INK)
    b += "".join(circ(600 + i * 40, 590 + i * 8, 7, GOLD) for i in range(4)) + path("M540 570 C600 610 640 640 700 628", "none", "#2c3a5a", 34) + circ(712, 626, 19, SKIN)
    hx, hy = 455, 540
    b += ell(hx, hy, 66, 62, SKIN) + path(f"M{hx-60} {hy-20} C{hx-72} {hy+20} {hx-50} {hy+44} {hx-32} {hy+40} L{hx-40} {hy-24} Z", "#8a6a40")
    b += path(f"M{hx-30} {hy-54} q30 -16 56 -2", "none", "#8a6a40", 8) + ell(hx - 4, hy - 40, 20, 9, "#f6d8c2", op(.8))
    b += path(f"M{hx-22} {hy-8} q14 10 28 0 M{hx+26} {hy-8} q10 9 22 0", "none", INK, 4) + ell(hx + 22, hy + 10, 14, 11, SKIN2)
    b += ell(hx + 18, hy + 36, 10, 8, "#7a2c2c") + ell(hx - 20, hy + 18, 13, 8, "#d8706a", op(.6)) + ell(hx + 46, hy + 16, 10, 7, "#d8706a", op(.6))
    for dx, dy in ((-30, -80), (26, -96), (78, -70)):
        b += path(f"M{hx+dx} {hy+dy} c-24 -26 24 -42 0 -68 c-20 -24 16 -40 4 -60", "none", "#f2e2b0", 9, op(.75))
    for x, y, s, a in ((225, 790, 1.1, -14), (330, 835, 1.15, 8), (470, 800, 1.1, -5), (610, 845, 1.2, 4), (750, 802, 1.1, -10), (890, 842, 1.15, 12), (1030, 800, 1.1, -4), (1140, 760, .95, 14), (200, 705, .9, -20)):
        b += mousetrap(x, y, s, a)
    b += mousetrap(330, 500, .8, -8) + mousetrap(930, 500, .8, 6) + mousetrap(1064, 560, .8, 4)
    # marshal of the nobility, sniffing, on tiptoe
    sh = shy()
    br = person(0, 0, 1, 1, coat="#8a4a6a", trousers="#e6dec8", hair="#3a2a20", style="short", moust="#3a2a20", wide=1.5,
                arm=[(60, 42), (100, 54)], arm2=[(30, 68), (84, 92)],
                extra=buttons(sh, 5) + raised(sh) + path(f"M26 {sh-48} C54 {sh-44} 62 {sh-24} 44 {sh-22} C36 {sh-20} 28 {sh-26} 24 {sh-28} Z", SKIN2) + ell(48, sh - 28, 6, 4, "#8a4a3a")
                + path(f"M4 {sh-8} L34 {sh-6} L22 {sh+58} Z", "#f8f6ee") + mouth(sh + 6, "smile"))
    b += f'<g transform="translate(1340 868) scale(-1.4 1.4) rotate(12)">{br}</g>'
    for k, yy in enumerate((405, 440, 475)):
        b += path(f"M{1215-k*10} {yy} q-30 -16 -60 0 t-60 0", "none", "#f2e2b0", 6, op(.7))
    return b


# ---------- 13
def birch(x, base, h, seed, lean=0):
    r = R(seed)
    w = h * .045
    b = path(f"M{x-w:.0f} {base} L{x+lean-w*.5:.0f} {base-h} L{x+lean+w*.5:.0f} {base-h} L{x+w:.0f} {base} Z", "#ece8dc")
    for _ in range(int(h / 45)):
        t = r.random()
        yy = base - h * t * .9 - 10
        xx = x + lean * (base - yy) / h
        b += line(xx - w * .7, yy, xx - w * .7 + r.uniform(12, w * 1.4), yy + r.uniform(-3, 3), "#2a2620", 5)
    for _ in range(34):
        b += ell(x + lean + r.uniform(-.2, .2) * h, base - h + r.uniform(-.06, .24) * h, r.uniform(20, 46), r.uniform(14, 28), r.choice(["#7aa04a", "#90b456", "#66883c", "#a8c064"]), op(.93))
    return b

def grouse(x, y, s=1.0, flip=1):
    """Black grouse cock; feet at (x, y), facing right."""
    b = line(-6, -22, -8, 0, "#6a5a3a", 5) + line(12, -22, 14, 0, "#6a5a3a", 5)
    b += path("M-30 -60 C-58 -86 -76 -108 -104 -104 C-90 -98 -80 -78 -74 -62 C-84 -46 -100 -40 -108 -44 C-92 -26 -56 -34 -34 -38 Z", "#17141e")
    b += path("M-38 -36 L-66 -30 L-56 -46 Z", "#f4f2ea") + ell(0, -48, 44, 30, "#1c1a2a") + path("M18 -60 C30 -90 40 -100 52 -98 L60 -78 C48 -66 44 -40 30 -32 Z", "#232848")
    b += circ(52, -96, 17, "#1c1a2a") + path("M66 -98 L82 -92 L66 -88 Z", "#b8a070") + path("M42 -110 q10 -10 22 -2", "none", "#d83a2a", 8) + circ(57, -98, 3, "#fff")
    b += path("M-28 -54 C-8 -70 24 -58 26 -44 C6 -36 -18 -40 -28 -54 Z", "#34324a") + line(-20, -44, 8, -40, "#f4f2ea", 6)
    return g(b, x, y, s, flip)

def grouse_grove():
    b = vgrad(0, 0, W, 560, "#b8d4dc", "#f4ecc0") + glow(1150, 220, 380, "#fff2b8", .8) + hill(500, "#a8b868", 61, 22)
    for i, (x, h) in enumerate(((330, 380), (520, 330), (880, 350), (1010, 400), (1230, 320))):
        b += g(birch(0, 0, h, 100 + i, 10 - i * 5), x, 570, 1, 1, op(.75))
    b += vgrad(0, 560, W, 340, "#8aa050", "#4a5a2a") + ell(900, 760, 620, 90, "#a0b45c")
    b += birch(90, 800, 760, 5, 30) + birch(240, 690, 640, 6, -20) + birch(1500, 820, 780, 7, -30) + birch(1340, 660, 560, 8, 15)
    b += tufts(63, 580, 890, 70, "#5a7030") + "".join(circ(x, y, 7, c) for x, y, c in ((300, 820, "#f4f2ea"), (420, 870, "#e8d44a"), (880, 860, "#f4f2ea"), (1180, 830, "#8a7ac8"), (1420, 880, "#e8d44a"), (200, 860, "#8a7ac8")))
    sh = shy(True)
    b += person(520, 840, 1.45, 1, coat="#5a6aa0", trousers="#e6dec8", hair="#e2c890", style="long", sit=True, seat="#7a5030",
                arm=[(50, 62), (84, 20)], arm2=[(10, 72), (48, 84)],
                extra=buttons(sh, 4) + path(f"M2 {sh-12} q14 8 10 26 q14 6 10 24 q-20 0 -24 -16 Z", "#f8f6ee") + raised(sh) + mouth(sh) + blush(sh)
                + path(f"M10 {sh-46} q8 7 16 0", SKIN, INK, 3)
                + g(cup(0, 0, 1.0), 92, sh + 18) + path(f"M42 {sh+86} l26 -8 l8 40 l-22 -8 Z", "#f8f6ee"))
    b += table(820, 690, 240) + samovar(852, 690, 1.0) + cup(755, 688, 1.0) + plate(915, 694, "#c8883c", .7)
    b += g(path("M855 500 q-24 -30 0 -54 q20 -22 0 -46", "none", "#ffffff", 10, op(.7)))
    b += grouse(1130, 790, 1.45, -1) + grouse(1300, 735, 1.0, -1)
    b += path("M1500 420 C1420 430 1330 410 1250 424", "none", "#d8d4c6", 16) + grouse(1340, 414, .9, -1)
    return b


# ---------- 13b
def chandelier(x, y):
    b = line(x, 0, x, y, GOLD, 6) + glow(x, y + 30, 300, "#ffd88a", .6) + path(f"M{x-150} {y+20} Q{x} {y+110} {x+150} {y+20}", "none", GOLD, 10) + circ(x, y + 66, 22, GOLD)
    for dx, dy in ((-150, 20), (-80, 55), (0, 40), (80, 55), (150, 20)):
        b += rect(x + dx - 5, y + dy - 34, 10, 36, "#f4efe2") + path(f"M{x+dx} {y+dy-62} c12 16 7 25 0 27 c-7 -2 -12 -11 0 -27 Z", "#ffd04a")
    return b

def ball():
    b = vgrad(0, 0, W, 660, "#4a2a3e", "#8a5458")
    for x in (90, 450, 1150, 1510):
        b += rect(x - 36, 60, 72, 600, "#d8c8a8") + rect(x - 52, 40, 104, 30, GOLD, 5) + "".join(line(x + d, 80, x + d, 640, "#b8a888", 5) for d in (-18, 0, 18))
    for x in (270, 1330):
        b += path(f"M{x-100} 560 L{x-100} 240 Q{x} 120 {x+100} 240 L{x+100} 560 Z", "#2a2448") + line(x, 180, x, 560, GOLD, 7) + line(x - 100, 330, x + 100, 330, GOLD, 7)
    b += vgrad(0, 660, W, 240, "#a8743c", "#4a2c1a") + "".join(line(800 + (x - 800) * .55, 660, x, 900, "#5a381c", 3) for x in range(-600, 2300, 140))
    b += chandelier(800, 90)
    # dancers
    for k, (x, c1, c2) in enumerate(((230, "#2e4a5a", "#c89ab0"), (500, "#4a3a5a", "#a8c0a0"), (1330, "#3a4a34", "#d8b878"))):
        d = man(-34, 0, coat=c1, hair=DARK, arm=[(44, 40), (70, 30)]) + woman(64, 0, flip=-1, dress=c2, hair=["#e2b45c", "#8a4a2a", "#3a2418"][k], arm=[(30, 30), (50, 10)])
        b += g(d, x, 700, .66, 1, op(.8))
    sh = -252
    lady = woman(0, 0, dress="#1e1a2e", hair="#d8d0c0", style="long", wide=1.25, collar="#8a7ab0", arm=[(34, 50), (80, 50)], arm2=[(-10, 60), (-6, 110)])
    face = blush(sh) + mouth(sh) + circ(17, sh - 42, 4.5, "#3a6ad0") + "".join(circ(x, y, r, "#d8d0c0") for x, y, r in ((-24, sh - 30, 13), (-30, sh - 8, 12), (-24, sh + 14, 11), (-4, sh - 66, 11), (16, sh - 62, 9)))
    mask = g(path("M-38 -8 C-24 -22 -6 -16 0 -8 C6 -16 24 -22 38 -8 C34 16 12 18 0 4 C-12 18 -34 16 -38 -8 Z", "#0e0a14", GOLD, 4) + ell(-18, -2, 9, 6, "#d8c8a8") + ell(18, -2, 9, 6, "#d8c8a8") + path("M36 -8 q22 20 8 54", "none", "#8a2c4a", 4), 94, sh + 48)
    b += g(lady + face + mask, 610, 865, 1.6)
    sh = shy()
    br = person(0, 0, 1, 1, coat="#2f5a48", trousers="#e6dec8", hair="#e2c890", style="long", arm=[(36, 54), (30, 18)], arm2=[(-40, 46), (-66, 76)],
                extra=epaul(sh, 40) + buttons(sh) + raised(sh) + circ(18, sh - 44, 5, INK) + mouth(sh, "o") + path(f"M-30 {sh+10} L26 {sh+116}", "none", "#4f6f9c", 15))
    b += f'<g transform="translate(1010 868) scale(-1.5 1.5) rotate(-5)">{br}</g>'
    return b


# ---------- 14b
def ugryum():
    b = vgrad(0, 0, W, 480, "#5c6470", "#b8b4a8") + cloud(300, 110, 1.6, "#8a8c90", .8) + cloud(1100, 80, 1.9, "#787c84", .85) + cloud(800, 200, 1.0, "#9a9a98", .7)
    b += hill(420, "#6a7258", 81, 16)
    b += g(izba(0, 0, .5, "#7a6450") + izba(190, 8, .42, "#8a7058") + izba(350, -6, .46, "#6a5848"), 1040, 450)
    b += rect(1505, 310, 34, 120, "#b8ac94") + path("M1496 314 L1522 250 L1548 314 Z", "#4a5a48")
    # far meadow, river, near bank
    b += path("M0 455 C500 430 1100 460 1600 440 L1600 560 L0 560 Z", "#7a8658")
    b += path("M0 520 C400 490 900 560 1600 510 L1600 900 L0 900 Z", "#3f6a88")
    r = R(83)
    for _ in range(46):
        x, y = r.uniform(420, 1560), r.uniform(560, 880)
        b += path(f"M{x:.0f} {y:.0f} q26 -14 52 0 t52 0", "none", r.choice(["#9ac4d8", "#7aa8c0", "#cfe4ea"]), 6, op(.8))
    b += path("M0 610 C220 590 470 640 620 700 C700 740 760 820 790 900 L0 900 Z", "#5a4630") + path("M0 610 C220 590 470 640 620 700", "none", "#8a8a54", 26)
    b += tufts(85, 680, 890, 22, "#6a6a3a", 560)
    sh = shy()
    for x, s in ((95, .72), (215, .8)):
        b += line(x + 34, 720 - 420 * s, x + 34, 720, "#4a3424", 9)
        b += person(x, 720, s, 1, coat="#4a4a58", trousers="#2a2830", moust="#3a2a1c", arm=[(34, 46), (34, 6)], extra=shako(sh) + raised(sh) + mouth(sh, "o"))
    ug = man(0, 0, coat="#565a62", trousers="#34343c", hair="#2a2a30", tall=1.08, wide=1.05, arm=[(10, 72), (14, 134)], arm2=[(-12, 72), (-14, 134)])
    sh = shy(tall=1.08)
    ex = buttons(sh, 7) + rect(-32, -156, 70, 16, INK, 3) + rect(-6, -158, 20, 20, "#a8a8b0") + rect(-20, sh - 12, 48, 18, "#3a3c44", 4)
    ex += path(f"M-24 {sh-62} C-24 {sh-92} 30 {sh-94} 32 {sh-66} Z", "#2a2a30") + line(4, sh - 56, 34, sh - 42, INK, 8) + circ(20, sh - 43, 3.5, "#e8e0d0") + circ(21, sh - 43, 2, INK)
    ex += path(f"M13 {sh-23} Q21 {sh-29} 29 {sh-22}", "none", "#5a2420", 4) + rect(-34, -36, 34, 34, INK, 4) + rect(8, -36, 34, 34, INK, 4)
    b += ell(455, 846, 120, 18, "#2a2016", op(.6)) + g(ug + ex, 430, 848, 1.75)
    return b


pics = [
    ("08b_alenka", alenka, "VIII", 11, True, "The old brigadier, hat in hand, pesters Alenka, who stands at her gate with her hands on her hips.", "The brigadier at Alenka's gate", "Бригадир у ворот Алёнки"),
    ("10_journey", journey, "X", 1, False, "The brigadier rides in a carriage across the bare common pasture while townsfolk beat basins to greet him.", "The brigadier's grand journey", "Великое путешествие бригадира"),
    ("11_tin_soldiers", tin_soldiers, "XI", 1, False, "Governor Borodavkin stoops in astonishment before a rank of life-sized tin soldiers.", "Borodavkin and the tin soldiers", "Бородавкин и оловянные солдатики"),
    ("11b_campaign", campaign, "XI", 31, True, "Borodavkin rides a white horse with drum, cannon and soldiers toward the huts and dung heaps.", "The campaign begins", "Поход начинается"),
    ("12_laws", laws, "XII", 1, False, "Benevolensky secretly writes laws by candlelight at night, with a pie beside him.", "Laws written by night", "Законы, писанные ночью"),
    ("12b_stuffed_head", stuffed_head, "XII", 85, True, "Pryshch sleeps on a sofa ringed by mousetraps while the marshal of nobility sniffs the air.", "The marshal smells truffles", "Предводитель чует трюфели"),
    ("13_grouse", grouse_grove, "XIII", 1, False, "The sentimental governor Grustilov sips tea in a birch grove and watches black grouse.", "Grustilov and the black grouse", "Грустилов и тетерева"),
    ("13b_mask", ball, "XIII", 67, True, "At a ball a lady in a dark domino takes off her mask before the startled Grustilov.", "The mask comes off", "Маска снята"),
    ("14b_ugryum", ugryum, "XIV", 53, True, "Grim Ugryum-Burcheyev stands rigid on the river bank and glares at the flowing river.", "Ugryum-Burcheyev and the river", "Угрюм-Бурчеев и река"),
]
os.makedirs("art", exist_ok=True)
meta = []
for name, fn, part, para, fig, alt, cap, ru in pics:
    artlib._ids[0] = 0
    assert len(alt) <= 170 and len(cap.split()) <= 6, name
    open(f"art/{name}.svg", "w").write(artlib.svg(fn()))
    meta.append({"name": name, "part": part, "para": para, "figure": fig, "alt": alt, "caption": cap, "caption_ru": ru})
json.dump(meta, open("art_meta_b.json", "w"), ensure_ascii=False, indent=1)
