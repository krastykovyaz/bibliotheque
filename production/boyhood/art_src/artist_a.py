"""Boyhood, chapters I-XIII (artist a). Run from the book folder: python3 art_src/artist_a.py"""
import json, math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *

META = {}


def save(ch, name, alt, alt_ru, body, defs=""):
    open(f"{OUT}/{name}.svg", "w").write(svg(body, defs))
    META[ch] = {"art": name, "alt": alt, "alt_ru": alt_ru}


# ---- own helpers
def line(pts, col, w=14):
    return f'<polyline points="{" ".join(f"{x},{y}" for x, y in pts)}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'


def hand(x, y, r=7): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{SKIN}"/>'


def head(x, y, hair, r=15, hat=None, look=0):
    g = f'<circle cx="{x}" cy="{y}" r="{r}" fill="{SKIN}"/>'
    g += f'<path d="M{x-16} {y-2} Q{x-14} {y-20} {x} {y-20} Q{x+16} {y-20} {x+16} {y-2} Q{x+8} {y-10} {x} {y-8} Q{x-8} {y-10} {x-16} {y-2}Z" fill="{hair}"/>'
    g += "".join(f'<circle cx="{x+dx+look}" cy="{y+1}" r="1.7" fill="{INK}"/>' for dx in (-5, 5))
    if hat == "cap": g += f'<path d="M{x-15} {y-10} Q{x} {y-34} {x+15} {y-10} L{x+16} {y-6} L{x-16} {y-6}Z" fill="{CAP}"/>'
    return g


def man(x, y, s, coat, hair, pants="#3a3a46", flip=1, hat=None, arms=None, dress=False, lean=0, look=2, extra="", under=""):
    """standing figure like fig() (feet at x,y; same proportions) with free arms: arms=[[pts],[pts]] in local units"""
    s *= 1.3
    g = f'<g transform="translate({x} {y}) scale({s*flip} {s})">' + under
    if dress: g += f'<path d="M-22 -70 L-40 0 L40 0 L22 -70 Z" fill="{coat}"/>'
    else: g += f'<rect x="-16" y="-56" width="13" height="56" fill="{pants}"/><rect x="3" y="-56" width="13" height="56" fill="{pants}"/><rect x="-18" y="-6" width="17" height="6" fill="#1a1410"/><rect x="2" y="-6" width="17" height="6" fill="#1a1410"/>'
    g += f'<g transform="rotate({lean} 0 -62)"><path d="M-24 -62 L-20 -118 Q0 -128 20 -118 L24 -62 Z" fill="{coat}"/>'
    if not dress: g += f'<path d="M-24 -62 L-28 -42 L28 -42 L24 -62 Z" fill="{coat}"/>'
    g += head(0, -138, hair, hat=hat, look=look)
    for a in (arms if arms is not None else [[(-18, -112), (-27, -88), (-25, -64)], [(18, -112), (27, -88), (25, -64)]]):
        g += line(a, coat, 11) + line(a[-2:], "#00000022", 11) + hand(*a[-1])
    return g + extra + '</g></g>'


def seated(x, y, s, coat, hair, pants="#3a3a46", flip=1, hat=None, arms=None, dress=False, look=3, extra="", lean=0):
    """sitting figure facing +x; (x,y) = seat point (under the hips)"""
    s *= 1.3
    g = f'<g transform="translate({x} {y}) scale({s*flip} {s})">'
    if dress: g += f'<path d="M-22 -14 L36 -12 Q48 -8 50 4 L58 52 L4 52 L0 6 L-24 4Z" fill="{coat}"/>'
    else: g += line([(-4, -4), (38, -4), (40, 46)], pants, 15) + f'<rect x="33" y="44" width="23" height="8" fill="#1a1410"/>'
    g += f'<g transform="rotate({lean})"><path d="M-22 2 L-18 -58 Q0 -68 18 -58 L20 2 Z" fill="{coat}"/>' + head(0, -78, hair, hat=hat, look=look)
    for a in (arms if arms is not None else [[(8, -50), (14, -24), (34, -12)]]):
        g += line(a, coat, 11) + line(a[-2:], "#00000022", 11) + hand(*a[-1])
    return g + extra + '</g></g>'


BOY = dict(coat="#7a9a5a", hair="#8a6a40", pants="#5a5248")
VOL = dict(coat="#4a6a8a", hair="#4a3524", pants="#4a4248")
KARL = dict(coat=BLUE, hair="#c9c4bc", pants="#4a4a56", hat="cap")
PAPA = dict(coat=BROWN, hair="#3a2a20", pants="#4a3a30")
MIMI = dict(coat="#7a8a76", hair="#5a4638", dress=True)
LYUB = dict(coat="#d9a0a0", hair="#5a3a24", dress=True)
KAT = dict(coat="#9cc4dc", hair="#e0c070", dress=True)
SONYA = dict(coat="#f2e6d0", hair="#b08040", dress=True)
SER = dict(coat="#6a3a42", hair="#2a1a14", pants="#3a3236")
MASHA = dict(coat="#9a4a3a", hair="#a9845a", dress=True)


