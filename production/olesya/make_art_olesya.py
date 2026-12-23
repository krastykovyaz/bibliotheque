#!/usr/bin/env python3
"""Illustrations and cover for "Olesya" (Kuprin) as SVG, in the flat style of the other books (helpers of poor-folk and the-overcoat).
Palette: Polesye pine forest (deep greens), marsh, snow and thaw, warm hut light, birch white, and the one colour that matters:
Olesya's red (skirt, kerchief, string of red beads). Run in this folder: python3 make_art_olesya.py [name ...]"""
import random, math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "poor-folk"))
import make_art as _pf
from make_art2 import candle, paper, table, WOOD, DWOOD
_GN = [0]


def glow(x, y, r=300, a=.2):
    """a soft light pool (radial gradient)"""
    _GN[0] += 1; i = f'g{_GN[0]}'
    return (f'<radialGradient id="{i}"><stop offset="0" stop-color="#f4d27a" stop-opacity="{min(.9, a*2.4):.2f}"/><stop offset="1" stop-color="#f4d27a" stop-opacity="0"/></radialGradient>'
            f'<circle cx="{x}" cy="{y}" r="{r}" fill="url(#{i})"/>')

svg, sky, stars, win, lamp = _pf.svg, _pf.sky, _pf.stars, _pf.win, _pf.lamp
PAPER, GOLD = _pf.PAPER, _pf.GOLD
OUT = "art"; os.makedirs(OUT, exist_ok=True)
INK, SNOW = "#10131d", "#e8eefc"
PINE, PINE2, PINED = "#1f3b2c", "#2c5238", "#13261d"
OLR, BEAD, SKIN, HAIR = "#b3302a", "#c4432e", "#e0bf9f", "#1d1612"
LOG, LOGD, STOVE = "#6a4a34", "#4a3224", "#d9cfb8"


def R(s): return random.Random(s)


def pine(x, base, h, col=PINE, snow=False):
    w = h * .22
    s = f'<rect x="{x-h*.02:.0f}" y="{base-h*.14:.0f}" width="{h*.04:.0f}" height="{h*.14:.0f}" fill="#3a2a22"/>'
    for i in range(4):
        y0 = base - h * .1 - i * h * .2; ww = w * (1 - i * .22)
        s += f'<polygon points="{x-ww:.0f},{y0:.0f} {x+ww:.0f},{y0:.0f} {x},{y0-h*.3:.0f}" fill="{col}"/>'
        if snow: s += f'<polygon points="{x-ww*.5:.0f},{y0-h*.1:.0f} {x+ww*.5:.0f},{y0-h*.1:.0f} {x},{y0-h*.3:.0f}" fill="{SNOW}" opacity=".85"/>'
    return s


def birch(x, base, h, leaf="#7e9a56"):
    s = f'<rect x="{x-7}" y="{base-h}" width="14" height="{h}" fill="#e6e2d6"/>' + "".join(f'<rect x="{x-7}" y="{base-h*k:.0f}" width="14" height="5" fill="#2a2a2a" opacity=".7"/>' for k in (.2, .45, .62, .8))
    return s + f'<ellipse cx="{x}" cy="{base-h-30}" rx="{h*.2:.0f}" ry="{h*.17:.0f}" fill="{leaf}" opacity=".9"/>'


