#!/usr/bin/env python3
"""Illustrations and covers for "A Prisoner in the Caucasus" as SVG, in the soft, bright picture-book style of the other children's books
(helpers reused from Filipok and the Scarlet Flower). No weapons pointed, no blood: the hard moments are shown gently.
REG (name -> drawing, alt text, focus points, fx) is used by make_book_json.py."""
import os, sys, random
HERE = os.path.dirname(os.path.abspath(__file__))
for d in ("filipok", "the-scarlet-flower"):
    sys.path.insert(0, os.path.join(HERE, "..", d))
from make_art_the_scarlet_flower import svg, tree, flowers, bush, sun, cloud, glow, sparkles, INK, SKIN
from make_art_filipok import person
OUT = "art"; os.makedirs(OUT, exist_ok=True)
REG = {}
def R(s): return random.Random(s)
def art(name, alt, focus, fx=None):
    def deco(fn): REG[name] = (fn, alt, focus, fx); return fn
    return deco

DAY = ("#bfe4ff", "#fff0d4"); EVE = ("#8aa8e0", "#ffc9a0"); NIGHT = ("#1f2c5c", "#5a6ca8")

# ------------------------------------------------------------ the land
def mountains(y=560, night=False, eve=False):
    far, near, snow = ("#7d8ec4", "#5f6fa8", "#dfe6ff") if night else (("#c99ab8", "#8f7aa8", "#ffd9d0") if eve else ("#a9bfe0", "#8aa6c8", "#ffffff"))
    b = ""
    for x, h, w, c in ((140, 330, 380, far), (560, 420, 430, far), (1050, 360, 400, far), (1470, 400, 380, far), (330, 230, 420, near), (880, 250, 460, near), (1340, 220, 420, near)):
        top = y - h
        b += f'<path d="M{x-w} {y+80} L{x} {top} L{x+w} {y+80} Z" fill="{c}"/>'
        if c == far:
            k = .24
            b += f'<path d="M{x} {top} L{x+w*k} {top+(h+80)*k} L{x+w*k*.5} {top+(h+80)*k*.8} L{x} {top+(h+80)*k*1.15} L{x-w*k*.5} {top+(h+80)*k*.8} L{x-w*k} {top+(h+80)*k} Z" fill="{snow}"/>'
    return b
def ground(y=640, c1="#c8d888", c2="#aec870"):
    return (f'<path d="M0 {y} Q400 {y-60} 850 {y} T1600 {y-20} V900 H0 Z" fill="{c1}"/><path d="M0 {y+130} Q500 {y+60} 950 {y+130} T1600 {y+80} V900 H0 Z" fill="{c2}"/>')
def road(y=760):
    return f'<path d="M-50 {y+60} Q500 {y-20} 950 {y+30} T1650 {y} V{y+110} Q1000 {y+90} 500 {y+130} T-50 {y+150} Z" fill="#e8cc98"/>'
def saklya(x, y, w=340, h=170, wall="#e6c493"):
    return (f'<g transform="translate({x} {y})"><rect y="{-h}" width="{w}" height="{h}" rx="6" fill="{wall}"/><rect x="-16" y="{-h-24}" width="{w+32}" height="28" rx="8" fill="#b98a5a"/>'
            f'<rect x="{w*.14}" y="{-h*.62}" width="{w*.18}" height="{h*.3}" rx="14" fill="#6a4a36"/><rect x="{w*.6}" y="{-h*.68}" width="{w*.22}" height="{h*.68}" rx="28" fill="#7a5236"/></g>')
def stars(r, n, y1=420):
    return "".join(f'<circle cx="{r.uniform(0,1600):.0f}" cy="{r.uniform(10,y1):.0f}" r="{r.uniform(2,4.5):.1f}" fill="#fff8d0"/>' for _ in range(n))
def moon(x, y, s=1.0):
    return glow(x, y, 190 * s, .55) + f'<g transform="translate({x} {y}) scale({s})"><path d="M0 -60 A60 60 0 1 1 -52 30 A48 48 0 1 0 0 -60 Z" fill="#fff2b8"/></g>'
def horse(x, y, s=1.0, col="#a8704a", flip=1, mane="#5a3a2a"):
    g = f'<g transform="translate({x} {y}) scale({s*flip} {s})"><ellipse cx="0" cy="4" rx="140" ry="14" fill="#000" opacity=".08"/>'
    g += "".join(f'<rect x="{lx}" y="-100" width="24" height="102" rx="9" fill="{col}"/><rect x="{lx}" y="-14" width="24" height="16" rx="5" fill="#4a3326"/>' for lx in (-92, -52, 38, 76))
    g += f'<path d="M-108 -150 Q-168 -130 -150 -60" stroke="{mane}" stroke-width="28" fill="none" stroke-linecap="round"/><ellipse cx="0" cy="-130" rx="118" ry="60" fill="{col}"/>'
    g += f'<path d="M60 -160 L112 -262 L160 -232 L118 -120 Z" fill="{col}"/><ellipse cx="156" cy="-244" rx="52" ry="32" fill="{col}" transform="rotate(24 156 -244)"/>'
    g += f'<path d="M108 -272 l8 -34 l18 30 Z" fill="{col}"/><path d="M104 -264 Q74 -220 62 -166" stroke="{mane}" stroke-width="18" fill="none" stroke-linecap="round"/><circle cx="152" cy="-252" r="6" fill="{INK}"/>'
    return g + '</g>'