def granny(x, y, s=1.0, tilt=0):
    """old lady in an armchair, lace cap, dark violet dress; (x,y) = floor under the chair"""
    g = f'<g transform="translate({x} {y}) scale({s})">' + armchair(0, 0, 1.9, "#8a5a3a")
    g += '<path d="M-70 0 Q-60 -150 -34 -150 Q-44 -240 0 -250 Q44 -240 34 -150 Q64 -140 76 0Z" fill="#43305a"/>'
    g += f'<g transform="rotate({tilt} 0 -240)">'
    g += f'<circle cx="0" cy="-275" r="30" fill="{SKIN}"/><path d="M-36 -268 Q-44 -318 0 -318 Q44 -318 36 -268 Q28 -300 0 -296 Q-28 -300 -36 -268Z" fill="#f6f1e6"/>'
    g += "".join(f'<circle cx="{dx}" cy="-274" r="3" fill="{INK}"/>' for dx in (-10, 10))
    g += '<path d="M-18 -246 L0 -218 L18 -246Z" fill="#f6f1e6"/><path d="M-9 -258 Q0 -262 9 -258" stroke="#8a5a4a" stroke-width="3" fill="none"/>'
    return g + '</g></g>'


def wheel(x, y, r, col="#c9a040"):
    g = f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="{col}" stroke-width="9"/>'
    for k in range(8):
        a = k * math.pi / 4
        g += line([(x, y), (x + r * math.cos(a), y + r * math.sin(a))], col, 4)
    return g + f'<circle cx="{x}" cy="{y}" r="10" fill="{col}"/>'


def team(x, y, s=1.0):
    """four horses abreast/staggered, facing right"""
    return (horse(x + 50, y - 40, s * .92, "#5a3a26") + horse(x + 120, y - 30, s * .92, "#8a5a38") +
            horse(x, y, s, "#2f2a28") + horse(x + 85, y + 10, s, "#7a4a2c"))


def britzka(x, y, s=1.0, people=True, hood=True):
    """open travelling carriage, facing right; (x,y) = ground under the middle"""
    g = f'<g transform="translate({x} {y}) scale({s})">'
    if hood: g += '<path d="M-170 -130 Q-190 -300 -50 -285 L-40 -262 Q-140 -262 -130 -130Z" fill="#2a2622"/>'
    if people:
        g += man(-95, -55, .85, **VOL, look=3) + man(-20, -55, .75, **BOY, look=3)
        g += coachman(95, -140, .9)
    g += '<path d="M-175 -150 L60 -140 L76 -112 L110 -112 L160 -122 L160 -60 L-150 -60 Q-178 -90 -175 -150Z" fill="#5a4030"/><path d="M-165 -138 L55 -128" stroke="#c9a040" stroke-width="5"/>'
    g += '<rect x="68" y="-140" width="70" height="30" fill="#4a3426"/><rect x="-190" y="-62" width="370" height="14" fill="#2a2018"/>'
    g += wheel(-115, -50, 62) + wheel(120, -46, 56)
    return g + '</g>'


def karet(x, y, s=1.0, faces=True):
    g = f'<g transform="translate({x} {y}) scale({s})">'
    g += '<rect x="-150" y="-240" width="270" height="175" rx="34" fill="#34508a"/><rect x="-130" y="-275" width="230" height="36" rx="8" fill="#7a5a3a"/><rect x="-60" y="-300" width="100" height="28" rx="6" fill="#5a4030"/>'
    for wx, c in ((-115, "#d9a0a0"), (0, "#9cc4dc")):
        g += f'<rect x="{wx}" y="-215" width="90" height="70" rx="6" fill="#bcd4e8"/>'
        if faces: g += f'<path d="M{wx+18} -145 Q{wx+45} -178 {wx+72} -145Z" fill="{c}"/>' + head(wx + 45, -180, "#e0c070" if c == "#9cc4dc" else "#5a3a24")
    g += '<rect x="-175" y="-68" width="345" height="14" fill="#2a2018"/>' + wheel(-105, -55, 65) + wheel(95, -48, 58)
    return g + '</g>'


def coachman(x, y, s):
    """seated on the box, facing right; (x,y) = seat"""
    return seated(x, y, s, "#8a6a42", "#8a5a30", pants="#4a3a30", look=4, arms=[[(8, -50), (26, -30), (48, -34)]],
                  extra='<rect x="-19" y="-108" width="38" height="18" fill="#3a2a20"/><rect x="-25" y="-93" width="50" height="6" fill="#3a2a20"/><path d="M-12 -70 Q0 -48 12 -70Z" fill="#8a5a30"/>')


# ---- I
def c01():
    d, b = sky("#9cc0e0", "#f8e2b8"); r = R(1)
    b += '<circle cx="1330" cy="240" r="70" fill="#fff0c0"/>' + clouds(r, 4, 200)
    b += '<path d="M0 520 Q400 470 800 510 T1600 500 V900 H0Z" fill="#8aa856"/><rect y="600" width="1600" height="300" fill="#9ab05c"/>'
    # house porch
    b += '<rect x="0" y="250" width="330" height="370" fill="#efdfb4"/><path d="M-20 260 L150 150 L360 260Z" fill="#8a4a38"/>' + win(40, 320, 80, 120, False) + win(180, 320, 80, 120, False)
    b += '<rect x="90" y="575" width="300" height="24" fill="#c9b58a"/><rect x="110" y="599" width="310" height="24" fill="#b8a478"/><rect x="340" y="300" width="18" height="275" fill="#f6efdc"/><rect x="230" y="280" width="150" height="24" fill="#f6efdc"/>'
    for i, (x, h) in enumerate(((520, 190), (640, 170), (750, 150), (1240, 200), (1420, 260))):
        b += birch(x, 545 + (i > 2) * 30, h)
    b += '<path d="M330 640 Q700 600 1100 640 T1600 620 V900 H380Z" fill="#cda972"/>'
    b += man(285, 576, 1.0, **PAPA, arms=[[(-18, -112), (-27, -88), (-25, -64)], [(18, -112), (44, -100), (50, -128)]], look=4)
    b += horse(760, 660, .7, "#5a3a26") + horse(800, 672, .72, "#8a5a38") + karet(580, 690, .85)
    b += team(1210, 850, 1.0) + britzka(820, 862, 1.15)
    b += line([(1005, 690), (1180, 735), (1300, 700)], "#3a2a1a", 4)
    b += birch(30, 915, 520, -6) + birch(1545, 905, 600, -12)
    save("I", "01a_two_carriages", "Two travelling carriages leave the Petrovskoye house along the birch avenue while Papa makes the sign of the cross from the porch.",
         "Два экипажа уезжают из петровского дома по берёзовой аллее, а папа с крыльца крестит их на дорогу.", b, d)


