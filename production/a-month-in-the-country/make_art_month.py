#!/usr/bin/env python3
"""Illustrations for "A Month in the Country" as flat SVG (same simple style as the other books): summer light, cream walls, green limes,
a red kite. Every scene picture is composed from the characters who speak in that stretch of the play (plan_scenes) on one of three
sets: the drawing-room (acts 1, 3, 5), the garden (act 2) and the stone hall (act 4). Also writes scenes_plan.json for make_book_json.py."""
import json, math, os, random, collections
OUT = "art"; os.makedirs(OUT, exist_ok=True)
PAPER, GOLD, INK = "#f6ecd2", "#e3b85c", "#2a1f1a"


def svg(body, defs="", w=1600, h=900):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}"><defs>{defs}</defs>{body}</svg>'


def grad(i, c1, c2): return f'<linearGradient id="{i}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient>'


def R(s): return random.Random(s)


# ------------------------------------------------------------------ people
# kind: (skin, hair, top, bottom, height scale, width scale, extras)
LOOK = {
    "NP": dict(sex="f", hair="#3a2418", top="#2f5d4a", bot="#2f5d4a", h=1.0, w=1.0, ex="bun"),
    "VER": dict(sex="f", hair="#7a4a2a", top="#f1ece0", bot="#f1ece0", h=.93, w=.85, ex="braid"),
    "ANN": dict(sex="f", hair="#d8d4cc", top="#4a3a52", bot="#4a3a52", h=.92, w=1.1, ex="cap"),
    "LIZ": dict(sex="f", hair="#6a5a4a", top="#7a7a86", bot="#7a7a86", h=.97, w=.85, ex="curls"),
    "KAT": dict(sex="f", hair="#6a3a22", top="#c9544a", bot="#e8dcc6", h=.9, w=.85, ex="scarf"),
    "KOL": dict(sex="m", hair="#6a4a2a", top="#4a6a9a", bot="#3a3a4a", h=.62, w=.7, ex=""),
    "RAK": dict(sex="m", hair="#3a2a20", top="#2a2a34", bot="#2a2a34", h=1.0, w=.95, ex="side"),
    "BEL": dict(sex="m", hair="#8a5a30", top="#c9b78e", bot="#4a4034", h=1.04, w=.9, ex="tousled"),
    "ISL": dict(sex="m", hair="#5a4a3a", top="#5a6a82", bot="#3a3a44", h=1.0, w=1.2, ex="beard"),
    "SHP": dict(sex="m", hair="#2a2020", top="#1d1d22", bot="#1d1d22", h=.96, w=1.0, ex="bag"),
    "BOL": dict(sex="m", hair="#a8a090", top="#7a5a3a", bot="#4a3a2a", h=1.0, w=1.45, ex="bald"),
    "SCH": dict(sex="m", hair="#c9a85a", top="#3a6a42", bot="#3a3a3a", h=1.03, w=1.0, ex="nose"),
    "MAT": dict(sex="m", hair="#3a2a20", top="#2e4a3a", bot="#2a2a2a", h=1.0, w=.95, ex="livery"),
}
SKIN = "#e6bf9a"


