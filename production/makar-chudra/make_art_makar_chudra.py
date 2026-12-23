#!/usr/bin/env python3
"""Illustrations and cover for "Makar Chudra" as SVG, in the same flat style as the other books.
Palette: autumn night on the steppe (deep navy, steel blue), firelight orange and gold, dry-grass ochre, sea slate, Gypsy red and green."""
import random, math, os
OUT = "art"; os.makedirs(OUT, exist_ok=True)
PAPER, GOLD, RED = "#f1e6cc", "#f4d27a", "#c4432e"
FIRE1, FIRE2 = "#f08a30", "#f6c85a"
GRASS, FAR, SEA = "#4a4630", "#2f3828", "#1d3447"
SKIN, SKIN2 = "#d2a07c", "#b98562"


def R(s): return random.Random(s)


def svg(body, defs="", w=1600, h=900):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}"><defs>{defs}</defs>{body}</svg>'


def sky(c1, c2, w=1600, h=900):
    return (f'<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient>',
            f'<rect width="{w}" height="{h}" fill="url(#sky)"/>')


def stars(r, n, w=1600, ymax=420):
    return "".join(f'<circle cx="{r.uniform(0,w):.0f}" cy="{r.uniform(0,ymax):.0f}" r="{r.uniform(1,2.8):.1f}" fill="{PAPER}" opacity="{r.uniform(.4,.95):.2f}"/>' for _ in range(n))


def clouds(r, n, y0, y1, col="#1b2840", op=.7, w=1600):
    return "".join(f'<ellipse cx="{r.randint(0,w)}" cy="{r.randint(y0,y1)}" rx="{r.randint(140,320)}" ry="{r.randint(18,38)}" fill="{col}" opacity="{op}"/>' for _ in range(n))


def moon(x, y, r_, col="#f3ecd2"):
    return f'<circle cx="{x}" cy="{y}" r="{r_*2.2:.0f}" fill="{col}" opacity=".07"/><circle cx="{x}" cy="{y}" r="{r_*1.5:.0f}" fill="{col}" opacity=".12"/><circle cx="{x}" cy="{y}" r="{r_}" fill="{col}"/>'


_GID = [0]


def glow(x, y, r_=300, a=.2, col=FIRE1):
    _GID[0] += 1; i = f"g{_GID[0]}"
    return (f'<defs><radialGradient id="{i}"><stop offset="0" stop-color="{col}" stop-opacity="{min(1, a*2.2):.2f}"/><stop offset=".5" stop-color="{col}" stop-opacity="{a*.8:.2f}"/><stop offset="1" stop-color="{col}" stop-opacity="0"/></radialGradient></defs>'
            f'<circle cx="{x}" cy="{y}" r="{r_}" fill="url(#{i})"/>')


def ground(y, col=GRASS, w=1600, h=900): return f'<rect y="{y}" width="{w}" height="{h-y}" fill="{col}"/>'


def tufts(r, n, y0, y1, col="#6a6038", w=1600):
    s = ""
    for _ in range(n):
        x, y = r.randint(0, w), r.randint(y0, y1)
        s += f'<path d="M{x} {y} q-6 -16 -10 -26 M{x} {y} q2 -18 2 -30 M{x} {y} q8 -14 14 -24" stroke="{col}" stroke-width="3" fill="none" stroke-linecap="round"/>'
    return s


def leaves(r, n, x0, x1, y0, y1):
    return "".join(f'<ellipse cx="{r.randint(x0,x1)}" cy="{r.randint(y0,y1)}" rx="{r.randint(8,13)}" ry="4" fill="{r.choice(["#b8742e","#d29a3a","#9a5a26"])}" transform="rotate({r.randint(0,180)} {r.randint(x0,x1)} {r.randint(y0,y1)})"/>' for _ in range(n))


def rain(r, n, w=1600, h=900, op=.4):
    return "".join(f'<path d="M{(x:=r.randint(-50,w))} {(y:=r.randint(0,h))} l-14 38" stroke="#c9d6e8" stroke-width="2" opacity="{op}"/>' for _ in range(n))


def fire(x, y, s=1.0, small=False):
    k = .6 if small else 1
    return (glow(x, y - 50 * s, 280 * s * k, .2) +
            f'<g transform="translate({x} {y}) scale({s*k})"><rect x="-70" y="-16" width="140" height="20" rx="8" fill="#3a2418" transform="rotate(-8)"/><rect x="-70" y="-16" width="140" height="20" rx="8" fill="#4a2e1e" transform="rotate(10)"/>'
            f'<path d="M-46 -8 Q-62 -80 -14 -150 Q-8 -92 28 -66 Q58 -34 46 -8 Z" fill="{FIRE1}"/><path d="M-22 -8 Q-34 -56 -2 -104 Q4 -64 24 -46 Q36 -26 24 -8 Z" fill="{FIRE2}"/><path d="M-6 -8 Q-12 -34 2 -52 Q10 -30 8 -8 Z" fill="#fff0c0"/></g>')


