#!/usr/bin/env python3
"""Illustrations and cover for "Borodino" as SVG. Palette: autumn dusk and smoke, powder-grey, ember orange, one red banner.
No known paintings are copied; all figures are plain silhouettes."""
import random, math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "poor-folk"))
import make_art as _pf
from make_art2 import glow
svg, sky, stars, person = _pf.svg, _pf.sky, _pf.stars, _pf.person
GOLD, PAPER, RED = _pf.GOLD, _pf.PAPER, _pf.RED
OUT = "art"; os.makedirs(OUT, exist_ok=True)
DARK = "#14121a"


def R(s): return random.Random(s)


def soldier(x, y, s=1.0, col=DARK, gun=True, lean=0):
    g = f'<g transform="translate({x} {y}) rotate({lean}) scale({s})" fill="{col}">'
    g += '<rect x="-12" y="-150" width="24" height="34" rx="3"/><rect x="-16" y="-120" width="32" height="6"/><circle cx="0" cy="-104" r="13"/>'
    g += '<path d="M-22 -92 Q0 -102 22 -92 L28 -28 L-28 -28 Z"/><rect x="-18" y="-30" width="13" height="50"/><rect x="5" y="-30" width="13" height="50"/>'
    if gun:
        g += f'<rect x="26" y="-170" width="5" height="190"/><path d="M26 -170 l3 -26 l3 26 z"/><path d="M-6 -86 L28 -70" stroke="{col}" stroke-width="9"/>'
    return g + '</g>'


def horse(x, y, s=1.0, col=DARK, rider=True, flip=1, pennant=None):
    g = f'<g transform="translate({x} {y}) scale({s*flip} {s})" fill="{col}">'
    g += '<ellipse cx="0" cy="-80" rx="78" ry="38"/><path d="M60 -96 L98 -150 L124 -142 L112 -104 L80 -70 Z"/><ellipse cx="116" cy="-138" rx="26" ry="14" transform="rotate(25 116 -138)"/>'
    g += '<rect x="-64" y="-52" width="12" height="62"/><rect x="-36" y="-52" width="12" height="62"/><rect x="34" y="-52" width="12" height="62"/><rect x="58" y="-52" width="12" height="62"/>'
    g += '<path d="M-76 -92 Q-120 -70 -110 -30" stroke="' + col + '" stroke-width="12" fill="none"/>'
    if rider:
        g += '<path d="M-14 -112 Q0 -126 16 -112 L20 -78 L-18 -78 Z"/><circle cx="2" cy="-132" r="12"/><rect x="-8" y="-170" width="20" height="30"/>'
        g += '<rect x="22" y="-250" width="4" height="190" transform="rotate(8 22 -60)"/>'
        if pennant: g += f'<path d="M30 -246 l50 12 l-50 14 z" fill="{pennant}"/>'
    return g + '</g>'


def flakes_leaves(r, n, cols=("#b8742e", "#a05a28", "#c89a3e")):
    return "".join(f'<ellipse cx="{r.randint(0,1600)}" cy="{r.randint(560,880)}" rx="{r.randint(5,9)}" ry="3" fill="{r.choice(cols)}" opacity=".8"/>' for _ in range(n))


def birch(x, h, w=16):
    b = f'<rect x="{x}" y="{900-h}" width="{w}" height="{h}" fill="#e6e2d6"/>'
    b += "".join(f'<rect x="{x+2}" y="{900-h+k*38+10}" width="{w-4}" height="5" fill="#2a2630"/>' for k in range(int(h/38)))
    b += f'<path d="M{x+w/2} {900-h} q-60 -30 -80 -110 M{x+w/2} {900-h+20} q50 -40 70 -100" stroke="#e6e2d6" stroke-width="8" fill="none"/>'
    b += f'<ellipse cx="{x-50}" cy="{900-h-120}" rx="70" ry="50" fill="#c8923a"/><ellipse cx="{x+60}" cy="{900-h-100}" rx="60" ry="46" fill="#b0702e"/>'
    return b


