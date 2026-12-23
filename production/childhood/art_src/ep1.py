#!/usr/bin/env python3
"""Tolstoy "Childhood", episode 1 (chapters 1-8): flat vector scenes. Run from the book folder: python3 art_src/ep1.py"""
import random, math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "poor-folk"))
import make_art as _pf
from make_art2 import candle, table, book, paper, DWOOD, WOOD
svg, sky, win = _pf.svg, _pf.sky, _pf.win
GOLD, PAPER, RED = _pf.GOLD, _pf.PAPER, _pf.RED
OUT = "art"; os.makedirs(OUT, exist_ok=True)
SKIN, INK, BLUE, CAP, PALE, BROWN, GREY = "#e8c4a0", "#2a1d1a", "#3f5f9a", "#c4432e", "#efe3d0", "#7a4a2c", "#8a8a90"


_gid = [0]


def glow(x, y, r=300, a=.2):
    _gid[0] += 1; i = f"gl{_gid[0]}"
    return (f'<defs><radialGradient id="{i}"><stop offset="0" stop-color="{GOLD}" stop-opacity="{min(a*2.2,.7):.2f}"/><stop offset="1" stop-color="{GOLD}" stop-opacity="0"/></radialGradient></defs>'
            f'<circle cx="{x}" cy="{y}" r="{r}" fill="url(#{i})"/>')


def R(s): return random.Random(s)


def fig(x, y, s=1.0, coat=BLUE, hair="#6a4a30", hat=None, dress=False, legs=True, pants="#3a3a46", rot=0, flip=1, back=False, arm=None):
    """flat figure, feet at (x,y), ~150 high. dress=True: skirt to the floor. legs=False: waist-up (hide the rest behind furniture).
    hat: 'cap' red cap, 'scarf' headscarf, 'top' hat; arm: 'up' raised right arm, 'out' pointing."""
    s *= 1.3
    g = f'<g transform="translate({x} {y}) rotate({rot}) scale({s*flip} {s})">'
    if dress: g += f'<path d="M-22 -70 L-40 0 L40 0 L22 -70 Z" fill="{coat}"/>'
    elif legs: g += f'<rect x="-16" y="-52" width="13" height="52" fill="{pants}"/><rect x="3" y="-52" width="13" height="52" fill="{pants}"/><rect x="-18" y="-6" width="16" height="6" fill="#1a1410"/><rect x="2" y="-6" width="16" height="6" fill="#1a1410"/>'
    if not dress and not legs: g += f'<rect x="-24" y="-80" width="48" height="80" fill="{coat}"/>'
    g += f'<path d="M-24 -62 L-20 -118 Q0 -128 20 -118 L24 -62 Z" fill="{coat}"/>'
    if not dress and legs: g += f'<path d="M-24 -62 L-30 -40 L30 -40 L24 -62 Z" fill="{coat}"/>'
    if arm == "up": g += f'<path d="M18 -112 L38 -150 L48 -144 L28 -104 Z" fill="{coat}"/><circle cx="43" cy="-150" r="7" fill="{SKIN}"/>'
    elif arm == "out": g += f'<path d="M20 -110 L56 -96 L54 -86 L16 -98 Z" fill="{coat}"/><circle cx="58" cy="-92" r="7" fill="{SKIN}"/>'
    else: g += f'<path d="M-22 -112 L-30 -64 L-20 -62 L-14 -104 Z M22 -112 L30 -64 L20 -62 L14 -104 Z" fill="{coat}" opacity=".85"/>'
    g += f'<circle cx="0" cy="-138" r="15" fill="{SKIN}"/>'
    g += f'<path d="M-16 -140 Q-14 -158 0 -158 Q16 -158 16 -140 Q8 -148 0 -146 Q-8 -148 -16 -140Z" fill="{hair}"/>' if not back else f'<circle cx="0" cy="-139" r="15.5" fill="{hair}"/>'
    if hat == "cap": g += f'<path d="M-15 -148 Q0 -172 15 -148 L16 -144 L-16 -144Z" fill="{CAP}"/>'
    if hat == "scarf": g += f'<path d="M-18 -136 Q-18 -162 0 -162 Q18 -162 18 -136 L12 -130 Q0 -148 -12 -130Z" fill="{PALE}"/><path d="M-14 -124 L0 -112 L14 -124 L8 -108 L-8 -108Z" fill="{PALE}"/>'
    if hat == "top": g += f'<rect x="-14" y="-170" width="28" height="22" fill="#2a2a30"/><rect x="-20" y="-150" width="40" height="5" fill="#2a2a30"/>'
    return g + '</g>'


def _w(**d): return lambda x, y, s=1.0, **k: fig(x, y, s, **{**d, **k})
boy = _w(coat="#7a9a5a", hair="#8a6a40", pants="#d8cdb4")
volodya = _w(coat="#4a6a8a", hair="#4a3524")
karl = _w(coat=BLUE, hair="#c9c4bc", hat="cap", pants="#4a4a56")
mama = _w(coat=PALE, hair="#3a2a20", dress=True)
papa = _w(coat=BROWN, hair="#3a2a20", pants="#5a4a3a")
girl = _w(coat="#d9a0a0", hair="#2a1a14", dress=True)
servant = _w(coat="#6a7a6a", hair="#9a9a9a", pants="#3a3a36")
_g = girl; girl = lambda x, y, s=.7, col=None, **k: _g(x, y, s, **({"coat": col} if col else {}), **k)
_b = boy; boy = lambda x, y, s=.78, **k: _b(x, y, s, **k)
_v = volodya; volodya = lambda x, y, s=.9, **k: _v(x, y, s, **k)


def walls(c="#e6d3a8", floor="#8a6444", fy=640, trim="#a07a50"):
    return (f'<rect width="1600" height="{fy}" fill="{c}"/><rect y="{fy-40}" width="1600" height="40" fill="{trim}" opacity=".5"/><rect y="{fy}" width="1600" height="{900-fy}" fill="{floor}"/>'
            + "".join(f'<rect y="{fy+i*60+10}" width="1600" height="4" fill="#00000018"/>' for i in range(5)))