def fig(x, y, s, who, flip=False, pose=0):
    L = LOOK[who]; sc = s * L["h"]; wd = L["w"]; sx = -1 if flip else 1
    top, bot, hair = L["top"], L["bot"], L["hair"]
    g = f'<g transform="translate({x} {y}) scale({sc*sx} {sc})">'
    g += f'<ellipse cx="0" cy="2" rx="{58*wd}" ry="9" fill="#000" opacity=".16"/>'
    if L["sex"] == "f":
        g += f'<path d="M{-24*wd} -128 L{24*wd} -128 L{30*wd} -66 L{66*wd} 0 L{-66*wd} 0 L{-30*wd} -66 Z" fill="{bot}"/>'
        g += f'<path d="M{-24*wd} -128 L{24*wd} -128 L{28*wd} -66 L{-28*wd} -66 Z" fill="{top}"/><rect x="{-28*wd}" y="-70" width="{56*wd}" height="8" fill="#000" opacity=".15"/>'
        if who == "KAT": g += f'<path d="M{-30*wd} -90 L{30*wd} -90 L{44*wd} -4 L{-44*wd} -4 Z" fill="#f4ecd8" opacity=".95"/>'
    else:
        g += f'<rect x="{-20*wd}" y="-72" width="{15*wd}" height="72" fill="{bot}"/><rect x="{5*wd}" y="-72" width="{15*wd}" height="72" fill="{bot}"/><rect x="{-22*wd}" y="-8" width="{19*wd}" height="10" fill="#17120f"/><rect x="{3*wd}" y="-8" width="{19*wd}" height="10" fill="#17120f"/>'
        g += f'<path d="M{-30*wd} -134 L{30*wd} -134 L{34*wd} -48 L{-34*wd} -48 Z" fill="{top}"/>'
        if who in ("RAK", "SHP", "ISL", "SCH", "MAT"): g += f'<path d="M0 -134 L0 -52" stroke="#000" stroke-width="3" opacity=".3"/>'
        if who in ("RAK", "SHP", "BEL", "ISL", "BOL"): g += f'<path d="M-9 -134 L0 -110 L9 -134 Z" fill="#f4ecd8"/>'
        if who == "MAT": g += f'<rect x="{-30*wd}" y="-134" width="{60*wd}" height="9" fill="#a03a32"/>'
        if who == "BEL": g += f'<path d="M-9 -134 L0 -116 L9 -134 Z" fill="#e8d8b0"/>'
    # arms
    arm = top if L["sex"] == "m" else top
    a1 = (-8, 12) if pose == 1 else (0, 0)
    g += f'<path d="M{-30*wd} -128 L{-40*wd} -66 L{-30*wd} -62 L{-20*wd} -118 Z" fill="{arm}"/><path d="M{30*wd} -128 L{40*wd+a1[0]} {-66+a1[1]*-3} L{30*wd+a1[0]} {-62+a1[1]*-3} L{20*wd} -118 Z" fill="{arm}"/>'
    g += f'<circle cx="{-36*wd}" cy="-62" r="6" fill="{SKIN}"/><circle cx="{36*wd+a1[0]}" cy="{-64+a1[1]*-3}" r="6" fill="{SKIN}"/>'
    # head
    g += f'<rect x="-6" y="-146" width="12" height="16" fill="{SKIN}"/><ellipse cx="0" cy="-158" rx="17" ry="19" fill="{SKIN}"/>'
    ex = L["ex"]
    if ex == "bun": g += f'<path d="M-18 -158 Q-18 -184 0 -184 Q18 -184 18 -158 Q10 -170 0 -170 Q-10 -170 -18 -158 Z" fill="{hair}"/><circle cx="0" cy="-188" r="9" fill="{hair}"/>'
    elif ex == "braid": g += f'<path d="M-18 -156 Q-18 -184 0 -184 Q18 -184 18 -156 Q8 -172 0 -172 Q-8 -172 -18 -156 Z" fill="{hair}"/><path d="M14 -160 Q26 -140 20 -108" stroke="{hair}" stroke-width="9" fill="none"/>'
    elif ex == "cap": g += f'<path d="M-18 -158 Q-18 -184 0 -184 Q18 -184 18 -158 Z" fill="#f4f0e8"/><path d="M-18 -158 Q-26 -150 -20 -136 L-16 -150 Z" fill="{hair}"/>'
    elif ex == "curls": g += f'<path d="M-19 -158 Q-19 -184 0 -184 Q19 -184 19 -158 Q10 -168 0 -168 Q-10 -168 -19 -158 Z" fill="{hair}"/><circle cx="-19" cy="-152" r="6" fill="{hair}"/><circle cx="19" cy="-152" r="6" fill="{hair}"/>'
    elif ex == "scarf": g += f'<path d="M-19 -158 Q-19 -186 0 -186 Q19 -186 19 -158 Q8 -166 0 -166 Q-8 -166 -19 -158 Z" fill="#c9544a"/><path d="M-19 -158 L-10 -140 L-19 -140 Z" fill="#c9544a"/>'
    elif ex == "bald":
        g += f'<path d="M-18 -158 Q-22 -150 -18 -142 L-14 -152 Z" fill="{hair}"/><path d="M18 -158 Q22 -150 18 -142 L14 -152 Z" fill="{hair}"/>'
    elif ex == "beard":
        g += f'<path d="M-18 -164 Q-18 -184 0 -184 Q18 -184 18 -164 Q8 -174 0 -174 Q-8 -174 -18 -164 Z" fill="{hair}"/><path d="M-17 -150 Q0 -128 17 -150 Q0 -140 -17 -150 Z" fill="{hair}"/>'
    elif ex == "nose":
        g += f'<path d="M-18 -164 Q-18 -184 0 -184 Q18 -184 18 -164 Q8 -176 0 -176 Q-8 -176 -18 -164 Z" fill="{hair}"/><path d="M14 -160 L36 -152 L14 -150 Z" fill="{SKIN}"/>'
    elif ex == "side":
        g += f'<path d="M-18 -162 Q-18 -184 0 -184 Q18 -184 18 -162 Q8 -176 0 -176 Q-8 -176 -18 -162 Z" fill="{hair}"/><path d="M-17 -150 L-14 -138 L-12 -150 Z" fill="{hair}"/>'
    else:
        g += f'<path d="M-18 -162 Q-20 -186 0 -186 Q20 -186 18 -162 Q8 -176 0 -176 Q-8 -176 -18 -162 Z" fill="{hair}"/>'
    g += f'<circle cx="-6" cy="-158" r="2" fill="{INK}"/><circle cx="6" cy="-158" r="2" fill="{INK}"/>'
    if ex == "bag": g += f'<rect x="{34*wd}" y="-64" width="34" height="26" rx="4" fill="#4a2e22"/><rect x="{34*wd}" y="-64" width="34" height="6" fill="#2a1a14"/>'
    if who == "KAT": g += f'<path d="M{-40*wd} -66 Q{-58*wd} -40 {-40*wd} -24 L{-10*wd} -24 Q{-6*wd} -50 {-24*wd} -66 Z" fill="#9a6a3a"/><circle cx="{-34*wd}" cy="-30" r="5" fill="#c4432e"/><circle cx="{-24*wd}" cy="-28" r="5" fill="#c4432e"/>'
    return g + '</g>'


