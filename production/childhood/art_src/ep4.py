#!/usr/bin/env python3
"""Tolstoy, "Childhood", episode 4 (chapters 23-28): after the ball, the letter, Petrovskoe, the funeral, Natalya Savishna's last years.
Flat storybook scenes; first warm (ballroom candle gold), then grave and quiet (grey, candle, dusk). Run from the book folder: python3 art_src/ep4.py"""
import random, math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "poor-folk"))
import make_art as _pf
svg, sky = _pf.svg, _pf.sky
OUT = "art"; os.makedirs(OUT, exist_ok=True)
GOLD, PAPER = _pf.GOLD, _pf.PAPER
SKIN, INK = "#efcfaa", "#2a1d1a"
FLAME = "#ffd77a"


def R(s): return random.Random(s)


def rect(x, y, w, h, c, extra=""): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{c}" {extra}/>'
def circ(x, y, r, c, op=1): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" opacity="{op}"/>'
def halo(x, y, r=300, a=.22, c=FLAME): return circ(x, y, r, c, a * .55) + circ(x, y, r * .5, c, a)
def flame(x, y, s=1): return f'<path d="M{x} {y-34*s} q{-12*s} {20*s} 0 {30*s} q{12*s} {-10*s} 0 {-30*s}" fill="{FLAME}"/>'


def cand(x, y, h=70, s=1):
    return rect(x - 8 * s, y - h, 16 * s, h, PAPER) + flame(x, y - h, s)


def holder(x, y, h=150, n=1, col="#c9c6c0"):
    """tall silver candlestick with a lit candle, y = foot"""
    return (rect(x - 4, y - h, 8, h, col) + f'<path d="M{x-26} {y} L{x-8} {y-30} H{x+8} L{x+26} {y} Z" fill="{col}"/>' + rect(x - 14, y - h - 6, 28, 8, col)
            + rect(x - 7, y - h - 46, 14, 42, PAPER) + flame(x, y - h - 46, 1.1))


def wall(c1, c2, fy, floor, base="#00000022", wains=None):
    d, b = sky(c1, c2)
    b += rect(0, fy, 1600, 900 - fy, floor) + rect(0, fy - 14, 1600, 16, base)
    if wains: b += rect(0, fy - 150, 1600, 150, wains, 'opacity=".55"') + rect(0, fy - 154, 1600, 8, "#00000030")
    return d, b


def pane(x, y, w, h, glass, frame="#3a2a22", curtain=None, cross=True):
    s = rect(x, y, w, h, glass) + rect(x, y, w, h, "none", f'stroke="{frame}" stroke-width="8"')
    if cross: s += f'<line x1="{x+w/2}" y1="{y}" x2="{x+w/2}" y2="{y+h}" stroke="{frame}" stroke-width="6"/><line x1="{x}" y1="{y+h*.4}" x2="{x+w}" y2="{y+h*.4}" stroke="{frame}" stroke-width="6"/>'
    if curtain: s += f'<path d="M{x-12} {y-6} h{w*.3} q-{w*.1} {h*.5} -{w*.06} {h*.95} h-{w*.24}Z M{x+w+12} {y-6} h-{w*.3} q{w*.1} {h*.5} {w*.06} {h*.95} h{w*.24}Z" fill="{curtain}"/>'
    return s


def human(x, y, s=1.0, kind="man", col="#6a4a34", hair="#6b4a2f", skin=SKIN, cap=None, arms=None, trou="#3a3030", turn=0):
    """standing flat figure; (x, y) = ground under feet. kinds: man (tailcoat), boy (short jacket), lady (long dress), nurse (scarf, apron), girl, old (old woman, cap)"""
    g = f'<g transform="translate({x} {y}) scale({s*(-1 if turn else 1)} {s})">'
    if kind in ("man", "boy"):
        H = 168 if kind == "man" else 118
        g += rect(-17, -H * .5, 14, H * .5, trou) + rect(3, -H * .5, 14, H * .5, trou) + rect(-19, -6, 17, 7, "#14100e") + rect(2, -6, 17, 7, "#14100e")
        if kind == "man": g += f'<path d="M-26 {-H*.5+20} L-22 {-H*.82} Q0 {-H*.9} 22 {-H*.82} L27 {-H*.5+20} L18 {-H*.3} L0 {-H*.46} L-18 {-H*.3} Z" fill="{col}"/>'
        else: g += f'<path d="M-24 {-H*.46} L-20 {-H*.8} Q0 {-H*.88} 20 {-H*.8} L24 {-H*.46} Z" fill="{col}"/>'
        g += rect(-5, -H * .86, 10, 8, skin) + circ(0, -H * .96, 17 if kind == "man" else 16, skin)
        g += f'<path d="M-18 {-H*.96} Q-18 {-H*1.1} 0 {-H*1.1} Q18 {-H*1.1} 18 {-H*.96} Q8 {-H*1.02} -2 {-H*1.0} Q-10 {-H*1.0} -18 {-H*.96}Z" fill="{hair}"/>'
        if kind == "boy": g += f'<path d="M-6 {-H*1.1} l-3 -9 l8 6 l4 -10 l3 11" stroke="{hair}" stroke-width="5" fill="none"/>'
        sh = -H * .8
    else:
        H = 160 if kind != "girl" else 120
        g += f'<path d="M-22 {-H*.58} L-16 {-H*.82} Q0 {-H*.9} 16 {-H*.82} L22 {-H*.58} Q40 {-H*.2} 46 0 H-46 Q-40 {-H*.2} -22 {-H*.58}Z" fill="{col}"/>'
        if kind == "nurse": g += f'<path d="M-24 {-H*.5} H24 L34 -8 H-34Z" fill="#e6dcc8" opacity=".9"/>'
        g += rect(-5, -H * .86, 10, 8, skin) + circ(0, -H * .96, 16, skin)
        if kind in ("nurse", "old"):
            sc = "#b4a898" if kind == "nurse" else "#efe8d8"
            g += f'<path d="M-20 {-H*.92} Q-20 {-H*1.12} 0 {-H*1.12} Q20 {-H*1.12} 20 {-H*.92} Q12 {-H*.84} 0 {-H*.88} Q-12 {-H*.84} -20 {-H*.92}Z" fill="{sc}"/>'
        else:
            g += f'<path d="M-17 {-H*.96} Q-18 {-H*1.12} 0 {-H*1.12} Q18 {-H*1.12} 17 {-H*.96} Q8 {-H*1.04} 0 {-H*1.03} Q-8 {-H*1.04} -17 {-H*.96}Z" fill="{hair}"/>' + circ(0, -H * 1.1, 8, hair)
        sh = -H * .8
    if cap == "red": g += f'<path d="M-17 {-H*1.0} Q0 {-H*1.2} 17 {-H*1.0} Z" fill="#b8402e"/>' + rect(-18, -H * 1.0 - 3, 36, 6, "#8a2e22")
    if cap == "hat": g += rect(-16, -H * 1.14, 32, 20, "#1a1512") + rect(-22, -H * 1.0, 44, 5, "#1a1512")
    ac = col if kind not in ("boy",) else col
    for (x1, y1, x2, y2) in (arms or ((-24, sh + 8, -30, sh + H * .38), (24, sh + 8, 30, sh + H * .38))):
        g += f'<path d="M{x1} {y1} L{x2} {y2}" stroke="{ac}" stroke-width="13" stroke-linecap="round"/>' + circ(x2, y2 + 3, 6, skin)
    return g + '</g>'


