#!/usr/bin/env python3
"""Illustrations and cover for "Children" (Chekhov) as SVG, in the same flat style as the other books.
Palette: a lamp-lit Russian dining room on a winter night: oxblood wallpaper, warm gold lamp light, cream tablecloth, frosted dark window."""
import random, math, os
OUT = "art"; os.makedirs(OUT, exist_ok=True)
PAPER, GOLD, RED = "#f1e6cc", "#f4d27a", "#c4432e"
WALL, WALL2, WOOD, FLOOR = "#6a3a3c", "#5a2f33", "#4a3024", "#2e2019"
CLOTH, CLOTH2 = "#efe3c8", "#d9c9a6"
INK = "#2a1c16"
_ID = [0]


def R(s): return random.Random(s)


def svg(body, defs="", w=1600, h=900):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}"><defs>{defs}</defs>{body}</svg>'


def glow(x, y, r_=400, a=.4, col="#ffd77a"):
    _ID[0] += 1; i = f"g{_ID[0]}"
    return (f'<defs><radialGradient id="{i}"><stop offset="0" stop-color="{col}" stop-opacity="{min(1,a*1.6):.2f}"/><stop offset=".5" stop-color="{col}" stop-opacity="{a*.55:.2f}"/>'
            f'<stop offset="1" stop-color="{col}" stop-opacity="0"/></radialGradient></defs><circle cx="{x}" cy="{y}" r="{r_}" fill="url(#{i})"/>')


def room(w=1600, h=900, floor_y=640, window=True, wx=120, clock=True, door=False):
    """Back wall with wainscot, floor, a frosted night window, a wall clock."""
    b = f'<rect width="{w}" height="{h}" fill="{WALL}"/>'
    b += "".join(f'<rect x="{x}" y="0" width="38" height="{floor_y-120}" fill="{WALL2}" opacity=".55"/>' for x in range(20, w, 120))
    b += f'<rect y="{floor_y-120}" width="{w}" height="120" fill="{WOOD}"/><rect y="{floor_y-128}" width="{w}" height="12" fill="#7a5238"/>'
    b += f'<rect y="{floor_y}" width="{w}" height="{h-floor_y}" fill="{FLOOR}"/>'
    b += "".join(f'<path d="M{x} {floor_y} L{x-70} {h}" stroke="#241811" stroke-width="4"/>' for x in range(0, w + 200, 160))
    if window:
        b += (f'<rect x="{wx-14}" y="70" width="268" height="390" rx="8" fill="#3a2a22"/><rect x="{wx}" y="84" width="240" height="362" fill="#162036"/>'
              f'<path d="M{wx} 446 Q{wx+60} 380 {wx+30} 330 Q{wx+90} 400 {wx+120} 446 Z M{wx+240} 446 Q{wx+190} 390 {wx+215} 340 Q{wx+160} 410 {wx+130} 446 Z" fill="#cfe0f2" opacity=".55"/>'
              f'<path d="M{wx+120} 84 V446 M{wx} 265 H{wx+240}" stroke="#3a2a22" stroke-width="14"/>'
              f'<rect x="{wx-30}" y="452" width="300" height="20" rx="6" fill="#5a3a2a"/>')
        b += "".join(f'<circle cx="{wx+30+(i*83)%190}" cy="{110+(i*47)%130}" r="3" fill="#f1e6cc" opacity=".8"/>' for i in range(7))
    if clock:
        cx = w - 190
        b += (f'<rect x="{cx-52}" y="90" width="104" height="300" rx="14" fill="#5a3a2a"/><circle cx="{cx}" cy="160" r="40" fill="{PAPER}"/>'
              f'<path d="M{cx} 160 V132 M{cx} 160 L{cx+22} 170" stroke="{INK}" stroke-width="6" stroke-linecap="round"/><rect x="{cx-34}" y="230" width="68" height="130" rx="8" fill="#3a261c"/>'
              f'<circle cx="{cx}" cy="330" r="18" fill="{GOLD}"/>')
    if door:
        b += f'<rect x="{w-420}" y="120" width="170" height="{floor_y-120}" fill="#2a1a16"/>'
    return b


def lamp(x, top=0, y=150, shade=170):
    """Hanging oil lamp: chain, brass dome, glass shade, glow."""
    return (glow(x, y + 120, 620, .42) + f'<path d="M{x} {top} V{y-40}" stroke="#1a1210" stroke-width="7"/>'
            f'<path d="M{x-shade*.28} {y-6} Q{x} {y-90} {x+shade*.28} {y-6} Z" fill="#b8893a"/>'
            f'<path d="M{x-shade*.5} {y+70} Q{x-shade*.46} {y} {x-shade*.2} {y-6} H{x+shade*.2} Q{x+shade*.46} {y} {x+shade*.5} {y+70} Z" fill="#f6e2a0" opacity=".95"/>'
            f'<ellipse cx="{x}" cy="{y+72}" rx="{shade*.5}" ry="12" fill="#e8c870"/>')


# ---------------------------------------------------------------- children
KIDS = {
 "grisha":  dict(skin="#e2b088", hair="#35261c", shirt="#3f5688", col2="#2c3c66", hr=54, bw=128),
 "anya":    dict(skin="#efc6a2", hair="#3a2418", shirt="#b4492f", col2="#8a3220", hr=49, bw=104),
 "sonya":   dict(skin="#f6d2b4", hair="#c88a3a", shirt="#f0a0b8", col2="#d07a98", hr=43, bw=88),
 "alyosha": dict(skin="#efc29c", hair="#8a6038", shirt="#6a8a6a", col2="#4a6a4a", hr=62, bw=170),
 "andrei":  dict(skin="#c68c66", hair="#1a1410", shirt="#e8dcc0", col2="#cdbf9e", hr=46, bw=88),
 "vasya":   dict(skin="#e8b890", hair="#3a2a1e", shirt="#4a5560", col2="#343e48", hr=54, bw=132),
}


