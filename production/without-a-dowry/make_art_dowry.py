#!/usr/bin/env python3
"""Illustrations for «Бесприданница / Without a Dowry» as flat SVG in the house style of the other plays (the helpers of the-storm and a-month-in-the-country),
rendered to art/png with headless Chrome. PICS: name -> (act, set, figures, anchor, caption_en, caption_ru, alt). anchor = None for an act opener, else a
piece of the Russian paragraph after which the framed picture stands."""
import importlib.util, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("storm", os.path.join(HERE, "..", "the-storm", "make_art_storm.py"))
S = importlib.util.module_from_spec(spec); spec.loader.exec_module(S)       # only the helpers are used
os.chdir(HERE)
M, L, R, svg, grad, person, PAPER = S.M, S.L, S.R, S.svg, S.grad, S.person, S.PAPER

M.LOOK.update({
    "larisa": L("f", "#4a2e1c", "#f4efe4", "#e8e0d2", .97, .9, "braid"), "ogudalova": L("f", "#3a241a", "#7a2f5a", "#5a2444", .98, 1.1, "cap"),
    "paratov": L("m", "#5a3a1e", "#f0ead8", "#2e2e38", 1.07, 1.05, "side"), "karandyshev": L("m", "#6a5030", "#3a3a3a", "#2a2a2a", .95, .9, "side"),
    "knurov": L("m", "#9a968e", "#1e2430", "#1e2430", 1.02, 1.4, "beard"), "vozhevatov": L("m", "#8a5a26", "#8a7a5a", "#5a4e3a", 1.0, .95, "tousled"),
    "robinson": L("m", "#2a1a10", "#6a3a2a", "#3a3a4a", .94, 1.05, "tousled"), "gavrilo": L("m", "#4a3a2a", "#e8e2d0", "#2a2a2a", .98, 1.15, "beard"),
    "ivan": L("m", "#8a6a3a", "#e8e2d0", "#2a2a34", .96, .9, "side"), "ilya": L("m", "#14100c", "#8a2a2a", "#1e1e24", 1.02, 1.0, "beard"),
    "aunt": L("f", "#8a8480", "#4a4a52", "#3a3a42", .93, 1.2, "cap"), "gypsy": L("f", "#14100c", "#c4433a", "#3a6a4a", .95, .95, "braid"),
})
S.SCARF.update({"aunt": "#6a5a6a", "gypsy": "#e3b85c"})
F = {"flip": True}
SIT = {"pose": 1}


def steamer(x, y, s=1.0):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-170 0 H170 L140 42 H-140 Z" fill="#efe6d0"/><rect x="-100" y="-46" width="190" height="46" fill="#d8ccb0"/>'
            + "".join(f'<rect x="{i}" y="-34" width="14" height="18" fill="#5a4a3a"/>' for i in range(-86, 80, 30))
            + '<circle cx="-20" cy="10" r="38" fill="#a8432e"/><rect x="10" y="-108" width="26" height="62" fill="#2a2a2e"/><circle cx="40" cy="-130" r="24" fill="#fff" opacity=".6"/><circle cx="80" cy="-146" r="32" fill="#fff" opacity=".45"/></g>')


def table(x, y, s=1.0, champagne=False):
    g = f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="0" cy="-130" rx="130" ry="24" fill="#efe6d0"/><rect x="-9" y="-128" width="18" height="128" fill="#4a3020"/><rect x="-60" y="-8" width="120" height="8" fill="#4a3020"/>'
    if champagne:
        g += "".join(f'<rect x="{i}" y="-196" width="26" height="62" rx="6" fill="#24503a"/><rect x="{i+8}" y="-222" width="10" height="30" fill="#e3b85c"/>' for i in (-60,))
        g += "".join(f'<path d="M{i} -182 L{i+30} -182 L{i+19} -156 L{i+19} -136 L{i+11} -136 L{i+11} -156 Z" fill="#f4e4a0" stroke="#c9a23a" stroke-width="2"/>' for i in (0, 46))
    else:
        g += '<path d="M-56 -138 Q-66 -186 -24 -188 Q18 -186 8 -138 Z" fill="#f6f2e8"/><path d="M6 -172 L36 -184 L12 -156 Z" fill="#f6f2e8"/><rect x="34" y="-158" width="28" height="22" rx="4" fill="#f6f2e8"/><rect x="72" y="-158" width="28" height="22" rx="4" fill="#f6f2e8"/>'
    return g + '</g>'


