#!/usr/bin/env python3
"""Illustrations and cover for "The Sleeping Princess" as SVG: a soft, bright, rounded picture-book style for children
(pastel skies, round friendly faces, gentle colours, nothing sharp or frightening; the old fairy is a grumpy little granny, not a monster)."""
import random, math, os
OUT = "art"; os.makedirs(OUT, exist_ok=True)
INK, GOLD, ROSE, BROWN, SKIN = "#4a3326", "#ffd36b", "#ff9c8c", "#9a6a46", "#ffdcbd"


def R(s): return random.Random(s)


def svg(body, c1="#bfe3ff", c2="#fff6e6", w=1600, h=900):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}"><defs><linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">'
            f'<stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient></defs><rect width="{w}" height="{h}" fill="url(#sky)"/>{body}</svg>')


def hills(col1, col2, y=520):
    return (f'<path d="M0 {y} Q250 {y-190} 520 {y-60} T1000 {y-120} T1600 {y-40} V900 H0 Z" fill="{col1}"/>'
            f'<path d="M0 {y+80} Q300 {y-60} 700 {y+20} T1300 {y-30} T1600 {y+30} V900 H0 Z" fill="{col2}"/>')


def ground(y, col, shade, w=1600, h=900):
    return (f'<path d="M0 {y} Q300 {y-40} 650 {y-8} T1300 {y-18} T{w} {y-24} V{h} H0 Z" fill="{col}"/>'
            f'<path d="M0 {y+90} Q500 {y+40} 900 {y+100} T{w} {y+60} V{h} H0 Z" fill="{shade}" opacity=".6"/>')


def sparkles(r, n, x0=0, x1=1600, y0=0, y1=900, col="#fff"):
    s = ""
    for _ in range(n):
        x, y, k = r.randint(x0, x1), r.randint(y0, y1), r.uniform(5, 12)
        s += f'<path d="M{x} {y-k} L{x+k*.28} {y-k*.28} L{x+k} {y} L{x+k*.28} {y+k*.28} L{x} {y+k} L{x-k*.28} {y+k*.28} L{x-k} {y} L{x-k*.28} {y-k*.28} Z" fill="{col}" opacity=".9"/>'
    return s


def clouds(r, n, y0=40, y1=240, col="#fff", op=.85):
    s = ""
    for _ in range(n):
        x, y, k = r.randint(0, 1600), r.randint(y0, y1), r.uniform(.7, 1.3)
        s += f'<g transform="translate({x} {y}) scale({k})" fill="{col}" opacity="{op}"><ellipse cx="0" cy="0" rx="90" ry="30"/><ellipse cx="-40" cy="-20" rx="48" ry="34"/><ellipse cx="30" cy="-28" rx="56" ry="38"/></g>'
    return s


def tree(x, y, h, leaf="#79c28a", trunk="#9a6a46"):
    return (f'<rect x="{x-14}" y="{y-h*.55}" width="28" height="{h*.55}" rx="10" fill="{trunk}"/>'
            f'<circle cx="{x}" cy="{y-h*.7}" r="{h*.34}" fill="{leaf}"/><circle cx="{x-h*.2}" cy="{y-h*.55}" r="{h*.24}" fill="{leaf}" opacity=".95"/>'
            f'<circle cx="{x+h*.22}" cy="{y-h*.58}" r="{h*.25}" fill="#8ad29a" opacity=".95"/>')


def eye(cx, cy, r=6, closed=False):
    if closed: return f'<path d="M{cx-r*1.3} {cy} Q{cx} {cy+r*1.2} {cx+r*1.3} {cy}" stroke="{INK}" stroke-width="3.5" fill="none" stroke-linecap="round"/>'
    return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{INK}"/><circle cx="{cx+r*.3}" cy="{cy-r*.3}" r="{r*.32}" fill="#fff"/>'


KINDS = {  # robe, trim, hair, hat, beard, skirt
    "king": ("#c8453c", "#ffd36b", "#8a6a4a", "crown", "#f4efe6", False),
    "queen": ("#9a6ac8", "#ffd36b", "#7a4a2a", "crown", None, True),
    "princess": ("#ff9fc0", "#fff", "#3a2a2a", "tiara", None, True),
    "prince": ("#4a86d8", "#ffd36b", "#c8944a", "cap", None, False),
    "oldman": ("#5a9a6a", "#e8d8b0", "#fff", "none", "#fff", False),
    "witch": ("#b9a0d8", "#fff", "#cfcfd8", "shawl", None, True),
    "cook": ("#fff", "#c8c8d0", "#7a4a2a", "cook", None, False),
    "guard": ("#4a6ab0", "#ffd36b", "#7a4a2a", "helmet", None, False),
    "page": ("#e0a040", "#fff", "#5a3a2a", "none", None, False),
    "fairy": ("#ffb0d8", "#fff", "#e0a050", "none", None, True),
}


