#!/usr/bin/env python3
"""Illustrations and cover for "Vanka" as SVG. Palette: Christmas-night blue, candle gold, frost white, one red church window."""
import random, math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "poor-folk"))
import make_art as _pf          # poor-folk's helpers (svg, sky, stars, win, person, candle ...)
from make_art2 import candle, glow, paper, table, closeup
svg, sky, stars, win, lamp, person = _pf.svg, _pf.sky, _pf.stars, _pf.win, _pf.lamp, _pf.person
from make_art2 import DWOOD
PAPER, GOLD, RED, LEAF = _pf.PAPER, _pf.GOLD, _pf.RED, _pf.LEAF
OUT = "art"; os.makedirs(OUT, exist_ok=True)
SNOW = "#e8eefc"


def R(s): return random.Random(s)


def flakes(r, n, w=1600, h=900, op=.8): return "".join(f'<circle cx="{r.randint(0,w)}" cy="{r.randint(0,h)}" r="{r.uniform(2,5):.1f}" fill="#fff" opacity="{op}"/>' for _ in range(n))


# 1 -- the shoemaker's workshop at night: a boy kneeling at a bench, a candle, lasts on shelves, a dark icon
def a1():
    d, b = sky("#15151f", "#2a2230")
    b += '<rect y="660" width="1600" height="240" fill="#1c1820"/>'
    for y in (160, 330):
        b += f'<rect x="80" y="{y}" width="640" height="12" fill="{DWOOD}"/>' + "".join(f'<path d="M{x} {y} q10 -50 50 -50 q20 0 30 18 l-10 32 z" fill="#6a4a32"/>' for x in range(110, 700, 80))
        b += f'<rect x="1000" y="{y}" width="520" height="12" fill="{DWOOD}"/>' + "".join(f'<path d="M{x} {y} q10 -50 50 -50 q20 0 30 18 l-10 32 z" fill="#5a3a28"/>' for x in range(1030, 1500, 80))
    b += f'<rect x="740" y="150" width="140" height="190" fill="#3a2a22"/><rect x="760" y="170" width="100" height="150" fill="#5a4630"/><circle cx="810" cy="215" r="30" fill="#7a6240"/><rect x="745" y="320" width="130" height="8" fill="#2a1c16"/>'
    b += f'<rect x="340" y="610" width="760" height="44" fill="#5a3a2c"/><rect x="360" y="654" width="24" height="200" fill="{DWOOD}"/><rect x="1056" y="654" width="24" height="200" fill="{DWOOD}"/>'
    b += glow(560, 500, 440, .3) + candle(560, 610, 80) + paper(760, 606, 270, 12, -2)
    b += f'<g fill="#0e0d14"><circle cx="900" cy="470" r="38"/><path d="M850 500 Q900 480 950 500 L970 640 L830 650 Z"/><rect x="800" y="610" width="180" height="30" rx="14"/></g>'
    b += win(1180, 380, 200, 220, False)
    return svg(b, d)


# 2 -- the village on Christmas night: white roofs, smoke, a red church window, the watchman and two dogs
def a2():
    r = R(2); d, b = sky("#10163a", "#35406a")
    b += stars(r, 120, 1600, 420) + '<path d="M0 90 Q500 30 1000 120 T1600 60" stroke="#dfe6ff" stroke-width="70" fill="none" opacity=".1"/>'
    b += '<rect y="620" width="1600" height="280" fill="#e0e6f4"/><path d="M0 640 Q400 600 900 640 T1600 630 L1600 700 L0 700 Z" fill="#c8d2e6"/>'
    for x, w in ((140, 260), (460, 220), (1120, 280), (1420, 200)):
        b += f'<rect x="{x}" y="500" width="{w}" height="130" fill="#4a3a38"/><polygon points="{x-20},510 {x+w/2},420 {x+w+20},510" fill="{SNOW}"/>' + win(x + 40, 540, 50, 56, True) + f'<path d="M{x+w*.7} 430 q-10 -50 14 -90 q24 -40 -6 -80" stroke="#cfd0e6" stroke-width="10" fill="none" opacity=".5"/>'
    b += f'<rect x="760" y="380" width="180" height="250" fill="#6a4a3a"/><polygon points="740,390 850,300 960,390" fill="{SNOW}"/><rect x="838" y="250" width="24" height="60" fill="{SNOW}"/><rect x="826" y="262" width="48" height="10" fill="{SNOW}"/>' + win(800, 440, 40, 100, True).replace(GOLD, "#d8402e") + win(860, 440, 40, 100, True).replace(GOLD, "#d8402e")
    b += person(1010, 760, 1.1, "#14121c") + '<rect x="1030" y="690" width="40" height="16" fill="#8a6a3a"/>'
    b += '<ellipse cx="920" cy="780" rx="42" ry="20" fill="#2a2630"/><path d="M890 770 q-30 -10 -34 14" stroke="#2a2630" stroke-width="8" fill="none"/><ellipse cx="840" cy="800" rx="60" ry="14" fill="#2a2630"/><path d="M780 796 q-30 -6 -40 8" stroke="#2a2630" stroke-width="8" fill="none"/>'
    b += "".join(f'<path d="M{x} 520 l40 -80 l40 80 z M{x+20} 560 l20 -80 l20 80 z" fill="#2a3a3a"/>' for x in (60, 1300, 1480)) + flakes(r, 90, op=.6)
    return svg(b, d)


