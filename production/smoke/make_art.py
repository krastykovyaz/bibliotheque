#!/usr/bin/env python3
"""Illustrations and covers for "Smoke" (SVG, house style; helpers from poor-folk/make_art.py). Run from this folder.
Scenes: Baden-Baden promenade, a gas-lit road at night, the ball, a hotel room, an avenue, a sleepless night, a hotel stair, a dawn letter, a train in smoke."""
import random, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "poor-folk"))
os.chdir(os.path.dirname(os.path.abspath(__file__)))
import make_art as _pf
svg, sky, stars, win, lamp, person = _pf.svg, _pf.sky, _pf.stars, _pf.win, _pf.lamp, _pf.person
PAPER, GOLD = _pf.PAPER, _pf.GOLD
os.makedirs("art", exist_ok=True)
GREEN, DGREEN, STONE, ROSE = "#4f6a47", "#2f4632", "#c9b48a", "#b8554a"

def tree(x, y, s=1.0, col=GREEN):
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-10" y="-120" width="20" height="120" fill="#3a2a20"/>'
            f'<circle cx="0" cy="-170" r="90" fill="{col}"/><circle cx="-60" cy="-130" r="60" fill="{col}"/><circle cx="62" cy="-135" r="62" fill="{col}"/></g>')

def hill(color, y, amp, seed, w=1600, h=900):
    r = random.Random(seed); pts = [f"0,{h}"]
    for x in range(0, w + 80, 80): pts.append(f"{x},{y - r.randint(0, amp)}")
    pts.append(f"{w},{h}"); return f'<polygon points="{" ".join(pts)}" fill="{color}"/>'

def lady(x, y, s=1.0, col="#7a2f3a"):
    return (f'<g transform="translate({x} {y}) scale({s})" fill="{col}"><circle cx="0" cy="-132" r="14"/><path d="M-18 -114 Q0 -124 18 -114 L58 0 L-58 0 Z"/>'
            f'<ellipse cx="0" cy="-150" rx="26" ry="8" fill="{PAPER}" opacity=".9"/></g>')

# 1 Baden-Baden, the promenade before the Konversation, August afternoon (parts I-IV)
def a1():
    d, b = sky("#9cc2d8", "#f3e4b8"); r = random.Random(1)
    b += hill("#6f8f7a", 470, 70, 3) + hill("#4f6f5a", 540, 50, 4)
    b += f'<rect x="300" y="430" width="760" height="260" fill="{STONE}"/><polygon points="280,430 680,330 1080,430" fill="#8f6a4a"/>'
    b += "".join(f'<rect x="{350+i*85}" y="470" width="30" height="220" fill="#f1e6cc"/>' for i in range(8))
    b += f'<rect x="0" y="690" width="1600" height="210" fill="#d9c9a2"/><rect x="0" y="690" width="1600" height="8" fill="#a8905a"/>'
    for x in (120, 1380, 1520): b += tree(x, 700, 1.2)
    b += tree(1250, 700, 1.0, DGREEN)
    cols = ["#7a2f3a", "#2f3f6a", "#5a4a2a", "#3a5a4a", "#8a5a3a", "#1d2340"]
    for i in range(14):
        x = 120 + i * 105 + r.randint(-20, 20); s = r.uniform(.7, 1.0) * 1.2
        b += (lady(x, 840, s, r.choice(cols)) if i % 2 else person(x, 840, s, r.choice(cols)))
    return svg(b, d)

# 2 a gas-lit road at night, two men talking (Potugin's walk) (parts V-VII)
def a2():
    d, b = sky("#12162c", "#2e3556"); r = random.Random(2)
    b += stars(r, 50, 1600, 300) + hill("#1c2a3a", 560, 90, 5) + hill("#141f2c", 640, 50, 6)
    b += '<rect y="700" width="1600" height="200" fill="#1a1d27"/><path d="M0 704 H1600" stroke="#3d4866" stroke-width="3"/>'
    for x in (200, 560, 920, 1280): b += lamp(x, 540, 160)
    for x in (80, 1480): b += tree(x, 700, 1.4, DGREEN)
    b += person(700, 790, 1.5) + person(860, 790, 1.5, "#0c0f18")
    return svg(b, d)

