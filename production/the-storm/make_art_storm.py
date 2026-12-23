#!/usr/bin/env python3
"""Illustrations for «Гроза / The Storm» as flat SVG in the house style of the other plays (figure drawing of A Month in the Country), rendered to art/png with
headless Chrome. PICS: name -> (act, set, figures, anchor, caption_en, caption_ru, alt). anchor = None for an act opener, else a piece of the Russian
paragraph after which the framed picture stands."""
import importlib.util, os, random, subprocess, sys, uuid
HERE = os.path.dirname(os.path.abspath(__file__))
os.chdir(HERE)
spec = importlib.util.spec_from_file_location("mk", os.path.join(HERE, "..", "a-month-in-the-country", "make_art_month.py"))
M = importlib.util.module_from_spec(spec); spec.loader.exec_module(M)       # only the helpers are used
svg, grad, R, fig, SKIN = M.svg, M.grad, M.R, M.fig, M.SKIN
PAPER = M.PAPER

def L(sex, hair, top, bot, h=1.0, w=1.0, ex=""): return dict(sex=sex, hair=hair, top=top, bot=bot, h=h, w=w, ex=ex)
M.LOOK.update({
    "katerina": L("f", "#6a4a2a", "#e8e2d0", "#3f6a8a", .97, .9, "braid"), "varvara": L("f", "#2a2018", "#e8dcc6", "#b8433a", .95, .9, "braid"),
    "kabanova": L("f", "#8a8480", "#2e2430", "#2e2430", .98, 1.2, "cap"), "feklusha": L("f", "#3a2a20", "#2a2a2e", "#2a2a2e", .9, 1.05, "cap"),
    "glasha": L("f", "#8a5a30", "#e8dcc6", "#6a8a5a", .9, .9, "braid"), "lady": L("f", "#d8d4cc", "#14121a", "#14121a", .93, 1.0, "cap"),
    "tihon": L("m", "#8a6a3a", "#3a5a7a", "#2a2a34", .98, 1.0, "side"), "kuligin": L("m", "#b8b2a6", "#6a5a48", "#4a4034", .96, .95, "beard"),
    "kudryash": L("m", "#4a2a18", "#b8433a", "#2a2a34", 1.04, 1.05, "tousled"), "shapkin": L("m", "#6a5a3a", "#5a6a4a", "#3a3a30", .98, 1.0, "beard"),
    "dikoy": L("m", "#6a3a22", "#2a3a2a", "#2a2a22", 1.04, 1.45, "beard"), "boris": L("m", "#3a2a20", "#22222c", "#4a4a56", 1.04, .9, "side"),
    "footman": L("m", "#2a2020", "#7a2a2a", "#2a2a2a", 1.02, .95, "livery"),
})
SCARF = {"katerina": "#f4f1e8", "feklusha": "#1d1d22", "glasha": "#c9544a", "kabanova": "#4a3a52"}


def person(who, x, y, s, flip=False, pose=0, kneel=False):
    lk = M.LOOK[who]
    if kneel:
        sx = -1 if flip else 1
        g = (f'<g transform="translate({x} {y}) scale({s*sx} {s})"><ellipse cx="0" cy="2" rx="90" ry="12" fill="#000" opacity=".18"/>'
             f'<path d="M-70 0 Q-52 -52 -20 -58 L22 -58 Q58 -40 92 0 Z" fill="{lk["bot"]}"/><path d="M-20 -56 L-26 -112 L20 -116 L24 -56 Z" fill="{lk["top"]}"/>'
             f'<path d="M14 -108 L50 -86 L62 -102 L68 -94 L52 -74 L10 -90 Z" fill="{lk["top"]}"/><circle cx="66" cy="-101" r="7" fill="{SKIN}"/>'
             f'<ellipse cx="2" cy="-134" rx="17" ry="19" fill="{SKIN}"/><path d="M-18 -130 Q-20 -160 2 -160 Q22 -160 20 -138 Q6 -148 -6 -140 Q-10 -118 -22 -96 Z" fill="{lk["hair"]}"/></g>')
        return g
    g = fig(x, y, s, who, flip=flip, pose=pose)
    if who in SCARF:
        sc = s * lk["h"]; c = SCARF[who]
        g += (f'<g transform="translate({x} {y}) scale({-sc if flip else sc} {sc})"><path d="M-21 -150 Q-24 -188 0 -188 Q24 -188 21 -150 Q18 -134 14 -130 Q19 -168 0 -172 Q-19 -168 -14 -130 Q-18 -134 -21 -150 Z" fill="{c}"/></g>')
    return g


