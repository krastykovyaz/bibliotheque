#!/usr/bin/env python3
"""Illustrations and covers for "Ruslan and Ludmila" as SVG, same flat style as the other books.
Palette: deep fairy-tale night (teal and indigo), gold lamp light, Ruslan's crimson cloak, Ludmila's blue sarafan, the wizard's plum, bone white beards.
Faceless figures except the Head and the dwarf.  Run in this folder: python3 make_art_ruslan_and_ludmila.py"""
import random, math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "poor-folk"))
import make_art as _pf          # helpers (svg, sky, stars, lamp)
svg, sky, stars = _pf.svg, _pf.sky, _pf.stars
PAPER, GOLD = _pf.PAPER, _pf.GOLD
OUT = "art"; os.makedirs(OUT, exist_ok=True)
NIGHT, TEAL, FOREST, MOSS = "#0f1a2b", "#1f4a4a", "#14302c", "#2d5a45"
CRIM, SAPH, PLUM, SKIN, IRON, BONE = "#b3342f", "#3a5fa8", "#4b2c5e", "#d9b48f", "#8791a8", "#ece8f0"
STONE, WOOD, DWOOD, SNOW = "#59607a", "#5a3a2c", "#3a2420", "#e6ecf8"


def R(s): return random.Random(s)
def ground(y, col, dark=None, wave=24): return f'<rect y="{y}" width="1600" height="{900-y}" fill="{col}"/><path d="M0 {y+4} Q400 {y-wave} 900 {y+4} T1600 {y} L1600 {y+60} L0 {y+60} Z" fill="{dark or col}" opacity=".7"/>'
def moon(x, y, r=70): return f'<circle cx="{x}" cy="{y}" r="{r*2.4}" fill="#f4f0c8" opacity=".08"/><circle cx="{x}" cy="{y}" r="{r*1.5}" fill="#f4f0c8" opacity=".12"/><circle cx="{x}" cy="{y}" r="{r}" fill="#f6f1d2"/>'
def glow(x, y, r=300, a=.22, c=GOLD): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" opacity="{a*.55}"/><circle cx="{x}" cy="{y}" r="{r*.5}" fill="{c}" opacity="{a}"/>'
def fog(y, h, col="#aebfd0", op=.18): return f'<rect y="{y}" width="1600" height="{h}" fill="{col}" opacity="{op}"/>'
def ridge(y, col, seed, amp=90, n=8):
    r = R(seed); pts = [(i * 1600 / n, y - r.uniform(0, amp)) for i in range(n + 1)]
    d = f"M0 900 L0 {pts[0][1]:.0f} " + " ".join(f"L{x:.0f} {yy:.0f}" for x, yy in pts) + " L1600 900 Z"
    return f'<path d="{d}" fill="{col}"/>'
def pine(x, y, h=300, col=FOREST):
    w = h * .38; g = f'<rect x="{x-6}" y="{y-h*.2}" width="12" height="{h*.2}" fill="#2a1d18"/>'
    for i in range(4): g += f'<polygon points="{x},{y-h*(.28+i*.2)-h*.34} {x-w*(1-i*.17)},{y-h*(.2+i*.18)} {x+w*(1-i*.17)},{y-h*(.2+i*.18)}" fill="{col}"/>'
    return g
def forest(seed, y, n, col=FOREST, hmin=200, hmax=380, x0=0, x1=1600):
    r = R(seed); return "".join(pine(r.uniform(x0, x1), y + r.uniform(0, 40), r.uniform(hmin, hmax), col) for _ in range(n))
def oak(x, y, s=1.0, col=MOSS, trunk="#3a2a1e"):
    g = f'<g transform="translate({x} {y}) scale({s})"><path d="M-34 0 Q-26 -140 -14 -230 L14 -230 Q26 -140 34 0 Z" fill="{trunk}"/>'
    for cx, cy, r in ((0, -300, 130), (-110, -250, 90), (110, -250, 92), (-50, -380, 90), (60, -370, 88)): g += f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{col}"/>'
    return g + '</g>'
def horse(x, y, s=1.0, col="#2b2320", flip=False, mane="#e8e0d0"):
    f = -1 if flip else 1
    g = f'<g transform="translate({x} {y}) scale({s*f} {s})" fill="{col}"><ellipse cx="0" cy="-135" rx="100" ry="46"/><path d="M70 -160 L118 -250 L168 -236 L186 -196 L150 -190 L120 -166 L100 -110 Z"/><path d="M118 -250 L112 -274 L130 -258 Z"/>'
    g += "".join(f'<rect x="{lx}" y="-110" width="15" height="110"/>' for lx in (-78, -52, 60, 86))
    g += f'<path d="M-96 -150 Q-160 -130 -146 -50 Q-126 -110 -96 -116 Z"/><path d="M80 -170 Q96 -250 116 -262 L126 -250 Q104 -230 100 -150Z" fill="{mane}" opacity=".85"/></g>'
    return g
def rider(x, y, s=1.0, flip=False, cloak=CRIM, col="#2b2320", spear=True, mane="#e8e0d0"):
    f = -1 if flip else 1
    g = horse(x, y, s, col, flip, mane) + f'<g transform="translate({x} {y}) scale({s*f} {s})"><path d="M-14 -176 L-84 -88 L-30 -112 Z" fill="{cloak}"/>'
    g += f'<path d="M-24 -178 L-16 -262 Q8 -274 30 -260 L32 -178 Z" fill="{IRON}"/><circle cx="6" cy="-284" r="17" fill="{SKIN}"/><path d="M-12 -288 Q6 -322 24 -288 L6 -334 Z" fill="#b5bfd2"/>'
    if spear: g += '<rect x="26" y="-430" width="6" height="330" fill="#4a3a2e" transform="rotate(8 26 -260)"/><path d="M20 -430 L34 -430 L27 -462Z" fill="#d0d8e6" transform="rotate(8 26 -260)"/>'
    return g + '</g>'
def man(x, y, s=1.0, cloak=CRIM, mail=IRON, helm=True, flip=False, hair="#4a3322", skin=SKIN):
    f = -1 if flip else 1
    g = f'<g transform="translate({x} {y}) scale({s*f} {s})"><rect x="-17" y="-48" width="13" height="48" fill="#241a1a"/><rect x="4" y="-48" width="13" height="48" fill="#241a1a"/>'
    g += f'<path d="M-16 -112 L-40 -20 L40 -20 L16 -112Z" fill="{cloak}"/><path d="M-22 -50 L-16 -128 Q0 -138 18 -128 L24 -50Z" fill="{mail}"/><circle cx="0" cy="-148" r="17" fill="{skin}"/>'
    g += (f'<path d="M-18 -152 Q0 -188 18 -152 L0 -194Z" fill="#b5bfd2"/>' if helm else f'<path d="M-18 -150 Q0 -176 18 -150 L18 -160 Q0 -180 -18 -160Z" fill="{hair}"/>')
    return g + '</g>'
def lady(x, y, s=1.0, dress=SAPH, hair="#7a4a22", crown=True, flip=False, veil=None):
    f = -1 if flip else 1
    g = f'<g transform="translate({x} {y}) scale({s*f} {s})"><path d="M-14 -126 L-52 0 L52 0 L14 -126 Z" fill="{dress}"/><path d="M-14 -126 L14 -126 L10 -170 L-10 -170Z" fill="{dress}"/><rect x="-18" y="-128" width="36" height="8" fill="{GOLD}"/>'
    g += f'<circle cx="0" cy="-188" r="18" fill="{SKIN}"/><path d="M-18 -190 Q0 -214 18 -190 Q22 -150 12 -90 L6 -92 Q10 -150 -4 -184Z" fill="{hair}"/>'
    if crown: g += f'<path d="M-16 -200 L-12 -224 L-4 -208 L0 -228 L4 -208 L12 -224 L16 -200Z" fill="{GOLD}"/>'
    if veil: g += f'<path d="M-18 -196 L-40 -40 L40 -40 L18 -196Z" fill="{veil}" opacity=".35"/>'
    return g + '</g>'
def elder(x, y, s=1.0, robe="#5f6a8c", beard=BONE, flip=False, staff=True):
    f = -1 if flip else 1
    g = f'<g transform="translate({x} {y}) scale({s*f} {s})"><path d="M-18 -130 L-58 0 L58 0 L18 -130 Z" fill="{robe}"/><circle cx="0" cy="-160" r="19" fill="{SKIN}"/><path d="M-19 -164 Q0 -196 19 -164 L22 -150 L-22 -150Z" fill="{beard}"/>'
    g += f'<path d="M-15 -150 Q0 -140 15 -150 L10 -78 Q0 -60 -10 -78Z" fill="{beard}"/>'
    if staff: g += '<rect x="40" y="-200" width="7" height="200" fill="#4a3a2e"/>'
    return g + '</g>'
def hag(x, y, s=1.0, flip=False):
    f = -1 if flip else 1
    return (f'<g transform="translate({x} {y}) scale({s*f} {s})"><path d="M-40 0 Q-52 -90 -20 -126 Q10 -150 40 -110 L48 0Z" fill="#3a2f3e"/><path d="M-10 -128 Q-20 -160 6 -168 Q34 -166 36 -136 Q16 -116 -10 -128Z" fill="#53485a"/>'
            f'<circle cx="14" cy="-148" r="15" fill="#c8a98a"/><path d="M26 -148 L38 -142 L27 -140Z" fill="#c8a98a"/><path d="M0 -156 Q14 -172 30 -158 L26 -150 Q14 -160 4 -150Z" fill="#9a94a0"/><rect x="50" y="-150" width="6" height="150" fill="#4a3a2e"/></g>')
