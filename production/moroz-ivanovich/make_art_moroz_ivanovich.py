#!/usr/bin/env python3
"""Illustrations and cover for "Moroz Ivanovich" as SVG, in a soft, bright, rounded picture-book style for children:
pale winter blues, warm window gold, berry red, spring green; friendly round faces, no sharp or frightening shapes."""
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


# ---------------------------------------------------------------------------------------------------- the pictures
def a1():   # Rukodelnitsa busy in the yard: the stove smoke, the bucket, the rooster, a warm cottage
    r = R(1); b = ground(660) + cottage(980, 700, 430, 270) + pine(1520, 700, 320) + pine(900, 690, 250)
    b += f'<path d="M1180 400 q-20 -60 20 -100 q30 -40 -10 -90" stroke="#fff" stroke-width="26" fill="none" opacity=".75" stroke-linecap="round"/>'
    b += rooster(300, 770, 1.0) + well(620, 760, .7) + kid(480, 830, 1.15, RED, lh=(-60, -60), rh=(70, -160), hold=f'<rect x="76" y="-222" width="12" height="90" rx="5" fill="{BROWN}"/><path d="M76 -222 h10 l12 40 h-34 z" fill="#e8c05a"/>')
    return svg(b + flakes(r, 40, op=.7))


def a2():   # Lenivitsa at the window counting flies, the nurse knitting
    r = R(2); b = kitchen_wall() + f'<rect x="900" y="150" width="440" height="400" rx="26" fill="#bfe6ff" stroke="#9a6a46" stroke-width="16"/><path d="M1120 150 V550 M900 350 H1340" stroke="#9a6a46" stroke-width="12"/>'
    b += '<rect x="900" y="540" width="440" height="30" rx="10" fill="#b57a4a"/>' + "".join(f'<circle cx="{x}" cy="{y}" r="9" fill="{INK}"/><ellipse cx="{x-8}" cy="{y-9}" rx="10" ry="5" fill="#fff" opacity=".7"/>' for x, y in ((980, 260), (1050, 430), (1220, 220), (1260, 460), (1000, 330)))
    b += f'<rect x="980" y="540" width="280" height="40" rx="12" fill="#b57a4a"/>' + kid(1120, 840, 1.15, "#8e7ad8", lh=(-60, -80), rh=(60, -120), mood="sulk", apron=False)
    b += f'<ellipse cx="380" cy="800" rx="150" ry="150" fill="#c05a4a"/>' + kid(330, 840, 1.0, "#5a6a8a", hair="#cfcfd8", scarf="#6a4a7a", mood="smile") + f'<circle cx="260" cy="790" r="34" fill="#f1c8d8"/>'
    b += f'<circle cx="1000" cy="150" r="140" fill="{GOLD}" opacity=".15"/>'
    return svg(b, "#ffe8c8", "#ffe8c8")


def a3():   # at the well: the bucket has fallen; the girl looks down; the nurse strict at the door
    r = R(3); b = ground(660) + cottage(1000, 700, 430, 270) + well(560, 790, 1.15, bucket=False)
    b += f'<path d="M532 380 q-30 40 -50 110" stroke="#7a5638" stroke-width="6" fill="none"/>' + kid(780, 840, 1.15, RED, lh=(-50, -100), rh=(50, -60), mood="open")
    b += kid(1210, 700, .85, "#5a6a8a", hair="#cfcfd8", scarf="#6a4a7a", mood="sulk", lh=(-30, -60), rh=(70, -150)) + pine(180, 700, 330) + pine(1500, 700, 260)
    return svg(b + flakes(r, 60, op=.6))