# ------------------------------------------------------------ the people (feet at x, y)
def wrap(x, y, s, flip, inner): return f'<g transform="translate({x} {y}) scale({s*flip} {s})">{inner}</g>'
def mustache(c="#5a3a26"): return f'<path d="M0 -194 Q-14 -202 -28 -188 Q-12 -186 0 -192 Q12 -186 28 -188 Q14 -202 0 -194 Z" fill="{c}"/>'
def tallhat(c): return f'<path d="M-50 -236 L-44 -312 Q0 -332 44 -312 L50 -236 Q0 -254 -50 -236 Z" fill="{c}" stroke="#000" stroke-opacity=".12" stroke-width="4"/>' + "".join(f'<circle cx="{a}" cy="{b}" r="7" fill="#fff" opacity=".12"/>' for a, b in ((-24, -290), (6, -304), (26, -274), (-6, -268)))
BLOCK = '<rect x="-48" y="-30" width="96" height="30" rx="7" fill="#9a6a40" stroke="#6a4a2a" stroke-width="4"/><circle cx="-24" cy="-15" r="5" fill="#777"/><circle cx="24" cy="-15" r="5" fill="#777"/>'
def zhilin(x, y, s=1.0, flip=1, mood="smile", lh=(-62, -80), rh=(62, -80), home=False, legs=True, shackle=False, hold=""):
    coat = "#4f7a55" if home else "#8a6e52"
    g = person(0, 0, 1, coat, "#4a4a5a", hat="cap" if home else None, hat_col="#4f7a55", hair="#6a4226", mood=mood, lh=lh, rh=rh, legs=legs, belt="#3a2a22", hold=hold)
    return wrap(x, y, s, flip, g + mustache() + (BLOCK if shackle else ""))
def kostylin(x, y, s=1.0, flip=1, mood="sad", lh=(-62, -80), rh=(62, -80), home=False, legs=True, shackle=False):
    g = person(0, 0, 1, "#6a7ea8" if home else "#8c8474", "#4a4a5a", hat="cap" if home else None, hat_col="#6a7ea8", hair="#c89a60", mood=mood, lh=lh, rh=rh, legs=legs, belt="#3a2a22")
    g += '<circle cx="-30" cy="-200" r="13" fill="#ff7a6a" opacity=".45"/><circle cx="30" cy="-200" r="13" fill="#ff7a6a" opacity=".45"/>' + mustache("#a87a44") + (BLOCK if shackle else "")
    return f'<g transform="translate({x} {y}) scale({s*flip*1.3} {s})">{g}</g>'
def abdul(x, y, s=1.0, flip=1, mood="smile", lh=(-62, -80), rh=(62, -80), legs=True):
    g = person(0, 0, 1, "#2f62b0", "#3a3a52", hat=None, hair="#2a2222", beard="#2a2222", mood=mood, lh=lh, rh=rh, legs=legs, belt="#d8d8e0")
    return wrap(x, y, s, flip, g + tallhat("#f4efe4"))
def tatar(x, y, s=1.0, flip=1, coat="#8a5a7a", beard="#b0542c", hat="#3a3038", mood="smile", lh=(-62, -80), rh=(62, -80), legs=True):
    g = person(0, 0, 1, coat, "#3a3a52", hat=None, hair=beard, beard=beard, mood=mood, lh=lh, rh=rh, legs=legs, belt="#d8d8e0")
    return wrap(x, y, s, flip, g + tallhat(hat))
def dina(x, y, s=.78, flip=1, mood="smile", lh=(-62, -80), rh=(62, -80), hold=""):
    g = '<path d="M26 -240 Q74 -190 56 -108" stroke="#2a1c18" stroke-width="20" fill="none" stroke-linecap="round"/>' + "".join(f'<circle cx="{a}" cy="{b}" r="7" fill="#e8ecf4" stroke="#8a8a98" stroke-width="2"/>' for a, b in ((56, -108), (50, -94), (64, -94)))
    g += person(0, 0, 1, "#3f74c8", skirt=True, hat=None, hair="#2a1c18", mood=mood, lh=lh, rh=rh, hold=hold)
    g += '<path d="M-72 -34 Q0 -14 72 -34" stroke="#d8414e" stroke-width="10" fill="none"/>'
    g += "".join(f'<circle cx="{a}" cy="{-150+abs(a)*-.25+14}" r="7" fill="#e8ecf4" stroke="#8a8a98" stroke-width="2"/>' for a in (-30, -15, 0, 15, 30))
    return wrap(x, y, s, flip, g)