def lightning(x, y, s=1.0):
    return f'<polyline points="{x},{y} {x-50*s},{y+150*s} {x+10*s},{y+140*s} {x-60*s},{y+330*s}" fill="none" stroke="#fff6c8" stroke-width="{9*s}" stroke-linejoin="round"/>'


def clouds(seed, cols, n=26, ymax=300):
    r = R(seed)
    return "".join(f'<ellipse cx="{r.randint(0,1600)}" cy="{r.randint(0,ymax)}" rx="{r.randint(110,230)}" ry="{r.randint(40,80)}" fill="{r.choice(cols)}" opacity=".9"/>' for _ in range(n))


def volga(tone, seed=1):
    """the high bank over the Volga: sky, far shore, the river, the garden edge"""
    sky = {"day": ("#8cc4e8", "#eef0dc"), "eve": ("#d9785a", "#f6dcb0"), "dusk": ("#3a3a6a", "#c98a7a"), "storm": ("#2a2f42", "#7a7a86")}[tone]
    water = {"day": "#6fa8c8", "eve": "#b98a86", "dusk": "#4a5478", "storm": "#3f4a5e"}[tone]
    land = {"day": ("#a8b86a", "#6f9a4c"), "eve": ("#9a8a4a", "#5f7a3c"), "dusk": ("#4a5248", "#33443a"), "storm": ("#55603e", "#3a4a32")}[tone]
    r = R(seed)
    d = grad("s", *sky)
    b = '<rect width="1600" height="900" fill="url(#s)"/>'
    if tone == "storm": b += clouds(seed, ["#232838", "#3a4056", "#4a5066"])
    elif tone == "day": b += clouds(seed, ["#ffffff"], 6, 180)
    else: b += f'<circle cx="1220" cy="330" r="60" fill="#ffe0a0" opacity=".85"/>'
    b += f'<path d="M0 420 Q300 385 640 412 T1600 396 L1600 500 L0 500 Z" fill="{land[0]}"/>'
    b += "".join(f'<circle cx="{r.randint(0,1600)}" cy="{r.randint(400,432)}" r="{r.randint(8,18)}" fill="{land[1]}"/>' for _ in range(50))
    b += '<rect x="1040" y="360" width="34" height="56" fill="#efe6d0"/><circle cx="1057" cy="352" r="18" fill="#c9a23a"/>'
    b += f'<rect y="455" width="1600" height="200" fill="{water}"/>'
    b += "".join(f'<rect x="{r.randint(0,1500)}" y="{r.randint(470,610)}" width="{r.randint(40,130)}" height="4" fill="#fff" opacity=".28"/>' for _ in range(36))
    b += f'<path d="M0 610 Q380 575 820 632 T1600 610 L1600 900 L0 900 Z" fill="{land[1]}"/><path d="M0 760 Q500 720 1000 770 T1600 750 L1600 900 L0 900 Z" fill="#000" opacity=".12"/>'
    b += "".join(f'<line x1="{x}" y1="618" x2="{x}" y2="566" stroke="#4a3426" stroke-width="10"/>' for x in range(40, 1601, 130)) + '<line x1="0" y1="574" x2="1600" y2="574" stroke="#4a3426" stroke-width="12"/>'
    for x in (90, 1500):
        b += f'<rect x="{x-14}" y="330" width="28" height="330" fill="#4a3426"/>' + "".join(f'<circle cx="{x+r.randint(-90,90)}" cy="{r.randint(180,380)}" r="{r.randint(50,90)}" fill="{land[1]}"/>' for _ in range(12))
    b += '<g transform="translate(1290 790)"><rect x="-130" y="-60" width="260" height="20" fill="#7a5a3a"/><rect x="-130" y="-112" width="260" height="16" fill="#7a5a3a"/><rect x="-110" y="-112" width="14" height="112" fill="#4a3020"/><rect x="96" y="-112" width="14" height="112" fill="#4a3020"/></g>'
    return d, b


