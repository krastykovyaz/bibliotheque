#!/usr/bin/env python3
"""Childhood, episode 3 (chapters 17-22): Moscow town house, grandmother's name day, the Ivins, the ball. Flat SVG, 1600x900.
Run from the book folder: python3 art_src/ep3.py -> art/<name>.svg"""
import random, math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "poor-folk"))
import make_art as _pf
svg, sky = _pf.svg, _pf.sky
OUT = "art"; os.makedirs(OUT, exist_ok=True)
INK, GOLD, CREAM, WOOD, DWOOD = "#2a1d1a", "#f4d27a", "#f1e6cc", "#7a5030", "#4a2f24"
SKIN, HAIRB, HAIRD, HAIRG = "#e8c4a0", "#8a6240", "#3a2a22", "#d8d2c8"


def R(s): return random.Random(s)


def glow(x, y, r, col=GOLD, op=.2): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{col}" opacity="{op}"/><circle cx="{x}" cy="{y}" r="{r*.5:.0f}" fill="{col}" opacity="{op}"/>'


def room(wall="#d8c8a0", floor="#8a5a38", fy=640, dado="#a88a5a", vx=800, lines=14):
    s = f'<rect width="1600" height="{fy}" fill="{wall}"/><rect y="{fy-120}" width="1600" height="120" fill="{dado}" opacity=".55"/><rect y="{fy-122}" width="1600" height="8" fill="{DWOOD}" opacity=".6"/>'
    s += f'<rect y="{fy}" width="1600" height="{900-fy}" fill="{floor}"/>'
    for i in range(-lines, lines + 1):
        s += f'<line x1="{vx+i*30}" y1="{fy}" x2="{vx+i*190}" y2="900" stroke="{DWOOD}" stroke-width="2" opacity=".35"/>'
    for k in range(1, 5): s += f'<line x1="0" y1="{fy+k*k*14}" x2="1600" y2="{fy+k*k*14}" stroke="{DWOOD}" stroke-width="2" opacity=".25"/>'
    return s + f'<rect y="{fy-6}" width="1600" height="12" fill="{DWOOD}"/>'


def window(x, y, w, h, sk="#bcd4ea", cur="#a8403a", night=False):
    s = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{sk}"/>'
    if night: s += f'<circle cx="{x+w*.7}" cy="{y+h*.25}" r="{w*.07}" fill="{CREAM}" opacity=".8"/>'
    s += f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="none" stroke="{CREAM}" stroke-width="9"/><line x1="{x+w/2}" y1="{y}" x2="{x+w/2}" y2="{y+h}" stroke="{CREAM}" stroke-width="7"/><line x1="{x}" y1="{y+h*.38}" x2="{x+w}" y2="{y+h*.38}" stroke="{CREAM}" stroke-width="7"/>'
    s += f'<path d="M{x-24} {y-16} H{x+w*.3} Q{x+w*.14} {y+h*.5} {x+w*.12} {y+h} H{x-24} Z" fill="{cur}"/><path d="M{x+w+24} {y-16} H{x+w*.7} Q{x+w*.86} {y+h*.5} {x+w*.88} {y+h} H{x+w+24} Z" fill="{cur}"/>'
    return s + f'<rect x="{x-34}" y="{y-26}" width="{w+68}" height="14" fill="{GOLD}"/>'


def door(x, y, w, h, col=WOOD, open_=None):
    s = f'<rect x="{x-12}" y="{y-12}" width="{w+24}" height="{h+12}" fill="{CREAM}"/>'
    s += f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{open_ or col}"/>'
    if not open_:
        s += f'<rect x="{x+w*.1}" y="{y+h*.08}" width="{w*.35}" height="{h*.38}" fill="none" stroke="{DWOOD}" stroke-width="4"/><rect x="{x+w*.55}" y="{y+h*.08}" width="{w*.35}" height="{h*.38}" fill="none" stroke="{DWOOD}" stroke-width="4"/>'
        s += f'<circle cx="{x+w*.9}" cy="{y+h*.55}" r="6" fill="{GOLD}"/>'
    return s


def chandelier(x, y, r=110, n=8, lit=True):
    s = f'<line x1="{x}" y1="0" x2="{x}" y2="{y}" stroke="{INK}" stroke-width="5"/>'
    if lit: s += glow(x, y, r * 2.2, GOLD, .13)
    s += f'<ellipse cx="{x}" cy="{y+16}" rx="{r}" ry="{r*.2:.0f}" fill="none" stroke="{GOLD}" stroke-width="9"/><path d="M{x-r*.6} {y+30} L{x} {y+r*.9} L{x+r*.6} {y+30}" fill="none" stroke="{GOLD}" stroke-width="5"/>'
    for i in range(n):
        cx = x - r + (2 * r) * i / (n - 1)
        cy = y + 16 + math.sqrt(max(0, 1 - ((cx - x) / r) ** 2)) * r * .2 * (1 if i % 2 else -1)
        s += f'<rect x="{cx-4}" y="{cy-24}" width="8" height="24" fill="{CREAM}"/><path d="M{cx} {cy-48} q-9 14 0 22 q9 -8 0 -22" fill="{"#ffb43c" if lit else "#666"}"/>'
    return s


def candelabra(x, y, s=1.0, n=3):
    g = f'<g transform="translate({x} {y}) scale({s})"><rect x="-4" y="-80" width="8" height="80" fill="{GOLD}"/><rect x="-22" y="-6" width="44" height="8" fill="{GOLD}"/><path d="M{-14*(n-1)} -84 H{14*(n-1)}" stroke="{GOLD}" stroke-width="5"/>'
    for i in range(n):
        cx = -14 * (n - 1) + 28 * i
        g += f'<rect x="{cx-3}" y="-108" width="6" height="24" fill="{CREAM}"/><path d="M{cx} -130 q-8 12 0 20 q8 -8 0 -20" fill="#ffb43c"/>'
    return g + '</g>' + glow(x, y - 110 * s, 70 * s, GOLD, .14)


def shadow(x, y, w): return f'<ellipse cx="{x}" cy="{y}" rx="{w}" ry="{w*.16:.0f}" fill="#000" opacity=".18"/>'


