#!/usr/bin/env python3
"""Illustrations and covers for "Filipok" as SVG, in the soft, bright, rounded picture-book style of the other children's books
(helpers reused from the Scarlet Flower): a gentle golden autumn village, round friendly faces, friendly dogs.
Also holds REG (name -> alt text, camera focus points, fx) which make_book_json.py uses."""
import sys, os, random, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "the-scarlet-flower"))
import make_art_the_scarlet_flower as A
from make_art_the_scarlet_flower import svg, hills, tree, flowers, bush, face, sun, cloud, glow, sparkles, bubble, SKIN, ROSE, INK, GOLD, RED, GREEN, BROWN
OUT = "art"; os.makedirs(OUT, exist_ok=True)
REG = {}
def R(s): return random.Random(s)
def art(name, alt, focus, fx=None):
    def deco(fn): REG[name] = (fn, alt, focus, fx); return fn
    return deco

SKY = ("#cfeaff", "#fff0d0")
LEAF = ["#f0b040", "#e8843a", "#e0c048", "#d86a3a", "#8ccc6a"]


def person(x, y, s=1.0, coat="#4a8fd0", pants="#6a5040", hat=None, hat_col="#8a5a3a", hair="#b0804a", mood="smile", lh=(-62, -80), rh=(62, -80), skirt=False,
           beard=None, flip=1, scarf=None, hold="", legs=True, belt="#e0a020"):
    """A friendly round person, feet at (x, y), about 270 units tall at scale 1 (use s about .7 for a child)."""
    g = f'<g transform="translate({x} {y}) scale({s*flip} {s})"><ellipse cx="0" cy="4" rx="72" ry="12" fill="#000" opacity=".08"/>'
    if skirt:
        g += f'<path d="M-46 -150 Q0 -172 46 -150 L76 -24 Q0 -4 -76 -24 Z" fill="{coat}"/><ellipse cx="-24" cy="-8" rx="24" ry="11" fill="#3a2a22"/><ellipse cx="24" cy="-8" rx="24" ry="11" fill="#3a2a22"/>'
        g += f'<path d="M-64 -50 Q0 -30 64 -50" stroke="#fff" stroke-width="7" fill="none" opacity=".7"/>'
    elif legs:
        g += f'<rect x="-32" y="-64" width="27" height="64" rx="11" fill="{pants}"/><rect x="5" y="-64" width="27" height="64" rx="11" fill="{pants}"/><ellipse cx="-20" cy="-6" rx="25" ry="12" fill="#3a2a22"/><ellipse cx="20" cy="-6" rx="25" ry="12" fill="#3a2a22"/>'
    g += f'<path d="M-38 -146 L{lh[0]} {lh[1]}" stroke="{coat}" stroke-width="24" stroke-linecap="round"/><circle cx="{lh[0]}" cy="{lh[1]}" r="12" fill="{SKIN}"/>'
    if not skirt:
        g += f'<path d="M-48 -150 Q0 -174 48 -150 L58 -50 Q0 -36 -58 -50 Z" fill="{coat}"/><rect x="-54" y="-106" width="108" height="13" rx="4" fill="{belt}"/><path d="M0 -168 V-54" stroke="#fff" stroke-width="4" opacity=".3"/>'
    g += f'<path d="M38 -146 L{rh[0]} {rh[1]}" stroke="{coat}" stroke-width="24" stroke-linecap="round"/><circle cx="{rh[0]}" cy="{rh[1]}" r="12" fill="{SKIN}"/>'
    g += hold
    g += f'<rect x="-10" y="-176" width="20" height="28" fill="{SKIN}"/>'
    if scarf: g += f'<ellipse cx="0" cy="-164" rx="40" ry="15" fill="{scarf}"/><path d="M-14 -158 L-34 -76 L-8 -70 L10 -150 Z" fill="{scarf}"/>'
    g += f'<circle cx="0" cy="-212" r="46" fill="{SKIN}"/>'
    if hat == "kerchief":
        g += f'<path d="M-52 -208 Q-56 -276 0 -274 Q56 -276 52 -208 Q40 -236 0 -238 Q-40 -236 -52 -208 Z" fill="{hat_col}"/><path d="M-50 -200 Q-52 -150 -22 -150 L-30 -190 Z" fill="{hat_col}"/><path d="M50 -200 Q52 -150 22 -150 L30 -190 Z" fill="{hat_col}"/><circle cx="0" cy="-160" r="10" fill="{hat_col}"/>'
    else:
        g += f'<path d="M-48 -214 Q-48 -264 0 -262 Q48 -264 48 -214 Q30 -240 0 -238 Q-30 -240 -48 -214 Z" fill="{hair}"/>'
    if beard: g += f'<path d="M-42 -196 Q-46 -144 0 -140 Q46 -144 42 -196 Q24 -174 0 -172 Q-24 -174 -42 -196 Z" fill="{beard}"/>'
    g += face(0, -206, 46, mood)
    if hat == "cap":
        g += f'<path d="M-50 -232 Q-48 -282 0 -282 Q48 -282 50 -232 Z" fill="{hat_col}"/><ellipse cx="0" cy="-232" rx="60" ry="11" fill="#000" opacity=".18"/><ellipse cx="0" cy="-234" rx="58" ry="9" fill="{hat_col}"/><circle cx="0" cy="-282" r="7" fill="{hat_col}"/>'
    elif hat == "bigcap":     # the father's big fur cap, sliding down over the forehead
        g += f'<ellipse cx="-58" cy="-208" rx="15" ry="28" fill="{hat_col}"/><ellipse cx="58" cy="-208" rx="15" ry="28" fill="{hat_col}"/><ellipse cx="0" cy="-258" rx="68" ry="46" fill="{hat_col}"/><ellipse cx="0" cy="-233" rx="64" ry="16" fill="#d8b890"/><ellipse cx="-20" cy="-270" rx="26" ry="14" fill="#fff" opacity=".15"/>'
    elif hat == "fur":
        g += f'<ellipse cx="0" cy="-256" rx="58" ry="32" fill="{hat_col}"/><ellipse cx="0" cy="-238" rx="56" ry="14" fill="#d8b890"/>'
    return g + '</g>'


