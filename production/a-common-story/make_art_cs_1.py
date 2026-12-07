#!/usr/bin/env python3
"""A Common Story (Goncharov) -- group 1 illustrations, flat SVG."""
import random, math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "poor-folk"))
import make_art as _pf
from make_art2 import candle, paper, DWOOD
svg, sky, win = _pf.svg, _pf.sky, _pf.win
GOLD, MUST, PAPER, RED, LEAF = _pf.GOLD, _pf.MUST, _pf.PAPER, _pf.RED, _pf.LEAF
OUT = "art"; os.makedirs(OUT, exist_ok=True)
SKIN = "#d9b08a"


def R(s): return random.Random(s)
_gid = [0]
def glow(x, y, r=300, a=.2):
    _gid[0] += 1; i = f"gl{_gid[0]}"
    return (f'<defs><radialGradient id="{i}"><stop offset="0" stop-color="#ffd878" stop-opacity="{min(1, a*2.2):.2f}"/><stop offset="1" stop-color="#ffd878" stop-opacity="0"/></radialGradient></defs>'
            f'<circle cx="{x}" cy="{y}" r="{r}" fill="url(#{i})"/>')


def bust(x, y, s=1.0, col="#2a2230", kind="man", face=SKIN, flip=1, head="#f4ecd8", lean=0, arms=False):
    """upper body rising from y (table edge); legs hidden."""
    g = f'<g transform="translate({x} {y}) scale({s*flip} {s})">'
    w = 52 if kind != "stout" else 78
    g += f'<path d="M-{w} 8 L{w} 8 L{w-8} -70 Q{lean} -100 -{w-8} -70 Z" fill="{col}"/>'
    if arms: g += f'<path d="M-{w-6} -60 L-{w+10} 4 L-{w-30} 8 L-{w-26} -40Z M{w-6} -60 L{w+10} 40 L{w-30} 50 L{w-26} -40Z" fill="{col}"/>'
    g += circ(lean, -122, 24, face)
    if kind == "woman": g += f'<path d="M{lean-26} -122 Q{lean} -172 {lean+26} -122 Q{lean} -140 {lean-26} -122Z" fill="{head}"/>'
    elif kind == "priest": g += f'<path d="M{lean-22} -112 Q{lean} -70 {lean+22} -112 L{lean+10} -72 L{lean-10} -72Z" fill="#8a8a8a"/><path d="M{lean-26} -130 Q{lean} -168 {lean+26} -130 L{lean-26} -130Z" fill="#15121a"/><rect x="{lean-22}" y="-160" width="44" height="26" fill="#15121a"/>'
    else: g += f'<path d="M{lean-24} -126 Q{lean} -158 {lean+24} -126 Q{lean} -138 {lean-24} -126Z" fill="#2a2018"/>'
    return g + '</g>'

def rect(x, y, w, h, c, extra=""): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{c}" {extra}/>'
def poly(pts, c, extra=""): return f'<polygon points="{" ".join(f"{a},{b}" for a, b in pts)}" fill="{c}" {extra}/>'
def circ(x, y, r, c, extra=""): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" {extra}/>'


def man(x, y, s=1.0, col="#1e1a24", hat=False, face=SKIN, flip=1, arm=0, coat=130):
    g = f'<g transform="translate({x} {y}) scale({s*flip} {s})">'
    g += rect(-15, -62, 13, 62, "#15121a") + rect(2, -62, 13, 62, "#15121a")
    g += f'<path d="M-24 -{coat+20} Q0 -{coat+34} 24 -{coat+20} L30 -48 L-30 -48 Z" fill="{col}"/>'
    g += f'<path d="M-24 -{coat+18} L-34 -70 L-24 -68 Z M24 -{coat+18} L{34+arm} -{78-arm} L24 -68 Z" fill="{col}"/>'
    g += circ(0, -coat - 40, 17, face)
    g += f'<path d="M-17 -{coat+44} Q0 -{coat+62} 17 -{coat+44} Q8 -{coat+50} -17 -{coat+44}" fill="#2a2018"/>'
    if hat: g += rect(-16, -coat - 76, 32, 26, "#15121a") + rect(-24, -coat - 54, 48, 6, "#15121a")
    return g + '</g>'


def woman(x, y, s=1.0, col="#3a2a3a", head="#e8e0d0", face=SKIN, sk=62, flip=1, hand=False):
    g = f'<g transform="translate({x} {y}) scale({s*flip} {s})">'
    g += f'<path d="M-18 -112 Q0 -122 18 -112 L24 -92 Q{sk} -50 {sk+6} 0 L-{sk+6} 0 Q-{sk} -50 -24 -92 Z" fill="{col}"/>'
    g += f'<path d="M-20 -108 L-34 -64 L-24 -62 L-14 -92 Z M20 -108 L{36 if not hand else 20} {-66 if not hand else -140} L26 -62 Z" fill="{col}"/>'
    g += circ(0, -138, 16, face) + f'<path d="M-18 -140 Q0 -172 18 -140 Q0 -150 -18 -140Z" fill="{head}"/><path d="M-16 -138 L-20 -112 L-12 -122Z" fill="{head}"/>'
    return g + '</g>'


