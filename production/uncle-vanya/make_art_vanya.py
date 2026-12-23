#!/usr/bin/env python3
"""Illustrations for "Uncle Vanya": flat SVG in the house style (reuses the figure, room and garden drawing code of make_art_month.py).
Acts: I the garden with the tea table and samovar (cloudy afternoon), II the dining-room at night (storm, candle), III the drawing-room (day),
IV Vanya's room-office (evening, lamp). Scenes are planned from the English voice script, only at units that exist in both languages. Writes art/*.svg and scenes_plan.json."""
import sys, json, os, collections, re
sys.path.insert(0, "../a-month-in-the-country")
import make_art_month as m
from make_art_month import svg, grad, fig, room, garden, window, INK, PAPER
os.makedirs("art", exist_ok=True)
m.LOOK.update({
    "SER": dict(sex="m", hair="#d8d4cc", top="#4a4a52", bot="#3a3a44", h=1.0, w=1.05, ex="beard"),
    "HEL": dict(sex="f", hair="#c9a050", top="#8a4a6a", bot="#8a4a6a", h=1.0, w=.95, ex="bun"),
    "SON": dict(sex="f", hair="#7a4a2a", top="#8aa0b8", bot="#8aa0b8", h=.93, w=.88, ex="braid"),
    "MAR_V": dict(sex="f", hair="#d8d4cc", top="#3a3a46", bot="#3a3a46", h=.9, w=1.05, ex="cap"),
    "VAN": dict(sex="m", hair="#6a4a30", top="#6a5a4a", bot="#3a3a3a", h=1.0, w=1.08, ex="beard"),
    "AST": dict(sex="m", hair="#4a3a28", top="#2e3a46", bot="#2a2a30", h=1.02, w=.95, ex="side"),
    "TEL": dict(sex="m", hair="#8a7a60", top="#8a7a58", bot="#4a4034", h=.96, w=.95, ex="bald"),
    "NAN": dict(sex="f", hair="#d8d4cc", top="#6a5a4a", bot="#6a5a4a", h=.86, w=1.05, ex="scarf"),
    "WRK": dict(sex="m", hair="#5a4a3a", top="#8a6a4a", bot="#3a3a3a", h=1.0, w=.95, ex=""),
    "WCH": dict(sex="m", hair="#5a4a3a", top="#3a3a3a", bot="#2a2a2a", h=1.0, w=1.0, ex=""),
})
ORDER = ["MAR_V", "NAN", "TEL", "SER", "HEL", "SON", "VAN", "AST", "WRK", "WCH"]
FULL = {"SER": "Serebrakoff", "HEL": "Helena", "SON": "Sonia", "MAR_V": "Mme. Voitskaya", "VAN": "Voitski", "AST": "Astroff", "TEL": "Telegin", "NAN": "Marina", "WRK": "the workman", "WCH": "the watchman"}
LOC = {"I": "the garden by the tea table", "II": "the dining-room at night", "III": "the drawing-room", "IV": "Voitski's room"}


def samovar(x, y, s=1.0):
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-70" y="-10" width="140" height="14" fill="#7a5a30"/><path d="M-50 -10 Q-70 -80 -40 -120 L40 -120 Q70 -80 50 -10 Z" fill="#c9962f"/>'
            f'<rect x="-22" y="-140" width="44" height="22" fill="#b8841f"/><circle cx="0" cy="-146" r="8" fill="#8a5a1a"/><path d="M50 -80 Q90 -80 84 -50" stroke="#8a5a1a" stroke-width="8" fill="none"/>'
            f'<path d="M-6 -150 Q-20 -180 0 -200 Q18 -220 4 -250" stroke="#fff" stroke-opacity=".6" stroke-width="8" fill="none"/></g>')


def tea_table(x, y):
    return (f'<ellipse cx="{x}" cy="{y}" rx="230" ry="38" fill="#e9dcc0"/><rect x="{x-12}" y="{y}" width="24" height="120" fill="#5a3a2c"/><ellipse cx="{x}" cy="{y}" rx="230" ry="38" fill="none" stroke="#b98f5e" stroke-width="6"/>'
            + samovar(x - 60, y - 6, .9) + f'<circle cx="{x+90}" cy="{y-8}" r="14" fill="#f4ecd8"/><circle cx="{x+130}" cy="{y-4}" r="12" fill="#f4ecd8"/>')


def guitar(x, y):
    return f'<g transform="translate({x} {y}) rotate(-20)"><ellipse cx="0" cy="0" rx="34" ry="44" fill="#a0602a"/><circle cx="0" cy="0" r="10" fill="#2a1a10"/><rect x="-5" y="-110" width="10" height="70" fill="#4a2e1a"/></g>'