def horse(x, y, s=1.0, col="#2a1c18", flip=1, gallop=False):
    legs = ('<rect x="-62" y="-50" width="12" height="62"/><rect x="-36" y="-50" width="12" height="62"/><rect x="26" y="-50" width="12" height="62"/><rect x="52" y="-50" width="12" height="62"/>' if not gallop else
            '<rect x="-70" y="-50" width="12" height="66" transform="rotate(32 -64 -50)"/><rect x="-40" y="-50" width="12" height="66" transform="rotate(48 -34 -50)"/>'
            '<rect x="30" y="-50" width="12" height="66" transform="rotate(-40 36 -50)"/><rect x="56" y="-50" width="12" height="66" transform="rotate(-24 62 -50)"/>')
    tail = '<path d="M-72 -80 q-34 10 -30 50 q8 -30 30 -34 z"/>' if not gallop else '<path d="M-72 -84 q-70 -10 -96 24 q50 -10 96 -4 z"/>'
    return (f'<g transform="translate({x} {y}) scale({s*flip} {s})" fill="{col}"><ellipse cx="0" cy="-70" rx="75" ry="38"/><path d="M60 -90 L110 -150 L140 -140 L150 -115 L120 -108 L84 -62 Z"/>'
            f'{legs}{tail}<path d="M102 -148 l-8 -20 l14 6 z"/><path d="M70 -100 q10 -40 34 -52 q-6 30 -20 52 z" fill="#0e0a0a" opacity=".55"/></g>')


def fig(x, y, s=1.0, coat="#6a3a32", hair="#1a1210", skin=SKIN, dress=False, scarf=None, cap=None, rot=0, flip=1, mus=None,
        longhair=False, curls=False, nolegs=False, legs="#1c1a22", trim=None, coins=False, grey=False):
    g = f'<g transform="translate({x} {y}) rotate({rot}) scale({s*flip} {s})">'
    if longhair: g += f'<path d="M-18 -140 Q-24 -166 0 -166 Q24 -166 18 -140 L28 -70 L8 -84 L-8 -84 L-28 -70 Z" fill="{hair}"/>'
    if dress:
        g += f'<path d="M-24 -114 Q0 -128 24 -114 L50 0 L-50 0 Z" fill="{coat}"/>'
        if trim: g += f'<path d="M-49 -10 L49 -10 L50 0 L-50 0 Z" fill="{trim}"/>'
    else:
        if not nolegs: g += f'<rect x="-18" y="-42" width="14" height="42" fill="{legs}"/><rect x="4" y="-42" width="14" height="42" fill="{legs}"/>'
        g += f'<path d="M-26 -114 Q0 -130 26 -114 L30 -38 L-30 -38 Z" fill="{coat}"/><path d="M-26 -114 L-38 -60 L-28 -54 L-18 -100 Z" fill="{coat}" opacity=".85"/><path d="M26 -114 L38 -60 L28 -54 L18 -100 Z" fill="{coat}" opacity=".85"/>'
        g += f'<rect x="-30" y="-48" width="60" height="9" fill="#2a1a14"/>'
    g += f'<circle cx="0" cy="-138" r="15" fill="{skin}"/>'
    if curls: g += "".join(f'<circle cx="{cx}" cy="{cy}" r="9" fill="{hair}"/>' for cx, cy in ((-14, -146), (-8, -156), (4, -158), (14, -150), (-18, -134), (18, -134), (-20, -122), (20, -122)))
    elif not cap: g += f'<path d="M-16 -140 Q-14 -158 0 -158 Q16 -158 16 -140 Q6 -148 -16 -140 Z" fill="{"#c8c4bc" if grey else hair}"/>'
    if cap: g += f'<path d="M-18 -144 Q-16 -164 0 -162 Q18 -164 18 -144 Z" fill="{cap}"/>'
    if scarf: g += f'<path d="M-16 -146 Q0 -156 16 -146 L16 -140 Q0 -150 -16 -140 Z" fill="{scarf}"/>'
    if mus: g += f'<path d="M-12 -131 Q0 -124 12 -131 Q0 -128 -12 -131 Z" fill="{mus}" stroke="{mus}" stroke-width="3"/>'
    if coins: g += "".join(f'<circle cx="{cx}" cy="{cy}" r="3.4" fill="{GOLD}"/>' for cx, cy in ((-10, -112), (-4, -108), (4, -108), (10, -112), (0, -102)))
    return g + '</g>'


def rider(x, y, s=1.0, **kw):
    """A figure on a horse: y is the saddle line."""
    return fig(x, y + 38 * s, s, nolegs=True, **kw)


def lying(x, y, s=1.0, coat="#5a5a60", skin=SKIN, hair="#1a1210", cap=None, flip=1, grey=False):
    g = (f'<g transform="translate({x} {y}) scale({s*flip} {s})"><ellipse cx="0" cy="-22" rx="96" ry="22" fill="{coat}"/><path d="M-96 -26 Q-120 -26 -126 -8 L-90 -2 Z" fill="#1c1a22"/>'
         f'<circle cx="104" cy="-30" r="16" fill="{skin}"/>')
    g += f'<path d="M90 -34 Q92 -52 108 -50 Q122 -46 120 -34 Q110 -40 90 -34 Z" fill="{"#c8c4bc" if grey else hair}"/>'
    if cap: g += f'<path d="M88 -36 Q92 -56 108 -54 Q124 -52 122 -36 Z" fill="{cap}"/>'
    return g + '</g>'