def dwarf(x, y, s=1.0, beard_len=0, cap=True, flip=False):
    f = -1 if flip else 1
    g = f'<g transform="translate({x} {y}) scale({s*f} {s})"><path d="M-22 -58 L-30 0 L30 0 L22 -58 Q0 -66 -22 -58Z" fill="{PLUM}"/><circle cx="0" cy="-78" r="17" fill="#cfae92"/><circle cx="-6" cy="-80" r="2" fill="#1a1020"/><circle cx="7" cy="-80" r="2" fill="#1a1020"/>'
    if cap: g += f'<path d="M-18 -86 L-12 -128 Q0 -136 12 -128 L18 -86Z" fill="#7a3a6a"/><rect x="-20" y="-90" width="40" height="8" fill="{GOLD}"/>'
    if beard_len: g += f'<path d="M-14 -70 Q-30 {-30+beard_len*.3} -16 {beard_len*.25} L{40+beard_len*.5} {beard_len*.2} Q{20+beard_len*.4} -20 14 -70Z" fill="{BONE}"/>'
    return g + '</g>'
def headgiant(x, y, s=1.0, eyes_open=False, mouth=False, flip=False):
    f = -1 if flip else 1
    g = f'<g transform="translate({x} {y}) scale({s*f} {s})"><path d="M-260 0 Q-250 -300 0 -330 Q250 -300 260 0 Z" fill="#7d8a86"/><path d="M-240 -190 Q0 -420 240 -190 L240 -230 Q0 -480 -240 -230 Z" fill="#8f97ab"/>'
    for i, dx in enumerate((-150, -90, -30, 30, 90, 150)): g += f'<path d="M{dx} -330 Q{dx+14} -420 {dx+40} -480 Q{dx+30} -400 {dx+26} -330Z" fill="{["#c44", "#e8e0d0"][i%2]}" opacity=".9"/>'
    g += '<path d="M-200 -200 Q-120 -230 -60 -200 L-70 -170 Q-120 -190 -190 -170Z" fill="#3a3d48"/><path d="M60 -200 Q120 -230 200 -200 L190 -170 Q120 -190 70 -170Z" fill="#3a3d48"/>'
    if eyes_open: g += '<ellipse cx="-125" cy="-168" rx="40" ry="26" fill="#f4efe0"/><circle cx="-118" cy="-166" r="14" fill="#15181f"/><ellipse cx="130" cy="-168" rx="40" ry="26" fill="#f4efe0"/><circle cx="124" cy="-166" r="14" fill="#15181f"/>'
    else: g += '<path d="M-165 -166 Q-125 -146 -85 -166" stroke="#15181f" stroke-width="9" fill="none"/><path d="M85 -166 Q125 -146 165 -166" stroke="#15181f" stroke-width="9" fill="none"/>'
    g += '<path d="M-24 -170 Q-50 -90 -30 -80 L30 -80 Q50 -90 24 -170Z" fill="#6c7a76"/><ellipse cx="-22" cy="-78" rx="14" ry="9" fill="#2a2e34"/><ellipse cx="22" cy="-78" rx="14" ry="9" fill="#2a2e34"/>'
    g += (f'<ellipse cx="0" cy="-30" rx="110" ry="46" fill="#40161c"/><path d="M-90 -44 L90 -44" stroke="#e8e0d0" stroke-width="12"/><path d="M0 -26 Q40 -10 70 -34 L70 -20 Q30 10 0 -6Z" fill="#c4525a"/>' if mouth else '<path d="M-100 -36 Q0 -10 100 -36" stroke="#2a2e34" stroke-width="14" fill="none"/>')
    return g + '</g>'
def castle(x, y, w=260, h=380, col="#4a4660", roof="#7a3a52", lit=True):
    g = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{col}"/>'
    g += "".join(f'<rect x="{x+i*w/5}" y="{y-26}" width="{w/9}" height="30" fill="{col}"/>' for i in range(5))
    g += f'<polygon points="{x-16},{y} {x+w/2},{y-170} {x+w+16},{y}" fill="{roof}"/>'
    g += "".join(f'<rect x="{x+w/2-14+dx}" y="{y+50+dy}" width="28" height="52" rx="14" fill="{GOLD if lit else "#222a40"}"/>' for dx, dy in ((0, 0), (0, 120), (0, 240)) if dy + 100 < h)
    return g
def hut_hen(x, y, s=1.0):
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-70" y="-190" width="140" height="110" fill="#6a4a30"/><polygon points="-86,-190 0,-270 86,-190" fill="#3a2a1e"/><path d="M-30 -80 L-34 0 M-30 -80 L-8 -10 M30 -80 L34 0 M30 -80 L8 -10" stroke="#c9a02a" stroke-width="9" fill="none"/>'
            f'<path d="M-34 0 l-14 6 m14 -6 l-6 10 M34 0 l14 6 m-14 -6 l6 10" stroke="#c9a02a" stroke-width="6"/></g>')
def cat(x, y, s=1.0):
    return (f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="0" cy="-22" rx="34" ry="20" fill="#1a1a22"/><circle cx="30" cy="-40" r="16" fill="#1a1a22"/><path d="M22 -54 L24 -70 L32 -56Z M34 -56 L42 -70 L42 -50Z" fill="#1a1a22"/>'
            f'<path d="M-32 -26 Q-62 -50 -50 -80" stroke="#1a1a22" stroke-width="8" fill="none"/><circle cx="26" cy="-42" r="3" fill="{GOLD}"/><circle cx="36" cy="-42" r="3" fill="{GOLD}"/></g>')
def figures(seed, n, y, x0, x1, s=.7, cols=("#2a2438", "#3a2a30", "#2a3040")):
    r = R(seed); return "".join(man(r.uniform(x0, x1), y + r.uniform(-10, 40), s * r.uniform(.8, 1.1), r.choice(cols), "#555d78", helm=False) for _ in range(n))
def hall(col1="#2a1d24", col2="#4a2f30", floor="#3a2a28"):
    d, b = sky(col1, col2)
    b += f'<rect y="640" width="1600" height="260" fill="{floor}"/>'
    for x in (120, 520, 920, 1320): b += f'<rect x="{x}" y="120" width="70" height="520" fill="#5c3a34"/><rect x="{x-14}" y="110" width="98" height="30" fill="#7a5040"/>'
    for x in (300, 700, 1100): b += f'<rect x="{x}" y="200" width="120" height="200" rx="60" fill="#10162a"/><path d="M{x} 400 L{x+120} 400" stroke="#6a4a3a" stroke-width="8"/>'
    return d, b
def table(y=640, x0=200, x1=1400, col=WOOD): return f'<rect x="{x0}" y="{y}" width="{x1-x0}" height="28" fill="{col}"/><rect x="{x0+40}" y="{y+28}" width="22" height="{900-y-28}" fill="{DWOOD}"/><rect x="{x1-62}" y="{y+28}" width="22" height="{900-y-28}" fill="{DWOOD}"/>'
def cup(x, y, s=1.0, col=GOLD): return f'<path d="M{x-14*s} {y-30*s} L{x+14*s} {y-30*s} L{x+9*s} {y} L{x-9*s} {y}Z" fill="{col}"/>'
def clipdef(i, x, y, w, h, rx=0): return f'<clipPath id="{i}"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}"/></clipPath>'
def candle(x, y, h=90):
    return f'<rect x="{x-11}" y="{y-h}" width="22" height="{h}" fill="{PAPER}"/><path d="M{x} {y-h-34} q-14 22 0 32 q14 -10 0 -32" fill="{GOLD}"/>'
def flakes(r, n, op=.8): return "".join(f'<circle cx="{r.randint(0,1600)}" cy="{r.randint(0,900)}" r="{r.uniform(2,5):.1f}" fill="#fff" opacity="{op}"/>' for _ in range(n))


# =============================================================== Canto I
def a1_oak():
    d, b = sky("#0e1d33", "#2e5a63"); r = R(1); b += stars(r, 60, 1600, 300) + moon(1280, 170, 60)
    b += f'<rect y="560" width="1600" height="340" fill="#1a4a5a"/>' + "".join(f'<path d="M{x} {y} q30 -12 60 0" stroke="#7fb0bd" stroke-width="4" fill="none" opacity=".5"/>' for x, y in ((1000, 620), (1180, 660), (1340, 600), (1460, 700), (1120, 740)))
    b += '<path d="M0 640 Q300 560 700 600 Q900 620 1000 900 L0 900Z" fill="#294a2c"/><path d="M0 700 Q300 640 640 690 L700 900 L0 900Z" fill="#1d3a22"/>'
    b += oak(520, 690, 1.45, "#2f6a3c") + f'<path d="M420 520 Q520 560 620 520 Q540 500 470 560 Q540 590 640 540" stroke="{GOLD}" stroke-width="9" fill="none"/>' + cat(610, 530, 1.1)
    b += hut_hen(180, 700, .8) + f'<g transform="translate(400 330)"><ellipse cx="0" cy="0" rx="14" ry="30" fill="#6fbfa4"/><circle cx="0" cy="-42" r="15" fill="{SKIN}"/><path d="M-14 -46 Q0 -70 14 -46 L20 20 Q0 -10 -20 20Z" fill="#4fa88c" opacity=".7"/><path d="M-4 30 Q-20 70 6 80 Q30 66 6 30Z" fill="#6fbfa4"/></g>'
    b += f'<path d="M1050 560 Q1250 520 1500 560" stroke="#a8c8cc" stroke-width="3" opacity=".4" fill="none"/>' + man(1100, 640, .5, "#c9a02a", "#8a96ad") * 0 + "".join(man(1060 + i * 50, 600 + (i % 2) * 20, .32, CRIM, "#9aa6bf") for i in range(5))
    return svg(b, d)