def doll(x, y, s=1.0, col="#d8414e"):
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M-16 0 L0 -38 L16 0 Z" fill="{col}"/><circle cx="0" cy="-48" r="13" fill="#c8895a"/><path d="M-8 -26 L-24 -14 M8 -26 L24 -14" stroke="#c8895a" stroke-width="7" stroke-linecap="round"/><path d="M-12 -58 H12" stroke="#3a3038" stroke-width="9"/><circle cx="-4" cy="-49" r="2" fill="{INK}"/><circle cx="4" cy="-49" r="2" fill="{INK}"/></g>'
def toyhorse(x, y, s=1.0): return f'<g transform="translate({x} {y}) scale({s})" fill="#c8895a"><ellipse cx="0" cy="-22" rx="26" ry="13"/><path d="M14 -28 L28 -52 L42 -44 L28 -20 Z"/><path d="M-20 -18 V0 M-8 -14 V0 M8 -14 V0 M20 -18 V0" stroke="#c8895a" stroke-width="7" stroke-linecap="round"/></g>'
def room(wall="#f2dcb4", floor="#c8a070", y=660):
    return f'<rect width="1600" height="900" fill="{wall}"/><rect y="{y}" width="1600" height="{900-y}" fill="{floor}"/><path d="M0 {y} H1600" stroke="#a87a4a" stroke-width="10"/>'
def barn(y=690):
    b = room("#b98a5c", "#9a7248", y) + "".join(f'<path d="M{x} 0 V{y}" stroke="#96693f" stroke-width="7"/>' for x in range(80, 1600, 130))
    r = R(5)
    return b + "".join(f'<path d="M{r.randint(0,1600)} {r.randint(y+20,890)} l{r.randint(-60,60)} {r.randint(-18,18)}" stroke="#f0d070" stroke-width="6" stroke-linecap="round"/>' for _ in range(150))
def carpet(x, y, w, h, c):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="{c}"/><rect x="{x+18}" y="{y+18}" width="{w-36}" height="{h-36}" fill="none" stroke="#f6d78a" stroke-width="8"/>'
            f'<path d="M{x+w/2} {y+36} L{x+w-44} {y+h/2} L{x+w/2} {y+h-36} L{x+44} {y+h/2} Z" fill="none" stroke="#fff0d0" stroke-width="7"/>')

# ------------------------------------------------------------ the pictures
@art("1_road", "Zhílin and the stout officer Kostílin ride side by side along a sunny road into the mountains, while the slow baggage carts of the convoy stay far behind", [[.4, .6], [.62, .55], [.12, .7]])
def a1():
    r = R(1); b = sun(1400, 130, 66) + cloud(330, 150) + cloud(940, 100, .8) + mountains(560) + ground(610) + road(720)
    for x in (90, 215, 335):
        b += f'<g transform="translate({x} 700) scale(.55)"><path d="M-90 -60 Q0 -200 90 -60 Z" fill="#f4ead4"/><rect x="-100" y="-66" width="200" height="40" rx="8" fill="#a8683a"/><circle cx="-60" cy="-14" r="30" fill="#6a4a2a"/><circle cx="60" cy="-14" r="30" fill="#6a4a2a"/></g>'
    b += horse(690, 860, 1.05, "#b07848") + zhilin(668, 760, .8, home=True, legs=False, lh=(-30, -110), rh=(80, -130))
    b += horse(1110, 850, 1.05, "#8a8a96", mane="#4a4a56") + kostylin(1085, 752, .8, home=True, mood="smile", legs=False, lh=(-30, -110), rh=(70, -130))
    return svg(b + bush(1530, 860, .9) + flowers(r, 14, 20, 560, 800, 890), *DAY)