def cannon(x, y, s=1.0, col="#2a2630"):
    return (f'<g transform="translate({x} {y}) scale({s})" fill="{col}"><rect x="-90" y="-78" width="200" height="30" rx="14" transform="rotate(-8)"/>'
            f'<circle cx="-10" cy="-30" r="44" fill="none" stroke="{col}" stroke-width="12"/><circle cx="-10" cy="-30" r="8"/>'
            f'<path d="M-80 -40 L-10 -30 L-110 0 Z"/></g>')


# 1 -- the bench: an old soldier with a medal and a young man, a hut, birches, Moscow's domes in the far smoke
def a1():
    r = R(1); d, b = sky("#3a3a6a", "#e8a05a")
    b += '<rect y="600" width="1600" height="300" fill="#6a5a3a"/><path d="M0 610 Q400 560 900 610 T1600 590 L1600 700 L0 700 Z" fill="#7a6a42"/>'
    b += '<g fill="#2a2434" opacity=".8"><rect x="1080" y="520" width="360" height="90"/><rect x="1110" y="480" width="40" height="50"/><rect x="1180" y="450" width="30" height="80"/><ellipse cx="1195" cy="448" rx="26" ry="30"/><rect x="1260" y="490" width="40" height="40"/><ellipse cx="1280" cy="488" rx="22" ry="26"/><rect x="1340" y="500" width="60" height="30"/><ellipse cx="1370" cy="498" rx="24" ry="22"/></g>'
    b += '<path d="M1210 440 q-30 -90 20 -170 q40 -70 -10 -150" stroke="#6a5a62" stroke-width="40" fill="none" opacity=".35"/>' + f'<circle cx="1240" cy="560" r="110" fill="#e0742e" opacity=".18"/>'
    b += '<rect x="80" y="420" width="420" height="230" fill="#5a4030"/><polygon points="50,430 290,300 530,430" fill="#8a6a3a"/><rect x="140" y="480" width="70" height="80" fill="#e8b85a"/><rect x="140" y="480" width="70" height="80" fill="none" stroke="#2a1c16" stroke-width="6"/><rect x="330" y="520" width="80" height="130" fill="#3a2a22"/>'
    b += birch(620, 420) + birch(1500, 360)
    b += '<rect x="720" y="680" width="360" height="20" fill="#4a3220"/><rect x="740" y="700" width="16" height="70" fill="#3a2418"/><rect x="1044" y="700" width="16" height="70" fill="#3a2418"/><rect x="720" y="630" width="360" height="12" fill="#4a3220"/>'
    # the old soldier, seated: grey beard, cap, a gold medal
    b += f'<g><path d="M790 560 Q840 540 890 560 L910 680 L780 680 Z" fill="#4a5a4a"/><circle cx="842" cy="522" r="30" fill="#e0b896"/><path d="M812 540 Q842 600 872 540 Z" fill="#d8d4cc"/><path d="M810 508 Q842 480 874 508 L874 498 Q842 470 810 498 Z" fill="#2a2a3a"/><circle cx="860" cy="590" r="9" fill="{GOLD}"/><rect x="780" y="680" width="40" height="80" fill="#2a2a3a"/><rect x="860" y="680" width="40" height="80" fill="#2a2a3a"/><path d="M890 590 L950 650" stroke="#4a5a4a" stroke-width="22"/></g>'
    b += f'<g fill="#2a3a5a"><circle cx="1000" cy="500" r="26" fill="#e0b896"/><path d="M975 480 Q1000 450 1025 480 L1025 470 Q1000 440 975 470 Z" fill="#3a2a22"/><path d="M965 530 Q1000 520 1035 530 L1050 680 L950 680 Z"/><rect x="962" y="680" width="34" height="90"/><rect x="1004" y="680" width="34" height="90"/></g>'
    b += flakes_leaves(r, 40)
    return svg(b, d)