# 3 the ball in the Hall of Nobility (parts VIII-X)
def a3():
    d, b = sky("#3a1f2a", "#8a5a3a"); r = random.Random(3)
    b += '<rect width="1600" height="900" fill="#3a2a2a"/><rect y="640" width="1600" height="260" fill="#8a6a44"/>'
    b += "".join(f'<rect x="{80+i*300}" y="120" width="120" height="460" fill="#241a22"/><rect x="{86+i*300}" y="126" width="108" height="448" fill="{GOLD}" opacity=".18"/>' for i in range(5))
    for cx in (400, 800, 1200):
        b += f'<circle cx="{cx}" cy="150" r="120" fill="{GOLD}" opacity=".2"/><rect x="{cx-2}" y="0" width="4" height="110" fill="#20161a"/>' + "".join(f'<circle cx="{cx-70+k*28}" cy="{120+abs(k-2.5)*8}" r="9" fill="#f9e7a3"/>' for k in range(6))
    for i in range(8):
        x = 160 + i * 190; c = r.choice(["#f1e6cc", "#c4432e", "#2f3f6a", "#5a2f5a", "#e3c27a"])
        b += lady(x, 800, 1.5, c) if i % 2 == 0 else person(x + 60, 800, 1.5, "#15131c")
    return svg(b, d)

# 4 a hotel room in Baden: window, table, an open book and a letter (parts XI-XIII)
def a4():
    d, b = sky("#e8d7ae", "#c9b48a")
    b += '<rect width="1600" height="900" fill="#d8c79c"/><rect y="680" width="1600" height="220" fill="#7a5a3a"/>'
    b += f'<rect x="980" y="130" width="420" height="520" fill="#9cc2d8"/>' + hill("#4f6f5a", 560, 60, 8)[:0]
    b += f'<polygon points="980,650 1400,650 1400,500 1300,470 1180,520 1080,470 980,520" fill="#5f8a6a"/>'
    b += f'<rect x="980" y="130" width="420" height="520" fill="none" stroke="#3a2a20" stroke-width="12"/><line x1="1190" y1="130" x2="1190" y2="650" stroke="#3a2a20" stroke-width="8"/><line x1="980" y1="360" x2="1400" y2="360" stroke="#3a2a20" stroke-width="8"/>'
    b += f'<path d="M940 120 L1060 120 Q1020 380 960 640 L940 640 Z" fill="{ROSE}" opacity=".85"/><path d="M1440 120 L1320 120 Q1360 380 1420 640 L1440 640 Z" fill="{ROSE}" opacity=".85"/>'
    b += '<rect x="300" y="610" width="520" height="30" fill="#5a3a24"/><rect x="330" y="640" width="24" height="200" fill="#4a2f1c"/><rect x="770" y="640" width="24" height="200" fill="#4a2f1c"/>'
    b += f'<path d="M450 600 L560 575 L670 600 L670 612 L560 588 L450 612 Z" fill="{PAPER}"/><rect x="600" y="560" width="70" height="44" fill="{PAPER}" stroke="#b9a98a"/>'
    b += person(240, 830, 1.9, "#1d2340")
    return svg(b, d)

# 5 an avenue in the Black Forest park, a riding party in the distance (parts XIV-XV)
def a5():
    d, b = sky("#a9cfe0", "#f0e2b4"); r = random.Random(5)
    b += hill("#7a9a7a", 430, 60, 9) + hill("#4f6f5a", 520, 40, 10)
    b += '<polygon points="560,900 1040,900 820,470 780,470" fill="#d2bf90"/>'
    for i in range(6):
        y = 560 + i * 60; s = .5 + i * .22
        b += tree(610 - i * 110 - 40, y + 70, s, GREEN) + tree(1000 + i * 110 + 40, y + 70, s, DGREEN)
    b += lady(780, 640, .7, "#2f3f6a") + person(840, 640, .7, "#3a2a20") + lady(700, 700, .9, "#7a2f3a")
    return svg(b, d)

