"""Shared helpers and characters, taken from childhood/art_src/ep1.py so the trilogy looks alike."""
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


