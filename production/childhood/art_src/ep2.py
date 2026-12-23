#!/usr/bin/env python3
"""Tolstoy, "Childhood", episode 2 (chapters 9-16): flat SVG scenes. Run from the book folder: python3 art_src/ep2.py"""
import random, math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "poor-folk"))
import make_art as _pf
from make_art2 import candle, glow, paper, table, book, DWOOD, WOOD
svg, sky, lamp = _pf.svg, _pf.sky, _pf.lamp
_glow = glow


def glow(x, y, r=300, a=.2): return _glow(x, y, r * .8, a * .4)
PAPER, GOLD = _pf.PAPER, _pf.GOLD
OUT = "art"; os.makedirs(OUT, exist_ok=True)
SKIN, INK = "#e8c9a5", "#2a1d1a"
BROWN, BLUE, PALE, RED = "#6a4430", "#34508c", "#efe3cc", "#b8402e"


def R(s): return random.Random(s)


def hum(x, y, s=1.0, kind="man", coat="#6a4430", pants="#3a2e2a", hair="#6a4a2e", hat=None, arms=None, flip=False, skin=SKIN, apron=None):
    """flat storybook figure, y = ground line; kind: man|boy|woman|girl|old; hat = ('cap'|'scarf'|'top', colour); arms = [(x,y),(x,y)] hand points"""
    g = f'<g transform="translate({x} {y}) scale({-s if flip else s} {s})">'
    if kind in ("woman", "old", "girl"):
        hem = 50 if kind != "girl" else 38
        yb = 0 if kind != "girl" else -16
        g += f'<path d="M-17 -102 Q0 -112 17 -102 L22 -60 L{hem} {yb} L-{hem} {yb} L-22 -60 Z" fill="{coat}"/>'
        if kind == "girl": g += f'<rect x="-12" y="-16" width="8" height="16" fill="{skin}"/><rect x="4" y="-16" width="8" height="16" fill="#efe3cc"/>'
        if apron: g += f'<path d="M-12 -70 L12 -70 L18 -4 L-18 -4 Z" fill="{apron}"/>'
        if kind in ("woman", "girl"): g += f'<path d="M-17 -100 L17 -100 L8 -78 L-8 -78Z" fill="{PAPER}" opacity=".55"/>'
    else:
        g += f'<rect x="-17" y="-44" width="13" height="44" fill="{pants}"/><rect x="4" y="-44" width="13" height="44" fill="{pants}"/><rect x="-19" y="-6" width="16" height="6" fill="#1a1412"/><rect x="3" y="-6" width="16" height="6" fill="#1a1412"/>'
        g += f'<path d="M-24 -102 Q0 -114 24 -102 L30 -34 L-30 -34 Z" fill="{coat}"/><path d="M0 -102 V-34" stroke="#00000033" stroke-width="3"/>'
        if kind == "man": g += f'<path d="M-30 -34 L-26 -18 L-4 -32Z M30 -34 L26 -18 L4 -32Z" fill="{coat}"/>'
    arms = arms or [(-27, -52), (27, -52)]
    for sx, (ax, ay) in zip((-1, 1), arms):
        g += f'<path d="M{sx*20} -98 L{ax} {ay}" stroke="{coat}" stroke-width="12" stroke-linecap="round"/><circle cx="{ax}" cy="{ay}" r="5.5" fill="{skin}"/>'
    g += f'<circle cx="0" cy="-122" r="15" fill="{skin}"/>'
    if hat and hat[0] == "scarf":
        g += f'<path d="M-17 -118 Q-18 -142 0 -142 Q18 -142 17 -118 L14 -104 Q0 -112 -14 -104 Z" fill="{hat[1]}"/><circle cx="0" cy="-120" r="11" fill="{skin}"/>'
    else:
        g += f'<path d="M-15 -122 Q-17 -142 0 -142 Q17 -142 15 -122 Q9 -133 0 -131 Q-9 -133 -15 -122Z" fill="{hair}"/>'
        if kind == "man": g += f'<path d="M-15 -124 Q-17 -112 -12 -108 L-12 -122Z M15 -124 Q17 -112 12 -108 L12 -122Z" fill="{hair}"/>'
        if kind == "woman": g += f'<circle cx="0" cy="-142" r="8" fill="{hair}"/>'
    if hat and hat[0] == "cap": g += f'<path d="M-16 -134 Q0 -152 16 -134 Z" fill="{hat[1]}"/><circle cx="0" cy="-150" r="3" fill="{hat[1]}"/>'
    if hat and hat[0] == "top": g += f'<rect x="-14" y="-160" width="28" height="26" fill="{hat[1]}"/><rect x="-20" y="-136" width="40" height="6" fill="{hat[1]}"/>'
    return g + '</g>'


def bust(x, y, s=1.0, coat=BROWN, hair="#6a4a2e", skin=SKIN, arms=None, hat=None, flip=False, woman=False):
    """seated person seen to the waist, y = bottom of the torso (hidden by a table)"""
    g = f'<g transform="translate({x} {y}) scale({-s if flip else s} {s})">'
    g += f'<path d="M-30 0 Q-28 -78 -16 -90 Q0 -98 16 -90 Q28 -78 30 0 Z" fill="{coat}"/>'
    for sx, a in zip((-1, 1), arms or [(-34, 0), (34, 0)]):
        g += f'<path d="M{sx*22} -84 L{a[0]} {a[1]}" stroke="{coat}" stroke-width="12" stroke-linecap="round"/><circle cx="{a[0]}" cy="{a[1]}" r="5.5" fill="{skin}"/>'
    g += f'<circle cx="0" cy="-110" r="15" fill="{skin}"/>'
    if hat and hat[0] == "scarf":
        g += f'<path d="M-17 -106 Q-18 -130 0 -130 Q18 -130 17 -106 L14 -92 Q0 -100 -14 -92 Z" fill="{hat[1]}"/><circle cx="0" cy="-108" r="11" fill="{skin}"/>'
    else:
        g += f'<path d="M-15 -110 Q-17 -130 0 -130 Q17 -130 15 -110 Q9 -121 0 -119 Q-9 -121 -15 -110Z" fill="{hair}"/>'
        if woman: g += f'<circle cx="0" cy="-130" r="8" fill="{hair}"/>'
    if hat and hat[0] == "cap": g += f'<path d="M-16 -122 Q0 -140 16 -122 Z" fill="{hat[1]}"/>'
    return g + '</g>'


def ground(y, c1="#7a9a52", c2="#5d8040"):
    return f'<rect y="{y}" width="1600" height="{900-y}" fill="{c1}"/><path d="M0 {y+14} Q500 {y-10} 1000 {y+12} T1600 {y+6} V{y+110} H0Z" fill="{c2}" opacity=".7"/>'


def hills(y, c, seed=1, amp=60):
    r = R(seed); p = f"M0 {y} "
    for i in range(1, 9): p += f"Q{i*200-100} {y-r.randint(20,amp)} {i*200} {y-r.randint(0,25)} "
    return f'<path d="{p} V900 H0Z" fill="{c}"/>'


def tree(x, y, h, c="#4f7a3a", c2="#6a9448", trunk="#5a3a2c"):
    return (f'<rect x="{x-h*.05}" y="{y-h*.5}" width="{h*.1}" height="{h*.5}" fill="{trunk}"/><circle cx="{x}" cy="{y-h*.7}" r="{h*.38}" fill="{c}"/>'
            f'<circle cx="{x-h*.18}" cy="{y-h*.78}" r="{h*.26}" fill="{c2}"/><circle cx="{x+h*.2}" cy="{y-h*.62}" r="{h*.24}" fill="{c}"/>')


