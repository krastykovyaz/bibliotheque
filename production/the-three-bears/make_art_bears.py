#!/usr/bin/env python3
"""Pictures and covers for The Three Bears: a sunny forest, a warm wooden house, three round friendly bears (even a roaring bear stays cuddly)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "the-tale-of-the-fisherman-and-the-fish"))
from kids_art import *

DAD, MUM, CUB = "#8a5a36", "#a8744a", "#c48a56"
SIZE = {"dad": 1.4, "mum": 1.18, "cub": .78}


def bear(x, y, who="dad", mood="smile", lh=(-110, -90), rh=(110, -90), flip=1, k=1.0, sit=False):
    """A round bear, feet at (x, y). who: dad (green waistcoat), mum (apron), cub (blue bow)."""
    col, s = {"dad": DAD, "mum": MUM, "cub": CUB}[who], SIZE[who] * k
    g = f'<g transform="translate({x} {y}) scale({s*flip} {s})"><ellipse cx="0" cy="6" rx="105" ry="14" fill="#000" opacity=".1"/>'
    if sit:
        g += f'<ellipse cx="-56" cy="-18" rx="46" ry="28" fill="{col}"/><ellipse cx="56" cy="-18" rx="46" ry="28" fill="{col}"/>'
    else:
        g += f'<rect x="-62" y="-72" width="52" height="76" rx="24" fill="{col}"/><rect x="10" y="-72" width="52" height="76" rx="24" fill="{col}"/>'
    g += f'<ellipse cx="0" cy="-120" rx="86" ry="90" fill="{col}"/><ellipse cx="0" cy="-106" rx="52" ry="58" fill="#e8c098"/>'
    if who == "dad":
        g += '<path d="M-78 -160 Q-40 -180 -14 -168 L-22 -50 Q-60 -56 -82 -90 Z M78 -160 Q40 -180 14 -168 L22 -50 Q60 -56 82 -90 Z" fill="#3a8a5a"/>' + "".join(f'<circle cx="-26" cy="{v}" r="6" fill="{GOLD}"/>' for v in (-130, -100, -72))
    elif who == "mum":
        g += '<path d="M-50 -118 H50 L66 -48 Q0 -26 -66 -48 Z" fill="#fff6ee"/><path d="M-70 -118 H70" stroke="#e0564a" stroke-width="14" stroke-linecap="round"/><circle cx="-24" cy="-78" r="8" fill="#e0564a"/><circle cx="22" cy="-62" r="8" fill="#e0564a"/>'
    for hx, hy in (lh, rh):
        sx = -62 if hx < 0 else 62
        g += f'<path d="M{sx} -150 L{hx} {hy}" stroke="{col}" stroke-width="44" stroke-linecap="round"/><circle cx="{hx}" cy="{hy}" r="18" fill="#e8c098"/>'
    for ex in (-62, 62):
        g += f'<circle cx="{ex}" cy="-296" r="32" fill="{col}"/><circle cx="{ex}" cy="-296" r="17" fill="#e8c098"/>'
    g += f'<circle cx="0" cy="-232" r="82" fill="{col}"/>'
    if who == "dad":
        g += "".join(f'<path d="M{a} -308 q10 -30 22 -2" stroke="{col}" stroke-width="12" fill="none" stroke-linecap="round"/>' for a in (-34, -8, 18))
    g += '<ellipse cx="0" cy="-205" rx="44" ry="36" fill="#f0d0a8"/><ellipse cx="0" cy="-222" rx="19" ry="13" fill="#3a2418"/>'
    g += f'<circle cx="-30" cy="-250" r="10" fill="{INK}"/><circle cx="30" cy="-250" r="10" fill="{INK}"/><circle cx="-27" cy="-253" r="3" fill="#fff"/><circle cx="33" cy="-253" r="3" fill="#fff"/>'
    g += f'<ellipse cx="-56" cy="-218" rx="13" ry="9" fill="{ROSE}" opacity=".55"/><ellipse cx="56" cy="-218" rx="13" ry="9" fill="{ROSE}" opacity=".55"/>'
    if mood == "smile":
        g += f'<path d="M-20 -198 Q0 -178 20 -198" stroke="{INK}" stroke-width="6" fill="none" stroke-linecap="round"/>'
    elif mood == "open":
        g += '<ellipse cx="0" cy="-189" rx="19" ry="17" fill="#8a2a2a"/><ellipse cx="0" cy="-180" rx="11" ry="7" fill="#ff8f8f"/>'
    else:      # surprised and a little cross
        g += f'<path d="M-18 -188 Q0 -204 18 -188" stroke="{INK}" stroke-width="6" fill="none" stroke-linecap="round"/>'
        g += f'<path d="M-46 -274 Q-30 -280 -16 -266 M46 -274 Q30 -280 16 -266" stroke="{INK}" stroke-width="6" fill="none" stroke-linecap="round"/>'
    if who == "cub":
        g += '<path d="M0 -154 L-46 -176 L-46 -132 Z M0 -154 L46 -176 L46 -132 Z" fill="#3a8ad8"/><circle cx="0" cy="-154" r="12" fill="#2a6ab8"/>'
    if who == "mum":
        g += '<path d="M42 -300 L14 -322 L18 -288 Z M42 -300 L70 -320 L68 -286 Z" fill="#e0564a"/><circle cx="42" cy="-301" r="9" fill="#c0392b"/>'
    return g + '</g>'


def girl(x, y, s=1.0, mood="smile", lh=(-60, -80), rh=(60, -80), flip=1):
    body = lady(0, 0, 1.0, robe="#e0564a", trim="#fff", hair="#e8b850", hat="", mood=mood, lh=lh, rh=rh)
    braid = "".join(f'<ellipse cx="{-52-i*3}" cy="{-170+i*24}" rx="14" ry="17" fill="#e8b850"/>' for i in range(4)) + '<circle cx="-62" cy="-74" r="11" fill="#3a8ad8"/>'
    return f'<g transform="translate({x} {y}) scale({s*flip} {s})">{body}{braid}</g>'


def forest(y=690, r=None, n=12):
    r = r or R(5)
    b = cloud(320, 120, .8) + cloud(1200, 90, .6)
    b += "".join(fpine(x, y - 30, r.randint(300, 440), "#6cae84") for x in range(40, 1650, 150))
    b += meadow(y)
    return b


def edges(y=800):
    return oak(80, y, 560) + fpine(220, y + 20, 340) + oak(1530, y, 520) + fpine(1380, y + 10, 300)


def house(x, y, s=1.0, open_=True):
    g = '<rect x="-270" y="-330" width="540" height="330" rx="18" fill="#d9975a"/>' + "".join(f'<path d="M-270 {-330+i*55} H270" stroke="#b87a42" stroke-width="6"/>' for i in range(1, 6))
    g += '<rect x="130" y="-520" width="60" height="150" fill="#c0604a"/><path d="M-320 -310 L0 -540 L320 -310 Z" fill="#c8503a"/><path d="M-320 -310 L0 -540 L320 -310" stroke="#ffd36b" stroke-width="14" fill="none"/>'
    for wx in (-230, 110):
        g += f'<rect x="{wx}" y="-250" width="120" height="120" rx="16" fill="#bfe6ff" stroke="#fff" stroke-width="12"/><path d="M{wx+60} -250 V-130 M{wx} -190 H{wx+120}" stroke="#fff" stroke-width="7"/>'
    g += '<rect x="-66" y="-220" width="132" height="220" rx="16" fill="#5a3420"/>'
    if open_:
        g += '<rect x="-56" y="-210" width="112" height="210" fill="#ffd890"/><path d="M56 -210 L130 -232 V16 L56 0 Z" fill="#9a6034"/><circle cx="112" cy="-100" r="8" fill="#ffd36b"/>'
    return at(x, y, s, g)


def bowl(x, y, size, full=True, col="#e8e0d0"):
    w = {"big": 150, "mid": 115, "small": 80}[size]
    col = {"big": "#e0864a", "mid": "#e8c050", "small": "#3a8ad8"}[size]
    g = ""
    if full:
        g += "".join(f'<path d="M{x+d} {y-w*.62} q-20 -26 0 -52 q20 -26 0 -52" stroke="#fff" stroke-width="9" fill="none" opacity=".8" stroke-linecap="round"/>' for d in (-w * .4, w * .2))
    g += f'<path d="M{x-w} {y-w*.5} Q{x-w*.9} {y+6} {x} {y+8} Q{x+w*.9} {y+6} {x+w} {y-w*.5} Z" fill="{col}"/>'
    g += f'<ellipse cx="{x}" cy="{y-w*.5}" rx="{w}" ry="{w*.18}" fill="#fff4e0"/><ellipse cx="{x}" cy="{y-w*.5}" rx="{w*.86}" ry="{w*.12}" fill="{"#e8a830" if full else "#d8c8b0"}"/>'
    g += "".join(f'<circle cx="{x+d}" cy="{y-w*.24}" r="{w*.07}" fill="#fff" opacity=".85"/>' for d in (-w * .45, 0, w * .45))
    return g


def spoon(x, y, s, angle=-70):
    return f'<g transform="translate({x} {y}) rotate({angle}) scale({s})"><rect x="-8" y="-150" width="16" height="130" rx="8" fill="#c8864a"/><ellipse cx="0" cy="0" rx="30" ry="40" fill="#c8864a"/><ellipse cx="0" cy="2" rx="19" ry="27" fill="#a86a34"/></g>'


def table(y=700, x0=120, x1=1480):
    return (f'<rect x="{x0+60}" y="{y+30}" width="46" height="200" fill="#a86a38"/><rect x="{x1-106}" y="{y+30}" width="46" height="200" fill="#a86a38"/>'
            f'<rect x="{x0}" y="{y}" width="{x1-x0}" height="56" rx="18" fill="#c8864a"/><path d="M{x0+20} {y+14} H{x1-20}" stroke="#e8ac70" stroke-width="8" stroke-linecap="round"/>')


def dining(win=True):
    return room("#ffe8c0", "#c98a5a") + (window(620, 90, 360, 280, "#bfe9c8") if win else "")


def chair(x, y, size, cushion=None, broken=False):
    s = {"big": 1.45, "mid": 1.12, "small": .78}[size]
    wood = "#a86a38"
    cushion = cushion or {"big": "#3a8a5a", "mid": "#e0564a", "small": "#3a8ad8"}[size]
    if broken:
        g = f'<rect x="-120" y="-40" width="150" height="30" rx="12" fill="{wood}" transform="rotate(-14 -45 -25)"/><rect x="20" y="-60" width="26" height="130" rx="10" fill="{wood}" transform="rotate(68 33 5)"/>'
        g += f'<rect x="60" y="-140" width="26" height="130" rx="10" fill="{wood}" transform="rotate(36 73 -75)"/><ellipse cx="-40" cy="-54" rx="80" ry="24" fill="{cushion}"/><rect x="-150" y="-12" width="100" height="22" rx="10" fill="{wood}"/>'
    else:
        g = f'<rect x="-100" y="-380" width="30" height="380" rx="14" fill="{wood}"/><rect x="70" y="-380" width="30" height="380" rx="14" fill="{wood}"/><rect x="-100" y="-380" width="200" height="50" rx="22" fill="{wood}"/><rect x="-80" y="-290" width="160" height="30" rx="12" fill="{wood}"/>'
        g += f'<rect x="-114" y="-180" width="228" height="40" rx="16" fill="#c8864a"/><ellipse cx="0" cy="-184" rx="94" ry="26" fill="{cushion}"/>'
    return at(x, y, s, g)


def bed(x, y, size, quilt=None, rumpled=False, sleeper=False):
    w, h = {"big": (500, 150), "mid": (410, 250), "small": (300, 110)}[size]
    quilt = quilt or {"big": "#3a8a5a", "mid": "#e0564a", "small": "#3a8ad8"}[size]
    wood = "#a86a38"
    g = f'<rect x="{x}" y="{y-h-150}" width="40" height="{h+150}" rx="18" fill="{wood}"/><rect x="{x+w-40}" y="{y-h-60}" width="40" height="{h+60}" rx="18" fill="{wood}"/>'
    g += f'<rect x="{x+20}" y="{y-h}" width="{w-40}" height="{h*.5}" rx="20" fill="#fff6ea"/><rect x="{x+20}" y="{y-h*.55}" width="{w-40}" height="30" fill="{wood}"/>'
    g += f'<ellipse cx="{x+100}" cy="{y-h-6}" rx="70" ry="34" fill="#fff"/>'
    if sleeper:
        g += f'<circle cx="{x+110}" cy="{y-h-30}" r="48" fill="{SKIN}"/><path d="M{x+60} {y-h-34} Q{x+60} {y-h-92} {x+112} {y-h-84} Q{x+164} {y-h-88} {x+160} {y-h-34} Q{x+140} {y-h-62} {x+110} {y-h-60} Q{x+80} {y-h-62} {x+60} {y-h-34} Z" fill="#e8b850"/>' + face(x + 110, y - h - 28, 48, "sleep")
    bumps = f'Q{x+w*.4} {y-h-60} {x+w*.55} {y-h-14} Q{x+w*.7} {y-h-58} {x+w*.82} {y-h-12}' if rumpled else f'Q{x+w*.55} {y-h-50 if sleeper else y-h-14} {x+w*.82} {y-h-12}'
    g += f'<path d="M{x+160} {y-h+6} {bumps} Q{x+w-30} {y-h-20} {x+w-30} {y-h+20} V{y-h*.42} H{x+160} Z" fill="{quilt}"/>'
    g += "".join(f'<circle cx="{x+200+i*60}" cy="{y-h*.68}" r="10" fill="#fff" opacity=".7"/>' for i in range(int((w - 240) // 60) + 1))
    return g


def bedroom():
    return room("#dcebff", "#c98a5a") + window(640, 80, 320, 260, "#bfe9c8")


@art("1_forest", "A little girl in a red dress walks alone along a path among tall friendly trees", [[0.5, 0.68], [0.2, 0.45], [0.8, 0.35]], "leaves")
def a1():
    b = forest() + '<path d="M600 900 Q860 760 760 690 L820 690 Q1060 770 960 900 Z" fill="#eed49a"/>' + edges()
    return svg(b + girl(780, 840, 1.15, "smile", lh=(-80, -100), rh=(80, -70)) + flowers(R(1), 50, 720, 890), "#bfe3ff", "#f4ffe0")


@art("2_door", "The girl peeps in at the open door of a little wooden house in the forest", [[0.52, 0.62], [0.3, 0.7], [0.55, 0.25]], "leaves")
def a2():
    b = forest() + edges() + house(860, 780, 1.15) + girl(600, 850, 1.15, "open", lh=(-50, -90), rh=(100, -150))
    return svg(b + flowers(R(2), 40, 780, 890), "#bfe3ff", "#f4ffe0")


@art("3_walk", "Three bears stroll through the sunny forest: big Mikhail Ivanych, Nastasya Petrovna and little Mishutka", [[0.3, 0.55], [0.56, 0.6], [0.78, 0.72]], "leaves")
def a3():
    b = sun_face(1380, 140, 70) + forest() + '<path d="M-20 820 Q700 760 1620 830 V900 H-20 Z" fill="#eed49a"/>'
    b += bear(430, 860, "dad", rh=(120, -120)) + bear(860, 860, "mum", lh=(-110, -110), rh=(120, -110)) + bear(1230, 860, "cub", "open", lh=(-130, -140), rh=(110, -200))
    return svg(b + flowers(R(3), 30, 730, 800), "#bfe3ff", "#f4ffe0")


@art("4_bowls", "Three bowls of hot soup with three spoons on the table: a big one, a middle-sized one and a little blue one", [[0.27, 0.65], [0.57, 0.68], [0.83, 0.72]])
def a4():
    b = dining() + table(690) + bowl(430, 686, "big") + bowl(870, 686, "mid") + bowl(1250, 686, "small")
    b += spoon(630, 672, 1.2, -96) + spoon(1030, 676, .95, -96) + spoon(1380, 678, .66, -96)
    return svg(b)


@art("4b_tasting", "The girl tastes the soup from the little blue bowl and likes it best of all", [[0.6, 0.55], [0.22, 0.66], [0.85, 0.72]])
def a4b():
    b = dining() + girl(930, 840, 1.9, "smile", lh=(-80, -110), rh=(34, -176))
    b += table(690) + bowl(340, 686, "big", False) + bowl(680, 686, "mid", False) + bowl(1180, 686, "small") + spoon(992, 506, .75, -40)
    return svg(b + sparkles(R(4), 9, 1060, 1340, 450, 600, "#fff6b0"))


@art("5_chairs", "Three chairs, big, middle-sized and little with a blue cushion; the girl sits laughing on the little one", [[0.78, 0.7], [0.22, 0.45], [0.5, 0.55]])
def a5():
    b = dining() + chair(340, 830, "big") + chair(800, 830, "mid") + chair(1240, 830, "small")
    b += girl(1240, 810, .95, "open", lh=(-70, -110), rh=(70, -110))
    return svg(b + bowl(1240, 752, "small", False))


@art("6_broken", "The little chair has come apart, and the surprised girl sits on the floor", [[0.62, 0.75], [0.45, 0.6], [0.2, 0.45]])
def a6():
    b = dining() + chair(300, 830, "big") + chair(660, 830, "mid") + chair(1280, 830, "small", broken=True)
    return svg(b + girl(1010, 880, 1.05, "open", lh=(-100, -170), rh=(100, -170)))


@art("7_beds", "In the bedroom stand three beds, big, middle-sized and little, and the girl looks at them", [[0.2, 0.65], [0.55, 0.55], [0.83, 0.72]])
def a7():
    b = bedroom() + bed(40, 810, "big") + bed(590, 810, "mid") + bed(1180, 810, "small")
    return svg(b + girl(1070, 890, .9, "smile", rh=(90, -140)))


@art("8_asleep", "The girl sleeps soundly under a blue quilt in the little bed", [[0.4, 0.55], [0.6, 0.65], [0.75, 0.25]])
def a8():
    b = bedroom() + at(380, 840, 2.4, bed(0, 0, "small", sleeper=True))
    return svg(b + '<text x="640" y="310" font-family="Georgia" font-size="80" fill="#6a8ac8">z</text><text x="700" y="240" font-family="Georgia" font-size="104" fill="#6a8ac8">z</text>' )


def notes(x, y, n=3, s=1.0):
    return "".join(f'<path d="M{x+i*46*s} {y-i*30*s} q{34*s} {-24*s} {44*s} {-70*s}" stroke="#e0864a" stroke-width="{13*s}" fill="none" stroke-linecap="round"/>' for i in range(n))


@art("9_home", "Big Mikhail Ivanych looks into his bowl and gives a great surprised roar", [[0.38, 0.4], [0.6, 0.7], [0.82, 0.55]])
def a9():
    b = dining() + bear(560, 900, "dad", "open", lh=(-130, -200), rh=(130, -130), k=1.25) + bear(1130, 880, "mum", "cross")
    b += table(720, 120, 1300) + bowl(780, 716, "big", False) + bowl(1050, 716, "mid", False) + bowl(1220, 716, "small", False)
    return svg(b + bear(1440, 895, "cub", k=1.2) + notes(750, 300))


@art("10_mother", "Nastasya Petrovna peers into her bowl and growls, but not so loudly", [[0.52, 0.45], [0.55, 0.72], [0.2, 0.5]])
def a10():
    b = dining() + bear(270, 880, "dad", "cross") + bear(840, 890, "mum", "open", lh=(-120, -130), rh=(80, -200), k=1.3)
    b += table(720, 120, 1300) + bowl(340, 716, "big", False) + bowl(860, 716, "mid", False) + bowl(1200, 716, "small", False)
    return svg(b + bear(1440, 895, "cub", k=1.2) + notes(1000, 340, 2, .8))


@art("11_empty", "Little Mishutka holds up his empty blue bowl and squeaks", [[0.5, 0.5], [0.5, 0.72], [0.18, 0.5]])
def a11():
    b = dining() + bear(260, 860, "dad") + bear(1340, 860, "mum")
    b += bear(800, 880, "cub", "open", lh=(-74, -120), rh=(74, -120), k=1.8)
    b += f'<g transform="translate(800 790) scale(1.35) translate(-800 -716)">{bowl(800, 716, "small", False)}</g>'
    return svg(b + notes(970, 450, 3, .7))


@art("12_chairs", "Papa and Mama bear find their chairs pushed out of place", [[0.3, 0.45], [0.65, 0.5], [0.87, 0.75]])
def a12():
    b = dining() + f'<g transform="rotate(-9 270 830)">{chair(270, 830, "big")}</g>' + f'<g transform="rotate(10 960 830)">{chair(960, 830, "mid")}</g>' + chair(1420, 850, "small", broken=True)
    return svg(b + bear(580, 880, "dad", "cross", lh=(-170, -170)) + bear(1190, 880, "mum", "cross", lh=(-150, -160)) )


@art("12b_cubchair", "Mishutka looks sadly at his broken little chair", [[0.4, 0.55], [0.65, 0.75], [0.15, 0.5]])
def a12b():
    b = dining() + bear(210, 860, "dad", "cross", k=.9) + bear(1390, 860, "mum", "cross", k=.9)
    return svg(b + bear(620, 880, "cub", "cross", lh=(-100, -80), rh=(120, -130), k=1.6) + at(1000, 855, 1.5, chair(0, 0, "small", broken=True)))


@art("13_bedroom", "The three bears find the rumpled beds, and Mishutka spies the girl asleep in his little bed", [[0.78, 0.65], [0.35, 0.45], [0.18, 0.68]])
def a13():
    b = bedroom() + bed(30, 800, "big", rumpled=True) + bed(520, 800, "mid", rumpled=True)
    b += bear(400, 890, "dad", "cross", k=.85) + bear(760, 890, "mum", "cross", k=.85)
    b += at(1100, 820, 1.35, bed(0, 0, "small", sleeper=True))
    return svg(b + bear(1010, 890, "cub", "open", lh=(-90, -190), rh=(150, -200), k=1.0))


@art("14_escape", "The girl hops out of the open window and runs home through the sunny forest, and the bears wave their paws in surprise", [[0.55, 0.65], [0.2, 0.5], [0.8, 0.3]], "leaves")
def a14():
    b = sun_face(1400, 140, 70) + forest() + house(330, 780, 1.1, False)
    b += '<rect x="450" y="500" width="140" height="140" rx="16" fill="#6a3a24" stroke="#fff" stroke-width="12"/>'
    b += at(515, 642, .34, bear(0, 0, "dad", "open", (-130, -230), (130, -230))) + at(200, 640, .42, bear(0, 0, "cub", "open"))
    b += girl(960, 840, 1.15, "smile", lh=(-110, -170), rh=(110, -110))
    b += "".join(f'<path d="M{x} {y} h-70" stroke="#fff" stroke-width="12" stroke-linecap="round"/>' for x, y in ((850, 650), (830, 710), (860, 770)))
    return svg(b + oak(1520, 800, 480) + flowers(R(14), 40, 760, 890), "#bfe3ff", "#f4ffe0")


def cover(ru=False):
    r = R(99)
    b = "".join(fpine(x, 2500, r.randint(700, 1050), "#4a9a70") for x in range(60, 3100, 300))
    b += '<path d="M-20 2440 Q800 2300 1500 2460 T3020 2380 V3000 H-20 Z" fill="#8cc47c"/>'
    b += at(1500, 2480, 2.4, house(0, 0, 1.0))
    b += bear(620, 2900, "dad", k=1.7) + bear(2380, 2900, "mum", k=1.7) + bear(1760, 2930, "cub", "open", lh=(-120, -140), rh=(120, -200), k=1.75)
    b += girl(1200, 2930, 2.0, "smile", rh=(80, -140))
    if ru:
        return cover_svg(b, "ЛЕВ ТОЛСТОЙ", ["Три медведя"], "#2f6a8a", "#d8f4d0", size=300)
    return cover_svg(b, "LEO TOLSTOY", ["The Three Bears"], "#2f6a8a", "#d8f4d0", size=270)


if __name__ == "__main__":
    write()
    for n, fn in (("cover", cover), ("cover_ru", lambda: cover(True))):
        open(f"art/{n}.svg", "w", encoding="utf-8").write(fn())
    render()