def hair(kind, c, r=16):
    if kind == "bun": return f'<path d="M-{r} -4 Q-{r} -{r+4} 0 -{r+4} Q{r} -{r+4} {r} -4 Q{r*.5:.0f} -{r*1.2:.0f} 0 -{r*1.1:.0f} Q-{r*.5:.0f} -{r*1.2:.0f} -{r} -4Z" fill="{c}"/><circle cx="0" cy="-{r+8}" r="8" fill="{c}"/>'
    if kind == "bald": return f'<path d="M-{r} 0 Q-{r+2} -{r*.5:.0f} -{r*.8:.0f} -{r*.4:.0f} L-{r*.8:.0f} 6 Z M{r} 0 Q{r+2} -{r*.5:.0f} {r*.8:.0f} -{r*.4:.0f} L{r*.8:.0f} 6 Z" fill="{c}"/>'
    return f'<path d="M-{r+1} 4 Q-{r+3} -{r+2} 0 -{r+2} Q{r+3} -{r+2} {r+1} 4 Q{r} -{r*.4:.0f} 0 -{r*.45:.0f} Q-{r} -{r*.4:.0f} -{r+1} 4Z" fill="{c}"/>'


def lady(x, y, s=1.0, dress="#7a4a6a", hr=HAIRD, hk="bun", hat=None, sash=None, collar=None, arms="down"):
    g = f'<g transform="translate({x} {y}) scale({s})">' + shadow(0, 0, 60)
    g += f'<path d="M-58 0 Q-40 -60 -17 -118 L17 -118 Q40 -60 58 0 Z" fill="{dress}"/><path d="M-19 -116 L-16 -172 Q0 -182 16 -172 L19 -116 Z" fill="{dress}"/>'
    if sash: g += f'<rect x="-19" y="-124" width="38" height="10" fill="{sash}"/>'
    if collar: g += f'<path d="M-16 -172 Q0 -156 16 -172 L12 -176 Q0 -166 -12 -176 Z" fill="{collar}"/>'
    side = {"down": ("-20 -168 -30 -110 -26 -100", "20 -168 30 -110 26 -100"), "up": ("-20 -168 -34 -140 -14 -128", "20 -168 34 -130 14 -120")}[arms]
    for a in side: g += f'<path d="M{a.split()[0]} {a.split()[1]} L{a.split()[2]} {a.split()[3]} L{a.split()[4]} {a.split()[5]}" stroke="{dress}" stroke-width="11" fill="none" stroke-linecap="round"/>'
    g += f'<rect x="-5" y="-184" width="10" height="14" fill="{SKIN}"/><circle cx="0" cy="-198" r="16" fill="{SKIN}"/><g transform="translate(0 -202)">{hair(hk, hr)}</g>'
    if hat: g += f'<g transform="translate(0 -216)"><ellipse cx="0" cy="4" rx="26" ry="8" fill="{hat}"/><path d="M-16 4 Q0 -22 16 4Z" fill="{hat}"/><path d="M8 -6 Q34 -30 44 -4" stroke="{CREAM}" stroke-width="5" fill="none"/></g>'
    return g + '</g>'


def gent(x, y, s=1.0, coat="#6b4a32", pants="#3a3340", hr=HAIRD, hk="hair", vest="#e8dfc8", collar=None, medals=False):
    g = f'<g transform="translate({x} {y}) scale({s})">' + shadow(0, 0, 40)
    g += f'<rect x="-18" y="-92" width="14" height="92" fill="{pants}"/><rect x="4" y="-92" width="14" height="92" fill="{pants}"/><rect x="-22" y="-8" width="20" height="8" fill="#14100e"/><rect x="2" y="-8" width="20" height="8" fill="#14100e"/>'
    g += f'<path d="M-28 -80 L-22 -168 Q0 -180 22 -168 L28 -80 L16 -40 L0 -80 L-16 -40 Z" fill="{coat}"/><path d="M-9 -170 L0 -100 L9 -170 Z" fill="{vest}"/>'
    g += f'<path d="M-22 -166 L-34 -108" stroke="{coat}" stroke-width="12" stroke-linecap="round"/><path d="M22 -166 L34 -108" stroke="{coat}" stroke-width="12" stroke-linecap="round"/>'
    if collar: g += f'<path d="M-14 -176 Q0 -164 14 -176 L12 -182 Q0 -174 -12 -182Z" fill="{collar}"/>'
    g += f'<circle cx="0" cy="-196" r="16" fill="{SKIN}"/><g transform="translate(0 -200)">{hair(hk, hr)}</g>'
    return g + '</g>'


def kid(x, y, s=1.0, jacket="#3a5a9a", pants="#2c2a34", hr=HAIRB, collar="#fff", girl=None, back=False, boots="#14100e"):
    """child, height ~140 at s=1; girl = dress colour"""
    g = f'<g transform="translate({x} {y}) scale({s})">' + shadow(0, 0, 36)
    if girl:
        g += f'<rect x="-9" y="-30" width="7" height="30" fill="{CREAM}"/><rect x="2" y="-30" width="7" height="30" fill="{CREAM}"/>'
        g += f'<path d="M-34 -22 Q-20 -60 -12 -86 L12 -86 Q20 -60 34 -22 Z" fill="{girl}"/><path d="M-13 -84 L-12 -118 Q0 -124 12 -118 L13 -84Z" fill="{girl}"/>'
    else:
        g += f'<rect x="-13" y="-52" width="11" height="52" fill="{pants}"/><rect x="2" y="-52" width="11" height="52" fill="{pants}"/><rect x="-16" y="-6" width="15" height="6" fill="{boots}"/><rect x="1" y="-6" width="15" height="6" fill="{boots}"/>'
        g += f'<path d="M-19 -50 L-15 -112 Q0 -120 15 -112 L19 -50 Z" fill="{jacket}"/><path d="M-9 -112 Q0 -102 9 -112 L8 -117 Q0 -110 -8 -117Z" fill="{collar}"/>'
    g += f'<path d="M-15 -110 L-23 -62" stroke="{jacket if not girl else girl}" stroke-width="9" stroke-linecap="round"/><path d="M15 -110 L23 -62" stroke="{jacket if not girl else girl}" stroke-width="9" stroke-linecap="round"/>'
    g += f'<circle cx="0" cy="-130" r="13" fill="{SKIN}"/><g transform="translate(0 -133)">{hair("hair", hr, 13)}</g>'
    if back: g += f'<circle cx="0" cy="-130" r="13.5" fill="{hr}"/>'
    return g + '</g>'