def sitter(x, y, s=1.0, col="#2a2230", head=None, face=SKIN, flip=1, w=30, h=96, lean=0):
    """seated: y = seat level; legs forward (toward +x before flip)."""
    g = f'<g transform="translate({x} {y}) scale({s*flip} {s})">'
    g += f'<path d="M-{w} 0 L{w} 0 L{w-4+lean} -{h} Q{lean} -{h+14} -{w-4+lean} -{h} Z" fill="{col}"/>'
    g += rect(-w, -4, w * 2 + 40, 20, col) + rect(w + 20, 10, 18, 70, "#15121a")
    g += circ(lean, -h - 34, 17, face)
    if head: g += f'<path d="M{lean-19} {-h-36} Q{lean} {-h-66} {lean+19} {-h-36} L{lean+14} {-h-24} L{lean-14} {-h-24}Z" fill="{head}"/>'
    else: g += f'<path d="M{lean-17} {-h-38} Q{lean} {-h-58} {lean+17} {-h-38} Q{lean} {-h-46} {lean-17} {-h-38}" fill="#2a2018"/>'
    g += f'<path d="M{w-14+lean} -{h-14} L{w+34} -34 L{w+30} -22 L{w-14} -{h-40} Z" fill="{col}"/>'
    return g + '</g>'


def horse(x, y, s=1.0, col="#3a2a24", flip=1, head_up=False):
    g = f'<g transform="translate({x} {y}) scale({s*flip} {s})" fill="{col}">'
    g += '<ellipse cx="0" cy="-90" rx="82" ry="38"/>'
    for lx in (-60, -38, 38, 60): g += rect(lx - 6, -70, 12, 70, col)
    ny = -140 if not head_up else -170
    g += poly([(50, -108), (84, -108), (104, ny - 20), (74, ny - 36)], col)
    g += poly([(86, ny - 30), (140, ny + 4 - (0 if not head_up else 10)), (136, ny + 22), (92, ny + 6)], col)
    g += poly([(88, ny - 30), (96, ny - 52), (106, ny - 28)], col)
    g += f'<path d="M-80 -100 q-40 20 -30 80 q16 -40 30 -60z"/><path d="M78 {ny-30} q-30 10 -20 50" stroke="#15121a" stroke-width="10" fill="none"/>'
    return g + '</g>'


def tree(x, y, h, c="#4a6a3c", c2="#5c7a48", trunk="#3a2a20"):
    s = rect(x - 9, y - h * .45, 18, h * .45, trunk)
    for dx, dy, r in ((0, -h * .75, h * .3), (-h * .2, -h * .6, h * .22), (h * .2, -h * .6, h * .22), (0, -h * .95, h * .2)):
        s += circ(x + dx, y + dy, r, c)
    return s + circ(x - h * .08, y - h * .8, h * .12, c2)


def birch(x, y, h, c="#e8e4d8", leaf="#6a8a48", r=None):
    s = rect(x - 6, y - h, 12, h, c)
    rr = r or R(int(x))
    for _ in range(int(h / 30)): s += rect(x - 6, y - rr.uniform(10, h), 12, 4, "#2a2622")
    for _ in range(5): s += circ(x + rr.uniform(-40, 40), y - h + rr.uniform(-30, 40), rr.uniform(26, 44), leaf, 'opacity=".9"')
    return s


def ground(y, c, c2=None):
    return rect(0, y, 1600, 900 - y, c) + (f'<path d="M0 {y} Q400 {y-14} 800 {y} T1600 {y-6} L1600 {y+30} L0 {y+30}Z" fill="{c2}"/>' if c2 else "")


def finish(b, d, calm=None):
    # calmer lower strip: soft darkening
    b += '<linearGradient id="cal" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".18"/></linearGradient><rect y="800" width="1600" height="100" fill="url(#cal)"/>'
    return svg(b, d)