def makar(x, y, s=1.0, flip=1, smoke=True):
    """Old Makar sitting up, facing us, a big pipe, grey moustache, red open chekmen."""
    g = (f'<g transform="translate({x} {y}) scale({s*flip} {s})"><path d="M-70 0 L-48 -66 L-20 -52 L-34 0 Z" fill="#22202a"/><path d="M70 0 L52 -66 L22 -52 L36 0 Z" fill="#22202a"/>'
         f'<path d="M-52 -50 L-40 -176 Q0 -196 40 -176 L52 -50 Z" fill="#8a3a2e"/><path d="M-14 -178 L14 -178 L2 -96 L-2 -96 Z" fill="{SKIN2}"/><path d="M-40 -170 L-62 -88 L-48 -80 L-34 -140 Z" fill="#7a3228"/>'
         f'<rect x="-52" y="-80" width="104" height="12" fill="#e3c27a"/><circle cx="0" cy="-212" r="27" fill="{SKIN2}"/><path d="M-28 -218 Q-30 -246 0 -246 Q30 -246 28 -218 Q10 -234 -28 -218 Z" fill="#d6d2ca"/>'
         f'<path d="M-24 -200 Q0 -184 24 -200 Q22 -190 0 -188 Q-22 -190 -24 -200 Z" fill="#e8e4dc"/><path d="M-12 -216 l8 -4 M12 -216 l-8 -4" stroke="#2a1a14" stroke-width="4"/>'
         f'<path d="M38 -176 L66 -150 L52 -206 Z" fill="#7a3228"/><path d="M14 -198 L74 -176" stroke="#3a2418" stroke-width="7" stroke-linecap="round"/><path d="M70 -182 l12 -4 l4 20 l-14 4 z" fill="#3a2418"/>')
    if smoke: g += '<circle cx="84" cy="-208" r="12" fill="#cfd6e0" opacity=".45"/><circle cx="102" cy="-236" r="18" fill="#cfd6e0" opacity=".32"/><circle cx="130" cy="-270" r="26" fill="#cfd6e0" opacity=".2"/>'
    return g + '</g>'


def wagon(x, y, s=1.0, body="#7a3a2a", canvas="#d8c9a0", lit=True):
    wh = lambda cx: (f'<circle cx="{cx}" cy="-44" r="44" fill="none" stroke="#2a1a14" stroke-width="9"/>' + "".join(f'<line x1="{cx}" y1="-44" x2="{cx+44*math.cos(a):.0f}" y2="{-44+44*math.sin(a):.0f}" stroke="#2a1a14" stroke-width="5"/>' for a in (0, 1.05, 2.1, 3.15, 4.2, 5.25)))
    return (f'<g transform="translate({x} {y}) scale({s})">{wh(-70)}{wh(70)}<rect x="-112" y="-132" width="224" height="72" fill="{body}"/>'
            f'<path d="M-104 -132 Q0 -270 104 -132 Z" fill="{canvas}"/><path d="M-60 -132 Q-30 -226 -20 -214 M20 -214 Q30 -226 60 -132" stroke="#a89870" stroke-width="4" fill="none"/>'
            f'<rect x="-30" y="-118" width="46" height="40" fill="{GOLD if lit else "#2a3148"}" stroke="#2a1a14" stroke-width="5"/><path d="M112 -90 L200 -40" stroke="#2a1a14" stroke-width="9" stroke-linecap="round"/></g>')


def tent(x, y, s=1.0, col="#a88a6a"):
    return f'<g transform="translate({x} {y}) scale({s})"><polygon points="-130,0 0,-170 130,0" fill="{col}"/><polygon points="-30,0 0,-90 30,0" fill="#2a1a14"/><path d="M0 -170 V-196" stroke="#2a1a14" stroke-width="6"/></g>'


def fiddle(x, y, s=1.0, rot=0, bow=True):
    g = f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><ellipse cx="0" cy="0" rx="22" ry="30" fill="#8a4a22"/><ellipse cx="0" cy="-34" rx="14" ry="20" fill="#8a4a22"/><rect x="-3" y="-90" width="6" height="64" fill="#2a1a14"/><circle cx="0" cy="-92" r="6" fill="#2a1a14"/>'
    if bow: g += '<path d="M-60 14 L70 -40" stroke="#e8d8a8" stroke-width="3"/>'
    return g + '</g>'


def pipe_smoke(x, y, s=1.0): return f'<circle cx="{x}" cy="{y}" r="{12*s}" fill="#cfd6e0" opacity=".4"/><circle cx="{x+14*s}" cy="{y-26*s}" r="{18*s}" fill="#cfd6e0" opacity=".28"/>'


def steppe_night(r, hy=560):
    d, b = sky("#0b1424", "#2c3a58")
    b += stars(r, 70, 1600, hy - 120) + clouds(r, 5, 120, hy - 80) + f'<rect y="{hy-60}" width="1600" height="90" fill="{FAR}"/>' + ground(hy, GRASS)
    return d, b


def ring_of_people(cx, cy, specs):
    return "".join(fig(cx + dx, cy + dy, s, **kw) for dx, dy, s, kw in specs)


# ---------------------------------------------------------------- part I
def a1():  # the fire on the autumn steppe: old Makar with his pipe, the young traveller wrapped in a coat, sea on the right
    r = R(1); d, b = steppe_night(r, 600)
    b += f'<polygon points="1020,545 1600,530 1600,660 860,612" fill="{SEA}"/>' + "".join(f'<path d="M{x} {y} q20 -10 40 0 t40 0" stroke="#4a6a88" stroke-width="3" fill="none"/>' for x, y in ((1010, 566), (1180, 590), (1360, 572), (1480, 610), (1060, 620)))
    b += wagon(250, 620, .5) + tent(420, 628, .45) + glow(330, 560, 160, .16) + horse(130, 640, .4, "#150f10") + horse(520, 640, .38, "#1c1412") + horse(580, 645, .36, "#150f10")
    b += tufts(r, 40, 650, 890, "#5c5430")
    b += fire(780, 790, 1.15) + lying(430, 830, 1.0, "#55565e", cap="#2a3a30") + makar(1050, 810, 1.15)
    b += leaves(r, 16, 400, 1300, 380, 780) + f'<path d="M0 640 q300 -20 600 0" stroke="#3a4228" stroke-width="3" fill="none"/>'
    return svg(b, d)