# 2 -- the redoubt at dawn: an earth wall with a cannon, soldiers, blue forest, the French far away
def a2():
    r = R(2); d, b = sky("#6a8ab4", "#f0c898")
    b += '<circle cx="1180" cy="470" r="70" fill="#fff0c8" opacity=".85"/><rect y="560" width="1600" height="340" fill="#7a6a42"/>'
    b += '<path d="M0 520 Q300 470 600 520 T1200 500 T1600 520 L1600 580 L0 580 Z" fill="#46688a"/>' + "".join(f'<polygon points="{x},520 {x+30},{470-r.randint(0,40)} {x+60},520" fill="#46688a"/>' for x in range(0, 1600, 60))
    b += '<g fill="#2a2e44">' + "".join(f'<rect x="{x}" y="{560+r.randint(0,10)}" width="6" height="22"/><circle cx="{x+3}" cy="{556+r.randint(0,10)}" r="4"/>' for x in range(700, 1500, 14)) + '</g>'
    b += '<path d="M-20 760 L260 600 L1180 600 L1620 780 L1620 910 L-20 910 Z" fill="#5a4630"/><path d="M-20 760 L260 600 L1180 600 L1620 780" stroke="#7a6240" stroke-width="12" fill="none"/>'
    b += "".join(f'<rect x="{x}" y="590" width="44" height="40" rx="10" fill="#8a6a3a"/>' for x in range(300, 1160, 70))
    b += cannon(480, 700, 1.4) + cannon(900, 700, 1.2) + '<rect x="1260" y="660" width="160" height="120" fill="#4a3a28"/>'
    b += soldier(660, 800, 1.2) + soldier(720, 806, 1.1, gun=False) + soldier(1050, 800, 1.2) + soldier(300, 810, 1.15, lean=-4)
    b += '<path d="M600 640 q8 -30 -6 -50" stroke="#c8c0b8" stroke-width="10" fill="none" opacity=".5"/>' + flakes_leaves(r, 50)
    return svg(b, d)


# 3 -- the night bivouac: a fire, a gun carriage, a man sharpening his bayonet, another cleaning a shako, enemy fires far off
def a3():
    r = R(3); d, b = sky("#10131f", "#2a2438")
    b += stars(r, 110, 1600, 380) + '<rect y="640" width="1600" height="260" fill="#1c1a1a"/>'
    b += "".join(f'<circle cx="{x}" cy="{y}" r="6" fill="#e8a040"/><circle cx="{x}" cy="{y}" r="22" fill="#e8a040" opacity=".15"/>' for x, y in ((120, 600), (260, 610), (400, 598), (520, 606), (180, 590), (340, 592)))
    b += '<path d="M0 640 Q300 600 700 640 L0 660 Z" fill="#161616"/>'
    b += '<circle cx="780" cy="720" r="320" fill="#e07a30" opacity=".12"/><circle cx="780" cy="720" r="170" fill="#e07a30" opacity=".2"/>'
    b += '<path d="M730 740 Q740 660 780 620 Q800 680 840 660 Q840 720 830 740 Z" fill="#e8742e"/><path d="M752 740 Q760 690 785 666 Q800 700 820 700 Q815 730 810 740 Z" fill="#f4d27a"/><rect x="700" y="740" width="170" height="14" rx="6" fill="#3a2418"/>'
    b += '<g fill="#2a2630"><rect x="1100" y="520" width="360" height="26" rx="12" transform="rotate(-6 1100 520)"/><circle cx="1180" cy="660" r="80" fill="none" stroke="#2a2630" stroke-width="16"/><circle cx="1180" cy="660" r="10"/><rect x="1180" y="600" width="260" height="30" transform="rotate(14 1180 600)"/></g>'
    b += f'<g fill="#0e0d14"><circle cx="560" cy="640" r="22"/><path d="M526 664 Q560 650 596 664 L610 756 L520 760 Z"/><rect x="520" y="756" width="30" height="40"/><rect x="566" y="756" width="30" height="40"/><path d="M596 690 L690 720" stroke="#0e0d14" stroke-width="12"/></g><path d="M650 706 l60 -26" stroke="#cfd0d8" stroke-width="5"/>'
    b += f'<g fill="#0e0d14"><circle cx="1000" cy="650" r="22"/><path d="M968 674 Q1000 660 1034 674 L1048 760 L956 764 Z"/><rect x="960" y="760" width="30" height="40"/><rect x="1008" y="760" width="30" height="40"/><rect x="936" y="700" width="46" height="46" rx="8" fill="#3a3a48"/></g>'
    b += '<g fill="#0e0d14"><ellipse cx="300" cy="800" rx="90" ry="24"/><circle cx="380" cy="790" r="18"/></g>'
    return svg(b, d)