# ---------------------------------------------------------------- 1 yard at dawn / midday
def yard():
    d, b = sky("#e8a8a0", "#f8e0c0")
    b += circ(1180, 560, 90, "#fbe8c0", 'opacity=".7"') + ground(640, "#7a7050", "#8a7c58")
    b += rect(0, 700, 1600, 200, "#8c7e5c")
    for x in (60, 1500): b += tree(x, 640, 400, "#4e6a44", "#62804e")
    # low house right
    b += rect(980, 420, 520, 230, "#c8a678") + poly([(950, 430), (1240, 320), (1530, 430)], "#6a4a3a") + rect(1090, 560, 80, 90, "#5a3a2c")
    for wx in (1010, 1190, 1330): b += win(wx, 470, 70, 90, True, True)
    b += glow(1240, 520, 300, .12)
    # shed left with cart
    b += rect(120, 420, 330, 230, "#6a4e3a") + poly([(90, 430), (285, 340), (480, 430)], "#4a3428") + rect(150, 480, 270, 170, "#2a1c16")
    b += f'<g fill="#3a2a20"><rect x="170" y="590" width="190" height="30"/><rect x="150" y="560" width="40" height="40"/><circle cx="200" cy="640" r="40"/><circle cx="330" cy="640" r="40"/></g><circle cx="200" cy="640" r="18" fill="#c8a678"/><circle cx="330" cy="640" r="18" fill="#c8a678"/>'
    # troika centre-left
    for i, (hx, hy) in enumerate(((620, 735), (780, 745), (940, 735))):
        b += horse(hx, hy, .8, ("#3a2a24", "#241a18", "#4a3428")[i], 1, i == 1)
    b += f'<path d="M700 580 Q780 500 860 580" stroke="{RED}" stroke-width="12" fill="none"/>' + circ(780, 598, 12, GOLD)
    b += f'<path d="M740 690 L520 700" stroke="#2a1c16" stroke-width="6"/><rect x="430" y="660" width="120" height="50" rx="6" fill="#4a3428"/>'
    # servants
    for x, y, s in ((470, 790, .75), (540, 800, .8), (1080, 800, .85), (1190, 790, .8)): b += man(x, y, s, "#3a2a30", flip=1)
    b += _pf.person(1300, 790, .9, "#2a2230", True) + _pf.person(1380, 800, .85, "#3a2a30", True)
    # dog + kennel
    b += rect(1420, 700, 90, 70, "#5a4030") + poly([(1410, 704), (1465, 660), (1520, 704)], "#3a2a20") + '<ellipse cx="1400" cy="770" rx="30" ry="16" fill="#1a1414"/>' + circ(1372, 756, 11, "#1a1414") + '<path d="M1405 764 Q1450 740 1470 718" stroke="#6a6a70" stroke-width="3" fill="none" stroke-dasharray="6 3"/>'
    return finish(b, d)


# ---------------------------------------------------------------- 2 Agrafena's room
def agrafena():
    d, b = sky("#8a6a4a", "#6a4a38")
    b += rect(0, 660, 1600, 240, "#4a3022") + rect(0, 0, 1600, 50, "#5a3c2c")
    b += rect(80, 180, 460, 500, "#efe6d2") + rect(80, 170, 460, 30, "#d4c8b0") + rect(190, 400, 230, 190, "#2a1c16", 'rx="100"') + rect(60, 660, 500, 30, "#a89878")
    b += "".join(rect(80 + i * 92, 200, 4, 460, "#d4c8b0") for i in range(1, 5))
    b += win(700, 130, 150, 210, True) + rect(690, 118, 170, 12, "#4a2e22") + glow(775, 250, 330, .2)
    b += poly([(700, 340), (850, 340), (1060, 640), (900, 640)], "#f4d27a", 'opacity=".14"')
    b += rect(1180, 200, 300, 460, "#6a4630") + rect(1200, 220, 120, 200, "#4a2e22") + rect(1340, 220, 120, 200, "#4a2e22") + rect(1200, 440, 260, 200, "#4a2e22") + circ(1316, 320, 6, GOLD) + circ(1344, 320, 6, GOLD)
    # figures behind table (drawn first)
    b += bust(450, 560, 1.6, "#6a3a30", "stout", SKIN, 1, "#b8403a")
    b += rect(405, 500, 90, 10, "#000", 'opacity="0"')
    b += bust(900, 590, 1.8, "#2a3a4a", "man", "#d9b08a", -1, lean=6)
    # table in front
    b += rect(260, 600, 760, 26, "#7a5238") + rect(290, 626, 22, 130, "#3a2420") + rect(960, 626, 22, 130, "#3a2420") + rect(260, 590, 760, 12, PAPER, 'opacity=".95"')
    b += f'<g><rect x="760" y="510" width="90" height="80" rx="30" fill="#d8a448"/><rect x="742" y="585" width="126" height="14" fill="#a8782e"/><rect x="795" y="480" width="20" height="30" fill="#a8782e"/><circle cx="805" cy="470" r="16" fill="#d8a448"/><rect x="850" y="540" width="30" height="8" fill="#a8782e"/></g>'
    b += circ(580, 576, 20, PAPER) + circ(630, 578, 18, PAPER) + rect(660, 562, 70, 22, "#c8a070", 'rx="8"') + rect(680, 552, 40, 10, "#d88a8a")
    b += "".join(rect(x, 560, 30, 5, "#4a3a30", f'transform="rotate({a} {x} 560)"') for x, a in ((900, -20), (915, 15), (932, -6)))
    return finish(b, d)


