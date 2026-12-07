#!/usr/bin/env python3
"""A Common Story, group 4: flat SVG illustrations."""
import random, math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "poor-folk"))
import make_art as _pf
from make_art2 import candle, glow
svg, sky, stars = _pf.svg, _pf.sky, _pf.stars
PAPER, GOLD, RED, LEAF, MUST = _pf.PAPER, _pf.GOLD, _pf.RED, _pf.LEAF, _pf.MUST
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "art"); os.makedirs(OUT, exist_ok=True)
SK = "#d9b690"


def R(s): return random.Random(s)


def arm(x1, y1, x2, y2, col, w=15, hand=SK):
    return (f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
            f'<circle cx="{x2}" cy="{y2}" r="{w*.55:.1f}" fill="{hand}"/>')


def head(cx, cy, r, skin, hair, whisk=None, bald=False, cap=None):
    s = f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{skin}"/>'
    if not bald:
        s += f'<path d="M{cx-r} {cy} Q{cx-r} {cy-r*1.35} {cx} {cy-r*1.25} Q{cx+r} {cy-r*1.35} {cx+r} {cy} Q{cx} {cy-r*.55} {cx-r} {cy} Z" fill="{hair}"/>'
    else:
        s += f'<path d="M{cx-r} {cy-2} Q{cx-r*1.1} {cy-r*.4} {cx-r*.8} {cy-r*.6} L{cx-r*.9} {cy-2} Z M{cx+r} {cy-2} Q{cx+r*1.1} {cy-r*.4} {cx+r*.8} {cy-r*.6} L{cx+r*.9} {cy-2} Z" fill="{hair}"/>'
    if whisk:
        s += f'<ellipse cx="{cx-r*.9}" cy="{cy+r*.35}" rx="{r*.3}" ry="{r*.6}" fill="{whisk}"/><ellipse cx="{cx+r*.9}" cy="{cy+r*.35}" rx="{r*.3}" ry="{r*.6}" fill="{whisk}"/>'
    return s


def man(x, yb, s=1.0, coat="#2a2a34", hair="#2a2018", skin=SK, whisk=None, hat=None, bald=False, arms=None, flip=1, rot=0, wide=1.0, pants=None, extra="", hy=0):
    pants = pants or "#1c1c22"
    w = wide
    g = f'<g transform="translate({x} {yb}) rotate({rot}) scale({s*flip} {s})">'
    g += f'<rect x="{-26*w}" y="-72" width="{22*w}" height="72" fill="{pants}"/><rect x="{4*w}" y="-72" width="{22*w}" height="72" fill="{pants}"/>'
    g += f'<rect x="{-30*w}" y="-8" width="{28*w}" height="8" rx="3" fill="#0e0d10"/><rect x="{2*w}" y="-8" width="{28*w}" height="8" rx="3" fill="#0e0d10"/>'
    g += f'<path d="M{-30*w} -180 Q0 -194 {30*w} -180 L{36*w} -112 L{42*w} -62 L{-42*w} -62 L{-36*w} -112 Z" fill="{coat}"/>'
    if w > 1.1: g += f'<ellipse cx="0" cy="-110" rx="{36*w}" ry="48" fill="{coat}"/>'
    g += f'<rect x="-9" y="-196" width="18" height="18" fill="{skin}"/>'
    g += f'<path d="M-9 -180 L0 -150 L9 -180 Z" fill="{PAPER}" opacity=".9"/>'
    g += (arms if arms is not None else arm(-30 * w, -174, -40 * w, -98, coat) + arm(30 * w, -174, 40 * w, -98, coat))
    g += head(0, -212 + hy, 17, skin, hair, whisk, bald)
    if hat == "top": g += f'<rect x="-19" y="{-252+hy}" width="38" height="36" fill="#14131a"/><rect x="-27" y="{-218+hy}" width="54" height="6" rx="3" fill="#14131a"/>'
    if hat == "cap": g += f'<path d="M-19 {-218+hy} Q0 {-244+hy} 19 {-218+hy} Z" fill="#2c2824"/><rect x="-21" y="{-220+hy}" width="42" height="6" fill="#201c18"/>'
    return g + extra + '</g>'


def lady(x, yb, s=1.0, dress="#6a4a5a", hair="#2a1c18", skin=SK, flip=1, arms=None, kerch=None, extra="", rot=0, skirt=1.0):
    k = skirt
    g = f'<g transform="translate({x} {yb}) rotate({rot}) scale({s*flip} {s})">'
    g += f'<path d="M-16 -122 Q{-70*k} -70 {-92*k} 0 L{92*k} 0 Q{70*k} -70 16 -122 Z" fill="{dress}"/>'
    g += f'<path d="M-24 -178 Q0 -190 24 -178 L16 -116 L-16 -116 Z" fill="{dress}"/>'
    g += f'<rect x="-7" y="-196" width="14" height="18" fill="{skin}"/>'
    g += (arms if arms is not None else arm(-24, -172, -34, -112, dress, 13) + arm(24, -172, 34, -112, dress, 13))
    g += f'<circle cx="0" cy="-208" r="15" fill="{skin}"/><path d="M-15 -208 Q-15 -228 0 -228 Q15 -228 15 -208 Q8 -216 0 -216 Q-8 -216 -15 -208 Z" fill="{hair}"/><circle cx="-13" cy="-198" r="7" fill="{hair}"/><circle cx="13" cy="-198" r="7" fill="{hair}"/>'
    if kerch: g += f'<path d="M-17 -206 Q0 -236 17 -206 L14 -192 Q0 -218 -14 -192 Z" fill="{kerch}"/>'
    return g + extra + '</g>'


def sit(x, yb, s=1.0, coat="#2a2a34", hair="#2a2018", skin=SK, whisk=None, bald=False, flip=1, cross=False, wide=1.0, arms=None, pants="#1c1c22", extra="", rot=0, hat=None):
    w = wide
    g = f'<g transform="translate({x} {yb}) rotate({rot}) scale({s*flip} {s})">'
    g += f'<rect x="{-20*w}" y="-62" width="{80*w+0}" height="22" rx="8" fill="{pants}"/>'
    if cross:
        g += f'<rect x="{30*w}" y="-86" width="{74*w}" height="20" rx="8" fill="{pants}" transform="rotate(-8 {30*w} -76)"/><rect x="{86*w}" y="-100" width="20" height="60" rx="6" fill="{pants}" transform="rotate(20 96 -70)"/><rect x="{40*w}" y="-45" width="20" height="45" fill="{pants}"/><rect x="{30*w}" y="-8" width="32" height="8" rx="3" fill="#0e0d10"/>'
    else:
        g += f'<rect x="{44*w}" y="-50" width="20" height="50" fill="{pants}"/><rect x="{38*w}" y="-8" width="32" height="8" rx="3" fill="#0e0d10"/>'
    g += f'<path d="M{-30*w} -170 Q0 -184 {30*w} -170 L{36*w} -90 L{40*w} -52 L{-34*w} -52 L{-34*w} -110 Z" fill="{coat}"/>'
    if w > 1.1: g += f'<ellipse cx="0" cy="-100" rx="{38*w}" ry="50" fill="{coat}"/>'
    g += f'<rect x="-9" y="-186" width="18" height="18" fill="{skin}"/>'
    g += (arms if arms is not None else arm(-26 * w, -164, 20, -96, coat) + arm(26 * w, -164, 50, -92, coat))
    g += head(0, -202, 17, skin, hair, whisk, bald)
    if hat == "top": g += '<rect x="-19" y="-242" width="38" height="36" fill="#14131a"/><rect x="-27" y="-208" width="54" height="6" rx="3" fill="#14131a"/>'
    return g + extra + '</g>'