def window(x, y, w, h, sky_c="#bcd8ee", sun=True, curtain="#c97f6a"):
    s = f'<rect x="{x-14}" y="{y-14}" width="{w+28}" height="{h+28}" fill="#f4ead0"/><rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{sky_c}"/>'
    s += f'<circle cx="{x+w*.7}" cy="{y+h*.3}" r="{w*.16}" fill="#fff6c8"/>' if sun else ""
    s += f'<rect x="{x+w/2-4}" y="{y}" width="8" height="{h}" fill="#f4ead0"/><rect x="{x}" y="{y+h*.5}" width="{w}" height="8" fill="#f4ead0"/>'
    s += f'<path d="M{x-14} {y-14} h{w*.28} q-{w*.06} {h*.5} -{w*.1} {h+28} h-{w*.18}Z M{x+w+14} {y-14} h-{w*.28} q{w*.06} {h*.5} {w*.1} {h+28} h{w*.18}Z" fill="{curtain}"/>'
    return s


def beam(x, y, w, h, drift=.5, a=.28):
    return f'<polygon points="{x},{y} {x+w},{y} {x+w+h*drift+w*.2},{y+h} {x+h*drift},{y+h}" fill="#fff3b0" opacity="{a}"/>'


def chair(x, y, s=1.0, col="#6a4a34"):
    return f'<g transform="translate({x} {y}) scale({s})"><rect x="-34" y="-60" width="68" height="14" fill="{col}"/><rect x="-34" y="-130" width="12" height="130" fill="{col}"/><rect x="22" y="-60" width="12" height="60" fill="{col}"/><rect x="-34" y="-130" width="68" height="10" fill="{col}"/></g>'


def armchair(x, y, s=1.0, col="#7a3a34"):
    return f'<g transform="translate({x} {y}) scale({s})"><rect x="-60" y="-190" width="120" height="150" rx="22" fill="{col}"/><rect x="-80" y="-100" width="30" height="70" rx="10" fill="{col}"/><rect x="50" y="-100" width="30" height="70" rx="10" fill="{col}"/><rect x="-60" y="-70" width="120" height="40" rx="8" fill="#9a4a42"/><rect x="-54" y="-30" width="12" height="30" fill="#3a2420"/><rect x="42" y="-30" width="12" height="30" fill="#3a2420"/></g>'


def tree(x, y, s=1.0, crown="#4f7a3a", trunk="#5a3a28", r=150):
    return f'<g transform="translate({x} {y}) scale({s})"><rect x="-16" y="-180" width="32" height="180" fill="{trunk}"/><circle cx="0" cy="-230" r="{r}" fill="{crown}"/><circle cx="-{r*.6}" cy="-170" r="{r*.65}" fill="{crown}"/><circle cx="{r*.6}" cy="-175" r="{r*.7}" fill="{crown}"/><circle cx="-{r*.3}" cy="-270" r="{r*.5}" fill="#6a9648" opacity=".7"/></g>'


def birch(x, y, h=420, lean=0, crown="#8ab05a"):
    s = f'<path d="M{x-9} {y} L{x-7+lean} {y-h} L{x+7+lean} {y-h} L{x+9} {y} Z" fill="#f1ede2"/>'
    s += "".join(f'<rect x="{x-8+lean*(k/6)}" y="{y-k*h/7}" width="{9+k%3*3}" height="5" fill="#2a2420"/>' for k in range(1, 7))
    s += f'<ellipse cx="{x+lean}" cy="{y-h-10}" rx="{h*.3}" ry="{h*.24}" fill="{crown}"/><ellipse cx="{x+lean-h*.12}" cy="{y-h+30}" rx="{h*.2}" ry="{h*.15}" fill="#a2c46a" opacity=".8"/>'
    return s


def horse(x, y, s=1.0, col="#7a4a2c", flip=1, mane="#2a1a14", rider=None, run=False):
    """horse, hooves at y, facing +x (flip=-1 faces left); rider=(coat,hat_or_None)"""
    g = f'<g transform="translate({x} {y}) scale({s*flip} {s})">'
    leg = (lambda a: f'<path d="M{a} -80 l{-26 if run else 0} 80" stroke="{col}" stroke-width="14"/>')
    g += "".join(leg(a) for a in (-70, -50, 60, 80)) + f'<ellipse cx="0" cy="-110" rx="100" ry="46" fill="{col}"/><path d="M80 -120 L132 -190 L162 -176 L146 -128 Z" fill="{col}"/><path d="M132 -190 L160 -178 L184 -150 L168 -142 L142 -160 Z" fill="{col}"/>'
    g += f'<path d="M96 -150 L128 -196 L134 -186 L110 -140Z" fill="{mane}"/><path d="M-100 -118 Q-136 -90 -122 -50" stroke="{mane}" stroke-width="12" fill="none"/>'
    if rider:
        g += f'<g transform="translate(-6 -140) scale(.7)">{fig(0, 0, 1, coat=rider[0], hat=rider[1], legs=False, hair="#4a3524")}</g>'
    return g + '</g>'