# ---------------------------------------------------------------- 3 packing room
def packing():
    d, b = sky("#e0d4b8", "#cdbf9c")
    b += rect(0, 640, 1600, 260, "#8a6a48") + rect(0, 640, 1600, 10, "#6a4a30")
    # balcony door open, background
    b += rect(560, 130, 280, 520, "#a8c8dc") + poly([(560, 400), (840, 330), (840, 640), (560, 640)], "#a8bf90") + rect(690, 130, 150, 520, "#a8c8dc") + rect(560, 130, 280, 520, "none", 'stroke="#f1e6cc" stroke-width="22"')
    b += poly([(560, 130), (470, 170), (470, 660), (560, 650)], "#f1e6cc") + circ(760, 250, 40, "#fff4d0", 'opacity=".8"') + tree(720, 560, 200, "#6a8a58", "#7a9a68")
    b += f'<path d="M560 130 L560 650 M840 130 L840 650" stroke="#c8b898" stroke-width="10"/>'
    # wallpaper stripes
    b += "".join(rect(x, 0, 4, 640, "#bfae88", 'opacity=".5"') for x in range(0, 460, 60)) + "".join(rect(x, 0, 4, 640, "#bfae88", 'opacity=".5"') for x in range(880, 1600, 60))
    # bed left with trunk
    b += rect(60, 520, 340, 130, "#7a4a3a") + rect(60, 470, 340, 60, "#f1e6cc") + rect(40, 400, 30, 250, "#5a3a2c") + rect(380, 440, 30, 210, "#5a3a2c") + rect(90, 478, 120, 36, "#e8dcc0")
    b += rect(150, 560, 230, 80, "#9a4a3a") + rect(160, 548, 210, 20, "#f4ecd8") + rect(160, 525, 210, 20, "#e8dcc0") + rect(160, 505, 210, 20, "#f4ecd8")
    # open trunk with linen on sofa (right)
    b += rect(1010, 540, 380, 110, "#6a4a30") + rect(1010, 640, 380, 20, "#4a2e22") + poly([(1000, 540), (1020, 420), (1380, 420), (1400, 540)], "#7a5438") + rect(1030, 500, 340, 40, "#f1e6cc") + rect(1030, 470, 340, 30, "#e8dcc0") + rect(1100, 450, 200, 20, "#f4ecd8")
    b += rect(1010, 510, 6, 130, GOLD) + rect(1384, 510, 6, 130, GOLD)
    # mother and son
    b += woman(740, 820, 1.55, "#4a3a4a", "#f4ecd8", sk=46)
    b += man(880, 820, 1.55, "#c8b8d0", False, "#e8c8a0", 1, 0, 128)
    b += f'<path d="M790 640 L862 600" stroke="#4a3a4a" stroke-width="16" stroke-linecap="round"/>'
    b += rect(700, 828, 260, 6, "#6a4a30", 'opacity=".4"')
    return finish(b, d)


# ---------------------------------------------------------------- 4 balcony over the lake
def balcony():
    d, b = sky("#8cc0e0", "#f8ecc8")
    b += circ(1250, 150, 60, "#fff6d0", 'opacity=".85"')
    # forest + terraced fields
    b += f'<path d="M0 330 Q400 270 800 300 T1600 280 L1600 400 L0 400Z" fill="#2e4a38"/>'
    for i, (c, y) in enumerate((("#c8b060", 360), ("#a89a48", 410), ("#d4b868", 460), ("#8a9a48", 510))):
        b += f'<path d="M0 {y} Q500 {y-40} 1000 {y-10} T1600 {y-30} L1600 {y+80} L0 {y+80}Z" fill="{c}"/>'
    b += '<path d="M1100 340 Q1000 380 1180 410 Q1380 440 1060 470 Q860 495 1000 520 Q1100 540 960 560" stroke="#7a5a3a" stroke-width="10" fill="none"/>'
    # lake
    b += f'<path d="M0 560 Q500 530 1000 560 T1600 545 L1600 700 L0 700Z" fill="#26467a"/><path d="M0 560 Q500 530 800 560 L700 700 L0 700Z" fill="#e8c460" opacity=".75"/>'
    b += "".join(f'<path d="M{x} {y} q30 -6 60 0" stroke="#f8e8a0" stroke-width="3" fill="none"/>' for x, y in ((80, 600), (220, 640), (420, 590), (140, 680)))
    b += "".join(circ(x, y, 9, "#f0d040") for x, y in ((1000, 640), (1120, 670), (1240, 620), (1380, 660)))
    # garden in front
    b += f'<path d="M0 620 Q300 580 700 640 T1600 640 L1600 760 L0 760Z" fill="#4e6e3c"/>'
    b += tree(160, 700, 380, "#4a6a3c", "#62804e") + tree(1440, 690, 340, "#4e6e40", "#6a8a52")
    b += "".join(circ(x, y, 22, c) for x, y, c in ((420, 680, "#a888b8"), (460, 690, "#b898c8"), (1100, 690, "#a888b8"), (1180, 700, "#d86a7a"), (1230, 690, "#e888a0")))
    b += birch(1300, 700, 300, leaf="#7a9a50")
    # thundercloud
    b += f'<path d="M0 0 L520 0 Q540 90 440 120 Q320 80 230 130 Q120 90 0 150Z" fill="#2a2e44"/><path d="M0 150 Q120 90 230 130 Q320 80 440 120 Q540 90 520 0" stroke="#c88a50" stroke-width="8" fill="none"/>'
    # balcony: floor, railing, figures
    b += rect(0, 740, 1600, 160, "#7a5a3c") + rect(0, 730, 1600, 14, "#4a3224")
    b += rect(0, 650, 1600, 14, "#f1e6cc") + "".join(rect(x, 664, 12, 76, "#f1e6cc") for x in range(10, 1600, 80)) + rect(0, 738, 1600, 8, "#d8ccb0")
    b += man(1100, 850, 1.5, "#1e1a24", True, "#d9b08a") + woman(1220, 850, 1.45, "#3a2a3a", "#e8e0d0", sk=50)
    return finish(b, d)