def a1_feast():
    d, b = hall(); b += table(640, 120, 1480) + "".join(cup(x, 640, 1, GOLD) for x in range(220, 1400, 130))
    b += f'<rect x="640" y="380" width="330" height="26" fill="#7a5040"/><rect x="760" y="410" width="90" height="230" fill="#8a1f2a"/>' + man(805, 640, 1.35, "#7a1f2a", "#c9a02a", helm=False, hair="#d8d0c0") + glow(805, 470, 360, .18)
    b += lady(1000, 640, 1.15, SAPH) + man(1110, 640, 1.2, CRIM, IRON, helm=False)
    for x, c in ((180, "#4a3a58"), (300, "#2a4a3a"), (420, "#5a3a2a")): b += man(x, 670, 1.15, c, "#5a6580", helm=False)
    b += f'<g transform="translate(1380 660)"><rect x="-6" y="-170" width="12" height="170" fill="#5a3a2c"/><path d="M-60 -180 Q0 -250 60 -180 L48 -110 L-48 -110Z" fill="#c9a02a"/><path d="M-30 -170 H30" stroke="#6a3a10" stroke-width="3"/></g>'
    b += "".join(figures(s, 4, 700, x0, x0 + 300, .85) for s, x0 in ((5, 90), (6, 1100)))
    return svg(b, d)


def a1_bedchamber():
    d, b = sky("#0a0c18", "#1a1830"); b += f'<rect y="650" width="1600" height="250" fill="#1c1622"/>'
    b += f'<rect x="420" y="430" width="640" height="250" rx="16" fill="#6b2a3a"/><rect x="420" y="400" width="640" height="48" fill="#8a3a4a"/><rect x="400" y="300" width="22" height="400" fill="{DWOOD}"/><rect x="1058" y="300" width="22" height="400" fill="{DWOOD}"/><path d="M400 300 H1080 L1040 360 H440Z" fill="#7a2a3a"/>'
    b += f'<ellipse cx="740" cy="430" rx="190" ry="40" fill="#e8dcc4"/>' + lady(660, 450, 1.05, "#e8e0f0", crown=False) + man(850, 680, 1.35, CRIM, IRON, helm=False)
    b += f'<path d="M1180 700 Q1300 520 1180 360 Q1100 260 1240 120 Q1350 40 1450 70 Q1300 160 1360 280 Q1440 440 1320 560 Q1260 700 1380 780 Z" fill="#05050c" opacity=".92"/>'
    b += '<path d="M1180 100 L1250 300 L1210 300 L1300 560" stroke="#fff6a0" stroke-width="10" fill="none" opacity=".9"/><path d="M1180 100 L1250 300 L1210 300 L1300 560" stroke="#fff" stroke-width="3" fill="none"/>' + candle(280, 650, 80) + glow(280, 520, 240, .1)
    return svg(b, d)


def a1_hall():
    d, b = hall("#241820", "#3a2a2a"); b += f'<rect x="640" y="440" width="320" height="30" fill="#7a5040"/><rect x="740" y="470" width="120" height="180" fill="#8a1f2a"/>' + man(800, 640, 1.7, "#7a1f2a", "#c9a02a", helm=False, hair="#d8d0c0")
    b += glow(800, 520, 400, .14) + "".join(man(x, 780, 1.15, c, IRON, helm=True) for x, c in ((360, CRIM), (520, "#2a5a8a"), (1060, "#2a6a4a"), (1220, "#7a4a9a")))
    b += figures(7, 6, 700, 120, 440, .8) + figures(8, 6, 700, 1160, 1480, .8)
    return svg(b, d)


def a1_crossroads():
    d, b = sky("#2a2848", "#d98a5a"); r = R(3); b += stars(r, 24, 1600, 200)
    b += ridge(520, "#2a2a44", 4, 70) + ground(600, "#2c4a34", "#1f3a28") + '<path d="M780 900 L820 600 M820 900 L880 600" stroke="#c9a878" stroke-width="40" opacity=".5"/>'
    b += '<path d="M0 820 Q400 680 820 640 Q1200 680 1600 790 L1600 860 Q1200 740 820 700 Q400 760 0 880Z" fill="#b99870" opacity=".75"/><path d="M820 900 L800 640" stroke="#b99870" stroke-width="60" opacity=".8"/>'
    b += rider(460, 760, .9, False, CRIM) + rider(1050, 690, .65, True, "#2a6a4a") + rider(1360, 800, .75, True, "#7a4a9a") + rider(200, 830, .8, False, "#3a4a9a") + f'<path d="M0 0" />'
    b += pine(120, 640, 280, "#143024") + pine(1500, 640, 300, "#143024")
    return svg(b, d)


def a1_cave():
    d, b = sky("#0c0f1c", "#1a1a2a"); b += f'<path d="M0 0 H1600 V900 H0Z" fill="#2a2630"/><path d="M180 900 L180 360 Q800 -80 1420 360 L1420 900Z" fill="#17141c"/>'
    b += f'<path d="M0 900 L0 0 L1600 0 L1600 900 L1500 900 L1500 330 Q800 -190 100 330 L100 900Z" fill="#3a3340"/>'
    b += glow(760, 600, 420, .22) + f'<rect x="560" y="640" width="360" height="26" fill="{WOOD}"/><rect x="600" y="666" width="20" height="200" fill="{DWOOD}"/><rect x="860" y="666" width="20" height="200" fill="{DWOOD}"/>'
    b += f'<rect x="690" y="610" width="130" height="32" fill="#6a2a2a"/><rect x="696" y="606" width="118" height="12" fill="{PAPER}"/>' + candle(600, 640, 60) + elder(700, 800, 1.6)
    b += f'<path d="M0 760 Q300 720 520 800 L520 900 L0 900Z" fill="#241f2a"/>' + man(1180, 860, 1.7, CRIM, IRON, helm=True) + '<path d="M1100 560 L1260 560" stroke="#20202a" stroke-width="0"/>'
    b += '<path d="M1500 0 L1260 900" stroke="#c8d8f0" stroke-width="3" opacity="0"/>'
    return svg(b, d)


def a1_naina_river():
    d, b = sky("#9ac8e8", "#f2e6c0"); b += '<circle cx="1300" cy="140" r="70" fill="#fff4c0"/>' + ridge(430, "#6a9a78", 9, 60) + ridge(520, "#4a7a5a", 10, 50)
    b += ground(560, "#6ea85a", "#58904a") + f'<path d="M0 690 Q500 640 900 700 T1600 690 L1600 800 Q1000 760 600 820 T0 800Z" fill="#6aaed0"/><path d="M0 700 Q500 660 900 715 T1600 705" stroke="#cfeaf4" stroke-width="5" fill="none" opacity=".6"/>'
    b += oak(1380, 640, 1.0, "#3f7a3c") + oak(120, 620, .8, "#3f7a3c")
    b += lady(1000, 700, .95, "#f0e8d8", "#d8b060", crown=False) + f'<path d="M1030 640 q20 -20 40 0 q-20 30 -40 0" stroke="#e86a8a" stroke-width="8" fill="none"/>' + "".join(f'<circle cx="{x}" cy="{y}" r="9" fill="{c}"/>' for x, y, c in ((960, 760, "#f0a0c0"), (1040, 770, "#fff"), (1090, 750, "#f8d060")))
    b += man(440, 700, 1.05, "#c8b8a0", "#8a7a60", helm=False) + '<path d="M470 600 L520 570" stroke="#5a3a2c" stroke-width="8"/>' + "".join(f'<ellipse cx="{x}" cy="{y}" rx="26" ry="14" fill="#f4f0e8"/>' for x, y in ((260, 790), (330, 760), (210, 740)))
    return svg(b, d)


def a1_hag():
    d, b = sky("#150f14", "#2a1a18"); b += f'<rect y="680" width="1600" height="220" fill="#241a14"/>'
    b += f'<path d="M0 0 H1600 V680 H0Z" fill="#2c2018"/>' + "".join(f'<rect x="{x}" y="0" width="12" height="680" fill="#1e140f"/>' for x in range(60, 1600, 180))
    b += f'<path d="M1060 680 L1060 440 Q1300 400 1540 440 L1540 680Z" fill="#4a3a30"/><rect x="1110" y="560" width="380" height="120" fill="#120c0a"/>' + glow(1300, 640, 340, .28, "#ff9a3a")
    b += '<path d="M1150 650 Q1200 560 1240 650 Q1280 540 1330 650 Q1380 580 1420 650Z" fill="#ff9a3a"/><path d="M1180 650 Q1220 600 1250 650Q1290 590 1320 650Z" fill="#ffd060"/>'
    b += f'<ellipse cx="560" cy="640" rx="130" ry="40" fill="#1a1a1a"/><path d="M440 640 Q440 780 560 780 Q680 780 680 640Z" fill="#26262a"/><path d="M520 600 Q500 520 540 480 M580 600 Q560 530 600 470" stroke="#9fd8b8" stroke-width="12" fill="none" opacity=".55"/>'
    b += hag(900, 800, 2.2) + man(250, 800, 1.7, "#6a6a8a", "#5a5a7a", helm=False, hair="#6a5a42", flip=True)
    b += '<path d="M320 700 Q410 680 470 720" stroke="#ffd060" stroke-width="5" opacity=".6" fill="none"/>'
    return svg(b, d)


