#!/usr/bin/env python3
"""Tolstoy "Boyhood", chapters XIV-XXVII and the two covers. Run from the book folder: python3 art_src/scenes_b.py"""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *

meta = {}


def save(ch, name, body, alt, alt_ru, defs=""):
    open(f"art/{name}.svg", "w", encoding="utf-8").write(svg(body, defs))
    meta[ch] = {"art": name, "alt": alt, "alt_ru": alt_ru}


# ---------- figures (same proportions as common.fig, with posable arms) ----------
def T(x, y, s, body, flip=1, rot=0):
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s*1.3*flip} {s*1.3})">{body}</g>'


def limb(pts, col, w=11, hand=True):
    d = "M" + " L".join(f"{a} {b}" for a, b in pts)
    s = f'<path d="{d}" stroke="{col}" stroke-width="{w}" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
    s += f'<path d="{d}" stroke="#000" stroke-opacity=".12" stroke-width="{w}" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
    return s + (f'<circle cx="{pts[-1][0]}" cy="{pts[-1][1]}" r="6.5" fill="{SKIN}"/>' if hand else "")


def head(cx, cy, hair, hat=None, back=False, tilt=0):
    s = f'<g transform="translate({cx} {cy}) rotate({tilt})"><circle r="15" fill="{SKIN}"/>'
    s += (f'<circle cy="-1" r="15.5" fill="{hair}"/>' if back else
          f'<path d="M-16 -2 Q-14 -20 0 -20 Q16 -20 16 -2 Q8 -10 0 -8 Q-8 -10 -16 -2Z" fill="{hair}"/>')
    if hat == "cap": s += f'<path d="M-15 -10 Q0 -34 15 -10 L16 -6 L-16 -6Z" fill="{CAP}"/>'
    if hat == "lace": s += '<path d="M-19 0 Q-22 -27 0 -26 Q22 -27 19 0 L13 2 Q12 -13 0 -13 Q-12 -13 -13 2Z" fill="#f6f0e2"/>' + "".join(f'<circle cx="{a}" cy="{b}" r="3.5" fill="#f6f0e2"/>' for a, b in ((-18, 2), (18, 2), (-13, -20), (13, -20), (0, -26)))
    return s + '</g>'


ARMS = ([(-18, -112), (-27, -90), (-26, -66)], [(18, -112), (27, -90), (26, -66)])


def man(x, y, s, coat, hair, pants="#3a3a46", dress=False, hat=None, arms=ARMS, flip=1, back=False, tilt=0, extra="", over="", legs=True):
    b = ""
    if dress:
        b += f'<path d="M-20 -74 L-40 0 L40 0 L20 -74 Z" fill="{coat}"/><path d="M-37 -10 L37 -10" stroke="#00000022" stroke-width="3"/>'
    elif legs:
        b += f'<rect x="-16" y="-58" width="13" height="58" fill="{pants}"/><rect x="3" y="-58" width="13" height="58" fill="{pants}"/><rect x="-18" y="-6" width="16" height="6" fill="#1a1410"/><rect x="2" y="-6" width="16" height="6" fill="#1a1410"/>'
    b += f'<path d="M-22 -66 L-20 -117 Q0 -128 20 -117 L22 -66 Z" fill="{coat}"/>'
    if not dress: b += f'<path d="M-22 -68 L-26 -46 L26 -46 L22 -68 Z" fill="{coat}"/>'
    b += extra + head(0, -138, hair, hat, back, tilt) + "".join(limb(a, coat) for a in arms) + over
    return T(x, y, s, b, flip)


NIK, VOL, PAPA, MIMI, LYU, KAT, MASHA, VAS, GRAN = "#7a9a5a", "#4a6a8a", "#7a4a2c", "#748a7c", "#d9a0a0", "#a8cbe4", "#8f4438", "#77777f", "#4a3358"
NH, VH, PH, FAIR = "#8a6a40", "#4a3524", "#3a2a20", "#d8b46a"
def nik(x, y, s=1.7, **k): return man(x, y, s, NIK, NH, **{"pants": "#d8cdb4", **k})
def vol(x, y, s=1.95, **k): return man(x, y, s, VOL, VH, **k)


def braid(c="#2a1a14"): return "".join(f'<ellipse cx="{13+i*1.2}" cy="{-124+i*9}" rx="{6-i*.5}" ry="6" fill="{c}"/>' for i in range(6))


def low(e): return f'<g transform="translate(0 66)">{e}</g>'


def lyu(x, y, s=1.45, **k): return man(x, y, s, LYU, "#2a1a14", dress=True, **k)
def kat(x, y, s=1.65, **k): return man(x, y, s, KAT, FAIR, dress=True, **{"extra": braid(FAIR), **k})
def jerome(x, y, s=2.0, arms=ARMS, **k):
    ex = ('<path d="M-22 -60 L-28 -22 L-14 -50Z M22 -60 L28 -22 L14 -50Z" fill="#23232b"/>'
          '<path d="M-9 -119 L9 -119 L12 -70 L0 -62 L-12 -70Z" fill="#6e2f55"/><path d="M-7 -120 L0 -104 L7 -120Z" fill="#f4efe4"/>'
          + "".join(f'<circle cx="0" cy="{c}" r="2" fill="{GOLD}"/>' for c in (-96, -85, -74)))
    return man(x, y, s, "#23232b", FAIR, pants="#4a4650", arms=arms, extra=ex, **k)


def seat(x, y, s, coat, hair, pants="#3a3a46", dress=False, hat=None, flip=1, arms=(), extra="", tilt=0, back_arm=None):
    """profile-ish seated figure facing right; (x,y) = hips on the seat; floor is 52 units below."""
    b = limb(back_arm, coat) if back_arm else ""
    if dress:
        b += f'<path d="M-18 -10 L34 -10 Q52 -6 52 10 L62 52 L-6 52 L-20 4Z" fill="{coat}"/>'
    else:
        b += f'<path d="M-4 -6 L46 -2 L46 50" stroke="{pants}" stroke-width="15" fill="none" stroke-linejoin="round"/><rect x="38" y="46" width="24" height="7" fill="#1a1410"/>'
    b += f'<path d="M-19 4 L-17 -52 Q0 -63 17 -52 L19 4 Z" fill="{coat}"/>' + extra + head(2, -72, hair, hat, tilt=tilt)
    b += "".join(limb(a, coat) for a in arms)
    return T(x, y, s, b, flip)


# ---------- furniture ----------
def room(c, floor="#8a6444", fy=640, trim="#a07a50"):
    return walls(c, floor, fy, trim)


def night(o=.28, col="#141a38"): return f'<rect width="1600" height="900" fill="{col}" opacity="{o}"/>'


