#!/usr/bin/env python3
"""Illustrations and cover for "The Girl Snow-Maiden" as SVG, in a soft, bright, rounded picture-book style for children
(helpers copied from the Moroz Ivanovich art script, which shares the style)."""
import random, math, os
OUT = "art"; os.makedirs(OUT, exist_ok=True)
SKIN, ROSE, INK, GOLD, RED, GREEN, BROWN, SNOW, ICE, BLUE = "#ffdcbd", "#ff9c8c", "#4a3326", "#ffd36b", "#e0564a", "#6cbf72", "#9a6a46", "#ffffff", "#bfe6ff", "#8cc4ee"


def R(s): return random.Random(s)


def svg(body, c1="#bfe3ff", c2="#fff6e6", w=1600, h=900):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}"><defs><linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">'
            f'<stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient></defs><rect width="{w}" height="{h}" fill="url(#sky)"/>{body}</svg>')


def flakes(r, n, w=1600, h=900, op=.9, big=6): return "".join(f'<circle cx="{r.randint(0,w)}" cy="{r.randint(0,h)}" r="{r.uniform(2,big):.1f}" fill="#fff" opacity="{op}"/>' for _ in range(n))


def ground(y=640, col="#f4f9ff", shade="#dcebfa", h=900):
    return (f'<path d="M0 {y} Q300 {y-50} 650 {y-10} T1300 {y-20} T1600 {y-30} V{h} H0 Z" fill="{col}"/>'
            f'<path d="M0 {y+80} Q500 {y+30} 900 {y+90} T1600 {y+50} V{h} H0 Z" fill="{shade}" opacity=".6"/>')


def pine(x, y, h, col="#4a9a78"):
    s = f'<rect x="{x-9}" y="{y-34}" width="18" height="38" rx="6" fill="{BROWN}"/>'
    for k in range(3):
        yy = y - 30 - h * .24 * k; w = h * .26 * (1 - k * .22)
        s += f'<path d="M{x-w:.0f} {yy:.0f} Q{x} {yy-h*.42:.0f} {x+w:.0f} {yy:.0f} Q{x} {yy+14:.0f} {x-w:.0f} {yy:.0f} Z" fill="{col}"/>'
        s += f'<path d="M{x-w*.7:.0f} {yy-8:.0f} Q{x} {yy-h*.38:.0f} {x+w*.7:.0f} {yy-8:.0f} Q{x} {yy-h*.2:.0f} {x-w*.7:.0f} {yy-8:.0f} Z" fill="#fff" opacity=".8"/>'
    return s


def face(cx, cy, r, mood="smile", old=False):
    e = f'<circle cx="{cx-r*.36}" cy="{cy-r*.05}" r="{r*.09}" fill="{INK}"/><circle cx="{cx+r*.36}" cy="{cy-r*.05}" r="{r*.09}" fill="{INK}"/>'
    e += f'<circle cx="{cx-r*.55}" cy="{cy+r*.22}" r="{r*.17}" fill="{ROSE}" opacity=".55"/><circle cx="{cx+r*.55}" cy="{cy+r*.22}" r="{r*.17}" fill="{ROSE}" opacity=".55"/>'
    if mood == "smile": e += f'<path d="M{cx-r*.3} {cy+r*.3} Q{cx} {cy+r*.6} {cx+r*.3} {cy+r*.3}" stroke="{INK}" stroke-width="{r*.08}" fill="none" stroke-linecap="round"/>'
    elif mood == "sulk": e += f'<path d="M{cx-r*.25} {cy+r*.5} Q{cx} {cy+r*.3} {cx+r*.25} {cy+r*.5}" stroke="{INK}" stroke-width="{r*.08}" fill="none" stroke-linecap="round"/><path d="M{cx-r*.5} {cy-r*.25} Q{cx-r*.36} {cy-r*.33} {cx-r*.2} {cy-r*.25} M{cx+r*.5} {cy-r*.25} Q{cx+r*.36} {cy-r*.33} {cx+r*.2} {cy-r*.25}" stroke="{INK}" stroke-width="{r*.06}" fill="none" stroke-linecap="round"/>'
    elif mood == "open": e += f'<ellipse cx="{cx}" cy="{cy+r*.42}" rx="{r*.2}" ry="{r*.24}" fill="#b04a3a"/>'
    elif mood == "sleep": e = f'<path d="M{cx-r*.5} {cy} Q{cx-r*.36} {cy+r*.12} {cx-r*.2} {cy} M{cx+r*.2} {cy} Q{cx+r*.36} {cy+r*.12} {cx+r*.5} {cy}" stroke="{INK}" stroke-width="{r*.07}" fill="none" stroke-linecap="round"/><circle cx="{cx-r*.58}" cy="{cy+r*.22}" r="{r*.17}" fill="{ROSE}" opacity=".55"/><circle cx="{cx+r*.58}" cy="{cy+r*.22}" r="{r*.17}" fill="{ROSE}" opacity=".55"/><path d="M{cx-r*.25} {cy+r*.4} Q{cx} {cy+r*.55} {cx+r*.25} {cy+r*.4}" stroke="{INK}" stroke-width="{r*.07}" fill="none" stroke-linecap="round"/>'
    return e


def kid(x, y, s=1.0, dress=RED, hair="#7a4a2a", lh=(-55, -70), rh=(55, -70), mood="smile", scarf="#fff3d6", apron=True, hold=""):
    """A little girl, feet at (x, y), about 330 units tall."""
    g = f'<g transform="translate({x} {y}) scale({s})">'
    g += f'<ellipse cx="0" cy="4" rx="70" ry="12" fill="#000" opacity=".08"/>'
    g += f'<rect x="-26" y="-48" width="20" height="46" rx="9" fill="#7a4a3a"/><rect x="6" y="-48" width="20" height="46" rx="9" fill="#7a4a3a"/>'
    g += f'<path d="M{lh[0]*.55:.0f} -140 L{lh[0]} {lh[1]}" stroke="{dress}" stroke-width="22" stroke-linecap="round"/><circle cx="{lh[0]}" cy="{lh[1]}" r="12" fill="{SKIN}"/>'
    g += f'<path d="M-46 -150 Q0 -176 46 -150 L72 -36 Q0 -12 -72 -36 Z" fill="{dress}"/>'
    if apron: g += f'<path d="M-26 -140 Q0 -150 26 -140 L38 -40 Q0 -28 -38 -40 Z" fill="#fff" opacity=".85"/>'
    g += f'<path d="M{rh[0]*.55:.0f} -140 L{rh[0]} {rh[1]}" stroke="{dress}" stroke-width="22" stroke-linecap="round"/><circle cx="{rh[0]}" cy="{rh[1]}" r="12" fill="{SKIN}"/>'
    g += hold
    g += f'<rect x="-10" y="-176" width="20" height="30" fill="{SKIN}"/><circle cx="0" cy="-212" r="48" fill="{SKIN}"/>'
    g += f'<path d="M-50 -214 Q-48 -268 0 -266 Q48 -268 50 -214 Q30 -240 0 -238 Q-30 -240 -50 -214 Z" fill="{hair}"/><path d="M-48 -206 Q-66 -160 -48 -128" stroke="{hair}" stroke-width="18" fill="none" stroke-linecap="round"/><circle cx="-50" cy="-126" r="9" fill="{RED}"/>'
    g += f'<path d="M-52 -224 Q0 -290 52 -224 L44 -236 Q0 -276 -44 -236 Z" fill="{scarf}"/><circle cx="0" cy="-268" r="6" fill="{GOLD}"/>'
    g += face(0, -208, 48, mood)
    return g + '</g>'


