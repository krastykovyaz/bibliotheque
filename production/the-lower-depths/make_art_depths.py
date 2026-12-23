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
    "KOS": dict(sex="m", hair="#c8c0b0", top="#5a4636", bot="#3a3026", h=.93, w=1.0, ex="bald"),
    "VAS": dict(sex="f", hair="#2a1a14", top="#9a2e3e", bot="#7a2434", h=1.0, w=1.0, ex="bun"),
    "NAT": dict(sex="f", hair="#7a4a2a", top="#e6dcc8", bot="#6a7a9a", h=.93, w=.85, ex="braid"),
    "MIE": dict(sex="m", hair="#3a2a20", top="#2a3a5a", bot="#22283a", h=1.0, w=1.3, ex="side"),
    "PEP": dict(sex="m", hair="#2a1a14", top="#b03a2a", bot="#2a2a30", h=1.05, w=.95, ex="tousled"),
    "KLE": dict(sex="m", hair="#4a3a2a", top="#6a5a42", bot="#3a3226", h=.95, w=.95, ex="side"),
    "ANN": dict(sex="f", hair="#cfc8b8", top="#6a5a62", bot="#4a3a52", h=.88, w=.95, ex="cap"),
    "NAS": dict(sex="f", hair="#3a2418", top="#c9544a", bot="#4a3a52", h=.93, w=.9, ex="curls"),
    "KVA": dict(sex="f", hair="#a06a3a", top="#d8c8a8", bot="#8a6a4a", h=.95, w=1.4, ex="scarf"),
    "BUB": dict(sex="m", hair="#7a7a7a", top="#7a6a4a", bot="#3a3a3a", h=.97, w=1.1, ex="bald"),
    "BAR": dict(sex="m", hair="#8a7a5a", top="#4a4a58", bot="#33333f", h=1.02, w=.95, ex="side"),
    "SAT": dict(sex="m", hair="#2a2a2a", top="#6a6a74", bot="#3a3a3a", h=1.06, w=1.05, ex="tousled"),
    "ACT": dict(sex="m", hair="#9a8a70", top="#5a3a3a", bot="#3a3a44", h=.98, w=.9, ex="side"),
    "LUK": dict(sex="m", hair="#ece8e0", top="#7a6248", bot="#5a4a38", h=.95, w=1.0, ex="beard"),
    "ALY": dict(sex="m", hair="#8a5a30", top="#5a7a9a", bot="#3a3a3a", h=.98, w=.85, ex="tousled"),
    "ZOB": dict(sex="m", hair="#2a2020", top="#7a4a3a", bot="#3a3a2e", h=1.0, w=1.25, ex="nose"),
    "TAR": dict(sex="m", hair="#1a1410", top="#3a5a4a", bot="#2a2a2a", h=.96, w=1.0, ex="cap"),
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
def radial(i, c, o1, o2=0):
    return f'<radialGradient id="{i}"><stop offset="0" stop-color="{c}" stop-opacity="{o1}"/><stop offset="1" stop-color="{c}" stop-opacity="{o2}"/></radialGradient>'