def room(tone, seed=2):
    d = grad("w", "#c9a878", "#a98a5e")
    b = '<rect width="1600" height="900" fill="url(#w)"/><rect y="640" width="1600" height="260" fill="#6a4630"/>'
    b += "".join(f'<line x1="0" y1="{y}" x2="1600" y2="{y}" stroke="#000" stroke-opacity=".15" stroke-width="3"/>' for y in (700, 770, 850))
    for x in (190, 450):
        b += f'<rect x="{x-14}" y="190" width="188" height="268" fill="#efe2c4"/><rect x="{x}" y="204" width="160" height="240" fill="{"#8a90a8" if tone=="storm" else "#bfe0f0"}"/><rect x="{x+76}" y="204" width="8" height="240" fill="#efe2c4"/><rect x="{x}" y="296" width="160" height="8" fill="#efe2c4"/><circle cx="{x+40}" cy="438" r="16" fill="#c4432e"/><circle cx="{x+62}" cy="430" r="18" fill="#4a7a3a"/>'
    # the icon corner with its lamp
    for i, (x, y, w, h) in enumerate(((1330, 130, 110, 150), (1455, 160, 80, 110), (1240, 160, 76, 110))):
        b += f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#c79a4a"/><rect x="{x+10}" y="{y+10}" width="{w-20}" height="{h-20}" fill="#5a2a1a"/><circle cx="{x+w/2}" cy="{y+h*.38}" r="{w*.17}" fill="#e3b85c"/><path d="M{x+w*.25} {y+h-12} Q{x+w/2} {y+h*.45} {x+w*.75} {y+h-12} Z" fill="#8a3a2a"/>'
    b += '<line x1="1385" y1="280" x2="1385" y2="330" stroke="#5a4a2a" stroke-width="3"/><circle cx="1385" cy="346" r="17" fill="#a03a32"/><circle cx="1385" cy="322" r="9" fill="#ffe08a"/><circle cx="1385" cy="322" r="30" fill="#ffe08a" opacity=".25"/>'
    b += '<rect x="720" y="120" width="150" height="520" fill="#7a5236"/><rect x="736" y="140" width="118" height="220" fill="#8a6040"/><rect x="736" y="384" width="118" height="236" fill="#8a6040"/><circle cx="846" cy="400" r="8" fill="#e3b85c"/>'
    b += '<rect x="30" y="560" width="190" height="110" rx="8" fill="#7a2f2a"/><rect x="30" y="592" width="190" height="10" fill="#e3b85c"/><rect x="115" y="590" width="22" height="26" fill="#e3b85c"/>'
    b += '<rect x="930" y="560" width="300" height="18" fill="#5a3a2c"/><rect x="950" y="578" width="14" height="110" fill="#4a3020"/><rect x="1196" y="578" width="14" height="110" fill="#4a3020"/><path d="M1040 560 Q1030 490 1075 482 Q1120 490 1110 560 Z" fill="#d9a53a"/><rect x="1064" y="466" width="22" height="18" fill="#d9a53a"/>'
    return d, b


