#!/usr/bin/env python3
"""Illustrations for «Доходное место / A Profitable Position» as flat SVG in the house style of the other plays (helpers of the-storm and
a-month-in-the-country), rendered to art/png with headless Chrome. PICS: name -> (act, set, figures, anchor, caption_en, caption_ru, alt).
anchor = None for an act opener, else a piece of the Russian paragraph after which the framed picture stands."""
import importlib.util, os, sys
sys.dont_write_bytecode = True        # nothing is written outside this folder
HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("storm", os.path.join(HERE, "..", "the-storm", "make_art_storm.py"))
S = importlib.util.module_from_spec(spec)
spec.loader.exec_module(S)       # only the helpers are used
os.chdir(HERE)
M, L, svg, grad, person, PAPER = S.M, S.L, S.svg, S.grad, S.person, S.PAPER

M.LOOK.update({
    "vyshnevsky": L("m", "#b8b2a6", "#20242e", "#20242e", .98, 1.15, "bald"), "anna": L("f", "#3a241a", "#5a3a6a", "#46285a", .98, .9, "bun"),
    "zhadov": L("m", "#5a3a1e", "#3a5a4a", "#2a2a30", 1.04, .92, "side"), "yusov": L("m", "#a8a090", "#2e3a5a", "#24262e", .96, 1.3, "bald"),
    "belogubov": L("m", "#8a5a26", "#9a6a3a", "#4a4034", .96, .9, "tousled"), "anton": L("m", "#2a2020", "#7a2a2a", "#2a2a2a", 1.02, .95, "livery"),
    "kukushkina": L("f", "#8a8480", "#7a3a3a", "#5a2a2a", .97, 1.2, "cap"), "polina": L("f", "#8a5a30", "#e8c8c0", "#d8a8a8", .93, .85, "curls"),
    "yulinka": L("f", "#4a2e1c", "#e8e0c0", "#8a9a6a", .95, .85, "braid"), "stesha": L("f", "#6a4a2a", "#e8e2d0", "#4a5a7a", .9, .9, "cap"),
    "mykin": L("m", "#2a2018", "#5a5448", "#3a3630", 1.0, .95, "beard"), "dosuzhev": L("m", "#1a1410", "#5a2a3a", "#2a2430", 1.02, 1.05, "tousled"),
})
F = {"flip": True}
UP = {"pose": 1}
KNEEL = {"kneel": True}
UPF = {"pose": 1, "flip": True}


def floor(col, y=660):
    return (f'<rect y="{y}" width="1600" height="{900-y}" fill="{col}"/>'
            + "".join(f'<line x1="0" y1="{v}" x2="1600" y2="{v}" stroke="#000" stroke-opacity=".16" stroke-width="3"/>' for v in (715, 780, 850)))


def window(x, y, w=200, h=300, sky="#bfe0f0", curtain=None):
    g = (f'<rect x="{x-14}" y="{y-14}" width="{w+28}" height="{h+28}" fill="#efe2c4"/><rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{sky}"/>'
         f'<rect x="{x+w/2-4}" y="{y}" width="8" height="{h}" fill="#efe2c4"/><rect x="{x}" y="{y+h*.38}" width="{w}" height="8" fill="#efe2c4"/>')
    if curtain:
        g += f'<path d="M{x-30} {y-30} H{x+40} Q{x+30} {y+h*.6} {x-30} {y+h+30} Z" fill="{curtain}"/><path d="M{x+w+30} {y-30} H{x+w-40} Q{x+w-30} {y+h*.6} {x+w+30} {y+h+30} Z" fill="{curtain}"/>'
    return g


def mirror(x):
    return (f'<rect x="{x}" y="120" width="190" height="390" rx="90" fill="#c79a4a"/><rect x="{x+16}" y="136" width="158" height="358" rx="76" fill="#cfe0e4"/>'
            f'<path d="M{x+40} 420 L{x+130} 190" stroke="#fff" stroke-width="14" opacity=".55"/><rect x="{x-20}" y="545" width="230" height="18" fill="#5a3a26"/>'
            f'<rect x="{x}" y="563" width="14" height="110" fill="#4a3020"/><rect x="{x+176}" y="563" width="14" height="110" fill="#4a3020"/>')


