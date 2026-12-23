#!/usr/bin/env python3
"""Illustrations for «Недоросль / The Minor» as flat SVG in the house style of the other plays, rendered to art/png with headless Chrome.
PICS: name -> (act, set, figures, anchor, caption_en, caption_ru, alt). anchor = None for an act opener, else a piece of the Russian
paragraph after which the framed picture stands. The helpers (figures, rooms, rendering) are those of The Storm."""
import importlib.util, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("storm", os.path.join(HERE, "..", "the-storm", "make_art_storm.py"))
S = importlib.util.module_from_spec(spec); spec.loader.exec_module(S)
os.chdir(HERE)
M, svg, grad, R, SKIN, PAPER, fig = S.M, S.svg, S.grad, S.R, S.SKIN, S.PAPER, S.fig


def L(sex, hair, top, bot, h=1.0, w=1.0, ex=""): return dict(sex=sex, hair=hair, top=top, bot=bot, h=h, w=w, ex=ex)


M.LOOK.update({
    "prostakova": L("f", "#7a4a2a", "#8a2f3a", "#6a2430", 1.0, 1.25, "cap"), "sofya": L("f", "#8a5a30", "#cfe0ea", "#9ab8d0", .95, .85, "curls"),
    "yeremeyevna": L("f", "#b8b2a6", "#6a6048", "#4a5a4a", .9, 1.1, "cap"),
    "prostakov": L("m", "#d8d4cc", "#8a7a4a", "#5a4a34", .97, .9, "side"), "mitrofan": L("m", "#c9a05a", "#c4432e", "#3a3a4a", .93, 1.3, "tousled"),
    "skotinin": L("m", "#8a5a30", "#6a4a2a", "#3a3020", 1.02, 1.55, "bald"), "starodum": L("m", "#e8e4dc", "#3a3a4a", "#2a2a34", 1.04, 1.0, "side"),
    "pravdin": L("m", "#4a2a18", "#2f4a6a", "#2a2a34", 1.02, .95, "side"), "milon": L("m", "#3a2418", "#2f6a44", "#e8dcc6", 1.05, .95, "side"),
    "kuteikin": L("m", "#6a3a22", "#22202a", "#22202a", .98, 1.05, "beard"), "tsyfirkin": L("m", "#8a8480", "#3a5a3a", "#3a3a30", .97, 1.0, "tousled"),
    "vralman": L("m", "#f4f0e8", "#7a5a8a", "#3a2a3a", 1.0, 1.0, "nose"), "trishka": L("m", "#6a5a3a", "#8a8a6a", "#4a4034", .93, .85, "tousled"),
    "soldier": L("m", "#3a2a20", "#2f6a44", "#2f4a34", 1.0, 1.0, "side"),
})
COATS = {"prostakov", "mitrofan", "skotinin", "starodum", "pravdin", "milon", "vralman", "soldier", "tsyfirkin"}   # 18th-century skirted coats
HATS = {"milon", "soldier"}


def person(who, x, y, s, flip=False, pose=0, kneel=False):
    if kneel:
        return S.person(who, x, y, s, flip=flip, kneel=True)
    lk = M.LOOK[who]; sc = s * lk["h"]; w = lk["w"]; sx = -1 if flip else 1
    g = fig(x, y, s, who, flip=flip, pose=pose)
    o = f'<g transform="translate({x} {y}) scale({sc*sx} {sc})">'
    if who in COATS:
        o += f'<path d="M{-33*w} -80 L{-4*w} -80 L{-8*w} -30 L{-44*w} -34 Z M{33*w} -80 L{4*w} -80 L{8*w} -30 L{44*w} -34 Z" fill="{lk["top"]}"/>'
        o += "".join(f'<circle cx="5" cy="{cy}" r="3" fill="#e3b85c"/>' for cy in (-118, -103, -88))
        o += '<path d="M-8 -136 L0 -117 L8 -136 Z" fill="#f4f1e8"/>'
    if who == "kuteikin":
        o += f'<path d="M{-30*w} -128 L{30*w} -128 L{42*w} -4 L{-42*w} -4 Z" fill="#22202a"/><rect x="-3" y="-126" width="6" height="30" fill="#c79a4a"/>'
    if who in HATS:
        o += '<path d="M-32 -176 Q0 -208 32 -176 Q0 -184 -32 -176 Z" fill="#141418"/><circle cx="15" cy="-186" r="4" fill="#e3b85c"/>'
    if who == "yeremeyevna":
        o += f'<path d="M{-18*w} -104 L{18*w} -104 L{34*w} -6 L{-34*w} -6 Z" fill="#e8dcc6"/>'
    return g + o + '</g>'


