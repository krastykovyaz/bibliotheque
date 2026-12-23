#!/usr/bin/env python3
"""Illustrations for «Горе от ума / Woe from Wit» as flat SVG in the house style of the other plays (figure drawing of A Month in the Country), rendered
to art/png with headless Chrome. PICS: name -> (act, set, figures, anchor, caption_en, caption_ru, alt). anchor = None for an act opener, else a piece
of the Russian paragraph after which the framed picture stands.  Run:  python make_art_wit.py [name ...]"""
import importlib.util, os, subprocess, sys, uuid
HERE = os.path.dirname(os.path.abspath(__file__))
os.chdir(HERE)
sys.dont_write_bytecode = True
spec = importlib.util.spec_from_file_location("mk", os.path.join(HERE, "..", "a-month-in-the-country", "make_art_month.py"))
M = importlib.util.module_from_spec(spec); spec.loader.exec_module(M)       # only the helpers are used
svg, grad, R, fig, SKIN, PAPER, INK, window = M.svg, M.grad, M.R, M.fig, M.SKIN, M.PAPER, M.INK, M.window


def L(sex, hair, top, bot, h=1.0, w=1.0, ex=""): return dict(sex=sex, hair=hair, top=top, bot=bot, h=h, w=w, ex=ex)


M.LOOK.update({
    "chatsky": L("m", "#3a2418", "#2c4a7a", "#c9b78e", 1.06, .9, "tousled"), "famusov": L("m", "#a8a29a", "#5a2a3a", "#2a2a30", 1.0, 1.35, "side"),
    "molchalin": L("m", "#8a6a3a", "#4a4a52", "#2a2a30", .97, .85, "side"), "skalozub": L("m", "#4a3020", "#2f5a3a", "#e8e2d0", 1.1, 1.2, "side"),
    "sophia": L("f", "#6a3a22", "#f1ece0", "#f1ece0", .96, .85, "curls"), "liza": L("f", "#a8763a", "#e8dcc6", "#b8555a", .93, .85, "braid"),
    "khlyostova": L("f", "#d8d4cc", "#6a2f5a", "#6a2f5a", .96, 1.3, "cap"), "natalya": L("f", "#2a2018", "#d99a5a", "#d99a5a", .95, .9, "curls"),
    "countess": L("f", "#e4e0d8", "#3a3a48", "#3a3a48", .84, 1.05, "cap"), "granddaughter": L("f", "#8a5a30", "#7a9a8a", "#7a9a8a", .95, .85, "bun"),
    "princess": L("f", "#5a3a2a", "#8a3a3a", "#8a3a3a", .97, 1.15, "bun"), "young1": L("f", "#c9a85a", "#c9d8ea", "#c9d8ea", .9, .85, "curls"),
    "young2": L("f", "#3a2a20", "#eac9d2", "#eac9d2", .88, .85, "bun"),
    "prince": L("m", "#d0ccc4", "#3f4a5a", "#2a2a30", .93, 1.0, "bald"), "platon": L("m", "#7a5a3a", "#6a5a48", "#3a3a34", 1.02, 1.15, "beard"),
    "zagoretsky": L("m", "#2a2020", "#7a5a2a", "#2a2a2a", .95, .9, "nose"), "repetilov": L("m", "#8a4a22", "#3a6a62", "#3a3a3a", 1.0, 1.1, "tousled"),
    "guest": L("m", "#3a2a20", "#26262e", "#26262e", 1.0, .95, "side"), "footman": L("m", "#4a3a2a", "#8a6a2a", "#3a2a2a", 1.0, .95, "livery"),
})


def person(who, x, y, s, flip=False, pose=0):
    g = fig(x, y, s, who, flip=flip, pose=pose)
    lk = M.LOOK[who]; sc = s * lk["h"]; w = lk["w"]
    o = f'<g transform="translate({x} {y}) scale({-sc if flip else sc} {sc})">'
    if who == "skalozub":        # a colonel: epaulettes, a gold collar, a row of buttons
        o += f'<rect x="{-42*w}" y="-138" width="{20*w}" height="10" rx="4" fill="#e3b85c"/><rect x="{22*w}" y="-138" width="{20*w}" height="10" rx="4" fill="#e3b85c"/>'
        o += '<rect x="-12" y="-134" width="24" height="8" fill="#e3b85c"/>' + "".join(f'<circle cx="0" cy="{y_}" r="4" fill="#e3b85c"/>' for y_ in (-112, -96, -80, -64))
        return g + o + "</g>"
    if who == "chatsky":
        return g + o + '<path d="M-10 -138 L10 -138 L4 -116 L-4 -116 Z" fill="#f8f4ea"/></g>'
    if who == "footman":
        return g
    return g