# 3 -- a shop window in Moscow at night: fish hooks, a gun, game birds, snow outside
def a3():
    r = R(3); d, b = sky("#1c2030", "#3a3a52")
    b += '<rect y="720" width="1600" height="180" fill="#2a2a38"/>' + f'<rect x="200" y="120" width="1200" height="600" fill="{GOLD}" opacity=".2"/><rect x="200" y="120" width="1200" height="600" fill="none" stroke="#10101a" stroke-width="22"/><line x1="800" y1="120" x2="800" y2="720" stroke="#10101a" stroke-width="14"/>'
    b += "".join(f'<path d="M{x} 200 v90 q0 36 -24 36 q-20 0 -20 -22" stroke="#cfd0d8" stroke-width="6" fill="none"/><line x1="{x}" y1="200" x2="{x}" y2="170" stroke="#cfd0d8" stroke-width="3"/>' for x in range(300, 760, 60))
    b += f'<g transform="translate(900 300) rotate(-8)"><rect width="440" height="26" rx="8" fill="#4a3022"/><rect x="300" y="-10" width="140" height="44" rx="10" fill="#2a1c16"/><rect x="-90" y="6" width="100" height="10" fill="#8a8a92"/></g>'
    b += "".join(f'<ellipse cx="{x}" cy="{y}" rx="40" ry="26" fill="#6a4a3a"/><circle cx="{x+36}" cy="{y-14}" r="14" fill="#3a2a22"/><path d="M{x-40} {y} l-30 14" stroke="#3a2a22" stroke-width="8"/><line x1="{x}" y1="{y-26}" x2="{x}" y2="{y-80}" stroke="#2a1c16" stroke-width="4"/>' for x, y in ((880, 500), (1000, 520), (1120, 490), (1240, 520)))
    b += '<ellipse cx="400" cy="560" rx="70" ry="36" fill="#8a7a6a"/><path d="M330 560 q-70 -10 -80 30" stroke="#8a7a6a" stroke-width="16" fill="none"/>'
    b += person(130, 820, 1.0, "#0e0d14") + flakes(r, 120, op=.7) + lamp(1480, 520, 220)
    return svg(b, d)


# 4 -- the forest: young firs in hoarfrost, an old man and a boy, a hare
def a4():
    r = R(4); d, b = sky("#3a4a78", "#e8c8a8")
    b += '<circle cx="1260" cy="240" r="60" fill="#fff4d8" opacity=".9"/><rect y="620" width="1600" height="280" fill="#e8eef8"/><path d="M0 640 Q500 590 1000 640 T1600 625 L1600 700 L0 700 Z" fill="#cfd8ec"/>'
    for i in range(14):
        x = r.randint(40, 1560); h = r.randint(260, 420); y = 640 + r.randint(0, 30)
        b += f'<rect x="{x-8}" y="{y-40}" width="16" height="50" fill="#3a2a22"/>' + "".join(f'<polygon points="{x-int(h*.22*(1-k*.22))},{y-40-int(h*.2*k)} {x},{y-40-int(h*.2*k)-int(h*.32)} {x+int(h*.22*(1-k*.22))},{y-40-int(h*.2*k)}" fill="#2f4a44"/><polygon points="{x-int(h*.2*(1-k*.22))},{y-40-int(h*.2*k)} {x},{y-40-int(h*.2*k)-int(h*.3)} {x+int(h*.2*(1-k*.22))},{y-40-int(h*.2*k)}" fill="{SNOW}" opacity=".55"/>' for k in range(4))
    b += person(520, 760, 1.2, "#2a2230") + person(640, 780, .7, "#3a2a30") + '<ellipse cx="1180" cy="760" rx="34" ry="20" fill="#9a8a7a"/><ellipse cx="1214" cy="738" rx="12" ry="22" fill="#9a8a7a"/><circle cx="1150" cy="770" r="9" fill="#fff"/>' + '<path d="M1100 790 H1000" stroke="#c8d2e6" stroke-width="5" opacity=".6"/>' + flakes(r, 60, op=.5)
    return svg(b, d)


