"""Shared drawing helpers for The Islanders: flat figures and rooms in the same style as the other books (same palette helpers from poor-folk)."""
import random, math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "poor-folk"))
import make_art as _pf
from make_art2 import candle, glow, paper, table, book, DWOOD, WOOD
svg, sky, stars, win, lamp, person, building = _pf.svg, _pf.sky, _pf.stars, _pf.win, _pf.lamp, _pf.person, _pf.building
PAPER, GOLD, RED = _pf.PAPER, _pf.GOLD, _pf.RED
INK, SKIN, BRICK, DBRICK = "#17141c", "#e0bd9c", "#a85a45", "#7a3f34"
PLUM, GREY, PINK, BLUE, GREEN, WHITE = "#4a2c4a", "#8e92a0", "#e8a0a8", "#6f8fb8", "#6a8a5a", "#f4f0e4"
KILT = ("#c0392b", "#2f6f4f", "#e8c14a")


def R(s): return random.Random(s)


def g(x, y, s, inner): return f'<g transform="translate({x} {y}) scale({s})">{inner}</g>'


def vicar(x, y, s=1.0, hat=False, brows=True, flip=1):
    """Vicar Dooley: tall, thin, black, white collar, gold teeth, eyebrows in a triangle"""
    b = f'<rect x="-16" y="-70" width="12" height="70" fill="{INK}"/><rect x="4" y="-70" width="12" height="70" fill="{INK}"/>'
    b += f'<path d="M-24 -66 L-20 -190 Q0 -202 20 -190 L24 -66 Z" fill="{INK}"/><path d="M-12 -190 L0 -166 L12 -190 Z" fill="{WHITE}"/>'
    b += f'<ellipse cx="0" cy="-222" rx="19" ry="27" fill="{SKIN}"/><path d="M-19 -232 Q-16 -250 0 -250 Q16 -250 19 -232 Q10 -240 0 -238 Q-10 -240 -19 -232Z" fill="#8a8a92"/>'
    if brows: b += f'<path d="M-15 -234 L-4 -243 L-4 -233 Z M15 -234 L4 -243 L4 -233 Z" fill="#6a6a72"/>'
    b += f'<circle cx="-7" cy="-228" r="2.4" fill="{INK}"/><circle cx="7" cy="-228" r="2.4" fill="{INK}"/><rect x="-9" y="-212" width="18" height="6" rx="2" fill="{GOLD}"/>'
    if hat: b += f'<ellipse cx="0" cy="-252" rx="36" ry="9" fill="{INK}"/><rect x="-17" y="-262" width="34" height="12" fill="{INK}"/>'
    return g(x, y, s * flip if flip != 1 else s, b) if flip == 1 else f'<g transform="translate({x} {y}) scale({-s} {s})">{b}</g>'


def mrs(x, y, s=1.0, pince=True, col=PLUM, flip=1):
    b = f'<path d="M-22 -150 Q0 -162 22 -150 L48 0 L-48 0 Z" fill="{col}"/><rect x="-5" y="-158" width="10" height="12" fill="{SKIN}"/>'
    b += f'<circle cx="0" cy="-178" r="22" fill="{SKIN}"/><path d="M-22 -180 Q-22 -206 0 -206 Q22 -206 22 -180 Q10 -194 0 -192 Q-10 -194 -22 -180Z" fill="#7a5238"/><circle cx="0" cy="-208" r="10" fill="#7a5238"/>'
    b += f'<circle cx="-8" cy="-178" r="2.2" fill="{INK}"/><circle cx="8" cy="-178" r="2.2" fill="{INK}"/><path d="M-6 -164 Q0 -160 6 -164" stroke="#9a4a44" stroke-width="2.4" fill="none"/>'
    if pince: b += f'<circle cx="-8" cy="-178" r="8" fill="#dff1ff" opacity=".7" stroke="#dff1ff" stroke-width="1.5"/><circle cx="8" cy="-178" r="8" fill="#dff1ff" opacity=".7" stroke="#dff1ff" stroke-width="1.5"/><path d="M-1 -178 H1" stroke="#dff1ff" stroke-width="2"/>'
    return f'<g transform="translate({x} {y}) scale({s*flip} {s})">{b}</g>'