def person(x, y, s=1.0, flip=1, kind="king", mood="smile", sleep=False, robe=None, hair=None, cane=False, hold="", arms="down"):
    """A friendly storybook person with feet at (x, y), about 330 units tall."""
    rb, trim, hr, hat, beard, skirt = KINDS[kind]
    rb = robe or rb; hr = hair or hr
    g = f'<g transform="translate({x} {y}) scale({s*flip} {s})"><ellipse cx="0" cy="4" rx="95" ry="12" fill="#000" opacity=".1"/>'
    if kind == "fairy":
        g += f'<path d="M-30 -200 Q-150 -300 -120 -150 Q-90 -130 -30 -170 Z" fill="#fff" opacity=".75"/><path d="M30 -200 Q150 -300 120 -150 Q90 -130 30 -170 Z" fill="#fff" opacity=".75"/>'
    if skirt:
        g += f'<path d="M-52 -230 Q0 -262 52 -230 L100 -6 Q0 18 -100 -6 Z" fill="{rb}"/><path d="M-100 -6 Q0 18 100 -6 L98 -22 Q0 2 -98 -22 Z" fill="{trim}" opacity=".9"/>'
        g += f'<path d="M-52 -196 Q0 -180 52 -196" stroke="{trim}" stroke-width="10" fill="none" opacity=".9"/>'
    else:
        g += f'<rect x="-30" y="-60" width="24" height="60" rx="11" fill="#6a4a3a"/><rect x="6" y="-60" width="24" height="60" rx="11" fill="#6a4a3a"/>'
        g += f'<path d="M-56 -232 Q0 -266 56 -232 L76 -50 Q0 -24 -76 -50 Z" fill="{rb}"/><path d="M-76 -50 Q0 -24 76 -50 L74 -34 Q0 -8 -74 -34 Z" fill="{trim}"/>'
        g += f'<path d="M0 -240 V-40" stroke="{trim}" stroke-width="9" opacity=".8"/>'
    by = -248
    if arms == "up":
        g += f'<path d="M-52 {by+22} L-100 {by-60}" stroke="{rb}" stroke-width="26" stroke-linecap="round"/><circle cx="-102" cy="{by-64}" r="14" fill="{SKIN}"/>'
        g += f'<path d="M52 {by+22} L100 {by-60}" stroke="{rb}" stroke-width="26" stroke-linecap="round"/><circle cx="102" cy="{by-64}" r="14" fill="{SKIN}"/>'
    elif arms == "out":
        g += f'<path d="M-52 {by+26} L-120 {by+70}" stroke="{rb}" stroke-width="26" stroke-linecap="round"/><circle cx="-124" cy="{by+72}" r="14" fill="{SKIN}"/>'
        g += f'<path d="M52 {by+26} L120 {by+60}" stroke="{rb}" stroke-width="26" stroke-linecap="round"/><circle cx="124" cy="{by+62}" r="14" fill="{SKIN}"/>' + hold
    else:
        g += f'<path d="M-52 {by+26} L-80 {by+110}" stroke="{rb}" stroke-width="26" stroke-linecap="round"/><circle cx="-82" cy="{by+114}" r="14" fill="{SKIN}"/>'
        g += f'<path d="M52 {by+26} L82 {by+106}" stroke="{rb}" stroke-width="26" stroke-linecap="round"/><circle cx="84" cy="{by+110}" r="14" fill="{SKIN}"/>' + hold
    if cane: g += f'<path d="M88 {by+110} V0" stroke="#8a5a3a" stroke-width="10" stroke-linecap="round"/><path d="M88 {by+110} q-18 -10 -30 6" stroke="#8a5a3a" stroke-width="10" fill="none" stroke-linecap="round"/>'
    hy = by - 36
    # hair behind
    if kind in ("princess", "queen", "fairy"):
        g += f'<path d="M-50 {hy-10} Q-62 {hy+90} -40 {hy+120} L-26 {hy+30} Z" fill="{hr}"/><path d="M50 {hy-10} Q62 {hy+90} 40 {hy+120} L26 {hy+30} Z" fill="{hr}"/>'
        if kind == "princess": g += f'<circle cx="-44" cy="{hy+124}" r="12" fill="#ff7aa8"/><circle cx="44" cy="{hy+124}" r="12" fill="#ff7aa8"/>'
    if kind == "witch":
        g += f'<path d="M-66 {hy+10} Q-70 {hy-76} 0 {hy-76} Q70 {hy-76} 66 {hy+10} Q74 {hy+70} 40 {hy+82} L-40 {hy+82} Q-74 {hy+70} -66 {hy+10} Z" fill="#8a6ab8"/>'
    g += f'<circle cx="0" cy="{hy}" r="50" fill="{SKIN}"/>'
    if beard:
        g += f'<path d="M-52 {hy+4} Q-56 {hy+84} 0 {hy+90} Q56 {hy+84} 52 {hy+4} Q40 {hy+34} 0 {hy+34} Q-40 {hy+34} -52 {hy+4} Z" fill="{beard}"/>'
    if hat not in ("cap", "helmet", "cook"):
        g += f'<path d="M-52 {hy-8} Q-56 {hy-62} 0 {hy-58} Q56 {hy-62} 52 {hy-8} Q36 {hy-34} 0 {hy-30} Q-36 {hy-34} -52 {hy-8} Z" fill="{hr}"/>'
    # face
    g += eye(-18, hy - 2, 5.5, sleep) + eye(18, hy - 2, 5.5, sleep)
    g += f'<circle cx="-30" cy="{hy+14}" r="9" fill="{ROSE}" opacity=".55"/><circle cx="30" cy="{hy+14}" r="9" fill="{ROSE}" opacity=".55"/>'
    if kind == "witch":
        g += f'<path d="M-30 {hy-16} L-8 {hy-10} M30 {hy-16} L8 {hy-10}" stroke="{INK}" stroke-width="4" stroke-linecap="round"/><circle cx="0" cy="{hy+12}" r="12" fill="#f4c0a0"/>'
    else:
        g += f'<circle cx="0" cy="{hy+10}" r="7" fill="#f2a890"/>'
    if mood == "smile": g += f'<path d="M-14 {hy+26} Q0 {hy+38} 14 {hy+26}" stroke="{INK}" stroke-width="4" fill="none" stroke-linecap="round"/>'
    elif mood == "sad": g += f'<path d="M-14 {hy+34} Q0 {hy+24} 14 {hy+34}" stroke="{INK}" stroke-width="4" fill="none" stroke-linecap="round"/>'
    elif mood == "cross": g += f'<path d="M-14 {hy+32} Q0 {hy+26} 14 {hy+32}" stroke="{INK}" stroke-width="4" fill="none" stroke-linecap="round"/>'
    elif mood == "open": g += f'<ellipse cx="0" cy="{hy+30}" rx="11" ry="9" fill="#b04a3a"/>'
    if sleep and mood != "open": g += f'<text x="62" y="{hy-40}" font-family="Georgia,serif" font-size="34" fill="#6a7ac8" font-style="italic">z</text><text x="86" y="{hy-68}" font-family="Georgia,serif" font-size="26" fill="#8a9ae0" font-style="italic">z</text>'
    # hats
    if hat == "crown":
        g += f'<path d="M-40 {hy-44} L-44 {hy-90} L-22 {hy-62} L0 {hy-98} L22 {hy-62} L44 {hy-90} L40 {hy-44} Z" fill="{GOLD}" stroke="#d8a020" stroke-width="4"/><circle cx="0" cy="{hy-84}" r="6" fill="#e0564a"/>'
    elif hat == "tiara":
        g += f'<path d="M-30 {hy-48} L-22 {hy-74} L-8 {hy-54} L0 {hy-82} L8 {hy-54} L22 {hy-74} L30 {hy-48} Z" fill="{GOLD}" stroke="#d8a020" stroke-width="3"/><circle cx="0" cy="{hy-70}" r="5" fill="#ff7aa8"/>'
    elif hat == "cap":
        g += f'<path d="M-52 {hy-14} Q-54 {hy-70} 0 {hy-66} Q54 {hy-70} 52 {hy-14} Q0 {hy-34} -52 {hy-14} Z" fill="#2f66b8"/><path d="M30 {hy-60} Q80 {hy-120} 96 {hy-60}" stroke="#ff7a6a" stroke-width="9" fill="none" stroke-linecap="round"/>'
        g += f'<path d="M-50 {hy-6} Q-56 {hy+8} -50 {hy+22}" stroke="{hr}" stroke-width="14" fill="none" stroke-linecap="round"/><path d="M50 {hy-6} Q56 {hy+8} 50 {hy+22}" stroke="{hr}" stroke-width="14" fill="none" stroke-linecap="round"/>'
    elif hat == "helmet":
        g += f'<path d="M-54 {hy-10} Q-56 {hy-76} 0 {hy-72} Q56 {hy-76} 54 {hy-10} Q0 {hy-30} -54 {hy-10} Z" fill="#b8c0d0"/><path d="M0 {hy-72} V{hy-100}" stroke="#e0564a" stroke-width="12" stroke-linecap="round"/>'
    elif hat == "cook":
        g += f'<rect x="-40" y="{hy-60}" width="80" height="26" rx="6" fill="#fff"/><circle cx="-26" cy="{hy-70}" r="26" fill="#fff"/><circle cx="26" cy="{hy-70}" r="26" fill="#fff"/><circle cx="0" cy="{hy-86}" r="28" fill="#fff"/>'
    elif hat == "shawl":
        g += f'<path d="M-52 {hy-14} Q-30 {hy-52} 0 {hy-46} Q30 {hy-52} 52 {hy-14} Q30 {hy-30} 0 {hy-24} Q-30 {hy-30} -52 {hy-14} Z" fill="#cfcfd8"/>'
    return g + '</g>'


