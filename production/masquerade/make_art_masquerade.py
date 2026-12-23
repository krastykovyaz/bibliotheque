#!/usr/bin/env python3
"""Illustrations for "Masquerade" as flat SVG in the house style: one picture per act (1_masquerade, 2_cards, 3_ice, 4_wake) and the cover (EN/RU).
Run in this folder:  python3 make_art_masquerade.py"""
import random, math
OUT = "art"
GOLD, INK, PAPER = "#e3b85c", "#2a1f1a", "#f6ecd2"
def R(s): return random.Random(s)
def svg(body, defs="", w=1600, h=900):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}"><defs>{defs}</defs>{body}</svg>'
def grad(i, c1, c2): return f'<linearGradient id="{i}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient>'
def glow(i, c): return f'<radialGradient id="{i}"><stop offset="0" stop-color="{c}" stop-opacity=".85"/><stop offset="1" stop-color="{c}" stop-opacity="0"/></radialGradient>'

def candle(x, y, s=1.0, c="#f6ecd2"):
    return (f'<circle cx="{x}" cy="{y-70*s}" r="{70*s}" fill="url(#gl)"/><rect x="{x-7*s}" y="{y-42*s}" width="{14*s}" height="{42*s}" fill="{c}"/>'
            f'<ellipse cx="{x}" cy="{y-50*s}" rx="{6*s}" ry="{13*s}" fill="#ffd36b"/><ellipse cx="{x}" cy="{y-48*s}" rx="{3*s}" ry="{7*s}" fill="#fff3c4"/>')

def mask(x, y, s, col="#f1ece0", trim=GOLD, flip=False):
    """a half-mask face seen from the front, centred at x,y"""
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-46 -8 Q-46 -34 0 -34 Q46 -34 46 -8 Q40 16 22 18 Q8 8 0 10 Q-8 8 -22 18 Q-40 16 -46 -8Z" fill="{col}" stroke="{trim}" stroke-width="3"/>'
            f'<path d="M-34 -6 Q-22 -16 -10 -6 Q-22 4 -34 -6Z" fill="{INK}"/><path d="M34 -6 Q22 -16 10 -6 Q22 4 34 -6Z" fill="{INK}"/>'
            f'<path d="M-46 -20 L-62 -34 M46 -20 L62 -34" stroke="{trim}" stroke-width="4"/><circle cx="0" cy="-26" r="4" fill="{trim}"/></g>')

def domino(x, y, s, cloak, maskc="#f1ece0", hat=None, flip=False):
    sx = -1 if flip else 1
    g = f'<g transform="translate({x} {y}) scale({s*sx} {s})"><ellipse cx="0" cy="2" rx="62" ry="9" fill="#000" opacity=".25"/>'
    g += f'<path d="M-30 -150 L30 -150 L40 -70 L74 0 L-74 0 L-40 -70Z" fill="{cloak}"/><path d="M-22 -150 L22 -150 L0 -60Z" fill="#000" opacity=".18"/>'
    g += f'<circle cx="0" cy="-176" r="27" fill="#e6bf9a"/><path d="M-28 -180 Q0 -214 28 -180 L28 -168 Q0 -192 -28 -168Z" fill="{cloak}"/>'
    g += f'<path d="M-24 -178 Q0 -190 24 -178 L22 -166 Q0 -158 -22 -166Z" fill="{maskc}" stroke="{GOLD}" stroke-width="2"/><rect x="-14" y="-176" width="8" height="4" fill="{INK}"/><rect x="6" y="-176" width="8" height="4" fill="{INK}"/>'
    if hat: g += hat
    g += '</g>'
    return g