def campbell(x, y, s=1.0, jacket="#5a4a3e", flip=1, bare=False):
    """Campbell: huge, square: square head, square chin, square boots"""
    b = f'<rect x="-34" y="-30" width="30" height="30" fill="{INK}"/><rect x="4" y="-30" width="30" height="30" fill="{INK}"/><rect x="-32" y="-100" width="26" height="72" fill="#3a3430"/><rect x="6" y="-100" width="26" height="72" fill="#3a3430"/>'
    b += (f'<rect x="-44" y="-200" width="88" height="106" rx="8" fill="{SKIN}"/>' if bare else f'<rect x="-44" y="-200" width="88" height="106" rx="8" fill="{jacket}"/><path d="M-14 -200 L0 -150 L14 -200 Z" fill="{WHITE}"/>')
    b += f'<rect x="-58" y="-196" width="20" height="96" fill="{jacket if not bare else SKIN}"/><rect x="38" y="-196" width="20" height="96" fill="{jacket if not bare else SKIN}"/>'
    b += f'<rect x="-22" y="-286" width="44" height="58" fill="{SKIN}"/><rect x="-26" y="-250" width="52" height="30" fill="{SKIN}"/><path d="M-24 -286 Q0 -312 24 -286 L24 -270 Q0 -282 -24 -270Z" fill="#e8d28a"/>'
    b += f'<circle cx="-8" cy="-262" r="2.6" fill="{INK}"/><circle cx="8" cy="-262" r="2.6" fill="{INK}"/><path d="M-8 -238 H8" stroke="#8a5a44" stroke-width="3"/><path d="M-8 -268 q4 -4 8 0 M0 -268 q4 -4 8 0" stroke="#8a6a44" stroke-width="2" fill="none"/>'
    return f'<g transform="translate({x} {y}) scale({s*flip} {s})">{b}</g>'