def frost(x, y, s=1.0, mood="smile", lh=(-80, -110), rh=(80, -110), hold=""):
    """Moroz Ivanovich: a kind old man with a long white beard, a fur hat and a pale-blue coat, feet at (x, y), about 400 units tall."""
    g = f'<g transform="translate({x} {y}) scale({s})">'
    g += f'<ellipse cx="0" cy="6" rx="110" ry="14" fill="#2a4a7a" opacity=".12"/>'
    g += f'<rect x="-38" y="-52" width="30" height="54" rx="12" fill="#3a5a8a"/><rect x="8" y="-52" width="30" height="54" rx="12" fill="#3a5a8a"/>'
    g += f'<path d="M{lh[0]*.6:.0f} -230 L{lh[0]} {lh[1]}" stroke="#9cc8ee" stroke-width="34" stroke-linecap="round"/><circle cx="{lh[0]}" cy="{lh[1]}" r="20" fill="#fff"/>'
    g += f'<path d="M-90 -250 Q0 -300 90 -250 L120 -50 Q0 -20 -120 -50 Z" fill="#9cc8ee"/><path d="M-30 -270 L30 -270 L36 -40 L-36 -40 Z" fill="#fff" opacity=".9"/>'
    g += f'<path d="M-120 -50 Q0 -20 120 -50 L118 -26 Q0 6 -118 -26 Z" fill="#fff"/><rect x="-110" y="-150" width="220" height="16" fill="#e0564a" opacity=".85"/>'
    g += f'<path d="M{rh[0]*.6:.0f} -230 L{rh[0]} {rh[1]}" stroke="#9cc8ee" stroke-width="34" stroke-linecap="round"/><circle cx="{rh[0]}" cy="{rh[1]}" r="20" fill="#fff"/>'
    g += hold
    g += f'<circle cx="0" cy="-318" r="62" fill="{SKIN}"/>'
    g += f'<path d="M-70 -318 Q-90 -190 -40 -170 Q0 -150 40 -170 Q90 -190 70 -318 Q60 -270 0 -262 Q-60 -270 -70 -318 Z" fill="#fff"/><path d="M-60 -250 Q-20 -226 0 -240 Q20 -226 60 -250 Q40 -210 0 -214 Q-40 -210 -60 -250 Z" fill="#f1f8ff"/>'
    g += f'<path d="M-66 -350 Q-60 -420 0 -430 Q60 -420 66 -350 Q0 -380 -66 -350 Z" fill="#fff"/><path d="M-76 -352 Q0 -388 76 -352 L72 -330 Q0 -364 -72 -330 Z" fill="#dff0ff"/><path d="M-34 -420 Q0 -470 34 -420 Z" fill="#fff"/>'
    g += f'<path d="M-44 -326 Q-30 -338 -16 -326 M16 -326 Q30 -338 44 -326" stroke="#fff" stroke-width="9" fill="none" stroke-linecap="round"/>'
    if mood == "sleep": g += f'<path d="M-40 -318 Q-28 -308 -16 -318 M16 -318 Q28 -308 40 -318" stroke="{INK}" stroke-width="5" fill="none" stroke-linecap="round"/>'
    else: g += f'<circle cx="-28" cy="-314" r="6" fill="{INK}"/><circle cx="28" cy="-314" r="6" fill="{INK}"/>'
    g += f'<circle cx="0" cy="-296" r="14" fill="{ROSE}"/><circle cx="-44" cy="-298" r="12" fill="{ROSE}" opacity=".5"/><circle cx="44" cy="-298" r="12" fill="{ROSE}" opacity=".5"/>'
    g += f'<path d="M-22 -268 Q0 -250 22 -268" stroke="{INK}" stroke-width="5" fill="none" stroke-linecap="round"/>' if mood != "open" else f'<ellipse cx="0" cy="-264" rx="16" ry="12" fill="#b04a3a"/>'
    return g + '</g>'


def cottage(x, y, w, h, lit=True, roof="#ffffff", wall="#d98a5a"):
    return (f'<rect x="{x}" y="{y-h}" width="{w}" height="{h}" rx="14" fill="{wall}"/><path d="M{x-24} {y-h+10} Q{x+w/2} {y-h-w*.34} {x+w+24} {y-h+10} Z" fill="{roof}"/>'
            f'<path d="M{x-24} {y-h+10} Q{x+w/2} {y-h-w*.34} {x+w+24} {y-h+10}" stroke="#cfe0f2" stroke-width="8" fill="none"/>'
            f'<rect x="{x+w*.12}" y="{y-h*.74}" width="{w*.26}" height="{h*.4}" rx="10" fill="{GOLD if lit else "#8aa8c8"}" stroke="#7a4a2a" stroke-width="7"/>'
            f'<rect x="{x+w*.62}" y="{y-h*.74}" width="{w*.26}" height="{h*.4}" rx="10" fill="{GOLD if lit else "#8aa8c8"}" stroke="#7a4a2a" stroke-width="7"/>'
            f'<rect x="{x+w*.42}" y="{y-h*.5}" width="{w*.16}" height="{h*.5}" rx="12" fill="#7a4a2a"/>')


