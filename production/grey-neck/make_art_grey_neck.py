#!/usr/bin/env python3
"""Illustrations and cover for "Grey Neck" as SVG, soft bright rounded picture-book style for children:
golden autumn, pale winter blues, warm cottage light; round friendly faces, nothing sharp or frightening."""
import random, math, os
OUT = "art"; os.makedirs(OUT, exist_ok=True)
INK, GOLD, RED, BROWN, ROSE = "#4a3326", "#ffd36b", "#e0564a", "#9a6a46", "#ff9c8c"


def R(s): return random.Random(s)


def svg(body, c1="#bfe3ff", c2="#fff6e6", w=1600, h=900):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}"><defs><linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">'
            f'<stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient></defs><rect width="{w}" height="{h}" fill="url(#sky)"/>{body}</svg>')


def flakes(r, n, w=1600, h=900, op=.9, big=6): return "".join(f'<circle cx="{r.randint(0,w)}" cy="{r.randint(0,h)}" r="{r.uniform(2,big):.1f}" fill="#fff" opacity="{op}"/>' for _ in range(n))


def stars(r, n, x0=0, x1=1600, y0=0, y1=500):
    return "".join(f'<circle cx="{r.randint(x0,x1)}" cy="{r.randint(y0,y1)}" r="{r.uniform(2,5):.1f}" fill="#fff6c8" opacity="{r.uniform(.6,1):.2f}"/>' for _ in range(n))


def hills(col1, col2, y=520):
    return (f'<path d="M0 {y} Q250 {y-190} 520 {y-60} T1000 {y-120} T1600 {y-40} V900 H0 Z" fill="{col1}"/>'
            f'<path d="M0 {y+80} Q300 {y-60} 700 {y+20} T1300 {y-30} T1600 {y+30} V900 H0 Z" fill="{col2}"/>')


def ground(y, col, shade, w=1600, h=900):
    return (f'<path d="M0 {y} Q300 {y-40} 650 {y-8} T1300 {y-18} T{w} {y-24} V{h} H0 Z" fill="{col}"/>'
            f'<path d="M0 {y+90} Q500 {y+40} 900 {y+100} T{w} {y+60} V{h} H0 Z" fill="{shade}" opacity=".6"/>')


def river(y0=560, y1=900, col="#7fb4dc", hi="#a9d2ee"):
    return (f'<path d="M0 {y0} Q400 {y0-30} 800 {y0+10} T1600 {y0-10} V{y1} H0 Z" fill="{col}"/>'
            f'<path d="M80 {y0+60} q60 -14 120 0 M500 {y0+110} q70 -16 140 0 M1100 {y0+70} q60 -14 120 0 M820 {y0+150} q80 -16 160 0" stroke="{hi}" stroke-width="7" fill="none" stroke-linecap="round"/>')


def birch(x, y, h, leaf="#ffc83a", bare=False, snowy=False):
    s = f'<g transform="translate({x} {y})"><rect x="-14" y="{-h}" width="28" height="{h}" rx="12" fill="#f4efe6"/>'
    s += "".join(f'<rect x="-14" y="{-h*f}" width="{14+8*(i%2)}" height="9" rx="4" fill="#4a3326" opacity=".7"/>' for i, f in enumerate((.2, .38, .55, .72, .88)))
    if snowy: s += f'<path d="M-4 {-h*.5} Q-80 {-h*.62} -110 {-h*.5} M4 {-h*.7} Q70 {-h*.84} 100 {-h*.72}" stroke="#f4efe6" stroke-width="10" fill="none" stroke-linecap="round"/>'
    if not bare:
        s += f'<circle cx="0" cy="{-h-30}" r="{h*.28}" fill="{leaf}"/><circle cx="{-h*.2}" cy="{-h*.82}" r="{h*.22}" fill="{leaf}" opacity=".95"/><circle cx="{h*.2}" cy="{-h*.86}" r="{h*.22}" fill="#ffb02e" opacity=".95"/>'
    return s + '</g>'


def pine(x, y, h, col="#4a9a78", snow=True):
    s = f'<rect x="{x-9}" y="{y-34}" width="18" height="38" rx="6" fill="{BROWN}"/>'
    for k in range(3):
        yy = y - 30 - h * .24 * k; w = h * .26 * (1 - k * .22)
        s += f'<path d="M{x-w:.0f} {yy:.0f} Q{x} {yy-h*.42:.0f} {x+w:.0f} {yy:.0f} Q{x} {yy+14:.0f} {x-w:.0f} {yy:.0f} Z" fill="{col}"/>'
        if snow: s += f'<path d="M{x-w*.7:.0f} {yy-8:.0f} Q{x} {yy-h*.38:.0f} {x+w*.7:.0f} {yy-8:.0f} Q{x} {yy-h*.2:.0f} {x-w*.7:.0f} {yy-8:.0f} Z" fill="#fff" opacity=".8"/>'
    return s


def reeds(x, y, n=5, h=150):
    return "".join(f'<path d="M{x+i*14} {y} Q{x+i*14+10} {y-h*.6} {x+i*14+(-8 if i%2 else 12)} {y-h-i*6}" stroke="#a8884a" stroke-width="6" fill="none" stroke-linecap="round"/><ellipse cx="{x+i*14+(-8 if i%2 else 12)}" cy="{y-h-i*6-14}" rx="7" ry="18" fill="#7a4a2a"/>' for i in range(n))


def eye(cx, cy, r=7, look=0):
    return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{INK}"/><circle cx="{cx+r*.3+look}" cy="{cy-r*.3}" r="{r*.32}" fill="#fff"/>'


