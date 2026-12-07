#!/usr/bin/env python3
"""A Common Story, group 2: flat SVG pictures."""
import random, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "poor-folk"))
import make_art as _pf
from make_art2 import candle, glow, paper, DWOOD, book
def gl(x, y, r=300, a=.2): return glow(x, y, r * .6, a * .6)
svg, sky, stars, win, lamp = _pf.svg, _pf.sky, _pf.stars, _pf.win, _pf.lamp
PAPER, GOLD, RED, LEAF, MUST = _pf.PAPER, _pf.GOLD, _pf.RED, _pf.LEAF, _pf.MUST
OUT = os.path.join(HERE, "art"); os.makedirs(OUT, exist_ok=True)
def R(s): return random.Random(s)

def man(x, y, s=1.0, col="#10131d", hat=None, arms="down", skin="#d9b08c"):
    """standing man, feet at y. hat: None/'top'/'cap'. arms: down/spread/up/hold"""
    g = f'<g transform="translate({x} {y}) scale({s})">'
    g += f'<g fill="{col}"><rect x="-16" y="-70" width="13" height="70"/><rect x="3" y="-70" width="13" height="70"/>'
    g += f'<path d="M-24 -150 Q0 -162 24 -150 L28 -60 L-28 -60 Z"/><rect x="-6" y="-160" width="12" height="12"/></g>'
    g += f'<circle cx="0" cy="-174" r="14" fill="{skin}"/>'
    if hat == "top": g += f'<rect x="-15" y="-208" width="30" height="30" fill="{col}"/><rect x="-22" y="-182" width="44" height="6" fill="{col}"/>'
    elif hat == "cap": g += f'<path d="M-15 -176 Q0 -198 15 -176 Z" fill="{col}"/>'
    else: g += f'<path d="M-14 -178 Q0 -194 14 -178 Q0 -184 -14 -178" fill="#2a1c16"/>'
    if arms == "down": g += f'<g fill="{col}"><rect x="-34" y="-150" width="10" height="64" rx="4"/><rect x="24" y="-150" width="10" height="64" rx="4"/></g>'
    elif arms == "spread": g += f'<g stroke="{col}" stroke-width="10" stroke-linecap="round"><line x1="-22" y1="-145" x2="-70" y2="-170"/><line x1="22" y1="-145" x2="70" y2="-170"/></g>'
    elif arms == "up": g += f'<g stroke="{col}" stroke-width="10" stroke-linecap="round"><line x1="-22" y1="-145" x2="-40" y2="-100"/><line x1="22" y1="-145" x2="55" y2="-205"/></g>'
    elif arms == "hold": g += f'<g stroke="{col}" stroke-width="10" stroke-linecap="round"><line x1="-22" y1="-145" x2="-36" y2="-90"/><line x1="22" y1="-145" x2="40" y2="-100"/></g>'
    return g + '</g>'

def lady(x, y, s=1.0, col="#6a7fb0", hair="#2a1c16", arm=None):
    g = f'<g transform="translate({x} {y}) scale({s})">'
    g += f'<path d="M-12 -95 L-70 0 Q0 14 70 0 L12 -95 Z" fill="{col}"/><path d="M-20 -150 Q0 -160 20 -150 L14 -90 L-14 -90 Z" fill="{col}"/>'
    g += f'<circle cx="0" cy="-168" r="14" fill="#e6c4a4"/><path d="M-15 -170 Q0 -190 15 -170 Q16 -156 10 -158 Q0 -176 -10 -158 Q-16 -156 -15 -170" fill="{hair}"/>'
    if arm == "wave": g += f'<line x1="14" y1="-146" x2="46" y2="-200" stroke="#e6c4a4" stroke-width="7" stroke-linecap="round"/><rect x="40" y="-212" width="14" height="14" fill="#fff"/>'
    elif arm == "cup": g += f'<line x1="14" y1="-146" x2="34" y2="-112" stroke="#e6c4a4" stroke-width="7" stroke-linecap="round"/><rect x="28" y="-118" width="16" height="14" fill="#fff"/>'
    return g + '</g>'

def seated(x, y, s=1.0, col="#2a2230", lean=0, skin="#d9b08c"):
    """clerk seated at a desk: y = seat level (desk height ~ -70*s), leaning forward by lean px"""
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-22" y="-10" width="60" height="12" fill="{col}"/><rect x="10" y="0" width="14" height="50" fill="{col}"/>'
            f'<path d="M-22 -10 Q{-20+lean*.6:.0f} -70 {-4+lean:.0f} -92 L{22+lean:.0f} -92 Q26 -50 22 -10 Z" fill="{col}"/>'
            f'<circle cx="{10+lean+4}" cy="-108" r="14" fill="{skin}"/><path d="M{lean-4} -112 Q{lean+14} -128 {lean+26} -110 Q{lean+14} -118 {lean-4} -112" fill="#2a1c16"/>'
            f'<line x1="{lean+10}" y1="-80" x2="{lean+54}" y2="-50" stroke="{col}" stroke-width="11" stroke-linecap="round"/></g>')

def grad(id, c1, c2, x2=0, y2=1): return f'<linearGradient id="{id}" x1="0" y1="0" x2="{x2}" y2="{y2}"><stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient>'
def rect(x, y, w, h, c, extra=""): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{c}" {extra}/>'
def poly(pts, c): return f'<polygon points="{pts}" fill="{c}"/>'