def eyes(r, kind, look=0, lift=0):
    ex, ey = r * .38, -r * .04 - lift
    if kind == "dots":
        return "".join(f'<circle cx="{sx*ex}" cy="{ey}" r="{r*.1:.1f}" fill="{INK}"/><circle cx="{sx*ex+r*.04}" cy="{ey-r*.04}" r="{r*.035:.1f}" fill="#fff"/>' for sx in (-1, 1)) if look == 0 else \
               "".join(f'<circle cx="{sx*ex+look}" cy="{ey}" r="{r*.1:.1f}" fill="{INK}"/>' for sx in (-1, 1))
    if kind == "white":
        return "".join(f'<ellipse cx="{sx*ex}" cy="{ey}" rx="{r*.17:.1f}" ry="{r*.2:.1f}" fill="#fff" stroke="{INK}" stroke-width="3"/><circle cx="{sx*ex+look}" cy="{ey}" r="{r*.085:.1f}" fill="{INK}"/>' for sx in (-1, 1))
    if kind == "up":
        return "".join(f'<circle cx="{sx*ex}" cy="{ey-r*.06}" r="{r*.1:.1f}" fill="{INK}"/><circle cx="{sx*ex+r*.04}" cy="{ey-r*.1}" r="{r*.035:.1f}" fill="#fff"/>' for sx in (-1, 1))
    if kind == "happy":   # closed, smiling arcs
        return "".join(f'<path d="M{sx*ex-r*.15} {ey+r*.04} Q{sx*ex} {ey-r*.16} {sx*ex+r*.15} {ey+r*.04}" stroke="{INK}" stroke-width="5" fill="none" stroke-linecap="round"/>' for sx in (-1, 1))
    if kind == "sleep":
        return "".join(f'<path d="M{sx*ex-r*.15} {ey} Q{sx*ex} {ey+r*.13} {sx*ex+r*.15} {ey}" stroke="{INK}" stroke-width="5" fill="none" stroke-linecap="round"/>' for sx in (-1, 1))
    if kind == "squeeze":
        return "".join(f'<path d="M{sx*ex-r*.15} {ey-r*.05} L{sx*ex+r*.1*sx*-1} {ey+r*.04} L{sx*ex-r*.15} {ey+r*.12}" stroke="{INK}" stroke-width="5" fill="none" stroke-linecap="round" stroke-linejoin="round" transform="scale({-sx} 1)"/>' for sx in (-1, 1))
    if kind == "bored":   # heavy lids
        return "".join(f'<ellipse cx="{sx*ex}" cy="{ey+2}" rx="{r*.15:.1f}" ry="{r*.1:.1f}" fill="#fff"/><circle cx="{sx*ex+look}" cy="{ey+4}" r="{r*.07:.1f}" fill="{INK}"/><path d="M{sx*ex-r*.18} {ey-r*.02} H{sx*ex+r*.18}" stroke="{INK}" stroke-width="6" stroke-linecap="round"/>' for sx in (-1, 1))
    return ""


def mouth(r, kind):
    my = r * .42
    if kind == "smile": return f'<path d="M{-r*.2} {my-4} Q0 {my+r*.16} {r*.2} {my-4}" stroke="{INK}" stroke-width="5" fill="none" stroke-linecap="round"/>'
    if kind == "grin":  return f'<path d="M{-r*.3} {my-6} Q0 {my+r*.3} {r*.3} {my-6} Z" fill="#7a2a22" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/><path d="M{-r*.22} {my-2} H{r*.22}" stroke="#fff" stroke-width="6"/>'
    if kind == "line":  return f'<path d="M{-r*.18} {my} H{r*.18}" stroke="{INK}" stroke-width="5" stroke-linecap="round"/>'
    if kind == "smirk": return f'<path d="M{-r*.2} {my+2} Q{r*.05} {my+r*.06} {r*.24} {my-r*.1}" stroke="{INK}" stroke-width="5" fill="none" stroke-linecap="round"/>'
    if kind == "o":     return f'<ellipse cx="0" cy="{my+2}" rx="{r*.11:.1f}" ry="{r*.15:.1f}" fill="#7a2a22" stroke="{INK}" stroke-width="3"/>'
    if kind == "wail":  return f'<path d="M{-r*.3} {my-4} Q0 {my+r*.55} {r*.3} {my-4} Z" fill="#7a2a22" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/><ellipse cx="0" cy="{my+r*.2}" rx="{r*.14:.1f}" ry="{r*.09:.1f}" fill="#d86a6a"/>'
    if kind == "thick": return f'<ellipse cx="0" cy="{my}" rx="{r*.28:.1f}" ry="{r*.13:.1f}" fill="#b45a4a" stroke="{INK}" stroke-width="3"/><path d="M{-r*.26} {my} H{r*.26}" stroke="{INK}" stroke-width="3"/>'
    if kind == "pout":  return f'<path d="M{-r*.16} {my+4} Q0 {my-r*.1} {r*.16} {my+4}" stroke="{INK}" stroke-width="5" fill="none" stroke-linecap="round"/>'
    return ""