def bust(x, y, s=1.0, col="#2a2a3a", hair="#6b4a2f", skin=SKIN, scarf=None, collar="#f1e6cc", wide=1.0):
    """upper body behind a table; (x, y) = shoulder line; the body runs 130 px down to be hidden"""
    g = f'<g transform="translate({x} {y}) scale({s*wide} {s})"><path d="M-50 130 L-46 18 Q-40 0 -14 -4 L14 -4 Q40 0 46 18 L50 130Z" fill="{col}"/>'
    g += f'<path d="M-14 -4 L0 22 L14 -4 Z" fill="{collar}"/>' + rect(-6, -22, 12, 20, skin) + circ(0, -46, 25, skin)
    if scarf: g += f'<path d="M-27 -44 Q-28 -78 0 -78 Q28 -78 27 -44 Q15 -34 0 -38 Q-15 -34 -27 -44Z" fill="{scarf}"/>'
    else: g += f'<path d="M-26 -46 Q-28 -76 0 -76 Q28 -76 26 -46 Q14 -58 0 -56 Q-14 -58 -26 -46Z" fill="{hair}"/>'
    return g + '</g>'


def table_cloth(x0, x1, y, h=170, cloth=PAPER):
    s = rect(x0, y, x1 - x0, h, cloth) + rect(x0 - 10, y - 8, x1 - x0 + 20, 24, "#fff7e6")
    s += "".join(f'<path d="M{x} {y+16} V{y+h}" stroke="#00000018" stroke-width="5"/>' for x in range(int(x0) + 60, int(x1), 90))
    return s


def tableware(xs, y, plate="#fff6e2"):
    return "".join(f'<ellipse cx="{x}" cy="{y}" rx="38" ry="9" fill="{plate}"/><ellipse cx="{x}" cy="{y-2}" rx="24" ry="5" fill="#00000012"/>' for x in xs)


def goblets(xs, y): return "".join(f'<path d="M{x-8} {y-30} h16 l-3 22 h-10Z" fill="#cfe6ef" opacity=".85"/><rect x="{x-1}" y="{y-8}" width="2" height="8" fill="#cfe6ef"/>' for x in xs)


def chandelier(x, y, w=240):
    s = f'<line x1="{x}" y1="0" x2="{x}" y2="{y}" stroke="#4a3a2a" stroke-width="4"/><path d="M{x-w/2} {y+34} Q{x} {y+60} {x+w/2} {y+34}" stroke="#d9b45a" stroke-width="8" fill="none"/>' + circ(x, y + 12, 18, "#d9b45a")
    for i in range(5):
        cx = x - w / 2 + i * w / 4; cy = y + 34 + (28 if 0 < i < 4 else 6) * 0
        s += rect(cx - 5, cy - 6, 10, 26, PAPER) + flame(cx, cy - 6, .8)
    return halo(x, y + 20, 240, .25) + s


def parquet(y0=640, c1="#7a5434", c2="#6a4628"):
    s = rect(0, y0, 1600, 900 - y0, c1)
    for i in range(0, 1600, 100): s += f'<path d="M{i} {y0} L{i-60 if i<800 else i+60} 900" stroke="{c2}" stroke-width="4" opacity=".7"/>'
    for yy in range(y0 + 40, 900, 60): s += f'<line x1="0" y1="{yy}" x2="1600" y2="{yy}" stroke="{c2}" stroke-width="3" opacity=".5"/>'
    return s


def icon_corner(x, y, lamp=True, s=1.0):
    g = f'<g transform="translate({x} {y}) scale({s})"><rect x="-30" y="-50" width="60" height="80" fill="#a8803a"/><rect x="-24" y="-44" width="48" height="68" fill="#6a3a2c"/><circle cx="0" cy="-26" r="10" fill="#e8c880"/><path d="M-12 -4 H12 L8 20 H-8Z" fill="#c8a050"/>'
    g += '<path d="M0 -54 V-90" stroke="#4a3a2a" stroke-width="3"/><path d="M-12 -90 H12 L8 -72 H-8Z" fill="#a8302a"/>'
    return g + (flame(0, -74, .6) + '</g>' if lamp else '</g>')


def bed(x, y, w=380, h=130, linen=PAPER, head="#5a3a2c", blanket="#8a9ab8", post=True):
    s = rect(x, y - 40, w, 40 + h, head) + rect(x + 8, y + 10, w - 16, h - 30, linen) + f'<path d="M{x+8} {y+34} H{x+w-8} V{y+h-14} H{x+8}Z" fill="{blanket}"/>'
    s += rect(x - 6, y - 90, 16, 130 + h, head) + rect(x + w - 10, y - 20, 16, 60 + h, head)
    return s


def paper(x, y, w=120, h=14, tilt=0): return f'<g transform="rotate({tilt} {x} {y})"><rect x="{x-w/2}" y="{y-h}" width="{w}" height="{h}" fill="{PAPER}"/><rect x="{x-w/2+8}" y="{y-h+5}" width="{w-30}" height="3" fill="#b9a98a"/></g>'


def leaves(r, n, cols=("#b8742e", "#a04a2a", "#c89a3a", "#8a5a2a")):
    return "".join(f'<ellipse cx="{r.randint(0,1600)}" cy="{r.randint(100,880)}" rx="9" ry="5" fill="{r.choice(cols)}" opacity=".85" transform="rotate({r.randint(0,180)} 800 450)"/>' for _ in range(n))


def birch(x, y, h, r, leafy=0.0, seed=1):
    rr = R(seed); s = rect(x - 7, y - h, 14, h, "#e4dcc8") + "".join(f'<rect x="{x-7}" y="{y-h+rr.randint(10,h-20)}" width="14" height="6" fill="#4a3a30"/>' for _ in range(6))
    for i in range(5):
        a = rr.uniform(-1, 1); ex, ey = x + a * r, y - h - rr.uniform(0, r * .5)
        s += f'<path d="M{x} {y-h*.6+i*-20} Q{x+a*r*.5} {y-h-20} {ex} {ey}" stroke="#5a4a38" stroke-width="5" fill="none"/>'
        if leafy: s += circ(ex, ey, 26 * leafy, "#8aa84a", .55)
    return s