def pig(x, y, s=1.0, flip=False):
    sx = -s if flip else s
    return (f'<g transform="translate({x} {y}) scale({sx} {s})"><ellipse cx="0" cy="4" rx="92" ry="11" fill="#000" opacity=".16"/>'
            + "".join(f'<rect x="{lx}" y="-30" width="16" height="32" fill="#c98a86"/>' for lx in (-52, -28, 20, 42))
            + '<ellipse cx="-5" cy="-58" rx="78" ry="46" fill="#e0a6a0"/><circle cx="68" cy="-72" r="32" fill="#e0a6a0"/><ellipse cx="99" cy="-66" rx="13" ry="17" fill="#c98a86"/>'
            '<circle cx="97" cy="-71" r="3" fill="#5a3030"/><circle cx="101" cy="-61" r="3" fill="#5a3030"/><path d="M50 -96 L56 -122 L72 -100 Z" fill="#c98a86"/><circle cx="76" cy="-82" r="3.5" fill="#2a1f1a"/>'
            '<path d="M-82 -64 q-18 -12 -8 -22 q10 -6 8 8" stroke="#c98a86" stroke-width="6" fill="none"/></g>')


def yard(tone, seed=3):
    """the Prostakovs' yard: the wooden manor house with its porch, fence, dovecote, the village beyond"""
    r = R(seed)
    sky = {"day": ("#8cc4e8", "#eef0dc"), "morn": ("#f0a888", "#f8e4c0"), "eve": ("#d9785a", "#f6dcb0")}[tone]
    d = grad("y", *sky)
    b = '<rect width="1600" height="900" fill="url(#y)"/><path d="M0 500 Q400 450 800 490 T1600 470 L1600 700 L0 700 Z" fill="#8aa05a"/>'
    for x in (1010, 1130, 1500):
        b += f'<rect x="{x}" y="440" width="84" height="56" fill="#8a6a4a"/><polygon points="{x-12},442 {x+42},398 {x+96},442" fill="#c9a45a"/><rect x="{x+30}" y="458" width="22" height="20" fill="#3a2a22"/>'
    b += '<rect y="640" width="1600" height="260" fill="#b59a72"/>'
    b += '<rect x="40" y="290" width="600" height="360" fill="#9a7450"/><polygon points="10,296 340,150 670,296" fill="#6a4030"/>'
    b += "".join(f'<line x1="40" y1="{y}" x2="640" y2="{y}" stroke="#000" stroke-opacity=".18" stroke-width="4"/>' for y in range(330, 650, 36))
    b += "".join(f'<rect x="{x-8}" y="362" width="96" height="126" fill="#efe2c4"/><rect x="{x}" y="370" width="80" height="110" fill="#9bc8e0"/><rect x="{x+37}" y="370" width="6" height="110" fill="#efe2c4"/>' for x in (90, 240))
    b += '<rect x="430" y="400" width="130" height="250" fill="#5a3a2a"/><polygon points="400,404 495,340 590,404" fill="#7a5236"/><rect x="408" y="400" width="18" height="250" fill="#efe2c4"/><rect x="564" y="400" width="18" height="250" fill="#efe2c4"/><rect x="390" y="648" width="210" height="22" fill="#8a6a46"/>'
    b += "".join(f'<rect x="{x}" y="560" width="14" height="100" fill="#7a5a3a"/>' for x in range(660, 1600, 40)) + '<rect x="650" y="585" width="950" height="12" fill="#6a4a30"/>'
    b += '<rect x="1350" y="240" width="14" height="340" fill="#5a3a2a"/><rect x="1300" y="180" width="114" height="90" fill="#c9a878"/><polygon points="1288,184 1357,120 1426,184" fill="#8a4030"/><circle cx="1335" cy="225" r="13" fill="#3a2a22"/><circle cx="1380" cy="225" r="13" fill="#3a2a22"/>'
    b += "".join(f'<path d="M{x} {y} q12 -10 24 0 q12 -10 24 0" stroke="#f4f1e8" stroke-width="5" fill="none"/>' for x, y in ((r.randint(1100, 1480), r.randint(60, 200)) for _ in range(5)))
    return d, b