def hair(who, r, c):
    if who == "grisha":   # closely shaven: a thin dark stubble cap
        return f'<path d="M{-r*.97} {-r*.18} Q{-r*.9} {-r*1.02} 0 {-r*1.03} Q{r*.9} {-r*1.02} {r*.97} {-r*.18} Q{r*.6} {-r*.6} 0 {-r*.62} Q{-r*.6} {-r*.6} {-r*.97} {-r*.18} Z" fill="{c}" opacity=".85"/>'
    if who == "anya":
        return (f'<path d="M{-r*1.02} {r*.1} Q{-r*1.1} {-r*1.1} 0 {-r*1.1} Q{r*1.1} {-r*1.1} {r*1.02} {r*.1} Q{r*.7} {-r*.55} 0 {-r*.62} Q{-r*.7} {-r*.55} {-r*1.02} {r*.1} Z" fill="{c}"/>'
                f'<path d="M{-r*.98} {r*.1} Q{-r*1.2} {r*.9} {-r*.9} {r*1.7}" stroke="{c}" stroke-width="{r*.3:.0f}" fill="none" stroke-linecap="round"/><path d="M{r*.98} {r*.1} Q{r*1.2} {r*.9} {r*.9} {r*1.7}" stroke="{c}" stroke-width="{r*.3:.0f}" fill="none" stroke-linecap="round"/>'
                f'<circle cx="{-r*.9}" cy="{r*1.75}" r="{r*.17:.0f}" fill="#e0527a"/><circle cx="{r*.9}" cy="{r*1.75}" r="{r*.17:.0f}" fill="#e0527a"/>')
    if who == "sonya":
        s = "".join(f'<circle cx="{r*1.0*math.cos(a):.0f}" cy="{-r*.5+r*.75*math.sin(a):.0f}" r="{r*.3:.0f}" fill="{c}"/>' for a in [math.pi + k * math.pi / 6 for k in range(7)])
        s += "".join(f'<circle cx="{sx*r*1.05:.0f}" cy="{r*.05:.0f}" r="{r*.26:.0f}" fill="{c}"/><circle cx="{sx*r*1.0:.0f}" cy="{r*.4:.0f}" r="{r*.22:.0f}" fill="{c}"/>' for sx in (-1, 1))
        s += f'<path d="M{-r*.95} {-r*.15} Q{-r*.5} {-r*.82} 0 {-r*.72} Q{r*.5} {-r*.82} {r*.95} {-r*.15} Q{r*.5} {-r*.5} 0 {-r*.5} Q{-r*.5} {-r*.5} {-r*.95} {-r*.15} Z" fill="{c}"/>'
        s += f'<path d="M{r*.05} {-r*.98} l{-r*.34} {-r*.2} l0 {r*.4} z M{r*.05} {-r*.98} l{r*.34} {-r*.2} l0 {r*.4} z" fill="#e0527a"/><circle cx="{r*.05}" cy="{-r*.98}" r="{r*.1:.0f}" fill="#c0305a"/>'
        return s
    if who == "alyosha":
        return f'<path d="M{-r*.98} {-r*.05} Q{-r*1.0} {-r*1.05} 0 {-r*1.03} Q{r*1.0} {-r*1.05} {r*.98} {-r*.05} Q{r*.5} {-r*.62} 0 {-r*.6} Q{-r*.5} {-r*.62} {-r*.98} {-r*.05} Z" fill="{c}"/>'
    if who == "andrei":
        return f'<path d="M{-r*1.0} {-r*.05} Q{-r*1.05} {-r*1.1} 0 {-r*1.08} Q{r*1.05} {-r*1.1} {r*1.0} {-r*.05} L{r*.7} {-r*.35} L{r*.2} {-r*.7} L{-r*.4} {-r*.55} L{-r*.8} {-r*.28} Z" fill="{c}"/>'
    if who == "vasya":
        return f'<path d="M{-r*1.0} {-r*.02} Q{-r*1.1} {-r*1.15} 0 {-r*1.1} Q{r*1.1} {-r*1.15} {r*1.0} {-r*.02} Q{r*.6} {-r*.75} {-r*.1} {-r*.6} Q{-r*.7} {-r*.6} {-r*1.0} {-r*.02} Z" fill="{c}"/>'
    return ""


