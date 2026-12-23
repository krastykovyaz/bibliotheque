#!/usr/bin/env python3
"""Illustrations and cover for "The Scarlet Flower" as SVG, in a soft, bright, rounded picture-book style for children:
summer greens, warm gold, rose and scarlet; friendly round faces; the Beast is a big shaggy teddy-like creature with kind eyes.
Also holds ART (name -> alt text, camera focus points, fx) which make_book_json.py uses."""
import random, math, os
OUT = "art"; os.makedirs(OUT, exist_ok=True)
SKIN, ROSE, INK, GOLD, RED, GREEN, BROWN = "#ffdcbd", "#ff9c8c", "#4a3326", "#ffd36b", "#e0364a", "#6cbf72", "#9a6a46"
FUR, FUR2, BELLY = "#c8935a", "#a4743f", "#f2d6a4"
REG = {}


def R(s): return random.Random(s)


def art(name, alt, focus, fx=None):
    def deco(fn): REG[name] = (fn, alt, focus, fx); return fn
    return deco


def svg(body, c1="#bfe9ff", c2="#fff6e6", w=1600, h=900):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}"><defs><linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">'
            f'<stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient>'
            f'<radialGradient id="glow"><stop offset="0" stop-color="#fff6c0" stop-opacity=".95"/><stop offset="1" stop-color="#ffd36b" stop-opacity="0"/></radialGradient></defs>'
            f'<rect width="{w}" height="{h}" fill="url(#sky)"/>{body}</svg>')


def sparkles(r, n, x0=0, x1=1600, y0=0, y1=900, col="#fff", kmax=20):
    s = ""
    for _ in range(n):
        x, y, k = r.uniform(x0, x1), r.uniform(y0, y1), r.uniform(8, kmax)
        s += f'<path d="M{x:.0f} {y-k:.0f} L{x+k*.28:.0f} {y-k*.28:.0f} L{x+k:.0f} {y:.0f} L{x+k*.28:.0f} {y+k*.28:.0f} L{x:.0f} {y+k:.0f} L{x-k*.28:.0f} {y+k*.28:.0f} L{x-k:.0f} {y:.0f} L{x-k*.28:.0f} {y-k*.28:.0f} Z" fill="{col}" opacity=".85"/>'
    return s


def glow(x, y, r, op=1.0): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="url(#glow)" opacity="{op}"/>'


def sun(x=1350, y=160, r=80): return glow(x, y, r * 3, .8) + f'<circle cx="{x}" cy="{y}" r="{r}" fill="#ffe27a"/>'


def cloud(x, y, s=1.0, col="#fff"):
    return (f'<g transform="translate({x} {y}) scale({s})" fill="{col}" opacity=".95"><ellipse cx="0" cy="0" rx="90" ry="38"/><ellipse cx="-50" cy="-18" rx="50" ry="40"/>'
            f'<ellipse cx="30" cy="-30" rx="62" ry="50"/></g>')


def hills(y=640, c1="#9fdc86", c2="#7cc872", c3="#bfeaa0", h=900):
    return (f'<path d="M0 {y-60} Q300 {y-140} 620 {y-50} T1250 {y-70} T1600 {y-40} V{h} H0 Z" fill="{c3}"/>'
            f'<path d="M0 {y} Q420 {y-70} 840 {y-10} T1600 {y-20} V{h} H0 Z" fill="{c1}"/>'
            f'<path d="M0 {y+110} Q500 {y+50} 950 {y+120} T1600 {y+70} V{h} H0 Z" fill="{c2}" opacity=".75"/>')


def tree(x, y, h=300, col="#58b36a", trunk=BROWN, fruit=None):
    w = h * .5
    s = f'<rect x="{x-h*.06}" y="{y-h*.5}" width="{h*.12}" height="{h*.52}" rx="{h*.05}" fill="{trunk}"/>'
    s += f'<circle cx="{x}" cy="{y-h*.7}" r="{w*.62}" fill="{col}"/><circle cx="{x-w*.45}" cy="{y-h*.55}" r="{w*.42}" fill="{col}"/><circle cx="{x+w*.45}" cy="{y-h*.58}" r="{w*.44}" fill="{col}"/>'
    s += f'<circle cx="{x-w*.1}" cy="{y-h*.82}" r="{w*.3}" fill="#fff" opacity=".13"/>'
    if fruit:
        for dx, dy in ((-.3, -.62), (.2, -.8), (.45, -.55), (-.1, -.9), (.0, -.55), (-.5, -.48)):
            s += f'<circle cx="{x+dx*w:.0f}" cy="{y+dy*h:.0f}" r="{h*.04:.0f}" fill="{fruit}"/>'
    return s


def forest(r, y=700, cols=("#3f9a5e", "#4aa968", "#2f8a52"), n=14, hmin=300, hmax=480, x0=-40, x1=1640):
    return "".join(tree(x0 + (x1 - x0) * i / n + r.randint(-25, 25), y + r.randint(-20, 40), r.randint(hmin, hmax), r.choice(cols)) for i in range(n + 1))


def flowers(r, n, x0, x1, y0, y1, cols=("#ff8fa8", "#ffd36b", "#fff", "#ff7a5a", "#b78cff")):
    s = ""
    for _ in range(n):
        x, y, k = r.uniform(x0, x1), r.uniform(y0, y1), r.uniform(6, 12)
        c = r.choice(cols)
        s += f'<path d="M{x:.0f} {y:.0f} v{k*1.8:.0f}" stroke="#3f9a5e" stroke-width="3"/>' + "".join(f'<circle cx="{x+k*.7*math.cos(a):.0f}" cy="{y+k*.7*math.sin(a):.0f}" r="{k*.5:.0f}" fill="{c}"/>' for a in (0, 1.26, 2.5, 3.77, 5.03)) + f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{k*.4:.0f}" fill="#ffe27a"/>'
    return s


def bush(x, y, s=1.0, col="#4aa968", fl=None):
    g = f'<g transform="translate({x} {y}) scale({s})"><circle cx="-50" cy="-30" r="50" fill="{col}"/><circle cx="10" cy="-50" r="62" fill="{col}"/><circle cx="64" cy="-28" r="46" fill="{col}"/><circle cx="0" cy="-24" r="50" fill="{col}"/>'
    if fl: g += "".join(f'<circle cx="{px}" cy="{py}" r="9" fill="{fl}"/>' for px, py in ((-60, -40), (-10, -80), (40, -60), (70, -30), (0, -30)))
    return g + '</g>'


def face(cx, cy, r, mood="smile"):
    e = f'<circle cx="{cx-r*.36}" cy="{cy-r*.05}" r="{r*.09}" fill="{INK}"/><circle cx="{cx+r*.36}" cy="{cy-r*.05}" r="{r*.09}" fill="{INK}"/>'
    e += f'<circle cx="{cx-r*.55}" cy="{cy+r*.22}" r="{r*.17}" fill="{ROSE}" opacity=".55"/><circle cx="{cx+r*.55}" cy="{cy+r*.22}" r="{r*.17}" fill="{ROSE}" opacity=".55"/>'
    if mood == "smile": e += f'<path d="M{cx-r*.3} {cy+r*.3} Q{cx} {cy+r*.6} {cx+r*.3} {cy+r*.3}" stroke="{INK}" stroke-width="{r*.08}" fill="none" stroke-linecap="round"/>'
    elif mood == "sad":
        e += f'<path d="M{cx-r*.25} {cy+r*.5} Q{cx} {cy+r*.3} {cx+r*.25} {cy+r*.5}" stroke="{INK}" stroke-width="{r*.08}" fill="none" stroke-linecap="round"/>'
        e += f'<path d="M{cx-r*.5} {cy-r*.22} Q{cx-r*.36} {cy-r*.34} {cx-r*.2} {cy-r*.3} M{cx+r*.5} {cy-r*.22} Q{cx+r*.36} {cy-r*.34} {cx+r*.2} {cy-r*.3}" stroke="{INK}" stroke-width="{r*.06}" fill="none" stroke-linecap="round"/>'
        e += f'<path d="M{cx-r*.36} {cy+r*.1} q-6 {r*.3} 0 {r*.38}" stroke="#7ac0ee" stroke-width="{r*.07}" fill="none" stroke-linecap="round"/>'
    elif mood == "open": e += f'<ellipse cx="{cx}" cy="{cy+r*.42}" rx="{r*.2}" ry="{r*.24}" fill="#b04a3a"/>'
    elif mood == "sleep":
        e = f'<path d="M{cx-r*.5} {cy} Q{cx-r*.36} {cy+r*.12} {cx-r*.2} {cy} M{cx+r*.2} {cy} Q{cx+r*.36} {cy+r*.12} {cx+r*.5} {cy}" stroke="{INK}" stroke-width="{r*.07}" fill="none" stroke-linecap="round"/>'
        e += f'<circle cx="{cx-r*.55}" cy="{cy+r*.22}" r="{r*.17}" fill="{ROSE}" opacity=".55"/><circle cx="{cx+r*.55}" cy="{cy+r*.22}" r="{r*.17}" fill="{ROSE}" opacity=".55"/><path d="M{cx-r*.2} {cy+r*.45} Q{cx} {cy+r*.55} {cx+r*.2} {cy+r*.45}" stroke="{INK}" stroke-width="{r*.07}" fill="none" stroke-linecap="round"/>'
    elif mood == "cross":
        e += f'<path d="M{cx-r*.25} {cy+r*.5} Q{cx} {cy+r*.35} {cx+r*.25} {cy+r*.5}" stroke="{INK}" stroke-width="{r*.08}" fill="none" stroke-linecap="round"/><path d="M{cx-r*.5} {cy-r*.3} L{cx-r*.2} {cy-r*.2} M{cx+r*.5} {cy-r*.3} L{cx+r*.2} {cy-r*.2}" stroke="{INK}" stroke-width="{r*.07}" stroke-linecap="round"/>'
    return e


def girl(x, y, s=1.0, dress=RED, blouse="#fff6e6", hair="#6a3f24", lh=(-55, -70), rh=(55, -70), mood="smile", hold="", flip=1, kok="#ffd36b", sit=False):
    """A girl in a sarafan and a kokoshnik (headdress), feet at (x, y), about 290 units tall."""
    g = f'<g transform="translate({x} {y}) scale({s*flip} {s})">'
    g += f'<ellipse cx="0" cy="4" rx="74" ry="12" fill="#000" opacity=".08"/>'
    g += f'<rect x="-26" y="-48" width="20" height="46" rx="9" fill="#7a4a3a"/><rect x="6" y="-48" width="20" height="46" rx="9" fill="#7a4a3a"/>'
    g += f'<path d="M-30 -150 L{lh[0]} {lh[1]}" stroke="{blouse}" stroke-width="22" stroke-linecap="round"/><circle cx="{lh[0]}" cy="{lh[1]}" r="12" fill="{SKIN}"/>'
    g += f'<path d="M-46 -150 Q0 -176 46 -150 L76 -34 Q0 -8 -76 -34 Z" fill="{dress}"/><path d="M-60 -64 Q0 -42 60 -64" stroke="#fff" stroke-width="7" fill="none" opacity=".8"/>'
    g += f'<path d="M-30 -148 Q0 -160 30 -148 L26 -108 Q0 -98 -26 -108 Z" fill="{blouse}"/>'
    g += f'<path d="M30 -150 L{rh[0]} {rh[1]}" stroke="{blouse}" stroke-width="22" stroke-linecap="round"/><circle cx="{rh[0]}" cy="{rh[1]}" r="12" fill="{SKIN}"/>'
    g += hold
    g += f'<rect x="-10" y="-176" width="20" height="30" fill="{SKIN}"/><path d="M-46 -200 Q-60 -130 -44 -96" stroke="{hair}" stroke-width="20" fill="none" stroke-linecap="round"/><circle cx="-44" cy="-94" r="10" fill="{RED}"/>'
    g += f'<circle cx="0" cy="-212" r="48" fill="{SKIN}"/><path d="M-50 -214 Q-48 -266 0 -264 Q48 -266 50 -214 Q30 -242 0 -240 Q-30 -242 -50 -214 Z" fill="{hair}"/>'
    g += f'<path d="M-46 -240 Q0 -300 46 -240 L40 -226 Q0 -270 -40 -226 Z" fill="{kok}"/>' + "".join(f'<circle cx="{px}" cy="{py}" r="5" fill="#fff"/>' for px, py in ((-26, -254), (0, -266), (26, -254)))
    g += face(0, -208, 48, mood)
    return g + '</g>'