# 6 a sleepless night: a candle, a window, a man's silhouette (parts XVI-XVIII)
def a6():
    d, b = sky("#101426", "#232a46"); r = random.Random(6)
    b += stars(r, 70, 1600, 420) + hill("#0f1626", 640, 60, 11)
    b += f'<rect x="0" y="0" width="1600" height="900" fill="none"/>'
    b += '<rect x="1000" y="120" width="360" height="520" fill="#141b33"/><rect x="1000" y="120" width="360" height="520" fill="none" stroke="#3a2a20" stroke-width="12"/><line x1="1180" y1="120" x2="1180" y2="640" stroke="#3a2a20" stroke-width="8"/><line x1="1000" y1="330" x2="1360" y2="330" stroke="#3a2a20" stroke-width="8"/>'
    b += '<circle cx="1280" cy="210" r="46" fill="#f6e3a0" opacity=".9"/><circle cx="1304" cy="196" r="42" fill="#141b33"/>'
    b += '<rect y="700" width="1600" height="200" fill="#241a1c"/>'
    b += f'<circle cx="480" cy="560" r="300" fill="{GOLD}" opacity=".13"/><circle cx="480" cy="560" r="130" fill="{GOLD}" opacity=".2"/><rect x="300" y="640" width="360" height="22" fill="#4a2f28"/><rect x="460" y="570" width="20" height="72" fill="{PAPER}"/><path d="M470 540 q-12 18 0 26 q12 -8 0 -26" fill="{GOLD}"/>'
    b += person(700, 700, 2.0, "#0b0d16")
    return svg(b, d)

# 7 the stair of a hotel: a girl and a doorway of light (parts XIX-XXI)
def a7():
    d, b = sky("#3a2a30", "#6a4a3a")
    b += '<rect width="1600" height="900" fill="#4a3030"/>'
    for i in range(9): b += f'<polygon points="{240+i*60},{820-i*60} {1360-i*60},{820-i*60} {1360-i*60},{880-i*60} {240+i*60},{880-i*60}" fill="{["#7a2f3a","#6a2630"][i%2]}"/>'
    b += f'<rect x="700" y="130" width="200" height="300" fill="{GOLD}" opacity=".9"/><rect x="700" y="130" width="200" height="300" fill="none" stroke="#20161a" stroke-width="10"/>'
    b += f'<circle cx="800" cy="300" r="260" fill="{GOLD}" opacity=".15"/>'
    b += lady(800, 440, 1.3, "#20161a") + person(1220, 800, 1.5, "#12151f")
    b += "".join(f'<rect x="{150}" y="{140+i*0}" width="0" height="0"/>' for i in range(0))
    b += lamp(240, 560, 220) + lamp(1360, 560, 220)
    return svg(b, d)

# 8 dawn, a letter being written: a desk by the window with the first light (parts XXII-XXV)
def a8():
    d, b = sky("#2a2f55", "#e8a074"); r = random.Random(8)
    b += stars(r, 20, 1600, 160) + hill("#4a4a6a", 520, 60, 12) + hill("#2f3550", 600, 40, 13)
    b += '<rect x="880" y="110" width="420" height="500" fill="none" stroke="#2a1d1a" stroke-width="14"/><line x1="1090" y1="110" x2="1090" y2="610" stroke="#2a1d1a" stroke-width="8"/>'
    b += '<rect y="620" width="1600" height="280" fill="#2a1f22"/>'
    b += f'<rect x="260" y="650" width="660" height="26" fill="#4a2f28"/><rect x="300" y="676" width="24" height="200" fill="#3a2420"/><rect x="860" y="676" width="24" height="200" fill="#3a2420"/>'
    b += f'<path d="M440 640 L590 616 L740 640 L740 652 L590 628 L440 652 Z" fill="{PAPER}"/><rect x="760" y="560" width="22" height="84" fill="{PAPER}"/><path d="M771 534 q-12 20 0 28 q12 -8 0 -28" fill="{GOLD}"/>'
    b += f'<path d="M0 760 q200 -30 400 0 t400 0" stroke="{GOLD}" stroke-width="3" fill="none" opacity=".4"/>' + person(540, 690, 1.9, "#0c0f18")
    return svg(b, d)