def birch(x, y, h, leaf="#8fae58", leaf2="#a8bf62", sway=0):
    s = f'<path d="M{x-h*.025} {y} L{x-h*.018+sway} {y-h} L{x+h*.018+sway} {y-h} L{x+h*.025} {y}Z" fill="#eee8dc"/>'
    s += "".join(f'<rect x="{x-h*.02+sway*(k/9)}" y="{y-h*(k/9)}" width="{h*.04}" height="{h*.012+2}" fill="#2a2420"/>' for k in (1.5, 3, 4.5, 6, 7.5))
    s += f'<ellipse cx="{x+sway}" cy="{y-h}" rx="{h*.16}" ry="{h*.2}" fill="{leaf}"/><ellipse cx="{x+sway-h*.1}" cy="{y-h*.82}" rx="{h*.1}" ry="{h*.12}" fill="{leaf2}"/><ellipse cx="{x+sway+h*.11}" cy="{y-h*.76}" rx="{h*.09}" ry="{h*.11}" fill="{leaf}"/>'
    return s


def wall(c1, c2, fy=640, floor="#6a4a38", base="#3a2a22"):
    return (f'<rect width="1600" height="{fy}" fill="{c1}"/><rect y="{fy*.62:.0f}" width="1600" height="{fy*.38:.0f}" fill="{c2}"/><rect y="{fy*.62:.0f}" width="1600" height="8" fill="{base}" opacity=".5"/>'
            f'<rect y="{fy}" width="1600" height="{900-fy}" fill="{floor}"/><rect y="{fy-10}" width="1600" height="14" fill="{base}"/>')


def window(x, y, w, h, outside="#9db4cf", frame=PAPER, moon=False, curtain=None):
    s = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{outside}"/>'
    if moon: s += f'<circle cx="{x+w*.66}" cy="{y+h*.3}" r="{w*.17}" fill="#f6efd2"/><circle cx="{x+w*.66}" cy="{y+h*.3}" r="{w*.27}" fill="#f6efd2" opacity=".2"/>'
    s += f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="none" stroke="{frame}" stroke-width="10"/><line x1="{x+w/2}" y1="{y}" x2="{x+w/2}" y2="{y+h}" stroke="{frame}" stroke-width="7"/><line x1="{x}" y1="{y+h*.4}" x2="{x+w}" y2="{y+h*.4}" stroke="{frame}" stroke-width="7"/>'
    s += f'<rect x="{x-14}" y="{y+h}" width="{w+28}" height="12" fill="{frame}"/>'
    if curtain:
        s += f'<path d="M{x-12} {y-14} L{x+w*.3} {y-14} Q{x+w*.14} {y+h*.5} {x+w*.2} {y+h+4} L{x-12} {y+h+4}Z" fill="{curtain}"/><path d="M{x+w+12} {y-14} L{x+w*.7} {y-14} Q{x+w*.86} {y+h*.5} {x+w*.8} {y+h+4} L{x+w+12} {y+h+4}Z" fill="{curtain}"/>'
    return s


def icons(x, y, s=1.0, lit=True):
    """icon corner: shelf with two icons and a red lamp"""
    g = f'<g transform="translate({x} {y}) scale({s})">'
    if lit: g += f'<circle cx="0" cy="40" r="120" fill="#f4a24a" opacity=".16"/><circle cx="0" cy="40" r="60" fill="#f4a24a" opacity=".22"/>'
    g += f'<rect x="-70" y="60" width="140" height="8" fill="#3a2418"/>'
    g += f'<rect x="-62" y="-30" width="60" height="86" rx="6" fill="#c89a3a"/><rect x="-54" y="-22" width="44" height="70" rx="4" fill="#7a4a3a"/><circle cx="-32" cy="2" r="9" fill="{SKIN}"/>'
    g += f'<rect x="6" y="-20" width="52" height="76" rx="6" fill="#c89a3a"/><rect x="13" y="-13" width="38" height="62" rx="4" fill="#46628a"/><circle cx="32" cy="10" r="8" fill="{SKIN}"/>'
    g += f'<path d="M0 -60 V-34" stroke="#3a2418" stroke-width="3"/><path d="M-9 -34 H9 L6 -20 H-6Z" fill="#c43a2a"/><path d="M0 -50 q-7 12 0 18 q7 -6 0 -18" fill="#ffd068"/>'
    return g + '</g>'


def horse(x, y, s=1.0, col="#7a4a30", flip=False, mane="#2a1d1a", harness=True):
    g = f'<g transform="translate({x} {y}) scale({-s if flip else s} {s})">'
    g += "".join(f'<rect x="{lx}" y="-70" width="13" height="70" fill="{col}"/><rect x="{lx-1}" y="-8" width="15" height="8" fill="#1a1412"/>' for lx in (-86, -64, 48, 68))
    g += f'<ellipse cx="0" cy="-100" rx="105" ry="46" fill="{col}"/><path d="M80 -120 Q112 -190 140 -170 L168 -130 L160 -110 L138 -122 Q120 -100 100 -78Z" fill="{col}"/>'
    g += f'<path d="M84 -126 Q106 -184 136 -172 L128 -150 Q108 -146 96 -112Z" fill="{mane}"/><path d="M-104 -112 Q-150 -90 -138 -40 Q-130 -80 -100 -92Z" fill="{mane}"/><circle cx="148" cy="-148" r="3" fill="#111"/>'
    if harness: g += f'<path d="M30 -140 Q40 -100 30 -56" stroke="#2a1d1a" stroke-width="8" fill="none"/><path d="M-20 -142 Q-10 -100 -20 -56" stroke="#2a1d1a" stroke-width="6" fill="none"/><path d="M96 -120 H128" stroke="#2a1d1a" stroke-width="6"/>'
    return g + '</g>'


def dog(x, y, s=1.0, col="#a0643a", flip=False):
    g = f'<g transform="translate({x} {y}) scale({-s if flip else s} {s})">'
    g += f'<rect x="-30" y="-30" width="8" height="30" fill="{col}"/><rect x="-14" y="-30" width="8" height="30" fill="{col}"/><rect x="18" y="-30" width="8" height="30" fill="{col}"/><rect x="32" y="-30" width="8" height="30" fill="{col}"/>'
    g += f'<ellipse cx="0" cy="-42" rx="46" ry="20" fill="{col}"/><path d="M36 -52 L66 -64 L76 -52 L72 -44 L40 -38Z" fill="{col}"/><path d="M44 -66 L56 -52 L36 -50Z" fill="#6a3a22"/><path d="M-44 -50 Q-64 -64 -66 -80" stroke="{col}" stroke-width="7" fill="none"/>'
    return g + '</g>'


def carriage(x, y, s=1.0, body="#3a4a6a", top=True, wheel="#d8b040"):
    g = f'<g transform="translate({x} {y}) scale({s})">'
    g += f'<rect x="-120" y="-150" width="240" height="90" rx="14" fill="{body}"/><rect x="-100" y="-130" width="100" height="50" fill="#9db4cf"/><rect x="10" y="-130" width="90" height="50" fill="#9db4cf"/>'
    if top: g += f'<path d="M-130 -150 Q-120 -230 0 -232 Q120 -230 130 -150Z" fill="#2a2420"/>'
    g += f'<rect x="-150" y="-62" width="300" height="12" fill="#2a2420"/>'
    for wx, r in ((-85, 52), (90, 44)):
        g += f'<circle cx="{wx}" cy="-{r-4}" r="{r}" fill="none" stroke="{wheel}" stroke-width="9"/><circle cx="{wx}" cy="-{r-4}" r="8" fill="{wheel}"/>' + "".join(f'<line x1="{wx}" y1="-{r-4}" x2="{wx+r*math.cos(a):.0f}" y2="{-(r-4)+r*math.sin(a):.0f}" stroke="{wheel}" stroke-width="4"/>' for a in [i*math.pi/4 for i in range(8)])
    return g + '</g>'