# =============================================================== Canto II
def a2_ditch():
    d, b = sky("#8aa8c0", "#d8d4c0"); b += ridge(440, "#6a7a68", 11, 50) + ground(500, "#7a7a4a", "#6a6a3a")
    b += '<path d="M0 640 Q400 600 800 660 T1600 640 L1600 860 Q1000 800 600 860 T0 840Z" fill="#4a3a2a"/><path d="M200 700 Q800 640 1400 720 L1400 790 Q800 740 200 770Z" fill="#6a5a3a"/>'
    b += f'<path d="M300 760 Q700 740 1100 770" stroke="#8ab0c8" stroke-width="22" fill="none" opacity=".7"/>' + f'<g transform="translate(760 690) rotate(170)">{man(0, 0, 1.2, "#7a3a8a", IRON, helm=True)}</g>'
    b += horse(1050, 560, 1.0, "#5a3a2a", False) + rider(420, 560, .95, True, "#1a2a5a", "#241a14") + '<path d="M300 300 L260 260 M430 300 L440 250" stroke="#ccd" stroke-width="3" opacity="0"/>'
    b += "".join(f'<ellipse cx="{x}" cy="{y}" rx="34" ry="8" fill="#9ab8c8" opacity=".6"/>' for x, y in ((500, 860), (1200, 850), (900, 880)))
    return svg(b, d)


def a2_woman():
    d, b = sky("#b8c8d8", "#e8e0c8"); b += ridge(500, "#7a8a78", 12, 60) + ground(560, "#8a8a52", "#7a7a42")
    b += '<path d="M0 760 Q500 700 1000 740 T1600 720 L1600 900 L0 900Z" fill="#6a5a3a"/><path d="M0 820 Q600 780 1600 800" stroke="#4a3a28" stroke-width="30" fill="none"/>'
    b += hag(900, 760, 2.0, False) + '<path d="M980 580 L1180 480" stroke="#4a3a2e" stroke-width="9"/>' + man(380, 820, 1.7, "#7a3a8a", "#6a7288", helm=False) + horse(240, 780, .8, "#5a3a2a", False) + f'<path d="M1300 500 L1500 420 L1440 520Z" fill="#fff" opacity="0"/>'
    b += pine(1450, 640, 380, "#2a4a30") + pine(1300, 640, 300, "#2a4a30")
    return svg(b, d)


def a2_river():
    d, b = sky("#242a48", "#c06a4a"); b += moon(1300, 220, 40) + ridge(520, "#2a2a44", 13, 80) + ground(640, "#30463a", "#243628")
    b += '<path d="M0 760 Q600 700 1200 740 T1600 720 L1600 900 L0 900Z" fill="#1c3050"/><path d="M0 790 Q600 740 1600 760" stroke="#6a8ab0" stroke-width="4" opacity=".5" fill="none"/>'
    b += '<path d="M0 640 L1600 640 L1600 700 Q800 660 0 700Z" fill="#3a3a30"/>' + rider(560, 650, 1.05, False, CRIM) + rider(1180, 640, 1.0, True, "#1a2a5a", "#1a1410")
    b += '<path d="M1000 380 L1060 380" stroke="#fff" stroke-width="3"/><path d="M900 500 L1020 470" stroke="#e8e8f0" stroke-width="3"/>' + stars(R(5), 30, 1600, 260)
    return svg(b, d)


def a2_chamber():
    d, b = sky("#3a2448", "#5a3a58"); b += f'<rect y="680" width="1600" height="220" fill="#4a2a38"/>'
    d += clipdef("w2", 760, 120, 460, 460, 230)
    b += f'<rect x="760" y="120" width="460" height="460" rx="230" fill="#aac8e8"/><g clip-path="url(#w2)">' + ridge(500, "#e6ecf8", 14, 40) + "</g>" + f'<rect x="760" y="120" width="460" height="460" rx="230" fill="none" stroke="{GOLD}" stroke-width="16"/><path d="M990 120 V580 M760 350 H1220" stroke="{GOLD}" stroke-width="10"/>'
    b += f'<rect x="60" y="470" width="620" height="230" rx="14" fill="#8a3a6a"/><rect x="60" y="430" width="620" height="60" fill="#c85a8a"/><path d="M60 300 H680 L650 380 H90Z" fill="{GOLD}" opacity=".85"/><rect x="50" y="300" width="20" height="400" fill="{GOLD}"/><rect x="672" y="300" width="20" height="400" fill="{GOLD}"/>'
    b += lady(300, 560, 1.15, "#f0e8f4", crown=False) + lady(1020, 830, 1.35, SAPH) + lady(1160, 840, 1.2, "#c85a8a") + lady(880, 850, 1.2, "#5a9a6a")
    b += "".join(f'<circle cx="{x}" cy="{y}" r="12" fill="{c}"/>' for x, y, c in ((1360, 700, "#f4d27a"), (1400, 640, "#c8a0e8"), (1330, 600, "#f4d27a"))) + '<path d="M1280 520 Q1340 480 1400 520 L1400 700 L1280 700Z" fill="#6a4a6a" opacity=".0"/>' + glow(1380, 720, 220, .18)
    return svg(b, d)


def a2_garden():
    d, b = sky("#6ab0e0", "#f4e4b0"); b += '<circle cx="1320" cy="150" r="70" fill="#fff4c0"/>' + ridge(430, "#7aa88a", 15, 40) + ground(500, "#4a9a58", "#3a8a48")
    b += "".join(f'<g transform="translate({x} 620)"><rect x="-10" y="-210" width="20" height="210" fill="#6a4a2a"/>' + "".join(f'<path d="M0 -210 Q{dx} {-250-dy} {dx*2.2} {-210+dy}" stroke="#2a8a3a" stroke-width="18" fill="none" stroke-linecap="round"/>' for dx, dy in ((-80, 20), (80, 20), (-50, 60), (50, 60))) + '</g>' for x in (140, 1480))
    b += pine(300, 560, 360, "#2a7a46") + pine(1330, 560, 340, "#2a7a46") + f'<rect x="560" y="560" width="500" height="38" fill="#8a8aa0"/><path d="M560 560 L560 700 M1060 560 L1060 700" stroke="#6a6a80" stroke-width="22"/>'
    b += f'<path d="M0 700 Q400 640 800 690 Q1200 740 1600 680 L1600 900 L0 900Z" fill="#6ac0e0"/>' + "".join(f'<path d="M{x} 560 q-30 -120 0 -200 M{x} 560 q30 -120 0 -200" stroke="#fff" stroke-width="5" fill="none" opacity=".8"/>' for x in (240, 1400))
    b += f'<path d="M560 556 Q810 400 1060 556" stroke="#6a6a80" stroke-width="22" fill="none"/>' + lady(810, 530, .78, SAPH) + '<circle cx="800" cy="300" r="0"/>'
    b += '<g transform="translate(560 880)"><path d="M0 0 Q40 -70 0 -150 Q-40 -70 0 0Z" fill="#e8e8f0"/><rect x="-26" y="-20" width="52" height="20" fill="#9a9ab0"/></g>'
    return svg(b, d)


def a2_dwarf_night():
    d, b = sky("#07070f", "#1a1424"); b += f'<rect y="660" width="1600" height="240" fill="#1a1220"/>' + f'<rect x="70" y="400" width="500" height="260" rx="14" fill="#6b2a5a"/><rect x="70" y="360" width="500" height="50" fill="#9a4a7a"/>'
    b += lady(210, 470, 1.4, "#e8e0f0", crown=False) + glow(1000, 500, 420, .1, "#ffd060")
    for i in range(6):
        x = 640 + i * 150; b += man(x, 760 + (i % 2) * 20, 1.0, "#10101a", "#1a1a26", helm=False, hair="#0a0a10", skin="#2a1a18") + f'<path d="M{x-4} 650 L{x+60} 590" stroke="#e8e8f4" stroke-width="7"/>'
    b += f'<path d="M640 820 L1500 820 L1480 860 L660 860Z" fill="{BONE}"/>' + dwarf(1300, 790, 1.7, 0, True) + '<path d="M1230 660 Q1260 760 1180 810" stroke="#ece8f0" stroke-width="22" fill="none"/>'
    return svg(b, d)


def a2_duel():
    d, b = sky("#05060f", "#1a2040"); b += stars(R(6), 60, 1600, 360) + moon(240, 160, 66) + ridge(560, "#0a0e1c", 16, 70) + ground(640, "#0e1a1a", "#08121a")
    b += '<path d="M600 640 Q1000 600 1600 660 L1600 900 L600 900Z" fill="#12284a"/><path d="M660 700 Q1000 670 1500 720" stroke="#6a8ab8" stroke-width="3" opacity=".5" fill="none"/>'
    b += rider(520, 700, 1.15, True, CRIM) + f'<g transform="translate(560 270) rotate(-8)">{man(0, 0, 1.2, "#1a2a5a", IRON, helm=True)}</g>' + '<path d="M300 560 q60 -40 160 -20" stroke="#ccd" stroke-width="3" opacity="0"/>'
    b += "".join(f'<circle cx="{x}" cy="{y}" r="10" fill="#e8f0ff" opacity=".6"/>' for x, y in ((1050, 760), (1120, 790), (1000, 810)))
    return svg(b, d)


# =============================================================== Canto III
def a3_morning():
    d, b = sky("#c8d4e8", "#e4d0c0"); d += clipdef("w3", 900, 80, 520, 460, 260); b += f'<rect y="620" width="1600" height="280" fill="#6a5a68"/>' + f'<rect x="900" y="80" width="520" height="460" rx="260" fill="#cde0f0"/><g clip-path="url(#w3)">' + ridge(380, "#eef2fa", 17, 60) + "</g>" + f'<rect x="900" y="80" width="520" height="460" rx="260" fill="none" stroke="#6a5a68" stroke-width="22"/>'
    b += f'<rect x="120" y="420" width="640" height="230" rx="16" fill="#7a3a6a"/><rect x="120" y="380" width="640" height="52" fill="#a85a8a"/><path d="M120 280 H760 L720 360 H160Z" fill="{GOLD}" opacity=".85"/>' + dwarf(400, 440, 2.1, 340, False)
    b += "".join(man(x, 790, 1.0, "#2a2a3a", "#2a2a3a", helm=False, hair="#0a0a10") for x in (180, 330, 480, 630))
    b += '<g transform="translate(1160 300)"><path d="M-130 20 Q-60 -60 0 -10 Q60 -60 130 20 Q70 -10 0 30 Q-70 -10 -130 20Z" fill="#2a2a44"/><path d="M-20 24 Q-10 90 40 120 Q10 70 24 24Z" fill="#2a2a44"/></g>' + hag(1250, 800, 1.5)
    return svg(b, d)