def fairy_set(x, y, n, s=.8, spread=150, cols=("#ffb0d8", "#a8d8ff", "#c8f0a8", "#ffe090", "#d8b8ff", "#ffc8a0")):
    out = ""
    for i in range(n):
        out += person(x + i * spread, y + (i % 2) * 24, s, 1 if i % 2 else -1, "fairy", robe=cols[i % len(cols)], hair=("#e0a050", "#7a4a2a", "#3a2a2a", "#d86a4a")[i % 4])
        out += f'<path d="M{x+i*spread+60*s} {y-250*s} l50 -60" stroke="#8a5a3a" stroke-width="6" stroke-linecap="round"/>' + sparkles(R(i), 2, int(x + i * spread + 50), int(x + i * spread + 130), int(y - 380 * s), int(y - 280 * s), GOLD)
    return out


def horse(x, y, s=1.0, flip=1, col="#fff", mane="#cfa86a", sleep=False):
    g = f'<g transform="translate({x} {y}) scale({s*flip} {s})"><ellipse cx="0" cy="4" rx="150" ry="14" fill="#000" opacity=".1"/>'
    g += f'<path d="M-130 -150 Q-200 -140 -190 -50 Q-170 -90 -130 -110 Z" fill="{mane}"/>'
    for lx in (-100, -60, 70, 110): g += f'<rect x="{lx-12}" y="-110" width="26" height="110" rx="12" fill="{col}" stroke="#d8d0c0" stroke-width="2"/><rect x="{lx-13}" y="-22" width="28" height="22" rx="8" fill="#6a4a3a"/>'
    g += f'<ellipse cx="0" cy="-150" rx="150" ry="68" fill="{col}" stroke="#d8d0c0" stroke-width="2"/>'
    g += f'<path d="M80 -170 Q130 -250 150 -250 L206 -214 Q196 -190 170 -186 Q130 -150 110 -110 Z" fill="{col}" stroke="#d8d0c0" stroke-width="2"/>'
    g += f'<path d="M96 -190 Q110 -250 138 -266 Q150 -240 140 -216 Z" fill="{mane}"/><path d="M150 -250 L146 -286 L172 -258 Z" fill="{col}"/>'
    g += f'<ellipse cx="196" cy="-208" rx="22" ry="16" fill="#f4c8b8"/>' + eye(166, -226, 6, sleep) + f'<circle cx="152" cy="-204" r="9" fill="{ROSE}" opacity=".5"/>'
    return g + '</g>'


def rider(x, yh, s=1.0, flip=1, mood="smile", col="#fff6e8", mane="#d8b878"):
    """The Prince on his horse: the Prince is drawn first, the horse's body then hides his legs."""
    p = person(x + 8 * s * flip, yh - 150 * s, .8 * s, flip, "prince", mood, arms="out").replace('<ellipse cx="0" cy="4" rx="95" ry="12" fill="#000" opacity=".1"/>', "")
    return p + horse(x, yh, s, flip, col, mane)


def castle(x, y, w=500, h=420, col="#f4d8e0", roof="#8a7ad8", glow=False, flag="#ff7a8a"):
    g = f'<g transform="translate({x} {y})">'
    g += f'<rect x="{-w/2}" y="{-h*.62}" width="{w}" height="{h*.62}" rx="10" fill="{col}"/><rect x="{-w/2}" y="{-h*.62}" width="{w}" height="14" fill="#fff" opacity=".5"/>'
    for tx, th in ((-w / 2, h), (w / 2, h), (0, h * 1.12)):
        tw = w * .2
        g += f'<rect x="{tx-tw/2}" y="{-th}" width="{tw}" height="{th}" rx="10" fill="{col}"/><path d="M{tx-tw*.7} {-th+8} L{tx} {-th-tw*1.5} L{tx+tw*.7} {-th+8} Z" fill="{roof}"/>'
        g += f'<rect x="{tx-10}" y="{-th*.78}" width="20" height="34" rx="9" fill="{GOLD if glow else "#8aa8d8"}"/>'
        g += f'<path d="M{tx} {-th-tw*1.5} V{-th-tw*1.5-60}" stroke="#8a5a3a" stroke-width="5"/><path d="M{tx} {-th-tw*1.5-60} l44 14 -44 14 Z" fill="{flag}"/>'
    g += f'<path d="M{-w*.12} 0 V{-h*.3} Q0 {-h*.45} {w*.12} {-h*.3} V0 Z" fill="#8a5a3a"/>'
    for wx in (-w * .3, w * .3): g += f'<rect x="{wx-14}" y="{-h*.45}" width="28" height="44" rx="14" fill="{GOLD if glow else "#8aa8d8"}"/>'
    return g + '</g>'


