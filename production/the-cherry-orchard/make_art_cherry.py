#!/usr/bin/env python3
"""Illustrations for "The Cherry Orchard" as flat SVG in the house style of the other books (the figure drawing function is the one of A Month in the Country).
Four sets: the nursery at dawn with the orchard in bloom (act I), the field by the old shrine at sunset (act II), the reception-room at the ball (act III), the bare
room with the luggage (act IV). Every scene picture is composed from the characters who speak in that stretch of the play (plan_scenes). Also writes scenes_plan.json."""
import json, os, random, collections, sys, importlib.util
HERE = os.path.dirname(os.path.abspath(__file__))
os.chdir(HERE)
spec = importlib.util.spec_from_file_location("mk", os.path.join(HERE, "..", "a-month-in-the-country", "make_art_month.py"))
M = importlib.util.module_from_spec(spec); spec.loader.exec_module(M)       # only the helpers are used; importing writes nothing but creates ./art
OUT = "art"; os.makedirs(OUT, exist_ok=True)
PAPER, GOLD, INK = M.PAPER, M.GOLD, M.INK
svg, grad, R, fig = M.svg, M.grad, M.R, M.fig
M.LOOK.update({
    "LUBOV": dict(sex="f", hair="#6a4a30", top="#6a4a7a", bot="#6a4a7a", h=1.0, w=1.0, ex="curls"),
    "ANYA": dict(sex="f", hair="#8a5a30", top="#efe6d0", bot="#efe6d0", h=.9, w=.85, ex="braid"),
    "VARYA": dict(sex="f", hair="#2a2018", top="#2e2e34", bot="#2e2e34", h=.97, w=.9, ex="bun"),
    "GAEV": dict(sex="m", hair="#b8b4aa", top="#5a6a82", bot="#3a3a44", h=1.0, w=1.15, ex="side"),
    "LOPAKHIN": dict(sex="m", hair="#3a2a20", top="#efe6cf", bot="#4a3a2a", h=1.04, w=1.1, ex="tousled"),
    "TROFIMOV": dict(sex="m", hair="#6a4a2a", top="#2f3a4a", bot="#2f3a4a", h=1.04, w=.85, ex="tousled"),
    "PISCHIN": dict(sex="m", hair="#b0a898", top="#7a4a3a", bot="#4a3a2a", h=.96, w=1.45, ex="beard"),
    "CHARLOTTA": dict(sex="f", hair="#2a2018", top="#5a4a3a", bot="#5a4a3a", h=.95, w=.9, ex="curls"),
    "EPIKHODOV": dict(sex="m", hair="#2a2020", top="#2a2a30", bot="#2a2a30", h=1.0, w=.85, ex="side"),
    "DUNYASHA": dict(sex="f", hair="#6a3a22", top="#d98aa0", bot="#d98aa0", h=.9, w=.85, ex="curls"),
    "FIERS": dict(sex="m", hair="#e6e2da", top="#2f4a6a", bot="#e8e4dc", h=.9, w=.95, ex="bald"),
    "YASHA": dict(sex="m", hair="#222", top="#1d1d22", bot="#2a2a2a", h=1.0, w=.95, ex="side"),
    "TRAMP": dict(sex="m", hair="#4a3a2a", top="#7a6a56", bot="#5a4a3a", h=1.0, w=.95, ex="beard"),
    "STATION": dict(sex="m", hair="#3a2a20", top="#2f4a3a", bot="#2f3a3a", h=1.0, w=1.0, ex="nose"),
})
ORDER = ["LUBOV", "GAEV", "LOPAKHIN", "VARYA", "ANYA", "TROFIMOV", "PISCHIN", "CHARLOTTA", "EPIKHODOV", "DUNYASHA", "FIERS", "YASHA", "TRAMP", "STATION"]
FULL = {"LUBOV": "Lubov Andreyevna", "ANYA": "Anya", "VARYA": "Varya", "GAEV": "Gaev", "LOPAKHIN": "Lopakhin", "TROFIMOV": "Trofimov", "PISCHIN": "Pischin", "CHARLOTTA": "Charlotta",
        "EPIKHODOV": "Epikhodov", "DUNYASHA": "Dunyasha", "FIERS": "Fiers", "YASHA": "Yasha", "TRAMP": "the Tramp", "STATION": "the Station-Master"}