def dog(x, y, s=1.0, col="#a0643a", flip=1, pose="stand", ear="#4a2a1a"):
    g = f'<g transform="translate({x} {y}) scale({s*flip} {s})">'
    if pose == "run":
        g += f'<ellipse cx="0" cy="-34" rx="44" ry="17" fill="{col}"/><path d="M-40 -34 Q-80 -50 -84 -70" stroke="{col}" stroke-width="7" fill="none"/><path d="M-30 -30 L-70 -6 M30 -30 L70 -6 M-20 -26 L-50 0 M20 -26 L48 0" stroke="{col}" stroke-width="9"/><ellipse cx="54" cy="-46" rx="20" ry="13" fill="{col}"/><path d="M50 -52 q-4 20 -14 20" stroke="{ear}" stroke-width="9" fill="none"/>'
    elif pose == "lie":
        g += f'<ellipse cx="0" cy="-16" rx="40" ry="16" fill="{col}"/><ellipse cx="42" cy="-26" rx="17" ry="12" fill="{col}"/><path d="M40 -32 q-3 16 -11 16" stroke="{ear}" stroke-width="8" fill="none"/><path d="M-38 -14 q-18 4 -26 -4" stroke="{col}" stroke-width="7" fill="none"/>'
    else:
        g += f'<ellipse cx="0" cy="-42" rx="38" ry="16" fill="{col}"/><rect x="-32" y="-42" width="8" height="42" fill="{col}"/><rect x="-16" y="-42" width="8" height="42" fill="{col}"/><rect x="14" y="-42" width="8" height="42" fill="{col}"/><rect x="28" y="-42" width="8" height="42" fill="{col}"/><path d="M-36 -48 Q-64 -70 -60 -86" stroke="{col}" stroke-width="7" fill="none"/><ellipse cx="46" cy="-62" rx="18" ry="13" fill="{col}"/><path d="M42 -68 q-4 22 -12 22" stroke="{ear}" stroke-width="9" fill="none"/>'
    return g + '</g>'


def ground(y, c1="#6a9a4a", c2="#557f3a"):
    return f'<rect y="{y}" width="1600" height="{900-y}" fill="{c1}"/>' + "".join(f'<path d="M0 {y+i*70+20} Q400 {y+i*70-6} 800 {y+i*70+20} T1600 {y+i*70+14}" stroke="{c2}" stroke-width="14" fill="none" opacity=".5"/>' for i in range(1, 4))


def clouds(r, n=5, ymax=250, col="#fff", a=.9):
    return "".join(f'<g opacity="{a}" fill="{col}"><ellipse cx="{x}" cy="{y}" rx="{w}" ry="{w*.28}"/><ellipse cx="{x+w*.5}" cy="{y-w*.12}" rx="{w*.6}" ry="{w*.26}"/></g>' for x, y, w in ((r.randint(0, 1500), r.randint(40, ymax), r.randint(90, 190)) for _ in range(n)))


def shelf(x, y, w, rows=2, seed=1):
    r = R(seed); s = ""
    for i in range(rows):
        yy = y + i * 90; s += f'<rect x="{x}" y="{yy+80}" width="{w}" height="10" fill="{DWOOD}"/>'
        xx = x + 6
        while xx < x + w - 40:
            bw, bh = r.randint(16, 30), r.randint(46, 74); s += f'<rect x="{xx}" y="{yy+80-bh}" width="{bw}" height="{bh}" fill="{r.choice(["#6a3a32","#3a4a6a","#4a6a4a","#8a6a3a","#5a3a6a"])}"/>'; xx += bw + 2
    return s


# ------------------------------------------------------------------------------------------------------ chapter 1
def a01a():   # morning, the boy hides under the pillows, Karl Ivanych with a fly swatter
    d, b = sky("#f3e2b4", "#e8cf98"); b = walls("#f1dfb0", "#a07a50", 600)
    b += window(1000, 110, 340, 360) + beam(1010, 120, 320, 560, .5, .3)
    b += f'<rect x="120" y="470" width="520" height="40" fill="#6a4a34"/><rect x="130" y="440" width="500" height="50" fill="#f4eee0"/><path d="M140 440 Q300 400 620 450 L620 500 L140 500Z" fill="#9ab4d0"/><ellipse cx="200" cy="440" rx="50" ry="26" fill="#fff"/>'
    b += f'<rect x="470" y="500" width="14" height="150" fill="#6a4a34"/><rect x="130" y="500" width="14" height="150" fill="#6a4a34"/><circle cx="160" cy="428" r="26" fill="#6a4228"/>'  # Volodya's bed with a head
    b += f'<rect x="700" y="500" width="640" height="46" fill="#6a4a34"/><rect x="714" y="470" width="610" height="56" fill="#f4eee0"/><path d="M714 480 Q1000 430 1320 490 L1320 540 L714 540Z" fill="#c4d4a8"/><rect x="1300" y="500" width="14" height="160" fill="#6a4a34"/><rect x="714" y="546" width="14" height="110" fill="#6a4a34"/>'
    b += '<ellipse cx="780" cy="446" rx="62" ry="30" fill="#fff"/><ellipse cx="860" cy="436" rx="56" ry="26" fill="#f6f2ea"/><path d="M768 450 Q800 420 840 446" fill="#8a6a40"/><path d="M1150 478 q30 -12 60 4" stroke="#d9a0a0" stroke-width="10" fill="none"/><ellipse cx="1190" cy="470" rx="20" ry="9" fill="#e8c4a0"/>'
    b += karl(560, 660, 1.5, arm="up") + f'<line x1="640" y1="440" x2="700" y2="340" stroke="#8a6a40" stroke-width="7"/><rect x="684" y="316" width="34" height="26" fill="#a8946a" transform="rotate(25 700 330)"/>'
    b += '<circle cx="1010" cy="240" r="4" fill="#222"/><circle cx="1090" cy="300" r="4" fill="#222"/>' + f'<rect x="1420" y="520" width="120" height="130" fill="#6a4a34"/><rect x="1428" y="528" width="104" height="52" fill="#7a5a44"/>'
    return svg(b, d)