# ======================================================== CHAPTER 23: After the mazurka ============================
def a23a_supper():
    r = R(2301); d, b = wall("#7a5440", "#946a48", 700, "#5a3a28", wains="#5a3a2c")
    b += pane(120, 120, 200, 330, "#273858", curtain="#9a4a40") + pane(1280, 120, 200, 330, "#273858", curtain="#9a4a40")
    # glimpse of the ball hall through a doorway
    b += rect(620, 150, 360, 460, "#e8c27a") + rect(620, 150, 360, 460, "none", 'stroke="#4a3022" stroke-width="14"') + halo(800, 300, 260, .35)
    for i in range(7): b += human(660 + i * 46, 600, .55, "man" if i % 2 else "lady", ["#3a3a52", "#c88aa0", "#3a3a52", "#a8c0d8", "#3a3a52", "#e8d8b8", "#3a3a52"][i])
    b += holder(220, 560, 120) + holder(1380, 560, 120)
    # the children's table
    for x, sc, col, hr in ((330, 1.25, "#7a98c0", "#b8844a"), (1360, 1.25, "#c0788a", "#4a3020")):
        b += bust(x, 470, sc, col, hr)
    b += bust(590, 450, 1.55, "#6a8a52", "#7a5a38", collar="#fff") + bust(840, 445, 1.5, "#1d1b28", "#1a1410") + bust(1090, 470, 1.35, "#f4eee0", "#d8b070", collar="#f4eee0")
    b += f'<path d="M1042 470 q48 -22 98 0" stroke="#7aa0d8" stroke-width="10" fill="none"/>' + bust(1240, 440, 1.5, "#8a5a8a", "#4a3a2a", collar="#f1e6cc")
    b += table_cloth(110, 1490, 560, 200) + tableware([330, 590, 840, 1090, 1360], 590) + goblets([440, 700, 960, 1240], 590)
    b += rect(740, 540, 100, 36, "#d9b45a") + circ(790, 532, 28, "#c8452e") + circ(762, 538, 20, "#e8a030") + circ(822, 540, 20, "#8aa84a")
    b += cand(480, 566, 60, .9) + cand(1180, 566, 60, .9) + halo(480, 520, 200, .3) + halo(1180, 520, 200, .3)
    b += chandelier(800, 40, 300)
    return svg(b, d)


def a23b_dance():
    r = R(2302); d, b = wall("#e8c88a", "#f0d8a0", 560, "#8a5e36")
    b += parquet(560, "#9a6c40", "#7a5030")
    for x in (180, 520, 1080, 1420): b += pane(x - 70, 90, 140, 300, "#2a3c5e", "#9a6a30", curtain="#b05a4a") + rect(x - 82, 380, 164, 12, "#9a6a30")
    b += chandelier(520, 40, 300) + chandelier(1080, 40, 300)
    # musicians on a gallery
    b += rect(560, 330, 480, 18, "#6a4228") + "".join(bust(610 + i * 90, 332, .7, "#2a2a3a", "#3a2a1a") for i in range(5)) + rect(540, 346, 520, 40, "#8a5a38")
    # a long double line of dancing couples, smaller at the back
    for row, (yy, sc) in enumerate(((600, .9), (650, 1.05))):
        for i in range(7):
            x = 120 + i * 220 + (row * 60)
            b += human(x, yy, sc, "man", "#2a2a3a", cap=None, arms=((-24, -130, -10, -80), (24, -130, 40, -150))) + human(x + 68, yy, sc, "lady", ["#c88aa0", "#a8c0d8", "#e8d8b8", "#b0d0a0", "#d8a8c0", "#e0b070", "#98b0d0"][(i + row) % 7], arms=((-24, -122, -10, -80), (24, -122, 40, -142)))
    # the boy and Sonechka in front, holding hands, leaping
    b += human(560, 860, 1.5, "boy", "#6a8a52", arms=((-24, -92, -48, -120), (24, -92, 56, -96))) + human(760, 860, 1.4, "girl", "#f4eee0", hair="#d8b070", arms=((-22, -90, -56, -96), (22, -90, 50, -118)))
    b += f'<path d="M565 746 l-30 -26 M580 746 l-18 -34" stroke="#00000000"/>' + '<path d="M470 560 q40 -30 90 -20" stroke="#fff" stroke-width="0"/>'
    b += "".join(f'<circle cx="{x}" cy="{y}" r="{rr}" fill="#fff6d0" opacity=".7"/>' for x, y, rr in ((660, 640, 4), (610, 700, 3), (700, 690, 3)))
    return svg(b, d)


def a23c_corridor():
    d, b = wall("#5a4034", "#785442", 700, "#4a3024")
    b += rect(0, 0, 1600, 120, "#4a3026")
    # a screen with lattice (reshyotka), a dark closet door under the stairs
    b += rect(980, 150, 520, 560, "#3a2a22")
    for i in range(7):
        for j in range(8): b += rect(1000 + i * 70, 170 + j * 66, 56, 52, "#8a6a48" if (i + j) % 2 else "#6a4a32")
    b += rect(1000, 160, 480, 8, "#2a1c16") + rect(1000, 700, 480, 8, "#2a1c16")
    # stairs rising to the left over the dark closet
    b += f'<path d="M0 120 L620 460 V700 H0Z" fill="#2c1e1a"/>' + "".join(f'<path d="M{i*100} {120+i*55} H{i*100+100} V{175+i*55}" stroke="#5a4030" stroke-width="8" fill="none"/>' for i in range(6))
    b += rect(220, 520, 200, 180, "#0e0a0a") + rect(210, 510, 220, 12, "#3a2a22") + circ(380, 620, 6, "#8a6a40")
    b += f'<path d="M0 140 L620 480" stroke="#3a2a22" stroke-width="12"/>' + "".join(rect(60 + i * 100, 170 + i * 55 - 90, 10, 100, "#3a2a22") for i in range(5))
    # wall lamp lights the passage
    b += halo(820, 280, 340, .35) + rect(812, 280, 16, 70, "#b99a52") + rect(796, 250, 48, 36, "#fff0c0") + flame(820, 276, .9)
    b += human(620, 780, 1.55, "boy", "#6a8a52", arms=((-24, -92, -36, -50), (24, -92, 56, -118))) + human(840, 780, 1.4, "girl", "#f4eee0", hair="#d8b070", arms=((-22, -90, -26, -50), (22, -90, 20, -48)))
    b += f'<path d="M780 600 q-30 20 -50 30" stroke="none"/>'
    return svg(b, d)


# ======================================================== CHAPTER 24: In bed ======================================
def a24a_bed():
    r = R(2401); d, b = wall("#1c2540", "#2a3454", 640, "#2a2230", wains="#202a48")
    b += pane(640, 80, 320, 400, "#3c5688", "#3a2a30", curtain="#5a3a5a") + circ(800, 190, 54, "#f4ecc8") + circ(784, 178, 54, "#3c5688") + "".join(circ(r.randint(670, 930), r.randint(110, 400), 3, "#f1e6cc", .8) for _ in range(9))
    b += f'<path d="M640 480 L180 640 H1000 L960 480Z" fill="#7aa0d8" opacity=".12"/>'
    b += bed(110, 540, 420, 160, blanket="#5a6a98", head="#3a2a2a") + bed(1070, 540, 420, 160, blanket="#6a5a88", head="#3a2a2a")
    # the boy kneeling under a blanket (a hump with a head), Volodya lying and smiling
    b += f'<path d="M180 640 Q190 440 300 430 Q380 440 400 640Z" fill="#5a6a98"/>' + circ(300, 405, 34, SKIN) + f'<path d="M266 400 Q270 362 302 362 Q338 364 336 400 Q320 384 300 386 Q282 384 266 400Z" fill="#6b4a2f"/><path d="M290 366 l-8 -16 l14 10 l8 -18 l6 20" stroke="#6b4a2f" stroke-width="6" fill="none"/>'
    b += f'<path d="M1100 620 Q1220 540 1450 610 V650 H1100Z" fill="#6a5a88"/>' + circ(1130, 592, 32, SKIN) + f'<path d="M1100 590 Q1100 550 1134 552 Q1166 556 1162 586 Q1140 572 1100 590Z" fill="#8a5a38"/>' + rect(1090, 595, 110, 30, PAPER, 'opacity=".95"')
    b += circ(1130, 592, 32, SKIN) + f'<path d="M1100 590 Q1100 550 1134 552 Q1166 556 1162 586 Q1140 572 1100 590Z" fill="#8a5a38"/>'
    # night stand with icon-lamp and a candle stub; a chair with clothes
    b += rect(570, 620, 150, 100, "#4a3226") + holder(645, 620, 70) + halo(645, 540, 200, .16) + icon_corner(780, 330, True, .8) + halo(780, 290, 140, .15, "#e86a4a")
    b += rect(1330, 650, 110, 12, "#3a2a22") + rect(1340, 660, 10, 100, "#3a2a22") + rect(1420, 660, 10, 100, "#3a2a22") + f'<path d="M1340 560 h90 v90 h-90Z" fill="#6a8a52"/>'
    return svg(b, d)