def shadow(x, y, rx=80): return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{rx*.13}" fill="#000" opacity=".18"/>'


def door(x, y, w=230, h=470, col="#7a5438"):
    return (f'<rect x="{x-14}" y="{y-h-14}" width="{w+28}" height="{h+14}" fill="#f1e7cf"/><rect x="{x}" y="{y-h}" width="{w}" height="{h}" fill="{col}"/>'
            f'<rect x="{x+28}" y="{y-h+32}" width="{w-56}" height="{h*.38}" fill="none" stroke="#5a3a26" stroke-width="7"/><rect x="{x+28}" y="{y-h*.48}" width="{w-56}" height="{h*.38}" fill="none" stroke="#5a3a26" stroke-width="7"/><circle cx="{x+w-24}" cy="{y-h*.5}" r="10" fill="{GOLD}"/>')


def sofa(x, y, w=620, col="#3f6a5a"):
    return (f'<rect x="{x}" y="{y-280}" width="{w}" height="190" rx="50" fill="{col}"/><rect x="{x-20}" y="{y-130}" width="{w+40}" height="86" rx="24" fill="{col}"/>'
            f'<rect x="{x-20}" y="{y-118}" width="{w+40}" height="14" fill="#fff" opacity=".12"/><rect x="{x-46}" y="{y-200}" width="80" height="160" rx="36" fill="{col}"/><rect x="{x+w-34}" y="{y-200}" width="80" height="160" rx="36" fill="{col}"/>'
            f'<rect x="{x}" y="{y-46}" width="20" height="46" fill="#3a2420"/><rect x="{x+w-20}" y="{y-46}" width="20" height="46" fill="#3a2420"/>')


def stool(x, y, s=1.7):
    """seat top 52 figure units above the floor y"""
    h = 52 * s * 1.3
    return f'<rect x="{x-46}" y="{y-h+6}" width="92" height="18" rx="6" fill="#8a4a3a"/><rect x="{x-40}" y="{y-h+22}" width="10" height="{h-22}" fill="#4a2c1e"/><rect x="{x+30}" y="{y-h+22}" width="10" height="{h-22}" fill="#4a2c1e"/>'


def chairL(x, y, s=1.8, flip=1):
    h = 52 * s * 1.3
    return (f'<g transform="translate({x} {y}) scale({flip} 1)"><rect x="-52" y="{-h-150}" width="16" height="{h+150}" fill="#5a3826"/><rect x="-52" y="{-h-150}" width="50" height="22" rx="8" fill="#5a3826"/>'
            f'<rect x="-52" y="{-h+6}" width="130" height="18" rx="6" fill="#8a4a3a"/><rect x="62" y="{-h+20}" width="12" height="{h-20}" fill="#5a3826"/></g>')


def piano(x, y):
    """upright piano, keyboard towards the left"""
    return (f'<rect x="{x}" y="{y-340}" width="250" height="340" rx="10" fill="#3a2018"/><rect x="{x-14}" y="{y-356}" width="278" height="26" rx="6" fill="#4a2a1e"/>'
            f'<rect x="{x-80}" y="{y-178}" width="90" height="22" fill="#4a2a1e"/><rect x="{x-78}" y="{y-188}" width="76" height="10" fill="#f4efe4"/><rect x="{x-70}" y="{y-156}" width="14" height="156" fill="#3a2018"/>'
            f'<rect x="{x+30}" y="{y-300}" width="190" height="100" fill="none" stroke="#6a3a26" stroke-width="7"/><rect x="{x-24}" y="{y-290}" width="34" height="86" fill="#f4efe4" transform="rotate(8 {x} {y-250})"/>')


def candles(x, y, r=260, a=.2): return glow(x, y - 110, r, a) + candle(x, y, 80) + f'<rect x="{x-24}" y="{y-6}" width="48" height="10" fill="{GOLD}"/>'


def ttable(x, y, w, col=WOOD):
    """small table, top at y, legs to y+160"""
    return f'<rect x="{x}" y="{y}" width="{w}" height="22" fill="{col}"/><rect x="{x+20}" y="{y+22}" width="16" height="150" fill="{DWOOD}"/><rect x="{x+w-36}" y="{y+22}" width="16" height="150" fill="{DWOOD}"/>'


def picture(x, y, w=170, h=200):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#c9a04a"/><rect x="{x+14}" y="{y+14}" width="{w-28}" height="{h-28}" fill="#5a6a5a"/><ellipse cx="{x+w/2}" cy="{y+h*.45}" rx="{w*.14}" ry="{h*.18}" fill="#d8b896"/><path d="M{x+w*.25} {y+h-14} q{w*.25} -{h*.45} {w*.5} 0Z" fill="#2a2a30"/>'


# ===== XIV: the outbreak =====
b = room("#d9b98a") + window(120, 130, 270, 340, "#2f3a62", sun=False) + picture(640, 150) + picture(850, 180, 130, 150) + door(1330, 660, 210, 500)
b += glow(760, 130, 420, .2) + "".join(candle(x, 112, 55) for x in (700, 760, 820)) + '<rect x="680" y="112" width="160" height="14" fill="#c9a04a"/><rect x="756" y="0" width="8" height="112" fill="#8a6a34"/>'
b += shadow(260, 800) + lyu(230, 800, arms=([(-18, -112), (-24, -92), (-4, -88)], [(18, -112), (26, -94), (6, -90)]))
b += shadow(420, 795) + kat(420, 795, arms=([(-18, -112), (-28, -100), (-10, -120)], ARMS[1]))
b += shadow(610, 790) + vol(610, 790, 1.9, arms=(ARMS[0], [(18, -112), (38, -102), (52, -112)]))
b += shadow(900, 820) + nik(900, 820, 1.75, arms=([(-18, -112), (-32, -90), (-36, -66)], [(18, -112), (32, -90), (36, -66)]), tilt=-6,
                             over='<path d="M-8 -134 h16" stroke="#7a3a30" stroke-width="2.5" fill="none"/>')
b += shadow(1170, 815, 100) + jerome(1170, 815, 2.05, arms=([(-18, -112), (-38, -108), (-52, -128)], [(18, -112), (34, -92), (30, -68)]))
save("XIV", "14a_defiance", b, "In the drawing room Nikolenka stands with clenched fists before the tutor St.-Jérôme, while Volodya and the girls look on in dismay.",
     "В гостиной Николенька стоит со сжатыми кулаками перед гувернёром St.-Jérôme, а Володя и девочки в испуге смотрят на них.")