def person(x, y, s, body, hair="#2a1f1a", sex="m", flip=False, skin="#e6bf9a", dress=None):
    sx = -1 if flip else 1
    g = f'<g transform="translate({x} {y}) scale({s*sx} {s})"><ellipse cx="0" cy="2" rx="60" ry="9" fill="#000" opacity=".22"/>'
    if sex == "f":
        g += f'<path d="M-24 -132 L24 -132 L30 -70 L68 0 L-68 0 L-30 -70Z" fill="{dress or body}"/><path d="M-24 -132 L24 -132 L28 -76 L-28 -76Z" fill="{body}"/>'
        g += f'<circle cx="0" cy="-158" r="25" fill="{skin}"/><path d="M-27 -160 Q-26 -194 0 -192 Q27 -194 27 -160 Q18 -178 0 -176 Q-18 -178 -27 -160Z" fill="{hair}"/><circle cx="0" cy="-196" r="11" fill="{hair}"/>'
    else:
        g += f'<rect x="-20" y="-76" width="15" height="76" fill="#1d1d26"/><rect x="5" y="-76" width="15" height="76" fill="#1d1d26"/><rect x="-23" y="-6" width="19" height="9" fill="#0d0b0a"/><rect x="4" y="-6" width="19" height="9" fill="#0d0b0a"/>'
        g += f'<path d="M-28 -78 L-24 -146 L24 -146 L28 -78Z" fill="{body}"/><rect x="-40" y="-142" width="14" height="62" rx="6" fill="{body}"/><rect x="26" y="-142" width="14" height="62" rx="6" fill="{body}"/>'
        g += f'<circle cx="0" cy="-166" r="25" fill="{skin}"/><path d="M-26 -168 Q-24 -198 0 -196 Q26 -198 26 -168 Q16 -180 0 -178 Q-16 -180 -26 -168Z" fill="{hair}"/>'
    g += f'<circle cx="-8" cy="{-160 if sex=="f" else -168}" r="2.2" fill="{INK}"/><circle cx="8" cy="{-160 if sex=="f" else -168}" r="2.2" fill="{INK}"/></g>'
    return g

def stars(seed, n, y1, col="#f6ecd2"):
    r = R(seed); return "".join(f'<circle cx="{r.randint(0,1600)}" cy="{r.randint(0,y1)}" r="{r.choice([1.5,2,2.5,3])}" fill="{col}" opacity="{r.uniform(.3,.9):.2f}"/>' for _ in range(n))

def chandelier(x, y):
    g = f'<line x1="{x}" y1="0" x2="{x}" y2="{y}" stroke="{GOLD}" stroke-width="4"/><ellipse cx="{x}" cy="{y}" rx="130" ry="18" fill="{GOLD}"/>'
    for k in range(-4, 5):
        cx = x + k * 30
        g += f'<rect x="{cx-4}" y="{y-34}" width="8" height="30" fill="{PAPER}"/><ellipse cx="{cx}" cy="{y-40}" rx="5" ry="10" fill="#ffd36b"/><circle cx="{cx}" cy="{y-44}" r="34" fill="url(#gl)"/>'
    for k in range(-3, 4):
        g += f'<path d="M{x+k*36} {y+14} l-6 28 l12 0Z" fill="#cfe6ee" opacity=".85"/>'
    return g

def act1():
    d = grad("w", "#2d1b3d", "#6b3a55") + glow("gl", "#ffd36b")
    b = '<rect width="1600" height="900" fill="url(#w)"/>'
    for x in (120, 480, 840, 1200, 1500):                       # columns
        b += f'<rect x="{x}" y="0" width="64" height="680" fill="#a07a55" opacity=".55"/><rect x="{x-12}" y="650" width="88" height="40" fill="#c9a06a" opacity=".6"/>'
    for x in (300, 660, 1020, 1380):                              # tall windows
        b += f'<rect x="{x}" y="120" width="90" height="360" rx="45" fill="#1a1232"/><rect x="{x+6}" y="126" width="78" height="348" rx="40" fill="#2c2a58"/>'
    b += '<rect y="640" width="1600" height="260" fill="#5b3026"/>' + "".join(f'<rect x="{x}" y="640" width="2" height="260" fill="#00000030"/>' for x in range(0, 1600, 100))
    b += chandelier(800, 190) + chandelier(330, 150) + chandelier(1270, 150)
    b += '<path d="M120 700 h260 v-60 q0 -30 -30 -30 h-200 q-30 0 -30 30Z" fill="#7a2f3d"/><rect x="120" y="700" width="260" height="22" fill="#4a1b25"/>'   # sofa
    cl = ["#7a2f3d", "#2f4c7a", "#3d6b4a", "#6a4a8a", "#b0762a", "#2a2a34"]
    r = R(4)
    for i, x in enumerate((470, 620, 760, 905, 1060, 1210, 1350)):
        b += domino(x, 800 + (i % 3) * 14, .95 + (i % 3) * .08, cl[i % 6], flip=i % 2 == 0)
    b += person(300, 700, .9, "#2a2a34", sex="m") + domino(214, 706, .85, "#7a2f3d")                 # the Prince and a masked woman on the sofa side
    b += '<ellipse cx="1000" cy="880" rx="70" ry="14" fill="#000" opacity=".25"/><circle cx="1000" cy="868" r="22" fill="none" stroke="#ffd36b" stroke-width="7"/><circle cx="1000" cy="868" r="22" fill="none" stroke="#fff3c4" stroke-width="2" opacity=".8"/>'  # bracelet
    b += mask(1480, 760, 1.5, "#f1ece0") + '<rect x="1476" y="780" width="6" height="140" fill="#caa86a"/>'
    return svg(b, d)