def a3_cap():
    d, b = sky("#2a2038", "#4a3a5a"); b += f'<rect y="700" width="1600" height="200" fill="#3a2a42"/>'
    b += f'<rect x="760" y="80" width="540" height="620" rx="30" fill="#2a1a3a"/><rect x="790" y="110" width="480" height="560" rx="14" fill="#9ab8d8"/><rect x="790" y="110" width="480" height="560" rx="14" fill="none" stroke="{GOLD}" stroke-width="18"/><path d="M830 190 L900 140 M1000 640 L1230 380" stroke="#fff" stroke-width="8" opacity=".5"/>'
    b += f'<path d="M1020 700 Q1030 300 1030 200" stroke="#fff" stroke-width="0"/>' + lady(480, 840, 1.9, SAPH, "#7a4a22", crown=False)
    b += f'<g transform="translate(470 440)"><path d="M-70 40 Q-60 -40 0 -80 Q60 -40 70 40Z" fill="{PLUM}"/><rect x="-74" y="30" width="148" height="22" fill="{GOLD}"/></g>' + glow(1030, 380, 260, .12, "#ffe8a0")
    b += '<path d="M830 640 Q1030 560 1230 640" stroke="#7a9ab8" stroke-width="4" fill="none" opacity=".5"/>'
    return svg(b, d)


def a3_bones():
    d, b = sky("#e0b890", "#f4e4c0"); b += '<circle cx="1280" cy="260" r="90" fill="#fff0c0" opacity=".9"/>' + ridge(460, "#a08868", 18, 50) + ground(520, "#8a8a52", "#7a7a42")
    r = R(19); b += '<path d="M0 720 Q800 640 1600 730 L1600 900 L0 900Z" fill="#7a7442" opacity=".6"/>'
    for i in range(22):
        x = r.uniform(60, 1540); y = r.uniform(600, 860); b += f'<g transform="translate({x} {y}) rotate({r.randint(0,180)})"><rect width="{r.uniform(40,90)}" height="9" rx="4" fill="{BONE}"/><circle cx="0" cy="4" r="9" fill="{BONE}"/></g>'
    for x, y in ((300, 700), (1100, 760), (1400, 650)): b += f'<g transform="translate({x} {y})"><ellipse cx="0" cy="0" rx="30" ry="34" fill="{BONE}"/><rect x="-16" y="20" width="32" height="18" fill="{BONE}"/><circle cx="-10" cy="-2" r="8" fill="#201810"/><circle cx="10" cy="-2" r="8" fill="#201810"/></g>'
    b += f'<ellipse cx="760" cy="780" rx="90" ry="60" fill="#8a7a40"/><ellipse cx="760" cy="780" rx="60" ry="40" fill="#a89a58"/><path d="M1180 820 L1330 600" stroke="#4a3a2e" stroke-width="7"/><path d="M1330 600 L1344 570 L1318 584Z" fill="#c8d0dc"/><path d="M600 760 q-20 -80 10 -140 M640 780 q-10 -60 30 -100" stroke="#2a6a3a" stroke-width="8" fill="none"/>'
    b += rider(1000, 700, 1.05, True, CRIM, spear=False)
    return svg(b, d)


def a3_head_sleep():
    d, b = sky("#07101c", "#1c3040"); b += stars(R(20), 50, 1600, 340) + moon(1320, 170, 62) + ridge(560, "#0a1620", 21, 80) + ground(640, "#16281e", "#0e1c14") + fog(560, 260, "#6a8aa8", .25)
    b += headgiant(740, 800, 1.65, False, False) + "".join(f'<g transform="translate({x} {y})"><path d="M0 0 Q-40 -30 -70 0 Q-30 -10 0 0 Q30 -10 70 0 Q40 -30 0 0Z" fill="#c8c0b0"/></g>' for x, y in ((1020, 160), (1100, 260), (950, 90), (1180, 130))) + rider(1360, 840, .55, True, CRIM)
    b += '<path d="M200 700 q60 -20 110 -10" stroke="#9ab0c8" stroke-width="3" opacity=".3" fill="none"/>'
    return svg(b, d)


def a3_head_fight():
    d, b = sky("#1a2030", "#3a4a58"); b += f'<rect y="640" width="1600" height="260" fill="#2a3a30"/>' + headgiant(420, 790, 1.5, True, True)
    b += "".join(f'<path d="M{760+i*70} {560+(i%3)*40} Q{1000+i*30} {600+(i%3)*40} {1300} {640+(i%2)*60}" stroke="#d0e0f0" stroke-width="8" fill="none" opacity=".45" stroke-linecap="round"/>' for i in range(7))
    b += rider(1200, 820, 1.0, True, CRIM, spear=False) + '<path d="M1060 560 L690 700" stroke="#d0d8e6" stroke-width="10"/><path d="M1060 560 L1070 556" stroke="#4a3a2e" stroke-width="10"/>' + f'<path d="M690 704 L650 712" stroke="#c4525a" stroke-width="8"/>'
    b += "".join(f'<ellipse cx="{x}" cy="{y}" rx="9" ry="4" fill="#c8d8c0" opacity=".7"/>' for x, y in ((900, 610), (1000, 700), (1120, 660), (800, 720)))
    return svg(b, d)


def a3_brothers():
    d, b = sky("#3a2a58", "#e8a870"); b += ridge(450, "#4a3a68", 22, 120, 6) + ridge(560, "#2a2040", 23, 80) + ground(700, "#2a2a3a", "#1e1e2e")
    b += f'<g transform="translate(560 820) scale(2.6)">{man(0, 0, 1.0, "#6a4a3a", "#7a8a80", helm=True)}</g>' + '<rect x="840" y="320" width="26" height="520" fill="#5a3a2c" transform="rotate(14 840 320)"/>'.replace("840", "1000").replace("320", "300") + '<path d="M1010 310 q-60 -80 -20 -150 q70 20 60 140Z" fill="#2a6a3a"/>'
    b += dwarf(660, 500, 1.5, 0, True) + '<path d="M300 700 Q500 660 800 700" stroke="#4a3a68" stroke-width="3" fill="none" opacity="0"/>' + "".join(f'<path d="M{x} 700 l10 -60 l10 60Z" fill="#1a1a2a"/>' for x in (100, 220, 1350, 1470))
    return svg(b, d)


def a3_ground():
    d, b = sky("#0a0a18", "#1a1830"); b += stars(R(24), 60, 1600, 300) + moon(1300, 170, 55) + ridge(560, "#0a0a18", 25, 70) + ground(660, "#1c2230", "#141824")
    b += f'<g transform="translate(560 740) rotate(-90)">{man(0, 0, 2.4, "#6a4a3a", "#7a8a80", helm=True)}</g>' + dwarf(1060, 760, 1.9, 0, True) + '<path d="M980 560 L1180 470" stroke="#e0e8f4" stroke-width="9"/><path d="M1180 470 L1220 450" stroke="#e0e8f4" stroke-width="4"/>'
    b += f'<path d="M1330 760 L1330 520" stroke="#c0c8d8" stroke-width="8"/><path d="M1308 560 H1352" stroke="#c9a02a" stroke-width="8"/><path d="M1260 780 q70 -26 140 0" stroke="#7a6a5a" stroke-width="6" fill="none"/>'
    return svg(b, d)


# =============================================================== Canto IV
def a4_castle():
    d, b = sky("#2a2850", "#e8905a"); b += ridge(520, "#2a2048", 26, 110, 6) + ground(700, "#243a2a", "#1a2c20") + '<circle cx="1180" cy="460" r="90" fill="#ffc890" opacity=".7"/>'
    b += '<path d="M360 700 Q460 400 600 330 L1300 330 Q1400 420 1500 700Z" fill="#3a3258"/>' + castle(620, 250, 200, 400, "#4a4670", "#7a3a62") + castle(980, 200, 240, 450, "#4a4670", "#7a3a62") + f'<rect x="820" y="470" width="160" height="180" fill="#3a3658"/><rect x="590" y="580" width="680" height="30" fill="#4a4670"/>'
    b += lady(900, 480, .75, "#e8a0c8", crown=True) + rider(300, 860, 1.0, False, "#2a8a6a") + forest(27, 700, 8, "#14302c", 200, 320, 1050, 1580)
    return svg(b, d)


