#!/usr/bin/env python3
"""Illustrations and covers for "The Frog Traveller" (Garshin) as SVG, in the soft, bright, rounded picture-book style of the other
children's books (helpers reused from the Scarlet Flower and Filipok): a round green frog with big friendly eyes, round mallard ducks,
a gentle golden autumn. Also holds REG (name -> alt text, camera focus points, fx) which make_book_json.py uses."""
import sys, os, random, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "the-scarlet-flower")); sys.path.insert(0, os.path.join(HERE, "..", "filipok"))
os.chdir(HERE)
import make_art_the_scarlet_flower as A
from make_art_the_scarlet_flower import svg, hills, tree, flowers, bush, face, sun, cloud, glow, sparkles, bubble, SKIN, ROSE, INK, GOLD, RED, GREEN, BROWN
from make_art_filipok import person, izba, church, fence, road, SKY
OUT = os.path.join(HERE, "art"); os.makedirs(OUT, exist_ok=True)
REG = {}
def R(s): return random.Random(s)
def art(name, alt, focus, fx=None):
    def deco(fn): REG[name] = (fn, alt, focus, fx); return fn
    return deco

FROG, FROG2, BELLY = "#6cc060", "#4aa84e", "#e4f4a8"
DUCK, DUCK2, HEAD, BILL = "#c8a67c", "#a8845a", "#3f9a78", "#f2a626"
RAIN_SKY = ("#c4dbe6", "#f1f0dc")


def frog(x, y, s=1.0, flip=1, mood="smile", col=FROG):
    """A round friendly frog facing right, feet at (x, y), about 150 units tall at scale 1."""
    g = f'<g transform="translate({x} {y}) scale({s*flip} {s})"><ellipse cx="0" cy="4" rx="92" ry="12" fill="#000" opacity=".08"/>'
    g += f'<ellipse cx="-50" cy="-26" rx="48" ry="26" fill="{FROG2}"/><ellipse cx="-86" cy="-8" rx="34" ry="10" fill="{FROG2}"/>'
    g += f'<ellipse cx="0" cy="-62" rx="76" ry="56" fill="{col}"/><ellipse cx="18" cy="-46" rx="46" ry="34" fill="{BELLY}"/>'
    g += "".join(f'<circle cx="{a}" cy="{b}" r="{c}" fill="{FROG2}" opacity=".55"/>' for a, b, c in ((-34, -88, 10), (-8, -104, 8), (-56, -64, 7)))
    g += f'<ellipse cx="40" cy="-14" rx="40" ry="14" fill="{FROG2}"/><ellipse cx="58" cy="-8" rx="30" ry="10" fill="{col}"/>'
    g += f'<ellipse cx="28" cy="-100" rx="58" ry="40" fill="{col}"/>'
    for ex in (0, 50):
        g += f'<circle cx="{ex+4}" cy="-132" r="23" fill="{col}"/><circle cx="{ex+6}" cy="-134" r="16" fill="#fff"/><circle cx="{ex+10}" cy="-134" r="8" fill="{INK}"/><circle cx="{ex+12}" cy="-137" r="3" fill="#fff"/>'
    g += f'<circle cx="72" cy="-92" r="9" fill="{ROSE}" opacity=".6"/><circle cx="76" cy="-104" r="3" fill="{FROG2}"/>'
    if mood == "open": g += f'<path d="M30 -96 Q64 -70 92 -98 Q64 -80 30 -96 Z" fill="#b04a3a"/><path d="M36 -94 Q64 -72 88 -96 Q64 -86 36 -94 Z" fill="#ff8f8f"/>'
    elif mood == "sad": g += f'<path d="M34 -86 Q62 -100 90 -86" stroke="{INK}" stroke-width="5" fill="none" stroke-linecap="round"/>'
    elif mood == "cross": g += f'<path d="M34 -88 Q62 -98 90 -88" stroke="{INK}" stroke-width="5" fill="none" stroke-linecap="round"/>'
    else: g += f'<path d="M30 -94 Q62 -66 94 -96" stroke="{INK}" stroke-width="5" fill="none" stroke-linecap="round"/>'
    return g + '</g>'


def frog_hang(x, y, s=1.0, mood="smile"):
    """The frog hanging by her mouth from a stick that is at (x, y); body below, legs dangling."""
    g = f'<g transform="translate({x} {y}) scale({s})">'
    g += f'<ellipse cx="-34" cy="170" rx="18" ry="46" fill="{FROG2}" transform="rotate(14 -34 130)"/><ellipse cx="34" cy="170" rx="18" ry="46" fill="{FROG2}" transform="rotate(-14 34 130)"/>'
    g += f'<ellipse cx="0" cy="96" rx="58" ry="74" fill="{FROG}"/><ellipse cx="0" cy="106" rx="34" ry="52" fill="{BELLY}"/>'
    g += f'<path d="M-44 70 Q-92 94 -76 128" stroke="{FROG2}" stroke-width="22" fill="none" stroke-linecap="round"/><path d="M44 70 Q92 94 76 128" stroke="{FROG2}" stroke-width="22" fill="none" stroke-linecap="round"/>'
    g += f'<ellipse cx="0" cy="22" rx="56" ry="42" fill="{FROG}"/>'
    for ex in (-26, 26):
        g += f'<circle cx="{ex}" cy="-8" r="22" fill="{FROG}"/><circle cx="{ex}" cy="-10" r="15" fill="#fff"/><circle cx="{ex+3}" cy="-9" r="8" fill="{INK}"/><circle cx="{ex+5}" cy="-12" r="3" fill="#fff"/>'
    g += f'<circle cx="-42" cy="32" r="8" fill="{ROSE}" opacity=".6"/><circle cx="42" cy="32" r="8" fill="{ROSE}" opacity=".6"/>'
    if mood == "open": g += f'<ellipse cx="0" cy="34" rx="22" ry="12" fill="#b04a3a"/>'
    else: g += f'<path d="M-24 28 Q0 42 24 28" stroke="{INK}" stroke-width="4" fill="none"/>'
    return g + '</g>'