# ---- II
def c02():
    d, b = sky("#2e2a48", "#8a7a92"); r = R(2)
    b += "".join(f'<ellipse cx="{x}" cy="{y}" rx="{w}" ry="{w*.34}" fill="{c}"/>' for x, y, w, c in ((200, 80, 330, "#2a2440"), (700, 40, 420, "#332c4c"), (1200, 100, 360, "#2a2440"), (1520, 60, 260, "#3a3252")))
    b += '<path d="M1180 130 L1080 300 L1150 300 L1040 500 L1240 260 L1160 260 L1260 140Z" fill="#fff3b0"/>' + glow(1150, 300, 330, .12)
    b += '<path d="M0 500 Q400 440 800 500 T1600 480 V900 H0Z" fill="#4a5a44"/>'
    for x in (90, 180, 280, 1420, 1520):
        b += birch(x, 570, r.randint(260, 340), -34, "#6a7a52")
    b += '<path d="M0 760 Q500 720 800 800 T1600 790 V900 H0Z" fill="#4a5870"/>'
    b += '<rect x="0" y="650" width="1600" height="42" fill="#8a6440"/>' + "".join(f'<rect x="{x}" y="650" width="4" height="42" fill="#5a3f28"/>' for x in range(0, 1600, 46))
    b += "".join(f'<rect x="{x}" y="692" width="26" height="160" fill="#5a3f28"/>' for x in (120, 500, 880, 1260))
    b += team(830, 655, .95) + britzka(430, 662, 1.0)
    b += line([(605, 510), (790, 545), (900, 505)], "#2a1a10", 4)
    # beggar rising at the side of the bridge
    b += '<path d="M-20 900 L-20 770 Q160 740 330 800 Q400 850 420 900Z" fill="#4a5a44"/>'
    b += man(150, 800, 1.55, "#a39a84", "#8a7a62", pants="#6a6252", lean=20, look=4,
             arms=[[(-18, -112), (-24, -90), (-6, -84)], [(18, -112), (42, -104), (60, -106)]],
             extra='<path d="M-16 -80 l8 -10 l8 10 M4 -96 l10 8" stroke="#6a6250" stroke-width="3" fill="none"/>')
    b += "".join(f'<path d="M{x} {y} l-18 46" stroke="#cfe0f4" stroke-width="3" opacity=".5"/>' for x, y in ((r.randint(0, 1700), r.randint(0, 860)) for _ in range(420)))
    save("II", "02a_thunderstorm_bridge", "In a violent thunderstorm the carriage halts on a plank bridge as a ragged beggar comes up to it, bowing for alms.",
         "В сильную грозу бричка останавливается на дощатом мосту, и к ней, кланяясь, подходит нищий в лохмотьях.", b, d)


# ---- III
def c03():
    d, b = sky("#a8c8e4", "#f6dfb4"); r = R(3)
    b += clouds(r, 5, 190) + '<path d="M0 470 Q300 420 700 465 T1600 450 V900 H0Z" fill="#8fae62"/><path d="M0 560 Q500 520 1600 570 V900 H0Z" fill="#c2b266"/>'
    b += '<rect x="1240" y="410" width="120" height="70" fill="#efe3d0"/><path d="M1225 415 L1300 360 L1375 415Z" fill="#8a4a38"/><rect x="1390" y="370" width="30" height="110" fill="#efe3d0"/><path d="M1385 372 L1405 330 L1425 372Z" fill="#4f7a3a"/>'
    b += birch(130, 620, 330) + birch(1500, 640, 380)
    # the britzka seen close
    b += '<path d="M290 560 Q240 190 560 190 L600 240 Q380 250 380 560Z" fill="#2a2622"/>'
    b += '<rect x="360" y="380" width="760" height="250" fill="#6a4a34"/><rect x="380" y="400" width="720" height="80" fill="#8a6a52"/>'
    b += seated(540, 545, 1.9, **KAT, lean=8, arms=[[(8, -50), (16, -24), (32, -16)]], look=1,
                extra='<path d="M-15 -82 Q-30 -40 -18 -26 Q-10 -46 -8 -70Z" fill="#e0c070"/>')
    b += seated(830, 545, 2.0, **BOY, flip=-1, arms=[[(8, -50), (26, -30), (40, -42)]], look=4)
    b += horse(1420, 800, 1.15, "#7a4a2c") + line([(1150, 690), (1340, 680)], "#3a2a1a", 14)
    b += coachman(1140, 530, 1.5) + '<rect x="1095" y="525" width="120" height="60" fill="#4a3426"/>'
    b += '<path d="M330 500 L1150 490 L1215 540 L1190 720 L390 720 Q320 650 330 500Z" fill="#5a4030"/><path d="M350 535 L1190 528" stroke="#c9a040" stroke-width="7"/>'
    b += '<path d="M0 800 Q600 775 1600 810 V900 H0Z" fill="#cda972"/>'
    b += wheel(470, 720, 120) + wheel(1090, 725, 112)
    b += line([(1150, 500), (1290, 560), (1500, 640)], "#3a2a1a", 4)
    save("III", "03a_katenka_in_the_britzka", "Riding in the carriage, Nikolenka talks with a pensive Katenka, who gazes down at the dusty road.",
         "В бричке Николенька разговаривает с задумчивой Катенькой, которая грустно смотрит на убегающую дорогу.", b, d)