@art("2_letter", "At the fortress Zhílin, in his officer's coat and cap, reads a letter from his old mother and thinks about going home", [[.45, .5], [.72, .55], [.15, .5]])
def a2():
    r = R(2); b = sun(1300, 140, 60) + cloud(380, 130) + mountains(540) + ground(640, "#dcc890", "#ccb478")
    b += '<rect x="1080" y="330" width="460" height="330" fill="#d8b888"/><rect x="1250" y="460" width="120" height="200" rx="60" fill="#7a5236"/>' + "".join(f'<rect x="{x}" y="295" width="56" height="45" fill="#d8b888"/>' for x in range(1080, 1540, 100))
    letter = '<rect x="-42" y="-160" width="84" height="62" rx="4" fill="#fffaf0" stroke="#c8a878" stroke-width="3"/>' + "".join(f'<path d="M-30 {y} H28" stroke="#8a7a6a" stroke-width="3"/>' for y in (-145, -132, -119))
    b += zhilin(680, 870, 1.35, home=True, mood="smile", lh=(-40, -120), rh=(40, -120), hold=letter)
    b += '<g transform="translate(330 250)"><ellipse rx="190" ry="140" fill="#fff" opacity=".85"/><circle cx="130" cy="150" r="24" fill="#fff" opacity=".85"/><circle cx="180" cy="200" r="13" fill="#fff" opacity=".85"/></g>'
    b += person(330, 372, .8, "#8a6a9a", skirt=True, hat="kerchief", hat_col="#d8d0e0", mood="smile", lh=(-40, -90), rh=(40, -90))
    return svg(b + flowers(r, 10, 40, 560, 790, 890), *DAY)

@art("3_dina_water", "In the barn Dina, a thin girl in a long blue dress with silver coins, crouches and watches with wide eyes while Zhílin drinks from a tin jug", [[.35, .55], [.68, .6], [.5, .3]])
def a3():
    b = barn() + '<rect x="1270" y="90" width="230" height="560" rx="8" fill="#bfe4ff"/><path d="M1270 470 Q1380 400 1500 470 V650 H1270 Z" fill="#aec870"/><rect x="1254" y="74" width="262" height="592" fill="none" stroke="#6a4a2a" stroke-width="26"/>' + glow(1385, 300, 420, .5)
    jug = '<g transform="translate(34 -176) rotate(-40)"><path d="M-22 0 L-28 -50 Q0 -66 28 -50 L22 0 Z" fill="#c8d0d8" stroke="#7a828a" stroke-width="4"/></g>'
    b += zhilin(520, 870, 1.45, mood="smile", lh=(-60, -70), rh=(52, -150), shackle=True)
    b += wrap(520, 870, 1.45, 1, '<g transform="translate(52 -150) scale(1.3) translate(-34 176)">' + jug + f'</g><circle cx="60" cy="-142" r="12" fill="{SKIN}"/>')
    b += dina(1010, 870, 1.0, flip=-1, mood="open", lh=(-20, -90), rh=(30, -90))
    return svg(b, "#b98a5c", "#b98a5c")

@art("4_room", "Zhílin stands up straight in the carpeted room while his master Abdul, in a blue coat and white hat, offers him paper and ink to write home about the ransom", [[.3, .5], [.65, .6], [.88, .5]])
def a4():
    b = room("#f2dcb4", "#c89a68", 640) + carpet(80, 70, 360, 330, "#b8423a") + carpet(1140, 90, 380, 310, "#2f7a6a") + carpet(560, 690, 960, 190, "#a83a4a")
    b += "".join(f'<rect x="{x}" y="560" width="170" height="90" rx="34" fill="{c}"/>' for x, c in ((720, "#e0a020"), (1050, "#3f74c8"), (1360, "#6cbf72")))
    b += zhilin(380, 870, 1.35, mood="smile", lh=(-60, -90), rh=(66, -100), shackle=True)
    b += abdul(850, 850, 1.25, flip=-1, lh=(-70, -110), rh=(130, -130)) + '<rect x="650" y="668" width="88" height="62" rx="4" fill="#fffaf0" stroke="#c8a878" stroke-width="4" transform="rotate(-8 694 700)"/>'
    b += tatar(1200, 850, 1.15, mood="sad", lh=(-40, -80), rh=(40, -80)) + tatar(1450, 850, 1.0, coat="#5a8a5a", beard="#8a8a8a", hat="#f4efe4")
    b += '<ellipse cx="980" cy="840" rx="130" ry="26" fill="#d8a868"/><ellipse cx="950" cy="826" rx="50" ry="14" fill="#f4c870"/><ellipse cx="1040" cy="826" rx="34" ry="12" fill="#ffe9a0"/>'
    return svg(b, "#f2dcb4", "#f2dcb4")

@art("5_doll", "In the early morning Dina sits on the doorstep rocking a little clay doll wrapped in red cloth, while Zhílin smiles from the barn door", [[.62, .6], [.2, .55], [.85, .3]])
def a5():
    r = R(5); b = sun(1420, 150, 60) + cloud(760, 120) + mountains(520) + ground(660, "#dcc890", "#ccb478")
    b += saklya(850, 720, 620, 330) + saklya(60, 700, 420, 290, "#c8a878") + '<rect x="820" y="720" width="680" height="30" rx="8" fill="#b98a5a"/>'
    b += zhilin(330, 850, 1.05, mood="smile", lh=(-60, -80), rh=(80, -170), shackle=True)
    b += dina(1140, 850, 1.15, mood="smile", lh=(-20, -100), rh=(20, -100), hold=doll(0, -80, 1.6))
    return svg(b + flowers(r, 12, 420, 800, 800, 890) + tree(1550, 700, 340, "#7ab868"), "#ffe0c0", "#fff0d4")