def duck(x, y, s=1.0, flip=1, mood="smile", fly=0, beak_open=False):
    """A round mallard duck facing right, feet (or belly when flying) at (x, y). fly: 0 stands, 1 wings up, 2 wings down."""
    g = f'<g transform="translate({x} {y}) scale({s*flip} {s})">'
    if not fly: g += f'<ellipse cx="0" cy="4" rx="84" ry="11" fill="#000" opacity=".08"/><rect x="-18" y="-30" width="9" height="30" fill="{BILL}"/><rect x="14" y="-30" width="9" height="30" fill="{BILL}"/><ellipse cx="-10" cy="-2" rx="22" ry="7" fill="{BILL}"/><ellipse cx="22" cy="-2" rx="22" ry="7" fill="{BILL}"/>'
    if fly == 1: g += f'<path d="M-20 -80 Q-70 -230 -8 -250 Q36 -190 24 -86 Z" fill="{DUCK2}"/><path d="M-4 -140 Q-6 -214 -8 -240" stroke="#fff" stroke-width="5" fill="none" opacity=".35"/>'
    if fly == 2: g += f'<path d="M-20 -50 Q-60 40 -10 70 Q30 30 24 -46 Z" fill="{DUCK2}"/>'
    g += f'<path d="M-62 -66 L-112 -86 L-96 -50 Z" fill="{DUCK2}"/><ellipse cx="0" cy="-60" rx="74" ry="46" fill="{DUCK}"/><ellipse cx="14" cy="-44" rx="48" ry="26" fill="#f0dcb8"/>'
    g += f'<ellipse cx="-14" cy="-64" rx="44" ry="26" fill="{DUCK2}"/>' if fly == 0 else ""
    g += f'<ellipse cx="50" cy="-92" rx="26" ry="10" fill="#fff"/><circle cx="66" cy="-122" r="32" fill="{HEAD}"/>'
    if beak_open: g += f'<path d="M92 -128 Q130 -134 140 -122 Q112 -120 96 -116 Z" fill="{BILL}"/><path d="M92 -112 Q124 -110 134 -96 Q108 -100 94 -106 Z" fill="#f08a1a"/>'
    else: g += f'<ellipse cx="102" cy="-114" rx="26" ry="11" fill="{BILL}"/>'
    g += f'<circle cx="74" cy="-130" r="6.5" fill="#fff"/><circle cx="76" cy="-130" r="3.6" fill="{INK}"/><circle cx="60" cy="-112" r="6" fill="{ROSE}" opacity=".5"/>'
    return g + '</g>'


def reeds(r, xs, y, hmin=200, hmax=360, col="#7aa84e"):
    g = ""
    for x in xs:
        h = r.randint(hmin, hmax); bend = r.randint(-26, 26)
        g += f'<path d="M{x} {y} Q{x+bend} {y-h*.6} {x+bend*1.6} {y-h}" stroke="{col}" stroke-width="9" fill="none" stroke-linecap="round"/>'
        g += f'<rect x="{x+bend*1.6-9}" y="{y-h-34}" width="18" height="52" rx="9" fill="#8a5a3a"/>'
        g += f'<path d="M{x+14} {y} Q{x+60} {y-h*.45} {x+80} {y-h*.7}" stroke="{col}" stroke-width="7" fill="none" stroke-linecap="round"/>'
    return g


def water(y=560, c1="#8ecfc2", c2="#5ab0b0", h=900):
    g = f'<rect y="{y}" width="1600" height="{h-y}" fill="{c1}"/><rect y="{y+120}" width="1600" height="{h-y-120}" fill="{c2}" opacity=".5"/>'
    g += "".join(f'<path d="M{x} {yy} q40 -14 80 0 t80 0" stroke="#fff" stroke-width="5" fill="none" opacity=".45"/>' for x, yy in ((60, y+60), (520, y+130), (980, y+80), (1300, y+190), (300, y+260), (800, y+300)))
    return g


def lily(x, y, s=1.0, flower=False):
    g = f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="0" cy="0" rx="80" ry="22" fill="#5aa85a"/><path d="M0 0 L70 -8" stroke="#8cd080" stroke-width="4"/>'
    if flower: g += '<circle cx="-20" cy="-18" r="14" fill="#ffb0c0"/><circle cx="-8" cy="-24" r="11" fill="#ffd0d8"/>'
    return g + '</g>'


def snag(x, y, s=1.0):
    """A bleached old snag (koryaga) rising out of the water, with a flat branch top at about (0, -300)."""
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-40 0 Q-30 -150 -20 -260 Q-12 -300 20 -310 Q30 -270 24 -240 Q36 -120 50 0 Z" fill="#8a6a4a"/>'
            f'<path d="M-14 -250 Q-80 -290 -120 -250 Q-80 -262 -20 -226 Z" fill="#8a6a4a"/><path d="M26 -250 Q90 -300 150 -290 Q100 -270 34 -222 Z" fill="#7a5a3a"/>'
            f'<ellipse cx="-6" cy="-308" rx="52" ry="14" fill="#9a7a5a"/><path d="M-30 -100 Q-10 -110 10 -96" stroke="#6a4a2a" stroke-width="5" fill="none"/></g>')