# ------------------------------------------------------------------ sets
def sunpatch(x, w, y=640, a=.18, skew=160):
    return f'<polygon points="{x},{y} {x+w},{y} {x+w+skew},900 {x+skew*.6},900" fill="#fff6c8" opacity="{a}"/>'


def window(x, y, w, h, sky="#bfe0f0", curtain="#b86a5a"):
    s = f'<rect x="{x-12}" y="{y-12}" width="{w+24}" height="{h+24}" fill="#f4ead2"/><rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{sky}"/>'
    s += f'<rect x="{x+w/2-3}" y="{y}" width="6" height="{h}" fill="#f4ead2"/><rect x="{x}" y="{y+h*.4}" width="{w}" height="6" fill="#f4ead2"/>'
    s += f'<path d="M{x-10} {y-14} L{x+w*.28} {y-14} Q{x+w*.14} {y+h*.5} {x+w*.06} {y+h+10} L{x-10} {y+h+10} Z" fill="{curtain}"/>'
    s += f'<path d="M{x+w+10} {y-14} L{x+w*.72} {y-14} Q{x+w*.86} {y+h*.5} {x+w*.94} {y+h+10} L{x+w+10} {y+h+10} Z" fill="{curtain}"/>'
    return s


def room(tone="day", seed=1, focus="wide"):
    r = R(seed)
    wall, band, floor, lightop = {"day": ("#ecdcbc", "#c7a574", "#8a6246", .20), "late": ("#e7cfa6", "#b98f5e", "#7a5238", .16), "morning": ("#e4e2cc", "#b9b08a", "#86684a", .16)}[tone]
    d = grad("w", wall, "#d8c39a")
    b = f'<rect width="1600" height="900" fill="url(#w)"/><rect y="560" width="1600" height="100" fill="{band}"/><rect y="640" width="1600" height="260" fill="{floor}"/>'
    b += "".join(f'<line x1="0" y1="{y}" x2="1600" y2="{y}" stroke="#000" stroke-opacity=".12" stroke-width="3"/>' for y in (700, 770, 850))
    b += window(120, 150, 210, 330) + window(430, 150, 210, 330)
    b += sunpatch(120, 210, 650, lightop, 260) + sunpatch(430, 210, 650, lightop, 260)
    # door and picture
    b += f'<rect x="1260" y="130" width="230" height="510" fill="#8a5a3a"/><rect x="1280" y="150" width="86" height="210" fill="#9a6a46"/><rect x="1382" y="150" width="86" height="210" fill="#9a6a46"/><rect x="1280" y="380" width="86" height="230" fill="#9a6a46"/><rect x="1382" y="380" width="86" height="230" fill="#9a6a46"/><circle cx="1352" cy="420" r="8" fill="{GOLD}"/>'
    b += f'<rect x="780" y="170" width="190" height="130" fill="#8a6a3a"/><rect x="792" y="182" width="166" height="106" fill="#9cb58a"/><circle cx="875" cy="235" r="28" fill="#e9d9a8"/>'
    b += f'<circle cx="1100" cy="250" r="52" fill="#f6ecd2" stroke="#7a5a3a" stroke-width="10"/><path d="M1100 250 L1100 214 M1100 250 L1126 250" stroke="{INK}" stroke-width="6"/>'
    # sofas in the corners
    b += f'<rect x="0" y="520" width="150" height="150" rx="14" fill="#7a3a3a"/><rect x="0" y="470" width="40" height="120" rx="12" fill="#6a2f2f"/>'
    # round table (left) with cloth and embroidery, card table (right)
    b += f'<ellipse cx="420" cy="690" rx="190" ry="40" fill="#e9dcc0"/><rect x="408" y="690" width="24" height="170" fill="#5a3a2c"/><ellipse cx="420" cy="690" rx="190" ry="40" fill="none" stroke="#b98f5e" stroke-width="6"/>'
    b += f'<ellipse cx="1180" cy="700" rx="200" ry="42" fill="#3f7a52"/><rect x="1168" y="700" width="24" height="160" fill="#5a3a2c"/><ellipse cx="1180" cy="700" rx="200" ry="42" fill="none" stroke="#5a3a2c" stroke-width="8"/>'
    b += "".join(f'<rect x="{1080+i*52}" y="{690+(i%2)*6}" width="26" height="36" rx="3" fill="{PAPER}" transform="rotate({r.randint(-12,12)} {1090+i*52} 700)"/>' for i in range(4))
    return d, b