# ---- IV
def c04():
    d, b = sky("#e2d0b0", "#d8c098"); b = walls("#c9b48a", "#8a6444", 660)
    b += window(1180, 130, 250, 390, "#cddcea", False, "#6a4a6a") + beam(1190, 140, 230, 620, -.6, .18)
    b += f'<rect x="120" y="150" width="150" height="190" fill="#c9a040"/><rect x="135" y="165" width="120" height="160" fill="#5a4a42"/>' + head(195, 245, "#4a3020", 30) + '<path d="M150 325 Q195 260 240 325Z" fill="#efe3d0"/>'
    b += '<ellipse cx="740" cy="790" rx="520" ry="80" fill="#8a3a3a" opacity=".55"/>'
    b += granny(640, 760, 1.35, tilt=32)
    b += man(775, 778, 1.3, **LYUB, flip=-1, lean=20, look=3, arms=[[(10, -112), (34, -108), (50, -122)]])
    b += line([(652, 455), (690, 545), (760, 525)], "#43305a", 30) + hand(764, 524, 13)
    b += man(1040, 790, 1.45, **BOY, flip=-1) + man(1190, 780, 1.6, **VOL, flip=-1) + man(380, 770, 1.55, **PAPA, look=4)
    save("IV", "04a_grandmother_in_moscow", "At the first meeting in Moscow, Grandmother in her armchair bends weeping to Lyubochka's head while the boys and Papa stand by.",
         "Первое свидание в Москве: бабушка в кресле, плача, припадает к голове Любочки, а мальчики и папа стоят рядом.", b, d)


# ---- V
def c05():
    d, b = sky("#dcc89c", "#d0b888"); b = walls("#b9c4a8", "#8a6444", 650)
    b += window(130, 120, 280, 360, "#bcd8ee", True, "#8a5a4a") + shelf(1220, 200, 280, 2, 5)
    r = R(5)
    # overturned little table with trinkets flying
    b += '<g transform="translate(760 760) rotate(38)"><rect x="-130" y="-150" width="260" height="24" fill="#7a5230"/>' + "".join(f'<rect x="{x}" y="-126" width="18" height="126" fill="#5a3a22"/>' for x in (-112, 94)) + '</g>'
    for x, y, rot, c in ((860, 500, 40, "#6a9ad0"), (950, 600, 100, "#d96a6a"), (905, 700, -60, "#6ab08a"), (1010, 735, 90, "#c9a040")):
        b += f'<g transform="translate({x} {y}) rotate({rot})"><rect x="-14" y="-24" width="28" height="48" rx="9" fill="{c}"/><rect x="-6" y="-40" width="12" height="18" fill="{c}"/><rect x="-8" y="-46" width="16" height="8" fill="#efe3d0"/></g>'
    for _ in range(34):
        x, y = r.randint(830, 1090), r.randint(770, 850)
        b += f'<path d="M{x} {y} l{r.randint(8,22)} {r.randint(-6,6)} l{-r.randint(4,14)} {r.randint(6,14)}Z" fill="{r.choice(["#cfe4f6","#f6f1e6","#9ac0e0"])}" stroke="#6a7a8a" stroke-width="1"/>'
    b += '<g transform="translate(940 810)"><ellipse rx="34" ry="14" fill="#f6f1e6"/><circle cx="-6" cy="-3" r="5" fill="#d96a6a"/></g>'
    b += man(520, 800, 1.6, **BOY, look=4, lean=6, arms=[[(-18, -112), (-32, -90), (-30, -66)], [(18, -112), (44, -98), (58, -76)]])
    b += man(1270, 800, 1.9, **VOL, flip=-1, lean=14, look=4, arms=[[(-10, -112), (20, -90), (50, -92)], [(16, -112), (44, -104), (68, -112)]])
    save("V", "05a_the_overturned_table", "In a temper Nikolenka has upset Volodya's little table, and the porcelain and crystal ornaments fly to the floor.",
         "Рассердившись, Николенька опрокидывает столик Володи, и фарфоровые и хрустальные вещицы летят на пол.", b, d)