# ===== XV: in the lumber room =====
b = '<rect width="1600" height="900" fill="#2b2430"/><rect y="700" width="1600" height="200" fill="#3a2c26"/>' + "".join(f'<rect x="{x}" width="5" height="700" fill="#000" opacity=".16"/>' for x in range(90, 1600, 150))
b += '<rect x="150" y="90" width="210" height="190" fill="#1a1620"/><rect x="164" y="104" width="182" height="162" fill="#4a5a86"/><circle cx="300" cy="148" r="24" fill="#eef0dc"/><path d="M255 104 V266 M164 185 H346" stroke="#1a1620" stroke-width="10"/>'
b += '<polygon points="164,104 346,104 960,860 560,860" fill="#9fb4e8" opacity=".13"/>'
# hussar day-dream
h = '<g opacity=".34">' + horse(1180, 420, 1.15, "#c8d4f0", -1, "#e8eefc", run=True)
h += man(1186, 290, 1.0, "#e8eefc", "#c8d4f0", legs=False, arms=([(-18, -112), (-34, -96), (-42, -96)], [(18, -112), (36, -140), (44, -158)]), over='<path d="M44 -158 Q34 -196 4 -208" stroke="#fff" stroke-width="4" fill="none"/><rect x="-13" y="-176" width="26" height="26" fill="#e8eefc"/>') + '</g>'
b += '<g transform="translate(-230 0)">' + h + '</g>' + "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#c8d4f0" opacity=".22"/>' for x, y, r in ((792, 398, 8), (814, 374, 12), (844, 346, 17)))
# clutter
b += '<rect x="90" y="520" width="190" height="200" fill="#4a362a"/><rect x="120" y="440" width="120" height="80" fill="#57402f"/><ellipse cx="370" cy="700" rx="70" ry="24" fill="#2a201c"/><path d="M300 700 q10 -150 70 -150 q60 0 70 150Z" fill="#4a362a"/>'
b += '<rect x="560" y="660" width="420" height="150" rx="14" fill="#6a4630"/><rect x="560" y="660" width="420" height="34" rx="14" fill="#85593b"/>' + "".join(f'<rect x="{x}" y="660" width="18" height="150" fill="#3a2a22"/>' for x in (610, 912))
b += seat(735, 652, 2.3, NIK, NH, pants="#d8cdb4", arms=([(8, -48), (30, -22), (46, -12)],), tilt=16, back_arm=[(-8, -46), (8, -20), (38, -10)])
# closed door with light under it, a bundle of twigs left on a ledge
b += door(1270, 800, 240, 560, "#4a3428") + '<rect x="1270" y="800" width="240" height="9" fill="#ffd27a"/><polygon points="1270,808 1510,808 1570,880 1150,880" fill="#ffd27a" opacity=".2"/><circle cx="1492" cy="520" r="5" fill="#ffd27a"/>'
b += '<rect x="440" y="340" width="220" height="16" fill="#4a362a"/>' + "".join(f'<path d="M470 336 Q560 {326-i*3} {640+i%3*8} {300+i*9}" stroke="#8a6a44" stroke-width="4" fill="none"/>' for i in range(5)) + '<rect x="488" y="318" width="14" height="22" fill="#b9a070"/>'
save("XV", "15a_dark_closet", b, "Locked in the dark lumber room, Nikolenka sits on a chest and dreams of himself as a hussar galloping with a sabre.",
     "Запертый в тёмном чулане, Николенька сидит на сундуке и воображает себя гусаром, скачущим с саблей.")

# ===== XVI: with Papa =====
b = room("#9a5f4e", "#6a4a36", trim="#7a4a34") + picture(300, 110) + picture(1150, 130, 150, 180) + window(660, 110, 260, 300, "#dfe8f2", sun=False, curtain="#4f6a54")
b += sofa(380, 790, 700)
b += shadow(800, 815, 250)
# Papa sits on the sofa, the boy kneels beside him with his head on Papa's knees
boyk = (f'<path d="M-4 -44 L-34 -16 L-70 -6" stroke="#d8cdb4" stroke-width="17" fill="none" stroke-linejoin="round" stroke-linecap="round"/><rect x="-84" y="-14" width="22" height="13" rx="4" fill="#1a1410"/>'
        f'<path d="M-22 -40 L2 -88 Q22 -94 36 -70 L4 -30Z" fill="{NIK}"/>')
b += seat(690, 650, 2.3, PAPA, PH, pants="#5a4a3a", tilt=16, back_arm=[(-8, -48), (-14, -20), (8, -8)])
b += T(912, 812, 1.95, boyk + head(32, -88, NH, tilt=-55) + limb([(8, -76), (20, -48), (44, -58)], NIK), flip=-1)
b += T(690, 650, 2.3, limb([(10, -50), (30, -34), (50, -38)], PAPA))
b += ttable(1220, 620, 180) + candles(1310, 614, 230, .16)
save("XVI", "16a_with_papa", b, "Sobbing, Nikolenka kneels by the sofa with his head on his father's knees, and Papa bends over him tenderly.",
     "Рыдая, Николенька стоит на коленях у дивана, уронив голову на колени отца, а папа с участием склоняется к нему.")

# ===== XVII: hatred =====
b = room("#b9c2b4", "#8a6444") + window(1180, 110, 280, 350, "#cfe0ee", curtain="#8a6a80") + shelf(120, 200, 300, 2, 4)
b += '<rect x="560" y="140" width="420" height="270" fill="#8a6a44"/><rect x="576" y="156" width="388" height="238" fill="#2c3a34"/><path d="M620 210 h180 M620 255 h260 M620 300 h120" stroke="#d8e0d4" stroke-width="4" opacity=".6"/>'
b += ttable(150, 640, 340) + book(200, 640) + paper(420, 640, 110)
b += '<polygon points="1180,470 1460,470 1300,900 960,900" fill="#fff3b0" opacity=".2"/>'
b += shadow(660, 825, 110) + jerome(660, 825, 2.25, arms=([(-18, -112), (-36, -90), (-14, -74)], [(18, -112), (44, -100), (66, -76)]), tilt=-6)
b += shadow(1040, 820) + nik(1040, 820, 1.8, tilt=13, arms=([(-18, -112), (-28, -88), (-10, -68)], [(18, -112), (28, -88), (10, -68)]))
save("XVII", "17a_hatred", b, "In the schoolroom the proud young Frenchman St.-Jérôme lectures with a grand gesture, and Nikolenka turns his face away.",
     "В классной самодовольный молодой француз St.-Jérôme читает нотацию с величественным жестом, а Николенька отворачивается.")