def dog(x, y, s=1.0, col="#d8a060", spot="#fff", flip=1, mood="happy", tail_up=True):
    """A round, friendly dog facing right, feet at (x, y)."""
    g = f'<g transform="translate({x} {y}) scale({s*flip} {s})"><ellipse cx="0" cy="4" rx="90" ry="12" fill="#000" opacity=".08"/>'
    g += (f'<path d="M-66 -78 Q-110 {-130 if tail_up else -70} -92 {-150 if tail_up else -50}" stroke="{col}" stroke-width="20" fill="none" stroke-linecap="round"/>'
          f'<rect x="-60" y="-44" width="24" height="46" rx="10" fill="{col}"/><rect x="34" y="-44" width="24" height="46" rx="10" fill="{col}"/><ellipse cx="0" cy="-74" rx="76" ry="42" fill="{col}"/>'
          f'<ellipse cx="10" cy="-58" rx="46" ry="22" fill="{spot}" opacity=".85"/><rect x="-28" y="-44" width="24" height="46" rx="10" fill="{col}"/><rect x="8" y="-44" width="24" height="46" rx="10" fill="{col}"/>'
          f'<circle cx="74" cy="-108" r="36" fill="{col}"/><ellipse cx="56" cy="-134" rx="14" ry="26" fill="#000" opacity=".22" transform="rotate(-20 56 -134)"/>'
          f'<ellipse cx="108" cy="-98" rx="24" ry="17" fill="{spot}"/><circle cx="124" cy="-104" r="8" fill="{INK}"/><circle cx="76" cy="-118" r="8" fill="#fff"/><circle cx="79" cy="-118" r="4.5" fill="{INK}"/>')
    if mood == "bark": g += f'<path d="M100 -88 Q114 -62 132 -86 Z" fill="#b04a3a"/><path d="M110 -82 Q118 -66 126 -82 Z" fill="#ff8f8f"/>'
    elif mood == "sheepish": g += f'<path d="M98 -86 Q114 -80 128 -88" stroke="{INK}" stroke-width="4" fill="none" stroke-linecap="round"/>'
    else: g += f'<path d="M98 -88 Q114 -70 130 -88" stroke="{INK}" stroke-width="4" fill="none" stroke-linecap="round"/><path d="M108 -82 Q116 -62 124 -82 Z" fill="#ff8f8f"/>'
    return g + '</g>'


def izba(x, y, w=460, h=230, s=1.0):
    g = f'<g transform="translate({x} {y}) scale({s})"><rect x="0" y="{-h}" width="{w}" height="{h}" rx="10" fill="#d89a5a"/>'
    g += "".join(f'<path d="M0 {-h+i*38} H{w}" stroke="#b87a42" stroke-width="5"/>' for i in range(1, 7))
    g += f'<path d="M-36 {-h+16} L{w/2} {-h-150} L{w+36} {-h+16} Z" fill="#b8683a"/><path d="M-36 {-h+16} L{w/2} {-h-150} L{w+36} {-h+16}" stroke="#8a4a2a" stroke-width="10" fill="none"/>'
    g += f'<rect x="{w*.1}" y="{-h*.74}" width="{w*.26}" height="{h*.4}" rx="8" fill="#bfe9ff" stroke="#fff" stroke-width="10"/><path d="M{w*.23} {-h*.74} V{-h*.34} M{w*.1} {-h*.54} H{w*.36}" stroke="#fff" stroke-width="5"/>'
    g += f'<rect x="{w*.04}" y="{-h*.76}" width="{w*.06}" height="{h*.44}" fill="#4a8fd0"/><rect x="{w*.36}" y="{-h*.76}" width="{w*.06}" height="{h*.44}" fill="#4a8fd0"/>'
    g += f'<rect x="{w*.62}" y="{-h*.62}" width="{w*.22}" height="{h*.62}" rx="12" fill="#8a4a2a"/><circle cx="{w*.8}" cy="{-h*.3}" r="6" fill="{GOLD}"/>'
    return g + '</g>'