def stripes_floor(fy, c1, c2):
    return "".join(f'<rect x="{x}" y="{fy}" width="100" height="{900-fy}" fill="{c2}"/>' for x in range(0, 1600, 200)) + f'<rect y="{fy}" width="1600" height="900" fill="{c1}" opacity=".0"/>'


def chair(x, y, s=1.0, col="#7a4a30"):
    return f'<g transform="translate({x} {y}) scale({s})"><rect x="-30" y="-60" width="60" height="10" fill="{col}"/><rect x="-30" y="-130" width="10" height="130" fill="{col}"/><rect x="-30" y="-130" width="60" height="50" fill="{col}" opacity=".85"/><rect x="-28" y="-50" width="8" height="50" fill="{col}"/><rect x="20" y="-50" width="8" height="50" fill="{col}"/></g>'


def round_table(x, y, rx=230, col="#8a5a38", cloth=None):
    s = f'<rect x="{x-20}" y="{y}" width="40" height="{900-y}" fill="{DWOOD}"/>'
    s += f'<path d="M{x-rx} {y} V{y+90} Q{x} {y+130} {x+rx} {y+90} V{y}Z" fill="{cloth or col}"/><path d="M{x-rx} {y+80} Q{x} {y+120} {x+rx} {y+80} V{y+90} Q{x} {y+130} {x-rx} {y+90}Z" fill="#00000026"/><ellipse cx="{x}" cy="{y}" rx="{rx}" ry="34" fill="{cloth or col}"/><ellipse cx="{x}" cy="{y}" rx="{rx}" ry="34" fill="#ffffff" opacity=".12"/>'
    return s


# =================================================================================================================
def a09a_worm():
    d, b = sky("#f6dc9a", "#fbeccc")
    b += hills(520, "#a8bf7a", 3, 70) + hills(580, "#86a85c", 5, 50) + ground(620)
    b += '<circle cx="1230" cy="150" r="70" fill="#fff0b8" opacity=".9"/><circle cx="1230" cy="150" r="130" fill="#fff0b8" opacity=".25"/>'
    b += tree(140, 650, 420) + tree(1450, 660, 480, "#5a8a3a", "#78a448") + tree(1290, 640, 300)
    # the wagon (linejka) and horses far behind
    b += f'<g transform="translate(560 612)"><rect x="-120" y="-50" width="240" height="14" fill="#5a3a2c"/><rect x="-110" y="-36" width="220" height="10" fill="#8a5a38"/>' + "".join(f'<rect x="{x}" y="-70" width="8" height="36" fill="#5a3a2c"/>' for x in (-100, -40, 20, 80)) + '<circle cx="-80" cy="-12" r="26" fill="none" stroke="#3a2420" stroke-width="7"/><circle cx="80" cy="-12" r="26" fill="none" stroke="#3a2420" stroke-width="7"/></g>'
    b += horse(800, 628, .38) + horse(900, 630, .38, "#3a2a22")
    b += hum(1000, 640, .85, "boy", "#4a7aa8", hair="#5a3a22", arms=[(-22, -70), (26, -60)]) + hum(1070, 640, .85, "boy", "#6a8a4a", hair="#8a6a3a")
    # girls
    b += hum(300, 740, 1.55, "girl", "#e8dcc4", hair="#c89a52", arms=[(-52, -190), (52, -190)])  # Lyubochka, arms raised
    b += hum(570, 800, 1.75, "girl", "#f0e4cc", hair="#e0c48a", arms=[(-34, -110), (66, -112)])  # Katenka
    b += f'<path d="M630 696 q40 -36 84 -6 q-20 40 -84 6Z" fill="#6aa04a"/><path d="M634 696 q36 -20 74 -4" stroke="#cfe4a0" stroke-width="3" fill="none"/><path d="M660 686 q8 -10 16 0 q8 -10 16 0 q8 -8 14 2" stroke="#d8e84a" stroke-width="7" fill="none" stroke-linecap="round"/>'
    b += hum(760, 800, 1.7, "boy", "#4a6a9a", hair="#8a5a30")  # the narrator boy, behind Katenka's shoulder
    b += "".join(f'<circle cx="{x}" cy="{y}" r="6" fill="{c}"/>' for x, y, c in ((120, 800, "#f4e4a0"), (420, 840, "#f0a8a0"), (900, 850, "#f4e4a0"), (1180, 820, "#f0a8a0"), (1400, 860, "#fff")))
    return svg(b, d)


def a10a_papa_cards():
    d, b = sky("#1c1420", "#2e2028")
    b += wall("#4a2a2c", "#5a3434", 650, "#5a3a2c") + window(120, 90, 240, 360, "#1c2440", "#8a7a5a")
    b += window(1240, 90, 240, 360, "#1c2440", "#8a7a5a")
    # chandelier
    b += f'<path d="M800 0 V120" stroke="#3a2a18" stroke-width="6"/><path d="M700 150 Q800 190 900 150" stroke="#c89a3a" stroke-width="9" fill="none"/>' + "".join(candle(x, 148 + abs(x - 800) * .1, 24) for x in (704, 752, 800, 848, 896))
    b += glow(800, 190, 420, .3)
    # table with green cloth
    b += f'<rect x="300" y="620" width="1000" height="30" fill="#3a2418"/><rect x="330" y="650" width="26" height="250" fill="{DWOOD}"/><rect x="1244" y="650" width="26" height="250" fill="{DWOOD}"/>'
    b += '<polygon points="340,620 1260,620 1330,560 270,560" fill="#2f6a46"/><polygon points="270,560 1330,560 1250,548 350,548" fill="#3b7d54"/>'
    # gentlemen
    b += bust(560, 600, 1.7, "#2a3a5a", "#2a1d1a", arms=[(-50, -10), (50, -14)]) + bust(1090, 600, 1.7, "#3a4a38", "#a89a8a", arms=[(-50, -14), (50, -10)])
    b += bust(830, 566, 1.5, "#4a2a3a", "#1a1412", flip=True, arms=[(-44, -6), (44, -6)])
    b += bust(380, 640, 1.9, BROWN, "#6a4a2e", arms=[(-56, -30), (60, -50)])  # papa
    b += f'<g transform="translate(466 566)"><g transform="rotate(-8)"><rect x="-4" y="-34" width="26" height="38" fill="{PAPER}" transform="rotate(-24)"/><rect x="4" y="-36" width="26" height="38" fill="{PAPER}" transform="rotate(-6)"/><rect x="14" y="-34" width="26" height="38" fill="{PAPER}" transform="rotate(12)"/></g></g>'
    b += "".join(f'<ellipse cx="{x}" cy="{y}" rx="26" ry="8" fill="#e8b84a"/><ellipse cx="{x}" cy="{y-7}" rx="26" ry="8" fill="#f4d27a"/><ellipse cx="{x}" cy="{y-14}" rx="26" ry="8" fill="#e8b84a"/>' for x, y in ((660, 590), (700, 596), (940, 592), (980, 588)))
    b += "".join(f'<rect x="{x}" y="{y}" width="30" height="42" fill="{PAPER}" transform="rotate({r} {x} {y})"/>' for x, y, r in ((780, 566, -12), (830, 570, 8), (870, 562, 22)))
    b += f'<rect x="1160" y="560" width="14" height="60" fill="#c89a3a"/>' + candle(1220, 566, 40) + candle(230, 566, 40) + glow(1220, 520, 200, .25)
    return svg(b, d)