@art("6_wheel", "Zhílin's little water wheel turns in the stream after the rain with two dancing dolls on it, and children and grown-ups of the village gather round laughing", [[.5, .65], [.2, .55], [.8, .55]])
def a6():
    r = R(6); b = sun(1380, 140, 60) + cloud(300, 120) + mountains(500) + ground(580) + saklya(60, 600, 300, 150) + saklya(1230, 590, 320, 160)
    b += tatar(250, 760, .95, mood="open", lh=(-60, -170), rh=(70, -180)) + person(470, 750, .7, "#e8843a", hat="cap", hat_col="#3a3038", hair="#2a1c18", mood="open", lh=(-60, -170), rh=(60, -100))
    b += dina(1110, 760, .85, mood="open", lh=(-70, -190), rh=(70, -190)) + abdul(1340, 760, .95, mood="smile") + zhilin(650, 750, .95, mood="smile", rh=(100, -110), shackle=True)
    b += '<path d="M-20 790 Q400 750 800 800 T1620 780 V900 H-20 Z" fill="#7ac0e8"/><path d="M80 830 q60 -20 120 0 M1100 850 q60 -20 120 0 M430 860 q60 -20 120 0" stroke="#fff" stroke-width="7" fill="none" stroke-linecap="round"/>'
    b += '<path d="M740 840 L800 690 L860 840" stroke="#8a5a32" stroke-width="18" fill="none"/><g transform="translate(800 690)">'
    b += '<circle r="120" fill="none" stroke="#a8743f" stroke-width="14"/>' + "".join(f'<g transform="rotate({a})"><path d="M0 0 V-135" stroke="#a8743f" stroke-width="12"/><rect x="-20" y="-152" width="40" height="26" rx="5" fill="#c8945a"/></g>' for a in range(0, 360, 45))
    b += '<circle r="20" fill="#6a4a2a"/></g>' + doll(800, 560, 1.7) + doll(940, 650, 1.6, "#3f74c8")
    return svg(b, *DAY)

@art("7_clock", "By the light from the door Zhílin mends a broken clock with a little knife, and his master Abdul clicks his tongue in wonder", [[.38, .55], [.72, .55], [.5, .75]])
def a7():
    b = room("#e8caa0", "#b98a5c") + carpet(120, 90, 340, 260, "#7a3a6a") + '<rect x="1220" y="110" width="220" height="250" rx="100" fill="#bfe4ff" stroke="#8a5a32" stroke-width="18"/>' + glow(1330, 240, 420, .6)
    b += zhilin(520, 830, 1.3, mood="smile", lh=(40, -100), rh=(120, -130), legs=False) + abdul(1150, 880, 1.25, flip=-1, mood="open", lh=(-60, -170), rh=(70, -200))
    b += '<rect x="420" y="700" width="660" height="34" rx="10" fill="#a8683a"/><rect x="460" y="734" width="30" height="150" fill="#8a5230"/><rect x="1010" y="734" width="30" height="150" fill="#8a5230"/>'
    b += '<circle cx="760" cy="640" r="66" fill="#fffaf0" stroke="#c89040" stroke-width="16"/><path d="M760 640 V600 M760 640 L790 655" stroke="#4a3326" stroke-width="7" stroke-linecap="round"/>'
    b += "".join(f'<circle cx="{x}" cy="688" r="{k}" fill="none" stroke="#c89040" stroke-width="7" stroke-dasharray="7 5"/>' for x, k in ((900, 20), (950, 13), (610, 16)))
    return svg(b, "#e8caa0", "#e8caa0")

@art("8_lookout", "From the top of the hill at sunset Zhílin shades his eyes and finds, far across the plain between two wooded hills, the smoke of the Russian fort; a small boy stands beside him", [[.78, .6], [.28, .55], [.55, .25]])
def a8():
    r = R(8); b = sun(1150, 430, 70) + cloud(360, 150, 1, "#ffe0d0") + mountains(520, eve=True)
    b += '<rect y="560" width="1600" height="340" fill="#c8b880"/><path d="M700 640 Q880 520 1060 640 Z" fill="#5a8a5a"/><path d="M1240 650 Q1420 500 1600 640 Z" fill="#4f7a55"/>'
    b += '<rect x="1110" y="600" width="130" height="44" fill="#8a5a3a"/>' + "".join(f'<rect x="{x}" y="584" width="18" height="18" fill="#8a5a3a"/>' for x in (1110, 1148, 1186, 1222))
    b += "".join(f'<circle cx="{x}" cy="{y}" r="{k}" fill="#fff" opacity=".75"/>' for x, y, k in ((1160, 560, 14), (1178, 535, 20), (1204, 508, 26), (1240, 484, 30)))
    b += '<path d="M-20 900 V720 Q300 560 640 690 Q800 760 860 900 Z" fill="#98b868"/>'
    b += zhilin(360, 760, 1.2, mood="smile", lh=(-60, -80), rh=(44, -236), shackle=True) + person(590, 780, .7, "#e8843a", hat="cap", hat_col="#3a3038", hair="#2a1c18", mood="open", lh=(-60, -90), rh=(80, -170))
    return svg(b + flowers(r, 12, 40, 700, 800, 890), *EVE)