def okelly(x, y, s=1.0, flip=1):
    """O'Kelly: short, stout, a red mop, four arms always in motion"""
    b = f'<rect x="-24" y="-44" width="18" height="44" fill="#3a2f2a"/><rect x="6" y="-44" width="18" height="44" fill="#3a2f2a"/><ellipse cx="0" cy="-92" rx="44" ry="56" fill="#6a5a4e"/>'
    b += f'<path d="M-30 -110 L0 -60 L30 -110 L24 -50 L-24 -50 Z" fill="#c9b27a" opacity=".85"/>'
    b += f'<path d="M-40 -110 L-86 -150 L-74 -158 L-34 -126Z M40 -110 L88 -78 L80 -68 L36 -92Z M-40 -90 L-90 -64 L-84 -52 L-36 -76Z M40 -120 L84 -170 L94 -160 L44 -106Z" fill="#6a5a4e"/><circle cx="-80" cy="-156" r="8" fill="{SKIN}"/><circle cx="86" cy="-74" r="8" fill="{SKIN}"/><circle cx="-88" cy="-58" r="8" fill="{SKIN}"/><circle cx="90" cy="-166" r="8" fill="{SKIN}"/>'
    b += f'<circle cx="0" cy="-168" r="30" fill="{SKIN}"/>' + "".join(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#d0502a"/>' for cx, cy, r in ((-24, -184, 14), (-10, -198, 15), (8, -200, 15), (24, -190, 14), (30, -170, 9), (-30, -168, 9), (0, -190, 14)))
    b += f'<circle cx="-10" cy="-170" r="2.6" fill="{INK}"/><circle cx="10" cy="-170" r="2.6" fill="{INK}"/><path d="M-14 -154 Q0 -142 14 -154" stroke="#7a3a30" stroke-width="3.4" fill="none"/>'
    return f'<g transform="translate({x} {y}) scale({s*flip} {s})">{b}</g>'


def didi(x, y, s=1.0, pj=True, flip=1, coat=None):
    b = f'<rect x="-12" y="-80" width="10" height="80" fill="{INK}"/><rect x="2" y="-80" width="10" height="80" fill="{INK}"/><path d="M-20 -150 Q0 -158 20 -150 L18 -70 L-18 -70 Z" fill="{coat or INK}"/>'
    if pj and not coat: b += f'<path d="M-12 -146 L12 -112 M12 -146 L-12 -112 M-12 -132 L12 -128 M-12 -122 L12 -142" stroke="{PINK}" stroke-width="2.5"/>'
    b += f'<circle cx="0" cy="-172" r="18" fill="{SKIN}"/><path d="M-20 -172 Q-24 -196 0 -196 Q24 -196 20 -172 Q18 -184 8 -180 Q-4 -190 -12 -178 Q-18 -184 -20 -172Z" fill="#241a1e"/><circle cx="-14" cy="-168" r="6" fill="#241a1e"/><circle cx="14" cy="-168" r="6" fill="#241a1e"/>'
    b += f'<circle cx="-6" cy="-172" r="2" fill="{INK}"/><circle cx="6" cy="-172" r="2" fill="{INK}"/><path d="M-5 -162 Q0 -158 5 -162" stroke="#b83a4a" stroke-width="2.6" fill="none"/>'
    return f'<g transform="translate({x} {y}) scale({s*flip} {s})">{b}</g>'


def lady(x, y, s=1.0, flip=1):
    """Lady Campbell: a grey silk dress, a long stretched neck, pale worm-like lips"""
    b = f'<path d="M-24 -170 Q0 -182 24 -170 L50 0 L-50 0 Z" fill="{GREY}"/><path d="M-22 -168 Q0 -150 22 -168" fill="{SKIN}" opacity=".9"/><rect x="-6" y="-206" width="12" height="40" fill="#cbb08c"/>'
    b += f'<ellipse cx="0" cy="-226" rx="20" ry="26" fill="#d6bc9a"/><path d="M-22 -230 Q-24 -262 0 -262 Q24 -262 22 -230 Q10 -246 0 -244 Q-10 -246 -22 -230Z" fill="#c9bb88"/>'
    b += f'<circle cx="-7" cy="-230" r="2.2" fill="{INK}"/><circle cx="7" cy="-230" r="2.2" fill="{INK}"/><path d="M-14 -214 Q-6 -222 0 -214 Q6 -206 14 -214" stroke="#e0788a" stroke-width="5" fill="none" stroke-linecap="round"/><path d="M-12 -210 q5 8 10 2" stroke="#e0788a" stroke-width="3" fill="none"/>'
    return f'<g transform="translate({x} {y}) scale({s*flip} {s})">{b}</g>'


def mac(x, y, s=1.0, flip=1):
    """Macintosh: a football head, a kilt, bare knees"""
    b = f'<rect x="-14" y="-52" width="10" height="52" fill="{SKIN}"/><rect x="4" y="-52" width="10" height="52" fill="{SKIN}"/><rect x="-18" y="-4" width="16" height="8" fill="{INK}"/><rect x="2" y="-4" width="16" height="8" fill="{INK}"/>'
    b += f'<path d="M-30 -96 L30 -96 L36 -50 L-36 -50 Z" fill="{KILT[0]}"/>' + "".join(f'<rect x="{-33+i*13}" y="-96" width="5" height="46" fill="{KILT[1]}" opacity=".7"/>' for i in range(5)) + f'<rect x="-36" y="-76" width="72" height="5" fill="{KILT[2]}"/>'
    b += f'<path d="M-26 -96 Q-26 -146 0 -148 Q26 -146 26 -96Z" fill="#2a2a38"/><circle cx="0" cy="-182" r="33" fill="#e9dcc8"/><path d="M0 -196 l12 9 l-5 14 h-14 l-5 -14z" fill="#2a2a38"/><path d="M-30 -178 l12 -2 M30 -178 l-12 -2 M-14 -156 l6 8 M14 -156 l-6 8" stroke="#2a2a38" stroke-width="4"/>'
    b += f'<circle cx="-9" cy="-184" r="2.6" fill="{INK}"/><circle cx="9" cy="-184" r="2.6" fill="{INK}"/><path d="M-8 -170 Q0 -164 8 -170" stroke="#7a3a30" stroke-width="3" fill="none"/>'
    return f'<g transform="translate({x} {y}) scale({s*flip} {s})">{b}</g>'


def pug(x, y, s=1.0, flip=1):
    """Johnny, the porcelain pug: white, shiny, with an eternal knowing smile"""
    b = f'<path d="M-46 0 Q-52 -50 -26 -62 L-10 -92 Q0 -108 20 -94 L40 -86 Q54 -70 40 -52 L52 -12 Q54 0 40 0 Z" fill="#f4f0e6" stroke="#bdb6a6" stroke-width="3"/>'
    b += f'<path d="M-6 -90 Q-22 -80 -16 -62 Q-4 -72 -6 -90Z" fill="#d8d0bc"/><circle cx="14" cy="-80" r="4" fill="{INK}"/><circle cx="32" cy="-76" r="4" fill="{INK}"/><ellipse cx="38" cy="-64" rx="9" ry="6" fill="#3a3430"/><path d="M14 -56 Q28 -48 42 -58" stroke="#3a3430" stroke-width="3" fill="none"/>'
    b += f'<path d="M-34 -50 Q-42 -20 -34 -6" stroke="#fff" stroke-width="5" opacity=".7" fill="none"/>'
    return f'<g transform="translate({x} {y}) scale({s*flip} {s})">{b}</g>'


def bobby(x, y, s=1.0):
    b = f'<rect x="-14" y="-60" width="11" height="60" fill="#1c2236"/><rect x="3" y="-60" width="11" height="60" fill="#1c2236"/><path d="M-24 -60 L-20 -150 Q0 -160 20 -150 L24 -60Z" fill="#1c2236"/><circle cx="0" cy="-168" r="17" fill="{SKIN}"/>'
    b += f'<path d="M-18 -176 Q0 -214 18 -176 Z" fill="#1c2236"/><rect x="-20" y="-178" width="40" height="5" fill="#1c2236"/><circle cx="0" cy="-196" r="4" fill="#c9b27a"/><rect x="-14" y="-110" width="28" height="4" fill="#c9b27a"/>'
    return g(x, y, s, b)


def man(x, y, s=1.0, coat=INK, hat=True, face=SKIN, col2=None, flip=1):
    """an ordinary English gentleman: top hat or bowler, cane"""
    b = f'<rect x="-14" y="-62" width="11" height="62" fill="{INK}"/><rect x="3" y="-62" width="11" height="62" fill="{INK}"/><path d="M-22 -60 L-17 -148 Q0 -158 17 -148 L22 -60Z" fill="{coat}"/><circle cx="0" cy="-168" r="16" fill="{face}"/>'
    if hat: b += f'<rect x="-14" y="-206" width="28" height="30" fill="{INK}"/><rect x="-20" y="-178" width="40" height="5" fill="{INK}"/>'
    b += f'<rect x="22" y="-110" width="4" height="110" fill="#5a3a2c"/>'
    return f'<g transform="translate({x} {y}) scale({s*flip} {s})">{b}</g>'


def lady_pink(x, y, s=1.0, col="#e8a0a8"):
    b = f'<path d="M-20 -140 Q0 -150 20 -140 L40 0 L-40 0 Z" fill="{col}"/><circle cx="0" cy="-162" r="17" fill="{SKIN}"/><ellipse cx="0" cy="-182" rx="30" ry="10" fill="{col}"/><circle cx="0" cy="-190" r="14" fill="{col}"/>'
    return g(x, y, s, b)


def crowd(x0, x1, y, r, n, seed=1, scale=1.0, cols=("#2a2830", "#3a3236", "#2c3040", "#443a34")):
    rr = R(seed); out = ""
    for i in range(n):
        x = x0 + (x1 - x0) * i / max(1, n - 1) + rr.randint(-14, 14); yy = y + rr.randint(-12, 12)
        c = rr.choice(cols)
        out += f'<g transform="translate({x} {yy}) scale({scale*rr.uniform(.85,1.1):.2f})"><path d="M-26 40 Q-24 -4 0 -6 Q24 -4 26 40Z" fill="{c}"/><circle cx="0" cy="-26" r="17" fill="{SKIN}" opacity=".95"/><path d="M-18 -30 Q0 -62 18 -30Z" fill="{rr.choice(("#17141c","#2b2a32","#3a2a24"))}"/><rect x="-22" y="-32" width="44" height="5" fill="#17141c"/></g>'
    return out


def fog(r, n=14, y0=500, y1=860, col="#e8e6f0", op=.18):
    return "".join(f'<ellipse cx="{r.randint(0,1600)}" cy="{r.randint(y0,y1)}" rx="{r.randint(180,420)}" ry="{r.randint(24,60)}" fill="{col}" opacity="{op}"/>' for _ in range(n))


def rwin(x, y, w, h, col="#bcd6e8", blind=0):
    """a day window with a cross frame; blind = fraction of the height lowered"""
    s = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{col}"/>'
    if blind: s += f'<rect x="{x}" y="{y}" width="{w}" height="{h*blind}" fill="#d8cfae"/><rect x="{x}" y="{y+h*blind-6}" width="{w}" height="8" fill="#a8996a"/>'
    return s + f'<rect x="{x-8}" y="{y-8}" width="{w+16}" height="{h+16}" fill="none" stroke="#f1ead8" stroke-width="14"/><line x1="{x+w/2}" y1="{y}" x2="{x+w/2}" y2="{y+h}" stroke="#f1ead8" stroke-width="8"/><line x1="{x}" y1="{y+h*.5}" x2="{x+w}" y2="{y+h*.5}" stroke="#f1ead8" stroke-width="8"/>'


def room(c1="#c9b890", c2="#d6c8a0", floor="#6a4a38", fy=660, paper=True):
    d, b = sky(c1, c2)
    b += f'<rect y="{fy}" width="1600" height="{900-fy}" fill="{floor}"/><rect y="{fy-14}" width="1600" height="16" fill="#efe6d2"/>'
    if paper: b += "".join(f'<rect x="{x}" y="0" width="5" height="{fy-14}" fill="#000" opacity=".05"/>' for x in range(0, 1600, 60))
    return d, b


def fireplace(x, y, lit=True, w=300):
    s = f'<rect x="{x}" y="{y}" width="{w}" height="250" fill="#3a2a24"/><rect x="{x-24}" y="{y-26}" width="{w+48}" height="30" fill="#5a4034"/><rect x="{x+40}" y="{y+60}" width="{w-80}" height="190" fill="#120c0c"/>'
    if lit: s += f'<path d="M{x+80} {y+250} Q{x+100} {y+150} {x+130} {y+200} Q{x+150} {y+110} {x+176} {y+190} Q{x+200} {y+150} {x+220} {y+250}Z" fill="#e8742a"/><path d="M{x+110} {y+250} Q{x+130} {y+190} {x+150} {y+220} Q{x+170} {y+180} {x+190} {y+250}Z" fill="{GOLD}"/>' + glow(x + w / 2, y + 200, 360, .22)
    return s


def frame(x, y, w, h, col="#6a4a2a", inner="#3a3a4a"):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{col}"/><rect x="{x+10}" y="{y+10}" width="{w-20}" height="{h-20}" fill="{inner}"/>'


def terrace(y=620, n=9, seed=3, day=True, w=190):
    """a row of identical Jesmond houses with white doorsteps"""
    rr = R(seed); s = ""
    for i in range(n):
        x = i * w
        s += f'<rect x="{x}" y="{y-240}" width="{w}" height="{900-y+240}" fill="{BRICK if day else "#3a2a34"}" stroke="{DBRICK if day else "#241a24"}" stroke-width="4"/>'
        s += f'<rect x="{x+22}" y="{y-200}" width="54" height="86" fill="{"#bcd6e8" if day else GOLD}"/><rect x="{x+110}" y="{y-200}" width="54" height="86" fill="{"#bcd6e8" if day else "#2a3048"}"/>'
        s += f'<rect x="{x+64}" y="{y-86}" width="62" height="100" fill="#3a5a6a"/><rect x="{x+58}" y="{y+14}" width="74" height="12" fill="{WHITE}"/>'
    return s