def school(x, y, w=720, h=250):
    g = f'<g transform="translate({x} {y})"><rect x="0" y="{-h}" width="{w}" height="{h}" rx="8" fill="#e0b070"/>'
    g += "".join(f'<path d="M0 {-h+i*36} H{w}" stroke="#c0904e" stroke-width="5"/>' for i in range(1, 7))
    g += f'<path d="M-40 {-h+14} L{w/2} {-h-130} L{w+40} {-h+14} Z" fill="#c8523a"/><path d="M-40 {-h+14} L{w/2} {-h-130} L{w+40} {-h+14}" stroke="#a03a2a" stroke-width="10" fill="none"/>'
    for i in range(4):
        wx = 40 + i * (w - 80) / 4
        if i == 2: continue
        g += f'<rect x="{wx}" y="{-h*.72}" width="{w*.12}" height="{h*.42}" rx="8" fill="#ffe9a0" stroke="#fff" stroke-width="9"/><path d="M{wx+w*.06} {-h*.72} V{-h*.3}" stroke="#fff" stroke-width="5"/>'
    px = w * .42
    g += f'<rect x="{px-20}" y="{-h*.82}" width="{w*.16+40}" height="{h*.82}" fill="#c89050"/><path d="M{px-40} {-h*.8} L{px+w*.08} {-h*1.1} L{px+w*.16+40} {-h*.8} Z" fill="#a8523a"/>'
    g += f'<rect x="{px+w*.03}" y="{-h*.62}" width="{w*.1}" height="{h*.62}" rx="10" fill="#7a4a2a"/><circle cx="{px+w*.115}" cy="{-h*.3}" r="5" fill="{GOLD}"/>'
    g += f'<rect x="{px-26}" y="-16" width="{w*.16+52}" height="16" fill="#b08050"/><rect x="{px-10}" y="-32" width="{w*.16+20}" height="16" fill="#c09060"/>'
    return g + '</g>'


def church(x, y, s=1.0):
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-70" y="-190" width="140" height="190" fill="#fff6e8"/><rect x="-24" y="-80" width="48" height="80" rx="24" fill="#c8a070"/>'
            f'<rect x="-20" y="-150" width="40" height="46" rx="20" fill="#9ad0f0"/><path d="M-80 -190 L0 -250 L80 -190 Z" fill="#c8523a"/><rect x="-26" y="-290" width="52" height="60" fill="#fff6e8"/>'
            f'<path d="M-26 -290 Q0 -380 26 -290 Z" fill="{GOLD}"/><path d="M0 -380 V-420 M-12 -405 H12" stroke="{GOLD}" stroke-width="6"/></g>')


def fence(x0, x1, y, h=70, col="#c89050"):
    g = ""
    for x in range(int(x0), int(x1), 36):
        g += f'<rect x="{x}" y="{y-h}" width="20" height="{h}" rx="6" fill="{col}"/>'
    return g + f'<rect x="{x0}" y="{y-h*.72}" width="{x1-x0}" height="10" fill="{col}"/><rect x="{x0}" y="{y-h*.34}" width="{x1-x0}" height="10" fill="{col}"/>'


def road(y0=720, col="#e8c890", x0=-100, x1=1700):
    return (f'<path d="M{x0} {y0+40} Q500 {y0-30} 900 {y0+10} T{x1} {y0-10} V900 H{x0} Z" fill="{col}"/><path d="M{x0} {y0+120} Q600 {y0+40} 1000 {y0+90} T{x1} {y0+70}" stroke="#fff" stroke-width="5" fill="none" opacity=".35"/>')


def desks(y=760, n=3):
    g = ""
    for i in range(n):
        x = 80 + i * 520
        g += f'<rect x="{x}" y="{y}" width="440" height="30" rx="8" fill="#c8864a"/><rect x="{x+20}" y="{y+30}" width="26" height="110" fill="#a8683a"/><rect x="{x+394}" y="{y+30}" width="26" height="110" fill="#a8683a"/>'
    return g