# ---------------------------------------------------------------- 5 porch
def porch():
    d, b = sky("#a8c8e0", "#e8dcc0")
    b += ground(660, "#7a8a50", "#8a9a5a") + rect(0, 740, 1600, 160, "#9a8a60")
    for x, h in ((80, 380), (230, 330)): b += birch(x, 690, h)
    # village houses behind
    for x, w in ((330, 160), (520, 200)): b += rect(x, 520, w, 150, "#a8825a") + poly([(x - 14, 524), (x + w / 2, 440), (x + w + 14, 524)], "#6a4a38") + win(x + 30, 570, 36, 46, True)
    # fence + gig + bridge
    b += "".join(rect(x, 650, 8, 90, "#6a4a30") for x in range(260, 760, 36)) + rect(260, 670, 500, 8, "#6a4a30") + rect(260, 710, 500, 8, "#6a4a30")
    b += f'<g><rect x="400" y="700" width="130" height="30" fill="#3a2a20"/><circle cx="420" cy="750" r="34" fill="none" stroke="#3a2a20" stroke-width="10"/><circle cx="520" cy="750" r="34" fill="none" stroke="#3a2a20" stroke-width="10"/><path d="M530 710 L640 690" stroke="#3a2a20" stroke-width="8"/></g>' + horse(680, 770, .55, "#4a3428", -1).replace("translate(680 770)", "translate(700 770)")
    b += rect(0, 790, 300, 60, "#6a8aa8") + f'<path d="M0 800 Q80 730 200 800 L200 820 L0 820Z" fill="#5a3a2c"/><rect x="0" y="816" width="200" height="8" fill="#3a2420"/>'
    # house right
    b += rect(920, 330, 640, 340, "#d8b878") + poly([(890, 340), (1240, 190), (1590, 340)], "#7a5240") + rect(1060, 430, 140, 120, "#4a3428")
    b += win(960, 400, 80, 110, True, True) + win(1420, 400, 80, 110, True, True) + rect(1180, 450, 8, 8, GOLD)
    b += rect(1050, 560, 260, 20, "#8a6a48") + rect(1030, 580, 300, 14, "#6a4a30") + rect(1000, 594, 360, 14, "#6a4a30") + "".join(rect(x, 510, 10, 70, "#a8825a") for x in (1060, 1160, 1300)) + rect(1040, 490, 280, 22, "#a8825a")
    b += rect(1080, 450, 230, 130, "#2a1c16", 'opacity=".9"')
    # doorway crowd + travelling men
    b += "".join(circ(x, 480, 16, SKIN) + rect(x - 18, 496, 36, 84, c) for x, c in ((1110, "#4a3a4a"), (1160, "#6a3a30"), (1210, "#2a3a4a"), (1260, "#5a4a3a")))
    b += woman(1040, 730, 1.0, "#5a3a4a", "#f4ecd8", sk=50) + man(1090, 730, 1.0, "#6a5a40", False) + woman(1360, 740, 1.0, "#2a2a3a", "#f4ecd8", sk=44)
    b += man(1230, 745, 1.05, "#2a3a60", False, "#e8d0b0")
    b += man(480, 830, 1.0, "#1a1a1a", True) + rect(470, 690, 12, 0, "#000")  # priest on path
    return finish(b, d)


# ---------------------------------------------------------------- 6 breakfast
def breakfast():
    d, b = sky("#cfc8b4", "#b8b098")
    b += rect(0, 650, 1600, 250, "#6a4a32") + rect(0, 0, 1600, 40, "#a89878")
    b += win(560, 90, 300, 330, True).replace(GOLD, "#f4f0e0") + f'<path d="M550 80 L700 80 Q640 220 600 410 L550 410Z M870 80 L720 80 Q780 220 820 410 L870 410Z" fill="#fffaf0" opacity=".95"/>'
    b += rect(1150, 160, 90, 120, "#8a6a30") + rect(1160, 170, 70, 100, "#c8a448") + circ(1195, 200, 18, "#8a4a30") + '<path d="M1195 290 v16" stroke="#3a2a20" stroke-width="3"/>' + circ(1195, 318, 10, "#e0463a") + glow(1195, 318, 110, .3)
    b += rect(60, 170, 280, 400, "#6a4630") + rect(80, 190, 110, 180, "#4a2e22") + rect(210, 190, 110, 180, "#4a2e22")
    b += bust(420, 650, 1.35, "#4a5a70", "man", "#e8d0b0") + bust(640, 665, 1.1, "#d88a8a", "woman", SKIN, 1, "#e8d0a0")
    b += bust(850, 640, 1.4, "#15121a", "priest") + bust(1080, 640, 1.5, "#6a6a50", "stout", SKIN, -1) + bust(1260, 650, 1.35, "#3a2a3a", "woman", SKIN, -1, "#f4ecd8")
    b += rect(1190, 500, 36, 24, PAPER, 'transform="rotate(-20 1200 510)"') + circ(1172, 498, 5, "#7aa8d8", 'opacity=".8"')
    b += rect(300, 580, 1000, 26, "#f4ecd8") + rect(300, 606, 1000, 40, "#e0d6c0") + rect(340, 646, 24, 200, "#3a2420") + rect(1236, 646, 24, 200, "#3a2420")
    for x, c in ((400, "#d8a458"), (540, "#c8784a"), (700, "#b87a4a")): b += f'<ellipse cx="{x}" cy="568" rx="62" ry="16" fill="{c}"/><path d="M{x-62} 568 Q{x} 510 {x+62} 568Z" fill="{c}"/>'
    b += "".join(rect(x, 520, 22, 60, c) + rect(x + 6, 506, 10, 16, c) for x, c in ((790, "#a83a3a"), (830, "#d8a030"), (1000, "#4a7a4a")))
    b += "".join(circ(x, 566, 14, "#e8d8c0") for x in (900, 930, 960)) + '<ellipse cx="1120" cy="572" rx="46" ry="12" fill="#5a4a3a"/>' + "".join(circ(x, 562, 9, "#8a6a4a") for x in (1100, 1120, 1140))
    return finish(b, d)