def tree_bare(r, x, y, ln, ang, d, col, w):
    if d == 0 or ln < 8: return ""
    x2 = x + ln * math.sin(ang); y2 = y - ln * math.cos(ang)
    s = f'<line x1="{x:.0f}" y1="{y:.0f}" x2="{x2:.0f}" y2="{y2:.0f}" stroke="{col}" stroke-width="{w:.1f}" stroke-linecap="round"/>'
    for da in (-.45, .1, .5):
        if r.random() < .85: s += tree_bare(r, x2, y2, ln * r.uniform(.62, .78), ang + da + r.uniform(-.15, .15), d - 1, col, max(1.2, w * .68))
    return s


def tree_round(x, y, rw, rh, cols, r, trunk="#3a2c22", th=0):
    s = f'<rect x="{x-rw*.09}" y="{y-th}" width="{rw*.18}" height="{th+rh*.3}" fill="{trunk}"/>' if th else ""
    for i, c in enumerate(cols):
        for _ in range(7):
            s += f'<ellipse cx="{x+r.uniform(-rw*.55,rw*.55):.0f}" cy="{y-th*0+ -rh*.55+r.uniform(-rh*.35,rh*.3)-i*0:.0f}" rx="{r.uniform(rw*.25,rw*.45):.0f}" ry="{r.uniform(rh*.18,rh*.32):.0f}" fill="{c}"/>'
    return s


def floorboards(y0, col, line, n=14):
    s = f'<rect y="{y0}" width="1600" height="{900-y0}" fill="{col}"/>'
    for i in range(1, n):
        t = i / n
        s += f'<line x1="{800+(i-n/2)*40}" y1="{y0}" x2="{800+(i-n/2)*180}" y2="900" stroke="{line}" stroke-width="2" opacity=".5"/>'
    return s


def shade(op=.35, col="#000"):
    return (f'<linearGradient id="vg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{col}" stop-opacity="0"/><stop offset=".85" stop-color="{col}" stop-opacity="0"/><stop offset="1" stop-color="{col}" stop-opacity="{op}"/></linearGradient>',
            '<rect width="1600" height="900" fill="url(#vg)"/>')


def curtain(x, y, w, h, col, dark):
    return (f'<path d="M{x} {y} L{x+w} {y} Q{x+w*.7} {y+h*.5} {x+w} {y+h} L{x} {y+h} Q{x+w*.3} {y+h*.5} {x} {y} Z" fill="{col}"/>'
            + "".join(f'<path d="M{x+w*i/5} {y} Q{x+w*i/5+8} {y+h*.5} {x+w*i/5} {y+h}" stroke="{dark}" stroke-width="5" fill="none" opacity=".6"/>' for i in range(1, 5)))


def window(x, y, w, h, light, frame="#3a2a22", bars=True):
    s = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{light}"/><rect x="{x}" y="{y}" width="{w}" height="{h}" fill="none" stroke="{frame}" stroke-width="10"/>'
    if bars: s += f'<line x1="{x+w/2}" y1="{y}" x2="{x+w/2}" y2="{y+h}" stroke="{frame}" stroke-width="7"/><line x1="{x}" y1="{y+h*.4}" x2="{x+w}" y2="{y+h*.4}" stroke="{frame}" stroke-width="7"/><line x1="{x}" y1="{y+h*.72}" x2="{x+w}" y2="{y+h*.72}" stroke="{frame}" stroke-width="5"/>'
    return s


# 1 -- garden arbour at dusk
def garden_arbour_dusk():
    r = R(11); d, b = sky("#2c3550", "#c98a62")
    d += '<linearGradient id="gr" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3a4630"/><stop offset="1" stop-color="#1e2a22"/></linearGradient>'
    b += stars(r, 25, 1600, 200).replace(PAPER, "#f1e6cc")
    b += '<ellipse cx="900" cy="470" rx="800" ry="70" fill="#e8a870" opacity=".35"/>'
    b += "".join(f'<ellipse cx="{x}" cy="{y}" rx="{rw}" ry="{rh}" fill="#1c2a26"/>' for x, y, rw, rh in ((100, 400, 220, 160), (360, 430, 200, 120), (1380, 390, 240, 170), (1560, 430, 160, 130), (640, 450, 160, 90), (1150, 440, 200, 90)))
    b += '<rect y="520" width="1600" height="380" fill="url(#gr)"/><path d="M760 900 Q900 760 1000 690 L1110 690 Q1060 780 1160 900 Z" fill="#6a5a48" opacity=".8"/>'
    # shadows of trees across the lawn
    b += '<polygon points="0,800 300,720 560,740 140,900 0,900" fill="#0e1612" opacity=".5"/><polygon points="1300,900 1450,740 1600,730 1600,900" fill="#0e1612" opacity=".5"/>'
    # arbour
    b += '<rect x="780" y="680" width="500" height="26" fill="#4a3a30"/><rect x="800" y="330" width="460" height="352" fill="#14110f"/>'
    b += "".join(f'<line x1="{x}" y1="330" x2="{x}" y2="680" stroke="#3a2c24" stroke-width="3"/>' for x in range(820, 1260, 28)) + "".join(f'<line x1="800" y1="{y}" x2="1260" y2="{y}" stroke="#3a2c24" stroke-width="3"/>' for y in range(350, 680, 30))
    b += '<rect x="780" y="300" width="500" height="34" fill="#2c211c"/><polygon points="740,306 1030,170 1320,306" fill="#3a2a24"/><polygon points="740,306 1030,170 1320,306 1290,306 1030,200 770,306" fill="#4a362c"/><rect x="1020" y="150" width="20" height="30" fill="#2c211c"/>'
    b += '<rect x="780" y="330" width="26" height="360" fill="#3a2a24"/><rect x="1254" y="330" width="26" height="360" fill="#3a2a24"/><rect x="1100" y="330" width="14" height="360" fill="#2c211c"/>'
    b += '<rect x="810" y="620" width="270" height="22" fill="#4a382c"/><rect x="820" y="640" width="14" height="42" fill="#33261e"/><rect x="1050" y="640" width="14" height="42" fill="#33261e"/>'
    b += sit(930, 646, 1.25, "#e4dccb", "#d8d4cc", "#c9a98a", whisk="#d8d4cc", pants="#4a4038", arms=arm(-26, -164, 24, -100, "#e4dccb") + arm(26, -164, 44, -100, "#e4dccb"))
    b += '<rect x="1140" y="530" width="40" height="10" fill="#14110f" opacity="0"/>'
    b += man(1190, 700, 1.15, "#2e3a58", "#2a1c18", flip=-1, arms=arm(-30, -174, -52, -112, "#2e3a58") + arm(30, -174, 44, -100, "#2e3a58"), extra='<rect x="-60" y="-120" width="22" height="9" rx="3" fill="#14131a"/>')
    for x in (860, 1180):
        b += f'<line x1="{x}" y1="334" x2="{x}" y2="380" stroke="#14110f" stroke-width="3"/><rect x="{x-14}" y="380" width="28" height="40" rx="5" fill="#7a7260"/><rect x="{x-18}" y="374" width="36" height="8" fill="#14110f"/>'
    b += '<path d="M60 900 L110 300 L150 300 L210 900 Z" fill="#14201a"/>' + tree_round(120, 330, 330, 260, ["#16241d", "#1c2c22"], r) + '<path d="M1480 900 L1500 380 L1530 380 L1560 900 Z" fill="#14201a"/>' + tree_round(1500, 400, 280, 240, ["#16241d", "#1c2c22"], r)
    a, b2 = shade(.4); d += a
    return svg(b + b2, d)