def a11a_piano_dusk():
    d, b = sky("#2c3a5e", "#4a4a68")
    b += wall("#52546e", "#5e5a72", 640, "#4a3a34", "#2a2030") + window(1180, 70, 280, 400, "#3e5088", "#d8d0c0", curtain="#7a4a5a")
    b += '<circle cx="1260" cy="190" r="14" fill="#fff8d8"/>'
    # study door ajar with warm light and Karl
    b += f'<rect x="120" y="150" width="190" height="490" fill="#3a2a24"/><rect x="132" y="162" width="166" height="478" fill="#f4c46a" opacity=".85"/>' + glow(215, 400, 280, .22)
    b += hum(215, 640, 1.6, "man", BLUE, hair="#8a8a8a", hat=("cap", RED), arms=[(-30, -70), (28, -90)]) + f'<rect x="248" y="150" width="62" height="490" fill="#2a1d18" transform="skewY(4)"/>'
    # piano
    b += '<rect x="480" y="360" width="400" height="280" fill="#2a1d1a"/><rect x="450" y="340" width="460" height="30" fill="#3a2a22"/><polygon points="450,340 910,340 980,270 520,270" fill="#2a1d1a"/><rect x="470" y="440" width="420" height="22" fill="#f1e6cc"/>' + "".join(f'<rect x="{x}" y="440" width="4" height="22" fill="#2a1d1a"/>' for x in range(498, 880, 28))
    b += '<rect x="500" y="640" width="26" height="150" fill="#2a1d1a"/><rect x="840" y="640" width="26" height="150" fill="#2a1d1a"/>' + candle(580, 340, 40) + glow(580, 290, 360, .3)
    b += hum(690, 660, 1.9, "woman", PALE, hair="#3a2a22", arms=[(-26, -110), (40, -108)]) + f'<rect x="640" y="640" width="100" height="14" fill="#3a2418"/>'
    # round table with the children drawing
    b += round_table(1060, 640, 260, "#7a4a30", "#a47a54")
    b += bust(900, 640, 1.2, "#4a6a9a", "#8a5a30", arms=[(-34, -20), (30, 4)]) + bust(1080, 640, 1.2, "#c8788a", "#c89a52", flip=True, arms=[(-30, -10), (30, 6)]) + bust(1250, 640, 1.2, "#6a8a5a", "#6a4a2e", arms=[(-30, 0), (26, 8)])
    b += "".join(paper(x, 636, 70, 8, t) for x, t in ((930, -4), (1060, 5), (1190, -2))) + '<circle cx="1000" cy="632" r="5" fill="#2a58a8"/><circle cx="1130" cy="634" r="5" fill="#c4432e"/>'
    return svg(b, d)


def a11b_study_karl():
    d, b = sky("#3a2a24", "#4a3428")
    b += wall("#6a4838", "#7a5444", 650, "#4a3024") + window(1180, 100, 250, 340, "#2c3a66", "#c8b898")
    b += "".join(f'<rect x="{120+i*100}" y="{150+j*95}" width="90" height="80" fill="#2a1a14"/><rect x="{128+i*100}" y="{158+j*95}" width="{18+(i*7+j*5)%16}" height="64" fill="{c}"/><rect x="{152+i*100}" y="{166+j*95}" width="{20+(i*3+j*9)%14}" height="56" fill="#8a6a4a"/>' for i in range(5) for j in range(4) for c in [("#6a2a2a", "#2a4a5a", "#5a4a2a")[(i+j) % 3]])
    # desk
    b += f'<rect x="800" y="590" width="560" height="34" fill="#3a2418"/><rect x="820" y="624" width="40" height="276" fill="{DWOOD}"/><rect x="1300" y="624" width="40" height="276" fill="{DWOOD}"/>'
    b += paper(980, 590, 220, 12, -3) + candle(1240, 590, 70) + glow(1240, 500, 420, .3) + '<rect x="1040" y="540" width="40" height="50" fill="#1a1412"/><path d="M1060 540 l30 -40" stroke="#f1e6cc" stroke-width="3"/>'
    b += hum(430, 700, 2.0, "man", BLUE, hair="#9a9a9a", hat=None, arms=[(-24, -108), (36, -70)])
    b += f'<path d="M455 625 q16 -18 38 0 q-6 14 -38 0Z" fill="{RED}"/>'
    b += hum(640, 700, 2.0, "man", BROWN, hair="#3a2a22", arms=[(-84, -104), (-30, -70)])
    b += chair(1490, 800, 1.7, "#5a3a2a") + hum(1490, 800, 1.5, "woman", PALE, hair="#3a2a22", arms=[(-30, -70), (30, -60)])
    return svg(b, d)


def a12a_closet():
    d, b = sky("#10141f", "#1a1c2a")
    # lit room beyond: Grisha's room
    b += '<rect x="330" y="120" width="940" height="560" fill="#3a2a2a"/><rect x="330" y="560" width="940" height="120" fill="#4a3428"/>' + icons(1040, 250, 1.4) + glow(800, 380, 520, .25)
    b += '<rect x="360" y="500" width="260" height="80" fill="#6a4a38"/><rect x="360" y="470" width="260" height="40" fill="#d8c8a8"/>'
    b += '<path d="M770 200 H1020 M770 200 V250" stroke="#8a7a5a" stroke-width="3" opacity=".0"/>'
    b += hum(800, 690, 2.2, "man", "#4a4038", pants="#5a5048", hair="#8a8a8a", arms=[(-36, -60), (50, -120)])  # Grisha
    b += '<path d="M884 570 v-190" stroke="#6a4a2e" stroke-width="7"/><rect x="940" y="478" width="16" height="30" fill="#c89a3a"/><path d="M948 440 q-10 20 0 34 q10 -12 0 -34" fill="#ffd068"/>'.replace("884 570 v-190", "716 600 v-300")
    b += glow(948, 470, 260, .45)
    # dark frame of the closet: planks and children's silhouettes
    b += '<polygon points="0,0 360,0 330,900 0,900" fill="#0a0c14"/><polygon points="1600,0 1240,0 1270,900 1600,900" fill="#0a0c14"/><rect y="0" width="1600" height="110" fill="#0a0c14"/><rect y="700" width="1600" height="200" fill="#0a0c14"/>'
    b += "".join(f'<line x1="{x}" y1="0" x2="{x-14}" y2="900" stroke="#1c202e" stroke-width="3"/>' for x in (60, 140, 220, 300))
    b += "".join(f'<g transform="translate({x} 900)"><circle cx="0" cy="-130" r="30" fill="#05060b"/><path d="M-50 0 Q-50 -92 0 -100 Q50 -92 50 0Z" fill="#05060b"/></g>' for x in (140, 270, 1330, 1460))
    return svg(b, d)


def a12b_grisha_prays():
    d, b = sky("#101830", "#1c2644")
    b += '<rect width="1600" height="640" fill="#2a2430"/><rect y="640" width="1600" height="260" fill="#32261e"/>'
    b += window(360, 80, 340, 470, "#26365e", "#6a6a74", moon=True) + '<path d="M360 550 H700 V480 L640 420 L570 480 L500 410 L430 470 L360 430Z" fill="#101a2c"/>' + "".join(f'<path d="M{x} 550 l18 -80 l18 80Z" fill="#0c1424"/>' for x in (400, 455, 540, 620, 670))
    b += icons(1330, 240, 1.9) + glow(1330, 300, 540, .3)
    # kneeling Grisha: long white figure with raised arms
    b += '<g transform="translate(980 740)"><path d="M-70 0 Q-60 -150 -40 -250 L40 -250 Q60 -150 70 0Z" fill="#ece6d8"/><path d="M-40 -240 L-110 -330 M40 -240 L110 -330" stroke="#ece6d8" stroke-width="26" stroke-linecap="round"/><circle cx="-112" cy="-338" r="12" fill="#e8c9a5"/><circle cx="112" cy="-338" r="12" fill="#e8c9a5"/>'
    b += '<circle cx="0" cy="-290" r="34" fill="#e8c9a5"/><path d="M-36 -290 Q-40 -340 0 -340 Q40 -340 36 -290 Q30 -312 0 -312 Q-30 -312 -36 -290Z" fill="#8a8a8a"/><path d="M-26 -270 Q0 -214 26 -270 Q0 -240 -26 -270Z" fill="#8a8a8a"/>'
    b += "".join(f'<ellipse cx="{-22+i*11}" cy="{-206+(i%2)*10}" rx="9" ry="5" fill="none" stroke="#5a5a62" stroke-width="3"/>' for i in range(5)) + '<path d="M-30 -190 Q0 -170 30 -190" stroke="#5a5a62" stroke-width="4" fill="none"/></g>'
    b += f'<rect x="790" y="590" width="12" height="160" fill="#6a4a2e" transform="rotate(8 790 750)"/>'
    b += '<polygon points="0,0 250,0 200,900 0,900" fill="#0a0c14" opacity=".95"/><rect y="760" width="1600" height="140" fill="#0a0c14" opacity=".92"/>'
    b += "".join(f'<g transform="translate({x} 900)"><circle cx="0" cy="-90" r="34" fill="#05060b"/><path d="M-60 0 Q-60 -48 0 -56 Q60 -48 60 0Z" fill="#05060b"/></g>' for x in (120, 250)) + '<path d="M250 0 L282 0 L226 900 L196 900Z" fill="#1a1620"/>'
    return svg(b, d)