# ---- VI
def c06():
    d, b = sky("#c9b490", "#b8a07c"); b = walls("#cbb58c", "#7a5638", 700)
    b += window(130, 110, 220, 300, "#bcd8ee", False, "#8a5a4a") + beam(140, 130, 200, 600, .5, .2)
    # staircase rising to the right
    steps = [(520 + i * 90, 700 - i * 62) for i in range(10)]
    b += '<path d="M520 700 ' + " ".join(f'L{x} {y-62} L{x+90} {y-62}' for x, y in steps) + ' L1600 80 L1600 700Z" fill="#8a6440"/>'
    b += "".join(f'<rect x="{x-6}" y="{y-66}" width="102" height="12" fill="#c09a6a"/>' for x, y in steps)
    b += '<path d="M700 700 L1480 165 L1480 700Z" fill="#3a2a22"/>'
    b += man(925, 390, 1.15, **MASHA, look=4, arms=[[(-18, -112), (4, -92), (32, -96)], [(18, -112), (32, -94), (44, -96)]],
             extra='<path d="M-13 -148 Q-24 -110 -15 -78" stroke="#a9845a" stroke-width="8" fill="none" stroke-linecap="round"/><path d="M14 -100 L56 -100 L52 -82 L18 -82Z" fill="#f6f1e6"/><path d="M-14 -80 L14 -80 L22 -20 L-22 -20Z" fill="#efe3d0"/>')
    b += line([(565, 530), (1600, -180)], "#5a3a22", 16) + "".join(line([(x + 45, y - 62), (x + 45, y - 62 - 112)], "#5a3a22", 8) for x, y in steps)
    b += '<rect x="1180" y="730" width="110" height="105" fill="#5a3a26"/><rect x="1170" y="726" width="130" height="14" fill="#8a5a36"/>'
    b += seated(1220, 730, 1.55, **BOY, flip=-1, lean=4, look=-1, arms=[[(8, -50), (22, -30), (38, -46)]],
                extra='<path d="M24 -62 L52 -54 L44 -30 L18 -40Z" fill="#6a3a32"/><path d="M0 -96 l6 -10 l2 9 l7 -7 l-2 11Z" fill="#8a6a40"/>')
    save("VI", "06a_under_the_stairs", "Shy Nikolenka hides with his lesson book under the staircase while Masha, the maid, goes up with fresh linen.",
         "Стыдливый Николенька прячется с тетрадкой под лестницей, а горничная Маша поднимается наверх с бельём.", b, d)


# ---- VII
def c07():
    d, b = sky("#d8c4a0", "#c8b088"); b = walls("#b89c8a", "#8a6444", 650)
    b += window(1060, 120, 260, 360, "#cddcea", False, "#6a3a4a") + '<ellipse cx="760" cy="790" rx="600" ry="80" fill="#6a3a4a" opacity=".45"/>'
    b += granny(470, 780, 1.3)
    # card table with patience
    b += '<rect x="560" y="610" width="270" height="22" fill="#4f7a5a"/><rect x="582" y="632" width="14" height="170" fill="#5a3a22"/><rect x="796" y="632" width="14" height="170" fill="#5a3a22"/>'
    b += "".join(f'<rect x="{x}" y="592" width="30" height="20" rx="3" fill="#fbf6e8" stroke="#8a3a3a" stroke-width="2"/>' for x in (590, 636, 682, 728, 774))
    b += line([(505, 470), (550, 570), (600, 585)], "#43305a", 30) + hand(605, 586, 13)
    b += man(975, 790, 1.5, **MIMI, flip=-1, look=4, arms=[[(-16, -112), (-28, -88), (-24, -66)], [(16, -112), (38, -92), (60, -106)]],
             extra='<path d="M-17 -144 Q-20 -170 0 -170 Q20 -170 17 -144 Q0 -160 -17 -144Z" fill="#f6f1e6"/><path d="M52 -118 L78 -114 L74 -98 L52 -102Z" fill="#fbf6e8"/><circle cx="61" cy="-120" r="3" fill="#4a4a52"/><circle cx="69" cy="-118" r="3" fill="#4a4a52"/>')
    b += man(1180, 790, 1.6, **PAPA, flip=-1, look=3, extra='<path d="M-7 -132 Q0 -127 7 -132" stroke="#7a3a2a" stroke-width="2" fill="none"/>')
    b += man(1350, 795, 1.5, **VOL, flip=-1) + man(1480, 800, 1.35, **BOY, flip=-1)
    save("VII", "07a_the_small_shot", "Mimi shows Grandmother, who is laying out patience, the small shot found on the children, while Papa smiles and the boys wait.",
         "Мими показывает бабушке, раскладывающей пасьянс, найденную у детей дробь; папа улыбается, мальчики ждут.", b, d)


def karl_room(extra_light=True):
    d, b = sky("#3a3448", "#4a3a46"); b = walls("#5a4a5a", "#4a3428", 660, "#3a2e3a")
    b += f'<rect x="1150" y="120" width="220" height="300" fill="#c9b58a"/><rect x="1166" y="136" width="188" height="268" fill="#1e2440"/><circle cx="1300" cy="200" r="34" fill="#f4eed0"/><rect x="1255" y="136" width="10" height="268" fill="#c9b58a"/>'
    return d, b


# ---- VIII
def c08():
    d, b = karl_room()
    b += glow(720, 420, 520, .2)
    b += '<rect x="300" y="160" width="110" height="140" fill="#c9a040"/><rect x="314" y="174" width="82" height="112" fill="#7a2a2a"/>' + head(355, 225, "#6a4a30", 20) + '<path d="M325 286 Q355 235 385 286Z" fill="#4a6a8a"/>'
    b += '<rect x="80" y="430" width="30" height="300" fill="#5a3a22"/><rect x="110" y="600" width="450" height="60" fill="#e8dcc4"/><rect x="110" y="655" width="460" height="30" fill="#6a4a34"/><rect x="540" y="685" width="18" height="90" fill="#6a4a34"/><rect x="100" y="685" width="18" height="90" fill="#6a4a34"/><ellipse cx="170" cy="592" rx="60" ry="30" fill="#f6f1e6"/>'
    b += seated(390, 600, 1.75, **BOY, look=4)
    b += armchair(1020, 790, 1.7, "#5a6a4a")
    b += seated(1020, 672, 2.0, coat="#5a6a9a", hair="#c9c4bc", pants="#4a4a56", hat="cap", flip=-1, look=4,
                arms=[[(8, -50), (24, -30), (46, -36)]], extra='<path d="M2 -60 L10 2" stroke="#3a4a7a" stroke-width="4"/>')
    b += '<rect x="730" y="590" width="170" height="20" fill="#7a5230"/><rect x="800" y="610" width="24" height="180" fill="#5a3a22"/>' + candle(770, 590, 80) + '<rect x="835" y="570" width="34" height="20" rx="6" fill="#c9a040"/>'
    b += '<g transform="translate(1320 790)"><rect x="-130" y="-90" width="260" height="90" rx="8" fill="#8a5a36"/><path d="M-130 -90 L-112 -190 L138 -190 L130 -90Z" fill="#6a4028"/><rect x="-100" y="-112" width="90" height="24" fill="#efe3d0"/><rect x="0" y="-108" width="100" height="20" fill="#3f5f9a"/><rect x="-110" y="-60" width="220" height="8" fill="#c9a040"/></g>'
    save("VIII", "08a_karls_last_evening", "On his last evening Karl Ivanych, in his quilted dressing gown and red cap, tells Nikolenka the story of his life beside the open trunk.",
         "В последний вечер Карл Иваныч в ваточном халате и красной шапочке рассказывает Николеньке свою историю возле раскрытого чемодана.", b, d)