# 2 -- autumn riverbank
def autumn_riverbank():
    r = R(12); d, b = sky("#8e969e", "#c0c2bc")
    b += '<rect y="360" width="1600" height="220" fill="#6b7684"/>' + "".join(f'<rect x="{r.randint(0,1500)}" y="{r.randint(390,570)}" width="{r.randint(60,200)}" height="4" fill="#9aa4ae" opacity=".6"/>' for _ in range(30))
    b += '<path d="M0 372 Q300 340 700 366 T1600 356 L1600 395 L0 395 Z" fill="#6a5c40"/><path d="M0 395 L1600 395" stroke="#4a4234" stroke-width="3"/>'
    for x in range(40, 1600, 90): b += tree_bare(r, x, 372, r.randint(30, 60), r.uniform(-.2, .2), 3, "#3a3228", 3)
    d += '<linearGradient id="bank" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8a7448"/><stop offset="1" stop-color="#5e5030"/></linearGradient>'
    b += '<path d="M0 560 Q500 530 1000 556 T1600 548 L1600 900 L0 900 Z" fill="url(#bank)"/>'
    b += "".join(f'<ellipse cx="{r.randint(0,1600)}" cy="{r.randint(580,880)}" rx="{r.randint(8,16)}" ry="{r.randint(4,7)}" fill="{r.choice(["#d8a838","#c98a2c","#e0b848","#a8662c"])}" transform="rotate({r.randint(-40,40)})"/>' for _ in range(150))
    b += tree_bare(r, 180, 640, 300, .05, 6, "#2e2820", 22) + tree_bare(r, 1490, 640, 270, -.08, 6, "#2e2820", 20) + tree_bare(r, 980, 560, 150, .1, 5, "#3a3228", 10)
    # leaves falling
    b += "".join(f'<ellipse cx="{r.randint(0,1600)}" cy="{r.randint(100,600)}" rx="9" ry="4" fill="#d8a838" transform="rotate({r.randint(-60,60)})"/>' for _ in range(24))
    # boat
    b += '<path d="M1100 700 Q1260 760 1480 690 L1450 740 Q1280 800 1130 750 Z" fill="#4a3426"/><path d="M1100 700 Q1260 730 1480 690 L1470 702 Q1270 745 1105 712 Z" fill="#2c2018"/><line x1="1200" y1="710" x2="1380" y2="640" stroke="#6a5038" stroke-width="8" stroke-linecap="round"/>'
    # bench
    b += '<rect x="380" y="670" width="300" height="16" fill="#4a3426"/><rect x="380" y="590" width="300" height="12" fill="#4a3426"/><rect x="380" y="620" width="300" height="10" fill="#4a3426"/><rect x="396" y="686" width="12" height="70" fill="#33261e"/><rect x="650" y="686" width="12" height="70" fill="#33261e"/><rect x="396" y="590" width="12" height="96" fill="#33261e"/><rect x="650" y="590" width="12" height="96" fill="#33261e"/>'
    b += lady(520, 700, .95, "#5a4a48", "#3a2a22", kerch="#b8503a", skirt=.5, arms=arm(-22, -170, -12, -110, "#6a4a40", 13) + arm(22, -170, 24, -110, "#6a4a40", 13)).replace('M-24 -178 Q0 -190 24 -178 L16 -116 L-16 -116 Z" fill="#5a4a48"', 'M-24 -178 Q0 -190 24 -178 L18 -110 L-18 -110 Z" fill="#6a4a40"')
    b += man(790, 800, 1.2, "#3a3430", "#4a4038", whisk="#4a4038", hat="cap", wide=1.15, arms=arm(-34, -174, 150, -170, "#3a3430") + arm(34, -174, 44, -100, "#3a3430"), flip=1, rot=0).replace('scale(1.2 1.2)', 'scale(-1.2 1.2)')
    a, b2 = shade(.3); d += a
    return svg(b + b2, d)


# 3 -- concert hall
def concert_hall():
    r = R(13); d, b = sky("#2a1a16", "#4a3022")
    b += '<rect width="1600" height="900" fill="#3a2620"/>' + "".join(f'<rect x="{x}" y="0" width="12" height="640" fill="#6a4a30" opacity=".5"/>' for x in range(620, 1500, 60))
    b += curtain(660, 100, 220, 520, "#6a2a2a", "#3a1414") + curtain(1180, 100, 240, 520, "#6a2a2a", "#3a1414")
    b += '<rect x="640" y="90" width="800" height="30" fill="#c9a050"/><path d="M880 100 Q1030 220 1180 100" fill="#7a3030"/>'
    b += glow(1000, 200, 500, .16)
    # chandelier
    b += '<line x1="1000" y1="0" x2="1000" y2="120" stroke="#c9a050" stroke-width="5"/><ellipse cx="1000" cy="140" rx="200" ry="24" fill="none" stroke="#c9a050" stroke-width="8"/><ellipse cx="1000" cy="190" rx="120" ry="16" fill="none" stroke="#c9a050" stroke-width="7"/><path d="M820 150 Q1000 330 1180 150" stroke="#c9a050" stroke-width="4" fill="none"/>'
    b += "".join(f'<path d="M{x} 130 q-7 -16 0 -30 q7 14 0 30 Z" fill="#fff0b0"/><rect x="{x-3}" y="130" width="6" height="14" fill="#f1e6cc"/>' for x in range(820, 1190, 36))
    b += "".join(f'<path d="M{x} 182 q-6 -14 0 -26 q6 12 0 26 Z" fill="#fff0b0"/>' for x in range(900, 1110, 40))
    b += '<path d="M1000 190 l-14 60 h28 z" fill="#e8d8a0" opacity=".8"/>'
    # platform
    b += '<polygon points="560,610 1560,610 1600,690 520,690" fill="#6a4a30"/><rect x="520" y="690" width="1080" height="30" fill="#3a2418"/><rect y="720" width="1600" height="180" fill="#2a1a14"/>'
    b += man(1080, 640, 1.4, "#14121a", "#2a2018", flip=1, wide=.85, arms=arm(-30, -174, 30, -190, "#14121a", 13) + arm(30, -174, 120, -230, "#14121a", 13) + '<line x1="-50" y1="-274" x2="170" y2="-236" stroke="#d8c8a0" stroke-width="3"/><line x1="40" y1="-270" x2="150" y2="-150" stroke="#d8c8a0" stroke-width="3" opacity="0"/>') + '<path d="M-6 -195 q-24 6 -18 24 q8 10 22 2 z" transform="translate(1080 640) scale(1.4)" fill="#8a4a24"/>'
    # audience rows
    for row, (y, sc, col) in enumerate(((708, .55, "#1a110e"), (750, .62, "#150d0b"), (800, .7, "#100a08"))):
        for x in range(560 + (row % 2) * 30, 1620, 62):
            hx = x + r.randint(-6, 6)
            b += f'<g fill="{col}"><circle cx="{hx}" cy="{y}" r="{16*sc/.6*.6:.0f}"/><path d="M{hx-34*sc/.6*.6:.0f} {y+60} Q{hx} {y+8} {hx+34*sc/.6*.6:.0f} {y+60} Z"/></g>'
    # pillar, young man, lady
    b += '<rect x="330" y="0" width="110" height="900" fill="#b8a07a"/><rect x="330" y="0" width="30" height="900" fill="#cdb88e"/><rect x="316" y="0" width="138" height="40" fill="#8a7050"/><rect x="316" y="780" width="138" height="40" fill="#8a7050"/>'
    b += f'<rect x="0" y="0" width="330" height="900" fill="#2a1a14"/><rect x="450" y="0" width="120" height="900" fill="#2c1c16" opacity=".6"/>'
    b += man(520, 830, 1.1, "#2a2e44", "#2a1c18", skin="#e4cdb4", rot=0, hy=14, arms=arm(-30, -174, -20, -110, "#2a2e44") + arm(30, -174, 8, -214, "#2a2e44")).replace('<circle cx="0" cy="-198"', '<circle cx="0" cy="-198"')
    b += lady(660, 830, 1.0, "#6a3a4a", "#2a1c18", skirt=.9, flip=-1)
    a, b2 = shade(.4); d += a
    return svg(b + b2, d)