def cellar(tone="morning", seed=1, view="a"):
    r = R(seed)
    wall1, wall2, floor = {"morning": ("#5b5247", "#3a332b", "#4d3d2e"), "evening": ("#4f463b", "#2d2721", "#43342a"), "night": ("#37363f", "#1f1f27", "#2c2a2e")}[tone]
    d = grad("w", wall1, wall2) + radial("lamp", "#ffcf7a", .85) + radial("lampn", "#ffb050", .5)
    b = f'<rect width="1600" height="900" fill="url(#w)"/>'
    # stone blocks
    for y in range(0, 640, 64):
        off = 0 if (y // 64) % 2 else 80
        for x in range(-80 + off, 1600, 160):
            c = r.choice(["#ffffff", "#000000"]); b += f'<rect x="{x}" y="{y}" width="158" height="62" fill="{c}" opacity="{r.uniform(.02, .09):.2f}"/>'
    # vault arches
    b += "".join(f'<path d="M{x} 0 Q{x+200} 220 {x+400} 0 Z" fill="#000" opacity=".16"/>' for x in (-100, 300, 700, 1100, 1500))
    b += "".join(f'<path d="M{x} 0 Q{x+200} 220 {x+400} 0" fill="none" stroke="#c9b99a" stroke-opacity=".12" stroke-width="6"/>' for x in (-100, 300, 700, 1100, 1500))
    # window high on the right and its light
    sky = {"morning": "#cfe0ea", "evening": "#e9a566", "night": "#16203a"}[tone]
    b += f'<rect x="1150" y="60" width="250" height="170" fill="#2a241e"/><rect x="1166" y="76" width="218" height="138" fill="{sky}"/><rect x="1272" y="76" width="6" height="138" fill="#2a241e"/><rect x="1166" y="140" width="218" height="6" fill="#2a241e"/>'
    if tone != "night":
        b += f'<polygon points="1166,214 1384,214 1100,860 560,860" fill="#fff4d0" opacity="{.16 if tone=="morning" else .10}"/>'
    # floor
    b += f'<rect y="640" width="1600" height="260" fill="{floor}"/>' + "".join(f'<line x1="0" y1="{y}" x2="1600" y2="{y}" stroke="#000" stroke-opacity=".22" stroke-width="3"/>' for y in (700, 770, 850))
    b += "".join(f'<ellipse cx="{r.randint(0,1600)}" cy="{r.randint(660,880)}" rx="{r.randint(20,60)}" ry="6" fill="#000" opacity=".14"/>' for _ in range(14))
    # the big stove on the left, whitewash gone grey
    b += '<rect x="30" y="300" width="340" height="340" fill="#8a8277"/><rect x="30" y="300" width="340" height="30" fill="#6a6359"/><path d="M110 640 L110 520 Q200 430 290 520 L290 640 Z" fill="#17120e"/><rect x="30" y="300" width="60" height="340" fill="#000" opacity=".12"/>'
    b += '<rect x="60" y="250" width="280" height="56" rx="10" fill="#6a5a46"/><path d="M80 262 Q200 232 320 262" stroke="#8a4a3a" stroke-width="10" fill="none"/>'      # rags on the stove top
    # door to the kitchen
    b += '<rect x="420" y="330" width="140" height="310" fill="#2b231c"/><rect x="432" y="342" width="116" height="286" fill="#392e24"/><rect x="496" y="342" width="6" height="286" fill="#2b231c"/><circle cx="530" cy="500" r="7" fill="#b8924a"/>'
    # the big bed with dirty chintz curtain
    b += '<rect x="610" y="470" width="300" height="190" fill="#4a3a2c"/><path d="M610 470 L910 470 L910 640 Q880 600 850 640 Q820 600 790 640 Q760 600 730 640 Q700 600 670 640 Q640 600 610 640 Z" fill="#a89878"/>' + "".join(f'<circle cx="{650+i*52}" cy="{500+(i%2)*34}" r="9" fill="#8a4a3a" opacity=".7"/>' for i in range(5))
    # bunks on the right and Pepel's partition
    for k, x in enumerate((960, 1100)):
        b += f'<rect x="{x}" y="470" width="130" height="14" fill="#6a5238"/><rect x="{x+6}" y="484" width="12" height="150" fill="#4a3822"/><rect x="{x+110}" y="484" width="12" height="150" fill="#4a3822"/><rect x="{x}" y="400" width="130" height="14" fill="#6a5238"/><rect x="{x+6}" y="414" width="12" height="56" fill="#4a3822"/><path d="M{x+14} 450 q50 -34 100 0 v20 h-100 z" fill="{["#7a4a3a","#4a5a6a"][k]}"/>'
    b += '<rect x="1250" y="300" width="350" height="340" fill="#6a5238" opacity=".95"/>' + "".join(f'<rect x="{1250+i*58}" y="300" width="4" height="340" fill="#3a2a1a"/>' for i in range(7)) + '<rect x="1360" y="400" width="90" height="240" fill="#2a2018"/>'
    # table, benches, samovar spot
    b += '<rect x="560" y="690" width="520" height="26" fill="#7a6246"/><rect x="580" y="716" width="22" height="130" fill="#4a3a2a"/><rect x="1040" y="716" width="22" height="130" fill="#4a3a2a"/><rect x="540" y="790" width="560" height="20" fill="#5a4630"/>'
    # anvil block with vise, foreground left
    b += '<rect x="90" y="760" width="120" height="100" fill="#5a4630"/><rect x="100" y="740" width="100" height="24" fill="#3c3c44"/><rect x="110" y="716" width="30" height="30" fill="#2a2a30"/>' + "".join(f'<ellipse cx="{240+i*30}" cy="{850+(i%2)*6}" rx="26" ry="9" fill="#9a8a62" opacity=".9"/>' for i in range(3))
    if tone == "evening":
        b += '<rect width="1600" height="900" fill="#ff9a40" opacity=".08"/><circle cx="800" cy="560" r="620" fill="url(#lamp)" opacity=".55"/>'
    if tone == "night":
        b += '<rect width="1600" height="900" fill="#0a1030" opacity=".28"/><circle cx="800" cy="610" r="520" fill="url(#lampn)"/>'
    if tone != "morning":
        b += '<rect x="796" y="0" width="6" height="400" fill="#2a2018"/><path d="M770 420 L830 420 L850 470 L750 470 Z" fill="#5a4a2a"/><ellipse cx="800" cy="462" rx="24" ry="10" fill="#ffe08a"/>'
    return d, mirror(b, view)


def mirror(b, view):
    if view == "b":
        return f'<g transform="translate(1600 0) scale(-1 1)">{b}</g>'
    if view == "c":
        return f'<g transform="translate(-260 -140) scale(1.25)">{b}</g>'
    return b


def waste(tone="day", seed=2, view="a"):
    r = R(seed)
    sk1, sk2 = ("#9cc4de", "#ece2c8") if tone == "day" else ("#e8956a", "#f6dca8")
    d = grad("s", sk1, sk2)
    b = '<rect width="1600" height="900" fill="url(#s)"/>'
    b += "".join(f'<ellipse cx="{cx}" cy="{cy}" rx="150" ry="30" fill="#fff" opacity=".7"/>' for cx, cy in ((260, 90), (880, 60), (1400, 120)))
    # the tall red brick wall
    b += '<rect x="0" y="130" width="1600" height="470" fill="#8a4a3a"/>'
    for y in range(130, 600, 30):
        off = 0 if (y // 30) % 2 else 40
        b += "".join(f'<rect x="{x}" y="{y}" width="78" height="28" fill="{r.choice(["#9a5444","#7a4034","#8e4a3a","#a15a48"])}"/>' for x in range(-40 + off, 1600, 80))
    b += '<rect x="0" y="120" width="1600" height="16" fill="#5a2e24"/>'
    # the passage between walls, dark, on the left, and the Kostilyov house on the right with a lit window
    b += '<rect x="170" y="300" width="150" height="300" fill="#1c1410"/><rect x="1180" y="190" width="330" height="410" fill="#c9b98e"/><polygon points="1150,196 1345,100 1540,196" fill="#6a3a2a"/><rect x="1260" y="260" width="110" height="150" fill="#3a2a22"/><rect x="1272" y="272" width="86" height="126" fill="#f2c870"/><rect x="1311" y="272" width="6" height="126" fill="#3a2a22"/><rect x="1400" y="420" width="70" height="170" fill="#5a4030"/>'
    # ground
    b += '<rect y="580" width="1600" height="320" fill="#7d6c4a"/>' + "".join(f'<ellipse cx="{r.randint(0,1600)}" cy="{r.randint(600,880)}" rx="{r.randint(24,70)}" ry="7" fill="#5a4a30" opacity=".5"/>' for _ in range(24))
    b += "".join(f'<circle cx="{r.randint(0,1600)}" cy="{r.randint(610,880)}" r="{r.randint(4,10)}" fill="#8a7e6a"/>' for _ in range(22))
    # junk: barrels, planks, an old sledge, an iron stove, rags
    b += '<ellipse cx="260" cy="700" rx="70" ry="16" fill="#4a3a2a"/><rect x="190" y="620" width="140" height="80" fill="#6a4a2e"/><rect x="190" y="640" width="140" height="8" fill="#3a2a1a"/><rect x="190" y="670" width="140" height="8" fill="#3a2a1a"/>'
    b += '<polygon points="520,720 760,690 770,704 540,740" fill="#7a5a38"/><polygon points="540,740 770,704 776,716 550,756" fill="#5a4026"/><polygon points="980,640 1100,630 1104,660 984,670" fill="#6a4a2e"/>'
    b += '<rect x="840" y="600" width="90" height="70" fill="#3a3a40"/><rect x="852" y="560" width="14" height="44" fill="#3a3a40"/><path d="M1060 700 q60 -60 120 0 z" fill="#8a7a62"/><path d="M60 640 q80 -90 160 0 q-80 20 -160 0z" fill="#6a7a42"/>'
    # elder bushes and weeds
    for x, y, s in ((120, 640, 1.0), (1030, 600, .8), (1490, 700, 1.1), (700, 590, .7)):
        b += "".join(f'<circle cx="{x+dx*s}" cy="{y+dy*s}" r="{rr*s}" fill="{r.choice(["#4a6a36","#587a40","#3d5a2e"])}"/>' for dx, dy, rr in ((0, 0, 60), (-50, 20, 42), (52, 24, 44), (10, -40, 40)))
    b += "".join(f'<path d="M{x} 880 q{r.randint(-14,14)} -40 {r.randint(-6,6)} -70" stroke="#4a6a36" stroke-width="5" fill="none"/>' for x in range(30, 1600, 70))
    if tone != "day":
        b += '<rect width="1600" height="900" fill="#ff7a3a" opacity=".12"/><polygon points="0,600 500,600 300,900 -200,900" fill="#ffd890" opacity=".08"/>'
    return d, mirror(b, view)


PEOPLE = {"KOSTILYOFF": "KOS", "VASSILISA": "VAS", "NATASHA": "NAT", "MIEDVIEDIEFF": "MIE", "PEPEL": "PEP", "KLESHTCH": "KLE", "ANNA": "ANN", "NASTYA": "NAS", "KVASHNYA": "KVA",
          "BUBNOFF": "BUB", "BARON": "BAR", "SATINE": "SAT", "ACTOR": "ACT", "LUKA": "LUK", "ALYOSHKA": "ALY", "ZOB": "ZOB", "TARTAR": "TAR"}
FULL = {"KOS": "Kostilyoff", "VAS": "Vassilisa", "NAT": "Natasha", "MIE": "Miedviedieff", "PEP": "Pepel", "KLE": "Kleshtch", "ANN": "Anna", "NAS": "Nastya", "KVA": "Kvashnya",
        "BUB": "Bubnoff", "BAR": "the Baron", "SAT": "Satine", "ACT": "the Actor", "LUK": "Luka", "ALY": "Alyoshka", "ZOB": "Zob", "TAR": "the Tartar"}
ORDER = ["LUK", "PEP", "SAT", "NAT", "VAS", "KOS", "ANN", "KLE", "ACT", "BAR", "NAS", "KVA", "BUB", "MIE", "ALY", "ZOB", "TAR"]
ACTSET = {"I": "cellar", "II": "cellar", "III": "waste", "IV": "cellar"}
TONE = {"I": "morning", "II": "evening", "III": "day", "IV": "night"}
LOC = {"cellar": "the cellar", "waste": "the waste ground"}


def prop_samovar(x, y, s=1.0):
    return f'<g transform="translate({x} {y}) scale({s})"><rect x="-26" y="-70" width="52" height="64" rx="12" fill="#b88a3a"/><rect x="-14" y="-92" width="28" height="24" fill="#8a6a2a"/><rect x="-6" y="-104" width="12" height="14" fill="#6a4a1a"/><rect x="-36" y="-52" width="12" height="8" fill="#8a6a2a"/><rect x="24" y="-52" width="12" height="8" fill="#8a6a2a"/><ellipse cx="0" cy="-4" rx="30" ry="6" fill="#6a4a1a"/></g>'


def prop_cards(x, y):
    return "".join(f'<rect x="{x+i*34}" y="{y+(i%2)*6}" width="26" height="36" rx="3" fill="#f6ecd2" transform="rotate({(-8,6,-3,10,-6)[i]} {x+i*34+13} {y+18})"/>' for i in range(5))


def prop_stick(x, y):
    return f'<g transform="translate({x} {y})"><path d="M0 0 L0 -250" stroke="#6a4a2a" stroke-width="9"/><path d="M-40 -60 q-30 -30 -18 -78 q30 8 44 50z" fill="#9a7a4a"/></g>'


def compose(name, act, cast, seed, props=(), view="a", tone=None):
    kind = ACTSET[act]
    tone = tone or TONE[act]
    d, b = cellar(tone, seed, view) if kind == "cellar" else waste(tone, seed, view)
    cast = sorted(cast, key=lambda c: ORDER.index(c))[:5]
    n = len(cast); pos = {}
    x0, x1 = (330, 1270) if n > 2 else (560, 1040)
    for i, c in enumerate(cast):
        x = x0 + (x1 - x0) * (i / (n - 1) if n > 1 else .5)
        pos[c] = (x, 810 + (i % 2) * -42, 1.9 - (i % 2) * .16)
    if "samovar" in props: b += prop_samovar(800, 700, 1.3)
    if "cards" in props: b += prop_cards(700, 676)
    fg = ""
    if "stick" in props and "LUK" in pos: fg += prop_stick(pos["LUK"][0] + 70, pos["LUK"][1])
    for c in sorted(cast, key=lambda c: pos[c][1]):
        x, y, s = pos[c]
        fg += fig(x, y, s, c, flip=(x > 800), pose=1 if c in ("LUK", "NAT", "ANN") else 0)
    focus = [(round(sum(p[0] for p in pos.values()) / max(n, 1) / 1600, 2), .6)] + [(round(pos[c][0] / 1600, 2), .55) for c in cast[:2]]
    while len(focus) < 3: focus.append((0.5, 0.5))
    alt = f"{', '.join(FULL[c] for c in cast)} in {LOC[kind]}" if cast else LOC[kind].capitalize()
    fx = "flicker" if (act in ("II", "IV")) else ""
    return svg(b + fg, d), focus[:3], alt, fx


KEYS = {"1_cellar": ("I", ["KVA", "BUB", "KLE", "NAS", "BAR"], ("samovar",), "a", "Kvashnya at the samovar, Bubnoff, Kleshtch, Nastya and the Baron in the morning cellar"),
        "2_cards": ("II", ["LUK", "ANN", "SAT", "BUB", "TAR"], ("cards",), "b", "Luka at Anna's bed while Satine, Bubnoff and the Tartar play cards in the evening cellar"),
        "3_waste": ("III", ["PEP", "NAT", "LUK", "VAS"], (), "a", "Pepel, Natasha, Luka and Vassilisa on the waste ground by the red brick wall"),
        "4_night": ("IV", ["SAT", "BAR", "NAS", "KLE", "ACT"], (), "a", "Satine, the Baron, Nastya, Kleshtch and the Actor in the night cellar")}


def keys():
    out = {}
    for k, (part, cast, props, view, alt) in KEYS.items():
        tone = "late" if part == "III" else None
        s, f, a, e = compose(k, part, cast, 7 + len(k), props, view, tone)
        open(f"{OUT}/{k}.svg", "w", encoding="utf-8").write(s)
        out[k] = (f, alt, e)
    return out


def cover(lang="en"):
    d, b = cellar("night", 11, "a")
    b = b.replace('<rect width="1600" height="900" fill="url(#w)"/>', "")
    kb = fig(470, 830, 1.9, "LUK", pose=1) + prop_stick(560, 830) + fig(780, 840, 1.95, "SAT", flip=True) + fig(1060, 830, 1.85, "NAS") + fig(1280, 835, 1.8, "KLE", flip=True)
    d2 = grad("ct", "#1a1c2e", "#4a4a5a") + d
    body = f'<rect width="3000" height="1330" fill="url(#ct)"/><g transform="translate(0 1313) scale(1.875)"><rect width="1600" height="900" fill="url(#w)"/>{b}{kb}</g>'
    a, t1, t2 = ("MAXIM GORKY", "The Lower", "Depths") if lang == "en" else ("МАКСИМ ГОРЬКИЙ", "На", "дне")
    fs = 250 if lang == "en" else 330
    sty = f'font-family="Georgia, serif" text-anchor="middle" fill="{PAPER}" stroke="#1a1c2e" stroke-width="10" paint-order="stroke"'
    body += (f'<text x="1500" y="330" font-family="Georgia, serif" text-anchor="middle" fill="#f0d68a" stroke="#1a1c2e" stroke-width="6" paint-order="stroke" font-size="92" letter-spacing="30">{a}</text>'
             f'<text x="1500" y="640" {sty} font-weight="bold" font-size="{fs}">{t1}</text><text x="1500" y="{640+fs*1.0:.0f}" {sty} font-weight="bold" font-size="{fs}">{t2}</text>'
             f'<rect x="1200" y="{640+fs+70:.0f}" width="600" height="8" fill="#f0d68a"/><rect x="1330" y="{640+fs+100:.0f}" width="340" height="5" fill="#f0d68a"/>')
    return svg(body, d2, 3000, 3000)


def est_seconds(r): return len(r["text"].split()) / 2.7 + (0.75 if r["paragraph"] else 0)


def plan_scenes():
    rows = json.load(open("The_Lower_Depths_voice_script.json", encoding="utf-8"))
    ru = json.load(open("The_Lower_Depths_voice_script_ru.json", encoding="utf-8"))
    common = {(r["part"], r["paragraph"]) for r in rows} & {(r["part"], r["paragraph"]) for r in ru}
    t, scenes = 0.0, []
    start_t, start_part, last_par = 0.0, None, None
    for k, r in enumerate(rows):
        first_of_par = k == 0 or (rows[k - 1]["part"], rows[k - 1]["paragraph"]) != (r["part"], r["paragraph"])
        ok = first_of_par and (r["part"], r["paragraph"]) in common
        new = False
        if r["part"] != start_part: new = True
        elif ok and ((t - start_t > 200 and r["paragraph"] % 2 == 0) or t - start_t > 300): new = True
        if new:
            assert ok, ("a scene cannot start here", r["id"])
            scenes.append({"id": r["id"], "part": r["part"], "rows": []}); start_t, start_part = t, r["part"]
        scenes[-1]["rows"].append(r)
        t += est_seconds(r) + (.3 if k else 0); last_par = r["paragraph"]
    return scenes, t


def main():
    scenes, total = plan_scenes()
    print("estimated audio", round(total / 60), "min,", len(scenes), "scenes")
    book_scenes, alt, focus, fx = [], {}, {}, {}
    cnt = collections.Counter()
    for k, sc in enumerate(scenes):
        part = sc["part"]; cnt[part] += 1
        name = f"{part.lower()}{cnt[part]:02d}"
        spk = collections.Counter(PEOPLE[r["speaker"]] for r in sc["rows"] if r["speaker"] != "NARRATOR")
        cast = [c for c, n in spk.most_common(4) if n >= 2] or [c for c, n in spk.most_common(2)]
        props = ()
        if part == "I" and cnt[part] <= 3: props = ("samovar",)
        if part == "II" and cnt[part] <= 3: props = ("cards",)
        if "LUK" in cast and part != "II": props = props + ("stick",)
        view = "abc"[cnt[part] % 3]
        tone = None
        if part == "III": tone = "late" if cnt[part] > len([s for s in scenes if s["part"] == "III"]) * 0.6 else "day"
        s, f, a, e = compose(name, part, cast, 100 + k, props, view, tone)
        open(f"{OUT}/{name}.svg", "w", encoding="utf-8").write(s)
        book_scenes.append({"id": sc["id"], "art": name}); alt[name] = a; focus[name] = f
        if e: fx[name] = e
    kk = keys()
    for k, (f, a, e) in kk.items():
        alt[k] = a; focus[k] = f
        if e: fx[k] = e
    open(f"{OUT}/cover.svg", "w", encoding="utf-8").write(cover("en")); open(f"{OUT}/cover_ru.svg", "w", encoding="utf-8").write(cover("ru"))
    json.dump({"scenes": book_scenes, "art_alt": alt, "focus": focus, "fx": fx}, open("scenes_plan.json", "w"), indent=1)
    return scenes


if __name__ == "__main__":
    main()