def a4():   # down the well: the stove with the pie, the golden apple tree in a warm secret garden
    r = R(4); b = f'<rect width="1600" height="900" fill="#fff0c8"/><rect y="640" width="1600" height="260" fill="#9ed48a"/><path d="M0 640 Q400 600 800 640 T1600 630" stroke="#7fbe6e" stroke-width="12" fill="none"/>'
    b += stove(330, 760, 1.15) + pie(330, 640, 1.05) + apple_tree(1100, 780, 1.3) + kid(720, 840, 1.1, RED, lh=(-60, -90), rh=(60, -60), mood="smile")
    b += sparkles(r, 20, 0, 1600, 50, 600, "#ffe27a")
    return svg(b, "#fff0c8", "#fff0c8")


def a5():   # Moroz Ivanovich on his ice bench with Rukodelnitsa; ice castle behind
    r = R(5); b = ground(660) + f'<rect x="900" y="260" width="520" height="420" rx="30" fill="#cfeaff" stroke="#fff" stroke-width="10"/><path d="M880 270 Q1160 80 1440 270 Z" fill="#eaf8ff" stroke="#fff" stroke-width="10"/><rect x="1100" y="420" width="120" height="260" rx="50" fill="#9fd0f4"/>'
    b += "".join(f'<circle cx="{x}" cy="{y}" r="22" fill="#fff" opacity=".9"/>' for x, y in ((980, 380), (1340, 380)))
    b += frost(470, 835, 1.0) + icebench(470, 835, 1.5) + kid(720, 830, 1.0, RED, lh=(-40, -70), rh=(50, -80), mood="smile") + pine(180, 700, 330) + pine(1500, 740, 300)
    b += f'<circle cx="660" cy="470" r="28" fill="#fff"/>' + sparkles(r, 30, 0, 1600, 80, 700)
    return svg(b + flakes(r, 70, op=.85), "#9fd4ff", "#f0f8ff")


def a6():   # in the ice house: Rukodelnitsa plumps the snowy feather bed, Frost looks on
    r = R(6); b = icewall() + f'<rect x="740" y="400" width="30" height="300" rx="12" fill="#c8e6ff"/><rect x="1450" y="500" width="30" height="200" rx="12" fill="#c8e6ff"/><rect x="760" y="520" width="700" height="140" rx="30" fill="#e6f3ff"/><ellipse cx="1110" cy="500" rx="360" ry="90" fill="#fff"/><ellipse cx="1000" cy="470" rx="190" ry="54" fill="#f1f8ff"/><ellipse cx="1300" cy="520" rx="120" ry="40" fill="#fff"/>'
    b += kid(960, 760, 1.25, RED, lh=(-40, -50), rh=(40, -60), hold='<path d="M-30 -70 Q-10 -30 0 -60" stroke="#fff" stroke-width="8" fill="none"/>') + frost(330, 790, 1.0)
    return svg(b, "#bfe9ff", "#eaf8ff")


def a7():   # green grass under the snowy bed, the farmer's field, the mill
    r = R(7); b = f'<rect y="540" width="1600" height="360" fill="#7a5a3a"/><path d="M0 540 Q400 500 800 540 T1600 520 V620 H0 Z" fill="#fff"/><path d="M0 560 Q400 520 800 560 T1600 540 V560 H0 Z" fill="#dcebfa"/>'
    b += "".join(f'<path d="M{x} 600 Q{x+6} {560-r.randint(0,40)} {x+14} 600 M{x+10} 600 Q{x+22} {550-r.randint(0,50)} {x+30} 600 M{x-8} 600 Q{x-16} {570-r.randint(0,30)} {x-24} 600" stroke="#4fb04f" stroke-width="12" fill="none" stroke-linecap="round"/>' for x in range(80, 1560, 70))
    b += f'<rect y="620" width="1600" height="280" fill="#a8744a"/>' + "".join(f'<path d="M{x} 620 q8 -60 20 -80" stroke="#6cbf72" stroke-width="10" fill="none" stroke-linecap="round"/>' for x in range(60, 1560, 90))
    b += frost(1180, 560, .9, "smile", lh=(-100, -140), rh=(60, -80)) + kid(420, 820, 1.05, RED, lh=(-60, -60), rh=(50, -90), mood="open")
    b += f'<ellipse cx="960" cy="520" rx="240" ry="70" fill="#fff"/>' + sparkles(r, 20, 0, 1600, 60, 500)
    return svg(b, "#a8d8ff", "#fff0dc")