def hall(seed):
    d = grad("h", "#7a2f34", "#5a2028")
    b = '<rect width="1600" height="900" fill="url(#h)"/>' + "".join(f'<rect x="{x}" y="0" width="6" height="660" fill="#e3b85c" opacity=".18"/>' for x in range(20, 1600, 90))
    b += mirror(150) + mirror(1260) + '<rect x="660" y="90" width="280" height="580" fill="#efe2c4"/><rect x="680" y="112" width="115" height="558" fill="#d8c8a0"/><rect x="805" y="112" width="115" height="558" fill="#d8c8a0"/><circle cx="780" cy="420" r="9" fill="#c79a4a"/><circle cx="820" cy="420" r="9" fill="#c79a4a"/>'
    b += floor("#8a5a34") + '<polygon points="520,700 1080,700 1260,900 340,900" fill="#2a4a5a" opacity=".85"/><polygon points="560,730 1040,730 1170,870 430,870" fill="none" stroke="#e3b85c" stroke-width="8"/>'
    return d, b


def parlour(seed):
    d = grad("p", "#a8b89a", "#8a9a7e")
    b = '<rect width="1600" height="900" fill="url(#p)"/>' + "".join(f'<circle cx="{x}" cy="{y}" r="6" fill="#efe2c4" opacity=".35"/>' for x in range(40, 1600, 80) for y in range(40, 640, 80))
    b += window(120, 180, curtain="#b85a5a") + mirror(1270) + '<rect x="700" y="110" width="200" height="560" fill="#7a5236"/><rect x="720" y="134" width="160" height="230" fill="#8a6040"/><rect x="720" y="390" width="160" height="260" fill="#8a6040"/>'
    b += floor("#7a5a3a") + '<rect x="380" y="520" width="280" height="90" rx="30" fill="#8a3a4a"/><rect x="370" y="590" width="300" height="60" rx="18" fill="#a04a5a"/><rect x="390" y="650" width="18" height="34" fill="#4a3020"/><rect x="632" y="650" width="18" height="34" fill="#4a3020"/>'
    return d, b


def organ():
    g = '<rect x="660" y="170" width="300" height="500" fill="#5a3422"/><rect x="640" y="140" width="340" height="44" fill="#3a2014"/><rect x="690" y="210" width="240" height="220" fill="#c79a4a"/>'
    g += "".join(f'<rect x="{x}" y="{235+abs(x-804)//3}" width="14" height="{180-abs(x-804)//3}" rx="7" fill="#e8e0c8"/>' for x in range(708, 912, 26))
    return g + '<circle cx="810" cy="540" r="60" fill="#3a2014"/><path d="M810 540 L866 516" stroke="#e3b85c" stroke-width="12"/><circle cx="866" cy="516" r="13" fill="#e3b85c"/>'


def tavern(seed):
    d = grad("v", "#8a6a3a", "#5a4026")
    b = '<rect width="1600" height="900" fill="url(#v)"/><rect x="1240" y="130" width="260" height="540" fill="#e9b85a"/><rect x="1225" y="115" width="290" height="20" fill="#3a2014"/>'
    b += '<rect x="60" y="230" width="300" height="20" fill="#3a2014"/>' + "".join(f'<circle cx="{x}" cy="262" r="9" fill="#c79a4a"/>' for x in range(90, 340, 60))
    b += '<path d="M110 270 q40 20 30 230 l-90 0 q10 -200 60 -230 Z" fill="#26262e"/>' + organ()
    b += "".join(f'<circle cx="{x}" cy="90" r="70" fill="#ffd060" opacity=".18"/><circle cx="{x}" cy="90" r="20" fill="#ffe08a"/><line x1="{x}" y1="0" x2="{x}" y2="70" stroke="#3a2014" stroke-width="5"/>' for x in (460, 1100))
    return d, b + floor("#6a4a30")


