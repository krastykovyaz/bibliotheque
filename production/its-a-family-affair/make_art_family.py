#!/usr/bin/env python3
"""Illustrations for «Свои люди — сочтёмся! / It's a Family Affair» as flat SVG in the house style of the other plays (the helpers of the-storm and
a-month-in-the-country), rendered to art/png with headless Chrome. PICS: name -> (act, set, figures, anchor, caption_en, caption_ru, alt). anchor = None
for an act opener, else a piece of the Russian paragraph after which the framed picture stands."""
import importlib.util, os, sys
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("storm", os.path.join(HERE, "..", "the-storm", "make_art_storm.py"))
S = importlib.util.module_from_spec(spec); spec.loader.exec_module(S)       # only the helpers are used
os.chdir(HERE)
M, L, svg, grad, person, PAPER = S.M, S.L, S.svg, S.grad, S.person, S.PAPER

M.LOOK.update({
    "bolshov": L("m", "#8a7a6a", "#2a3448", "#22222c", 1.03, 1.45, "beard"), "agrafena": L("f", "#6a5a4a", "#7a3a5a", "#5a2a44", .96, 1.25, "cap"),
    "lipochka": L("f", "#6a3a22", "#e8a0b0", "#e8a0b0", .95, .9, "curls"), "lipa4": L("f", "#6a3a22", "#5a8ab0", "#4a7a9e", .97, 1.0, "cap"),
    "podkhalyuzin": L("m", "#5a3a1e", "#5a5a4a", "#3a3a30", .99, .95, "side"), "podkhalyuzin4": L("m", "#5a3a1e", "#2e5a48", "#c9b78e", 1.0, 1.0, "side"),
    "ustinya": L("f", "#3a241a", "#c4702e", "#3f6a4a", .97, 1.25, "cap"), "fominishna": L("f", "#c8c4bc", "#6a5a4a", "#4a4034", .9, 1.05, "cap"),
    "rispo": L("m", "#8a8480", "#3a3a3a", "#2a2a2a", .93, .85, "bald"), "tishka": L("m", "#b8863a", "#b8433a", "#3a3a4a", .68, .75, "tousled"),
})
S.SCARF.update({"fominishna": "#8a8a92", "ustinya": "#e3b85c"})
F = {"flip": True}
SIT = {"pose": 1}


def parlour(seed=2):
    return S.room("day", seed)


def office(seed=3):
    d = grad("o", "#b0946a", "#8a6e4a")
    b = '<rect width="1600" height="900" fill="url(#o)"/><rect y="650" width="1600" height="250" fill="#5a3c2a"/>'
    b += "".join(f'<line x1="0" y1="{y}" x2="1600" y2="{y}" stroke="#000" stroke-opacity=".18" stroke-width="3"/>' for y in (710, 780, 855))
    b += "".join(f'<polygon points="{20+i*52},{650-i*56} {150+i*52},{650-i*56} {150+i*52},{662-i*56} {20+i*52},{662-i*56}" fill="#4a3020"/><rect x="{20+i*52}" y="{662-i*56}" width="52" height="{56}" fill="#6a4630"/>' for i in range(8))
    b += '<line x1="40" y1="540" x2="450" y2="100" stroke="#3a2418" stroke-width="14"/>'
    b += '<rect x="640" y="130" width="200" height="520" fill="#6a4630"/><rect x="658" y="150" width="164" height="220" fill="#7a5236"/><rect x="658" y="394" width="164" height="236" fill="#7a5236"/><circle cx="808" cy="410" r="9" fill="#e3b85c"/>'
    for y in (150, 270, 390):
        b += f'<rect x="1230" y="{y+90}" width="330" height="14" fill="#4a3020"/>' + "".join(f'<rect x="{x}" y="{y+90-h}" width="30" height="{h}" fill="{c}"/>' for x, h, c in ((1250, 74, "#7a2f2a"), (1284, 66, "#2f5d4a"), (1318, 80, "#4a3a52"), (1370, 60, "#c7a574"), (1420, 76, "#7a2f2a"), (1500, 70, "#3a5a7a")))
    b += '<rect x="930" y="190" width="200" height="240" fill="#efe2c4"/><rect x="944" y="204" width="172" height="212" fill="#bfe0f0"/><rect x="1026" y="204" width="8" height="212" fill="#efe2c4"/><rect x="944" y="300" width="172" height="8" fill="#efe2c4"/>'
    return d, b