def well(x, y, s=1.0, bucket=True):
    g = f'<g transform="translate({x} {y}) scale({s})"><rect x="-110" y="-120" width="220" height="130" rx="24" fill="#b9b0a4"/><path d="M-110 -120 H110" stroke="#9a9084" stroke-width="10"/>'
    g += f'<ellipse cx="0" cy="-120" rx="100" ry="22" fill="#4a6a8a"/><rect x="-100" y="-300" width="16" height="190" rx="6" fill="{BROWN}"/><rect x="84" y="-300" width="16" height="190" rx="6" fill="{BROWN}"/>'
    g += f'<path d="M-130 -296 Q0 -380 130 -296 Z" fill="#fff"/><path d="M-130 -296 Q0 -380 130 -296" stroke="#cfe0f2" stroke-width="8" fill="none"/><rect x="-100" y="-282" width="200" height="14" rx="6" fill="#7a5638"/>'
    if bucket: g += f'<path d="M0 -268 V-170" stroke="#7a5638" stroke-width="6"/><path d="M-30 -170 H30 L24 -120 H-24 Z" fill="#b0763c"/><path d="M-30 -170 H30" stroke="#5a3a1a" stroke-width="8"/>'
    return g + '</g>'


def bucket(x, y, s=1.0, coins=False):
    g = f'<g transform="translate({x} {y}) scale({s})"><path d="M-40 -70 H40 L32 0 H-32 Z" fill="#b0763c"/><path d="M-40 -70 H40" stroke="#5a3a1a" stroke-width="8"/><path d="M-36 -70 Q0 -130 36 -70" stroke="#5a3a1a" stroke-width="5" fill="none"/>'
    if coins: g += "".join(f'<circle cx="{cx}" cy="{cy}" r="11" fill="#e8e8f0" stroke="#aeb4c8" stroke-width="3"/>' for cx, cy in ((-22, -72), (0, -80), (22, -72), (-10, -90), (12, -92)))
    return g + '</g>'


def rooster(x, y, s=1.0, flip=1, crow=True):
    g = f'<g transform="translate({x} {y}) scale({s*flip} {s})">'
    g += f'<path d="M-50 -90 Q-110 -150 -90 -210 Q-60 -150 -30 -120 Q-80 -190 -20 -230 Q0 -150 10 -110 Z" fill="#3aa0a0"/><path d="M-70 -120 Q-90 -190 -40 -230" stroke="{RED}" stroke-width="12" fill="none" stroke-linecap="round"/>'
    g += f'<ellipse cx="0" cy="-80" rx="70" ry="56" fill="#f2a24a"/><path d="M-30 -80 Q10 -30 60 -80 Q10 -60 -30 -80 Z" fill="#c8742a"/><rect x="-12" y="-30" width="9" height="36" rx="4" fill="#e8a020"/><rect x="14" y="-30" width="9" height="36" rx="4" fill="#e8a020"/>'
    g += f'<circle cx="52" cy="-150" r="34" fill="#f2a24a"/><path d="M40 -190 Q52 -214 62 -186 Q74 -204 74 -176 Z" fill="{RED}"/><path d="M84 -154 L{118 if not crow else 124} {-160 if not crow else -170} L84 {-142 if not crow else -150} Z" fill="#ffc83a"/>'
    if crow: g += f'<path d="M84 -146 L122 -134 L86 -136 Z" fill="#ffc83a"/>'
    g += f'<circle cx="58" cy="-156" r="6" fill="{INK}"/><path d="M60 -116 Q64 -90 56 -112 Z" fill="{RED}"/><path d="M40 -90 Q60 -140 54 -118" stroke="#f2a24a" stroke-width="30" fill="none"/>'
    return g + '</g>'


def pie(x, y, s=1.0, mood="smile"):
    g = f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="0" cy="-40" rx="86" ry="52" fill="#e8a040"/><path d="M-80 -56 Q0 -128 80 -56 Q0 -76 -80 -56 Z" fill="#f4c060"/>'
    g += "".join(f'<circle cx="{px}" cy="{py}" r="5" fill="#fff6dc"/>' for px, py in ((-40, -82), (-10, -92), (22, -90), (50, -78), (0, -74)))
    g += f'<path d="M-76 -40 Q0 -4 76 -40" stroke="#c07820" stroke-width="7" fill="none"/>' + face(0, -50, 38, mood) + '</g>'
    return g


def apple_tree(x, y, s=1.0, faces=True):
    g = f'<g transform="translate({x} {y}) scale({s})"><rect x="-26" y="-240" width="52" height="250" rx="22" fill="{BROWN}"/>'
    g += f'<circle cx="0" cy="-330" r="170" fill="#7cc77a"/><circle cx="-120" cy="-260" r="100" fill="#6cbf72"/><circle cx="120" cy="-270" r="104" fill="#6cbf72"/><circle cx="20" cy="-410" r="100" fill="#8ad486"/>'
    for ax, ay in ((-100, -300), (60, -380), (110, -270), (-30, -230), (-60, -400), (10, -320), (140, -340)):
        g += f'<circle cx="{ax}" cy="{ay}" r="26" fill="#ffc83a"/><circle cx="{ax-8}" cy="{ay-8}" r="7" fill="#fff" opacity=".7"/>'
        if faces: g += f'<circle cx="{ax-8}" cy="{ay+2}" r="3.2" fill="{INK}"/><circle cx="{ax+8}" cy="{ay+2}" r="3.2" fill="{INK}"/><path d="M{ax-8} {ay+10} Q{ax} {ay+17} {ax+8} {ay+10}" stroke="{INK}" stroke-width="3" fill="none"/>'
    return g + '</g>'


def pot(x, y, s=1.0):
    return (f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="0" cy="0" rx="130" ry="26" fill="#000" opacity=".1"/><path d="M-120 -150 H120 L100 -10 Q0 20 -100 -10 Z" fill="#7a7a8a"/><path d="M-130 -154 H130" stroke="#5a5a6a" stroke-width="16" stroke-linecap="round"/>'
            f'<path d="M-100 -150 Q-60 -200 -20 -150 M10 -150 Q50 -210 90 -150" stroke="#6cbf72" stroke-width="14" fill="none" stroke-linecap="round"/><circle cx="-50" cy="-170" r="18" fill="#e08a5a"/><circle cx="40" cy="-180" r="16" fill="#c8c0a0"/><circle cx="70" cy="-165" r="14" fill="#e0564a"/></g>')


def icebench(x, y, s=1.0):
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-150" y="-70" width="300" height="34" rx="14" fill="#cfeaff"/><rect x="-130" y="-40" width="40" height="46" rx="10" fill="#aadaf8"/><rect x="90" y="-40" width="40" height="46" rx="10" fill="#aadaf8"/>'
            f'<path d="M-130 -64 H100" stroke="#fff" stroke-width="7" stroke-linecap="round" opacity=".8"/></g>')