def act2():
    d = grad("w", "#14202e", "#2e3f55") + glow("gl", "#ffd36b")
    b = '<rect width="1600" height="900" fill="url(#w)"/>'
    b += '<rect x="0" y="560" width="1600" height="340" fill="#3a2418"/><rect x="0" y="540" width="1600" height="28" fill="#5a3a24"/>'
    b += '<rect x="1200" y="140" width="260" height="360" fill="#1a1d33"/><rect x="1210" y="150" width="115" height="340" fill="#2a3a6a"/><rect x="1335" y="150" width="115" height="340" fill="#2a3a6a"/><circle cx="1280" cy="260" r="40" fill="#f6ecd2" opacity=".9"/>'
    b += '<rect x="150" y="120" width="300" height="190" fill="#4a2a30" stroke="#caa86a" stroke-width="10"/><path d="M170 290 l60 -90 l50 60 l50 -40 l90 70Z" fill="#6a4048"/>'
    b += '<ellipse cx="800" cy="640" rx="470" ry="96" fill="#14502e"/><ellipse cx="800" cy="618" rx="470" ry="96" fill="#1f7a46"/>'          # card table
    b += '<rect x="780" y="720" width="40" height="150" fill="#2a1a10"/><ellipse cx="800" cy="880" rx="140" ry="16" fill="#000" opacity=".3"/>'
    r = R(5)
    for k in range(9):
        x, y, a = 520 + r.randint(0, 560), 590 + r.randint(0, 50), r.randint(-40, 40)
        b += f'<g transform="translate({x} {y}) rotate({a})"><rect x="-22" y="-32" width="44" height="64" rx="5" fill="#f6ecd2"/><text x="-12" y="-6" font-family="Georgia" font-size="24" fill="{"#a8302f" if k%2 else INK}">{"♥♠♦♣"[k%4]}</text></g>'
    for k in range(7):
        b += f'<circle cx="{700+k*18}" cy="{612+(k%2)*5}" r="13" fill="{GOLD}" stroke="#a07a2a" stroke-width="2"/>'
    b += candle(420, 590, 1.3) + candle(1180, 590, 1.3)
    b += person(430, 640, 1.65, "#2a2a34", hair="#1d1612", flip=False) + person(1170, 640, 1.65, "#3a4a3a", hair="#6a4a2a", flip=True)
    b += candle(620, 600, 1.3) + candle(980, 600, 1.3)
    b += f'<g transform="translate(800 470) rotate(-14)"><rect x="-26" y="-38" width="52" height="76" rx="6" fill="#f6ecd2"/><text x="-14" y="-4" font-family="Georgia" font-size="30" fill="#a8302f">♥</text></g>'
    return svg(b, d)

def act3():
    d = grad("w", "#30203e", "#5c3a4a") + glow("gl", "#ffd36b")
    b = '<rect width="1600" height="900" fill="url(#w)"/>'
    b += '<rect x="0" y="650" width="1600" height="250" fill="#4a2a2a"/>' + chandelier(800, 150)
    for x in (140, 1380):
        b += f'<rect x="{x}" y="60" width="80" height="560" rx="40" fill="#1a1232"/><rect x="{x+6}" y="66" width="68" height="548" rx="34" fill="#2c2a58"/>'
    b += '<rect x="560" y="560" width="480" height="40" rx="8" fill="#8a5a38"/><rect x="590" y="600" width="26" height="250" fill="#6a4228"/><rect x="984" y="600" width="26" height="250" fill="#6a4228"/>'   # little table
    b += '<ellipse cx="800" cy="552" rx="82" ry="14" fill="#e9e1d0"/><path d="M730 550 q70 50 140 0Z" fill="#f6ecd2"/><ellipse cx="800" cy="548" rx="60" ry="10" fill="#cfe6ee"/><ellipse cx="800" cy="544" rx="30" ry="12" fill="#f6f2ec"/>'   # saucer of ice
    b += '<rect x="910" y="520" width="20" height="42" rx="4" fill="#b8d8e6" opacity=".85"/><rect x="915" y="512" width="10" height="12" fill="#a07a55"/><rect x="910" y="540" width="20" height="22" fill="#e8f2f4" opacity=".7"/>'           # vial
    b += '<rect x="140" y="580" width="340" height="230" rx="20" fill="#2a2038"/><rect x="170" y="520" width="280" height="80" rx="10" fill="#3a2d4a"/>'  # piano
    b += person(300, 740, 1.5, "#3d6b8a", hair="#3a2418", sex="f", dress="#b0405a") if False else ''
    b += person(1170, 780, 1.7, "#2a2a34", hair="#1d1612") + person(430, 800, 1.6, "#f1ece0", hair="#3a2418", sex="f", dress="#c9a0b8", flip=True)
    b += candle(600, 560, 1.1) + candle(1000, 560, 1.1) 
    b += domino(1470, 640, 1.1, "#1e1e28", maskc="#f1ece0")
    return svg(b, d)