# ---------- 1 bronze horseman
def bronze_horseman():
    d = grad("sky", "#5a4a78", "#f0a860"); b = '<rect width="1600" height="900" fill="url(#sky)"/>'
    b += '<circle cx="1050" cy="560" r="130" fill="#ffd89a" opacity=".5"/><circle cx="1050" cy="560" r="70" fill="#ffe8b8" opacity=".6"/>'
    b += '<path d="M0 500 Q300 470 600 500 T1200 490 T1600 500 L1600 900 L0 900 Z" fill="#8a6a70" opacity=".5"/>'
    # far shore with Admiralty spire
    b += rect(900, 560, 700, 40, "#4a3a58") + rect(1140, 500, 200, 60, "#5a4868") + poly("1230,430 1240,500 1220,500", "#4a3a58") + rect(1228, 425, 4, 80, "#4a3a58")
    b += poly("1180,500 1240,470 1300,500", "#4a3a58") + "".join(rect(x, 530, 8, 30, "#6a5878") for x in range(1160, 1330, 24))
    # river
    b += '<rect y="590" width="1600" height="310" fill="#7a6a88"/><rect y="590" width="1600" height="40" fill="#e8a870" opacity=".5"/>'
    b += "".join(f'<rect x="{x}" y="{y}" width="{w}" height="4" fill="#f4c890" opacity=".5"/>' for x, y, w in ((900, 610, 300), (1000, 640, 400), (850, 680, 250), (1200, 700, 300), (100, 650, 200), (300, 720, 260)))
    # ships
    for sx in (1280, 1450, 780):
        b += f'<path d="M{sx-60} 600 L{sx+60} 600 L{sx+44} 622 L{sx-44} 622 Z" fill="#2a2038"/><rect x="{sx-2}" y="520" width="4" height="82" fill="#2a2038"/><polygon points="{sx+4},530 {sx+4},590 {sx+44},590" fill="#4a3a58"/><polygon points="{sx-4},540 {sx-4},590 {sx-38},590" fill="#4a3a58"/>'
    # embankment ground
    b += '<path d="M0 760 L1600 740 L1600 900 L0 900 Z" fill="#4a3a48"/><path d="M0 800 L1600 790 L1600 900 L0 900 Z" fill="#3a2e3c"/>'
    # rock
    b += poly("250,780 330,600 420,500 520,440 650,470 740,560 830,700 900,790", "#2e2638")
    b += poly("420,500 520,440 650,470 600,520 470,540", "#4a3e58")
    # horse and rider silhouette
    h = "#1c1626"
    b += f'<g fill="{h}"><path d="M470 440 Q500 380 580 370 Q660 350 700 330 L720 300 L740 310 L736 345 Q690 380 690 420 Q700 460 650 470 L540 470 Z"/>'
    b += '<path d="M690 330 Q740 290 770 300 L790 330 Q770 330 750 345 Z"/><polygon points="740,300 748,278 756,302"/>'
    b += '<path d="M700 400 Q760 400 800 360 L812 372 Q770 430 706 430 Z"/><path d="M690 420 Q730 450 740 500 L722 504 Q705 460 676 440 Z"/>'
    b += '<path d="M470 440 Q430 480 410 520 L440 524 Q470 490 500 470 Z"/><path d="M500 450 Q520 500 560 500 L560 470 Z"/><path d="M470 445 Q420 440 400 470 Q430 460 470 466 Z"/>'
    b += '<path d="M600 372 Q612 300 640 290 L668 296 Q664 340 650 372 Z"/><circle cx="652" cy="268" r="17"/><path d="M638 262 Q652 238 668 258 Z"/><path d="M660 296 Q700 280 740 240 L750 250 Q710 300 666 316 Z"/><path d="M630 300 Q600 320 590 350 L610 354 Q624 330 640 320 Z"/></g>'
    # man before the statue
    b += man(1000, 800, .62, "#14101c", None, "hold")
    b += f'<path d="M1030 724 q14 -6 22 4 q-10 8 -22 -4 z" fill="#14101c"/>'
    return svg(b, d)

# ---------- 2 department hall
def department_hall():
    d = grad("wall", "#9aa0a8", "#c4c2b8"); b = '<rect width="1600" height="900" fill="url(#wall)"/>'
    b += rect(0, 640, 1600, 260, "#6a6258") + rect(0, 620, 1600, 22, "#52493f")
    for x in (120, 440, 760, 1080, 1400):
        b += f'<rect x="{x}" y="90" width="120" height="330" fill="#e4e8ec"/><path d="M{x} 90 h120 v330 h-120 z M{x+60} 90 v330 M{x} 200 h120" stroke="#4a4a52" stroke-width="7" fill="none"/>'
        b += poly(f"{x+10},420 {x+110},420 {x+60},640 {x-60},640", "#d8dce0")[:0]
    b += '<polygon points="0,0 120,0 330,900 0,900" fill="#000" opacity="0"/>'
    # light beams
    for x in (180, 500, 820, 1140, 1460):
        b += f'<polygon points="{x-60},420 {x+60},420 {x+120},700 {x-120},700" fill="#fff" opacity=".12"/>'
    # cupboards with stacks
    for x in (0, 1420): b += rect(x, 300, 180, 380, "#4a3a2e") + "".join(rect(x + 12, 316 + i * 90, 156, 76, "#d8c8a0") + rect(x + 12, 392 + i * 90, 156, 6, "#2a1c16") for i in range(4))
    # rows of desks, perspective: back rows small
    rows = [(560, .6, 7, 240, 150), (640, .8, 6, 220, 130), (730, 1.0, 5, 260, 100)]
    for yy, s, n, dx, x0 in rows:
        for i in range(n):
            x = x0 + i * dx * s * (1.1 if s == 1 else 1)
            if 700 < x < 960 and yy > 600: continue
            if 620 < x < 980 and s < 1: continue
            col = ["#2a2430", "#3a2e30", "#2a3038"][i % 3]
            b += rect(x - 70 * s, yy - 70 * s, 150 * s, 10 * s, "#5a4430") + rect(x - 62 * s, yy - 60 * s, 8 * s, 62 * s, "#3a2a20") + rect(x + 62 * s, yy - 60 * s, 8 * s, 62 * s, "#3a2a20")
            b += rect(x - 40 * s, yy - 90 * s, 40 * s, 20 * s, PAPER) + rect(x + 20 * s, yy - 100 * s, 30 * s, 30 * s, "#d8c8a0")
            b += seated(x + 20 * s, yy - 24 * s, s * .9, col, 14)
    # papers stack in front
    for x in (60, 1280): b += rect(x, 700, 130, 130, "#e0d4b4") + rect(x + 14, 640, 100, 60, "#d4c8a8") + rect(x + 30, 590, 70, 50, "#e8dcc0")
    # chief: stout, centre
    b += f'<g transform="translate(780 700)"><rect x="-26" y="-80" width="22" height="80" fill="#1a1620"/><rect x="4" y="-80" width="22" height="80" fill="#1a1620"/><ellipse cx="0" cy="-160" rx="62" ry="86" fill="#2a2634"/><rect x="-14" y="-220" width="28" height="34" fill="#d9b08c"/><circle cx="0" cy="-248" r="26" fill="#e0b894"/><path d="M-26 -258 Q0 -290 26 -258 Q0 -268 -26 -258" fill="#3a2a2a"/><path d="M-60 -200 Q-110 -230 -120 -260" stroke="#2a2634" stroke-width="20" fill="none" stroke-linecap="round"/><circle cx="-124" cy="-270" r="12" fill="#e0b894"/><rect x="-24" y="-190" width="48" height="8" fill="{RED}"/><g fill="#d8b050"><circle cx="-18" cy="-150" r="5"/><circle cx="-18" cy="-125" r="5"/><circle cx="-18" cy="-100" r="5"/></g></g>'
    # petitioner and young man at right
    b += man(1150, 840, .85, "#54483c", None, "hold") + man(1270, 840, .9, "#1e2a3a", None, "down")
    b += rect(0, 810, 1600, 90, "#6a6258", 'opacity=".4"')
    return svg(b, d)