def thorns(r, x0, x1, y, n=30, col="#6a8a5a", dens=1.0, roses=False):
    """A tall tangled hedge of round leafy clumps with a few little thorns (friendly, not spiky)."""
    s = ""
    for i in range(n * 2):
        x = r.randint(x0, x1); k = r.randint(40, 80); yy = y - r.randint(0, 170)
        s += f'<circle cx="{x}" cy="{yy}" r="{k}" fill="{col}" opacity="{r.uniform(.8,1):.2f}"/>'
        if roses and i % 2: s += f'<circle cx="{x+r.randint(-30,30)}" cy="{yy+r.randint(-30,30)}" r="{r.randint(10,16)}" fill="{r.choice(["#ff7aa8","#ff9cb8","#ffb0c8","#ff6a8a"])}"/><circle cx="{x}" cy="{yy}" r="5" fill="#ffe0e8"/>'
        if not roses and i % 3 == 0: s += f'<path d="M{x-14} {yy} l-16 -12 l4 20 Z M{x+14} {yy-10} l18 -8 l-8 18 Z" fill="#3a5a4a"/>'
    return s


def _old_thorns(r, x0, x1, y, n=30, col="#6a8a5a", dens=1.0, roses=False):
    s = ""
    for i in range(n):
        x = r.randint(x0, x1); h = r.randint(80, 200)
        s += f'<path d="M{x} {y} q{r.randint(-60,60)} {-h*.5} {r.randint(-40,40)} {-h}" stroke="{col}" stroke-width="{r.randint(9,16)}" fill="none" stroke-linecap="round"/>'
        s += f'<circle cx="{x+r.randint(-30,30)}" cy="{y-h*r.uniform(.4,.9)}" r="{r.randint(14,26)}" fill="{col}" opacity=".9"/>'
        if roses: s += f'<circle cx="{x+r.randint(-30,30)}" cy="{y-h*r.uniform(.5,1)}" r="{r.randint(10,16)}" fill="{r.choice(["#ff7aa8","#ff9cb8","#ffb0c8","#ff6a8a"])}"/>'
    return s


def rose_bush(x, y, k=1.0, n=7):
    r = R(int(x + y)); s = f'<g transform="translate({x} {y}) scale({k})"><ellipse cx="0" cy="-40" rx="90" ry="60" fill="#79c28a"/><ellipse cx="-50" cy="-70" rx="60" ry="44" fill="#8ad29a"/>'
    for i in range(n):
        px, py = r.randint(-90, 90), r.randint(-100, -20)
        s += f'<circle cx="{px}" cy="{py}" r="15" fill="{r.choice(["#ff7aa8","#ff9cb8","#ff6a8a","#ffb0c8"])}"/><circle cx="{px}" cy="{py}" r="6" fill="#ffe0e8"/>'
    return s + '</g>'


def butterflies(r, n, x0=0, x1=1600, y0=200, y1=600):
    s = ""
    for _ in range(n):
        x, y, c = r.randint(x0, x1), r.randint(y0, y1), r.choice(["#ffb0d8", "#ffd36b", "#a8d8ff", "#c8b0ff"])
        s += f'<g transform="translate({x} {y}) rotate({r.randint(-30,30)})"><ellipse cx="-12" cy="-6" rx="14" ry="10" fill="{c}"/><ellipse cx="12" cy="-6" rx="14" ry="10" fill="{c}"/><ellipse cx="-9" cy="8" rx="9" ry="7" fill="{c}" opacity=".85"/><ellipse cx="9" cy="8" rx="9" ry="7" fill="{c}" opacity=".85"/><rect x="-2" y="-8" width="4" height="22" rx="2" fill="{INK}"/></g>'
    return s


def crab(x, y, s=1.0):
    g = f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="0" cy="6" rx="80" ry="10" fill="#000" opacity=".08"/>'
    for sx in (-1, 1):
        for k in range(3): g += f'<path d="M{sx*40} {-20+k*8} q{sx*50} {10+k*8} {sx*66} {30}" stroke="#e8624a" stroke-width="9" fill="none" stroke-linecap="round"/>'
        g += f'<path d="M{sx*56} -40 q{sx*50} -60 {sx*86} -80" stroke="#e8624a" stroke-width="12" fill="none" stroke-linecap="round"/><circle cx="{sx*92}" cy="-124" r="24" fill="#f2755a"/><path d="M{sx*92} -124 L{sx*104} -150" stroke="#fff4e0" stroke-width="6" stroke-linecap="round"/>'
        g += f'<path d="M{sx*14} -66 V-92" stroke="#e8624a" stroke-width="6"/><circle cx="{sx*14}" cy="-96" r="10" fill="#fff"/><circle cx="{sx*14}" cy="-96" r="5" fill="{INK}"/>'
    g += f'<ellipse cx="0" cy="-34" rx="66" ry="38" fill="#f2755a"/><ellipse cx="0" cy="-26" rx="44" ry="22" fill="#ffa088" opacity=".8"/><path d="M-14 -24 Q0 -14 14 -24" stroke="{INK}" stroke-width="4" fill="none" stroke-linecap="round"/>'
    return g + '</g>'


def spinning_wheel(x, y, s=1.0):
    g = f'<g transform="translate({x} {y}) scale({s})"><circle cx="0" cy="-130" r="100" fill="none" stroke="#9a6a46" stroke-width="14"/><circle cx="0" cy="-130" r="14" fill="#9a6a46"/>'
    for a in range(0, 360, 45): g += f'<path d="M0 -130 L{100*math.cos(math.radians(a)):.0f} {-130+100*math.sin(math.radians(a)):.0f}" stroke="#9a6a46" stroke-width="7"/>'
    g += f'<path d="M-50 0 L0 -40 L50 0 M0 -40 V-30" stroke="#8a5a3a" stroke-width="14" stroke-linecap="round"/><path d="M60 -150 L180 -190" stroke="#8a5a3a" stroke-width="10" stroke-linecap="round"/><path d="M176 -192 L206 -216" stroke="#e8d8b0" stroke-width="8" stroke-linecap="round"/>'
    return g + '</g>'