def railing():
    return "".join(f'<line x1="{x}" y1="700" x2="{x}" y2="590" stroke="#26262e" stroke-width="7"/>' for x in range(20, 1600, 44)) + '<line x1="0" y1="594" x2="1600" y2="594" stroke="#26262e" stroke-width="12"/><line x1="0" y1="690" x2="1600" y2="690" stroke="#26262e" stroke-width="9"/>'


def boulevard(tone, seed=1, cafe=True, boat=True):
    d, b = S.volga(tone, seed)
    if boat: b += steamer(560, 500, .8)
    if cafe:
        lit = "#ffd870" if tone == "dusk" else "#e9b85a"
        b += f'<rect x="1270" y="250" width="330" height="420" fill="#c9a878"/><polygon points="1240,256 1430,150 1620,256" fill="#7a3a2a"/><rect x="1262" y="330" width="338" height="46" fill="#a8432e"/>'
        b += "".join(f'<path d="M{x} 376 L{x+42} 376 L{x+21} 404 Z" fill="#a8432e"/>' for x in range(1262, 1600, 42))
        b += f'<rect x="1310" y="430" width="100" height="240" fill="{lit}"/><rect x="1450" y="430" width="100" height="140" fill="{lit}"/>'
    b += '<rect y="700" width="1600" height="200" fill="#a8906a"/>'
    if tone == "dusk": b += "".join(f'<circle cx="{x}" cy="230" r="46" fill="#ffd060" opacity=".22"/><circle cx="{x}" cy="230" r="14" fill="#ffe08a"/>' for x in (300, 780))
    return d, b + railing()


def salon(tone, seed=2):
    d, b = S.room("day", seed)
    b += '<rect x="30" y="555" width="200" height="120" fill="#8c7e66" opacity="0"/><path d="M40 470 H300 V560 H40 Z" fill="#241610"/><rect x="50" y="560" width="18" height="130" fill="#241610"/><rect x="272" y="560" width="18" height="130" fill="#241610"/><rect x="60" y="540" width="220" height="20" fill="#f4efe4"/>'
    return d, b


def study(tone, seed=3):
    d = grad("y", "#8a6a4a", "#6a4a34")
    b = '<rect width="1600" height="900" fill="url(#y)"/><rect y="650" width="1600" height="250" fill="#4a3022"/>'
    b += '<rect x="520" y="70" width="560" height="460" fill="#7a2a2a"/><rect x="545" y="95" width="510" height="410" fill="none" stroke="#e3b85c" stroke-width="10"/><polygon points="800,130 1000,300 800,470 600,300" fill="#2a4a5a"/><polygon points="800,200 910,300 800,400 690,300" fill="#e3b85c"/>'
    b += '<path d="M610 150 Q780 260 990 460" stroke="#d8d8de" stroke-width="12" fill="none"/><path d="M990 150 Q820 260 610 460" stroke="#d8d8de" stroke-width="12" fill="none"/>'
    b += "".join(f'<g transform="translate({x} {y}) scale({k} 1)"><path d="M0 0 H110 V20 H40 L34 62 H4 L14 20 H0 Z" fill="#1e1e24"/></g>' for x, y, k in ((600, 270, 1), (1000, 270, -1)))
    b += '<rect x="480" y="560" width="640" height="130" rx="20" fill="#3f5a3a"/><rect x="480" y="520" width="640" height="70" rx="24" fill="#4f6a46"/>'
    for x in (90, 1330):
        b += f'<rect x="{x}" y="140" width="180" height="520" fill="#5a3a26"/><rect x="{x+18}" y="160" width="144" height="210" fill="#6a4630"/><rect x="{x+18}" y="400" width="144" height="240" fill="#6a4630"/>'
    return d, b


def night(tone, seed=4):
    d, b = boulevard("dusk", seed)
    r = R(seed)
    b += "".join(f'<circle cx="{r.randint(0,1240)}" cy="{r.randint(10,300)}" r="{r.choice([2,3])}" fill="#fff6d0"/>' for _ in range(70))
    b += "".join(f'<circle cx="{x}" cy="{y}" r="9" fill="{c}"/><circle cx="{x}" cy="{y}" r="24" fill="{c}" opacity=".3"/>' for x, y, c in ((470, 485, "#ff7a5a"), (540, 470, "#ffe08a"), (610, 480, "#8ae0a0"), (680, 490, "#8ab8ff")))
    return d, b


SETS = {"boulevard": lambda s: boulevard("day", s), "evening": lambda s: boulevard("eve", s), "salon": lambda s: salon("day", s), "study": lambda s: study("", s), "night": lambda s: night("", s)}