@art("9_night", "Under a young moon and many stars Zhílin leads the way down the valley past the sleeping huts, with Kostílin following; the spotted watch-dog wags its tail", [[.42, .6], [.68, .6], [.85, .25]])
def a9():
    r = R(9); b = stars(r, 90) + moon(1330, 170) + mountains(540, night=True) + ground(660, "#4f6a70", "#40586a")
    b += saklya(40, 700, 300, 170, "#8a7a90") + saklya(300, 660, 220, 120, "#7a6c88")
    b += '<ellipse cx="760" cy="740" rx="560" ry="42" fill="#fff" opacity=".22"/>'
    b += kostylin(640, 850, .95, mood="sad", lh=(-60, -100), rh=(70, -110), shackle=False) + zhilin(1020, 860, 1.1, mood="smile", lh=(-90, -110), rh=(80, -200))
    b += '<g transform="translate(350 870) scale(.75)"><ellipse cx="0" cy="-60" rx="76" ry="44" fill="#d8c0a0"/><circle cx="66" cy="-108" r="38" fill="#d8c0a0"/><ellipse cx="44" cy="-132" rx="14" ry="28" fill="#6a4a36"/><ellipse cx="-20" cy="-76" rx="26" ry="18" fill="#6a4a36"/><path d="M-70 -70 Q-116 -110 -90 -144" stroke="#d8c0a0" stroke-width="18" fill="none" stroke-linecap="round"/><path d="M-44 -34 V0 M-12 -30 V0 M24 -30 V0 M52 -36 V0" stroke="#d8c0a0" stroke-width="20" stroke-linecap="round"/><circle cx="80" cy="-116" r="6" fill="#2a1c18"/><circle cx="102" cy="-100" r="9" fill="#2a1c18"/></g>'
    return svg(b, *NIGHT)

@art("10_deer", "In the misty night forest a tall stag with wide antlers looks at Zhílin and Kostílin, who are as surprised as he is", [[.7, .5], [.25, .65], [.5, .2]])
def a10():
    r = R(10); b = stars(r, 60) + moon(240, 140, .8)
    b += "".join(tree(x, 760 + r.randint(-30, 30), r.randint(420, 620), r.choice(["#2f5a5e", "#3a6a66", "#28505a"]), trunk="#4a3a40") for x in (60, 330, 620, 1280, 1520))
    b += '<rect y="740" width="1600" height="160" fill="#3a5660"/><ellipse cx="800" cy="750" rx="760" ry="50" fill="#fff" opacity=".18"/>'
    b += '<g transform="translate(1100 830)">' + "".join(f'<rect x="{x}" y="-170" width="26" height="170" rx="10" fill="#b8845a"/>' for x in (-100, -56, 44, 86))
    b += '<ellipse cx="0" cy="-200" rx="130" ry="70" fill="#c8945a"/><path d="M-100 -230 L-160 -350 L-108 -376 L-44 -244 Z" fill="#c8945a"/><ellipse cx="-160" cy="-372" rx="56" ry="36" fill="#c8945a"/><circle cx="-176" cy="-382" r="8" fill="#2a1c18"/><circle cx="-210" cy="-362" r="10" fill="#4a3326"/><ellipse cx="-118" cy="-410" rx="14" ry="30" fill="#c8945a" transform="rotate(35 -118 -410)"/>'
    b += '<path d="M-166 -402 Q-230 -470 -208 -540 M-200 -462 Q-250 -470 -268 -512 M-208 -508 Q-180 -530 -178 -560 M-142 -404 Q-92 -470 -112 -540 M-112 -466 Q-66 -478 -50 -520 M-112 -510 Q-140 -534 -140 -566" stroke="#f0dcb4" stroke-width="15" fill="none" stroke-linecap="round"/></g>'
    b += zhilin(430, 880, 1.05, mood="open", lh=(-60, -90), rh=(90, -160)) + kostylin(210, 880, .95, mood="open", lh=(-40, -150), rh=(50, -160))
    return svg(b, *NIGHT)