def stick(p, q, w=14):
    return f'<path d="M{p[0]} {p[1]} L{q[0]} {q[1]}" stroke="#8a5a3a" stroke-width="{w}" stroke-linecap="round"/><path d="M{p[0]} {p[1]-3} L{q[0]} {q[1]-3}" stroke="#b88a5a" stroke-width="{w/4}" stroke-linecap="round" opacity=".7"/>'


def carriers(x, y, s=1.0, wings=(1, 2), mood="smile", frog_mood="smile", fs=1.0):
    """Two ducks flying side by side (the far one drawn higher and smaller) with the stick between their bills and the frog hanging in the middle."""
    far = (x - 300 * s, y - 130 * s, s * .82); near = (x + 300 * s, y, s)
    tip = lambda d: (d[0] + 128 * d[2], d[1] - 108 * d[2])
    p, q = tip(far), tip(near)
    b = duck(far[0], far[1], far[2], 1, mood, wings[0]) + stick(p, q, 14 * s)
    mx, my = (p[0] + q[0]) / 2, (p[1] + q[1]) / 2
    b += frog_hang(mx, my, fs * s * .95, frog_mood) + duck(near[0], near[1], near[2], 1, mood, wings[1])
    return b


def haystacks(r, spots, col="#e8b84a"):
    g = ""
    for x, y, s in spots:
        g += f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="0" cy="-60" rx="64" ry="84" fill="{col}"/><path d="M-50 -30 Q0 -70 50 -30 M-40 -78 Q0 -112 40 -78" stroke="#c89a30" stroke-width="5" fill="none"/><ellipse cx="0" cy="0" rx="78" ry="12" fill="#000" opacity=".08"/></g>'
    return g


def fields(y=520):
    g = hills(y, "#e8d070", "#d0b058", "#a8c868")
    g += "".join(f'<path d="M{x} {y+60} L{x+300} {y+300} M{x+120} {y+60} L{x+500} {y+300}" stroke="#c8a448" stroke-width="5" opacity=".35"/>' for x in (-100, 600, 1200))
    return g


def autumn_trees(r, y, xs, hmin=240, hmax=380):
    return "".join(tree(x, y + r.randint(-10, 30), r.randint(hmin, hmax), r.choice(["#e8843a", "#f0b040", "#e0c048", "#d86a3a"])) for x in xs)


def little_frogs(r, spots, mood="smile"):
    return "".join(frog(x, y, s, f, mood, c) for x, y, s, f, c in spots)


# ---------------------------------------------------------------------------------------------------------------- the pictures
@art("01_marsh", "A quiet autumn marsh in light rain: reeds and round lily pads, a few small green frogs sitting among them, and one plump frog on a flat old snag with her eyes shut, enjoying the drizzle",
     [[.5, .5], [.3, .72], [.72, .55]], "rain")
def a01():
    r = R(1); b = cloud(300, 150, 1.4, "#e4ecf0") + cloud(1050, 110, 1.2, "#e4ecf0") + cloud(1450, 200, 1.0, "#e4ecf0") + hills(520, "#c8d890", "#b0c878", "#d8e0a8")
    b += tree(160, 520, 340, "#e8843a") + tree(1460, 520, 300, "#e0c048") + water(540) + reeds(r, (60, 180, 1400, 1520), 620) + reeds(r, (330, 1250), 600, 160, 260)
    b += lily(320, 780, 1.1, True) + lily(1180, 820, 1.2) + lily(640, 840, .9) + lily(1380, 700, .7, True)
    b += snag(780, 760, 1.0) + frog(780, 452, 1.0, 1, "smile")
    b += frog(300, 740, .5, 1, "smile", "#7ccc6a") + frog(1090, 810, .55, -1, "smile", "#5eb858") + frog(1400, 690, .4, -1, "smile", "#7ccc6a")
    b += f'<text x="940" y="300" font-family="Georgia, serif" font-size="56" font-style="italic" fill="#6a8a9a" opacity=".9">what a lovely wet day...</text>'
    b += "".join(f'<ellipse cx="{x}" cy="{y}" rx="{w}" ry="{w*.28}" fill="none" stroke="#fff" stroke-width="4" opacity=".6"/>' for x, y, w in ((480, 700, 40), (950, 680, 30), (1250, 760, 44), (200, 840, 36)))
    return svg(b, *RAIN_SKY)


@art("02_snag", "Close to the old snag: the frog sits on its branch with raindrops sliding down her shiny green back, eyes half closed and a happy little smile, lily pads and reeds around her",
     [[.5, .45], [.35, .7], [.68, .35]], "rain")
def a02():
    r = R(2); b = cloud(500, 130, 1.5, "#e4ecf0") + cloud(1200, 160, 1.3, "#e4ecf0") + hills(560, "#c8d890", "#b0c878", "#d8e0a8") + water(600)
    b += reeds(r, (100, 260, 1320, 1480), 700, 260, 440) + lily(260, 840, 1.2, True) + lily(1330, 800, 1.3) + snag(800, 870, 1.5) + frog(800, 410, 1.7, 1, "smile")
    b += "".join(f'<path d="M{x} {y} q-6 24 0 38 q6 -14 0 -38 Z" fill="#9ad4ee" opacity=".85"/>' for x, y in ((700, 250), (830, 220), (960, 260), (900, 330), (760, 340), (1060, 330)))
    return svg(b, *RAIN_SKY)


@art("03_ducks_sky", "High in a pale autumn sky a flock of round brown-and-green ducks flies in a V, wings up and down, with little whooshing lines behind them, above the golden fields",
     [[.4, .35], [.7, .4], [.2, .55]], "leaves")