def poor(seed):
    d = grad("q", "#9a9486", "#7e786c")
    b = '<rect width="1600" height="900" fill="url(#q)"/><path d="M430 80 l30 60 -18 40 26 70" stroke="#000" stroke-opacity=".25" stroke-width="4" fill="none"/><path d="M1120 420 l-20 50 24 30" stroke="#000" stroke-opacity=".25" stroke-width="4" fill="none"/>'
    b += window(1180, 190, 230, 300, "#c8d4e0") + '<rect x="190" y="200" width="150" height="220" fill="#4a3020"/><rect x="204" y="214" width="122" height="192" fill="#b8ccd2"/><path d="M225 380 L300 240" stroke="#fff" stroke-width="10" opacity=".5"/>'
    return d, b + floor("#6e5a44")


SETS = {"hall": hall, "parlour": parlour, "tavern": tavern, "poor": poor}


def table(x, y, s=1.0, kind="papers"):
    g = f'<g transform="translate({x} {y}) scale({s})"><rect x="-130" y="-92" width="260" height="16" fill="#5a3a2c"/><rect x="-116" y="-76" width="14" height="76" fill="#4a3020"/><rect x="102" y="-76" width="14" height="76" fill="#4a3020"/>'
    if kind == "papers":
        g += '<rect x="-90" y="-104" width="80" height="12" fill="#f4efe4"/><rect x="-84" y="-114" width="80" height="10" fill="#e8e0cc"/><rect x="30" y="-118" width="34" height="26" fill="#2a2a30"/><path d="M46 -118 L92 -176" stroke="#f4efe4" stroke-width="7"/>'
    elif kind == "wine":
        g += '<rect x="-20" y="-160" width="30" height="68" rx="8" fill="#24503a"/><rect x="-11" y="-186" width="12" height="30" fill="#e3b85c"/>'
        g += "".join(f'<path d="M{i} -130 h34 l-13 22 v12 h-8 v-12 Z" fill="#f4e4a0" stroke="#c9a23a" stroke-width="2"/>' for i in (-74, 40))
    elif kind == "tea":
        g += '<path d="M-56 -92 Q-66 -140 -24 -142 Q18 -140 8 -92 Z" fill="#f6f2e8"/><path d="M6 -124 L40 -138 L12 -108 Z" fill="#f6f2e8"/><rect x="34" y="-114" width="28" height="22" rx="4" fill="#f6f2e8"/><rect x="72" y="-114" width="28" height="22" rx="4" fill="#f6f2e8"/>'
    elif kind == "cards":
        g += "".join(f'<rect x="{i}" y="-112" width="24" height="34" rx="3" fill="#f6f2e8" transform="rotate({r} {i} -95)"/><circle cx="{i+12}" cy="-96" r="5" fill="#a8432e"/>' for i, r in ((-60, -8), (-28, 4), (6, -3), (40, 9)))
    return g + '</g>'


def bonnet(x, y):
    return (f'<g transform="translate({x} {y})"><circle r="70" fill="#ffe08a" opacity=".2"/><path d="M-34 8 Q-32 -38 6 -38 Q42 -34 38 8 Z" fill="#c4433a"/><ellipse cx="2" cy="10" rx="52" ry="10" fill="#a8332e"/>'
            '<circle cx="24" cy="-24" r="11" fill="#f4efe4"/><path d="M-20 12 q-8 30 -18 38 M18 12 q8 30 18 38" stroke="#f4efe4" stroke-width="6" fill="none"/></g>')


def letters(x, y):
    return f'<g transform="translate({x} {y}) rotate(-12)"><rect x="-44" y="-28" width="88" height="56" fill="#f6f2e8"/><path d="M-44 -28 L0 8 L44 -28" fill="none" stroke="#8a7a62" stroke-width="4"/><circle cx="0" cy="8" r="9" fill="#a8332e"/></g>'


def wheel(x, y, r=130):
    g = f'<g transform="translate({x} {y})" stroke="#e3b85c" fill="none"><circle r="{r}" stroke-width="14"/><circle r="16" fill="#e3b85c"/>'
    g += "".join(f'<line x1="0" y1="0" x2="{a}" y2="{b}" stroke-width="8"/>' for a, b in ((0, -r), (0, r), (-r, 0), (r, 0), (-92, -92), (92, 92), (-92, 92), (92, -92)))
    return g + "".join(f'<circle cx="{a}" cy="{b-18}" r="15" fill="#e6bf9a" stroke="none"/><path d="M{a-16} {b+22} L{a} {b-6} L{a+16} {b+22} Z" fill="#2a2a34" stroke="none"/>' for a, b in ((0, -r), (r, 0), (-r, 0))) + '</g>'