# 4 -- farewell in the uncle's hall
def farewell_hall():
    r = R(14); d, b = sky("#b8b0a0", "#a89e8c")
    b += '<rect width="1600" height="900" fill="#b4a995"/><rect y="520" width="1600" height="30" fill="#8a7a64"/><rect y="550" width="1600" height="110" fill="#8e7e68"/>'
    b += floorboards(660, "#6a4c38", "#3a281c", 16)
    b += '<polygon points="170,660 470,660 640,900 -40,900" fill="#c8ccc8" opacity=".25"/>'
    b += curtain(120, 60, 70, 470, "#6a5a58", "#3a2c2a") + curtain(400, 60, 70, 470, "#6a5a58", "#3a2c2a") + window(190, 90, 210, 400, "#d0d6d8", "#5a4a3c")
    b += '<rect x="170" y="490" width="250" height="26" fill="#5a4a3c"/>'
    # portrait + console + clock
    b += '<rect x="1000" y="150" width="150" height="190" fill="#5a4630"/><rect x="1014" y="164" width="122" height="162" fill="#7a6a54"/><ellipse cx="1075" cy="230" rx="30" ry="40" fill="#4a3a30"/><path d="M1020 326 Q1075 250 1130 326 Z" fill="#3a2c28"/>'
    b += '<rect x="1020" y="540" width="260" height="22" fill="#4a3022"/><rect x="1030" y="562" width="14" height="100" fill="#3a2418"/><rect x="1256" y="562" width="14" height="100" fill="#3a2418"/><rect x="1100" y="470" width="60" height="70" fill="#8a6a3a"/><circle cx="1130" cy="500" r="18" fill="#e8dcc0"/>'
    # door + trunk
    b += '<rect x="1380" y="250" width="180" height="420" fill="#4a3022"/><rect x="1400" y="270" width="140" height="170" fill="#5a3c2c"/><rect x="1400" y="460" width="140" height="190" fill="#5a3c2c"/><circle cx="1396" cy="480" r="7" fill="#c9a050"/>'
    b += '<rect x="1250" y="690" width="190" height="120" rx="8" fill="#6a4630"/><rect x="1250" y="690" width="190" height="30" rx="8" fill="#563620"/><rect x="1290" y="690" width="14" height="120" fill="#2c1c14"/><rect x="1386" y="690" width="14" height="120" fill="#2c1c14"/><rect x="1330" y="740" width="32" height="24" rx="4" fill="#c9a050"/>'
    # figures
    b += lady(560, 800, 1.1, "#5a3a3c", "#3a2a22", skirt=1.1, arms=arm(-24, -172, 0, -200, "#5a3a3c", 13, "#e8e0d0") + arm(24, -172, 10, -212, "#5a3a3c", 13), extra='<rect x="-12" y="-224" width="26" height="22" rx="4" fill="#f1e6cc" transform="rotate(10)"/>')
    b += man(790, 800, 1.18, "#2c2c38", "#8a8a88", whisk="#8a8a88", arms=arm(-30, -174, -98, -150, "#2c2c38") + arm(30, -174, 70, -138, "#2c2c38"), flip=1, wide=1.1)
    b += man(930, 800, 1.1, "#4a4036", "#2a1c18", hat="cap", flip=-1, arms=arm(-30, -174, -66, -138, "#4a4036") + arm(30, -174, 40, -100, "#4a4036"), )
    a, b2 = shade(.3); d += a
    return svg(b + b2, d)


# 5 -- diligence at dawn
def diligence_road():
    r = R(15); d, b = sky("#9aa6b8", "#f4d89a")
    b += '<circle cx="1280" cy="520" r="200" fill="#fff0c0" opacity=".35"/><circle cx="1280" cy="540" r="90" fill="#fff4cc" opacity=".8"/>'
    b += '<path d="M900 330 Q1100 300 1500 360 Q1300 340 900 330Z" fill="#e8c0a0" opacity=".5"/><path d="M0 200 Q400 160 800 220 L800 240 Q400 190 0 240Z" fill="#b8c0cc" opacity=".6"/>'
    d += '<linearGradient id="fld" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#9a9a58"/><stop offset="1" stop-color="#4e5a38"/></linearGradient>'
    b += '<rect y="580" width="1600" height="320" fill="url(#fld)"/><path d="M600 580 Q1000 560 1600 590 L1600 640 L700 640 Z" fill="#b8aa68" opacity=".5"/>'
    b += "".join(f'<path d="M{x} 600 Q{x+300} {610+i*8} {x+800} {600+i*25}" stroke="#6a7040" stroke-width="3" fill="none" opacity=".6"/>' for i, x in enumerate((900, 1000, 800, 1100)))
    # city rooftops
    b += '<rect x="0" y="470" width="620" height="140" fill="#5a606c"/>' + "".join(f'<polygon points="{x},{470} {x+w/2},{470-h} {x+w},{470}" fill="#464c58"/><rect x="{x+w*.6}" y="{440-h}" width="10" height="40" fill="#464c58"/>' for x, w, h in ((10, 120, 50), (150, 100, 70), (270, 140, 40), (440, 110, 60))) + '<rect x="500" y="380" width="40" height="100" fill="#464c58"/><ellipse cx="520" cy="370" rx="32" ry="40" fill="#8a7a50"/><rect x="518" y="320" width="4" height="30" fill="#8a7a50"/>'
    b += "".join(f'<rect x="{x}" y="{y}" width="16" height="22" fill="#d8b868" opacity=".8"/>' for x, y in ((40, 520), (210, 530), (330, 510), (470, 530)))
    # road
    b += '<polygon points="-100,900 380,900 1500,610 1000,600" fill="#8a7a62"/><polygon points="380,900 1500,610 1560,614 700,900" fill="#6a5a46" opacity=".6"/>'
    # horses
    for hx, hy in ((1180, 700), (1300, 690)):
        b += f'<g fill="#1c1814"><ellipse cx="{hx}" cy="{hy-40}" rx="62" ry="30"/><path d="M{hx+40} {hy-60} l40 -40 l16 10 l-20 36 z"/><rect x="{hx-50}" y="{hy-30}" width="9" height="62"/><rect x="{hx-20}" y="{hy-30}" width="9" height="66"/><rect x="{hx+20}" y="{hy-30}" width="9" height="62"/><rect x="{hx+48}" y="{hy-30}" width="9" height="66"/><path d="M{hx-60} {hy-50} q-30 20 -26 50" stroke="#1c1814" stroke-width="8" fill="none"/></g>'
    b += '<line x1="1000" y1="650" x2="1180" y2="670" stroke="#1c1814" stroke-width="5"/>'
    # coach
    b += '<rect x="480" y="520" width="150" height="110" rx="10" fill="#2a2420"/><rect x="480" y="510" width="150" height="14" fill="#14110f"/>'
    b += '<rect x="560" y="470" width="400" height="260" rx="30" fill="#7a4a30"/><rect x="560" y="660" width="400" height="30" fill="#3a2418"/><rect x="540" y="450" width="440" height="40" rx="14" fill="#2a2018"/><rect x="560" y="545" width="150" height="110" rx="10" fill="#14110f"/><rect x="740" y="545" width="150" height="110" rx="10" fill="#2a3040"/><rect x="740" y="545" width="150" height="110" rx="10" fill="none" stroke="#c9a050" stroke-width="5"/>'
    b += '<rect x="960" y="560" width="140" height="70" fill="#5a3a28"/><rect x="940" y="520" width="150" height="26" rx="6" fill="#2a2018"/><path d="M1100 620 L1190 650" stroke="#2a2018" stroke-width="8"/>'
    b += sit(1010, 548, .8, "#3a3430", "#4a4038", whisk="#4a4038", arms=arm(-26, -164, 60, -120, "#3a3430") + arm(26, -164, 60, -110, "#3a3430"))
    # young man at window (half-body)
    b += f'<g transform="translate(815 660)"><path d="M-40 0 L-40 -40 Q0 -60 40 -40 L40 0 Z" fill="#3a4a64"/><rect x="-8" y="-58" width="16" height="20" fill="{SK}"/><circle cx="0" cy="-76" r="18" fill="{SK}"/><path d="M-18 -78 Q-18 -104 0 -100 Q20 -104 18 -78 Q8 -90 -18 -78 Z" fill="#2a1c18"/></g>'
    b += arm(780, 620, 660, 540, "#3a4a64", 15) + arm(850, 620, 990, 540, "#3a4a64", 15)
    # wheels
    for wx, wr in ((650, 80), (900, 84), (500, 50)):
        b += f'<circle cx="{wx}" cy="{720 if wr>60 else 650}" r="{wr}" fill="none" stroke="#1c1814" stroke-width="14"/>' + "".join(f'<line x1="{wx}" y1="{720 if wr>60 else 650}" x2="{wx+wr*math.cos(a):.0f}" y2="{(720 if wr>60 else 650)+wr*math.sin(a):.0f}" stroke="#1c1814" stroke-width="6"/>' for a in [i * math.pi / 4 for i in range(8)])
    b += '<path d="M400 790 q-60 4 -60 20 M560 800 q-60 10 -80 24" stroke="#6a5a46" stroke-width="10" opacity=".4" fill="none"/>'
    a, b2 = shade(.3); d += a
    return svg(b + b2, d)