def street(tone, seed=3):
    d = grad("t", "#c9785a" if tone != "day" else "#9cc8e0", "#f6dcb0")
    b = '<rect width="1600" height="900" fill="url(#t)"/><rect y="660" width="1600" height="240" fill="#a8906a"/>'
    b += '<rect x="60" y="250" width="500" height="420" fill="#8a6a4a"/><polygon points="30,256 310,130 590,256" fill="#5a3a2a"/>'
    b += "".join(f'<line x1="60" y1="{y}" x2="560" y2="{y}" stroke="#000" stroke-opacity=".18" stroke-width="4"/>' for y in range(290, 660, 36))
    b += "".join(f'<rect x="{x}" y="330" width="90" height="120" fill="#efe2c4"/><rect x="{x+10}" y="340" width="70" height="100" fill="#e9b85a"/>' for x in (110, 260, 410))
    b += '<rect x="560" y="330" width="1040" height="340" fill="#6a4a34"/>' + "".join(f'<line x1="{x}" y1="330" x2="{x}" y2="670" stroke="#000" stroke-opacity=".25" stroke-width="4"/>' for x in range(590, 1600, 44))
    b += '<rect x="780" y="300" width="360" height="370" fill="#4a3022"/><rect x="760" y="270" width="400" height="44" fill="#3a2418"/><rect x="800" y="330" width="155" height="340" fill="#7a5236"/><rect x="965" y="330" width="155" height="340" fill="#7a5236"/><circle cx="936" cy="500" r="10" fill="#e3b85c"/><circle cx="984" cy="500" r="10" fill="#e3b85c"/>'
    b += '<rect x="1240" y="610" width="260" height="20" fill="#8a6a46"/><rect x="1262" y="630" width="16" height="60" fill="#4a3020"/><rect x="1462" y="630" width="16" height="60" fill="#4a3020"/>'
    return d, b


def ravine(tone, seed=4):
    r = R(seed)
    d = grad("n", "#111a38", "#4a4a78")
    b = '<rect width="1600" height="900" fill="url(#n)"/>' + "".join(f'<circle cx="{r.randint(0,1600)}" cy="{r.randint(0,330)}" r="{r.choice([2,3,4])}" fill="#fff6d0"/>' for _ in range(90))
    b += '<circle cx="1330" cy="130" r="52" fill="#f4eed8"/><path d="M0 430 Q300 330 620 370 L620 900 L0 900 Z" fill="#243628"/><path d="M1600 420 Q1250 380 980 520 L880 900 L1600 900 Z" fill="#1f3026"/>'
    b += "".join(f'<rect x="{x}" y="270" width="16" height="110" fill="#3a2a22"/>' for x in range(40, 330, 34)) + '<rect x="40" y="290" width="290" height="10" fill="#3a2a22"/><rect x="340" y="255" width="90" height="125" fill="#4a3228"/>'
    b += '<rect y="700" width="1600" height="200" fill="#2c3a2c"/><path d="M340 380 Q520 520 700 640 T1000 900 L760 900 Q640 700 300 400 Z" fill="#7a6a54" opacity=".6"/>'
    b += "".join(f'<circle cx="{r.choice([r.randint(0,330),r.randint(1270,1600)])}" cy="{r.randint(560,840)}" r="{r.randint(34,70)}" fill="{r.choice(["#24402c","#1d3424","#2c4a32"])}"/>' for _ in range(40))
    b += '<ellipse cx="1150" cy="770" rx="90" ry="34" fill="#6a6a70"/>'
    return d, b