def S(x, y, s=1.0):   # a candlestick with a flame
    return (f'<g transform="translate({x} {y}) scale({s})"><circle cx="0" cy="-64" r="46" fill="#ffd98a" opacity=".22"/><rect x="-5" y="-48" width="10" height="44" fill="#f4eed8"/>'
            '<path d="M0 -78 Q12 -62 0 -50 Q-12 -62 0 -78 Z" fill="#ffc23a"/><rect x="-22" y="-6" width="44" height="8" fill="#c9a23a"/></g>')


def tallclock(x):
    return (f'<g transform="translate({x} 0)"><rect x="0" y="130" width="130" height="540" rx="10" fill="#5a3426"/><rect x="-12" y="118" width="154" height="30" fill="#3f2318"/>'
            '<circle cx="65" cy="220" r="48" fill="#f6ecd2" stroke="#c9a23a" stroke-width="8"/><path d="M65 220 L65 188 M65 220 L88 232" stroke="#2a1f1a" stroke-width="6"/>'
            '<rect x="32" y="300" width="66" height="250" fill="#2a1812"/><line x1="65" y1="300" x2="72" y2="490" stroke="#c9a23a" stroke-width="6"/><circle cx="73" cy="496" r="22" fill="#c9a23a"/></g>')


def door(x, w=220):
    return (f'<rect x="{x-14}" y="126" width="{w+28}" height="520" fill="#f4ead2"/><rect x="{x}" y="140" width="{w}" height="506" fill="#8a5a3a"/>'
            f'<rect x="{x+22}" y="166" width="{w-44}" height="200" fill="#9a6a46"/><rect x="{x+22}" y="390" width="{w-44}" height="230" fill="#9a6a46"/><circle cx="{x+w-34}" cy="410" r="10" fill="#e3b85c"/>')


def armchair(x, y, col="#7a3a3a"):
    return (f'<g transform="translate({x} {y})"><rect x="-90" y="-210" width="180" height="150" rx="40" fill="{col}"/><rect x="-110" y="-100" width="220" height="80" rx="22" fill="{col}"/>'
            '<rect x="-95" y="-22" width="16" height="30" fill="#3f2318"/><rect x="80" y="-22" width="16" height="30" fill="#3f2318"/></g>')


def parlor(tone, seed=1):
    """the drawing-room: the tall clock, the door to Sophia's room on the right, two windows"""
    wall, band, floor, sky = {"dawn": ("#b9b4c2", "#8d8298", "#6a4a40", "#f0b088"), "day": ("#ecdcbc", "#c7a574", "#8a6246", "#bfe0f0")}[tone]
    d = grad("w", wall, "#d8c39a" if tone == "day" else "#a89a9a")
    b = f'<rect width="1600" height="900" fill="url(#w)"/><rect y="560" width="1600" height="100" fill="{band}"/><rect y="640" width="1600" height="260" fill="{floor}"/>'
    b += "".join(f'<line x1="0" y1="{y}" x2="1600" y2="{y}" stroke="#000" stroke-opacity=".12" stroke-width="3"/>' for y in (700, 770, 850))
    b += window(140, 150, 200, 330, sky, "#7a3a4a") + window(440, 150, 200, 330, sky, "#7a3a4a")
    b += M.sunpatch(140, 200, 650, .18, 260) + M.sunpatch(440, 200, 650, .18, 260)
    b += '<rect x="770" y="170" width="190" height="240" fill="#c9a23a"/><rect x="784" y="184" width="162" height="212" fill="#4a5a4a"/><ellipse cx="865" cy="270" rx="36" ry="46" fill="#e6bf9a"/><path d="M815 396 Q865 300 915 396 Z" fill="#2a2a34"/>'
    b += tallclock(1060) + door(1290)
    return d, b