def salon(seed=4):
    d = grad("g", "#8fb0a0", "#6f9080")
    b = '<rect width="1600" height="900" fill="url(#g)"/><rect y="640" width="1600" height="260" fill="#8a6246"/>'
    b += "".join(f'<circle cx="{x}" cy="{y}" r="7" fill="#e3b85c" opacity=".5"/>' for x in range(40, 1600, 90) for y in range(60, 600, 90))
    b += M.window(110, 150, 260, 380, curtain="#a8432e") + M.window(1230, 150, 260, 380, curtain="#a8432e")
    b += '<rect x="660" y="110" width="280" height="400" fill="#e3b85c"/><rect x="682" y="132" width="236" height="356" fill="#cfe0e8"/><path d="M700 470 L900 150" stroke="#fff" stroke-width="16" opacity=".5"/>'
    b += '<rect x="640" y="520" width="320" height="24" fill="#5a2a1a"/><rect x="660" y="544" width="18" height="120" fill="#5a2a1a"/><rect x="922" y="544" width="18" height="120" fill="#5a2a1a"/>'
    b += '<ellipse cx="800" cy="800" rx="560" ry="80" fill="#8a2f3a" opacity=".85"/><ellipse cx="800" cy="800" rx="460" ry="56" fill="none" stroke="#e3b85c" stroke-width="8"/>'
    return d, b


SETS = {"parlour": parlour, "office": office, "salon": salon}


def scene(kind, people, extra="", seed=1):
    d, b = SETS[kind](seed)
    fg = "".join(person(p[0], p[1], p[2], p[3], **(p[4] if len(p) > 4 else {})) for p in sorted(people, key=lambda p: p[2]))
    return svg(b + fg + extra, d)


def armchair(x, y): return f'<g transform="translate({x} {y})"><rect x="-110" y="-290" width="220" height="200" rx="60" fill="#7a2f2a"/><rect x="-130" y="-130" width="260" height="80" rx="24" fill="#8a3a32"/><rect x="-110" y="-56" width="18" height="56" fill="#3a2416"/><rect x="92" y="-56" width="18" height="56" fill="#3a2416"/></g>'
def table(x, y, s=1.0, what="vodka"):
    g = f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="0" cy="-130" rx="130" ry="24" fill="#efe6d0"/><rect x="-9" y="-128" width="18" height="128" fill="#4a3020"/><rect x="-60" y="-8" width="120" height="8" fill="#4a3020"/>'
    if what == "wine":
        g += '<rect x="-60" y="-200" width="28" height="66" rx="8" fill="#24503a"/><rect x="-52" y="-228" width="12" height="32" fill="#e3b85c"/>'
        g += "".join(f'<path d="M{i} -186 L{i+30} -186 L{i+19} -158 L{i+19} -138 L{i+11} -138 L{i+11} -158 Z" fill="#f4e4a0" stroke="#c9a23a" stroke-width="2"/>' for i in (0, 46))
    else:
        g += '<path d="M-60 -136 Q-66 -176 -44 -180 L-44 -204 L-30 -204 L-30 -180 Q-8 -176 -14 -136 Z" fill="#cfe4ea" stroke="#6a8a94" stroke-width="3"/><rect x="20" y="-164" width="18" height="28" fill="#cfe4ea" stroke="#6a8a94" stroke-width="3"/><ellipse cx="82" cy="-138" rx="30" ry="9" fill="#fff"/><circle cx="82" cy="-146" r="10" fill="#c4702e"/>'
    return g + '</g>'