def school_room(wall="#fff0d4", floor="#d8a060", y=640, board=True):
    b = f'<rect width="1600" height="900" fill="{wall}"/><rect y="{y}" width="1600" height="{900-y}" fill="{floor}"/><path d="M0 {y} H1600" stroke="#b07a42" stroke-width="10"/>'
    b += "".join(f'<path d="M{x} {y} L{x-80} 900" stroke="#b97a40" stroke-width="4" opacity=".35"/>' for x in range(100, 1700, 220))
    b += f'<rect x="1090" y="110" width="300" height="320" rx="14" fill="#bfe9ff" stroke="#c8864a" stroke-width="16"/><path d="M1240 110 V430 M1090 270 H1390" stroke="#c8864a" stroke-width="10"/>' + cloud(1180, 220, .5)
    if board: b += f'<rect x="130" y="130" width="420" height="250" rx="12" fill="#3f6a56" stroke="#c8864a" stroke-width="14"/>'
    b += f'<rect x="780" y="190" width="260" height="14" rx="6" fill="#a8683a"/>' + "".join(f'<rect x="{790+i*35}" y="{190-(70+i%3*14)}" width="32" height="{70+i%3*14}" rx="4" fill="{c}"/>' for i, c in enumerate(("#e0364a", "#4a8fd0", "#e0a020", "#6cbf72", "#b78cff", "#e0364a", "#4a8fd0")))
    b += f'<circle cx="900" cy="90" r="46" fill="#fff" stroke="#a8683a" stroke-width="10"/><path d="M900 90 V62 M900 90 L922 100" stroke="#4a3326" stroke-width="6" stroke-linecap="round"/>'
    b += glow(1240, 270, 330, .35)
    return b


def kids(r, spots, cols=None):
    cols = cols or ["#e0364a", "#4a8fd0", "#6cbf72", "#e0a020", "#b78cff", "#2fa5a0"]
    b = ""
    for i, (x, y, s, mood) in enumerate(spots):
        b += person(x, y, s, cols[i % len(cols)], hat=None, hair=r.choice(["#6a3f24", "#b0804a", "#3a2a2a", "#d8a860"]), mood=mood, lh=(-60, -150), rh=(60, -150), legs=True)
    return b


def cap_small(x, y, s=1.0, col="#8a5a3a"):
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M-40 0 Q-38 -46 0 -46 Q38 -46 40 0 Z" fill="{col}"/><ellipse cx="0" cy="0" rx="48" ry="9" fill="{col}"/></g>'


# ---------------------------------------------------------------------------------------------------------------- the pictures
@art("1_cap", "Filipok holds his little cap by the door of his house; his mother, in a red kerchief, gently stops him with her hand while the other children walk off toward the school on the hill",
     [[.45, .6], [.6, .6], [.88, .55]], "leaves")
def a1():
    r = R(1); b = sun(1380, 150, 70) + cloud(260, 150, 1.2) + cloud(820, 110, .9) + hills(660, "#b8dc7a", "#98c868", "#d0e8a0")
    b += church(1420, 560, .75) + tree(1560, 700, 300, "#e8843a") + tree(120, 720, 420, "#f0b040") + izba(80, 790, 520, 260)
    b += road(760) + flowers(r, 14, 700, 1500, 800, 890, ("#ffd36b", "#fff", "#ff9c8c"))
    for i, (x, y, s) in enumerate(((1040, 700, .38), (1110, 690, .34), (1180, 703, .4), (1260, 692, .33))):
        b += person(x, y, s, ["#e0364a", "#4a8fd0", "#6cbf72", "#e0a020"][i], hat="cap" if i % 2 else None, hair="#6a3f24", flip=1, lh=(-40, -90), rh=(40, -90))
    b += person(660, 850, 1.1, "#e0364a", skirt=True, hat="kerchief", hat_col="#fff3d8", lh=(-60, -90), rh=(110, -190), mood="smile")
    b += person(850, 860, .8, "#4a8fd0", hat="cap", hat_col="#8a5a3a", mood="sad", lh=(-50, -90), rh=(40, -110), hold=cap_small(40, -110, .8) if False else "")
    b += sparkles(r, 8, 600, 1100, 150, 500, "#fff6c0", 14)
    return svg(b, *SKY)


@art("2_stove", "Grandmother sleeps on top of the big warm stove; Filipok, in his father's big cap that slips over his eyes, tiptoes across the room with a finger on his lips",
     [[.2, .35], [.6, .65], [.85, .4]], "flicker")