def ballroom(tone, seed=3):
    """the evening reception: columns, chandeliers, lighted wall, parquet"""
    r = R(seed)
    d = grad("b", "#7a2f34", "#b8655a")
    b = '<rect width="1600" height="900" fill="url(#b)"/><rect y="600" width="1600" height="300" fill="#a8763f"/>'
    b += "".join(f'<line x1="{x}" y1="600" x2="{int(x+(x-800)*.5)}" y2="900" stroke="#000" stroke-opacity=".16" stroke-width="3"/>' for x in range(0, 1601, 100))
    b += "".join(f'<line x1="0" y1="{y}" x2="1600" y2="{y}" stroke="#000" stroke-opacity=".14" stroke-width="3"/>' for y in (660, 740, 840))
    for x in (60, 420, 1100, 1460):
        b += f'<rect x="{x}" y="60" width="80" height="560" fill="#f1e6cc"/><rect x="{x}" y="60" width="20" height="560" fill="#000" opacity=".08"/><rect x="{x-16}" y="44" width="112" height="28" fill="#e3b85c"/><rect x="{x-16}" y="600" width="112" height="30" fill="#e3d4ae"/>'
    b += '<path d="M650 600 V280 Q800 130 950 280 V600 Z" fill="#f0c872"/><path d="M680 600 V290 Q800 175 920 290 V600 Z" fill="#f8dc96"/>'
    b += "".join(f'<circle cx="{r.randint(700,900)}" cy="{r.randint(430,470)}" r="16" fill="#8a5a48" opacity=".55"/><rect x="{x}" y="475" width="36" height="120" rx="14" fill="#8a5a48" opacity=".5"/>' for x in (715, 782, 850))
    for x in (270, 1330):
        b += f'<line x1="{x}" y1="0" x2="{x}" y2="110" stroke="#c9a23a" stroke-width="5"/><circle cx="{x}" cy="170" r="150" fill="#ffd98a" opacity=".16"/><path d="M{x-100} 160 Q{x} 250 {x+100} 160" fill="none" stroke="#e3b85c" stroke-width="10"/><circle cx="{x}" cy="132" r="24" fill="#e3b85c"/>'
        b += "".join(S(x + dx, 172 + (30 if dx == 0 else 0), .62) for dx in (-100, -50, 50, 100))
    return d, b


def entrance(tone, seed=4):
    """the grand entrance hall at night: the broad staircase, the porter's lodge on the right, Molchalin's door on the left"""
    d = grad("e", "#1d2038", "#4a4258")
    b = '<rect width="1600" height="900" fill="url(#e)"/><rect y="640" width="1600" height="260" fill="#544a48"/>'
    b += "".join(f'<line x1="0" y1="{y}" x2="1600" y2="{y}" stroke="#000" stroke-opacity=".25" stroke-width="3"/>' for y in (710, 790, 865))
    for i in range(12):
        y = 640 - i * 40; x = 470 + i * 28
        b += f'<rect x="{x}" y="{y-40}" width="{680-i*56}" height="40" fill="#8a7e74"/><rect x="{x}" y="{y-40}" width="{680-i*56}" height="7" fill="#c9bca8"/>'
    b += "".join(f'<line x1="{470+i*28}" y1="{640-i*40}" x2="{470+i*28}" y2="{560-i*40}" stroke="#c9a23a" stroke-width="6"/><line x1="{1150-i*28}" y1="{640-i*40}" x2="{1150-i*28}" y2="{560-i*40}" stroke="#c9a23a" stroke-width="6"/>' for i in range(12))
    b += '<path d="M470 560 L778 120 M1150 560 L842 120" stroke="#c9a23a" stroke-width="10" fill="none"/>'
    b += '<rect x="90" y="250" width="200" height="390" fill="#5a3a2c"/><rect x="112" y="275" width="156" height="150" fill="#6a4634"/><circle cx="258" cy="460" r="9" fill="#e3b85c"/>'
    b += '<rect x="1320" y="270" width="220" height="370" fill="#141220"/><rect x="1302" y="250" width="256" height="24" fill="#8a6a46"/><rect x="1320" y="274" width="60" height="366" fill="#5a3a2c"/>'
    for x in (380, 1230):
        b += f'<rect x="{x}" y="100" width="56" height="540" fill="#b8ac98"/><rect x="{x}" y="100" width="16" height="540" fill="#000" opacity=".15"/>' + S(x + 28, 300, 1.1)
    return d, b