def a4_bath():
    d, b = sky("#c8b090", "#a08868"); b += f'<rect y="660" width="1600" height="240" fill="#8a6a48"/>' + "".join(f'<rect x="{x}" y="0" width="14" height="660" fill="#7a5a3a"/>' for x in range(0, 1600, 160))
    b += f'<rect x="120" y="380" width="1360" height="30" fill="#c8a060" opacity="0"/><rect x="460" y="620" width="700" height="60" fill="#c85a6a" rx="10"/><rect x="460" y="580" width="700" height="50" fill="#e8b0a8" rx="14"/>' + f'<g transform="translate(560 630) rotate(-90)">{man(0, 0, 1.2, "#f0e0c0", "#e8d8b8", helm=False, hair="#2a1a14")}</g>'
    b += "".join(f'<ellipse cx="{x}" cy="{y}" rx="{w}" ry="{h}" fill="#fff" opacity=".35"/>' for x, y, w, h in ((300, 300, 220, 80), (800, 200, 280, 90), (1200, 360, 240, 90), (600, 450, 200, 60), (1400, 200, 180, 70)))
    b += lady(300, 820, 1.4, "#f0e0e0", "#7a4a22", crown=False) + lady(1260, 820, 1.4, "#e0f0f0", "#3a2a1a", crown=False) + '<path d="M390 660 q30 -100 90 -120 M430 640 q40 -90 110 -90 M470 650 q40 -80 100 -70" stroke="#4a8a3a" stroke-width="10" fill="none" stroke-linecap="round"/>' + glow(800, 540, 400, .1, "#ffd8a0")
    b += f'<rect x="1360" y="300" width="130" height="360" fill="#6a4a30"/><ellipse cx="1425" cy="300" rx="64" ry="24" fill="#8a6a40"/>'
    return svg(b, d)


def a4_moon_room():
    d, b = sky("#080c1c", "#1a2240"); b += f'<rect y="650" width="1600" height="250" fill="#1a1c34"/><rect x="500" y="80" width="360" height="400" rx="180" fill="#6a88c8"/><rect x="500" y="80" width="360" height="400" rx="180" fill="none" stroke="#2a3050" stroke-width="16"/>' + moon(680, 250, 60)
    b += f'<path d="M500 480 L1000 380 L1560 430 L1560 700 L500 700Z" fill="#7a6aa8"/><rect x="460" y="470" width="1100" height="40" fill="#5a4a88"/>' + f'<g transform="translate(920 520) rotate(-90) scale(.01)"></g>' + f'<g transform="translate(1050 556) rotate(-88)">{man(0, 0, 1.2, "#e0d8f0", "#e0d8f0", helm=False, hair="#2a1a14")}</g>'
    b += lady(260, 860, 1.9, "#f0e0f4", "#7a4a22", crown=False, flip=True) + '<path d="M0 0 L120 900 L0 900Z" fill="#c8d8f8" opacity=".08"/>' + glow(700, 320, 480, .1, "#a8c8ff") + '<rect x="40" y="200" width="150" height="700" fill="#1a1428"/><path d="M40 200 L190 200 L190 900 L40 900Z" fill="#5a3a5a" opacity=".35"/>'
    return svg(b, d)


def a4_mermaids():
    d, b = sky("#0a1a2a", "#2a4a4a"); b += stars(R(28), 40, 1600, 240) + moon(1300, 150, 56) + forest(29, 640, 16, "#0e2420", 300, 460) + ground(700, "#1c3a30", "#132a24") + fog(560, 300, "#b8d8e0", .22)
    r = R(30)
    for x, y in ((300, 380), (560, 330), (1000, 360), (1240, 420)): b += f'<path d="M{x-120} {y+20} L{x+160} {y}" stroke="#2a1d18" stroke-width="14"/><g transform="translate({x} {y})"><path d="M-20 0 Q-26 -50 0 -70 Q26 -50 20 0 Q40 40 10 60 Q-30 70 -34 20Z" fill="#6fd0b8" opacity=".85"/><circle cx="0" cy="-86" r="17" fill="#d8f0e0"/><path d="M-18 -92 Q0 -118 18 -92 Q30 -40 20 10 Q8 -60 -18 -92Z" fill="#7ad8c0"/></g>'
    b += rider(640, 850, .9, False, CRIM) + "".join(f'<ellipse cx="{r.uniform(100,1500)}" cy="{r.uniform(720,880)}" rx="14" ry="6" fill="#d88a3a" opacity=".7" transform="rotate({r.randint(0,180)} 800 800)"/>' for _ in range(14))
    return svg(b, d)


def a4_invisible():
    d, b = sky("#8ac0e8", "#f4e8b8"); b += ridge(420, "#7aa88a", 31, 50) + ground(500, "#58a860", "#489850")
    b += castle(1180, 90, 250, 400, "#5a5680", "#8a4a72") + pine(150, 620, 380, "#2a7a46") + pine(400, 600, 300, "#2a7a46") + oak(980, 650, 1.0, "#3a8a48")
    b += '<path d="M600 520 q-40 160 -10 330 M640 520 q20 160 10 330" stroke="#fff" stroke-width="30" opacity=".5" fill="none"/><path d="M560 840 Q700 880 900 840" stroke="#6ab0e0" stroke-width="40" opacity=".8" fill="none"/>'
    b += "".join(f'<circle cx="{x}" cy="{y}" r="22" fill="#f4b030"/><path d="M{x} {y-22} q6 -14 16 -14" stroke="#2a7a3a" stroke-width="5" fill="none"/>' for x, y in ((820, 380), (880, 420), (980, 330))) + "".join(f'<ellipse cx="{x}" cy="{y}" rx="14" ry="6" fill="#d8b890" opacity=".7"/>' for x, y in ((400, 800), (470, 830), (540, 800), (620, 840)))
    b += '<path d="M1300 280 q10 -20 20 0" stroke="#fff" stroke-width="3"/>' + dwarf(1360, 300, .8, 70, True) + "".join(man(x, 860, .8, "#10101a", "#10101a", helm=False, hair="#0a0a10") for x in (180, 1100, 1280))
    b += '<path d="M700 620 q0 -90 20 -90 q20 0 20 90Z" fill="#fff" opacity=".0"/>'
    return svg(b, d)


def a4_net():
    d, b = sky("#9ad0e8", "#e8e0b0"); b += ground(560, "#58a860", "#489850") + "".join(f'<rect x="{x}" y="200" width="30" height="430" fill="#e8e8f0"/><rect x="{x-12}" y="180" width="54" height="30" fill="#c8c8d8"/>' for x in (180, 1360, 520, 1020)) + '<path d="M150 200 H1440 L1380 120 H210Z" fill="#c8c8d8"/>'
    b += f'<path d="M520 640 Q770 540 1020 640 L1020 900 L520 900Z" fill="#b8a8c8" opacity="0"/>' + "".join(f'<path d="M{440+i*34} 520 Q{600+i*20} 760 {440+i*34} 900" stroke="#e8e8e8" stroke-width="3" fill="none" opacity=".75"/>' for i in range(0, 22)) + "".join(f'<path d="M440 {540+j*60} H1180" stroke="#e8e8e8" stroke-width="3" opacity=".6"/>' for j in range(7))
    b += f'<g transform="translate(700 800) rotate(-90)">{lady(0, 0, 1.4, SAPH, crown=False)}</g>' + f'<circle cx="830" cy="760" r="0"/>' + man(300, 780, 1.6, CRIM, "#aab2c8", helm=True) + '<path d="M300 740 q10 -20 20 0" stroke="#c4343a" stroke-width="10" fill="none"/>'.replace("300", "290") + f'<g opacity=".55"><rect x="250" y="600" width="100" height="200" fill="#fff" opacity=".12"/></g>'
    b += dwarf(1230, 640, 2.0, 220, True) + '<path d="M1200 440 l40 -40 l40 40" stroke="#fff" stroke-width="0"/>'
    return svg(b, d)


# =============================================================== Canto V
def a5_flight():
    d, b = sky("#3a5a98", "#d8c8e0"); r = R(32)
    b += "".join(f'<ellipse cx="{r.uniform(0,1600)}" cy="{r.uniform(100,700)}" rx="{r.uniform(120,260)}" ry="{r.uniform(30,60)}" fill="#fff" opacity="{r.uniform(.25,.6):.2f}"/>' for _ in range(12))
    b += '<path d="M0 820 Q400 760 800 820 T1600 800 L1600 900 L0 900Z" fill="#2a5a8a"/><path d="M0 860 Q400 830 1600 860" stroke="#8ab8e0" stroke-width="4" fill="none" opacity=".6"/>'
    b += f'<g transform="translate(1100 300) rotate(-12)">{dwarf(0, 0, 2.2, 0, True)}</g>' + f'<path d="M1050 340 Q820 520 700 560 Q540 600 380 660" stroke="{BONE}" stroke-width="40" fill="none" stroke-linecap="round"/>'
    b += f'<g transform="translate(380 700) rotate(-70)">{man(0, 0, 1.6, CRIM, IRON, helm=True)}</g>' + '<g transform="translate(1060 220)"><path d="M0 0 Q30 -40 60 0 Q30 -20 0 0Z" fill="#fff" opacity=".0"/></g>'
    return svg(b, d)


def a5_rampage():
    d, b = sky("#3a2a40", "#c8603a"); b += ridge(480, "#2a1a30", 33, 70) + ground(620, "#3a3a30", "#2a2a22")
    r = R(34)
    for x in (120, 380, 1180, 1430): b += f'<g transform="translate({x} 760) rotate({r.randint(-100,100)})"><rect x="-10" y="-200" width="20" height="200" fill="#4a3a2a"/><circle cx="0" cy="-240" r="64" fill="#2a6a3a"/></g>'
    b += f'<rect x="540" y="680" width="520" height="30" fill="#8a8aa0" transform="rotate(-8 800 700)"/>' + '<path d="M200 880 Q500 800 900 860" stroke="#6a5a4a" stroke-width="30" fill="none"/>'
    b += f'<g transform="translate(800 820)">{man(0, 0, 3.0, CRIM, IRON, helm=True)}</g>' + '<path d="M860 560 L1120 360" stroke="#e8f0ff" stroke-width="14"/><path d="M1120 360 L1180 320" stroke="#fff" stroke-width="6"/>'
    b += "".join(f'<circle cx="{r.uniform(300,1300)}" cy="{r.uniform(380,800)}" r="{r.uniform(3,7):.1f}" fill="#ffd060" opacity=".8"/>' for _ in range(30)) + '<path d="M0 0" />'
    return svg(b, d)