# ---- IX
def c09():
    d, b = sky("#7a86b8", "#f6c890"); r = R(9)
    b += '<circle cx="1180" cy="470" r="110" fill="#ffe4a8"/>' + clouds(r, 4, 220, "#f4d4c0", .7)
    b += '<path d="M0 520 Q400 470 900 515 T1600 500 V900 H0Z" fill="#6a7a52"/>'
    b += '<g fill="#4a4458"><rect x="130" y="400" width="300" height="100"/><rect x="100" y="360" width="70" height="140"/><rect x="390" y="360" width="70" height="140"/>' + "".join(f'<rect x="{x}" y="382" width="24" height="22"/>' for x in range(190, 380, 45)) + '<path d="M95 362 L135 310 L175 362Z M385 362 L425 310 L465 362Z"/></g>'
    b += '<rect y="580" width="1600" height="320" fill="#b8924a"/>'

    def rye(n, y0, y1, h, seed, col, skip=None):
        rr = R(seed); s = ""
        for _ in range(n):
            x, y = rr.randint(-20, 1620), rr.randint(y0, y1); l = rr.randint(-18, 18); hh = rr.randint(h - 30, h + 20)
            s += f'<path d="M{x} {y} q{l*.3} {-hh*.6} {l} {-hh}" stroke="{col}" stroke-width="4" fill="none"/><ellipse cx="{x+l}" cy="{y-hh-12}" rx="6" ry="18" fill="{col}" transform="rotate({l} {x+l} {y-hh})"/>'
        return s
    b += rye(420, 610, 760, 90, 1, "#d8b060")
    # young Karl kneeling, hands folded
    b += '<g transform="translate(790 790) scale(2.3)">' + line([(-4, -46), (16, -8), (-34, -6)], "#3f5f9a", 17) + '<rect x="-48" y="-14" width="18" height="16" fill="#1a1410"/>'
    b += '<path d="M-22 -40 L-14 -104 Q4 -114 20 -102 L14 -40Z" fill="#7a7468"/>' + head(6, -122, "#c89a50", 16, look=5)
    b += line([(2, -92), (12, -68), (36, -84)], "#6a6458", 11) + hand(40, -88, 8) + '</g>'
    b += "".join(f'<path d="M{x} 920 q10 -120 {l} -190" stroke="#e8c470" stroke-width="5" fill="none"/><ellipse cx="{x+l}" cy="718" rx="7" ry="22" fill="#e8c470"/>' for x, l in ((60, 14), (150, -12), (260, 20), (380, -8), (1180, 16), (1290, -18), (1400, 10), (1520, -10), (520, 12), (1060, -14)))
    b += rye(110, 815, 835, 60, 6, "#dcb460") + rye(230, 870, 960, 80, 4, "#d0a658")
    save("IX", "09a_prayer_in_the_rye", "In Karl Ivanych's story: after escaping captivity, the young soldier kneels in the tall rye at dawn and thanks God.",
         "Из рассказа Карла Иваныча: бежав из плена, молодой солдат на рассвете стоит на коленях в высокой ржи и благодарит бога.", b, d)