def spindle(x, y, ang=-30, k=1.0):
    return f'<g transform="translate({x} {y}) rotate({ang}) scale({k})"><path d="M0 -70 L12 0 L0 50 L-12 0 Z" fill="#c8944a"/><path d="M0 50 L0 76" stroke="#8a5a3a" stroke-width="5" stroke-linecap="round"/><rect x="-18" y="-24" width="36" height="14" rx="6" fill="#e0564a"/></g>'


def bed(x, y, w=620):
    return (f'<g transform="translate({x} {y})"><rect x="{-w/2}" y="-70" width="{w}" height="70" rx="22" fill="#c8944a"/><rect x="{-w/2-10}" y="-190" width="30" height="190" rx="14" fill="#a8743a"/><rect x="{w/2-20}" y="-150" width="30" height="150" rx="14" fill="#a8743a"/>'
            f'<rect x="{-w/2+14}" y="-130" width="{w-28}" height="70" rx="26" fill="#fff"/><rect x="{-w/2+20}" y="-100" width="{w-40}" height="44" rx="20" fill="#ffc0d8"/>'
            f'<ellipse cx="{-w/2+110}" cy="-140" rx="88" ry="34" fill="#fff4f8"/></g>')


def window(x, y, w=170, h=250, night=False):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{w/2}" fill="{"#2a3a78" if night else "#bfe3ff"}" stroke="#8a6a3a" stroke-width="12"/>'
            f'<path d="M{x+w/2} {y} V{y+h} M{x} {y+h*.5} H{x+w}" stroke="#8a6a3a" stroke-width="8"/>'
            + (sparkles(R(3), 4, int(x + 20), int(x + w - 20), int(y + 20), int(y + h * .45), "#fff6c8") if night else ""))


def hall(c_wall="#f4e0cc", c_floor="#d8b078", pillars=True):
    s = f'<rect width="1600" height="620" fill="{c_wall}"/><rect y="620" width="1600" height="280" fill="{c_floor}"/>'
    s += "".join(f'<path d="M{x} 620 L{x+60} 900" stroke="#c8a068" stroke-width="3" opacity=".6"/>' for x in range(-200, 1700, 160))
    s += '<rect y="600" width="1600" height="30" fill="#e8c8a0"/>'
    if pillars:
        for px in (60, 1540): s += f'<rect x="{px-40}" y="0" width="80" height="640" rx="14" fill="#f8ecd8"/><rect x="{px-52}" y="580" width="104" height="50" rx="12" fill="#e8d0a8"/><rect x="{px-52}" y="0" width="104" height="40" rx="12" fill="#e8d0a8"/>'
    return s


def throne(x, y, k=1.0):
    return (f'<g transform="translate({x} {y}) scale({k})"><rect x="-70" y="-250" width="140" height="250" rx="40" fill="#c8453c"/><rect x="-90" y="-120" width="180" height="40" rx="14" fill="#ffd36b"/><rect x="-80" y="-80" width="160" height="80" rx="16" fill="#d8605a"/>'
            f'<path d="M-60 -250 q60 -40 120 0" stroke="#ffd36b" stroke-width="10" fill="none"/></g>')


# ---------------------------------------------------------------------------------------------- pictures
def a1():  # the Queen weeps by the brook; the crab comes to tell her good news
    r = R(1); b = clouds(r, 5) + hills("#bde0a8", "#9ad088", 470) + ground(700, "#8ccc84", "#78b878")
    b += '<path d="M0 760 Q400 700 800 770 T1600 740 V900 H0 Z" fill="#8ec8ee"/><path d="M100 800 q60 -14 120 0 M600 830 q70 -16 140 0 M1100 790 q60 -14 120 0" stroke="#bfe3ff" stroke-width="7" fill="none" stroke-linecap="round"/>'
    b += tree(150, 700, 340) + tree(1480, 710, 380, "#79c2a0")
    b += "".join(f'<circle cx="{r.randint(0,1600)}" cy="{r.randint(690,760)}" r="7" fill="{r.choice(["#fff","#ffe070","#ffb0d8"])}"/>' for _ in range(30))
    b += person(560, 760, 1.35, 1, "queen", "sad") + f'<path d="M598 530 q-6 40 0 60" stroke="#8cc4ee" stroke-width="7" fill="none" stroke-linecap="round"/>'
    b += crab(1130, 800, 1.3) + butterflies(r, 4, 200, 1400, 250, 500)
    return svg(b, "#cfeaff", "#fff6e6")


def a2():  # the feast: the King, the Queen with the cradle, eleven fairies bring gifts
    r = R(2); b = hall() + window(200, 120, 170, 260) + window(1230, 120, 170, 260)
    b += f'<path d="M560 40 Q800 150 1040 40" stroke="#e8c070" stroke-width="12" fill="none"/>' + "".join(f'<circle cx="{x}" cy="{y}" r="14" fill="{c}"/>' for x, y, c in [(640, 78, "#ff7aa8"), (720, 104, "#ffd36b"), (800, 112, "#a8d8ff"), (880, 104, "#ff7aa8"), (960, 78, "#ffd36b")])
    b += f'<rect x="420" y="560" width="760" height="80" rx="14" fill="#fff"/><rect x="440" y="640" width="720" height="40" fill="#c8a068" opacity=".5"/>'
    b += "".join(f'<ellipse cx="{x}" cy="556" rx="46" ry="12" fill="{GOLD}"/>' for x in (520, 640, 760, 880, 1000, 1100))
    b += person(300, 780, 1.1, 1, "king") + person(1330, 780, 1.1, -1, "queen")
    b += f'<g transform="translate(800 790)"><ellipse cx="0" cy="-30" rx="130" ry="40" fill="#c8944a"/><ellipse cx="0" cy="-60" rx="110" ry="60" fill="#fff"/><circle cx="0" cy="-80" r="40" fill="{SKIN}"/>{eye(-12,-82,4,True)}{eye(12,-82,4,True)}<path d="M-6 -66 Q0 -60 6 -66" stroke="{INK}" stroke-width="3" fill="none"/><path d="M-60 -70 Q0 -40 60 -70 L56 -30 Q0 -4 -56 -30 Z" fill="#ffc0d8"/></g>'
    b += fairy_set(470, 760, 5, .72, 150) + sparkles(r, 24, 380, 1250, 200, 700, "#fff6c8")
    return svg(b, "#fff0d8", "#ffe8c8")