def duck(x, y, s=1.0, flip=1, kind="grey", mood="smile", droop=False, swim=False, head_up=True):
    """A friendly duck standing/sitting with feet (or waterline) at (x, y), about 190 units tall. kind: grey (Grey Neck), mother, drake."""
    body = {"grey": "#a9a39a", "mother": "#b98a5a", "drake": "#9a9aa4"}[kind]
    belly = {"grey": "#dcd6cc", "mother": "#e4c9a0", "drake": "#e8e4dc"}[kind]
    g = f'<g transform="translate({x} {y}) scale({s*flip} {s})">'
    if not swim:
        g += f'<ellipse cx="0" cy="4" rx="90" ry="12" fill="#000" opacity=".09"/>'
        g += f'<path d="M-18 -26 L-18 0 M-26 0 H0 M18 -26 L18 0 M10 0 H36" stroke="#f2a03a" stroke-width="9" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
    g += f'<path d="M-80 -60 L-130 -96 Q-112 -62 -120 -40 Z" fill="{body}"/>'
    g += f'<ellipse cx="0" cy="-62" rx="92" ry="56" fill="{body}"/><ellipse cx="14" cy="-48" rx="66" ry="34" fill="{belly}" opacity=".9"/>'
    if droop:
        g += f'<path d="M-50 -92 Q-10 -110 30 -88 Q10 -40 -26 -26 Q-44 -50 -50 -92 Z" fill="#8a8478"/>' + ('' if swim else '<path d="M-26 -26 Q-30 -2 -22 14" stroke="#8a8478" stroke-width="24" fill="none" stroke-linecap="round"/>')
    else:
        g += f'<path d="M-56 -84 Q-10 -110 36 -80 Q10 -34 -30 -30 Q-52 -52 -56 -84 Z" fill="#8f8a7e"/><path d="M-30 -70 Q-6 -84 14 -72" stroke="#fff" stroke-width="5" fill="none" opacity=".6" stroke-linecap="round"/>'
    neck_col = {"grey": "#9aa0a8", "mother": "#b98a5a", "drake": "#2f9a6a"}[kind]
    hy = -140 if head_up else -112
    g += f'<path d="M44 -84 Q70 {hy+30} 70 {hy+10} L100 {hy+10} Q92 {hy+40} 74 -70 Z" fill="{neck_col}"/>'
    g += f'<circle cx="82" cy="{hy}" r="42" fill="{neck_col}"/>'
    if kind == "drake": g += f'<path d="M52 -96 Q70 -86 100 -96" stroke="#fff" stroke-width="8" fill="none" stroke-linecap="round"/>'
    if kind == "grey": g += f'<path d="M50 -92 Q76 -76 106 -92" stroke="#e8e4dc" stroke-width="10" fill="none" stroke-linecap="round"/>'
    g += f'<ellipse cx="126" cy="{hy+10}" rx="30" ry="14" fill="{"#ffd040" if kind=="drake" else "#f2a03a"}"/><path d="M104 {hy+10} Q128 {hy+16} 154 {hy+8}" stroke="#c07820" stroke-width="3" fill="none"/>'
    g += eye(92, hy - 8, 7) + f'<circle cx="74" cy="{hy+8}" r="9" fill="{ROSE}" opacity=".55"/>'
    if mood == "sad": g += f'<path d="M80 {hy-26} Q92 {hy-20} 106 {hy-24}" stroke="{INK}" stroke-width="4" fill="none" stroke-linecap="round"/><path d="M96 {hy+4} q4 14 0 26" stroke="#8cc4ee" stroke-width="6" fill="none" stroke-linecap="round"/>'
    elif mood == "cross": g += f'<path d="M78 {hy-24} L106 {hy-16}" stroke="{INK}" stroke-width="5" stroke-linecap="round"/>'
    if swim: g += f'<ellipse cx="0" cy="2" rx="120" ry="16" fill="#fff" opacity=".35"/>'
    return g + '</g>'