def a1b():  # Makar's words: the road across the steppe to the sea, the lone ploughman, the traveller with a bag
    r = R(11); d, b = sky("#31416a", "#e8a574")
    b += '<circle cx="1180" cy="520" r="70" fill="#fbe0a0" opacity=".9"/>' + f'<rect x="0" y="540" width="1600" height="120" fill="#4a6a88"/><rect x="0" y="540" width="1600" height="20" fill="#f0c890" opacity=".5"/><polygon points="1000,650 1600,640 1600,900 1000,900" fill="#6a6038"/>'
    b += '<path d="M0 560 Q400 520 1000 560 Q1300 600 1600 650 L1600 900 L0 900 Z" fill="#8a7a46"/><path d="M0 640 Q500 590 1000 630 Q1300 650 1600 700 L1600 900 L0 900 Z" fill="#6a6038"/>' + ""
    b += '<path d="M500 900 Q800 760 640 650 Q560 600 760 580 Q900 570 960 560 L980 566 Q900 590 780 612 Q640 650 760 740 Q900 840 900 900 Z" fill="#c4a468" opacity=".85"/>'
    b += '<g transform="translate(240 600)"><rect x="-70" y="-26" width="46" height="10" fill="#150f10"/><path d="M-24 -20 L26 -52" stroke="#150f10" stroke-width="4"/><g fill="#150f10"><ellipse cx="-12" cy="-30" rx="22" ry="12"/><rect x="-28" y="-26" width="4" height="22"/><rect x="2" y="-26" width="4" height="22"/></g></g>'
    b += fig(330, 612, .38, "#3a2a22", cap="#150f10") + '<path d="M0 640 q80 -20 160 0" stroke="#3a3220" stroke-width="3" fill="none"/>'
    b += fig(790, 700, .75, "#3a4a38", nolegs=False) + '<path d="M826 650 l30 -30" stroke="#2a1a14" stroke-width="5"/><rect x="760" y="612" width="34" height="38" rx="8" fill="#6a4a30"/>'
    b += "".join(f'<path d="M{x} {y} l12 8 l12 -8" stroke="#2a2a38" stroke-width="3" fill="none"/>' for x, y in ((420, 230), (450, 250), (480, 236), (510, 262), (540, 244), (570, 270), (610, 256)))
    b += tufts(r, 50, 700, 890, "#7a6a3c")
    return svg(b, d)


def a1c():  # the camp at night, Nonka sings
    r = R(12); d, b = steppe_night(r, 560)
    b += wagon(250, 700, 1.15) + wagon(1330, 700, 1.15, "#3a5a48") + tent(830, 660, .9) + tufts(r, 40, 700, 890, "#5c5430")
    b += fire(780, 830, .8, True) + glow(1000, 620, 260, .1)
    b += fig(1040, 810, 1.35, "#b8362a", hair="#150f0f", dress=True, longhair=True, coins=True, trim="#e3c27a", scarf="#e3c27a") + "".join(f'<circle cx="{1040+dx}" cy="{810-168+dy}" r="4" fill="{GOLD}"/>' for dx, dy in ((-18, 0), (-6, 6), (6, 6), (18, 0)))
    b += horse(120, 800, .8, "#150f10") + horse(380, 810, .75, "#2a1c18") + fig(560, 820, .7, "#2a3a2a", hair="#1a1210")
    b += f'<rect x="40" y="740" width="500" height="8" fill="#2a1a14"/>' + leaves(r, 8, 300, 1300, 300, 700)
    return svg(b, d)


# ---------------------------------------------------------------- part II
def a2():  # Loiko steals a horse from under a guarded stable
    r = R(2); d, b = sky("#10182c", "#3a4a6a")
    b += stars(r, 40, 1600, 360) + moon(1280, 190, 56) + ground(640, "#3a3a2a")
    b += '<rect x="60" y="360" width="520" height="290" fill="#5a3a2c"/><polygon points="30,370 320,230 610,370" fill="#3a2a20"/><rect x="230" y="450" width="180" height="200" fill="#1a1210"/><rect x="260" y="470" width="120" height="180" fill="#f0c060" opacity=".25"/>'
    b += glow(330, 760, 220, .18) + f'<rect x="318" y="730" width="24" height="34" rx="4" fill="{GOLD}"/><rect x="326" y="700" width="8" height="32" fill="#2a1a14"/>'
    for i, (x, rot) in enumerate(((220, 0), (300, 0), (420, 0), (500, 0))):
        b += fig(x, 810 + (i % 2) * 14, .85, "#2a4a8a", cap="#8a2a22", rot=-60 if i in (1, 3) else 0) + f'<path d="M{x+26} 810 l0 -210" stroke="#2a1a14" stroke-width="4"/>'
    b += glow(1000, 740, 380, .1, "#c8d8f0") + horse(1000, 780, 1.4, "#ece6d8", gallop=True) + rider(1040, 780 - 100 * 1.4, 1.4, coat="#c4432e", hair="#150f10", curls=True, mus="#150f10")
    b += "".join(f'<path d="M{x} {y} l-70 4" stroke="#8a9ab0" stroke-width="3" opacity=".5"/>' for x, y in ((820, 800), (780, 830), (860, 770)))
    b += tufts(r, 30, 700, 890, "#5a5a3a")
    return svg(b, d)