def lime(x, y, s=1.0, seed=0):
    r = R(seed + int(x))
    b = f'<rect x="{x-22*s}" y="{y-250*s}" width="{44*s}" height="{250*s}" fill="#5a3f2c"/>'
    for cx, cy, rr in ((0, -330, 150), (-110, -280, 110), (110, -290, 115), (-60, -400, 100), (70, -410, 100)):
        b += f'<circle cx="{x+cx*s}" cy="{y+cy*s}" r="{rr*s}" fill="{r.choice(["#4f8a46","#5a9a4c","#447a3e"])}"/>'
    return b


def garden(seed=2, view="a", tone="day"):
    r = R(seed)
    sk1, sk2 = ("#8cc4e8", "#e8f2f4") if tone == "day" else ("#f0a870", "#f6e0b8")
    d = grad("g", sk1, sk2)
    b = f'<rect width="1600" height="900" fill="url(#g)"/>'
    b += "".join(f'<g opacity=".9"><ellipse cx="{cx}" cy="{cy}" rx="150" ry="34" fill="#fff"/><ellipse cx="{cx+90}" cy="{cy-18}" rx="110" ry="30" fill="#fff"/></g>' for cx, cy in ((260 + r.randint(-60, 60), 130), (900, 90), (1350, 170)))
    hx = 900 if view in ("a", "c") else 120
    b += f'<rect x="{hx}" y="300" width="560" height="250" fill="#f1e6c8"/><polygon points="{hx-20},304 {hx+280},200 {hx+580},304" fill="#a0503a"/>'
    b += "".join(f'<rect x="{hx+30+i*90}" y="350" width="54" height="80" fill="#9bc8e0"/>' for i in range(5)) + "".join(f'<rect x="{hx+60+i*130}" y="450" width="26" height="100" fill="#fff"/>' for i in range(4))
    b += f'<rect y="540" width="1600" height="360" fill="#7fa656"/><path d="M-100 900 L600 600 L760 600 L520 900 Z" fill="#dcc89c"/>'
    b += "".join(f'<ellipse cx="{r.randint(0,1600)}" cy="{r.randint(560,880)}" rx="26" ry="6" fill="#6a9446" opacity=".6"/>' for _ in range(28))
    b += lime(1380 if view != "b" else 200, 640, 1.0, seed) + lime(120 if view != "b" else 1450, 600, .8, seed + 1) + lime(760, 560, .5, seed + 2)
    # raspberry patch and bench
    px = 330 if view in ("a", "b") else 1000
    b += "".join(f'<circle cx="{px+i*46}" cy="{610+(i%3)*14}" r="38" fill="#3f7a3a"/>' for i in range(8)) + "".join(f'<circle cx="{px+r.randint(0,340)}" cy="{r.randint(590,640)}" r="6" fill="#c4432e"/>' for _ in range(14))
    bx = 1000 if view in ("a", "b") else 300
    b += f'<rect x="{bx}" y="700" width="330" height="22" fill="#6a4a30"/><rect x="{bx}" y="640" width="330" height="18" fill="#6a4a30"/><rect x="{bx+20}" y="720" width="18" height="70" fill="#4a3020"/><rect x="{bx+290}" y="720" width="18" height="70" fill="#4a3020"/><rect x="{bx+20}" y="640" width="14" height="80" fill="#4a3020"/><rect x="{bx+290}" y="640" width="14" height="80" fill="#4a3020"/>'
    if tone != "day": b += '<rect width="1600" height="900" fill="#ff9a50" opacity=".10"/>'
    return d, b