# ---- X
def c10():
    d, b = sky("#e0c494", "#d0ac7c"); b = walls("#c8a878", "#7a5434", 660)
    # back door
    b += '<rect x="1220" y="180" width="240" height="480" fill="#5a3a26"/><rect x="1240" y="200" width="200" height="460" fill="#e8b868"/>' + glow(1340, 400, 260, .2)
    r = R(11)
    for yy in (220, 320, 420):
        b += f'<rect x="540" y="{yy}" width="520" height="10" fill="{DWOOD}"/>'
        for x in range(556, 1030, 46):
            c, h = r.choice(["#5a7a4a", "#9a3a3a", "#c9a040", "#6a8aa0", "#efe3d0"]), r.randint(40, 56)
            b += f'<rect x="{x}" y="{yy-h}" width="28" height="{h}" rx="8" fill="{c}"/><rect x="{x+9}" y="{yy-h-18}" width="10" height="20" fill="{c}"/>'
    b += man(1330, 690, 1.6, "#6a5a7a", "#a8a29a", dress=True, flip=-1, look=4, lean=6,
             arms=[[(-10, -112), (18, -100), (34, -124)], [(18, -112), (40, -96), (58, -110)]],
             extra='<path d="M-18 -144 Q-20 -168 0 -168 Q20 -168 18 -144 Q0 -160 -18 -144Z" fill="#f6f1e6"/><path d="M-12 -80 L12 -80 L20 -16 L-20 -16Z" fill="#efe3d0"/>')
    b += man(640, 700, 1.4, "#5a8a6a", "#d8b060", dress=True, look=4) + man(900, 700, 1.55, "#6a4a3a", "#b0aaa0", pants="#3a3028", look=-3, extra='<path d="M-14 -82 L14 -82 L18 -40 L-18 -40Z" fill="#d8ccb0"/>')
    b += '<rect x="500" y="540" width="560" height="190" fill="#7a5030"/><rect x="480" y="520" width="600" height="28" fill="#a07448"/>' + "".join(f'<rect x="{x}" y="568" width="140" height="140" fill="#6a4228"/>' for x in (530, 710, 890))
    for x, c in ((530, "#5a7a4a"), (575, "#9a3a3a"), (1010, "#c9a040")):
        b += f'<rect x="{x}" y="465" width="28" height="55" rx="8" fill="{c}"/><rect x="{x+9}" y="440" width="10" height="28" fill="{c}"/>'
    # Karl, young, at the small table with his pipe
    b += chair(170, 800, 1.6) + seated(200, 705, 1.9, coat="#3f5f9a", hair="#c89a50", pants="#4a4a56", look=5,
                                       arms=[[(8, -50), (26, -34), (30, -66)]],
                                       extra='<path d="M14 -68 L40 -66 L46 -74" stroke="#5a3a22" stroke-width="4" fill="none"/><rect x="42" y="-84" width="9" height="12" fill="#5a3a22"/><path d="M-7 -60 L2 -36 L9 -60Z" fill="#f6f1e6"/>')
    b += '<rect x="300" y="680" width="200" height="20" fill="#8a5a36"/><rect x="390" y="700" width="20" height="120" fill="#5a3a22"/><path d="M360 824 H440 L410 808 H390Z" fill="#5a3a22"/><rect x="370" y="646" width="20" height="34" fill="#e8d8a0" opacity=".9"/><rect x="364" y="676" width="32" height="6" fill="#f6f1e6"/>'
    b += "".join(f'<circle cx="{x}" cy="{y}" r="{rr}" fill="#f6f1e6" opacity=".45"/>' for x, y, rr in ((338, 468, 12), (356, 434, 17), (348, 394, 22)))
    save("X", "10a_the_liqueur_shop", "Karl Ivanych, home after nine years, sits unrecognised with a pipe in his father's liqueur shop as his mother comes out of the back door.",
         "Карл Иваныч, вернувшись через девять лет, неузнанный сидит с трубочкой в лавке отца, а из задней двери выходит его маменька.", b, d)


# ---- XI
def c11():
    d, b = sky("#dcc89c", "#d0b888"); b = walls("#c4c8b4", "#8a6444", 650)
    b += window(120, 120, 260, 360, "#dce6ee", False, "#6a7a5a")
    b += '<g><circle cx="175" cy="200" r="4" fill="#fff"/><circle cx="240" cy="280" r="4" fill="#fff"/><circle cx="320" cy="170" r="4" fill="#fff"/><circle cx="290" cy="380" r="4" fill="#fff"/></g>'
    b += '<rect x="640" y="130" width="380" height="240" fill="#d8c49a" stroke="#6a4a34" stroke-width="12"/><path d="M670 190 Q740 150 800 210 T980 190 M690 300 Q780 250 850 310 T990 270" stroke="#8a6a42" stroke-width="5" fill="none"/>' + shelf(1220, 200, 280, 2, 3)
    b += chair(400, 790, 1.7) + seated(430, 695, 2.0, **BOY, lean=6, look=1, arms=[[(8, -50), (26, -28), (50, -40)]],
                                       extra='<path d="M50 -40 Q62 -62 74 -68 Q70 -52 52 -38Z" fill="#f6f1e6"/>')
    b += chair(1150, 790, 1.7) + seated(1120, 695, 2.25, "#2f4a7a", "#4a3020", pants="#3a3a40", flip=-1, look=5, lean=6,
                                        arms=[[(8, -50), (26, -28), (54, -40)]],
                                        extra='<circle cx="8" cy="-44" r="3" fill="#c9a040"/><circle cx="9" cy="-28" r="3" fill="#c9a040"/><circle cx="-5" cy="-75" r="1.6" fill="#b07a60"/><circle cx="12" cy="-72" r="1.6" fill="#b07a60"/><line x1="54" y1="-40" x2="72" y2="-66" stroke="#f6f1e6" stroke-width="3"/>')
    b += table(635, 500, 1060, "#7a5230")
    b += paper(900, 635, 170, 30, -3) + paper(690, 635, 120, 26, 4) + '<rect x="790" y="603" width="36" height="32" rx="6" fill="#2a2a34"/>' + book(560, 635, 90, 32)
    b += man(1390, 800, 1.75, **VOL, flip=-1, arms=[[(-18, -112), (-27, -88), (-25, -64)], [(18, -112), (30, -86), (48, -92)]], extra='<rect x="40" y="-104" width="24" height="18" fill="#f6f1e6"/>')
    save("XI", "11a_the_history_lesson", "Nikolenka, who has not learned the crusade of Saint Louis, plucks at a quill while the history teacher prepares to mark him a one.",
         "Не выучив урока о крестовом походе, Николенька обрывает перо, а учитель истории готовится поставить ему единицу.", b, d)