def a01b():   # washing up, sun on the floor, Nikolai with the towel
    d, b = sky("#f3e2b4", "#e8cf98"); b = walls("#ecdca8", "#9a7048", 610)
    b += window(140, 120, 360, 380, "#cfe4f4") + beam(150, 130, 340, 560, .7, .3)
    b += f'<rect x="760" y="440" width="260" height="14" fill="#6a4a34"/><rect x="772" y="454" width="12" height="190" fill="#6a4a34"/><rect x="996" y="454" width="12" height="190" fill="#6a4a34"/><ellipse cx="890" cy="430" rx="80" ry="20" fill="#e8f0f4"/><ellipse cx="890" cy="424" rx="64" ry="12" fill="#8ab4d4"/>'
    b += volodya(1120, 660, 1.5, flip=-1, arm="up") + servant(640, 660, 1.5, coat="#e8e0d0", hair="#b0a090") + f'<rect x="680" y="470" width="14" height="110" fill="#fff" opacity=".9"/><path d="M660 504 q30 12 52 -10 l8 80 q-30 14 -60 0z" fill="#fff"/>'
    b += f'<rect x="1280" y="520" width="280" height="40" fill="#6a4a34"/><rect x="1290" y="490" width="260" height="46" fill="#f4eee0"/><path d="M1290 500 Q1420 470 1550 500 L1550 536 L1290 536Z" fill="#c4d4a8"/><rect x="1290" y="560" width="14" height="100" fill="#6a4a34"/><rect x="1536" y="560" width="14" height="100" fill="#6a4a34"/>'
    b += boy(1420, 520, 1.5, back=False) + '<rect x="1360" y="486" width="50" height="14" fill="#fff"/>'
    b += f'<rect x="300" y="610" width="360" height="200" fill="#fff6c8" opacity=".25" transform="skewX(-30)"/>'
    return svg(b, d)


def a01c():   # the classroom: Karl with book between door and window, shelves, maps, table
    d, b = sky("#efe0b4", "#e3cc98"); b = walls("#e9d8a8", "#8a6444", 620)
    b += window(1090, 120, 300, 340) + beam(1100, 130, 280, 520, .6, .22) + f'<rect x="520" y="200" width="150" height="420" fill="#8a6a44"/><rect x="540" y="230" width="110" height="170" fill="#7a5a38"/><circle cx="650" cy="420" r="8" fill="{GOLD}"/>'
    b += shelf(60, 190, 330, 3, 4) + "".join(f'<rect x="{x}" y="{y}" width="190" height="130" fill="#d8caa0" stroke="#7a6a50" stroke-width="5"/><path d="M{x+10} {y+90} q50 -80 90 -30 t80 -20" stroke="#6a8a5a" stroke-width="8" fill="none"/>' for x, y in ((760, 130), (780, 290)))
    b += f'<rect x="1010" y="480" width="40" height="170" fill="#e8e0d0"/>'
    b += armchair(790, 650, 1.0, "#6a4a34") + karl(790, 640, 1.2, legs=False, arm=None) + f'<rect x="770" y="520" width="52" height="38" fill="#6a3a32" transform="rotate(-8 790 540)"/><rect x="755" y="500" width="22" height="9" fill="#2a2a30"/><rect x="800" y="500" width="22" height="9" fill="#2a2a30"/>'
    b += f'<rect x="300" y="640" width="1150" height="30" fill="#2a2420"/><rect x="330" y="670" width="22" height="180" fill="{DWOOD}"/><rect x="1380" y="670" width="22" height="180" fill="{DWOOD}"/>'
    b += paper(1050, 640, 120, 14, -3) + paper(1220, 640, 120, 14, 3) + book(520, 640, 130, 28) + f'<rect x="1300" y="590" width="20" height="50" fill="#2a2a30"/>'
    b += boy(1080, 640, 1.7, legs=False) + volodya(1260, 640, 1.8, legs=False)
    return svg(b, d)


def a01d():   # standing in the corner by the stove, Karl in dressing gown and red cap reads
    d, b = sky("#e9d3a0", "#dcc08a"); b = walls("#e2cfa0", "#80583c", 640)
    b += f'<rect x="60" y="120" width="330" height="520" fill="#f2efe6"/><g stroke="#cfc8b8" stroke-width="3">' + "".join(f'<line x1="60" y1="{y}" x2="390" y2="{y}"/>' for y in range(170, 640, 50)) + "".join(f'<line x1="{x}" y1="120" x2="{x}" y2="640"/>' for x in (125, 190, 255, 320)) + '</g>'
    b += f'<rect x="170" y="330" width="90" height="70" rx="6" fill="#3a3a40"/><circle cx="215" cy="365" r="18" fill="#6a6a70"/><rect x="40" y="100" width="370" height="30" fill="#d8d0bc"/>'
    b += boy(330, 640, 1.9, back=True) + '<path d="M330 396 L214 372" stroke="#7a9a5a" stroke-width="10"/>'
    b += window(560, 130, 260, 300, "#d6e4ee", False)
    b += armchair(1060, 650, 1.35, "#8a4a3a") + karl(1060, 610, 1.35, legs=False, coat="#8a8ab0")
    b += f'<rect x="1160" y="470" width="14" height="120" fill="#6a4a34"/><rect x="1110" y="440" width="110" height="64" rx="8" fill="#e8d8b0" stroke="#6a4a34" stroke-width="5"/><circle cx="1165" cy="470" r="14" fill="#d9a0a0"/><rect x="1140" y="540" width="62" height="14" fill="#6a4a34"/>'
    b += f'<rect x="1280" y="520" width="130" height="150" fill="{DWOOD}"/><circle cx="1345" cy="470" r="34" fill="#f4ead0" stroke="#6a4a34" stroke-width="6"/><line x1="1345" y1="470" x2="1345" y2="446" stroke="#2a1d1a" stroke-width="4"/>' + glow(1000, 500, 360, .18)
    return svg(b, d)