def officer(x, y, s=1.0):
    g = f'<g transform="translate({x} {y}) scale({s})">' + shadow(0, 0, 44)
    g += f'<rect x="-16" y="-96" width="14" height="96" fill="#d8d4c8"/><rect x="2" y="-96" width="14" height="96" fill="#d8d4c8"/><rect x="-20" y="-10" width="18" height="10" fill="#14100e"/><rect x="2" y="-10" width="18" height="10" fill="#14100e"/>'
    g += f'<path d="M-32 -92 L-26 -176 Q0 -190 26 -176 L32 -92 Z" fill="#2f5a3a"/><rect x="-32" y="-98" width="64" height="10" fill="#b83a2e" opacity=".0"/><path d="M-10 -176 L0 -120 L10 -176Z" fill="#c8b070"/>'
    g += f'<path d="M-26 -176 L-40 -112" stroke="#2f5a3a" stroke-width="13" stroke-linecap="round"/><path d="M26 -176 L40 -112" stroke="#2f5a3a" stroke-width="13" stroke-linecap="round"/>'
    g += f'<rect x="-42" y="-184" width="22" height="9" fill="{GOLD}"/><rect x="20" y="-184" width="22" height="9" fill="{GOLD}"/><rect x="-3" y="-168" width="6" height="16" fill="{CREAM}"/><rect x="-8" y="-162" width="16" height="5" fill="{CREAM}"/>'
    g += f'<path d="M-10 -188 L0 -178 L10 -188Z" fill="#b83a2e"/><circle cx="0" cy="-204" r="17" fill="{SKIN}"/><g transform="translate(0 -208)">{hair("bald", HAIRG, 17)}</g>'
    return g + '</g>'


def armchair(x, y, w=170, h=210, col="#7a3a3a"):
    return (f'<rect x="{x-w/2}" y="{y-h}" width="{w}" height="{h*.8:.0f}" rx="22" fill="{col}"/><rect x="{x-w/2-20}" y="{y-h*.5:.0f}" width="34" height="{h*.4:.0f}" rx="12" fill="{col}"/><rect x="{x+w/2-14}" y="{y-h*.5:.0f}" width="34" height="{h*.4:.0f}" rx="12" fill="{col}"/>'
            f'<rect x="{x-w/2+4}" y="{y-h*.38:.0f}" width="{w-8}" height="{h*.3:.0f}" rx="10" fill="{col}" stroke="#00000030" stroke-width="3"/><rect x="{x-w/2+6}" y="{y-h*.1:.0f}" width="10" height="{h*.1:.0f}" fill="{DWOOD}"/><rect x="{x+w/2-16}" y="{y-h*.1:.0f}" width="10" height="{h*.1:.0f}" fill="{DWOOD}"/>')


def seated(x, y, s=1.0, dress="#2a2a38", hr=HAIRG, cap=CREAM, shawl=None):
    """seated woman; y = seat level"""
    g = f'<g transform="translate({x} {y}) scale({s})"><path d="M-62 0 Q-70 -20 -40 -32 L40 -32 Q70 -20 62 0 Z" fill="{dress}"/><path d="M-22 -30 L-18 -100 Q0 -108 18 -100 L22 -30Z" fill="{dress}"/>'
    if shawl: g += f'<path d="M-22 -98 Q0 -60 22 -98 L26 -60 Q0 -30 -26 -60Z" fill="{shawl}"/>'
    g += f'<circle cx="0" cy="-122" r="15" fill="{SKIN}"/><g transform="translate(0 -126)">{hair("hair", hr, 15)}</g>'
    if cap: g += f'<path d="M-17 -126 Q0 -150 17 -126 Q8 -136 0 -134 Q-8 -136 -17 -126Z" fill="{cap}"/>'
    return g + '</g>'


def sofa(x, y, w=380, col="#4a6a58"):
    return (f'<rect x="{x}" y="{y-150}" width="{w}" height="100" rx="26" fill="{col}"/><rect x="{x-24}" y="{y-100}" width="46" height="90" rx="16" fill="{col}"/><rect x="{x+w-22}" y="{y-100}" width="46" height="90" rx="16" fill="{col}"/>'
            f'<rect x="{x}" y="{y-80}" width="{w}" height="50" rx="14" fill="{col}" stroke="#00000030" stroke-width="3"/><rect x="{x+10}" y="{y-34}" width="9" height="34" fill="{DWOOD}"/><rect x="{x+w-19}" y="{y-34}" width="9" height="34" fill="{DWOOD}"/>')


def table(x, y, w=260, h=100, top="#6a4430", cloth=None):
    s = f'<rect x="{x}" y="{y-h}" width="{w}" height="14" fill="{top}"/>'
    if cloth: s = f'<path d="M{x-6} {y-h} H{x+w+6} L{x+w+20} {y-h+60} H{x-20} Z" fill="{cloth}"/>' + s
    return s + f'<rect x="{x+16}" y="{y-h+14}" width="12" height="{h-14}" fill="{DWOOD}"/><rect x="{x+w-28}" y="{y-h+14}" width="12" height="{h-14}" fill="{DWOOD}"/>'


def mirror(x, y, w, h, frame=GOLD, sk="#c8d8e0"):
    return f'<rect x="{x-12}" y="{y-12}" width="{w+24}" height="{h+24}" rx="{w/2:.0f}" fill="{frame}"/><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{w/2-10:.0f}" fill="{sk}"/><path d="M{x+w*.2} {y+h*.25} L{x+w*.45} {y+h*.08}" stroke="#fff" stroke-width="6" opacity=".6"/>'


def portrait(x, y, w=110, h=140, col="#6a5a44"):
    return f'<rect x="{x-8}" y="{y-8}" width="{w+16}" height="{h+16}" fill="{GOLD}"/><rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{col}"/><circle cx="{x+w/2}" cy="{y+h*.38}" r="{w*.2}" fill="#d8b890"/><path d="M{x+w*.2} {y+h} Q{x+w/2} {y+h*.55} {x+w*.8} {y+h}Z" fill="#2a2a30"/>'


def stove(x, y, w=170, h=360):
    s = f'<rect x="{x}" y="{y-h}" width="{w}" height="{h}" fill="#f0ece0"/><rect x="{x-10}" y="{y-h-14}" width="{w+20}" height="18" fill="#d8d2c0"/>'
    for i in range(1, 6): s += f'<line x1="{x}" y1="{y-h+i*h/6}" x2="{x+w}" y2="{y-h+i*h/6}" stroke="#c8c2b0" stroke-width="3"/>'
    return s + f'<rect x="{x+w*.3}" y="{y-h*.2}" width="{w*.4}" height="{h*.14}" fill="{INK}"/>'