SETS = {"dawn": lambda s: parlor("dawn", s), "day": lambda s: parlor("day", s), "ball": lambda s: ballroom("", s), "night": lambda s: entrance("", s)}


def scene(kind, people, extra="", seed=1):
    d, b = SETS[kind](seed)
    back, front = extra if isinstance(extra, tuple) else ("", extra)
    b += back
    for p in people:
        who, x, y, s = p[:4]
        kw = p[4] if len(p) > 4 else {}
        b += person(who, x, y, s, **kw)
    return svg(b + front, d)


F, P = {"flip": True}, {"pose": 1}
FP = {"flip": True, "pose": 1}

PICS = {
    # ---- act openers
    "o1": ("I", "dawn", [("liza", 860, 850, 2.3, P)], None, "", "", "Liza in the drawing-room at daybreak, beside the tall clock"),
    "o2": ("II", "day", [("famusov", 560, 850, 2.3, P), ("footman", 1000, 850, 2.1, F)], None, "", "", "Famusov dictating the entries for his almanac to the servant Petrushka"),
    "o3": ("III", "ball", [("princess", 250, 840, 1.9), ("young1", 420, 860, 1.9), ("young2", 560, 850, 1.9), ("chatsky", 820, 840, 1.9), ("sophia", 1040, 850, 1.95, F), ("zagoretsky", 1240, 840, 1.9, F), ("countess", 1420, 850, 1.95, F)], None, "", "", "Guests gathering for the evening at Famusov's house"),
    "o4": ("IV", "night", [("countess", 560, 860, 2.0), ("granddaughter", 760, 850, 2.0), ("footman", 1100, 850, 2.0, F)], None, "", "", "The guests leaving by the great staircase at night"),
    # ---- pictures inside the acts
    "caught": ("I", "day", [("famusov", 420, 850, 2.3, P), ("liza", 700, 840, 2.0, F), ("sophia", 960, 850, 2.2, F), ("molchalin", 1190, 850, 2.1, F)],
               "Друг. Нельзя ли для прогулок", "Famusov comes upon Sophia and Molchalin", "Фамусов застает Софию с Молчалиным", "Famusov scolding Sophia and Molchalin in the morning"),
    "arrival": ("I", "day", [("chatsky", 660, 850, 2.4, P), ("sophia", 940, 850, 2.3, F)],
                "Чуть свет уж на ногах!", "Chatsky arrives", "Приезд Чацкого", "Chatsky greeting Sophia after three years away"),
    "judges": ("II", "day", [("famusov", 330, 850, 2.2), ("skalozub", 640, 850, 2.2), ("chatsky", 1040, 850, 2.4, FP)],
               "А судьи кто?", "“And who are they who judge?”", "«А судьи кто?»", "Chatsky delivering his speech to Famusov and Colonel Skalozub"),
    "faint": ("II", "day", [("chatsky", 560, 850, 2.2), ("sophia", 800, 860, 2.1, F), ("liza", 990, 850, 2.1, F)],
              "упал! убился!", "Sophia faints at the window", "Софии дурно у окна", "Sophia fainting by the window between Chatsky and Liza"),
    "confess": ("III", "day", [("chatsky", 600, 850, 2.4, P), ("sophia", 960, 850, 2.3, F)],
                "Дождусь её и вынужу признанье", "“Which of the two?”", "Чацкий добивается признания", "Chatsky questioning Sophia"),
    "rumour": ("III", "ball", [("sophia", 300, 850, 2.1), ("zagoretsky", 640, 850, 2.1, F), ("countess", 920, 860, 2.1), ("khlyostova", 1150, 850, 2.1, F), ("famusov", 1380, 850, 2.1, F)],
               "С ума сошел? прошу покорно!", "The rumour goes round", "Слух пошел гулять", "The guests passing on the rumour that Chatsky is mad"),
    "frenchman": ("III", "ball", [("chatsky", 430, 850, 2.4, P), ("sophia", 700, 850, 2.1, F), ("guest", 1080, 830, 1.6), ("young1", 1220, 840, 1.6, F), ("guest", 1370, 830, 1.6, F), ("young2", 1500, 850, 1.6, F)],
                  "В той комнате незначущая встреча", "Chatsky speaks, and no one listens", "Чацкий говорит, а его не слушают", "Chatsky speaking to Sophia while the company waltzes"),
    "repetilov": ("IV", "night", [("repetilov", 700, 860, 2.3, P), ("chatsky", 1040, 850, 2.3, F), ("footman", 1430, 850, 1.9, F)],
                  "Тьфу! оплошал.", "Repetilov stumbles in", "Явление Репетилова", "Repetilov meeting Chatsky in the entrance hall"),
    "overheard": ("IV", "night", [("zagoretsky", 520, 860, 2.0), ("khlyostova", 760, 860, 2.1), ("natalya", 1000, 850, 2.0, F), ("chatsky", 1440, 850, 2.0, F)],
                  "Что это? слышал ли моими я ушами!", "Chatsky hears what they say of him", "Чацкий слышит, что о нем говорят", "Chatsky at the porter's lodge hearing the guests talk of his madness"),
    "night": ("IV", "night", [("molchalin", 500, 860, 2.2, P), ("liza", 750, 850, 2.1, F), ("sophia", 1120, 840, 2.2, F)],
              "Ужасный человек! себя я, стен стыжусь.", "Sophia learns the truth", "София узнает правду", "Sophia with a candle overhearing Molchalin and Liza"),
    "carriage": ("IV", "night", [("sophia", 420, 860, 2.0), ("famusov", 640, 860, 2.2), ("chatsky", 1200, 850, 2.4, P)],
                 "Карету мне, карету!", "“My carriage!”", "«Карету мне, карету!»", "Chatsky turning to leave Famusov's house for good"),
}
EXTRA = {"o1": (armchair(520, 850), ""), "judges": (armchair(230, 850), ""), "faint": (armchair(800, 870, "#3f6a52"), ""),
         "night": S(1220, 640, 1.4)}