def a2b():  # Radda kicks the magnate's purse into the mud
    r = R(21); d, b = sky("#8aa6d0", "#f4dcc0")
    b += '<path d="M0 520 Q400 440 800 520 T1600 500 L1600 900 L0 900 Z" fill="#7a8a58"/>' + ground(640, "#6a5a40") + '<ellipse cx="960" cy="850" rx="240" ry="34" fill="#4a3a28"/>'
    b += wagon(1330, 690, 1.0) + tent(1560, 700, .6) + tufts(r, 30, 660, 890, "#8a9a58")
    b += horse(330, 790, 1.5, "#d8c8a8", flip=1) + fig(330 + 20, 790 - 1.5 * 100 + 38 * 1.5, 1.5, "#2a50a0", cap="#2a50a0", nolegs=True, mus="#d6d2ca", grey=True, skin=SKIN2)
    b += '<path d="M330 560 l100 160" stroke="#cfd6e0" stroke-width="7"/>' + f'<circle cx="330" cy="470" r="8" fill="{GOLD}"/>' + f'<path d="M280 458 l100 0 l-12 -40 l-76 0 z" fill="#2a60c0"/>' 
    b += fig(960, 800, 1.45, "#3a7a50", dress=True, longhair=True, hair="#100c0c", coins=True, trim="#c4432e", scarf="#c4432e") + '<path d="M900 790 L850 836" stroke="#d2a07c" stroke-width="14" stroke-linecap="round"/>'
    b += '<g transform="translate(745 840)"><path d="M-30 0 Q-34 -34 0 -40 Q34 -34 30 0 Z" fill="#6a3a22"/><rect x="-12" y="-46" width="24" height="10" fill="#8a5a32"/></g>' + "".join(f'<circle cx="{x}" cy="{y}" r="6" fill="{GOLD}"/>' for x, y in ((700, 856), (780, 860), (820, 848), (668, 840)))
    return svg(b, d)


# ---------------------------------------------------------------- part III
def a3():  # Loiko rides out of the dark into the firelight, fiddle in hand
    r = R(3); d, b = steppe_night(r, 580)
    b += wagon(1330, 640, .9) + tent(1000, 640, .6) + tufts(r, 40, 660, 890, "#5c5430")
    b += fire(880, 790, 1.1)
    b += fig(1020, 800, 1.2, "#6a3a32", grey=True, cap="#3a2a22", mus="#d6d2ca", skin=SKIN2) + fig(1160, 804, 1.1, "#2a4a3a", hair="#e0ddd6", grey=True, skin=SKIN2, mus="#e0ddd6")
    b += lying(700, 830, .9, "#8a3a3a", hair="#100c0c", flip=-1) + fig(1300, 808, 1.0, "#3a4a6a", hair="#1a1210", scarf="#c4432e", mus="#1a1210")
    b += horse(300, 800, 1.35, "#201612") + rider(310, 800 - 100 * 1.35, 1.35, coat="#c4432e", hair="#150f10", curls=True, mus="#150f10") + fiddle(370, 640, .8, 20) + glow(330, 640, 250, .14)
    b += f'<path d="M0 700 q150 -30 280 0" stroke="#201a14" stroke-width="3" fill="none"/>'
    return svg(b, d)


def a3b():  # Loiko playing before a huge moon, the camp listening below
    r = R(31); d, b = sky("#0a1226", "#35456a")
    b += stars(r, 80, 1600, 520) + moon(800, 300, 170, "#f6f0d8") + ground(640, "#3a3a2c") + f'<path d="M0 660 Q800 540 1600 660 L1600 900 L0 900 Z" fill="#2a3022"/>'
    b += f'<path d="M520 780 Q800 590 1080 780 Z" fill="#1c2216"/>' + fig(800, 700, 1.6, "#120f14", curls=True, hair="#0c0a0c", skin="#9a7058", legs="#120f14", mus="#0c0a0c") + fiddle(822, 520, .7, 70) + '<path d="M740 560 L890 470" stroke="#e8d8a8" stroke-width="3"/>'
    b += fire(300, 840, .6, True) + fig(240, 850, .6, "#6a3a32") + fig(360, 856, .6, "#2a4a3a") + lying(140, 870, .5, "#8a3a3a", flip=-1) + fire(1300, 850, .6, True) + fig(1240, 856, .6, "#3a4a6a") + fig(1360, 860, .6, "#6a3a32")
    b += tufts(r, 30, 700, 890, "#4a5030")
    return svg(b, d)


# ---------------------------------------------------------------- part IV
def a4():  # the song: Loiko sings, Radda lies on her back looking at the sky
    r = R(4); d, b = steppe_night(r, 560)
    b += wagon(280, 640, .9) + wagon(1380, 640, .9, "#3a5a48") + tufts(r, 40, 660, 890, "#5c5430")
    b += fire(800, 800, 1.1) + fig(1020, 806, 1.5, "#c4432e", hair="#150f10", curls=True, mus="#150f10", skin="#b88a68") + fiddle(1030, 640, .72, 62)
    b += lying(560, 830, 1.15, "#3a7a50", hair="#100c0c") + '<path d="M458 806 q-60 -4 -100 12" stroke="#100c0c" stroke-width="14" fill="none" stroke-linecap="round"/>'
    b += fig(1230, 810, 1.15, "#6a3a32", grey=True, cap="#3a2a22", mus="#d6d2ca", skin=SKIN2) + fig(1350, 818, 1.05, "#2a4a3a", hair="#e0ddd6", grey=True, skin=SKIN2, mus="#e0ddd6") + fig(380, 806, 1.0, "#3a4a6a", hair="#1a1210", scarf="#c4432e")
    b += moon(1400, 150, 36) + "".join(f'<circle cx="{r.randint(1000,1560)}" cy="{r.randint(60,280)}" r="3" fill="{GOLD}"/>' for _ in range(6))
    return svg(b, d)