# ===== XVIII: the maids' room =====
b = room("#c9a877", "#7a563c") + '<rect x="560" y="110" width="230" height="270" fill="#f4ead0"/><rect x="574" y="124" width="202" height="242" fill="#26305a"/><path d="M675 124 V366 M574 240 H776" stroke="#f4ead0" stroke-width="10"/>'
# stove bench with iron, washstand
b += '<rect x="1330" y="200" width="230" height="480" fill="#e8e2d4"/><rect x="1310" y="520" width="270" height="34" fill="#cfc6b4"/>' + "".join(f'<rect x="1330" y="{y}" width="230" height="4" fill="#bfb6a4"/>' for y in range(240, 520, 70))
b += '<path d="M1380 518 q40 -50 90 0Z" fill="#3a3a40"/><path d="M1398 488 q25 -24 52 0" stroke="#3a3a40" stroke-width="8" fill="none"/><ellipse cx="1520" cy="508" rx="40" ry="14" fill="#8a6444"/>'
b += glow(900, 470, 520, .2)
b += shadow(1130, 825, 100) + man(1130, 825, 2.05, VAS, "#5a3a24", pants="#44403c", tilt=-10, flip=-1,
                                  extra='<path d="M-10 -120 L10 -120 L8 -62 L-8 -62Z" fill="#d98a8a"/><path d="M-22 -54 h44 v10 h-44z" fill="#d98a8a"/>', arms=([(-18, -112), (-28, -90), (-24, -66)], [(18, -112), (42, -100), (58, -108)]))
b += stool(790, 800, 1.95) + seat(790, 668, 1.95, MASHA, "#a9845a", dress=True, tilt=12, arms=([(6, -46), (24, -24), (50, -30)],), extra='<path d="M-12 -55 L2 -40 L16 -55 Q2 -48 -12 -55Z" fill="#5a86b8"/>' + low(braid("#a9845a")))
b += ttable(860, 632, 240, "#a8442e") + paper(930, 632, 130) + '<path d="M894 604 q30 20 66 0" stroke="#f4efe4" stroke-width="12" fill="none"/><rect x="990" y="608" width="56" height="24" fill="#7a9ab8"/>' + candle(1070, 632, 84)
# the boy watches from the stair landing
b += '<rect x="0" y="0" width="250" height="900" fill="#5a3c2c"/><rect x="250" y="0" width="22" height="900" fill="#3f2a1e"/>'
b += "".join(f'<rect x="{i*70}" y="{700+i*40}" width="{410-i*70}" height="{200-i*40}" fill="#{c}"/>' for i, c in enumerate(("6a4632", "76503a", "825a40")))
b += nik(300, 720, 1.65, flip=1, tilt=8, arms=([(-18, -112), (-28, -90), (-24, -68)], [(18, -112), (10, -92), (-2, -104)]))
b += "".join(f'<rect x="{x}" y="560" width="14" height="{150+(x-60)//3}" fill="#3f2a1e"/>' for x in (80, 180, 280, 380)) + '<path d="M40 556 L420 556" stroke="#3f2a1e" stroke-width="24"/>'
save("XVIII", "18a_maids_room", b, "From the stair landing Nikolenka watches the maids' room, where Masha sews by candlelight and Vasily comes in to speak to her.",
     "С площадки лестницы Николенька наблюдает за девичьей: Маша шьёт при свече, а Василий пришёл поговорить с ней.")

# ===== XIX: boyish reflections =====
b = room("#cdb98e") + '<rect x="330" y="90" width="700" height="440" fill="#8a6a44"/><rect x="348" y="108" width="664" height="404" fill="#26332e"/>'
b += '<ellipse cx="640" cy="300" rx="110" ry="72" fill="none" stroke="#eef0e4" stroke-width="7"/><path d="M750 300 H1008" stroke="#eef0e4" stroke-width="7" stroke-linecap="round"/><path d="M530 300 h-20 m-28 0 h-20 m-28 0 h-20 m-28 0 h-20" stroke="#eef0e4" stroke-width="6" opacity=".45"/>'
b += '<rect x="348" y="512" width="664" height="16" fill="#a8845a"/><rect x="420" y="496" width="44" height="14" fill="#fff"/>'
# window with the water-cart outside
b += '<rect x="1146" y="106" width="388" height="408" fill="#f4ead0"/><clipPath id="w19"><rect x="1160" y="120" width="360" height="380"/></clipPath><g clip-path="url(#w19)"><rect x="1160" y="120" width="360" height="380" fill="#cfe0ee"/><rect x="1160" y="240" width="140" height="180" fill="#c9a890"/><rect x="1400" y="220" width="120" height="200" fill="#b98a74"/><rect x="1160" y="410" width="360" height="90" fill="#eef1f4"/>'
b += horse(1420, 460, .55, "#8a6a4a", -1) + '<ellipse cx="1262" cy="405" rx="58" ry="36" fill="#7a5436"/><path d="M1232 372 V438 M1292 372 V438" stroke="#3a2a20" stroke-width="6"/><circle cx="1262" cy="440" r="27" fill="none" stroke="#3a2a20" stroke-width="7"/><path d="M1300 420 L1370 405" stroke="#3a2a20" stroke-width="6"/></g>'
b += '<path d="M1340 120 V500 M1160 280 H1520" stroke="#f4ead0" stroke-width="10"/>'
b += ttable(80, 640, 250) + book(110, 640) + book(120, 604, 140, 34, "#3a4a6a") + paper(280, 640, 90)
b += shadow(850, 830, 100) + nik(850, 830, 2.0, tilt=-8, flip=1, arms=([(-18, -112), (-34, -106), (-44, -142)], [(18, -112), (26, -92), (6, -122)]), over='<path d="M-44 -142 l-6 -10" stroke="#fff" stroke-width="5"/>')
save("XIX", "19a_blackboard_eternity", b, "Nikolenka ponders eternity at the blackboard, where he has drawn an oval with a line; outside the window stands the water-cart horse.",
     "Николенька размышляет о вечности у чёрной доски, где нарисованы овал и черта; за окном виден конь с водовозкой.")

# ===== XX: Volodya the student =====
uni = ('<path d="M-13 -122 L0 -112 L13 -122 L12 -113 L0 -104 L-12 -113Z" fill="#6aa8e8"/>' + "".join(f'<circle cx="{a}" cy="{c}" r="2.4" fill="{GOLD}"/>' for a in (-8, 8) for c in (-98, -86, -74)) +
       '<path d="M20 -66 L34 -8" stroke="#d8b040" stroke-width="5"/><path d="M14 -70 L30 -66" stroke="#d8b040" stroke-width="5"/>')