def a2():
    r = R(2); b = A.room("#ffe9c9", "#d99a5e", 700, True, 1120)
    b += f'<rect x="60" y="300" width="460" height="420" rx="24" fill="#fff6ea" stroke="#e0d0b8" stroke-width="8"/><path d="M130 720 V560 Q130 500 210 500 Q290 500 290 560 V720 Z" fill="#8a4a3a"/><rect x="40" y="260" width="500" height="60" rx="20" fill="#e8c890"/>'
    b += f'<path d="M80 270 Q200 190 460 262 L460 300 H80 Z" fill="#c8523a"/>' + f'<g transform="translate(505 246) rotate(-90)">' + person(0, 0, .85, "#a8a8b8", skirt=True, hat="kerchief", hat_col="#b8b8c8", mood="sleep", lh=(-60, -60), rh=(60, -60), legs=False) + '</g>'
    b += f'<path d="M370 200 Q430 184 500 204 L500 262 H370 Z" fill="#b78cff" opacity=".9"/>'
    b += f'<text x="330" y="150" font-family="Georgia, serif" font-size="70" font-style="italic" fill="#8a6a9a">Z z z</text>'
    b += f'<rect x="760" y="520" width="360" height="26" rx="8" fill="#c8864a"/><rect x="790" y="546" width="24" height="154" fill="#a8683a"/><rect x="1066" y="546" width="24" height="154" fill="#a8683a"/>'
    b += f'<ellipse cx="900" cy="500" rx="60" ry="28" fill="#fff"/><path d="M880 500 Q900 470 920 500" stroke="#c8a070" stroke-width="5" fill="none"/>'
    b += person(1180, 880, 1.2, "#4a8fd0", hat="bigcap", hat_col="#8a5a3a", mood="smile", lh=(-70, -100), rh=(-50, -230), flip=-1)
    b += f'<path d="M1290 780 L1250 740" stroke="#fff" stroke-width="0"/>' + f'<text x="760" y="440" font-family="Georgia, serif" font-size="52" font-style="italic" fill="#c8864a">shh...</text>'
    b += glow(1280, 260, 300, .4) + flowers(r, 0, 0, 0, 0, 0)
    return svg(b, "#ffe9c9", "#ffe9c9")


@art("3_street", "Filipok walks down his own village street in his big cap, with two friendly dogs trotting beside him; the church and school stand on the hill, and two strange dogs peep out from a gate far ahead",
     [[.35, .6], [.6, .6], [.92, .55]], "leaves")
def a3():
    r = R(3); b = sun(1320, 140, 64) + cloud(300, 130, 1.1) + hills(640, "#b8dc7a", "#98c868", "#d0e8a0") + church(1180, 560, .8)
    b += tree(120, 720, 440, "#f0b040") + tree(520, 690, 340, "#e8843a") + tree(1500, 720, 400, "#e0c048")
    b += izba(380, 700, 360, 190, .8) + fence(820, 1500, 740) + road(780)
    b += dog(1340, 760, .5, "#8a8a98", "#d8d8e0", -1, "sheepish") + dog(1460, 770, .45, "#6a5040", "#d8b890", -1, "sheepish")
    b += dog(480, 880, .62, "#d8a060", "#fff", 1, "happy") + dog(380, 890, .5, "#a07040", "#f0e0c8", 1, "happy")
    b += person(760, 870, 1.0, "#4a8fd0", hat="bigcap", hat_col="#8a5a3a", mood="smile", lh=(-60, -80), rh=(70, -110))
    b += flowers(r, 8, 900, 1560, 850, 890, ("#ffd36b", "#fff", "#ff9c8c"))
    return svg(b, *SKY)


@art("4_chase", "Filipok runs along the road, his cap flying, with Zhuchka and the big dog Volchok bounding after him with their tongues out",
     [[.5, .6], [.78, .6], [.3, .6]], "leaves")
def a4():
    r = R(4); b = sun(1380, 140, 64) + cloud(380, 150, 1.0) + hills(620, "#b8dc7a", "#98c868", "#d0e8a0")
    b += tree(1500, 700, 440, "#e8843a") + tree(1200, 680, 300, "#e0c048") + izba(100, 680, 380, 190, .9) + fence(560, 1000, 720) + road(780)
    b += "".join(f'<ellipse cx="{x}" cy="{y}" rx="{w}" ry="{w*.5}" fill="#fff" opacity=".6"/>' for x, y, w in ((300, 850, 40), (240, 880, 26), (380, 880, 22)))
    b += dog(240, 880, 1.15, "#8a8a98", "#d8d8e0", 1, "bark", False) + dog(560, 870, .7, "#d8a060", "#fff", 1, "bark", True)
    b += f'<g transform="rotate(9 1000 880)">' + person(1000, 880, 1.15, "#4a8fd0", hat="bigcap", hat_col="#8a5a3a", mood="open", lh=(-90, -150), rh=(80, -170)) + '</g>'
    b += "".join(f'<path d="M{x} {y} h-90" stroke="#fff" stroke-width="8" stroke-linecap="round" opacity=".7"/>' for x, y in ((1260, 800), (1300, 850), (1240, 880)))
    return svg(b, *SKY)


@art("5_man", "A kind man with a beard stands with his hand out and shoos the two dogs away, who slink off looking sheepish; Filipok gathers up his coat to run",
     [[.3, .6], [.62, .55], [.9, .6]], "leaves")