# ---- XII
def c12():
    d, b = sky("#4a3a3a", "#5a4438"); b = walls("#6a7458", "#6a4430", 660, "#4a4a38")
    b += window(130, 130, 240, 340, "#46527a", False, "#6a2a2a") + '<rect x="1230" y="160" width="270" height="200" fill="#c9a040"/><rect x="1246" y="176" width="238" height="168" fill="#8aa0b8"/><path d="M1246 300 Q1320 240 1380 290 T1484 270 V344 H1246Z" fill="#5a7a4a"/>'
    b += shelf(520, 130, 260, 2, 12) + '<ellipse cx="800" cy="810" rx="520" ry="70" fill="#7a2a2a" opacity=".7"/>' + glow(1000, 450, 430, .2)
    b += man(690, 800, 1.95, **BOY, lean=8, look=5, arms=[[(-14, -112), (10, -86), (44, -84)], [(18, -112), (38, -104), (50, -126)]],
             extra='<circle cx="51" cy="-135" r="6" fill="none" stroke="#e8c050" stroke-width="3.5"/><path d="M51 -129 v7" stroke="#e8c050" stroke-width="3.5"/>')
    b += '<rect x="780" y="600" width="600" height="30" fill="#7a4a2c"/><rect x="800" y="630" width="560" height="60" fill="#6a3a22"/><rect x="810" y="690" width="30" height="130" fill="#5a3020"/><rect x="1320" y="690" width="30" height="130" fill="#5a3020"/><circle cx="1080" cy="660" r="9" fill="#c9a040"/>'
    # open embroidered portfolio
    b += '<path d="M830 600 L1040 600 L1020 560 L850 560Z" fill="#3a5a7a"/><path d="M850 560 L1020 560 L1035 455 L865 455Z" fill="#4a6a8a"/><path d="M890 530 q30 -50 60 -5 q30 -45 55 0" stroke="#e8c050" stroke-width="5" fill="none"/>'
    b += paper(900, 592, 100, 24, -6) + paper(960, 596, 110, 24, 5) + paper(930, 575, 90, 20, 2)
    b += '<rect x="1020" y="579" width="24" height="20" rx="4" fill="#c9a040"/><rect x="1029" y="573" width="6" height="8" fill="#e8c050"/>'
    b += candle(1280, 600, 110) + glow(1280, 460, 120, .25)
    b += '<rect x="1110" y="560" width="90" height="40" rx="6" fill="#d9a0a0"/><rect x="1110" y="572" width="90" height="6" fill="#c9a040"/><path d="M1155 560 q-25 -24 -30 0 M1155 560 q25 -24 30 0" stroke="#c9a040" stroke-width="5" fill="none"/>'
    save("XII", "12a_the_broken_key", "Alone in his father's study, Nikolenka stares in horror at the head of the little key, broken off in the embroidered portfolio's lock.",
         "Один в кабинете отца, Николенька с ужасом смотрит на головку ключика, сломавшегося в замке шитого портфеля.", b, d)


# ---- XIII
def c13():
    d, b = sky("#e8d0a8", "#dcbc90"); b = walls("#d8b8a0", "#9a6c44", 650)
    b += window(1240, 110, 250, 380, "#2e3860", False, "#8a3a42") + window(560, 110, 250, 380, "#2e3860", False, "#8a3a42")
    for x in (170, 1030):
        b += f'<rect x="{x-4}" y="240" width="8" height="60" fill="#c9a040"/><rect x="{x-40}" y="296" width="80" height="8" fill="#c9a040"/>' + glow(x, 230, 190, .22) + "".join(candle(x + dx, 296, 46) for dx in (-32, 32))
    b += man(850, 790, 1.45, **SER, look=5, lean=8) + man(990, 790, 1.4, **SONYA, flip=-1, look=4, lean=6)
    # Katenka's handkerchief held up as a screen before the two faces
    b += man(1240, 800, 1.45, **KAT, flip=-1, look=4, arms=[[(-10, -112), (30, -108), (104, -108)], [(16, -114), (60, -140), (118, -144)]])
    b += '<path d="M848 532 Q930 556 1018 510 L1044 580 Q970 622 868 604Z" fill="#fbf8f0" stroke="#d8ccb0" stroke-width="4"/>'
    b += line([(1016, 512), (1016, 512)], SKIN, 18) + line([(1043, 576), (1043, 576)], SKIN, 18)
    # the piano in front, Nikolenka peeping from behind it
    b += man(355, 790, 1.55, **BOY, look=5, lean=12, arms=[[(10, -112), (30, -90), (44, -100)]])
    b += '<path d="M0 560 L250 560 Q340 560 380 620 L380 690 L0 690Z" fill="#2e1c18"/><rect x="0" y="560" width="300" height="16" fill="#4a2e24"/><rect x="0" y="650" width="380" height="14" fill="#f4eee0"/>' + "".join(f'<rect x="{x}" y="650" width="6" height="9" fill="#1a1410"/>' for x in range(20, 370, 22))
    b += '<rect x="30" y="690" width="28" height="170" fill="#2e1c18"/><rect x="330" y="690" width="28" height="170" fill="#2e1c18"/>'
    save("XIII", "13a_behind_the_handkerchief", "Peeping from behind the piano, Nikolenka sees Katenka hold up a handkerchief as a screen before Sonechka and Seryozha.",
         "Выглядывая из-за фортепьян, Николенька видит, как Катенька платочком, словно ширмой, заслоняет Сонечку и Серёжу.", b, d)


for f in (c01, c02, c03, c04, c05, c06, c07, c08, c09, c10, c11, c12, c13):
    f()
json.dump(META, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "meta_a.json"), "w"), ensure_ascii=False, indent=1)