def a8():   # Moroz Ivanovich knocks on a lit window at dusk; a cosy family inside
    r = R(8); b = f'<rect width="1600" height="900" fill="#5a7ab8"/><rect width="1600" height="400" fill="#2c4a88" opacity=".6"/>' + sparkles(r, 22, 0, 1600, 20, 330, "#fff6c8") + ground(660, "#eef6ff", "#d0e2f6")
    b += cottage(780, 740, 600, 420, True, "#fff", "#c47a4a") + f'<rect x="900" y="400" width="140" height="150" fill="{GOLD}"/><circle cx="970" cy="500" r="34" fill="#ffe6b0"/>' + face(970, 495, 30)
    b += f'<circle cx="1080" cy="500" r="20" fill="#ffe6b0"/>' + f'<rect x="885" y="385" width="170" height="14" fill="#fff"/>'
    b += frost(560, 800, 1.15, "smile", lh=(-80, -120), rh=(70, -240)) + pine(160, 720, 340) + pine(1520, 760, 300)
    b += f'<circle cx="900" cy="470" r="200" fill="{GOLD}" opacity=".12"/>' + flakes(r, 80, op=.9)
    return svg(b, "#5a7ab8", "#c8d8f0")


def a9():   # the table: Rukodelnitsa and Moroz Ivanovich have dinner with ice cream
    r = R(9); b = icewall() + f'<rect x="300" y="560" width="1000" height="40" rx="12" fill="#fff"/><rect x="360" y="600" width="40" height="200" rx="10" fill="#e6f3ff"/><rect x="1200" y="600" width="40" height="200" rx="10" fill="#e6f3ff"/>'
    for cx, col in ((520, "#ffc8d8"), (800, "#fff3b0"), (1080, "#c8f0c8")):
        b += f'<ellipse cx="{cx}" cy="560" rx="70" ry="14" fill="#cfe6f8"/><circle cx="{cx}" cy="520" r="38" fill="{col}"/><circle cx="{cx-14}" cy="494" r="22" fill="{col}"/><circle cx="{cx+16}" cy="488" r="8" fill="{RED}"/>'
    b += kid(300, 860, 1.4, RED, lh=(-50, -80), rh=(60, -70)) + frost(1360, 860, 1.15, "smile", lh=(-60, -90), rh=(-90, -130))
    return svg(b, "#bfe9ff", "#eaf8ff")


def a10():  # home again: the rooster on the fence crows, the nurse amazed, Rukodelnitsa with the bucket of coins
    r = R(10); b = ground(660) + cottage(1000, 700, 430, 270) + '<rect x="120" y="560" width="620" height="22" rx="8" fill="#b57a4a"/>' + "".join(f'<rect x="{x}" y="520" width="26" height="170" rx="10" fill="#b57a4a"/>' for x in range(140, 740, 100))
    b += rooster(320, 560, 1.05) + f'<path d="M420 360 Q470 330 500 370 M440 330 Q500 290 540 340" stroke="{GOLD}" stroke-width="10" fill="none" stroke-linecap="round"/>'
    b += kid(780, 850, 1.15, RED, lh=(-60, -70), rh=(60, -80), hold=f'<circle cx="-4" cy="-170" r="0"/>') + bucket(890, 860, 1.1, True) + f'<path d="M732 -50" />'
    b += f'<g transform="translate(700 600)"><circle cx="0" cy="0" r="16" fill="#fff" stroke="{GOLD}" stroke-width="4"/></g>' + kid(1220, 710, .85, "#5a6a8a", hair="#cfcfd8", scarf="#6a4a7a", mood="open", lh=(-60, -120), rh=(60, -120))
    return svg(b + sparkles(r, 20, 600, 1000, 560, 800, "#ffe27a") + flakes(r, 40, op=.6))