def a5():
    r = R(5); b = sun(1320, 150, 64) + cloud(900, 130, 1.1) + hills(640, "#b8dc7a", "#98c868", "#d0e8a0")
    b += tree(1500, 720, 420, "#e0c048") + tree(760, 680, 300, "#f0b040") + izba(1000, 700, 380, 200, .9) + fence(40, 520, 720) + road(780)
    b += dog(160, 860, .85, "#8a8a98", "#d8d8e0", -1, "sheepish", False) + dog(330, 850, .55, "#d8a060", "#fff", -1, "sheepish", False)
    b += person(620, 880, 1.2, "#6a9a5a", hat="fur", hat_col="#7a5a3a", beard="#b89060", hair="#7a5a3a", mood="smile", lh=(-80, -190), rh=(-100, -120), flip=1)
    b += person(1050, 885, .8, "#4a8fd0", hat="bigcap", hat_col="#8a5a3a", mood="open", lh=(-40, -60), rh=(40, -60), flip=-1)
    b += f'<text x="760" y="430" font-family="Georgia, serif" font-size="64" font-style="italic" fill="#8a5a3a">Shoo!</text>'
    return svg(b, *SKY)


@art("6_door", "Filipok stands in front of the school porch holding his cap tight, too shy to go in; he imagines the teacher and the dogs, and a woman with a bucket speaks kindly to him",
     [[.4, .6], [.72, .55], [.15, .5]], "leaves")
def a6():
    r = R(6); b = sun(1400, 130, 60) + cloud(300, 120, 1.0) + hills(620, "#b8dc7a", "#98c868", "#d0e8a0") + church(130, 590, .7)
    b += tree(1540, 700, 400, "#e8843a") + school(380, 760, 760, 270) + road(800, "#e8c890")
    b += bubble(360, 280, 330, 230, (140, 140)) + person(300, 400, .42, "#2a2a3a", hat=None, hair="#7a5a3a", beard="#b89060", mood="sad", scarf="#e0364a", lh=(-60, -60), rh=(60, -60))
    b += dog(450, 400, .38, "#8a8a98", "#d8d8e0", 1, "bark")
    b += person(780, 880, 1.05, "#4a8fd0", hat="bigcap", hat_col="#8a5a3a", mood="sad", lh=(-30, -100), rh=(30, -100))
    b += person(1330, 880, 1.1, "#6a8ad8", skirt=True, hat="kerchief", hat_col="#e0a020", mood="smile", lh=(-80, -50), rh=(100, -120),
                hold='<path d="M-100 -50 h-60 l8 60 h44 z" fill="#b8c0c8"/><path d="M-160 -50 Q-130 -90 -100 -50" stroke="#6a7078" stroke-width="5" fill="none"/>')
    return svg(b, *SKY)


@art("7_classroom", "The school is full of children, all talking at once, and the teacher in a red scarf walks among them; little Filipok peeks in through the door holding his cap",
     [[.15, .6], [.5, .5], [.8, .6]], "flicker")
def a7():
    r = R(7); b = school_room() + f'<rect x="20" y="360" width="190" height="330" rx="10" fill="#c8864a"/><rect x="48" y="390" width="134" height="300" fill="#fff0d4"/>'
    b += person(120, 700, .7, "#4a8fd0", hat="bigcap", hat_col="#8a5a3a", mood="sad", lh=(-30, -90), rh=(30, -90))
    b += person(800, 850, 1.15, "#3a3a52", hat=None, hair="#7a5a3a", beard="#b89060", scarf="#e0364a", mood="smile", lh=(-80, -110), rh=(90, -120))
    for x, y, s, c, mo in ((450, 770, .8, "#e0a020", "open"), (1130, 780, .8, "#6cbf72", "open"), (1330, 760, .75, "#b78cff", "smile"), (620, 760, .72, "#e0364a", "open"), (1480, 800, .85, "#2fa5a0", "open")):
        b += person(x, y, s, c, hair=r.choice(["#6a3f24", "#b0804a", "#3a2a2a"]), mood=mo, lh=(-70, -190), rh=(70, -150))
    b += desks(780, 3) + "".join(f'<text x="{x}" y="{y}" font-family="Georgia, serif" font-size="46" fill="#8a6a9a" opacity=".8">{t}</text>' for x, y, t in ((300, 200, "&#9834;"), (980, 330, "!"), (620, 330, "?")))
    return svg(b, "#fff0d4", "#fff0d4")


@art("8_teacher", "Filipok stands in the doorway with tears on his cheeks, too frightened to speak; the teacher in the red scarf bends down and gently strokes his head",
     [[.58, .55], [.78, .4], [.2, .6]], "flicker")