def plant(x, y, s=1.0):
    g = f'<g transform="translate({x} {y}) scale({s})"><path d="M-30 0 L-24 -50 H24 L30 0Z" fill="#a8603a"/>'
    for a in (-50, -25, 0, 25, 50): g += f'<path d="M0 -50 Q{a*1.6} -120 {a*2.4} -{150-abs(a)}" stroke="#4a7a3c" stroke-width="22" fill="none" stroke-linecap="round"/>'
    return g + '</g>'


def crowd(r, xs, y, s, n=None, cols=None):
    cols = cols or ["#7a4a6a", "#3a5a7a", "#8a5a3a", "#4a6a4a", "#a0405a", "#5a4a7a", "#c88a50"]
    out = ""
    for i, x in enumerate(xs):
        c = cols[(i + r.randint(0, 3)) % len(cols)]
        out += lady(x, y, s, c, r.choice([HAIRD, HAIRB, "#c89a5a"])) if i % 2 == 0 else gent(x, y, s, r.choice(["#2a2a3a", "#3a2a2a", "#2a3a3a"]), "#222", r.choice([HAIRD, HAIRB]), vest="#ddd", collar=CREAM)
    return out


def ballroom(wall="#e8dcb8", night=True):
    b = room(wall, "#b87c48", 600, "#c8b078")
    for x in (120, 1280): b += window(x, 120, 200, 360, "#202a48", "#8a2a3a", night)
    b += "".join(f'<rect x="{x}" y="100" width="30" height="500" fill="{CREAM}" opacity=".55"/>' for x in (560, 1010))
    b += mirror(660, 160, 280, 340)
    return b


def lit_shade(b, op=.25):
    return b + f'<rect width="1600" height="900" fill="#2a1830" opacity="{op}"/>'


# ============================================================ chapter 17
def a17a():
    r = R(1701); b = room("#d6c394", "#8a5a38", 650, "#a88848")
    b += window(120, 130, 250, 380) + window(1230, 130, 250, 380) + portrait(700, 150, 120, 150, "#5a4a3a") + stove(1020, 650, 150, 300).replace("#f0ece0", "#e8e0cc")
    b += sofa(150, 700, 400, "#4a6a58") + plant(470, 560, .5) + table(1150, 740, 260, 90, cloth="#8a3a3a")
    b += armchair(740, 740, 190, 250) + seated(740, 700, 1.15, "#2a2a3c", HAIRG, CREAM, "#8a7aa0")      # grandmother
    b += lady(380, 720, 1.1, "#8a6a2a", "#c47a3a", "bun", hat="#3a2a4a")                              # the princess with an ostrich feather
    b += gent(980, 780, 1.45, "#6b4a32") + kid(1210, 830, 1.3, "#3a5a9a") + kid(1330, 830, 1.2, "#3a5a9a")
    b += f'<rect x="0" y="0" width="1600" height="900" fill="{GOLD}" opacity=".07"/>'
    return svg(b)


def a17b():
    b = room("#7a6a8a", "#5a3a2a", 700, "#5a4a6a") + f'<rect width="1600" height="900" fill="#1a1630" opacity=".35"/>'
    b += mirror(560, 120, 300, 440, GOLD, "#9ab0c4")
    b += table(470, 720, 480, 190, "#6a4430") + candelabra(660, 530, 1.1, 1) + glow(660, 400, 240, GOLD, .15)
    b += kid(1080, 800, 2.4, "#3a5a9a", hr=HAIRB, back=False)
    b += f'<circle cx="716" cy="320" r="46" fill="{SKIN}" opacity=".85"/><path d="M670 296 Q716 258 762 296 Q716 284 670 296Z" fill="{HAIRB}"/><rect x="694" y="322" width="44" height="9" rx="4" fill="#c88a78"/><rect x="700" y="306" width="32" height="6" fill="#c8a080" opacity=".0"/>'
    b += f'<path d="M716 318 q-6 12 0 16" stroke="#b88a6a" stroke-width="6" fill="none"/><path d="M724 290 q6 -4 12 0" stroke="#6a4a3a" stroke-width="3" fill="none"/>'
    return svg(b)


# ============================================================ chapter 18
def a18a():
    b = room("#cdbb8e", "#7a4e30", 640, "#9a7a48")
    b += window(1260, 130, 240, 380, "#d6e4f0") + door(180, 250, 190, 390) + plant(570, 580, .6) + portrait(560, 150, 130, 170, "#4a5a4a")
    b += sofa(980, 740, 330, "#8a3a3a") + armchair(380, 780, 200, 260, "#4a5a7a")
    b += seated(1060, 700, 1.1, "#2a3a5a", HAIRD, None, None).replace('</g>', '</g>')
    b += lady(1260, 770, 1.1, "#8a6a2a", "#c47a3a", "bun", hat="#3a2a4a")
    b += seated(380, 740, 1.2, "#2a2a3c", HAIRG, CREAM, "#8a7aa0") + gent(700, 800, 1.45, "#6b4a32")
    b += kid(820, 830, 1.5, "#3a5a9a", hr=HAIRB) + f'<rect x="846" y="738" width="34" height="46" fill="{CREAM}" transform="rotate(-8 846 738)"/>' + f'<g stroke="#8a7a5a" stroke-width="3"><line x1="852" y1="750" x2="874" y2="747"/><line x1="853" y1="760" x2="875" y2="757"/><line x1="854" y1="770" x2="874" y2="768"/></g>'
    b += f'<rect width="1600" height="900" fill="{GOLD}" opacity=".07"/>'
    return svg(b)


def a18b():
    b = room("#c8b890", "#7a4e30", 660, "#8a6a42")
    b += f'<rect x="560" y="150" width="480" height="510" fill="#2a2a38"/><rect x="590" y="180" width="420" height="480" fill="#e8d8a0"/>'
    b += f'<path d="M545 150 H1055 V130 H545Z" fill="{CREAM}"/>' + candelabra(380, 600, 1.2, 3) + table(260, 700, 240, 100, cloth="#7a3a3a")
    b += portrait(1160, 200, 130, 180, "#4a3a3a") + portrait(160, 170, 100, 140, "#3a4a5a")
    b += officer(800, 760, 2.1) + kid(1160, 830, 1.6, "#3a5a9a", hr=HAIRB) + lady(1380, 780, 1.1, "#8a4a4a", "#8a6240")
    b += seated(300, 700, 0.01, "#000", None, None) if False else ""
    b += f'<path d="M1120 702 L930 640" stroke="#2f5a3a" stroke-width="14" stroke-linecap="round" opacity="0"/>'
    return svg(b)