def paper(x, y, s=1.0): return f'<g transform="translate({x} {y}) scale({s}) rotate(-7)"><rect x="-60" y="-44" width="120" height="88" fill="#f6f2e4" stroke="#8a7a5a" stroke-width="3"/>' + "".join(f'<line x1="-46" y1="{i}" x2="46" y2="{i}" stroke="#5a4a3a" stroke-width="5"/>' for i in (-24, -6, 12, 28)) + '</g>'
def brush(x, y): return f'<g transform="translate({x} {y}) rotate(22)"><rect x="-6" y="-190" width="12" height="190" fill="#8a6a3a"/><rect x="-44" y="-6" width="88" height="24" fill="#5a3a22"/><path d="M-44 18 L-52 50 L52 50 L44 18 Z" fill="#c9a85a"/></g>'
def coat(x, y): return f'<g transform="translate({x} {y})"><circle cx="0" cy="30" r="90" fill="#ffe08a" opacity=".22"/><path d="M-34 -40 L34 -40 L66 90 L-66 90 Z" fill="#4a2e1c"/><path d="M-34 -40 Q0 -6 34 -40 Q22 -58 0 -58 Q-22 -58 -34 -40 Z" fill="#8a6040"/></g>'
def dress(x, y, c): return f'<g transform="translate({x} {y})"><path d="M-22 0 L22 0 L18 44 L70 170 L-70 170 L-18 44 Z" fill="{c}"/><rect x="-24" y="40" width="48" height="10" fill="#e3b85c"/></g>'
def note(x, y): return f'<g transform="translate({x} {y})"><rect x="-34" y="-20" width="68" height="40" fill="#c9d8a8" stroke="#5a6a3a" stroke-width="4"/><circle r="10" fill="#5a6a3a"/></g>'
def kneeling(x, y, s):
    k = M.LOOK["podkhalyuzin"]
    return (f'<g transform="translate({x} {y}) scale({-s} {s})"><ellipse cx="0" cy="2" rx="70" ry="10" fill="#000" opacity=".18"/>'
            f'<path d="M-52 -18 H4 V0 H-52 Z M-2 -56 H38 V-38 H-2 Z M22 -56 H40 V0 H22 Z" fill="{k["bot"]}"/><rect x="-62" y="-16" width="14" height="16" fill="#17120f"/><rect x="20" y="-8" width="28" height="10" fill="#17120f"/>'
            f'<path d="M-24 -120 L22 -120 L14 -42 L-28 -40 Z" fill="{k["top"]}"/><path d="M12 -110 L48 -92 L66 -108 L72 -100 L50 -78 L10 -94 Z" fill="{k["top"]}"/><circle cx="70" cy="-107" r="7" fill="{S.SKIN}"/>'
            f'<ellipse cx="0" cy="-142" rx="17" ry="19" fill="{S.SKIN}"/><path d="M-18 -146 Q-18 -168 0 -168 Q18 -168 18 -146 Q8 -158 0 -158 Q-8 -158 -18 -146 Z" fill="{k["hair"]}"/>'
            '<circle cx="4" cy="-142" r="2" fill="#2a1f1a"/><circle cx="13" cy="-142" r="2" fill="#2a1f1a"/></g>')
def bars(): return "".join(f'<rect x="{x}" y="60" width="14" height="300" fill="#22222a"/>' for x in range(1244, 1490, 44))