def kid(x, y, s=1.0, who="grisha", eye="dots", mou="smile", look=0, lift=0, flip=1, arms="table", cheeks=False, tilt=0, body=True, brows=None):
    """A child seen from the front. (x, y) is the middle of the table edge (shoulders are about 90*s above); the table is drawn over the lower body."""
    k = KIDS[who]; r = k["hr"]; bw = k["bw"]
    g = f'<g transform="translate({x} {y}) scale({s*flip} {s})">'
    if body:
        g += f'<path d="M{-bw/2} 8 Q{-bw/2-8} -92 {-bw*.28} -112 Q0 -122 {bw*.28} -112 Q{bw/2+8} -92 {bw/2} 8 Z" fill="{k["shirt"]}"/>'
        if who == "anya": g += f'<path d="M{-bw*.3} -112 L0 -86 L{bw*.3} -112 Z" fill="#fff"/>'
        if who == "alyosha": g += f'<path d="M{-bw*.3} -112 L0 -70 L{bw*.3} -112 L{bw*.38} -100 L0 -48 L{-bw*.38} -100 Z" fill="#fff"/><path d="M{-bw*.2} -108 L0 -80 L{bw*.2} -108" stroke="#3a5a8a" stroke-width="6" fill="none"/>'
        if who == "andrei":
            g += "".join(f'<circle cx="{px}" cy="{py}" r="4" fill="#b8a478"/>' for px, py in ((-26, -80), (-8, -60), (18, -86), (28, -52), (-30, -40), (4, -34), (-12, -98), (30, -108)))
            g += f'<path d="M0 -104 V-76 M-10 -90 H10" stroke="#c0783a" stroke-width="6" stroke-linecap="round"/>'
        if who == "vasya": g += "".join(f'<circle cx="0" cy="{py}" r="6" fill="{GOLD}"/>' for py in (-96, -68, -40)) + f'<path d="M{-bw*.28} -112 L0 -96 L{bw*.28} -112" stroke="#8a95a2" stroke-width="10" fill="none"/>'
        g += f'<rect x="-16" y="-124" width="32" height="22" fill="{k["skin"]}"/>'
        if arms == "table":
            g += "".join(f'<path d="M{sx*bw*.46} -92 Q{sx*(bw*.62)} -40 {sx*bw*.4} 6" stroke="{k["shirt"]}" stroke-width="{bw*.2:.0f}" fill="none" stroke-linecap="round"/><circle cx="{sx*bw*.4}" cy="10" r="{bw*.1:.0f}" fill="{k["skin"]}"/>' for sx in (-1, 1))
        elif arms == "up":
            g += "".join(f'<path d="M{sx*bw*.46} -92 Q{sx*(bw*.75)} -130 {sx*bw*.3} -170" stroke="{k["shirt"]}" stroke-width="{bw*.2:.0f}" fill="none" stroke-linecap="round"/><circle cx="{sx*bw*.3}" cy="-176" r="{bw*.11:.0f}" fill="{k["skin"]}"/>' for sx in (-1, 1))
    hy = -r - 118 + 6
    g += f'<g transform="translate(0 {hy}) rotate({tilt})">'
    if who == "anya": g += hair(who, r, k["hair"]).split('<path d="M{0}'.format(-r * .98))[0] if False else ""
    # back hair first for Anya's braids / Sonya's curls, then the head, then the front
    if who in ("anya", "sonya"): g += hair(who, r, k["hair"])
    # head: a rounded oval, with a pointed chin for Anya
    if who == "anya": g += f'<path d="M{-r} -4 Q{-r} {-r} 0 {-r} Q{r} {-r} {r} -4 Q{r*.78} {r*.9} 0 {r*1.12} Q{-r*.78} {r*.9} {-r} -4 Z" fill="{k["skin"]}"/>'
    else: g += f'<ellipse cx="0" cy="0" rx="{r}" ry="{r*1.02:.0f}" fill="{k["skin"]}"/>'
    g += f'<ellipse cx="{-r}" cy="2" rx="{r*.14:.0f}" ry="{r*.2:.0f}" fill="{k["skin"]}"/><ellipse cx="{r}" cy="2" rx="{r*.14:.0f}" ry="{r*.2:.0f}" fill="{k["skin"]}"/>'
    if who not in ("anya", "sonya"): g += hair(who, r, k["hair"])
    elif who == "anya": g += f'<path d="M{-r*1.0} {r*.1} Q{-r*1.1} {-r*1.1} 0 {-r*1.1} Q{r*1.1} {-r*1.1} {r*1.0} {r*.1} Q{r*.7} {-r*.55} 0 {-r*.62} Q{-r*.7} {-r*.55} {-r*1.0} {r*.1} Z" fill="{k["hair"]}"/>'
    if who == "grisha": g += f'<ellipse cx="{-r*.62}" cy="{r*.3}" rx="{r*.28}" ry="{r*.2}" fill="#ee9a82" opacity=".6"/><ellipse cx="{r*.62}" cy="{r*.3}" rx="{r*.28}" ry="{r*.2}" fill="#ee9a82" opacity=".6"/>'
    if cheeks or who == "sonya": g += f'<circle cx="{-r*.62}" cy="{r*.28}" r="{r*.17:.0f}" fill="#f08a78" opacity=".55"/><circle cx="{r*.62}" cy="{r*.28}" r="{r*.17:.0f}" fill="#f08a78" opacity=".55"/>'
    g += eyes(r, eye, look, lift)
    if brows == "greedy": g += f'<path d="M{-r*.62} {-r*.4} L{-r*.15} {-r*.28} M{r*.62} {-r*.4} L{r*.15} {-r*.28}" stroke="{INK}" stroke-width="6" stroke-linecap="round"/>'
    if brows == "up": g += f'<path d="M{-r*.6} {-r*.42} Q{-r*.38} {-r*.55} {-r*.16} {-r*.42} M{r*.6} {-r*.42} Q{r*.38} {-r*.55} {r*.16} {-r*.42}" stroke="{INK}" stroke-width="5" fill="none" stroke-linecap="round"/>'
    g += mouth(r, mou)
    g += '</g></g>'
    return g


# ---------------------------------------------------------------- table and things on it
def card(x, y, w=190, h=108, seed=1, marks=4, nums=True):
    r = R(seed); b = f'<g transform="translate({x} {y})"><rect width="{w}" height="{h}" rx="6" fill="#f8f2e4" stroke="#8a7a5a" stroke-width="3"/>'
    cw, ch = w / 5.0, h / 3.0
    for row in range(3):
        for col in range(5):
            if nums and (row + col) % 2 == 0:
                b += f'<text x="{col*cw+cw/2:.0f}" y="{row*ch+ch*.68:.0f}" text-anchor="middle" font-family="Georgia, serif" font-size="{ch*.58:.0f}" fill="#3a2a22">{r.randint(1,90)}</text>'
    b += f'<path d="M0 {ch} H{w} M0 {2*ch} H{w}" stroke="#b8a888" stroke-width="2"/>'
    for _ in range(marks):
        cx_, cy_ = r.randint(1, 4) * cw - cw / 2, r.randint(0, 2) * ch + ch / 2
        b += f'<circle cx="{cx_:.0f}" cy="{cy_:.0f}" r="{ch*.36:.0f}" fill="{r.choice(["#4a9a8a","#c4432e","#3a6aa8","#6aa05a"])}" opacity=".78"/>'
    return b + '</g>'