def hall(seed=3, view="a"):
    d = grad("h", "#cdbfa0", "#a89878")
    b = f'<rect width="1600" height="900" fill="url(#h)"/><rect y="600" width="1600" height="300" fill="#8c7e66"/>'
    b += "".join(f'<line x1="0" y1="{y}" x2="1600" y2="{y}" stroke="#000" stroke-opacity=".14" stroke-width="3"/>' for y in (660, 730, 820))
    b += "".join(f'<line x1="{x}" y1="600" x2="{x+(x-800)*.35}" y2="900" stroke="#000" stroke-opacity=".1" stroke-width="3"/>' for x in range(0, 1601, 160))
    b += f'<rect x="620" y="260" width="360" height="400" fill="#4a4a50"/><rect x="640" y="280" width="320" height="360" fill="#5a5a62"/><circle cx="930" cy="470" r="12" fill="#2a2a2a"/>'
    b += f'<rect x="60" y="150" width="200" height="320" fill="#f4a86a"/><rect x="48" y="138" width="224" height="344" fill="none" stroke="#e8dcc0" stroke-width="14"/><rect x="156" y="150" width="8" height="320" fill="#e8dcc0"/>'
    b += f'<polygon points="60,470 260,470 560,900 -100,900" fill="#ff7a3a" opacity=".28"/><polygon points="156,470 164,470 460,900 380,900" fill="#ff9a50" opacity=".2"/>'
    for i, x in enumerate((230, 410, 560, 1040, 1190, 1370)):
        w = 74 - (0 if i in (1, 4) else 8)
        b += f'<rect x="{x}" y="90" width="{w}" height="560" fill="#e6dccb"/><rect x="{x}" y="90" width="{w//4}" height="560" fill="#000" opacity=".08"/><rect x="{x-10}" y="640" width="{w+20}" height="24" fill="#cfc2aa"/><rect x="{x-10}" y="80" width="{w+20}" height="20" fill="#cfc2aa"/>'
    b += f'<rect x="1100" y="720" width="300" height="20" fill="#3f6a44"/><rect x="1110" y="650" width="280" height="14" fill="#3f6a44"/><rect x="1120" y="740" width="14" height="60" fill="#2a3a2a"/><rect x="1366" y="740" width="14" height="60" fill="#2a3a2a"/>'
    b += "".join(f'<polygon points="{x},640 {x+16},640 {x+28},800 {x-4},800" fill="#6a4a30" opacity=".9"/>' for x in (1480, 1520)) + '<rect x="1450" y="780" width="40" height="40" fill="#a0503a"/><rect x="1500" y="790" width="34" height="34" fill="#a0503a"/>'
    b += '<rect width="1600" height="900" fill="#ff8a40" opacity=".10"/>'
    return d, b


def prop_kite(x, y, s=1.0):
    return f'<g transform="translate({x} {y}) scale({s})"><polygon points="0,-90 50,-10 0,100 -50,-10" fill="#c4432e"/><path d="M0 -90 L0 100 M-50 -10 L50 -10" stroke="{PAPER}" stroke-width="4"/><path d="M0 100 Q-30 150 10 190 Q40 230 0 270" stroke="#7a4a2a" stroke-width="4" fill="none"/><circle cx="-4" cy="150" r="9" fill="{GOLD}"/><circle cx="14" cy="200" r="9" fill="{GOLD}"/></g>'