# 6 -- bedroom morning
def grachi_bedroom():
    r = R(16); d, b = sky("#d8ccb0", "#cfc2a4")
    b += '<rect width="1600" height="900" fill="#d6caae"/>' + "".join(f'<rect x="{x}" y="0" width="3" height="640" fill="#c4b898"/>' for x in range(0, 1600, 70))
    b += '<rect y="640" width="1600" height="260" fill="#8a6a4a"/><rect y="630" width="1600" height="16" fill="#6a4c34"/>' + "".join(f'<line x1="0" y1="{y}" x2="1600" y2="{y}" stroke="#6a4c34" stroke-width="2" opacity=".5"/>' for y in (700, 770, 840))
    # window right with lace
    b += window(1180, 130, 280, 420, "#e4ecee", "#6a5a48") + '<polygon points="1180,550 1460,550 1560,900 1060,900" fill="#f4ecd0" opacity=".35"/>'
    b += f'<path d="M1176 130 L1464 130 L1464 440 Q1440 470 1420 440 Q1400 470 1380 440 Q1360 470 1340 440 Q1320 470 1300 440 Q1280 470 1260 440 Q1240 470 1220 440 Q1200 470 1176 440 Z" fill="#fff" opacity=".6"/>' + "".join(f'<circle cx="{x}" cy="{y}" r="6" fill="none" stroke="#d0c8b0" stroke-width="2"/>' for x in range(1200, 1450, 36) for y in (190, 260, 330, 400))
    b += '<rect x="1160" y="110" width="320" height="22" fill="#6a4a34"/>'
    # rug
    b += '<ellipse cx="640" cy="800" rx="480" ry="60" fill="#8a4a3c" opacity=".7"/><ellipse cx="640" cy="800" rx="400" ry="44" fill="none" stroke="#c9a050" stroke-width="4" opacity=".7"/>'
    # door open
    b += '<rect x="900" y="170" width="150" height="480" fill="#2a2018"/><polygon points="1050,170 1130,150 1130,670 1050,650" fill="#6a4a34"/>'
    b += '<rect x="880" y="150" width="190" height="24" fill="#6a4a34"/><rect x="880" y="150" width="20" height="500" fill="#6a4a34"/><rect x="1050" y="150" width="20" height="500" fill="#6a4a34"/>'
    # bed
    b += '<rect x="240" y="300" width="40" height="440" fill="#5a3c2c"/><rect x="240" y="300" width="520" height="30" fill="#5a3c2c" opacity="0"/><path d="M240 340 Q240 280 300 280 L320 280 L320 700 L240 700 Z" fill="#5a3c2c"/>'
    b += '<rect x="300" y="580" width="510" height="150" rx="14" fill="#f1e6cc"/><rect x="300" y="580" width="510" height="40" rx="14" fill="#e4d8bc"/><rect x="300" y="700" width="510" height="36" fill="#6a3a32"/><rect x="780" y="500" width="30" height="240" fill="#5a3c2c"/><rect x="770" y="490" width="50" height="14" rx="6" fill="#5a3c2c"/>'
    b += '<rect x="320" y="470" width="150" height="90" rx="30" fill="#fff" stroke="#d8ccb0" stroke-width="3"/>'
    b += "".join(f'<path d="M{x} {y} q{r.randint(-14,14)} -16 {r.randint(8,26)} {r.randint(-10,10)}" stroke="{c}" stroke-width="3" fill="none"/>' for x, y, c in [(340 + r.randint(0, 120), 490 + r.randint(0, 60), r.choice(["#5c7048", "#7a8a4a", "#8a7a3a"])) for _ in range(26)])
    b += "".join(f'<path d="M{x} {y} q10 -10 20 0" stroke="#5c7048" stroke-width="3" fill="none"/>' for x, y in ((520, 640), (600, 660), (700, 650), (560, 690)))
    # pale young man sitting up
    b += f'<g transform="translate(420 600)"><path d="M-50 0 L-46 -120 Q0 -150 50 -120 L56 0 Z" fill="#f1e6cc"/><circle cx="0" cy="-160" r="30" fill="#ecd8c4"/><path d="M-30 -164 Q-30 -204 0 -196 Q32 -204 30 -164 Q20 -184 0 -180 Q-20 -184 -30 -164 Z" fill="#4a3426"/><circle cx="-10" cy="-160" r="3" fill="#2a1c18"/><circle cx="12" cy="-160" r="3" fill="#2a1c18"/><ellipse cx="0" cy="-143" rx="6" ry="8" fill="#6a3a32"/>{arm(-40,-100,-70,-190,"#f1e6cc",18,"#ecd8c4")}{arm(40,-100,76,-176,"#f1e6cc",18,"#ecd8c4")}</g>'
    # old woman
    b += f'<g transform="translate(990 650)"><path d="M-60 0 Q-70 -110 -30 -160 L40 -150 Q60 -100 62 0 Z" fill="#3a3030"/><circle cx="-34" cy="-176" r="22" fill="#c9a98a"/><path d="M-60 -170 Q-50 -214 -20 -204 Q8 -190 4 -160 L-34 -150 Z" fill="#f4f0e4"/>{arm(40,-130,86,-100,"#3a3030",16,"#c9a98a")}<line x1="86" y1="-100" x2="110" y2="0" stroke="#4a3022" stroke-width="7"/><path d="M60 -10 q10 -50 30 -40 q-4 30 -2 50 z" fill="#4a3a38"/></g>'
    # nightstand
    b += '<rect x="880" y="590" width="0" height="0"/><rect x="1120" y="640" width="130" height="14" fill="#6a4a34"/><rect x="1130" y="654" width="10" height="90" fill="#4a3022"/><rect x="1230" y="654" width="10" height="90" fill="#4a3022"/><ellipse cx="1160" cy="618" rx="20" ry="24" fill="#8a9aa4"/><rect x="1200" y="596" width="14" height="44" fill="#f1e6cc"/><path d="M1207 590 q-5 -10 0 -16 q5 6 0 16 Z" fill="#f4d27a"/>'
    a, b2 = shade(.25); d += a
    return svg(b + b2, d)