def a18c():
    b = room("#9a8a70", "#5a3a28", 640, "#7a6448") + f'<rect width="1600" height="900" fill="#2a1a28" opacity=".42"/>'
    b += f'<rect x="280" y="130" width="1040" height="510" fill="#e0c88a"/><rect x="280" y="130" width="1040" height="510" fill="{GOLD}" opacity=".15"/>' + candelabra(780, 620, 1.1, 3) + f'<rect x="280" y="130" width="1040" height="510" fill="none" stroke="{INK}" stroke-width="16"/>'
    b += sofa(520, 700, 600, "#4a6a58") + seated(780, 620, 1.2, "#2a2a3c", HAIRG, CREAM) + officer(960, 690, 1.5)
    b += f'<path d="M742 538 q22 -2 36 24 l-8 16 q-24 -10 -28 -40Z" fill="{CREAM}"/>'
    b += f'<path d="M0 0 H300 V900 H0Z" fill="#0e0a12"/><path d="M300 0 L200 0 L210 900 L300 900Z" fill="#2a1a28"/>'
    b += f'<g transform="translate(130 900) scale(1.9)"><path d="M-30 -10 L-22 -136 H22 L30 -10Z" fill="#070509"/><circle cx="0" cy="-166" r="30" fill="#070509"/><rect x="-6" y="-12" width="12" height="12" fill="#070509"/></g>'
    b += f'<path d="M300 0 H360 V900 H300Z" fill="#0e0a12" opacity=".55"/>'
    return svg(b)