# ---------------------------------------------------------------- 7 grove road
def grove():
    d, b = sky("#a8c8e4", "#f0e8cc")
    b += circ(1000, 140, 55, "#fff6d8", 'opacity=".9"') + ground(520, "#7a9a5a")
    b += f'<path d="M1500 900 L0 900 L0 760 Q600 690 1000 560 Q1150 520 1260 520 L1300 520 Q1180 580 1160 640 Q1100 780 1600 840Z" fill="#c8a870"/>'
    b += f'<path d="M0 760 Q600 690 1000 560 Q1150 520 1260 520" stroke="#b09058" stroke-width="6" fill="none"/>'
    b += f'<path d="M1260 520 Q1450 520 1600 560 L1600 900 L1100 900 Q1300 780 1160 640Z" fill="#6a8a48"/>'
    # forest at end of road
    b += rect(980, 380, 340, 170, "#2e4a38") + "".join(circ(x, 400, 60, "#34523e") for x in range(1000, 1320, 70))
    r = R(7)
    for x, h in ((30, 560), (150, 500), (270, 520), (90, 440), (1500, 520), (1420, 470)): b += birch(x, 700 if x < 400 else 640, h, leaf="#6a8a48", r=r)
    # dust cloud and troika moving right
    b += '<ellipse cx="1110" cy="640" rx="140" ry="40" fill="#e8d8b8" opacity=".6"/>'
    for i, hx in enumerate((1010, 1140)): b += horse(hx, 700, .65, ("#4a3428", "#2a1c18")[i], 1)
    b += rect(800, 630, 140, 36, "#5a3a2c") + circ(830, 690, 24, "#2a1c16") + circ(920, 690, 24, "#2a1c16") + man(880, 640, .55, "#2a3a60", False) + man(830, 640, .5, "#3a2a20") + '<path d="M940 640 L1040 640" stroke="#2a1c16" stroke-width="5"/>'
    # crowd standing, left-centre
    for i, (x, y, s, c) in enumerate(((330, 780, 1.2, "#6a3a30"), (410, 800, 1.15, "#3a2a3a"), (490, 780, 1.1, "#2a3a4a"), (560, 800, 1.2, "#5a4a3a"), (640, 780, 1.1, "#4a3a4a"))):
        b += (woman(x, y, s, c, "#d8c8b0", sk=40) if i % 2 == 0 else man(x, y, s, c))
    b += woman(700, 800, 1.2, "#5a3a4a", "#f4ecd8", sk=44, hand=True)  # mother waving
    b += woman(1330, 850, 1.3, "#3a3030", "#b8403a", sk=60)  # lone stout woman
    b += woman(740, 780, 1.0, "#5a4a5a", PAPER, sk=40) + rect(716, 640, 40, 30, PAPER, 'transform="rotate(-10 736 650)"')
    return finish(b, d)


