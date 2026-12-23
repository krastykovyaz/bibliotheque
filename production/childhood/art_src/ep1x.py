#!/usr/bin/env python3
"""Tolstoy "Childhood", episode 1: ten extra scenes inside the long scenes of ep1.py. Run from the book folder: python3 art_src/ep1x.py"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ep1 import *


def x01_snuff():   # Karl sits on the bed, takes snuff and tickles the pretended sleeper's heels
    d, b = sky("#f6e4b0", "#ecd09a"); b = walls("#f2e0b2", "#a07a50", 560)
    b += window(1150, 100, 320, 340, "#cfe4f4") + beam(1160, 110, 300, 540, .5, .28)
    b += f'<rect x="200" y="470" width="1000" height="60" fill="#6a4a34"/><rect x="210" y="400" width="980" height="90" fill="#f4eee0"/><path d="M210 410 Q600 340 1190 420 L1190 500 L210 500Z" fill="#c4d4a8"/><rect x="220" y="530" width="20" height="230" fill="#6a4a34"/><rect x="1150" y="530" width="20" height="230" fill="#6a4a34"/>'
    b += '<ellipse cx="300" cy="380" rx="90" ry="44" fill="#fff"/><ellipse cx="380" cy="356" rx="70" ry="36" fill="#f6f2ea"/><path d="M270 400 Q320 330 380 390" fill="#8a6a40"/>'
    b += '<path d="M1000 440 L1190 430 L1190 480 L1000 490Z" fill="#c4d4a8"/><rect x="1150" y="410" width="60" height="26" rx="12" fill="#e8c4a0"/><rect x="1150" y="446" width="60" height="26" rx="12" fill="#e8c4a0"/>'
    b += karl(820, 620, 1.8, flip=-1, legs=False, arm="out") + f'<ellipse cx="1010" cy="470" rx="26" ry="14" fill="#2a2a30"/><rect x="990" y="460" width="40" height="8" fill="{GOLD}"/>'
    return svg(b, d)


def x01_pity():   # the boy watches from the doorway as Karl sits alone with his book in the afternoon quiet
    d, b = sky("#e6d4a0", "#d6bd88"); b = walls("#dac592", "#7a5438", 640)
    b += window(760, 130, 280, 330, "#d6e4ee", False) + beam(770, 140, 260, 500, .4, .18) + armchair(1180, 680, 1.8, "#7a3a34") + karl(1180, 640, 1.8, legs=False, coat="#8a8ab0")
    b += f'<rect x="1080" y="440" width="190" height="30" fill="#6a3a32" transform="rotate(-6 1170 450)"/><rect x="1330" y="560" width="14" height="110" fill="#6a4a34"/><circle cx="1337" cy="552" r="40" fill="#d9a0a0" opacity=".9"/>'
    b += glow(1180, 500, 520, .2)
    b += f'<rect x="0" y="0" width="330" height="900" fill="#3a2a20"/><rect x="330" y="0" width="30" height="900" fill="#6a4a34"/>' + boy(180, 900, 3.2, back=True, rot=3)
    return svg(b, d)


def x02_cap():   # Karl lifts his red cap on one foot and asks Maman's pardon
    d, b = sky("#f4e4bc", "#ead2a0"); b = walls("#f0ddb8", "#946a48", 600)
    b += window(1160, 100, 320, 360, "#c8e0f0") + beam(1170, 110, 300, 500, .6, .3)
    b += f'<rect x="120" y="360" width="700" height="150" rx="40" fill="#6a8a9a"/><rect x="120" y="460" width="700" height="100" fill="#5a7a8a"/><rect x="100" y="400" width="60" height="170" rx="26" fill="#5a7a8a"/><rect x="780" y="400" width="60" height="170" rx="26" fill="#5a7a8a"/>'
    b += mama(470, 600, 1.7, legs=False)
    b += f'<rect x="760" y="620" width="300" height="24" fill="#6a4a34"/><rect x="800" y="644" width="18" height="160" fill="{DWOOD}"/><rect x="1000" y="644" width="18" height="160" fill="{DWOOD}"/><ellipse cx="910" cy="568" rx="46" ry="54" fill="#c49a3a"/><path d="M906 510 q-12 -40 6 -70" stroke="#e6e0d0" stroke-width="9" fill="none" opacity=".5"/>'
    b += karl(1180, 780, 2.0, flip=-1, rot=-8, arm="up") + f'<path d="M1264 442 q20 -14 40 -6 l-6 26 q-26 0 -34 -20Z" fill="{CAP}"/>'
    return svg(b, d)


def x03_envelope():   # the boy reads the envelope "To Karl Ivanovich Mauer", money piled on Papa's desk, Papa's hand on his shoulder
    d, b = sky("#d8c8a0", "#c8b488"); b = walls("#d4bf92", "#5a3a2c", 560, "#6a4a34")
    b += f'<rect x="0" y="470" width="1600" height="60" fill="#4a3226"/><rect x="0" y="530" width="1600" height="370" fill="#3a2820"/>'
    b += "".join(f'<rect x="{x}" y="{462-i*14}" width="150" height="13" fill="#d8caa0" stroke="#8a7a40" stroke-width="2"/>' for x, n in ((180, 4), (380, 6), (1250, 3)) for i in range(n))
    b += f'<g transform="rotate(-4 800 400)"><rect x="560" y="330" width="460" height="140" fill="{PAPER}" stroke="#b9a98a" stroke-width="4"/><rect x="620" y="370" width="300" height="10" fill="#4a3a2a"/><rect x="620" y="395" width="240" height="10" fill="#4a3a2a"/><rect x="620" y="420" width="260" height="10" fill="#4a3a2a"/><circle cx="960" cy="360" r="18" fill="{RED}"/></g>'
    b += boy(1180, 900, 3.0) + f'<path d="M1020 430 q70 -16 120 40 l-20 40 q-60 -30 -110 -30Z" fill="#e8c4a0"/><rect x="1040" y="420" width="200" height="40" rx="18" fill="{BROWN}" transform="rotate(12 1100 440)"/>'
    b += window(1240, 70, 260, 260, "#b8d0c0", False, "#6a7a5a")
    return svg(b, d)


def x03_abacus():   # Yakov at the abacus, the figure 3000, looking Papa in the eye
    d, b = sky("#d8c8a0", "#c8b488"); b = walls("#d6c294", "#5a3a2c", 620, "#6a4a34")
    b += f'<rect x="1100" y="90" width="70" height="300" rx="30" fill="#e8dcb8" stroke="{DWOOD}" stroke-width="7"/><rect x="1128" y="130" width="14" height="190" fill="#c4432e"/><circle cx="1135" cy="360" r="20" fill="#c4432e"/>'
    b += servant(900, 760, 2.8, coat="#7a6a56", hair="#8a7a6a")
    b += f'<rect x="560" y="560" width="470" height="30" fill="#4a3226"/><rect x="580" y="590" width="24" height="200" fill="#2a1c16"/><rect x="990" y="590" width="24" height="200" fill="#2a1c16"/>'
    b += f'<rect x="590" y="440" width="400" height="120" fill="#a07a4a" stroke="#4a3226" stroke-width="8"/>' + "".join(f'<line x1="595" y1="{y}" x2="985" y2="{y}" stroke="#3a2820" stroke-width="3"/>' for y in (470, 500, 530)) + "".join(f'<circle cx="{x}" cy="{y}" r="12" fill="#e8dcb8" stroke="#3a2820" stroke-width="2"/>' for x, y in ((650, 470), (690, 470), (730, 470), (610, 500), (850, 500), (890, 500), (930, 500), (780, 530), (820, 530)))
    b += papa(280, 780, 2.0, arm="out")
    b += shelf(1300, 160, 260, 3, 21)
    return svg(b, d)


def x04_corner():   # the boy kneels in the classroom corner, thinking how to reconcile Papa and Karl Ivanych
    d, b = sky("#cfc4b0", "#bfb09a"); b = walls("#cdbf9c", "#6a4a34", 640, "#7a5a40")
    b += f'<path d="M1100 0 L1600 0 L1600 900 L1100 900Z" fill="#b8a984"/><path d="M1100 0 L1100 640 L1600 740 L1600 0Z" fill="#c8b98e"/><rect x="1096" y="0" width="10" height="900" fill="#8a7a58"/>'
    b += f'<rect x="1120" y="470" width="160" height="14" fill="#6a4a34"/>' + window(180, 130, 280, 320, "#b4bcc4", False, "#7a8a7a")
    b += boy(1360, 800, 2.0, back=True, legs=False, rot=0) + f'<rect x="1280" y="640" width="150" height="60" rx="20" fill="#d8cdb4"/>'
    b += f'<rect x="540" y="560" width="400" height="26" fill="#2a2420"/><rect x="560" y="586" width="20" height="200" fill="{DWOOD}"/><rect x="900" y="586" width="20" height="200" fill="{DWOOD}"/>' + book(620, 560, 110, 24, "#5a5a4a") + volodya(820, 580, 1.8, legs=False)
    return svg(b, d)


def x05_pie():   # Papa holds the pie out of Maman's reach, striking the table with his fork
    d, b = sky("#ecdcb0", "#dcc696"); b = walls("#ecdcb0", "#8a6444", 480)
    b += window(100, 80, 260, 300, "#cfe4f4") + window(1240, 80, 260, 300, "#cfe4f4")
    b += f'<rect x="0" y="540" width="1600" height="40" fill="#fffaf0"/><path d="M0 580 h1600 v320 h-1600z" fill="#f4eee0"/>' + "".join(f'<ellipse cx="{x}" cy="548" rx="70" ry="14" fill="#fff" stroke="#bcb090" stroke-width="4"/>' for x in (300, 700, 1100, 1450))
    b += papa(520, 560, 2.4, legs=False, arm="up") + f'<ellipse cx="625" cy="296" rx="44" ry="20" fill="#d8a85a"/><path d="M600 300 q25 14 50 0" stroke="#a07a30" stroke-width="5" fill="none"/>'
    b += mama(1020, 560, 2.2, legs=False, arm="out") + f'<rect x="1090" y="530" width="26" height="14" fill="#c49a3a"/>' + '<path d="M640 520 l60 -30 l8 12 l-60 34Z" fill="#c8c8d0"/>'
    b += f'<ellipse cx="830" cy="530" rx="60" ry="16" fill="#c49a3a"/><rect x="810" y="470" width="14" height="60" fill="#8ab4d4"/>'
    return svg(b, d)


def x06_leaving():   # ladies drive off under parasols, Foka stands firm on the drive, the boy on his pony among the dogs
    r = R(61); d, b = sky("#8ec4ea", "#d8ecf4"); b += clouds(r, 6, 280) + ground(560, "#8aa85a", "#6a8a40")
    b += f'<rect x="0" y="260" width="460" height="400" fill="#e8d4a0"/><rect x="0" y="230" width="480" height="36" fill="#8a4a34"/>' + win(60, 320, 90, 140, True) + f'<rect x="250" y="500" width="150" height="160" fill="#6a4a30"/><rect x="200" y="640" width="260" height="60" fill="#c4b898"/>'
    b += f'<path d="M0 700 Q500 640 1100 700 T1600 690" stroke="#c8b88a" stroke-width="90" fill="none"/>'
    b += servant(520, 720, 2.0, coat="#8a8a9a", hair="#c0c0c0")
    b += f'<rect x="900" y="560" width="520" height="40" fill="#8a5a34"/><rect x="920" y="520" width="480" height="40" fill="#a87a4a"/>' + "".join(f'<circle cx="{x}" cy="640" r="42" fill="none" stroke="#3a2a20" stroke-width="12"/>' for x in (980, 1340))
    b += mama(1020, 540, 1.5, legs=False) + girl(1140, 540, 1.1, "#d9a0a0", legs=False) + fig(1260, 540, 1.4, coat="#6a96c4", hair="#d0c8b8", legs=False, hat="scarf") + '<path d="M940 340 q80 -70 160 0Z" fill="#d97a8a"/><path d="M1200 350 q80 -70 160 0Z" fill="#d9c8a0"/>'
    b += "".join(dog(x, y, 1.3, c, 1, p) for x, y, c, p in ((760, 800, "#e8e0d0", "lie"), (900, 860, "#a0643a", "stand"), (640, 880, "#4a3a30", "stand")))
    b += horse(1180, 880, 1.2, "#8a5a3a", -1, rider=("#7a9a5a", None))
    return svg(b, d)


def x07_harvest():   # reapers and sheaves in the huge golden field, the blue forest on the far edge
    r = R(71); d, b = sky("#8ec4ea", "#f4ecc8"); b += clouds(r, 4, 200) + ground(400, "#e6c050", "#c8a030")
    b += f'<path d="M0 400 Q400 340 800 380 T1600 370 L1600 420 L0 420Z" fill="#4a6a9a"/><path d="M0 410 Q500 360 1000 400 T1600 395 L1600 430 L0 430Z" fill="#5a7aaa" opacity=".8"/>'
    for i, (x, y) in enumerate(((100, 560), (360, 520), (620, 580), (900, 540), (1180, 600), (1440, 530), (240, 700), (760, 720), (1060, 760), (1380, 740))):
        b += f'<g transform="translate({x} {y})"><path d="M-40 0 L0 -90 L40 0Z" fill="#c49a30"/><path d="M-30 -10 L0 -80 L30 -10Z" fill="#e0b848"/><rect x="-44" y="-14" width="88" height="8" fill="#8a6a28"/></g>'
    for x, y, sc in ((520, 830, 1.5), (1240, 860, 1.4), (820, 640, 1.0)):
        b += f'<g transform="translate({x} {y}) scale({sc})"><path d="M-30 -14 L-24 -64 L26 -64 L34 -14Z" fill="#c4432e"/><circle cx="48" cy="-50" r="14" fill="#e8c4a0"/><path d="M36 -60 q16 -14 28 4 l-8 14z" fill="#f0e8d0"/><path d="M-30 -30 L-70 -6" stroke="#e0b848" stroke-width="10"/></g>'
    b += horse(300, 640, .8, "#6a3a22", 1, rider=(BROWN, "top")) + horse(160, 690, .7, "#7a4a2c", 1, rider=("#4a6a8a", None)) + dog(480, 640, .7, "#e8e0d0", 1, "run") + dog(420, 660, .7, "#a0643a", 1, "run")
    return svg(b, d)


def x08_tears():   # Volodya sits with folded arms in the imaginary boat, Lyubochka cries
    d, b = sky("#cde4d0", "#e8f0d4"); b += ground(330, "#78a850", "#5c8a3c")
    b += "".join(birch(x, 520, 400, l, "#7aa850") for x, l in ((100, 8), (1480, -8)))
    b += f'<path d="M250 760 Q800 700 1350 760 L1250 860 Q800 900 350 860Z" fill="#8a5a34"/><path d="M270 760 Q800 710 1330 760" stroke="#6a4224" stroke-width="12" fill="none"/>'
    b += volodya(760, 790, 2.2, legs=False)
    b += boy(470, 800, 2.2, legs=False, arm="up") + '<rect x="400" y="560" width="10" height="260" fill="#8a6a40" transform="rotate(-24 405 700)"/>'
    b += girl(1060, 800, 2.0, "#d9a0a0", legs=False) + f'<path d="M1030 590 q-6 40 2 62 M1090 590 q6 40 -2 62" stroke="#8ab4d4" stroke-width="6" fill="none"/><circle cx="1036" cy="660" r="6" fill="#8ab4d4"/>' + girl(1250, 800, 1.7, "#a0b8d8", legs=False)
    return svg(b, d)


FILES = {"01x1_snuff_tickle": x01_snuff, "01x2_karl_alone": x01_pity, "02x1_cap_permission": x02_cap, "03x1_envelope": x03_envelope,
         "03x2_abacus_yakov": x03_abacus, "04x1_corner_thinking": x04_corner, "05x1_the_pie": x05_pie, "06x1_leaving": x06_leaving,
         "07x1_harvest": x07_harvest, "08x1_tears": x08_tears}
if __name__ == "__main__":
    for n, fn in FILES.items():
        open(f"{OUT}/{n}.svg", "w", encoding="utf-8").write(fn()); print("wrote", n)