hatv = '<path d="M-26 -148 Q0 -186 26 -148 Q0 -158 -26 -148Z" fill="#1c1c24"/><circle cx="0" cy="-164" r="4" fill="#d8b040"/><path d="M-6 -131 q6 -3 12 0" stroke="#1c1410" stroke-width="2" fill="none"/>'
b = room("#d8c49a", "#8a6444") + door(620, 660, 250, 510) + window(1010, 120, 230, 320, "#cfe6f4", curtain="#a85d44") + picture(200, 120)
b += shadow(260, 815, 110) + armchair(260, 810, 1.7)
b += seat(245, 665, 1.8, GRAN, "#c9c4bc", dress=True, hat="lace", arms=([(8, -48), (26, -30), (12, -68)],), back_arm=[(-6, -46), (20, -28), (26, -60)])
b += shadow(745, 800, 100) + man(745, 800, 2.15, "#23386a", VH, pants="#20242e", extra=uni, over=hatv, arms=([(-18, -112), (-42, -96), (-60, -108)], [(18, -112), (42, -96), (60, -108)]))
b += shadow(520, 800) + lyu(525, 800, 1.5, arms=([(-18, -112), (-4, -132), (16, -142)], [(18, -112), (34, -130), (46, -150)]))
b += shadow(1020, 815) + nik(1020, 815, 1.7, flip=-1, arms=(ARMS[0], [(18, -112), (38, -108), (56, -122)]))
b += shadow(1210, 810) + kat(1210, 810, 1.7, arms=([(-18, -112), (-28, -94), (-6, -96)], [(18, -112), (26, -96), (4, -92)]), over='<ellipse cx="-8" cy="-134" rx="4.5" ry="3" fill="#e06a5a" opacity=".65"/><ellipse cx="8" cy="-134" rx="4.5" ry="3" fill="#e06a5a" opacity=".65"/>')
b += shadow(1400, 800) + man(1400, 800, 1.9, MIMI, "#4a3424", dress=True, arms=([(-18, -112), (-30, -92), (-6, -94)], [(18, -112), (28, -92), (4, -90)]))
save("XX", "20a_volodya_student", b, "Volodya comes home a student, in uniform with a blue collar, cocked hat and gilt sword; the household rejoices and Grandmother weeps.",
     "Володя возвращается студентом, в мундире с голубым воротником, треуголке и со шпагой; все радуются, а бабушка плачет.")

# ===== XXI: Katenka and Lyubochka =====
b = room("#e3cfc0", "#9a7450") + window(150, 100, 280, 370, "#cfe6f4", curtain="#c9808a") + window(1170, 100, 280, 370, "#cfe6f4", curtain="#c9808a")
b += '<polygon points="150,470 430,470 720,900 330,900" fill="#fff3b0" opacity=".25"/>' + picture(720, 110, 160, 190)
b += stool(560, 810, 2.1) + seat(560, 668, 2.1, LYU, "#2a1a14", dress=True, arms=([(4, -46), (24, -28), (52, -36)],), tilt=8)
b += chairL(1060, 810, 2.1, -1) + seat(1050, 668, 2.1, KAT, FAIR, dress=True, flip=-1, arms=([(4, -46), (22, -26), (50, -34)],), tilt=-14, extra=low(braid(FAIR)))
b += ttable(640, 600, 330) + paper(720, 600, 130, 12) + paper(885, 600, 130, 12)
# her drawings: little heads on the left, flowers and butterflies on the right
def sheet(x, y, t, inner): return f'<g transform="translate({x} {y}) rotate({t})"><rect x="-70" y="-52" width="140" height="104" fill="#fbf6e8"/>{inner}</g>'
b += sheet(690, 360, -6, "".join(f'<circle cx="{a}" cy="0" r="22" fill="none" stroke="#3a2a20" stroke-width="3"/><path d="M{a-24} -4 q24 -38 48 0" fill="none" stroke="#3a2a20" stroke-width="4"/>' for a in (-32, 32)))
fl = "".join(f'<circle cx="{-30+dx}" cy="{-8+dy}" r="10" fill="#d06a7a"/>' for dx, dy in ((0, -12), (12, -3), (7, 11), (-7, 11), (-12, -3))) + f'<circle cx="-30" cy="-8" r="6" fill="{GOLD}"/><path d="M-30 6 V44" stroke="#4f7a3a" stroke-width="4"/>'
fl += '<path d="M32 -2 q-30 -34 -28 0 q-4 26 28 4 q32 22 28 -4 q2 -34 -28 0Z" fill="#6a8ad0"/><path d="M32 -14 v30" stroke="#2a2420" stroke-width="4"/>'
b += sheet(930, 370, 6, fl)
b += '<rect x="775" y="568" width="40" height="32" fill="#8ab0c8"/>' + "".join(f'<path d="M795 572 q{dx} -40 {dx*2} -56" stroke="#4f7a3a" stroke-width="3" fill="none"/><circle cx="{795+dx*2}" cy="516" r="11" fill="{c}"/>' for dx, c in ((-16, "#e8b040"), (2, "#d06a7a"), (18, "#f4f0e4")))
save("XXI", "21a_two_girls", b, "Lyubochka and Katenka draw at a small table: one sits simple and intent over little heads, the other bends her head gracefully over flowers and butterflies.",
     "Любочка и Катенька рисуют за столиком: одна прилежно выводит головки, другая, склонив голову набок, рисует цветы и бабочек.")

# ===== XXII: Mamma's piece =====
b = room("#4a4466", "#4a342a", trim="#38304a") + window(140, 110, 250, 340, "#1c2448", sun=False, curtain="#6a3a4a") + door(1350, 660, 200, 480, "#5a3e2c") + picture(640, 120)
b += night(.12) + glow(960, 300, 560, .24)
b += '<rect x="1046" y="380" width="10" height="70" fill="#c9a04a"/><path d="M1020 384 L1082 384 L1068 336 L1034 336Z" fill="#ffe2a0"/>'
tail = ('<path d="M-22 -60 L-28 -20 L-13 -50Z M22 -60 L28 -20 L13 -50Z" fill="#1c1a22"/><path d="M-10 -116 L10 -116 L12 -66 L0 -60 L-12 -66Z" fill="#f4efe4"/>')
b += shadow(640, 805, 100) + man(640, 805, 2.15, "#1c1a22", PH, pants="#24222a", extra=tail, tilt=12, arms=([(-18, -112), (-28, -90), (-22, -68)], [(18, -112), (42, -100), (68, -112)]))
b += stool(830, 810, 1.75) + seat(830, 691, 1.75, LYU, "#2a1a14", dress=True, arms=([(4, -44), (28, -28), (58, -30)],), back_arm=[(-6, -44), (22, -24), (52, -28)])
b += piano(1010, 790)
b += shadow(420, 790, 60) + '<g opacity=".85">' + man(330, 780, 1.7, MIMI, "#4a3424", dress=True) + kat(430, 790, 1.55) + '</g>'
save("XXII", "22a_mammas_piece", b, "By the light of a single lamp Lyubochka plays her mother's favourite piece, and Papa in a black tailcoat stands behind her, deeply moved.",
     "При свете одной лампы Любочка играет любимую пьесу maman, а папа в чёрном фраке стоит за её стулом, растроганный.")