# 7 -- lime garden in summer
def lime_garden_summer():
    r = R(17); d, b = sky("#9cc4de", "#f6e6b8")
    b += '<circle cx="1150" cy="150" r="110" fill="#fff4cc" opacity=".6"/><circle cx="1150" cy="150" r="50" fill="#fff8dc"/>'
    b += '<path d="M0 360 Q300 300 600 350 T1200 340 T1600 330 L1600 400 L0 400 Z" fill="#9ab08a"/><rect y="390" width="1600" height="140" fill="#7ab4c8"/>' + "".join(f'<rect x="{r.randint(0,1500)}" y="{r.randint(400,520)}" width="{r.randint(20,70)}" height="3" fill="#fffbe8" opacity=".8"/>' for _ in range(60))
    b += '<path d="M0 520 Q400 490 800 520 T1600 510 L1600 900 L0 900 Z" fill="#8aa05a"/><path d="M0 560 Q500 540 1000 570 T1600 560 L1600 900 L0 900 Z" fill="#7c9650"/>'
    # village on far bank
    for x, w in ((860, 70), (980, 90), (1120, 70), (1260, 80)):
        b += f'<rect x="{x}" y="355" width="{w}" height="36" fill="#a8825a"/><polygon points="{x-8},357 {x+w/2},330 {x+w+8},357" fill="#6a4a32"/>'
    b += '<rect x="1300" y="360" width="14" height="40" fill="#e8dcc0"/><ellipse cx="1307" cy="350" rx="16" ry="20" fill="#d8b050"/>'
    # cart and hens
    b += '<rect x="1000" y="556" width="130" height="34" fill="#6a4a30"/><circle cx="1030" cy="598" r="22" fill="none" stroke="#3a2418" stroke-width="7"/><circle cx="1100" cy="598" r="22" fill="none" stroke="#3a2418" stroke-width="7"/><line x1="1130" y1="570" x2="1190" y2="590" stroke="#3a2418" stroke-width="6"/><path d="M1000 556 q50 -40 110 0 Z" fill="#c9a050"/>'
    b += "".join(f'<g transform="translate({x} {y})"><ellipse cx="0" cy="0" rx="16" ry="11" fill="{c}"/><circle cx="14" cy="-12" r="6" fill="{c}"/><path d="M19 -14 l7 3 l-7 2 z" fill="#c9702a"/><path d="M-16 -2 l-10 -8 l2 12 z" fill="{c}"/><rect x="-4" y="8" width="2" height="10" fill="#6a4a30"/></g>' for x, y, c in ((900, 572, "#c9702a"), (840, 590, "#e8dcc0"), (950, 586, "#8a4a2a"), (790, 560, "#e8dcc0")))
    # limes
    b += '<rect x="130" y="260" width="64" height="460" fill="#3a2c22"/><rect x="1400" y="250" width="56" height="480" fill="#3a2c22"/>'
    b += tree_round(160, 330, 520, 440, ["#5c7048", "#6a8a48", "#7c9a56"], r) + tree_round(1430, 330, 440, 400, ["#5c7048", "#6a8a48", "#7c9a56"], r)
    # terrace + balustrade
    b += '<rect y="690" width="1600" height="210" fill="#b89868"/>' + "".join(f'<line x1="0" y1="{y}" x2="1600" y2="{y}" stroke="#8a6a44" stroke-width="2"/>' for y in (730, 780, 840))
    b += '<rect y="610" width="1600" height="16" fill="#e8dcc0"/><rect y="680" width="1600" height="14" fill="#e8dcc0"/>' + "".join(f'<rect x="{x}" y="626" width="14" height="54" rx="6" fill="#e8dcc0"/>' for x in range(0, 1600, 54))
    b += '<rect x="360" y="530" width="30" height="170" fill="#e8dcc0"/><rect x="1180" y="530" width="30" height="170" fill="#e8dcc0"/><rect x="340" y="510" width="1000" height="26" fill="#d8c8a0" opacity="0"/>'
    # people: chairs
    b += '<rect x="580" y="640" width="140" height="14" fill="#6a4a30"/><rect x="590" y="654" width="10" height="80" fill="#4a3022"/><rect x="700" y="654" width="10" height="80" fill="#4a3022"/><rect x="580" y="560" width="14" height="90" fill="#6a4a30"/>'
    b += sit(650, 700, 1.0, "#9a4a3a", "#7a5a3a", skin="#ecc8a8", wide=1.55, pants="#9a4a3a", flip=1, arms=arm(-34, -164, 20, -96, "#9a4a3a", 17) + arm(34, -164, 70, -94, "#9a4a3a", 17), extra='<path d="M-40 -100 Q0 -88 44 -100" stroke="#e8dcc0" stroke-width="8" fill="none"/>')
    b += '<rect x="900" y="660" width="120" height="12" fill="#6a4a30"/><rect x="908" y="672" width="10" height="64" fill="#4a3022"/><rect x="1000" y="672" width="10" height="64" fill="#4a3022"/><rect x="1010" y="570" width="12" height="96" fill="#6a4a30"/>'
    b += f'<g transform="translate(980 730) scale(1 1)"><path d="M-30 -170 Q0 -184 30 -170 L22 -90 L-24 -90 Z" fill="#5a5a7a"/><path d="M-26 -90 Q-90 -40 -96 0 L70 0 Q60 -50 30 -90 Z" fill="#5a5a7a"/><rect x="-7" y="-186" width="14" height="18" fill="#d9b690"/><circle cx="0" cy="-200" r="15" fill="#d9b690"/><path d="M-17 -204 Q0 -232 17 -204 Q0 -214 -17 -204 Z" fill="#f4f0e4"/><path d="M-15 -206 Q0 -222 15 -206" stroke="#f4f0e4" stroke-width="6" fill="none"/>{arm(-22,-160,-70,-110,"#5a5a7a",13)}{arm(22,-160,-70,-100,"#5a5a7a",13)}</g>'
    b += '<rect x="780" y="690" width="90" height="60" fill="#c9a050" opacity="0"/><rect x="800" y="650" width="46" height="8" fill="#6a4a30"/><rect x="820" y="658" width="6" height="60" fill="#6a4a30"/><ellipse cx="823" cy="640" rx="22" ry="16" fill="#b8903a"/>'
    b += '<rect width="1600" height="900" fill="#f4c860" opacity=".12"/>'
    a, b2 = shade(.18); d += a
    return svg(b + b2, d)


def desk(x, y, w, col="#3a2418", top="#2a1810"):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="20" fill="{top}"/><rect x="{x+16}" y="{y+20}" width="{w-32}" height="140" fill="{col}"/>'
            f'<rect x="{x+26}" y="{y+30}" width="{(w-52)/2-6}" height="46" fill="#4a3022"/><rect x="{x+26+(w-52)/2+6}" y="{y+30}" width="{(w-52)/2-6}" height="46" fill="#4a3022"/><rect x="{x+26}" y="{y+86}" width="{w-52}" height="60" fill="#4a3022"/>'
            f'<circle cx="{x+w*.25}" cy="{y+53}" r="5" fill="#c9a050"/><circle cx="{x+w*.75}" cy="{y+53}" r="5" fill="#c9a050"/>')


def bookcase(x, y, w, h, r):
    s = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#2c1c14"/>'
    for yy in range(int(y) + 10, int(y + h) - 20, 80):
        xx = x + 10
        while xx < x + w - 24:
            bw = r.randint(14, 26); bh = r.randint(48, 66)
            s += f'<rect x="{xx}" y="{yy+70-bh}" width="{bw}" height="{bh}" fill="{r.choice(["#6a3a32","#3a4a44","#8a6a3a","#4a3a54","#7a5a3a"])}"/>'; xx += bw + 2
        s += f'<rect x="{x}" y="{yy+70}" width="{w}" height="8" fill="#4a3022"/>'
    return s