def act4():
    d = grad("w", "#0f1322", "#27304a") + glow("gl", "#ffd36b")
    b = '<rect width="1600" height="900" fill="url(#w)"/>' + stars(3, 70, 400)
    b += '<rect x="560" y="60" width="480" height="420" rx="20" fill="#0a0d18" stroke="#4a4a64" stroke-width="12"/><rect x="580" y="80" width="440" height="380" fill="#16203a"/>'
    r = R(8)
    b += "".join(f'<circle cx="{r.randint(590,1010)}" cy="{r.randint(90,450)}" r="{r.choice([2,3,4])}" fill="#fff" opacity=".8"/>' for _ in range(60))
    b += '<rect x="0" y="640" width="1600" height="260" fill="#241a22"/><rect x="0" y="620" width="1600" height="30" fill="#3a2a30"/>'
    b += '<path d="M560 660 L1040 660 L1010 730 L590 730Z" fill="#3a2a30"/><path d="M600 560 L1000 560 L1030 650 L570 650Z" fill="#1b1424"/><path d="M600 560 L1000 560 L1000 600 L600 600Z" fill="#f1ece0" opacity=".9"/>'   # coffin with white pall
    b += '<rect x="780" y="530" width="40" height="8" fill="#caa86a"/><path d="M770 600 L830 600 L800 540Z" fill="none"/><rect x="796" y="500" width="8" height="70" fill="#caa86a"/><rect x="772" y="520" width="56" height="8" fill="#caa86a"/>'
    for x in (420, 1180):
        b += f'<rect x="{x-8}" y="440" width="16" height="250" fill="#caa86a"/><ellipse cx="{x}" cy="690" rx="46" ry="10" fill="#caa86a"/>' + candle(x, 450, 1.7, "#f6ecd2")
    b += domino(1330, 800, 1.55, "#12121a", maskc="#e8e2d4") + person(260, 800, 1.6, "#2a2a34", hair="#1d1612")
    b += person(800, 880, 1.15, "#3a3a44", hair="#8a8a90", flip=False)
    return svg(b, d)

def cover(lang):
    top = f'<rect width="3000" height="1330" fill="url(#ct)"/>'
    d = grad("ct", "#1a1030", "#6b3a55") + glow("gl", "#ffd36b") + grad("w", "#2d1b3d", "#6b3a55")
    inner = act1().split("</defs>", 1)[1].rsplit("</svg>", 1)[0].replace('id="w"', 'id="w"')
    t = (("IVAN" , "")) 
    author = "MIKHAIL LERMONTOV" if lang == "en" else "МИХАИЛ ЛЕРМОНТОВ"
    l1, l2 = ("Masquerade", "") if lang == "en" else ("Маскарад", "")
    body = top + stars(21, 90, 1300).replace('cx="', 'cx="').replace('cy="', 'cy="')
    body = body.replace('r="1.5"', 'r="3"')
    body += f'<g transform="translate(0 1313) scale(1.875)">{inner}</g>'
    body += mask(2660, 560, 3.0, "#f1ece0")
    body += f'<text x="1500" y="330" font-family="Georgia, serif" text-anchor="middle" fill="#f0d68a" stroke="#1d1030" stroke-width="6" paint-order="stroke" font-size="92" letter-spacing="30">{author}</text>'
    body += f'<text x="1500" y="760" font-family="Georgia, serif" text-anchor="middle" fill="#f6ecd2" stroke="#1d1030" stroke-width="10" paint-order="stroke" font-weight="bold" font-size="{300 if lang=="en" else 330}">{l1}</text>'
    body += '<rect x="1200" y="860" width="600" height="8" fill="#f0d68a"/><rect x="1330" y="890" width="340" height="5" fill="#f0d68a"/>'
    return svg(body, d, 3000, 3000)

if __name__ == "__main__":
    import os; os.makedirs(OUT, exist_ok=True)
    for n, f in (("1_masquerade", act1), ("2_cards", act2), ("3_ice", act3), ("4_wake", act4)):
        open(f"{OUT}/{n}.svg", "w", encoding="utf-8").write(f())
    open(f"{OUT}/cover.svg", "w", encoding="utf-8").write(cover("en")); open(f"{OUT}/cover_ru.svg", "w", encoding="utf-8").write(cover("ru"))
    print("art written")