def scene(kind, people, extra="", seed=1):
    d, b = SETS[kind](seed)
    fg = "".join(person(p[0], p[1], p[2], p[3], **(p[4] if len(p) > 4 else {})) for p in sorted(people, key=lambda p: p[2]))
    if kind == "night": fg += '<rect width="1600" height="900" fill="#101a40" opacity=".14"/>'
    return svg(b + fg + extra, d)


def guitar(x, y): return S.GUITAR.format(x=x, y=y)
def pistol(x, y): return f'<g transform="translate({x} {y})"><path d="M0 0 H92 V18 H34 L28 56 H0 L10 18 H0 Z" fill="#1e1e24"/></g>'
def box(x, y): return f'<g transform="translate({x} {y})"><rect x="-32" y="-20" width="64" height="40" fill="#5a2a3a"/><rect x="-32" y="-30" width="64" height="12" fill="#7a3a4a"/><circle cx="-12" cy="0" r="8" fill="#f0d060"/><circle cx="12" cy="0" r="8" fill="#dff0ff"/></g><circle cx="{x}" cy="{y}" r="60" fill="#ffe08a" opacity=".18"/>'
def coin(x, y): return f'<circle cx="{x}" cy="{y}" r="62" fill="#ffe08a" opacity=".2"/><circle cx="{x}" cy="{y}" r="22" fill="#d9a53a" stroke="#8a6a20" stroke-width="5"/>'


PICS = {
    # ---- act openers
    "o1": ("I", "boulevard", [("gavrilo", 1180, 850, 1.9, F), ("ivan", 960, 840, 1.8), ("knurov", 320, 860, 2.0)], None, "", "", "Gavrilo and Ivan outside the coffee house on the boulevard above the Volga, Knurov taking his walk"),
    "o2": ("II", "salon", [("ogudalova", 660, 850, 2.1), ("knurov", 1100, 860, 2.2, F)], None, "", "", "Ogudalova receiving Knurov in her drawing room"),
    "o3": ("III", "study", [("aunt", 420, 860, 2.0), ("ivan", 1200, 860, 2.0, F)], None, "", "", "Karandyshev's aunt and Ivan in the study hung with weapons"),
    "o4": ("IV", "night", [("robinson", 1060, 850, 2.0, F), ("ivan", 700, 840, 1.9)], None, "", "", "Robinson and Ivan outside the coffee house on a summer night"),
    # ---- pictures inside the acts
    "teapots": ("I", "boulevard", [("knurov", 520, 850, 2.1), ("vozhevatov", 1040, 850, 2.0, F)], "только в чайники он разольет", "Champagne in teapots", "Шампанское в чайниках", "Knurov and Vozhevatov drinking champagne from a teapot"),
    "rail": ("I", "boulevard", [("larisa", 700, 850, 2.3), ("karandyshev", 990, 850, 2.0, F)], "Меня так и манит за Волгу", "Larisa looks across the Volga", "Лариса смотрит за Волгу", "Larisa and Karandyshev at the railing above the river"),
    "arrival": ("I", "boulevard", [("paratov", 640, 850, 2.3, SIT), ("robinson", 340, 850, 2.0), ("knurov", 940, 850, 2.0, F), ("vozhevatov", 1160, 840, 1.9, F)], "Рекомендую: Робинзон", "Paratov comes ashore", "Паратов сходит на берег", "Paratov presenting Robinson to Knurov and Vozhevatov"),
    "present": ("II", "salon", [("ogudalova", 620, 850, 2.1), ("knurov", 1060, 860, 2.2, F)], "Оцените, Мокий Парменыч", "The birthday present", "Подарок ко дню рождения", "Knurov weighing up the jewels Ogudalova wants for her daughter"),
    "guitar": ("II", "salon", [("larisa", 640, 850, 2.2), ("ilya", 1040, 850, 2.1, F)], "Илья, наладь мне", "Ilya tunes the guitar", "Илья настраивает гитару", "The gypsy Ilya tuning Larisa's guitar"),
    "meeting": ("II", "salon", [("paratov", 590, 850, 2.3), ("larisa", 960, 850, 2.2, F)], "Ничтожество вам имя", "After a year apart", "Встреча через год", "Paratov and Larisa alone in the drawing room"),
    "cigars": ("III", "study", [("paratov", 560, 860, 2.2, SIT), ("karandyshev", 890, 860, 2.1, F), ("robinson", 1180, 860, 2.0, F)], "Так вот кто виноват", "The Turkish weapons", "Турецкое оружие", "Paratov mocking Karandyshev's weapons"),
    "song": ("III", "study", [("larisa", 680, 860, 2.2), ("ilya", 960, 860, 2.0, F), ("paratov", 290, 860, 2.1), ("knurov", 1300, 860, 2.0, F)], "Разочарованному чужды", "Larisa sings", "Лариса поет", "Larisa singing to Ilya's guitar"),
    "toast": ("III", "study", [("karandyshev", 760, 860, 2.3, SIT), ("paratov", 440, 860, 2.0), ("vozhevatov", 1110, 860, 2.0, F)], "Господа, я предлагаю тост за Ларису Дмитриевну", "The bridegroom's toast", "Тост жениха", "Karandyshev proposing the health of his bride"),
    "coin": ("IV", "night", [("knurov", 610, 850, 2.2), ("vozhevatov", 1000, 850, 2.1, F)], "Орел или решетка", "Heads or tails", "Орел или решетка", "Knurov and Vozhevatov tossing a coin"),
    "golden": ("IV", "night", [("paratov", 620, 850, 2.3, SIT), ("larisa", 990, 850, 2.2, F)], "Вот золотые цепи", "The golden chains", "Золотые цепи", "Paratov showing Larisa his engagement ring"),
    "alone": ("IV", "night", [("larisa", 760, 860, 2.6)], "Расставаться с жизнью совсем не так просто", "Alone at the railing", "Одна у решетки", "Larisa alone by the railing at night"),
    "thing": ("IV", "night", [("larisa", 590, 850, 2.2), ("karandyshev", 1000, 850, 2.1, F)], "Наконец слово для меня найдено", "“I am a thing!”", "«Я вещь!»", "Larisa and Karandyshev facing each other"),
}
EXTRA = {"teapots": table(780, 850, 1.4), "present": box(850, 560), "guitar": guitar(960, 610), "song": guitar(870, 640), "toast": table(930, 880, 1.3, champagne=True),
         "coin": coin(805, 520), "golden": coin(780, 560), "o4": table(880, 860, 1.2, champagne=True)}