def a4b():  # the whip: Loiko flat on his back, Radda smiling with the whip handle
    r = R(41); d, b = steppe_night(r, 560)
    b += wagon(260, 640, .9) + tent(1400, 650, .8) + tufts(r, 40, 660, 890, "#5c5430")
    b += fire(430, 800, 1.0) + fig(640, 812, 1.2, "#6a3a32", grey=True, cap="#3a2a22", mus="#d6d2ca", skin=SKIN2) + fig(1330, 814, 1.1, "#2a4a3a", hair="#e0ddd6", grey=True, skin=SKIN2, mus="#e0ddd6")
    b += fig(900, 760, 1.5, "#c4432e", hair="#150f10", curls=True, mus="#150f10", rot=-68, skin="#b88a68")
    b += fig(1150, 822, 1.45, "#3a7a50", dress=True, longhair=True, hair="#100c0c", coins=True, trim="#c4432e", scarf="#c4432e")
    b += '<path d="M1110 740 L1020 770" stroke="#d2a07c" stroke-width="12" stroke-linecap="round"/><path d="M1020 770 q-40 40 -92 -6" stroke="#2a1a14" stroke-width="5" fill="none"/><rect x="1004" y="760" width="22" height="9" fill="#8a5a32" transform="rotate(-20 1015 765)"/>'
    b += "".join(f'<path d="M{x} {y} l16 -12 M{x+4} {y+14} l18 -2" stroke="{GOLD}" stroke-width="3"/>' for x, y in ((820, 600), (980, 640)))
    return svg(b, d)


# ---------------------------------------------------------------- part V
def ravine(r, close=False):
    d, b = sky("#08101e", "#2c3e60")
    b += stars(r, 70, 1600, 360) + moon(800, 170, 64, "#f6f0d8") + clouds(r, 3, 120, 300, "#22304a", .6)
    b += '<polygon points="0,380 520,420 700,900 0,900" fill="#1c2216"/><polygon points="1600,360 1080,420 900,900 1600,900" fill="#222a1c"/>'
    b += '<path d="M700 900 Q760 760 790 640 Q800 560 806 500 Q820 560 850 640 Q880 760 900 900 Z" fill="#6a86a8" opacity=".85"/><path d="M730 900 Q780 760 800 620" stroke="#d8e6f4" stroke-width="5" fill="none" opacity=".6"/>'
    b += f'<path d="M0 380 q200 -50 520 40 M1600 360 q-300 -40 -520 60" stroke="#32402a" stroke-width="10" fill="none"/>'
    return d, b


def a5():  # moonlit ravine: Loiko on a stone, Makar watching from the bank, Radda coming from the camp
    r = R(5); d, b = ravine(r)
    b += tufts(r, 26, 400, 480, "#4a5a34") + "".join(f'<ellipse cx="{x}" cy="{y}" rx="{w}" ry="{w*.5:.0f}" fill="#3a3e48"/>' for x, y, w in ((820, 780, 90), (960, 860, 70), (630, 820, 60)))
    b += fig(820, 780, 1.05, "#c4432e", hair="#150f10", curls=True, mus="#150f10", skin="#a88260", rot=6) + '<path d="M780 668 q40 -10 80 4" stroke="#150f10" stroke-width="8" fill="none" opacity="0"/>'
    b += lying(300, 440, .5, "#8a3a2e", hair="#d6d2ca", grey=True) + '<circle cx="1360" cy="372" r="3" fill="#fff"/>' + fire(1500, 392, .35, True)
    b += fig(1280, 408, .42, "#3a7a50", dress=True, longhair=True, hair="#100c0c")
    b += glow(806, 520, 220, .09, "#cfe0f4")
    return svg(b, d)


def a5b():  # the pistol at Loiko's forehead, the knife on the ground between them
    r = R(51); d, b = ravine(r)
    b += tufts(r, 20, 420, 480, "#4a5a34") + ground(800, "#222a1c")
    b += fig(560, 850, 2.2, "#c4432e", hair="#150f10", curls=True, mus="#150f10", skin="#a88260") + fig(1040, 850, 2.2, "#3a7a50", dress=True, longhair=True, hair="#100c0c", coins=True, trim="#c4432e", scarf="#c4432e")
    b += '<path d="M930 636 L700 560" stroke="#d2a07c" stroke-width="18" stroke-linecap="round"/><path d="M690 548 l-40 -14 l4 -16 l44 12 z" fill="#2a2a32"/><rect x="672" y="548" width="26" height="14" fill="#2a2a32" transform="rotate(20 685 555)"/>'
    b += '<g transform="translate(800 840) rotate(-8)"><path d="M-70 0 L40 -8 L60 -2 L40 6 Z" fill="#cfd6e0"/><rect x="-100" y="-8" width="34" height="14" rx="4" fill="#6a3a22"/></g>'
    b += glow(620, 560, 160, .1, "#cfe0f4")
    return svg(b, d)