ACTSET = {"I": "nursery", "II": "field", "III": "ball", "IV": "bare"}
LOC = {"nursery": "the old nursery", "field": "the field by the old shrine", "ball": "the reception-room at the ball", "bare": "the bare room with the luggage"}


def blossom_tree(x, y, s=1.0, seed=0, leaf="#f6e4ea"):
    r = R(seed + int(x))
    b = f'<rect x="{x-14*s}" y="{y-150*s}" width="{28*s}" height="{150*s}" fill="#4a3426"/>'
    for cx, cy, rr in ((0, -190, 100), (-80, -160, 70), (80, -165, 74), (-40, -250, 70), (50, -255, 66), (0, -130, 60)):
        for k in range(7):
            b += f'<circle cx="{x+(cx+r.randint(-rr//2,rr//2))*s:.0f}" cy="{y+(cy+r.randint(-rr//2,rr//2))*s:.0f}" r="{rr*.55*s:.0f}" fill="{r.choice([leaf,"#fbeff2","#f1d6df","#ffffff"])}" opacity=".93"/>'
    return b


def window(x, y, w, h, sky, orchard=True, curtain="#cdd6e0", seed=1, bare=False):
    s = f'<rect x="{x-12}" y="{y-12}" width="{w+24}" height="{h+24}" fill="#f4ead2"/><rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{sky}"/>'
    if orchard:
        r = R(seed)
        for i in range(9):
            cx, cy = x + r.randint(10, w - 10), y + r.randint(h // 3, h - 20)
            s += f'<circle cx="{cx}" cy="{cy}" r="{r.randint(30,52)}" fill="{"#e9c04a" if bare else r.choice(["#f6e4ea","#fbeff2","#f1d6df"])}" opacity=".95"/>'
        s += f'<rect x="{x+w*.3}" y="{y+h*.7}" width="14" height="{h*.3}" fill="#4a3426"/>'
    s += f'<rect x="{x+w/2-3}" y="{y}" width="6" height="{h}" fill="#f4ead2"/><rect x="{x}" y="{y+h*.45}" width="{w}" height="6" fill="#f4ead2"/>'
    if curtain:
        s += f'<path d="M{x-10} {y-14} L{x+w*.22} {y-14} Q{x+w*.1} {y+h*.5} {x+w*.04} {y+h+10} L{x-10} {y+h+10} Z" fill="{curtain}"/>'
        s += f'<path d="M{x+w+10} {y-14} L{x+w*.78} {y-14} Q{x+w*.9} {y+h*.5} {x+w*.96} {y+h+10} L{x+w+10} {y+h+10} Z" fill="{curtain}"/>'
    return s


def nursery(seed=1, view="a", tone="dawn"):
    sky = {"dawn": ("#cfe2ee", "#f7e3d4"), "day": ("#bfe0f0", "#f4efdc")}["dawn" if tone == "dawn" else "day"]
    d = grad("w", "#e9ece6", "#d6d8cc")
    b = f'<rect width="1600" height="900" fill="url(#w)"/><rect y="560" width="1600" height="90" fill="#b9b8a4"/><rect y="640" width="1600" height="260" fill="#8a6a50"/>'
    b += "".join(f'<line x1="0" y1="{y}" x2="1600" y2="{y}" stroke="#000" stroke-opacity=".12" stroke-width="3"/>' for y in (700, 770, 850))
    xs = (120, 440) if view != "b" else (960, 1270)
    for i, x in enumerate(xs):
        b += window(x, 130, 220, 340, sky[0], True, "#cdd6e0", seed + i)
        b += f'<polygon points="{x},650 {x+220},650 {x+360},900 {x+130},900" fill="#fff4d0" opacity=".16"/>'
    ox = 900 if view != "b" else 100
    b += f'<rect x="{ox}" y="180" width="330" height="460" fill="#6a4a3a"/>' + "".join(f'<rect x="{ox+14}" y="{196+i*110}" width="302" height="94" fill="#3a2a22"/>' + "".join(f'<rect x="{ox+22+j*20}" y="{204+i*110+(j%3)*4}" width="14" height="{78-(j%3)*4}" fill="{["#a0503a","#3f6a54","#c9b78e","#4a5a82"][j%4]}"/>' for j in range(14)) for i in range(4))
    b += f'<ellipse cx="{600 if view!="b" else 1000}" cy="700" rx="120" ry="24" fill="#b88a6a"/><rect x="{588 if view!="b" else 988}" y="700" width="24" height="140" fill="#5a3a2c"/>'
    b += f'<g transform="translate({1400 if view!="b" else 400} 770)"><rect x="-70" y="-60" width="140" height="22" fill="#a0503a" rx="8"/><rect x="-60" y="-38" width="12" height="40" fill="#6a3a2a"/><rect x="48" y="-38" width="12" height="40" fill="#6a3a2a"/><circle cx="-70" cy="-80" r="22" fill="#c9a06a"/></g>'
    return d, b


def field(seed=2, view="a", tone="sunset"):
    r = R(seed)
    cols = {"sunset": ("#f2a868", "#f6dcb0", "#a88a4a"), "dusk": ("#a8607a", "#f0a870", "#7a7a4a"), "night": ("#1f2a4a", "#6a5a8a", "#4a5a3a")}[tone]
    d = grad("g", cols[0], cols[1])
    b = '<rect width="1600" height="900" fill="url(#g)"/>'
    if tone == "night":
        b += "".join(f'<circle cx="{r.randint(0,1600)}" cy="{r.randint(0,400)}" r="{r.choice([2,3,4])}" fill="#fff6d0"/>' for _ in range(60))
    b += '<circle cx="1180" cy="330" r="64" fill="#fff0b0" opacity=".85"/>' if tone != "night" else '<circle cx="1180" cy="200" r="46" fill="#f4eed8"/>'
    b += '<polygon points="500,520 540,470 600,500 620,450 680,490 720,500 760,470 800,520" fill="#8a6a6a" opacity=".55"/>'
    b += f'<rect y="520" width="1600" height="380" fill="{cols[2]}"/>'
    b += f'<rect y="520" width="1600" height="70" fill="#000" opacity=".06"/>'
    for i in range(7):
        x = 40 + i * 240 + r.randint(-20, 20)
        b += f'<rect x="{x}" y="380" width="8" height="150" fill="#2a2018"/><rect x="{x-24}" y="400" width="56" height="5" fill="#2a2018"/>'
    b += f'<path d="M0 410 Q400 440 800 410 T1600 410" stroke="#2a2018" stroke-width="2" fill="none"/>'
    b += "".join(f'<rect x="{x}" y="260" width="34" height="300" rx="16" fill="#1f2a1a"/>' for x in (60, 120, 190))
    b += "".join(blossom_tree(x, 560, .5, seed + k, "#e8dde0") for k, x in enumerate((1340, 1440, 1530)))
    sx = 900 if view != "b" else 300
    b += f'<polygon points="{sx},470 {sx+90},400 {sx+190},470 {sx+170},610 {sx+20},610" fill="#6a4a30"/><polygon points="{sx+20},480 {sx+90},414 {sx+170},480" fill="#7a5a3a"/><rect x="{sx+66}" y="520" width="50" height="90" fill="#2a1a10"/>'
    b += f'<rect x="{sx+210}" y="560" width="70" height="80" fill="#8a8a82"/><rect x="{sx+200}" y="540" width="90" height="26" fill="#6a6a62"/><polygon points="{sx+196},540 {sx+245},500 {sx+294},540" fill="#5a3a2a"/>'
    b += f'<rect x="{sx-170}" y="650" width="150" height="16" fill="#6a4a30"/><rect x="{sx-160}" y="666" width="12" height="50" fill="#4a3020"/><rect x="{sx-40}" y="666" width="12" height="50" fill="#4a3020"/>'
    b += "".join(f'<ellipse cx="{x}" cy="{y}" rx="60" ry="14" fill="#8a8a82"/>' for x, y in ((sx - 260, 780), (sx + 380, 760)))
    if tone != "night": b += '<rect width="1600" height="900" fill="#ff8a40" opacity=".08"/>'
    return d, b


def ball(seed=3, view="a", tone="eve"):
    d = grad("h", "#e8d8b4", "#c9ad7e")
    b = f'<rect width="1600" height="900" fill="url(#h)"/><rect y="640" width="1600" height="260" fill="#7a4a30"/>'
    b += "".join(f'<line x1="{x}" y1="640" x2="{x+(x-800)*.4}" y2="900" stroke="#000" stroke-opacity=".14" stroke-width="3"/>' for x in range(0, 1601, 130))
    ax = 560 if view != "b" else 700
    b += f'<path d="M{ax} 640 L{ax} 280 Q{ax+240} 90 {ax+480} 280 L{ax+480} 640 Z" fill="#2a1f3a"/><path d="M{ax+30} 640 L{ax+30} 290 Q{ax+240} 130 {ax+450} 290 L{ax+450} 640 Z" fill="#6a4a7a"/>'
    b += f'<rect x="{ax+30}" y="560" width="420" height="80" fill="#8a5a3a"/>'
    r = R(seed)
    for i in range(5):
        px = ax + 90 + i * 76; col = r.choice(["#2a2a34", "#c9544a", "#4a6a9a", "#f1ece0", "#6a4a7a"])
        b += f'<rect x="{px}" y="{430+(i%2)*14}" width="34" height="140" rx="10" fill="{col}" opacity=".8"/><circle cx="{px+17}" cy="{410+(i%2)*14}" r="18" fill="#c8a284" opacity=".8"/>'
    for cx in (ax + 240, 200, 1300):
        b += f'<line x1="{cx}" y1="0" x2="{cx}" y2="120" stroke="#3a2a1a" stroke-width="4"/><polygon points="{cx-70},180 {cx+70},180 {cx+36},120 {cx-36},120" fill="#e3b85c"/>' + "".join(f'<circle cx="{cx-56+k*28}" cy="196" r="9" fill="#fff3b0"/><circle cx="{cx-56+k*28}" cy="196" r="22" fill="#fff3b0" opacity=".25"/>' for k in range(5))
    b += f'<rect x="60" y="150" width="200" height="330" fill="#f4e6c8"/><rect x="48" y="138" width="224" height="354" fill="none" stroke="#c79a4a" stroke-width="14"/><rect x="156" y="150" width="8" height="330" fill="#c79a4a"/>'
    b += f'<rect x="1260" y="120" width="260" height="360" rx="6" fill="#8a6a3a"/><rect x="1276" y="136" width="228" height="328" fill="#9cb58a"/><circle cx="1390" cy="280" r="50" fill="#e9d9a8"/>'
    b += '<rect width="1600" height="900" fill="#ff9a50" opacity=".07"/>'
    return d, b


def bare(seed=4, view="a", tone="day"):
    d = grad("b", "#e6e1d2", "#cdc5b0")
    b = f'<rect width="1600" height="900" fill="url(#b)"/><rect y="600" width="1600" height="300" fill="#8c7a62"/>'
    b += "".join(f'<line x1="0" y1="{y}" x2="1600" y2="{y}" stroke="#000" stroke-opacity=".14" stroke-width="3"/>' for y in (660, 730, 820))
    b += "".join(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#f6f1e2"/>' for x, y, w, h in ((780, 160, 190, 130), (1060, 200, 120, 170), (80, 180, 150, 110)))
    wx = 160 if view != "b" else 1040
    b += window(wx, 120, 240, 360, "#c2d6e0", True, None, seed, bare=True) + window(wx + 340, 120, 240, 360, "#c2d6e0", True, None, seed + 1, bare=True)
    b += f'<polygon points="{wx},640 {wx+240},640 {wx+420},900 {wx+120},900" fill="#fff4d0" opacity=".14"/>'
    bx = 1000 if view != "b" else 120
    for k, (dx, dy, w, h, c) in enumerate(((0, 0, 200, 130, "#7a5a3a"), (170, -60, 160, 110, "#6a4a30"), (40, -120, 150, 100, "#8a6a42"), (260, 40, 120, 90, "#a0503a"))):
        b += f'<rect x="{bx+dx}" y="{640+dy+90}" width="{w}" height="{h}" rx="6" fill="{c}"/><rect x="{bx+dx}" y="{640+dy+90+h*.4}" width="{w}" height="8" fill="#3a2a1a"/><rect x="{bx+dx+w/2-10}" y="{640+dy+90+h*.4-4}" width="20" height="18" fill="{GOLD}"/>'
    b += f'<rect x="{620}" y="700" width="260" height="22" fill="#3f6a44"/><rect x="630" y="640" width="240" height="14" fill="#3f6a44"/><rect x="640" y="722" width="14" height="60" fill="#2a3a2a"/><rect x="846" y="722" width="14" height="60" fill="#2a3a2a"/>'
    return d, b


SETS = {"nursery": nursery, "field": field, "ball": ball, "bare": bare}


def compose(act, cast, seed, view="a", tone=None, props=()):
    kind = ACTSET[act]
    if kind == "nursery": d, b = nursery(seed, view, "dawn" if "late" not in props else "day")
    elif kind == "field": d, b = field(seed, view, tone or "sunset")
    else: d, b = SETS[kind](seed, view)
    cast = sorted(cast, key=lambda c: ORDER.index(c))[:5]
    n = len(cast); pos = {}
    x0, x1 = (330, 1270) if n > 2 else (560, 1040)
    for i, c in enumerate(cast):
        x = x0 + (x1 - x0) * (i / (n - 1) if n > 1 else .5)
        pos[c] = (x, 800 + (i % 2) * -40, 1.9 - (i % 2) * .16)
    fg = ""
    for c in sorted(cast, key=lambda c: pos[c][1]):
        x, y, s = pos[c]
        if "lying" in props and c == "FIERS":
            fg += f'<g transform="translate({x} {y-10}) rotate(-84) translate(0 0)">' + fig(0, 0, s, c)[0:0] + '</g>' + f'<rect x="{x-220}" y="{y-70}" width="440" height="60" rx="16" fill="#7a3a3a"/>' + f'<g transform="translate({x+40} {y-60}) rotate(-88)">{fig(0,0,1.5,c)}</g>'
        else:
            fg += fig(x, y, s, c, flip=(x > 800), pose=1 if c in ("LUBOV", "ANYA") else 0)
    focus = [(round(sum(p[0] for p in pos.values()) / max(n, 1) / 1600, 2) if n else .5, .6)] + [(round(pos[c][0] / 1600, 2), .55) for c in cast[:2]]
    while len(focus) < 3: focus.append((0.5, 0.5))
    alt = f"{', '.join(FULL[c] for c in cast)} in {LOC[kind]}" if cast else LOC[kind].capitalize()
    return svg(b + fg, d), focus[:3], alt, ("leaves" if kind == "bare" and "leaves" in props else "")


KEYS = {"1_nursery": ("I", ["LUBOV", "ANYA", "VARYA", "GAEV", "LOPAKHIN"], (), "a", "Lubov Andreyevna, Anya, Varya, Gaev and Lopakhin in the old nursery, the orchard in bloom at the windows"),
        "2_field": ("II", ["LOPAKHIN", "LUBOV", "GAEV"], (), "a", "Lopakhin, Lubov Andreyevna and Gaev in the field by the old shrine at sunset"),
        "3_ball": ("III", ["LUBOV", "TROFIMOV", "PISCHIN", "CHARLOTTA"], (), "a", "Lubov Andreyevna, Trofimov, Pischin and Charlotta at the ball in the reception-room"),
        "4_departure": ("IV", ["LUBOV", "GAEV", "LOPAKHIN", "ANYA"], (), "a", "Lubov Andreyevna, Gaev, Lopakhin and Anya in the bare room among the luggage")}


def cover(lang="en"):
    d, b = nursery(11, "a", "day")
    d2 = grad("ct", "#f6dde6", "#cfe2ee")
    trees = "".join(blossom_tree(x, 880, s, i) for i, (x, s) in enumerate(((140, 2.3), (480, 1.9), (860, 2.1), (1250, 1.9), (1520, 2.3))))
    kb = f'<rect y="760" width="1600" height="140" fill="#9ab070"/>' + trees + fig(600, 880, 2.7, "LUBOV", pose=1) + fig(930, 890, 2.5, "ANYA") + fig(1200, 880, 2.7, "TROFIMOV", flip=True)
    body = f'<rect width="3000" height="3000" fill="#1f2a3a"/><g transform="translate(0 1313) scale(1.875)"><rect width="1600" height="900" fill="url(#ct)"/>{kb}</g>'
    a, t1, t2 = ("ANTON CHEKHOV", "The Cherry", "Orchard") if lang == "en" else ("АНТОН ЧЕХОВ", "Вишнёвый", "сад")
    fs = 250 if lang == "en" else 270
    sty = f'font-family="Georgia, serif" text-anchor="middle" fill="{PAPER}" stroke="#1d2a3a" stroke-width="10" paint-order="stroke"'
    sty2 = f'font-family="Georgia, serif" text-anchor="middle" fill="#f0d68a" stroke="#1d2a3a" stroke-width="6" paint-order="stroke"'
    body += (f'<text x="1500" y="330" {sty2} font-size="92" letter-spacing="30">{a}</text>'
             f'<text x="1500" y="640" {sty} font-weight="bold" font-size="{fs}">{t1}</text><text x="1500" y="{640+fs:.0f}" {sty} font-weight="bold" font-size="{fs}">{t2}</text>'
             f'<rect x="1200" y="{640+fs+70:.0f}" width="600" height="8" fill="#f0d68a"/><rect x="1330" y="{640+fs+100:.0f}" width="340" height="5" fill="#f0d68a"/>')
    return svg(body, d2 + d, 3000, 3000)


def est_seconds(r): return len(r["text"].split()) / 2.5 + 0.4


def plan_scenes():
    rows = json.load(open("The_Cherry_Orchard_voice_script.json", encoding="utf-8"))
    t, scenes, start_t, start_part, last_par = 0.0, [], 0.0, None, None
    for k, r in enumerate(rows):
        new = r["part"] != start_part or (t - start_t > 150 and (r["speaker"] == "NARRATOR" or r["paragraph"] != last_par)) or t - start_t > 230
        if new:
            scenes.append({"id": r["id"], "part": r["part"], "rows": []}); start_t, start_part = t, r["part"]
        scenes[-1]["rows"].append(r)
        t += est_seconds(r); last_par = r["paragraph"]
    return scenes, t


def main():
    scenes, total = plan_scenes()
    print("estimated audio", round(total / 60), "min,", len(scenes), "scenes")
    book_scenes, alt, focus, fx = [], {}, {}, {}
    cnt = collections.Counter()
    nper = collections.Counter(s["part"] for s in scenes)
    for k, sc in enumerate(scenes):
        part = sc["part"]; cnt[part] += 1
        name = f"{part.lower()}{cnt[part]:02d}"
        spk = collections.Counter(r["speaker"] for r in sc["rows"] if r["speaker"] != "NARRATOR")
        cast = [c for c, n in spk.most_common(5) if n >= 2] or [c for c, n in spk.most_common(2)]
        view = "ab"[cnt[part] % 2]
        tone = None; props = ()
        if part == "II": tone = "sunset" if cnt[part] <= nper[part] / 3 else ("dusk" if cnt[part] <= 2 * nper[part] / 3 else "night")
        if part == "I" and cnt[part] > nper[part] / 2: props = ("late",)
        if part == "IV": props = ("leaves",)
        if part == "IV" and cnt[part] == nper[part] and spk.get("FIERS"): props = ("leaves", "lying"); cast = ["FIERS"]
        s, f, a, e = compose(part, cast, 100 + k, view, tone, props)
        open(f"{OUT}/{name}.svg", "w", encoding="utf-8").write(s)
        book_scenes.append({"id": sc["id"], "art": name}); alt[name] = a; focus[name] = f
        if e: fx[name] = e
    for k, (part, cast, props, view, a0) in KEYS.items():
        s, f, a, e = compose(part, cast, 7 + len(k), view, None, props)
        open(f"{OUT}/{k}.svg", "w", encoding="utf-8").write(s); alt[k] = a0; focus[k] = f
    open(f"{OUT}/cover.svg", "w", encoding="utf-8").write(cover("en")); open(f"{OUT}/cover_ru.svg", "w", encoding="utf-8").write(cover("ru"))
    json.dump({"scenes": book_scenes, "art_alt": alt, "focus": focus, "fx": fx}, open("scenes_plan.json", "w"), indent=1)


if __name__ == "__main__":
    main()