# ===== XXIII: Grandmother's death =====
d, b = sky("#aab4c4", "#dde2e8")
b += '<rect x="0" y="120" width="1600" height="580" fill="#c9b28c"/><rect y="100" width="1600" height="40" fill="#8a6a54"/>'
for x in (80, 300, 1130, 1380):
    b += f'<rect x="{x-12}" y="208" width="164" height="234" fill="#f1e7cf"/><rect x="{x}" y="220" width="140" height="210" fill="#4a5870"/><path d="M{x+70} 220 V430 M{x} 310 H{x+140}" stroke="#f1e7cf" stroke-width="8"/>'
b += door(820, 700, 220, 480, "#6a4632")
b += '<path d="M1040 700 L1056 250 L1090 204 L1130 204 L1164 250 L1178 700 Z" fill="#17151b" transform="rotate(-3 1100 700)"/><path d="M1110 260 V560 M1078 320 H1142" stroke="#c9c4bc" stroke-width="10" transform="rotate(-3 1100 700)"/>'
b += '<rect y="700" width="1600" height="200" fill="#e9edf2"/>' + "".join(f'<path d="M{(i*97)%1600} {712+(i*31)%70} l{46-(i%3)*30} {10-(i%4)*6}" stroke="#c9a85a" stroke-width="5"/>' for i in range(120))
b += shadow(760, 735, 70) + jerome(760, 730, 1.65, tilt=8)
# sleigh with the children
b += horse(1230, 850, 1.05, "#6a4630", 1)
b += man(1010, 790, 1.55, "#2f4a6a", "#5a4030", legs=False, hat=None, over='<rect x="-15" y="-168" width="30" height="20" fill="#24242c"/>', arms=([(-18, -112), (10, -92), (42, -88)], [(18, -112), (30, -92), (50, -90)]))
b += man(560, 800, 1.55, "#8a5a62", "#2a1a14", legs=False, over='<path d="M-19 -134 Q-20 -166 0 -166 Q20 -166 19 -134 Q0 -160 -19 -134Z" fill="#c9788a"/>')
b += man(690, 800, 1.6, "#5a7aa0", FAIR, legs=False, over='<path d="M-19 -134 Q-20 -166 0 -166 Q20 -166 19 -134 Q0 -160 -19 -134Z" fill="#8ab0d8"/>')
b += man(830, 805, 1.65, "#4f6a3a", NH, legs=False, tilt=-8, over='<path d="M-16 -148 Q0 -174 16 -148Z" fill="#3a3a30"/><ellipse cy="-131" rx="5" ry="4" fill="#4a2a20"/>')
b += '<path d="M440 700 Q470 830 580 836 L1000 836 Q1070 820 1080 720 L1040 730 Q1020 760 980 762 L540 762 Q490 750 478 690Z" fill="#7a2f2a"/><path d="M420 872 H1060 Q1130 866 1120 806" stroke="#3a2a22" stroke-width="12" fill="none"/><path d="M560 836 V872 M940 836 V872" stroke="#3a2a22" stroke-width="12"/><path d="M1052 738 L1150 735" stroke="#3a2a22" stroke-width="7"/>'
b += "".join(f'<circle cx="{(i*211)%1600}" cy="{(i*83)%880}" r="{2+i%3}" fill="#fff" opacity=".8"/>' for i in range(90))
save("XXIII", "23a_coffin_lid", b, "Returning from a sleigh ride, the children see a black coffin lid leaning by the front door over the straw-strewn street.",
     "Возвращаясь с катанья, дети видят у подъезда, на устланной соломой улице, прислонённую к двери чёрную крышку гроба.", d)

# ===== XXIV: the wedding thanks =====
b = room("#c4b184", "#7a563c") + window(150, 100, 280, 360, "#bfe0f4", curtain="#6a7a4a") + shelf(1180, 130, 320, 3, 9) + picture(660, 120)
b += shadow(330, 815, 90) + chairL(310, 815, 2.0) + seat(325, 680, 2.0, PAPA, PH, pants="#5a4a3a", arms=([(6, -46), (24, -24), (48, -36)],), back_arm=[(-6, -44), (8, -16), (34, -6)])
b += shadow(760, 815) + man(760, 815, 1.9, MASHA, "#a9845a", dress=True, tilt=-10, extra=braid("#a9845a"),
                            over='<path d="M-18 -140 Q-20 -162 0 -161 Q20 -162 18 -140 Q0 -158 -18 -140Z" fill="#f6f0e2"/><path d="M-17 -144 l-8 18 M17 -144 l8 18 M-6 -160 l6 5 l6 -5" stroke="#5a8ac8" stroke-width="5" fill="none"/>',
                            arms=([(-18, -112), (-40, -92), (-56, -100)], [(18, -112), (-8, -84), (-48, -92)]))
b += '<ellipse cx="612" cy="582" rx="72" ry="13" fill="#c9ccd4"/>' + "".join(f'<circle cx="{x}" cy="{y}" r="10" fill="{c}"/>' for x, y, c in ((575, 572, "#d06a7a"), (598, 568, "#f4f0e4"), (622, 572, "#e8b040"), (646, 568, "#8ab05a"), (610, 556, "#d06a7a")))
b += shadow(970, 815, 90) + man(970, 815, 2.05, VAS, "#5a3a24", pants="#44403c", tilt=-6, extra='<path d="M-8 -119 L8 -119 L0 -100Z" fill="#f4efe4"/><circle cx="12" cy="-102" r="5" fill="#fff"/>', arms=(ARMS[0], [(18, -112), (6, -90), (-8, -100)]))
b += shadow(1240, 815) + nik(1240, 815, 1.9, arms=(ARMS[0], ARMS[1]))
save("XXIV", "24a_newlyweds", b, "The newlyweds come to thank Papa: Masha in a cap with blue ribbons holds a tray of sweets, Vasily beside her, and Nikolenka looks on calmly.",
     "Молодые пришли благодарить папа: Маша в чепчике с голубыми лентами держит поднос с конфетами, рядом Василий, а Николенька спокойно смотрит.")