def a5_riding():
    d, b = sky("#e8a8a0", "#f4e8c8"); b += '<circle cx="400" cy="480" r="110" fill="#fff0c0" opacity=".9"/>' + ridge(520, "#7a8aa8", 35, 80) + ridge(600, "#5a7a68", 36, 60) + ground(680, "#5a8a5a", "#4a7a4a")
    b += '<path d="M0 820 Q500 760 1000 800 T1600 790 L1600 900 L0 900Z" fill="#b8a878" opacity=".7"/>' + rider(820, 830, 1.35, False, CRIM, spear=False) + f'<g transform="translate(900 640) rotate(-80)">{lady(0, 0, 1.0, SAPH, crown=False)}</g>'
    b += f'<g transform="translate(700 700)"><rect x="-20" y="-30" width="50" height="60" rx="10" fill="#6a5a3a"/><path d="M-6 -30 Q-6 -80 10 -90" stroke="{BONE}" stroke-width="10" fill="none"/></g>' + pine(1450, 700, 340, "#2a5a3a") + pine(150, 700, 300, "#2a5a3a") + "".join(f'<path d="M{x} {y} q30 -24 60 0 q-30 -10 -60 0" fill="#556" opacity=".6"/>' for x, y in ((1100, 250), (1250, 200), (1000, 320)))
    return svg(b, d)


def a5_head_dies():
    d, b = sky("#2a2a3a", "#5a5a60"); b += ridge(560, "#2a2c34", 37, 90) + ground(660, "#3a3a34", "#2a2a24") + fog(520, 360, "#a8a8b0", .2)
    b += headgiant(560, 790, 1.5, False, True) + '<g transform="translate(0 0)"><path d="M300 520 Q560 480 820 520" stroke="#fff" stroke-width="0"/></g>'
    b += rider(1230, 830, 1.0, True, CRIM, spear=False) + f'<g transform="translate(1180 680) rotate(-80) scale(.8)">{lady(0, 0, 1.0, SAPH, crown=False)}</g>' + '<g transform="translate(1320 640)"><rect x="-26" y="-34" width="56" height="70" rx="12" fill="#6a5a3a"/></g>'
    b += "".join(f'<path d="M{x} {y} l12 -22 l12 22" stroke="#ccd" stroke-width="3" fill="none" opacity=".5"/>' for x, y in ((900, 300), (980, 260), (1060, 320)))
    return svg(b, d)


def a5_river_hut():
    d, b = sky("#a8d0e8", "#f8f0d0"); b += ridge(430, "#7aa88a", 38, 50) + ground(520, "#6aa860", "#58944a")
    b += '<path d="M0 640 Q500 580 900 640 T1600 620 L1600 800 Q1000 760 600 820 T0 800Z" fill="#6ab0d8"/>' + oak(160, 640, 1.1, "#3f7a3c") + pine(1450, 640, 400, "#2a6a40") + pine(1320, 660, 320, "#2a6a40")
    b += f'<rect x="1160" y="540" width="260" height="190" fill="#8a6a40"/><polygon points="1130,545 1290,430 1450,545" fill="#5a4028"/><rect x="1260" y="620" width="56" height="110" fill="#3a2a1e"/>' + lady(1160, 780, 1.2, "#f0e8d8", "#7a4a22", crown=False)
    b += '<path d="M500 760 Q700 790 900 760 L860 800 Q700 820 540 800Z" fill="#6a4a2c"/><path d="M700 760 L700 520 L820 700Z" fill="#f4f0e0"/><rect x="696" y="520" width="8" height="250" fill="#4a3a2e"/>' + man(690, 780, 1.0, "#c8b898", "#a89878", helm=False, hair="#2a1a14") + man(260, 850, 1.3, CRIM, IRON, helm=True)
    b += '<path d="M0 0" />'
    return svg(b, d)


def a5_two_knights():
    d, b = sky("#10142c", "#3a3a68"); b += stars(R(40), 60, 1600, 330) + moon(1250, 170, 58) + forest(41, 600, 14, "#0e2220", 300, 470) + ground(680, "#1c3a30", "#142a24") + '<path d="M0 780 Q600 740 1600 790 L1600 900 L0 900Z" fill="#1c2a5a"/>'
    b += f'<path d="M0 800 Q800 760 1600 800" stroke="#6a8ac0" stroke-width="3" opacity=".5" fill="none"/>' + man(540, 780, 1.7, "#c8b898", "#a89878", helm=False, hair="#2a1a14") + man(1020, 780, 1.7, CRIM, IRON, helm=True, flip=True)
    b += f'<g transform="translate(790 800) rotate(-90)">{lady(0, 0, 1.1, SAPH, crown=False)}</g><path d="M650 830 Q790 760 930 830 L930 850 L650 850Z" fill="#7a2a3a" opacity=".85"/>' + glow(780, 720, 300, .08, "#aac8ff") + horse(1380, 820, .8, "#2b2320", True)
    return svg(b, d)


def a5_mound():
    d, b = sky("#05060e", "#161c34"); b += stars(R(42), 80, 1600, 400) + moon(1280, 190, 60) + fog(560, 340, "#8aa0c0", .2) + ridge(600, "#080c18", 43, 60) + ground(660, "#121c20", "#0a1418")
    b += '<path d="M240 800 Q520 420 820 420 Q1120 420 1400 800Z" fill="#1c2a20"/><path d="M240 800 Q520 520 820 500" stroke="#2a3a2c" stroke-width="12" fill="none"/>'
    b += f'<g transform="translate(700 520) rotate(-90)">{man(0, 0, 1.0, CRIM, IRON, helm=True)}</g>' + f'<g transform="translate(900 520) rotate(-90)">{lady(0, 0, 1.0, SAPH, crown=False)}</g>' + horse(500, 880, .75, "#2b2320", False)
    b += f'<g transform="translate(1260 760)">{rider(0, 0, .8, True, "#4a4a5a")}</g>' + cat(1480, 820, 1.4).replace("#1a1a22", "#0a0a12") + '<path d="M1420 780 q-8 -14 8 -22" stroke="#9affc8" stroke-width="3" opacity=".5"/>'
    return svg(b, d)


def a5_dream():
    d, b = hall("#0c0c1c", "#262a48", "#1c1c34"); b += table(680, 140, 1460, "#2a2a48") + "".join(cup(x, 680, 1, "#8a9ac0") for x in range(260, 1400, 150))
    b += f'<rect x="640" y="400" width="330" height="26" fill="#4a4a70"/>' + man(805, 680, 1.6, "#3a3a60", "#6a7aa0", helm=False, hair="#c8c8d8") + "".join(man(x, 740, 1.15, "#2a2a48", "#5a6a90", helm=False) for x in (200, 340, 480, 1120, 1260, 1400))
    b += f'<g opacity=".92">{man(1000, 740, 1.2, "#d8e0f0", "#e8f0ff", helm=False, hair="#d8e0f0")}</g>' + man(640, 840, 1.3, "#6a4a8a", "#6a6a90", helm=False) + lady(700, 850, 1.2, "#c8c8e0", crown=False) + glow(805, 520, 380, .1, "#a8b8ff")
    b += "".join(f'<path d="M{x} 0 L{x+60} 900" stroke="#a8b8ff" stroke-width="2" opacity=".07"/>' for x in range(0, 1600, 200))
    return svg(b, d)


# =============================================================== Canto VI
def a6_dead_field():
    d, b = sky("#c8a8a0", "#e8d8b8"); b += ridge(500, "#a88a78", 44, 60) + ground(560, "#7a7a4a", "#6a6a3a")
    b += f'<g transform="translate(700 800) rotate(-90)">{man(0, 0, 1.9, CRIM, IRON, helm=True)}</g>' + '<path d="M780 780 Q850 760 920 790" stroke="#a02020" stroke-width="20" fill="none" opacity=".6"/>'
    b += horse(1100, 840, 1.1, "#2b2320", True) + '<g transform="translate(1000 520)"><path d="M-16 0 Q-40 -30 -60 -20 Q-30 0 -16 14 Q0 30 18 14 Q40 0 66 -20 Q42 -30 18 0Z" fill="#14141c"/><ellipse cx="0" cy="8" rx="16" ry="12" fill="#14141c"/></g>'
    b += f'<g transform="translate(1260 660)"><path d="M-26 0 L-34 90 L40 90 L30 0Z" fill="#6a5a3a"/>{dwarf(0, 0, .7, 0, True)}</g>' + pine(160, 640, 330, "#4a6a40") + '<path d="M300 880 q40 -60 100 -40" stroke="#4a3a28" stroke-width="3" opacity="0"/>'
    return svg(b, d)


def a6_palace():
    d, b = hall("#2a1a24", "#4a2a30", "#4a3430"); b += f'<rect x="380" y="560" width="820" height="150" rx="10" fill="#8a2a3a"/><rect x="360" y="540" width="860" height="38" fill="{GOLD}"/>' + f'<g transform="translate(560 560) rotate(-90) scale(1.0)">{lady(0, 0, 1.0, SAPH, crown=True)}</g>' + glow(800, 560, 420, .12)
    b += elder(1260, 840, 1.9, "#6a3a3a", "#e8e0e0", staff=False) + man(1000, 840, 1.5, "#8a6a2a", "#c9a02a", helm=False) + man(260, 840, 1.3, CRIM, IRON, helm=True) + figures(46, 7, 760, 80, 1500, .95)
    b += '<rect x="1360" y="180" width="200" height="300" rx="100" fill="#8aa0c0"/><path d="M1380 380 l40 -50 l40 50 l40 -50 l40 50" stroke="#e8e0d0" stroke-width="12" fill="none"/>'
    return svg(b, d)