def fox(x, y, s=1.0, flip=1, pose="sit", mood="sly"):
    """A friendly orange fox, feet at (x, y). pose: sit, crawl, run."""
    g = f'<g transform="translate({x} {y}) scale({s*flip} {s})"><ellipse cx="0" cy="4" rx="120" ry="12" fill="#000" opacity=".08"/>'
    if pose == "crawl":
        g += f'<path d="M-100 -40 Q-230 -80 -250 -20 Q-200 -10 -120 -20 Z" fill="#f28a2e"/><path d="M-240 -34 Q-256 -20 -236 -12 Z" fill="#fff"/>'
        g += f'<ellipse cx="-10" cy="-44" rx="118" ry="38" fill="#f28a2e"/><ellipse cx="20" cy="-30" rx="80" ry="20" fill="#fff4e0"/>'
        g += f'<rect x="-70" y="-26" width="22" height="26" rx="10" fill="#6a3a2a"/><rect x="40" y="-26" width="22" height="26" rx="10" fill="#6a3a2a"/>'
        hx, hy = 112, -50
    elif pose == "run":
        g += f'<path d="M-90 -90 Q-240 -170 -280 -90 Q-230 -70 -110 -70 Z" fill="#f28a2e"/><path d="M-270 -112 Q-292 -96 -268 -84 Z" fill="#fff"/>'
        g += f'<ellipse cx="-10" cy="-90" rx="110" ry="42" fill="#f28a2e" transform="rotate(-8 -10 -90)"/>'
        g += f'<path d="M-70 -70 L-120 -20 M60 -60 L120 -20" stroke="#6a3a2a" stroke-width="22" stroke-linecap="round"/>'
        hx, hy = 112, -120
    else:
        g += f'<path d="M-70 -40 Q-210 -30 -200 -130 Q-150 -170 -120 -100 Q-100 -70 -60 -70 Z" fill="#f28a2e"/><path d="M-196 -122 Q-210 -140 -180 -148 Q-150 -150 -158 -132 Z" fill="#fff"/>'
        g += f'<ellipse cx="-10" cy="-86" rx="74" ry="80" fill="#f28a2e"/><ellipse cx="20" cy="-70" rx="40" ry="62" fill="#fff4e0"/>'
        g += f'<rect x="-30" y="-30" width="26" height="30" rx="12" fill="#6a3a2a"/><rect x="14" y="-30" width="26" height="30" rx="12" fill="#6a3a2a"/>'
        hx, hy = 30, -200
    g += f'<path d="M{hx-34} {hy-20} L{hx-30} {hy-84} L{hx+6} {hy-40} Z" fill="#f28a2e"/><path d="M{hx-26} {hy-30} L{hx-26} {hy-66} L{hx-6} {hy-42} Z" fill="#6a3a2a"/>'
    g += f'<path d="M{hx+22} {hy-34} L{hx+44} {hy-92} L{hx+62} {hy-34} Z" fill="#f28a2e"/><path d="M{hx+34} {hy-38} L{hx+46} {hy-72} L{hx+54} {hy-38} Z" fill="#6a3a2a"/>'
    g += f'<ellipse cx="{hx+14}" cy="{hy}" rx="56" ry="46" fill="#f28a2e"/><path d="M{hx+8} {hy+10} Q{hx+56} {hy+4} {hx+98} {hy+22} Q{hx+60} {hy+52} {hx+10} {hy+40} Z" fill="#fff4e0"/>'
    g += f'<circle cx="{hx+98}" cy="{hy+20}" r="9" fill="{INK}"/>'
    g += f'<path d="M{hx+22} {hy-14} Q{hx+38} {hy-26} {hx+54} {hy-14}" stroke="{INK}" stroke-width="5" fill="none" stroke-linecap="round"/><path d="M{hx+24} {hy-6} Q{hx+38} {hy+4} {hx+54} {hy-6}" stroke="{INK}" stroke-width="6" fill="none" stroke-linecap="round"/>'
    g += f'<path d="M{hx+56} {hy+28} Q{hx+74} {hy+42} {hx+90} {hy+30}" stroke="{INK}" stroke-width="4" fill="none" stroke-linecap="round"/>'
    return g + '</g>'


def hare(x, y, s=1.0, flip=1, pose="sit", mood="smile", winter=True):
    body, belly = ("#e6e8ee", "#fff") if winter else ("#b8a088", "#eadfce")
    g = f'<g transform="translate({x} {y}) scale({s*flip} {s})"><ellipse cx="0" cy="4" rx="80" ry="10" fill="#000" opacity=".08"/>'
    if pose == "run":
        g += f'<ellipse cx="-4" cy="-80" rx="90" ry="46" fill="{body}"/><circle cx="-96" cy="-84" r="14" fill="#fff"/><path d="M-60 -50 L-120 -4 M50 -50 L100 -4" stroke="{body}" stroke-width="26" stroke-linecap="round"/>'
        hx, hy = 84, -104
    else:
        g += f'<ellipse cx="-4" cy="-66" rx="56" ry="64" fill="{body}"/><ellipse cx="10" cy="-50" rx="30" ry="42" fill="{belly}"/><circle cx="-56" cy="-34" r="16" fill="#fff"/>'
        g += f'<ellipse cx="-14" cy="-10" rx="32" ry="12" fill="{body}"/><ellipse cx="24" cy="-8" rx="26" ry="9" fill="{body}"/>'
        g += f'<path d="M20 -90 Q44 -70 54 -52" stroke="{body}" stroke-width="20" fill="none" stroke-linecap="round"/>'
        hx, hy = 24, -150
    g += f'<path d="M{hx-12} {hy-30} Q{hx-34} {hy-110} {hx-8} {hy-130} Q{hx+10} {hy-90} {hx+6} {hy-30} Z" fill="{body}"/><path d="M{hx-10} {hy-40} Q{hx-24} {hy-96} {hx-8} {hy-114}" stroke="{ROSE}" stroke-width="6" fill="none" opacity=".7"/>'
    g += f'<path d="M{hx+14} {hy-30} Q{hx+30} {hy-100} {hx+56} {hy-104} Q{hx+54} {hy-60} {hx+34} {hy-26} Z" fill="{body}"/><path d="M{hx+22} {hy-40} Q{hx+34} {hy-86} {hx+50} {hy-92}" stroke="{ROSE}" stroke-width="6" fill="none" opacity=".7"/>'
    g += f'<circle cx="{hx+6}" cy="{hy}" r="44" fill="{body}"/><circle cx="{hx+50}" cy="{hy+16}" r="8" fill="{ROSE}"/>' + eye(hx + 28, hy - 8, 7)
    g += f'<circle cx="{hx-14}" cy="{hy+14}" r="10" fill="{ROSE}" opacity=".5"/>'
    if mood == "scared": g += f'<ellipse cx="{hx+44}" cy="{hy+34}" rx="8" ry="10" fill="#b04a3a"/><path d="M{hx+14} {hy-24} L{hx+42} {hy-30}" stroke="{INK}" stroke-width="4" stroke-linecap="round"/>'
    elif mood == "laugh": g += f'<path d="M{hx+22} {hy+24} Q{hx+44} {hy+50} {hx+62} {hy+24} Z" fill="#b04a3a"/>'
    else: g += f'<path d="M{hx+30} {hy+26} Q{hx+44} {hy+38} {hx+58} {hy+26}" stroke="{INK}" stroke-width="4" fill="none" stroke-linecap="round"/>'
    return g + '</g>'