# 8 -- uncle's study with the doctor
def uncle_study_doctor():
    r = R(18); d, b = sky("#4a4a44", "#3a3a36")
    b += '<rect width="1600" height="900" fill="#4a5048"/><rect y="560" width="1600" height="30" fill="#3a2c22"/><rect y="590" width="1600" height="310" fill="#38261c"/>'
    b += '<ellipse cx="800" cy="800" rx="650" ry="70" fill="#5a2e30" opacity=".7"/><ellipse cx="800" cy="800" rx="560" ry="50" fill="none" stroke="#a88a50" stroke-width="3" opacity=".6"/>'
    b += window(150, 110, 300, 450, "#b8c2c6", "#2a1c14") + curtain(80, 90, 110, 500, "#6a2a30", "#3a1418") + curtain(410, 90, 110, 500, "#6a2a30", "#3a1418") + '<rect x="60" y="80" width="480" height="24" fill="#8a6a3a"/>'
    b += '<polygon points="150,590 450,590 560,900 40,900" fill="#b8c2c6" opacity=".15"/>'
    b += bookcase(1180, 140, 340, 430, r) + '<rect x="700" y="150" width="190" height="230" fill="#8a6a3a"/><rect x="714" y="164" width="162" height="202" fill="#6a7a74"/><ellipse cx="795" cy="250" rx="34" ry="44" fill="#4a3a34"/><path d="M730 366 Q795 290 860 366 Z" fill="#2a2a30"/>'
    b += desk(640, 560, 480) + '<rect x="680" y="540" width="130" height="22" fill="#e8dcc0"/><rect x="830" y="534" width="90" height="26" fill="#dccfb0" transform="rotate(-4 870 548)"/><rect x="960" y="520" width="60" height="42" fill="#2a1810"/><line x1="990" y1="520" x2="1010" y2="470" stroke="#e8dcc0" stroke-width="4"/>'
    b += f'<rect x="1040" y="500" width="10" height="60" fill="#c9a050"/><path d="M1020 504 L1070 504 L1060 462 L1030 462 Z" fill="#4a7a54"/><circle cx="1045" cy="500" r="70" fill="{GOLD}" opacity=".08"/>'
    b += man(540, 810, 1.22, "#5a5a60", "#a8a8a4", whisk="#b0b0aa", rot=-5, wide=1.0, arms=arm(-30, -174, -86, -248, "#5a5a60") + arm(30, -174, 56, -112, "#5a5a60"))
    b += '<rect x="1230" y="660" width="230" height="40" rx="14" fill="#6a2a2e"/><rect x="1380" y="560" width="90" height="140" rx="18" fill="#6a2a2e"/><rect x="1230" y="700" width="40" height="90" fill="#3a1418"/><rect x="1420" y="700" width="40" height="90" fill="#3a1418"/><rect x="1220" y="620" width="30" height="80" rx="10" fill="#7a3236"/>'
    b += sit(1330, 740, .95, "#2a2a30", "#6a5a4a", wide=1.65, pants="#2a2a30", cross=True, flip=-1, arms=arm(-30, -164, 14, -100, "#2a2a30", 18) + arm(30, -164, 40, -96, "#2a2a30", 18), extra='<circle cx="0" cy="-168" r="6" fill="#c9a050"/><rect x="-1.5" y="-176" width="3" height="16" fill="#c9a050"/><rect x="-6" y="-170" width="12" height="3" fill="#c9a050"/>')
    a, b2 = shade(.3); d += a
    return svg(b + b2, d)


def fireplace(x, y, w, h, hearth_fire=False):
    s = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#dcd4c6"/><rect x="{x-40}" y="{y-34}" width="{w+80}" height="34" fill="#ece6da"/><rect x="{x-40}" y="{y}" width="{w+80}" height="10" fill="#b8b0a2"/>'
    s += f'<rect x="{x+w*.2}" y="{y+h*.25}" width="{w*.6}" height="{h*.75}" fill="#1a1210"/><path d="M{x+w*.2} {y+h*.25} Q{x+w*.5} {y+h*.05} {x+w*.8} {y+h*.25}" fill="#b8b0a2"/>'
    s += f'<rect x="{x+w*.2}" y="{y+h*.9}" width="{w*.6}" height="{h*.1}" fill="#2a2420"/>'
    s += "".join(f'<rect x="{x+w*i/8}" y="{y+8}" width="6" height="{h-8}" fill="#b8b0a2" opacity=".5"/>' for i in (1, 7))
    return s


# 9 -- boudoir with cold fireplace
def boudoir_fireplace():
    r = R(19); d, b = sky("#6a5058", "#4a3640")
    b += '<rect width="1600" height="900" fill="#7a5c60"/>' + "".join(f'<rect x="{x}" y="0" width="4" height="660" fill="#6a4e52"/>' for x in range(0, 1600, 80))
    b += '<rect y="660" width="1600" height="240" fill="#3a2a2e"/><rect y="650" width="1600" height="16" fill="#8a7468"/>'
    b += '<ellipse cx="800" cy="800" rx="700" ry="70" fill="#4a2a3a" opacity=".7"/>'
    # mirror above fireplace
    b += '<rect x="960" y="100" width="220" height="270" fill="#a88a50"/><rect x="974" y="114" width="192" height="242" fill="#5a6a70"/><polygon points="974,330 1166,170 1166,220 974,346" fill="#8a9aa0" opacity=".3"/>'
    b += fireplace(930, 470, 280, 190)
    b += '<rect x="1000" y="376" width="80" height="60" fill="#8a6a3a"/><circle cx="1040" cy="402" r="22" fill="#e8dcc0"/><line x1="1040" y1="402" x2="1040" y2="388" stroke="#2a1c14" stroke-width="3"/><line x1="1040" y1="402" x2="1050" y2="406" stroke="#2a1c14" stroke-width="3"/><rect x="1130" y="408" width="28" height="28" fill="#e8dcc0" transform="rotate(10 1144 422)"/><rect x="960" y="406" width="10" height="30" fill="#e8dcc0"/>'
    # sofa
    b += '<rect x="170" y="520" width="520" height="150" rx="30" fill="#5a3a4a"/><rect x="170" y="440" width="520" height="110" rx="40" fill="#6a4458"/><rect x="150" y="500" width="70" height="170" rx="26" fill="#6a4458"/><rect x="640" y="500" width="70" height="170" rx="26" fill="#6a4458"/><rect x="190" y="670" width="14" height="40" fill="#2a1c20"/><rect x="660" y="670" width="14" height="40" fill="#2a1c20"/>'
    b += lady(470, 650, 1.0, "#cfc4cc", "#2a1c18", skin="#ecd8c8", rot=6, skirt=.7, arms=arm(-24, -172, 0, -120, "#cfc4cc", 13) + arm(24, -172, 30, -116, "#cfc4cc", 13)).replace('rotate(6)', 'rotate(6)')
    b += '<rect x="720" y="660" width="90" height="12" fill="#6a4a34"/><rect x="760" y="672" width="10" height="70" fill="#4a3022"/>'
    # gentleman leaning on mantel
    b += man(830, 730, 1.12, "#2a2a38", "#6a5a4a", whisk="#6a5a4a", rot=-2, arms=arm(-30, -174, -6, -130, "#2a2a38") + arm(30, -174, 70, -250, "#2a2a38"), hy=8)
    b += '<rect x="0" y="0" width="1600" height="900" fill="#1a0e18" opacity=".12"/>'
    b += "".join(f'<polygon points="{x},0 {x+120},0 {x+60},900 {x-60},900" fill="#000" opacity="0.04"/>' for x in (100, 700, 1400))
    a, b2 = shade(.4); d += a
    return svg(b + b2, d)