# ============================================================ chapter 19
def a19a():
    r = R(1901)
    d, b = sky("#c6d6e8", "#e6e2d8")
    b += f'<rect y="560" width="1600" height="340" fill="#d8dce6"/><rect y="520" width="1600" height="50" fill="#b8b0a4"/>'
    b += "".join(f'<rect x="{x}" y="260" width="{w}" height="300" fill="{c}"/>' + "".join(f'<rect x="{x+16+i*60}" y="290" width="34" height="50" fill="#e8d098"/>' for i in range(int(w//60))) for x, w, c in ((0, 420, "#b88a6a"), (440, 330, "#c8a070"), (1000, 300, "#a8a8b8"), (1320, 280, "#c0a090")))
    b += f'<path d="M0 640 Q500 610 1000 640 T1600 630 V700 H0Z" fill="#eef0f6"/>'
    for x in (420, 640, 560):
        pass
    b += gent(470, 650, .75, "#2a3a6a", "#2a2a34", HAIRD, collar="#fff") + kid(590, 660, .72, "#3a5a9a", "#2a2a34", "#4a3a2a") + kid(640, 664, .66, "#3a5a9a", "#2a2a34", "#2a2220") + kid(700, 668, .62, "#3a5a9a", "#2a2a34", "#c89a5a")
    b += "".join(f'<ellipse cx="{590+i*55}" cy="{655+i*5}" rx="22" ry="9" fill="#8a6a4a" opacity="0"/>' for i in range(3))
    b += f'<rect x="0" y="0" width="1600" height="900" fill="none"/>'
    # window frame in the foreground
    b += f'<path d="M0 0 H1600 V900 H0Z M170 90 H1430 V800 H170Z" fill-rule="evenodd" fill="#c8a86a"/><rect x="170" y="90" width="1260" height="710" fill="none" stroke="{CREAM}" stroke-width="16"/><line x1="800" y1="90" x2="800" y2="800" stroke="{CREAM}" stroke-width="12"/><line x1="170" y1="360" x2="1430" y2="360" stroke="{CREAM}" stroke-width="12"/>'
    b += f'<rect x="120" y="800" width="1360" height="30" fill="{WOOD}"/><path d="M0 0 L170 0 Q150 400 190 900 H0Z" fill="#a8403a"/><path d="M1600 0 H1430 Q1450 400 1410 900 H1600Z" fill="#a8403a"/>'
    b += kid(1130, 900, 2.5, "#2a4a8a", hr=HAIRB, back=True) + kid(1300, 900, 2.9, "#3a3a52", hr="#5a3a22", back=True)
    b += "".join(f'<circle cx="{r.randint(180,1420)}" cy="{r.randint(100,780)}" r="{r.uniform(2,4.5):.1f}" fill="#fff" opacity=".8"/>' for _ in range(60))
    return svg(b, d)


def a19b():
    r = R(1902)
    d, b = sky("#aac6dc", "#f0e4c0")
    b += f'<circle cx="1330" cy="170" r="70" fill="#fff6d8" opacity=".9"/><rect x="0" y="420" width="1600" height="150" fill="#b8a888"/><rect x="0" y="420" width="1600" height="20" fill="#8a7a60"/>'
    for i in range(14): b += f'<rect x="{40+i*110}" y="500" width="22" height="220" fill="#a8885a"/><path d="M{40+i*110} 500 L{51+i*110} 478 L{62+i*110} 500Z" fill="#a8885a"/>'
    b += f'<rect y="560" width="1600" height="340" fill="#a89a6a"/><path d="M0 590 Q300 560 600 600 T1100 600 T1600 590 V640 H0Z" fill="#a8a070"/>'
    b += "".join(f'<ellipse cx="{r.randint(0,1600)}" cy="{r.randint(640,880)}" rx="{r.randint(60,160)}" ry="14" fill="#eef0f2" opacity=".75"/>' for _ in range(9))
    b += f'<rect x="0" y="720" width="1600" height="180" fill="#b8b090" opacity=".0"/><rect x="0" y="540" width="1600" height="14" fill="#8a7a5a"/>'
    for x, h, rr in ((250, 440, 120), (1180, 470, 130), (1480, 400, 110)):
        b += f'<rect x="{x-14}" y="{600-h*.7}" width="28" height="{h*.7}" fill="#4a3428"/><path d="M{x} {500-h*.4} L{x-110} {420-h*.4} M{x} {520-h*.4} L{x+120} {440-h*.4} M{x} {440-h*.4} L{x-50} {330-h*.4} M{x} {450-h*.4} L{x+70} {320-h*.4}" stroke="#4a3428" stroke-width="10" fill="none" stroke-linecap="round"/>'
    b += f'<rect x="700" y="260" width="60" height="320" fill="#3e2c22" opacity="0"/>'
    # tree the boy struck
    b += f'<rect x="650" y="330" width="36" height="400" fill="#4a3428"/><path d="M668 360 L560 290 M668 400 L790 330" stroke="#4a3428" stroke-width="12" fill="none" stroke-linecap="round"/>'
    # robbers & travellers
    b += kid(560, 800, 1.7, "#3a3a52", hr="#5a3a22") + kid(520, 880, 1.2, "#3a5a9a", hr=HAIRB)
    b += kid(960, 780, 1.4, "#a8403a", hr=HAIRB) + kid(1090, 820, 1.55, "#3a5a9a", hr="#c89a5a")
    b += f'<g transform="translate(790 880)"><rect x="-60" y="-70" width="120" height="50" rx="8" fill="#7a5030"/><circle cx="-40" cy="-14" r="22" fill="#2a1d1a"/><circle cx="40" cy="-14" r="22" fill="#2a1d1a"/><path d="M-60 -70 Q0 -130 60 -70Z" fill="#a89a7a"/></g>'
    b += f'<line x1="610" y1="720" x2="660" y2="690" stroke="{WOOD}" stroke-width="7"/>'
    return svg(b, d)


def nursery(night=False):
    b = room("#c4b48e", "#9a7448", 600, "#8a6a42")
    b += window(1180, 130, 230, 360, "#b8cce0") + f'<rect x="110" y="320" width="330" height="270" fill="#e8e0cc"/><rect x="110" y="540" width="330" height="60" fill="#8a3a3a"/><rect x="120" y="360" width="140" height="90" fill="#f4eede"/><path d="M110 440 H440 V560 H110Z" fill="#5a7aa0"/>'
    b += table(520, 720, 340, 120, "#8a6a40") + f'<rect x="580" y="590" width="50" height="50" fill="#d8503a"/><rect x="640" y="610" width="40" height="30" fill="#4a7a9a"/><circle cx="740" cy="618" r="22" fill="#c8a040"/>'
    return b


def a19c():
    b = nursery()
    b += kid(930, 810, 2.2, "#3a3a52", hr="#5a3a22") + kid(1270, 840, 2.0, "#3a5a9a", hr="#c89a5a") + kid(440, 860, 1.9, "#3a5a9a", hr=HAIRB)
    # Ilinka held upside down at the centre: legs up, little worn jacket
    b += f'<g transform="translate(790 800)"><rect x="-26" y="-250" width="18" height="110" fill="#5a5048"/><rect x="6" y="-250" width="18" height="110" fill="#5a5048" transform="rotate(14 15 -140)"/><rect x="-32" y="-266" width="26" height="16" fill="#14100e" transform="rotate(-12 -20 -258)"/><rect x="10" y="-282" width="26" height="16" fill="#14100e" transform="rotate(20 20 -272)"/>'
    b += f'<path d="M-34 -140 L-28 -34 Q0 -22 28 -34 L32 -140 Z" fill="#8a7a5a"/><circle cx="0" cy="-8" r="22" fill="{SKIN}"/><path d="M-22 -14 Q0 8 22 -14 Q0 -2 -22 -14Z" fill="#6a4a34"/><path d="M-30 -120 L-70 -70 M30 -120 L72 -74" stroke="#8a7a5a" stroke-width="13" stroke-linecap="round"/></g>'
    b += f'<path d="M730 776 L790 704" stroke="{SKIN}" stroke-width="0"/>'
    return svg(b)


def a19d():
    b = room("#b8a880", "#8a6038", 600, "#7a5a38") + f'<rect width="1600" height="900" fill="#40302a" opacity=".12"/>'
    b += window(120, 130, 230, 360, "#e0b890") + f'<rect x="0" y="0" width="1600" height="900" fill="#e09a50" opacity=".08"/>'
    b += f'<rect x="1100" y="460" width="420" height="140" fill="#8a6a40"/><rect x="1130" y="600" width="14" height="120" fill="{DWOOD}"/><rect x="1480" y="600" width="14" height="120" fill="{DWOOD}"/>'
    # Ilinka on the floor
    b += f'<g transform="translate(720 810)"><path d="M-110 -10 Q-40 -50 60 -30 L110 -14 L110 6 L-110 6Z" fill="#8a7a5a"/><circle cx="-124" cy="-26" r="24" fill="{SKIN}"/><path d="M-146 -34 Q-124 -62 -100 -34Z" fill="#6a4a34"/><rect x="110" y="-24" width="40" height="16" fill="#14100e"/><path d="M-96 -34 Q-116 -62 -128 -34" stroke="#8a7a5a" stroke-width="12" fill="none" stroke-linecap="round"/></g>'
    b += kid(1000, 780, 2.5, "#3a3a52", hr="#5a3a22") + kid(520, 800, 2.1, "#3a5a9a", hr=HAIRB) + kid(1260, 860, 2.2, "#3a5a9a", hr="#c89a5a")
    b += f'<path d="M1010 640 L930 700" stroke="#3a3a52" stroke-width="16" stroke-linecap="round"/>'
    b += "".join(f'<circle cx="{608+i*10}" cy="{748+i*14}" r="4" fill="#9ac4e8" opacity=".9"/>' for i in range(3))
    return svg(b)


# ============================================================ chapter 20
def a20a():
    r = R(2001)
    b = ballroom("#efe2bc") + f'<rect y="0" width="1600" height="600" fill="{GOLD}" opacity=".09"/>'
    b += chandelier(560, 140, 150, 9) + chandelier(1040, 130, 150, 9) + glow(800, 300, 700, GOLD, .06)
    # musicians' gallery at the left, buffet at the right
    b += f'<rect x="20" y="540" width="260" height="30" fill="{WOOD}"/>' + "".join(gent(70 + i * 70, 540, .72, "#8a2a2a", "#222", [HAIRD, HAIRB][i % 2], vest="#eee") for i in range(3))
    b += f'<path d="M300 540 L330 500 H430 L460 540Z" fill="{GOLD}" opacity="0"/>'
    b += table(1230, 700, 320, 110, "#6a4430", "#f4eede") + "".join(f'<rect x="{1260+i*52}" y="{594-(i%3)*10}" width="26" height="{(i%3)*10+30}" fill="{c}"/>' for i, c in enumerate(("#c85a3a", "#e8d098", "#4a7a9a", "#c8a040", "#a8403a", "#e8d098"))) + candelabra(1330, 594, .9, 3)
    b += candelabra(240, 780, 1.4, 3) + candelabra(1560, 800, 1.2, 3)
    b += f'<path d="M0 900 L0 700 L800 640 L1600 700 L1600 900Z" fill="{GOLD}" opacity=".07"/>'
    b += gent(900, 790, 1.2, "#2a2a3a", "#222", HAIRD, collar=CREAM) + lady(600, 820, 1.2, "#7a4a6a", HAIRD, "bun") + kid(760, 850, 1.3, "#3a5a9a", hr=HAIRB)
    return svg(b)


def a20b():
    b = room("#d0c090", "#8a5a38", 650, "#a08040")
    b += window(1230, 130, 240, 380, "#202a48", night=True) + portrait(560, 150, 130, 170, "#4a3a3a") + portrait(760, 190, 100, 130, "#3a4a4a") + stove(120, 650, 140, 310)
    b += candelabra(1060, 740, 1.3, 3) + table(980, 770, 160, 120, "#6a4430", "#f4eede")
    b += armchair(620, 780, 200, 260, "#7a3a3a") + seated(620, 740, 1.2, "#2a2a3c", HAIRG, CREAM, "#8a7aa0")
    b += kid(850, 860, 1.8, "#ddd", girl="#f4eede", hr="#b88a5a") + f'<rect x="814" y="772" width="72" height="9" fill="#e07a9a"/>'
    b += lady(1250, 790, 1.15, "#4a6a8a", "#8a6240", "bun", hat=None, collar=CREAM)
    b += kid(300, 860, 1.5, "#3a5a9a", hr=HAIRB, back=True)
    return svg(b)


def a20c():
    b = room("#c8b890", "#6a4a30", 640, "#7a6a48")
    b += door(200, 230, 200, 410, open_="#14120e") + candelabra(520, 640, 1.4, 3) + f'<rect x="760" y="140" width="240" height="320" fill="#e8d8a0"/><rect x="760" y="140" width="240" height="320" fill="none" stroke="{WOOD}" stroke-width="12"/><line x1="880" y1="140" x2="880" y2="460" stroke="{WOOD}" stroke-width="8"/>'
    b += f'<rect x="1100" y="560" width="300" height="80" fill="#6a4a30"/><rect x="1120" y="600" width="260" height="40" fill="#8a6a4a"/><path d="M1130 560 L1180 480 H1340 L1380 560Z" fill="#a8603a"/>'
    # footman in livery
    b += f'<g transform="translate(980 830) scale(1.8)"><rect x="-17" y="-92" width="14" height="92" fill="#e8e0d0"/><rect x="3" y="-92" width="14" height="92" fill="#e8e0d0"/><rect x="-20" y="-8" width="18" height="8" fill="#14100e"/><rect x="2" y="-8" width="18" height="8" fill="#14100e"/><path d="M-30 -80 L-24 -170 Q0 -180 24 -170 L30 -80Z" fill="#3a5a8a"/><rect x="-30" y="-100" width="60" height="8" fill="{GOLD}"/><path d="M-26 -166 L-40 -104 M26 -166 L50 -130" stroke="#3a5a8a" stroke-width="13" stroke-linecap="round"/><circle cx="0" cy="-194" r="16" fill="{SKIN}"/><path d="M-18 -194 Q0 -222 18 -194 Q0 -204 -18 -194Z" fill="#6a6a6a"/></g>'
    b += gent(560, 840, 1.6, "#2a3a6a", "#e8e0d0", HAIRB, vest="#e8dfc8", collar=CREAM).replace('width="14" height="92"', 'width="14" height="60"') + kid(330, 860, 1.6, "#3a5a9a", hr=HAIRB) + kid(180, 870, 1.5, "#3a5a9a", girl="#f4eede", hr="#b88a5a") if False else ""
    b += kid(580, 840, 2.1, "#2a3a6a", pants="#e8e0d0", hr="#a07a50", collar=CREAM)    # the young prince Etienne, in a dress coat
    b += kid(300, 860, 1.8, "#3a5a9a", hr=HAIRB) + kid(180, 870, 1.55, "#ddd", girl="#f4eede", hr="#b88a5a")
    b += f'<path d="M820 640 L900 560" stroke="{INK}" stroke-width="4" opacity="0"/><circle cx="1400" cy="800" r="0" fill="#000"/>'
    b += f'<g transform="translate(1300 860)"><rect x="-70" y="-90" width="140" height="90" rx="10" fill="#6a4a2a"/><rect x="-70" y="-50" width="140" height="8" fill="{GOLD}"/></g>'
    return svg(b)


# ============================================================ chapter 21
def a21a():
    b = room("#a8987a", "#6a4a30", 640, "#7a6448") + f'<rect width="1600" height="900" fill="#1a1020" opacity=".38"/>'
    # a chest of drawers with drawers pulled out, a single candle
    b += f'<rect x="540" y="360" width="520" height="300" fill="#8a5a38"/><rect x="520" y="344" width="560" height="22" fill="#6a4430"/>'
    for i, y in enumerate((380, 470, 560)):
        o = (0, 40, 100)[i]
        b += f'<rect x="{556}" y="{y+o*0.0:.0f}" width="488" height="76" fill="#a07048" stroke="{DWOOD}" stroke-width="5"/><circle cx="800" cy="{y+38}" r="9" fill="{GOLD}"/>'
    b += f'<rect x="560" y="640" width="480" height="150" fill="#b88a5a" transform="translate(0 0)"/><rect x="560" y="640" width="480" height="150" fill="#14100e" opacity=".0"/>'
    b += f'<rect x="540" y="660" width="520" height="30" fill="#6a4430"/><rect x="560" y="690" width="16" height="130" fill="{DWOOD}"/><rect x="1024" y="690" width="16" height="130" fill="{DWOOD}"/>'
    b += f'<rect x="580" y="500" width="440" height="30" fill="#c8a870" transform="rotate(-2 800 515)"/><path d="M620 640 Q700 600 800 636 L780 700 Q700 680 640 700Z" fill="#e8dfc8" opacity=".8"/>'
    b += table(1180, 740, 220, 130, "#6a4430") + f'<rect x="1270" y="550" width="22" height="70" fill="{CREAM}"/><path d="M1281 520 q-12 20 0 30 q12 -10 0 -30" fill="#ffb43c"/>' + glow(1281, 545, 230, GOLD, .17)
    b += kid(380, 850, 3.0, "#3a5a9a", hr=HAIRB)
    b += f'<g transform="translate(560 580) rotate(-18)"><rect x="-14" y="-90" width="22" height="90" rx="9" fill="#e8dfc8"/><rect x="8" y="-100" width="20" height="100" rx="9" fill="#e8dfc8"/><rect x="-14" y="-12" width="56" height="26" fill="#d8ceb4"/></g>'
    b += "".join(f'<path d="M{1000+i*14} 180 q8 -16 0 -30" stroke="{GOLD}" stroke-width="4" fill="none" opacity=".7"/>' for i in range(3)) + f'<path d="M1100 240 q10 -20 0 -34 q20 4 20 18 q-4 14 -20 16Z" fill="{GOLD}" opacity=".6"/>'
    return svg(b)


def a21b():
    r = R(2102)
    b = ballroom("#e8dcb8") + chandelier(800, 130, 170, 9)
    b += crowd(r, (120, 250, 420, 560, 1060, 1200, 1340, 1480), 760, 1.2)
    b += armchair(760, 800, 210, 280, "#7a3a3a") + seated(760, 760, 1.35, "#2a2a3c", HAIRG, CREAM, "#8a7aa0")
    b += f'<path d="M820 650 L900 740" stroke="#2a2a3c" stroke-width="18" stroke-linecap="round"/><path d="M890 730 L905 742" stroke="{SKIN}" stroke-width="16" stroke-linecap="round"/>'
    b += kid(930, 860, 2.0, "#3a5a9a", hr=HAIRB) + f'<path d="M900 758 L840 720" stroke="#3a5a9a" stroke-width="0"/>'
    b += kid(1100, 880, 1.9, "#ddd", girl="#f4eede", hr="#b88a5a") + f'<g transform="translate(1100 750)"><circle cx="-18" cy="-30" r="10" fill="#b88a5a"/><circle cx="18" cy="-30" r="10" fill="#b88a5a"/></g>'
    b += "".join(f'<path d="M{x} {y} l6 -14 l6 14 l12 -4 l-8 12 l8 12 l-12 -4 l-6 14 l-6 -14 l-12 4 l8 -12 l-8 -12Z" fill="{GOLD}" opacity="0"/>' for x, y in ((0, 0),))
    return svg(b)


def a21c():
    r = R(2103)
    b = ballroom("#ecdfba") + chandelier(540, 140, 150, 9) + chandelier(1070, 135, 150, 9)
    b += f'<path d="M0 900 L0 640 L1600 640 L1600 900Z" fill="{GOLD}" opacity=".07"/>'
    # two lines of dancing couples, the quadrille's chain
    cols = ["#7a4a6a", "#3a5a7a", "#a0405a", "#4a7a5a", "#c88a50"]
    for i in range(4):
        x = 180 + i * 220
        b += gent(x, 780, 1.1, ["#2a2a3a", "#3a2a2a", "#2a3a3a", "#3a3a22"][i], "#222", [HAIRD, HAIRB][i % 2], collar=CREAM) + lady(x + 90, 790, 1.05, cols[i], [HAIRB, HAIRD][i % 2], "bun", arms="up")
    b += kid(1180, 850, 2.2, "#3a5a9a", hr=HAIRB) + kid(1380, 850, 2.1, "#ddd", girl="#f4eede", hr="#b88a5a")
    b += f'<path d="M1228 740 Q1290 720 1340 740" stroke="{SKIN}" stroke-width="12" fill="none" stroke-linecap="round"/><path d="M1380 700 q12 -16 0 -28 q-18 6 -18 18" fill="#b88a5a"/>'
    b += "".join(f'<path d="M{1330+i*16} 680 q8 -14 0 -26" stroke="#b88a5a" stroke-width="7" fill="none"/>' for i in range(4))
    return svg(b)


# ============================================================ chapter 22
def a22a():
    r = R(2201)
    b = ballroom("#ecdfba") + chandelier(480, 130, 160, 9) + chandelier(1100, 130, 160, 9)
    b += f'<path d="M0 900 L0 640 L1600 640 L1600 900Z" fill="{GOLD}" opacity=".08"/>'
    # mazurka: a young man in the first pair leaping, heel stamping
    b += f'<g transform="translate(560 770)"><g transform="rotate(-8)">' + gent(0, 0, 1.45, "#2a2a3a", "#222", HAIRD, collar=CREAM).replace("</g>", "</g>", 1) + '</g></g>'
    b += lady(710, 800, 1.35, "#c05a6a", HAIRB, "bun", arms="up") + gent(940, 790, 1.2, "#3a2a2a", "#222", HAIRB, collar=CREAM) + lady(1050, 800, 1.2, "#3a5a7a", HAIRD, "bun") + gent(300, 780, 1.1, "#2a3a3a", "#222", HAIRD, collar=CREAM) + lady(190, 790, 1.1, "#4a7a5a", "#c89a5a")
    b += "".join(f'<path d="M{x} {y} q10 -10 22 0" stroke="{GOLD}" stroke-width="5" fill="none" opacity=".5"/>' for x, y in ((480, 800), (520, 810), (470, 820)))
    # foreground: the high armchair of grandmother, with the boy peeping from behind it
    b += armchair(1360, 900, 280, 520, "#7a3a3a") + seated(1360, 790, 1.55, "#2a2a3c", HAIRG, CREAM, "#8a7aa0")
    b += f'<g transform="translate(1170 900) scale(1.5)"><path d="M-4 -150 Q-34 -140 -34 -100 L-32 0 L20 0 L20 -150Z" fill="#3a5a9a"/><circle cx="-4" cy="-170" r="24" fill="{SKIN}"/><path d="M-30 -176 Q-6 -204 22 -176 Q-6 -184 -30 -176Z" fill="{HAIRB}"/></g>'
    b += f'<rect width="1600" height="900" fill="#3a1a40" opacity=".08"/>'
    return svg(b)


FILES = {"17a_princess_drawing_room": a17a, "17b_boy_at_the_mirror": a17b,
         "18a_the_poem": a18a, "18b_prince_ivan_ivanovich": a18b, "18c_the_overheard_talk": a18c,
         "19a_the_ivins_arrive": a19a, "19b_robbers_in_the_garden": a19b, "19c_nursery_games": a19c, "19d_ilinka_on_the_floor": a19d,
         "20a_the_house_prepared": a20a, "20b_sonechka": a20b, "20c_the_lost_order": a20c,
         "21a_hunt_for_gloves": a21a, "21b_grandmothers_grip": a21b, "21c_the_quadrille": a21c,
         "22a_the_mazurka": a22a}
if __name__ == "__main__":
    for name, fn in FILES.items():
        open(f"{OUT}/{name}.svg", "w", encoding="utf-8").write(fn()); print("wrote", name)