def hunter(x, y, s=1.0, flip=1, skis=False, hold="", mood="smile", sit=False):
    """A kind old hunter (Akintich) with a white beard, a fur hat and a brown sheepskin coat, feet at (x, y), about 330 units tall."""
    g = f'<g transform="translate({x} {y}) scale({s*flip} {s})"><ellipse cx="0" cy="4" rx="100" ry="12" fill="#000" opacity=".1"/>'
    if skis: g += f'<path d="M-130 8 Q-60 -2 150 8" stroke="#c8944a" stroke-width="16" fill="none" stroke-linecap="round"/><path d="M-130 8 Q-150 4 -156 -10" stroke="#c8944a" stroke-width="16" fill="none" stroke-linecap="round"/>'
    if sit:
        g += f'<path d="M-70 -60 L-70 -20 H60 L60 -60 Z" fill="#5a4a3a"/><rect x="40" y="-30" width="60" height="30" rx="14" fill="#3a2a1a"/>'
        g += f'<path d="M-62 -230 Q0 -270 62 -230 L86 -50 Q0 -20 -86 -50 Z" fill="#b57a4a"/><path d="M-70 -50 Q0 -24 70 -50 L70 -34 Q0 -8 -70 -34 Z" fill="#fff4e0"/>'
        by = -260
    else:
        g += f'<rect x="-34" y="-86" width="26" height="86" rx="12" fill="#5a4a3a"/><rect x="8" y="-86" width="26" height="86" rx="12" fill="#5a4a3a"/>'
        g += f'<path d="M-62 -250 Q0 -290 62 -250 L84 -70 Q0 -40 -84 -70 Z" fill="#b57a4a"/><path d="M-84 -70 Q0 -40 84 -70 L82 -50 Q0 -20 -82 -50 Z" fill="#fff4e0"/><rect x="-80" y="-140" width="160" height="14" fill="#e0564a" opacity=".8"/>'
        by = -270
    g += f'<path d="M-60 {by+30} L-96 {by+110}" stroke="#b57a4a" stroke-width="28" stroke-linecap="round"/><circle cx="-96" cy="{by+112}" r="16" fill="#ffdcbd"/>'
    g += f'<path d="M60 {by+30} L96 {by+100}" stroke="#b57a4a" stroke-width="28" stroke-linecap="round"/><circle cx="98" cy="{by+104}" r="16" fill="#ffdcbd"/>' + hold
    g += f'<circle cx="0" cy="{by-34}" r="50" fill="#ffdcbd"/><path d="M-52 {by-26} Q-56 {by+60} 0 {by+64} Q56 {by+60} 52 {by-26} Q40 {by+10} 0 {by+10} Q-40 {by+10} -52 {by-26} Z" fill="#fff"/>'
    g += f'<path d="M-60 {by-50} Q-64 {by-124} 0 {by-122} Q64 {by-124} 60 {by-50} Q0 {by-84} -60 {by-50} Z" fill="#8a5a3a"/><path d="M-62 {by-50} Q-76 {by-10} -62 {by+6} L-46 {by-30} Z" fill="#8a5a3a"/><path d="M62 {by-50} Q76 {by-10} 62 {by+6} L46 {by-30} Z" fill="#8a5a3a"/>'
    g += f'<path d="M-40 {by-52} Q0 {by-40} 40 {by-52}" stroke="#fff" stroke-width="12" fill="none" stroke-linecap="round" opacity=".9"/>'
    g += f'<circle cx="-18" cy="{by-30}" r="5.5" fill="{INK}"/><circle cx="18" cy="{by-30}" r="5.5" fill="{INK}"/><circle cx="0" cy="{by-14}" r="11" fill="{ROSE}"/>'
    g += (f'<path d="M-14 {by+12} Q0 {by+26} 14 {by+12}" stroke="{INK}" stroke-width="4" fill="none" stroke-linecap="round"/>' if mood == "smile" else f'<ellipse cx="0" cy="{by+16}" rx="12" ry="9" fill="#b04a3a"/>')
    return g + '</g>'


def gun(x1, y1, x2, y2): return f'<path d="M{x1} {y1} L{x2} {y2}" stroke="#4a3a2a" stroke-width="12" stroke-linecap="round"/><path d="M{x1} {y1} L{x1+(x2-x1)*.3} {y1+(y2-y1)*.3}" stroke="#8a5a3a" stroke-width="16" stroke-linecap="round"/>'


def ice_edge(y, col="#e4f4ff"):
    return (f'<path d="M0 {y} Q200 {y-30} 420 {y+10} T900 {y-6} T1250 {y+10} T1600 {y-14} V900 H0 Z" fill="{col}"/>'
            f'<path d="M0 {y} Q200 {y-30} 420 {y+10} T900 {y-6} T1250 {y+10} T1600 {y-14}" stroke="#fff" stroke-width="10" fill="none"/>')


def hole(cx, cy, rx, ry, water="#4a86bc", n=1):
    return (f'<ellipse cx="{cx}" cy="{cy}" rx="{rx+18}" ry="{ry+10}" fill="#cfeaff"/><ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="{water}"/>'
            f'<path d="M{cx-rx*.6} {cy-ry*.2} q{rx*.3} -10 {rx*.6} 0" stroke="#a9d2ee" stroke-width="5" fill="none" stroke-linecap="round"/>')


def mist(y, op=.5): return f'<rect x="0" y="{y}" width="1600" height="180" fill="#fff" opacity="{op}"/><ellipse cx="400" cy="{y+30}" rx="500" ry="60" fill="#fff" opacity="{op*.8}"/><ellipse cx="1250" cy="{y+60}" rx="500" ry="60" fill="#fff" opacity="{op*.8}"/>'