@art("11_carry", "Zhílin, tired but firm, carries the big Kostílin on his back along the forest path at night, because it will not do to desert a comrade", [[.5, .5], [.5, .75], [.82, .2]])
def a11():
    r = R(11); b = stars(r, 70) + moon(1360, 150, .8) + mountains(560, night=True)
    b += "".join(tree(x, 760 + r.randint(-20, 30), r.randint(360, 520), r.choice(["#2f5a5e", "#3a6a66"]), trunk="#4a3a40") for x in (80, 320, 1240, 1500))
    b += ground(720, "#4f6a70", "#40586a") + '<path d="M300 900 Q600 780 900 770 T1600 740 V850 Q1100 850 800 900 Z" fill="#8a8aa0" opacity=".7"/>'
    b += f'<g transform="rotate(14 780 720)">{kostylin(720, 720, 1.0, mood="sad", legs=False, lh=(20, -90), rh=(120, -120))}</g>'
    b += f'<g transform="rotate(12 840 880)">{zhilin(850, 880, 1.3, mood="smile", lh=(-110, -90), rh=(-70, -70))}</g>'
    return svg(b, *NIGHT)

@art("12_toys", "In the deep pit Zhílin shapes little clay men, horses and dogs, while cherries and flat cakes drop down from Dina, who peeps over the edge", [[.55, .2], [.35, .65], [.75, .75]])
def a12():
    r = R(12); b = '<rect width="1600" height="900" fill="#8a6446"/><rect x="0" y="0" width="1600" height="250" fill="#bfe4ff"/>' + sun(200, 110, 50)
    b += '<path d="M0 250 Q400 215 800 250 T1600 240 V300 H0 Z" fill="#aec870"/><rect x="170" y="290" width="1260" height="610" fill="#a87c56"/><rect y="780" x="170" width="1260" height="120" fill="#7a5638"/>'
    b += "".join(f'<ellipse cx="{r.randint(200,1400)}" cy="{r.randint(320,750)}" rx="{r.randint(14,44)}" ry="{r.randint(10,24)}" fill="#96694a"/>' for _ in range(40))
    b += wrap(900, 410, .8, 1, "") + dina(960, 388, .9, mood="smile", lh=(-80, -60), rh=(80, -60))
    b += '<rect x="780" y="268" width="380" height="140" fill="#a87c56"/><rect x="760" y="258" width="420" height="30" rx="12" fill="#aec870"/>'
    b += "".join(f'<circle cx="{x}" cy="{y}" r="17" fill="#d8303e"/><path d="M{x} {y-16} q8 -30 26 -36" stroke="#4a7a3a" stroke-width="5" fill="none"/>' for x, y in ((820, 420), (880, 500), (790, 560), (850, 640)))
    b += '<ellipse cx="960" cy="600" rx="44" ry="18" fill="#f0c878"/>'
    b += zhilin(520, 870, 1.25, mood="smile", lh=(-40, -80), rh=(120, -90), legs=False, hold=toyhorse(130, -92, 1.2))
    b += toyhorse(830, 872, 1.6) + doll(950, 872, 1.7) + toyhorse(1060, 874, 1.1) + doll(1150, 872, 1.3, "#3f74c8") + kostylin(1300, 870, .9, mood="sleep", legs=False)
    return svg(b, "#8a6446", "#8a6446")

@art("13_pole", "At night Dina lies at the edge of the pit and lowers a long pole down to Zhílin, while the stars shine above", [[.55, .25], [.45, .65], [.8, .15]])
def a13():
    r = R(13); b = '<rect width="1600" height="330" fill="url(#sky)"/>' + stars(r, 80, 230) + mountains(330, night=True) 
    b += '<rect y="300" width="1600" height="600" fill="#4a3a48"/><rect x="240" y="320" width="1120" height="580" fill="#6a5058"/>'
    b += "".join(f'<ellipse cx="{r.randint(270,1330)}" cy="{r.randint(350,780)}" rx="{r.randint(14,44)}" ry="{r.randint(10,24)}" fill="#5a424c"/>' for _ in range(40))
    b += '<path d="M0 300 Q400 270 800 300 T1600 290 V345 H0 Z" fill="#4f6a70"/>' + glow(900, 360, 420, .35)
    b += dina(1010, 345, .85, mood="open", lh=(-130, -100), rh=(-90, -60))
    b += '<path d="M965 265 L640 800" stroke="#c89858" stroke-width="30" stroke-linecap="round"/>'
    b += zhilin(540, 880, 1.3, mood="smile", lh=(50, -190), rh=(90, -240), shackle=True) + kostylin(1120, 885, .95, mood="sad", lh=(-50, -90), rh=(50, -90), shackle=True)
    return svg(b, *NIGHT)