def a03():
    r = R(3); b = sun(1380, 140, 64) + cloud(240, 200, 1.1) + cloud(900, 120, .9) + hills(700, "#d8c868", "#b8b058", "#a8c070")
    b += autumn_trees(r, 740, (120, 460, 1480))
    for i, (x, y, s, w) in enumerate(((820, 380, .8, 1), (620, 470, .7, 2), (480, 560, .62, 1), (1020, 470, .7, 2), (1190, 560, .6, 1), (760, 640, .55, 2), (930, 650, .52, 1))):
        b += duck(x, y, s, 1, "smile", w)
    b += "".join(f'<path d="M{x} {y} h-110" stroke="#fff" stroke-width="7" stroke-linecap="round" opacity=".65"/>' for x, y in ((540, 330), (460, 420), (900, 500)))
    b += f'<text x="1000" y="250" font-family="Georgia, serif" font-size="60" font-style="italic" fill="#7a9ab0">fyu-fyu-fyu-fyu</text>'
    return svg(b, "#bfe0f4", "#fff0d0")


@art("04_ducks_land", "The ducks have landed in the marsh and gather around the snag, quacking together; the frog peeks out from behind the snag with only her round eyes above the water, curious",
     [[.65, .55], [.3, .65], [.88, .7]], None)
def a04():
    r = R(4); b = cloud(300, 150, 1.2, "#eef2f0") + cloud(1100, 120, 1.0, "#eef2f0") + hills(520, "#c8d890", "#b0c878", "#d8e0a8") + tree(200, 520, 320, "#e8843a") + water(540)
    b += reeds(r, (60, 1450, 1540), 640) + lily(1130, 800, 1.1) + lily(380, 860, 1.0, True) + snag(1100, 760, .9)
    b += duck(560, 780, 1.05, 1, "smile", 0, True) + duck(300, 720, .8, 1, "smile", 0, True) + duck(780, 700, .7, -1, "smile", 0, True) + duck(250, 850, .85, 1, "smile", 0, False)
    b += f'<ellipse cx="1000" cy="790" rx="120" ry="28" fill="#5ab0b0" opacity=".5"/><circle cx="960" cy="772" r="22" fill="{FROG}"/><circle cx="962" cy="770" r="15" fill="#fff"/><circle cx="966" cy="770" r="8" fill="{INK}"/><circle cx="1030" cy="772" r="22" fill="{FROG}"/><circle cx="1032" cy="770" r="15" fill="#fff"/><circle cx="1036" cy="770" r="8" fill="{INK}"/>'
    b += f'<text x="260" y="480" font-family="Georgia, serif" font-size="64" font-style="italic" fill="#8a6a3a">Kwa-kwa! Kwa-kwa!</text>'
    return svg(b, "#cfe8f2", "#fff2d6")


@art("05_asks", "The frog climbs onto the snag and asks politely; the ducks, big and fluffy, crowd round her in a ring, flapping their wings and shouting happily about the warm south",
     [[.5, .55], [.25, .6], [.78, .6]], None)
def a05():
    r = R(5); b = sun(1380, 150, 60) + cloud(300, 140, 1.2) + hills(540, "#c8d890", "#b0c878", "#d8e0a8") + tree(1500, 560, 300, "#e0c048") + water(580)
    b += reeds(r, (60, 1540), 680) + lily(300, 860, 1.2) + lily(1260, 850, 1.1, True) + snag(800, 800, 1.0) + frog(800, 492, 1.1, 1, "open")
    b += duck(440, 840, 1.1, 1, "smile", 0, True) + duck(1130, 830, 1.0, -1, "smile", 0, True) + duck(210, 780, .75, 1, "smile", 0, True) + duck(1400, 800, .8, -1, "smile", 0, True)
    b += bubble(520, 270, 330, 170, (60, 80)) + f'<text x="520" y="285" text-anchor="middle" font-family="Georgia, serif" font-size="54" fill="#8a6a3a">What is the South?</text>'
    b += f'<text x="1180" y="380" font-family="Georgia, serif" font-size="56" font-style="italic" fill="#c0642a">Warm! Warm!</text>'
    return svg(b, "#c8e6f6", "#fff2d6")


@art("06_south", "In a big round dream-bubble the warm south: palm trees, a sunny blue marsh full of fat worms and clouds of tiny midges, while the frog on the snag listens with shining eyes and a fat duck explains",
     [[.28, .35], [.7, .6], [.5, .75]], None)
def a06():
    r = R(6); b = cloud(300, 130, 1.1) + hills(560, "#c8d890", "#b0c878", "#d8e0a8") + water(600) + reeds(r, (60, 1540), 700) + lily(1400, 860, 1.0)
    b += f'<ellipse cx="560" cy="330" rx="470" ry="260" fill="#fff" opacity=".96"/><circle cx="780" cy="640" r="30" fill="#fff"/><circle cx="880" cy="700" r="18" fill="#fff"/>'
    b += f'<clipPath id="bb"><ellipse cx="560" cy="330" rx="440" ry="232"/></clipPath><g clip-path="url(#bb)"><rect x="100" y="100" width="900" height="560" fill="#9ae0ff"/>{sun(820, 190, 54)}'
    b += f'<path d="M100 420 Q500 360 1000 440 V640 H100 Z" fill="#ffe9a0"/><path d="M100 480 Q500 440 1000 500 V640 H100 Z" fill="#5ac0c8"/>'
    for px, ph in ((220, 260), (860, 240)): b += f'<rect x="{px}" y="{440-ph}" width="22" height="{ph}" rx="8" fill="#a8743a"/><path d="M{px+11} {440-ph} q-90 -20 -130 40 M{px+11} {440-ph} q90 -20 130 40 M{px+11} {440-ph} q-40 -70 -110 -50 M{px+11} {440-ph} q40 -70 110 -50" stroke="#3f9a5e" stroke-width="22" fill="none" stroke-linecap="round"/>'
    b += "".join(f'<circle cx="{r.randint(300,760)}" cy="{r.randint(180,360)}" r="{r.randint(3,6)}" fill="#4a3326" opacity=".7"/>' for _ in range(40))
    b += "".join(f'<path d="M{x} 530 q30 -26 60 0 q-30 14 -60 0 Z" fill="#e87a8a"/>' for x in (340, 520, 700)) + '</g>'
    b += snag(1100, 800, 1.0) + frog(1100, 496, 1.05, -1, "open") + duck(1380, 800, 1.2, -1, "smile", 0, True)
    return svg(b, "#cde8f4", "#fff2d6")