def arcade(tone, seed=5):
    r = R(seed)
    d = grad("a", "#222838", "#6a6a7a")
    b = '<rect width="1600" height="900" fill="url(#a)"/>' + clouds(seed, ["#1d2232", "#333a50"], 20, 260)
    b += '<rect y="470" width="1600" height="190" fill="#3f4a5e"/>' + lightning(470, 60) + lightning(1150, 30, .8)
    b += "".join(f'<line x1="{x}" y1="{y}" x2="{x-14}" y2="{y+40}" stroke="#cfd8ee" stroke-width="2" opacity=".45"/>' for x, y in ((r.randint(0, 1600), r.randint(0, 640)) for _ in range(260)))
    # the old vaulted gallery with the remains of a fresco of the Last Judgement
    b += '<path d="M0 0 H1600 V660 H1500 V360 Q1350 140 1200 360 V660 H1020 V360 Q870 140 720 360 V660 H640 V0 Z" fill="#8a7e6c"/><path d="M0 0 H300 V660 H0 Z" fill="#7a6e5e"/><path d="M0 0 H1600 V120 H0 Z" fill="#6a6052"/>'
    b += '<rect x="40" y="170" width="560" height="460" fill="#9a8a72"/>'
    for i in range(16):
        x = 70 + i * 33; h = r.randint(90, 210)
        b += f'<path d="M{x-30} 630 Q{x-20} {630-h*.6} {x+r.randint(-10,10)} {630-h} Q{x+20} {630-h*.6} {x+34} 630 Z" fill="{r.choice(["#a8432e","#c9703a","#d99a4a"])}" opacity=".85"/>'
    for x, y in ((150, 470), (300, 520), (430, 450), (520, 540)):
        b += f'<circle cx="{x}" cy="{y}" r="18" fill="#d8c4a0"/><path d="M{x-22} {y+60} L{x} {y+18} L{x+22} {y+60} Z" fill="#d8c4a0"/><line x1="{x-34}" y1="{y+4}" x2="{x}" y2="{y+34}" stroke="#d8c4a0" stroke-width="8"/>'
    b += '<path d="M90 200 Q320 130 560 200" fill="none" stroke="#e8dcc0" stroke-width="12" opacity=".5"/><rect x="0" y="650" width="1600" height="250" fill="#5a5248"/>'
    b += "".join(f'<line x1="0" y1="{y}" x2="1600" y2="{y}" stroke="#000" stroke-opacity=".2" stroke-width="3"/>' for y in (700, 770, 850))
    return d, b


SETS = {"day": lambda s: volga("day", s), "eve": lambda s: volga("eve", s), "dusk": lambda s: volga("dusk", s), "storm": lambda s: volga("storm", s),
        "room": lambda s: room("day", s), "street": lambda s: street("eve", s), "ravine": lambda s: ravine("night", s), "arcade": lambda s: arcade("storm", s)}


def scene(kind, people, extra="", seed=1):
    d, b = SETS[kind](seed)
    fg = "".join(person(p[0], p[1], p[2], p[3], **(p[4] if len(p) > 4 else {})) for p in sorted(people, key=lambda p: p[2]))
    if kind in ("ravine", "dusk"): fg += '<rect width="1600" height="900" fill="#101a40" opacity=".18"/>'
    return svg(b + fg + extra, d)


F = {"flip": True}
GUITAR = '<g transform="translate({x} {y}) rotate(-30)"><ellipse cx="0" cy="0" rx="46" ry="34" fill="#c98a3a"/><ellipse cx="46" cy="0" rx="30" ry="24" fill="#c98a3a"/><circle cx="14" cy="0" r="11" fill="#3a2416"/><rect x="64" y="-7" width="100" height="14" fill="#5a3a22"/></g>'
KEY = '<g transform="translate({x} {y})" stroke="#f0d060" stroke-width="7" fill="none"><circle cx="0" cy="0" r="14"/><path d="M14 0 H62 M48 0 V16 M62 0 V16"/></g><circle cx="{x}" cy="{y}" r="56" fill="#ffe08a" opacity=".18"/>'
LANTERN = '<circle cx="{x}" cy="{y}" r="60" fill="#ffd060" opacity=".22"/><rect x="{x0}" y="{y0}" width="26" height="36" fill="#ffd870" stroke="#3a2a1a" stroke-width="5"/>'


def lantern(x, y): return LANTERN.format(x=x, y=y, x0=x - 13, y0=y - 18)