PICS = {
    # ---- act openers
    "o1": ("I", "parlour", [("lipochka", 640, 850, 2.5, SIT)], None, "", "", "Lipochka practising the waltz alone in the parlour of her father's house"),
    "o2": ("II", "office", [("tishka", 800, 860, 2.6)], None, "", "", "Tishka with a brush in Bolshov's office, the staircase behind him"),
    "o3": ("III", "parlour", [("bolshov", 560, 850, 2.2)], None, "", "", "Bolshov yawning over his life in the parlour"),
    "o4": ("IV", "salon", [("lipa4", 330, 850, 2.2), ("podkhalyuzin4", 930, 850, 2.3, F), ("tishka", 1120, 860, 2.2, F)], None, "", "", "The new couple's rich drawing room: Podkhalyuzin before the looking-glass, Tishka tugging his coat straight"),
    # ---- pictures inside the acts
    "quarrel": ("I", "parlour", [("lipochka", 590, 850, 2.2, SIT), ("agrafena", 960, 850, 2.2, F)], "Лучше об стол лбом стучи", "Mother and daughter", "Матушка и дочка", "Agrafena Kondratyevna chasing her dancing daughter"),
    "matchmaker": ("I", "parlour", [("ustinya", 1000, 850, 2.2, F), ("lipochka", 420, 850, 2.1), ("agrafena", 680, 850, 2.1)], "Уф, фа, фа", "The matchmaker arrives", "Приход свахи", "Ustinya Naumovna, the matchmaker, out of breath from the stairs"),
    "gazette": ("I", "parlour", [("bolshov", 620, 850, 2.2, SIT), ("rispo", 940, 860, 2.1, F), ("podkhalyuzin", 300, 850, 2.0)], "Объявления казенные", "Bankrupts in the Gazette", "Банкроты в «Ведомостях»", "Bolshov reading the list of bankrupts aloud from the newspaper"),
    "love": ("I", "parlour", [("bolshov", 600, 850, 2.3), ("podkhalyuzin", 1000, 850, 2.2, F)], "любишь ты меня?", "“Do you love me, Lazar?”", "«Любишь ты меня?»", "Bolshov and his clerk Podkhalyuzin face to face"),
    "bargain": ("II", "office", [("podkhalyuzin", 560, 860, 2.2), ("rispo", 1010, 860, 2.2, F)], "много ли вам Самсон Силыч обещали", "Buying the attorney", "Стряпчего перекупают", "Podkhalyuzin and Rispolozhensky bargaining over a table with vodka"),
    "sable": ("II", "office", [("podkhalyuzin", 580, 860, 2.2), ("ustinya", 1050, 860, 2.2, F)], "Хотите две тысячи рублей и шубу соболью", "Two thousand and a sable coat", "Две тысячи и соболья шуба", "Podkhalyuzin tempting the matchmaker with a sable coat"),
    "blessing": ("II", "office", [("bolshov", 700, 860, 2.3), ("podkhalyuzin", 1040, 860, 2.0, F)], "Владей, Фаддей", "The master gives his word", "Хозяин дает слово", "Bolshov promising his daughter to his clerk"),
    "finery": ("III", "parlour", [("agrafena", 500, 850, 2.2), ("lipochka", 790, 850, 2.3), ("bolshov", 1180, 860, 2.2, F)], "как я дочку-то вырядила", "Dressed for the suitor", "Нарядили для жениха", "Agrafena Kondratyevna showing off her daughter in her finery"),
    "betrothal": ("III", "parlour", [("lipochka", 470, 850, 2.2), ("bolshov", 770, 850, 2.3), ("podkhalyuzin", 1070, 850, 2.2, F)], "Ну, Липа, давай руку", "The betrothal by force", "Сговор силой", "Bolshov joining the hands of his unwilling daughter and his clerk"),
    "knees": ("III", "parlour", [("lipochka", 610, 870, 2.3)], "Вот у вас какая жилетка скверная", "“What a horrid waistcoat”", "«Какая жилетка скверная»", "Podkhalyuzin on his knees before Lipochka"),
    "family": ("III", "parlour", [("bolshov", 330, 850, 2.2), ("lipochka", 640, 850, 2.1), ("podkhalyuzin", 900, 850, 2.1, F), ("agrafena", 1270, 850, 2.1, F)], "Свои люди — сочтемся", "A family affair", "Свои люди — сочтемся", "The family drinking to the betrothal"),
    "dresses": ("IV", "salon", [("lipa4", 620, 850, 2.3), ("ustinya", 1010, 850, 2.2, F)], "подвенечное блондовое", "Counting the dresses", "Счет платьям", "The new Madame Podkhalyuzin counting her dresses to the matchmaker"),
    "hundred": ("IV", "salon", [("podkhalyuzin4", 600, 850, 2.3), ("ustinya", 1010, 850, 2.3, F)], "Ты мне полторы тысячи обещал", "A hundred instead of fifteen hundred", "Сто вместо полутора тысяч", "The matchmaker indignant over a single banknote"),
    "pit": ("IV", "salon", [("bolshov", 700, 850, 2.3), ("podkhalyuzin4", 1060, 850, 2.2, F), ("lipa4", 370, 850, 2.1), ("agrafena", 1340, 850, 2.0, F)], "А вы подумайте, каково мне теперь", "The father from the debtors' prison", "Отец из долговой ямы", "Bolshov pleading with his daughter and son-in-law"),
    "public": ("IV", "salon", [("rispo", 800, 860, 2.6), ("podkhalyuzin4", 1140, 850, 2.2, F), ("tishka", 430, 860, 2.4)], "почтеннейшая публика", "“Most honourable public!”", "«Почтеннейшая публика!»", "Rispolozhensky appealing to the audience, Podkhalyuzin behind him"),
}
EXTRA = {"o2": brush(930, 660), "o3": armchair(560, 860) + person("bolshov", 560, 850, 2.2), "o4": "", "gazette": paper(700, 600, 1.2) + table(1190, 880, 1.2), "bargain": table(785, 890, 1.4),
         "sable": coat(830, 440), "finery": "", "family": table(770, 890, 1.2, "wine"), "dresses": dress(1330, 480, "#7a3a5a") + dress(260, 480, "#e8dcc6"),
         "hundred": note(805, 560), "pit": bars()}