def a8():
    r = R(8); b = school_room()
    b += person(250, 800, .85, "#e0a020", hair="#6a3f24", mood="smile", lh=(-70, -190), rh=(60, -130)) + person(560, 790, .75, "#6cbf72", hair="#3a2a2a", mood="smile", lh=(-60, -150), rh=(70, -190)) + person(1500, 810, .85, "#b78cff", hair="#3a2a2a", mood="smile", lh=(-60, -150), rh=(70, -190))
    b += person(880, 890, 1.15, "#4a8fd0", hat="bigcap", hat_col="#8a5a3a", mood="sad", lh=(-50, -110), rh=(30, -70))
    b += f'<g transform="translate(1260 890) rotate(-8)">' + person(0, 0, 1.3, "#3a3a52", hat=None, hair="#7a5a3a", beard="#b89060", scarf="#e0364a", mood="smile", lh=(120, -240), rh=(60, -100), flip=-1) + '</g>'
    b += f'<path d="M880 650 q-8 30 0 44" stroke="#7ac0ee" stroke-width="9" fill="none" stroke-linecap="round"/>' + sparkles(r, 6, 900, 1300, 160, 500, "#fff6c0", 16)
    return svg(b, "#fff0d4", "#fff0d4")


@art("9_bench", "Filipok sits on the bench next to his big brother Kostyushka, while the children point and the kind teacher promises to ask his mother to let him come to school",
     [[.35, .55], [.62, .5], [.88, .5]], "flicker")
def a9():
    r = R(9); b = school_room(y=600)
    b += person(1430, 780, .8, "#e0a020", hair="#6a3f24", mood="smile", lh=(-70, -190), rh=(-30, -80)) + person(260, 790, .8, "#b78cff", hair="#3a2a2a", mood="open", lh=(-60, -80), rh=(80, -200))
    b += person(1180, 880, 1.2, "#3a3a52", hat=None, hair="#7a5a3a", beard="#b89060", scarf="#e0364a", mood="smile", lh=(-70, -110), rh=(-30, -120), flip=-1)
    b += person(520, 820, 1.0, "#4a8fd0", hair="#3a2a2a", mood="smile", lh=(-30, -50), rh=(40, -50)) + person(750, 830, .8, "#e0364a", hat="bigcap", hat_col="#8a5a3a", mood="smile", lh=(-30, -50), rh=(40, -50))
    b += f'<rect x="300" y="740" width="680" height="34" rx="10" fill="#c8864a"/><rect x="330" y="774" width="28" height="120" fill="#a8683a"/><rect x="920" y="774" width="28" height="120" fill="#a8683a"/>'
    b += f'<rect x="300" y="850" width="680" height="26" rx="8" fill="#b8723a"/>'
    return svg(b, "#fff0d4", "#fff0d4")


@art("10_letters", "At the blackboard the teacher shows Filipok the letters; Filipok points and reads his own name out loud syllable by syllable while the children laugh kindly",
     [[.3, .4], [.62, .55], [.88, .6]], "flicker")
def a10():
    r = R(10); b = school_room(board=False)
    b += f'<rect x="60" y="120" width="640" height="400" rx="14" fill="#3f6a56" stroke="#c8864a" stroke-width="16"/>'
    b += f'<text x="380" y="330" text-anchor="middle" font-family="Georgia, serif" font-weight="bold" font-size="84" fill="#fff">ФИ-ЛИ-ПОК</text><path d="M130 370 H630" stroke="#fff" stroke-width="5" opacity=".5"/><text x="130" y="460" font-family="Georgia, serif" font-size="56" fill="#ffe08a">А  Б  В  Г  Д</text>'
    b += person(960, 880, 1.2, "#3a3a52", hat=None, hair="#7a5a3a", beard="#b89060", scarf="#e0364a", mood="smile", lh=(-90, -80), rh=(-120, -240), flip=-1)
    b += person(520, 890, 1.05, "#4a8fd0", hat="bigcap", hat_col="#8a5a3a", mood="open", lh=(-40, -90), rh=(-70, -240))
    for x, y, s, c in ((1240, 790, .8, "#e0a020"), (1400, 780, .8, "#6cbf72"), (1530, 800, .7, "#b78cff")):
        b += person(x, y, s, c, hair=r.choice(["#6a3f24", "#b0804a", "#3a2a2a"]), mood="open", lh=(-70, -190), rh=(70, -150))
    b += desks(790, 3) + sparkles(r, 10, 900, 1500, 120, 420, "#ffd36b", 14)
    return svg(b, "#fff0d4", "#fff0d4")


@art("11_boast", "Filipok puffs out his chest and proudly says he is a clever boy, while the smiling teacher laughs and shakes one finger, and the children giggle",
     [[.4, .55], [.7, .45], [.12, .6]], "flicker")