# ------------------------------------------------------------------ scenes
ORDER = ["ANN", "LIZ", "SCH", "KAT", "MAT", "KOL", "VER", "NP", "RAK", "BEL", "SHP", "ISL", "BOL"]
ACTSET = {"I": "room", "II": "garden", "III": "room", "IV": "hall", "V": "room"}
LOC = {"room": "the drawing-room", "garden": "the garden", "hall": "the stone hall"}
FULL = {"NP": "Natalya Petrovna", "RAK": "Rakitin", "BEL": "Belyaev", "VER": "Vera", "SHP": "Shpigelsky", "ISL": "Islayev", "ANN": "Anna Semyonovna", "LIZ": "Lizaveta Bogdanovna",
        "BOL": "Bolshintsov", "SCH": "Schaaf", "KAT": "Katya", "KOL": "Kolya", "MAT": "Matvei"}


def compose(name, act, cast, seed, props=(), view="a", tone="day"):
    kind = ACTSET[act]
    if kind == "room": d, b = room({"I": "day", "III": "late", "V": "morning"}[act], seed)
    elif kind == "garden": d, b = garden(seed, view, "day")
    else: d, b = hall(seed)
    cast = sorted(cast, key=lambda c: ORDER.index(c))[:5]
    n = len(cast); pos = {}
    x0, x1 = (330, 1270) if n > 2 else (560, 1040)
    for i, c in enumerate(cast):
        x = x0 + (x1 - x0) * (i / (n - 1) if n > 1 else .5)
        pos[c] = (x, 800 + (i % 2) * -40, 1.9 - (i % 2) * .16)
    if "cards" in props:
        for c, p in (("ANN", (1010, 760)), ("LIZ", (1200, 790)), ("SCH", (1380, 760))):
            if c in cast: pos[c] = (p[0], p[1], 1.7)
    if "cards" in props:
        for c, p in (("NP", (320, 810)), ("RAK", (560, 790))):
            if c in cast: pos[c] = (p[0], p[1], 1.8)
    fg = ""
    if "kite" in props: b += prop_kite(1160, 270, 1.0)
    if "bow" in props: fg += '<path d="M240 560 Q190 660 240 760" stroke="#6a4a2a" stroke-width="8" fill="none"/>'
    for c in sorted(cast, key=lambda c: pos[c][1]):
        x, y, s = pos[c]
        fg += fig(x, y, s, c, flip=(x > 800 and c not in ("ANN",)) if kind != "room" or True else False, pose=1 if c in ("NP", "VER") else 0)
    body = b + fg
    focus = [(round(sum(p[0] for p in pos.values()) / n / 1600, 2), .6)] + [(round(pos[c][0] / 1600, 2), .55) for c in cast[:2]]
    while len(focus) < 3: focus.append((0.5, 0.5))
    alt = f"{', '.join(FULL[c] for c in cast)} in {LOC[kind]}" if cast else f"{LOC[kind].capitalize()}"
    return svg(body, d), focus[:3], alt, ("leaves" if kind == "garden" else "")


KEYS = {"1_cards": ("I", ["NP", "RAK", "ANN", "LIZ", "SCH"], ("cards",), "a", "Natalya Petrovna and Rakitin at the round table, Anna Semyonovna, Lizaveta Bogdanovna and Schaaf playing preference in the drawing-room"),
        "2_kite": ("II", ["VER", "BEL"], ("kite",), "a", "Vera and Belyaev with a red kite in the garden under the limes"),
        "3_confidence": ("III", ["NP", "VER"], (), "a", "Natalya Petrovna and Vera in the drawing-room at the moment of the confession"),
        "4_hall": ("IV", ["NP", "BEL"], (), "a", "Natalya Petrovna and Belyaev in the empty stone hall in the red evening light"),
        "5_parting": ("V", ["RAK", "ISL", "NP"], (), "a", "Rakitin and Islayev in the drawing-room on the morning of the parting")}


def keys():
    out = {}
    for k, (part, cast, props, view, alt) in KEYS.items():
        s, f, a, e = compose(k, part, cast, 7 + len(k), props, view)
        open(f"{OUT}/{k}.svg", "w", encoding="utf-8").write(s)
        out[k] = (f, alt, e)
    return out