@art("07_thinking", "The clever frog has dived and buried herself in the soft mud at the bottom of the marsh to think: only her eyes and a thought-bubble with a bright light-bulb and a stick show, and the ducks wait up above",
     [[.5, .55], [.25, .35], [.78, .3]], None)
def a07():
    r = R(7); b = f'<rect width="1600" height="900" fill="#78c0b8"/><rect y="0" width="1600" height="330" fill="#cfe8f2"/>' + hills(330, "#c8d890", "#b0c878", "#d8e0a8", 330)
    b = cloud(260, 120, 1.0) + cloud(1200, 100, 1.1) + f'<rect y="250" width="1600" height="650" fill="#8ecfc2"/><rect y="500" width="1600" height="400" fill="#5ab0b0" opacity=".55"/>'
    b += f'<path d="M0 780 Q500 730 1000 790 T1600 760 V900 H0 Z" fill="#a88a64"/><path d="M0 830 Q600 790 1200 840 T1600 820 V900 H0 Z" fill="#8a6c48"/>'
    b += "".join(f'<circle cx="{x}" cy="{y}" r="{k}" fill="#fff" opacity=".5"/>' for x, y, k in ((620, 560, 14), (580, 500, 9), (680, 450, 11), (990, 600, 12), (1040, 530, 8), (330, 640, 10)))
    for dx in (-24, 24): b += f'<circle cx="{800+dx}" cy="760" r="24" fill="{FROG}"/><circle cx="{800+dx+2}" cy="758" r="16" fill="#fff"/><circle cx="{800+dx+5}" cy="758" r="8" fill="{INK}"/>'
    b += f'<ellipse cx="800" cy="790" rx="64" ry="22" fill="#a88a64"/>'
    b += f'<g transform="translate(700 330)"><circle cx="0" cy="0" r="120" fill="#fff" opacity=".95"/><circle cx="60" cy="150" r="20" fill="#fff" opacity=".95"/><circle cx="90" cy="200" r="12" fill="#fff" opacity=".95"/>'
    b += f'<circle cx="0" cy="-30" r="50" fill="#ffe27a"/><path d="M-22 22 H22 V50 H-22 Z" fill="#c8a040"/><path d="M-60 -30 h-34 M60 -30 h34 M-42 -72 l-26 -22 M42 -72 l26 -22 M0 -90 v-34" stroke="#ffc83a" stroke-width="8" stroke-linecap="round"/></g>'
    b += f'<g transform="translate(1010 300)"><ellipse cx="0" cy="0" rx="150" ry="110" fill="#fff" opacity=".95"/>' + stick((-90, 20), (90, -10), 12) + f'<path d="M-46 -40 q46 -30 92 0" stroke="{FROG}" stroke-width="12" fill="none" stroke-linecap="round"/></g>'
    b += f'<text x="1230" y="560" font-family="Georgia, serif" font-size="52" font-style="italic" fill="#3a7a7a">five minutes...</text>'
    b += duck(1240, 190, .6, -1, "smile", 2) + duck(1080, 150, .5, -1, "smile", 2)
    return svg(b, "#cfe8f2", "#8ecfc2")


@art("08_idea", "The frog bursts out of the water, her face shining with joy: she has an idea! Two ducks hold a little stick in their beaks to show how she will hang on in the middle, and all the other ducks cheer",
     [[.5, .5], [.25, .6], [.78, .55]], None)
def a08():
    r = R(8); b = sun(1400, 140, 60) + cloud(300, 130, 1.1) + hills(540, "#c8d890", "#b0c878", "#d8e0a8") + water(580) + reeds(r, (60, 1540), 680) + lily(300, 860, 1.1) + lily(1300, 860, 1.0, True) + snag(560, 790, 1.0)
    b += f'<ellipse cx="860" cy="760" rx="220" ry="40" fill="#5ab0b0" opacity=".5"/>' + frog(860, 790, 1.5, 1, "open") + f'<path d="M780 550 l-24 -50 M860 520 v-60 M940 550 l24 -50" stroke="#ffc83a" stroke-width="9" stroke-linecap="round"/>'
    b += duck(1260, 800, .95, -1, "smile", 0, True) + duck(1480, 850, .85, -1, "smile", 0) + stick((1060, 560), (1170, 640), 12)
    b += duck(190, 840, .9, 1, "smile", 0, True) + sparkles(r, 14, 600, 1100, 300, 600, "#fff6c0", 16)
    b += f'<text x="640" y="260" font-family="Georgia, serif" font-size="80" font-weight="bold" font-style="italic" fill="#e08a1a">I have it!</text>'
    return svg(b, "#c8e6f6", "#fff2d6")