# ------------------------------------------------------------------------------------------------------ chapter 2
def a02a():   # the drawing room: Maman at the samovar, Lyubochka at the piano, Mary Ivanovna, Karl bowing
    d, b = sky("#f6e6bc", "#ecd4a0"); b = walls("#efdcb6", "#946a48", 620)
    b += window(1120, 110, 340, 380, "#c8e0f0") + beam(1130, 120, 320, 520, .6, .3) + f'<path d="M60 240 h260 v300 h-260z" fill="#cdbb8a" stroke="{DWOOD}" stroke-width="8"/><path d="M80 500 q60 -140 110 -60 t100 -120" stroke="#6a8a5a" stroke-width="10" fill="none"/>'
    b += f'<rect x="260" y="470" width="340" height="150" fill="#2a2420"/><rect x="240" y="450" width="380" height="24" fill="#3a3028"/><rect x="270" y="620" width="16" height="130" fill="#2a2420"/><rect x="570" y="620" width="16" height="130" fill="#2a2420"/>' + "".join(f'<rect x="{280+i*30}" y="476" width="22" height="28" fill="#f4eee0"/>' for i in range(10))
    b += girl(450, 740, 1.15, "#e8e0d0") + chair(450, 760, .9) + fig(700, 740, 1.15, coat="#6a96c4", hair="#d0c8b8", dress=True, hat="scarf") + f'<rect x="680" y="360" width="46" height="14" fill="#d9a0b0"/>'
    b += f'<rect x="860" y="560" width="300" height="24" fill="#6a4a34"/><rect x="900" y="584" width="20" height="150" fill="{DWOOD}"/><rect x="1100" y="584" width="20" height="150" fill="{DWOOD}"/>'
    b += f'<ellipse cx="960" cy="506" rx="46" ry="54" fill="#c49a3a"/><rect x="940" y="446" width="40" height="24" fill="#a07a2a"/><circle cx="1022" cy="540" r="26" fill="#fff"/><rect x="1008" y="520" width="44" height="30" rx="8" fill="#f4eee0" stroke="#c4a060" stroke-width="3"/><path d="M956 450 q-12 -40 6 -70" stroke="#e6e0d0" stroke-width="9" fill="none" opacity=".5"/>'
    b += mama(1030, 748, 1.5, legs=False) + karl(1330, 740, 1.3, rot=-10) + boy(1250, 740, 1.2) + volodya(1400, 770, 1.35)
    return svg(b, d)


# ------------------------------------------------------------------------------------------------------ chapter 3
def a03a():   # Papa's study: he talks to the steward Yakov by the barometer
    d, b = sky("#d8c8a0", "#c8b488"); b = walls("#d6c294", "#5a3a2c", 620, "#6a4a34")
    b += shelf(80, 150, 380, 3, 7) + window(1120, 120, 300, 340, "#b8d0c0", False, "#6a7a5a") + f'<rect x="700" y="130" width="70" height="260" rx="30" fill="#e8dcb8" stroke="{DWOOD}" stroke-width="7"/><rect x="728" y="170" width="14" height="150" fill="#c4432e"/><circle cx="735" cy="350" r="20" fill="#c4432e"/>'  # barometer
    b += f'<rect x="780" y="140" width="130" height="480" fill="#7a5a38"/><circle cx="890" cy="400" r="8" fill="{GOLD}"/>'
    b += f'<rect x="460" y="520" width="520" height="36" fill="#4a3226"/><rect x="480" y="556" width="26" height="200" fill="#2a1c16"/><rect x="930" y="556" width="26" height="200" fill="#2a1c16"/><rect x="500" y="556" width="400" height="140" fill="#3a2820"/>'
    b += papa(560, 590, 1.55, arm="out") + paper(660, 520, 110, 12, -4) + paper(790, 520, 90, 10, 6) + "".join(f'<rect x="{x}" y="{520-i*10}" width="60" height="9" fill="#cfc08a" stroke="#8a7a40" stroke-width="2"/>' for x, i in ((860, 1), (860, 2), (860, 3), (900, 1), (900, 2)))
    b += servant(1060, 660, 1.5, coat="#7a6a56", hair="#8a7a6a") + '<path d="M1030 540 q-34 40 -10 90 M1090 540 q34 40 10 90" stroke="#7a6a56" stroke-width="14" fill="none"/>' + boy(1230, 660, 1.4)
    b += glow(700, 440, 380, .12)
    return svg(b, d)


def a03b():   # evening in the study: the trunk is packed, Papa tells the boys they leave for Moscow tonight
    d, b = sky("#3a3a58", "#4a4260"); b = walls("#6a5648", "#3a2820", 640, "#4a3426")
    b += window(120, 120, 300, 360, "#4a5a8a", False, "#4a3a58") + f'<circle cx="300" cy="190" r="22" fill="#f4ead0" opacity=".85"/>'
    b += f'<rect x="1080" y="470" width="400" height="190" rx="10" fill="#8a5a34"/><rect x="1080" y="450" width="400" height="40" rx="10" fill="#6a4426"/><rect x="1068" y="540" width="424" height="14" fill="#2a1d1a"/><rect x="1262" y="500" width="40" height="40" fill="{GOLD}"/><rect x="1180" y="400" width="220" height="60" rx="8" fill="#5a6a4a"/>'
    b += f'<rect x="560" y="500" width="380" height="30" fill="#4a3226"/><rect x="580" y="530" width="24" height="180" fill="#2a1c16"/><rect x="900" y="530" width="24" height="180" fill="#2a1c16"/>' + candle(700, 500, 80) + glow(700, 420, 520, .3) + paper(800, 500, 110, 12, -3)
    b += armchair(440, 700, 1.4, "#5a3a34") + papa(440, 660, 1.45, legs=False) + boy(580, 700, 1.35) + volodya(330, 700, 1.4, flip=-1) + dog(960, 700, .9, "#b0804a", -1, "lie")
    return svg(b, d)


# ------------------------------------------------------------------------------------------------------ chapter 4
def a04a():   # Karl is out of temper: the boy kneeling, the book of dialogues
    d, b = sky("#cfc4b0", "#bfb09a"); b = walls("#cdbf9c", "#6a4a34", 620, "#7a5a40")
    b += window(1100, 120, 300, 340, "#b4bcc4", False, "#7a8a7a") + shelf(60, 180, 330, 2, 11)
    b += f'<rect x="420" y="540" width="780" height="28" fill="#2a2420"/><rect x="450" y="568" width="22" height="180" fill="{DWOOD}"/><rect x="1150" y="568" width="22" height="180" fill="{DWOOD}"/>' + book(560, 540, 120, 26, "#5a5a4a") + paper(860, 540, 120, 12, 2)
    b += volodya(1000, 560, 1.6, legs=False) + f'<path d="M600 410 q50 -50 100 0" stroke="{INK}" stroke-width="0" fill="none"/>'
    b += karl(480, 720, 2.1, arm="up", rot=4) + f'<rect x="570" y="440" width="64" height="48" fill="#6a3a32" transform="rotate(-18 600 460)"/>'
    b += boy(740, 760, 1.5, rot=-2) + '<rect x="700" y="740" width="90" height="20" fill="#d8cdb4"/>'
    b += '<path d="M1080 520 q16 -20 30 -4" stroke="#c4432e" stroke-width="5" fill="none" opacity="0"/>'
    return svg(b, d)