# ===== XXV: Volodya's friends =====
def volroom(extra=""):
    return room("#7a8a72", "#6a4a34", trim="#5a5a44") + window(110, 100, 250, 350, "#26305a", sun=False, curtain="#8a4a3a") + '<path d="M1180 170 l200 190 M1380 170 l-200 190" stroke="#b9bcc4" stroke-width="10"/><path d="M1186 320 l50 40 M1374 320 l-50 40" stroke="#c9a04a" stroke-width="10"/>' + extra
ep = f'<path d="M-24 -116 h12 M12 -116 h12" stroke="{GOLD}" stroke-width="7"/>' + "".join(f'<circle cx="0" cy="{c}" r="2.6" fill="{GOLD}"/>' for c in (-104, -90, -76)) + f'<path d="M-6 -122 L6 -122 L0 -112Z" fill="{CAP}"/>'
stu = '<path d="M-13 -122 L0 -112 L13 -122 L12 -113 L0 -104 L-12 -113Z" fill="#6aa8e8"/>' + "".join(f'<circle cx="0" cy="{c}" r="2.4" fill="{GOLD}"/>' for c in (-96, -84, -72))
b = volroom(picture(720, 110, 150, 180)) + glow(720, 420, 520, .2)
b += shadow(420, 815) + vol(420, 815, 2.0, arms=([(-18, -112), (-32, -90), (-18, -72)], [(18, -112), (34, -96), (52, -110)]))
b += shadow(660, 815) + man(660, 815, 1.72, "#2e4a3a", "#1a1210", pants="#2a3a34", extra=ep, arms=([(-18, -112), (-38, -98), (-44, -122)], [(18, -112), (36, -92), (52, -102)]), over='<path d="M-7 -132 q7 -4 14 0" stroke="#1a1210" stroke-width="3" fill="none"/>')
b += ttable(720, 640, 230) + candles(790, 640, 220, .18) + book(850, 640, 80, 22)
b += shadow(1040, 820, 90) + man(1040, 820, 2.35, "#262f48", "#c08050", pants="#2c3040", extra=stu, tilt=5, arms=([(-18, -112), (-28, -88), (-22, -64)], [(18, -112), (28, -88), (22, -64)]))
b += chairL(1350, 815, 1.75, -1) + seat(1340, 697, 1.75, NIK, NH, pants="#d8cdb4", flip=-1, arms=([(4, -44), (16, -18), (38, -10)],), tilt=8)
save("XXV", "25a_volodyas_friends", b, "In Volodya's room the short dark adjutant Dubkov chats gaily, the very tall student Nekhlyudov stands apart, and Nikolenka watches in silence.",
     "В комнате Володи весело болтает маленький чернявый адъютант Дубков, в стороне стоит очень высокий студент Нехлюдов, а Николенька молча наблюдает.")

# ===== XXVI: the argument =====
b = volroom(door(720, 660, 190, 480, "#4a3224"))
b += '<rect x="720" y="180" width="190" height="480" fill="#e8b66a" opacity=".55"/><g>' + man(775, 655, 1.35, "#2e4a3a", "#1a1210", back=True) + vol(855, 655, 1.5, back=True) + '</g>'
b += glow(820, 520, 520, .2) + sofa(240, 800, 1040, "#7a3a34")
b += shadow(820, 830, 400)
b += seat(520, 668, 2.25, "#262f48", "#c08050", pants="#2c3040", extra=low(stu), arms=([(6, -46), (28, -32), (58, -48)],), back_arm=[(-6, -44), (0, -16), (30, -6)], tilt=6)
b += seat(1010, 672, 2.0, NIK, NH, pants="#d8cdb4", flip=-1, arms=([(6, -46), (30, -36), (46, -62)],), back_arm=[(-6, -44), (8, -18), (36, -8)])
b += ttable(1340, 640, 170) + candles(1425, 640, 250, .2) + '<g transform="rotate(-12 340 640)">' + book(300, 660, 90, 24) + '</g>'
save("XXVI", "26a_the_argument", b, "Left alone on the sofa, Nekhlyudov and Nikolenka argue warmly about self-love while Dubkov and Volodya leave for the theatre.",
     "Оставшись вдвоём на диване, Нехлюдов и Николенька горячо спорят о самолюбии, а Дубков и Володя уезжают в театр.")

# ===== XXVII: the beginning of friendship =====
d, b = "", room("#c9a06a", "#8a5c3c", trim="#96704a")
b += window(580, 90, 440, 420, "#f2a45c", curtain="#7a3a4a") + '<path d="M594 510 V420 l60 -30 v-40 q22 -40 44 0 v50 l90 -20 v-30 l40 -28 l40 28 v50 l70 -10 v-40 q24 -46 48 0 v80 l20 8 v72Z" fill="#8a4a50"/><path d="M796 90 h8 v420 h-8z M580 296 h440 v8 h-440z" fill="#f4ead0"/>'
b += shelf(110, 210, 300, 3, 12) + '<rect x="1200" y="180" width="300" height="230" fill="#8a6a44"/><rect x="1214" y="194" width="272" height="202" fill="#2c3a34"/><path d="M1270 300 l60 -60 l60 60Z M1280 350 h140" stroke="#d8e0d4" stroke-width="4" fill="none" opacity=".7"/>'
b += '<polygon points="580,510 1020,510 1200,900 400,900" fill="#ffd27a" opacity=".22"/>'
b += shadow(690, 825, 100) + man(690, 825, 2.4, "#262f48", "#c08050", pants="#2c3040", extra=stu, tilt=10, arms=([(-18, -112), (-28, -88), (-24, -64)], [(18, -112), (36, -84), (64, -84)]))
b += shadow(1010, 825) + nik(1010, 825, 2.05, flip=-1, tilt=-6, arms=([(-18, -112), (-28, -90), (-24, -68)], [(18, -112), (42, -92), (72, -98)]))
b += ttable(1200, 650, 260) + candles(1290, 650, 200, .14) + book(1340, 650, 100, 30, "#3a4a6a") + ttable(120, 650, 250) + book(150, 650) + paper(300, 650, 100)
save("XXVII", "27a_friendship", b, "In the schoolroom at sunset the tall Nekhlyudov and Nikolenka clasp hands, promising to confess everything to each other.",
     "В классной на закате высокий Нехлюдов и Николенька подают друг другу руки, давая слово во всём друг другу признаваться.")