def man(x, y, s=1.0, coat="#3f7fb5", old=True, mood="smile", lh=(-92, -110), rh=(92, -110), hold="", flip=1, crown=False, hat="#8a5a3a", beard="#d8d2c4", hair="#8a5a3a"):
    """The merchant (old, grey beard, fur cap) or the prince (young, crown), feet at (x, y), about 380 units tall."""
    g = f'<g transform="translate({x} {y}) scale({s*flip} {s})">'
    g += f'<ellipse cx="0" cy="6" rx="100" ry="14" fill="#000" opacity=".09"/>'
    g += f'<rect x="-40" y="-60" width="32" height="62" rx="12" fill="#5a3a2a"/><rect x="8" y="-60" width="32" height="62" rx="12" fill="#5a3a2a"/>'
    g += f'<path d="M-62 -250 L{lh[0]} {lh[1]}" stroke="{coat}" stroke-width="36" stroke-linecap="round"/><circle cx="{lh[0]}" cy="{lh[1]}" r="19" fill="{SKIN}"/>'
    g += f'<path d="M-78 -262 Q0 -296 78 -262 L108 -34 Q0 -6 -108 -34 Z" fill="{coat}"/><path d="M-102 -80 Q0 -52 102 -80" stroke="#fff" stroke-width="9" fill="none" opacity=".35"/>'
    g += f'<rect x="-98" y="-150" width="196" height="16" fill="#e0364a" opacity=".9"/><rect x="-14" y="-156" width="28" height="28" rx="6" fill="{GOLD}"/>'
    g += f'<path d="M0 -262 V-40" stroke="#fff" stroke-width="5" opacity=".35"/>'
    g += f'<path d="M62 -250 L{rh[0]} {rh[1]}" stroke="{coat}" stroke-width="36" stroke-linecap="round"/><circle cx="{rh[0]}" cy="{rh[1]}" r="19" fill="{SKIN}"/>'
    g += hold
    g += f'<rect x="-14" y="-296" width="28" height="40" fill="{SKIN}"/><circle cx="0" cy="-334" r="56" fill="{SKIN}"/>'
    if old:
        g += f'<path d="M-56 -330 Q-70 -250 -30 -232 Q0 -218 30 -232 Q70 -250 56 -330 Q40 -290 0 -286 Q-40 -290 -56 -330 Z" fill="{beard}"/>'
        g += f'<path d="M-46 -392 Q0 -440 46 -392 Q40 -370 0 -376 Q-40 -370 -46 -392 Z" fill="{hat}"/><ellipse cx="0" cy="-388" rx="62" ry="20" fill="#b58a62"/>'
        g += f'<path d="M-42 -352 Q-28 -362 -14 -352 M14 -352 Q28 -362 42 -352" stroke="{beard}" stroke-width="9" fill="none" stroke-linecap="round"/>'
    else:
        g += f'<path d="M-58 -336 Q-60 -400 0 -402 Q60 -400 58 -336 Q40 -370 0 -372 Q-40 -370 -58 -336 Z" fill="{hair}"/><circle cx="-46" cy="-374" r="14" fill="{hair}"/><circle cx="46" cy="-374" r="14" fill="{hair}"/>'
    if crown:
        g += f'<path d="M-44 -392 L-44 -440 L-22 -414 L0 -450 L22 -414 L44 -440 L44 -392 Z" fill="{GOLD}" stroke="#e0a020" stroke-width="4"/>' + "".join(f'<circle cx="{px}" cy="{py}" r="6" fill="{c}"/>' for px, py, c in ((-44, -440, RED), (0, -450, "#5ab0ff"), (44, -440, RED)))
    if mood == "sleep": g += f'<path d="M-30 -338 Q-20 -330 -10 -338 M10 -338 Q20 -330 30 -338" stroke="{INK}" stroke-width="5" fill="none" stroke-linecap="round"/>'
    elif mood == "sad": g += f'<circle cx="-22" cy="-338" r="5.5" fill="{INK}"/><circle cx="22" cy="-338" r="5.5" fill="{INK}"/><path d="M-36 -354 Q-24 -364 -12 -358 M36 -354 Q24 -364 12 -358" stroke="{INK}" stroke-width="4" fill="none" stroke-linecap="round"/>'
    else: g += f'<circle cx="-22" cy="-338" r="5.5" fill="{INK}"/><circle cx="22" cy="-338" r="5.5" fill="{INK}"/>'
    g += f'<circle cx="0" cy="-322" r="12" fill="{ROSE}"/><circle cx="-38" cy="-322" r="11" fill="{ROSE}" opacity=".5"/><circle cx="38" cy="-322" r="11" fill="{ROSE}" opacity=".5"/>'
    if mood == "open": g += f'<ellipse cx="0" cy="-296" rx="14" ry="12" fill="#b04a3a"/>'
    elif mood == "sad": g += f'<path d="M-16 -292 Q0 -304 16 -292" stroke="{INK}" stroke-width="5" fill="none" stroke-linecap="round"/>'
    else: g += f'<path d="M-18 -300 Q0 -282 18 -300" stroke="{INK}" stroke-width="5" fill="none" stroke-linecap="round"/>'
    return g + '</g>'


def beast(x, y, s=1.0, mood="smile", lh=(-125, -150), rh=(125, -150), hold="", flip=1, tusks=True):
    """The Beast of the forest: a big shaggy teddy-bear-like creature with a hump, little ivory tusks and big gentle eyes. Feet at (x, y), about 470 tall."""
    g = f'<g transform="translate({x} {y}) scale({s*flip} {s})">'
    g += f'<ellipse cx="0" cy="8" rx="140" ry="18" fill="#000" opacity=".1"/>'
    g += f'<circle cx="-92" cy="-300" r="78" fill="{FUR2}"/>'
    g += f'<rect x="-86" y="-110" width="58" height="110" rx="24" fill="{FUR2}"/><rect x="28" y="-110" width="58" height="110" rx="24" fill="{FUR2}"/>'
    g += f'<rect x="-92" y="-30" width="70" height="32" rx="14" fill="#5a3a2a"/><rect x="22" y="-30" width="70" height="32" rx="14" fill="#5a3a2a"/>'
    g += f'<path d="M-92 -270 L{lh[0]} {lh[1]}" stroke="{FUR}" stroke-width="58" stroke-linecap="round"/><circle cx="{lh[0]}" cy="{lh[1]}" r="34" fill="{FUR2}"/>'
    g += f'<ellipse cx="0" cy="-200" rx="140" ry="140" fill="{FUR}"/><ellipse cx="4" cy="-186" rx="88" ry="98" fill="{BELLY}"/>'
    g += "".join(f'<circle cx="{140*math.cos(a):.0f}" cy="{-200+140*math.sin(a):.0f}" r="26" fill="{FUR}"/>' for a in (0.3, 0.9, 1.5, 2.1, 2.7, 3.3, 3.9, 4.5, 5.1, 5.7))
    g += f'<path d="M92 -270 L{rh[0]} {rh[1]}" stroke="{FUR}" stroke-width="58" stroke-linecap="round"/><circle cx="{rh[0]}" cy="{rh[1]}" r="34" fill="{FUR2}"/>'
    g += "".join(f'<circle cx="{px+dx}" cy="{py-14}" r="5" fill="#fff6e6"/>' for (px, py) in (lh, rh) for dx in (-14, 0, 14))
    g += hold
    g += f'<ellipse cx="0" cy="-360" rx="112" ry="94" fill="{FUR}"/>' + "".join(f'<circle cx="{px}" cy="{py}" r="34" fill="{FUR}"/>' for px, py in ((-80, -430), (-30, -450), (30, -450), (80, -430), (-108, -370), (108, -370)))
    g += f'<circle cx="-92" cy="-420" r="32" fill="{FUR2}"/><circle cx="92" cy="-420" r="32" fill="{FUR2}"/><circle cx="-92" cy="-420" r="17" fill="{ROSE}"/><circle cx="92" cy="-420" r="17" fill="{ROSE}"/>'
    g += f'<path d="M-52 -438 Q-70 -490 -34 -500 Q-52 -470 -34 -440 Z M52 -438 Q70 -490 34 -500 Q52 -470 34 -440 Z" fill="#f4ecd8"/>'
    g += f'<ellipse cx="0" cy="-334" rx="64" ry="48" fill="{BELLY}"/><ellipse cx="0" cy="-352" rx="22" ry="15" fill="#5a3a2a"/><circle cx="-6" cy="-356" r="5" fill="#fff" opacity=".6"/>'
    if mood == "sleep":
        g += f'<path d="M-66 -378 Q-46 -362 -26 -378 M26 -378 Q46 -362 66 -378" stroke="{INK}" stroke-width="7" fill="none" stroke-linecap="round"/>'
    else:
        g += f'<ellipse cx="-46" cy="-380" rx="20" ry="22" fill="#2e2018"/><ellipse cx="46" cy="-380" rx="20" ry="22" fill="#2e2018"/><circle cx="-40" cy="-388" r="7" fill="#fff"/><circle cx="52" cy="-388" r="7" fill="#fff"/><circle cx="-54" cy="-372" r="3.5" fill="#fff"/><circle cx="38" cy="-372" r="3.5" fill="#fff"/>'
    if mood == "frown": g += f'<path d="M-76 -412 Q-52 -404 -24 -398 M76 -412 Q52 -404 24 -398" stroke="{FUR2}" stroke-width="10" fill="none" stroke-linecap="round"/>'
    elif mood in ("sad", "sleep"): g += f'<path d="M-76 -392 Q-52 -410 -22 -420 M76 -392 Q52 -410 22 -420" stroke="{FUR2}" stroke-width="9" fill="none" stroke-linecap="round"/>'
    g += f'<circle cx="-78" cy="-336" r="15" fill="{ROSE}" opacity=".5"/><circle cx="78" cy="-336" r="15" fill="{ROSE}" opacity=".5"/>'
    if mood in ("sad", "frown"): g += f'<path d="M-16 -316 Q0 -324 16 -316" stroke="{INK}" stroke-width="6" fill="none" stroke-linecap="round"/><path d="M-62 -360 q-8 26 0 40" stroke="#7ac0ee" stroke-width="8" fill="none" stroke-linecap="round"/>'
    elif mood == "sleep": g += f'<path d="M-18 -318 Q0 -308 18 -318" stroke="{INK}" stroke-width="6" fill="none" stroke-linecap="round"/>'
    else: g += f'<path d="M-30 -324 Q0 -296 30 -324" stroke="{INK}" stroke-width="6" fill="none" stroke-linecap="round"/>'
    if tusks and mood in ("smile",): g += f'<path d="M-26 -312 L-34 -338 L-16 -318 Z M26 -312 L34 -338 L16 -318 Z" fill="#f4ecd8" stroke="#d8c8a8" stroke-width="2"/>'
    return g + '</g>'