def flock(x, y, n, s=1.0, col="#7a7468", spread=1.0):
    """Little V-shaped flying ducks (simple bird silhouettes)."""
    b = ""
    for i in range(n):
        k = (i + 1) // 2; side = 1 if i % 2 else -1
        px, py = x + side * k * 70 * spread * s, y + k * 46 * s
        b += (f'<g transform="translate({px:.0f} {py:.0f}) scale({s})"><path d="M-40 0 Q-20 -30 0 -4 Q20 -30 40 0 Q20 -12 0 6 Q-20 -12 -40 0 Z" fill="{col}"/>'
              f'<ellipse cx="0" cy="2" rx="14" ry="9" fill="{col}"/><circle cx="14" cy="-2" r="6" fill="{col}"/></g>')
    return b


def sparkles(r, n, x0=0, x1=1600, y0=0, y1=900, col="#fff"):
    s = ""
    for _ in range(n):
        x, y, k = r.randint(x0, x1), r.randint(y0, y1), r.uniform(5, 12)
        s += f'<path d="M{x} {y-k} L{x+k*.28} {y-k*.28} L{x+k} {y} L{x+k*.28} {y+k*.28} L{x} {y+k} L{x-k*.28} {y+k*.28} L{x-k} {y} L{x-k*.28} {y-k*.28} Z" fill="{col}" opacity=".9"/>'
    return s


# ---------------------------------------------------------------------------------------------- pictures
def a1():  # autumn river, birds get ready
    r = R(1); b = hills("#e8b86a", "#d89a4a", 470) + river(560, 900, "#8bbbd8")
    b += "".join(birch(x, 560 + (x % 50), r.randint(260, 340)) for x in (90, 230, 1380, 1520))
    b += flock(700, 150, 9, 1.0, "#7a7468") + flock(1150, 90, 5, .8, "#8a8478")
    b += duck(520, 700, .9, 1, "mother", swim=True) + duck(760, 760, .75, -1, "drake", swim=True) + duck(1000, 690, .8, 1, "grey", swim=True) + duck(1220, 770, .7, -1, "mother", swim=True)
    b += reeds(60, 760, 5, 140) + reeds(1470, 800, 5, 160)
    b += "".join(f'<path d="M{r.randint(0,1600)} {r.randint(150,500)} q12 -8 22 6 q-6 12 -22 -6" fill="{c}"/>' for c in ["#ff9c3a", "#e0564a", "#ffc83a"] * 6)
    return svg(b, "#ffe8b8", "#fff4dc")


def a2():  # the Drake grumbles at the Mother Duck on the bank
    r = R(2); b = hills("#e8b86a", "#d89a4a", 480) + river(640, 900, "#8bbbd8") + f'<path d="M0 620 Q500 560 1000 620 T1600 600 V900 H0 Z" fill="#d8a85a"/><path d="M0 700 Q600 650 1100 700 T1600 690 V900 H0 Z" fill="#c8944a" opacity=".6"/>'
    b += birch(140, 640, 320) + birch(1480, 650, 300, "#ff9c3a")
    b += duck(560, 790, 1.5, 1, "drake", "cross") + duck(1040, 800, 1.45, -1, "mother", "sad")
    b += flock(820, 160, 5, .8, "#8a8478") + reeds(1330, 860, 4, 140)
    b += "".join(f'<ellipse cx="{r.randint(50,1550)}" cy="{r.randint(640,880)}" rx="22" ry="8" fill="#ffb02e" opacity=".7" transform="rotate({r.randint(-25,25)} 0 0)"/>' for _ in range(14))
    return svg(b, "#ffe8b8", "#fff4dc")


def a3():  # Mother and little Grey Neck with the hurt wing
    r = R(3); b = hills("#d8c9a0", "#c8b88a", 500) + river(620, 900, "#9cc4dc") + "".join(birch(x, 640, 280, "#ffd36b") for x in (110, 1500))
    b += duck(560, 760, 1.55, 1, "mother", "smile", swim=True)
    b += duck(900, 800, 1.1, -1, "grey", "sad", droop=True, swim=True)
    b += f'<path d="M780 700 q-12 -50 20 -86" stroke="{ROSE}" stroke-width="5" fill="none" opacity="0"/>'
    b += reeds(1380, 840, 5, 150) + sparkles(r, 10, 300, 1300, 200, 500, "#fff6c8")
    return svg(b, "#fff0cc", "#fff8ea")


def a4():  # Mother comforts Grey Neck; others pack up behind
    r = R(4); b = hills("#e0b868", "#cfa05a", 480) + river(600, 900, "#98c2dc") + birch(120, 620, 300, "#ffa83a") + birch(1490, 630, 280, "#ffd36b")
    b += duck(560, 790, 1.7, 1, "mother", "smile", swim=True) + duck(860, 800, 1.2, -1, "grey", "smile", droop=True, swim=True)
    b += duck(1150, 720, .8, -1, "mother", swim=True) + duck(1320, 760, .7, -1, "drake", swim=True) + duck(1250, 680, .6, -1, "grey", swim=True)
    b += f'<g fill="{ROSE}" opacity=".85"><path d="M700 470 q-30 -30 -4 -50 q18 6 4 20 q22 -22 42 0 q4 20 -42 30 Z"/></g>'
    b += reeds(60, 840, 5, 150) + flock(900, 150, 7, .8, "#8a8478")
    return svg(b, "#ffe8b8", "#fff4dc")


def a5():  # cranes flying south, Grey Neck watching
    r = R(5); b = hills("#c9b8c8", "#b8a0b0", 520) + river(640, 900, "#98b8d4") + birch(1450, 640, 300, "#ffa83a", bare=False) + reeds(1250, 860, 4, 140)
    b += flock(560, 150, 9, 1.35, "#ffffff", 1.2).replace('fill="#ffffff"', 'fill="#fffaf0"')
    b += flock(1100, 240, 5, 1.0, "#f8ecec")
    b += duck(520, 800, 1.5, 1, "grey", "sad", droop=True, swim=True, head_up=True)
    b += "".join(f'<path d="M{r.randint(100,1500)} {r.randint(120,420)} q10 -6 18 4 q-4 10 -18 -4" fill="#e0564a" opacity=".8"/>' for _ in range(8))
    return svg(b, "#f6d8d0", "#fdeee0")