# 9 a train drawing its smoke over the Black Forest (parts XXVI-XXVIII)
def a9():
    d, b = sky("#a9b8c4", "#e9e0cc"); r = random.Random(9)
    b += hill("#8a9aa0", 420, 80, 14) + hill("#6a7f80", 520, 60, 15) + hill("#4f6a5a", 640, 40, 16)
    for i in range(7):
        b += f'<circle cx="{900-i*95+r.randint(-20,20)}" cy="{330-i*20+r.randint(-15,15)}" r="{50+i*18}" fill="#f4efe4" opacity="{0.9-i*.1:.2f}"/>'
    b += '<rect y="740" width="1600" height="160" fill="#3a3a40"/><rect y="760" width="1600" height="8" fill="#6a6a70"/><rect y="800" width="1600" height="8" fill="#6a6a70"/>'
    b += '<rect x="880" y="610" width="420" height="120" fill="#1f2230"/><rect x="1180" y="540" width="100" height="90" fill="#1f2230"/><rect x="1030" y="540" width="40" height="80" fill="#1f2230"/><rect x="900" y="660" width="100" height="40" fill="#3a3a40"/>'
    b += "".join(f'<circle cx="{930+i*85}" cy="738" r="26" fill="#10131d"/><circle cx="{930+i*85}" cy="738" r="9" fill="#6a6a70"/>' for i in range(5))
    b += f'<circle cx="1060" cy="520" r="44" fill="#f4efe4" opacity=".9"/>'
    b += "".join(f'<rect x="{1320+i*110}" y="640" width="100" height="90" fill="#2a2f4a"/><rect x="{1335+i*110}" y="655" width="30" height="30" fill="{GOLD}"/>' for i in range(2))
    return svg(b, d)

def cover(ru=False):
    r = random.Random(21); d, b = sky("#232a4a", "#c98a6a", 3000, 3000)
    b += stars(r, 60, 3000, 800)
    b += hill("#3a4a62", 1700, 220, 30, 3000, 3000) + hill("#2a3552", 1950, 160, 31, 3000, 3000)
    # a train and drifting smoke
    for i in range(10):
        b += f'<circle cx="{1900-i*180+r.randint(-40,40)}" cy="{1300-i*30+r.randint(-30,30)}" r="{80+i*34}" fill="#f1e6cc" opacity="{0.55-i*.04:.2f}"/>'
    b += '<rect y="2250" width="3000" height="750" fill="#161a2a"/><rect y="2250" width="3000" height="16" fill="#3a4066"/>'
    b += '<rect x="1800" y="1980" width="800" height="240" fill="#0d1020"/><rect x="2380" y="1830" width="200" height="170" fill="#0d1020"/><rect x="2060" y="1800" width="80" height="190" fill="#0d1020"/>'
    b += "".join(f'<circle cx="{1900+i*150}" cy="2220" r="46" fill="#05060c"/>' for i in range(5))
    b += "".join(f'<rect x="{1900+i*170}" y="2040" width="60" height="70" fill="{GOLD}" opacity=".8"/>' for i in range(4))
    b += f'<g transform="translate(700 2480) scale(2.4)">' + person(0, 0, 1.0, "#05060c", bundle=True) + '</g>'
    b += lamp(1100, 2100, 360)
    A, T = ("ИВАН ТУРГЕНЕВ", ["Дым"]) if ru else ("IVAN TURGENEV", ["Smoke"])
    fs = 520
    b += f'<text x="1500" y="330" text-anchor="middle" font-family="Georgia, serif" font-size="92" letter-spacing="30" fill="#e3c27a">{A}</text>'
    for i, line in enumerate(T):
        b += f'<text x="1500" y="{760 + i*(fs+10)}" text-anchor="middle" font-family="Georgia, serif" font-weight="bold" font-size="{fs}" fill="{PAPER}">{line}</text>'
    yy = 760 + (len(T)-1)*(fs+10) + 110
    b += f'<rect x="1200" y="{yy}" width="600" height="8" fill="#e3c27a"/><rect x="1330" y="{yy+30}" width="340" height="5" fill="#e3c27a"/>'
    return svg(b, d, 3000, 3000)

FILES = {"baden_promenade": a1, "gaslit_road": a2, "ball_hall": a3, "hotel_room": a4, "park_avenue": a5, "sleepless_night": a6, "hotel_stair": a7, "dawn_letter": a8, "train_smoke": a9,
         "cover": lambda: cover(False), "cover_ru": lambda: cover(True)}
for n, f in FILES.items():
    open(f"art/{n}.svg", "w", encoding="utf-8").write(f()); print("wrote", n)