@art("09_flight", "Up in the high blue sky two ducks carry a little stick in their beaks, and in the middle, hanging on by her mouth, the frog travels along with her eyes wide and her legs dangling, while the whole flock flies behind and golden fields and rivers unroll far below",
     [[.45, .4], [.25, .5], [.78, .35]], "leaves")
def a09():
    r = R(9); b = sun(1420, 140, 62) + cloud(250, 190, 1.3) + cloud(1050, 110, 1.0) + fields(640)
    b += f'<path d="M0 800 Q500 740 1000 790 T1600 760" stroke="#8ad0e8" stroke-width="40" fill="none" opacity=".7"/>' + autumn_trees(r, 820, (150, 500, 1250, 1480), 200, 300)
    for x, y, s, w in ((300, 330, .55, 2), (150, 440, .5, 1), (420, 470, .5, 1), (1370, 280, .5, 1), (1480, 420, .45, 2)): b += duck(x, y, s, 1, "smile", w)
    b += carriers(820, 520, 1.15, (1, 2), "smile", "open")
    return svg(b, "#aad8f2", "#fff0d0")


@art("10_proud", "The frog hangs on the stick with her jaws tightly shut and a very proud look in her eyes, while the ducks all around her wink and say she is the cleverest frog; golden clouds float by",
     [[.5, .45], [.2, .5], [.82, .5]], "leaves")
def a10():
    r = R(10); b = glow(800, 420, 700, .5) + cloud(260, 640, 1.5, "#fff0e0") + cloud(1250, 700, 1.7, "#fff0e0") + cloud(800, 800, 1.3, "#fff0e0")
    b += carriers(720, 520, 1.5, (2, 1), "smile", "smile", 1.0)
    for x, y, s, w in ((1230, 330, .75, 1), (1380, 520, .7, 2), (240, 280, .7, 2)): b += duck(x, y, s, 1, "smile", w, True)
    b += sparkles(r, 20, 100, 1500, 100, 700, "#fff6c0", 20) + f'<text x="1000" y="190" font-family="Georgia, serif" font-size="62" font-style="italic" fill="#c0642a">Such a clever frog!</text>'
    return svg(b, "#a8d4f0", "#ffe9c0")


@art("11_villages", "The ducks fly over harvested fields, yellow woods and a village full of haystacks; far below, people with flails thresh rye on a threshing floor, and the frog, now hanging head first, looks down in wonder",
     [[.3, .6], [.62, .45], [.85, .65]], "leaves")
def a11():
    r = R(11); b = sun(1380, 140, 58) + cloud(240, 160, 1.1) + fields(500) + autumn_trees(r, 640, (120, 380, 1250, 1490), 240, 340)
    b += izba(520, 760, 340, 180, .9) + izba(980, 790, 300, 160, .8) + haystacks(r, ((220, 760, .7), (380, 800, .6), (1300, 820, .8), (1450, 760, .7))) + church(900, 640, .55)
    b += person(700, 850, .5, "#4a8fd0", hat="cap", hat_col="#8a5a3a", mood="smile", lh=(-60, -190), rh=(60, -150)) + person(800, 860, .45, "#6cbf72", hat="kerchief", hat_col="#e0364a", skirt=True, mood="smile", lh=(-50, -80), rh=(80, -170))
    b += "".join(f'<path d="M{x} {y} v-80 l30 -30" stroke="#8a5a3a" stroke-width="6" fill="none" stroke-linecap="round"/>' for x, y in ((1100, 880), (1150, 880)))
    b += carriers(880, 330, .8, (2, 1), "smile", "open", 1.0) + duck(300, 250, .45, 1, "smile", 1) + duck(160, 340, .4, 1, "smile", 2)
    return svg(b, "#b0dcf4", "#fff0d0")


@art("12_low", "The ducks have come down lower: over a village street children run along and point up at the funny sight of a frog carried by ducks, with their arms out and wide-open mouths, while hens and a dog look up too",
     [[.5, .45], [.2, .75], [.82, .72]], "leaves")
def a12():
    r = R(12); b = sun(1400, 130, 56) + cloud(300, 150, 1.0) + hills(560, "#d0d070", "#b8b058", "#a8c070") + autumn_trees(r, 680, (100, 1500), 280, 380)
    b += izba(100, 760, 380, 200, .9) + izba(1100, 790, 400, 210, .9) + fence(520, 1060, 770) + road(800)
    for x, y, s, c, hat in ((420, 880, .8, "#e0364a", None), (580, 900, .7, "#e0a020", "cap"), (1000, 880, .85, "#6cbf72", None), (1160, 910, .65, "#b78cff", "cap"), (780, 900, .75, "#2fa5a0", None)):
        b += person(x, y, s, c, hat=hat, hat_col="#8a5a3a", hair=r.choice(["#6a3f24", "#b0804a", "#3a2a2a"]), mood="open", lh=(-70, -200), rh=(70, -230))
    b += carriers(790, 300, .95, (1, 2), "smile", "open", 1.0)
    b += f'<text x="1180" y="400" font-family="Georgia, serif" font-size="62" font-style="italic" fill="#c0642a">Look, look!</text>'
    return svg(b, "#b8e0f4", "#fff0d0")


@art("13_grownups", "In another village grown-ups in kerchiefs and caps stand at their gates with hands to their eyes, all pointing up in amazement at the ducks and the frog, a woman with a basket and an old man with a long beard among them",
     [[.55, .55], [.18, .7], [.85, .7]], "leaves")