PICS = {
    # ---- act openers
    "o1": ("I", "day", [("kuligin", 560, 820, 1.9), ("kudryash", 900, 850, 2.0, F), ("shapkin", 1110, 830, 1.8, F)], None, "", "", "Kuligin, Kudriash and Shapkin in the public garden on the high bank of the Volga"),
    "o2": ("II", "room", [("glasha", 480, 840, 2.0), ("feklusha", 980, 860, 2.1, F)], None, "", "", "Glasha packing and the pilgrim woman Feklusha in the Kabanovs' room"),
    "o3": ("III", "street", [("kabanova", 1290, 840, 2.0, F), ("feklusha", 1080, 840, 1.9)], None, "", "", "Madame Kabanova and Feklusha before the gates of the Kabanovs' house"),
    "o4": ("IV", "arcade", [("shapkin", 860, 830, 1.7), ("glasha", 1060, 840, 1.7, F), ("kudryash", 1320, 850, 1.8, F)], None, "", "", "Townspeople under the old arcade as the storm comes over the Volga"),
    "o5": ("V", "dusk", [("kuligin", 1230, 800, 1.8, F), ("tihon", 640, 840, 2.0)], None, "", "", "Kuligin on a bench at twilight and Tihon walking along the parade"),
    # ---- pictures inside the acts
    "dikoy": ("I", "day", [("dikoy", 700, 850, 2.2, {"pose": 1}), ("boris", 1010, 850, 1.9, F), ("kuligin", 250, 820, 1.6)], "Провались ты!", "Dikoy rails at his nephew", "Дикой бранит племянника", "Dikoy shouting at Boris on the boulevard"),
    "family": ("I", "day", [("kabanova", 520, 850, 2.2), ("tihon", 790, 840, 1.9, F), ("katerina", 1010, 850, 1.9, F), ("varvara", 1210, 830, 1.8, F)], "Если ты хочешь мать послушать", "Madame Kabanova's lesson", "Наставления Кабанихи", "Madame Kabanova lecturing Tihon, with Katerina and Varvara"),
    "birds": ("I", "eve", [("katerina", 760, 830, 2.3, {"pose": 1}), ("varvara", 1080, 850, 2.0, F)], "Отчего люди не летают", "Why don't people fly?", "Отчего люди не летают?", "Katerina telling Varvara of her longing to fly, over the Volga"),
    "lady": ("I", "storm", [("lady", 700, 850, 2.2, {"pose": 1}), ("footman", 320, 830, 1.9), ("footman", 450, 820, 1.85), ("katerina", 1120, 850, 2.0, F), ("varvara", 1320, 840, 1.85, F)], "Что, красавицы? Что тут делаете?", "The mad old lady's warning", "Пророчество барыни", "The half-mad old lady with her two footmen threatening Katerina and Varvara"),
    "farewell": ("II", "room", [("kabanova", 360, 850, 2.2), ("katerina", 800, 870, 2.2, {"kneel": True}), ("tihon", 1080, 850, 2.0, F), ("varvara", 1310, 830, 1.8, F)], "В ноги кланяйся!", "The leave-taking", "Прощание", "Katerina bowing to the ground before Tihon as he leaves"),
    "key": ("II", "room", [("katerina", 800, 870, 2.6)], "Бросить его? Разумеется, надо бросить.", "The key to the gate", "Ключ от калитки", "Katerina alone with the key to the garden gate"),
    "gates": ("III", "street", [("kuligin", 620, 850, 2.0), ("boris", 1020, 850, 2.1, F)], "Вот какой, сударь, у нас городишко!", "Kuligin on the town's locked gates", "Кулигин о запертых воротах", "Kuligin and Boris talking before the closed gates"),
    "guitar": ("III", "ravine", [("kudryash", 1110, 850, 2.1, F)], "Как донской-то казак", "Kudriash waits with his guitar", "Кудряш с гитарой", "Kudriash singing with a guitar in the ravine at night"),
    "meeting": ("III", "ravine", [("boris", 650, 850, 2.2), ("katerina", 920, 850, 2.2, F)], "Твоя теперь воля надо мной", "The night in the ravine", "Ночь в овраге", "Boris and Katerina meeting by moonlight in the ravine"),
    "clock": ("IV", "arcade", [("kuligin", 760, 850, 2.1, {"pose": 1}), ("dikoy", 1180, 860, 2.2, F)], "А какой расход?", "Kuligin asks for a sundial", "Кулигин просит о солнечных часах", "Kuligin explaining his sundial to Dikoy under the arcade"),
    "confession": ("IV", "arcade", [("katerina", 690, 870, 2.3, {"kneel": True}), ("kabanova", 1060, 850, 2.2, F), ("tihon", 1310, 850, 2.0, F)], "Грешна я перед богом", "The confession", "Признание", "Katerina on her knees confessing before Madame Kabanova and Tihon under the fresco"),
    "alone": ("V", "dusk", [("katerina", 800, 850, 2.4)], "Ветры буйные", "Katerina calls to Boris", "Катерина зовет Бориса", "Katerina alone on the bank at twilight"),
    "parting": ("V", "dusk", [("boris", 610, 850, 2.2), ("katerina", 960, 850, 2.2, F)], "Только одного и надо у бога просить", "The last parting", "Последнее прощание", "Boris and Katerina saying goodbye on the bank"),
    "lanterns": ("V", "dusk", [("kabanova", 460, 840, 2.0), ("tihon", 700, 860, 2.0), ("kuligin", 1000, 850, 1.9, F), ("shapkin", 1230, 830, 1.8, F), ("glasha", 1420, 840, 1.7, F)], "Темно внизу-то", "Searching with lanterns", "С фонарями у реки", "Townspeople with lanterns searching the river bank at night"),
}
EXTRA = {"guitar": GUITAR.format(x=1090, y=630), "key": KEY.format(x=930, y=610), "lanterns": lantern(330, 650) + lantern(880, 620) + lantern(1330, 640), "o4": ""}


