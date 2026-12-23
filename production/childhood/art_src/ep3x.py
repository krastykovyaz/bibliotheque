#!/usr/bin/env python3
"""Childhood episode 3, extra scenes (17x1 ... 22x1). Run from the book folder: python3 art_src/ep3x.py"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ep3 import *
import ep3


def horse(x, y, s=1.0, col="#6a3a24", rider=None):
    g = f'<g transform="translate({x} {y}) scale({s})">' + shadow(0, 0, 130)
    for lx, a in ((-90, -8), (-60, 10), (60, -10), (90, 8)): g += f'<path d="M{lx} -110 L{lx+a} -4" stroke="{col}" stroke-width="15" stroke-linecap="round"/><rect x="{lx+a-9}" y="-10" width="20" height="10" fill="{INK}"/>'
    g += f'<ellipse cx="0" cy="-130" rx="115" ry="52" fill="{col}"/><path d="M80 -150 Q150 -200 150 -250 L190 -240 Q205 -190 170 -150Z" fill="{col}"/><path d="M146 -252 Q180 -270 204 -236 L188 -226Z" fill="{col}"/><path d="M100 -170 Q130 -230 142 -250" stroke="{INK}" stroke-width="12" fill="none"/><path d="M-112 -140 Q-160 -110 -150 -50" stroke="{INK}" stroke-width="12" fill="none" stroke-linecap="round"/>'
    if rider: g += rider
    return g + '</g>'


def a17x1():
    b = room("#d6c394", "#8a5a38", 650, "#a88848")
    b += window(1100, 120, 260, 380) + portrait(420, 170, 120, 150, "#5a4a3a") + stove(120, 650, 150, 300)
    b += table(560, 740, 300, 100, cloth="#8a3a3a") + f'<rect x="610" y="620" width="70" height="50" rx="8" fill="{CREAM}"/><rect x="720" y="640" width="60" height="26" rx="8" fill="#c8a040"/>'
    b += lady(420, 900, 2.6, "#8a6a2a", "#c47a3a", "bun", hat="#3a2a4a", arms="up")
    b += armchair(1100, 810, 200, 260, "#7a3a3a") + seated(1100, 770, 1.25, "#2a2a3c", HAIRG, CREAM, "#8a7aa0") + gent(1340, 790, 1.4, "#6b4a32")
    b += kid(760, 870, 1.5, "#3a5a9a", hr=HAIRB) + kid(860, 880, 1.4, "#3a5a9a", hr="#5a3a22") + f'<rect width="1600" height="900" fill="{GOLD}" opacity=".07"/>'
    return svg(b)


def a18x1():
    d, b = sky("#8aa6c8", "#f2d8a0")
    b += glow(1300, 230, 220, "#fff2c0", .25) + f'<path d="M0 640 Q400 560 900 620 T1600 590 V900 H0Z" fill="#8a9a58"/><path d="M0 720 Q500 660 1000 700 T1600 690 V900 H0Z" fill="#6a8a48"/>'
    b += "".join(f'<path d="M{x} 600 L{x+60} 480 L{x+120} 600Z" fill="#d8d0b8"/><rect x="{x+58}" y="440" width="4" height="46" fill="{INK}"/><path d="M{x+62} 440 l36 10 l-36 10Z" fill="#b83a2e"/>' for x in (100, 300, 1180))
    rider = f'<g transform="translate(20 -170)"><path d="M-22 0 L-18 -86 Q0 -96 20 -86 L26 0Z" fill="#2f5a3a"/><rect x="-24" y="-92" width="14" height="8" fill="{GOLD}"/><circle cx="2" cy="-110" r="16" fill="{SKIN}"/><path d="M-14 -118 Q2 -144 18 -118Z" fill="#2f5a3a"/><path d="M18 -70 L70 -150" stroke="#c8c8d0" stroke-width="6"/><path d="M20 -60 L56 -60" stroke="#2f5a3a" stroke-width="10" stroke-linecap="round"/></g>'
    b += horse(780, 830, 2.0, "#6a3a24", rider)
    b += "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#e8e0d0" opacity=".5"/>' for x, y, r in ((330, 200, 70), (390, 190, 50), (1000, 140, 60), (1060, 130, 45)))
    b += "".join(f'<path d="M{x} {y} l8 -22" stroke="{GOLD}" stroke-width="4" opacity=".6"/>' for x, y in ((300, 800), (420, 840), (1260, 790)))
    return svg(b, d)


def a19x1():
    b = room("#a89a7a", "#6a4a30", 640, "#7a6448")
    b += f'<rect x="0" y="120" width="560" height="520" fill="#8a7a5a"/>' + "".join(f'<rect x="{30+i*105}" y="170" width="10" height="40" fill="{DWOOD}"/><path d="M{35+i*105} 200 Q{5+i*105} 330 {25+i*105} 520 H{85+i*105} Q{65+i*105} 330 {35+i*105} 200Z" fill="{["#5a4030","#6a5a4a","#3a4a6a","#4a3a30","#7a6a5a"][i]}"/>' for i in range(5))
    b += door(1160, 220, 240, 420, open_="#f0dca0") + glow(1280, 430, 260, GOLD, .15) + table(760, 730, 240, 100, "#6a4430") + f'<rect x="1140" y="130" width="280" height="12" fill="{CREAM}" opacity="0"/>'
    b += kid(660, 860, 2.2, "#3a5a9a", hr="#2a2220").replace('fill="#fff"', 'fill="#fff"')
    b += kid(1000, 860, 2.1, "#3a5a9a", hr=HAIRB) + kid(900, 880, 1.95, "#3a5a9a", hr="#c89a5a")
    b += gent(1210, 860, 1.5, "#2a3a6a", "#2a2a34", HAIRD, collar="#fff") + f'<g transform="translate(380 900) scale(1.5)"><rect x="-14" y="-82" width="12" height="82" fill="#2a2a34"/><rect x="2" y="-82" width="12" height="82" fill="#2a2a34"/><path d="M-22 -76 L-18 -140 H18 L22 -76Z" fill="#8a3a3a"/><circle cx="0" cy="-158" r="14" fill="{SKIN}"/><path d="M-14 -162 Q0 -184 14 -162Z" fill="#5a3a22"/></g>'
    return svg(b)


def a20x1():
    b = room("#d0c090", "#8a5a38", 650, "#a08040")
    b += f'<rect x="440" y="120" width="720" height="530" fill="#f0dca0"/><rect x="440" y="120" width="720" height="530" fill="{GOLD}" opacity=".15"/><rect x="400" y="100" width="40" height="550" fill="{CREAM}"/><rect x="1160" y="100" width="40" height="550" fill="{CREAM}"/><rect x="400" y="80" width="800" height="40" fill="{CREAM}"/>'
    b += chandelier(800, 120, 100, 7) + armchair(800, 700, 200, 260, "#7a3a3a") + seated(800, 660, 1.0, "#2a2a3c", HAIRG, CREAM, "#8a7aa0")
    b += f'<g transform="translate(260 900) scale(2.3)"><rect x="-17" y="-92" width="14" height="92" fill="#e8e0d0"/><rect x="3" y="-92" width="14" height="92" fill="#e8e0d0"/><path d="M-30 -80 L-24 -170 Q0 -180 24 -170 L30 -80Z" fill="#3a5a8a"/><path d="M-26 -166 L-46 -110 M26 -166 L46 -110" stroke="#3a5a8a" stroke-width="13" stroke-linecap="round"/><path d="M-60 -116 Q-20 -90 60 -116 L56 -92 Q0 -70 -60 -92Z" fill="#8a3a5a"/><circle cx="0" cy="-194" r="16" fill="{SKIN}"/><path d="M-18 -194 Q0 -222 18 -194Z" fill="#6a6a6a"/></g>'
    b += f'<rect x="60" y="720" width="260" height="140" rx="10" fill="#6a4a2a"/><rect x="60" y="780" width="260" height="8" fill="{GOLD}"/>'
    b += lady(1130, 900, 1.9, "#4a6a8a", "#8a6240", "bun", collar=CREAM) + f'<path d="M1070 640 Q1130 540 1190 640Z" fill="#6a4a3a" opacity="0"/>' + gent(1390, 900, 1.8, "#3a2a2a", "#222", HAIRD, collar=CREAM) + kid(630, 890, 1.9, "#3a5a9a", hr=HAIRB, back=True)
    b += f'<path d="M1130 760 q50 -30 90 0" stroke="{SKIN}" stroke-width="0"/>'
    return svg(b)


def a21x1():
    b = ballroom("#e8dcb8").replace('<rect x="660"', '<rect x="0" y="0" width="0" height="0"><rect x="660"', 1) if False else room("#e8dcb8", "#b87c48", 620, "#c8b078")
    b += window(980, 120, 220, 340, "#202a48", "#8a2a3a", True) + window(1300, 120, 220, 340, "#202a48", "#8a2a3a", True) + chandelier(500, 150, 130, 8) + plant(1140, 640, .8)
    # dancers, small and far
    cols = ["#7a4a6a", "#3a5a7a", "#a0405a", "#4a7a5a"]
    for i in range(4): b += gent(120 + i * 110, 650, .62, "#2a2a3a", "#222", HAIRD, collar=CREAM) + lady(180 + i * 110, 655, .6, cols[i], HAIRB)
    # two chairs in the foreground
    for x in (560, 860): b += f'<rect x="{x-60}" y="700" width="120" height="26" rx="8" fill="#7a3a3a"/><rect x="{x-56}" y="500" width="112" height="190" rx="12" fill="#7a3a3a"/><rect x="{x-50}" y="726" width="10" height="90" fill="{DWOOD}"/><rect x="{x+40}" y="726" width="10" height="90" fill="{DWOOD}"/>'
    b += f'<g transform="translate(560 726) scale(2.3)"><path d="M-30 0 Q-34 -22 -14 -40 L14 -40 Q34 -22 30 0Z" fill="#2a2a34"/><path d="M-19 -42 L-15 -112 Q0 -120 15 -112 L19 -42Z" fill="#3a5a9a"/><circle cx="0" cy="-130" r="13" fill="{SKIN}"/><g transform="translate(0 -133)">{hair("hair", HAIRB, 13)}</g></g>'
    b += f'<g transform="translate(860 726) scale(2.3)"><path d="M-40 0 Q-30 -30 -12 -40 L12 -40 Q30 -30 40 0Z" fill="#f4eede"/><path d="M-13 -40 L-12 -86 Q0 -92 12 -86 L13 -40Z" fill="#f4eede"/><circle cx="0" cy="-102" r="13" fill="{SKIN}"/><g transform="translate(0 -105)">{hair("hair", "#b88a5a", 13)}</g><path d="M-14 -96 Q-24 -80 -18 -70 M14 -96 Q24 -80 18 -70" stroke="#b88a5a" stroke-width="5" fill="none"/></g>'
    b += f'<rect x="680" y="610" width="60" height="6" fill="{GOLD}" opacity="0"/>'
    return svg(b)


def a22x1():
    r = R(2202)
    b = room("#e6d8b4", "#b07844", 560, "#c0a870", lines=12)
    b += window(100, 100, 220, 320, "#202a48", "#8a2a3a", True) + window(1300, 100, 220, 320, "#202a48", "#8a2a3a", True) + chandelier(800, 110, 160, 9)
    b += "".join(gent(x, 600, .8, ["#2a2a3a", "#3a2a2a", "#2a3a3a"][i % 3], "#222", [HAIRD, HAIRB][i % 2], collar=CREAM) if i % 2 else lady(x, 605, .78, ["#7a4a6a", "#3a5a7a", "#a0405a", "#4a7a5a"][i % 4], [HAIRB, HAIRD][i % 2]) for i, x in enumerate(range(150, 1500, 120)))
    # the boy in mid "pas de Basques": legs apart, arms out; partner awkward
    b += f'<g transform="translate(700 860) scale(2.3)"><rect x="-34" y="-52" width="11" height="52" fill="#2c2a34" transform="rotate(14 -28 -52)"/><rect x="22" y="-52" width="11" height="52" fill="#2c2a34" transform="rotate(-14 28 -52)"/><path d="M-19 -50 L-15 -112 Q0 -120 15 -112 L19 -50Z" fill="#3a5a9a"/><path d="M-15 -108 L-52 -86 M15 -108 L52 -90" stroke="#3a5a9a" stroke-width="9" stroke-linecap="round"/><circle cx="0" cy="-130" r="13" fill="{SKIN}"/><g transform="translate(0 -133)">{hair("hair", HAIRB, 13)}</g></g>'
    b += lady(930, 880, 1.7, "#a0405a", "#8a6240", "bun", arms="up")
    b += gent(1330, 900, 2.0, "#6b4a32", "#3a3340", HAIRB, collar=CREAM).replace('transform="translate(1330 900)', 'transform="translate(1330 900)') + f'<path d="M1280 700 L1010 770" stroke="#6b4a32" stroke-width="0"/>'
    b += f'<rect width="1600" height="900" fill="#3a1a40" opacity=".06"/>'
    return svg(b)


FILES = {"17x1_princess_on_education": a17x1, "18x1_young_officer_career": a18x1, "19x1_the_boys_in_the_hall": a19x1,
         "20x1_grandmother_receives_guests": a20x1, "21x1_silent_beside_sonechka": a21x1, "22x1_the_shame_dance": a22x1}
if __name__ == "__main__":
    for name, fn in FILES.items():
        open(f"{OUT}/{name}.svg", "w", encoding="utf-8").write(fn()); print("wrote", name)