def a11():  # Lenivitsa walks past the pie and the apples with her nose in the air
    r = R(11); b = f'<rect width="1600" height="900" fill="#fff0c8"/><rect y="660" width="1600" height="240" fill="#9ed48a"/>'
    b += stove(240, 780, 1.0) + pie(240, 670, .95, "open") + apple_tree(1330, 790, 1.2) + kid(790, 860, 1.2, "#8e7ad8", lh=(-60, -60), rh=(60, -60), mood="sulk", apron=False)
    return svg(b, "#fff0c8", "#fff0c8")


def a12():  # Lenivitsa before Moroz Ivanovich on the ice bench
    r = R(12); b = ground(660) + frost(540, 835, 1.0, "smile") + icebench(540, 835, 1.5) + kid(1000, 830, 1.15, "#8e7ad8", lh=(-60, -70), rh=(50, -60), mood="smile", apron=False)
    b += pine(180, 700, 330) + pine(1450, 740, 320) + pine(1300, 700, 240) + sparkles(r, 25, 0, 1600, 80, 700)
    return svg(b + flakes(r, 70, op=.85), "#9fd4ff", "#f0f8ff")


def a13():  # the unshaken bed: Frost sleeps, Lenivitsa tip-toes away leaving a flat bed
    r = R(13); b = icewall() + f'<rect x="180" y="420" width="30" height="280" rx="12" fill="#c8e6ff"/><rect x="940" y="520" width="30" height="180" rx="12" fill="#c8e6ff"/><rect x="200" y="540" width="760" height="130" rx="30" fill="#e6f3ff"/><ellipse cx="580" cy="540" rx="370" ry="46" fill="#f1f8ff"/>' + f'<ellipse cx="500" cy="500" rx="250" ry="40" fill="#fff"/>'
    b += f'<g transform="translate(440 478)"><circle r="46" fill="{SKIN}"/><path d="M-60 -10 Q-70 70 -20 70 Q0 46 20 70 Q70 70 60 -10 Q40 30 0 30 Q-40 30 -60 -10 Z" fill="#fff"/><path d="M-56 -22 Q0 -80 56 -22 L56 -40 Q0 -90 -56 -40 Z" fill="#fff"/>{face(0, -4, 46, "sleep")}</g>'
    b += kid(1180, 810, 1.15, "#8e7ad8", lh=(-40, -100), rh=(60, -60), mood="smile", apron=False) + "".join(f'<text x="{x}" y="{y}" font-family="Georgia, serif" font-size="{s}" fill="#4a7ab8" opacity=".8">z</text>' for x, y, s in ((640, 400, 60), (700, 340, 80), (780, 270, 100)))
    return svg(b, "#bfe9ff", "#eaf8ff")


def a14():  # the kitchen: everything thrown in one pot
    r = R(14); b = kitchen_wall() + stove(1260, 780, .95) + pot(520, 760, 1.4)
    b += f'<rect x="120" y="560" width="300" height="24" rx="8" fill="#b57a4a"/><circle cx="200" cy="530" r="30" fill="#6cbf72"/><ellipse cx="330" cy="534" rx="60" ry="26" fill="#f08a7a"/><path d="M260 520 q60 -50 130 0" stroke="#7aa8d8" stroke-width="12" fill="none"/>'
    b += kid(900, 850, 1.25, "#8e7ad8", lh=(-70, -110), rh=(50, -140), mood="sulk", apron=False) + f'<path d="M800 400 q-30 -50 0 -100 q30 -40 -10 -80" stroke="#fff" stroke-width="18" fill="none" opacity=".7"/>'
    return svg(b, "#ffe8c8", "#ffe8c8")