def a04b():   # Karl complains to Nikolai; the boy listens behind the door
    d, b = sky("#cdbd9e", "#bda98a"); b = walls("#cbb88e", "#6a4a34", 640, "#7a5a40")
    b += window(980, 140, 300, 300, "#bcd0dc", False, "#8a6a5a") + f'<rect x="980" y="440" width="300" height="190" fill="#6a4a34"/><rect x="990" y="450" width="280" height="12" fill="#2a1c16"/>'
    b += f'<rect x="200" y="140" width="190" height="500" fill="#6a4a30"/><path d="M390 140 L500 170 L500 640 L390 640Z" fill="#3a2a20"/><rect x="330" y="400" width="14" height="14" fill="{GOLD}"/>'  # open door
    b += glow(420, 420, 300, .2) + boy(480, 650, 1.7, back=False, rot=-4)
    b += servant(1130, 660, 1.5, coat="#6a7a8a", legs=False) + f'<rect x="1060" y="560" width="190" height="14" fill="#2a1c16"/><path d="M1180 570 l50 20 l10 -26Z" fill="#3a2a20"/>'
    b += karl(780, 660, 1.75, arm="up") + f'<rect x="700" y="660" width="500" height="6" fill="#00000010"/>'
    return svg(b, d)


# ------------------------------------------------------------------------------------------------------ chapter 5
def a05a():   # the Holy Fool enters, stooping in the doorway, and grabs Volodya by the head
    d, b = sky("#e4d4a8", "#d6c08a"); b = walls("#e2d0a4", "#8a6444", 620)
    b += f'<rect x="560" y="80" width="300" height="560" fill="#3a2a20"/><rect x="580" y="100" width="260" height="540" fill="#f0d89a" opacity=".5"/><rect x="540" y="60" width="340" height="30" fill="#6a4a34"/>'
    b += window(1100, 120, 300, 330, "#c8e0f0") + beam(1110, 130, 280, 500, .5, .22)
    b += fig(710, 700, 2.05, coat="#5a4a40", hair="#cfcfd2", pants="#6a5a50", rot=-9, arm="up") + '<path d="M688 480 l-34 -30 M744 470 l46 -26" stroke="#4a3a30" stroke-width="12"/><rect x="822" y="380" width="12" height="320" fill="#6a4a2a" transform="rotate(4 828 540)"/>'
    b += volodya(960, 700, 1.45, rot=5) + boy(1180, 700, 1.4, flip=-1) + girl(1360, 700, 1.25) + karl(380, 700, 1.4)
    return svg(b, d)


def a05b():   # down the stairs: Grisha with his staff above, the children, Foka at the bottom
    d, b = sky("#e0cc9c", "#d0b88a"); b = walls("#dcc89a", "#7a5438", 700)
    stairs = "".join(f'<rect x="{300+i*90}" y="{240+i*60}" width="{90}" height="{660-240-i*60}" fill="#a07a50"/><rect x="{300+i*90}" y="{240+i*60}" width="90" height="12" fill="#c49a68"/>' for i in range(10))
    b += stairs + f'<path d="M290 190 L1200 730" stroke="#4a3226" stroke-width="12"/>' + "".join(f'<rect x="{300+i*180}" y="{196+i*120}" width="10" height="70" fill="#4a3226"/>' for i in range(5))
    b += window(100, 160, 160, 260, "#cfe4f4") + window(1300, 120, 200, 300, "#c8e0f0")
    b += fig(420, 252, 1.1, coat="#5a4a40", hair="#cfcfd2", pants="#6a5a50", arm="out") + '<rect x="488" y="110" width="10" height="170" fill="#6a4a2a"/>'
    b += volodya(690, 420, 1.0) + boy(790, 480, .95) + girl(870, 540, .9) + servant(1290, 900, 1.3, coat="#7a8a9a")
    return svg(b, d)


def a05c():   # dinner: long table, Papa at the head, Grisha alone at his small table
    d, b = sky("#ecdcb0", "#dcc696"); b = walls("#ecdcb0", "#8a6444", 560)
    b += window(100, 100, 280, 340, "#cfe4f4") + window(1220, 100, 280, 340, "#cfe4f4") + beam(110, 110, 260, 520, .7, .22) + '<rect x="620" y="150" width="360" height="200" fill="#d8c08a" stroke="#6a4a34" stroke-width="10"/><path d="M660 300 q80 -120 140 -40 t140 -50" stroke="#5a8a4a" stroke-width="10" fill="none"/>'
    b += f'<rect x="300" y="540" width="1000" height="30" fill="#fffaf0"/><path d="M300 570 h1000 v90 h-1000z" fill="#f4eee0"/>' + "".join(f'<ellipse cx="{x}" cy="540" rx="34" ry="8" fill="#fff" stroke="#bcb090" stroke-width="3"/>' for x in range(380, 1300, 120))
    b += "".join(f'<rect x="{x}" y="508" width="14" height="32" fill="#8ab4d4"/>' for x in (540, 800, 1040)) + f'<ellipse cx="800" cy="530" rx="60" ry="14" fill="#c49a3a"/>'
    b += papa(800, 560, 1.4, legs=False) + mama(1080, 560, 1.3, legs=False) + karl(480, 560, 1.3, legs=False) + girl(640, 560, 1.0, "#d9a0a0", legs=False) + volodya(960, 560, 1.2, legs=False)
    b += f'<rect x="1340" y="590" width="170" height="14" fill="#6a4a34"/><rect x="1350" y="604" width="12" height="100" fill="#6a4a34"/><rect x="1488" y="604" width="12" height="100" fill="#6a4a34"/>' + fig(1420, 650, 1.55, coat="#5a4a40", hair="#cfcfd2", legs=False, flip=-1)
    b += f'<ellipse cx="1420" cy="590" rx="30" ry="8" fill="#fff"/>' + servant(180, 690, 1.5, coat="#d8d8d8", hair="#6a6a6a")
    return svg(b, d)