def a6():  # the big flock lifts off in the morning mist, in a triangle
    r = R(6); b = hills("#c8c4cc", "#b4b0bc", 500) + river(620, 900, "#a8c0d8") + mist(560, .6)
    b += flock(800, 120, 17, 1.0, "#6c6a78", 1.05)
    b += f'<g opacity=".95">{duck(520, 790, 1.3, 1, "mother", "sad", swim=True)}</g>'
    b += "".join(f'<ellipse cx="{x}" cy="{y}" rx="80" ry="10" fill="#fff" opacity=".6"/>' for x, y in ((300, 840), (900, 860), (1300, 820)))
    b += birch(100, 640, 300, "#ffc060") + birch(1500, 650, 280, "#ffc060")
    return svg(b, "#e8e4ee", "#fdf4ea")


def a7():  # Grey Neck alone on the empty river, a tear, the flock far away
    r = R(7); b = hills("#d8c8b8", "#c8b4a0", 510) + river(600, 900, "#8fb4d0") + flock(1300, 110, 9, .38, "#9a98a4", 1.0)
    b += duck(780, 780, 1.9, 1, "grey", "sad", droop=True, swim=True)
    b += birch(110, 640, 330, "#e8a040") + birch(1500, 640, 300, "#e8a040", bare=True) + reeds(1250, 850, 4, 150)
    b += "".join(f'<path d="M{r.randint(100,1500)} {r.randint(100,500)} q10 -6 18 4 q-4 10 -18 -4" fill="#c8884a" opacity=".8"/>' for _ in range(10))
    return svg(b, "#e8dcd4", "#f6ece0")