def sparkles(r, n, x0=0, x1=1600, y0=0, y1=900, col="#fff"):
    s = ""
    for _ in range(n):
        x, y, k = r.uniform(x0, x1), r.uniform(y0, y1), r.uniform(8, 20)
        s += f'<path d="M{x:.0f} {y-k:.0f} L{x+k*.28:.0f} {y-k*.28:.0f} L{x+k:.0f} {y:.0f} L{x+k*.28:.0f} {y+k*.28:.0f} L{x:.0f} {y+k:.0f} L{x-k*.28:.0f} {y+k*.28:.0f} L{x-k:.0f} {y:.0f} L{x-k*.28:.0f} {y-k*.28:.0f} Z" fill="{col}" opacity=".85"/>'
    return s


def icewall(c1="#bfe9ff", c2="#eaf8ff"):
    """The inside of the ice house: pale walls, a glittering floor, snow-star decorations."""
    r = R(77)
    b = f'<rect width="1600" height="900" fill="{c1}"/><rect y="640" width="1600" height="260" fill="{c2}"/><path d="M0 640 H1600" stroke="#fff" stroke-width="10"/>'
    for i in range(7):
        x = 120 + i * 230; b += f'<path d="M{x} 120 V300 M{x-40} 160 L{x+40} 260 M{x+40} 160 L{x-40} 260" stroke="#fff" stroke-width="12" stroke-linecap="round" opacity=".8"/>'
    return b + sparkles(r, 30, 0, 1600, 80, 860)


def kitchen_wall(c="#ffe8c8"):
    return f'<rect width="1600" height="900" fill="{c}"/><rect y="680" width="1600" height="220" fill="#d9a56a"/><path d="M0 680 H1600" stroke="#b07a42" stroke-width="10"/>'


def stove(x, y, s=1.0, lit=True):
    g = f'<g transform="translate({x} {y}) scale({s})"><rect x="-190" y="-340" width="380" height="340" rx="30" fill="#f4ecdc"/><path d="M-190 -340 Q0 -420 190 -340 Z" fill="#e8dcc4"/><rect x="-100" y="-210" width="200" height="130" rx="60" fill="#3a2418"/>'
    if lit: g += f'<ellipse cx="0" cy="-130" rx="80" ry="40" fill="{GOLD}" opacity=".8"/>'
    return g + f'<path d="M-150 -300 H150 M-150 -280 H150" stroke="#d8c8a8" stroke-width="6"/></g>'


def snowhill_scene(r, sky=("#a8d8ff", "#fff0dc"), trees=True):
    b = ground(640)
    if trees: b += "".join(pine(x, 640 + r.randint(0, 50), r.randint(260, 360)) for x in (90, 230, 1380, 1500, 1260))
    return b




# ---------------------------------------------------------------------------------------------------- new characters
def quad(x, y, s=1.0, kind="dog", flip=1, bark=False, sit=False):
    """A friendly four-legged animal facing right (flip=-1 faces left), feet at (x, y), about 220 units tall."""
    P = {"dog": ("#e8b878", "#fff3dc", "#a8683a", "#e8b878"), "wolf": ("#9aa4b4", "#e2e7ee", "#7a8494", "#8a94a4"), "fox": ("#f0903a", "#fff6e8", "#c8641a", "#f0903a")}[kind]
    body, belly, ear, tailc = P
    leg = "#7a4a2a" if kind == "fox" else body
    g = f'<g transform="translate({x} {y}) scale({s*flip} {s})"><ellipse cx="0" cy="6" rx="120" ry="14" fill="#000" opacity=".08"/>'
    if kind == "dog":
        g += f'<path d="M-100 -120 Q-150 -170 -130 -215" stroke="{tailc}" stroke-width="24" fill="none" stroke-linecap="round"/>'
    elif kind == "wolf":
        g += f'<path d="M-100 -110 Q-170 -100 -170 -40 Q-130 -70 -90 -70 Z" fill="{tailc}"/>'
    else:
        g += f'<path d="M-90 -100 Q-210 -150 -190 -250 Q-120 -190 -70 -130 Z" fill="{tailc}"/><path d="M-190 -250 Q-170 -206 -150 -186 Q-200 -176 -190 -250 Z" fill="#fff"/>'
    for lx in (-72, -36, 46, 82):
        g += f'<rect x="{lx-12}" y="-62" width="24" height="64" rx="11" fill="{leg}"/>'
    g += f'<ellipse cx="0" cy="-104" rx="115" ry="58" fill="{body}"/><ellipse cx="8" cy="-84" rx="74" ry="34" fill="{belly}"/>'
    g += f'<circle cx="108" cy="-156" r="54" fill="{body}"/>'
    if kind == "dog":
        g += f'<ellipse cx="74" cy="-152" rx="19" ry="42" fill="{ear}" transform="rotate(18 74 -152)"/>'
    else:
        g += f'<path d="M72 -184 L66 -250 L108 -200 Z" fill="{ear}"/><path d="M118 -204 L140 -258 L150 -186 Z" fill="{ear}"/>'
    sn = 38 if kind == "dog" else 46
    g += f'<ellipse cx="{140 if kind=="dog" else 146}" cy="-138" rx="{sn}" ry="{24 if kind=="dog" else 20}" fill="{belly}"/><circle cx="{176 if kind=="dog" else 186}" cy="-144" r="9" fill="{INK}"/>'
    g += f'<circle cx="114" cy="-168" r="7" fill="{INK}"/><circle cx="111" cy="-171" r="2.4" fill="#fff"/><circle cx="96" cy="-140" r="12" fill="{ROSE}" opacity=".5"/>'
    if bark:
        g += f'<ellipse cx="148" cy="-120" rx="16" ry="12" fill="#b04a3a"/>'
    else:
        g += f'<path d="M130 -122 Q148 -108 168 -124" stroke="{INK}" stroke-width="5" fill="none" stroke-linecap="round"/>'
    return g + '</g>'