# ---------------------------------------------------------------- 8 evening parlour
def parlor():
    d, b = sky("#2a3050", "#3c3a58")
    b += rect(0, 0, 1600, 900, "#5a3e3a") + rect(0, 650, 1600, 250, "#2e2018") + rect(0, 640, 1600, 14, "#4a3224")
    b += "".join(rect(x, 0, 6, 640, "#6a4a42", 'opacity=".6"') for x in range(0, 1600, 70))
    b += rect(1080, 120, 280, 360, "#2a3560") + '<path d="M1080 120 H1360 M1220 120 V480 M1080 300 H1360" stroke="#2a1d1a" stroke-width="8"/>' + rect(1080, 120, 280, 360, "none", 'stroke="#2a1d1a" stroke-width="10"') + f'<path d="M1060 110 L1150 110 Q1100 300 1090 490 L1060 490Z M1380 110 L1290 110 Q1340 300 1350 490 L1380 490Z" fill="#8a3a38"/>'
    b += rect(80, 130, 110, 150, "#6a4a1e") + rect(92, 142, 86, 126, "#c8a448") + circ(135, 180, 22, "#8a4a30") + '<path d="M135 285 v18" stroke="#c8a448" stroke-width="3"/>' + circ(135, 318, 11, "#ff6a3a") + glow(135, 318, 170, .4)
    b += glow(600, 470, 520, .3)
    # chairs: backs behind table
    b += rect(740, 480, 16, 170, "#3a2420") + rect(740, 480, 110, 14, "#3a2420") + rect(834, 480, 16, 170, "#3a2420")
    b += bust(480, 604, 1.55, "#1e1a24", "woman", "#d0a888", 1, "#e8e0d0", lean=-6) + bust(1060, 606, 1.6, "#4a4a38", "stout", "#d0a888", -1)
    b += rect(260, 600, 920, 24, "#7a5238") + rect(290, 624, 22, 130, "#3a2420") + rect(1130, 624, 22, 130, "#3a2420") + rect(260, 590, 920, 12, "#c8a888", 'opacity=".8"')
    b += candle(640, 590, 80) + glow(640, 520, 260, .4) + "".join(rect(540 + i * 12, 574 - i * 3, 40, 28, PAPER, f'transform="rotate({i*11-14} {560+i*12} 586)"') for i in range(4))
    b += f'<g><rect x="880" y="498" width="80" height="70" rx="26" fill="#c89440"/><rect x="864" y="564" width="112" height="14" fill="#a8782e"/><circle cx="920" cy="482" r="14" fill="#c89440"/></g>' + circ(780, 586, 14, "#e8d8c0") + circ(1000, 586, 14, "#e8d8c0")
    return finish(b, d)


# ---------------------------------------------------------------- 9 uncle's study (Petersburg)
def study():
    d, b = sky("#c8d0d8", "#a8b0bc")
    b += rect(0, 0, 1600, 900, "#7a6a58") + rect(0, 660, 1600, 240, "#4a3224") + rect(0, 650, 1600, 14, "#3a2420") + rect(0, 440, 1600, 14, "#9a8a70")
    b += rect(80, 60, 260, 520, "#dfe6ec") + '<path d="M210 60 V580 M80 280 H340" stroke="#4a3a2c" stroke-width="10"/>' + rect(80, 60, 260, 520, "none", 'stroke="#4a3a2c" stroke-width="12"') + poly([(80, 580), (340, 580), (560, 720), (200, 720)], "#e8eef2", 'opacity=".22"')
    b += f'<path d="M60 50 L150 50 Q110 250 100 600 L60 600Z" fill="#5a6a7a"/>'
    b += rect(1100, 90, 440, 560, "#4a2e22") + "".join(rect(1115, y, 410, 8, "#6a4630") for y in (250, 400, 560))
    r = R(3)
    for y in (240, 390, 550):
        x = 1120
        while x < 1500:
            w = r.randint(24, 40); h = r.randint(70, 130)
            b += rect(x, y - h, w, h, r.choice(["#8a3a30", "#3a4a6a", "#5a6a40", "#a8884a", "#6a4a60"])); x += w + 3
    b += rect(1320, 120, 90, 120, "#e8e0cc") + circ(1365, 168, 28, PAPER, 'stroke="#2a1c16" stroke-width="4"') + '<path d="M1365 168 V148 M1365 168 L1382 176" stroke="#2a1c16" stroke-width="3"/>'
    b += "".join(circ(x, 360, 22, "#e8e0d0") + rect(x - 16, 370, 32, 20, "#d0c8b8") for x in (1160, 1260))
    b += rect(560, 120, 230, 160, "#a8884a") + rect(574, 134, 202, 132, "#5a4a30") + circ(640, 190, 30, "#c8a060") + rect(600, 210, 120, 50, "#3a2a20")
    b += bust(830, 600, 1.55, "#3a4a60", "man", "#d9b08a", 1, lean=-14)
    b += rect(520, 590, 640, 26, "#5a3a2c") + rect(540, 616, 600, 120, "#4a2e22") + rect(540, 616, 20, 130, "#3a2420") + rect(1120, 616, 20, 130, "#3a2420")
    b += "".join(paper(590 + i * 85, 590, 130, 10, i * 6 - 10) for i in range(5)) + rect(1040, 546, 24, 44, "#2a2a30") + '<path d="M1052 546 L1076 506" stroke="#e8e0cc" stroke-width="4"/>'
    b += man(330, 800, 1.7, "#2a3a60", False, "#e8c8a0", 1, -14, 128)
    return finish(b, d)