# 4 -- the battle: smoke, lancers with pennants, dragoons, flashes, banners, a heap of bodies, bayonets
def a4():
    r = R(4); d, b = sky("#5a5058", "#c07a48")
    b += '<circle cx="1260" cy="300" r="90" fill="#f0c880" opacity=".5"/>' + "".join(f'<ellipse cx="{r.randint(0,1600)}" cy="{r.randint(60,520)}" rx="{r.randint(120,260)}" ry="{r.randint(40,90)}" fill="#3a3238" opacity=".35"/>' for _ in range(9))
    b += '<rect y="660" width="1600" height="240" fill="#3a2e28"/>'
    b += "".join(f'<circle cx="{x}" cy="{y}" r="{rr}" fill="#f4a23a" opacity=".85"/><circle cx="{x}" cy="{y}" r="{rr*2.2:.0f}" fill="#f4a23a" opacity=".2"/>' for x, y, rr in ((520, 560, 18), (980, 540, 14), (1320, 600, 16)))
    b += horse(260, 820, 1.1, pennant=RED) + horse(1180, 800, .95, flip=-1, pennant="#e8c84a") + horse(760, 760, .7, rider=True, pennant=RED)
    b += "".join(soldier(x, y, s, gun=True, lean=l) for x, y, s, l in ((560, 790, 1.0, 6), (640, 800, 1.05, -4), (880, 780, .9, 5), (1020, 795, 1.0, -6), (1400, 800, 1.1, 4)))
    b += f'<g><rect x="920" y="360" width="6" height="320" fill="#2a2018"/><path d="M926 366 q120 -30 200 20 q-60 30 -10 70 q-90 -10 -190 10 z" fill="{RED}"/></g>'
    b += f'<g><rect x="380" y="420" width="6" height="280" fill="#2a2018"/><path d="M386 426 q100 -20 160 20 q-50 24 -8 56 q-70 -10 -152 10 z" fill="#e8dcc0"/></g>'
    b += '<g fill="#1c1618">' + "".join(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" transform="rotate({a} {x} {y})"/>' for x, y, rx, ry, a in ((700, 862, 70, 20, -8), (800, 868, 80, 22, 4), (900, 860, 60, 18, 12), (760, 846, 60, 18, -4), (1080, 866, 70, 20, 6), (180, 870, 60, 18, -6))) + '</g>'
    b += '<path d="M0 640 q300 -40 600 10 t1000 -20" stroke="#6a6068" stroke-width="40" fill="none" opacity=".35"/>'
    return svg(b, d)


# 5 -- the evening after the battle: sunset over the field, a drummer, stacked muskets, soldiers counting, the enemy retreating
def a5():
    r = R(5); d, b = sky("#3a2a4a", "#e0603a")
    b += '<circle cx="1020" cy="610" r="130" fill="#ffd28a" opacity=".9"/><rect y="640" width="1600" height="260" fill="#3a2a2a"/><path d="M0 650 Q400 620 900 650 T1600 640 L1600 700 L0 700 Z" fill="#2c2226"/>'
    b += '<g fill="#1a1620" opacity=".9">' + "".join(f'<rect x="{x}" y="{628+r.randint(0,8)}" width="5" height="24"/><circle cx="{x+2}" cy="{624+r.randint(0,8)}" r="4"/>' for x in range(1100, 1560, 16)) + '</g>'
    b += '<path d="M0 300 q400 -60 900 -20 t700 -30" stroke="#6a4a5a" stroke-width="70" fill="none" opacity=".25"/>'
    b += "".join(f'<circle cx="{x}" cy="{y}" r="9" fill="#f08a3a"/><circle cx="{x}" cy="{y}" r="34" fill="#f08a3a" opacity=".2"/>' for x, y in ((200, 760), (420, 780), (1380, 770)))
    # stacked muskets
    for cx in (560, 700):
        b += f'<g stroke="#14121a" stroke-width="7">' + "".join(f'<line x1="{cx+dx}" y1="780" x2="{cx}" y2="560"/>' for dx in (-60, -20, 20, 60)) + '</g>' + f'<circle cx="{cx}" cy="560" r="8" fill="#14121a"/>'
    b += soldier(820, 820, 1.2, gun=False) + soldier(900, 826, 1.1, gun=False, lean=8) + soldier(300, 830, 1.15, gun=False)
    b += f'<g fill="#14121a"><circle cx="1200" cy="740" r="22"/><path d="M1168 764 Q1200 750 1234 764 L1248 836 L1156 840 Z"/><rect x="1160" y="836" width="30" height="50"/><rect x="1208" y="836" width="30" height="50"/><ellipse cx="1260" cy="790" rx="50" ry="36" fill="#6a4a2a"/><rect x="1215" y="780" width="10" height="20" fill="#14121a"/></g><path d="M1236 776 l30 -40 M1280 776 l40 -30" stroke="#e8dcc0" stroke-width="5"/>'
    b += f'<g><rect x="1440" y="520" width="6" height="320" fill="#2a2018" transform="rotate(14 1440 840)"/><path d="M1448 530 q-80 20 -100 70 q50 -10 110 20 z" fill="{RED}" opacity=".9" transform="rotate(14 1440 840)"/></g>'
    b += flakes_leaves(r, 30)
    return svg(b, d)


from make_art2 import candle, paper, table, book


# 6 -- the poet at his desk at night: an officer in a hussar jacket writing by a candle, a sabre on the wall, a window with a moon
def a6():
    r = R(6); d, b = sky("#1c1a2a", "#2e2638")
    b += '<rect y="660" width="1600" height="240" fill="#1e1720"/>'
    b += '<rect x="1060" y="150" width="300" height="380" fill="#10163a"/>' + stars(r, 25, 1360, 520).replace('cx="', 'cx="').replace('', '') 
    b += '<circle cx="1240" cy="260" r="46" fill="#f4ecd0"/><rect x="1060" y="150" width="300" height="380" fill="none" stroke="#2a1d1a" stroke-width="14"/><line x1="1210" y1="150" x2="1210" y2="530" stroke="#2a1d1a" stroke-width="10"/><line x1="1060" y1="340" x2="1360" y2="340" stroke="#2a1d1a" stroke-width="10"/>'
    b += '<rect x="120" y="140" width="520" height="12" fill="#4a3220"/>' + "".join(f'<rect x="{x}" y="{70+k%2*10}" width="26" height="{70-k%2*10}" fill="{c}"/>' for k, (x, c) in enumerate(zip(range(150, 600, 34), ["#6a3a32", "#3a4a5a", "#7a6240", "#4a3a5a", "#5a4630", "#6a3a32", "#3a4a5a", "#7a6240", "#4a3a5a", "#5a4630", "#6a3a32", "#3a4a5a", "#7a6240"])))
    b += '<g transform="rotate(-24 330 470)"><rect x="320" y="270" width="12" height="400" fill="#b8bcc8"/><rect x="292" y="640" width="68" height="12" fill="#c8a24a"/><rect x="320" y="650" width="12" height="70" fill="#5a3a22"/></g>'
    b += table(640, 380, 1160) + glow(560, 520, 420, .3) + candle(560, 640, 100) + paper(760, 636, 280, 12, -3) + paper(940, 634, 190, 12, 4)
    b += '<g fill="#14161e"><circle cx="880" cy="440" r="40"/><path d="M820 480 Q880 456 940 480 L970 640 L800 640 Z"/></g><path d="M830 470 Q880 520 930 470" stroke="#c8a24a" stroke-width="6" fill="none"/><path d="M858 410 Q880 390 902 410" stroke="#3a2418" stroke-width="12" fill="none"/>'
    b += '<path d="M930 540 L790 626" stroke="#14161e" stroke-width="26"/><path d="M790 626 l-30 -70" stroke="#f1e6cc" stroke-width="5"/>'
    return svg(b, d)


# 7 -- the field before the battle: dawn mist, an old general on a knoll with a spyglass, the Russian line and redoubt, enemy campfires far off
def a7():
    r = R(7); d, b = sky("#7a8ab0", "#f0d0a8")
    b += '<circle cx="1320" cy="500" r="64" fill="#fff0c8" opacity=".8"/><rect y="560" width="1600" height="340" fill="#6a6a4a"/><path d="M0 570 Q500 520 1000 570 T1600 560 L1600 640 L0 640 Z" fill="#7a7a52"/>'
    b += '<path d="M0 560 Q400 520 800 560 T1600 540" stroke="#e8e0d8" stroke-width="60" fill="none" opacity=".35"/>'
    b += "".join(f'<circle cx="{x}" cy="{y}" r="5" fill="#e8a040"/><circle cx="{x}" cy="{y}" r="16" fill="#e8a040" opacity=".2"/>' for x, y in ((900, 552), (980, 548), (1060, 556), (1150, 550), (1240, 553), (1340, 549), (1440, 555)))
    b += '<g fill="#2a2e44" opacity=".8">' + "".join(f'<rect x="{x}" y="{618+r.randint(0,10)}" width="6" height="24"/><circle cx="{x+3}" cy="{614+r.randint(0,10)}" r="4"/>' for x in range(80, 700, 13)) + '</g>'
    b += '<path d="M0 760 L360 650 L760 650 L1000 720 L1000 910 L0 910 Z" fill="#5a4630"/><path d="M0 760 L360 650 L760 650 L1000 720" stroke="#7a6240" stroke-width="12" fill="none"/>' + cannon(520, 690, 1.0)
    b += '<path d="M1000 900 Q1180 700 1400 760 Q1520 790 1600 900 Z" fill="#4a4a38"/>'
    b += horse(1180, 800, .8, rider=False, flip=-1)
    b += f'<g fill="#14121a"><circle cx="1340" cy="702" r="15"/><path d="M1310 716 Q1340 704 1370 716 L1380 786 L1300 790 Z"/><rect x="1304" y="786" width="30" height="44"/><rect x="1346" y="786" width="30" height="44"/><path d="M1370 730 L1430 696" stroke="#14121a" stroke-width="12"/></g><path d="M1424 700 l60 -40" stroke="#c8a24a" stroke-width="7"/>'
    b += '<path d="M1318 690 q22 -18 44 0 l-4 -14 q-18 -12 -36 0 z" fill="#14121a"/>' + soldier(1500, 840, .9, gun=False)
    b += soldier(240, 810, 1.1) + soldier(330, 816, 1.05, gun=False) + soldier(900, 790, .8) + flakes_leaves(r, 30)
    return svg(b, d)


# 8 -- a map-like view: the road from the Neman, the Moskva river, Moscow with domes in the east, Borodino marked with crossed swords
def a8():
    r = R(8); d, b = sky("#d8c8a0", "#c8b488")
    b += "".join(f'<path d="M0 {y} Q400 {y-40+r.randint(-20,20)} 800 {y+10} T1600 {y-10}" stroke="#bca878" stroke-width="2" fill="none" opacity=".6"/>' for y in range(80, 900, 60))
    b += '<path d="M-20 700 C300 640 500 760 760 620 S1180 520 1330 430 S1520 330 1640 360" stroke="#7a9ab8" stroke-width="30" fill="none" stroke-linecap="round"/><path d="M-20 700 C300 640 500 760 760 620 S1180 520 1330 430 S1520 330 1640 360" stroke="#a8c4d8" stroke-width="12" fill="none" stroke-linecap="round"/>'
    b += '<path d="M60 380 C400 400 600 520 880 560" stroke="#2a3a5a" stroke-width="16" fill="none" stroke-dasharray="1 0"/><path d="M880 560 l-34 -30 m34 30 l-42 18" stroke="#2a3a5a" stroke-width="16" fill="none"/>'
    b += '<path d="M900 590 C1100 560 1200 520 1330 470" stroke="#b04030" stroke-width="12" fill="none" stroke-dasharray="26 18"/><path d="M1330 470 l-36 6 m36 -6 l-20 -30" stroke="#b04030" stroke-width="12" fill="none"/>'
    b += '<path d="M1330 430 m-120 -60 q120 -100 240 0 q60 100 -20 190 q-120 70 -210 -20 q-60 -80 -10 -170 z" fill="#a89870" opacity=".55"/>'
    for x, y in ((1330, 446),):
        b += f'<circle cx="{x}" cy="{y}" r="84" fill="#e8dcc0" stroke="#4a3a28" stroke-width="8"/><circle cx="{x}" cy="{y}" r="50" fill="none" stroke="#4a3a28" stroke-width="5"/><circle cx="{x}" cy="{y}" r="16" fill="#c8402e"/>'
        b += f'<rect x="{x-9}" y="{y-150}" width="18" height="60" fill="#4a3a28"/><ellipse cx="{x}" cy="{y-158}" rx="22" ry="26" fill="#c8a24a"/><rect x="{x-46}" y="{y-120}" width="12" height="40" fill="#4a3a28"/><ellipse cx="{x-40}" cy="{y-126}" rx="16" ry="20" fill="#c8a24a"/><rect x="{x+34}" y="{y-120}" width="12" height="40" fill="#4a3a28"/><ellipse cx="{x+40}" cy="{y-126}" rx="16" ry="20" fill="#c8a24a"/>'
    b += '<g stroke="#14121a" stroke-width="12" stroke-linecap="round"><line x1="820" y1="520" x2="940" y2="640"/><line x1="940" y1="520" x2="820" y2="640"/></g><circle cx="880" cy="580" r="86" fill="none" stroke="#b04030" stroke-width="8"/>'
    b += '<g fill="#6a5a3a">' + "".join(f'<polygon points="{x},{y} {x+18},{y-44} {x+36},{y}"/>' for x, y in ((200, 640), (250, 660), (300, 636), (420, 240), (470, 262), (520, 238), (640, 300), (700, 320), (1100, 800), (1150, 820), (1200, 796), (1450, 700), (1500, 720))) + '</g>'
    b += '<g font-family="Georgia, serif" font-style="italic" fill="#3a2a18" font-size="46"><text x="1330" y="600" text-anchor="middle">Moscow</text><text x="700" y="740">Borodino</text><text x="70" y="330">from the Neman</text><text x="1060" y="352" font-size="36" fill="#4a6a88">Moskva</text></g>'
    return svg(b, d)


# 9 -- the poem today: a lamp, an open book and a school satchel on a table, a window with winter dusk
def a9():
    r = R(9); d, b = sky("#2a2a42", "#4a3a44")
    b += '<rect y="640" width="1600" height="260" fill="#241c22"/><rect x="1000" y="140" width="380" height="400" fill="#2a3a6a"/><rect x="1000" y="140" width="380" height="400" fill="none" stroke="#2a1d1a" stroke-width="14"/><line x1="1190" y1="140" x2="1190" y2="540" stroke="#2a1d1a" stroke-width="10"/>' + stars(r, 20, 1380, 520)
    b += '<g fill="#d8dcec" opacity=".8">' + "".join(f'<circle cx="{r.randint(1010,1370)}" cy="{r.randint(150,530)}" r="3"/>' for _ in range(30)) + '</g>'
    b += table(620, 180, 1500)
    b += '<path d="M520 610 L760 580 L800 600 L840 580 L1080 610 L1080 624 L520 624 Z" fill="#f1e6cc"/><path d="M800 600 L800 624" stroke="#b9a98a" stroke-width="4"/>' + "".join(f'<rect x="{x}" y="{595-i*2}" width="{w}" height="3" fill="#8a7a62"/>' for i, (x, w) in enumerate(((560, 180), (570, 160), (580, 170), (860, 180), (870, 160), (880, 170))))
    b += '<path d="M770 560 q30 -30 60 -10" stroke="#c4432e" stroke-width="5" fill="none"/>'
    b += glow(360, 500, 400, .3) + '<rect x="340" y="560" width="40" height="60" fill="#3a2a22"/><path d="M330 560 Q360 420 390 560 Z" fill="#c8a24a"/><circle cx="360" cy="500" r="16" fill="#f4d27a"/>'
    b += '<g fill="#5a3a2c"><rect x="1180" y="520" width="190" height="100" rx="14"/><rect x="1200" y="500" width="150" height="26" rx="10" fill="#4a2a20"/></g><rect x="1210" y="560" width="40" height="24" fill="#c8a24a" opacity=".7"/>'
    b += '<path d="M200 600 l10 -40 l40 10 l10 30 z M260 610 l-4 -40 l36 -4" fill="#3a4a5a"/>' + '<rect x="1240" y="190" width="6" height="0" fill="none"/>'
    return svg(b, d)

def cover(ru=False):
    r = R(8); d, b = sky("#2a2238", "#d8743a", 3000, 3000)
    b += '<circle cx="1500" cy="1750" r="360" fill="#ffd28a" opacity=".9"/><rect y="2000" width="3000" height="1000" fill="#2a2028"/>'
    b += '<path d="M0 1900 Q600 1820 1400 1900 T3000 1860 L3000 2100 L0 2100 Z" fill="#241a22"/>' + '<path d="M0 1100 q700 -200 1500 -40 t1500 -90" stroke="#6a4a5a" stroke-width="220" fill="none" opacity=".25"/>'
    b += "".join(f'<g transform="translate({x} {y}) scale({s})">' + soldier(0, 0, 3.4, gun=True).replace("translate(0 0) rotate(0) scale(3.4)", "scale(1)") + '</g>' for x, y, s in ()) 
    b += '<g fill="#0e0d14">'
    for x, h, l in ((500, 1, 4), (760, 1.1, -3), (2200, 1.05, 5), (2480, .95, -4)):
        b += soldier(x, 2780, 3.2 * h, gun=True, lean=l)
    b += '</g>'
    b += f'<g><rect x="1494" y="1500" width="14" height="900" fill="#1a1218"/><path d="M1508 1510 q280 -70 460 40 q-130 70 -20 150 q-220 -30 -440 10 z" fill="{RED}"/></g>'
    b += "".join(f'<ellipse cx="{r.randint(0,3000)}" cy="{r.randint(2100,2900)}" rx="{r.randint(12,22)}" ry="6" fill="#c8923a" opacity=".8"/>' for _ in range(90))
    T = ("МИХАИЛ ЛЕРМОНТОВ", "Бородино") if ru else ("MIKHAIL LERMONTOV", "Borodino")
    b += (f'<text x="1500" y="380" text-anchor="middle" font-family="Georgia, serif" font-size="92" letter-spacing="30" fill="#e3c27a">{T[0]}</text>'
          f'<text x="1500" y="760" text-anchor="middle" font-family="Georgia, serif" font-weight="bold" font-size="{300 if ru else 330}" fill="{PAPER}">{T[1]}</text>'
          f'<rect x="1200" y="880" width="600" height="8" fill="#e3c27a"/><rect x="1330" y="910" width="340" height="5" fill="#e3c27a"/>')
    return svg(b, d, 3000, 3000)


FILES = {"6_desk": a6, "7_field": a7, "8_map": a8, "9_book": a9, "1_bench": a1, "2_redoubt": a2, "3_bivouac": a3, "4_battle": a4, "5_evening": a5, "cover": cover, "cover_ru": lambda: cover(True)}
if __name__ == "__main__":
    for n, fn in FILES.items():
        open(f"{OUT}/{n}.svg", "w", encoding="utf-8").write(fn()); print("wrote", n)