# ---------- 3 office desk
def office_desk():
    d = grad("wall", "#8a8f98", "#b0aca0"); b = '<rect width="1600" height="900" fill="url(#wall)"/>'
    for x in (80, 330): b += f'<rect x="{x}" y="60" width="150" height="360" fill="#e0e4e8"/><path d="M{x} 60 h150 v360 h-150 z M{x+75} 60 v360 M{x} 190 h150" stroke="#44444c" stroke-width="8" fill="none"/>'
    b += '<polygon points="80,420 230,420 560,900 200,900" fill="#fff" opacity=".1"/><polygon points="330,420 480,420 900,900 560,900" fill="#fff" opacity=".08"/>'
    b += rect(0, 620, 1600, 280, "#5e564c")
    # back rows
    for yy, s in ((600, .5), (660, .65)):
        for i in range(8):
            x = 560 + i * 130 * s * 1.7 if yy == 600 else 700 + i * 150
            if x > 1550 or (yy == 660 and x > 1500): continue
            b += rect(x - 55 * s, yy - 60 * s, 120 * s, 8 * s, "#5a4430") + rect(x - 40 * s, yy - 76 * s, 40 * s, 16 * s, PAPER) + rect(x - 50 * s, yy - 52 * s, 6 * s, 52 * s, "#3a2a20") + seated(x + 10 * s, yy - 20 * s, s * .8, ["#2a2430", "#33302c"][i % 2], 12)
    b += rect(1300, 280, 220, 340, "#4a3a2e") + "".join(rect(1312, 294 + i * 82, 196, 68, "#d8c8a0") for i in range(4))
    # foreground desk
    b += rect(150, 700, 1000, 36, "#6a4a34") + rect(190, 736, 28, 120, DWOOD) + rect(1060, 736, 28, 120, DWOOD)
    b += rect(250, 670, 220, 30, "#e4d8b8") + rect(270, 640, 180, 30, "#d8ccac") + rect(240, 610, 200, 60, "#e8dcc0") + rect(300, 560, 150, 50, "#e8dcc0")
    b += rect(900, 640, 140, 60, "#d8ccac") + rect(920, 600, 100, 40, "#e8dcc0")
    b += paper(700, 700, 260, 14, -2)
    b += gl(820, 560, 300, .28) + candle(820, 700, 90)
    # young man bent over
    b += f'<g transform="translate(640 700)"><rect x="-20" y="-6" width="90" height="80" fill="#1a1620" opacity="0"/><path d="M-60 80 Q-70 -30 -10 -90 L70 -80 Q90 -20 70 80 Z" fill="#26232e"/><circle cx="90" cy="-96" r="26" fill="#e0b894"/><path d="M70 -108 Q95 -140 120 -108 Q100 -112 70 -108" fill="#3a2a2a"/><circle cx="104" cy="-86" r="3" fill="#bcd8f0"/><path d="M104 -80 q-2 14 0 22" stroke="#bcd8f0" stroke-width="3" fill="none"/><line x1="70" y1="-50" x2="110" y2="-8" stroke="#26232e" stroke-width="16" stroke-linecap="round"/><line x1="112" y1="-10" x2="150" y2="-60" stroke="#e8e0d0" stroke-width="3"/></g>'
    b += rect(0, 820, 1600, 80, "#5e564c", 'opacity=".5"')
    return svg(b, d)