def a3():  # the old uninvited fairy grumbles over the cradle; the young fairy stands guard
    r = R(3); b = hall("#eadcf4", "#c8b0d8") + window(130, 100, 170, 260, True) + window(1300, 100, 170, 260, True)
    b += f'<g transform="translate(800 820)"><ellipse cx="0" cy="-30" rx="150" ry="44" fill="#c8944a"/><ellipse cx="0" cy="-64" rx="124" ry="66" fill="#fff"/><circle cx="0" cy="-90" r="44" fill="{SKIN}"/>{eye(-14,-92,4.5,True)}{eye(14,-92,4.5,True)}<path d="M-7 -74 Q0 -66 7 -74" stroke="{INK}" stroke-width="3" fill="none"/><path d="M-70 -76 Q0 -40 70 -76 L64 -30 Q0 -2 -64 -30 Z" fill="#ffc0d8"/></g>'
    b += person(520, 800, 1.5, 1, "witch", "cross", cane=True, arms="out") + f'<path d="M640 470 q40 -30 80 -10 M620 440 q50 -50 100 -20" stroke="#8a6ab8" stroke-width="6" fill="none" opacity=".5" stroke-linecap="round"/>'
    b += person(1160, 800, 1.5, -1, "fairy", "smile", robe="#a8d8ff", hair="#e0a050", arms="out") + sparkles(r, 18, 950, 1400, 220, 700, GOLD)
    b += person(1420, 800, .9, -1, "fairy", "smile", robe="#c8f0a8", hair="#7a4a2a") + person(250, 800, .9, 1, "king", "sad")
    return svg(b, "#f0e4ff", "#fff0f8")


def a4():  # the King announces the law: spindles are carried away; the Queen and the little princess
    r = R(4); b = hall() + window(200, 110, 170, 260) + throne(800, 760, 1.15)
    b += person(420, 800, 1.45, 1, "king", "cross", arms="out") + person(1180, 800, 1.3, -1, "queen", "sad")
    b += f'<g transform="translate(620 640)"><rect x="0" y="0" width="140" height="170" rx="20" fill="#e8d8b0" stroke="#c8a870" stroke-width="5"/><path d="M20 40 H120 M20 80 H120 M20 120 H90" stroke="#a08850" stroke-width="7" stroke-linecap="round"/></g>'
    b += person(1420, 800, .78, -1, "page", "smile", hold=f'<g transform="translate(100 -40)">{spindle(0,0,20,.8)}{spindle(40,10,-10,.8)}</g>')
    b += person(1020, 820, .62, 1, "princess", "smile") + sparkles(r, 10, 100, 1500, 150, 450, GOLD)
    return svg(b, "#fff0d8", "#ffe8c8")


def a5():  # the princess climbs the winding stair and finds the old spinner in the tower
    r = R(5); b = f'<rect width="1600" height="900" fill="#e8d8f0"/><rect y="700" width="1600" height="200" fill="#c8b098"/>'
    b += "".join(f'<rect x="{x}" y="{y}" width="120" height="58" rx="10" fill="#d8c4e4" opacity=".7"/>' for x in range(-40, 1700, 140) for y in range(0, 640, 100))
    b += window(660, 90, 260, 340) + f'<path d="M0 900 L420 900 L420 840 Z" fill="#f4e4cc"/>'
    for i in range(7):
        b += f'<path d="M{80+i*92} {820-i*56} h110 q20 0 20 20 v22 h-150 Z" fill="{["#e8c8a0","#dbb88a"][i%2]}"/>'
    b += person(330, 580, 1.0, 1, "princess", "smile", arms="out")
    b += spinning_wheel(1180, 800, 1.5) + person(980, 800, 1.4, 1, "witch", "cross", cane=False, arms="out")
    b += spindle(1340, 520, -20, 1.4) + sparkles(r, 14, 100, 1500, 120, 700, "#fff6c8")
    return svg(b, "#e4dcf4", "#fff0f8")


def a7():  # the whole palace asleep: the King and Queen on the steps, guards, dogs, horses, the cook
    r = R(7); b = clouds(r, 4, 40, 200) + hills("#cfe8c8", "#b4dca8", 520) + ground(660, "#a8d898", "#98c888")
    b += castle(800, 640, 600, 440, "#f4d8e0", "#8a7ad8")
    b += "".join(f'<path d="M{690+i*38} 640 h30 v22 h-30 Z" fill="#e8c8d0"/>' for i in range(0)) + '<path d="M620 760 H980 L1020 820 H580 Z" fill="#e8d0a8"/><path d="M600 790 H1000 L1040 850 H560 Z" fill="#d8c090"/>'
    b += person(740, 800, .8, 1, "king", "smile", sleep=True) + person(870, 806, .78, -1, "queen", "smile", sleep=True)
    b += person(330, 800, .95, 1, "guard", "smile", sleep=True) + person(1260, 800, .95, -1, "guard", "smile", sleep=True)
    b += horse(1400, 860, .6, -1, "#fff", sleep=True) + f'<g transform="translate(160 840)"><ellipse cx="0" cy="-30" rx="60" ry="34" fill="#d8a868"/><circle cx="52" cy="-52" r="28" fill="#d8a868"/><ellipse cx="82" cy="-46" rx="14" ry="10" fill="#6a4a3a"/>{eye(58,-58,3.5,True)}<text x="80" y="-90" font-family="Georgia,serif" font-size="30" fill="#6a7ac8" font-style="italic">z</text></g>'
    b += person(1130, 800, .7, -1, "cook", "smile", sleep=True)
    b += f'<g transform="translate(1000 780)"><path d="M0 0 q-14 -40 0 -70 q14 -30 0 -60" stroke="#fff" stroke-width="16" fill="none" stroke-linecap="round" opacity=".8"/></g>'
    b += "".join(f'<text x="{x}" y="{y}" font-family="Georgia,serif" font-size="{s}" fill="#8a9ae0" font-style="italic" opacity=".9">z</text>' for x, y, s in ((600, 300, 44), (650, 250, 34), (1000, 280, 48), (1050, 220, 36), (800, 160, 40)))
    return svg(b, "#d8e8ff", "#fff6e6")