def bear(x, y, s=1.0):
    """A big round friendly brown bear standing up, feet at (x, y), about 420 units tall."""
    g = f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="0" cy="8" rx="150" ry="16" fill="#000" opacity=".1"/>'
    g += f'<ellipse cx="-70" cy="-30" rx="46" ry="34" fill="#8a5a3a"/><ellipse cx="70" cy="-30" rx="46" ry="34" fill="#8a5a3a"/>'
    g += f'<ellipse cx="0" cy="-170" rx="130" ry="150" fill="#a06a42"/><ellipse cx="0" cy="-150" rx="84" ry="100" fill="#e8c8a0"/>'
    g += f'<path d="M-110 -250 Q-170 -170 -140 -110" stroke="#a06a42" stroke-width="44" fill="none" stroke-linecap="round"/><path d="M110 -250 Q170 -170 140 -110" stroke="#a06a42" stroke-width="44" fill="none" stroke-linecap="round"/>'
    g += f'<circle cx="0" cy="-340" r="82" fill="#a06a42"/><circle cx="-66" cy="-408" r="28" fill="#a06a42"/><circle cx="66" cy="-408" r="28" fill="#a06a42"/><circle cx="-66" cy="-408" r="15" fill="#e8c8a0"/><circle cx="66" cy="-408" r="15" fill="#e8c8a0"/>'
    g += f'<ellipse cx="0" cy="-316" rx="44" ry="34" fill="#e8c8a0"/><ellipse cx="0" cy="-328" rx="15" ry="11" fill="{INK}"/><circle cx="-34" cy="-352" r="8" fill="{INK}"/><circle cx="34" cy="-352" r="8" fill="{INK}"/>'
    g += f'<path d="M-18 -300 Q0 -284 18 -300" stroke="{INK}" stroke-width="5" fill="none" stroke-linecap="round"/><circle cx="-56" cy="-324" r="12" fill="{ROSE}" opacity=".5"/><circle cx="56" cy="-324" r="12" fill="{ROSE}" opacity=".5"/>'
    return g + '</g>'


def oldman(x, y, s=1.0, mood="smile", lh=(-80, -110), rh=(80, -110), hold=""):
    """The old man: Frost's shape in a brown coat with a golden sash."""
    return (frost(x, y, s, mood, lh, rh, hold).replace("#9cc8ee", "#a8683a").replace("#e0564a", "#e8c05a").replace("#3a5a8a", "#5a3a2a").replace("#2a4a7a", "#4a3326"))


def oldwoman(x, y, s=1.0, mood="smile", lh=(-55, -70), rh=(55, -70), hold=""):
    return kid(x, y, s, "#8a5a7a", hair="#d8d8e0", lh=lh, rh=rh, mood=mood, scarf="#d0705a", hold=hold)


def snowgirl(x, y, s=1.0, mood="smile", lh=(-55, -70), rh=(55, -70), hold=""):
    flake = '<path d="M0 -118 v-34 M-17 -135 h34 M-12 -147 l24 24 M12 -147 l-24 24" stroke="#7ab8ee" stroke-width="5" stroke-linecap="round"/>'
    return kid(x, y, s, "#cfe8ff", hair="#e8d49a", lh=lh, rh=rh, mood=mood, scarf="#ffffff", apron=False, hold=flake + hold)


def hen(x, y, s=1.0):
    return (f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="0" cy="-34" rx="44" ry="34" fill="#fff6e6"/><circle cx="36" cy="-70" r="20" fill="#fff6e6"/><path d="M30 -92 q6 -14 12 0 q8 -10 6 4 z" fill="{RED}"/>'
            f'<path d="M54 -70 l16 6 l-16 6 z" fill="#ffc83a"/><circle cx="42" cy="-74" r="3.4" fill="{INK}"/><path d="M-44 -40 q-20 -30 -4 -50 q10 20 20 22 z" fill="#f0e0c0"/><rect x="-8" y="-4" width="5" height="16" fill="#e8a020"/><rect x="10" y="-4" width="5" height="16" fill="#e8a020"/></g>')


def bush(x, y, s=1.0, berries=True, col="#5fb86a"):
    g = f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="0" cy="-60" rx="150" ry="80" fill="{col}"/><ellipse cx="-80" cy="-50" rx="90" ry="60" fill="#6cc576"/><ellipse cx="90" cy="-54" rx="90" ry="60" fill="#54ac62"/>'
    if berries:
        for bx, by in ((-90, -70), (-40, -40), (10, -90), (60, -50), (110, -80), (-10, -50), (130, -40), (-120, -30)):
            g += f'<circle cx="{bx}" cy="{by}" r="12" fill="#e0384a"/><circle cx="{bx-4}" cy="{by-4}" r="3.5" fill="#fff" opacity=".7"/>'
    return g + '</g>'


def leafy_tree(x, y, s=1.0, col="#58b068", trunk="#8a5a3a"):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-40 0 Q-30 -200 -26 -330 H26 Q30 -200 44 0 Z" fill="{trunk}"/>'
            f'<path d="M0 -240 Q90 -290 150 -340" stroke="{trunk}" stroke-width="30" fill="none" stroke-linecap="round"/>'
            f'<circle cx="0" cy="-440" r="190" fill="{col}"/><circle cx="-150" cy="-380" r="120" fill="#66c076"/><circle cx="160" cy="-400" r="130" fill="#4fa660"/><circle cx="30" cy="-560" r="110" fill="#6fca7e"/></g>')


def forest_back(r, c1="#cdeed0", c2="#8fd09a"):
    b = f'<rect width="1600" height="900" fill="#e6f6ee"/>'
    for i in range(9):
        x = 60 + i * 190 + r.randint(-30, 30)
        b += f'<rect x="{x-18}" y="120" width="36" height="560" rx="14" fill="#a8d0a8" opacity=".7"/><circle cx="{x}" cy="150" r="130" fill="{c1}" opacity=".85"/>'
    b += f'<path d="M0 640 Q400 600 800 640 T1600 630 V900 H0 Z" fill="{c2}"/><path d="M0 760 Q500 720 900 770 T1600 740 V900 H0 Z" fill="#79c487"/>'
    return b + "".join(f'<circle cx="{r.randint(0,1600)}" cy="{r.randint(700,880)}" r="{r.randint(5,9)}" fill="{c}"/>' for c in ("#ffd36b", "#ff9cb0", "#fff") for _ in range(8))


def room(c="#ffe8c8", floor="#d9a56a"):
    return f'<rect width="1600" height="900" fill="{c}"/><rect y="690" width="1600" height="210" fill="{floor}"/><path d="M0 690 H1600" stroke="#b07a42" stroke-width="10"/>'