def saucer(x, y, s=1.0):
    return (f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="0" cy="8" rx="78" ry="22" fill="#000" opacity=".2"/><ellipse cx="0" cy="0" rx="78" ry="22" fill="#f4f0e6" stroke="#9a9a9a" stroke-width="3"/>'
            f'<ellipse cx="0" cy="-2" rx="52" ry="12" fill="#e4dfd2"/>' + "".join(f'<ellipse cx="{dx}" cy="{dy}" rx="17" ry="7" fill="#c8883a" stroke="#7a4a1a" stroke-width="2"/>' for dx, dy in ((-24, -4), (0, -8), (24, -4), (-10, 0), (12, 1))) + '</g>')


def nutshells(x, y, s=1.0):
    return (f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="0" cy="4" rx="80" ry="20" fill="#e8dcc0" stroke="#9a8a6a" stroke-width="3"/>'
            + "".join(f'<ellipse cx="{dx}" cy="{dy}" rx="14" ry="9" fill="#a8783a" transform="rotate({a} {dx} {dy})"/>' for dx, dy, a in ((-40, -2, 20), (-12, -6, -30), (20, -4, 40), (46, 0, -10), (0, 6, 10), (-30, 8, 60))) + '</g>')


def apple(x, y, s=1.0):
    return (f'<g transform="translate({x} {y}) scale({s})"><circle cx="0" cy="-26" r="30" fill="#c4432e"/><path d="M14 -48 Q40 -34 30 -6 Q20 -26 14 -48 Z" fill="#f1e6cc"/><path d="M0 -56 q4 -14 12 -16" stroke="#4a3020" stroke-width="5" fill="none" stroke-linecap="round"/></g>')


def scissors(x, y, s=1.0):
    return (f'<g transform="translate({x} {y}) scale({s}) rotate(-12)"><path d="M-50 -4 L40 -14 M-50 4 L40 14" stroke="#aab0b8" stroke-width="9" stroke-linecap="round"/><circle cx="-66" cy="-12" r="14" fill="none" stroke="#c4432e" stroke-width="7"/><circle cx="-66" cy="14" r="14" fill="none" stroke="#c4432e" stroke-width="7"/></g>')


def counters(r, n, x0, x1, y0, y1):
    return "".join(f'<circle cx="{r.randint(x0,x1)}" cy="{r.randint(y0,y1)}" r="{r.randint(8,12)}" fill="{r.choice(["#4a9a8a","#c4432e","#3a6aa8","#6aa05a","#d29a3a"])}" opacity=".8" stroke="#fff" stroke-width="2"/>' for _ in range(n))


def table(top, w=1600, h=900, cloth=CLOTH):
    """A tablecloth: top surface strip from `top`, front falling to the bottom edge."""
    return (f'<rect y="{top}" width="{w}" height="{h-top}" fill="{cloth}"/><rect y="{top}" width="{w}" height="26" fill="#fbf4e2"/>'
            f'<path d="M0 {top+120} Q200 {top+150} 400 {top+120} T800 {top+120} T1200 {top+120} T{w} {top+120} V{h} H0 Z" fill="{CLOTH2}" opacity=".55"/>')


def barrels(x, y, s=1.0):
    """Father's fur cap with yellow lotto barrels."""
    return (f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="0" cy="10" rx="84" ry="18" fill="#000" opacity=".2"/>'
            f'<path d="M-80 4 Q-86 -52 0 -58 Q86 -52 80 4 Q0 24 -80 4 Z" fill="#6a4a38"/>'
            + "".join(f'<rect x="{dx}" y="{dy}" width="22" height="34" rx="9" fill="#e8b830" stroke="#a87818" stroke-width="2" transform="rotate({a} {dx+11} {dy+17})"/>' for dx, dy, a in ((-40, -76, -20), (-8, -88, 10), (22, -72, 25), (-20, -64, -5)))
            + '</g>')


# ---------------------------------------------------------------- the pictures
def a1():  # the dining room: lamp, five children round the table, the boy on the sofa through the door
    r = R(1); b = room(floor_y=620)
    b += lamp(800, 0, 120, 190)
    b += kid(560, 560, 1.0, "anya", "dots", "line", look=3, cheeks=True, brows="greedy") + kid(780, 566, 1.0, "grisha", "dots", "thick", look=-6, brows="greedy")
    b += kid(990, 568, .86, "sonya", "happy", "grin") + kid(1180, 575, 1.0, "alyosha", "dots", "smirk") + kid(386, 560, .86, "andrei", "up", "line")
    b += table(560)
    b += saucer(800, 620, 1.0) + card(470, 650, 200, 112, 3, 5) + card(1000, 640, 200, 112, 4, 3) + card(330, 700, 190, 106, 5, 4) + card(1150, 700, 190, 106, 6, 6)
    b += nutshells(1010, 790, 1.1) + apple(620, 700, .9) + scissors(900, 720, 1) + barrels(1380, 668, .9) + counters(r, 16, 330, 1420, 640, 840)
    b += f'<rect x="0" y="0" width="1600" height="900" fill="#1a0e12" opacity=".12"/>'
    return svg(b)