def a11():
    r = R(11); b = school_room()
    b += person(1380, 800, .85, "#e0a020", hair="#6a3f24", mood="smile", lh=(-70, -190), rh=(60, -150)) + person(1530, 800, .75, "#6cbf72", hair="#3a2a2a", mood="smile", lh=(-60, -150), rh=(70, -190))
    b += person(300, 800, .85, "#b78cff", hair="#3a2a2a", mood="smile", lh=(-60, -160), rh=(70, -190))
    b += person(560, 890, 1.2, "#4a8fd0", hat="bigcap", hat_col="#8a5a3a", mood="smile", lh=(-120, -160), rh=(120, -160))
    b += person(1000, 890, 1.2, "#3a3a52", hat=None, hair="#7a5a3a", beard="#b89060", scarf="#e0364a", mood="open", lh=(-60, -110), rh=(-70, -300), flip=-1)
    b += sparkles(r, 14, 380, 760, 160, 520, "#ffd36b", 18) + desks(790, 1)
    return svg(b, "#fff0d4", "#fff0d4")


@art("12_together", "On a sunny autumn morning Filipok walks to school with the other children, all in a happy row with their bags; he holds his brother's hand, and the school stands ahead",
     [[.45, .6], [.75, .55], [.15, .6]], "leaves")
def a12():
    r = R(12); b = sun(1380, 140, 70) + cloud(300, 130, 1.1) + cloud(900, 90, .8) + hills(640, "#b8dc7a", "#98c868", "#d0e8a0") + church(1500, 600, .7)
    b += school(1000, 650, 420, 170) + tree(110, 720, 460, "#f0b040") + road(780)
    cols = ["#e0364a", "#6cbf72", "#e0a020", "#b78cff"]
    for i, x in enumerate((330, 520, 1060, 1230)):
        b += person(x, 840 + (i % 2) * 20, .85, cols[i % 4], hat="cap" if i % 2 else None, hat_col="#8a5a3a", hair=r.choice(["#6a3f24", "#b0804a"]), mood="smile", lh=(-60, -110), rh=(60, -110))
    b += person(720, 880, 1.05, "#4a8fd0", hair="#3a2a2a", mood="smile", lh=(-60, -100), rh=(60, -80)) + person(870, 880, .85, "#e0364a", hat="bigcap", hat_col="#8a5a3a", mood="smile", lh=(-60, -80), rh=(-40, -100))
    b += dog(1420, 880, .5, "#d8a060", "#fff", -1, "happy") + flowers(r, 14, 40, 1560, 840, 890, ("#ffd36b", "#fff", "#ff9c8c"))
    return svg(b, *SKY)


def cover(ru=False):
    r = R(99); b = sparkles(r, 40, 0, 3000, 40, 1700, "#fff6c0", 40) + glow(1500, 1500, 1100, .5)
    b += f'<path d="M0 2200 Q600 2060 1200 2160 T3000 2120 V3000 H0 Z" fill="#b8dc7a"/><path d="M0 2500 Q900 2380 1700 2500 T3000 2440 V3000 H0 Z" fill="#98c868"/>'
    b += f'<g transform="translate(2300 2330) scale(2.2)">{church(0, 0, 1.0)}</g>'
    b += "".join(tree(x, 2300 + r.randint(0, 80), r.randint(700, 900), c) for x, c in ((260, "#f0b040"), (560, "#e8843a"), (2760, "#e0c048")))
    b += f'<g transform="translate(1250 2900) scale(3.6)">{person(0, 0, 1.0, "#4a8fd0", hat="bigcap", hat_col="#8a5a3a", mood="smile", lh=(-60, -90), rh=(60, -100))}</g>'
    b += f'<g transform="translate(1900 2930) scale(3.4)">{dog(0, 0, .8, "#d8a060", "#fff", -1, "happy")}</g>'
    b += "".join(f'<path d="M{x} {y} q30 -40 70 -10 q-20 30 -70 10 Z" fill="{c}" opacity=".9"/>' for x, y, c in ((500, 700, "#f0b040"), (2500, 800, "#e8843a"), (900, 1000, "#e0c048"), (2200, 1200, "#d86a3a")))
    T = ("ЛЕВ ТОЛСТОЙ", "Филипок") if ru else ("LEO TOLSTOY", "Filipok")
    b += (f'<text x="1500" y="430" text-anchor="middle" font-family="Georgia, serif" font-size="100" letter-spacing="30" fill="#7a4a2a">{T[0]}</text>'
          f'<text x="1500" y="800" text-anchor="middle" font-family="Georgia, serif" font-weight="bold" font-size="330" fill="#b0243a">{T[1]}</text>'
          f'<rect x="1200" y="920" width="600" height="10" rx="5" fill="#e0a020"/>')
    return svg(b, "#ffe6c0", "#fff6e0", 3000, 3000)


FILES = {n: v[0] for n, v in REG.items()}
FILES.update({"cover": cover, "cover_ru": lambda: cover(True)})
if __name__ == "__main__":
    for n, fn in FILES.items():
        open(f"{OUT}/{n}.svg", "w", encoding="utf-8").write(fn()); print("wrote", n)