def window(x, y, w=380, h=340, night=False, sun=False):
    col = "#2c4a88" if night else "#bfe6ff"
    g = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="24" fill="{col}" stroke="#9a6a46" stroke-width="16"/><path d="M{x+w/2} {y} V{y+h} M{x} {y+h/2} H{x+w}" stroke="#9a6a46" stroke-width="12"/>'
    if night:
        r = R(5); g += sparkles(r, 8, x + 20, x + w - 20, y + 20, y + h - 20, "#fff6c8")
    if sun:
        g += f'<circle cx="{x+w*.72}" cy="{y+h*.3}" r="46" fill="#fff0a0"/>' + "".join(f'<path d="M{x+w*.72} {y+h*.3} L{x+w*.72+dx} {y+h*.3+dy}" stroke="#fff0a0" stroke-width="10" stroke-linecap="round"/>' for dx, dy in ((80, 0), (-80, 0), (0, 80), (60, 60), (-60, 60)))
    return g


def hut_pot(x, y, s=1.0):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-70 -110 H70 L58 0 Q0 16 -58 0 Z" fill="#c8743c"/><path d="M-76 -112 H76" stroke="#8a4a1a" stroke-width="12" stroke-linecap="round"/>'
            f'<path d="M-72 -112 Q-50 -150 0 -140 Q50 -150 72 -112 Q0 -96 -72 -112 Z" fill="#f4ecdc" stroke="#d8c8a8" stroke-width="4"/><circle cx="-26" cy="-124" r="5" fill="#d8c8a8"/></g>')


def sun_glow(cx, cy, r=220):
    return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#fff3b0" opacity=".35"/><circle cx="{cx}" cy="{cy}" r="{r*.6}" fill="#fff3b0" opacity=".4"/>'


# ---------------------------------------------------------------------------------------------------- the pictures
def p1():   # the fireside: the storyteller's room, snow at the window, two children under a blanket
    r = R(1); b = room("#7a5a8a", "#8a5a3a") + window(1080, 150, 360, 340, night=True) + stove(300, 770, 1.05, True) + f'<circle cx="300" cy="600" r="280" fill="{GOLD}" opacity=".16"/>'
    b += '<g transform="translate(840 800)"><rect x="-230" y="-30" width="460" height="60" rx="20" fill="#b57a4a"/></g>'
    b += kid(760, 790, .8, RED, lh=(-50, -50), rh=(50, -50)) + kid(930, 800, .72, "#6cbf72", hair="#2a2a3a", lh=(-50, -50), rh=(50, -50))
    b += f'<path d="M640 780 Q850 650 1060 780 V820 H640 Z" fill="#7ab0e8" opacity=".92"/><path d="M640 780 Q850 650 1060 780" stroke="#fff" stroke-width="8" fill="none" opacity=".7"/>'
    b += f'<rect x="1180" y="560" width="26" height="130" rx="8" fill="#f4ecdc"/><path d="M1193 540 q-14 -28 0 -44 q14 16 0 44 z" fill="{GOLD}"/><circle cx="1193" cy="540" r="60" fill="{GOLD}" opacity=".2"/>'
    return svg(b, "#7a5a8a", "#7a5a8a")


def p2():   # a snowy village street on a holiday: children play with snowballs, the old couple at the gate, the old man holds a snowball
    r = R(2); b = ground(640) + cottage(120, 700, 420, 260) + pine(1500, 700, 330) + pine(1360, 690, 240)
    b += f'<rect x="560" y="560" width="30" height="150" rx="8" fill="#9a6a46"/><rect x="760" y="560" width="30" height="150" rx="8" fill="#9a6a46"/><path d="M560 590 Q675 540 790 590" stroke="#9a6a46" stroke-width="16" fill="none"/>'
    b += oldman(640, 830, .85, "smile", lh=(-70, -120), rh=(60, -190), hold=f'<circle cx="62" cy="-208" r="22" fill="#fff" stroke="#cfe0f2" stroke-width="4"/>') + oldwoman(830, 840, 1.0, "smile")
    b += kid(1100, 770, .62, RED, lh=(-50, -90), rh=(55, -120), mood="open") + kid(1260, 760, .58, "#6cbf72", hair="#2a2a3a", lh=(-50, -100), rh=(55, -80)) + kid(1010, 740, .5, "#ffd36b", hair="#c88a4a")
    b += "".join(f'<circle cx="{x}" cy="{y}" r="{rr}" fill="#fff" stroke="#cfe0f2" stroke-width="3"/>' for x, y, rr in ((1180, 620, 18), (1330, 700, 14), (1060, 690, 16), (940, 800, 20)))
    return svg(b + flakes(r, 60, op=.8), "#bfe3ff", "#fff6e6")


def p3():   # the pot with a little cloth on the window sill; morning sun melts the snowball; the old couple lean in to listen
    r = R(3); b = room() + window(560, 90, 520, 420, sun=True) + f'<rect x="520" y="500" width="600" height="40" rx="14" fill="#b57a4a"/>' + sun_glow(950, 220, 260)
    b += hut_pot(830, 500, 1.55) + f'<path d="M800 300 Q830 260 860 300" stroke="#fff" stroke-width="8" fill="none" opacity=".8"/>'
    b += oldman(300, 840, 1.0, "open", lh=(-60, -120), rh=(100, -160)) + oldwoman(1280, 850, 1.1, "open", lh=(-60, -120), rh=(-90, -180))
    b += sparkles(r, 18, 680, 1000, 180, 460, "#fff") + f'<text x="900" y="400" font-family="Georgia, serif" font-size="46" font-style="italic" fill="#c8743c" opacity=".0">squeak</text>'
    return svg(b, "#ffe8c8", "#ffe8c8")


def p4():   # the Snow-Maiden is here: the old man rocks her in a towel, the old woman sews a little dress
    r = R(4); b = room() + window(1120, 120, 340, 320) + stove(260, 770, 1.1, True) + f'<circle cx="260" cy="620" r="260" fill="{GOLD}" opacity=".15"/>'
    b += oldwoman(1010, 850, 1.1, "smile", lh=(-60, -70), rh=(-40, -120), hold=f'<path d="M-100 -90 L-150 -60 L-120 -20 Z" fill="#ff9cb0"/>') + f'<path d="M900 760 Q1000 700 1100 780" stroke="#ff9cb0" stroke-width="18" fill="none"/>'
    b += oldman(620, 850, 1.05, "smile", lh=(-30, -120), rh=(50, -120))
    b += f'<g transform="translate(640 560)"><ellipse cx="0" cy="40" rx="86" ry="52" fill="#fff" stroke="#cfe0f2" stroke-width="6"/><ellipse cx="0" cy="40" rx="70" ry="36" fill="#eaf4ff"/><circle cx="-26" cy="-4" r="40" fill="{SKIN}"/><path d="M-62 -14 Q-26 -70 10 -14 Q-26 -36 -62 -14 Z" fill="#e8d49a"/>{face(-26, -4, 40, "smile")}<circle cx="-26" cy="-58" r="6" fill="#fff"/></g>'
    b += sparkles(r, 10, 520, 760, 380, 520, "#bfe6ff") + "".join(f'<path d="M{x} {y} q10 -18 24 -6" stroke="{BLUE}" stroke-width="5" fill="none"/><circle cx="{x+2}" cy="{y+4}" r="5" fill="{BLUE}"/>' for x, y in ((800, 360), (850, 320), (900, 372)))
    return svg(b, "#ffe8c8", "#ffe8c8")