# ===== covers: the road, the carriage, birches and a gathering thunderstorm =====
def cbirch(x, y, h, lean, r):
    s = f'<path d="M{x-18} {y} L{x-9+lean} {y-h} L{x+9+lean} {y-h} L{x+18} {y} Z" fill="#efe9dc"/>'
    s += "".join(f'<rect x="{x-14+lean*k*85/h:.0f}" y="{y-k*85}" width="{r.randint(12,28)}" height="9" fill="#2a2420"/>' for k in range(1, h // 85))
    for _ in range(11):
        s += f'<ellipse cx="{x+lean+r.randint(-70,170)}" cy="{y-h+r.randint(-60,230)}" rx="{r.randint(90,150)}" ry="{r.randint(46,80)}" fill="{r.choice(["#5f8448","#739a52","#4c7040"])}" opacity=".93"/>'
    return s


def cover(ru):
    r = R(7); d, b = sky("#f4c87e", "#fbe6b4", 3000, 3000)
    # storm cloud rolling in from the right, lightning far off; the title stays on the clear sky
    cl = lambda lst, c: "".join(f'<ellipse cx="{x}" cy="{y}" rx="{w}" ry="{h}" fill="{c}"/>' for x, y, w, h in lst)
    b += cl(((2950, 1180, 620, 290), (2500, 1330, 520, 230), (2050, 1470, 420, 160), (2900, 1600, 700, 250), (2350, 1600, 560, 170)), "#8288a6")
    b += cl(((3000, 1380, 540, 270), (2620, 1530, 430, 190), (2200, 1640, 380, 120), (2900, 1760, 560, 180)), "#555a7c")
    b += '<path d="M2270 1690 L2190 1880 L2260 1875 L2170 2110 L2360 1820 L2280 1825 L2360 1690Z" fill="#fff0a8"/>'
    b += "".join(f'<path d="M{x} {y} l-60 150" stroke="#7a80a4" stroke-width="7" opacity=".55"/>' for x, y in ((r.randint(2650, 3050), r.randint(1750, 2000)) for _ in range(70)))
    b += '<path d="M0 2130 Q700 1990 1500 2100 T3000 2060 L3000 3000 L0 3000Z" fill="#8a9e52"/><path d="M0 2330 Q800 2200 1600 2300 T3000 2290 L3000 3000 L0 3000Z" fill="#748c44"/>'
    b += '<path d="M400 3000 L2000 3000 Q1700 2500 1620 2300 Q1560 2160 1510 2090 L1470 2090 Q1430 2250 1200 2450 Q700 2800 400 3000Z" fill="#d9bc86"/><path d="M820 3000 Q1250 2600 1500 2110 M1560 3000 Q1620 2500 1505 2110" stroke="#b9996a" stroke-width="16" fill="none"/>'
    b += cbirch(190, 2620, 1300, 60, r) + cbirch(480, 2420, 950, 40, r) + cbirch(2830, 2640, 1150, -20, r) + cbirch(2570, 2400, 700, -10, r)
    # carriage and pair, driving up the road towards the left
    c = f'<ellipse cx="1500" cy="2714" rx="720" ry="50" fill="#000" opacity=".16"/>'
    c += horse(950, 2660, 2.05, "#4a3024", -1, "#1c1410", run=False) + horse(1060, 2700, 2.15, "#7a4a2c", -1)
    c += '<path d="M750 2440 Q790 2110 905 2400" stroke="#3a2a22" stroke-width="24" fill="none" stroke-linecap="round"/><circle cx="822" cy="2305" r="22" fill="#d9a838"/>'
    c += '<path d="M820 2430 L1440 2500" stroke="#3a2a22" stroke-width="14" fill="none"/>'
    c += '<path d="M1430 2225 L1630 2225 L1650 2420 L1420 2420Z" fill="#4a2620"/><path d="M1420 2225 H1640" stroke="#d9a838" stroke-width="14"/>'
    c += man(1520, 2410, 2.6, "#2f4a6a", "#5a4030", legs=False, flip=-1, over='<rect x="-15" y="-170" width="30" height="22" fill="#24242c"/><rect x="-20" y="-152" width="40" height="6" fill="#24242c"/>', arms=([(-18, -112), (12, -92), (48, -96)], [(18, -112), (36, -92), (54, -94)]))
    c += '<path d="M1345 2095 Q1000 2260 600 2345 M1345 2095 Q1060 2300 690 2372" stroke="#3a2a22" stroke-width="7" fill="none"/>'
    c += '<path d="M1420 2400 L2030 2400 Q2100 2420 2080 2540 L1980 2580 L1500 2580 Q1420 2540 1420 2400Z" fill="#6e2e2a"/><path d="M1640 2410 L1640 2130 Q1840 2040 2060 2160 Q2090 2300 2050 2410Z" fill="#33303a"/>'
    c += '<path d="M1700 2190 Q1830 2130 1980 2200 L1975 2360 L1700 2360Z" fill="#e8cd90"/>' + head(0, 0, "#8a6a40").replace('translate(0 0) rotate(0)', 'translate(1830 2290) scale(4)')
    c += f'<path d="M1770 2350 Q1830 2320 1890 2350 L1895 2400 L1765 2400Z" fill="{NIK}"/><path d="M1700 2360 H1975 V2410 H1700Z" fill="#6e2e2a"/><path d="M1425 2420 H2075" stroke="#d9a838" stroke-width="10"/>'
    for wx, wr in ((1520, 130), (1960, 170)):
        wy = 2710 - wr
        c += f'<circle cx="{wx}" cy="{wy}" r="{wr}" fill="none" stroke="#2a1d1a" stroke-width="26"/>' + "".join(f'<path d="M{wx} {wy} L{wx+wr*math.cos(a*math.pi/6):.0f} {wy+wr*math.sin(a*math.pi/6):.0f}" stroke="#2a1d1a" stroke-width="11"/>' for a in range(12)) + f'<circle cx="{wx}" cy="{wy}" r="28" fill="#d9a838"/>'
    b += c
    t = ("ЛЕВ ТОЛСТОЙ", "Отрочество") if ru else ("LEO TOLSTOY", "Boyhood")
    b += (f'<text x="1500" y="380" text-anchor="middle" font-family="Georgia, serif" font-size="100" letter-spacing="30" fill="#6b3a1e">{t[0]}</text>'
          f'<text x="1500" y="800" text-anchor="middle" font-family="Georgia, serif" font-weight="bold" font-size="300" fill="#2a2a4a">{t[1]}</text>'
          f'<rect x="1200" y="920" width="600" height="8" fill="#9c4a2e"/><rect x="1330" y="950" width="340" height="5" fill="#9c4a2e"/>')
    return svg(b, d, 3000, 3000)


open("art/cover.svg", "w", encoding="utf-8").write(cover(False))
open("art/cover_ru.svg", "w", encoding="utf-8").write(cover(True))
json.dump(meta, open("art_src/meta_b.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