def a8():  # first frost on the river, thin ice at the edges, Grey Neck
    r = R(8); b = hills("#bcd0e0", "#a8c0d8", 500) + river(560, 900, "#7fb0d8") + "".join(pine(x, 600, r.randint(380, 520), "#4a8a74", False) for x in (80, 260, 1380, 1530))
    b += ice_edge(700, "#e8f6ff") + f'<path d="M0 700 Q200 670 420 710 T900 694 T1250 710 T1600 686 V900 H0 Z" fill="#e8f6ff" opacity="0"/>'
    b += f'<path d="M0 560 Q400 530 800 570 T1600 550 V660 Q1200 640 800 670 T0 650 Z" fill="#7fb0d8"/>'
    b += duck(780, 640, 1.2, 1, "grey", "sad", droop=True, swim=True)
    b += "".join(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="12" fill="#f4fbff" opacity=".9"/>' for x, y, rx in ((120, 640, 120), (340, 680, 90), (1300, 650, 140), (1500, 630, 80)))
    b += mist(520, .35) + flakes(r, 40, 1600, 900, .8, 5)
    return svg(b, "#cfe6f6", "#f0f8ff")


def a9():  # Grey Neck meets the Hare in the forest edge
    r = R(9); b = f'<rect y="400" width="1600" height="500" fill="#e4eef6"/>' + hills("#a8c0d0", "#98b4c8", 450)
    b += "".join(pine(x, 700 + (x % 40), r.randint(420, 560), "#4a8a74") for x in (60, 240, 1380, 1520))
    b += ground(660, "#f6fbff", "#dcebfa") + "".join(birch(x, 650, 280, bare=True, snowy=True) for x in (420, 1180))
    b += duck(520, 810, 1.25, 1, "grey", "smile", droop=True) + hare(1020, 800, 1.5, -1, "sit", "scared")
    b += f'<g stroke="{INK}" stroke-width="5" fill="none" stroke-linecap="round" opacity=".7"><path d="M870 560 l-14 -22 M900 548 l4 -26 M930 560 l18 -20"/></g>'
    b += flakes(r, 70, 1600, 900, .9, 6) + sparkles(r, 10, 100, 1500, 300, 650)
    return svg(b, "#cfe2f2", "#f4faff")


def a10():  # still starry night, river sleeps, small open water
    r = R(10); b = stars(r, 90, 0, 1600, 0, 420) + f'<circle cx="1230" cy="170" r="90" fill="#fff8d8"/><circle cx="1260" cy="150" r="82" fill="#1a2a5a" opacity="0"/>'
    b += f'<circle cx="1230" cy="170" r="130" fill="#fff8d8" opacity=".18"/>' + hills("#2c4a7a", "#24407a", 470)
    b += "".join(pine(x, 640 + (x % 30), r.randint(420, 560), "#2e6a64") for x in (70, 240, 1360, 1520)) + ice_edge(640, "#bcd8f0")
    b += hole(800, 760, 190, 50, "#2a4a8a") + duck(800, 770, 1.1, 1, "grey", "sad", droop=True, swim=True)
    b += f'<path d="M0 640 Q400 620 800 650 T1600 630" stroke="#fff" stroke-width="5" fill="none" opacity=".4"/>' + sparkles(r, 24, 100, 1500, 640, 880, "#e8f4ff")
    return svg(b, "#1c2a62", "#2e4a82")


def a11():  # the Fox on the bank, Grey Neck in the open water
    r = R(11); b = hills("#c6d6e6", "#b4c8dc", 480) + "".join(pine(x, 640, r.randint(400, 520), "#4a8a74") for x in (70, 240, 1500)) + ice_edge(610, "#eef7ff")
    b += hole(1010, 770, 270, 70, "#4a86bc") + duck(1040, 780, 1.3, -1, "grey", "sad", droop=True, swim=True)
    b += fox(380, 640, 1.5, 1, "sit") + flakes(r, 50, 1600, 900, .85, 5)
    b += f'<path d="M420 360 q30 -50 60 0" stroke="{ROSE}" stroke-width="0" fill="none"/>'
    return svg(b, "#d6e6f4", "#f4faff")


def a12():  # beautiful snowy forest: Grey Neck alone, not for her
    r = R(12); b = f'<rect y="360" width="1600" height="540" fill="#f4faff"/>' + hills("#c8dcee", "#b4cce4", 420)
    b += "".join(pine(x, 680 + (x % 60), r.randint(520, 700), "#4a9a78") for x in (60, 220, 380, 1260, 1420, 1540))
    b += "".join(birch(x, 640, 300, bare=True, snowy=True) for x in (560, 1060)) + ice_edge(700, "#fdfeff")
    b += hole(800, 800, 200, 50, "#6aa4d4") + duck(800, 808, 1.0, 1, "grey", "sad", droop=True, swim=True)
    b += "".join(f'<path d="M{x} {y} l0 -30 M{x-14} {y-15} l28 0 M{x-10} {y-25} l20 20 M{x+10} {y-25} l-20 20" stroke="#fff" stroke-width="4" opacity=".9"/>' for x, y in ((300, 300), (700, 260), (1300, 320), (1000, 200)))
    b += flakes(r, 80, 1600, 900, .95, 7) + sparkles(r, 20, 100, 1500, 250, 650)
    return svg(b, "#cfe4f6", "#f8fcff")


def a13():  # Fox creeps over the ice toward the little open water; Grey Neck dives; Hare watches
    r = R(13); b = hills("#c6d6e6", "#b4c8dc", 460) + "".join(pine(x, 620, r.randint(400, 520), "#4a8a74") for x in (70, 250, 1520)) + ice_edge(600, "#eef7ff")
    b += hole(1100, 760, 160, 44, "#4a86bc") + duck(1110, 774, 1.1, -1, "grey", "sad", droop=True, swim=True)
    b += fox(520, 790, 1.4, 1, "crawl") + hare(150, 600, 1.0, 1, "sit", "scared")
    b += flakes(r, 40, 1600, 900, .8, 5)
    return svg(b, "#d6e6f4", "#f4faff")


def a14():  # frosty morning, hares warm paws and play
    r = R(14); b = hills("#c8dcee", "#b4cce4", 430) + "".join(pine(x, 660 + (x % 50), r.randint(460, 620), "#4a9a78") for x in (60, 230, 1370, 1520))
    b += ground(680, "#f8fcff", "#dcebfa") + "".join(birch(x, 660, 290, bare=True, snowy=True) for x in (480, 1010))
    b += hare(380, 800, 1.35, 1, "sit", "laugh") + hare(740, 780, 1.1, -1, "sit", "smile") + hare(1160, 820, 1.4, -1, "sit", "laugh") + hare(1360, 760, .8, -1, "sit", "smile")
    b += f'<g transform="translate(1560 360)"><circle r="70" fill="#fff6c8" opacity=".6"/><circle r="40" fill="#ffe488"/></g>'
    b += flakes(r, 40, 1600, 900, .9, 5)
    return svg(b, "#d8ecfa", "#f8fcff")


def a15():  # the old hunter sits on the bank sighing; fox creeps on the ice
    r = R(15); b = hills("#c6d6e6", "#b4c8dc", 440) + "".join(pine(x, 600, r.randint(420, 540), "#4a8a74") for x in (70, 240, 1520)) + ice_edge(590, "#eef7ff")
    b += f'<path d="M0 620 Q500 580 1000 640 T1600 610 V900 H0 Z" fill="#f4faff"/>'
    b += hunter(300, 830, 1.15, 1, False, "", "smile", sit=True) + fox(1100, 790, 1.2, -1, "crawl")
    b += hole(1290, 740, 130, 36, "#4a86bc") + duck(1296, 752, .8, -1, "grey", swim=True)
    b += flakes(r, 30, 1600, 900, .8, 4)
    return svg(b, "#d6e6f4", "#f4faff")


def a16():  # the shot: puff of smoke, fox bounds away, Grey Neck surprised in the water
    r = R(16); b = hills("#c6d6e6", "#b4c8dc", 440) + "".join(pine(x, 600, r.randint(420, 540), "#4a8a74") for x in (70, 1500, 1360)) + ice_edge(590, "#eef7ff")
    b += hunter(250, 840, 1.25, 1, True, gun(40, -165, 240, -215), "smile")
    b += f'<g opacity=".92"><circle cx="575" cy="575" r="42" fill="#fff"/><circle cx="615" cy="545" r="34" fill="#f4f4f4"/><circle cx="650" cy="570" r="38" fill="#fff"/><circle cx="625" cy="520" r="28" fill="#ededed"/></g>'
    b += fox(1230, 700, 1.0, -1, "run") + hole(920, 790, 150, 40, "#4a86bc") + duck(930, 802, .85, 1, "grey", "smile", swim=True)
    b += f'<g stroke="#fff" stroke-width="7" stroke-linecap="round" opacity=".8"><path d="M1330 660 l60 0 M1350 700 l70 0 M1340 740 l50 0"/></g>' + flakes(r, 30, 1600, 900, .8, 4)
    return svg(b, "#d6e6f4", "#f4faff")


def a17():  # the hunter at the open water, Grey Neck swims up; he scratches his head
    r = R(17); b = hills("#c6d6e6", "#b4c8dc", 440) + "".join(pine(x, 600, r.randint(420, 540), "#4a8a74") for x in (70, 240, 1520)) + ice_edge(600, "#eef7ff")
    b += hole(980, 780, 280, 70, "#4a86bc") + duck(900, 800, 1.35, 1, "grey", "smile", droop=True, swim=True)
    b += hunter(330, 840, 1.3, 1, False, "", "open")
    b += f'<g transform="translate(400 330)"><rect x="-4" y="-50" width="8" height="30" fill="#4a3326" opacity="0"/></g>'
    b += f'<g transform="translate(540 270)" fill="{GOLD}"><path d="M0 -30 l8 22 22 8 -22 8 -8 22 -8 -22 -22 -8 22 -8 Z"/></g>' + flakes(r, 30, 1600, 900, .8, 4)
    return svg(b, "#d6e6f4", "#f4faff")


def a18():  # the hunter walks home with Grey Neck in his coat; hares laugh; warm cottage light
    r = R(18); b = hills("#f0d8c0", "#e8c4a8", 460) + ground(640, "#fff9f2", "#f0e0d0") + "".join(pine(x, 640, r.randint(380, 500), "#4a8a74") for x in (80, 1500))
    b += cottage(1120, 640, 340, 230) if False else ""
    b += f'<rect x="1120" y="420" width="340" height="230" rx="14" fill="#d98a5a"/><path d="M1096 430 Q1290 270 1484 430 Z" fill="#fff"/><rect x="1160" y="470" width="90" height="90" rx="10" fill="{GOLD}" stroke="#7a4a2a" stroke-width="7"/><rect x="1330" y="470" width="90" height="90" rx="10" fill="{GOLD}" stroke="#7a4a2a" stroke-width="7"/><rect x="1262" y="520" width="56" height="130" rx="12" fill="#7a4a2a"/>'
    b += f'<circle cx="1210" cy="515" r="130" fill="{GOLD}" opacity=".2"/><path d="M1400 300 q-10 -40 16 -60 q-18 -16 0 -50" stroke="#d8d8e8" stroke-width="14" fill="none" stroke-linecap="round" opacity=".8"/>'
    b += hunter(660, 830, 1.2, 1, True, "", "smile") + duck(676, 570, .42, 1, "grey", "smile")
    b += hare(140, 760, 1.0, 1, "sit", "laugh") + hare(330, 800, .8, 1, "sit", "laugh")
    b += f'<path d="M0 840 Q400 820 800 850" stroke="#dcebfa" stroke-width="6" fill="none"/>' + flakes(r, 40, 1600, 900, .9, 5) + sparkles(r, 12, 100, 1500, 200, 600, "#fff6c8")
    return svg(b, "#ffe6c8", "#fff6ea")


def cover(ru=False):
    r = R(99)
    b = f'<path d="M0 2100 Q600 1960 1200 2060 T3000 2020 V3000 H0 Z" fill="#f4f9ff"/><path d="M0 2450 Q900 2350 1700 2470 T3000 2410 V3000 H0 Z" fill="#dcebfa"/>'
    b += f'<g transform="translate(0 1250) scale(2.2)">{ice_edge(960, "#f4fbff")}</g>'
    b = sparkles(r, 70, 0, 3000, 40, 1400) + f'<path d="M0 2050 Q600 1930 1200 2030 T3000 1990 V3000 H0 Z" fill="#f4f9ff"/><path d="M0 2420 Q900 2320 1700 2440 T3000 2380 V3000 H0 Z" fill="#dcebfa"/>'
    b += f'<ellipse cx="1500" cy="2480" rx="760" ry="170" fill="#fff"/><ellipse cx="1500" cy="2480" rx="640" ry="130" fill="#5a98cc"/><ellipse cx="1260" cy="2460" rx="260" ry="26" fill="#8cc0e8" opacity=".6"/>'
    b += f'<g transform="translate(1500 2580) scale(3.8)">{duck(0, 0, 1.0, 1, "grey", "smile", droop=True, swim=True)}</g>'
    b += "".join(pine(x, 2150 + r.randint(0, 120), r.randint(560, 780)) for x in (240, 520, 2480, 2760))
    b += f'<g transform="translate(2480 2600) scale(2.2)">{hare(0, 0, 1.0, -1, "sit")}</g>'
    b += flakes(r, 160, 3000, 3000, .9, 11)
    T = ("ДМИТРИЙ МАМИН-СИБИРЯК", "Серая Шейка") if ru else ("DMITRY MAMIN-SIBIRYAK", "Grey Neck")
    fs = 330 if ru else 360
    b += (f'<text x="1500" y="430" text-anchor="middle" font-family="Georgia, serif" font-size="100" letter-spacing="26" fill="#2c4a88">{T[0]}</text>'
          f'<text x="1500" y="800" text-anchor="middle" font-family="Georgia, serif" font-weight="bold" font-size="{fs}" fill="#2c4a88">{T[1]}</text>'
          f'<rect x="1200" y="920" width="600" height="10" rx="5" fill="#e0a020"/>')
    return svg(b, "#9fd4ff", "#f8f4ec", 3000, 3000)


FILES = {"1_autumn": a1, "2_drake": a2, "3_hurt": a3, "4_comfort": a4, "5_cranes": a5, "6_departure": a6, "7_alone": a7, "8_ice_edge": a8, "9_hare": a9,
         "10_starry": a10, "11_fox": a11, "12_winter": a12, "13_fox_ice": a13, "14_hares": a14, "15_creep": a15, "16_shot": a16, "17_hunter_duck": a17,
         "18_going_home": a18, "cover": cover, "cover_ru": lambda: cover(True)}
if __name__ == "__main__":
    for n, fn in FILES.items():
        open(f"{OUT}/{n}.svg", "w", encoding="utf-8").write(fn()); print("wrote", n)