def p5():   # the fox begs Zhuchka at the shed door; the hens peep out
    r = R(5); b = ground(650) + f'<rect x="760" y="360" width="560" height="340" rx="20" fill="#c47a4a"/><path d="M730 372 Q1040 190 1350 372 Z" fill="#fff"/><path d="M730 372 Q1040 190 1350 372" stroke="#cfe0f2" stroke-width="8" fill="none"/>'
    b += f'<rect x="940" y="480" width="200" height="220" rx="16" fill="#4a3326"/><path d="M940 700 V480 L1060 460 V700 Z" fill="#8a5a3a"/>' + hen(1020, 690, 1.0) + hen(1100, 700, .85) + pine(1500, 720, 300)
    b += quad(640, 800, 1.3, "dog", 1, False) + quad(300, 800, 1.2, "fox", 1) + f'<path d="M150 590 q-40 -70 20 -120" stroke="{BLUE}" stroke-width="0" fill="none"/>'
    b += f'<rect x="395" y="595" width="64" height="26" rx="12" fill="#fff" transform="rotate(-12 395 595)"/>'
    return svg(b + flakes(r, 50, op=.7), "#bfe3ff", "#fff6e6")


def p6():   # summer forest: girls pick berries, the Snow-Maiden among them
    r = R(6); b = forest_back(r) + bush(280, 800, 1.2) + bush(1330, 810, 1.3) + bush(760, 850, 1.0)
    b += kid(520, 830, .95, "#e0564a", hair="#6a3a1a", lh=(-60, -60), rh=(70, -50), hold=f'<path d="M60 -90 q40 -30 70 0 l-14 40 h-44 z" fill="#c07a3a"/>') + snowgirl(900, 840, 1.1, "smile", lh=(-60, -70), rh=(70, -70), hold='<path d="M60 -90 q40 -30 70 0 l-14 40 h-44 z" fill="#c07a3a"/>')
    b += kid(1130, 820, .9, "#ffd36b", hair="#2a2a3a", lh=(-50, -50), rh=(60, -100), mood="open")
    b += sun_glow(1350, 130, 180)
    return svg(b, "#cdf0f8", "#e6f6ee")


def p7():   # lost: the Snow-Maiden sits up in the tree and cries
    r = R(7); b = f'<rect width="1600" height="900" fill="#9fc8b0"/><rect width="1600" height="500" fill="#7fb8a0" opacity=".6"/>'
    b += "".join(f'<rect x="{60+i*200}" y="80" width="40" height="640" rx="14" fill="#6a9a84" opacity=".8"/>' for i in range(8))
    b += f'<path d="M0 700 Q400 660 800 700 T1600 690 V900 H0 Z" fill="#6cae7c"/>' + leafy_tree(800, 840, 1.5)
    b += snowgirl(1000, 560, .75, "open", lh=(-70, -60), rh=(60, -120)) + f'<path d="M940 360 q-12 30 0 44" stroke="#7ab8ee" stroke-width="8" fill="none" stroke-linecap="round"/>'
    b += f'<g fill="#fff" opacity=".9"><circle cx="950" cy="420" r="9"/><circle cx="1050" cy="428" r="9"/></g>'
    b += bush(250, 830, 1.0, False, "#4f9e60") + bush(1400, 840, 1.1, False, "#4f9e60")
    return svg(b, "#9fc8b0", "#6cae7c")


def tree_scene(seed, who):
    r = R(seed); b = forest_back(r, "#cde8d0", "#82c490") + leafy_tree(1060, 850, 1.45)
    b += snowgirl(1180, 590, .75, "smile", lh=(-70, -50), rh=(60, -60))
    if who == "bear":
        b += bear(620, 860, 1.1) + bush(240, 840, 1.0, False, "#4f9e60") + bush(1480, 850, 1.0, False, "#4f9e60")
    elif who == "wolf":
        b += bush(240, 840, 1.0, False, "#4f9e60") + quad(700, 850, 1.5, "wolf", 1) + bush(1480, 850, 1.0, False, "#4f9e60") + bear(160, 760, .4)
    else:
        b += bush(240, 840, 1.0, False, "#4f9e60") + quad(780, 850, 1.5, "fox", 1) + quad(430, 850, 1.0, "fox", 1).replace("<g ", "<g opacity='0' ", 1) + bush(1480, 850, 1.0, False, "#4f9e60")
    return svg(b, "#cdeed0", "#82c490")


def p8(): return tree_scene(8, "bear")      # the bear below the tree
def p8b(): return tree_scene(81, "wolf")    # the wolf; the bear walks away
def p8c(): return tree_scene(82, "fox")     # the fox coaxes


def p9():   # Zhuchka comes barking; the fox runs away; the Snow-Maiden climbs down and Zhuchka licks her face
    r = R(9); b = forest_back(r) + leafy_tree(1300, 850, 1.1) + quad(1390, 780, .7, "fox", 1) + f'<path d="M1560 700 q40 -10 30 -60" stroke="#ffffff" stroke-width="14" fill="none" stroke-linecap="round" opacity=".7"/>'
    b += quad(620, 860, 1.9, "dog", 1, True) + snowgirl(1010, 840, 1.15, "smile", lh=(-60, -60), rh=(-90, -120))
    b += f'<path d="M860 440 q30 -40 70 -20 M840 400 q60 -70 120 -30" stroke="{GOLD}" stroke-width="10" fill="none" stroke-linecap="round"/>' + sun_glow(300, 160, 160)
    b += f'<rect x="120" y="760" width="110" height="80" rx="30" fill="#8a5a3a"/>' + bear(170, 700, .35)
    return svg(b, "#cdeed0", "#82c490")