def a2():  # Grisha and Anya, greedy and proud: close
    r = R(2); b = f'<rect width="1600" height="900" fill="{WALL}"/>' + "".join(f'<rect x="{x}" y="0" width="38" height="620" fill="{WALL2}" opacity=".55"/>' for x in range(20, 1600, 120))
    b += lamp(800, 0, 70, 200)
    b += kid(480, 640, 2.0, "grisha", "dots", "thick", look=-9, brows="greedy") + kid(1130, 640, 2.0, "anya", "white", "line", look=6, cheeks=True, brows="greedy")
    b += table(640)
    b += saucer(800, 730, 1.5) + counters(r, 14, 300, 1300, 700, 860) + card(120, 730, 230, 130, 7, 5) + card(1260, 730, 230, 130, 8, 4)
    b += f'<g transform="translate(640 760)"><circle r="16" fill="#c8883a" stroke="#7a4a1a" stroke-width="3"/><text y="6" text-anchor="middle" font-size="16" fill="#5a3010" font-family="Georgia">1</text></g>'
    return svg(b)


def a3():  # Sonya laughs and claps, Alyosha puffs, Andrei dreamily studies the numbers
    r = R(3); b = f'<rect width="1600" height="900" fill="{WALL}"/>' + "".join(f'<rect x="{x}" y="0" width="38" height="620" fill="{WALL2}" opacity=".55"/>' for x in range(20, 1600, 120))
    b += lamp(800, 0, 70, 200)
    b += kid(300, 640, 1.9, "sonya", "happy", "grin", arms="up") + kid(800, 640, 1.9, "alyosha", "white", "o", look=0, cheeks=True) + kid(1300, 640, 1.9, "andrei", "up", "line", look=0)
    b += table(640)
    b += card(180, 740, 250, 130, 9, 5) + card(640, 740, 250, 130, 10, 6) + card(1130, 740, 250, 130, 11, 3) + counters(r, 14, 100, 1500, 700, 860)
    b += "".join(f'<text x="{x}" y="{y}" font-size="{sz}" fill="{GOLD}" opacity=".9" font-family="Georgia, serif">{t}</text>' for x, y, sz, t in ((1210, 300, 64, "17"), (1380, 240, 50, "90"), (1100, 220, 44, "7")))
    return svg(b)


def a4():  # the cockroach crosses the table: Sonya points, Alyosha holds his hand out, Grisha digs in the cap
    r = R(4); b = f'<rect width="1600" height="900" fill="{WALL}"/>' + "".join(f'<rect x="{x}" y="0" width="38" height="520" fill="{WALL2}" opacity=".55"/>' for x in range(20, 1600, 120))
    b += lamp(800, 0, 60, 190)
    b += kid(1260, 520, 1.5, "sonya", "white", "o", arms="up") + kid(760, 520, 1.5, "alyosha", "dots", "line", look=-8) + kid(300, 520, 1.5, "grisha", "dots", "thick", look=6, brows="greedy")
    b += table(520)
    b += card(130, 590, 280, 160, 12, 5) + card(1130, 600, 280, 160, 13, 4) + saucer(800, 660, 1.3) + barrels(420, 640, 1.3) + counters(r, 18, 100, 1500, 560, 840)
    # the cockroach, big and friendly
    b += (f'<g transform="translate(920 760) rotate(-14) scale(1.5)"><ellipse cx="0" cy="0" rx="50" ry="24" fill="#6a3a1a"/><ellipse cx="22" cy="0" rx="28" ry="18" fill="#8a5a2a"/><circle cx="52" cy="0" r="12" fill="#3a2010"/>'
          f'<path d="M-30 -18 L-50 -38 M-6 -22 L-12 -46 M20 -20 L32 -44 M-30 18 L-52 40 M-6 22 L-12 46 M20 20 L32 44 M60 -6 L84 -26 M60 6 L84 26" stroke="#3a2010" stroke-width="5" stroke-linecap="round"/></g>')
    b += f'<path d="M830 790 q-30 10 -60 0 M820 820 q-30 10 -60 0" stroke="{CLOTH2}" stroke-width="5" fill="none" stroke-linecap="round"/>'
    return svg(b)


def a5():  # the dark window and the bell: everyone stares, mouths open
    r = R(5); b = room(window=False, clock=False, floor_y=640)
    b += f'<rect x="440" y="60" width="720" height="470" rx="12" fill="#3a2a22"/><rect x="462" y="82" width="676" height="426" fill="#0e1428"/>'
    b += "".join(f'<circle cx="{r.randint(480,1120)}" cy="{r.randint(100,330)}" r="{r.uniform(1.5,3.2):.1f}" fill="#f1e6cc" opacity="{r.uniform(.4,.95):.2f}"/>' for _ in range(40))
    b += f'<path d="M462 508 Q640 420 800 460 T1138 430 V508 Z" fill="#cfd8ea" opacity=".85"/><path d="M880 430 V360 L900 330 L920 360 V430 Z M940 430 V390 H980 V430 Z" fill="#2a3048"/><circle cx="900" cy="316" r="8" fill="{GOLD}" opacity=".9"/><path d="M900 300 V270 M890 282 H910" stroke="{GOLD}" stroke-width="5"/>'
    b += f'<path d="M800 82 V508 M462 295 H1138" stroke="#3a2a22" stroke-width="16"/>'
    b += f'<ellipse cx="620" cy="190" rx="52" ry="68" fill="{GOLD}" opacity=".3"/><path d="M606 130 Q620 112 634 130 L640 220 Q620 240 600 220 Z" fill="{GOLD}" opacity=".3"/>'  # the lamp reflected in the glass
    b += lamp(800, 0, 40, 170)
    b += kid(300, 620, 1.2, "andrei", "white", "o", look=0) + kid(540, 624, 1.2, "anya", "white", "o", look=0, cheeks=True) + kid(800, 626, 1.2, "grisha", "white", "o", look=0)
    b += kid(1050, 628, 1.2, "sonya", "white", "o", look=0) + kid(1300, 630, 1.25, "alyosha", "white", "o", look=0)
    b += table(630)
    b += card(190, 700, 220, 120, 14, 4) + card(640, 720, 220, 120, 15, 5) + card(1100, 710, 220, 120, 16, 3) + saucer(900, 700, 1.1) + counters(r, 14, 100, 1500, 680, 860)
    return svg(b)