def a13a_natashka():
    d, b = sky("#8ec2e8", "#e4eed0")
    b += hills(470, "#a6c07a", 7, 60) + ground(560, "#8cae5c", "#74a048")
    b += '<circle cx="250" cy="130" r="50" fill="#fff6c8"/>' + f'<path d="M0 560 Q800 600 1600 560 V900 H0Z" fill="#c8b48a" opacity=".5"/>'
    # manor house of Khabarovka
    b += f'<rect x="900" y="300" width="560" height="260" fill="#e8d8b0"/><polygon points="880,300 1180,190 1480,300" fill="#8a5a44"/><rect x="1130" y="220" width="100" height="80" fill="#e8d8b0"/>' + "".join(f'<rect x="{x}" y="350" width="64" height="100" fill="#46628a"/><rect x="{x+30}" y="350" width="4" height="100" fill="{PAPER}"/>' for x in (950, 1060, 1290, 1380))
    b += '<rect x="1140" y="400" width="80" height="160" fill="#5a3a2c"/>' + tree(840, 580, 380) + tree(1500, 590, 340, "#5a8a3a", "#78a448")
    # izba
    b += '<rect x="80" y="400" width="320" height="180" fill="#9a6a44"/><polygon points="50,400 240,290 430,400" fill="#c8a860"/><rect x="130" y="450" width="70" height="60" fill="#46628a"/><rect x="290" y="480" width="60" height="100" fill="#5a3a2c"/>'
    # well and hens
    b += '<rect x="520" y="560" width="80" height="50" fill="#8a7a6a"/><path d="M510 560 L560 520 L610 560Z" fill="#6a4a30"/>'
    b += "".join(f'<ellipse cx="{x}" cy="{y}" rx="18" ry="12" fill="{c}"/><circle cx="{x+14}" cy="{y-12}" r="7" fill="{c}"/><path d="M{x+20} {y-14} l8 3 l-8 3Z" fill="#e8a030"/>' for x, y, c in ((660, 690, "#f1e6cc"), (730, 730, "#b0623a"), (1120, 720, "#f1e6cc")))
    # Natashka: barefoot, plump, running; father Savva with the clarinet
    b += hum(880, 800, 1.7, "girl", "#c8a070", hair="#7a4a2a", arms=[(-62, -130), (66, -150)]) + '<circle cx="880" cy="800" r="0"/>'
    b += hum(1160, 790, 1.8, "man", "#4a5a8a", hair="#4a3426", arms=[(-34, -120), (30, -120)]) + '<rect x="1130" y="650" width="10" height="60" fill="#1a1412" transform="rotate(-24 1135 680)"/><path d="M1124 640 l-14 -20" stroke="#1a1412" stroke-width="8"/>'
    b += "".join(f'<circle cx="{x}" cy="{y}" r="5" fill="{c}"/>' for x, y, c in ((300, 700, "#fff"), (420, 760, "#f4e4a0"), (600, 800, "#f0a8a0"), (1420, 780, "#fff")))
    return svg(b, d)


def a13b_savishna_room():
    d, b = sky("#2a1c18", "#3a2a22")
    b += wall("#7a5438", "#8a6240", 650, "#5a3a2c", "#3a2418") + window(1180, 110, 250, 330, "#3a4a78", "#d8c8a8", curtain="#b08a5a")
    b += '<g transform="translate(1250 440)"><rect x="-30" y="-20" width="60" height="50" fill="#a0583a"/><circle cx="-14" cy="-40" r="14" fill="#3f7a3a"/><circle cx="12" cy="-48" r="14" fill="#4f8a3a"/><circle cx="0" cy="-60" r="9" fill="#c4432e"/></g>'
    b += icons(190, 220, 1.6) + glow(190, 280, 500, .3)
    # chests with iron bands
    for x, y, w, h in ((420, 650, 300, 130), (460, 530, 220, 120), (250, 700, 190, 100)):
        b += f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#7a4a2e"/><rect x="{x}" y="{y}" width="{w}" height="14" fill="#a06a3a"/>' + "".join(f'<rect x="{x+k}" y="{y}" width="12" height="{h}" fill="#3a3a3e"/>' for k in (28, w-40)) + f'<rect x="{x+w/2-12}" y="{y+h*.35}" width="24" height="30" fill="#c89a3a"/>'
    # bed
    b += '<rect x="1000" y="560" width="440" height="40" fill="#5a3a2c"/><rect x="1000" y="470" width="440" height="100" rx="10" fill="#c8506a"/><rect x="1000" y="470" width="440" height="22" fill="#e88aa0"/><rect x="1020" y="440" width="120" height="40" rx="14" fill="#f1e6cc"/>'
    b += glow(800, 540, 360, .25)
    # Natalya Savishna knitting a stocking; the boy listening
    b += hum(800, 760, 1.9, "old", "#5a4a68", hat=("scarf", "#e8e0d0"), apron="#e8e0d0", arms=[(-36, -80), (14, -76)]) + f'<path d="M776 690 L800 640" stroke="#e8e0d0" stroke-width="6"/>'
    b += chair(1010, 800, 1.5) + hum(1010, 800, 1.5, "boy", "#4a6a9a", hair="#8a5a30", flip=True, arms=[(-30, -60), (-30, -66)])
    b += '<g transform="translate(560 780)"><ellipse cx="0" cy="-16" rx="30" ry="16" fill="#b0a090"/><circle cx="26" cy="-30" r="12" fill="#b0a090"/><path d="M20 -42 l4 -12 l6 10Z" fill="#b0a090"/></g>'
    b += candle(590, 530, 46)
    return svg(b, d)