def p10():  # home again: the Snow-Maiden tucked in bed, the old couple wipe happy tears, Zhuchka with a bowl of milk
    r = R(10); b = room("#ffdcc0") + window(1180, 110, 300, 290, night=True) + stove(250, 770, 1.0, True) + f'<circle cx="260" cy="620" r="260" fill="{GOLD}" opacity=".16"/>'
    b += f'<rect x="560" y="560" width="620" height="170" rx="40" fill="#c8743c"/><rect x="580" y="540" width="580" height="140" rx="40" fill="#fff"/><path d="M580 600 Q870 540 1160 600 V690 H580 Z" fill="#7ab0e8"/><path d="M580 600 Q870 540 1160 600" stroke="#fff" stroke-width="8" fill="none"/>'
    b += f'<g transform="translate(700 560)"><circle r="56" fill="{SKIN}"/><path d="M-62 -18 Q-60 -78 0 -76 Q60 -78 62 -18 Q30 -50 0 -48 Q-30 -50 -62 -18 Z" fill="#e8d49a"/>{face(0, 2, 56, "sleep")}</g>'
    b += oldman(1270, 850, .9, "smile", lh=(-60, -110), rh=(-30, -230)) + oldwoman(450, 860, .95, "smile", lh=(40, -190), rh=(60, -80))
    b += quad(930, 860, 1.0, "dog", -1) + f'<ellipse cx="780" cy="850" rx="60" ry="16" fill="#cfe0f2"/><ellipse cx="780" cy="842" rx="46" ry="9" fill="#fff"/>'
    b += "".join(f'<circle cx="{x}" cy="{y}" r="7" fill="#7ab8ee"/>' for x, y in ((420, 600), (1250, 520)))
    return svg(b, "#ffdcc0", "#ffdcc0")


def p11():  # the Snow-Maiden grows up: helps in the sunny yard, the old couple smile at the cottage door
    r = R(11); b = f'<path d="M0 640 Q400 600 800 640 T1600 630 V900 H0 Z" fill="#9ed48a"/><path d="M0 760 Q500 720 900 770 T1600 740 V900 H0 Z" fill="#86c777"/>' + cottage(980, 700, 430, 270, True, "#e8c070") + sun_glow(300, 140, 170)
    b += "".join(f'<circle cx="{x}" cy="{y}" r="9" fill="{c}"/><circle cx="{x}" cy="{y}" r="3.5" fill="#fff6a0"/>' for x, y, c in ((120, 800, "#ff9cb0"), (200, 840, "#fff"), (420, 820, "#ffd36b"), (1480, 810, "#ff9cb0"), (1380, 850, "#fff"), (700, 860, "#ff9cb0")))
    b += oldman(1180, 700, .5, "smile", lh=(-60, -110), rh=(70, -120)) + oldwoman(880, 700, .55, "smile", lh=(-60, -70), rh=(70, -130))
    b += snowgirl(640, 850, 1.2, "smile", lh=(-60, -60), rh=(80, -60), hold=f'<path d="M62 -76 q36 -34 66 0 l-12 40 h-42 z" fill="#c07a3a"/><circle cx="84" cy="-92" r="9" fill="#ff9cb0"/><circle cx="106" cy="-96" r="9" fill="#ffd36b"/>')
    return svg(b, "#cdeefc", "#e8f6e0")


def p12():  # Zhuchka walks away from the gate, sad; the Snow-Maiden and the old woman are sorry
    r = R(12); b = ground(650) + cottage(1000, 700, 430, 270) + pine(1520, 720, 300)
    b += "".join(f'<rect x="{x}" y="560" width="26" height="170" rx="10" fill="#b57a4a"/>' for x in range(560, 960, 90)) + '<rect x="540" y="600" width="420" height="20" rx="8" fill="#b57a4a"/>'
    b += quad(300, 840, 1.3, "dog", -1) + snowgirl(760, 860, 1.05, "sulk", lh=(-60, -60), rh=(-90, -150)) + oldwoman(1210, 760, .8, "sulk", lh=(-60, -70), rh=(-60, -120))
    return svg(b + flakes(r, 40, op=.7), "#bfe3ff", "#fff6e6")


def cover(ru=False):
    r = R(99)
    b = sparkles(r, 70, 0, 3000, 40, 1500) + f'<path d="M0 2100 Q600 1980 1200 2080 T3000 2040 V3000 H0 Z" fill="#f4f9ff"/><path d="M0 2400 Q900 2300 1700 2420 T3000 2360 V3000 H0 Z" fill="#dcebfa"/>'
    b += f'<g transform="translate(1500 2760) scale(3.6)"><g transform="translate(-60 0)">{snowgirl(0, 0, 1.0)}</g><g transform="translate(160 0)">{quad(0, 10, .8, "dog", -1)}</g></g>'
    b += "".join(pine(x, 2300 + r.randint(0, 100), r.randint(500, 700)) for x in (240, 520, 2540, 2780))
    b += flakes(r, 160, 3000, 3000, .9, 11)
    T = ("ВЛАДИМИР ДАЛЬ", "Девочка Снегурочка") if ru else ("VLADIMIR DAL", "The Girl Snow-Maiden")
    fs = 250 if ru else 250
    if ru:
        b += (f'<text x="1500" y="430" text-anchor="middle" font-family="Georgia, serif" font-size="100" letter-spacing="30" fill="#2c4a88">{T[0]}</text>'
              f'<text x="1500" y="760" text-anchor="middle" font-family="Georgia, serif" font-weight="bold" font-size="{fs}" fill="#2c4a88">{T[1]}</text>')
    else:
        b += (f'<text x="1500" y="430" text-anchor="middle" font-family="Georgia, serif" font-size="100" letter-spacing="30" fill="#2c4a88">{T[0]}</text>'
              f'<text x="1500" y="700" text-anchor="middle" font-family="Georgia, serif" font-weight="bold" font-size="{fs}" fill="#2c4a88">The Girl</text>'
              f'<text x="1500" y="960" text-anchor="middle" font-family="Georgia, serif" font-weight="bold" font-size="{fs}" fill="#2c4a88">Snow-Maiden</text>')
    b += f'<rect x="1200" y="{1060 if not ru else 880}" width="600" height="10" rx="5" fill="#e0a020"/>'
    return svg(b, "#9fd4ff", "#f8f4ec", 3000, 3000)


FILES = {"1_fireside": p1, "2_village": p2, "3_pot": p3, "4_girl": p4, "5_fox_door": p5, "6_berries": p6, "7_tree": p7, "8_bear": p8, "8b_wolf": p8b, "8c_fox": p8c, "9_zhuchka": p9, "10_home": p10,
         "11_growing": p11, "12_zhuchka_goes": p12, "cover": cover, "cover_ru": lambda: cover(True)}
if __name__ == "__main__":
    for n, fn in FILES.items():
        open(f"{OUT}/{n}.svg", "w", encoding="utf-8").write(fn()); print("wrote", n)