def a6():  # Vasya with his rouble, pushed away by the players
    r = R(6); b = room(floor_y=640, clock=True)
    b += lamp(800, 0, 100, 190)
    b += kid(420, 600, 1.2, "anya", "dots", "line", look=8, brows="greedy") + kid(740, 604, 1.2, "grisha", "dots", "thick", look=-8, brows="greedy") + kid(1000, 610, 1.1, "sonya", "happy", "grin")
    b += kid(1350, 650, 1.25, "vasya", "bored", "pout", look=-8, flip=-1)
    b += table(600)
    b += card(260, 680, 220, 120, 17, 4) + card(820, 700, 220, 120, 18, 5) + saucer(630, 670, 1.1) + counters(r, 12, 150, 1100, 640, 860)
    b += f'<g transform="translate(1180 580) rotate(-14)"><rect x="0" y="0" width="190" height="96" rx="6" fill="#9ab88a" stroke="#4a6a3a" stroke-width="4"/><rect x="12" y="12" width="166" height="72" rx="3" fill="none" stroke="#4a6a3a" stroke-width="3"/><text x="95" y="62" text-anchor="middle" font-family="Georgia, serif" font-size="46" font-weight="bold" fill="#3a5a2a">1 rub.</text></g>'
    return svg(b)


def a7():  # on the floor under the lamp: the hunt for the kopeck
    r = R(7); b = f'<rect width="1600" height="900" fill="{WALL}"/><rect y="0" width="1600" height="480" fill="{WALL}"/>' + "".join(f'<rect x="{x}" y="0" width="38" height="360" fill="{WALL2}" opacity=".55"/>' for x in range(20, 1600, 120))
    b += f'<rect y="360" width="1600" height="120" fill="{WOOD}"/><rect y="480" width="1600" height="420" fill="{FLOOR}"/>' + "".join(f'<path d="M{x} 480 L{x-90} 900" stroke="#241811" stroke-width="4"/>' for x in range(0, 1800, 160))
    b += f'<path d="M0 0 H1600 V250 Q800 330 0 250 Z" fill="{CLOTH}"/><path d="M0 250 Q800 330 1600 250" stroke="{CLOTH2}" stroke-width="12" fill="none"/>'
    b += "".join(f'<rect x="{x}" y="250" width="46" height="400" rx="10" fill="{WOOD}"/>' for x in (120, 1430))
    b += glow(800, 700, 560, .5)
    b += f'<g transform="translate(800 780)"><path d="M-40 0 H40 L50 -90 H-50 Z" fill="#f6e2a0"/><rect x="-46" y="-96" width="92" height="14" rx="6" fill="#b8893a"/><path d="M-20 -96 Q0 -150 20 -96 Z" fill="#b8893a"/><rect x="-54" y="0" width="108" height="16" rx="6" fill="#b8893a"/></g>'
    for who, x, y, sc_, fl, look in (("grisha", 330, 690, 1.15, 1, 6), ("anya", 1260, 690, 1.0, -1, -4), ("alyosha", 540, 800, .9, 1, 8)):
        k = KIDS[who]
        b += f'<g transform="translate({x} {y})"><ellipse cx="{-fl*90*sc_}" cy="40" rx="{110*sc_:.0f}" ry="{60*sc_:.0f}" fill="{k["shirt"]}"/><path d="M{-fl*160*sc_} 60 Q{-fl*190*sc_} 120 {-fl*130*sc_} 130" stroke="{k["col2"]}" stroke-width="30" fill="none" stroke-linecap="round"/>'
        b += f'<g transform="translate({fl*70*sc_} 40)">' + kid(0, 0, .56 * sc_, who, "dots", "o", look=look, arms=None, body=False, flip=1) + '</g>'
        b += f'<circle cx="{fl*110*sc_}" cy="110" r="{14*sc_:.0f}" fill="{k["skin"]}"/><circle cx="{fl*40*sc_}" cy="140" r="{14*sc_:.0f}" fill="{k["skin"]}"/></g>'
    b += f'<circle cx="1010" cy="810" r="15" fill="#c8883a" stroke="#7a4a1a" stroke-width="3"/><path d="M996 796 l8 8 m10 -4 l6 -10" stroke="#fff" stroke-width="3" stroke-linecap="round"/>'
    b += "".join(f'<ellipse cx="{r.randint(100,1500)}" cy="{r.randint(760,880)}" rx="14" ry="9" fill="#a8783a" transform="rotate({r.randint(0,90)} 100 100)"/>' for _ in range(9))
    b += f'<g transform="translate(800 120)"><path d="M-70 -120 L-70 140 L70 140 L70 -120 Z" fill="#4a5560" opacity="0"/></g>'
    return svg(b)