EXTRA["knees"] = kneeling(950, 870, 2.3)


def cover(lang):
    d, b = parlour(7)
    kb = b + person("bolshov", 420, 870, 2.5) + person("lipochka", 830, 880, 2.6) + person("podkhalyuzin", 1220, 870, 2.5, flip=True) + table(1490, 890, 1.1)
    body = f'<rect width="3000" height="3000" fill="#3a1f24"/><g transform="translate(0 1313) scale(1.875)">{kb}</g>'
    a, ls, fs = ("ALEXANDER OSTROVSKY", ["It’s a", "Family Affair"], 340) if lang == "en" else ("АЛЕКСАНДР ОСТРОВСКИЙ", ["Свои люди —", "сочтёмся!"], 330)
    sty = f'font-family="Georgia, serif" text-anchor="middle" fill="{PAPER}" stroke="#1a0e10" stroke-width="10" paint-order="stroke"'
    body += f'<text x="1500" y="300" font-family="Georgia, serif" text-anchor="middle" fill="#f0d68a" font-size="{110 if lang=="en" else 104}" letter-spacing="22">{a}</text>'
    body += "".join(f'<text x="1500" y="{y}" {sty} font-weight="bold" font-size="{fs}">{t}</text>' for t, y in zip(ls, (730, 1120)))
    body += '<rect x="1200" y="1200" width="600" height="8" fill="#f0d68a"/><rect x="1330" y="1230" width="340" height="5" fill="#f0d68a"/>'
    return svg(body, d, 3000, 3000)


def main():
    os.makedirs("art/png", exist_ok=True)
    names = sys.argv[1:] or list(PICS) + ["cover", "cover_ru"]
    for k, name in enumerate(PICS):
        act, kind, people = PICS[name][:3]
        if name == "o3": people = []          # drawn after the armchair
        open(f"art/{name}.svg", "w", encoding="utf-8").write(scene(kind, people, EXTRA.get(name, ""), 20 + k))
    for name, lang in (("cover", "en"), ("cover_ru", "ru")):
        open(f"art/{name}.svg", "w", encoding="utf-8").write(cover(lang))
    for n in names:
        S.render(n)
    print("rendered", len(names))


if __name__ == "__main__":
    main()