def little(x, y, s=1.0, col="#8fc7a0"):
    """A small round woodland creature with big eyes (the Beast's helpers)."""
    return (f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="0" cy="-34" rx="44" ry="40" fill="{col}"/><circle cx="-24" cy="-68" r="13" fill="{col}"/><circle cx="24" cy="-68" r="13" fill="{col}"/>'
            f'<circle cx="-14" cy="-40" r="10" fill="#fff"/><circle cx="14" cy="-40" r="10" fill="#fff"/><circle cx="-12" cy="-39" r="5" fill="{INK}"/><circle cx="16" cy="-39" r="5" fill="{INK}"/>'
            f'<path d="M-9 -22 Q0 -14 9 -22" stroke="{INK}" stroke-width="3" fill="none" stroke-linecap="round"/></g>')


def flower(x, y, s=1.0, shine=True):
    """The scarlet flower on its stem."""
    g = f'<g transform="translate({x} {y}) scale({s})">'
    if shine: g += glow(0, -150, 150, .9)
    g += f'<path d="M0 0 Q-10 -80 0 -150" stroke="#3f9a5e" stroke-width="9" fill="none" stroke-linecap="round"/><path d="M0 -30 Q-60 -60 -70 -20 Q-30 -20 0 -30 Z M0 -70 Q50 -110 66 -70 Q30 -60 0 -70 Z" fill="#58b36a"/>'
    for a in range(6):
        ang = a * 60 - 90
        g += f'<ellipse cx="0" cy="-34" rx="22" ry="44" fill="{RED}" transform="translate(0 -150) rotate({ang}) " />'
    g += f'<circle cx="0" cy="-150" r="22" fill="#ffb02e"/><circle cx="0" cy="-150" r="10" fill="#fff2b0"/>'
    return g + '</g>'


def jug(x, y, s=1.0, with_flower=True):
    g = f'<g transform="translate({x} {y}) scale({s})"><path d="M-34 0 Q-50 -60 -22 -90 H22 Q50 -60 34 0 Z" fill="#ffd36b" stroke="#e0a020" stroke-width="5"/><path d="M34 -66 Q70 -66 60 -30 Q56 -16 36 -20" stroke="#e0a020" stroke-width="8" fill="none"/>'
    if with_flower: g += flower(0, -86, .5, True)
    return g + '</g>'


def crown(x, y, s=1.0):
    g = f'<g transform="translate({x} {y}) scale({s})">' + glow(0, -40, 120, .8)
    g += f'<path d="M-70 0 L-70 -70 L-35 -35 L0 -95 L35 -35 L70 -70 L70 0 Z" fill="{GOLD}" stroke="#e0a020" stroke-width="6" stroke-linejoin="round"/>'
    g += "".join(f'<circle cx="{px}" cy="{py}" r="9" fill="{c}"/>' for px, py, c in ((-70, -72, RED), (0, -97, "#5ab0ff"), (70, -72, RED), (-34, -16, "#6cd890"), (34, -16, "#c78cff")))
    return g + '</g>'


def mirror(x, y, s=1.0):
    g = f'<g transform="translate({x} {y}) scale({s})">' + glow(0, -90, 130, .7)
    g += f'<ellipse cx="0" cy="-90" rx="62" ry="82" fill="#d8f2ff" stroke="#9ad0f0" stroke-width="10"/><ellipse cx="0" cy="-90" rx="50" ry="70" fill="#f4fcff"/><path d="M-26 -130 Q-12 -150 8 -146" stroke="#fff" stroke-width="9" fill="none" stroke-linecap="round" opacity=".9"/>'
    g += f'<rect x="-10" y="-8" width="20" height="40" rx="8" fill="#9ad0f0"/><path d="M-30 32 H30" stroke="#9ad0f0" stroke-width="10" stroke-linecap="round"/>'
    return g + '</g>'


def ring(x, y, s=1.0):
    return (f'<g transform="translate({x} {y}) scale({s})">' + glow(0, 0, 70, .9) + f'<circle cx="0" cy="0" r="26" fill="none" stroke="{GOLD}" stroke-width="12"/><circle cx="0" cy="0" r="26" fill="none" stroke="#e0a020" stroke-width="3"/><circle cx="0" cy="-30" r="11" fill="#ff5a7a"/></g>')


def notes(r, n, x0, x1, y0, y1, col="#ffb02e"):
    return "".join(f'<text x="{r.uniform(x0, x1):.0f}" y="{r.uniform(y0, y1):.0f}" font-size="{r.randint(38, 64)}" fill="{col}" opacity=".85" font-family="Georgia, serif">{r.choice(["♪", "♫"])}</text>' for _ in range(n))


def bubble(x, y, w=300, h=250, tail=(0, 0)):
    return (f'<g opacity=".97"><ellipse cx="{x}" cy="{y}" rx="{w/2}" ry="{h/2}" fill="#fff"/><circle cx="{x+tail[0]*.35}" cy="{y+h/2+tail[1]*.2}" r="20" fill="#fff"/><circle cx="{x+tail[0]*.7}" cy="{y+h/2+tail[1]*.55}" r="12" fill="#fff"/><circle cx="{x+tail[0]}" cy="{y+h/2+tail[1]}" r="7" fill="#fff"/></g>')


def room(wall="#ffe9c9", floor="#d99a5e", y=690, window=True, wx=1160):
    b = f'<rect width="1600" height="900" fill="{wall}"/><rect y="{y}" width="1600" height="{900-y}" fill="{floor}"/><path d="M0 {y} H1600" stroke="#b07a42" stroke-width="10"/>'
    b += "".join(f'<path d="M{x} {y} L{x-60} 900" stroke="#b97a40" stroke-width="4" opacity=".4"/>' for x in range(100, 1700, 200))
    if window: b += f'<rect x="{wx}" y="150" width="300" height="320" rx="150" fill="#bfe9ff" stroke="#9a6a46" stroke-width="16"/><path d="M{wx+150} 150 V470 M{wx} 320 H{wx+300}" stroke="#9a6a46" stroke-width="10"/>' + cloud(wx + 90, 250, .5)
    return b


def hall(c="#fdf6ea", f="#e8d8b8"):
    b = f'<rect width="1600" height="900" fill="{c}"/><rect y="700" width="1600" height="200" fill="{f}"/><path d="M0 700 H1600" stroke="#d8c8a8" stroke-width="8"/>'
    for x in (140, 560, 1040, 1460):
        b += f'<rect x="{x-40}" y="60" width="80" height="640" fill="#fff" stroke="#e6d8bc" stroke-width="6"/><rect x="{x-56}" y="60" width="112" height="30" rx="8" fill="{GOLD}"/><rect x="{x-56}" y="680" width="112" height="30" rx="8" fill="{GOLD}"/>'
    return b


def palace(x, y, s=1.0, lit=True):
    g = f'<g transform="translate({x} {y}) scale({s})">' + (glow(0, -300, 520, .8) if lit else "")
    g += f'<rect x="-330" y="-300" width="660" height="300" rx="14" fill="#fff3c8"/><rect x="-330" y="-300" width="660" height="22" fill="{GOLD}"/>'
    for cx, w, h in ((-250, 130, 150), (250, 130, 150), (0, 200, 260)):
        g += f'<rect x="{cx-w/2}" y="{-300-h}" width="{w}" height="{h+10}" rx="10" fill="#fff8dc"/><path d="M{cx-w/2-10} {-300-h} Q{cx} {-300-h-w*.95} {cx+w/2+10} {-300-h} Z" fill="{GOLD}" stroke="#e0a020" stroke-width="5"/><circle cx="{cx}" cy="{-300-h-w*.78}" r="9" fill="{RED}"/>'
    for wx in (-250, -150, 150, 250, -60, 60):
        g += f'<rect x="{wx-22}" y="-250" width="44" height="90" rx="22" fill="#ffe27a"/><rect x="{wx-22}" y="-250" width="44" height="90" rx="22" fill="none" stroke="#e0a020" stroke-width="4"/>'
    g += f'<rect x="-50" y="-170" width="100" height="170" rx="50" fill="#ffd36b" stroke="#e0a020" stroke-width="6"/><rect x="-14" y="-420" width="28" height="60" rx="8" fill="#ffe27a"/>'
    g += "".join(f'<rect x="{-330+i*66}" y="-30" width="48" height="30" fill="{GOLD}" opacity=".5"/>' for i in range(10))
    g += f'<path d="M-130 0 L-100 40 H100 L130 0 Z" fill="#fff" opacity=".8"/>'
    return g + '</g>'


def fountain(x, y, s=1.0, jets=True):
    g = f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="0" cy="0" rx="120" ry="30" fill="#e9f4ff" stroke="#bcd8ee" stroke-width="8"/><ellipse cx="0" cy="-6" rx="96" ry="22" fill="#8fd0f4"/><rect x="-14" y="-110" width="28" height="104" rx="10" fill="#e9f4ff"/><ellipse cx="0" cy="-110" rx="50" ry="14" fill="#e9f4ff" stroke="#bcd8ee" stroke-width="6"/>'
    if jets:
        g += f'<path d="M0 -118 Q-10 -230 -70 -200 M0 -118 Q0 -250 0 -250 M0 -118 Q10 -230 70 -200" stroke="#bfe9ff" stroke-width="10" fill="none" stroke-linecap="round" opacity=".9"/>' + "".join(f'<circle cx="{dx}" cy="{dy}" r="7" fill="#e6f6ff"/>' for dx, dy in ((-74, -190), (-52, -214), (0, -258), (54, -214), (76, -190)))
    return g + '</g>'