# ======================================================== CHAPTER 25: The letter ===================================
def a25a_news():
    d, b = wall("#d8c8a8", "#e4d6b8", 640, "#8a6644", wains="#a8906a")
    b += pane(1120, 90, 300, 400, "#cfe0ea", "#6a4a38", curtain="#8a5a4a") + pane(120, 90, 240, 360, "#cfe0ea", "#6a4a38")
    # April: a bare tree and a patch of sky
    b += birch(1270, 480, 240, 120, .0, 7) + rect(1120, 480, 300, 10, "#6a4a38")
    # a blackboard, a globe, two desks
    b += rect(430, 120, 360, 240, "#2f4a40") + rect(430, 120, 360, 240, "none", 'stroke="#6a4a38" stroke-width="12"') + "".join(f'<path d="M{460+k*50} {170+(k%3)*40} q30 -24 50 0" stroke="#e8e8d8" stroke-width="4" fill="none" opacity=".8"/>' for k in range(6))
    b += rect(600, 540, 20, 100, "#6a4a38") + circ(610, 500, 52, "#6a98b8") + '<path d="M570 480 q30 20 20 50 M630 460 q20 14 18 40" stroke="#8aa84a" stroke-width="12" fill="none"/>' + f'<path d="M560 540 h100" stroke="#4a3a2a" stroke-width="8"/>'
    for x in (200, 500):
        b += rect(x, 560, 260, 20, "#7a5434") + rect(x + 12, 580, 14, 80, "#5a3a24") + rect(x + 234, 580, 14, 80, "#5a3a24") + paper(x + 130, 556, 120, 14, -3)
    b += bust(330, 500, 1.1, "#6a8a52", "#6b4a2f", collar="#fff") + bust(640, 500, 1.3, "#7a98c0", "#8a5a38", collar="#fff")
    b += human(850, 840, 1.55, "man", "#6b4a34", hair="#4a3a2a", turn=0, arms=((-24, -135, -34, -90), (24, -135, 20, -90))) + human(1000, 840, 1.45, "man", "#2f5a8a", hair="#c8b8a0", cap="red", turn=1, arms=((-24, -132, -40, -96), (24, -132, 50, -110)))
    b += human(700, 840, 1.0, "boy", "#6a8a52", turn=0)
    return svg(b, d)


def a25b_letter():
    d, b = wall("#2b3048", "#3a3a54", 700, "#3a2a24", wains="#2f3550")
    b += pane(150, 100, 240, 380, "#20284a", curtain="#6a4a5a") + halo(900, 450, 520, .22) + halo(900, 450, 240, .22)
    b += rect(380, 600, 1000, 28, "#6a4430") + rect(420, 628, 26, 272, "#4a2e22") + rect(1320, 628, 26, 272, "#4a2e22")
    # the lamp, the open letter with fine lines, a quill and an envelope
    b += rect(1210, 570, 10, 36, "#c9a050") + f'<path d="M1180 570 h70 l-10 -66 h-50Z" fill="#fff0c0" opacity=".95"/>' + flame(1215, 560, .8) + halo(1215, 540, 200, .25)
    b += f'<path d="M560 600 L980 600 L1060 540 L640 540 Z" fill="{PAPER}"/>' + "".join(f'<path d="M{660-i*8+i*16} {556+i*7} H{1010-i*2-i*6}" stroke="#8a7a62" stroke-width="3"/>' for i in range(8))
    b += f'<path d="M1060 548 l130 -30 l-4 60 -130 20Z" fill="#e8dcc0"/><path d="M1000 600 l160 -90" stroke="#c8c0a0" stroke-width="3"/><path d="M500 600 l160 -50" stroke="#e8e8e0" stroke-width="4"/><circle cx="500" cy="598" r="6" fill="#4a3a30"/>'
    b += human(260, 840, 1.0, "boy", "#6a8a52", arms=((-24, -90, -10, -100), (24, -90, 22, -60)))
    b += bust(760, 430, 1.9, "#6b4a34", "#4a3a2a", collar="#f1e6cc") + f'<path d="M700 460 q30 10 60 -20" stroke="{SKIN}" stroke-width="14" fill="none" stroke-linecap="round"/>'
    b += human(1360, 840, 1.1, "boy", "#7a98c0", hair="#8a5a38", arms=((-24, -96, -10, -108), (24, -96, 14, -70)))
    return svg(b, d)


