#!/usr/bin/env python3
"""A Common Story (Goncharov) -- group 3 illustrations, flat SVG."""
import random, math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "poor-folk"))
import make_art as _pf
from make_art2 import candle, glow, paper, book
svg, sky, stars, win, lamp = _pf.svg, _pf.sky, _pf.stars, _pf.win, _pf.lamp
GOLD, MUST, PAPER, RED, LEAF = _pf.GOLD, _pf.MUST, _pf.PAPER, _pf.RED, _pf.LEAF
OUT = os.path.join(HERE, "art"); os.makedirs(OUT, exist_ok=True)
SKIN = "#e3bd98"; PALE = "#e9d3bd"
def R(s): return random.Random(s)

def rect(x, y, w, h, c, extra=""): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{c}" {extra}/>'
def poly(pts, c, extra=""): return f'<polygon points="{" ".join(f"{a},{b}" for a,b in pts)}" fill="{c}" {extra}/>'
def arm(x1, y1, x2, y2, c, w=14, hand=SKIN):
    s = f'<path d="M{x1} {y1} L{x2} {y2}" stroke="{c}" stroke-width="{w}" stroke-linecap="round" fill="none"/>'
    if hand: s += f'<circle cx="{x2}" cy="{y2}" r="{w*.5+1}" fill="{hand}"/>'
    return s