# ---------- 4 nevsky walk
def nevsky_walk():
    d = grad("sky", "#b8d0e8", "#f4e0b0"); b = '<rect width="1600" height="900" fill="url(#sky)"/>'
    pastel = ["#e8c8a8", "#c8d8b8", "#e8d8a0", "#d8b8b8", "#b8c8d8", "#f0d8c0"]
    x = -20; i = 0; r = R(4)
    while x < 1620:
        w = r.randint(200, 280); h = r.randint(300, 420); top = 560 - h; c = pastel[i % 6]
        b += rect(x, top, w, h + 120, c) + rect(x - 8, top - 10, w + 16, 22, "#f6ecd8")
        if i % 3 == 0: b += poly(f"{x},{top-10} {x+w},{top-10} {x+w/2},{top-70}", "#f6ecd8")
        for rr in range(3):
            for cc in range(max(2, w // 80)):
                b += win(x + 24 + cc * ((w - 48) / max(2, w // 80)), top + 40 + rr * 100, 36, 60, False).replace("#2a3148", "#8ab0c8")
        x += w; i += 1
    b += '<rect y="660" width="1600" height="240" fill="#d4c4a4"/><rect y="660" width="1600" height="14" fill="#a89878"/>'
    b += '<path d="M0 760 H1600" stroke="#c0b090" stroke-width="3"/>'
    b += '<rect width="1600" height="900" fill="#f6c870" opacity=".1"/>'
    # carriage right
    b += f'<g transform="translate(1180 760)"><rect x="-90" y="-120" width="180" height="90" rx="14" fill="#2a2a46"/><rect x="-70" y="-100" width="60" height="50" fill="#e8c88a"/><circle cx="-60" cy="-12" r="38" fill="#14121c"/><circle cx="60" cy="-12" r="38" fill="#14121c"/><circle cx="-60" cy="-12" r="14" fill="#8a7a5a"/><circle cx="60" cy="-12" r="14" fill="#8a7a5a"/><rect x="-30" y="-168" width="40" height="50" fill="#14121c"/><circle cx="-10" cy="-184" r="14" fill="#d9b08c"/><rect x="-22" y="-210" width="24" height="26" fill="#14121c"/><ellipse cx="190" cy="-70" rx="70" ry="36" fill="#4a3426"/><rect x="230" y="-130" width="22" height="70" fill="#4a3426" transform="rotate(20 240 -100)"/><rect x="140" y="-40" width="10" height="50" fill="#3a2a20"/><rect x="230" y="-40" width="10" height="50" fill="#3a2a20"/><line x1="90" y1="-70" x2="140" y2="-70" stroke="#14121c" stroke-width="5"/></g>'
    # passers-by
    b += man(160, 820, 1.0, "#6a5a48", "top") + lady(360, 810, .95, "#c88a8a") + man(1000, 790, .8, "#3a4a5a", "top") + lady(880, 840, 1.0, "#8aa88a")
    # the hero: tall, centre-left
    b += man(640, 850, 1.45, "#222a40", "top", "hold", "#e0b894")
    b += '<g transform="translate(640 850) scale(1.45)"><path d="M-14 -178 q-6 8 -4 18 M14 -178 q6 8 4 18" stroke="#3a2a22" stroke-width="5" fill="none"/><rect x="-6" y="-148" width="12" height="40" fill="#e8d8b0"/><rect x="-4" y="-146" width="8" height="30" fill="#c4432e" opacity=".8"/></g>'
    b += rect(0, 830, 1600, 70, "#d4c4a4", 'opacity=".5"')
    return svg(b, d)

# ---------- 5 night bedroom
def night_bedroom():
    d = grad("wall", "#1c2233", "#2c3550"); b = '<rect width="1600" height="900" fill="url(#wall)"/>'
    b += rect(0, 700, 1600, 200, "#1a1620") + rect(0, 690, 1600, 14, "#2a2030")
    # window with ballroom glow, right
    b += rect(1120, 140, 300, 420, "#0e1422") + '<rect x="1120" y="140" width="300" height="420" fill="none" stroke="#2a1d1a" stroke-width="12"/>'
    b += '<path d="M1270 140 v420 M1120 300 h300" stroke="#2a1d1a" stroke-width="8"/>'
    b += "".join(rect(1140 + i * 60, 360 + (i % 2) * 40, 26, 40, "#f4d27a", 'opacity=".85"') for i in range(4)) + "".join(rect(1150 + i * 70, 200, 20, 30, "#eab94e", 'opacity=".7"') for i in range(3))
    b += ''
    # waltz silhouettes on wall dissolving
    b += '<g opacity=".16" fill="#f4d27a">' + lady(900, 620, 1.1, "#f4d27a") + man(980, 620, 1.1, "#f4d27a") + lady(1580, 600, .9, "#f4d27a")[:0] + '</g>'
    b += '<g opacity=".08" fill="#f4d27a">' + lady(760, 560, .9, "#f4d27a") + man(830, 560, .9, "#f4d27a") + '</g>'
    # bed left
    b += rect(80, 560, 640, 40, "#4a3426") + rect(80, 440, 30, 400, "#3a2a20") + rect(700, 520, 24, 320, "#3a2a20")
    b += rect(110, 520, 590, 60, "#8a8aa0") + '<path d="M110 540 Q300 480 520 530 L700 560 L700 580 L110 580 Z" fill="#a8a8c0"/>'
    b += rect(114, 470, 160, 56, "#eee4d0")
    # man tossing, hugging pillow
    b += '<ellipse cx="400" cy="520" rx="150" ry="36" fill="#e8e0d4"/><circle cx="210" cy="490" r="34" fill="#e0b894"/><path d="M180 480 Q200 440 240 470 Q220 460 182 490" fill="#3a2a2a"/>'
    b += '<path d="M240 500 Q300 470 380 480 L520 520 L500 540 L260 540 Z" fill="#eee4d0"/><ellipse cx="300" cy="490" rx="50" ry="26" fill="#f8f0e0"/><path d="M270 510 q20 -26 60 -10" stroke="#e0b894" stroke-width="12" fill="none" stroke-linecap="round"/>'
    b += '<path d="M520 520 q50 -50 90 -10 l20 20" stroke="#e8e0d4" stroke-width="22" fill="none" stroke-linecap="round"/>'
    # night table with candle low, book + dried flower, papers
    b += rect(760, 600, 200, 24, "#5a3a2c") + rect(780, 624, 16, 80, DWOOD) + rect(924, 624, 16, 80, DWOOD)
    b += gl(850, 560, 280, .25) + candle(850, 600, 36) + rect(890, 584, 60, 16, "#6a3a32") + '<path d="M920 584 q8 -20 0 -34 q-10 14 0 34" fill="#d8b030"/><path d="M920 584 v14" stroke="#5c7048" stroke-width="2"/>' + paper(800, 580, 70, 6, 4)[:0]
    b += rect(1020, 560, 160, 12, "#5a3a2c") + rect(1030, 572, 12, 130, DWOOD) + rect(1160, 572, 12, 130, DWOOD) + paper(1100, 560, 120, 8, -2)
    b += '<rect x="560" y="700" width="140" height="120" fill="#10101a"/>'
    b += rect(0, 820, 1600, 80, "#14111a", 'opacity=".5"')
    return svg(b, d)

# ---------- 6 uncle study shards
def uncle_study_shards():
    d = grad("wall", "#6a4a3a", "#8a6048"); b = '<rect width="1600" height="900" fill="url(#wall)"/>'
    b += rect(0, 680, 1600, 220, "#4a3024") + rect(0, 668, 1600, 16, "#33201a")
    # bookshelves back
    for x in (60, 1260):
        b += rect(x, 120, 280, 560, "#3a2420") + "".join(rect(x + 14, 140 + i * 130, 252, 8, "#5a3a2c") for i in range(5))
        b += "".join(rect(x + 20 + j * 24, 150 + i * 130 + (j % 3) * 4, 18, 100 - (j % 3) * 4, ["#8a3a32", "#3a5a48", "#c8a050", "#4a4a6a"][(i + j) % 4]) for i in range(4) for j in range(10))
    # window centre
    b += rect(620, 120, 360, 320, "#e8c88a") + '<path d="M620 120 h360 v320 h-360 z M800 120 v320 M620 280 h360" stroke="#4a2a1c" stroke-width="10" fill="none"/>'
    b += gl(800, 300, 500, .18)
    # desk (right-centre)
    b += rect(850, 560, 480, 30, "#5a3a2c") + rect(870, 590, 400, 100, "#4a2e22") + rect(880, 690, 26, 120, DWOOD) + rect(1290, 690, 26, 120, DWOOD)
    b += rect(1000, 530, 90, 30, "#2a1c16") + rect(1020, 508, 12, 24, "#2a1c16") + '<line x1="1026" y1="508" x2="1060" y2="440" stroke="#f1e6cc" stroke-width="4"/>'
    b += f'<rect x="1180" y="470" width="90" height="90" fill="#8a6a3a"/><circle cx="1225" cy="515" r="32" fill="#f1e6cc"/><path d="M1225 515 v-22 M1225 515 l16 8" stroke="#2a1c16" stroke-width="3"/>'
    # toppled stand
    b += f'<g transform="translate(560 800) rotate(-70)"><rect width="40" height="200" fill="{DWOOD}"/><rect x="-30" y="190" width="100" height="14" fill="{DWOOD}"/></g>'
    # shards
    sh = [(600, 810, 60, 30, -20), (700, 830, 40, 24, 30), (520, 840, 50, 20, 10), (640, 850, 80, 24, -8), (760, 800, 30, 20, 40), (440, 820, 36, 18, -30)]
    for x, y, w, h, a in sh: b += f'<polygon points="{x},{y} {x+w},{y+h*.3} {x+w*.6},{y+h} {x-w*.2},{y+h*.6}" fill="#f4eee0" transform="rotate({a} {x} {y})"/><polygon points="{x},{y} {x+w*.6},{y+h} {x-w*.2},{y+h*.6}" fill="#cfc8b8" transform="rotate({a} {x} {y})"/>'
    b += '<path d="M520 830 q0 -40 -30 -60 q40 -10 70 30 q0 20 -40 30 z" fill="#f4eee0"/><path d="M500 800 l12 -22 l14 16" fill="#cfc8b8"/>'
    # uncle in dressing gown, left of centre-right
    b += f'<g transform="translate(980 840)"><rect x="-34" y="-70" width="24" height="70" fill="#2a1c20"/><rect x="8" y="-70" width="24" height="70" fill="#2a1c20"/><path d="M-50 -170 Q0 -190 50 -170 L66 -50 L-66 -50 Z" fill="#7a2f3a"/><path d="M-8 -180 L10 -60" stroke="#4a1a22" stroke-width="10"/><rect x="-40" y="-120" width="80" height="10" fill="#c8a050"/><circle cx="0" cy="-206" r="26" fill="#e0b894"/><path d="M-24 -214 Q0 -244 24 -214 Q0 -226 -24 -214" fill="#6a6a70"/><path d="M-12 -208 l10 -4 M14 -208 l-10 -4" stroke="#2a1c16" stroke-width="3"/><path d="M-6 -190 q6 -4 12 0" stroke="#7a3a2a" stroke-width="3" fill="none"/><line x1="-44" y1="-150" x2="-84" y2="-110" stroke="#7a2f3a" stroke-width="18" stroke-linecap="round"/><polygon points="-96,-118 -78,-132 -70,-108" fill="#f4eee0"/><line x1="44" y1="-150" x2="70" y2="-100" stroke="#7a2f3a" stroke-width="18" stroke-linecap="round"/></g>'
    # nephew left, arms spread, rapt
    b += man(300, 850, 1.2, "#242a42", None, "spread")
    b += '<g transform="translate(300 850) scale(1.2)"><path d="M-10 -168 q4 4 8 0 M4 -168 q4 4 8 0" stroke="#2a1c16" stroke-width="2" fill="none"/><path d="M-6 -162 q6 8 12 0" stroke="#7a3a2a" stroke-width="3" fill="none"/></g>'
    b += gl(800, 500, 520, .12) + rect(0, 830, 1600, 70, "#4a3024", 'opacity=".5"')
    return svg(b, d)

# ---------- 7 restaurant
def restaurant_counter():
    d = grad("wall", "#8a6a50", "#a88860"); b = '<rect width="1600" height="900" fill="url(#wall)"/>'
    b += rect(0, 690, 1600, 210, "#5a4030") + rect(0, 678, 1600, 14, "#3a281e")
    # big window with awning right
    b += rect(1000, 150, 520, 420, "#f4e4b8") + '<path d="M1000 150 h520 v420 h-520 z M1260 150 v420 M1000 330 h520" stroke="#4a2a1c" stroke-width="12" fill="none"/>'
    b += "".join(f'<polygon points="{1000+i*104},120 {1000+i*104+104},120 {1000+i*104+104},230 {1000+i*104},230" fill="{"#c4432e" if i%2==0 else "#f1e6cc"}"/>' for i in range(5))
    b += '<path d="M1000 230 q52 30 104 0 q52 30 104 0 q52 30 104 0 q52 30 104 0 q52 30 104 0" stroke="#7a2a1c" stroke-width="4" fill="#c4432e" opacity="0"/>'
    b += '<rect x="1000" y="330" width="520" height="240" fill="#f8ecc0" opacity=".5"/>' + gl(1260, 360, 600, .1)
    # wall decorations
    b += rect(120, 150, 180, 240, "#6a4a30") + rect(136, 166, 148, 208, "#c8a868") + rect(420, 200, 120, 160, "#6a4a30") + rect(434, 214, 92, 132, "#b88858")
    b += rect(620, 140, 260, 18, "#3a281e") + "".join(f'<path d="M{660+i*60} 158 v50 q-12 20 0 30 q12 -10 0 -30" stroke="#2a1c16" stroke-width="3" fill="#8a6a40"/>' for i in range(4))
    # table with dishes
    b += rect(300, 640, 640, 30, "#e8dcc0") + rect(300, 670, 640, 24, "#c8b898") + rect(570, 694, 24, 150, DWOOD)
    for x, c in ((420, "#f1e6cc"), (600, "#e8d8b0"), (780, "#f1e6cc")):
        b += f'<ellipse cx="{x}" cy="632" rx="64" ry="14" fill="{c}"/><ellipse cx="{x}" cy="628" rx="48" ry="9" fill="#c88a50"/><path d="M{x-14} 600 q-12 -26 4 -50 M{x+10} 600 q-12 -26 4 -56 M{x+30} 604 q-10 -22 2 -40" stroke="#f4eee0" stroke-width="8" fill="none" opacity=".6" stroke-linecap="round"/>'
    b += '<rect x="480" y="560" width="26" height="72" rx="6" fill="#4a7060"/><rect x="740" y="590" width="40" height="42" rx="6" fill="#8a2a22"/>'
    # young man seated in uniform coat, hurried (left)
    b += f'<g transform="translate(300 700)"><rect x="-70" y="-20" width="110" height="20" fill="{DWOOD}"/><path d="M-80 -20 Q-90 -150 -40 -230 L50 -230 Q70 -150 40 -20 Z" fill="#26322e"/><rect x="-6" y="-230" width="12" height="20" fill="#d9b08c"/><circle cx="2" cy="-262" r="28" fill="#e0b894"/><path d="M-26 -270 Q2 -300 30 -270 Q2 -280 -26 -270" fill="#3a2a2a"/><g fill="#d8b050"><circle cx="8" cy="-190" r="5"/><circle cx="8" cy="-160" r="5"/><circle cx="8" cy="-130" r="5"/></g><line x1="30" y1="-200" x2="100" y2="-60" stroke="#26322e" stroke-width="18" stroke-linecap="round"/><rect x="90" y="-90" width="40" height="30" fill="#f1e6cc" transform="rotate(-20 100 -70)"/></g>'
    b += rect(260, 400, 100, 6, "#d8b050", 'opacity="0"')
    # waiter right of table with napkin on arm, bewildered
    b += f'<g transform="translate(1020 850)"><rect x="-26" y="-90" width="20" height="90" fill="#f1e6cc"/><rect x="6" y="-90" width="20" height="90" fill="#f1e6cc"/><path d="M-36 -240 Q0 -256 36 -240 L40 -90 L-40 -90 Z" fill="#14121c"/><rect x="-12" y="-170" width="24" height="80" fill="#f4eee0"/><circle cx="0" cy="-266" r="22" fill="#e0b894"/><path d="M-22 -274 Q0 -296 22 -274 Q0 -282 -22 -274" fill="#2a1c16"/><path d="M-10 -266 l4 -4 M12 -266 l-4 -4" stroke="#2a1c16" stroke-width="3"/><circle cx="0" cy="-252" r="4" fill="#7a3a2a"/><line x1="-34" y1="-232" x2="-76" y2="-190" stroke="#14121c" stroke-width="16" stroke-linecap="round"/><rect x="-92" y="-206" width="22" height="48" fill="#f4eee0"/><line x1="34" y1="-232" x2="64" y2="-170" stroke="#14121c" stroke-width="16" stroke-linecap="round"/></g>'
    b += rect(0, 830, 1600, 70, "#5a4030", 'opacity=".5"')
    return svg(b, d)

# ---------- river boats (shared helper)
def boat(x, y, s, col, standing=None, rowers=2):
    g = f'<g transform="translate({x} {y}) scale({s})">'
    g += '<path d="M-220 0 L220 0 L180 50 L-180 50 Z" fill="#2a1c18"/><path d="M-230 -10 Q-250 -20 -250 -34 L-220 0 Z" fill="#2a1c18"/><path d="M-220 0 L220 0 L224 -10 L-228 -10 Z" fill="#6a3a2c"/>'
    for i, rx in enumerate((-40, 70)[:rowers]):
        g += f'<g fill="{col}"><circle cx="{rx}" cy="-96" r="14"/><path d="M{rx-20} -80 Q{rx} -92 {rx+20} -80 L{rx+22} -10 L{rx-22} -10 Z"/></g><line x1="{rx+8}" y1="-60" x2="{rx+90}" y2="-30" stroke="{col}" stroke-width="9"/><line x1="{rx+30}" y1="-50" x2="{rx+190}" y2="30" stroke="#5a3a2c" stroke-width="6"/><ellipse cx="{rx+196}" cy="34" rx="20" ry="6" fill="#5a3a2c"/>'
    return g + '</g>'

def river_boat():
    d = grad("sky", "#f4a8a0", "#f8dca0"); b = '<rect width="1600" height="900" fill="url(#sky)"/>'
    b += '<circle cx="1000" cy="360" r="140" fill="#fff0c0" opacity=".5"/><circle cx="1000" cy="360" r="60" fill="#fff6d8" opacity=".8"/>'
    # far bank with trees + railing + figure in light dress
    b += rect(0, 380, 1600, 80, "#8a9a68") + "".join(f'<circle cx="{x}" cy="{380-r}" r="{r+30}" fill="{c}"/>' for x, r, c in ((120, 40, "#4a6040"), (300, 60, "#5c7048"), (520, 36, "#4a6040"), (940, 50, "#5c7048"), (1180, 70, "#4a6040"), (1420, 44, "#5c7048")))
    b += rect(0, 420, 1600, 8, "#2a2620") + "".join(rect(x, 396, 3, 30, "#2a2620") for x in range(0, 1600, 18))
    b += lady(780, 436, .34, "#f4eee0", "#2a1c16", "wave")
    b += '<rect y="460" width="1600" height="440" fill="#d49a88"/><rect y="460" width="1600" height="440" fill="url(#w)" opacity="0"/>'
    b += "".join(f'<rect x="{x}" y="{y}" width="{w}" height="4" fill="#fff0d0" opacity=".5"/>' for x, y, w in ((100, 520, 260), (700, 500, 300), (1100, 540, 380), (300, 600, 260), (1000, 640, 300), (50, 700, 340), (1200, 760, 300)))
    b += '<path d="M0 560 Q400 540 800 560 T1600 560 L1600 900 L0 900 Z" fill="#c07a74" opacity=".35"/>'
    # boat, bow to right (towards far bank), young man standing
    b += boat(620, 700, 1.2, "#2a2438")
    b += man(900, 690, 1.15, "#1e2438", None, "up")
    b += '<ellipse cx="620" cy="770" rx="320" ry="10" fill="#fff0d0" opacity=".3"/>'
    b += rect(0, 820, 1600, 80, "#c07a74", 'opacity=".4"')
    return svg(b, d)

# ---------- 9 dacha garden gate
def dacha_garden_gate():
    d = grad("sky", "#d8a890", "#f4d8a0"); b = '<rect width="1600" height="900" fill="url(#sky)"/>'
    r = R(9)
    # river behind with boat
    b += rect(0, 400, 1600, 140, "#a8b8c8") + rect(0, 400, 1600, 10, "#e8d0a0", 'opacity=".6"') + '<path d="M0 470 H600 M900 430 H1500" stroke="#fff" opacity=".4" stroke-width="3"/>'
    b += boat(1300, 640, .5, "#2a2438", rowers=1)[:0]
    # house glowing, left
    b += rect(100, 220, 460, 340, "#9a6a4a") + poly("70,230 330,100 590,230", "#5a3a34") + rect(520, 140, 30, 90, "#4a3028")
    b += win(150, 290, 80, 120, True) + win(260, 290, 80, 120, True) + win(370, 290, 80, 120, True) + win(260, 440, 80, 100, False)[:0] + rect(280, 450, 70, 110, "#4a2a1c")
    b += gl(300, 360, 520, .22)
    # trees
    for x, y, rr, c in ((660, 340, 110, "#5c7048"), (800, 300, 120, "#6a8050"), (1500, 330, 130, "#4a6040"), (900, 360, 80, "#7a9060")):
        b += rect(x - 12, y, 24, 260, "#3a2a20") + f'<circle cx="{x}" cy="{y}" r="{rr}" fill="{c}"/><circle cx="{x-50}" cy="{y+30}" r="{rr*.7}" fill="{c}" opacity=".9"/>'
    # lilac
    for x in (60, 620, 1040): b += f'<circle cx="{x}" cy="590" r="70" fill="#4a6040"/>' + "".join(f'<circle cx="{x+r.randint(-60,60)}" cy="{570+r.randint(-40,30)}" r="{r.randint(10,18)}" fill="#a888b8"/>' for _ in range(7))
    # ground, gravel path
    b += rect(0, 600, 1600, 300, "#7a8a58") + poly("560,600 760,600 1200,900 300,900", "#d8c8a0") + poly("600,600 700,600 820,900 440,900", "#c8b890")[:0]
    # iron railing at the water edge
    b += rect(0, 520, 1600, 8, "#1a1820") + rect(0, 580, 1600, 6, "#1a1820") + "".join(f'<rect x="{x}" y="500" width="4" height="86" fill="#1a1820"/><polygon points="{x-3},500 {x+7},500 {x+2},486" fill="#1a1820"/>' for x in range(0, 1600, 26))
    # boat drawn up on bank (right)
    b += f'<g transform="translate(1340 640) scale(.6)"><path d="M-200 0 L200 0 L160 50 L-160 50 Z" fill="#2a1c18"/><rect x="-200" y="-10" width="400" height="12" fill="#6a3a2c"/></g>'
    # people
    b += man(560, 840, 1.25, "#1e2236", None, "hold") + lady(900, 830, 1.2, "#f4eee0", "#4a2a1c", "cup")
    b += rect(0, 830, 1600, 70, "#7a8a58", 'opacity=".45"')
    return svg(b, d)

# ---------- 10 drawing room
def lyubetsky_drawing_room():
    d = grad("wall", "#d8b080", "#c89a6a"); b = '<rect width="1600" height="900" fill="url(#wall)"/>'
    b += rect(0, 700, 1600, 200, "#7a4a34") + rect(0, 690, 1600, 14, "#4a2c20")
    b += "".join(rect(x, 80, 26, 610, "#e0c490", 'opacity=".5"') for x in range(30, 1600, 120))
    # window with curtains and plants, left; parrot cage
    b += rect(90, 150, 320, 380, "#f8dc9c") + '<path d="M90 150 h320 v380 h-320 z M250 150 v380 M90 330 h320" stroke="#4a2a1c" stroke-width="10" fill="none"/>' + '<path d="M60 130 L200 130 Q150 330 120 540 L60 540 Z M440 130 L300 130 Q350 330 380 540 L440 540 Z" fill="#b84a3a"/>'
    b += rect(150, 540, 200, 20, "#4a2a1c") + f'<g transform="translate(250 540)"><rect x="-4" y="-170" width="8" height="30" fill="#2a1c16"/><path d="M-50 -140 Q0 -190 50 -140 L50 -10 L-50 -10 Z" fill="none" stroke="#2a1c16" stroke-width="4"/>' + "".join(f'<line x1="{x}" y1="-140" x2="{x}" y2="-10" stroke="#2a1c16" stroke-width="2"/>' for x in range(-40, 50, 16)) + '<ellipse cx="0" cy="-60" rx="16" ry="26" fill="#5c9a48"/><circle cx="6" cy="-92" r="12" fill="#c4432e"/><path d="M10 -94 l14 6 l-12 6" fill="#e8b84e"/></g>'
    b += f'<g><rect x="60" y="500" width="40" height="40" fill="#b85a3a"/><circle cx="80" cy="480" r="30" fill="{LEAF}"/><circle cx="70" cy="460" r="8" fill="#c4432e"/></g>'
    # piano background centre-right
    b += rect(700, 420, 300, 260, "#2a1c1a") + rect(680, 440, 340, 20, "#3a2a24") + rect(720, 560, 260, 30, "#f1e6cc") + "".join(rect(722 + i * 20, 560, 2, 30, "#2a1c16") for i in range(13)) + rect(730, 680, 16, 40, "#2a1c1a") + rect(950, 680, 16, 40, "#2a1c1a")
    b += rect(780, 470, 140, 90, "#f1e6cc", 'opacity=".5"')
    # plate of berries + small table
    b += rect(1020, 620, 150, 14, "#5a3a2c") + rect(1085, 634, 20, 80, DWOOD) + '<ellipse cx="1095" cy="614" rx="44" ry="8" fill="#f1e6cc"/>' + "".join(f'<circle cx="{1070+i*14}" cy="{604-(i%2)*4}" r="8" fill="#8a2a3a"/>' for i in range(4))
    # armchair + elderly lady dozing (centre-right)
    b += rect(1180, 500, 230, 250, "#7a2f3a") + rect(1150, 590, 60, 180, "#6a2530") + rect(1390, 590, 60, 180, "#6a2530") + rect(1210, 640, 190, 140, "#8a3a46")
    b += f'<g transform="translate(1305 660)"><path d="M-50 100 Q-60 -40 -30 -80 L30 -80 Q60 -30 50 100 Z" fill="#4a4a5a"/><circle cx="6" cy="-108" r="26" fill="#e6c4a4"/><path d="M-22 -118 Q6 -146 34 -118 Q10 -124 -22 -118" fill="#d8d8d8"/><path d="M-14 -126 h40 v-14 h-40 z" fill="#f4eee0"/><path d="M-8 -108 q6 4 12 0" stroke="#2a1c16" stroke-width="3" fill="none"/><rect x="-44" y="-24" width="90" height="26" fill="#a85a4a"/><rect x="-30" y="-20" width="34" height="44" fill="#2a3a5a"/></g>'
    # standing girl and young man by her
    b += lady(560, 850, 1.1, "#8aa0c8", "#3a2a22") + man(430, 850, 1.1, "#222a3a", None, "hold")
    b += gl(250, 340, 500, .18)
    b += rect(0, 830, 1600, 70, "#7a4a34", 'opacity=".5"')
    return svg(b, d)

# ---------- 11 riverbank twilight
def riverbank_twilight():
    d = grad("sky", "#2c3550", "#c8b8c0"); b = '<rect width="1600" height="900" fill="url(#sky)"/>'
    b += stars(R(11), 30, 1600, 200)
    b += rect(0, 440, 1600, 50, "#3a4060") + "".join(rect(x, 420, 30 + (x % 3) * 10, 30, "#2a2e48") for x in range(0, 1600, 90))
    b += "".join(f'<rect x="{x}" y="{y}" width="8" height="10" fill="#f4d27a"/>' for x, y in ((120, 450), (250, 456), (410, 448), (820, 452), (1150, 450), (1330, 454), (1500, 450)))
    b += '<rect y="470" width="1600" height="430" fill="#aab0c8"/>' + '<rect y="470" width="1600" height="60" fill="#e0d4d4" opacity=".4"/>'
    b += "".join(f'<rect x="{x}" y="{y}" width="{w}" height="3" fill="#fff" opacity=".4"/>' for x, y, w in ((200, 560, 260), (800, 600, 300), (1100, 540, 220), (400, 660, 300)))
    b += "".join(f'<rect x="{x}" y="{480}" width="8" height="40" fill="#f4d27a" opacity=".5"/>' for x in (120, 410, 1150, 1500))
    # bridge distant
    b += '<path d="M780 456 Q1000 400 1220 456 L1220 466 L780 466 Z" fill="#2a3048"/>' + "".join(rect(x, 456, 6, 22, "#2a3048") for x in range(800, 1220, 60))
    # trees arching left and right
    b += '<path d="M-20 0 L-20 700 L120 700 Q140 400 330 220 Q520 60 760 0 Z" fill="#1a2030"/><path d="M1620 0 L1620 700 L1460 700 Q1420 380 1280 220 Q1140 60 960 0 Z" fill="#1e2438"/>'
    b += "".join(f'<circle cx="{x}" cy="{y}" r="{rr}" fill="#1a2030"/>' for x, y, rr in ((300, 160, 110), (520, 60, 100), (1300, 150, 120), (1100, 40, 90)))
    # embankment
    b += rect(0, 700, 1600, 200, "#2e3a3a") + poly("0,700 1600,700 1600,720 0,720", "#222c2c")
    b += rect(300, 640, 760, 10, "#14121c") + rect(300, 680, 760, 6, "#14121c") + "".join(rect(x, 640, 5, 70, "#14121c") for x in range(300, 1070, 34))
    # couple leaning
    b += f'<g transform="translate(620 700)"><rect x="-26" y="-90" width="20" height="90" fill="#10131d"/><rect x="6" y="-90" width="20" height="90" fill="#10131d"/><path d="M-30 -180 Q0 -194 30 -180 L34 -80 L-34 -80 Z" fill="#10131d"/><circle cx="0" cy="-206" r="17" fill="#c8a888"/><path d="M-17 -208 Q0 -228 17 -208 Q0 -214 -17 -208" fill="#2a1c16"/><line x1="26" y1="-160" x2="60" y2="-110" stroke="#10131d" stroke-width="12" stroke-linecap="round"/></g>'
    b += lady(740, 700, 1.1, "#e8e0e8", "#3a2a22")
    b += '<g transform="translate(740 700) scale(1.1)"><line x1="-14" y1="-146" x2="-60" y2="-120" stroke="#e6c4a4" stroke-width="7"/></g>'
    # book in grass
    b += rect(1180, 810, 90, 14, "#6a3a32") + rect(1184, 806, 82, 6, "#f1e6cc") + "".join(f'<path d="M{x} 840 l4 -20 l4 20" stroke="#3a5a3a" stroke-width="3" fill="none"/>' for x in range(1150, 1320, 14))
    b += rect(0, 830, 1600, 70, "#2e3a3a", 'opacity=".5"')
    return svg(b, d)

FILES = dict(bronze_horseman=bronze_horseman, department_hall=department_hall, office_desk=office_desk, nevsky_walk=nevsky_walk,
             night_bedroom=night_bedroom, uncle_study_shards=uncle_study_shards, restaurant_counter=restaurant_counter, river_boat=river_boat,
             dacha_garden_gate=dacha_garden_gate, lyubetsky_drawing_room=lyubetsky_drawing_room, riverbank_twilight=riverbank_twilight)
if __name__ == "__main__":
    for n, fn in FILES.items():
        open(os.path.join(OUT, n + ".svg"), "w", encoding="utf-8").write(fn()); print("wrote", n)