# ------------------------------------------------------------------------------------------------------ chapter 6
def a06a():   # the porch: the long carriage and the horses are brought up, dogs wait, clouds in the summer sky
    r = R(6); d, b = sky("#8ec4ea", "#d8ecf4"); b += clouds(r, 7, 300) + ground(640, "#8aa85a", "#6a8a40")
    b += f'<rect x="0" y="240" width="560" height="480" fill="#e8d4a0"/><rect x="0" y="210" width="580" height="40" fill="#8a4a34"/><path d="M0 120 L620 220 L0 220Z" fill="#7a3a2c"/>' + "".join(win(x, 290, 90, 150, True) for x in (50, 330)) + f'<rect x="170" y="520" width="190" height="200" fill="#6a4a30"/><rect x="120" y="640" width="300" height="80" fill="#c4b898"/><rect x="100" y="700" width="340" height="40" fill="#b0a484"/>'
    b += servant(270, 640, 1.2, coat="#8a8a9a", hair="#c0c0c0")
    # the long carriage (linejka): a bench on four wheels
    b += f'<rect x="640" y="590" width="520" height="40" fill="#8a5a34"/><rect x="660" y="540" width="480" height="50" fill="#a87a4a"/><rect x="660" y="560" width="480" height="12" fill="#6a4a2a"/>'
    b += "".join(f'<circle cx="{x}" cy="665" r="42" fill="none" stroke="#3a2a20" stroke-width="12"/><circle cx="{x}" cy="665" r="6" fill="#3a2a20"/>' for x in (710, 1090)) + "".join(f'<circle cx="{x}" cy="655" r="42" fill="none" stroke="#3a2a20" stroke-width="0"/>' for x in (0,))
    b += mama(800, 560, 1.1, legs=False) + girl(940, 560, .8, legs=False) + fig(1060, 560, 1.0, coat="#6a96c4", hair="#d0c8b8", legs=False, hat="scarf") + '<path d="M740 400 q60 -50 120 0Z" fill="#d97a8a"/><path d="M1000 410 q60 -50 120 0Z" fill="#d9c8a0"/>'
    b += horse(1360, 640, 1.0, "#6a3a22", -1) + horse(1500, 700, .8, "#d8d0c0", -1, mane="#8a8a90") + f'<path d="M1160 600 L1240 600" stroke="#2a1d1a" stroke-width="6"/>'
    b += dog(560, 770, 1.1, "#b8763a", 1) + dog(480, 790, 1.0, "#e8e0d0", 1, "lie", "#8a6a3a") + dog(1160, 800, 1.1, "#4a3a30", -1) + dog(620, 840, .8, "#a0643a", 1, "stand")
    b += f'<circle cx="640" cy="820" r="10" fill="#c4432e"/>' + volodya(900, 800, 1.2) + boy(1010, 830, 1.1)
    return svg(b, d)


# ------------------------------------------------------------------------------------------------------ chapter 7
def a07a():   # the hunt leaves: Turka on the blue horse, the pack of hounds, the golden field
    r = R(7); d, b = sky("#9ccae8", "#f4ecc8"); b += clouds(r, 5, 220, "#fff", .8)
    b += ground(430, "#e2bb4a", "#c49a30") + f'<path d="M0 430 Q300 380 600 420 T1200 410 T1600 420 L1600 440 L0 440Z" fill="#3f6a3a"/>' + "".join(tree(x, 440, .5, "#3f6a3a") for x in (160, 420, 1260, 1480))
    b += "".join(f'<path d="M{x} {y} l-4 -50 M{x+8} {y} l2 -54" stroke="#c49a30" stroke-width="5"/>' for x in range(20, 1600, 70) for y in (560, 600, 680) if (x + y) % 3 == 0)
    b += "".join(dog(x, y, .9, c, 1, "run") for x, y, c in ((880, 760, "#e8e0d0"), (820, 800, "#a0643a"), (940, 790, "#4a3a30"), (760, 750, "#c4a070"), (980, 840, "#a0643a"), (700, 830, "#e8e0d0")))
    b += horse(1180, 800, 1.45, "#6a8ab0", 1, mane="#2a2a40", rider=("#5a7a5a", "top"), run=True) + f'<path d="M1264 632 q34 -30 16 -62" stroke="{GOLD}" stroke-width="10" fill="none"/>'
    b += horse(420, 650, 1.0, "#7a4a2c", 1, rider=(BROWN, "top")) + horse(300, 680, .9, "#3a2a24", 1, rider=("#6a4a5a", None)) + horse(540, 620, .8, "#a07a50", 1, rider=("#4a6a8a", None))
    return svg(b, d)


def a07b():   # the boy under the great oak with the borzoi Giran; ants at the roots
    d, b = sky("#a8d0e8", "#e8f0d0"); b += ground(520, "#6f9a4a", "#527a3a")
    b += "".join(birch(x, 560, h, l) for x, h, l in ((120, 380, 10), (240, 320, -8), (1420, 420, 8), (1540, 360, -6)))
    b += f'<path d="M640 800 Q660 560 690 380 L760 380 Q790 560 820 800Z" fill="#4a3226"/><path d="M640 800 q-50 14 -120 40 M820 800 q60 20 130 30" stroke="#4a3226" stroke-width="30" fill="none"/>'
    b += f'<ellipse cx="730" cy="250" rx="360" ry="190" fill="#3f6a2a"/><ellipse cx="520" cy="320" rx="200" ry="120" fill="#4f7a34"/><ellipse cx="960" cy="320" rx="220" ry="120" fill="#4f7a34"/><ellipse cx="760" cy="190" rx="190" ry="90" fill="#5f8a3e" opacity=".8"/>'
    b += "".join(f'<ellipse cx="{x}" cy="{y}" rx="16" ry="7" fill="#a08040" transform="rotate({a} {x} {y})"/>' for x, y, a in ((560, 840, 20), (880, 860, -10), (1000, 820, 30), (460, 810, -25)))
    b += boy(960, 800, 1.9) + '<path d="M1010 720 q-60 20 -120 50" stroke="#2a1d1a" stroke-width="4" fill="none"/>' + dog(1180, 810, 1.6, "#e8e0d0", -1, "stand", "#8a6a3a")
    b += "".join(f'<circle cx="{x}" cy="{y}" r="3.2" fill="#2a1d1a"/>' for x, y in ((600, 868), (612, 866), (626, 872), (640, 866), (668, 870), (690, 874), (710, 868)))
    b += beam(900, 0, 120, 700, -.3, .1)
    return svg(b, d)