def notes(x, y): return "".join(f'<g transform="translate({x+a} {y+b}) rotate({c})" fill="#ffe8a0"><circle r="12"/><rect x="8" y="-52" width="6" height="52"/><rect x="8" y="-54" width="24" height="8"/></g>' for a, b, c in ((0, 0, -10), (110, -60, 8), (-90, -80, 4)))


def scene(kind, people, extra="", seed=1):
    d, b = SETS[kind](seed)
    fg = "".join(person(p[0], p[1], p[2], p[3], **(p[4] if len(p) > 4 else {})) for p in sorted(people, key=lambda p: p[2]))
    return svg(b + fg + extra, d)


PICS = {
    # ---- act openers
    "o1": ("I", "hall", [("vyshnevsky", 600, 850, 2.2), ("anna", 1020, 850, 2.2, F)], None, "", "", "Vyshnevsky and his young wife in the great room of their house"),
    "o2": ("II", "parlour", [("yulinka", 800, 850, 2.1), ("polina", 1040, 850, 2.1, F), ("stesha", 1280, 830, 1.9, F)], None, "", "", "Yulinka, Polina and the maid before the mirror in Kukushkina's drawing room"),
    "o3": ("III", "tavern", [("zhadov", 400, 860, 2.1), ("mykin", 1140, 860, 2.0, F)], None, "", "", "Zhadov and his friend Mykin in a tavern with a mechanical organ"),
    "o4": ("IV", "poor", [("polina", 1000, 850, 2.3)], None, "", "", "Polina alone by the window in a very poor room"),
    "o5": ("V", "hall", [("anna", 760, 860, 2.3, UP), ("anton", 1120, 840, 1.9, F)], None, "", "", "Anton bringing Vyshnevskaya a letter"),
    # ---- pictures inside the acts
    "kneel": ("I", "hall", [("vyshnevsky", 640, 870, 2.4, KNEEL), ("anna", 1010, 850, 2.2, F)], "Но ведь я вас люблю", "Vyshnevsky on his knees", "Вышневский на коленях", "Vyshnevsky kneeling before his wife"),
    "poverty": ("I", "hall", [("vyshnevsky", 520, 860, 2.2, UP), ("yusov", 290, 850, 2.0), ("zhadov", 1090, 860, 2.2, F)], "Благородная бедность хороша только на театре", "A lesson in practical life", "Урок практической жизни", "Vyshnevsky lecturing his nephew while Yusov listens"),
    "genius": ("I", "hall", [("yusov", 800, 860, 2.6, UP)], "Аристарх Владимирыч гений", "“A genius, a Napoleon!”", "«Гений, Наполеон»", "Yusov alone, praising his chief"),
    "sisters": ("II", "parlour", [("yulinka", 760, 850, 2.3, UP), ("polina", 1060, 850, 2.2, F)], "Надобно замечать из разговора", "The sisters compare suitors", "Сестры сравнивают женихов", "Yulinka instructing Polina about suitors"),
    "career": ("II", "parlour", [("kukushkina", 700, 860, 2.2), ("yusov", 1050, 860, 2.2, F)], "Я вам доложу, какая игра природы", "Yusov tells of his rise", "Юсов рассказывает, как вышел в люди", "Yusov telling Kukushkina how he rose in the service"),
    "riddle": ("II", "parlour", [("zhadov", 720, 860, 2.2), ("polina", 1010, 850, 2.2, F)], "А можно счесть звезды на небе", "“Can one count the stars?”", "«А можно счесть звезды на небе?»", "Zhadov and Polina in the drawing room"),
    "friends": ("III", "tavern", [("zhadov", 520, 860, 2.2), ("mykin", 1080, 860, 2.2, F)], "Жаль мне тебя", "Old friends over tea", "Старые приятели за чаем", "Zhadov and Mykin talking over tea"),
    "dance": ("III", "tavern", [("yusov", 800, 860, 2.4, UP), ("belogubov", 1180, 850, 2.0, F), ("zhadov", 300, 860, 2.0)], "Юсов пляшет", "Yusov dances", "Юсов пляшет", "Yusov dancing to the organ while Belogubov applauds"),
    "vodka": ("III", "tavern", [("dosuzhev", 620, 860, 2.3, UP), ("zhadov", 990, 860, 2.2, F)], "Стал я им писать по их вкусу", "Dosuzhev's trade", "Ремесло Досужева", "Dosuzhev and Zhadov drinking in the tavern"),
    "hat": ("IV", "poor", [("yulinka", 620, 850, 2.3, UP), ("polina", 1010, 850, 2.2, F)], "Ах, какая прелесть", "The new bonnet", "Новая шляпка", "Yulinka giving Polina a new bonnet"),
    "ideals": ("IV", "poor", [("zhadov", 620, 860, 2.3, UP), ("polina", 1030, 850, 2.2, F)], "Всегда, Полина, во все времена", "Zhadov pleads his convictions", "Жадов говорит о своих убеждениях", "Zhadov speaking ardently to Polina, who does not understand"),
    "song": ("IV", "poor", [("zhadov", 660, 860, 2.3, UP), ("polina", 1000, 850, 2.2, F)], "Бери, большой тут нет науки", "The bribe-taker's song", "Песенка взяточника", "Zhadov singing the bribe-taker's song to Polina"),
    "wheel": ("V", "hall", [("yusov", 560, 860, 2.3, UP), ("anna", 1100, 850, 2.1, F)], "Чуден в свете человек", "The wheel of Fortune", "Колесо фортуны", "Yusov describing the wheel of Fortune to Vyshnevskaya"),
    "letters": ("V", "hall", [("vyshnevsky", 500, 860, 2.2, UP), ("anna", 1040, 860, 2.3, F), ("yusov", 1330, 850, 1.9, F)], "Вот вам доказательство моих слов", "The letters", "Письма", "Vyshnevsky throwing the envelope of letters before his wife"),
    "answer": ("V", "hall", [("zhadov", 760, 860, 2.4, UP), ("vyshnevsky", 1140, 860, 2.1, F), ("polina", 450, 850, 2.0), ("anna", 250, 850, 2.0)], "Я буду ждать того времени", "Zhadov's answer", "Ответ Жадова", "Zhadov refusing the profitable position before his uncle"),
}
EXTRA = {"o2": "", "o3": table(770, 870, 1.3, "tea"), "o4": table(1260, 870, 1.3, "cards"), "o5": letters(940, 610), "poverty": "", "genius": "",
         "career": table(875, 890, 1.1, "tea"), "friends": table(800, 870, 1.5, "tea"), "dance": notes(560, 400), "vodka": table(805, 880, 1.3, "wine"),
         "hat": bonnet(815, 560), "ideals": table(280, 880, 1.2, "papers"), "song": bonnet(1180, 330), "wheel": wheel(830, 300), "letters": letters(780, 640)}