def a15():  # the pile of clothes, a needle, a pricked finger; Frost asleep in the armchair
    r = R(15); b = icewall() + '<rect y="640" width="1600" height="260" fill="#eaf8ff"/>'
    b += "".join(f'<ellipse cx="{x}" cy="{y}" rx="{w}" ry="{h}" fill="{c}"/>' for x, y, w, h, c in ((560, 700, 220, 70, "#e0564a"), (700, 660, 160, 60, "#ffd36b"), (480, 650, 130, 50, "#6cbf72"), (800, 720, 140, 40, "#8e7ad8")))
    b += f'<path d="M900 560 L1000 640" stroke="#cfd8e8" stroke-width="6"/><circle cx="1000" cy="640" r="5" fill="{RED}"/>' + kid(1060, 830, 1.15, "#8e7ad8", lh=(-90, -120), rh=(-70, -150), mood="open", apron=False)
    b += f'<g transform="translate(1380 620)"><rect x="-120" y="-40" width="240" height="120" rx="40" fill="#b57a4a"/><rect x="-120" y="-180" width="60" height="240" rx="30" fill="#a56a3a"/></g>' + frost(1360, 640, .55, "smile", lh=(-60, -90), rh=(60, -90))
    b += f'<text x="860" y="520" font-family="Georgia, serif" font-size="70" fill="{RED}">Ow!</text>'
    return svg(b, "#bfe9ff", "#eaf8ff")


def a16():  # Moroz Ivanovich hands Lenivitsa a big silver bar and a big diamond
    r = R(16); b = icewall() + frost(430, 800, 1.15, "smile", lh=(-80, -120), rh=(190, -150), hold=f'<path d="M200 -175 h110 l16 52 h-140 z" fill="#d8dcea" stroke="#aab0c8" stroke-width="6" transform="translate(-20 -20)"/>')
    b += kid(1000, 840, 1.15, "#8e7ad8", lh=(-60, -130), rh=(60, -140), mood="open", apron=False) + f'<path d="M1180 360 l40 -50 l40 50 l-40 80 z" fill="#c8f0ff" stroke="#fff" stroke-width="6"/>' + sparkles(r, 24, 700, 1500, 160, 520, "#fff")
    return svg(b, "#bfe9ff", "#eaf8ff")


def a17():  # at home the silver melts into a puddle; the rooster crows
    r = R(17); b = kitchen_wall() + stove(250, 780, .9, True) + kid(900, 850, 1.2, "#8e7ad8", lh=(-60, -110), rh=(60, -120), mood="open", apron=False)
    b += f'<ellipse cx="900" cy="860" rx="260" ry="34" fill="#cfd8e8" opacity=".95"/><ellipse cx="900" cy="856" rx="160" ry="16" fill="#fff" opacity=".7"/>' + f'<path d="M1160 700 l16 40 l16 -40 z" fill="#c8f0ff"/>'
    b += f'<rect x="1220" y="300" width="360" height="300" rx="24" fill="#bfe6ff" stroke="#9a6a46" stroke-width="14"/>' + rooster(1400, 590, .9, -1) + kid(520, 850, 1.0, RED, lh=(-60, -70), rh=(50, -70), mood="smile")
    return svg(b, "#ffe8c8", "#ffe8c8")