def cover(lang):
    d, b = volga("storm", 7)
    kb = b + lightning(560, 0, 1.3) + lightning(1150, 40, .9) + person("katerina", 800, 860, 2.8, pose=1)
    body = f'<rect width="3000" height="3000" fill="#2a2f42"/><g transform="translate(0 1313) scale(1.875)">{kb}</g>'
    a, t = ("ALEXANDER OSTROVSKY", "The Storm") if lang == "en" else ("АЛЕКСАНДР ОСТРОВСКИЙ", "Гроза")
    fs = 440 if lang == "en" else 560
    sty = f'font-family="Georgia, serif" text-anchor="middle" fill="{PAPER}" stroke="#141a2a" stroke-width="10" paint-order="stroke"'
    body += (f'<text x="1500" y="360" font-family="Georgia, serif" text-anchor="middle" fill="#f0d68a" font-size="{110 if lang=="en" else 104}" letter-spacing="22">{a}</text>'
             f'<text x="1500" y="880" {sty} font-weight="bold" font-size="{fs}">{t}</text><rect x="1200" y="{1000 if lang=="en" else 1080}" width="600" height="8" fill="#f0d68a"/><rect x="1330" y="{1030 if lang=="en" else 1110}" width="340" height="5" fill="#f0d68a"/>')
    return svg(body, d, 3000, 3000)


def render(name):
    w, h = (3000, 3000) if name.startswith("cover") else (1600, 900)
    png, wrap = os.path.abspath(f"art/png/{name}.png"), os.path.abspath(f"art/png/_wrap_{uuid.uuid4().hex[:8]}.html")
    open(wrap, "w").write(f'<style>html,body{{margin:0}}img{{display:block;width:{w}px;height:{h}px}}</style><img src="file://{os.path.abspath(f"art/{name}.svg")}">')
    if os.path.exists(png): os.remove(png)
    subprocess.run(["/Applications/Google Chrome.app/Contents/MacOS/Google Chrome", "--headless=new", "--disable-gpu", "--hide-scrollbars", "--force-device-scale-factor=1",
                    "--virtual-time-budget=8000", f"--screenshot={png}", f"--window-size={w},{h}", f"file://{wrap}"], capture_output=True, timeout=180)
    os.remove(wrap)
    assert os.path.exists(png), name


def main():
    os.makedirs("art/png", exist_ok=True)
    names = sys.argv[1:] or list(PICS) + ["cover", "cover_ru"]
    for k, name in enumerate(PICS):
        act, kind, people = PICS[name][:3]
        open(f"art/{name}.svg", "w", encoding="utf-8").write(scene(kind, people, EXTRA.get(name, ""), 10 + k))
    for name, lang in (("cover", "en"), ("cover_ru", "ru")):
        open(f"art/{name}.svg", "w", encoding="utf-8").write(cover(lang))
    for n in names:
        render(n)
    print("rendered", len(names))


if __name__ == "__main__":
    main()