# ---------------------------------------------------------------- part VI
def a6():  # the camp gathered by the fire: Loiko with lowered eyes, Radda pointing to her feet
    r = R(6); d, b = sky("#161c34", "#6a4a52")
    b += stars(r, 30, 1600, 300) + '<rect y="520" width="1600" height="60" fill="#2a2a24"/>' + ground(580, "#4a4030")
    b += wagon(220, 640, .9) + wagon(1390, 640, .9, "#3a5a48") + tent(800, 620, .7) + tufts(r, 30, 660, 890, "#5c5430")
    b += fire(800, 820, 1.1)
    b += fig(560, 840, 1.6, "#c4432e", hair="#150f10", curls=True, mus="#150f10", skin="#b88a68") + '<path d="M540 640 q-6 20 -2 30" stroke="#6a8aa8" stroke-width="4" fill="none"/>'
    b += fig(1080, 840, 1.6, "#3a7a50", dress=True, longhair=True, hair="#100c0c", coins=True, trim="#c4432e", scarf="#c4432e") + '<path d="M1058 726 L1040 810" stroke="#d2a07c" stroke-width="14" stroke-linecap="round"/>'
    b += fig(260, 858, 1.2, "#6a3a32", grey=True, cap="#3a2a22", mus="#d6d2ca", skin=SKIN2) + fig(1330, 858, 1.2, "#2a4a3a", hair="#e0ddd6", grey=True, skin=SKIN2, mus="#e0ddd6") + fig(400, 880, 1.0, "#3a4a6a", scarf="#c4432e") + fig(1240, 880, 1.0, "#6a3a32", cap="#2a2a30")
    return svg(b, d)


def a6b():  # Radda lies dead, Loiko at her feet, Danilo holds the knife, the men stand bare-headed
    r = R(61); d, b = steppe_night(r, 580)
    b += tent(1380, 650, .8) + wagon(220, 660, .8) + tufts(r, 40, 660, 890, "#5c5430") + fire(800, 640, .5, True)
    b += '<path d="M420 820 q200 -50 520 -10 q-40 40 -520 10 Z" fill="#100c0c" opacity=".5"/>'
    b += '<g transform="translate(700 812)"><path d="M-240 0 L-20 -26 Q60 -40 150 -20 L170 0 Z" fill="#3a7a50"/><path d="M-250 0 L-230 -32 L-190 -26 L-190 0 Z" fill="#c4432e" opacity="0"/>' + f'<circle cx="190" cy="-14" r="17" fill="{SKIN}"/><path d="M170 -10 Q150 40 90 46 Q150 22 168 -2 Z" fill="#100c0c"/><path d="M-60 -34 L-52 -48" stroke="#6a3a22" stroke-width="8"/><circle cx="-56" cy="-52" r="5" fill="{GOLD}"/><path d="M-20 -30 q-30 -8 -34 -22" stroke="{SKIN}" stroke-width="9" fill="none"/><path d="M-60 -50 q-10 14 -2 24" stroke="#100c0c" stroke-width="6" fill="none"/></g>'
    b += fig(412, 840, 1.15, "#c4432e", hair="#150f10", curls=True, rot=-92, skin="#b88a68") + '<path d="M470 818 q10 -8 20 0" stroke="none"/>'
    b += fig(1120, 850, 1.5, "#6a3a32", grey=True, mus="#d6d2ca", skin=SKIN2) + '<path d="M1100 740 l-30 20" stroke="#6a3a32" stroke-width="14"/><path d="M1060 742 l-14 42 l14 6 l8 -44 z" fill="#cfd6e0"/>'
    b += fig(1290, 856, 1.2, "#2a4a3a", hair="#e0ddd6", grey=True, skin=SKIN2, mus="#e0ddd6") + fig(950, 870, 1.0, "#3a4a6a") + fig(110, 872, 1.0, "#6a3a32")
    b += lying(1500, 888, .6, "#55565e", hair="#e0ddd6", grey=True)
    return svg(b, d)


def a6c():  # the dying fire, horses standing round, Makar asleep, rain
    r = R(62); d, b = sky("#080e1c", "#222f48")
    b += clouds(r, 6, 80, 420, "#141c30", .85) + f'<rect y="500" width="1600" height="70" fill="{SEA}"/>' + "".join(f'<path d="M{x} {y} q20 -8 40 0 t40 0" stroke="#3a5a78" stroke-width="3" fill="none"/>' for x, y in ((100, 530), (500, 546), (900, 524), (1300, 540))) + ground(570, "#2e2c20")
    b += fire(800, 780, .45, True) + glow(800, 760, 300, .1)
    for x, y, s_, c in ((330, 700, 1.1, "#0e0a0a"), (520, 770, 1.15, "#1c1412"), (1160, 700, 1.1, "#150f10"), (1280, 780, 1.2, "#0e0a0a"), (880, 650, .9, "#150f10"), (600, 650, .85, "#1c1412")):
        b += horse(x, y, s_, c, flip=-1 if x > 800 else 1)
    b += '<path d="M1220 800 q-40 -50 -100 -30" stroke="none"/>' + lying(1040, 850, 1.05, "#8a3a2e", hair="#d6d2ca", grey=True, flip=-1) + lying(560, 850, 1.0, "#55565e", cap="#2a3a30")
    b += rain(r, 180, op=.5)
    return svg(b, d)