def night(b, lamp=True):
    b += '<rect width="1600" height="900" fill="#0f1a3a" opacity=".62"/>'
    if lamp: b += '<circle cx="800" cy="640" r="520" fill="#ffc870" opacity=".16"/><circle cx="800" cy="640" r="260" fill="#ffd890" opacity=".14"/><rect x="786" y="610" width="28" height="60" fill="#e8d8b0"/><path d="M800 600 Q790 580 800 560 Q810 580 800 600" fill="#ffb040"/>'
    return b


def office(seed):
    d = grad("h", "#cdbfa0", "#a89878"); r = m.R(seed)
    b = '<rect width="1600" height="900" fill="url(#h)"/><rect y="620" width="1600" height="280" fill="#7a5a42"/>'
    b += window(1150, 160, 220, 300, "#1c2a50", "#5a6a4a")
    b += '<rect x="80" y="170" width="300" height="400" fill="#6a4a2e"/>' + "".join(f'<rect x="{96+i*56}" y="{190+(i%2)*6}" width="42" height="{150+r.randint(0,30)}" fill="{c}"/>' for i, c in enumerate(["#8a3a30", "#3a5a7a", "#c9a850", "#4a6a4a", "#7a4a6a"])) + "".join(f'<rect x="{96+i*56}" y="{380+(i%2)*6}" width="42" height="150" fill="{c}"/>' for i, c in enumerate(["#c9a850", "#8a3a30", "#4a6a4a", "#3a5a7a", "#7a4a6a"]))
    b += '<rect x="520" y="160" width="360" height="300" fill="#f4ecd8" stroke="#6a4a2e" stroke-width="10"/><path d="M570 220 Q640 180 700 250 Q770 330 840 300 L840 440 L570 440 Z" fill="#9cb58a"/><path d="M590 400 L700 300 L800 420" stroke="#6a8a5a" stroke-width="12" fill="none"/>'
    b += '<rect x="420" y="640" width="760" height="40" fill="#4a3020"/><rect x="450" y="680" width="24" height="170" fill="#3a2418"/><rect x="1120" y="680" width="24" height="170" fill="#3a2418"/>'
    b += '<rect x="560" y="610" width="140" height="30" fill="#f4ecd8" transform="rotate(-4 620 625)"/><rect x="740" y="618" width="110" height="22" fill="#8a3a30"/><rect x="900" y="600" width="26" height="40" fill="#3a5a3a"/><rect x="1000" y="614" width="120" height="26" fill="#e9dcc0"/>'
    b += '<rect x="1230" y="520" width="200" height="150" fill="#5a3a2c"/><rect x="40" y="590" width="190" height="80" fill="#7a3a3a"/>'
    b += '<rect width="1600" height="900" fill="#ff9a50" opacity=".10"/><circle cx="1000" cy="560" r="300" fill="#ffd890" opacity=".14"/>'
    return d, b


def compose(name, part, cast, seed, props=(), view="a"):
    if part == "I":
        d, b = garden(seed, view, "day")
        b = b.replace('<rect width="1600" height="900" fill="url(#g)"/>', '<rect width="1600" height="900" fill="url(#g)"/><rect width="1600" height="540" fill="#9aa4ae" opacity=".42"/>', 1)
        b += tea_table(1020 if view != "b" else 560, 700) + guitar(300, 800)
    elif part == "II":
        d, b = room("late", seed); b = night(b)
    elif part == "III":
        d, b = room("day", seed)
    else:
        d, b = office(seed)
    cast = sorted(cast, key=lambda c: ORDER.index(c))[:5]; n = len(cast); pos = {}
    x0, x1 = (330, 1270) if n > 2 else (560, 1040)
    for i, c in enumerate(cast):
        pos[c] = ((x0 + (x1 - x0) * (i / (n - 1))) if n > 1 else 800, 800 + (i % 2) * -40, 1.9 - (i % 2) * .16)
    fg = ""
    for c in sorted(cast, key=lambda c: pos[c][1]):
        x, y, s = pos[c]; fg += fig(x, y, s, c, flip=(x > 800), pose=1 if c in ("HEL", "SON") else 0)
    if part == "II": fg += '<rect width="1600" height="900" fill="#0f1a3a" opacity=".12"/>'
    focus = [(round(sum(p[0] for p in pos.values()) / max(n, 1) / 1600, 2) if n else .5, .6)] + [(round(pos[c][0] / 1600, 2), .55) for c in cast[:2]]
    while len(focus) < 3: focus.append((0.5, 0.5))
    alt = (", ".join(FULL[c] for c in cast) + " in " + LOC[part]) if cast else LOC[part].capitalize()
    fx = {"I": "leaves", "II": "rain"}.get(part, "")
    return svg(b + fg, d), focus[:3], alt, fx