def a14a_farewell_porch():
    d, b = sky("#a8c4d8", "#f0e4c4")
    b += hills(450, "#b8b070", 11, 50) + ground(600, "#a89a5a", "#8e8248")
    b += '<rect x="0" y="600" width="1600" height="300" fill="#c8b48a" opacity=".55"/>'
    # manor facade with porch
    b += '<rect x="200" y="250" width="900" height="360" fill="#ecdcb4"/><polygon points="180,250 650,130 1120,250" fill="#8a4a38"/>' + "".join(f'<rect x="{x}" y="320" width="76" height="120" fill="#46628a"/><rect x="{x+36}" y="320" width="5" height="120" fill="{PAPER}"/><rect x="{x}" y="372" width="76" height="5" fill="{PAPER}"/>' for x in (250, 380, 840, 970))
    b += '<rect x="520" y="380" width="260" height="230" fill="#f4e8cc"/>' + "".join(f'<rect x="{x}" y="380" width="26" height="230" fill="#fffaf0"/>' for x in (520, 600, 680, 754)) + '<polygon points="500,380 650,320 800,380" fill="#8a4a38"/><rect x="590" y="430" width="120" height="180" fill="#5a3a2c"/>'
    b += '<rect x="480" y="610" width="340" height="24" fill="#c8b8a0"/><rect x="450" y="634" width="400" height="22" fill="#b8a88e"/>'
    b += "".join(birch(x, 640 + (x % 30), 300 - i * 14, "#d8a830", "#e8c050", 6) for i, x in enumerate((1230, 1330, 1410, 1480, 1550)))
    b += hum(650, 610, 1.7, "woman", PALE, hair="#3a2a22", arms=[(-30, -90), (36, -120)]) + '<path d="M610 480 q-6 40 -4 70" stroke="#5a8ad0" stroke-width="12" fill="none"/>'
    b += hum(560, 610, 1.1, "old", "#6a5a78", hat=("scarf", "#e8e0d0"))
    b += horse(1010, 800, .75, "#6a4228", flip=True) + horse(900, 800, .75, "#2e2a28", flip=True) + carriage(1180, 810, 1.15, "#34508c")
    r = R(14)
    for i in range(12):
        x = 70 + (i // 2) * 70 + (i % 2) * 36 + r.randint(-5, 5); y = 790 + (i % 2) * 55
        kind, col = (("woman", ("#8a6a5a", "#9a5a4a", "#5a6a8a")[i % 3]) if i % 2 else ("man", ("#6a5a4a", "#7a6a50", "#4a5a4a")[i % 3]))
        b += hum(x, y, 1.25, kind, col, hair="#5a3a22", hat=("scarf", ("#e0c070", "#c8505a", "#e8e0d0")[i % 3]) if kind == "woman" else None)
    b += hum(560, 860, 1.5, "man", "#4a4a5a", hair="#d8d8d0") + hum(640, 870, 1.1, "woman", "#6a5a78", hat=("scarf", "#e8e0d0"), arms=[(-26, -110), (26, -110)])
    b += "".join(f'<ellipse cx="{x}" cy="{y}" rx="8" ry="5" fill="#d8a830" transform="rotate({r.randint(0,90)} {x} {y})"/>' for x, y in ((1100, 700), (1220, 740), (700, 730), (400, 690), (1400, 720)))
    return svg(b, d)


def a14b_sit_before_leaving():
    d, b = sky("#6a6a78", "#8a8478")
    b += wall("#8a7a68", "#9a8670", 660, "#6a4a38", "#4a3426") + window(1210, 90, 250, 360, "#b8c4cc", "#e8dcc4", curtain="#7a5a68")
    b += '<rect x="120" y="150" width="170" height="260" fill="#2a1d1a"/><rect x="132" y="162" width="146" height="236" fill="#46628a" opacity=".8"/><rect x="520" y="120" width="560" height="14" fill="#c8b8a0" opacity=".0"/>'
    b += '<rect x="720" y="110" width="130" height="170" fill="#b89a4a"/><rect x="734" y="124" width="102" height="142" fill="#6a7a5a"/>'  # a painting on wall
    far = [(430, 1.7, "#4a4a5a", "#3a2a22", False, None), (590, 1.5, PALE, "#3a2a22", True, None), (1010, 1.5, "#5a3a4a", "#3a2a22", True, None), (1170, 1.7, BLUE, "#9a9a9a", False, ("cap", RED))]
    for x, sc, c, h, w, ht in far: b += bust(x, 650, sc, c, h, woman=w, hat=ht, arms=[(-38, -20), (38, -20)])
    for x, c, h, w in ((510, "#4a6a9a", "#8a5a30", False), (700, "#e8b8c0", "#c89a52", True), (900, "#c8788a", "#e0c48a", True), (1090, "#6a8a4a", "#6a4a2e", False)):
        b += bust(x, 640, 1.15, c, h, woman=w, arms=[(-30, -14), (30, -14)])
    b += round_table(800, 650, 380, "#7a4a30", "#b08a58")
    b += chair(1470, 800, 1.5, "#6a4a3a") + hum(1470, 800, 1.5, "man", "#5a5a68", hair="#c8c8c0", arms=[(-24, -80), (26, -70)])
    return svg(b, d)


def a14c_the_road():
    d, b = sky("#5a6a8a", "#f0b878")
    b += '<ellipse cx="520" cy="160" rx="420" ry="90" fill="#4a4a62"/><ellipse cx="650" cy="130" rx="300" ry="70" fill="#5a5a74"/><path d="M200 210 Q500 250 900 200" stroke="#f4c880" stroke-width="8" fill="none" opacity=".8"/>'
    b += '<circle cx="1380" cy="470" r="80" fill="#fff0b8" opacity=".8"/>'
    b += hills(520, "#9a8a5c", 21, 40) + hills(580, "#7a7a4a", 22, 30) + f'<rect y="580" width="1600" height="320" fill="#a49a58"/>'
    # far manor and avenue
    b += '<rect x="130" y="470" width="120" height="50" fill="#ecdcb4"/><polygon points="122,470 190,436 258,470" fill="#8a4a38"/>' + "".join(birch(300 + i * 36, 540 + i * 2, 120 - i * 2, "#d8a830", "#e8c050") for i in range(7))
    # road and dust
    b += '<path d="M180 560 Q700 600 1150 700 Q1400 760 1700 900 H1400 Q1000 760 600 650 Q300 590 160 570Z" fill="#c8a870"/><path d="M500 640 Q800 680 1100 740" stroke="#a88858" stroke-width="10" fill="none" opacity=".6"/>'
    b += "".join(f'<ellipse cx="{x}" cy="{y}" rx="{w}" ry="{w*.5}" fill="#e0c898" opacity="{o}"/>' for x, y, w, o in ((700, 640, 60, .5), (610, 628, 48, .4), (520, 616, 40, .3), (440, 604, 30, .25)))
    b += horse(1050, 740, .55, "#6a4228", flip=True) + horse(970, 740, .55, "#2e2a28", flip=True) + carriage(820, 752, .8, "#34508c")
    b += hum(850, 640, .6, "boy", "#4a6a9a", hair="#8a5a30", flip=True, arms=[(-20, -70), (20, -60)])
    b += horse(1260, 800, .55, "#8a5a38", flip=True) + carriage(1120, 810, .7, "#6a5a4a", top=False)
    # birches along the near side
    b += "".join(birch(x, y, h, "#d8a830", "#e8c050", 8) for x, y, h in ((1300, 740, 380), (1480, 800, 440), (60, 900, 560), (900, 640, 220)))
    b += "".join(f'<ellipse cx="{x}" cy="{y}" rx="9" ry="5" fill="#d8a830" transform="rotate({a} {x} {y})"/>' for x, y, a in ((1220, 560, 20), (1100, 480, 60), (980, 600, 100), (1380, 640, 40), (700, 530, 80)))
    return svg(b, d)


def a15a_tea_table_dusk():
    d, b = sky("#1e1a2a", "#2e2430")
    b += wall("#4a3030", "#5a3a34", 660, "#4a3224", "#2a1a16") + '<rect x="1150" y="100" width="300" height="380" fill="#14182c"/><rect x="1150" y="100" width="300" height="380" fill="none" stroke="#6a5a4a" stroke-width="10"/><line x1="1300" y1="100" x2="1300" y2="480" stroke="#6a5a4a" stroke-width="7"/>'
    b += '<circle cx="1210" cy="190" r="3" fill="#fff"/><circle cx="1380" cy="260" r="3" fill="#fff"/><circle cx="1260" cy="360" r="2" fill="#fff"/>'
    b += '<rect x="120" y="320" width="220" height="340" fill="#2a1a16"/><rect x="132" y="332" width="196" height="316" fill="#1a1216"/>'  # dark doorway to the hall
    # tea table with samovar
    b += f'<rect x="470" y="560" width="520" height="26" fill="#6a3f2e"/><rect x="490" y="586" width="22" height="314" fill="{DWOOD}"/><rect x="950" y="586" width="22" height="314" fill="{DWOOD}"/>'
    b += '<g transform="translate(860 560)"><rect x="-44" y="-120" width="88" height="120" rx="30" fill="#c8a040"/><rect x="-18" y="-150" width="36" height="30" fill="#c8a040"/><rect x="-54" y="-76" width="14" height="10" fill="#c8a040"/></g>' + "".join(f'<ellipse cx="{x}" cy="556" rx="24" ry="8" fill="#e8dcc4"/><path d="M{x-20} 556 q20 26 40 0Z" fill="#e8dcc4"/>' for x in (600, 680, 740))
    b += candle(560, 556, 70) + glow(580, 470, 380, .42)
    # armchair with the boy curled up asleep and the mother bending over
    b += '<g transform="translate(1000 760)"><rect x="-130" y="-170" width="260" height="170" rx="30" fill="#7a3a42"/><rect x="-150" y="-230" width="300" height="130" rx="40" fill="#8a4650"/><rect x="-150" y="-110" width="40" height="110" rx="14" fill="#6a2e38"/><rect x="110" y="-110" width="40" height="110" rx="14" fill="#6a2e38"/></g>'
    b += '<g transform="translate(960 640)"><path d="M-60 0 Q-50 -50 0 -54 Q60 -50 70 0Z" fill="#4a6a9a"/><circle cx="-20" cy="-70" r="28" fill="#e8c9a5"/><path d="M-48 -72 Q-48 -102 -18 -100 Q8 -98 6 -78 Q-14 -92 -48 -72Z" fill="#8a5a30"/><path d="M-70 -10 Q-130 -34 -90 -50" stroke="#34508c" stroke-width="22" fill="none" stroke-linecap="round"/></g>'
    b += hum(1250, 810, 2.0, "woman", PALE, hair="#3a2a22", arms=[(-60, -96), (-44, -74)], flip=False)
    b += '<path d="M700 640 Q780 560 900 640" stroke="none" fill="none"/>'
    return svg(b, d)


def a15b_prayer_moon():
    d, b = sky("#14203e", "#243258")
    b += wall("#34406a", "#3e4a74", 660, "#4a3a34", "#2a2430") + window(1130, 90, 330, 440, "#1c2a54", "#d0c8b4", moon=True)
    b += '<path d="M1130 530 H1460 V470 Q1400 430 1340 470 Q1280 410 1230 470 Q1180 440 1130 480Z" fill="#0c1426"/><circle cx="1300" cy="210" r="4" fill="#fff"/><circle cx="1200" cy="160" r="3" fill="#fff"/>'
    b += icons(330, 210, 1.7) + glow(330, 260, 480, .35)
    # the bed
    b += '<rect x="640" y="520" width="300" height="30" fill="#5a3a2c"/><rect x="640" y="440" width="300" height="100" rx="12" fill="#7a9ac0"/><rect x="640" y="440" width="300" height="22" fill="#a8c0d8"/><rect x="660" y="400" width="110" height="50" rx="16" fill="#f1e6cc"/><rect x="630" y="400" width="14" height="150" fill="#5a3a2c"/><rect x="936" y="460" width="14" height="90" fill="#5a3a2c"/>'
    # boy at the icons (back view, quilted gown), Natalya Savishna sitting by the bed
    b += '<g transform="translate(340 800) scale(1.25)"><path d="M-40 0 L-44 -150 Q0 -170 44 -150 L40 0Z" fill="#c8a040"/><circle cx="0" cy="-180" r="26" fill="#8a5a30"/><path d="M-26 -176 Q0 -210 26 -176 Q10 -190 0 -188 Q-10 -190 -26 -176Z" fill="#7a4a26"/><rect x="-6" y="-166" width="12" height="6" fill="#e8c9a5"/><path d="M-40 -130 L-60 -170 M40 -130 L60 -170" stroke="#c8a040" stroke-width="14" stroke-linecap="round"/></g>'
    b += "".join(f'<rect x="{x}" y="0" width="1" height="1" fill="none"/>' for x in (0,))
    b += hum(740, 800, 1.9, "old", "#6a5a78", hat=("scarf", "#e8e0d0"), apron="#e8e0d0", arms=[(-30, -76), (20, -70)]) 
    b += '<rect x="560" y="800" width="360" height="100" fill="#3a2a22"/>'.replace('width="360" height="100"', 'width="0" height="0"')
    b += '<ellipse cx="1000" cy="860" rx="70" ry="16" fill="#00000030"/>' + '<g transform="translate(1000 820)"><rect x="-40" y="-60" width="80" height="60" rx="10" fill="#7a4a30"/><rect x="-6" y="-100" width="12" height="40" fill="#f1e6cc"/><path d="M0 -130 q-9 15 0 25 q9 -10 0 -25" fill="#ffd068"/></g>' + glow(1000, 700, 260, .3)
    return svg(b, d)


def a16a_drawing_lesson():
    d, b = sky("#c4d4e8", "#f0e8d4")
    b += wall("#c8b48a", "#d4c098", 660, "#8a6a48", "#6a4a34") + window(150, 80, 420, 440, "#aac4e0", "#f4ecd8")
    # Moscow roofs and domes
    b += '<path d="M150 520 V430 L230 400 L310 430 L330 360 L420 340 L440 430 L520 400 L570 440 V520Z" fill="#8a6a60"/><g transform="translate(360 470)"><rect x="-30" y="-60" width="60" height="60" fill="#e8dcc4"/><path d="M-40 -60 Q0 -150 40 -60Z" fill="#3a7a5a"/><circle cx="0" cy="-130" r="6" fill="#d8b040"/></g><g transform="translate(250 470)"><path d="M-22 0 V-70 Q0 -110 22 -70 V0Z" fill="#e8dcc4"/></g>'
    b += '<rect x="720" y="130" width="360" height="300" fill="#f0e8d0"/><rect x="720" y="130" width="360" height="300" fill="none" stroke="#3a2a20" stroke-width="8"/>'  # framed Turkish head drawing
    b += '<g transform="translate(900 300)"><circle cx="0" cy="-10" r="62" fill="#e8d4b0" stroke="#3a2a20" stroke-width="3"/><path d="M-70 -40 Q0 -150 70 -40 Q40 -62 0 -60 Q-40 -62 -70 -40Z" fill="#fff" stroke="#3a2a20" stroke-width="3"/><path d="M-60 -10 Q-80 20 -40 40 Q0 66 40 40 Q80 20 60 -10" fill="none" stroke="#3a2a20" stroke-width="3"/><path d="M-30 20 Q0 54 30 20" fill="#6a4a30"/></g>'
    # big table
    b += '<rect x="360" y="600" width="1000" height="34" fill="#7a4a30"/><rect x="390" y="634" width="30" height="266" fill="#5a3420"/><rect x="1300" y="634" width="30" height="266" fill="#5a3420"/>'
    b += paper(800, 600, 260, 14, 2) + paper(1090, 598, 200, 12, -4) + '<rect x="560" y="578" width="120" height="22" fill="#2a1d1a"/><rect x="590" y="560" width="14" height="20" fill="#c89a3a"/>'
    b += hum(620, 760, 2.1, "man", "#5a5a64", pants="#3a3a42", hair="#2a1d1a", arms=[(-40, -80), (90, -120)]).replace('transform="translate(620 760)', 'transform="translate(620 760)')  # teacher
    b += hum(1160, 760, 1.6, "boy", "#4a6a9a", hair="#8a5a30", flip=True, arms=[(-60, -190), (-90, -230)])  # Volodya on tiptoe pointing
    b += bust(1080, 650, 1.6, "#6a8a4a", "#7a4a26", arms=[(-50, -20), (46, 0)]) + '<path d="M1124 596 L1150 564" stroke="#f1e6cc" stroke-width="6"/>'
    return svg(b, d)


def a16b_poem_night():
    d, b = sky("#101a38", "#2c3a64")
    b += wall("#4a4258", "#554a66", 660, "#5a3a2c", "#2a2030") + window(1190, 80, 280, 400, "#20305a", "#d0c8b4")
    b += '<g transform="translate(1330 500)"><rect x="-80" y="-40" width="40" height="40" fill="#e8dcc4" opacity=".3"/></g>'
    b += '<path d="M1190 480 V400 L1250 380 L1290 330 L1300 300 L1330 300 L1330 380 L1400 400 L1470 380 V480Z" fill="#0e1428"/><circle cx="1312" cy="278" r="9" fill="#d8b040"/><path d="M1312 260 v-20" stroke="#d8b040" stroke-width="3"/>' + "".join(f'<circle cx="{x}" cy="{y}" r="2" fill="#fff"/>' for x, y in ((1260, 140), (1380, 200), (1320, 110), (1440, 150)))
    # small bed
    b += '<rect x="100" y="480" width="380" height="30" fill="#5a3a2c"/><rect x="100" y="400" width="380" height="90" rx="10" fill="#7a9ac0"/><rect x="120" y="360" width="120" height="50" rx="16" fill="#f1e6cc"/><rect x="90" y="360" width="14" height="150" fill="#5a3a2c"/>'
    # desk by candle
    b += table(640, 520, 1160, "#7a4a30") + candle(940, 640, 80) + glow(940, 520, 400, .4)
    b += paper(700, 640, 230, 12, -6) + paper(820, 630, 240, 12, 4) + paper(1060, 640, 220, 12, 2)
    r = R(8)
    b += "".join(f'<circle cx="{x}" cy="{y}" r="{rr}" fill="{PAPER}" stroke="#b9a98a" stroke-width="3"/>' for x, y, rr in ((560, 816, 26), (1210, 780, 22), (640, 850, 20), (1320, 840, 28), (460, 760, 18)))
    b += bust(760, 640, 1.9, "#4a6a9a", "#8a5a30", arms=[(48, -22), (96, -4)]) + '<path d="M880 624 L930 576" stroke="#f1e6cc" stroke-width="6"/>'
    return svg(b, d)


def a16c_hall_birthday():
    d, b = sky("#e8dcc0", "#f4ead4")
    b += wall("#d8c8a0", "#c8b88a", 640, "#a87a48", "#8a6a3a")
    b += "".join(f'<rect x="{x}" y="640" width="90" height="260" fill="#8a5a30" opacity=".35"/>' for x in range(0, 1600, 180))
    b += "".join(window(x, 70, 200, 400, "#bcd0e8", "#f4ecd8", curtain="#b8505a") for x in (250, 700, 1150))
    b += f'<path d="M800 0 V70" stroke="#c89a3a" stroke-width="5"/><path d="M730 100 Q800 132 870 100" stroke="#c89a3a" stroke-width="8" fill="none"/>' + "".join(candle(x, 100 + abs(x - 800) * .1, 20) for x in (738, 800, 862)) + glow(800, 120, 260, .2)
    # grandmother at the wall, hunched in prayer, with icons
    b += icons(110, 170, 1.4) + hum(190, 760, 1.9, "old", "#2a2a32", hat=("scarf", "#f4efe4"), arms=[(26, -110), (40, -122)])
    b += '<rect x="210" y="670" width="80" height="14" fill="#f1e6cc"/>'.replace('width="80" height="14"', 'width="0" height="0"')
    # priest with cross
    b += '<g transform="translate(440 770)"><path d="M-40 0 L-26 -170 Q0 -184 26 -170 L40 0Z" fill="#f4d890"/><path d="M-12 -170 V0 M12 -170 V0" stroke="#c89a3a" stroke-width="5"/><circle cx="0" cy="-196" r="22" fill="#e8c9a5"/><path d="M-22 -196 Q-22 -230 0 -230 Q22 -230 22 -196 Q0 -210 -22 -196Z" fill="#3a2a22"/><path d="M-20 -184 Q0 -140 20 -184 Q0 -166 -20 -184Z" fill="#3a2a22"/><path d="M-46 -140 L-70 -176" stroke="#f4d890" stroke-width="16" stroke-linecap="round"/><rect x="-76" y="-232" width="10" height="60" fill="#d8b040"/><rect x="-92" y="-216" width="42" height="9" fill="#d8b040"/></g>'
    # family lined up: papa, Karl with the box, Volodya with a drawing, the boy
    b += hum(660, 800, 1.9, "man", BROWN, hair="#3a2a22", arms=[(-30, -80), (30, -80)])
    b += hum(820, 810, 1.8, "man", BLUE, hair="#9a9a9a", arms=[(-32, -70), (-10, -92)]) + '<rect x="770" y="702" width="50" height="34" fill="#c89a3a"/>'.replace('x="770" y="702"', 'x="772" y="696"')
    b += hum(960, 820, 1.35, "boy", "#6a4430", hair="#8a5a30", arms=[(-26, -70), (-8, -92)]) + '<rect x="936" y="710" width="46" height="34" fill="#f0e8d0" stroke="#3a2a20" stroke-width="2"/>'.replace('x="936" y="710"', 'x="938" y="696"')
    b += hum(1090, 830, 1.35, "boy", "#6a4430", hair="#8a5a30", arms=[(-26, -60), (-10, -92)]) + '<rect x="1068" y="716" width="40" height="30" fill="#fff"/>'.replace('x="1068" y="716"', 'x="1070" y="702"').replace('width="40"', 'width="0"')
    # presents table
    b += '<rect x="1220" y="660" width="260" height="22" fill="#6a3f2e"/><rect x="1236" y="682" width="18" height="218" fill="#5a3420"/><rect x="1446" y="682" width="18" height="218" fill="#5a3420"/>' + '<rect x="1250" y="634" width="70" height="26" fill="#f4f4ec"/><rect x="1340" y="624" width="60" height="36" fill="#7a4a30"/><rect x="1410" y="640" width="46" height="20" fill="#c89a3a"/>'
    # two huge footmen in livery at the door
    b += '<rect x="1420" y="170" width="150" height="470" fill="#6a4a30"/><rect x="1432" y="182" width="126" height="458" fill="#3a2a22"/>'.replace('x="1420" y="170"', 'x="1300" y="170"')
    for x in (1380, 1500):
        b += hum(x, 640, 2.0, "man", "#2e5a4a", pants="#f1e6cc", hair="#4a3426", arms=[(-26, -70), (26, -70)]) + f'<rect x="{x-24}" y="498" width="48" height="10" fill="#c89a3a"/>'
    return svg(b, d)


FILES = {"09a_worm_on_the_leaf": a09a_worm, "10a_papa_cards": a10a_papa_cards, "11a_piano_dusk": a11a_piano_dusk, "11b_study_karl": a11b_study_karl,
         "12a_closet_grisha": a12a_closet, "12b_grisha_prays": a12b_grisha_prays, "13a_natashka": a13a_natashka, "13b_savishna_room": a13b_savishna_room,
         "14a_farewell_porch": a14a_farewell_porch, "14b_sit_before_leaving": a14b_sit_before_leaving, "14c_the_road": a14c_the_road,
         "15a_tea_table_dusk": a15a_tea_table_dusk, "15b_prayer_moon": a15b_prayer_moon,
         "16a_drawing_lesson": a16a_drawing_lesson, "16b_poem_night": a16b_poem_night, "16c_hall_birthday": a16c_hall_birthday}

if __name__ == "__main__":
    for n, f in FILES.items():
        open(os.path.join(OUT, n + ".svg"), "w").write(f())
    print(len(FILES), "pictures")