def rg(id_, cx, cy, r, col, a0=.55):
    return (f'<radialGradient id="{id_}"><stop offset="0" stop-color="{col}" stop-opacity="{a0}"/><stop offset="1" stop-color="{col}" stop-opacity="0"/></radialGradient>', f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="url(#{id_})"/>')

def man(x, y, s=1, coat="#1a1a24", flip=1, arms=((-26, -110), (26, -110)), hem=-70, hair="#2a2018", whisk=True, hat=None, trou="#15151c", skin=SKIN, face=1):
    g = f'<g transform="translate({x} {y}) scale({s*flip} {s})">'
    g += rect(-17, -95, 14, 95, trou) + rect(3, -95, 14, 95, trou) + rect(-20, -8, 20, 8, "#0c0c10") + rect(2, -8, 22, 8, "#0c0c10")
    for (ex, ey), sx in zip(arms, (-24, 24)): g += arm(sx, -168, ex, ey, coat, 15, skin)
    g += f'<path d="M-27 -170 Q0 -190 27 -170 L{32} {hem} L-32 {hem} Z" fill="{coat}"/>'
    g += rect(-5, -192, 10, 14, skin)
    g += f'<circle cx="0" cy="-206" r="19" fill="{skin}"/>'
    g += f'<path d="M-20 -208 Q-18 -232 2 -230 Q20 -230 20 -208 Q14 -222 0 -220 Q-12 -220 -20 -208 Z" fill="{hair}"/>'
    if whisk: g += f'<path d="M-19 -208 Q-24 -190 -12 -192 M19 -208 Q24 -190 12 -192" stroke="{hair}" stroke-width="7" fill="none"/>'
    if hat: g += rect(-17, -250, 34, 28, hat) + rect(-25, -226, 50, 6, hat)
    return g + '</g>'

def woman(x, y, s=1, dress="#5a3a4a", flip=1, arms=((-26, -110), (26, -110)), hair="#2a1c18", cap=None, hemw=75, hat=None, veil=None, skin=SKIN):
    g = f'<g transform="translate({x} {y}) scale({s*flip} {s})">'
    g += f'<path d="M-15 -150 L15 -150 L{hemw} 0 Q0 14 {-hemw} 0 Z" fill="{dress}"/>'
    g += f'<path d="M-12 -150 L{hemw*.6} -20" stroke="#000" stroke-opacity=".12" stroke-width="3" fill="none"/>'
    for (ex, ey), sx in zip(arms, (-17, 17)): g += arm(sx, -184, ex, ey, dress, 13, skin)
    g += f'<path d="M-18 -148 L-15 -190 Q0 -202 15 -190 L18 -148 Z" fill="{dress}"/>'
    g += rect(-4, -204, 8, 14, skin) + f'<circle cx="0" cy="-216" r="17" fill="{skin}"/>'
    g += f'<path d="M-18 -216 Q-16 -238 2 -236 Q19 -234 18 -214 Q10 -226 -2 -224 Q-12 -224 -18 -216 Z" fill="{hair}"/><circle cx="-16" cy="-206" r="9" fill="{hair}"/>'
    if cap: g += f'<ellipse cx="0" cy="-232" rx="19" ry="9" fill="{cap}"/>'
    if hat: g += f'<ellipse cx="0" cy="-232" rx="30" ry="8" fill="{hat}"/><rect x="-14" y="-252" width="28" height="22" rx="6" fill="{hat}"/>'
    if veil: g += f'<path d="M14 -246 Q40 -240 38 -205" stroke="{veil}" stroke-width="5" fill="none" opacity=".8"/>'
    return g + '</g>'

def sman(x, y, s=1, coat="#1a1a24", flip=1, slump=0, arms=((10, -40), (30, -30)), trou="#15151c", hair="#2a2018", whisk=True, skin=SKIN, thigh=52, shin=72):
    g = f'<g transform="translate({x} {y}) scale({s*flip} {s})">'
    g += f'<path d="M0 -8 L{thigh} -8" stroke="{trou}" stroke-width="28" stroke-linecap="round"/><path d="M{thigh} -8 L{thigh+2} {shin}" stroke="{trou}" stroke-width="22" stroke-linecap="round"/>' + rect(thigh - 8, shin, 30, 9, "#0c0c10")
    sl = slump
    g += f'<path d="M-22 0 L{-24+sl*.5} -80 Q{sl*.6} -96 {24+sl} -82 L24 0 Z" fill="{coat}"/>'
    for (ex, ey) in arms: g += arm(sl * .7, -75, ex, ey, coat, 14, skin)
    g += f'<circle cx="{sl*1.1+4}" cy="{-112+abs(sl)*.15}" r="18" fill="{skin}"/>'
    hx = sl * 1.1 + 4; hy = -112 + abs(sl) * .15
    g += f'<path d="M{hx-19} {hy-2} Q{hx-17} {hy-26} {hx+2} {hy-24} Q{hx+19} {hy-24} {hx+19} {hy-2} Q{hx+12} {hy-16} {hx} {hy-14} Q{hx-12} {hy-14} {hx-19} {hy-2} Z" fill="{hair}"/>'
    if whisk: g += f'<path d="M{hx+14} {hy} Q{hx+20} {hy+16} {hx+8} {hy+14}" stroke="{hair}" stroke-width="6" fill="none"/>'
    return g + '</g>'

def swoman(x, y, s=1, dress="#5a3a4a", flip=1, arms=((10, -40), (30, -30)), hair="#2a1c18", cap=None, skin=SKIN, hemw=95, drop=95):
    g = f'<g transform="translate({x} {y}) scale({s*flip} {s})">'
    g += f'<path d="M-18 -8 L18 -8 L{hemw} {drop} Q10 {drop+14} -{hemw*.5} {drop} Z" fill="{dress}"/>'
    g += f'<path d="M-16 0 L-14 -70 Q0 -84 14 -70 L16 0 Z" fill="{dress}"/>'
    for ex, ey in arms: g += arm(0, -66, ex, ey, dress, 12, skin)
    g += rect(-4, -88, 8, 12, skin) + f'<circle cx="2" cy="-102" r="16" fill="{skin}"/>'
    g += f'<path d="M-15 -102 Q-14 -124 4 -122 Q18 -120 17 -100 Q10 -112 0 -110 Q-10 -110 -15 -102 Z" fill="{hair}"/><circle cx="-14" cy="-93" r="8" fill="{hair}"/>'
    if cap: g += f'<ellipse cx="2" cy="-118" rx="17" ry="8" fill="{cap}"/>'
    return g + '</g>'

def horse(x, y, s=1, col="#6a4630", flip=1, rear=0, mane="#241812"):
    g = f'<g transform="translate({x} {y}) scale({s*flip} {s}) rotate({-rear} -50 0)">'
    g += f'<path d="M-85 -115 Q-120 -70 -108 -20" stroke="{mane}" stroke-width="14" fill="none" stroke-linecap="round"/>'
    for lx in (-72, -48, 52, 76): g += f'<path d="M{lx} -95 L{lx+(4 if lx>0 else -2)} -10" stroke="{col}" stroke-width="17" stroke-linecap="round"/>' + rect(lx - 8, -12, 18, 12, "#1a1410")
    g += f'<ellipse cx="0" cy="-125" rx="95" ry="44" fill="{col}"/>'
    g += poly([(58, -150), (98, -230), (132, -226), (112, -130)], col) + poly([(98, -232), (150, -232), (178, -178), (160, -170), (130, -196), (108, -190)], col)
    g += f'<path d="M96 -228 Q80 -190 70 -150" stroke="{mane}" stroke-width="12" fill="none"/><circle cx="140" cy="-216" r="4" fill="#111"/>'
    g += f'<path d="M100 -222 L112 -246 L120 -224 Z" fill="{col}"/>'
    g += f'<path d="M135 -226 Q150 -190 168 -178" stroke="#7a4a2a" stroke-width="3" fill="none"/>'
    g += f'<rect x="-30" y="-168" width="62" height="16" rx="6" fill="#2a1c16"/>'
    return g + '</g>'

def save(name, content):
    d, b = content
    open(os.path.join(OUT, name + ".svg"), "w").write(svg(b, d))

def room_base(c1, c2, wall_h=640, floor="#2a1c18", wainscot=None, seed=0):
    d, b = sky(c1, c2)
    b += rect(0, wall_h, 1600, 900 - wall_h, floor)
    b += rect(0, wall_h - 6, 1600, 8, "#1a110e")
    if wainscot: b += rect(0, wall_h - 110, 1600, 104, wainscot)
    return d, b

def vignette(): return '<defs><radialGradient id="vg" cx=".5" cy=".5" r=".75"><stop offset=".55" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".55"/></radialGradient></defs><rect width="1600" height="900" fill="url(#vg)"/>'
def bottom_calm(c="#000", a=.18): return f'<rect y="810" width="1600" height="90" fill="{c}" opacity="{a}"/>'

# ---------------------------------------------------------------- 1 dacha
def dacha_courtyard_riders():
    d, b = sky("#a8c0d8", "#efe0bc")
    r = R(1)
    b += '<circle cx="260" cy="150" r="70" fill="#fff6d8" opacity=".7"/>'
    # trees behind
    for x in range(-40, 1700, 150):
        h = r.randint(150, 260)
        b += f'<rect x="{x+60}" y="{560-h*.3}" width="16" height="{h*.5}" fill="#5a4a3a"/><ellipse cx="{x+68}" cy="{500-h*.4}" rx="{r.randint(80,110)}" ry="{h*.55}" fill="{r.choice(["#5c7048","#6d8456","#4e6440"])}"/>'
    b += rect(0, 560, 1600, 340, "#d2b88a") + '<path d="M0 600 Q500 570 1000 610 T1600 590 L1600 640 L0 640 Z" fill="#c4a678" opacity=".6"/>'
    b += rect(0, 560, 1600, 14, "#8a9a60")
    # fence left
    for x in range(20, 520, 50): b += rect(x, 520, 14, 80, "#c8b48a")
    b += rect(10, 540, 520, 10, "#b09a72") + rect(10, 575, 520, 10, "#b09a72")
    # dacha at right
    b += rect(1020, 250, 520, 320, "#e0b868") + poly([(990, 262), (1280, 130), (1570, 262)], "#7a4a3a")
    b += rect(1020, 250, 520, 10, "#b88a48")
    for wx in (1060, 1420): b += win(wx, 320, 84, 120, True).replace(GOLD, "#cfe0e8")
    b += rect(1180, 340, 120, 230, "#4a3024") + rect(1190, 350, 100, 220, "#2a1c18")  # doorway
    b += rect(1000, 560, 560, 16, "#9a7a4a") + rect(1000, 576, 560, 40, "#b08a58")   # porch floor/steps
    for px in (1010, 1500): b += rect(px, 420, 16, 150, "#f0e4c8")
    b += rect(1000, 405, 560, 18, "#f0e4c8")
    # pale young man in doorway
    b += f'<g><rect x="1218" y="420" width="44" height="150" fill="#2a1c18"/></g>'
    b += man(1240, 562, .95, coat="#3a3a4a", arms=((-22, -100), (22, -100)), skin=PALE, hair="#3a2a1a", whisk=False)
    # stout lady on porch
    b += woman(1440, 562, 1.1, dress="#8a4a5a", arms=((-34, -270), (34, -270)), cap="#f1e6cc", hemw=96)
    b += '<ellipse cx="1440" cy="400" rx="42" ry="16" fill="#f1e6cc" opacity="0"/>'
    # horses and people on yard (ground y ~ 760)
    gy = 770
    b += horse(520, gy, 1.15, "#5a3a28", 1)
    b += man(330, gy, 1.05, coat="#2e5a4a", arms=((10, -110), (30, -128)), hat="#1a1a20", whisk=False)
    b += f'<path d="M345 {gy-150} L420 {gy-190}" stroke="#2a1c16" stroke-width="4"/>'
    b += horse(1000, gy + 10, 1.2, "#2a2420", -1, rear=9, mane="#0e0c0a")
    b += man(1180, gy, 1.05, coat="#7a3a2e", arms=((-10, -110), (-30, -130)), hat="#1a1a20", whisk=False)
    b += f'<path d="M1160 {gy-150} L1100 {gy-180}" stroke="#2a1c16" stroke-width="4"/>'
    # woman rider on the restless dark horse  (horse at 1000, flipped: back around x 1000, saddle height y~-170)
    rx_, ry_ = 985, gy + 10 - 1.2 * 168
    b += f'<g transform="translate({rx_} {ry_}) rotate(-6)">' + swoman(0, 0, 1.0, dress="#1e1e26", flip=-1, arms=((-40, -50), (-25, -28)), hair="#2a1c18", hemw=60, drop=70, cap=None) + '</g>'
    b += f'<g transform="translate({rx_-6} {ry_-132})"><ellipse cx="0" cy="0" rx="26" ry="7" fill="#1e1e26"/><rect x="-12" y="-18" width="24" height="18" rx="5" fill="#1e1e26"/><path d="M-10 -16 Q-40 -10 -44 24" stroke="{LEAF}" stroke-width="8" fill="none" opacity=".9"/></g>'
    # gentleman mounting: beside the pale horse (left), one foot in stirrup
    b += man(740, gy, 1.12, coat="#3a4a6a", arms=((30, -190), (-8, -150)), hat="#1a1a20", hem=-75, trou="#c8c0a8", whisk=True)
    b += rect(700, gy - 110, 10, 3, "#000")
    b += '<ellipse cx="800" cy="835" rx="260" ry="12" fill="#000" opacity=".08"/>'
    # dust
    for i in range(6): b += f'<ellipse cx="{900+i*30}" cy="{800+i%2*10}" rx="22" ry="8" fill="#e8d8b0" opacity=".45"/>'
    b += bottom_calm("#b89a68", .35)
    return d, b

# ---------------------------------------------------------------- 2 stairs
def stair_porter():
    d, b = sky("#141824", "#262d3e")
    b += rect(0, 0, 1600, 900, "#262c3a")
    for y in range(0, 760, 60):
        for i, x in enumerate(range(-(y // 60 % 2) * 80, 1600, 160)):
            b += rect(x, y, 158, 58, "#2a3142" if (i + y // 60) % 3 else "#2e3548", 'stroke="#1a1f2c" stroke-width="3"')
    # stairs rising to the left
    steps = ""
    for i in range(6):
        x0 = 640 - i * 100; y0 = 760 - i * 90
        steps += rect(0, y0, x0 + 40, 900 - y0, "#323a4e" if i % 2 else "#2d3447") + rect(0, y0, x0 + 40, 12, "#454e66")
    b += steps
    b += rect(0, 770, 1600, 130, "#222838") + rect(0, 760, 1600, 10, "#3d465c")
    # rail
    b += poly([(80, 340), (700, 790), (700, 810), (80, 365)], "#181c28") if False else ""
    # doorway right
    b += rect(1040, 330, 280, 440, "#10131d") + f'<path d="M1030 340 Q1180 230 1330 340 L1330 770 L1030 770 Z" fill="#0b0d14"/>'
    b += f'<path d="M1030 340 Q1180 230 1330 340" stroke="#454e66" stroke-width="14" fill="none"/>'
    # lantern light
    d2, g1 = rg("lg", 1150, 700, 420, GOLD, .6)
    d += d2
    b += g1
    b += poly([(1090, 730), (940, 800), (1400, 820), (1260, 730)], GOLD, 'opacity=".18"')
    b += '<ellipse cx="1150" cy="790" rx="260" ry="34" fill="#f4d27a" opacity=".25"/>'
    # young man seated on the bottom step (left of centre)
    b += sman(520, 700, 1.25, coat="#1a1a24", flip=1, slump=24, arms=((60, -118), (46, -128)), trou="#12121a")
    b += f'<rect x="548" y="568" width="40" height="30" fill="{PAPER}" transform="rotate(-8 560 580)"/>'  # handkerchief over face
    # porter and wife crouching with lantern
    # porter: sheepskin coat
    pcol = "#8a6a44"
    g = '<g transform="translate(1075 790) scale(1.2)">'
    g += rect(-20, -60, 18, 60, "#1a1410") + rect(6, -60, 18, 60, "#1a1410")
    g += f'<path d="M-30 -130 Q0 -150 34 -130 L40 -40 L-34 -40 Z" fill="{pcol}"/><path d="M-34 -48 Q0 -34 40 -48 L40 -38 L-34 -38 Z" fill="#e8dcc0"/>'
    g += arm(20, -120, 70, -60, pcol, 15) + arm(-24, -120, 40, -50, pcol, 15)
    g += f'<circle cx="6" cy="-158" r="20" fill="{SKIN}"/><path d="M-14 -160 Q-12 -190 8 -186 Q26 -184 26 -160 Q10 -174 -14 -160 Z" fill="#6a4a30"/><path d="M-12 -150 Q6 -130 24 -150 L20 -140 Q6 -124 -8 -140 Z" fill="#6a6a70"/></g>'
    b += g
    # wife crouching on right
    wc = "#6a3a3a"
    g = '<g transform="translate(1250 796) scale(1.15)">'
    g += f'<path d="M-30 0 Q-50 -60 -10 -100 L40 -100 Q70 -50 60 0 Z" fill="{wc}"/>'
    g += f'<path d="M-6 -100 Q-10 -150 20 -150 Q44 -150 40 -100 Z" fill="#2a3a5a"/>'
    g += f'<circle cx="16" cy="-170" r="18" fill="{SKIN}"/><path d="M-4 -170 Q0 -196 22 -192 Q38 -186 36 -166 L30 -150 Q10 -156 -4 -150 Z" fill="#c8b890"/>'
    g += arm(-4, -128, -60, -50, "#2a3a5a", 13)
    g += '</g>'
    b += g
    # lantern itself
    b += f'<g transform="translate(1136 740)">{rect(-16, -10, 32, 44, GOLD)}<rect x="-18" y="-16" width="36" height="8" fill="#10131d"/><rect x="-18" y="30" width="36" height="8" fill="#10131d"/><path d="M-6 -16 Q0 -34 6 -16" stroke="#10131d" stroke-width="4" fill="none"/></g>'
    b += f'<circle cx="1136" cy="752" r="60" fill="{GOLD}" opacity=".35"/>'
    b += vignette() + bottom_calm()
    return d, b

# ---------------------------------------------------------------- study (shared furniture)
def armchair(x, y, s=1, col="#4a2a22", flip=1):
    return (f'<g transform="translate({x} {y}) scale({s*flip} {s})">' + rect(-75, -150, 150, 150, col) + rect(-95, -90, 40, 90, col) + rect(55, -90, 40, 90, col)
            + rect(-60, -70, 120, 50, "#5a342a") + rect(-80, 0, 12, 20, "#1a1010") + rect(68, 0, 12, 20, "#1a1010") + rect(-75, -150, 150, 10, "#6a4234") + '</g>')

def clock(x, y, s=1):
    return f'<g transform="translate({x} {y}) scale({s})">' + rect(-34, -150, 68, 150, "#3a2418") + f'<circle cx="0" cy="-110" r="24" fill="{PAPER}"/><path d="M0 -110 L0 -128 M0 -110 L12 -104" stroke="#1a1010" stroke-width="3"/>' + rect(-4, -70, 8, 40, "#c8a050") + f'<circle cx="0" cy="-26" r="10" fill="#c8a050"/></g>'

def shelves(x, y, w, h, seed):
    r = R(seed); s = rect(x, y, w, h, "#2a1a14")
    for sy in range(y + 10, y + h - 10, 80):
        s += rect(x + 6, sy + 66, w - 12, 8, "#4a2e22")
        bx = x + 12
        while bx < x + w - 30:
            bw = r.randint(14, 26); bh = r.randint(44, 64)
            s += rect(bx, sy + 66 - bh, bw, bh, r.choice(["#6a3a32", "#3a4a5a", "#7a6a3a", "#4a3a2a", "#5a2a2a"])); bx += bw + 2
    return s

def study_desk(x, y, w=620):
    return rect(x, y, w, 24, "#4a2c20") + rect(x + 20, y + 24, w - 40, 90, "#3a2018") + rect(x + 20, y + 24, 20, 150, "#2a1610") + rect(x + w - 40, y + 24, 20, 150, "#2a1610") + rect(x + 70, y + 40, 150, 60, "#2e1a12")

def inkstand(x, y):
    return rect(x - 40, y - 12, 80, 12, "#2a2a30") + rect(x - 30, y - 30, 20, 18, "#10101a") + rect(x + 6, y - 28, 20, 16, "#10101a") + f'<path d="M{x+30} {y-12} L{x+60} {y-60}" stroke="{PAPER}" stroke-width="3"/>' + f'<circle cx="{x-70}" cy="{y-12}" r="0"/>'

def paperweight(x, y): return f'<ellipse cx="{x}" cy="{y-10}" rx="26" ry="14" fill="#3a6a5a"/><rect x="{x-26}" y="{y-12}" width="52" height="12" fill="#2a4a3e"/>'

# ---------------------------------------------------------------- 3 uncle study night
def uncle_study_night():
    d, b = room_base("#171220", "#241a22", 650, "#1e1412")
    b += shelves(60, 120, 360, 520, 3) + shelves(1200, 150, 340, 490, 5)
    b += rect(560, 150, 220, 340, "#0e1018") + rect(560, 150, 220, 340, "none", 'stroke="#3a2418" stroke-width="12"') + rect(664, 150, 12, 340, "#3a2418") + rect(560, 300, 220, 10, "#3a2418")
    b += f'<rect x="570" y="160" width="95" height="130" fill="#2c3a58" opacity=".35"/>'
    b += clock(490, 650, 1.2) if False else clock(1120, 640, 1.2)
    d2, g1 = rg("cg", 620, 600, 500, GOLD, .5); d += d2
    b += g1
    b += armchair(1000, 700, 1.35, "#4a2a22", -1)
    # desk
    b += study_desk(300, 640, 560)
    b += rect(620, 620, 90, 16, "#e8dcc0") if False else ""
    b += paper(430, 640, 150, 12, -3) + inkstand(560, 640) + paperweight(690, 640) + candle(620, 640, 70)
    d3, g2 = rg("cg2", 622, 560, 220, "#f4d27a", .7); d += d3; b += g2
    b += candle(620, 640, 70)
    # uncle in armchair (right), dressing gown burgundy, facing left
    b += sman(1020, 650, 1.3, coat="#7a2a34", flip=-1, slump=-6, arms=((70, -60), (62, -92)), trou="#4a1a22", hair="#6a6a70", whisk=True)
    b += f'<path d="M944 640 L890 585" stroke="#7a2a34" stroke-width="2" opacity="0"/>'
    # nephew seated slumped on chair at left, pale, hat in hands
    b += rect(150, 650, 110, 12, "#3a2418") + rect(155, 662, 10, 100, "#1a1010") + rect(245, 662, 10, 100, "#1a1010") + rect(150, 500, 10, 150, "#3a2418")
    b += sman(210, 650, 1.3, coat="#22222c", flip=1, slump=34, arms=((40, -40), (46, -26)), trou="#16161e", skin=PALE, hair="#8a6a3a", whisk=False, thigh=46, shin=70)
    b += f'<ellipse cx="270" cy="612" rx="26" ry="10" fill="#10101a"/>'
    # wine glass in uncle's hand
    b += f'<g transform="translate(940 575)"><path d="M-8 -22 L8 -22 L4 -4 L-4 -4 Z" fill="#c4432e" opacity=".9"/><rect x="-1" y="-4" width="2" height="12" fill="#e8dcc0"/></g>'
    b += f'<path d="M942 573 L950 520" stroke="{SKIN}" stroke-width="5"/>' if False else ""
    b += vignette() + bottom_calm()
    return d, b

# ---------------------------------------------------------------- 4 supper
def supper_table():
    d, b = room_base("#2a1a1a", "#3a2420", 520, "#2a1a16")
    b += rect(0, 0, 1600, 520, "#3a2a2e")
    for x in range(0, 1600, 120): b += rect(x, 0, 6, 520, "#32242a")
    b += rect(120, 120, 230, 300, "#14161e") + rect(120, 120, 230, 300, "none", 'stroke="#5a3a28" stroke-width="12"')
    # lamp hanging
    d2, g1 = rg("sl", 800, 330, 640, GOLD, .55); d += d2; b += g1
    b += rect(797, 0, 6, 250, "#14100c") + f'<path d="M740 290 L860 290 L830 250 L770 250 Z" fill="#1a1a20"/><ellipse cx="800" cy="296" rx="60" ry="14" fill="{GOLD}"/><rect x="778" y="296" width="44" height="20" fill="{GOLD}" opacity=".8"/>'
    # people behind table; uncle right eating, nephew left
    b += sman(1130, 628, 1.35, coat="#7a2a34", flip=-1, slump=-4, arms=((-30, -55), (-12, -70)), trou="#4a1a22", hair="#6a6a70")
    b += sman(470, 628, 1.35, coat="#22222c", flip=1, slump=22, arms=((10, -30), (24, -22)), trou="#16161e", skin=PALE, hair="#8a6a3a", whisk=False)
    # table
    b += rect(250, 600, 1100, 30, "#e8e0cc") + rect(250, 630, 1100, 180, "#d8cfb4") + rect(250, 790, 1100, 12, "#b8a888")
    b += rect(330, 630, 22, 270, "#2a1610") + rect(1248, 630, 22, 270, "#2a1610")
    # platter turkey
    b += f'<ellipse cx="780" cy="592" rx="150" ry="20" fill="#d8d0c0"/><ellipse cx="780" cy="570" rx="90" ry="38" fill="#b8763a"/><ellipse cx="760" cy="560" rx="50" ry="14" fill="#d8985a" opacity=".7"/><path d="M700 584 q-24 14 -4 24 M860 584 q24 14 4 24" stroke="#d8cfb4" stroke-width="9" fill="none"/>'
    # cutlets
    b += f'<ellipse cx="1020" cy="596" rx="80" ry="14" fill="#d8d0c0"/>' + "".join(f'<ellipse cx="{x}" cy="584" rx="26" ry="12" fill="#9a5a30"/>' for x in (990, 1030, 1066))
    # bottle green seal and glasses
    b += rect(560, 480, 24, 118, "#1a2a20") + rect(566, 456, 12, 30, "#1a2a20") + rect(564, 452, 16, 10, "#3a6a4a") + rect(558, 540, 28, 34, PAPER, 'opacity=".85"')
    for gx in (610, 940, 1120): b += f'<g transform="translate({gx} 596)"><path d="M-12 -34 L12 -34 L6 -12 L-6 -12 Z" fill="#c8c0d8" opacity=".75"/><path d="M-9 -30 L9 -30 L5 -18 L-5 -18 Z" fill="#8a2a34"/><rect x="-1.5" y="-12" width="3" height="12" fill="#c8c0d8"/><rect x="-10" y="-2" width="20" height="3" fill="#c8c0d8"/></g>'
    b += f'<ellipse cx="470" cy="598" rx="52" ry="9" fill="#f1e6cc"/><ellipse cx="1180" cy="598" rx="52" ry="9" fill="#f1e6cc"/>'
    b += bottom_calm("#8a7a60", .25)
    return d, b

# ---------------------------------------------------------------- 5 corridor
def corridor_door():
    d, b = sky("#0e1018", "#181c28")
    # corridor perspective: floor & walls
    b += poly([(0, 0), (1600, 0), (1600, 900), (0, 900)], "#141824")
    b += poly([(1600, 0), (1060, 250), (1060, 640), (1600, 900)], "#1a2030")
    b += poly([(0, 820), (1060, 640), (1600, 900), (0, 900)], "#10131c")
    b += poly([(1060, 250), (1060, 640), (1000, 600), (1000, 290)], "#0a0c12")
    # lit room on left, door ajar
    d2, g1 = rg("rg", 420, 480, 700, GOLD, .45); d += d2; b += g1
    b += rect(60, 100, 700, 700, "#2a2220") + rect(80, 120, 660, 660, "#3a2a22")
    b += rect(80, 120, 660, 480, "#4a3226") + rect(80, 600, 660, 180, "#5a3a2a")
    b += rect(80, 560, 660, 26, "#2a1a14") if False else ""
    d3, g2 = rg("lr", 400, 380, 360, "#f4d27a", .75); d += d3; b += g2
    b += lamp(200, 260, 340)
    b += rect(560, 160, 150, 210, "#22304a") + rect(560, 160, 150, 210, "none", 'stroke="#2a1a14" stroke-width="8"')
    # two men frozen, turned to door (right)
    b += man(320, 770, 1.55, coat="#7a2a34", flip=1, arms=((30, -140), (40, -120)), hem=-20, hair="#6a6a70")
    b += man(540, 770, 1.45, coat="#22222c", flip=1, arms=((-24, -110), (30, -150)), hair="#8a6a3a", skin=PALE, whisk=False)
    # door slab ajar
    b += poly([(760, 100), (940, 140), (940, 790), (760, 800)], "#4a2c20") + poly([(780, 150), (920, 180), (920, 420), (780, 420)], "#5a3a2a") + poly([(780, 460), (920, 460), (920, 760), (780, 770)], "#5a3a2a")
    b += f'<circle cx="902" cy="470" r="9" fill="{GOLD}"/>'
    b += poly([(740, 100), (760, 100), (760, 800), (740, 800)], "#1a1010")
    # light spill onto corridor floor
    b += poly([(740, 800), (1000, 790), (1300, 900), (700, 900)], GOLD, 'opacity=".16"')
    # female silhouette receding right
    b += f'<g transform="translate(1180 760) scale(1.25)" fill="#06070b"><path d="M-12 -150 L12 -150 L70 0 Q0 16 -50 0 Z"/><path d="M-14 -148 L-12 -196 Q0 -210 12 -196 L14 -148 Z"/><circle cx="0" cy="-222" r="16"/><ellipse cx="0" cy="-238" rx="19" ry="10"/><path d="M-12 -200 Q-50 -170 -34 -130" stroke="#06070b" stroke-width="12" fill="none"/></g>'
    b += f'<path d="M1230 770 Q1330 760 1420 840" stroke="#10131c" stroke-width="40" fill="none" stroke-linecap="round" opacity=".9"/>'
    b += f'<path d="M1115 768 Q1050 780 1000 770" stroke="{GOLD}" stroke-width="3" opacity=".35" fill="none"/>'
    b += vignette() + bottom_calm()
    return d, b

# ---------------------------------------------------------------- 6 drawing room (evening)
def drawing_room(variant=0):
    d, b = room_base("#3a2a34", "#4a3238", 650, "#4a2a22", "#3a2a30")
    b += rect(0, 0, 1600, 650, "#4a323a")
    for x in range(0, 1600, 100): b += rect(x, 0, 3, 650, "#523a42")
    b += rect(0, 636, 1600, 14, "#2a1a1a")
    # tall window left with dusk, carriage glimpse
    b += rect(150, 70, 280, 520, "#2c3a5a") + rect(150, 70, 280, 520, "none", 'stroke="#d8c8a0" stroke-width="14"') + rect(284, 70, 12, 520, "#d8c8a0") + rect(150, 280, 280, 10, "#d8c8a0")
    b += rect(150, 440, 280, 150, "#1c2438") + f'<g transform="translate(260 520)"><rect width="80" height="34" rx="6" fill="#0c0e16"/><circle cx="14" cy="38" r="12" fill="#0c0e16"/><circle cx="66" cy="38" r="12" fill="#0c0e16"/><rect x="26" y="8" width="18" height="14" fill="{GOLD}" opacity=".7"/></g>'
    b += f'<path d="M120 60 L120 600 L180 600 Q150 330 190 60 Z" fill="#7a2a34"/><path d="M460 60 L460 600 L400 600 Q430 330 390 60 Z" fill="#7a2a34"/><rect x="100" y="50" width="380" height="16" fill="#c8a050"/>'
    b += f'<rect x="170" y="580" width="240" height="14" fill="#3a2418"/>' + "".join(f'<rect x="{x}" y="552" width="30" height="30" fill="#8a4a32"/><circle cx="{x+15}" cy="540" r="16" fill="{LEAF}"/><circle cx="{x+24}" cy="530" r="5" fill="{RED}"/>' for x in (200, 300, 360))
    # tiled stove / fireplace at right
    b += rect(1180, 190, 260, 450, "#e8e0cc") + "".join(rect(1180 + i * 65, 190 + j * 75, 62, 72, "#e8e0cc", 'stroke="#c0b898" stroke-width="3"') for i in range(4) for j in range(6)) + rect(1170, 170, 280, 24, "#c8a050")
    b += rect(1260, 520, 100, 100, "#1a0c0a") + f'<path d="M1280 620 q10 -50 30 -20 q10 -40 40 0 z" fill="{MUST}"/>'
    # bureau
    b += rect(1010, 480, 150, 170, "#3a2018") + rect(1000, 470, 170, 14, "#5a3a28") + book(1030, 470, 50, 22, "#3a4a5a") + f'<rect x="1100" y="430" width="30" height="40" fill="#8aa0b8"/>'
    # vases on console
    # lamp on round table, centre
    d2, g1 = rg("dl", 780, 470, 520, GOLD, .5); d += d2; b += g1
    b += rect(720, 600, 120, 14, "#3a2018") if False else ""
    b += f'<ellipse cx="780" cy="560" rx="130" ry="18" fill="#5a3a28"/><rect x="772" y="570" width="16" height="80" fill="#2a1610"/><ellipse cx="780" cy="652" rx="50" ry="8" fill="#2a1610"/>'
    b += f'<rect x="773" y="500" width="14" height="60" fill="#2a2a30"/><path d="M730 500 L830 500 L810 440 L750 440 Z" fill="{GOLD}"/><ellipse cx="780" cy="440" rx="30" ry="6" fill="#f1e6cc"/>'
    # sofa right-centre, aunt with embroidery
    b += rect(940, 470, 240, 170, "#6a4a52") if False else ""
    b += rect(900, 520, 280, 110, "#2e4a5a") + rect(900, 440, 280, 100, "#38586a") + rect(890, 500, 30, 130, "#2e4a5a") + rect(1160, 500, 30, 130, "#2e4a5a") + rect(900, 630, 280, 14, "#1a1010")
    b += swoman(1040, 610, 1.1, dress="#8a5a6a", flip=-1, arms=((-26, -30), (-40, -44)), hair="#4a2a22", cap="#f1e6cc", hemw=70, drop=30)
    b += f'<rect x="1004" y="548" width="44" height="30" fill="#e8d8b0" transform="rotate(-10 1020 560)"/>'
    # uncle in armchair at left-centre dozing
    b += armchair(660, 700, 1.3, "#5a2a28", 1)
    b += sman(650, 650, 1.2, coat="#1a1a24", flip=-1, slump=-10, arms=((-40, -40), (-30, -30)), trou="#22222c", hair="#6a6a70", thigh=44)
    # nephew at window, back turned
    b += man(290, 650, 1.45, coat="#16161e", flip=1, arms=((-18, -110), (18, -110)), hat=None, whisk=False, hem=-65) if False else man(270, 650, 1.45, coat="#16161e", flip=1, arms=((-18, -110), (18, -110)), hat=None, whisk=False, hem=-65)
    b += vignette() + bottom_calm()
    return d, b

# ---------------------------------------------------------------- 7 dining table
def dining_table():
    d, b = room_base("#2a1a24", "#3a2430", 560, "#2a1814")
    b += rect(0, 0, 1600, 560, "#3a2630")
    for x in range(40, 1600, 220): b += rect(x, 120, 4, 440, "#46303a")
    b += rect(140, 90, 220, 300, "#201820") + rect(150, 100, 200, 280, "#5a4a3a") + rect(170, 120, 160, 240, "#3a4a3a")  # picture
    b += rect(1240, 80, 200, 340, "#14161e") + rect(1240, 80, 200, 340, "none", 'stroke="#c8a050" stroke-width="10"')
    # chandelier glow
    d2, g1 = rg("cl", 800, 400, 700, GOLD, .55); d += d2; b += g1
    # people behind the table
    b += swoman(1200, 640, 1.35, dress="#7a3a5a", flip=-1, arms=((-20, -20), (-34, -10)), hair="#3a2418", cap="#f1e6cc", hemw=110, drop=50)
    b += sman(800, 640, 1.35, coat="#1a1a24", flip=1, slump=4, arms=((20, -26), (40, -20)), trou="#16161e", hair="#6a6a70")
    b += sman(440, 640, 1.35, coat="#22222c", flip=1, slump=24, arms=((30, -20), (50, -16)), trou="#16161e", skin=PALE, hair="#8a6a3a", whisk=False)
    # table
    b += rect(200, 590, 1200, 26, "#f0e8d4") + rect(200, 616, 1200, 190, "#e4dcc4") + rect(200, 790, 1200, 14, "#c0b090")
    # candelabras
    for cx in (620, 1010):
        b += rect(cx - 5, 520, 10, 70, "#c8a050") + rect(cx - 60, 530, 120, 6, "#c8a050") + "".join(f'<rect x="{cx+dx-4}" y="490" width="8" height="42" fill="{PAPER}"/><path d="M{cx+dx} 460 q-8 14 0 24 q8 -10 0 -24" fill="{GOLD}"/>' for dx in (-56, 0, 56)) + rect(cx - 30, 586, 60, 6, "#c8a050")
        # decanters and bottles
    for x, h, c in ((700, 90, "#8a2a34"), (740, 70, "#d8a050"), (910, 110, "#2a4a3a"), (1090, 80, "#8a2a34")):
        b += f'<rect x="{x}" y="{590-h}" width="26" height="{h}" rx="8" fill="{c}" opacity=".85"/><rect x="{x+8}" y="{590-h-22}" width="10" height="26" fill="{c}" opacity=".85"/><rect x="{x+10}" y="{590-h+10}" width="3" height="{h-24}" fill="#fff" opacity=".35"/>'
    # plates, glasses, bread pellets
    for x in (360, 640, 880, 1180, 1300): b += f'<ellipse cx="{x}" cy="602" rx="50" ry="8" fill="#f8f2e0"/><ellipse cx="{x}" cy="600" rx="30" ry="5" fill="#e0d6bc"/>'
    for x in (440, 1100): b += f'<path d="M{x-10} 570 L{x+10} 570 L{x+5} 592 L{x-5} 592 Z" fill="#c8c0d8" opacity=".7"/><rect x="{x-1}" y="592" width="3" height="10" fill="#c8c0d8"/>'
    r = R(7)
    for i in range(9): b += f'<circle cx="{300+r.randint(0,110)}" cy="{604+r.randint(-3,8)}" r="{r.randint(5,9)}" fill="#c8b48a"/>'
    b += bottom_calm("#b0a080", .25)
    return d, b

# ---------------------------------------------------------------- 8 fireplace
def alexander_fireplace():
    d, b = room_base("#120c0e", "#20120f", 660, "#1a0e0c")
    b += rect(0, 0, 1600, 660, "#22141a")
    # drawn curtains left
    for i in range(7): b += f'<path d="M{20+i*70} 0 Q{50+i*70} 330 {20+i*70} 660 L{70+i*70} 660 Q{100+i*70} 330 {70+i*70} 0 Z" fill="{["#3a1a24","#2e141c"][i%2]}"/>'
    b += rect(0, 0, 520, 24, "#c8a050") if False else ""
    # fireplace right
    b += rect(930, 190, 520, 480, "#2a1a1a") + rect(900, 160, 580, 40, "#4a3028") + rect(1010, 330, 360, 340, "#080506")
    d2, g1 = rg("fg", 1190, 560, 780, "#f08a2a", .55); d += d2; b += g1
    d3, g2 = rg("fg2", 1190, 600, 360, "#f4d27a", .8); d += d3; b += g2
    b += f'<path d="M1060 660 Q1070 560 1110 520 Q1120 560 1140 500 Q1170 440 1190 520 Q1210 470 1230 540 Q1260 480 1290 560 Q1310 600 1320 660 Z" fill="#e8742a"/><path d="M1100 660 Q1120 590 1150 570 Q1180 520 1200 580 Q1230 540 1260 600 Q1280 630 1280 660 Z" fill="{GOLD}"/>'
    # burning notebook
    b += f'<g transform="translate(1190 640) rotate(-8)"><rect x="-70" y="-26" width="140" height="26" fill="#2a1a14"/><rect x="-70" y="-26" width="90" height="26" fill="#6a3a22"/></g>'
    b += f'<path d="M1130 640 q10 -30 30 -10 q10 -30 30 -6" stroke="#f4d27a" stroke-width="6" fill="none"/>'
    # smoke
    b += '<path d="M1200 440 Q1160 340 1220 260 Q1270 180 1230 100" stroke="#6a5a5a" stroke-width="40" fill="none" opacity=".25" stroke-linecap="round"/>'
    # ash flecks
    r = R(8)
    for i in range(22): b += f'<rect x="{r.randint(950,1450)}" y="{r.randint(250,640)}" width="{r.randint(3,8)}" height="{r.randint(2,5)}" fill="#0a0808" opacity=".8" transform="rotate({r.randint(0,90)} 1200 450)"/>'
    # armchair centre with old man, cane
    b += armchair(560, 760, 1.5, "#3a1e1c", 1)
    b += sman(570, 700, 1.4, coat="#4a1a24", flip=1, slump=0, arms=((120, -70), (100, -86)), trou="#2a1018", hair="#6a6a70", thigh=52)
    b += f'<path d="M738 602 L1100 668" stroke="#c8a050" stroke-width="7" stroke-linecap="round"/><path d="M1100 668 q16 2 22 -10" stroke="#c8a050" stroke-width="7" fill="none"/>'
    # young man left standing with tongs, rim lit
    b += man(880, 800, 1.55, coat="#14141c", flip=1, arms=((50, -105), (78, -118)), hair="#8a6a3a", whisk=False, skin="#d8a880")
    b += f'<path d="M416 {800-160*1.55+30} Q600 650 1130 650" stroke="#1a1a20" stroke-width="5" fill="none" opacity="0"/>'
    b += f'<path d="M1000 630 L1140 658" stroke="#3a3a42" stroke-width="6"/><path d="M1140 658 l26 -8 M1140 658 l26 8" stroke="#3a3a42" stroke-width="6"/>'
    b += vignette() + bottom_calm()
    return d, b

# ---------------------------------------------------------------- 9 salon
def tafaeva_salon():
    d, b = room_base("#2a2236", "#3a2c3e", 690, "#3a2420", "#2e2230")
    b += rect(0, 0, 1600, 690, "#3a2c40")
    for x in range(0, 1600, 80): b += rect(x, 0, 2, 690, "#44344a")
    # tall window with house opposite
    b += rect(640, 60, 320, 560, "#23304c") + rect(640, 60, 320, 560, "none", 'stroke="#d8c8a0" stroke-width="14"') + rect(794, 60, 12, 560, "#d8c8a0")
    b += rect(660, 330, 280, 280, "#14182a") + "".join(rect(675 + i * 68, 350 + j * 78, 40, 54, GOLD if (i + j) % 3 == 0 else "#1c2238") for i in range(4) for j in range(3))
    b += f'<path d="M610 50 L610 640 L680 640 Q650 340 700 50 Z" fill="#6a2a3a"/><path d="M990 50 L990 640 L920 640 Q950 340 900 50 Z" fill="#6a2a3a"/>'
    # chandelier + sconces
    d2, g1 = rg("ch", 800, 150, 750, GOLD, .45); d += d2; b += g1
    b += rect(797, 0, 6, 90, "#14100c") + f'<path d="M700 130 Q800 190 900 130" stroke="#c8a050" stroke-width="8" fill="none"/>' + "".join(f'<rect x="{700+i*50-3}" y="100" width="6" height="30" fill="{PAPER}"/><path d="M{700+i*50} 84 q-6 10 0 18 q6 -8 0 -18" fill="{GOLD}"/>' for i in range(5))
    for sx in (160, 1440): b += rect(sx - 4, 230, 8, 40, "#c8a050") + f'<path d="M{sx} 200 q-10 18 0 30 q10 -12 0 -30" fill="{GOLD}"/><circle cx="{sx}" cy="215" r="70" fill="{GOLD}" opacity=".14"/>'
    # sofa/side
    b += rect(80, 560, 300, 130, "#5a2a3a") + rect(80, 500, 300, 70, "#6a3446")
    gy = 780
    # guests: (kind, x, y, scale, colour, flip, extras)
    b += man(150, gy - 60, .78, coat="#2a3a5a", flip=1, arms=((26, -120), (30, -150)), hat=None, whisk=True)           # group A (left) 
    b += woman(250, gy - 60, .75, dress="#2e5a4a", flip=-1, arms=((-14, -120), (-30, -100)), hemw=70, cap="#f1e6cc")
    b += man(380, gy - 20, .88, coat="#1c1c24", flip=1, arms=((20, -110), (36, -140)), whisk=False, hair="#8a6a3a")
    b += woman(480, gy - 10, .9, dress="#8a3a4a", flip=-1, arms=((-20, -120), (-30, -96)), hemw=80)
    # officer
    b += man(560, gy + 10, 1.0, coat="#2a3a60", flip=1, arms=((-26, -108), (28, -108)), hair="#2a2018", hem=-80) + rect(545, gy - 190 + 10, 14, 10, RED) + rect(550, gy - 160, 8, 8, GOLD) + rect(582, gy - 160, 8, 8, GOLD)
    # centre: pale young woman in white
    b += woman(800, gy + 70, 1.25, dress="#ece4d4", flip=1, arms=((-26, -140), (24, -110)), hair="#3a2418", hemw=96, skin=PALE)
    b += f'<path d="M778 {gy+70-290} L800 {gy+70-308} L822 {gy+70-290}" stroke="{RED}" stroke-width="5" fill="none"/>' if False else ""
    # bearded foreigner
    b += man(1040, gy - 10, .98, coat="#4a3a2a", flip=-1, arms=((-26, -120), (28, -100)), hair="#8a8a8a", whisk=True, hem=-60)
    b += f'<path d="M1030 {gy-10-195} Q1040 {gy-10-130} 1060 {gy-10-190}" stroke="#8a8a8a" stroke-width="15" fill="none" opacity="0.0"/>'
    b += woman(1150, gy - 20, .95, dress="#3a4a6a", flip=-1, arms=((-20, -118), (-28, -98)), hemw=80, cap="#c8a050")
    # dandy with cane and tie pin
    b += man(1280, gy + 20, 1.05, coat="#6a3a5a", flip=-1, arms=((-30, -90), (26, -110)), hair="#2a2018", whisk=False, trou="#c8c0a8", hem=-70)
    b += f'<path d="M1218 {gy+20} L1218 {gy-80}" stroke="#2a1c16" stroke-width="5"/><circle cx="1218" cy="{gy-84}" r="7" fill="{GOLD}"/>' if False else ""
    b += f'<path d="M1330 {gy+20} L1350 {gy-70}" stroke="#2a1c16" stroke-width="5"/><circle cx="1350" cy="{gy-74}" r="8" fill="{GOLD}"/><circle cx="1280" cy="{gy+20-160}" r="6" fill="#fff" stroke="{GOLD}" stroke-width="2"/>'
    b += man(1420, gy - 40, .85, coat="#1c1c24", flip=-1, arms=((-22, -112), (26, -140)), whisk=True, hair="#6a6a70")
    b += woman(1510, gy - 50, .8, dress="#5a3a6a", flip=-1, arms=((-20, -118), (-28, -98)), hemw=72)
    b += rect(0, 700, 1600, 8, "#ffffff", 'opacity="0"')
    b += vignette() + bottom_calm()
    return d, b

# ---------------------------------------------------------------- 10 boudoir
def tafaeva_boudoir():
    d, b = room_base("#1c1a2c", "#2c2438", 680, "#2a1c1e", "#2a2030")
    b += rect(0, 0, 1600, 680, "#2c2438")
    for x in range(0, 1600, 90): b += rect(x, 0, 2, 680, "#34283e")
    # window left with snow, lit windows opposite
    b += rect(100, 70, 330, 570, "#12182a") + rect(100, 70, 330, 570, "none", 'stroke="#c8b898" stroke-width="14"') + rect(264, 70, 12, 570, "#c8b898")
    b += "".join(rect(120 + i * 100, 100 + j * 84, 46, 60, GOLD if (i * 2 + j) % 4 == 1 else "#1a2038") for i in range(3) for j in range(3)) if False else ""
    b += rect(115, 330, 300, 300, "#0e1220") + "".join(rect(128 + i * 94, 350 + j * 90, 44, 58, GOLD if (i + j * 2) % 3 == 0 else "#1a2038", 'opacity=".95"') for i in range(3) for j in range(3))
    r = R(10)
    for i in range(90): b += f'<circle cx="{r.randint(105,425)}" cy="{r.randint(80,635)}" r="{r.uniform(2,5):.1f}" fill="#fff" opacity="{r.uniform(.5,.95):.2f}"/>'
    b += f'<path d="M110 90 Q180 300 105 640 L170 640 Q210 340 160 90 Z" fill="#4a2a3a" opacity=".9"/>'
    # clock on wall centre
    b += f'<g transform="translate(640 150)"><circle r="46" fill="{PAPER}" stroke="#6a4a2a" stroke-width="10"/><path d="M0 0 L0 -32 M0 0 L20 10" stroke="#1a1010" stroke-width="4"/><path d="M0 46 L0 130" stroke="#6a4a2a" stroke-width="3"/><circle cx="0" cy="140" r="14" fill="#c8a050"/></g>'
    b += '<g transform="translate(-110 0)">'
    # piano centre-left
    b += rect(520, 480, 330, 40, "#1a1214") + rect(520, 520, 330, 14, "#e8e0cc") + "".join(rect(522 + i * 22, 520, 2, 14, "#1a1214") for i in range(14)) + rect(530, 534, 14, 150, "#1a1214") + rect(826, 534, 14, 150, "#1a1214") + rect(560, 400, 250, 82, "#1a1214")
    b += rect(560, 440, 200, 40, "#e8dcc0") if False else ""
    b += '</g>'
    # fireplace right
    b += rect(1050, 250, 400, 430, "#3a2a34") + rect(1030, 230, 440, 34, "#5a4448") + rect(1120, 400, 260, 280, "#0a0608")
    d2, g1 = rg("bf", 1250, 600, 640, "#f08a2a", .5); d += d2; b += g1
    d3, g2 = rg("bf2", 1250, 640, 250, "#f4d27a", .8); d += d3; b += g2
    b += f'<path d="M1170 680 Q1180 600 1210 570 Q1230 610 1250 560 Q1280 520 1290 590 Q1320 600 1330 680 Z" fill="#e8742a"/><path d="M1200 680 Q1220 630 1250 620 Q1280 640 1290 680 Z" fill="{GOLD}"/>'
    b += f'<rect x="1220" y="190" width="60" height="40" fill="#c8a050"/><rect x="1200" y="220" width="100" height="10" fill="#c8a050"/>'
    b += '<g transform="translate(90 0)">'
    # sofa and shawl
    b += rect(520, 600, 380, 100, "#5a3a5a") if False else ""
    b += rect(560, 590, 360, 120, "#6a3a54") + rect(560, 520, 360, 90, "#7a4a64") + rect(545, 560, 40, 150, "#6a3a54") + rect(895, 560, 40, 150, "#6a3a54")
    b += f'<path d="M620 530 Q700 600 780 540 L820 640 Q720 700 640 650 Z" fill="#c8a050" opacity=".9"/>'
    b += '</g>'
    # woman at fireplace
    b += woman(1060, 790, 1.45, dress="#e4d8cc", flip=-1, arms=((-20, -120), (-30, -100)), hair="#3a2418", hemw=90, skin=PALE)
    # young man at window
    b += man(380, 790, 1.4, coat="#14141c", flip=1, arms=((-20, -100), (20, -120)), whisk=False, hair="#8a6a3a")
    b += vignette() + bottom_calm()
    return d, b

# ---------------------------------------------------------------- 11 river
def river_fishing():
    d, b = sky("#a8c8e0", "#f0e4c0")
    r = R(11)
    b += '<circle cx="1300" cy="140" r="64" fill="#fff6d0" opacity=".85"/>'
    for cx, cy, w in ((300, 120, 140), (700, 180, 110), (1000, 100, 160)): b += f'<ellipse cx="{cx}" cy="{cy}" rx="{w}" ry="26" fill="#fff" opacity=".7"/><ellipse cx="{cx+50}" cy="{cy-14}" rx="{w*.6}" ry="22" fill="#fff" opacity=".7"/>'
    # far bank
    b += '<path d="M0 360 Q300 320 700 350 T1600 340 L1600 440 L0 440 Z" fill="#7a9a60"/>'
    for x in range(0, 1650, 100):
        h = r.randint(90, 160)
        b += f'<ellipse cx="{x}" cy="{360-h*.2}" rx="{r.randint(60,90)}" ry="{h*.5}" fill="{r.choice(["#5c7048","#6d8456","#4e6440"])}"/>'
    # river
    b += rect(0, 430, 1600, 270, "#6a9ab4") + '<path d="M0 440 L1600 440" stroke="#9ac0d4" stroke-width="3"/>'
    for i in range(36):
        x = r.randint(0, 1600); y = r.randint(450, 680); b += f'<path d="M{x} {y} q30 -8 60 0" stroke="#d8ecf4" stroke-width="3" fill="none" opacity=".6"/>'
    b += '<path d="M0 480 Q400 450 800 490 T1600 480" stroke="#fff" stroke-width="8" opacity=".12" fill="none"/>'
    # willow drooping on far bank
    for wx in (1180, 1480):
        b += f'<rect x="{wx}" y="260" width="14" height="140" fill="#4a3a2a"/>' + "".join(f'<path d="M{wx+7} 280 Q{wx+7+dx*1.5} 330 {wx+7+dx} 420" stroke="#6d8456" stroke-width="5" fill="none"/>' for dx in range(-90, 100, 14))
    # near bank
    b += '<path d="M0 640 Q300 610 700 640 T1600 625 L1600 900 L0 900 Z" fill="#6f9054"/><path d="M0 700 Q400 670 900 700 T1600 690 L1600 900 L0 900 Z" fill="#5c7048"/>'
    for i in range(50):
        x = r.randint(0, 1600); y = r.randint(690, 880); b += f'<path d="M{x} {y} l-4 -18 M{x} {y} l6 -16" stroke="#4a6038" stroke-width="3"/>'
    # big willow tree left with young man leaning
    b += f'<path d="M110 760 Q130 520 90 360 L160 360 Q190 520 190 760 Z" fill="#4a3a2a"/>'
    b += '<ellipse cx="130" cy="300" rx="200" ry="110" fill="#5c7048"/>' + "".join(f'<path d="M{130+dx} 330 Q{130+dx*1.2} 450 {130+dx*1.1} 560" stroke="#6d8456" stroke-width="5" fill="none"/>' for dx in range(-190, 200, 16))
    b += man(235, 790, 1.15, coat="#4a5a7a", flip=-1, arms=((-26, -90), (26, -100)), whisk=False, hair="#8a6a3a", hat=None)
    # angler seated in leather cap, with rods
    b += f'<rect x="450" y="760" width="70" height="8" fill="#3a2418"/>' 
    b += sman(500, 758, 1.15, coat="#5a4a30", flip=1, slump=6, arms=((50, -50), (70, -70)), trou="#3a3020", hair="#aaa", thigh=46, shin=50)
    b += f'<path d="M486 622 Q498 592 526 600 L532 622 Z" fill="#6a4a2a"/>'
    for i, (ex, ey) in enumerate(((880, 330), (1000, 380), (960, 440), (780, 300))):
        b += f'<path d="M{540+i*18} 720 L{ex} {ey}" stroke="#4a3418" stroke-width="3"/><path d="M{ex} {ey} L{ex+8} 585" stroke="#e8e0d0" stroke-width="1.5" opacity=".7"/>'
    b += f'<g stroke="#4a3418" stroke-width="4"><path d="M440 790 L560 700"/></g>'
    # pike thrashing
    b += '<ellipse cx="840" cy="600" rx="90" ry="14" fill="#fff" opacity=".5"/>'
    b += f'<path d="M740 560 Q800 470 880 520 Q930 540 960 500 L970 530 L950 560 Q890 580 840 590 Q780 600 740 560 Z" fill="#6a8a50"/><path d="M800 500 Q830 480 870 515" fill="#8aa868" stroke="none"/><circle cx="772" cy="548" r="4" fill="#1a1a10"/><path d="M880 520 L900 480 L920 520 Z" fill="#4a6a38"/>'
    b += "".join(f'<path d="M{x} 600 q10 -40 -8 -64" stroke="#fff" stroke-width="5" fill="none" opacity=".8" stroke-linecap="round"/>' for x in (740, 790, 900, 950)) + "".join(f'<circle cx="{x}" cy="{y}" r="5" fill="#fff" opacity=".8"/>' for x, y in ((720, 520), (800, 440), (940, 450), (990, 500), (860, 430)))
    # girl with parasol and father behind
    b += man(1290, 800, 1.1, coat="#6a5a46", flip=-1, arms=((-20, -100), (-26, -120)), hair="#cfcfcf", whisk=True, hat="#e8d8b8", hem=-70)
    b += woman(1150, 820, 1.28, dress="#e8ecf0", flip=1, arms=((22, -130), (26, -200)), hair="#3a2418", hemw=88)
    b += f'<path d="M1100 {820-1.28*240} Q1176 {820-1.28*300} 1252 {820-1.28*240} Z" fill="#c4432e"/><path d="M1176 {820-1.28*272} L1176 {820-1.28*200}" stroke="#4a3418" stroke-width="4"/>'
    b += bottom_calm("#3a5030", .3)
    return d, b

def uncle_drawing_room(): return drawing_room()

if __name__ == "__main__":
    for name in ("dacha_courtyard_riders stair_porter uncle_study_night supper_table corridor_door uncle_drawing_room dining_table alexander_fireplace tafaeva_salon tafaeva_boudoir river_fishing").split():
        save(name, globals()[name]())
        print("ok", name)