def forest(seed, c1, c2, ground, n=14, snow=False, y0=650, col=PINE, far="#34503f", fog=False):
    r = R(seed); d, b = sky(c1, c2)
    b += "".join(pine(r.randint(-40, 1640), y0 - 30, r.randint(220, 330), far, snow) for _ in range(n))
    if fog: b += f'<rect y="{y0-160}" width="1600" height="200" fill="#dfe6ee" opacity=".18"/>'
    b += f'<rect y="{y0}" width="1600" height="{900-y0}" fill="{ground}"/>'
    b += "".join(pine(r.randint(-40, 1640), y0 + r.randint(0, 50), r.randint(420, 620), col, snow) for _ in range(max(3, n // 3)))
    return d, b


def ground_snow(y=700, dark="#c4cee4", col="#e0e6f4"): return f'<rect y="{y}" width="1600" height="{900-y}" fill="{col}"/><path d="M0 {y+20} Q400 {y-18} 900 {y+20} T1600 {y+10} L1600 {y+70} L0 {y+70} Z" fill="{dark}"/>'


def flakes(r, n, op=.8): return "".join(f'<circle cx="{r.randint(0,1600)}" cy="{r.randint(0,900)}" r="{r.uniform(2,5):.1f}" fill="#fff" opacity="{op}"/>' for _ in range(n))


def olesya(x, y, s=1.0, skirt=OLR, blouse=PAPER, scarf=None, beads=True, bundle=None):
    g = f'<g transform="translate({x} {y}) scale({s})"><rect x="-13" y="-34" width="10" height="34" fill="{SKIN}"/><rect x="4" y="-34" width="10" height="34" fill="{SKIN}"/>'
    g += f'<path d="M-40 -28 L-24 -120 L24 -120 L42 -28 Z" fill="{skirt}"/><path d="M-30 -60 L30 -60" stroke="#00000033" stroke-width="3"/>'
    g += f'<path d="M-26 -118 Q-30 -170 0 -178 Q30 -170 26 -118 Z" fill="{blouse}"/><path d="M-26 -150 L-44 -100 M26 -150 L44 -100" stroke="{blouse}" stroke-width="14" stroke-linecap="round"/>'
    g += f'<path d="M-20 -196 Q-30 -160 -18 -134 L18 -134 Q30 -160 20 -196 Z" fill="{HAIR}"/><circle cx="0" cy="-194" r="16" fill="{SKIN}"/>'
    g += f'<path d="M-17 -200 Q0 -218 17 -200 Q8 -204 0 -203 Q-8 -204 -17 -200Z" fill="{HAIR}"/>'
    if scarf: g += f'<path d="M-20 -196 Q0 -222 20 -196 L22 -172 Q0 -186 -22 -172Z" fill="{scarf}"/>'
    if beads: g += "".join(f'<circle cx="{-9+i*3.6:.1f}" cy="{-176+abs(i-2.5)*-1.5:.1f}" r="2.8" fill="{BEAD}"/>' for i in range(6))
    if bundle: g += bundle
    return g + '</g>'


def granny(x, y, s=1.0, bend=True):
    g = f'<g transform="translate({x} {y}) scale({s})"><rect x="-12" y="-26" width="9" height="26" fill="#2a1d1a"/><rect x="4" y="-26" width="9" height="26" fill="#2a1d1a"/>'
    g += f'<path d="M-34 -24 L-24 -100 Q0 -118 28 -100 L36 -24 Z" fill="#5a4a3c"/><path d="M-22 -100 Q-30 -130 -6 -140 Q22 -134 22 -100 Z" fill="#6e6a60"/>'
    g += f'<circle cx="0" cy="-146" r="15" fill="#c9a888"/><path d="M-18 -152 Q0 -176 18 -152 L20 -136 Q0 -150 -20 -136Z" fill="#8a8680"/><path d="M-3 -146 l-8 12 l10 -2z" fill="#b08868"/>'
    g += '<path d="M30 -110 L52 -30" stroke="#3a2a22" stroke-width="6"/>' if bend else ""
    return g + '</g>'


def man(x, y, s=1.0, coat="#2a2e36", cap=True, beard=False, gun=False, fur=False, headc="#d4b08e"):
    g = f'<g transform="translate({x} {y}) scale({s})"><rect x="-17" y="-34" width="13" height="34" fill="#2a1d1a"/><rect x="4" y="-34" width="13" height="34" fill="#2a1d1a"/>'
    g += f'<path d="M-28 -34 L-22 -120 Q0 -132 22 -120 L30 -34 Z" fill="{coat}"/><path d="M-24 -116 L-44 -66 M24 -116 L44 -66" stroke="{coat}" stroke-width="16" stroke-linecap="round"/>'
    if fur: g += '<path d="M-24 -120 Q0 -108 24 -120 L22 -104 Q0 -92 -22 -104Z" fill="#c9b8a0"/>'
    g += f'<circle cx="0" cy="-138" r="15" fill="{headc}"/>'
    if beard: g += '<path d="M-14 -138 Q0 -108 14 -138 Q0 -126 -14 -138Z" fill="#14100e"/>'
    if cap: g += f'<rect x="-17" y="-156" width="34" height="9" fill="{INK}"/><path d="M-15 -156 Q0 -168 15 -156Z" fill="{INK}"/>'
    if gun: g += '<path d="M30 -122 L62 -20 M30 -122 L26 -150" stroke="#2a1d1a" stroke-width="5"/>'
    return g + '</g>'


def hut(x, y, s=1.0, lit=False, tilt=0, snow=False, stilts=True):
    """the cabin on hen's legs: low log house on piles, thatch roof, one slumped side; y is the ground line"""
    g = f'<g transform="translate({x} {y}) scale({s}) rotate({tilt})">'
    if stilts: g += "".join(f'<rect x="{px}" y="-70" width="14" height="70" fill="#2e211a"/>' for px in (-150, -60, 50, 140))
    g += f'<rect x="-180" y="-230" width="360" height="170" fill="{LOG}"/>' + "".join(f'<rect x="-180" y="{-230+k*28}" width="360" height="3" fill="{LOGD}"/>' for k in range(1, 6))
    g += f'<polygon points="-215,-226 215,-226 150,-330 -150,-330" fill="#8a7a46"/>' + (f'<polygon points="-215,-226 215,-226 190,-246 -190,-246" fill="{SNOW}" opacity=".9"/>' if snow else "")
    g += f'<rect x="-120" y="-190" width="70" height="60" fill="{GOLD if lit else "#2a3148"}" stroke="#2a1d1a" stroke-width="6"/><rect x="40" y="-200" width="60" height="140" fill="#3a281e"/>'
    g += f'<rect x="-210" y="-70" width="70" height="8" fill="#2e211a"/>'
    return g + '</g>'


def hut_in(night=False, lit_win=True, stove=True, herbs=True):
    """the inside of the hut: log wall, earth floor, whitewashed stove, a small window"""
    d, b = sky("#3a2a20", "#4a3626")
    b += "".join(f'<rect y="{k*70}" width="1600" height="4" fill="{LOGD}" opacity=".7"/>' for k in range(0, 10))
    b += f'<rect y="680" width="1600" height="220" fill="#2a1d16"/>'
    if stove: b += f'<rect x="40" y="250" width="460" height="450" fill="{STOVE}"/><path d="M40 250 Q270 190 500 250Z" fill="#cfc4aa"/><rect x="120" y="470" width="150" height="110" rx="55" fill="#1a1210"/><rect x="40" y="690" width="460" height="14" fill="#8a7a62"/>'
    b += win(1180, 150, 200, 260, lit_win and not night)
    if night: b += '<rect x="1180" y="150" width="200" height="260" fill="#1c2540" opacity=".9"/>' + win(1180, 150, 200, 260, False)
    if herbs:
        for k, xx in enumerate((620, 700, 790, 900, 1010)):
            b += f'<path d="M{xx} 70 L{xx} 120" stroke="#3a2a1c" stroke-width="3"/><path d="M{xx-14} 120 L{xx+14} 120 L{xx+8} 200 L{xx-8} 200Z" fill="{["#7e8a4a","#a0a05a","#6a8a4a","#8a9a5a","#7a8040"][k]}"/>'
    return d, b


def bench(x, y, w=420): return f'<rect x="{x}" y="{y}" width="{w}" height="22" fill="#5a3e2c"/><rect x="{x+30}" y="{y+22}" width="16" height="{900-y-22}" fill="#3a281e"/><rect x="{x+w-46}" y="{y+22}" width="16" height="{900-y-22}" fill="#3a281e"/>'


def moon(x, y, r=90, a=.95): return f'<circle cx="{x}" cy="{y}" r="{r*2.2:.0f}" fill="#fff4d8" opacity=".08"/><circle cx="{x}" cy="{y}" r="{r*1.4:.0f}" fill="#fff4d8" opacity=".12"/><circle cx="{x}" cy="{y}" r="{r}" fill="#fff4d8" opacity="{a}"/>'


def rain(r, n=170, op=.35): return "".join(f'<path d="M{x} {y} l-8 36" stroke="#c9d4ea" stroke-width="2" opacity="{op}"/>' for x, y in ((r.randint(0, 1600), r.randint(0, 900)) for _ in range(n)))


def grass(r, y, n=120, col="#5c7048"): return "".join(f'<path d="M{x} {yy} l{r.randint(-6,6)} -{r.randint(14,34)}" stroke="{col}" stroke-width="3"/>' for x, yy in ((r.randint(0, 1600), y + r.randint(0, 200)) for _ in range(n)))


def wicker_cart(x, y, s=1.0):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-80 -60 L80 -60 L66 -130 L-66 -130Z" fill="#8a6a44"/>' + "".join(f'<path d="M{k} -130 L{k} -60" stroke="#5a4028" stroke-width="3"/>' for k in range(-60, 70, 20)) +
            '<circle cx="-56" cy="-30" r="34" fill="none" stroke="#2a1d16" stroke-width="8"/><circle cx="56" cy="-30" r="34" fill="none" stroke="#2a1d16" stroke-width="8"/><path d="M80 -90 L190 -70" stroke="#3a2a1c" stroke-width="7"/></g>')


def horse(x, y, s=1.0, col="#7a7a7e", spots=False):
    g = f'<g transform="translate({x} {y}) scale({s})"><rect x="-70" y="-60" width="14" height="60" fill="{col}"/><rect x="-40" y="-60" width="14" height="60" fill="{col}"/><rect x="42" y="-60" width="14" height="60" fill="{col}"/><rect x="70" y="-60" width="14" height="60" fill="{col}"/>'
    g += f'<ellipse cx="0" cy="-92" rx="92" ry="42" fill="{col}"/><path d="M70 -110 L108 -170 L132 -158 L102 -94Z" fill="{col}"/><ellipse cx="126" cy="-160" rx="28" ry="16" fill="{col}" transform="rotate(-20 126 -160)"/>'
    g += '<path d="M84 -120 L100 -168 L108 -164 L96 -112Z" fill="#2a2a2e"/><path d="M-90 -100 Q-120 -70 -108 -30" stroke="#2a2a2e" stroke-width="8" fill="none"/><circle cx="126" cy="-166" r="3" fill="#10131d"/>'
    if spots: g += '<circle cx="-30" cy="-100" r="12" fill="#d8d8dc"/><circle cx="-60" cy="-84" r="9" fill="#2a2a2e"/><circle cx="-10" cy="-78" r="8" fill="#d8d8dc"/>'
    return g + '</g>'


def beads(x, y, s=1.0, rot=0): return f'<g transform="translate({x} {y}) scale({s}) rotate({rot})">' + "".join(f'<circle cx="{k*34:.0f}" cy="{(abs(k)**2)*3:.0f}" r="15" fill="{BEAD}"/><circle cx="{k*34-4:.0f}" cy="{(abs(k)**2)*3-5:.0f}" r="4" fill="#e8a090" opacity=".7"/>' for k in range(-7, 8)) + '</g>'


# ================= Part I: The Forester's Lessons =================
def a1_stove():
    d, b = sky("#2a2230", "#3a2c30"); r = R(1)
    b += '<rect y="660" width="1600" height="240" fill="#2a1d1c"/>' + "".join(f'<rect y="{k*80}" width="1600" height="3" fill="#00000030"/>' for k in range(9))
    b += win(1120, 120, 280, 360, False) + flakes(R(2), 40, .5).replace('cx="', 'cx="').replace('r="', 'r="')
    b += f'<rect x="1120" y="120" width="280" height="360" fill="#9fb0d0" opacity=".25"/>' + win(1120, 120, 280, 360, False)
    b += f'<rect x="120" y="280" width="420" height="400" fill="{STOVE}"/><rect x="200" y="470" width="150" height="130" rx="60" fill="#1a1210"/>' + glow(275, 560, 360, .3) + f'<path d="M230 600 q20 -60 45 -90 q25 30 45 90Z" fill="{GOLD}"/>'
    b += f'<g transform="translate(330 690) scale(1.9)">' + man(0, 0, 1, "#4a3a2c", False, True, False, True)[0:0] + '</g>'
    b += man(330, 690, 1.8, "#5a4630", False, True) + f'<rect x="420" y="640" width="150" height="50" fill="#6a4a30" transform="rotate(-8 420 640)"/>'
    b += man(900, 690, 2.0, "#26303a", False) + glow(780, 500, 400, .18)
    return svg(b, d)


def a1_village():
    r = R(3); d, b = sky("#8a98b8", "#c9d2e2")
    b += ground_snow(560, "#cfd6e6", "#e6ebf6") + f'<rect y="760" width="1600" height="140" fill="#d8dfee"/>'
    for x, y, s in ((200, 560, 1.0), (620, 540, .8), (1080, 560, 1.1), (1420, 520, .7)): b += hut(x, y, s, False, 0, True, False)
    b += "".join(f'<rect x="{x}" y="{y-150}" width="8" height="150" fill="#3a2a22"/><path d="M{x+4} {y-150} l-30 -40 M{x+4} {y-130} l36 -34" stroke="#3a2a22" stroke-width="5"/>' for x, y in ((420, 600), (900, 590), (1300, 610)))
    b += man(520, 840, 1.8, "#6a5a48", True, True, False, True)[:0] + "".join(man(x, 840, s, "#6a5a48", False) for x, s in ((470, 1.5), (760, 1.7), (1010, 1.6)))
    b += f'<path d="M0 780 Q500 760 1000 790 T1600 780" stroke="#c4cee4" stroke-width="4" fill="none"/>' + flakes(r, 40, .6)
    return svg(b, d)


def a1_patient():
    d, b = hut_in(False, True, True, True)
    b += table(540, 540, 1180) + glow(840, 520, 300, .25)
    b += "".join(f'<rect x="{x}" y="{440+i%2*8}" width="34" height="80" rx="6" fill="{c}"/><rect x="{x+9}" y="{420+i%2*8}" width="16" height="24" fill="#d9cfb8"/>' for i, (x, c) in enumerate(((720, "#4a6a5a"), (780, "#8a5a2a"), (840, "#d9cfb8"), (900, "#6a3a32"))))
    b += f'<ellipse cx="1010" cy="522" rx="26" ry="18" fill="#e8dcc0"/><ellipse cx="1050" cy="528" rx="26" ry="18" fill="#e8dcc0"/>'
    b += granny(1260, 880, 2.0, False) + man(420, 880, 2.1, "#262a30", False)
    return svg(b, d)


def a1_lesson():
    d, b = sky("#1c1a26", "#2c2430"); b += '<rect y="680" width="1600" height="220" fill="#2a1d1c"/>' + win(1200, 100, 260, 340, False)
    b += table(600, 360, 1200) + glow(800, 560, 420, .3) + candle(760, 600, 100)
    b += paper(900, 590, 220, 20, -3) + f'<path d="M870 588 q20 -14 34 0 q-10 14 -34 0z" fill="#10131d"/>'
    b += man(1020, 890, 2.2, "#1e2430", False)[:0] + man(980, 600, 2.3, "#3a2c20", False, True)[:0]
    b += f'<g fill="#3a2c20"><path d="M720 600 Q720 440 860 420 Q980 430 990 520 L1010 600Z"/><circle cx="880" cy="390" r="46"/></g><path d="M870 340 Q880 320 910 336 L904 360Z" fill="#14100e"/><path d="M850 420 Q880 470 920 420" stroke="#14100e" stroke-width="18" fill="none"/>'
    b += f'<path d="M980 520 L920 590" stroke="#3a2c20" stroke-width="26" stroke-linecap="round"/>' + man(430, 890, 2.2, "#1e2430", False)
    return svg(b, d)


# ================= Part II =================
def a2_empty_house():
    r = R(5); d, b = sky("#15161f", "#2a2430")
    b += pine(120, 860, 520, PINED, True) + pine(1500, 860, 560, PINED, True) + pine(260, 880, 380, PINE, True)
    b += ground_snow(760, "#9aa6c2", "#b8c2da")
    b += f'<rect x="360" y="260" width="880" height="500" fill="#3a3040"/><polygon points="330,264 1270,264 1130,150 470,150" fill="#2a2230"/>'
    for i in range(2):
        for j in range(6): b += win(410 + j * 140, 320 + i * 190, 80, 110, (i, j) == (1, 2))
    b += glow(690, 650, 260, .3) + f'<rect x="760" y="640" width="90" height="120" fill="#1a1620"/>'
    b += "".join(f'<path d="M{x} {y} l{r.randint(40,90)} {r.randint(10,30)}" stroke="#e8eefc" stroke-width="3" opacity=".5"/>' for x, y in ((r.randint(0, 1600), r.randint(0, 800)) for _ in range(90)))
    return svg(b, d)


def a2_stove_talk():
    d, b = sky("#15161f", "#2a2430"); b += '<rect y="650" width="1600" height="250" fill="#241c1c"/>'
    b += f'<rect x="1080" y="260" width="400" height="400" fill="{STOVE}" opacity=".9"/><rect x="1150" y="440" width="140" height="120" rx="55" fill="#1a1210"/>' + glow(1220, 520, 380, .3)
    b += f'<rect x="300" y="470" width="14" height="180" fill="#6a4a30"/><path d="M260 470 L354 470 L340 410 L274 410Z" fill="#3c7048"/>' + glow(307, 430, 260, .22) + '<rect x="290" y="636" width="34" height="14" fill="#6a4a30"/>'
    b += man(1030, 700, 2.0, "#5a4630", False, True) + man(600, 880, 2.2, "#262a30", False)
    b += f'<rect x="160" y="60" width="230" height="300" fill="#26202c"/><rect x="176" y="76" width="198" height="268" fill="#3a3040"/><circle cx="275" cy="190" r="50" fill="#5a4a50"/>'
    return svg(b, d)


def a2_witch_driven():
    r = R(6); d, b = forest(6, "#dfe6ee", "#f0f2f6", "#e6ebf6", 12, True, 640, PINE, "#6f8a7a")
    b += f'<polygon points="140,720 300,720 360,640 200,640" fill="#6a5a46"/><path d="M180 650 l-40 -30 M260 700 l50 -20 M220 680 l-10 -50" stroke="#3a2a22" stroke-width="6"/>'
    b += granny(1000, 770, 2.0) + person_small(1080, 780, 1.2, "#6a4a58") + "".join(man(x, 860, 1.6, "#4a4a58", True) for x in (320, 480, 640))
    b += "".join(f'<path d="M{x+30} {830-j} L{x+60} {700-j}" stroke="#3a2a22" stroke-width="6"/>' for x, j in ((320, 0), (480, 10), (640, 0)))
    b += flakes(r, 30, .6)
    return svg(b, d)


def person_small(x, y, s, col): return f'<g transform="translate({x} {y}) scale({s})"><path d="M-22 -26 L-16 -100 Q0 -112 16 -100 L22 -26Z" fill="{col}"/><circle cx="0" cy="-118" r="14" fill="{SKIN}"/><path d="M-14 -126 Q0 -142 14 -126Z" fill="{HAIR}"/></g>'


# ================= Part III: The Cabin on Hen's Legs =================
def a3_morning_guns():
    d, b = sky("#8a8fa8", "#c9c4cc"); b += '<rect y="650" width="1600" height="250" fill="#3a2a22"/>' + win(1100, 90, 320, 420, True)
    b += f'<rect x="1100" y="90" width="320" height="420" fill="#fff0c0" opacity=".5"/>' + win(1100, 90, 320, 420, True)
    b += table(560, 300, 1000) + f'<path d="M380 540 L900 520" stroke="#2a1d16" stroke-width="12"/><path d="M380 548 L900 528" stroke="#8a8a90" stroke-width="5"/><rect x="330" y="520" width="80" height="34" fill="#6a4a30"/>'
    b += "".join(f'<path d="M{x} 520 l30 8" stroke="#a8a8b0" stroke-width="6"/>' for x in (500, 640, 780)) + man(1000, 880, 2.1, "#5a4630", False, True)
    b += f'<path d="M120 80 L120 400" stroke="#2a1d16" stroke-width="6"/><path d="M120 120 Q220 120 220 220" stroke="#2a1d16" stroke-width="5" fill="none"/>'
    return svg(b, d)


def a3_snow_forest():
    r = R(8); d, b = forest(8, "#f6c9b0", "#e6d2e0", "#f0e8f2", 16, True, 640, "#2f4a3a", "#6a8a7a")
    b += f'<path d="M0 760 Q500 700 1000 760 T1600 740 L1600 900 L0 900Z" fill="#f2eaf4"/>' + "".join(f'<ellipse cx="{x}" cy="{y}" rx="6" ry="3" fill="#b8a8c8"/><ellipse cx="{x+14}" cy="{y}" rx="6" ry="3" fill="#b8a8c8"/>' for x, y in ((200 + k * 90, 800 + (k % 3) * 6) for k in range(10)))
    b += f'<g transform="translate(1180 780)"><ellipse cx="0" cy="-30" rx="46" ry="26" fill="#a8a09a"/><ellipse cx="46" cy="-52" rx="16" ry="20" fill="#a8a09a"/><path d="M44 -66 L26 -118 M54 -66 L56 -120" stroke="#a8a09a" stroke-width="9" stroke-linecap="round"/></g>'
    b += man(360, 860, 2.0, "#3a3a44", True, False, True)
    return svg(b, d)


def a3_lost_marsh():
    r = R(9); d, b = sky("#cfd6e2", "#e8ecf2")
    b += "".join(pine(r.randint(0, 1600), 470, r.randint(160, 240), "#46604f", True) for _ in range(14)) + f'<rect y="470" width="1600" height="430" fill="#e6ebf4"/>'
    b += "".join(f'<ellipse cx="{r.randint(60,1540)}" cy="{r.randint(520,860)}" rx="{r.randint(40,110)}" ry="{r.randint(12,26)}" fill="#6a6a4a"/><ellipse cx="{r.randint(60,1540)}" cy="{r.randint(560,860)}" rx="{r.randint(60,160)}" ry="{r.randint(14,30)}" fill="#7e8aa8" opacity=".5"/>' for _ in range(12))
    b += f'<g transform="translate(900 700)"><rect x="-190" y="-110" width="130" height="90" fill="{LOG}"/><polygon points="-210,-108 -40,-108 -70,-180 -180,-180" fill="#8a7a46"/></g>' if False else ""
    b += man(520, 760, 2.1, "#2e2e36", True, False, True) + f'<ellipse cx="520" cy="776" rx="70" ry="14" fill="#6a7a98" opacity=".7"/>' + hut(1240, 520, .35, False, 0, True)
    return svg(b, d)


def a3_hut_ext():
    r = R(10); d, b = sky("#cfd8e4", "#eef0f4"); b += "".join(pine(x, 600, h, "#3c5646", True) for x, h in ((70, 420), (330, 360), (1330, 400), (1540, 460)))
    b += f'<rect y="600" width="1600" height="300" fill="#e6ebf4"/>' + "".join(f'<ellipse cx="{r.randint(60,1540)}" cy="{r.randint(640,880)}" rx="{r.randint(40,100)}" ry="14" fill="#7a7a5a" opacity=".6"/>' for _ in range(8))
    b += hut(800, 640, 2.2, False, 2.5, True) + f'<path d="M800 640 q-80 100 -200 150 M800 640 q60 90 160 140" stroke="#c4ccdc" stroke-width="6" fill="none"/>'
    b += f'<path d="M650 340 q-6 40 20 54" stroke="#6a6a6a" stroke-width="8" fill="none"/>' + olesya(1180, 800, 1.3)[:0]
    return svg(b, d)


def a3_hut_int():
    d, b = hut_in(False, True, True, True)
    b += f'<ellipse cx="660" cy="720" rx="260" ry="26" fill="#1a1210" opacity=".5"/>' + "".join(f'<path d="M{x} {y} l{a} 10" stroke="#e8e0cc" stroke-width="4"/>' for x, y, a in ((540, 740, 30), (640, 760, -26), (700, 730, 20), (800, 770, 34), (600, 700, -22)))
    b += f'<ellipse cx="660" cy="740" rx="70" ry="30" fill="#e8e0cc"/>' + granny(640, 760, 2.4, False)
    b += f'<g transform="translate(360 240)"><ellipse cx="0" cy="0" rx="34" ry="18" fill="#4a4034"/><circle cx="28" cy="-8" r="10" fill="#4a4034"/><path d="M38 -8 l14 3 l-14 3z" fill="#c9a050"/></g><g transform="translate(450 250)"><ellipse cx="0" cy="0" rx="34" ry="18" fill="#52483a"/><circle cx="28" cy="-8" r="10" fill="#52483a"/><path d="M38 -8 l14 3 l-14 3z" fill="#c9a050"/></g>'
    b += man(1180, 890, 2.1, "#2e2e36", True, False, True)
    return svg(b, d)


def a3_cards():
    d, b = hut_in(False, True, False, False); b += table(540, 380, 1000) + glow(880, 520, 300, .25)
    b += "".join(f'<rect x="{880+math.cos(k*math.pi/4)*130-24:.0f}" y="{500+math.sin(k*math.pi/4)*60-34:.0f}" width="48" height="68" rx="4" fill="#d9c9a0" transform="rotate({k*45} {880+math.cos(k*math.pi/4)*130:.0f} {500+math.sin(k*math.pi/4)*60:.0f})"/>' for k in range(8))
    b += f'<rect x="856" y="466" width="48" height="68" rx="4" fill="#cfbe92"/>' + granny(520, 890, 2.3, False) + man(1250, 890, 2.1, "#2e2e36", True)
    b += f'<path d="M580 600 L760 560" stroke="#c9a888" stroke-width="22" stroke-linecap="round"/>'
    return svg(b, d)


def a3_olesya_enters():
    d, b = hut_in(False, False, True, True)
    b += f'<rect x="700" y="120" width="420" height="640" fill="#f2f6ff"/><rect x="700" y="120" width="420" height="640" fill="none" stroke="#2a1d16" stroke-width="14"/>' + f'<rect x="700" y="740" width="420" height="30" fill="#e0e6f2"/>'
    b += olesya(910, 770, 3.0, OLR, PAPER, None, True) + f'<rect x="860" y="540" width="100" height="70" fill="#d8cdb0" opacity=".0"/>'
    b += "".join(f'<ellipse cx="{x}" cy="{y}" rx="20" ry="13" fill="#8a7a62"/><circle cx="{x+15}" cy="{y-8}" r="8" fill="#8a7a62"/><circle cx="{x+19}" cy="{y-9}" r="2" fill="#10131d"/><circle cx="{x+13}" cy="{y-2}" r="3" fill="#c4432e"/>' for x, y in ((880, 574), (922, 580), (960, 572)))
    b += granny(330, 890, 2.1, False)
    return svg(b, d)


def a3_path_fence():
    r = R(11); d, b = forest(11, "#cfd8e4", "#eef0f4", "#e6ebf4", 12, True, 600, "#35503f", "#6a8a7a")
    b += f'<path d="M700 900 L760 600" stroke="#c8d0e0" stroke-width="40" fill="none"/>' + "".join(f'<rect x="{x}" y="640" width="10" height="120" fill="#6a5a46"/><path d="M{x-40} 680 Q{x+5} 660 {x+50} 680 M{x-40} 720 Q{x+5} 700 {x+50} 720" stroke="#8a7a5a" stroke-width="8" fill="none"/>' for x in range(160, 560, 60))
    b += olesya(640, 880, 3.0) + man(1060, 880, 2.6, "#2e2e36", True, False, True)
    return svg(b, d)


def a3_red_skirt():
    r = R(12); d, b = sky("#e8d2c4", "#f2eef0"); b += "".join(pine(x, 520, h, "#3c5646", True) for x, h in ((60, 400), (260, 330), (1200, 380), (1480, 420))) + f'<rect y="520" width="1600" height="380" fill="#f0f2fa"/>'
    b += hut(780, 560, .8, False, 2.5, True) + f'<rect x="716" y="500" width="14" height="40" fill="{OLR}"/><circle cx="722" cy="486" r="9" fill="{HAIR}"/>'
    b += f'<path d="M780 600 Q700 800 400 900" stroke="#c4ccdc" stroke-width="30" fill="none"/>' + man(300, 890, 2.6, "#2e2e36", True, False, True) + flakes(r, 30, .5)
    return svg(b, d)


# ================= Part IV: The Cards =================
def a4_spring_village():
    r = R(13); d, b = sky("#86b4e0", "#dce8f4")
    b += "".join(f'<ellipse cx="{x}" cy="{y}" rx="{w}" ry="{w*.4:.0f}" fill="#fff" opacity=".85"/>' for x, y, w in ((300, 160, 130), (760, 110, 100), (1240, 190, 150)))
    b += f'<rect y="520" width="1600" height="380" fill="#6a5a3c"/>' + "".join(hut(x, 560, s, False, 0, False, False) for x, s in ((260, 1.0), (760, .8), (1260, 1.1)))
    b += f'<path d="M0 740 Q400 700 800 760 T1600 740 L1600 820 Q1100 800 700 840 T0 810Z" fill="#7aa8d0"/><path d="M0 760 Q400 724 800 782 T1600 760" stroke="#e8f2fc" stroke-width="5" fill="none" opacity=".7"/>'
    b += "".join(f'<ellipse cx="{x}" cy="{y}" rx="{w}" ry="10" fill="#9cc4e8"/>' for x, y, w in ((300, 860, 160), (1100, 870, 200))) + "".join(f'<ellipse cx="{r.randint(100,1500)}" cy="{r.randint(600,700)}" rx="12" ry="8" fill="#5a3a22"/><path d="M{r.randint(100,1500)} 600 l8 -6" stroke="#5a3a22" stroke-width="3"/>' for _ in range(14))
    b += "".join(birch(x, 600, h) for x, h in ((100, 280), (1500, 320))) + "".join(f'<circle cx="{r.randint(60,1540)}" cy="{r.randint(300,520)}" r="6" fill="#4a3a2c"/>' for _ in range(16))
    return svg(b, d)


def a4_spinning():
    d, b = hut_in(False, True, True, True)
    b += f'<rect x="720" y="470" width="300" height="24" fill="#5a3e2c"/><rect x="740" y="494" width="16" height="200" fill="#3a281e"/><rect x="984" y="494" width="16" height="200" fill="#3a281e"/>'
    b += olesya(850, 480, 2.1) + f'<path d="M810 360 L760 300 M760 300 l-30 -40" stroke="#6a4a30" stroke-width="8"/><ellipse cx="722" cy="256" rx="30" ry="42" fill="#f0eadc"/><path d="M850 330 L830 470" stroke="#f0eadc" stroke-width="3"/><path d="M826 470 l8 40 l-12 0z" fill="#5a3e2c"/>'
    b += bench(1000, 700, 360).replace('y="700"', 'y="740"') if False else "" + f'<rect x="1020" y="760" width="190" height="20" fill="#5a3e2c"/><rect x="1040" y="780" width="12" height="120" fill="#3a281e"/><rect x="1180" y="780" width="12" height="120" fill="#3a281e"/>'
    b += man(1110, 780, 1.9, "#2e2e36", False) + granny(300, 880, 2.0, False)[:0] + granny(620, 870, 2.0, False)
    return svg(b, d)


def a4_cards_olesya():
    d, b = hut_in(False, True, False, True); b += glow(800, 500, 480, .22)
    b += bench(520, 640, 560) + olesya(760, 640, 2.8) + man(1160, 880, 2.5, "#2e2e36", False)[:0]
    b += f'<g transform="translate(1180 880)">' + "" + '</g>' + man(1180, 890, 2.5, "#2e2e36", False) + "".join(f'<rect x="{560+k*66}" y="580" width="48" height="66" rx="4" fill="#d9c9a0" transform="rotate({k*4-8} {584+k*66} 613)"/>' for k in range(4))
    return svg(b, d)


def a4_mill():
    r = R(15); d, b = sky("#18203a", "#4a3c4c"); b += stars(r, 40, 1600, 250) + moon(1240, 160, 60)
    b += f'<rect y="620" width="1600" height="280" fill="#10131d"/><path d="M0 660 Q400 640 800 670 T1600 650 L1600 900 L0 900Z" fill="#26324a"/>' + "".join(f'<path d="M{x} {y} h{w}" stroke="#8a9abf" stroke-width="3" opacity=".5"/>' for x, y, w in ((200, 700, 140), (600, 740, 200), (1000, 710, 170)))
    b += f'<rect x="500" y="360" width="460" height="300" fill="#4a3a34"/><polygon points="470,364 990,364 840,230 620,230" fill="#2a2024"/><rect x="900" y="400" width="60" height="260" fill="#3a2a26"/>'
    b += f'<circle cx="1000" cy="560" r="130" fill="none" stroke="#2a1d1a" stroke-width="16"/>' + "".join(f'<path d="M1000 560 L{1000+math.cos(k*math.pi/4)*130:.0f} {560+math.sin(k*math.pi/4)*130:.0f}" stroke="#2a1d1a" stroke-width="10"/>' for k in range(8))
    b += win(580, 440, 90, 110, True) + f'<path d="M740 364 L740 460" stroke="#c9b8a0" stroke-width="5"/><path d="M730 460 q10 14 20 0" stroke="#c9b8a0" stroke-width="5" fill="none"/>'
    b += pine(160, 700, 420, PINED) + pine(1480, 700, 380, PINED)
    return svg(b, d)


def a4_horse_thief():
    r = R(16); d, b = sky("#10131d", "#2c2c3c"); b += stars(r, 30, 1600, 300)
    b += f'<rect y="700" width="1600" height="200" fill="#1a1a22"/>' + hut(1300, 700, 1.3, True, 0, False, False)
    b += horse(520, 800, 1.5, "#4a4a52")
    for x in (820, 960, 1080, 1180): b += man(x, 850, 1.6, "#1a1a22", True, False, False) + f'<path d="M{x+30} 760 L{x+56} 640" stroke="#3a2a22" stroke-width="7"/>'
    b += "".join(f'<circle cx="{x}" cy="{y}" r="5" fill="#ffd27a"/>' for x, y in ((870, 726), (1040, 702))) + glow(870, 726, 140, .3) + glow(1040, 702, 140, .3)
    return svg(b, d)


def a4_horror():
    d, b = sky("#10131d", "#24202c")
    b += f'<path d="M520 900 Q540 560 800 520 Q1060 560 1080 900Z" fill="{PAPER}" opacity=".95"/><path d="M560 900 Q500 600 640 420 Q800 330 960 420 Q1100 600 1040 900 L980 900 Q1000 560 800 470 Q600 560 620 900Z" fill="{HAIR}"/>'
    b += f'<ellipse cx="800" cy="520" rx="170" ry="210" fill="{SKIN}"/><path d="M630 440 Q800 330 970 440 Q900 420 800 410 Q700 420 630 440Z" fill="{HAIR}"/>'
    b += '<path d="M690 470 Q730 450 770 470 M830 470 Q870 450 910 470" stroke="#14100e" stroke-width="10" fill="none"/>' + "".join(f'<ellipse cx="{x}" cy="520" rx="34" ry="26" fill="#fff"/><circle cx="{x}" cy="520" r="20" fill="#14100e"/><circle cx="{x+6}" cy="514" r="6" fill="#fff"/>' for x in (730, 870))
    b += '<path d="M770 580 q30 10 60 0" stroke="#14100e" stroke-width="7" fill="none"/><path d="M750 650 Q800 690 850 650" stroke="#8a4a3a" stroke-width="12" fill="none"/>' + beads(800, 760, .8)[:0]
    b += "".join(f'<circle cx="{800+(k-3)*34}" cy="{780+abs(k-3)**2*5}" r="13" fill="{BEAD}"/>' for k in range(7))
    return svg(b, d)


# ================= Part V: The Charm =================
def a5_supper():
    d, b = hut_in(False, False, True, True); b += table(560, 420, 1180) + glow(840, 520, 340, .3)
    b += f'<rect x="520" y="548" width="500" height="14" fill="#f0eadc"/><path d="M520 548 l0 24 M1020 548 l0 24" stroke="#c9a050" stroke-width="5"/>'
    b += f'<ellipse cx="760" cy="500" rx="80" ry="34" fill="#2a1d16"/><rect x="680" y="470" width="160" height="70" fill="#2a1d16"/><path d="M730 450 q10 -30 0 -60 M770 450 q14 -30 0 -64 M810 450 q8 -30 0 -50" stroke="#e8e0d0" stroke-width="7" fill="none" opacity=".7"/>'
    b += granny(1200, 890, 2.3, False) + olesya(560, 890, 2.3) + man(900, 640, 0, "#000")[:0] + f'<rect x="1020" y="520" width="80" height="22" fill="#d8b878"/>'
    return svg(b, d)


def a5_forest_road():
    r = R(18); d, b = forest(18, "#e8905a", "#f6d890", "#2a2a1c", 18, False, 560, "#1f3b2c", "#3a5a3a")
    b += f'<path d="M520 900 L700 560 L900 560 L1180 900Z" fill="#4a3a28"/><path d="M640 880 L760 600 M980 880 L880 600" stroke="#f6d890" stroke-width="22" opacity=".6"/>' + grass(r, 640, 80, "#6a4a22")
    b += "".join(f'<ellipse cx="{x}" cy="{y}" rx="9" ry="14" fill="#9a7ac8"/><path d="M{x} {y+10} v22" stroke="#4a6a3a" stroke-width="3"/>' for x, y in ((300, 760), (360, 800), (1330, 770), (1250, 820), (230, 830)))
    b += man(780, 760, 1.9, "#2e2e36", False) + olesya(960, 770, 1.9, OLR, PAPER, "#b8302a")
    return svg(b, d)


def a5_knife():
    d, b = sky("#1c1a26", "#3a2c30")
    b += f'<path d="M0 560 Q500 500 1000 540 T1600 520 L1600 900 L0 900Z" fill="#c9a888"/><path d="M0 600 Q500 540 1000 580 T1600 560" stroke="#a88868" stroke-width="6" fill="none"/>'
    b += f'<path d="M400 780 Q700 500 1240 430" stroke="#d8b898" stroke-width="150" stroke-linecap="round" fill="none"/>' + f'<path d="M820 560 L1000 500" stroke="#c4432e" stroke-width="12" fill="none"/>'
    b += "".join(f'<path d="M{x} {y} q-6 30 0 40 q8 -10 0 -40" fill="#c4432e"/>' for x, y in ((880, 600), (900, 690), (860, 780)))
    b += f'<path d="M600 300 L880 520" stroke="#2a2a30" stroke-width="22"/><path d="M780 470 L890 548 L870 570 L760 490Z" fill="#c8ccd6"/><rect x="560" y="260" width="80" height="34" rx="10" fill="#5a3e2c" transform="rotate(40 600 280)"/>'
    b += f'<path d="M380 330 Q500 300 560 420 L500 440 Q470 380 400 380Z" fill="#e0bf9f"/>'
    return svg(b, d)


def a5_fall():
    r = R(20); d, b = forest(20, "#d8a878", "#f0d8a8", "#4a3a28", 14, False, 540, "#1f3b2c", "#3a5a3a")
    b += f'<path d="M420 900 L700 540 L1000 540 L1260 900Z" fill="#5a4630"/>' + grass(r, 640, 60, "#6a4a22")
    b += f'<g transform="translate(900 800) rotate(-82)">' + man(0, 0, 1.6, "#2e2e36", False)[:0] + '</g>' + f'<g transform="translate(1010 810) rotate(88)"><path d="M-28 -34 L-22 -120 Q0 -132 22 -120 L30 -34Z" fill="#2e2e36"/><circle cx="0" cy="-138" r="15" fill="#d4b08e"/><rect x="-17" y="-34" width="13" height="34" fill="#2a1d1a"/><rect x="4" y="-34" width="13" height="34" fill="#2a1d1a"/></g>'
    b += olesya(560, 800, 2.1, OLR, PAPER, "#b8302a") + f'<path d="M480 640 l-30 -40 M640 640 l30 -40" stroke="#e8e0d0" stroke-width="3"/>' + '<path d="M470 560 q10 -24 24 0 M610 560 q10 -24 24 0" stroke="#10131d" stroke-width="3" fill="none"/>'
    return svg(b, d)


def a5_medusa():
    d, b = sky("#10131d", "#241c30")
    b += f'<path d="M500 900 Q520 640 800 600 Q1080 640 1100 900Z" fill="{PAPER}"/><path d="M470 900 Q380 560 560 380 Q800 270 1040 380 Q1220 560 1130 900Z" fill="{HAIR}"/><ellipse cx="800" cy="520" rx="200" ry="240" fill="{SKIN}"/>'
    b += f'<path d="M600 440 Q800 300 1000 440 Q900 400 800 396 Q700 400 600 440Z" fill="{HAIR}"/><path d="M630 480 Q700 430 780 470 M820 470 Q900 430 970 480" stroke="#14100e" stroke-width="16" fill="none"/>'
    b += "".join(f'<ellipse cx="{x}" cy="536" rx="56" ry="38" fill="#e8ecf6"/><circle cx="{x}" cy="536" r="34" fill="#2a3a8a"/><circle cx="{x}" cy="536" r="18" fill="#10131d"/>' for x in (700, 900)) + '<path d="M740 660 q60 14 120 0" stroke="#8a4a3a" stroke-width="12" fill="none"/>'
    b += man(260, 880, 2.6, "#2e2e36", False)
    return svg(b, d)


# ================= Part VI: Evenings in the Forest =================
def a6_evening_path():
    r = R(21); d, b = forest(21, "#f0a070", "#f8e0b0", "#34301c", 20, False, 580, "#1f3b2c", "#4a6a4a")
    b += f'<path d="M560 900 L740 580 L860 580 L1160 900Z" fill="#5a4a30"/>' + grass(r, 650, 70, "#7a8a3a") + "".join(birch(x, 700, h) for x, h in ((200, 360), (1420, 420)))
    b += man(780, 820, 2.0, "#2e2e36", False) + olesya(930, 820, 2.0, OLR, PAPER, None)
    return svg(b, d)


def a6_tall_house():
    d, b = sky("#8ac0e8", "#e0eef8")
    b += f'<rect y="740" width="1600" height="160" fill="#5a6a3a"/><rect x="760" y="120" width="360" height="650" fill="#8a6a5a"/><rect x="760" y="120" width="360" height="30" fill="#6a4a3a"/>' + "".join(win(790 + j * 100, 170 + i * 105, 60, 70, (i + j) % 3 == 0) for i in range(6) for j in range(3))
    b += pine(300, 760, 700, PINE) + f'<path d="M180 120 H700" stroke="#c4432e" stroke-width="4" stroke-dasharray="14 10"/>'
    b += olesya(1320, 800, 1.6) + man(1430, 800, 1.5, "#2e2e36", False) + "".join(f'<ellipse cx="{x}" cy="{y}" rx="130" ry="40" fill="#fff" opacity=".8"/>' for x, y in ((420, 90), (1300, 160)))
    return svg(b, d)


def a6_church_far():
    r = R(22); d, b = sky("#78a8d8", "#e6f0f8"); b += f'<rect y="600" width="1600" height="300" fill="#6a8a3a"/><path d="M0 620 Q500 580 1000 620 T1600 600 L1600 700 L0 700Z" fill="#7a9a4a"/>'
    b += f'<g transform="translate(1000 640)"><rect x="-90" y="-180" width="180" height="180" fill="#f0eadc"/><rect x="-26" y="-120" width="52" height="120" fill="#6a4a30"/><path d="M-50 -180 Q0 -300 50 -180Z" fill="#3a6a5a"/><circle cx="0" cy="-296" r="14" fill="{GOLD}"/><path d="M0 -330 v-40 M-14 -354 h28" stroke="{GOLD}" stroke-width="6"/><rect x="-14" y="-156" width="28" height="40" fill="#2a3148"/></g>'
    b += "".join(birch(x, 640, h) for x, h in ((1260, 300), (1360, 260))) + pine(180, 660, 500, PINE) + olesya(640, 860, 2.5, OLR, PAPER, None)
    b += man(780, 860, 2.3, "#2e2e36", False)
    return svg(b, d)


def a6_yarmola_gloom():
    r = R(23); d, b = sky("#a8b0c8", "#d8dce8"); b += f'<rect y="640" width="1600" height="260" fill="#6a6a4a"/>' + f'<rect x="200" y="330" width="1000" height="320" fill="#d8cfb8"/><polygon points="170,334 1230,334 1100,200 300,200" fill="#6a4a40"/>' + "".join(win(260 + j * 150, 400, 80, 110, False) for j in range(6))
    b += f'<rect x="1260" y="440" width="14" height="260" fill="#5a4630"/><rect x="1380" y="440" width="14" height="260" fill="#5a4630"/><path d="M1260 480 H1394 M1260 560 H1394" stroke="#5a4630" stroke-width="12"/>'
    b += man(1100, 840, 2.4, "#5a4630", False, True) + f'<g transform="translate(1260 860)"><ellipse cx="0" cy="-30" rx="46" ry="24" fill="#a88a5a"/><circle cx="48" cy="-44" r="18" fill="#a88a5a"/><path d="M56 -58 l8 -22 l8 20" fill="#a88a5a"/><rect x="-36" y="-14" width="10" height="24" fill="#a88a5a"/><rect x="20" y="-14" width="10" height="24" fill="#a88a5a"/></g>' + man(480, 860, 2.6, "#2e2e36", True)
    return svg(b, d)


# ================= Part VII: Notice to Quit =================
def a7_dejected():
    d, b = hut_in(False, True, True, False); b += "".join(f'<rect x="{x}" y="500" width="14" height="200" fill="#3a281e"/>' for x in (640, 1060)) + f'<rect x="620" y="560" width="480" height="30" fill="#6a4a38"/><rect x="620" y="590" width="480" height="30" fill="#4a3226"/>'
    b += granny(840, 580, 2.3, False) + olesya(1310, 900, 2.6, OLR, PAPER, None) + man(260, 900, 2.5, "#2e2e36", False)
    b += f'<path d="M1000 280 L1180 480" stroke="#e8eefc" stroke-width="0"/>'
    return svg(b, d)


def a7_notice():
    d, b = hut_in(True, False, True, False); b += glow(780, 470, 360, .2)
    b += f'<g transform="translate(860 880) scale(2.6)"><rect x="-26" y="-34" width="22" height="34" fill="#1a1612"/><rect x="6" y="-34" width="22" height="34" fill="#1a1612"/><path d="M-50 -34 L-36 -160 Q0 -178 40 -160 L56 -34Z" fill="#6a6a70"/><circle cx="0" cy="-190" r="26" fill="#d89a8a"/><rect x="-26" y="-224" width="52" height="16" fill="#3a3a44"/><path d="M-40 -150 L-84 -80 M40 -150 L84 -110" stroke="#6a6a70" stroke-width="22" stroke-linecap="round"/></g>'
    b += granny(300, 890, 2.2, False) + f'<rect x="1090" y="360" width="150" height="190" fill="#e8dcc0" transform="rotate(4 1160 450)"/>' + "".join(f'<rect x="1110" y="{390+k*28}" width="{100-k*10}" height="4" fill="#8a7a62" transform="rotate(4 1160 450)"/>' for k in range(5))
    return svg(b, d)


# ================= Part VIII: The Constable and the Gun =================
def a8_rain_garden():
    r = R(24); d, b = sky("#9aa8b0", "#c8d0d4"); b += f'<rect y="600" width="1600" height="300" fill="#5a7a3a"/>'
    b += "".join(f'<ellipse cx="{x}" cy="{y}" rx="{w}" ry="{w*.8:.0f}" fill="{c}"/>' for x, y, w, c in ((300, 470, 150, "#9a78b8"), (560, 430, 170, "#8a6aa8"), (860, 480, 140, "#b090c8"), (1180, 450, 160, "#8a6aa8"), (1440, 500, 120, "#9a78b8")))
    b += "".join(f'<rect x="{x}" y="{y}" width="10" height="{650-y}" fill="#4a3a2a"/>' for x, y in ((300, 540), (560, 520), (860, 560), (1180, 540), (1440, 580))) + rain(r, 120, .4)
    b += f'<rect x="0" y="0" width="1600" height="900" fill="none" stroke="#3a2a1c" stroke-width="80"/><rect x="780" y="0" width="30" height="900" fill="#3a2a1c"/><rect x="0" y="420" width="1600" height="30" fill="#3a2a1c"/>'
    b += f'<rect x="60" y="760" width="700" height="140" fill="#5a3e2c"/><rect x="200" y="716" width="320" height="80" fill="{PAPER}" transform="rotate(-3 360 756)"/><path d="M220 740 H500 M220 760 H460" stroke="#8a7a62" stroke-width="3"/>'
    return svg(b, d)


def a8_cart():
    r = R(25); d, b = sky("#a8b8c0", "#d8dcdc"); b += f'<rect y="620" width="1600" height="280" fill="#5a6a3a"/><path d="M0 700 Q800 660 1600 700 L1600 780 L0 780Z" fill="#8a7a5a"/>'
    b += "".join(f'<rect x="{x}" y="420" width="12" height="260" fill="#4a3a2a"/><ellipse cx="{x+6}" cy="400" rx="90" ry="70" fill="#8a6aa8"/>' for x in (1300, 1470)) + wicker_cart(520, 800, 1.7)
    b += horse(820, 800, 1.5, "#6a4a38") + f'<path d="M700 760 Q780 740 840 700" stroke="#c9b8a0" stroke-width="6" fill="none"/>' + "".join(f'<path d="M{x} 600 l-8 30" stroke="#c9d4ea" stroke-width="2" opacity=".4"/>' for x in range(100, 1500, 90))
    b += f'<g transform="translate(560 650) scale(2.2)"><path d="M-40 -34 L-30 -100 Q0 -118 34 -100 L44 -34Z" fill="#6a6a72"/><circle cx="0" cy="-124" r="22" fill="#d89a8a"/><rect x="-24" y="-150" width="48" height="12" fill="#3a3a44"/></g>'
    return svg(b, d)


def a8_vodka_table():
    d, b = sky("#8a9a98", "#b8c0bc"); b += '<rect y="660" width="1600" height="240" fill="#3a2a22"/>' + win(1160, 100, 280, 360, True) + table(580, 300, 1060, "#6a4a38") + glow(800, 540, 300, .2)
    b += "".join(f'<rect x="{x}" y="430" width="44" height="150" rx="8" fill="#6a3a22"/><rect x="{x+12}" y="396" width="20" height="40" fill="#6a3a22"/>' for x in (560, 640)) + "".join(f'<circle cx="{x}" cy="{y}" r="18" fill="#c4302e"/><circle cx="{x+6}" cy="{y-4}" r="5" fill="#f0e0d0"/>' for x, y in ((790, 560), (830, 556), (870, 562), (910, 556)))
    b += f'<ellipse cx="1010" cy="560" rx="60" ry="14" fill="#f0e6a8"/><rect x="950" y="534" width="120" height="26" fill="#f0e6a8"/>' + man(300, 890, 2.5, "#2e2e36", False)
    b += f'<g transform="translate(1240 890) scale(2.7)"><path d="M-50 -34 L-36 -100 Q0 -118 40 -100 L56 -34Z" fill="#6a6a72"/><circle cx="0" cy="-124" r="26" fill="#d89a8a"/></g>'
    return svg(b, d)


def a8_gun_gift():
    d, b = hut_in(False, True, False, False); b = b.replace("#3a2a20", "#4a3a34"); b += glow(800, 480, 360, .15)
    b += f'<path d="M520 440 L1100 360" stroke="#2a1d16" stroke-width="22"/><path d="M520 428 L1100 348" stroke="#a8a8b0" stroke-width="7"/><rect x="420" y="430" width="140" height="40" rx="12" fill="#6a4a30" transform="rotate(-8 490 450)"/>'
    b += man(300, 890, 2.5, "#2e2e36", False) + f'<g transform="translate(1260 890) scale(2.7)"><path d="M-50 -34 L-36 -100 Q0 -118 40 -100 L56 -34Z" fill="#6a6a72"/><circle cx="0" cy="-124" r="26" fill="#d89a8a"/><path d="M-12 -118 q12 10 24 0" stroke="#7a3a32" stroke-width="3" fill="none"/></g>'
    return svg(b, d)


# ================= Part IX: The Fever =================
def a9_silent():
    d, b = hut_in(False, True, True, True); b += bench(500, 660, 460) + olesya(760, 660, 2.4, OLR, PAPER, None)[:0]
    b += f'<g transform="translate(760 660) scale(2.2)"><path d="M-40 -28 L-24 -120 L24 -120 L42 -28Z" fill="{OLR}"/><path d="M-26 -118 Q-30 -160 0 -166 Q30 -160 26 -118Z" fill="{PAPER}"/><path d="M-22 -140 L-30 -66 M22 -140 L30 -66" stroke="{PAPER}" stroke-width="14" stroke-linecap="round"/><circle cx="0" cy="-182" r="16" fill="{SKIN}"/><path d="M-18 -190 Q-24 -150 -14 -128 L14 -128 Q24 -150 18 -190Z" fill="{HAIR}" opacity=".6"/></g>'
    b += f'<rect x="1030" y="760" width="190" height="20" fill="#5a3e2c"/><rect x="1050" y="780" width="12" height="120" fill="#3a281e"/>' + man(1130, 760, 1.9, "#2e2e36", False) + granny(1380, 880, 2.0, False)
    return svg(b, d)


def a9_fever_bed():
    d, b = sky("#10131d", "#241c2c"); b += '<rect y="600" width="1600" height="300" fill="#1a1416"/>'
    b += f'<ellipse cx="800" cy="170" rx="300" ry="90" fill="#c8e0a0" opacity=".35"/><ellipse cx="800" cy="170" rx="220" ry="64" fill="#e0f0b8" opacity=".45"/>'
    b += f'<rect x="200" y="560" width="1000" height="200" fill="#6a5a50"/><rect x="200" y="520" width="1000" height="60" fill="#d8d0c0"/><rect x="210" y="560" width="980" height="120" fill="#8a7a6a"/>'
    b += f'<ellipse cx="320" cy="530" rx="90" ry="40" fill="#e8e0d0"/><circle cx="330" cy="500" r="38" fill="{SKIN}"/><path d="M296 484 Q330 454 362 480 Q340 470 296 484Z" fill="#3a2a22"/>'
    b += f'<rect x="1260" y="460" width="14" height="300" fill="#6a4a30"/><path d="M1190 460 L1344 460 L1320 400 L1214 400Z" fill="#3c7048"/>' + glow(1267, 430, 260, .3) + f'<circle cx="1267" cy="440" r="12" fill="{GOLD}"/>'
    b += "".join(f'<path d="M{x} 760 q20 -30 40 0" stroke="#4a3a34" stroke-width="5" fill="none"/>' for x in (300, 700, 1000))
    return svg(b, d)


def a9_fever_dreams():
    r = R(26); d, b = sky("#3a1c40", "#1c2a4a")
    for i in range(9):
        x, y, s = r.randint(120, 1300), r.randint(100, 620), r.uniform(.5, 1.6)
        b += f'<rect x="{x}" y="{y}" width="{200*s:.0f}" height="{150*s:.0f}" fill="{["#c4432e","#eab94e","#5c7048","#7a5ac8","#d8d0c0"][i%5]}" stroke="#10131d" stroke-width="6" transform="rotate({r.randint(-30,30)} {x} {y})"/>'
    for i in range(7):
        x, y = 100 + i * 220, r.randint(120, 700)
        b += f'<circle cx="{x}" cy="{y}" r="60" fill="{SKIN}"/><circle cx="{x-20}" cy="{y-10}" r="10" fill="#fff"/><circle cx="{x+20}" cy="{y-10}" r="10" fill="#fff"/><circle cx="{x-18}" cy="{y-8}" r="5" fill="#10131d"/><circle cx="{x+22}" cy="{y-8}" r="5" fill="#10131d"/><path d="M{x-24} {y+24} q24 {r.choice([-24,24])} 48 0" stroke="#7a3a32" stroke-width="7" fill="none"/>'
    b += f'<ellipse cx="800" cy="450" rx="300" ry="90" fill="#e0f0b8" opacity=".3"/>'
    return svg(b, d)


# ================= Part X: The Moonlit Clearing =================
def a10_threshold():
    d, b = hut_in(False, True, True, True); b += f'<rect x="1100" y="100" width="400" height="800" fill="#e8f2ff" opacity=".6"/>'
    b += olesya(700, 900, 3.1, OLR, PAPER, None) + f'<path d="M640 590 Q700 560 760 590" stroke="#fff" stroke-width="0"/>' + man(1230, 900, 2.9, "#2e2e36", False) + granny(300, 900, 2.0, False)
    return svg(b, d)


def a10_leaving():
    r = R(28); d, b = forest(28, "#e8905a", "#f6d890", "#3a3220", 14, False, 600, "#1f3b2c", "#3a5a3a")
    b += hut(480, 690, 1.3, True, 2, False) + f'<rect x="436" y="500" width="70" height="140" fill="#f6d890" opacity=".85"/>'
    b += olesya(900, 820, 2.5, OLR, "#e8e0d0", "#9a9a9a") + man(1100, 820, 2.4, "#2e2e36", False) + granny(560, 700, 1.0, False)
    return svg(b, d)


def a10_clearing():
    r = R(29); d, b = sky("#a82a2a", "#f0a050")
    for k in range(9):
        x = 300 - k * 28; y = 600 - k * 14; h = 780 - k * 70
        b += pine(x, y + 100, h * .9, "#13261d") + pine(1300 + k * 28, y + 100, h * .9, "#13261d")
    b += f'<polygon points="640,900 960,900 810,430 790,430" fill="#6a3a2a" opacity=".8"/><polygon points="780,432 820,432 830,470 770,470" fill="#f6d890" opacity=".6"/>'
    b += man(760, 860, 1.4, "#14100e", False) + olesya(850, 860, 1.4, "#6a1a1a", "#c8bca8", None)
    return svg(b, d)


def a10_moonlit():
    r = R(30); d, b = sky("#0a1224", "#24324a"); b += stars(r, 50, 1600, 260) + moon(1180, 150, 70)
    b += "".join(pine(x, 700 + (k % 3) * 40, h, "#0e2a28") for k, (x, h) in enumerate(((100, 640), (320, 560), (560, 700), (1060, 680), (1320, 600), (1520, 700))))
    b += f'<path d="M760 900 L700 640 L900 640 L1060 900Z" fill="#b8d0e8" opacity=".35"/><polygon points="740,640 880,640 960,900 640,900" fill="#9ab8d8" opacity=".25"/>'
    b += "".join(birch(x, 780, 360, "#6a8aa8") for x in (460, 1180)) + "".join(f'<path d="M{x} {y} l{a} 30" stroke="#b8d0e8" stroke-width="6" opacity=".4"/>' for x, y, a in ((640, 120, 40), (900, 90, -30), (1000, 200, 24)))
    b += man(780, 860, 1.5, "#0e1218", False) + olesya(850, 860, 1.5, "#4a1a28", "#a8b8c8", None)
    return svg(b, d)


def a10_moon_face():
    r = R(31); d, b = sky("#0a1224", "#24324a"); b += stars(r, 40, 1600, 300) + moon(1300, 170, 60)
    b += f'<path d="M520 900 Q540 600 800 560 Q1060 600 1080 900Z" fill="#26324a"/><ellipse cx="640" cy="520" rx="130" ry="160" fill="#c8b8a0"/><path d="M510 520 Q500 300 650 300 Q800 300 780 540 Q720 400 650 410 Q560 420 560 540Z" fill="#14100e"/>'
    b += f'<ellipse cx="960" cy="470" rx="130" ry="160" fill="#c8b8a8"/><path d="M830 470 Q820 280 960 290 Q1100 280 1090 470 Q1040 380 960 380 Q880 380 830 470Z" fill="{HAIR}"/><path d="M830 470 Q820 700 900 790 L1030 790 Q1110 700 1090 470" fill="{HAIR}" opacity=".9"/><ellipse cx="960" cy="500" rx="104" ry="136" fill="#d8c8b0"/>'
    b += '<path d="M910 480 q18 -14 34 0 M982 480 q18 -14 34 0" stroke="#14100e" stroke-width="6" fill="none"/><path d="M920 570 q38 18 76 0" stroke="#8a4a3a" stroke-width="9" fill="none"/>' + "".join(f'<circle cx="{880+k*30}" cy="{700+abs(k-3)*-5+24}" r="10" fill="{BEAD}"/>' for k in range(7))
    b += f'<path d="M600 500 q18 -14 34 0 M668 500 q18 -14 34 0" stroke="#14100e" stroke-width="6" fill="none"/>'
    return svg(b, d)


def a1_pen():
    d, b = sky("#1c1a26", "#2c2430"); b += table(520, 0, 1600) + glow(800, 420, 520, .3)
    b += f'<rect x="400" y="300" width="800" height="400" fill="{PAPER}" transform="rotate(-3 800 500)"/>' + "".join(f'<rect x="{440}" y="{380+k*50}" width="{500-k*30}" height="4" fill="#d8ccb0" transform="rotate(-3 800 500)"/>' for k in range(5))
    b += '<path d="M520 470 L520 560 M600 470 L600 560 M520 470 L600 470" stroke="#10131d" stroke-width="14" fill="none" stroke-linecap="round"/><path d="M700 480 Q760 440 800 500 Q820 560 740 560 Q700 540 700 480" stroke="#10131d" stroke-width="12" fill="none"/>'
    b += '<path d="M1000 380 L760 560" stroke="#2a1d16" stroke-width="10"/><path d="M780 548 L760 568 L770 540Z" fill="#10131d"/>'
    b += f'<path d="M1100 300 Q1220 360 1200 520 Q1100 520 1000 470 Q1030 360 1100 300Z" fill="#c8a080"/><path d="M1100 320 L1010 400" stroke="#3a2a20" stroke-width="36" stroke-linecap="round"/>'
    return svg(b, d)


def a3_olesya_close():
    r = R(46); d, b = forest(46, "#cfd8e4", "#eef0f4", "#e6ebf4", 10, True, 620, "#35503f", "#6a8a7a")
    b += f'<g transform="translate(800 1080) scale(3.7)"><path d="M-26 -118 Q-30 -170 0 -178 Q30 -170 26 -118 L26 0 L-26 0Z" fill="{PAPER}"/><path d="M-20 -196 Q-30 -160 -18 -134 L18 -134 Q30 -160 20 -196Z" fill="{HAIR}"/><circle cx="0" cy="-194" r="16" fill="{SKIN}"/><path d="M-17 -200 Q0 -218 17 -200 Q8 -204 0 -203 Q-8 -204 -17 -200Z" fill="{HAIR}"/><path d="M-9 -194 q3 -4 7 0 M3 -194 q3 -4 7 0" stroke="#14100e" stroke-width="1.5" fill="none"/><path d="M-6 -184 q6 4 12 0" stroke="#8a4a3a" stroke-width="2" fill="none"/>' + "".join(f'<circle cx="{-9+i*3.6:.1f}" cy="-174" r="2.8" fill="{BEAD}"/>' for i in range(6)) + '</g>'
    b += flakes(r, 30, .5)
    return svg(b, d)


def a4_exile():
    r = R(47); d, b = sky("#a8b0c0", "#dfe3ec"); b += ground_snow(560, "#c4cee4", "#e8ecf6") + "".join(pine(x, 560, h, "#46604f", True) for x, h in ((100, 300), (1480, 340), (1560, 260)))
    b += f'<path d="M0 760 Q800 620 1600 700 L1600 900 L0 900Z" fill="#d8dfee"/><path d="M300 880 Q700 700 1300 640" stroke="#b8c2da" stroke-width="60" fill="none"/>'
    for k, x in enumerate((420, 560, 700, 840, 980)):
        y = 780 - k * 28
        b += man(x, y, 1.1 - k * .05, "#4a4a4a", False, False, False, False) + f'<path d="M{x-14} {y-30} q10 24 24 0" stroke="#8a8a90" stroke-width="3" fill="none"/>'
    b += man(300, 830, 1.3, "#3a4a3a", True, False, True) + man(1110, 690, .9, "#3a4a3a", True, False, True) + flakes(r, 40, .6)
    return svg(b, d)


def a8_book():
    d, b = sky("#8a9a98", "#b8c0bc"); b += '<rect y="660" width="1600" height="240" fill="#3a2a22"/>' + win(1160, 100, 280, 360, True) + table(600, 300, 1000, "#6a4a38") + glow(800, 560, 300, .2)
    b += f'<rect x="680" y="520" width="200" height="80" fill="#6a2a2a" transform="rotate(-6 780 560)"/><rect x="690" y="528" width="180" height="64" fill="#e8dcc0" transform="rotate(-6 780 560)"/><path d="M700 548 H850 M700 566 H830" stroke="#8a7a62" stroke-width="3" transform="rotate(-6 780 560)"/>'
    b += f'<g transform="translate(1100 890) scale(2.7)"><path d="M-50 -34 L-36 -100 Q0 -118 40 -100 L56 -34Z" fill="#6a6a72"/><path d="M-30 -96 L-60 -70 L-40 -50" stroke="#6a6a72" stroke-width="18" stroke-linecap="round" fill="none"/><circle cx="0" cy="-124" r="26" fill="#d89a8a"/><rect x="-28" y="-156" width="56" height="12" fill="#3a3a44"/><rect x="-80" y="-84" width="12" height="40" rx="5" fill="#d89a8a"/></g>' + man(350, 890, 2.5, "#2e2e36", False)
    return svg(b, d)


# ================= Part XI: A Proposal =================
def a11_june():
    r = R(32); d, b = sky("#78b8f0", "#f8f0c0"); b += f'<circle cx="1300" cy="170" r="90" fill="#fff6c8"/><circle cx="1300" cy="170" r="150" fill="#fff6c8" opacity=".25"/>'
    b += "".join(pine(r.randint(0, 1600), 560, r.randint(380, 520), "#2c5238") for _ in range(8)) + f'<rect y="560" width="1600" height="340" fill="#5c8a3a"/>' + grass(r, 600, 120, "#8ab04a")
    b += "".join(f'<path d="M{x} {y} v-34" stroke="#4a7a3a" stroke-width="4"/><circle cx="{x-6}" cy="{y-34}" r="7" fill="#fff"/><circle cx="{x+6}" cy="{y-28}" r="7" fill="#fff"/>' for x, y in ((r.randint(40, 1560), r.randint(640, 880)) for _ in range(60)))
    b += man(700, 760, 1.6, "#2e2e36", False) + olesya(820, 770, 1.6, OLR, PAPER, None)
    return svg(b, d)


def a11_hawthorn():
    r = R(33); d, b = forest(33, "#f0a070", "#f8d8a0", "#3a4a22", 12, False, 580, "#1f3b2c", "#3a5a3a")
    b += f'<path d="M560 900 L760 580 L860 580 L1100 900Z" fill="#5a4a30"/>'
    for x in (160, 380, 1220, 1420):
        b += f'<rect x="{x-8}" y="620" width="16" height="140" fill="#4a3a28"/><ellipse cx="{x}" cy="600" rx="150" ry="100" fill="#4a7a3a"/>' + "".join(f'<circle cx="{x+r.randint(-120,120)}" cy="{r.randint(520,660)}" r="{r.randint(12,26)}" fill="#f8f4f0"/>' for _ in range(34))
    b += f'<ellipse cx="{160}" cy="600" rx="0" ry="0"/>' + man(820, 800, 2.2, "#2e2e36", False)
    return svg(b, d)


def a11_pale_tree():
    r = R(34); d, b = forest(34, "#f0a070", "#e8c8a0", "#3a4a22", 14, False, 600, "#1f3b2c", "#3a5a3a")
    b += f'<rect x="780" y="120" width="120" height="780" fill="#4a3a2a"/><path d="M780 300 Q700 260 640 300 M900 340 Q990 300 1050 330" stroke="#4a3a2a" stroke-width="30" fill="none"/>' + f'<ellipse cx="840" cy="130" rx="260" ry="120" fill="#2a5a30"/>'
    b += olesya(720, 880, 2.7, OLR, "#e8e0d0", None)[:0] + f'<g transform="translate(700 880) scale(2.6)"><path d="M-40 -28 L-24 -120 L24 -120 L42 -28Z" fill="{OLR}"/><path d="M-26 -118 Q-30 -160 0 -166 Q30 -160 26 -118Z" fill="{PAPER}"/><path d="M-22 -140 L-34 -70 M22 -140 L34 -70" stroke="{PAPER}" stroke-width="14" stroke-linecap="round"/><circle cx="0" cy="-182" r="16" fill="#f0dcc8"/><path d="M-18 -190 Q-24 -150 -14 -128 L14 -128 Q24 -150 18 -190Z" fill="{HAIR}"/></g>' + man(1000, 880, 2.6, "#2e2e36", False)
    return svg(b, d)


def a11_scuffle():
    r = R(35); d, b = sky("#78a8d8", "#f0e0c0"); b += f'<rect y="500" width="1600" height="400" fill="#6a9a3a"/>' + grass(r, 560, 160, "#8ab04a")
    b += "".join(f'<circle cx="{r.randint(40,1560)}" cy="{r.randint(560,880)}" r="{r.randint(5,9)}" fill="#f8f4f0"/>' for _ in range(120)) + f'<ellipse cx="800" cy="720" rx="260" ry="50" fill="#4a7a2a" opacity=".5"/>'
    b += f'<path d="M560 700 Q700 600 900 680" stroke="#2e2e36" stroke-width="90" stroke-linecap="round" fill="none"/><circle cx="520" cy="700" r="36" fill="#d4b08e"/><path d="M880 710 Q1020 660 1060 740" stroke="{OLR}" stroke-width="100" stroke-linecap="round" fill="none"/><circle cx="1090" cy="740" r="34" fill="{SKIN}"/><path d="M1060 720 Q1180 700 1220 780" stroke="{HAIR}" stroke-width="30" fill="none"/>'
    b += f'<path d="M1160 420 q60 -50 120 0 q-60 30 -120 0z" fill="{OLR}"/>' + f'<g transform="translate(1240 360)"><path d="M0 0 q40 -20 70 10 q-30 40 -70 -10z" fill="#f8f4f0"/></g>'
    return svg(b, d)


def a11_young_moon():
    r = R(36); d, b = sky("#0a1224", "#2a3a58"); b += stars(r, 70, 1600, 400)
    b += f'<path d="M1180 120 a110 110 0 1 0 100 160 a90 90 0 1 1 -100 -160z" fill="#e8e8d8"/>' + "".join(pine(x, 780, h, "#0e2a28") for x, h in ((100, 600), (260, 500), (1400, 620), (1540, 520)))
    b += f'<rect y="780" width="1600" height="120" fill="#10181a"/>' + f'<g transform="translate(700 880) scale(2.8)"><path d="M-40 -28 L-24 -120 L24 -120 L42 -28Z" fill="#6a1a1a"/><path d="M-26 -118 Q-30 -160 0 -166 Q30 -160 26 -118Z" fill="#b8c0c8"/><path d="M-22 -140 L-40 -96 M22 -140 L40 -96" stroke="#b8c0c8" stroke-width="14" stroke-linecap="round"/><circle cx="0" cy="-182" r="16" fill="#d8c8b0"/><path d="M-18 -190 Q-24 -150 -14 -128 L14 -128 Q24 -150 18 -190Z" fill="{HAIR}"/><circle cx="-7" cy="-180" r="3" fill="#b8e0ff"/></g>'
    b += man(990, 880, 2.6, "#10151c", False)
    return svg(b, d)


# ================= Part XII: Trinity Day =================
def a12_ride():
    r = R(37); d, b = sky("#9ac8f0", "#f0f4f0"); b += f'<circle cx="1330" cy="140" r="80" fill="#fff6c8"/>' + f'<rect y="560" width="1600" height="340" fill="#7aa83a"/><path d="M0 600 Q600 560 1600 610 L1600 700 L0 700Z" fill="#8ab84a"/>'
    b += f'<g transform="translate(1180 580)"><rect x="-80" y="-150" width="160" height="150" fill="#f0eadc"/><path d="M-44 -150 Q0 -260 44 -150Z" fill="#3a6a5a"/><circle cx="0" cy="-262" r="12" fill="{GOLD}"/><rect x="-22" y="-96" width="44" height="96" fill="#6a4a30"/></g>'
    b += "".join(birch(x, 640, h) for x, h in ((100, 300), (230, 360), (330, 280))) + horse(660, 790, 2.1, "#8a8a90", True) + man(640, 690, 1.7, "#2e2e36", True)[:0]
    b += f'<g transform="translate(640 700) scale(1.5)"><path d="M-24 -28 L-16 -110 Q0 -122 18 -110 L26 -28Z" fill="#2e2e36"/><circle cx="0" cy="-130" r="14" fill="#d4b08e"/><rect x="-16" y="-148" width="32" height="8" fill="{INK}"/></g>'
    return svg(b, d)


def a12_square():
    r = R(38); d, b = sky("#e8d8a8", "#f6f0d8"); b += f'<rect y="500" width="1600" height="400" fill="#8a9a4a"/>' + "".join(wicker_cart(x, y, s) for x, y, s in ((220, 700, 1.1), (560, 680, 1.0), (940, 700, 1.1), (1300, 680, 1.0), (400, 800, 1.3), (1100, 820, 1.3)))
    b += f'<rect x="1220" y="260" width="300" height="240" fill="#d8cfb8"/><polygon points="1190,264 1550,264 1480,180 1260,180" fill="#6a4a40"/><rect x="1340" y="380" width="60" height="120" fill="#4a3226"/>'
    b += "".join(f'<g transform="translate({x} {y}) rotate({a})">' + man(0, 0, s, c, False)[len('<g transform="translate(0 0) scale(1)">'):] + '</g>' for x, y, a, s, c in ((300, 870, 8, 1.7, "#6a5a48"), (640, 860, -10, 1.6, "#5a4a3c"), (900, 880, 14, 1.8, "#7a6a54"), (1180, 870, -6, 1.7, "#6a5a48"))) if False else ""
    b += "".join(man(x, y, s, c, False) for x, y, s, c in ((300, 870, 1.7, "#6a5a48"), (640, 860, 1.6, "#5a4a3c"), (900, 880, 1.8, "#7a6a54"), (1180, 870, 1.7, "#6a5a48"))) + "".join(person_small(x, 880, 1.7, c) for x, c in ((470, "#a83a2a"), (760, "#3a5a8a"), (1040, "#c8a838")))
    b += f'<path d="M0 480 Q800 440 1600 480" stroke="#7a8a3a" stroke-width="6" fill="none"/>'
    return svg(b, d)


def a12_lyre():
    r = R(39); d, b = sky("#e8d8a8", "#f6f0d8"); b += f'<rect y="560" width="1600" height="340" fill="#8a9a4a"/><rect x="0" y="260" width="1600" height="30" fill="#8a6a44"/>' + "".join(f'<rect x="{x}" y="240" width="22" height="330" fill="#7a5a38"/>' for x in range(40, 1600, 220))
    b += f'<g transform="translate(800 820)"><rect x="-40" y="-90" width="80" height="14" fill="#5a3e2c"/><path d="M-36 -86 L-36 -20 M36 -86 L36 -20" stroke="#3a281e" stroke-width="10"/><path d="M-34 -90 Q-30 -190 0 -200 Q34 -190 36 -90Z" fill="#6a5a48"/><circle cx="0" cy="-226" r="26" fill="#d4b08e"/><path d="M-26 -226 Q0 -300 26 -226 Z" fill="#8a8680"/><path d="M-8 -226 h14" stroke="#10131d" stroke-width="3"/><path d="M-24 -214 Q0 -170 24 -214Z" fill="#c8c4bc"/>'
    b += f'<path d="M-20 -150 L50 -170 L70 -130 L10 -112Z" fill="#8a5a30"/><path d="M-10 -142 L56 -158 M-4 -128 L62 -144" stroke="#e8d8a8" stroke-width="2"/></g>'
    b += "".join(man(x, 870, s, c, False) for x, s, c in ((330, 1.9, "#6a5a48"), (520, 1.7, "#5a4a3c"), (1080, 1.7, "#7a6a54"), (1280, 1.9, "#6a5a48"))) + "".join(person_small(x, 880, 1.9, c) for x, c in ((420, "#a83a2a"), (620, "#3a5a8a"), (990, "#c8a838"), (1180, "#8a4a68")))
    return svg(b, d)


def a12_church_crowd():
    r = R(40); d, b = sky("#a8b8c8", "#e8e4d8"); b += f'<rect y="560" width="1600" height="340" fill="#8a8a4a"/>' + f'<g transform="translate(800 620)"><rect x="-240" y="-320" width="480" height="320" fill="#f0eadc"/><rect x="-60" y="-210" width="120" height="210" fill="#6a4a30"/><path d="M-130 -320 Q0 -520 130 -320Z" fill="#3a6a5a"/><circle cx="0" cy="-526" r="20" fill="{GOLD}"/><path d="M0 -570 v-70 M-26 -600 h52" stroke="{GOLD}" stroke-width="8"/>' + "".join(f'<rect x="{x}" y="-250" width="50" height="80" fill="#2a3148"/>' for x in (-190, 140)) + '</g>'
    b += f'<path d="M0 700 H1600" stroke="#6a5a3a" stroke-width="12"/>' + "".join(f'<rect x="{x}" y="680" width="10" height="60" fill="#6a5a3a"/>' for x in range(20, 1600, 80))
    b += "".join(person_small(x, y, s, c) for x, y, s, c in ((380, 840, 2.2, "#a83a2a"), (520, 880, 2.4, "#3a5a8a"), (1020, 850, 2.2, "#c8a838"), (1180, 880, 2.5, "#8a4a68"), (440, 790, 2.0, "#6a6a3a"), (1100, 800, 2.0, "#4a4a5a")))
    b += olesya(790, 880, 2.7, OLR, PAPER, None)
    return svg(b, d)


def a12_running():
    r = R(41); d, b = sky("#e8c898", "#f6e8c8"); b += f'<rect y="560" width="1600" height="340" fill="#8a9a4a"/><path d="M0 760 Q800 640 1600 760 L1600 900 L0 900Z" fill="#a8946a"/>'
    b += "".join(pine(x, 600, h, "#2c5238") for x, h in ((1300, 380), (1460, 440), (1560, 340)))
    b += f'<g transform="translate(560 820) scale(2.7) rotate(-6)"><path d="M-30 -30 L-22 -120 L22 -120 L40 -20 L10 -30Z" fill="#6a1a1a"/><path d="M-26 -118 Q-26 -160 0 -166 Q26 -160 26 -118Z" fill="#d8d0c0"/><path d="M-26 -140 L-60 -170 M26 -140 L60 -100" stroke="#d8d0c0" stroke-width="12" stroke-linecap="round"/><circle cx="0" cy="-182" r="16" fill="{SKIN}"/><path d="M-18 -190 Q-60 -170 -40 -130 L-14 -150Z" fill="{HAIR}"/><path d="M-10 -176 l6 4 M4 -170 l5 8" stroke="#a82a2a" stroke-width="3"/></g>'
    b += "".join(f'<ellipse cx="{x}" cy="{y}" rx="12" ry="9" fill="#6a6a6a" transform="rotate({a} {x} {y})"/>' for x, y, a in ((300, 700, 20), (380, 640, 50), (230, 780, 10), (420, 760, 80)))
    b += "".join(person_small(x, y, 1.8, c) for x, y, c in ((1000, 800, "#a83a2a"), (1130, 780, "#3a5a8a"), (1240, 810, "#c8a838")))
    return svg(b, d)


def a12_clerk():
    d, b = sky("#8a9a98", "#b8c0bc"); b += '<rect y="660" width="1600" height="240" fill="#3a2a22"/>' + win(1160, 100, 280, 360, True) + table(600, 300, 1000, "#6a4a38") + f'<rect x="400" y="100" width="260" height="360" fill="#26202c"/><rect x="418" y="118" width="224" height="324" fill="#3a3040"/><circle cx="530" cy="250" r="56" fill="#5a4a50"/>'
    b += f'<g transform="translate(1100 890) scale(2.7)"><path d="M-36 -34 L-28 -120 Q0 -134 28 -120 L36 -34Z" fill="#b8742a"/><path d="M-20 -118 L20 -118 L0 -60Z" fill="#c4302e"/><circle cx="0" cy="-146" r="20" fill="#e0b090"/><path d="M-20 -150 Q0 -184 20 -150 Q0 -164 -20 -150Z" fill="#5a3a22"/><path d="M-10 -140 q10 8 20 0" stroke="#fff" stroke-width="6" fill="none"/></g>' + man(380, 890, 2.5, "#2e2e36", False)
    b += f'<path d="M700 380 L760 330" stroke="#e8e0cc" stroke-width="0"/>'
    return svg(b, d)


# ================= Part XIII: The Hare and the Wolf =================
def a13_gallop():
    r = R(42); d, b = sky("#3a3a58", "#8a7aa0"); b += f'<path d="M-100 0 Q500 200 900 80 Q1400 -60 1700 160 L1700 -100 L-100 -100Z" fill="#10131d" opacity=".8"/><ellipse cx="1000" cy="150" rx="500" ry="140" fill="#1a1c2a" opacity=".8"/>'
    b += "".join(pine(r.randint(0, 1600), 640, r.randint(380, 520), "#142a20") for _ in range(10)) + f'<rect y="640" width="1600" height="260" fill="#4a3a2a"/><path d="M0 760 Q800 700 1600 780" stroke="#8a7a5a" stroke-width="40" fill="none" opacity=".6"/>'
    b += horse(780, 840, 2.4, "#8a8a90", True) + f'<g transform="translate(780 700) scale(1.8)"><path d="M-24 -28 L-18 -112 Q0 -122 20 -112 L26 -28Z" fill="#2e2e36"/><circle cx="0" cy="-130" r="14" fill="#d4b08e"/></g>'
    b += "".join(f'<path d="M{x} {y} h{-w}" stroke="#d8c8a0" stroke-width="5" opacity=".5"/>' for x, y, w in ((520, 780, 90), (480, 830, 120), (560, 870, 80)))
    return svg(b, d)


def a13_bed():
    d, b = hut_in(False, True, True, False); b += glow(900, 560, 380, .16)
    b += f'<rect x="640" y="520" width="700" height="280" fill="#6a5a50"/><rect x="640" y="480" width="700" height="60" fill="#d8d0c0"/><rect x="650" y="540" width="680" height="200" fill="#8a7a6a"/>'
    b += f'<ellipse cx="1200" cy="480" rx="100" ry="40" fill="#e8e0d0"/><path d="M1100 470 Q1160 380 1260 410 Q1290 460 1250 500Z" fill="{HAIR}"/><path d="M700 500 Q780 420 1000 470 L1100 540 L720 560Z" fill="{PAPER}"/><path d="M780 560 q40 -40 90 0" stroke="#a8a090" stroke-width="3" fill="none"/>'
    b += granny(380, 890, 2.5, False) + man(1480, 890, 2.5, "#2e2e36", False)
    return svg(b, d)


def a13_arm():
    d, b = sky("#2a2230", "#3a2c30"); b += f'<rect y="620" width="1600" height="280" fill="#6a5a50"/><rect y="560" width="1600" height="90" fill="#d8d0c0"/>'
    b += f'<path d="M200 800 Q600 540 1080 520" stroke="#e0bf9f" stroke-width="130" stroke-linecap="round" fill="none"/><ellipse cx="1150" cy="520" rx="110" ry="70" fill="#e0bf9f"/>'
    b += f'<ellipse cx="480" cy="690" rx="70" ry="38" fill="#5a4a9a" opacity=".85" transform="rotate(-30 480 690)"/><ellipse cx="860" cy="560" rx="60" ry="30" fill="#4a3a8a" opacity=".85" transform="rotate(-8 860 560)"/>'
    b += f'<path d="M1200 280 Q1280 400 1260 520 Q1180 500 1100 440 Q1160 340 1200 280Z" fill="#d4b08e"/><path d="M1140 460 q50 -60 150 -40" stroke="#b89a78" stroke-width="10" fill="none"/>'
    b += f'<path d="M1400 120 L1500 300" stroke="#14100e" stroke-width="0"/>' + glow(1100, 360, 300, .12)
    return svg(b, d)


def a13_hare_wolf():
    r = R(43); d, b = forest(43, "#a8c8a8", "#e8f0d8", "#5c8a3a", 16, False, 620, "#2c5238", "#4a7a5a")
    b += grass(r, 680, 120, "#7aa84a") + f'<g transform="translate(560 800) scale(2.3)"><ellipse cx="0" cy="-34" rx="56" ry="26" fill="#8a8a92"/><path d="M40 -44 L74 -66 L96 -50 L70 -36Z" fill="#8a8a92"/><path d="M82 -66 L84 -86 L92 -64Z" fill="#6a6a72"/><rect x="-44" y="-30" width="9" height="30" fill="#7a7a82"/><rect x="30" y="-30" width="9" height="30" fill="#7a7a82"/><path d="M-56 -40 Q-90 -50 -92 -20" stroke="#7a7a82" stroke-width="12" fill="none"/><circle cx="82" cy="-54" r="3" fill="#ffd27a"/></g>'
    b += f'<g transform="translate(1140 820) scale(2.6)"><ellipse cx="0" cy="-26" rx="34" ry="22" fill="#c9b8a0"/><ellipse cx="34" cy="-44" rx="16" ry="14" fill="#c9b8a0"/><path d="M30 -56 L22 -96 M42 -56 L48 -98" stroke="#c9b8a0" stroke-width="9" stroke-linecap="round"/><circle cx="42" cy="-46" r="3" fill="#10131d"/><circle cx="-34" cy="-30" r="9" fill="#f0eadc"/></g>'
    return svg(b, d)


def a13_farewell():
    d, b = hut_in(False, True, True, False); b += glow(820, 520, 360, .2)
    b += f'<rect x="560" y="560" width="640" height="240" fill="#6a5a50"/><rect x="560" y="520" width="640" height="50" fill="#d8d0c0"/>'
    b += f'<g transform="translate(900 640) scale(2.9)"><path d="M-30 -10 L-24 -120 L24 -120 L30 -10Z" fill="#d8d0c0"/><path d="M-24 -110 L-60 -40 M24 -110 L60 -40" stroke="#d8d0c0" stroke-width="14" stroke-linecap="round"/><circle cx="0" cy="-150" r="19" fill="{SKIN}"/><path d="M-20 -160 Q-30 -110 -20 -80 L20 -80 Q30 -110 20 -160 Q0 -176 -20 -160Z" fill="{HAIR}" opacity=".85"/><path d="M-16 -112 Q0 -100 16 -112" stroke="{BEAD}" stroke-width="5" fill="none"/></g>' + man(1260, 890, 2.6, "#2e2e36", False) + f'<path d="M1180 600 L1060 500" stroke="#e0bf9f" stroke-width="0"/>'
    return svg(b, d)


def a13_black_cloud():
    d, b = sky("#e8c890", "#f6e8c0"); b += f'<path d="M-100 0 L1700 0 L1700 380 Q1300 420 900 260 Q500 100 -100 220Z" fill="#14161e"/><path d="M200 240 Q500 160 800 260 Q600 300 200 240Z" fill="#26283a"/><path d="M900 300 Q1100 380 1300 330" stroke="#c8c8d8" stroke-width="3" fill="none" opacity=".5"/>'
    b += "".join(pine(x, 620, h, "#13261d") for x, h in ((100, 440), (260, 520), (1360, 480), (1520, 420))) + f'<rect y="620" width="1600" height="280" fill="#5a6a3a"/>'
    b += hut(1000, 700, 1.0, False, 2, False) + man(300, 880, 2.6, "#2e2e36", False) + granny(560, 880, 2.4, True) + f'<path d="M500 760 L520 680" stroke="#c9a888" stroke-width="0"/>'
    return svg(b, d)


# ================= Part XIV: The Hail =================
def a14_hail():
    r = R(44); d, b = sky("#0e1018", "#3a3a50")
    b += f'<path d="M780 0 L700 160 L760 170 L690 330" stroke="#f8f8e8" stroke-width="10" fill="none"/><path d="M780 0 L700 160 L760 170 L690 330" stroke="#c8d8ff" stroke-width="26" fill="none" opacity=".25"/>'
    b += f'<rect y="740" width="1600" height="160" fill="#1a2a1a"/><rect x="400" y="400" width="800" height="400" fill="#3a3040"/><polygon points="360,404 1240,404 1100,290 500,290" fill="#2a2230"/>' + "".join(win(450 + j * 200, 470, 100, 140, j == 2) for j in range(4))
    b += f'<rect x="1280" y="560" width="30" height="220" fill="#2a1d16"/>' + "".join(f'<path d="M1295 {600+k*22} L{1230+k*16} {560+k*10} M1295 {600+k*22} L{1360-k*12} {540+k*14}" stroke="#2a1d16" stroke-width="8"/>' for k in range(4))
    b += "".join(f'<circle cx="{r.randint(0,1600)}" cy="{r.randint(0,900)}" r="{r.uniform(6,14):.1f}" fill="#f0f4ff" opacity=".85"/>' for _ in range(220)) + "".join(f'<path d="M{x} {y} l-10 40" stroke="#c8d4f0" stroke-width="3" opacity=".5"/>' for x, y in ((r.randint(0, 1600), r.randint(0, 800)) for _ in range(80)))
    return svg(b, d)


def a14_yarmola_bed():
    d, b = hut_in(False, False, False, False); b = b.replace("#3a2a20", "#4a3a34")
    b += "".join(f'<path d="M{x} 100 L{x-300+k*30} 760" stroke="#ffe8a0" stroke-width="{26-k*3}" opacity="{.28-k*.03:.2f}"/>' for k, x in enumerate((560, 700, 840, 980)))
    b += f'<rect x="300" y="560" width="700" height="180" fill="#6a5a50"/><rect x="300" y="520" width="700" height="50" fill="#d8d0c0"/><circle cx="380" cy="520" r="34" fill="{SKIN}"/>' + man(1130, 890, 3.0, "#5a4630", False, True) + "".join(f'<circle cx="{x}" cy="{y}" r="3" fill="#ffe8a0"/>' for x, y in ((520, 400), (620, 330), (740, 460), (850, 360)))
    b += f'<rect x="1260" y="160" width="14" height="150" fill="#3a2a1c"/>'
    return svg(b, d)


def a14_empty_hut():
    d, b = hut_in(False, True, True, False); b = b.replace("#3a2a20", "#4a3a30")
    b += f'<rect x="680" y="100" width="380" height="640" fill="#f2f6ff" opacity=".75"/><rect x="680" y="100" width="380" height="640" fill="none" stroke="#2a1d16" stroke-width="14"/>'
    b += f'<rect x="960" y="560" width="440" height="30" fill="#6a4a38"/><rect x="980" y="590" width="14" height="200" fill="#4a3226"/><rect x="1360" y="590" width="14" height="200" fill="#4a3226"/>'
    b += "".join(f'<path d="M{x} {y} q30 -20 70 -6 q-10 24 -70 6z" fill="{c}"/>' for x, y, c in ((560, 780, "#8a7a62"), (760, 820, "#9a8a70"), (900, 800, "#7a6a52"), (340, 800, "#6a5a42"))) + f'<rect x="600" y="740" width="90" height="60" fill="#4a4a42" transform="rotate(12 640 770)"/>'
    return svg(b, d)


def a14_beads():
    r = R(45); d, b = sky("#f0c898", "#f8ecd0"); b += "".join(pine(r.randint(-60, 1660), 700, r.randint(500, 760), "#6a8a6a") for _ in range(6)) + f'<rect y="700" width="1600" height="200" fill="#8a9a6a" opacity=".7"/>'
    b += f'<rect x="300" y="0" width="1000" height="900" fill="none" stroke="#3a2a1c" stroke-width="70"/><rect x="780" y="0" width="40" height="900" fill="#3a2a1c" opacity="0"/>'
    b += f'<rect x="1230" y="0" width="70" height="900" fill="#4a3226"/><path d="M1230 120 Q1000 60 800 400 Q700 600 760 700" stroke="#7a1a1a" stroke-width="5" fill="none"/>' + "".join(f'<circle cx="{1180-i*10-(i**2)*2}" cy="{140+i*70}" r="22" fill="{BEAD}"/><circle cx="{1172-i*10-(i**2)*2}" cy="{132+i*70}" r="6" fill="#f0b0a0" opacity=".8"/>' for i in range(7))
    return svg(b, d)


# ================= covers =================
def cover(ru=False):
    r = R(8); d, b = sky("#0a1224", "#2a3e44", 3000, 3000)
    b += stars(r, 90, 3000, 900) + moon(2420, 1280, 140)
    b += "".join(pine(x, 2500 + (k % 3) * 60, h * 2.4, "#10261e") for k, (x, h) in enumerate(((100, 820), (460, 600), (820, 760), (2000, 680), (2480, 840), (2860, 640))))
    b += '<rect y="2440" width="3000" height="560" fill="#1a2a20"/><path d="M0 2480 Q700 2400 1500 2470 T3000 2450 L3000 2560 L0 2560Z" fill="#26402e"/>'
    b += f'<polygon points="1200,3000 1800,3000 1590,2300 1410,2300" fill="#a8c0d8" opacity=".25"/>'
    b += f'<g transform="translate(1500 2450) scale(6)"><path d="M-40 -28 L-24 -120 L24 -120 L42 -28Z" fill="{OLR}"/><path d="M-26 -118 Q-30 -170 0 -178 Q30 -170 26 -118Z" fill="#f1e6cc"/><path d="M-26 -150 L-44 -100 M26 -150 L44 -100" stroke="#f1e6cc" stroke-width="14" stroke-linecap="round"/><path d="M-20 -196 Q-30 -160 -18 -134 L18 -134 Q30 -160 20 -196Z" fill="{HAIR}"/><circle cx="0" cy="-194" r="16" fill="{SKIN}"/>' + "".join(f'<circle cx="{-9+i*3.6:.1f}" cy="-176" r="2.8" fill="{BEAD}"/>' for i in range(6)) + '</g>'
    b += "".join(f'<circle cx="{r.randint(0,3000)}" cy="{r.randint(1500,3000)}" r="{r.uniform(3,7):.1f}" fill="#d8e8f0" opacity=".3"/>' for _ in range(40))
    T = ("АЛЕКСАНДР КУПРИН", "Олеся") if ru else ("ALEXANDER KUPRIN", "Olesya")
    size = 380 if ru else 400
    b += (f'<text x="1500" y="380" text-anchor="middle" font-family="Georgia, serif" font-size="92" letter-spacing="30" fill="#e3c27a">{T[0]}</text>'
          f'<text x="1500" y="800" text-anchor="middle" font-family="Georgia, serif" font-weight="bold" font-size="{size}" fill="{PAPER}">{T[1]}</text>'
          f'<rect x="1200" y="920" width="600" height="8" fill="#e3c27a"/><rect x="1330" y="950" width="340" height="5" fill="#e3c27a"/>')
    return svg(b, d, 3000, 3000)


FILES = {
    "1_stove": a1_stove, "1b_village": a1_village, "1c_patient": a1_patient, "1d_lesson": a1_lesson, "1e_pen": a1_pen,
    "2_empty_house": a2_empty_house, "2b_stove_talk": a2_stove_talk, "2c_witch_driven": a2_witch_driven,
    "3_morning_guns": a3_morning_guns, "3b_snow_forest": a3_snow_forest, "3d_lost_marsh": a3_lost_marsh, "3e_hut_ext": a3_hut_ext, "3f_hut_int": a3_hut_int,
    "3g_cards": a3_cards, "3h_olesya_enters": a3_olesya_enters, "3i_path_fence": a3_path_fence, "3j_red_skirt": a3_red_skirt, "3k_olesya_close": a3_olesya_close,
    "4_spring_village": a4_spring_village, "4c_spinning": a4_spinning, "4d_cards_olesya": a4_cards_olesya, "4e_mill": a4_mill, "4h_exile": a4_exile, "4g_horror": a4_horror,
    "5_supper": a5_supper, "5b_forest_road": a5_forest_road, "5c_knife": a5_knife, "5d_fall": a5_fall, "5e_medusa": a5_medusa,
    "6_evening_path": a6_evening_path, "6b_tall_house": a6_tall_house, "6c_church_far": a6_church_far, "6d_yarmola_gloom": a6_yarmola_gloom,
    "7_dejected": a7_dejected, "7b_notice": a7_notice,
    "8_rain_garden": a8_rain_garden, "8b_cart": a8_cart, "8c_vodka_table": a8_vodka_table, "8d_book": a8_book, "8e_gun_gift": a8_gun_gift,
    "9_silent": a9_silent, "9c_fever_bed": a9_fever_bed, "9d_fever_dreams": a9_fever_dreams,
    "10_threshold": a10_threshold, "10b_leaving": a10_leaving, "10c_clearing": a10_clearing, "10d_moonlit": a10_moonlit, "10e_moon_face": a10_moon_face,
    "11_june": a11_june, "11b_hawthorn": a11_hawthorn, "11d_pale_tree": a11_pale_tree, "11e_scuffle": a11_scuffle, "11f_young_moon": a11_young_moon,
    "12_ride": a12_ride, "12b_square": a12_square, "12c_lyre": a12_lyre, "12d_clerk": a12_clerk, "12e_church_crowd": a12_church_crowd, "12f_running": a12_running,
    "13_gallop": a13_gallop, "13b_bed": a13_bed, "13d_arm": a13_arm, "13e_hare_wolf": a13_hare_wolf, "13f_farewell": a13_farewell, "13g_black_cloud": a13_black_cloud,
    "14_hail": a14_hail, "14b_yarmola_bed": a14_yarmola_bed, "14c_empty_hut": a14_empty_hut, "14d_beads": a14_beads,
    "cover": cover, "cover_ru": lambda: cover(True)}
if __name__ == "__main__":
    only = sys.argv[1:]
    for n, fn in FILES.items():
        if only and n not in only: continue
        open(f"{OUT}/{n}.svg", "w", encoding="utf-8").write(fn()); print("wrote", n)