# ---------------------------------------------------------------- 10 Alexander's room
def room_small():
    d, b = sky("#8a8478", "#6a6458")
    b += rect(0, 0, 1600, 900, "#8a8070") + rect(0, 660, 1600, 240, "#4a3828") + rect(0, 650, 1600, 12, "#3a2a1c")
    # narrow window onto brick wall and chimneys
    b += rect(1000, 90, 170, 400, "#b0aca0") + "".join(rect(1000, y, 170, 6, "#6a4034") for y in range(110, 480, 20)) + "".join(rect(x, 100, 5, 380, "#6a4034") for x in (1040, 1090, 1130)) + rect(1010, 90, 60, 40, "#4a3a34") + rect(1100, 90, 50, 60, "#4a3a34") + rect(1000, 90, 170, 400, "none", 'stroke="#3a2a1c" stroke-width="12"') + '<path d="M1085 90 V490" stroke="#3a2a1c" stroke-width="8"/>'
    b += rect(1020, 480, 130, 14, "#8a7a68")
    # bed left
    b += rect(60, 560, 560, 80, "#6a4a38") + rect(70, 500, 540, 70, "#a8a090") + rect(70, 480, 120, 40, "#d8d0c0") + rect(50, 460, 24, 200, "#4a3020") + rect(600, 520, 24, 140, "#4a3020")
    # chest of drawers right with papers
    b += rect(1240, 440, 280, 210, "#6a4630") + "".join(rect(1255, y, 250, 4, "#3a2420") for y in (500, 560, 610)) + "".join(circ(1380, y, 6, GOLD) for y in (470, 530, 585)) + "".join(paper(1290 + i * 70, 436, 110, 10, i * 9 - 8) for i in range(3))
    # candle on stool near bed
    b += rect(700, 560, 90, 14, "#5a3a2c") + rect(720, 574, 14, 86, "#3a2420") + rect(756, 574, 14, 86, "#3a2420") + candle(745, 560, 56) + glow(745, 480, 360, .26)
    # young man sitting on bed with letter; old servant
    b += sitter(320, 560, 1.3, "#3a5a98", None, "#e8c8a0", 1, 32, 104, 8) + rect(420, 460, 60, 40, PAPER, 'transform="rotate(-8 450 480)"')
    b += man(960, 800, 1.35, "#5a4a3a", False, "#d0a888", -1, 0, 120) + rect(1010, 650, 70, 10, "#4a3a2c")
    b += '<path d="M1030 690 L1090 720" stroke="#c8b898" stroke-width="10"/>'
    return finish(b, d)


# ---------------------------------------------------------------- 11 Petersburg street
def street():
    d, b = sky("#8a8e9a", "#c0b8b0")
    for i, (x0, w, c) in enumerate(((0, 300, "#a89888"), (300, 280, "#9a9aa0"), (580, 300, "#b0a490"), (880, 280, "#98908a"), (1160, 440, "#a8a0a0"))):
        b += rect(x0, 130, w, 640, c) + rect(x0, 130, w, 14, "#6a6460") + rect(x0, 756, w, 14, "#6a6460")
        cols = int(w // 70)
        for rw in range(4):
            for cj in range(cols):
                b += rect(x0 + 24 + cj * (w - 40) / cols, 180 + rw * 130, 36, 76, "#4a4a5a") + rect(x0 + 22 + cj * (w - 40) / cols, 172 + rw * 130, 40, 8, "#7a7470")
    b += rect(1240, 600, 160, 170, "#3a2a26") + rect(1260, 620, 120, 150, GOLD, 'opacity=".95"') + glow(1320, 680, 330, .4)
    b += rect(0, 770, 1600, 130, "#4a4850") + "".join(rect(x, 770, 3, 130, "#3a3840") for x in range(0, 1600, 60)) + rect(0, 764, 1600, 10, "#6a6a70")
    # carriage with coachman, horse faces the lit entrance
    b += f'<g><path d="M700 640 Q700 570 760 566 L880 566 Q940 570 944 640 L944 720 L700 720Z" fill="#2a4a8a"/><rect x="722" y="590" width="80" height="60" rx="8" fill="{GOLD}"/><rect x="822" y="590" width="80" height="60" rx="8" fill="{GOLD}"/><rect x="690" y="716" width="270" height="14" fill="#15121a"/><rect x="960" y="676" width="90" height="8" fill="#15121a"/><rect x="940" y="610" width="70" height="14" fill="#15121a"/>'
    b += f'<circle cx="760" cy="740" r="44" fill="none" stroke="#15121a" stroke-width="10"/><circle cx="890" cy="740" r="44" fill="none" stroke="#15121a" stroke-width="10"/><circle cx="760" cy="740" r="10" fill="#c8a448"/><circle cx="890" cy="740" r="10" fill="#c8a448"/></g>'
    b += man(980, 612, .85, "#15121a", True, "#d0a888")
    b += horse(1090, 790, .75, "#15121a", 1)
    b += _pf.lamp(560, 560, 220) + _pf.lamp(1480, 560, 220) + glow(560, 550, 160, .3)
    for x, y, s in ((120, 800, 1.1), (240, 810, 1.0), (620, 805, 1.05), (1450, 810, 1.1)): b += man(x, y, s, "#1a1a22", x % 240 == 120, "#1a1a22")
    b += man(420, 830, 1.5, "#3a62b8", False, "#e8c8a0", 1, 0, 128)
    return finish(b, d)


FILES = {"grachi_yard_dawn": yard, "agrafena_room": agrafena, "packing_room": packing, "grachi_lake_balcony": balcony,
         "grachi_porch": porch, "breakfast_table": breakfast, "grove_road": grove, "evening_parlor": parlor,
         "uncle_study": study, "alexander_room": room_small, "petersburg_street": street}
if __name__ == "__main__":
    for n, fn in FILES.items():
        open(f"{OUT}/{n}.svg", "w", encoding="utf-8").write(fn()); print("wrote", n)