@art("14_home", "In the bright morning the Cossacks by their campfire run to meet Zhílin, give him bread and wrap him in a warm coat; the fort stands behind them", [[.45, .55], [.75, .55], [.15, .45]])
def a14():
    r = R(14); b = sun(260, 200, 80) + cloud(700, 130) + cloud(1350, 190, .8) + mountains(520) + ground(620)
    b += '<rect x="60" y="480" width="330" height="190" fill="#b08860"/>' + "".join(f'<rect x="{x}" y="452" width="44" height="34" fill="#b08860"/>' for x in range(60, 390, 71)) + '<rect x="180" y="560" width="90" height="110" rx="45" fill="#6a4a30"/>'
    b += tatar(1380, 820, 1.1, coat="#3a3a52", beard="#7a5a3a", hat="#2a2a34", lh=(-90, -150), rh=(60, -90))
    b += zhilin(720, 875, 1.3, mood="smile", lh=(-80, -200), rh=(80, -200))
    bread = '<ellipse cx="110" cy="-120" rx="42" ry="26" fill="#e0a858" stroke="#b07a34" stroke-width="5"/>'
    b += wrap(990, 870, 1.2, -1, person(0, 0, 1, "#b8424a", "#3a3a52", hat=None, hair="#5a3a26", mood="open", lh=(-60, -90), rh=(110, -120), hold=bread) + mustache() + tallhat("#3a3038"))
    b += wrap(470, 870, 1.15, 1, person(0, 0, 1, "#3f5a8a", "#3a3a52", hat=None, hair="#c89a60", mood="smile", lh=(-60, -90), rh=(130, -140), beard="#c89a60") + tallhat("#e8e0d0"))
    b += '<path d="M1140 870 l90 -30 M1140 840 l90 30" stroke="#8a5a32" stroke-width="18" stroke-linecap="round"/><path d="M1155 840 Q1140 780 1185 740 Q1190 790 1220 800 Q1225 835 1185 850 Z" fill="#ff9c3a"/><path d="M1170 842 Q1165 805 1188 785 Q1208 815 1195 845 Z" fill="#ffd36b"/>'
    return svg(b + flowers(r, 14, 40, 340, 780, 890), "#cfeaff", "#ffe8c0")

def cover(ru=False):
    r = R(99)
    b = sun(2450, 1080, 210) + cloud(560, 1120, 2.4) + f'<g transform="translate(0 850) scale(1.9 2.2)">{mountains(720)}</g>'
    b += '<path d="M0 2300 Q700 2150 1500 2300 T3000 2220 V3000 H0 Z" fill="#c8d888"/><path d="M0 2640 Q900 2500 1700 2640 T3000 2580 V3000 H0 Z" fill="#aec870"/>'
    b += saklya(180, 2400, 620, 330) + saklya(2250, 2380, 560, 300)
    b += zhilin(1150, 2880, 3.6, mood="smile", lh=(-60, -80), rh=(80, -110), shackle=True) + dina(2000, 2880, 3.0, flip=-1, lh=(-60, -80), rh=(70, -120), hold=doll(70, -110, 1.3))
    b += flowers(r, 30, 60, 2940, 2720, 2940)
    a, t1, t2 = ("ЛЕВ ТОЛСТОЙ", "Кавказский", "пленник") if ru else ("LEO TOLSTOY", "A Prisoner", "in the Caucasus")
    b += (f'<text x="1500" y="330" text-anchor="middle" font-family="Georgia, serif" font-size="100" letter-spacing="30" fill="#7a4a2a">{a}</text>'
          f'<text x="1500" y="640" text-anchor="middle" font-family="Georgia, serif" font-weight="bold" font-size="290" fill="#8a2a3a">{t1}</text>'
          f'<text x="1500" y="920" text-anchor="middle" font-family="Georgia, serif" font-weight="bold" font-size="{290 if ru else 250}" fill="#8a2a3a">{t2}</text>')
    return svg(b, "#ffe6c0", "#fff6e0", 3000, 3000)

CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
if __name__ == "__main__":
    import subprocess
    os.makedirs("art/png", exist_ok=True)
    files = {n: v[0] for n, v in REG.items()}
    files.update({"cover": cover, "cover_ru": lambda: cover(True)})
    for n, fn in files.items():
        if len(sys.argv) > 1 and n not in sys.argv[1:]: continue
        open(f"art/{n}.svg", "w", encoding="utf-8").write(fn())
        wd, ht = (3000, 3000) if n.startswith("cover") else (1600, 900)
        w = os.path.abspath("art/png/_wrap.html")
        open(w, "w").write(f'<html><body style="margin:0"><img src="file://{os.path.abspath("art/" + n + ".svg")}" style="width:{wd}px;height:{ht}px;display:block"></body></html>')
        subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", f"--screenshot={os.path.abspath(f'art/png/{n}.png')}", f"--window-size={wd},{ht}", f"file://{w}"], check=True, capture_output=True)
        os.remove(w); print("drew", n)