def sty(seed=6):
    d, b = yard("day", seed)
    b += "".join(f'<rect x="{x}" y="590" width="20" height="130" fill="#6a4a30"/>' for x in range(660, 1620, 120)) + '<rect x="660" y="612" width="940" height="16" fill="#7a5a3a"/><ellipse cx="1150" cy="800" rx="460" ry="80" fill="#6a5236" opacity=".55"/>'
    return d, b


def carriage(x, y):
    return (f'<g transform="translate({x} {y})"><path d="M-170 -190 Q0 -250 170 -190 L150 -50 Q0 -20 -150 -50 Z" fill="#3a2a2a"/><rect x="-60" y="-190" width="120" height="80" fill="#9bc8e0"/>'
            '<rect x="-180" y="-52" width="360" height="14" fill="#5a3a22"/>' + "".join(f'<circle cx="{cx}" cy="-25" r="58" fill="none" stroke="#4a2e18" stroke-width="12"/><path d="M{cx-52} -25 H{cx+52} M{cx} -77 V27" stroke="#4a2e18" stroke-width="7"/>' for cx in (-125, 125)) + '</g>')


SETS = {"room": lambda s: S.room("day", s), "study": lambda s: S.room("day", s + 20), "yard": lambda s: yard("day", s), "eve": lambda s: yard("eve", s),
        "morn": lambda s: yard("morn", s), "sty": sty}


def scene(kind, people, extra="", seed=1):
    d, b = SETS[kind](seed)
    fg = "".join(person(p[0], p[1], p[2], p[3], **(p[4] if len(p) > 4 else {})) for p in sorted(people, key=lambda p: p[2]))
    return svg(b + fg + extra, d)