def a18():  # Grandfather Irenei by the fire telling the tale to children; a window with snow
    r = R(18); b = f'<rect width="1600" height="900" fill="#7a5a8a"/><rect y="680" width="1600" height="220" fill="#8a5a3a"/><rect x="1080" y="140" width="340" height="360" rx="30" fill="#2c4a88" stroke="#c8a070" stroke-width="16"/>' + sparkles(r, 12, 1100, 1400, 160, 460, "#fff6c8")
    b += stove(300, 760, 1.0, True) + f'<circle cx="300" cy="600" r="260" fill="{GOLD}" opacity=".15"/>'
    b += f'<g transform="translate(820 780)"><rect x="-130" y="-160" width="260" height="170" rx="50" fill="#b57a4a"/><ellipse cx="0" cy="-170" rx="70" ry="82" fill="#fff"/><circle cx="0" cy="-200" r="44" fill="{SKIN}"/><path d="M-50 -170 Q0 -90 50 -170 Q40 -130 0 -128 Q-40 -130 -50 -170 Z" fill="#fff"/><path d="M-46 -214 Q0 -270 46 -214 Q0 -240 -46 -214 Z" fill="#fff"/><circle cx="-16" cy="-206" r="5" fill="{INK}"/><circle cx="16" cy="-206" r="5" fill="{INK}"/><path d="M-12 -178 Q0 -168 12 -178" stroke="{INK}" stroke-width="5" fill="none"/></g>'
    b += kid(520, 840, .85, RED, lh=(-50, -50), rh=(50, -50)) + kid(1180, 850, .8, "#6cbf72", hair="#2a2a3a", lh=(-50, -50), rh=(50, -50)) + kid(1330, 860, .7, "#ffd36b", hair="#c88a4a", lh=(-50, -50), rh=(50, -50))
    return svg(b, "#7a5a8a", "#7a5a8a")


def cover(ru=False):
    r = R(99); b = '<rect width="3000" height="3000" fill="url(#sky)"/>' + sparkles(r, 70, 0, 3000, 40, 1500)
    b = ground(1900, "#f4f9ff", "#dcebfa", 3000).replace("M0 1900", "M0 2000") + ""
    b = sparkles(r, 70, 0, 3000, 40, 1500) + f'<path d="M0 2100 Q600 1980 1200 2080 T3000 2040 V3000 H0 Z" fill="#f4f9ff"/><path d="M0 2400 Q900 2300 1700 2420 T3000 2360 V3000 H0 Z" fill="#dcebfa"/>'
    b += f'<g transform="translate(1500 2760) scale(3.6)"><g transform="translate(-130 0)">{frost(0, 0, 1.0)}</g><g transform="translate(110 0)">{kid(0, 10, 1.0, RED)}</g></g>'
    b += "".join(pine(x, 2300 + r.randint(0, 100), r.randint(500, 700)).replace("<g", "<g") for x in (240, 520, 2540, 2780))
    b += flakes(r, 160, 3000, 3000, .9, 11)
    T = ("ВЛАДИМИР ОДОЕВСКИЙ", "Мороз Иванович") if ru else ("VLADIMIR ODOEVSKY", "Moroz Ivanovich")
    fs = 280 if ru else 300
    b += (f'<text x="1500" y="430" text-anchor="middle" font-family="Georgia, serif" font-size="100" letter-spacing="30" fill="#2c4a88">{T[0]}</text>'
          f'<text x="1500" y="800" text-anchor="middle" font-family="Georgia, serif" font-weight="bold" font-size="{fs}" fill="#2c4a88">{T[1]}</text>'
          f'<rect x="1200" y="920" width="600" height="10" rx="5" fill="#e0a020"/>')
    return svg(b, "#9fd4ff", "#f8f4ec", 3000, 3000)


FILES = {"1_house": a1, "2_lazy": a2, "3_well": a3, "4_magic": a4, "5_frost": a5, "6_palace": a6, "7_sprouts": a7, "8_window": a8, "9_dinner": a9, "10_rooster": a10,
         "11_refuses": a11, "12_lazy_frost": a12, "13_bed": a13, "14_kitchen": a14, "15_needle": a15, "16_ingot": a16, "17_melting": a17, "18_grandpa": a18,
         "cover": cover, "cover_ru": lambda: cover(True)}
if __name__ == "__main__":
    for n, fn in FILES.items():
        open(f"{OUT}/{n}.svg", "w", encoding="utf-8").write(fn()); print("wrote", n)