# 10 -- Alexander arrives
def alexander_arrives():
    r = R(20); d, b = sky("#f8e8b8", "#f0dcaa")
    b += '<rect width="1600" height="900" fill="#f2e4be"/>' + "".join(f'<rect x="{x}" y="0" width="4" height="640" fill="#e4d4a8"/>' for x in range(0, 1600, 80))
    b += '<rect y="640" width="1600" height="260" fill="#b89868"/><rect y="630" width="1600" height="16" fill="#8a6a44"/>' + "".join(f'<line x1="0" y1="{y}" x2="1600" y2="{y}" stroke="#8a6a44" stroke-width="2" opacity=".5"/>' for y in (700, 770, 840))
    b += window(130, 90, 300, 460, "#fffbe0", "#8a6a44") + curtain(70, 80, 80, 480, "#e8c8a0", "#c4986a") + curtain(410, 80, 80, 480, "#e8c8a0", "#c4986a")
    b += '<polygon points="130,550 430,550 760,900 -120,900" fill="#fff4b0" opacity=".45"/><polygon points="130,90 300,90 700,820 400,820" fill="#fff8c8" opacity=".25"/>'
    b += '<circle cx="280" cy="300" r="260" fill="#fff4b0" opacity=".25"/>'
    # open door left-back with threshold; mirror
    b += '<rect x="1180" y="140" width="200" height="260" fill="#a88a50"/><rect x="1194" y="154" width="172" height="232" fill="#cfdadb"/><polygon points="1194,360 1366,200 1366,260 1194,386" fill="#fff" opacity=".4"/>'
    b += '<rect x="1130" y="400" width="300" height="20" fill="#8a6a44"/><rect x="1140" y="420" width="12" height="230" fill="#6a4a34"/><rect x="1410" y="420" width="12" height="230" fill="#6a4a34"/><ellipse cx="1280" cy="380" rx="26" ry="22" fill="none"/><rect x="1260" y="344" width="40" height="56" rx="14" fill="#6a9ac0" opacity=".9"/><path d="M1270 344 q10 -50 20 0 Z" fill="#5c7048"/>'
    # lady
    b += lady(1000, 800, 1.2, "#e4d4c0", "#3a2a22", skin="#f0d8c0", skirt=1.15, arms=arm(-24, -172, -80, -150, "#e4d4c0", 13, "#f0d8c0") + arm(24, -172, 36, -112, "#e4d4c0", 13), extra='<path d="M-18 -170 Q0 -140 18 -170" stroke="#c9a050" stroke-width="3" fill="none"/>')
    # Alexander, stout balding, bending
    b += man(780, 810, 1.15, "#4a6a84", "#8a6a4a", skin="#f0c8a8", bald=True, wide=1.55, rot=14, pants="#2a2a34", arms=arm(-40, -170, -110, -250, "#4a6a84", 18, "#f0c8a8") + arm(40, -170, 96, -156, "#4a6a84", 18, "#f0c8a8"), extra='<circle cx="0" cy="-184" r="8" fill="#c4432e"/><circle cx="0" cy="-184" r="4" fill="#f4d27a"/><ellipse cx="0" cy="-86" rx="58" ry="52" fill="#e8dcc0" opacity=".0"/>')
    # uncle
    b += man(1330, 810, 1.2, "#4a4a56", "#a8a8a4", whisk="#b0b0aa", flip=-1, arms=arm(-30, -174, -34, -100, "#4a4a56") + arm(30, -174, 44, -112, "#4a4a56"), extra='<path d="M-14 -230 q8 -8 18 -2" stroke="#8a8a88" stroke-width="3" fill="none"/>')
    b += '<rect x="560" y="690" width="0" height="0"/><rect x="500" y="610" width="70" height="12" fill="#6a4a34"/><rect x="530" y="622" width="10" height="90" fill="#4a3022"/><rect x="510" y="570" width="50" height="40" fill="#e8c0a0"/><path d="M520 570 q10 -60 20 0" stroke="#5c7048" stroke-width="6" fill="none"/><circle cx="518" cy="540" r="10" fill="#c4432e"/><circle cx="548" cy="534" r="10" fill="#e4a838"/>'
    a, b2 = shade(.12, "#6a4a20"); d += a
    return svg(b + b2, d)


# 11 -- study embrace
def study_embrace():
    r = R(21); d, b = sky("#6a4a2c", "#4a3020")
    b += '<rect width="1600" height="900" fill="#6a5034"/><rect y="590" width="1600" height="310" fill="#3a2418"/><rect y="580" width="1600" height="16" fill="#8a6a3a"/>'
    b += '<ellipse cx="640" cy="790" rx="540" ry="64" fill="#6a2e2e" opacity=".75"/><ellipse cx="640" cy="790" rx="450" ry="48" fill="none" stroke="#c9a050" stroke-width="3" opacity=".6"/>'
    b += glow(300, 330, 700, .07) + window(190, 110, 240, 420, "#f8dc8a", "#2a1c14") + curtain(110, 90, 100, 480, "#7a3030", "#4a1818") + curtain(410, 90, 100, 480, "#7a3030", "#4a1818")
    b += '<polygon points="190,530 430,530 640,900 -60,900" fill="#f8dc8a" opacity=".2"/>'
    b += bookcase(1080, 120, 440, 380, r)
    b += '<rect x="640" y="130" width="170" height="220" fill="#8a6a3a"/><rect x="654" y="144" width="142" height="192" fill="#7a6a54"/><ellipse cx="725" cy="220" rx="30" ry="40" fill="#4a3a30"/><path d="M664 336 Q725 262 786 336 Z" fill="#2a2a30"/>'
    b += desk(1020, 560, 520) + '<rect x="1060" y="512" width="170" height="50" fill="#f1e6cc"/><rect x="1138" y="512" width="4" height="50" fill="#b9a98a"/>' + "".join(f'<rect x="{x}" y="{y}" width="{w}" height="2" fill="#6a5a44"/>' for x, y, w in ((1072, 524, 56), (1072, 534, 48), (1072, 544, 52), (1152, 524, 60), (1152, 534, 44), (1152, 544, 54)))
    b += '<rect x="1270" y="520" width="28" height="42" fill="#2a1c14"/><line x1="1284" y1="520" x2="1330" y2="440" stroke="#f1e6cc" stroke-width="4"/>'
    b += '<circle cx="1360" cy="548" r="12" fill="#f4d27a"/><circle cx="1384" cy="552" r="12" fill="#f4d27a"/><circle cx="1372" cy="538" r="12" fill="#eab94e"/><rect x="1410" y="534" width="90" height="26" fill="#a8c098" transform="rotate(-4 1455 547)"/><rect x="1420" y="540" width="70" height="3" fill="#7a9a6a" transform="rotate(-4 1455 547)"/>'
    b += '<path d="M1356 540 l6 -14 l6 14 z M1394 546 l6 -14 l6 14 z M1470 528 l8 -16 l8 16 z" fill="#fff8d0" opacity=".9"/>'
    b += glow(1330, 520, 260, .08)
    # embrace
    b += man(740, 810, 1.3, "#585860", "#a8a8a4", whisk="#b0b0aa", rot=-3, arms=arm(-30, -176, 14, -140, "#585860", 17) + arm(30, -176, 66, -150, "#585860", 17), hy=4)
    b += man(840, 810, 1.0, "#a0805a", "#6a4a2a", skin="#ecc8a8", wide=1.45, flip=-1, rot=4, pants="#3a3a44", arms=arm(-34, -170, -76, -184, "#a0805a", 17) + arm(34, -170, 12, -188, "#a0805a", 17), extra='<circle cx="0" cy="-184" r="6" fill="#c4432e"/>')
    a, b2 = shade(.3); d += a
    return svg(b + b2, d)


FILES = {"garden_arbour_dusk": garden_arbour_dusk, "autumn_riverbank": autumn_riverbank, "concert_hall": concert_hall, "farewell_hall": farewell_hall,
         "diligence_road": diligence_road, "grachi_bedroom": grachi_bedroom, "lime_garden_summer": lime_garden_summer, "uncle_study_doctor": uncle_study_doctor,
         "boudoir_fireplace": boudoir_fireplace, "alexander_arrives": alexander_arrives, "study_embrace": study_embrace}
if __name__ == "__main__":
    for n, fn in FILES.items():
        open(f"{OUT}/{n}.svg", "w", encoding="utf-8").write(fn()); print("wrote", n)