def a25c_night_writing():
    d, b = wall("#1a2038", "#2a2c46", 690, "#2c2230", wains="#2a2c4e")
    b += pane(1180, 100, 260, 420, "#101830", curtain="#6a4a5a") + "".join(circ(1230 + 40 * (i % 4), 160 + 70 * (i // 4), 3, "#f1e6cc", .7) for i in range(8))
    # mother's bed (a pale figure sitting up, propped on pillows, writing on a small table), the nurse asleep in the armchair
    b += bed(520, 540, 520, 170, linen="#f1e6cc", blanket="#b8c8e0", head="#5a3a2c") + rect(560, 480, 160, 90, PAPER) + rect(600, 500, 90, 80, "#d8d0e0")
    b += f'<path d="M700 590 Q760 450 830 450 Q900 460 920 590Z" fill="#f4eee4"/>' + circ(800, 420, 32, SKIN) + f'<path d="M766 416 Q768 380 800 380 Q834 382 836 420 Q822 400 800 402 Q780 400 766 416Z" fill="#c8a070"/>'
    b += f'<path d="M760 540 L900 560" stroke="#f4eee4" stroke-width="22" stroke-linecap="round"/>' + rect(880, 560, 130, 10, "#6a4430") + paper(950, 556, 90, 10, -4) + rect(900, 570, 10, 130, "#5a3a2c") + cand(1000, 556, 40, .7) + halo(960, 500, 280, .3)
    b += f'<path d="M110 700 L110 560 Q130 520 250 530 L330 560 L340 700Z" fill="#5a3a3a"/>' + rect(100, 600, 250, 100, "#6a4646") + rect(130, 700, 20, 50, "#3a2828") + rect(300, 700, 20, 50, "#3a2828")
    b += f'<g transform="translate(230 600)"><path d="M-50 90 Q-46 20 0 14 Q46 20 50 90Z" fill="#6a5a68"/><circle cx="-8" cy="-14" r="24" fill="{SKIN}"/><path d="M-34 -16 Q-34 -50 -6 -50 Q22 -50 22 -16 Q10 -4 -8 -8 Q-24 -4 -34 -16Z" fill="#b4a898"/></g>'
    b += f'<path d="M290 720 q30 50 70 60" stroke="#c8c0b0" stroke-width="7" fill="none"/><ellipse cx="370" cy="790" rx="26" ry="10" fill="#c8c0b0"/>'
    b += icon_corner(1050, 300, True, .9) + halo(1050, 260, 150, .15, "#e86a4a")
    return svg(b, d)


# ======================================================== CHAPTER 26: Petrovskoe ===================================
def a26a_arrival():
    r = R(2601); d, b = sky("#9aa8b0", "#d4d0b8")
    b += f'<path d="M0 520 Q400 470 800 500 T1600 480 V900 H0Z" fill="#8a8a5a"/>' + f'<path d="M0 640 Q500 600 1000 640 T1600 620 V900 H0Z" fill="#7a6a48"/>'
    b += "".join(f'<ellipse cx="{r.randint(0,1600)}" cy="{r.randint(560,620)}" rx="{r.randint(40,110)}" ry="14" fill="#e8ecf0" opacity=".7"/>' for _ in range(5))
    # the house: long yellow wooden manor with white columns and a porch
    b += rect(540, 230, 940, 400, "#d6b66a") + f'<path d="M500 240 L1010 100 L1520 240Z" fill="#7a4a3a"/>' + rect(540, 610, 940, 30, "#a8a090")
    for i in range(5): b += pane(590 + i * 160, 300, 100, 150, "#6a7a90", "#f4eee0")
    b += rect(840, 340, 340, 290, "#f4eee0") + "".join(rect(870 + i * 90, 340, 22, 290, "#fff") for i in range(4)) + rect(860, 330, 300, 24, "#e8e0cc") + rect(970, 450, 80, 180, "#4a3226")
    for k in range(3): b += rect(830 - k * 14, 630 + k * 22, 360 + k * 28, 22, "#c8c0b0")
    b += birch(300, 640, 360, 170, 0.6, 3) + birch(1560, 640, 330, 150, 0.5, 4) + birch(430, 600, 260, 120, .5, 5)
    # carriage in the lower left with two horses (seen from the side)
    b += rect(80, 700, 370, 24, "#2a1d1a") + f'<path d="M130 700 V560 Q130 520 180 520 H400 Q440 520 440 560 V700Z" fill="#2f4a5a"/>' + rect(160, 560, 100, 80, "#c8d8e0") + rect(300, 560, 100, 80, "#c8d8e0") + f'<path d="M110 520 Q270 480 450 520 V540 H110Z" fill="#1a1d28"/>'
    b += circ(190, 740, 56, "#2a1d1a") + circ(190, 740, 38, "#7a6a50") + circ(390, 740, 56, "#2a1d1a") + circ(390, 740, 38, "#7a6a50")
    b += f'<g fill="#4a3022"><ellipse cx="640" cy="640" rx="96" ry="46"/><rect x="560" y="660" width="14" height="100"/><rect x="700" y="660" width="14" height="100"/><path d="M710 618 L760 560 L810 574 L780 640Z"/><ellipse cx="800" cy="570" rx="26" ry="16"/></g><path d="M450 640 L550 640" stroke="#2a1d1a" stroke-width="8"/>'
    b += human(1250, 800, 1.5, "man", "#6b4a34", hair="#4a3a2a", cap="hat", arms=((-24, -135, -40, -100), (24, -135, 50, -112)))
    b += human(1370, 810, 1.1, "boy", "#6a8a52", hair="#8a5a38") + human(1110, 830, 1.15, "boy", "#7a98c0", hair="#6b4a2f")
    b += human(990, 650, 1.2, "man", "#3a3a4a", hair="#c8c0b0", trou="#2a2a2a", arms=((-24, -135, -34, -100), (24, -135, 36, -96)))
    # the dog Milka running toward the boys
    b += f'<g transform="translate(1000 850)"><path d="M-70 -50 Q-30 -76 20 -66 L56 -80 L84 -62 L56 -44 L30 -30 L22 0 H8 L0 -26 H-40 L-48 0 H-62 L-60 -34Z" fill="#c8a070"/><path d="M-70 -50 q-30 -20 -36 -50" stroke="#c8a070" stroke-width="9" fill="none"/><circle cx="64" cy="-70" r="4" fill="#2a1d1a"/></g>'
    return svg(b, d)


def a26b_sickroom():
    d, b = wall("#2a1c18", "#3a2a22", 690, "#2a1e1a", wains="#32241e")
    b += rect(0, 0, 1600, 900, "#1a0e0a", 'opacity=".25"') + pane(1180, 120, 240, 360, "#4a4038", "#241812", curtain="#4a2a2a")
    # screen, the bed, the armchair with the dozing doctor, the girl with ice, the glowing icon lamp
    b += rect(250, 200, 360, 490, "#5a3a32") + "".join(f'<path d="M{250+i*72} 200 V690" stroke="#2a1c18" stroke-width="5"/>' for i in range(1, 5)) + f'<path d="M250 200 H610" stroke="#8a6a50" stroke-width="10"/>'
    b += bed(650, 520, 460, 170, linen="#e8dcc8", blanket="#8a7a98", head="#4a3226") + f'<path d="M700 530 Q760 420 860 430 Q900 480 880 550Z" fill="#f1e6cc"/>' + circ(790, 470, 30, "#e4c9a4", .98) + f'<path d="M760 470 Q770 430 800 435 Q830 440 828 478 Q810 456 760 470Z" fill="#5a3a28" opacity=".9"/>'
    b += rect(480, 560, 14, 110, "#3a2820") + rect(1180, 560, 150, 130, "#3a2820") + rect(1190, 460, 130, 110, "#6a3a3a") + rect(1180, 560, 150, 60, "#7a4a4a")
    b += f'<g transform="translate(1250 440)"><circle cx="0" cy="-40" r="26" fill="{SKIN}"/><path d="M-30 -40 Q-30 -76 0 -76 Q30 -76 30 -40 Q14 -52 0 -50 Q-14 -52 -30 -40Z" fill="#3a3a48"/><path d="M-44 80 Q-40 -8 0 -12 Q40 -8 44 80Z" fill="#2a2a38"/></g>'
    b += human(960, 690, 1.45, "lady", "#f4eee4", hair="#e8d090", arms=((-24, -112, -50, -66), (24, -112, 0, -118)))
    b += rect(520, 380, 140, 150, "#5a3a2c") + rect(530, 390, 120, 60, "#2a1c18") + "".join(rect(540 + i * 34, 480, 20, 40, c) for i, c in enumerate(("#8aa8a0", "#c8b878", "#a8786a"))) + rect(500, 630, 160, 20, "#5a3a2c")
    b += icon_corner(1360, 480, True, 1.0) + halo(1360, 400, 250, .25, "#e86a4a") + halo(800, 330, 420, .12)
    # father and the boys enter at the left door, small and dark
    b += rect(40, 170, 170, 530, "#10080a") + human(120, 760, 1.5, "man", "#6b4a34", hair="#4a3a2a", arms=((-24, -135, -24, -86), (24, -135, 28, -90))) + human(260, 800, 1.1, "boy", "#6a8a52", hair="#8a5a38")
    return svg(b, d)


# ======================================================== CHAPTER 27: Grief =======================================
def coffin(x, y, w=520, flowers=True):
    s = rect(x - 60, y, w + 120, 24, "#e8dcc8") + rect(x - 40, y + 24, w + 80, 130, "#c8bca8") + rect(x - 30, y + 24, 10, 130, "#00000020")
    s += f'<path d="M{x} {y} L{x+30} {y-60} H{x+w-30} L{x+w} {y} Z" fill="#6a5a8a"/>' + rect(x + 28, y - 62, w - 56, 10, "#d9b45a")
    s += f'<path d="M{x+20} {y-52} L{x+90} {y-84} H{x+w-90} L{x+w-20} {y-52} Z" fill="#f4eee4"/>'
    if flowers: s += "".join(circ(x + 60 + i * 66, y - 56 + (i % 2) * 8, 11, c) for i, c in enumerate(("#f4eee4", "#d8a0b0", "#f4eee4", "#a8c0e0", "#f4eee4", "#d8a0b0", "#f4eee4")))
    s += f'<path d="M{x+w-130} {y-82} Q{x+w-100} {y-104} {x+w-62} {y-82} Q{x+w-70} {y-62} {x+w-130} {y-82}Z" fill="#efdcc0"/>'
    return s


def a27a_night_coffin():
    r = R(2701); d, b = wall("#15151f", "#241c22", 700, "#1c1618", wains="#1e1c26")
    b += pane(80, 110, 240, 380, "#182034", curtain="#3a2a3a") + pane(1280, 110, 240, 380, "#182034", curtain="#3a2a3a")
    b += rect(620, 270, 360, 270, "#241a22") + rect(630, 280, 340, 250, "none", 'stroke="#3a2a30" stroke-width="6"')
    b += rect(450, 580, 700, 50, "#2a2024") + rect(460, 626, 20, 100, "#1a1418") + rect(1120, 626, 20, 100, "#1a1418") + coffin(470, 560, 600)
    # candles in high silver candlesticks all round
    for x, y in ((380, 740), (1210, 740), (300, 640), (1300, 640)): b += holder(x, y, 160)
    b += halo(800, 500, 520, .22) + halo(800, 520, 260, .22)
    # the deacon in the far corner, sleeping over a book on a stand
    b += rect(60, 560, 120, 12, "#3a2820") + rect(100, 572, 10, 130, "#2a1c18") + f'<g transform="translate(200 700)"><path d="M-40 0 L-34 -90 Q0 -110 34 -90 L40 0Z" fill="#14121a"/><circle cx="0" cy="-116" r="22" fill="#d8b890"/><path d="M-24 -122 Q0 -150 24 -122 Q0 -130 -24 -122Z" fill="#3a2a22"/></g>'
    # the boy at the door, small
    b += f'<path d="M1440 140 V740 H1600 V140Z" fill="#0c0808"/>' + human(1500, 880, 1.25, "boy", "#4a5a40", hair="#7a5a38", turn=1, arms=((-24, -92, -40, -62), (24, -92, 30, -50)))
    return svg(b, d)


def a27b_funeral():
    r = R(2702); d, b = wall("#585a64", "#6c6a6c", 690, "#4a3c36", wains="#4a4650")
    b += "".join(pane(x, 110, 190, 380, "#a4b0bc", "#3a3238", curtain="#6a5a6a") for x in (110, 400, 1210)) + rect(0, 0, 1600, 900, "#1a1820", 'opacity=".12"')
    b += rect(710, 150, 230, 340, "#3a3238") + rect(814, 190, 24, 250, "#c8a050") + rect(780, 240, 92, 18, "#c8a050") + rect(798, 205, 56, 12, "#c8a050") + f'<path d="M800 370 L852 400" stroke="#c8a050" stroke-width="12"/>'
    # the coffin in the middle, the priest in white-gold vestments with a censer, the singers
    b += coffin(560, 600, 480) + f'<g transform="translate(1230 700)"><path d="M-46 0 Q-40 -150 0 -164 Q40 -150 46 0Z" fill="#e8d8a0"/><path d="M-6 -164 V0" stroke="#b08a3a" stroke-width="10"/><circle cx="0" cy="-190" r="22" fill="#e4c9a4"/><path d="M-26 -196 Q0 -236 26 -196 Q22 -170 0 -166 Q-22 -170 -26 -196Z" fill="#6a5a50"/><path d="M-20 -166 q-6 40 0 60" stroke="#6a5a50" stroke-width="12"/><path d="M34 -120 L74 -70" stroke="#e8d8a0" stroke-width="13"/><path d="M74 -70 v40" stroke="#8a7a50" stroke-width="3"/><circle cx="74" cy="-26" r="12" fill="#b9a050"/></g>'
    b += '<path d="M1300 640 q-14 -40 4 -70 q22 -34 8 -66" stroke="#d8d0c0" stroke-width="10" fill="none" opacity=".5"/>' + holder(450, 760, 160) + holder(1130, 760, 160) + halo(450, 600, 200, .2) + halo(1130, 600, 200, .2)
    # peasants and servants, shoulders and heads in rows; one woman with a little girl in front
    cols = ["#6a5a48", "#7a4a44", "#4a5a6a", "#5a6a4a", "#8a7a68", "#4a4a52"]
    for row, (yy, sc) in enumerate(((720, .95), (800, 1.2), (880, 1.5))):
        for i in range(9):
            x = 90 + i * 175 + (row * 50) % 150 + r.randint(-25, 25)
            if 500 < x < 1100 and row == 0: continue
            b += bust(x, yy - 90 * sc, sc, cols[(i + row) % 6], ["#3a2a1a", "#6a4a30", "#c8b8a0", "#2a2018"][i % 4], scarf=("#c8a8a0" if i % 3 == 0 else None), collar=cols[(i + row) % 6]) if row < 2 else ''
    b += human(330, 900, 2.0, "nurse", "#5a6a4a", arms=((-24, -122, -40, -82), (24, -122, 40, -82))) + human(420, 900, 1.05, "girl", "#e8d8c8", hair="#d8b070")
    # the boy in a new tight jacket at the front right; the old woman kneeling by the buffet door at the back left
    b += human(1010, 905, 1.7, "boy", "#4a5a8a", hair="#7a5a38", arms=((-24, -92, -10, -86), (24, -92, 10, -86)))
    b += f'<g transform="translate(150 700)"><path d="M-44 0 Q-44 -60 -10 -76 Q30 -76 40 0Z" fill="#5a5048"/><circle cx="4" cy="-96" r="22" fill="{SKIN}"/><path d="M-20 -100 Q4 -130 28 -100 Q4 -94 -20 -100Z" fill="#e4e0d8"/><path d="M6 -70 L30 -108" stroke="#5a5048" stroke-width="10"/></g>' + rect(40, 330, 20, 370, "#2a2228")
    return svg(b, d)


# ======================================================== CHAPTER 28: The last sad memories ========================
def a28a_same_house():
    d, b = wall("#a8a498", "#c0b8a4", 690, "#6a5242", wains="#8a7a66")
    b += pane(560, 100, 380, 420, "#b8c4cc", "#5a4a3a", curtain="#8a7a82") + f'<path d="M560 520 H940" stroke="#5a4a3a" stroke-width="12"/>'
    b += f'<path d="M0 100 L560 100 L560 530 H0Z" fill="#000" opacity="0"/>' + birch(1180, 480, 300, 130, 0, 9).replace('stroke="#5a4a38"', 'stroke="#6a5a48"')
    b += rect(150, 620, 1300, 24, "#5a3a2c") + rect(190, 644, 22, 140, "#3a2418") + rect(1388, 644, 22, 140, "#3a2418")
    # the samovar, cups, tea things; an empty chair (the mother's place)
    b += f'<g><path d="M770 620 Q750 560 800 530 Q850 560 830 620Z" fill="#c9a050"/><rect x="790" y="500" width="20" height="34" fill="#a8803a"/><circle cx="800" cy="494" r="12" fill="#c9a050"/><rect x="750" y="618" width="100" height="10" fill="#a8803a"/></g>'
    b += '<path d="M800 470 q-14 -26 4 -48 q16 -26 -6 -44" stroke="#f4f4f0" stroke-width="8" fill="none" opacity=".4"/>'
    b += rect(600, 470, 100, 160, "#6a4a38") + rect(612, 484, 76, 120, "#8a6a58") + rect(596, 462, 108, 14, "#5a3a2c")
    b += bust(1130, 540, 1.3, "#6b4a34", "#4a3a2a", collar="#f1e6cc") + bust(300, 560, 1.15, "#6a8a52", "#8a5a38", collar="#fff") + bust(450, 565, 1.15, "#7a98c0", "#6b4a2f", collar="#fff")
    b += table_cloth(260, 1340, 624, 150, "#e8e0cc") + tableware([420, 1010, 1200], 632, "#b8ae98") + goblets([560, 1290], 628)
    return svg(b, d)


def a28b_nurse_room():
    d, b = wall("#2c2024", "#3e2c2c", 700, "#2a1c18", wains="#35262a")
    b += pane(1240, 130, 200, 300, "#3a3a6a", "#2a1c18", curtain=None) + circ(1340, 230, 30, "#e8c8a0", .7)
    b += icon_corner(250, 330, True, 1.3) + halo(250, 270, 240, .22, "#e86a4a") + rect(150, 380, 240, 14, "#3a2420")
    # a bed with a patchwork quilt, a big iron-bound chest, a candle
    b += bed(640, 560, 500, 150, linen="#e8dcc8", blanket="#7a5a58", head="#4a3226") + "".join(rect(660 + i * 70, 620 + (i % 2) * 40, 62, 40, ("#a8584a", "#c8a050", "#6a7a6a", "#8a6a8a")[i % 4]) for i in range(7))
    b += rect(1200, 580, 280, 150, "#5a3a24") + rect(1200, 580, 280, 20, "#3a2418") + "".join(rect(1200 + x, 580, 14, 150, "#2a1c18") for x in (40, 130, 220)) + rect(1332, 640, 18, 26, "#c9a050") + holder(1450, 580, 70) + halo(1450, 490, 230, .3)
    # Natalya Savishna sitting on the bed, the boy near her; her hand pointing up
    b += f'<g transform="translate(850 560)"><path d="M-60 60 Q-56 -50 -10 -70 Q30 -70 50 -10 L66 70Z" fill="#4a4a5a"/><path d="M-30 -10 H30 L36 60 H-36Z" fill="#e6dcc8" opacity=".85"/><circle cx="0" cy="-96" r="25" fill="{SKIN}"/><path d="M-28 -98 Q-28 -136 0 -136 Q28 -136 28 -98 Q16 -86 0 -92 Q-16 -86 -28 -98Z" fill="#b4a898"/><path d="M20 -50 L42 -128" stroke="#4a4a5a" stroke-width="14" stroke-linecap="round"/></g>'
    b += f'<g transform="translate(1000 560)"><path d="M-40 70 Q-36 -20 0 -24 Q36 -20 40 70Z" fill="#6a8a52"/><circle cx="0" cy="-48" r="24" fill="{SKIN}"/><path d="M-24 -50 Q-24 -80 0 -80 Q24 -80 24 -50 Q10 -64 0 -62 Q-12 -64 -24 -50Z" fill="#7a5a38"/></g>'
    b += halo(900, 400, 420, .1)
    return svg(b, d)


def a28c_sugar():
    d, b = wall("#3a2a24", "#54382c", 700, "#32241e", wains="#44302a")
    b += pane(120, 140, 180, 300, "#2a2a4a") + icon_corner(300, 300, True, .9)
    b += rect(560, 540, 520, 180, "#5a3a24") + rect(560, 520, 520, 26, "#6a4430") + "".join(rect(560 + x, 520, 14, 200, "#2a1c18") for x in (60, 250, 440)) + rect(790, 560, 40, 44, "#c9a050")
    b += rect(620, 440, 140, 80, "#f1e6cc", 'transform="rotate(-4 690 480)"') + f'<path d="M660 470 l20 -50 l24 54Z" fill="#e8e4f0"/>'
    # a balance scale (bezmen) hanging
    b += f'<g transform="translate(920 360)"><path d="M0 -90 V-10" stroke="#8a8a8a" stroke-width="6"/><path d="M-60 -10 H60" stroke="#8a8a8a" stroke-width="7"/><path d="M-60 -10 L-86 60 H-34Z M60 -10 L34 60 H86Z" fill="none" stroke="#8a8a8a" stroke-width="3"/><path d="M-96 60 H-26 L-34 76 H-88Z" fill="#b8a050"/><path d="M26 60 H96 L88 76 H34Z" fill="#b8a050"/><circle cx="60" cy="48" r="12" fill="#e8e4e0"/></g>'
    b += halo(800, 500, 480, .25) + holder(1260, 560, 190) + halo(1260, 380, 260, .3)
    b += human(790, 590, 1.9, "nurse", "#4a4a5a", arms=((-24, -122, -40, -88), (24, -122, 60, -130)))
    b += human(1380, 850, 1.5, "man", "#3a3a52", hair="#c8c0b0", turn=1, trou="#2a2a2a", arms=((-24, -135, -30, -88), (24, -135, 30, -88)))
    b += human(310, 880, 1.15, "boy", "#6a8a52", hair="#7a5a38", arms=((-24, -92, -20, -60), (24, -92, 20, -60)))
    return svg(b, d)


def a28d_grandmother():
    d, b = wall("#4a4e60", "#6a6a74", 700, "#3a3030", wains="#4a4658")
    b += pane(980, 90, 360, 450, "#a8b0c0", "#2e2630", curtain="#5a4a5a") + rect(0, 0, 1600, 900, "#10101a", 'opacity=".25"')
    b += f'<path d="M1010 540 q40 -50 110 -30 q60 -40 130 10 L1320 540Z" fill="#c8d0e0" opacity=".2"/>'
    b += rect(220, 520, 12, 180, "#4a3226") + rect(130, 400, 220, 130, "#3a2a2e") + "".join(circ(160 + i * 50, 424, 8, "#8a8aa0") for i in range(4))
    # grandmother: old lady in black on a big armchair, head bowed, hands folded; the boy at the door looks in
    b += f'<path d="M520 700 Q500 520 560 470 Q700 430 800 470 Q870 520 850 700Z" fill="#5a3a3a"/>' + rect(500, 680, 380, 40, "#4a2e2e") + rect(520, 540, 90, 150, "#4a2e2e") + rect(760, 540, 90, 150, "#4a2e2e")
    b += f'<g transform="translate(690 700)"><path d="M-70 0 Q-56 -90 0 -120 Q56 -90 70 0Z" fill="#17151e"/><path d="M-30 -118 H30 L20 -140 H-20Z" fill="#17151e"/><circle cx="0" cy="-160" r="26" fill="{SKIN}"/><path d="M-30 -164 Q0 -210 30 -164 Q18 -140 0 -142 Q-18 -140 -30 -164Z" fill="#ece6dc"/><path d="M-36 -132 H36" stroke="#ece6dc" stroke-width="10" opacity="0"/><path d="M-30 -60 Q0 -40 30 -60" stroke="#ece6dc" stroke-width="12" fill="none" opacity=".85"/></g>'
    b += holder(1160, 700, 150) + halo(1160, 520, 260, .22)
    b += rect(1260, 150, 300, 560, "#2a2028", 'opacity=".0"') + f'<path d="M0 0 H170 V700 H0Z" fill="#241c20"/>' + rect(170, 130, 14, 570, "#4a3a3a") + human(100, 820, 1.55, "boy", "#4a5a40", hair="#7a5a38", arms=((-24, -92, -20, -62), (24, -92, 24, -62)))
    return svg(b, d)


def a28e_empty_house():
    r = R(2805); d, b = wall("#50525a", "#6a6258", 700, "#4a3a30", wains="#5a5248")
    b += "".join(pane(x, 110, 220, 420, "#9aa0a8", "#3a3030") for x in (130, 580, 1050, 1340)).replace('width="220" height="420"', 'width="190" height="420"')
    b += "".join(f'<path d="M{x} 130 v400" stroke="#aeb8c4" stroke-width="3" opacity=".5"/>' for x in (180, 640, 1110, 1400))
    # large furniture under white dust sheets
    for x, w, h in ((260, 330, 160), (700, 260, 120), (1280, 300, 190)): b += f'<path d="M{x} 700 L{x+14} {700-h} Q{x+w/2} {700-h-26} {x+w-14} {700-h} L{x+w} 700Z" fill="#e0dcd0"/><path d="M{x+w*.3} {700-h+10} V700 M{x+w*.65} {700-h+10} V700" stroke="#00000018" stroke-width="5"/>'
    b += f'<path d="M0 700 Q400 740 800 700" stroke="none"/>' + "".join(f'<rect x="{x}" y="{y}" width="130" height="8" fill="#c8c8d8" opacity=".12" transform="rotate(-24 {x} {y})"/>' for x, y in ((150, 560), (630, 680), (1100, 610)))
    # the tiny figure of the old nurse sewing a white dress in the centre; a table with white cloth and pink ribbons
    b += rect(840, 640, 170, 10, "#5a3a2c") + rect(850, 650, 10, 80, "#4a2e22") + rect(990, 650, 10, 80, "#4a2e22") + f'<path d="M870 640 Q900 560 940 560 Q980 580 990 640Z" fill="#f4eee4"/><path d="M880 600 q20 10 50 -4 M900 580 q24 4 40 -10" stroke="#e8a0b0" stroke-width="6" fill="none"/>'
    b += human(760, 760, 1.5, "nurse", "#4a4a5a", arms=((-24, -122, 10, -86), (24, -122, 62, -90))) + holder(1060, 640, 80) + halo(1060, 560, 300, .3) + halo(800, 600, 460, .1)
    b += icon_corner(1500, 330, True, 1.1) + halo(1500, 290, 120, .15, "#e86a4a")
    return svg(b, d)


def a28f_grave():
    r = R(2806); d, b = sky("#4a5280", "#e8a470")
    b += circ(1180, 600, 110, "#ffd9a0", .35) + circ(1180, 600, 60, "#ffe8c0", .6) + f'<path d="M0 560 Q500 500 1100 560 T1600 540 V900 H0Z" fill="#4a5a50"/>' + f'<path d="M0 640 Q600 600 1100 650 T1600 630 V900 H0Z" fill="#3a4a40"/>'
    b += "".join(circ(r.randint(0, 1600), r.randint(40, 300), 2.4, "#f1e6cc", .6) for _ in range(12))
    b += birch(150, 640, 420, 190, .8, 11).replace("#8aa84a", "#a0884a") + birch(1460, 650, 380, 170, .7, 12).replace("#8aa84a", "#a0884a") + birch(300, 620, 300, 140, .6, 13).replace("#8aa84a", "#8a7a4a")
    # white chapel with a green roof and a cross, the mother's grave; and Natalya Savishna's mound with the black railing
    b += rect(930, 400, 250, 250, "#e8e0cc") + f'<path d="M910 410 L1055 300 L1200 410Z" fill="#5a7a5a"/>' + rect(1020, 480, 70, 170, "#6a5a4a") + f'<path d="M1020 480 q35 -40 70 0Z" fill="#6a5a4a"/>' + rect(1049, 230, 12, 90, "#c9a050") + rect(1030, 252, 50, 10, "#c9a050") + f'<path d="M1049 230 l6 -22 l6 22Z" fill="#c9a050"/>' + pane(960, 450, 40, 70, "#f0c070", "#6a5a4a", cross=False)
    b += f'<path d="M520 740 Q700 690 880 740 L860 770 Q700 800 540 770Z" fill="#5a6a46"/>' + "".join(f'<path d="M{x} 730 q4 -40 -4 -64 M{x} 730 q14 -30 22 -50 M{x} 730 q-16 -24 -26 -40" stroke="#5a7a3a" stroke-width="5" fill="none"/>' for x in (600, 700, 790))
    b += "".join(rect(480 + i * 40, 640, 10, 140, "#14121a") + f'<path d="M{480+i*40} 640 l5 -16 l5 16Z" fill="#14121a"/>' for i in range(11)) + rect(470, 690, 420, 10, "#14121a") + rect(470, 742, 420, 10, "#14121a")
    b += human(380, 860, 1.7, "man", "#2e3a52", hair="#6b4a2f", trou="#2a2a34", turn=0, arms=((-24, -135, -30, -92), (24, -135, 30, -92)))
    b += leaves(r, 22) + f'<path d="M0 880 Q500 820 1000 880 T1600 860 V900 H0Z" fill="#2a3a30"/>'
    return svg(b, d)


FILES = {"23a_supper": a23a_supper, "23b_grossvater": a23b_dance, "23c_corridor": a23c_corridor, "24a_in_bed": a24a_bed,
         "25a_news": a25a_news, "25b_letter": a25b_letter, "25c_night_writing": a25c_night_writing,
         "26a_arrival": a26a_arrival, "26b_sickroom": a26b_sickroom, "27a_night_coffin": a27a_night_coffin, "27b_funeral": a27b_funeral,
         "28a_same_house": a28a_same_house, "28b_nurse_room": a28b_nurse_room, "28c_sugar": a28c_sugar, "28d_grandmother": a28d_grandmother,
         "28e_empty_house": a28e_empty_house, "28f_grave": a28f_grave}

if __name__ == "__main__":
    for n, fn in FILES.items():
        open(f"{OUT}/{n}.svg", "w", encoding="utf-8").write(fn()); print("wrote", n)