def cover(lang="en"):
    d, b = garden(11, "a", "day")
    b = b.replace('<rect width="1600" height="900" fill="url(#g)"/>', "")
    kb = prop_kite(1060, 200, 1.0) + fig(520, 820, 1.9, "VER", pose=1) + fig(760, 830, 1.95, "BEL", flip=True)
    d2 = grad("ct", "#22405a", "#8cc4e8") + d
    body = f'<rect width="3000" height="1330" fill="url(#ct)"/><g transform="translate(0 1313) scale(1.875)"><rect width="1600" height="900" fill="url(#g)"/>{b}{kb}</g>'
    a, t1, t2 = ("IVAN TURGENEV", "A Month in", "the Country") if lang == "en" else ("ИВАН ТУРГЕНЕВ", "Месяц", "в деревне")
    fs = 250 if lang == "en" else 290
    sty = f'font-family="Georgia, serif" text-anchor="middle" fill="{PAPER}" stroke="#1d3040" stroke-width="10" paint-order="stroke"'
    body += (f'<text x="1500" y="330" {sty.replace(PAPER, "#f0d68a").replace(chr(115)+"troke-width=" + chr(34) + "10", "stroke-width=" + chr(34) + "6")} font-size="92" letter-spacing="30">{a}</text>'
             f'<text x="1500" y="640" {sty} font-weight="bold" font-size="{fs}">{t1}</text><text x="1500" y="{640+fs*1.0:.0f}" {sty} font-weight="bold" font-size="{fs}">{t2}</text>'
             f'<rect x="1200" y="{640+fs+70:.0f}" width="600" height="8" fill="#f0d68a"/><rect x="1330" y="{640+fs+100:.0f}" width="340" height="5" fill="#f0d68a"/>')
    return svg(body, d2, 3000, 3000)


def est_seconds(r): return len(r["text"].split()) / 2.7 + (0.75 if r["paragraph"] else 0)


def plan_scenes():
    rows = json.load(open("A_Month_in_the_Country_voice_script.json", encoding="utf-8"))
    t, cur, scenes = 0.0, None, []
    start_t, start_part, last_par = 0.0, None, None
    for k, r in enumerate(rows):
        new = False
        if r["part"] != start_part: new = True
        elif (t - start_t > 150 and (r["speaker"] == "NARRATOR" or r["paragraph"] != last_par)) or t - start_t > 230: new = True
        if new:
            scenes.append({"id": r["id"], "part": r["part"], "rows": []}); start_t, start_part = t, r["part"]
        scenes[-1]["rows"].append(r)
        t += est_seconds(r) + (.3 if k else 0); last_par = r["paragraph"]
    return scenes, t


PROPS_BY_ROW = [("I", 0, 120, ("cards",)), ("I", 120, 150, ()), ("I", 60, 110, ("bow",)), ("II", 100, 200, ("kite",)), ("II", 0, 80, ())]


def main():
    scenes, total = plan_scenes()
    print("estimated audio", round(total / 60), "min,", len(scenes), "scenes")
    units = json.load(open("unit_rows.json"))  # voice row id -> unit row
    book_scenes, alt, focus, fx = [], {}, {}, {}
    cnt = collections.Counter()
    for k, sc in enumerate(scenes):
        part = sc["part"]; cnt[part] += 1
        name = f"{part.lower()}{cnt[part]:02d}"
        spk = collections.Counter(r["speaker"] for r in sc["rows"] if r["speaker"] != "NARRATOR")
        cast = [c for c, n in spk.most_common(4) if n >= 2] or [c for c, n in spk.most_common(2)]
        u0 = units[str(sc["id"])]
        props = ()
        if part == "I" and u0 < 100: props = ("cards",)
        if part == "II" and 423 <= u0 < 700: props = ("kite",)
        view = "abc"[cnt[part] % 3]
        s, f, a, e = compose(name, part, cast, 100 + k, props, view)
        open(f"{OUT}/{name}.svg", "w", encoding="utf-8").write(s)
        book_scenes.append({"id": sc["id"], "art": name}); alt[name] = a; focus[name] = f
        if e: fx[name] = e
        sc["art"] = name
    kk = keys()
    for k, (f, a, e) in kk.items(): alt[k] = a; focus[k] = f; (fx.__setitem__(k, e) if e else None)
    open(f"{OUT}/cover.svg", "w", encoding="utf-8").write(cover("en")); open(f"{OUT}/cover_ru.svg", "w", encoding="utf-8").write(cover("ru"))
    json.dump({"scenes": book_scenes, "art_alt": alt, "focus": focus, "fx": fx}, open("scenes_plan.json", "w"), indent=1)
    return scenes


if __name__ == "__main__":
    main()