def a07c():   # the hare at the edge of the wood; Giran tears loose; Turka rides out
    d, b = sky("#f4d89a", "#fbeccc"); b += f'<circle cx="1280" cy="200" r="90" fill="#fff4cc" opacity=".8"/>' + ground(560, "#7a9a4a", "#5a7a38")
    b += f'<rect y="260" width="1600" height="320" fill="#355a30"/>' + "".join(tree(x, 580, s, c, ) for x, s, c in ((140, .9, "#2f5030"), (400, 1.0, "#3a6034"), (1180, 1.0, "#2f5030"), (1480, .9, "#3a6034")))
    b += "".join(birch(x, 600, 360, 0) for x in (620, 920))
    b += horse(1380, 700, 1.0, "#6a8ab0", -1, mane="#2a2a40", rider=("#5a7a5a", "top")) + "".join(dog(x, y, .8, c, -1, "run") for x, y, c in ((1560, 760, "#e8e0d0"), (1480, 800, "#a0643a"), (1590, 840, "#4a3a30")))
    # hare: a flat fleeing shape on the open ground left of the oak
    b += f'<g transform="translate(540 700)"><ellipse cx="0" cy="-20" rx="44" ry="22" fill="#9a8a78"/><ellipse cx="40" cy="-34" rx="16" ry="12" fill="#9a8a78"/><path d="M44 -44 L58 -88 L66 -44Z M34 -44 L40 -86 L50 -44Z" fill="#8a7a68"/><circle cx="-46" cy="-24" r="9" fill="#f4eee0"/><path d="M-20 -6 L-70 6 M16 -6 L50 6" stroke="#8a7a68" stroke-width="9"/></g>'
    b += f'<path d="M470 718 q-40 4 -70 -4 M430 740 q-30 0 -50 -6" stroke="#5a7a38" stroke-width="5" fill="none"/>'
    b += dog(860, 800, 1.7, "#e8e0d0", -1, "run", "#8a6a3a") + boy(1040, 790, 1.8, rot=-18, arm="up", flip=-1) + '<path d="M1000 640 q-60 90 -130 130" stroke="#2a1d1a" stroke-width="4" fill="none"/>'
    return svg(b, d)


# ------------------------------------------------------------------------------------------------------ chapter 8
def a08a():   # picnic on a carpet under young birches, dappled sun; children make a Robinson game
    d, b = sky("#cde4d0", "#e8f0d4"); b += ground(380, "#78a850", "#5c8a3c")
    b += "".join(birch(x, 540 + (x % 3) * 20, 430, l, "#7aa850") for x, l in ((80, 10), (330, -12), (880, 8), (1180, -10), (1500, 12)))
    b += f'<path d="M290 700 L1190 700 L1300 840 L180 840Z" fill="#a8483a"/><path d="M330 710 L1150 710 L1230 830 L240 830Z" fill="none" stroke="#e8c870" stroke-width="8" stroke-dasharray="26 14"/>'
    b += "".join(f'<circle cx="{r.randint(300,1250)}" cy="{r.randint(700,860)}" r="{r.randint(14,26)}" fill="#fff3b0" opacity=".4"/>' for r in [R(8)] for _ in range(16))
    b += mama(560, 800, 1.3, legs=False) + papa(850, 810, 1.35, legs=False, hair="#3a2a20") + girl(430, 815, 1.0, legs=False) + fig(1000, 810, 1.1, coat="#6a96c4", legs=False, hat="scarf", hair="#d0c8b8") + karl(700, 830, 1.2, legs=False)
    b += servant(1330, 800, 1.4, coat="#8a8a8a", hair="#ccc") + f'<ellipse cx="1310" cy="810" rx="110" ry="18" fill="#c49a3a" opacity="0"/>' + "".join(f'<ellipse cx="{x}" cy="800" rx="22" ry="12" fill="#fff" stroke="#bcb090" stroke-width="3"/>' for x in (1260, 1300, 1340)) + '<circle cx="1230" cy="780" r="12" fill="#b04a6a"/><circle cx="1250" cy="790" r="12" fill="#e8a04a"/>'
    b += boy(1150, 760, 1.2, arm="up") + '<rect x="1196" y="560" width="8" height="190" fill="#8a6a40" transform="rotate(20 1200 650)"/>' + volodya(1440, 840, 1.3, flip=-1, legs=False) + dog(1500, 800, .9, "#e8e0d0", -1, "lie")
    return svg(b, d)


FILES = {"01a_wake_up": a01a, "01b_washing": a01b, "01c_classroom": a01c, "01d_stove_corner": a01d, "02a_drawing_room": a02a,
         "03a_papa_study": a03a, "03b_trunk_evening": a03b, "04a_karl_cross": a04a, "04b_door_listening": a04b,
         "05a_holy_fool": a05a, "05b_stairs": a05b, "05c_dinner": a05c, "06a_porch": a06a,
         "07a_hunt_field": a07a, "07b_oak_ants": a07b, "07c_hare": a07c, "08a_picnic": a08a}
if __name__ == "__main__":
    for n, fn in FILES.items():
        open(f"{OUT}/{n}.svg", "w", encoding="utf-8").write(fn()); print("wrote", n)