def arbor(x, y, s=1.0):
    g = f'<g transform="translate({x} {y}) scale({s})"><path d="M-170 0 V-250 Q-170 -400 0 -400 Q170 -400 170 -250 V0" stroke="#8a5a3a" stroke-width="22" fill="none"/>'
    g += "".join(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{c}"/>' for cx, cy, r, c in ((-170, -100, 44, "#58b36a"), (-174, -230, 46, "#4aa968"), (-120, -350, 50, "#58b36a"), (0, -400, 58, "#4aa968"), (120, -350, 50, "#58b36a"), (174, -230, 46, "#4aa968"), (170, -100, 44, "#58b36a")))
    g += "".join(f'<circle cx="{cx}" cy="{cy}" r="12" fill="{c}"/>' for cx, cy, c in ((-170, -160, "#ff8fa8"), (-130, -360, "#fff"), (-40, -410, "#ff8fa8"), (60, -400, "#ffd36b"), (150, -320, "#ff8fa8"), (172, -180, "#fff")))
    g += f'<rect x="-120" y="-60" width="240" height="30" rx="12" fill="#b47ad8"/><rect x="-110" y="-30" width="20" height="30" fill="#8a5a3a"/><rect x="90" y="-30" width="20" height="30" fill="#8a5a3a"/>'
    return g + '</g>'


def bed(x, y, s=1.0, curtain=True):
    g = f'<g transform="translate({x} {y}) scale({s})"><rect x="-230" y="-150" width="460" height="130" rx="22" fill="{GOLD}" stroke="#e0a020" stroke-width="6"/><rect x="-220" y="-20" width="30" height="50" rx="8" fill="#cfeaff"/><rect x="190" y="-20" width="30" height="50" rx="8" fill="#cfeaff"/>'
    g += f'<rect x="-210" y="-200" width="420" height="90" rx="40" fill="#fff"/><rect x="-200" y="-190" width="140" height="60" rx="30" fill="#ffe8ee"/>'
    if curtain: g += f'<path d="M-250 -150 V-420 H250 V-150" stroke="{GOLD}" stroke-width="14" fill="none"/><path d="M-250 -420 Q-170 -300 -250 -150 M250 -420 Q170 -300 250 -150" stroke="#e8f0ff" stroke-width="40" fill="none" stroke-linecap="round" opacity=".8"/>' + "".join(f'<circle cx="{px}" cy="{py}" r="8" fill="#fff" stroke="#d8d8e8"/>' for px, py in ((-250, -150), (250, -150)))
    return g + '</g>'


def table(x, y, s=1.0, food=True):
    g = f'<g transform="translate({x} {y}) scale({s})"><rect x="-300" y="-190" width="600" height="26" rx="12" fill="{GOLD}" stroke="#e0a020" stroke-width="5"/><rect x="-270" y="-164" width="30" height="164" fill="#e0a020"/><rect x="240" y="-164" width="30" height="164" fill="#e0a020"/><path d="M-290 -164 Q0 -110 290 -164 L270 -130 Q0 -80 -270 -130 Z" fill="#fff" opacity=".9"/>'
    if food:
        for px, c in ((-210, "#ff9c8c"), (-70, "#ffd36b"), (70, "#8fd0f4"), (210, "#c78cff")):
            g += f'<ellipse cx="{px}" cy="-196" rx="56" ry="14" fill="#fff" stroke="#e0a020" stroke-width="4"/><ellipse cx="{px}" cy="-216" rx="36" ry="24" fill="{c}"/>'
        g += f'<path d="M-24 -200 V-250 Q0 -280 24 -250 V-200 Z" fill="#8fd0f4" stroke="#e0a020" stroke-width="4"/>'
    return g + '</g>'


def clock(x, y, s=1.0, hands=(0, 40)):
    g = f'<g transform="translate({x} {y}) scale({s})"><circle cx="0" cy="0" r="120" fill="#fff" stroke="#b47a42" stroke-width="16"/>'
    g += "".join(f'<path d="M{108*math.sin(a*.5236):.0f} {-108*math.cos(a*.5236):.0f} L{92*math.sin(a*.5236):.0f} {-92*math.cos(a*.5236):.0f}" stroke="{INK}" stroke-width="6" stroke-linecap="round"/>' for a in range(12))
    g += f'<path d="M0 0 L{60*math.sin(hands[0]*.0175):.0f} {-60*math.cos(hands[0]*.0175):.0f}" stroke="{INK}" stroke-width="10" stroke-linecap="round"/><path d="M0 0 L{88*math.sin(hands[1]*.0175):.0f} {-88*math.cos(hands[1]*.0175):.0f}" stroke="{RED}" stroke-width="7" stroke-linecap="round"/><circle cx="0" cy="0" r="9" fill="{INK}"/>'
    return g + '</g>'


def house(x, y, w=520, h=300, s=1.0):
    """The merchant's carved wooden house."""
    g = f'<g transform="translate({x} {y}) scale({s})"><rect x="0" y="{-h}" width="{w}" height="{h}" rx="14" fill="#e0a05a"/>'
    g += "".join(f'<path d="M0 {-h+i*38} H{w}" stroke="#c88a46" stroke-width="4"/>' for i in range(1, 8))
    g += f'<path d="M-40 {-h+20} L{w/2} {-h-170} L{w+40} {-h+20} Z" fill="#c8523a"/><path d="M-40 {-h+20} L{w/2} {-h-170} L{w+40} {-h+20}" stroke="#a83a2a" stroke-width="10" fill="none"/>'
    g += f'<circle cx="{w/2}" cy="{-h-60}" r="30" fill="#ffd36b" stroke="#7a4a2a" stroke-width="6"/>'
    for wx in (w * .1, w * .66):
        g += f'<rect x="{wx}" y="{-h*.78}" width="{w*.24}" height="{h*.42}" rx="10" fill="#bfe9ff" stroke="#fff" stroke-width="10"/><path d="M{wx+w*.12} {-h*.78} V{-h*.36} M{wx} {-h*.57} H{wx+w*.24}" stroke="#fff" stroke-width="6"/>'
    g += f'<rect x="{w*.42}" y="{-h*.55}" width="{w*.16}" height="{h*.55}" rx="14" fill="#8a4a2a"/><circle cx="{w*.55}" cy="{-h*.28}" r="6" fill="{GOLD}"/>'
    return g + '</g>'


def ship(x, y, s=1.0):
    g = f'<g transform="translate({x} {y}) scale({s})"><path d="M-200 -40 H200 L150 50 H-150 Z" fill="#b8693a"/><path d="M-200 -40 H200" stroke="#7a4a2a" stroke-width="12"/><rect x="-6" y="-360" width="12" height="320" fill="#7a4a2a"/>'
    g += f'<path d="M12 -350 Q150 -270 130 -90 H12 Z" fill="#fff6e6" stroke="#e8d8b8" stroke-width="5"/><path d="M-12 -330 Q-110 -240 -100 -100 H-12 Z" fill="#fffdf6" stroke="#e8d8b8" stroke-width="5"/><path d="M0 -360 L70 -392 L0 -420 Z" fill="{RED}"/>'
    g += "".join(f'<circle cx="{cx}" cy="0" r="12" fill="#ffe27a" stroke="#7a4a2a" stroke-width="4"/>' for cx in (-110, -50, 10, 70, 130))
    return g + '</g>'


def sea(y=560, c1="#6cc4f0", c2="#3f9ad8"):
    b = f'<rect y="{y}" width="1600" height="{900-y}" fill="{c1}"/>'
    for i, yy in enumerate(range(y + 30, 900, 70)):
        b += f'<path d="M0 {yy} ' + "".join(f'q40 -26 80 0 t80 0 ' for _ in range(10)) + f'" stroke="{"#fff" if i%2 else c2}" stroke-width="8" fill="none" opacity=".6" transform="translate({-40*(i%2)} 0)"/>'
    return b


def chest(x, y, s=1.0, open_=True):
    g = f'<g transform="translate({x} {y}) scale({s})"><rect x="-120" y="-90" width="240" height="90" rx="12" fill="#a8683a"/><rect x="-120" y="-90" width="240" height="18" fill="#7a4a2a"/><rect x="-14" y="-70" width="28" height="30" rx="6" fill="{GOLD}"/>'
    g += f'<path d="M-120 -90 Q-116 -170 0 -176 Q116 -170 120 -90 Z" fill="#b8784a" transform="rotate(-18 120 -90)"/>' if open_ else ""
    g += f'<ellipse cx="0" cy="-92" rx="100" ry="12" fill="{GOLD}"/>' + "".join(f'<circle cx="{px}" cy="-102" r="14" fill="#ffe27a" stroke="#e0a020" stroke-width="3"/>' for px in (-60, -20, 25, 65))
    return g + '</g>'


def guards(x, y):
    return ""


# ------------------------------------------------------------------------------------------------------ the pictures
SUM = ("#9fdcff", "#fff4d8")


@art("1_house", "The merchant stands with his three daughters in front of their carved wooden house on a sunny summer day",
     [[.4, .6], [.72, .6], [.58, .78]], "leaves")
def a1():
    r = R(1); b = sun() + cloud(260, 150, 1.2) + cloud(820, 100, 1.0) + hills(650)
    b += tree(120, 700, 420, "#58b36a", fruit="#ff7a5a") + tree(1540, 690, 380, "#4aa968") + house(1010, 720, 470, 270)
    b += flowers(r, 30, 60, 1500, 740, 880)
    b += man(430, 800, 1.0, coat="#3f7fb5", lh=(-92, -100), rh=(92, -150))
    b += girl(640, 830, .95, "#8f6ad8", hair="#3a2a2a") + girl(790, 850, .95, "#2fa5a0", hair="#7a4a24") + girl(940, 865, 1.0, RED, hair="#6a3f24")
    return svg(b, *SUM)


def asking(girl_fn_args, thing, bx):
    b = room()
    b += man(1100, 840, 1.0, coat="#3f7fb5", flip=-1, mood="smile", lh=(-92, -90), rh=(92, -150)) + girl(*girl_fn_args[0][0], **girl_fn_args[0][1])
    b += bubble(bx, 250, 360, 290, (-80, 120)) + thing
    return b


@art("2_crown", "The eldest daughter in a purple dress asks her father for a golden crown that shines in the dark, drawn in a thought bubble",
     [[.3, .3], [.6, .75], [.75, .75]])
def a2():
    b = asking([((520, 850, 1.1, "#8f6ad8"), dict(hair="#3a2a2a", lh=(-60, -150), rh=(60, -110)))], crown(430, 340, 1.6), 430)
    return svg(b + sparkles(R(2), 14, 260, 600, 80, 420, "#ffe27a"), "#ffe9c9", "#ffe9c9")


@art("3_mirror", "The middle daughter in a teal dress asks for a crystal mirror in which she can see all the beauty under the sky, drawn in a thought bubble",
     [[.3, .3], [.6, .75], [.75, .75]])
def a3():
    b = asking([((520, 850, 1.1, "#2fa5a0"), dict(hair="#7a4a24", lh=(-60, -150), rh=(60, -110)))], mirror(430, 400, 1.6), 430)
    return svg(b + sparkles(R(3), 14, 260, 600, 80, 420, "#bfe9ff"), "#ffe9c9", "#ffe9c9")


@art("4_flower_ask", "The youngest daughter in a scarlet dress asks her father for a little scarlet flower, drawn glowing in a thought bubble",
     [[.3, .3], [.6, .75], [.75, .75]])
def a4():
    b = asking([((520, 850, 1.1, RED), dict(hair="#6a3f24", lh=(-60, -150), rh=(60, -110)))], flower(430, 400, 1.15), 430)
    return svg(b + sparkles(R(4), 14, 260, 600, 80, 420, "#ffb0b8"), "#ffe9c9", "#ffe9c9")


@art("5_ship", "The merchant sails over the blue sea on a big ship with white sails, under gulls and a bright sun",
     [[.5, .55], [.3, .8], [.8, .3]], "leaves")
def a5():
    r = R(5); b = sun(1300, 150) + cloud(300, 170, 1.3) + cloud(900, 120, .9) + sea(540)
    b += ship(800, 700, 1.5) + man(790, 650, .36, lh=(-92, -100), rh=(92, -170))
    b += "".join(f'<path d="M{gx} {gy} q18 -22 36 0 q18 -22 36 0" stroke="#fff" stroke-width="5" fill="none" stroke-linecap="round"/>' for gx, gy in ((250, 330), (1100, 260), (1240, 360), (460, 240)))
    return svg(b, "#9fdcff", "#e8f8ff")


@art("6_market", "At a market in a far country the merchant holds the golden crown and the crystal mirror, but cannot find the scarlet flower among the stalls",
     [[.35, .6], [.75, .5], [.55, .85]])
def a6():
    r = R(6); b = sun(200, 130, 60) + hills(700, "#e8d49a", "#d8c07a", "#f4e6b8")
    for i, (ax, c1, c2) in enumerate(((1100, "#e0564a", "#fff"), (1420, "#3f9ad8", "#fff"))):
        b += f'<rect x="{ax-140}" y="150" width="280" height="30" fill="{c1}"/>' + "".join(f'<path d="M{ax-140+j*56} 180 q28 40 56 0 Z" fill="{c1 if j%2 else c2}"/>' for j in range(5))
        b += f'<rect x="{ax-130}" y="180" width="12" height="520" fill="#8a5a3a"/><rect x="{ax+118}" y="180" width="12" height="520" fill="#8a5a3a"/><rect x="{ax-150}" y="600" width="300" height="30" rx="8" fill="#b8784a"/><rect x="{ax-130}" y="630" width="260" height="90" fill="#a8683a"/>'
    b += "".join(f'<rect x="{px-22}" y="560" width="44" height="42" rx="8" fill="#c8693a"/><circle cx="{px}" cy="540" r="26" fill="{c}"/>' for px, c in ((1020, RED), (1100, RED), (1180, "#ffb02e"), (1340, "#ff8fa8"), (1420, "#fff"), (1500, "#c78cff")))
    b += man(520, 840, 1.1, mood="sad", lh=(-100, -190), rh=(92, -120), hold="") + crown(380, 560, .7) + mirror(700, 700, .8)
    b += f'<g transform="translate(400 380)"><text font-size="70" fill="{RED}" font-family="Georgia, serif">?</text></g>'
    b += sparkles(R(6), 8, 300, 800, 300, 700, "#fff")
    return svg(b, "#bfe9ff", "#fff0d0")


@art("7_forest_run", "The merchant runs into the dark green forest while his wagons wait on the road far behind him, and little riders come over the hill",
     [[.35, .7], [.85, .55], [.18, .65]], "leaves")
def a7():
    r = R(7); b = sun(1380, 150, 60) + hills(680, "#9fdc86", "#7cc872", "#c0eaa0")
    b += f'<path d="M1600 760 Q1200 740 900 700 Q700 680 560 640" stroke="#e8d49a" stroke-width="110" fill="none" stroke-linecap="round"/>'
    for wx in (1300, 1140):
        b += f'<rect x="{wx-70}" y="640" width="150" height="70" rx="12" fill="#c8693a"/><rect x="{wx-80}" y="620" width="170" height="30" rx="10" fill="#f4e6b8"/><circle cx="{wx-40}" cy="720" r="26" fill="#7a4a2a"/><circle cx="{wx+50}" cy="720" r="26" fill="#7a4a2a"/>'
    b += "".join(f'<ellipse cx="{x}" cy="600" rx="38" ry="22" fill="#7a5a4a" opacity=".6"/><circle cx="{x+10}" cy="572" r="12" fill="#5a3a2a" opacity=".6"/>' for x in (1480, 1520))
    b += forest(r, 740, ("#2f8a52", "#3f9a5e", "#2a7a48"), 8, 380, 560, -40, 900)
    b += man(430, 850, 1.0, mood="open", lh=(-120, -190), rh=(120, -190), flip=-1)
    b += f'<path d="M600 780 q40 -10 70 0 M640 820 q40 -10 70 0" stroke="#fff" stroke-width="6" fill="none" opacity=".6" stroke-linecap="round"/>'
    return svg(b, "#bfe9ff", "#fff0d0")


@art("8_path", "A bright golden path winds through the dark forest at night; the trees step aside for the merchant, and a glow shines at the end",
     [[.3, .78], [.75, .5], [.5, .3]], "flicker")
def a8():
    r = R(8); b = f'<rect width="1600" height="900" fill="#1d2a5a"/><rect y="520" width="1600" height="380" fill="#27456a"/>'
    b += "".join(f'<circle cx="{r.randint(0,1600)}" cy="{r.randint(0,330)}" r="{r.uniform(1.5,4):.1f}" fill="#fff" opacity=".85"/>' for _ in range(60)) + f'<circle cx="260" cy="150" r="60" fill="#fff6c8"/>'
    b += glow(1000, 480, 360, .9)
    for i in range(8):
        x = 80 + i * 110 + (0 if i < 4 else 750); sw = -1 if i < 4 else 1
        b += tree(x, 760, 520, "#2a6a5a") .replace("<circle", "<circle")
    b += f'<path d="M300 900 Q560 760 640 660 Q760 560 960 520 Q1100 490 1160 470 L1160 520 Q1040 560 900 640 Q820 720 800 900 Z" fill="#ffe27a" opacity=".95"/>'
    b += f'<path d="M560 900 Q700 760 860 640" stroke="#fff6c0" stroke-width="10" fill="none" opacity=".7"/>'
    b += man(560, 880, .9, lh=(-100, -80), rh=(100, -110))
    b += "".join(f'<circle cx="{r.randint(200,1400)}" cy="{r.randint(420,820)}" r="5" fill="#ffe27a"/>' for _ in range(24)) + sparkles(r, 14, 700, 1250, 330, 640, "#fff6c0")
    return svg(b, "#1d2a5a", "#1d2a5a")


@art("9_palace", "A shining golden palace with fountains stands in a forest clearing at night, glowing like the sun, with a small merchant in front of it",
     [[.5, .55], [.25, .8], [.72, .8]], "flicker")
def a9():
    r = R(9); b = f'<rect width="1600" height="900" fill="#2a2f6a"/>' + "".join(f'<circle cx="{r.randint(0,1600)}" cy="{r.randint(0,320)}" r="{r.uniform(1.5,3.5):.1f}" fill="#fff" opacity=".85"/>' for _ in range(50))
    b += f'<rect y="680" width="1600" height="220" fill="#3a8a6a"/>' + forest(r, 700, ("#2a6a5a", "#2f7a5a"), 12, 360, 520)
    b += f'<path d="M800 900 L760 700 H840 Z" fill="#fff" opacity=".85"/>' + palace(800, 790, 1.0) + fountain(380, 810, 1.0) + fountain(1220, 810, 1.0)
    b += man(840, 890, .5, lh=(-92, -90), rh=(92, -150)) + sparkles(r, 24, 200, 1400, 100, 800, "#fff6c0", 24)
    return svg(b, "#2a2f6a", "#2a2f6a")


@art("10_table", "In a splendid empty hall a golden table has appeared with dishes for the hungry merchant, and music notes float in the air",
     [[.5, .6], [.78, .6], [.3, .3]], "flicker")
def a10():
    r = R(10); b = hall() + glow(800, 400, 700, .35)
    b += table(620, 850, 1.3) + man(1130, 850, 1.0, flip=-1, mood="smile", lh=(-92, -100), rh=(92, -150)) + notes(r, 7, 200, 1400, 160, 420) + sparkles(r, 16, 380, 900, 420, 650, "#ffe27a")
    return svg(b, "#fdf6ea", "#fdf6ea")


@art("11_bed", "The merchant sleeps in a golden bed with a silver curtain and dreams of his three daughters in a bubble above him",
     [[.5, .7], [.5, .3], [.85, .55]], "flicker")
def a11():
    r = R(11); b = room("#e8e0ff", "#b88ad8", 720, True, 1180)
    b += bed(560, 830, 1.5) + f'<g transform="translate(560 650)"><circle cx="-60" cy="-30" r="52" fill="{SKIN}"/><path d="M-110 -50 Q-60 -110 -10 -50 Z" fill="#8a5a3a"/><path d="M-100 -2 Q-60 24 -20 -2 L-40 6 Q-60 16 -80 6 Z" fill="#d8d2c4"/><path d="M-84 -34 Q-74 -26 -64 -34 M-52 -34 Q-42 -26 -32 -34" stroke="{INK}" stroke-width="4" fill="none"/></g>'
    b += bubble(1040, 220, 520, 330, (-250, 220)) + girl(900, 400, .55, "#8f6ad8", hair="#3a2a2a") + girl(1040, 410, .55, "#2fa5a0", hair="#7a4a24") + girl(1180, 410, .55, RED)
    b += f'<text x="1330" y="150" font-size="70" fill="#8a7ad8" font-family="Georgia, serif">z</text><text x="1390" y="100" font-size="50" fill="#8a7ad8" font-family="Georgia, serif">z</text>' + sparkles(r, 10, 100, 700, 60, 400, "#fff")
    return svg(b, "#e8e0ff", "#e8e0ff")


@art("12_garden", "In the morning sun the merchant walks in the palace garden among fountains, fruit trees, bright flowers and singing birds",
     [[.3, .75], [.7, .45], [.5, .85]], "leaves")
def a12():
    r = R(12); b = sun(1380, 140, 70) + cloud(300, 150, 1.1) + hills(640) + palace(1250, 560, .55)
    b += tree(150, 700, 460, "#58b36a", fruit="#ff7a5a") + tree(620, 680, 400, "#4aa968", fruit="#ffd36b") + fountain(960, 780, 1.1)
    b += flowers(r, 60, 40, 1560, 760, 880) + bush(1300, 880, 1.3, "#4aa968", "#ff8fa8")
    b += man(380, 860, 1.0, lh=(-92, -80), rh=(92, -150)) + "".join(f'<path d="M{bx} {by} q14 -20 28 0 q14 -20 28 0" stroke="#e0a020" stroke-width="5" fill="none" stroke-linecap="round"/>' for bx, by in ((700, 260), (1060, 200), (1180, 320)))
    return svg(b, *SUM)


@art("13_flower", "On a little green hill the merchant finds the glowing scarlet flower and cries out with joy, with fountains and trees behind him",
     [[.62, .62], [.3, .75], [.5, .3]], "leaves")
def a13():
    r = R(13); b = sun(260, 140, 70) + cloud(900, 130, 1.0) + hills(650) + f'<ellipse cx="1000" cy="800" rx="420" ry="130" fill="#8fd47a"/>'
    b += tree(160, 700, 440, "#58b36a", fruit="#ff7a5a") + tree(1500, 700, 440, "#4aa968", fruit="#ffd36b") + fountain(560, 700, .8)
    b += flowers(r, 40, 60, 1540, 780, 890) + flower(1000, 790, 1.7) + sparkles(r, 16, 800, 1250, 330, 780, "#ffb0b8")
    b += man(450, 870, 1.0, mood="open", lh=(-110, -190), rh=(110, -190), flip=1)
    return svg(b, *SUM)


@art("14_beast", "The merchant kneels with the scarlet flower in his hand while the big shaggy Beast of the forest stands over him and little woodland creatures peek out from the bushes",
     [[.62, .5], [.32, .75], [.85, .8]], "flicker")
def a14():
    r = R(14); b = hills(650) + f'<path d="M1100 0 L1000 150 L1080 150 L960 340" stroke="#fff6c0" stroke-width="14" fill="none" stroke-linecap="round" opacity=".9"/>'
    b += tree(120, 700, 440, "#3f9a5e") + tree(1540, 700, 440, "#3f9a5e") + bush(1380, 850, 1.3, "#3f9a5e") + bush(220, 860, 1.2, "#3f9a5e")
    b += beast(1010, 860, 1.5, "sad", lh=(-130, -140), rh=(130, -190)) + man(470, 860, 1.0, mood="open", lh=(-100, -120), rh=(70, -80), hold=f'<g transform="translate(76 -78)">{flower(0, 0, .4, False)}</g>')
    b += little(180, 900, .9, "#8fc7a0") + little(1470, 900, .8, "#f0b0c8") + little(1330, 915, .7, "#a8c8f0") + glow(260, 600, 160, .2)
    return svg(b, "#a0b8d8", "#e8e4d8")


@art("15_ring", "The Beast holds out his golden ring to the kneeling merchant who has promised to come back, in the green garden with the scarlet flower glowing nearby",
     [[.7, .6], [.35, .8], [.52, .35]], "leaves")
def a15():
    r = R(15); b = sun(1400, 130, 60) + hills(650) + tree(120, 700, 440, "#58b36a") + tree(1540, 700, 440, "#4aa968") + fountain(800, 740, .8) + flower(80, 840, .9)
    b += flowers(r, 40, 60, 1540, 780, 890)
    b += beast(1100, 860, 1.5, "smile", lh=(-150, -170), rh=(80, -190), hold=ring(-190, -260, 1.1).replace("translate(-190", "translate(-170")) + man(480, 860, 1.0, mood="sad", lh=(100, -190), rh=(100, -150))
    b += sparkles(r, 10, 600, 800, 480, 620, "#ffe27a")
    return svg(b, *SUM)


@art("16_home", "The merchant is home at last: his daughters run out of the carved wooden house to hug him while his wagons roll in through the gate",
     [[.45, .7], [.78, .6], [.2, .75]], "leaves")
def a16():
    r = R(16); b = sun(220, 130, 60) + cloud(900, 140, 1.0) + hills(650) + house(900, 720, 520, 290) + tree(1560, 690, 400, "#4aa968")
    b += f'<rect x="60" y="560" width="14" height="190" fill="#7a4a2a"/><rect x="470" y="560" width="14" height="190" fill="#7a4a2a"/><path d="M60 560 H484" stroke="#7a4a2a" stroke-width="16"/>'
    b += f'<rect x="90" y="650" width="150" height="70" rx="12" fill="#c8693a"/><rect x="80" y="630" width="170" height="30" rx="10" fill="#f4e6b8"/><circle cx="130" cy="730" r="22" fill="#7a4a2a"/><circle cx="210" cy="730" r="22" fill="#7a4a2a"/>'
    b += flowers(r, 30, 60, 1500, 760, 880)
    b += man(560, 850, 1.0, lh=(-130, -190), rh=(100, -110)) + girl(780, 860, .95, "#8f6ad8", hair="#3a2a2a", lh=(-80, -150), rh=(50, -80), mood="open") + girl(880, 880, .9, "#2fa5a0", hair="#7a4a24", flip=-1, lh=(-80, -150), rh=(50, -80), mood="open") + girl(690, 890, 1.0, RED, lh=(-80, -150), rh=(80, -100))
    return svg(b, *SUM)


@art("17_gifts", "In the warm room the merchant opens his travelling chest: the eldest daughter tries on the golden crown, the middle one holds the crystal mirror, and the youngest gazes at her scarlet flower with tears",
     [[.25, .6], [.5, .6], [.78, .6]], "flicker")
def a17():
    b = room() + chest(560, 850, 1.3) + man(460, 860, 1.0, lh=(-100, -80), rh=(100, -120), flip=1)
    b += girl(900, 860, 1.0, "#8f6ad8", hair="#3a2a2a", lh=(-40, -250), rh=(60, -100)) + f'<g transform="translate(900 580)">{crown(0, 0, .4)}</g>'
    b += girl(1130, 860, 1.0, "#2fa5a0", hair="#7a4a24", lh=(-50, -150), rh=(60, -190), hold=f'<g transform="translate(-60 -200)">{mirror(0, 30, .55)}</g>')
    b += girl(1380, 860, 1.0, RED, mood="sad", lh=(-50, -90), rh=(60, -110), hold=f'<g transform="translate(0 -60)">{jug(30, 30, .9)}</g>')
    return svg(b, "#ffe9c9", "#ffe9c9")


@art("18_refuse", "The two elder sisters turn their backs and shake their heads, saying no, while the worried merchant sits with his hands open",
     [[.3, .6], [.7, .55], [.5, .8]])
def a18():
    b = room("#ffe9c9", "#d99a5e", 690, True, 700)
    b += f'<rect x="150" y="650" width="320" height="30" rx="12" fill="#a8683a"/><rect x="170" y="680" width="24" height="120" fill="#8a5a3a"/><rect x="430" y="680" width="24" height="120" fill="#8a5a3a"/>'
    b += man(310, 650, .85, mood="sad", lh=(-110, -90), rh=(110, -90)) + girl(1000, 860, 1.1, "#8f6ad8", hair="#3a2a2a", mood="cross", lh=(-50, -110), rh=(50, -110), flip=-1) + girl(1280, 880, 1.1, "#2fa5a0", hair="#7a4a24", mood="cross", lh=(-50, -110), rh=(50, -110), flip=-1)
    b += f'<text x="940" y="450" font-size="80" fill="#c8523a" font-family="Georgia, serif" opacity=".7">no!</text>' if False else ""
    return svg(b, "#ffe9c9", "#ffe9c9")


@art("19_kneel", "The youngest daughter kneels in front of her father and asks for his blessing, ready to go to the Beast of the forest",
     [[.5, .6], [.7, .6], [.4, .75]], "flicker")
def a19():
    r = R(19); b = room() + man(1010, 860, 1.05, mood="sad", flip=-1, lh=(-110, -120), rh=(100, -90))
    b += f'<g transform="translate(640 860)"><ellipse cx="0" cy="0" rx="130" ry="16" fill="#000" opacity=".08"/><path d="M-120 0 Q-90 -150 20 -150 Q120 -150 140 0 Z" fill="{RED}"/><path d="M-20 -150 Q0 -190 60 -180 L90 -120" fill="{RED}"/></g>'
    b += girl(640, 860, 1.0, RED, lh=(-30, -190), rh=(120, -100), mood="sad").replace("scale(1 1)", "scale(1 1)")
    b += sparkles(r, 12, 500, 900, 300, 700, "#ffb0b8")
    return svg(b, "#ffe9c9", "#ffe9c9")


@art("20_farewell", "At the farewell the merchant puts the Beast's golden ring on his youngest daughter's finger, and the sisters weep beside them",
     [[.52, .6], [.2, .65], [.85, .65]], "flicker")
def a20():
    r = R(20); b = sun(1380, 130, 60) + hills(650) + house(80, 700, 420, 240) + tree(1540, 700, 400, "#4aa968")
    b += man(640, 860, 1.05, mood="sad", lh=(-110, -90), rh=(100, -190)) + girl(880, 860, 1.05, RED, lh=(-90, -120), rh=(-30, -190), flip=-1) + ring(768, 650, .7)
    b += girl(1180, 870, .95, "#8f6ad8", hair="#3a2a2a", mood="sad", lh=(-30, -190), rh=(40, -100)) + girl(1340, 880, .95, "#2fa5a0", hair="#7a4a24", mood="sad", lh=(-30, -190), rh=(40, -100))
    b += sparkles(r, 22, 700, 1000, 380, 800, "#ffe27a", 18)
    return svg(b, *SUM)


@art("21_waking", "The youngest daughter wakes in a golden bed in the beast's palace, in a room with walls of mirror, gold, silver and ivory, with her scarlet flower on a green table and music in the air",
     [[.4, .65], [.75, .55], [.3, .25]], "flicker")
def a21():
    r = R(21); b = f'<rect width="1600" height="900" fill="#fdf0e0"/><rect y="700" width="1600" height="200" fill="#e0c8a8"/>'
    b += f'<rect x="0" y="0" width="400" height="700" fill="#e9f4ff"/><rect x="400" y="0" width="400" height="700" fill="#ffe9a8"/><rect x="800" y="0" width="400" height="700" fill="#e8ecf4"/><rect x="1200" y="0" width="400" height="700" fill="#fff6e6"/>'
    b += f'<path d="M60 600 L200 100 M200 600 L340 100" stroke="#fff" stroke-width="18" opacity=".7"/>' + "".join(f'<circle cx="{x}" cy="{y}" r="14" fill="{c}"/>' for x, y, c in ((1260, 140, RED), (1500, 220, "#5ab0ff"), (1340, 400, "#6cd890"), (1480, 520, "#c78cff"), (1280, 580, RED)))
    b += bed(520, 840, 1.3) + f'<rect x="1100" y="600" width="260" height="30" rx="10" fill="#3f9a8a"/><rect x="1130" y="630" width="30" height="140" fill="#3f9a8a"/><rect x="1300" y="630" width="30" height="140" fill="#3f9a8a"/>' + jug(1230, 600, 1.2)
    b += f'<g transform="translate(500 640)"><circle cx="0" cy="-40" r="48" fill="{SKIN}"/><path d="M-50 -46 Q-48 -100 0 -98 Q48 -100 50 -46 Q30 -74 0 -72 Q-30 -74 -50 -46 Z" fill="#6a3f24"/>' + face(0, -36, 48, "smile") + '</g>'
    b += notes(r, 8, 100, 1500, 120, 420) + sparkles(r, 14, 100, 1500, 60, 600, "#fff6c0")
    return svg(b, "#fdf0e0", "#fdf0e0")


@art("22_replant", "In the garden the girl lets go of the scarlet flower and it flies by itself back onto its stem on the green hill, while the trees bow to her",
     [[.42, .65], [.75, .6], [.2, .45]], "leaves")
def a22():
    r = R(22); b = sun(240, 130, 70) + hills(650) + f'<ellipse cx="1180" cy="800" rx="380" ry="110" fill="#8fd47a"/>'
    b += tree(110, 700, 440, "#58b36a").replace("<g", "<g") + tree(1520, 700, 440, "#4aa968", fruit="#ffd36b") + fountain(760, 700, .8) + flowers(r, 40, 60, 1540, 780, 890)
    b += flower(1180, 790, 1.5) + f'<path d="M760 560 Q900 400 1100 560" stroke="#ffb0b8" stroke-width="10" fill="none" stroke-dasharray="6 22" stroke-linecap="round"/>' + sparkles(r, 20, 760, 1260, 380, 800, "#ffb0b8")
    b += girl(590, 870, 1.15, RED, mood="open", lh=(-70, -190), rh=(80, -200)) + flower(700, 640, .35)
    return svg(b, *SUM)


@art("23_fire", "In a white marble hall glowing words of fire appear on the wall for the girl, and on a table lie paper, a golden pen and an inkwell for her letter",
     [[.3, .3], [.45, .75], [.8, .65]], "flicker")
def a23():
    r = R(23); b = hall("#f6f1ff", "#e8dff4")
    b += f'<rect x="300" y="140" width="1000" height="380" rx="30" fill="#fff" stroke="#e0d4f0" stroke-width="10"/>'
    for i, (yy, w) in enumerate(((230, 760), (330, 640), (430, 520))):
        b += f'<path d="M{800-w/2} {yy} ' + "".join(f'q18 -40 36 0 t36 0 ' for _ in range(int(w/72))) + f'" stroke="#ff9a2e" stroke-width="16" fill="none" stroke-linecap="round" opacity=".95"/><path d="M{800-w/2} {yy} ' + "".join(f'q18 -40 36 0 t36 0 ' for _ in range(int(w/72))) + f'" stroke="#ffe27a" stroke-width="6" fill="none" stroke-linecap="round"/>'
    b += glow(800, 330, 520, .35) + sparkles(r, 20, 300, 1300, 120, 520, "#ffe27a", 22)
    b += girl(420, 880, 1.15, RED, mood="open", lh=(-60, -110), rh=(60, -110)) + f'<rect x="1000" y="700" width="380" height="26" rx="10" fill="#8a5a3a"/><rect x="1020" y="726" width="26" height="150" fill="#7a4a2a"/><rect x="1330" y="726" width="26" height="150" fill="#7a4a2a"/>'
    b += f'<rect x="1060" y="684" width="170" height="18" rx="4" fill="#fff" stroke="#e0d4f0" stroke-width="3"/><path d="M1260 690 L1340 580" stroke="{GOLD}" stroke-width="10" stroke-linecap="round"/><rect x="1260" y="650" width="46" height="44" rx="10" fill="#3a3a5a"/>'
    return svg(b, "#f6f1ff", "#f6f1ff")


@art("24_maid", "At night in her bedroom the girl and her maid sit close together on the bed, whispering and hugging by candlelight, with the moon in the window",
     [[.45, .65], [.8, .4], [.25, .45]], "flicker")
def a24():
    r = R(24); b = f'<rect width="1600" height="900" fill="#3a3a7a"/><rect y="720" width="1600" height="180" fill="#6a4a8a"/>' + f'<rect x="1150" y="130" width="300" height="360" rx="150" fill="#1d2a5a" stroke="#c8a870" stroke-width="14"/><circle cx="1300" cy="270" r="70" fill="#fff6c8"/>' + sparkles(r, 12, 1180, 1420, 150, 460, "#fff")
    b += bed(520, 850, 1.5, False) + glow(1000, 560, 330, .6) + f'<rect x="960" y="560" width="26" height="170" fill="#fff6e6"/><path d="M973 540 q-14 -26 0 -44 q14 18 0 44" fill="#ffb02e"/><ellipse cx="973" cy="730" rx="44" ry="10" fill="{GOLD}"/>'
    b += girl(430, 770, 1.05, "#fff6e6", blouse="#ffe8ee", lh=(-60, -110), rh=(80, -140)) + girl(660, 780, 1.0, "#6a9a8a", hair="#4a3a2a", kok="#ffffff", flip=-1, lh=(-60, -110), rh=(80, -140))
    return svg(b, "#3a3a7a", "#3a3a7a")


@art("25_carriage", "The girl rides in a golden carriage that drives itself without horses through the green forest, which opens a wide smooth road for her, while music plays",
     [[.5, .55], [.25, .45], [.85, .5]], "leaves")
def a25():
    r = R(25); b = sun(1400, 140, 60) + hills(650, "#a8e08c", "#8fd47a", "#c8f0a8")
    b += f'<path d="M0 820 Q600 740 1000 700 Q1300 680 1600 700 V780 Q1300 760 1000 790 Q600 840 0 900 Z" fill="#f4e6b8"/>'
    b += tree(80, 690, 500, "#3f9a5e") + tree(280, 700, 420, "#4aa968") + tree(1380, 690, 500, "#3f9a5e") + tree(1530, 700, 440, "#4aa968")
    b += f'<g transform="translate(780 790)"><ellipse cx="0" cy="6" rx="230" ry="20" fill="#000" opacity=".1"/><rect x="-200" y="-190" width="400" height="120" rx="40" fill="{GOLD}" stroke="#e0a020" stroke-width="8"/><path d="M-160 -190 Q0 -330 160 -190 Z" fill="#fff0c8" stroke="#e0a020" stroke-width="8"/><rect x="-206" y="-100" width="412" height="20" rx="8" fill="{RED}"/>'
    b += f'<circle cx="-130" cy="-60" r="64" fill="#fff" stroke="#e0a020" stroke-width="12"/><circle cx="130" cy="-60" r="64" fill="#fff" stroke="#e0a020" stroke-width="12"/><circle cx="-130" cy="-60" r="10" fill="#e0a020"/><circle cx="130" cy="-60" r="10" fill="#e0a020"/><path d="M-220 -120 H-300" stroke="#e0a020" stroke-width="14" stroke-linecap="round"/></g>'
    b += girl(780, 735, .62, RED, lh=(-60, -120), rh=(70, -230)) + notes(r, 7, 200, 1400, 160, 460) + sparkles(r, 14, 300, 1300, 300, 700, "#fff6c0")
    return svg(b, *SUM)


@art("26_arbor", "The girl sits in her favourite arbour woven of leaves and flowers; a big shaggy paw holds a small flower out from behind it, and a soft golden glow shines through the leaves",
     [[.5, .6], [.78, .55], [.3, .35]], "leaves")
def a26():
    r = R(26); b = sun(1400, 130, 60) + hills(650) + tree(120, 700, 460, "#58b36a", fruit="#ff7a5a") + tree(1500, 700, 460, "#4aa968", fruit="#ffd36b") + fountain(1200, 760, .8)
    b += flowers(r, 40, 60, 1540, 790, 890) + glow(560, 560, 330, .5)
    b += arbor(760, 800, 1.45)
    b += f'<g transform="translate(1090 560)"><path d="M120 -40 Q40 -30 -10 0" stroke="{FUR}" stroke-width="60" fill="none" stroke-linecap="round"/><circle cx="-24" cy="2" r="38" fill="{FUR2}"/>' + "".join(f'<circle cx="{-24+dx}" cy="-12" r="5" fill="#fff6e6"/>' for dx in (-14, 0, 14)) + f'<path d="M-30 4 Q-60 -40 -70 -20" stroke="#3f9a5e" stroke-width="6" fill="none"/><circle cx="-70" cy="-30" r="14" fill="{RED}"/></g>'
    b += girl(760, 740, .95, RED, lh=(-60, -90), rh=(60, -80), mood="smile") + notes(r, 6, 500, 1100, 150, 400) + sparkles(r, 10, 450, 1000, 200, 650, "#fff6c0")
    return svg(b, *SUM)


@art("27_wish", "The girl begs with folded hands to see her friend; behind a big tree the kind eyes of the shy Beast peek out from the shadow",
     [[.3, .65], [.75, .45], [.55, .8]], "leaves")
def a27():
    r = R(27); b = sun(260, 130, 60) + hills(650) + tree(1100, 760, 760, "#3f9a5e") + tree(120, 700, 440, "#58b36a") + bush(1380, 870, 1.4, "#3f9a5e", "#ff8fa8")
    b += f'<ellipse cx="1060" cy="520" rx="62" ry="80" fill="#2a4a3a" opacity=".8"/>' + f'<circle cx="1034" cy="510" r="19" fill="#2e2018"/><circle cx="1086" cy="510" r="19" fill="#2e2018"/><circle cx="1040" cy="503" r="6" fill="#fff"/><circle cx="1092" cy="503" r="6" fill="#fff"/><path d="M1100 560 Q1130 540 1140 560" stroke="#c8935a" stroke-width="30" stroke-linecap="round" fill="none"/>'
    b += flowers(r, 40, 60, 1540, 790, 890) + girl(560, 870, 1.2, RED, lh=(-30, -130), rh=(30, -130), mood="smile", hold="")
    b += sparkles(r, 8, 420, 760, 400, 700, "#ffb0b8")
    return svg(b, *SUM)


@art("28_dusk", "At sunset the girl puts her hands to her face as the big shaggy Beast steps shyly across the garden path far away, looking sad and gentle",
     [[.3, .7], [.78, .55], [.55, .3]], "leaves")
def a28():
    r = R(28); b = f'<rect width="1600" height="900" fill="#ff9a7a"/><rect y="0" width="1600" height="420" fill="#c8648a"/><circle cx="800" cy="520" r="150" fill="#ffd36b" opacity=".9"/>' + f'<path d="M0 520 Q400 440 800 520 T1600 500 V900 H0 Z" fill="#6a3a6a"/><rect y="640" width="1600" height="260" fill="#4a3a6a"/>'
    b += tree(120, 720, 460, "#3a2a5a") + tree(1500, 720, 480, "#3a2a5a") + tree(1330, 740, 380, "#4a3a6a") + fountain(1050, 770, .7)
    b += beast(1180, 800, .8, "sad", lh=(-110, -110), rh=(100, -100)) + girl(420, 880, 1.2, RED, mood="open", lh=(-20, -240), rh=(30, -240))
    b += sparkles(r, 12, 100, 1500, 60, 400, "#ffe0c0")
    return svg(b, "#ff9a7a", "#c8648a")


@art("29_friends", "The girl and the Beast walk side by side through the evening garden, as good friends, with the scarlet flower glowing behind them",
     [[.45, .6], [.75, .45], [.2, .75]], "leaves")
def a29():
    r = R(29); b = sun(1380, 150, 70) + f'<rect width="1600" height="900" fill="#ffd0a0" opacity=".25"/>' + hills(650, "#9fdc86", "#7cc872", "#d0eaa0") + tree(120, 700, 460, "#58b36a", fruit="#ff7a5a") + tree(1500, 700, 440, "#4aa968", fruit="#ffd36b")
    b += fountain(1080, 740, .8) + flowers(r, 50, 40, 1560, 780, 890) + flower(300, 800, 1.1)
    b += beast(760, 870, 1.3, "smile", lh=(-130, -130), rh=(100, -100)) + girl(1040, 880, 1.2, RED, lh=(-70, -100), rh=(-90, -120), mood="smile", flip=1)
    b += sparkles(r, 12, 500, 1300, 200, 700, "#fff6c0")
    return svg(b, "#ffe0b0", "#fff4d8")


@art("30_dream", "At night the girl sits up in bed crying after a bad dream about her father, who lies ill in a dream bubble, while the kind Beast stands at the door with a worried face",
     [[.4, .6], [.55, .25], [.88, .7]], "flicker")
def a30():
    r = R(30); b = room("#e8e0ff", "#b88ad8", 720, False) + f'<rect x="1100" y="130" width="300" height="360" rx="150" fill="#1d2a5a" stroke="#c8a870" stroke-width="14"/><circle cx="1250" cy="270" r="60" fill="#fff6c8"/>'
    b += bed(500, 850, 1.4, False) + girl(480, 790, 1.0, "#fff6e6", blouse="#ffe8ee", mood="sad", lh=(-40, -150), rh=(40, -150))
    b += bubble(780, 250, 520, 330, (-200, 180)) + f'<g transform="translate(780 330)"><rect x="-180" y="-60" width="360" height="100" rx="30" fill="#ffd36b"/><rect x="-170" y="-90" width="200" height="60" rx="26" fill="#fff"/><circle cx="-110" cy="-70" r="40" fill="{SKIN}"/><path d="M-150 -90 Q-110 -150 -70 -90 Z" fill="#8a5a3a"/><path d="M-140 -50 Q-110 -26 -80 -50 Q-110 -10 -140 -50 Z" fill="#d8d2c4"/><path d="M-126 -76 Q-118 -70 -110 -76 M-100 -76 Q-92 -70 -84 -76" stroke="{INK}" stroke-width="4" fill="none"/></g>'
    b += beast(1330, 880, .85, "sad", lh=(-110, -110), rh=(100, -100))
    return svg(b, "#e8e0ff", "#e8e0ff")


@art("31_home", "The girl arrives in a rich royal dress at her father's house; the servants cheer, her sisters stare in wonder, and her father opens his arms",
     [[.62, .6], [.28, .6], [.82, .5]], "leaves")
def a31():
    r = R(31); b = sun(1380, 130, 60) + cloud(300, 150, 1.0) + hills(650) + house(60, 700, 520, 290) + tree(1550, 690, 420, "#4aa968")
    b += flowers(r, 30, 600, 1500, 770, 880) + sparkles(r, 22, 800, 1150, 320, 800, "#ffe27a", 24)
    b += man(330, 860, 1.0, mood="open", lh=(-130, -200), rh=(130, -200), flip=-1).replace("scale(-1 1)", "scale(1 1)")
    b += girl(560, 880, .95, "#8f6ad8", hair="#3a2a2a", mood="open", lh=(-60, -150), rh=(50, -110)) + girl(1080, 880, 1.2, "#e0364a", blouse="#fff0c8", hair="#6a3f24", kok="#fff6c0", lh=(-70, -160), rh=(70, -160), mood="smile")
    b += girl(1330, 890, .9, "#2fa5a0", hair="#7a4a24", mood="open", lh=(-60, -150), rh=(50, -110), flip=-1)
    return svg(b, *SUM)


@art("32_clocks", "The two sisters secretly turn back the hands of the big clock, whispering and giggling, while their little sister chats with her father in the corner of the room",
     [[.4, .45], [.2, .7], [.82, .65]], "flicker")
def a32():
    r = R(32); b = room() + clock(720, 340, 1.5, (310, 190)) + f'<rect x="690" y="500" width="60" height="260" fill="#a8683a"/>'
    b += girl(500, 880, 1.15, "#8f6ad8", hair="#3a2a2a", flip=1, lh=(-40, -250), rh=(40, -110)) + girl(990, 890, 1.15, "#2fa5a0", hair="#7a4a24", flip=-1, lh=(-40, -250), rh=(40, -110), mood="smile")
    b += man(1300, 860, .85, flip=-1) + girl(1130, 870, .7, RED, hair="#6a3f24", lh=(-40, -110), rh=(50, -100))
    b += f'<path d="M580 560 q60 -30 120 -10" stroke="{RED}" stroke-width="5" fill="none" stroke-dasharray="3 12" stroke-linecap="round"/>'
    return svg(b, "#ffe9c9", "#ffe9c9")


@art("33_return", "Back in the beast's palace the girl cups her hands and calls into a silent garden where the fountains, birds and music have all stopped",
     [[.3, .65], [.7, .5], [.55, .85]], "leaves")
def a33():
    r = R(33); b = f'<rect width="1600" height="900" fill="#b8b8d8"/>' + cloud(300, 150, 1.3, "#e0e0f0") + cloud(1100, 120, 1.0, "#e0e0f0") + hills(650, "#8fb8a0", "#78a890", "#a8c8b8")
    b += palace(1250, 640, .6, False) + tree(100, 700, 460, "#6a9a88") + tree(1530, 700, 440, "#6a9a88") + fountain(760, 760, 1.0, False) + flowers(r, 20, 60, 1540, 790, 890, ("#c8c8e0", "#e0e0f0"))
    b += girl(420, 880, 1.2, RED, lh=(-50, -250), rh=(50, -250), mood="open") + flower(1000, 800, .7, False)
    return svg(b, "#b8b8d8", "#d8d8e8")


@art("34_hill", "On the green hill the girl kneels and hugs the sleeping Beast's shaggy head, with tears on her cheeks, as he lies still beside the scarlet flower",
     [[.5, .6], [.75, .55], [.28, .6]], "leaves")
def a34():
    r = R(34); b = f'<rect width="1600" height="900" fill="#d8c8e8"/>' + cloud(300, 160, 1.2, "#f4eaf4") + hills(650, "#a8c8a0", "#90b890", "#c0d8b8") + f'<ellipse cx="800" cy="800" rx="640" ry="130" fill="#a0d08a"/>'
    b += tree(110, 700, 440, "#78a890") + tree(1520, 700, 440, "#78a890") + flower(1480, 800, 1.2, True)
    b += f'<g transform="translate(760 860) rotate(-90 0 0)">' + '</g>'
    b += f'<g transform="translate(780 820)"><ellipse cx="0" cy="10" rx="380" ry="26" fill="#000" opacity=".1"/><ellipse cx="-70" cy="-80" rx="260" ry="110" fill="{FUR}"/><ellipse cx="-70" cy="-60" rx="170" ry="70" fill="{BELLY}"/><circle cx="-250" cy="-140" r="76" fill="{FUR2}"/>'
    b += f'<ellipse cx="230" cy="-90" rx="124" ry="100" fill="{FUR}"/><circle cx="130" cy="-170" r="30" fill="{FUR2}"/><circle cx="318" cy="-170" r="30" fill="{FUR2}"/><ellipse cx="260" cy="-66" rx="64" ry="44" fill="{BELLY}"/><ellipse cx="290" cy="-78" rx="22" ry="15" fill="#5a3a2a"/>'
    b += f'<path d="M180 -110 Q200 -98 220 -110 M254 -110 Q274 -98 294 -110" stroke="{INK}" stroke-width="7" fill="none" stroke-linecap="round"/><path d="M210 -48 Q250 -34 290 -48" stroke="{INK}" stroke-width="5" fill="none" stroke-linecap="round"/><circle cx="260" cy="-60" r="14" fill="{ROSE}" opacity=".5"/></g>'
    b += girl(1160, 885, 1.15, RED, mood="sad", lh=(-95, -110), rh=(-120, -80), flip=1)
    b += f'<path d="M920 690 q-6 26 0 46" stroke="#7ac0ee" stroke-width="7" fill="none" stroke-linecap="round"/>'
    return svg(b, "#d8c8e8", "#d8c8e8")


@art("35_prince", "In a white marble hall a handsome young prince with a golden crown holds the girl in his arms after the spell is broken, while her father, her sisters and a crowd of servants bow around them",
     [[.5, .5], [.2, .65], [.85, .6]], "flicker")
def a35():
    r = R(35); b = hall("#fffaf0", "#f0e4c8") + glow(800, 400, 700, .5) + f'<path d="M650 900 L560 700 H1040 L950 900 Z" fill="#e0364a" opacity=".85"/>'
    b += f'<rect x="680" y="520" width="240" height="190" rx="24" fill="{GOLD}" stroke="#e0a020" stroke-width="8"/><rect x="700" y="340" width="200" height="190" rx="60" fill="#ffe27a" stroke="#e0a020" stroke-width="8"/>' + "".join(f'<circle cx="{x}" cy="{y}" r="11" fill="{c}"/>' for x, y, c in ((740, 380, RED), (860, 380, "#5ab0ff"), (800, 420, "#6cd890")))
    b += man(940, 860, .95, "#f0b030", old=False, crown=True, lh=(-110, -150), rh=(-100, -190), flip=-1) + girl(760, 860, 1.05, RED, blouse="#fff6c0", kok="#fff6c0", lh=(60, -140), rh=(80, -170), flip=1)
    b += man(240, 880, .85, mood="open", lh=(-100, -190), rh=(100, -190)) + girl(430, 890, .9, "#8f6ad8", hair="#3a2a2a", mood="open", lh=(-50, -110), rh=(50, -110)) + girl(1260, 890, .9, "#2fa5a0", hair="#7a4a24", mood="open", lh=(-50, -110), rh=(50, -110), flip=-1)
    b += "".join(f'<g transform="translate({x} 900) scale(.5)">{girl(0, 0, 1, c, hair="#4a3a2a")}</g>'.replace("scale(.5)", "scale(.5)") for x, c in ((1100, "#6a9a8a"), (1380, "#d8a050"), (560, "#d88aa8"), (1480, "#6a8ad8")))
    b += sparkles(r, 40, 100, 1500, 60, 800, "#ffe27a", 26) + "".join(f'<circle cx="{r.randint(100,1500)}" cy="{r.randint(100,700)}" r="9" fill="#ff8fa8"/>' for _ in range(14))
    return svg(b, "#fffaf0", "#fffaf0")


@art("36_wedding", "A merry wedding feast in the garden: the prince and the bride sit at a long table with the merchant, the sisters and the guests, under garlands of flowers and lanterns, with musicians playing",
     [[.5, .55], [.15, .65], [.85, .65]], "leaves")
def a36():
    r = R(36); b = sun(1380, 120, 60) + hills(640) + tree(90, 700, 460, "#58b36a", fruit="#ff7a5a") + tree(1520, 700, 460, "#4aa968", fruit="#ffd36b")
    b += f'<path d="M0 120 Q400 300 800 140 T1600 120" stroke="#e0a020" stroke-width="8" fill="none"/>' + "".join(f'<circle cx="{x}" cy="{y}" r="18" fill="{c}"/><circle cx="{x}" cy="{y}" r="34" fill="#ffe27a" opacity=".35"/>' for x, y, c in ((200, 190, RED), (480, 252, "#ffd36b"), (760, 160, "#6cd890"), (1040, 220, RED), (1320, 180, "#ffd36b"), (1520, 150, "#5ab0ff")))
    b += man(800, 690, .6, "#f0b030", old=False, crown=True, mood="smile") + girl(950, 690, .64, RED, blouse="#fff6c0", kok="#fff6c0") + man(480, 690, .56, mood="smile") + girl(1180, 690, .6, "#8f6ad8", hair="#3a2a2a") + girl(1300, 690, .6, "#2fa5a0", hair="#7a4a24")
    b += table(800, 885, 1.4, True)
    b += girl(160, 880, .8, "#d88aa8", lh=(-40, -190), rh=(40, -190)) + girl(1470, 880, .8, "#d8a050", flip=-1, lh=(-40, -190), rh=(40, -190))
    b += notes(r, 8, 100, 1500, 160, 480) + flowers(r, 40, 40, 1560, 800, 890) + sparkles(r, 16, 100, 1500, 100, 700, "#fff6c0")
    return svg(b, *SUM)


def cover(ru=False):
    r = R(99); b = sparkles(r, 60, 0, 3000, 40, 1700, "#fff6c0", 40)
    b += glow(1500, 1500, 1100, .5) + f'<path d="M0 2200 Q600 2060 1200 2160 T3000 2120 V3000 H0 Z" fill="#8fd47a"/><path d="M0 2500 Q900 2380 1700 2500 T3000 2440 V3000 H0 Z" fill="#6cbf72"/>'
    b += "".join(tree(x, 2300 + r.randint(0, 80), r.randint(700, 900), c) for x, c in ((260, "#3f9a5e"), (560, "#4aa968"), (2460, "#3f9a5e"), (2760, "#4aa968")))
    b += f'<g transform="translate(1500 2860) scale(3.7)"><g transform="translate(-130 0)">{beast(0, 0, 1.0, "smile", lh=(-120, -110), rh=(100, -120))}</g><g transform="translate(150 0)">{girl(0, 10, 1.15, RED, lh=(-60, -90), rh=(-110, -100))}</g></g>'
    b += f'<g transform="translate(1500 2330) scale(2.0)">{flower(0, 0, 1.0, True)}</g>' if False else ""
    b += f'<g transform="translate(400 2850) scale(2.2)">{flower(0, 0, 1.0, True)}</g>'
    T = ("СЕРГЕЙ АКСАКОВ", "Аленький цветочек") if ru else ("SERGEY AKSAKOV", "The Scarlet Flower")
    fs = 250 if ru else 290
    b += (f'<text x="1500" y="430" text-anchor="middle" font-family="Georgia, serif" font-size="100" letter-spacing="30" fill="#7a2a4a">{T[0]}</text>'
          f'<text x="1500" y="800" text-anchor="middle" font-family="Georgia, serif" font-weight="bold" font-size="{fs}" fill="#b0243a">{T[1]}</text>'
          f'<rect x="1200" y="920" width="600" height="10" rx="5" fill="#e0a020"/>')
    return svg(b, "#ffd0d8", "#fff4d8", 3000, 3000)


FILES = {n: v[0] for n, v in REG.items()}
FILES.update({"cover": cover, "cover_ru": lambda: cover(True)})
if __name__ == "__main__":
    for n, fn in FILES.items():
        open(f"{OUT}/{n}.svg", "w", encoding="utf-8").write(fn()); print("wrote", n)