def cover(lang):
    d, b = S.volga("dusk", 7)
    b += steamer(1180, 520, .9)
    b += "".join(f'<circle cx="{x}" cy="{y}" r="10" fill="#ffe08a"/>' for x, y in ((1090, 505), (1150, 505), (1210, 505), (1270, 505)))
    kb = b + person("larisa", 700, 880, 2.8)
    body = f'<rect width="3000" height="3000" fill="#232848"/><g transform="translate(0 1313) scale(1.875)">{kb}</g>'
    a, ls = ("ALEXANDER OSTROVSKY", ["Without", "a Dowry"]) if lang == "en" else ("АЛЕКСАНДР ОСТРОВСКИЙ", ["Беспри-", "данница"])
    sty = f'font-family="Georgia, serif" text-anchor="middle" fill="{PAPER}" stroke="#141a2a" stroke-width="10" paint-order="stroke"'
    body += f'<text x="1500" y="330" font-family="Georgia, serif" text-anchor="middle" fill="#f0d68a" font-size="{110 if lang=="en" else 104}" letter-spacing="22">{a}</text>'
    if lang == "en":
        body += "".join(f'<text x="1500" y="{y}" {sty} font-weight="bold" font-size="400">{t}</text>' for t, y in zip(ls, (800, 1210)))
    else:
        body += f'<text x="1500" y="900" {sty} font-weight="bold" font-size="310">Бесприданница</text>'
    y = 1310 if lang == "en" else 1080
    body += f'<rect x="1200" y="{y}" width="600" height="8" fill="#f0d68a"/><rect x="1330" y="{y+30}" width="340" height="5" fill="#f0d68a"/>'
    return svg(body, d, 3000, 3000)


def main():
    os.makedirs("art/png", exist_ok=True)
    names = sys.argv[1:] or list(PICS) + ["cover", "cover_ru"]
    for k, name in enumerate(PICS):
        act, kind, people = PICS[name][:3]
        open(f"art/{name}.svg", "w", encoding="utf-8").write(scene(kind, people, EXTRA.get(name, ""), 20 + k))
    for name, lang in (("cover", "en"), ("cover_ru", "ru")):
        open(f"art/{name}.svg", "w", encoding="utf-8").write(cover(lang))
    for n in names:
        S.HERE = HERE
        S.render(n)
    print("rendered", len(names))


if __name__ == "__main__":
    main()