F, P = {"flip": True}, {"pose": 1}
FP = {"flip": True, "pose": 1}
PICS = {
    "o1": ("I", "room", [("prostakova", 620, 860, 2.3, P), ("mitrofan", 870, 860, 2.2), ("trishka", 1180, 850, 1.9, F)], None, "", "", "Mrs. Prostakova inspecting the tight new kaftan on Mitrofan while Trishka the tailor waits"),
    "o2": ("II", "yard", [("pravdin", 780, 850, 2.1), ("milon", 1080, 850, 2.1, F), ("soldier", 1360, 800, 1.5, F), ("soldier", 1480, 790, 1.45, F)], None, "", "", "Pravdin meeting Milon and his soldiers in the Prostakovs' yard"),
    "o3": ("III", "yard", [("starodum", 900, 850, 2.2), ("pravdin", 1150, 850, 2.1, F)], None, "", "", "Starodum arriving and embraced by Pravdin before the manor house"),
    "o4": ("IV", "study", [("sofya", 780, 860, 2.4)], None, "", "", "Sofya alone with a little book, waiting for her uncle"),
    "o5": ("V", "morn", [("yeremeyevna", 720, 850, 1.9), ("sofya", 870, 850, 1.9, F), ("prostakova", 520, 840, 1.9, P)], None, "", "", "Sofya being dragged to the carriage at dawn"),
    "pigs": ("I", "sty", [("skotinin", 450, 850, 2.2, P)], "Люблю свиней, сестрица", "Skotinin's one passion", "Единственная страсть Скотинина", "Skotinin among his beloved pigs"),
    "letter": ("I", "room", [("prostakova", 520, 860, 2.2, P), ("sofya", 900, 850, 2.1, F), ("prostakov", 1200, 840, 1.9, F)], "Я получила сейчас радостное известие", "A letter from Starodum", "Письмо от Стародума", "Sofya holding the letter from her uncle before the alarmed Prostakovs"),
    "reading": ("I", "room", [("pravdin", 800, 860, 2.2), ("prostakova", 440, 850, 2.1), ("sofya", 1100, 840, 1.9, F), ("skotinin", 1350, 850, 1.9, F)], "Если вы приказываете", "Ten thousand a year", "Десять тысяч дохода", "Pravdin reading the letter aloud to the Prostakovs, Skotinin and Sofya"),
    "stare": ("II", "yard", [("skotinin", 700, 850, 2.3), ("mitrofan", 960, 850, 2.2, F), ("yeremeyevna", 1190, 850, 1.9, F)], "Еще раз: гляди на меня прямее", "Uncle and nephew", "Дядя и племянник", "Skotinin and Mitrofan goggling at each other while Yeremeyevna looks on"),
    "defend": ("II", "yard", [("skotinin", 520, 850, 2.2), ("yeremeyevna", 850, 850, 2.1, FP), ("mitrofan", 1070, 850, 2.0, F)], "Издохну на месте", "The nurse stands guard", "Мама не выдаст дитя", "Yeremeyevna shielding Mitrofan from Skotinin"),
    "tutors": ("II", "room", [("kuteikin", 520, 860, 2.1), ("tsyfirkin", 790, 860, 2.1), ("prostakova", 1080, 850, 2.0, F), ("mitrofan", 1310, 840, 1.9, F)], "Дому владыке мир", "The tutors arrive", "Пришли учители", "Kuteikin and Tsyfirkin greeting Mrs. Prostakova and Mitrofan"),
    "talk": ("III", "study", [("starodum", 660, 860, 2.3, P), ("pravdin", 990, 860, 2.2, F)], "Отец мой непрестанно мне твердил", "“Have a heart, have a soul”", "«Имей сердце, имей душу»", "Starodum talking with Pravdin"),
    "brawl": ("III", "room", [("skotinin", 540, 850, 2.2, P), ("prostakova", 790, 860, 2.2, FP), ("milon", 1000, 850, 2.1, F), ("starodum", 1310, 850, 2.0, F)], "Пусти! Пусти, батюшка!", "Brother and sister", "Брат и сестрица", "Milon holding Mrs. Prostakova back from her brother as Starodum laughs"),
    "sums": ("III", "room", [("tsyfirkin", 560, 860, 2.2, P), ("mitrofan", 900, 860, 2.2, F), ("prostakova", 1190, 850, 2.0, F)], "Дошло дело до дележа", "A sum about three hundred roubles", "Задача о трехстах рублях", "Tsyfirkin setting Mitrofan a sum while his mother sews a purse"),
    "tutorfight": ("III", "room", [("vralman", 1180, 850, 2.1), ("kuteikin", 640, 860, 2.1, P), ("tsyfirkin", 370, 850, 2.1, P)], "Раскрою тебе рожу напятеро", "Science comes to blows", "Учители дерутся", "Tsyfirkin with a slate and Kuteikin with a Book of Hours chasing Vralman"),
    "advice": ("IV", "study", [("starodum", 640, 860, 2.3), ("sofya", 960, 860, 2.2, F)], "Ты теперь в тех летах", "An uncle's counsel", "Наставления дяди", "Starodum giving counsel to Sofya"),
    "exam": ("IV", "room", [("mitrofan", 700, 860, 2.3, P), ("prostakova", 440, 850, 2.1), ("starodum", 1040, 850, 2.0, F), ("pravdin", 1290, 850, 2.0, F)], "Дверь, например, какое имя", "The examination", "Экзамен", "Mitrofan examined in grammar, pointing at the door"),
    "plot": ("IV", "room", [("prostakova", 560, 870, 2.4, P), ("prostakov", 920, 850, 2.0, F), ("mitrofan", 1130, 850, 2.0, F), ("yeremeyevna", 1350, 840, 1.9, F)], "Все ко мне!", "A plot for six o'clock", "Заговор на шесть часов", "Mrs. Prostakova giving orders to her household"),
    "sword": ("V", "morn", [("milon", 700, 860, 2.3, P), ("sofya", 450, 850, 2.1), ("yeremeyevna", 1150, 840, 1.9, F)], "Не смей никто подойти", "Milon to the rescue", "Милон спасает Софью", "Milon with drawn sword defending Sofya"),
    "knees": ("V", "room", [("prostakova", 640, 870, 2.3, {"kneel": True}), ("mitrofan", 390, 860, 2.0, {"kneel": True}), ("starodum", 1000, 850, 2.2, F), ("sofya", 1210, 850, 2.0, F), ("pravdin", 1420, 850, 2.0, F)], "Батюшки, виновата!", "“Mine is the sin!”", "«Мой грех!»", "Mrs. Prostakova and Mitrofan on their knees before Starodum, Sofya and Pravdin"),
    "coachman": ("V", "room", [("vralman", 700, 870, 2.2, {"kneel": True}), ("starodum", 940, 850, 2.2, F), ("pravdin", 1240, 850, 2.0, F)], "мой милостифый хосподин", "The tutor was a coachman", "Учитель оказался кучером", "Vralman recognising his old master Starodum"),
    "ending": ("V", "eve", [("prostakova", 700, 870, 2.3, {"kneel": True}), ("mitrofan", 960, 850, 2.1, FP), ("starodum", 1230, 840, 1.9, F), ("sofya", 1400, 830, 1.8, F)], "Один ты остался у меня", "No son left", "«Нет у меня сына!»", "Mitrofan shaking off his mother as Starodum and Sofya look on"),
}