def a13():
    r = R(13); b = sun(1380, 130, 56) + cloud(320, 140, 1.0) + hills(580, "#d0d070", "#b8b058", "#a8c070") + church(240, 640, .75) + autumn_trees(r, 700, (900, 1520), 280, 380)
    b += izba(480, 790, 380, 200, .85) + fence(40, 460, 800) + haystacks(r, ((1000, 800, .9), (1160, 820, .7))) + road(820)
    b += person(1260, 900, 1.0, "#3f7fb5", hat="fur", hat_col="#7a5a3a", beard="#d8d2c4", hair="#7a5a3a", mood="open", lh=(-70, -200), rh=(80, -250))
    b += person(900, 910, .9, "#e0364a", skirt=True, hat="kerchief", hat_col="#fff3d8", mood="open", lh=(-70, -110), rh=(90, -240), hold='<path d="M-100 -50 h-60 l8 60 h44 z" fill="#d8a860"/>')
    b += person(680, 890, .85, "#6a8ad8", hat="cap", hat_col="#7a5a3a", mood="open", lh=(-70, -230), rh=(70, -250)) + person(1450, 880, .85, "#6cbf72", skirt=True, hat="kerchief", hat_col="#e0a020", mood="open", lh=(-70, -230), rh=(70, -150))
    b += carriers(820, 330, .85, (2, 1), "smile", "open", 1.0)
    b += f'<text x="1000" y="150" font-family="Georgia, serif" font-size="58" font-style="italic" fill="#c0642a">What a wonder!</text>'
    return svg(b, "#b8e0f4", "#fff0d0")


@art("14_fall", "The frog has opened her mouth to shout and slips off the stick, tumbling head over heels through the air with her four legs kicking; a duck swoops to catch her but misses, and the village below looks tiny",
     [[.5, .4], [.25, .3], [.7, .75]], "leaves")
def a14():
    r = R(14); b = sun(1420, 130, 56) + cloud(240, 170, 1.1) + hills(640, "#d0d070", "#b8b058", "#a8c070") + autumn_trees(r, 760, (140, 1400), 220, 300)
    b += izba(560, 800, 300, 160, .7) + f'<path d="M0 840 Q500 800 1000 840 T1600 830 V900 H0 Z" fill="#8ad0e8" opacity=".0"/>' + f'<ellipse cx="1000" cy="830" rx="150" ry="36" fill="#8ecfc2"/><ellipse cx="1000" cy="826" rx="130" ry="26" fill="#a6dcd0"/>'
    b += duck(260, 300, .8, 1, "smile", 1) + duck(520, 200, .72, 1, "smile", 2) + duck(1220, 220, .7, -1, "smile", 1, True) + stick((700, 150), (860, 110), 12)
    b += f'<g transform="rotate(160 800 480)">' + frog(800, 590, 1.25, 1, "open") + '</g>'
    b += f'<text x="920" y="480" font-family="Georgia, serif" font-size="96" font-weight="bold" font-style="italic" fill="#e0364a">It is I!</text>'
    b += "".join(f'<path d="M{x} {y} v-70" stroke="#fff" stroke-width="7" stroke-linecap="round" opacity=".6"/>' for x, y in ((700, 600), (760, 660), (900, 620), (960, 560)))
    return svg(b, "#b0dcf4", "#fff0d0")


@art("15_pond", "Splash! The frog lands in a muddy village pond with a big round splash of water; she bobs up with her mouth open and shouts, while reeds sway and the village houses stand at the edge",
     [[.5, .6], [.22, .7], [.8, .55]], "leaves")
def a15():
    r = R(15); b = sun(1380, 150, 56) + cloud(300, 150, 1.2) + hills(520, "#d0d070", "#b8b058", "#a8c070") + autumn_trees(r, 600, (140, 1480), 260, 340)
    b += izba(80, 640, 320, 170, .8) + izba(1160, 650, 340, 180, .85) + water(600, "#a8b878", "#88a060") + reeds(r, (60, 360, 1250, 1530), 760, 160, 260) + lily(400, 820, .9) + lily(1180, 840, 1.0)
    b += f'<ellipse cx="800" cy="720" rx="220" ry="44" fill="#fff" opacity=".6"/><path d="M640 700 q-10 -110 20 -150 M720 690 q-10 -150 20 -210 M880 690 q10 -150 -20 -210 M960 700 q10 -110 -20 -150" stroke="#fff" stroke-width="16" fill="none" stroke-linecap="round" opacity=".8"/>'
    b += frog(800, 740, 1.4, 1, "open") + "".join(f'<circle cx="{x}" cy="{y}" r="{k}" fill="#fff" opacity=".8"/>' for x, y, k in ((560, 560, 14), (1040, 540, 12), (700, 480, 9), (920, 450, 11)))
    b += f'<text x="520" y="330" font-family="Georgia, serif" font-size="76" font-weight="bold" font-style="italic" fill="#e0364a">It is I! I thought of it!</text>'
    b += duck(1420, 280, .45, 1, "smile", 1) + duck(1500, 340, .38, 1, "smile", 2)
    return svg(b, "#b8e0f4", "#fff0d0")


@art("16_tale", "On the bank of the pond the village frogs sit in a ring with wide, wondering eyes; the proud frog stands in the middle with her chest puffed out, and in a bubble she tells them of ducks, the warm south and a flight over fields",
     [[.5, .6], [.2, .7], [.82, .4]], None)