# 5 -- a Moscow street at dawn: a red post box on a lamp-lit corner, snow falling, a small figure in a shirt
def a5():
    r = R(5); d, b = sky("#2a3258", "#d89a8a")
    b += '<rect y="690" width="1600" height="210" fill="#d8def0"/>' + _pf.building(0, 480, 260, "#4a3a44", 0, (), 4) + _pf.building(1120, 480, 220, "#52424a", 0, (), 4) + lamp(500, 470, 230) + lamp(1100, 470, 230)
    b += f'<rect x="720" y="520" width="20" height="200" fill="#1a1a24"/><rect x="660" y="430" width="140" height="130" rx="18" fill="#c8402e"/><rect x="690" y="470" width="80" height="12" rx="6" fill="#1a1010"/><rect x="684" y="500" width="92" height="30" fill="#e8d8c0" opacity=".9"/>'
    b += f'<g fill="#0e0d14"><circle cx="880" cy="650" r="18"/><path d="M856 672 Q880 660 904 672 L910 740 L850 744 Z"/><rect x="860" y="740" width="14" height="40"/><rect x="884" y="740" width="14" height="40"/><path d="M870 690 L830 640 L842 630 L878 676 Z"/></g><rect x="826" y="628" width="26" height="18" fill="#f1e6cc"/>'
    b += flakes(r, 150, op=.85)
    return svg(b, d)


# 6 -- the dream: a stove, a grandfather with bare feet on it, reading, a little dog wagging its tail
def a6():
    d, b = sky("#2a2018", "#3a2c24")
    b += f'<rect y="700" width="1600" height="200" fill="#241a14"/><rect x="420" y="260" width="760" height="450" fill="#d8c4a0"/><rect x="420" y="250" width="760" height="40" fill="#b8a280"/>'
    b += f'<rect x="520" y="520" width="200" height="190" rx="12" fill="#1a1210"/><rect x="545" y="560" width="150" height="130" fill="#e07a3a" opacity=".92"/>' + glow(620, 620, 420, .3)
    b += f'<g fill="#3a2a30"><circle cx="880" cy="240" r="34"/><path d="M820 290 Q880 260 940 290 L960 380 L800 380 Z"/></g><path d="M850 215 Q880 185 912 215" fill="#e8e0d0"/><rect x="800" y="380" width="26" height="90" fill="#e8c8a8"/><rect x="940" y="380" width="26" height="90" fill="#e8c8a8"/><rect x="850" y="320" width="70" height="46" fill="{PAPER}" transform="rotate(-6 880 340)"/>'
    b += '<ellipse cx="1000" cy="760" rx="60" ry="26" fill="#14121a"/><circle cx="1050" cy="738" r="20" fill="#14121a"/><path d="M940 756 q-40 -30 -60 -10" stroke="#14121a" stroke-width="10" fill="none"/>' + person(1280, 760, .9, "#2a2230") + person(1380, 764, .85, "#3a2a30")
    return svg(b, d)


def cover(ru=False):
    r = R(8); d, b = sky("#10163a", "#2c3258", 3000, 3000)
    b += stars(r, 100, 3000, 1000) + '<rect y="2300" width="3000" height="700" fill="#e0e6f4"/>'
    b += f'<rect x="900" y="1500" width="1200" height="800" fill="#4a3a38"/><polygon points="840,1520 1500,1160 2160,1520" fill="{SNOW}"/>' + win(1020, 1640, 300, 380, True).replace('stroke-width="5"', 'stroke-width="12"').replace('stroke-width="4"', 'stroke-width="9"') + win(1700, 1640, 300, 380, True).replace('stroke-width="5"', 'stroke-width="12"').replace('stroke-width="4"', 'stroke-width="9"')
    b += f'<path d="M1900 1180 q-30 -120 40 -220 q70 -100 -10 -200" stroke="#cfd0e6" stroke-width="26" fill="none" opacity=".5"/>' + "".join(f'<circle cx="{r.randint(0,3000)}" cy="{r.randint(1000,3000)}" r="{r.uniform(4,9):.1f}" fill="#fff" opacity=".8"/>' for _ in range(160))
    b += f'<g fill="#0e0d14"><circle cx="560" cy="2260" r="60"/><path d="M490 2330 Q560 2290 630 2330 L650 2560 L470 2580 Z"/><rect x="500" y="2560" width="50" height="120"/><rect x="570" y="2560" width="50" height="120"/></g>'
    T = ("АНТОН ЧЕХОВ", "Ванька") if ru else ("ANTON CHEKHOV", "Vanka")
    b += (f'<text x="1500" y="380" text-anchor="middle" font-family="Georgia, serif" font-size="92" letter-spacing="30" fill="#e3c27a">{T[0]}</text>'
          f'<text x="1500" y="760" text-anchor="middle" font-family="Georgia, serif" font-weight="bold" font-size="330" fill="{PAPER}">{T[1]}</text>'
          f'<rect x="1200" y="880" width="600" height="8" fill="#e3c27a"/><rect x="1330" y="910" width="340" height="5" fill="#e3c27a"/>')
    return svg(b, d, 3000, 3000)


FILES = {"1_workshop": a1, "2_village": a2, "3_shop_window": a3, "4_forest": a4, "5_post_box": a5, "6_stove": a6, "cover": cover, "cover_ru": lambda: cover(True)}
if __name__ == "__main__":
    for n, fn in FILES.items():
        open(f"{OUT}/{n}.svg", "w", encoding="utf-8").write(fn()); print("wrote", n)