def sword(x, y): return f'<path d="M{x} {y} l150 -90" stroke="#e8ecf0" stroke-width="10" stroke-linecap="round"/><path d="M{x+6} {y-24} l24 40" stroke="#e3b85c" stroke-width="10"/>'


LETTER = '<g transform="translate({x} {y}) rotate(-12)"><rect x="-34" y="-22" width="68" height="44" fill="#f8f2e0" stroke="#7a6a4a" stroke-width="3"/><path d="M-34 -22 L0 4 L34 -22" fill="none" stroke="#7a6a4a" stroke-width="3"/><circle cy="4" r="7" fill="#a03a32"/></g>'
BOOK = '<g transform="translate({x} {y})"><path d="M-40 -18 Q-20 -30 0 -18 Q20 -30 40 -18 L40 26 Q20 14 0 26 Q-20 14 -40 26 Z" fill="#f8f2e0" stroke="#7a2f2a" stroke-width="6"/></g>'
SLATE = '<g transform="translate({x} {y}) rotate({a})"><rect x="-55" y="-40" width="110" height="80" fill="#2e3438" stroke="#8a6a46" stroke-width="10"/><path d="M-28 -8 h16 M-4 -8 h24 M-30 14 h50" stroke="#e8ecf0" stroke-width="4"/></g>'
EXTRA = {
    "pigs": S.lantern(-200, -200) + pig(850, 790, 1.5, True) + pig(1140, 830, 1.8) + pig(1420, 760, 1.2, True),
    "o2": "", "o3": carriage(330, 830), "o4": BOOK.format(x=870, y=650), "o5": carriage(1270, 830),
    "letter": LETTER.format(x=825, y=655), "reading": LETTER.format(x=850, y=660),
    "tutors": BOOK.format(x=600, y=660) + SLATE.format(x=860, y=680, a=10), "sums": SLATE.format(x=830, y=660, a=-8),
    "tutorfight": SLATE.format(x=465, y=640, a=25) + BOOK.format(x=730, y=660), "sword": sword(780, 610), "advice": BOOK.format(x=1010, y=660),
}
EXTRA["pigs"] = pig(850, 790, 1.5, True) + pig(1140, 840, 1.8) + pig(1420, 750, 1.2, True)


def cover(lang):
    d, b = S.room("day", 9)
    kb = b + person("prostakova", 640, 872, 2.55, pose=1) + person("mitrofan", 950, 872, 2.6) + pig(1300, 850, 1.1, True)
    body = f'<rect width="3000" height="3000" fill="#3a2430"/><g transform="translate(0 1313) scale(1.875)">{kb}</g>'
    a, t = ("DENIS FONVIZIN", "The Minor") if lang == "en" else ("ДЕНИС ФОНВИЗИН", "Недоросль")
    fs = 420 if lang == "en" else 440
    sty_ = f'font-family="Georgia, serif" text-anchor="middle" fill="{PAPER}" stroke="#241418" stroke-width="10" paint-order="stroke"'
    body += (f'<text x="1500" y="360" font-family="Georgia, serif" text-anchor="middle" fill="#f0d68a" font-size="120" letter-spacing="22">{a}</text>'
             f'<text x="1500" y="880" {sty_} font-weight="bold" font-size="{fs}">{t}</text><rect x="1200" y="1030" width="600" height="8" fill="#f0d68a"/><rect x="1330" y="1060" width="340" height="5" fill="#f0d68a"/>')
    return svg(body, d, 3000, 3000)


def main():
    os.makedirs("art/png", exist_ok=True)
    names = sys.argv[1:] or list(PICS) + ["cover", "cover_ru"]
    for k, name in enumerate(PICS):
        act, kind, people = PICS[name][:3]
        open(f"art/{name}.svg", "w", encoding="utf-8").write(scene(kind, people, EXTRA.get(name, ""), 10 + k))
    for name, lang in (("cover", "en"), ("cover_ru", "ru")):
        open(f"art/{name}.svg", "w", encoding="utf-8").write(cover(lang))
    for n in names:
        S.render(n)
    print("rendered", len(names))


if __name__ == "__main__":
    main()