def a8():  # a hundred years: the palace hidden behind a great hedge of thorny bushes, moon and stars
    r = R(8); b = f'<circle cx="1300" cy="170" r="90" fill="#fff6c8"/><circle cx="1330" cy="150" r="90" fill="#2a3a78" opacity=".0"/>' + sparkles(r, 40, 0, 1600, 20, 400, "#fff6c8")
    b += f'<path d="M0 560 Q400 480 800 560 T1600 520 V900 H0 Z" fill="#3a5a8a"/>' + castle(800, 640, 420, 330, "#a8b0d8", "#6a5aa8", True, "#a8b0d8")
    b += thorns(r, -50, 1650, 760, 46, "#4a7a6a") + "".join(tree(x, 780, r.randint(380, 520), "#4a8a74", "#6a4a3a") for x in (80, 300, 1320, 1520))
    b += thorns(r, 400, 1200, 800, 22, "#5a8a74") + f'<path d="M0 820 Q500 780 1000 830 T1600 800 V900 H0 Z" fill="#2a4a6a"/>'
    b += "".join(f'<circle cx="{r.randint(0,1600)}" cy="{r.randint(560,860)}" r="3" fill="#fff6c8" opacity=".8"/>' for _ in range(40))
    return svg(b, "#2a3a78", "#7a8ac8")


def a9():  # the Prince meets the old man at the edge of the wood
    r = R(9); b = clouds(r, 5) + hills("#c8e8b0", "#a8d898", 500) + ground(700, "#98cc88", "#88bc78")
    b += "".join(tree(x, 700 + (x % 30), r.randint(320, 440), "#5aa874") for x in (1180, 1330, 1470, 1570)) + thorns(R(2), 1100, 1600, 720, 14, "#6a9a74")
    b += rider(300, 830, 1.2, 1)
    b += person(780, 830, 1.35, -1, "oldman", "smile", cane=True) + butterflies(r, 4, 100, 900, 200, 450) + sparkles(r, 8, 600, 1100, 200, 500, "#fff")
    return svg(b, "#cfeaff", "#fff6e6")


def a10():  # the Prince gallops into the wood; the thorns have turned into roses and part before him
    r = R(10); b = clouds(r, 4, 30, 160) + hills("#c8e8b0", "#a8d898", 520) + ground(720, "#98cc88", "#88bc78")
    b += "".join(tree(x, 700, r.randint(380, 480), "#5aa874") for x in (100, 1480)) + thorns(r, 420, 1250, 780, 30, "#79c28a", roses=True)
    b += "".join(rose_bush(x, 800, k) for x, k in ((250, 1.3), (480, 1.0), (1180, 1.1), (1390, 1.4)))
    b += rider(780, 830, 1.35, 1, "open")
    b += butterflies(r, 7, 100, 1500, 200, 600) + "".join(f'<ellipse cx="{x}" cy="{y}" rx="12" ry="7" fill="#ff9cb8"/>' for x, y in [(620, 720), (540, 700), (470, 760), (400, 690)]) + sparkles(r, 12, 100, 1500, 150, 650, "#fff")
    return svg(b, "#ffe8f0", "#fff6e6")


def a11():  # the courtyard of sleepers; the Prince steps over the sleeping King on the stairs
    r = R(11); b = f'<rect width="1600" height="900" fill="#d8ecff"/>' + clouds(r, 3, 30, 140) + castle(800, 560, 780, 500, "#f4d8e0", "#8a7ad8", False, "#ffb0c8")
    b += f'<path d="M0 640 Q800 600 1600 640 V900 H0 Z" fill="#e8dcc0"/>' + "".join(f'<ellipse cx="{x}" cy="{y}" rx="60" ry="10" fill="#d8c8a0"/>' for x, y in [(300, 760), (700, 700), (1200, 780), (1000, 840)])
    b += f'<path d="M620 560 H980 L1040 700 H560 Z" fill="#e8d0a8"/><path d="M580 640 H1020 L1080 760 H520 Z" fill="#d8c090"/>'
    b += person(160, 830, .85, 1, "cook", "open", sleep=True) + person(380, 800, .8, 1, "page", "open", sleep=True) + person(1240, 840, .85, -1, "guard", "smile", sleep=True) + person(1450, 810, .8, -1, "page", "smile", sleep=True)
    b += f'<g transform="translate(790 640)"><ellipse cx="-30" cy="0" rx="170" ry="46" fill="#c8453c"/><circle cx="-190" cy="-10" r="42" fill="{SKIN}"/>{eye(-204,-14,4.5,True)}{eye(-180,-14,4.5,True)}<path d="M-230 -2 Q-210 50 -150 24" fill="#f4efe6"/><path d="M-224 -42 L-218 -70 L-204 -52 L-190 -76 L-176 -52 L-164 -70 L-160 -42 Z" fill="{GOLD}"/><text x="-150" y="-60" font-family="Georgia,serif" font-size="34" fill="#6a7ac8" font-style="italic">z</text></g>'
    b += person(1010, 700, 0.78, -1, "prince", "open", arms="out") + sparkles(r, 10, 300, 1300, 150, 500, "#fff")
    return svg(b, "#d8ecff", "#fff6e6")


def a12():  # the princess asleep in the tower room; the Prince at the door
    r = R(12); b = f'<rect width="1600" height="900" fill="#f4e4f0"/><rect y="700" width="1600" height="200" fill="#d8b890"/>' + window(160, 110, 200, 300) + window(1240, 110, 200, 300)
    b += bed(800, 780, 720)
    b += f'<g transform="translate(800 690)"><circle cx="-270" cy="-110" r="48" fill="{SKIN}"/>{eye(-286,-116,4.5,True)}{eye(-258,-116,4.5,True)}<circle cx="-296" cy="-96" r="9" fill="{ROSE}" opacity=".55"/><path d="M-278 -90 Q-272 -82 -264 -90" stroke="{INK}" stroke-width="3.5" fill="none"/>'
    b += f'<path d="M-318 -120 Q-330 -60 -250 -50 Q-200 -50 -150 -70 L-140 -50 Q-250 -20 -330 -60 Z" fill="#3a2a2a"/><path d="M-310 -130 Q-310 -170 -270 -166 Q-230 -166 -226 -130 Q-250 -150 -310 -130 Z" fill="#3a2a2a"/><path d="M-290 -166 l10 -24 l12 16 l10 -20 l10 24 Z" fill="{GOLD}"/></g>'
    b += f'<text x="470" y="520" font-family="Georgia,serif" font-size="46" fill="#6a7ac8" font-style="italic">z</text><text x="510" y="470" font-family="Georgia,serif" font-size="34" fill="#8a9ae0" font-style="italic">z</text>'
    b += person(1330, 830, 1.35, -1, "prince", "open", arms="out") + sparkles(r, 20, 200, 1400, 100, 700, "#fff6c8")
    return svg(b, "#f4e4f0", "#fff0f8")