def cover(lang):
    d, b = hall(7)
    b += table(1150, 880, 1.8, "papers") + person("zhadov", 640, 880, 2.8) + person("polina", 960, 870, 2.4, flip=True)
    body = f'<rect width="3000" height="3000" fill="#3a1820"/><g transform="translate(0 1313) scale(1.875)">{b}</g>'
    a, ls = ("ALEXANDER OSTROVSKY", ["A Profitable", "Position"]) if lang == "en" else ("АЛЕКСАНДР ОСТРОВСКИЙ", ["Доходное", "место"])
    sty = f'font-family="Georgia, serif" text-anchor="middle" fill="{PAPER}" stroke="#141a2a" stroke-width="10" paint-order="stroke"'
    body += f'<text x="1500" y="330" font-family="Georgia, serif" text-anchor="middle" fill="#f0d68a" font-size="{110 if lang=="en" else 104}" letter-spacing="22">{a}</text>'
    body += "".join(f'<text x="1500" y="{y}" {sty} font-weight="bold" font-size="{340 if lang=="en" else 380}">{t}</text>' for t, y in zip(ls, (760, 1140)))
    body += '<rect x="1200" y="1230" width="600" height="8" fill="#f0d68a"/><rect x="1330" y="1260" width="340" height="5" fill="#f0d68a"/>'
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
        S.render(n)
    print("rendered", len(names))


if __name__ == "__main__":
    main()