KEYS = {"1_tea": ("I", ["NAN", "AST", "VAN", "TEL"], "a", "Marina pours tea, Astroff and Voitski at the samovar under the old poplar"),
        "2_storm": ("II", ["VAN", "AST", "TEL"], "a", "Voitski, Astroff and Telegin with his guitar in the dining-room on the night of the storm"),
        "3_sketch": ("III", ["HEL", "AST"], "a", "Helena and Astroff at his map of the district in the drawing-room"),
        "4_departure": ("IV", ["SON", "VAN"], "a", "Sonia and Voitski with their account books in his room after the guests have gone")}


def cover(lang):
    d, b = garden(21, "a", "day")
    b = b.replace('<rect width="1600" height="900" fill="url(#g)"/>', '<rect width="1600" height="540" fill="#9aa4ae" opacity=".42"/>', 1)
    b += tea_table(1000, 720)
    kb = fig(420, 830, 1.95, "SON", pose=1) + fig(700, 835, 2.0, "VAN") + fig(1280, 830, 1.95, "AST", flip=True)
    d2 = grad("ct", "#2c3a4a", "#8aa0b0") + d
    body = f'<rect width="3000" height="1330" fill="url(#ct)"/><g transform="translate(0 1313) scale(1.875)"><rect width="1600" height="900" fill="url(#g)"/>{b}{kb}</g>'
    a, t1, t2 = ("ANTON CHEKHOV", "Uncle", "Vanya") if lang == "en" else ("АНТОН ЧЕХОВ", "Дядя", "Ваня")
    fs = 330 if lang == "en" else 330
    sty = f'font-family="Georgia, serif" text-anchor="middle" fill="{PAPER}" stroke="#1d2a38" stroke-width="10" paint-order="stroke"'
    body += (f'<text x="1500" y="330" font-family="Georgia, serif" text-anchor="middle" fill="#f0d68a" stroke="#1d2a38" stroke-width="6" paint-order="stroke" font-size="92" letter-spacing="30">{a}</text>'
             f'<text x="1500" y="640" {sty} font-weight="bold" font-size="{fs}">{t1}</text><text x="1500" y="{640+fs:.0f}" {sty} font-weight="bold" font-size="{fs}">{t2}</text>'
             f'<rect x="1200" y="{640+fs+70:.0f}" width="600" height="8" fill="#f0d68a"/><rect x="1330" y="{640+fs+100:.0f}" width="340" height="5" fill="#f0d68a"/>')
    return svg(body, d2, 3000, 3000)


def est(r): return len(r["text"].split()) / 2.7 + .75


def main():
    en = json.load(open("Uncle_Vanya_voice_script.json", encoding="utf-8")); ru = json.load(open("Uncle_Vanya_voice_script_ru.json", encoding="utf-8"))
    ur = json.load(open("unit_rows.json"))["en"]; ru_units = set(json.load(open("unit_rows.json"))["ru"].values()); ru_pars = {(r["part"], r["paragraph"]) for r in ru}
    t, scenes, start_t, start_part = 0.0, [], 0.0, None
    for r in en:
        ok = ur[str(r["id"])] in ru_units and (r["part"], r["paragraph"]) in ru_pars
        new = r["part"] != start_part or (ok and (t - start_t > 140 and (r["speaker"] == "NARRATOR" or True)) ) or t - start_t > 400 and ok
        if r["part"] != start_part: new = True   # every part start is a scene start (the unit is the setting, present in both languages)
        elif not ok: new = False
        if new: scenes.append({"id": r["id"], "part": r["part"], "rows": []}); start_t, start_part = t, r["part"]
        scenes[-1]["rows"].append(r); t += est(r)
    print("estimated", round(t / 60), "min,", len(scenes), "scenes")
    bs, alt, focus, fx, cnt = [], {}, {}, {}, collections.Counter()
    for k, sc in enumerate(scenes):
        p = sc["part"]; cnt[p] += 1; name = f"{p.lower()}{cnt[p]:02d}"
        spk = collections.Counter(r["speaker"] for r in sc["rows"] if r["speaker"] != "NARRATOR")
        cast = [c for c, n in spk.most_common(4) if n >= 2] or [c for c, n in spk.most_common(2)]
        s, f, a, e = compose(name, p, cast, 100 + k, (), "abc"[cnt[p] % 3])
        open(f"art/{name}.svg", "w", encoding="utf-8").write(s)
        bs.append({"id": sc["id"], "art": name}); alt[name] = a; focus[name] = f
        if e: fx[name] = e
    for k, (part, cast, view, a_) in KEYS.items():
        s, f, a, e = compose(k, part, cast, 7 + len(k), (), view)
        open(f"art/{k}.svg", "w", encoding="utf-8").write(s); alt[k] = a_; focus[k] = f
        if e: fx[k] = e
    open("art/cover.svg", "w", encoding="utf-8").write(cover("en")); open("art/cover_ru.svg", "w", encoding="utf-8").write(cover("ru"))
    json.dump({"scenes": bs, "art_alt": alt, "focus": focus, "fx": fx}, open("scenes_plan.json", "w"), indent=1)


if __name__ == "__main__":
    main()