def a13():  # the kiss; the whole palace wakes: golden light, yawning king and queen, cheerful guards
    r = R(13); b = f'<rect width="1600" height="900" fill="#fff0d0"/><circle cx="800" cy="420" r="520" fill="#ffe8a8" opacity=".5"/><circle cx="800" cy="420" r="340" fill="#fff6c8" opacity=".6"/>'
    b += f'<rect y="700" width="1600" height="200" fill="#d8b890"/>' + window(110, 110, 170, 260) + window(1320, 110, 170, 260)
    b += person(660, 830, 1.5, 1, "prince", "smile", arms="out") + person(960, 830, 1.5, -1, "princess", "smile", arms="out")
    b += f'<path d="M800 470 q-40 -40 0 -76 q40 36 0 76" fill="#ff7aa8"/>' + sparkles(r, 50, 100, 1500, 80, 760, "#fff") + sparkles(r, 20, 400, 1200, 200, 500, GOLD)
    b += person(190, 830, .85, 1, "king", "open", arms="up") + person(1430, 830, .85, -1, "queen", "open", arms="up")
    return svg(b, "#fff0d0", "#fff8e8")


def a14():  # the wedding feast
    r = R(14); b = hall("#fff0e0", "#e8c890") + window(150, 110, 170, 260) + window(1280, 110, 170, 260)
    b += f'<path d="M0 60 Q400 160 800 60 T1600 60" stroke="#e8c070" stroke-width="12" fill="none"/>' + "".join(f'<circle cx="{x}" cy="{90+int(40*math.sin(x/130))}" r="16" fill="{r.choice(["#ff7aa8","#ffd36b","#a8d8ff","#c8f0a8"])}"/>' for x in range(60, 1600, 110))
    b += f'<rect x="220" y="590" width="1160" height="80" rx="14" fill="#fff"/><rect x="240" y="670" width="1120" height="50" fill="#c8a068" opacity=".5"/>'
    b += f'<g transform="translate(800 590)"><rect x="-90" y="-80" width="180" height="80" rx="14" fill="#fff4f8"/><rect x="-60" y="-140" width="120" height="60" rx="12" fill="#ffd8e4"/><rect x="-34" y="-190" width="68" height="50" rx="10" fill="#fff4f8"/><circle cx="0" cy="-204" r="12" fill="#ff7aa8"/></g>'
    b += "".join(f'<ellipse cx="{x}" cy="584" rx="40" ry="10" fill="{GOLD}"/>' for x in (330, 450, 1150, 1270))
    b += person(560, 800, 1.2, 1, "prince", "smile") + person(1040, 800, 1.2, -1, "princess", "smile")
    b += person(250, 800, .95, 1, "king", "smile", arms="up") + person(1350, 800, .95, -1, "queen", "smile", arms="up")
    b += fairy_set(380, 800, 3, .7, 130) + sparkles(r, 30, 100, 1500, 150, 600, GOLD) + "".join(f'<path d="M{x} {y} q10 -30 20 0 q-10 30 -20 0" fill="#ff7aa8" opacity=".8"/>' for x, y in [(520, 300), (1040, 260), (800, 340)])
    return svg(b, "#fff0d8", "#ffe8c8")


def cover(ru=False):
    r = R(99)
    b = sparkles(r, 90, 0, 3000, 60, 2900, "#fff") + clouds(r, 5, 1000, 1500)
    b += '<g transform="scale(1.9)">' + hills("#cfd8f8", "#b4c4ec", 800) + '</g>'
    b += f'<g transform="translate(1500 2330) scale(2.3)">{castle(0, 0, 440, 360, "#f4d8e0", "#8a7ad8", True)}</g>'
    b += f'<path d="M0 2400 Q700 2300 1500 2380 T3000 2330 V3000 H0 Z" fill="#bfe0a8"/>'
    b += "".join(f'<g transform="translate({x} 2700) scale({k})">{rose_bush(0, 0, 1.0)}</g>' for x, k in ((330, 3.2), (800, 2.4), (2200, 2.4), (2680, 3.2)))
    b += f'<g transform="translate(1500 2900) scale(2.6)">{bed(0, 0, 440)}</g>'
    b += sparkles(r, 100, 0, 3000, 40, 2900, "#fff")
    if ru: T = ("ВАСИЛИЙ ЖУКОВСКИЙ", ("Спящая", "царевна"))
    else: T = ("VASILY ZHUKOVSKY", ("The Sleeping", "Princess"))
    fs = 300
    b += (f'<text x="1500" y="330" text-anchor="middle" font-family="Georgia, serif" font-size="100" letter-spacing="26" fill="#3a3a88">{T[0]}</text>'
          f'<text x="1500" y="640" text-anchor="middle" font-family="Georgia, serif" font-weight="bold" font-size="{fs}" fill="#3a3a88">{T[1][0]}</text>'
          f'<text x="1500" y="940" text-anchor="middle" font-family="Georgia, serif" font-weight="bold" font-size="{fs}" fill="#3a3a88">{T[1][1]}</text>'
          f'<rect x="1200" y="1080" width="600" height="10" rx="5" fill="#e0a020"/>')
    return svg(b, "#a8c8ff", "#fdeef4", 3000, 3000)


FILES = {"1_brook": a1, "2_feast": a2, "3_witch": a3, "4_decree": a4, "5_tower": a5, "7_asleep": a7, "8_thorns": a8, "9_old_man": a9,
         "10_roses": a10, "11_courtyard": a11, "12_bedroom": a12, "13_awake": a13, "14_wedding": a14, "cover": cover, "cover_ru": lambda: cover(True)}
if __name__ == "__main__":
    for n, fn in FILES.items():
        open(f"{OUT}/{n}.svg", "w", encoding="utf-8").write(fn()); print("wrote", n)