def cover(lang):
    d, b = entrance("", 7)
    kb = b + person("sophia", 560, 870, 2.2) + person("molchalin", 330, 870, 2.1) + person("chatsky", 920, 880, 2.9, pose=1) + person("famusov", 1270, 870, 2.2, flip=True) + S(690, 640, 1.3)
    body = f'<rect width="3000" height="3000" fill="#1d2038"/><g transform="translate(0 1313) scale(1.875)">{kb}</g>'
    a, t = ("ALEXANDER GRIBOEDOV", "Woe from Wit") if lang == "en" else ("АЛЕКСАНДР ГРИБОЕДОВ", "Горе от ума")
    fs = 390 if lang == "en" else 420
    sty = f'font-family="Georgia, serif" text-anchor="middle" fill="{PAPER}" stroke="#141a2a" stroke-width="10" paint-order="stroke"'
    body += (f'<text x="1500" y="360" font-family="Georgia, serif" text-anchor="middle" fill="#f0d68a" font-size="{110 if lang=="en" else 104}" letter-spacing="22">{a}</text>'
             f'<text x="1500" y="880" {sty} font-weight="bold" font-size="{fs}">{t}</text><rect x="1200" y="1020" width="600" height="8" fill="#f0d68a"/><rect x="1330" y="1050" width="340" height="5" fill="#f0d68a"/>')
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
    if name.startswith("cover"):     # the print copy used by build_pdf.py is remade from the new picture
        from PIL import Image
        Image.open(png).convert("RGB").resize((1800, 1800), Image.LANCZOS).save(png[:-4] + "_print.png", optimize=True)


def main():
    os.makedirs("art/png", exist_ok=True)
    for k, name in enumerate(PICS):
        act, kind, people = PICS[name][:3]
        open(f"art/{name}.svg", "w", encoding="utf-8").write(scene(kind, people, EXTRA.get(name, ""), 10 + k))
    for name, lang in (("cover", "en"), ("cover_ru", "ru")):
        open(f"art/{name}.svg", "w", encoding="utf-8").write(cover(lang))
    names = sys.argv[1:] or list(PICS) + ["cover", "cover_ru"]
    for n in names:
        render(n)
    print("rendered", len(names))


if __name__ == "__main__":
    main()