def a8():  # Mama's bed: the children asleep in a heap, kopecks scattered
    r = R(8); b = f'<rect width="1600" height="900" fill="#2a1a24"/>' + "".join(f'<rect x="{x}" y="0" width="38" height="560" fill="#321e2a" opacity=".6"/>' for x in range(20, 1600, 120))
    b += f'<rect y="560" width="1600" height="340" fill="{FLOOR}"/><rect y="440" width="1600" height="120" fill="#3a2a30"/>'
    b += f'<rect x="1240" y="90" width="230" height="300" rx="10" fill="#3a2a22"/><rect x="1260" y="110" width="190" height="260" fill="#162036"/><path d="M1355 110 V370 M1260 240 H1450" stroke="#3a2a22" stroke-width="10"/><circle cx="1390" cy="190" r="34" fill="#f3ecd2"/><circle cx="1390" cy="190" r="70" fill="#f3ecd2" opacity=".1"/>'
    b += glow(300, 330, 420, .22, "#f4b460") + f'<rect x="240" y="260" width="12" height="140" fill="#5a3a2a"/><path d="M220 260 Q246 200 272 260 Z" fill="#c4432e"/><ellipse cx="246" cy="280" rx="14" ry="22" fill="{GOLD}"/>'
    b += f'<rect x="120" y="470" width="1360" height="340" rx="40" fill="#5a3a2a"/><rect x="150" y="360" width="200" height="260" rx="30" fill="#7a4a34"/>'
    b += f'<rect x="150" y="600" width="1300" height="190" rx="36" fill="#9a4a5a"/>' + "".join(f'<circle cx="{x}" cy="{y}" r="22" fill="#b86a7a" opacity=".6"/>' for x in range(220, 1400, 160) for y in (660, 740))
    for i, (who, x, y, rot) in enumerate((("sonya", 430, 540, -6), ("alyosha", 700, 556, 4), ("grisha", 950, 590, -8), ("anya", 1120, 576, 6), ("andrei", 1330, 596, 10))):
        k = KIDS[who]
        b += f'<g transform="translate({x} {y}) rotate({rot})"><ellipse cx="0" cy="80" rx="{k["bw"]*.62:.0f}" ry="60" fill="{k["shirt"]}"/>' + kid(0, 20, .86, who, "sleep", "smile", arms=None, body=False, tilt=0) + '</g>'
    b += "".join(f'<circle cx="{r.randint(380,1450)}" cy="{r.randint(700,780)}" r="13" fill="#c8883a" stroke="#7a4a1a" stroke-width="3"/>' for _ in range(7))
    b += "".join(f'<text x="{x}" y="{y}" font-family="Georgia, serif" font-style="italic" font-size="{s_}" fill="{PAPER}" opacity=".8">z</text>' for x, y, s_ in ((470, 410, 44), (500, 370, 34), (1000, 430, 46), (1030, 390, 34)))
    return svg(b)


def cover(ru=False):
    r = R(99); w = 3000
    b = f'<rect width="{w}" height="{w}" fill="#3a1f26"/>' + "".join(f'<rect x="{x}" y="0" width="70" height="1980" fill="#4a272e" opacity=".7"/>' for x in range(30, w, 230))
    b += glow(1500, 1000, 1400, .35) + f'<path d="M1500 0 V420" stroke="#1a1210" stroke-width="14"/>'
    b += (f'<path d="M1330 520 Q1500 330 1670 520 Z" fill="#b8893a"/><path d="M1250 760 Q1260 540 1380 520 H1620 Q1740 540 1750 760 Z" fill="#f6e2a0"/><ellipse cx="1500" cy="764" rx="250" ry="26" fill="#e8c870"/>')
    b += kid(660, 2010, 2.7, "anya", "dots", "line", look=8, cheeks=True, brows="greedy") + kid(1200, 2020, 2.7, "grisha", "dots", "thick", look=-10, brows="greedy") + kid(1800, 2030, 2.3, "sonya", "happy", "grin") + kid(2330, 2030, 2.7, "alyosha", "dots", "smirk")
    b += f'<rect y="1980" width="{w}" height="1020" fill="{CLOTH}"/><rect y="1980" width="{w}" height="46" fill="#fbf4e2"/><path d="M0 2300 Q400 2350 800 2300 T1600 2300 T2400 2300 T3000 2300 V3000 H0 Z" fill="{CLOTH2}" opacity=".5"/>'
    b += saucer(1500, 2200, 2.4) + card(150, 2150, 560, 310, 21, 6) + card(2290, 2150, 560, 310, 22, 5) + counters(r, 26, 300, 2700, 2080, 2900) + nutshells(2000, 2560, 2.2) + apple(960, 2480, 2.2) + barrels(560, 2650, 2.6)
    T = ("АНТОН ЧЕХОВ", "Детвора") if ru else ("ANTON CHEKHOV", "Children")
    fs = 380 if ru else 400
    b += (f'<text x="1500" y="270" text-anchor="middle" font-family="Georgia, serif" font-size="100" letter-spacing="30" fill="#e3c27a">{T[0]}</text>'
          f'<text x="1500" y="1010" text-anchor="middle" font-family="Georgia, serif" font-weight="bold" font-size="{fs}" fill="{PAPER}" opacity="0">{T[1]}</text>')
    # the title goes over the lit wall, to the right and left of the lamp is not free: set it low on the cloth band
    b += (f'<rect x="900" y="2640" width="1200" height="8" fill="#a8782a"/>'
          f'<text x="1500" y="2900" text-anchor="middle" font-family="Georgia, serif" font-weight="bold" font-size="{fs*.62:.0f}" fill="#5a2f33">{T[1]}</text>')
    return svg(b, "", 3000, 3000)


FILES = {"1_table": a1, "2_greedy": a2, "3_calm": a3, "4_cockroach": a4, "5_window": a5, "6_vasya": a6, "7_search": a7, "8_bed": a8,
         "cover": cover, "cover_ru": lambda: cover(True)}
if __name__ == "__main__":
    for n, fn in FILES.items():
        open(f"{OUT}/{n}.svg", "w", encoding="utf-8").write(fn()); print("wrote", n)