def ghosts(r, scale=1.0, ox=0, oy=0):
    b = f'<g opacity=".92" transform="translate({ox} {oy}) scale({scale})">'
    b += '<g transform="translate(560 640)"><path d="M-30 -160 Q-10 -240 40 -200 Q90 -170 70 -60 Q40 40 -30 80 Q-90 30 -60 -60 Z" fill="#c4432e" opacity=".0"/></g>'
    b += glow(700, 420, 280, .12, "#f0d8c0")
    b += fig(700, 640, 2.6, "#b83a30", dress=True, longhair=True, hair="#100c0c", coins=True, trim="#e3c27a", scarf="#e3c27a", skin="#e8cdb4") + '<path d="M690 372 q-20 40 -60 70" stroke="#e8cdb4" stroke-width="22" stroke-linecap="round" fill="none"/><path d="M650 420 q-12 14 -30 22" stroke="#100c0c" stroke-width="8" fill="none"/>'
    b += "".join(f'<path d="M{x} {y} l-4 -14 l8 0 z" fill="{RED}"/><circle cx="{x}" cy="{y}" r="5" fill="#ff7a3a"/>' for x, y in ((640, 470), (630, 520), (648, 580), (636, 640), (646, 700)))
    b += fig(420, 640, 2.4, "#6a2a22", hair="#150f10", curls=True, skin="#8a6a52", rot=-10) + '<path d="M410 420 q-30 80 6 150" stroke="#150f10" stroke-width="20" fill="none" opacity=".9"/>'
    b += "".join(f'<circle cx="{x}" cy="{y}" r="6" fill="#bcd0ec" opacity=".8"/>' for x, y in ((420, 500), (428, 540), (416, 590)))
    return b + '</g>'


def a6d():  # the vision: the two figures circling in the dark above the steppe, the rain, the sea
    r = R(63); d, b = sky("#05091a", "#1a2640")
    b += clouds(r, 8, 60, 520, "#10182e", .9) + ghosts(r, 1.0, 180, 0) + f'<rect y="760" width="1600" height="140" fill="{SEA}"/>' + "".join(f'<path d="M{x} {y} q30 -12 60 0 t60 0" stroke="#4a6a88" stroke-width="3" fill="none"/>' for x, y in ((60, 790), (400, 820), (800, 800), (1160, 830), (1420, 796)))
    b += fire(1300, 880, .35, True) + lying(1240, 892, .4, "#8a3a2e", grey=True, hair="#d6d2ca") + rain(r, 200, op=.4)
    return svg(b, d)


def cover(ru=False):
    r = R(9); d, b = sky("#070c1c", "#26365a", 3000, 3000)
    b += stars(r, 110, 3000, 1500) + moon(2260, 1000, 170, "#f6f0d8") + clouds(r, 8, 900, 1800, "#10182e", .8, 3000)
    b += f'<rect y="2420" width="3000" height="140" fill="{SEA}"/>' + "".join(f'<path d="M{x} {y} q40 -14 80 0 t80 0" stroke="#4a6a88" stroke-width="5" fill="none"/>' for x, y in ((120, 2470), (700, 2510), (1300, 2480), (1900, 2520), (2500, 2480))) + ground(2560, "#2e2c20", 3000, 3000)
    b += '<g transform="translate(0 800) scale(1.6)">' + ghosts(r, 1.0, 140, 0) + '</g>'
    b += '<g transform="translate(2100 2620) scale(2)">' + fire(0, 0, 1.0) + fig(190, 6, 1.0, "#6a3a32", grey=True, cap="#3a2a22", mus="#d6d2ca", skin=SKIN2) + lying(-220, 10, 1.0, "#8a3a2e", hair="#d6d2ca", grey=True) + '</g>'
    b += tufts(r, 40, 2640, 2980, "#5c5430", 3000) + "".join(f'<circle cx="{r.randint(0,3000)}" cy="{r.randint(1500,3000)}" r="4" fill="#bcd0ec" opacity=".3"/>' for _ in range(120)) + rain(r, 220, 3000, 3000, .25)
    T = ("МАКСИМ ГОРЬКИЙ", "Макар Чудра") if ru else ("MAXIM GORKY", "Makar Chudra")
    fs = 300 if ru else 280
    b += (f'<text x="1500" y="380" text-anchor="middle" font-family="Georgia, serif" font-size="92" letter-spacing="30" fill="#e3c27a">{T[0]}</text>'
          f'<text x="1500" y="740" text-anchor="middle" font-family="Georgia, serif" font-weight="bold" font-size="{fs}" fill="{PAPER}">{T[1]}</text>'
          f'<rect x="1200" y="860" width="600" height="8" fill="#e3c27a"/><rect x="1330" y="890" width="340" height="5" fill="#e3c27a"/>')
    return svg(b, d, 3000, 3000)


FILES = {"1_campfire": a1, "1b_road": a1b, "1c_camp_nonka": a1c, "2_loiko_horse": a2, "2b_magnate": a2b, "3_rider": a3, "3b_fiddler": a3b,
         "4_song": a4, "4b_whip": a4b, "5_ravine": a5, "5b_standoff": a5b, "6_circle": a6, "6b_knife": a6b, "6c_end": a6c, "6d_vision": a6d,
         "cover": cover, "cover_ru": lambda: cover(True)}
if __name__ == "__main__":
    for n, fn in FILES.items():
        open(f"{OUT}/{n}.svg", "w", encoding="utf-8").write(fn()); print("wrote", n)