def a16():
    r = R(16); b = cloud(300, 130, 1.1) + sun(1400, 140, 54) + hills(560, "#d0d070", "#b8b058", "#a8c070") + autumn_trees(r, 620, (100, 1500), 260, 340)
    b += water(560, "#a8b878", "#88a060") + reeds(r, (60, 1540), 700, 200, 320) + lily(1300, 820, 1.0) + lily(330, 880, .9, True)
    b += f'<ellipse cx="800" cy="840" rx="500" ry="50" fill="#b8a878" opacity=".6"/>'
    b += f'<g transform="translate(560 260)"><ellipse cx="0" cy="0" rx="300" ry="170" fill="#fff" opacity=".96"/><circle cx="160" cy="190" r="20" fill="#fff"/><circle cx="210" cy="240" r="12" fill="#fff"/>'
    b += duck(-150, 40, .55, 1, "smile", 1) + duck(-40, -10, .5, 1, "smile", 2) + stick((-30, -50), (90, -30), 10) + f'<path d="M150 -10 q40 -60 90 -10" stroke="{FROG}" stroke-width="10" fill="none"/><circle cx="210" cy="50" r="40" fill="#ffe27a"/></g>'
    b += frog(800, 830, 1.35, 1, "smile")
    for x, y, s, f, c in ((330, 830, .75, 1, "#7ccc6a"), (1130, 830, .8, -1, "#5eb858"), (1330, 860, .65, -1, "#7ccc6a"), (160, 870, .6, 1, "#5eb858"), (500, 880, .55, 1, "#7ccc6a"), (1050, 890, .5, -1, "#7ccc6a")): b += frog(x, y, s, f, "open", c)
    return svg(b, "#c4e4f4", "#fff0d0")


@art("17_ducks_go", "At sunset the frog sits alone on the bank of the village pond, looking up with a little hopeful smile at a flock of ducks, tiny against the golden sky, flying on to the south and not coming back",
     [[.7, .3], [.35, .72], [.55, .55]], "leaves")
def a17():
    r = R(17); b = glow(1100, 420, 900, .6) + sun(1100, 400, 90) + f'<rect x="0" y="0" width="1600" height="900" fill="#ffb878" opacity=".25"/>' + cloud(300, 200, 1.4, "#ffe6d0") + cloud(1300, 140, 1.1, "#ffe6d0")
    b += hills(620, "#c8a858", "#a89048", "#d8b868") + autumn_trees(r, 700, (90, 1520), 300, 400) + water(700, "#d8b890", "#b89868") + reeds(r, (1380, 1480, 120, 220), 780, 180, 300, "#a89058")
    b += izba(1050, 700, 300, 160, .7) + lily(500, 860, 1.0) + frog(640, 800, 1.3, 1, "smile")
    for x, y, s, w in ((1150, 250, .45, 1), (1000, 300, .4, 2), (1280, 330, .4, 1), (880, 360, .35, 2), (1380, 220, .35, 1)): b += duck(x, y, s, 1, "smile", w)
    return svg(b, "#f4b88a", "#ffe9c0")


def cover(ru=False):
    r = R(99); b = sparkles(r, 40, 0, 3000, 40, 1700, "#fff6c0", 40) + glow(1500, 1700, 1300, .5)
    b += f'<path d="M0 2300 Q600 2180 1200 2270 T3000 2230 V3000 H0 Z" fill="#e0c068"/><path d="M0 2600 Q900 2480 1700 2600 T3000 2540 V3000 H0 Z" fill="#c8a850"/>'
    b += "".join(tree(x, 2400 + r.randint(0, 80), r.randint(700, 900), c) for x, c in ((160, "#f0b040"), (1250, "#e8843a"), (1750, "#e0c048"), (2880, "#e8843a")))
    b += f'<g transform="translate(2150 2800) scale(2.2)">{izba(0, 0, 340, 180, 1.0)}</g><g transform="translate(600 2800) scale(2.0)">{church(0, 0, .8)}</g>'
    b += f'<g transform="translate(1500 1000) scale(2.9)">{carriers(0, 380, 1.0, (1, 2), "smile", "open", 1.0)}</g>'
    b += "".join(f'<path d="M{x} {y} q30 -40 70 -10 q-20 30 -70 10 Z" fill="{c}" opacity=".9"/>' for x, y, c in ((500, 1700, "#f0b040"), (2500, 1500, "#e8843a"), (900, 2000, "#e0c048"), (2300, 2000, "#d86a3a")))
    T = ("ВСЕВОЛОД ГАРШИН", "Лягушка-", "путешественница", 210) if ru else ("VSEVOLOD GARSHIN", "The Frog", "Traveller", 300)
    b += (f'<text x="1500" y="340" text-anchor="middle" font-family="Georgia, serif" font-size="100" letter-spacing="26" fill="#7a4a2a">{T[0]}</text>'
          f'<text x="1500" y="640" text-anchor="middle" font-family="Georgia, serif" font-weight="bold" font-size="{T[3]}" fill="#2f8a4a">{T[1]}</text>'
          f'<text x="1500" y="{640 + T[3]*.95:.0f}" text-anchor="middle" font-family="Georgia, serif" font-weight="bold" font-size="{T[3]}" fill="#2f8a4a">{T[2]}</text>'
          f'<rect x="1200" y="{640 + T[3]*.95 + 80:.0f}" width="600" height="10" rx="5" fill="#e0a020"/>')
    return svg(b, "#bfe4f6", "#fff2d6", 3000, 3000)


FILES = {n: v[0] for n, v in REG.items()}
FILES.update({"cover": cover, "cover_ru": lambda: cover(True)})
if __name__ == "__main__":
    for n, fn in FILES.items():
        open(f"{OUT}/{n}.svg", "w", encoding="utf-8").write(fn()); print("wrote", n)