def a6_living_water():
    d, b = sky("#0e1a2a", "#3a4a5a"); b += stars(R(47), 30, 1600, 260) + ridge(520, "#1a2230", 48, 140, 6) + ridge(620, "#10161e", 49, 80) + ground(700, "#1a2a22", "#121e18") + fog(600, 300, "#9ab0c0", .15)
    b += '<path d="M500 700 Q540 900 620 900 L760 900 Q800 840 840 700Z" fill="#8ad8f0" opacity=".0"/>' + f'<path d="M0 0" />' + '<path d="M330 700 Q300 800 360 900 L480 900 Q460 800 480 700Z" fill="#6ae8c8" opacity=".85"/><path d="M1120 700 Q1090 800 1150 900 L1270 900 Q1250 800 1270 700Z" fill="#5a4a7a" opacity=".9"/>'
    b += f'<g transform="translate(800 820) rotate(-90)">{man(0, 0, 2.0, CRIM, IRON, helm=True)}</g>' + elder(1000, 800, 1.9, "#5f6a8c") + '<path d="M1040 580 Q1000 640 1020 700" stroke="#6ae8c8" stroke-width="10" fill="none"/>' + glow(800, 700, 260, .22, "#8affe0")
    b += '<g opacity=".5"><path d="M140 480 Q80 380 160 280 Q220 380 200 480Z" fill="#c8d8f0"/><path d="M1450 500 Q1390 400 1470 300 Q1530 400 1510 500Z" fill="#c8d8f0"/></g>'
    return svg(b, d)


def a6_battle():
    d, b = sky("#c87a50", "#f0d8a8"); b += ridge(480, "#8a6a58", 50, 60) + ground(560, "#7a7a42", "#6a6a32")
    b += '<rect x="0" y="260" width="520" height="420" fill="#8a6a58"/>' + "".join(f'<rect x="{x}" y="230" width="46" height="46" fill="#8a6a58"/>' for x in range(0, 520, 100)) + castle(30, 210, 180, 150, "#9a7a68", "#7a3a3a") + figures(51, 8, 700, 40, 480, .6)
    r = R(52)
    for i in range(10): b += rider(r.uniform(700, 1500), r.uniform(700, 860), r.uniform(.5, .7), r.random() < .5, r.choice(("#2a4a8a", "#2a6a4a", "#7a4a9a", "#8a6a2a")), spear=True)
    b += rider(820, 880, 1.2, False, CRIM, spear=False) + '<path d="M1000 520 L1180 360" stroke="#e8f0ff" stroke-width="12"/>' + "".join(f'<path d="M{x} {y} l60 40" stroke="#4a3a2e" stroke-width="3" opacity=".6"/>' for x, y in ((600, 300), (800, 260), (1000, 280), (1200, 240))) + fog(640, 200, "#d8b888", .35)
    return svg(b, d)


def a6_ring():
    d, b = hall("#2a1a24", "#4a2a30", "#4a3430"); b += f'<rect x="440" y="560" width="720" height="140" rx="10" fill="#8a2a3a"/><rect x="420" y="540" width="760" height="36" fill="{GOLD}"/>' + f'<g transform="translate(740 560) rotate(-60) scale(1.0)">{lady(0, 0, 1.0, SAPH, crown=True)}</g>'
    b += man(980, 770, 2.0, CRIM, IRON, helm=False, hair="#4a3322", flip=True) + f'<circle cx="840" cy="520" r="10" fill="none" stroke="{GOLD}" stroke-width="6"/><path d="M880 600 L850 530" stroke="{SKIN}" stroke-width="12"/>' + glow(840, 520, 260, .3, "#fff4b0")
    b += elder(1330, 830, 1.8, "#6a3a3a", "#e8e0e0", staff=False) + man(300, 850, 1.3, "#5a5a6a", "#5a5a6a", helm=False) + figures(53, 6, 760, 80, 400, .9) + '<g transform="translate(240 860) rotate(18)"></g>'
    b += "".join(f'<circle cx="{x}" cy="{y}" r="5" fill="{GOLD}" opacity=".8"/>' for x, y in ((760, 440), (900, 420), (820, 380), (940, 480), (700, 480)))
    return svg(b, d)


def a6_caucasus():
    d, b = sky("#1a2a58", "#e8a070"); r = R(54); b += stars(r, 30, 1600, 200) + '<circle cx="1180" cy="400" r="80" fill="#ffd8a0" opacity=".8"/>'
    b += '<path d="M0 620 L240 300 L400 440 L620 200 L860 460 L1040 320 L1300 480 L1600 260 L1600 900 L0 900Z" fill="#4a4a7a"/><path d="M620 200 L560 300 L620 280 L680 320Z M1600 260 L1500 360 L1560 340 L1600 380Z M240 300 L190 380 L250 360Z" fill="#f4f0ff"/>'
    b += '<path d="M0 760 L300 560 L600 680 L900 600 L1200 720 L1600 620 L1600 900 L0 900Z" fill="#2a2a50"/><path d="M0 840 L500 760 L1000 820 L1600 780 L1600 900 L0 900Z" fill="#1a1a38"/>'
    b += man(420, 780, 1.4, "#3a3a5a", "#3a3a5a", helm=False, hair="#2a1a14") + f'<g transform="translate(470 700)"><path d="M0 0 Q-16 -30 4 -60 Q24 -30 14 0Z" fill="{GOLD}"/><path d="M-4 -56 L0 -20 M10 -56 L8 -20" stroke="#6a4a10" stroke-width="2"/></g>' + fog(600, 200, "#c8b0d0", .18)
    b += '<path d="M240 300 Q300 270 380 300" stroke="#c8d8f0" stroke-width="0"/>'
    return svg(b, d)


# =============================================================== covers
def cover(ru=False):
    r = R(8); d, b = sky("#0d1830", "#2c4c68", 3000, 3000)
    b += stars(r, 100, 3000, 1000) + '<circle cx="2330" cy="1140" r="190" fill="#f6f1d2" opacity=".92"/><circle cx="2330" cy="1140" r="330" fill="#f6f1d2" opacity=".08"/>'
    b += '<path d="M0 2300 L500 1700 L900 2100 L1400 1500 L1900 2060 L2400 1640 L3000 2200 L3000 3000 L0 3000Z" fill="#162a44"/><path d="M0 2560 Q700 2400 1500 2520 T3000 2470 L3000 3000 L0 3000Z" fill="#10202e"/>'
    b += "".join(pine(x, 2640 + (x % 90), 520 + (x % 170), "#0c2420") for x in range(60, 3000, 150))
    b += glow(1500, 1800, 1000, .08, "#ffd890") + f'<g transform="translate(980 2640) scale(4.3)">{rider(0, 0, 1.0, False, CRIM, spear=False)}</g>'
    b += f'<g transform="translate(2050 2640) scale(5.6)">{lady(0, 0, 1.0, SAPH, crown=True)}</g>'
    T = ("АЛЕКСАНДР ПУШКИН", "Руслан и Людмила") if ru else ("ALEXANDER PUSHKIN", "Ruslan and Ludmila")
    size = 205 if ru else 220
    b += (f'<text x="1500" y="380" text-anchor="middle" font-family="Georgia, serif" font-size="92" letter-spacing="30" fill="#e3c27a">{T[0]}</text>'
          f'<text x="1500" y="700" text-anchor="middle" font-family="Georgia, serif" font-weight="bold" font-size="{size}" fill="{PAPER}">{T[1]}</text>'
          f'<rect x="1200" y="800" width="600" height="8" fill="#e3c27a"/><rect x="1330" y="830" width="340" height="5" fill="#e3c27a"/>')
    return svg(b, d, 3000, 3000)


FILES = {"1_oak": a1_oak, "1b_feast": a1_feast, "1c_bedchamber": a1_bedchamber, "1d_hall": a1_hall, "1e_crossroads": a1_crossroads, "1f_cave": a1_cave,
         "1g_naina_river": a1_naina_river, "1h_hag": a1_hag,
         "2_ditch": a2_ditch, "2b_old_woman": a2_woman, "2c_river": a2_river, "2d_chamber": a2_chamber, "2e_garden": a2_garden, "2f_dwarf_night": a2_dwarf_night, "2g_duel": a2_duel,
         "3_morning": a3_morning, "3b_cap": a3_cap, "3c_bones": a3_bones, "3d_head_sleep": a3_head_sleep, "3e_head_fight": a3_head_fight, "3f_brothers": a3_brothers, "3g_ground": a3_ground,
         "4_castle": a4_castle, "4b_bath": a4_bath, "4c_moon_room": a4_moon_room, "4d_mermaids": a4_mermaids, "4e_invisible": a4_invisible, "4f_net": a4_net,
         "5_flight": a5_flight, "5b_rampage": a5_rampage, "5c_riding": a5_riding, "5d_head_dies": a5_head_dies, "5e_river_hut": a5_river_hut, "5f_two_knights": a5_two_knights, "5g_mound": a5_mound, "5h_dream": a5_dream,
         "6_dead_field": a6_dead_field, "6b_palace": a6_palace, "6c_living_water": a6_living_water, "6d_battle": a6_battle, "6e_ring": a6_ring, "6f_caucasus": a6_caucasus,
         "cover": cover, "cover_ru": lambda: cover(True)}
if __name__ == "__main__":
    for n, fn in FILES.items():
        open(f"{OUT}/{n}.svg", "w", encoding="utf-8").write(fn())
    print("wrote", len(FILES))
