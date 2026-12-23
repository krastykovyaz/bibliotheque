#!/usr/bin/env python3
"""Pictures and covers for The Sparrow: a sunny birch avenue, a friendly spaniel-like dog, a round brave sparrow and his fluffy chick."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "the-tale-of-the-fisherman-and-the-fish"))
from kids_art import *


def sparrow(x, y, s=1.0, flip=1, chick=False, mood="calm", wings="folded"):
    """A round sparrow facing right, feet at (x, y). mood: calm | brave | cheep; wings: folded | spread | up."""
    g = f'<g transform="translate({x} {y}) scale({s*flip} {s})">'
    back, belly = ("#c89868", "#f4e4c8") if chick else ("#9a6a42", "#ecdcc4")
    g += '<path d="M-20 -26 V0 M18 -26 V0 M-20 0 H-4 M18 0 H34" stroke="#c8784a" stroke-width="9" fill="none" stroke-linecap="round"/>'
    g += f'<path d="M-60 -70 L-136 -104 L-122 -66 L-136 -40 Z" fill="{"#a8784a" if chick else "#7a4e30"}"/>'
    if wings != "folded":
        g += '<path d="M-20 -110 Q-90 -230 -140 -200 Q-110 -180 -126 -164 Q-90 -150 -104 -130 Q-60 -108 -30 -80 Z" fill="#7a4e30"/>' if not chick else '<path d="M-40 -90 Q-110 -120 -120 -70 Q-80 -70 -50 -56 Z" fill="#a8784a"/>'
    g += f'<ellipse cx="0" cy="-74" rx="76" ry="60" fill="{back}"/><ellipse cx="18" cy="-60" rx="54" ry="42" fill="{belly}"/>'
    g += f'<circle cx="44" cy="-130" r="52" fill="{back}"/><ellipse cx="56" cy="-112" rx="34" ry="24" fill="{belly}"/>'
    if not chick:
        g += '<path d="M10 -164 Q44 -196 82 -164 Q46 -176 10 -164 Z" fill="#6a4028"/><path d="M62 -112 Q92 -92 66 -62 Q50 -50 46 -80 Z" fill="#3a2a24"/>'
    else:
        g += '<path d="M28 -178 q4 -30 18 -6 q10 -30 18 4" stroke="#c89868" stroke-width="8" fill="none" stroke-linecap="round"/>'
    beak = "#ffd23a" if chick else "#6a5048"
    if mood == "cheep":
        g += f'<path d="M90 -140 L130 -148 L92 -128 Z M90 -124 L122 -108 L88 -114 Z" fill="{beak}"/>'
    else:
        g += f'<path d="M90 -138 L126 -124 L88 -112 Z" fill="{beak}"/>'
    if chick: g += '<path d="M86 -112 Q98 -104 90 -98" stroke="#ffd23a" stroke-width="7" fill="none" stroke-linecap="round"/>'
    g += f'<circle cx="62" cy="-140" r="11" fill="{INK}"/><circle cx="66" cy="-144" r="4" fill="#fff"/>'
    if mood == "brave": g += f'<path d="M44 -164 L74 -154" stroke="{INK}" stroke-width="7" stroke-linecap="round"/>'
    if wings == "folded":
        g += f'<path d="M-52 -96 Q0 -120 24 -78 Q-6 -44 -62 -62 Z" fill="{"#a8784a" if chick else "#7a4e30"}"/><path d="M-38 -80 Q-10 -86 6 -72" stroke="#f4e4c8" stroke-width="7" fill="none" stroke-linecap="round"/>'
    elif chick:
        g += '<path d="M-34 -92 Q-70 -176 -112 -150 Q-86 -138 -100 -118 Q-66 -108 -74 -90 Q-40 -76 -14 -62 Z" fill="#a8784a"/>'
    else:
        g += '<path d="M-4 -100 Q-40 -220 -100 -226 Q-76 -196 -92 -180 Q-60 -168 -72 -144 Q-34 -124 0 -80 Z" fill="#9a6a42"/>'
    return g + '</g>'


def dog_(x, y, s=1.0, flip=1, mood="smile"):
    """Trezor, a floppy-eared brown-and-white hunting dog facing right. mood: smile | creep | open | shy."""
    g = f'<g transform="translate({x} {y}) scale({s*flip} {s})"><ellipse cx="0" cy="6" rx="120" ry="13" fill="#000" opacity=".1"/>'
    low = 34 if mood in ("creep", "shy") else 0
    tail = "-92 -90 Q-130 -60 -112 -20" if mood == "shy" else "-92 -100 Q-150 -130 -150 -180"
    g += f'<path d="M{tail}" stroke="#a86a3a" stroke-width="24" fill="none" stroke-linecap="round"/>'
    g += "".join(f'<rect x="{lx}" y="{-70+low}" width="28" height="{72-low}" rx="13" fill="#fff6ea"/>' for lx in (-86, -52, 34, 68))
    g += f'<g transform="translate(0 {low})"><ellipse cx="-10" cy="-92" rx="104" ry="52" fill="#fff6ea"/><ellipse cx="-44" cy="-108" rx="48" ry="30" fill="#a86a3a"/><ellipse cx="24" cy="-80" rx="24" ry="17" fill="#a86a3a"/>'
    g += '<circle cx="104" cy="-150" r="54" fill="#fff6ea"/><ellipse cx="150" cy="-132" rx="36" ry="26" fill="#fff6ea"/><ellipse cx="180" cy="-142" rx="15" ry="12" fill="#3a2418"/>'
    g += '<path d="M84 -196 Q34 -186 52 -108 Q74 -86 90 -112 Q86 -150 108 -190 Z" fill="#8a5430"/>'
    g += f'<circle cx="122" cy="-164" r="10" fill="{INK}"/><circle cx="125" cy="-167" r="3.5" fill="#fff"/>'
    if mood == "open":
        g += '<path d="M138 -118 Q184 -112 176 -92 Q150 -74 136 -100 Z" fill="#8a2a2a"/><path d="M148 -96 Q160 -78 170 -92 Z" fill="#ff8f8f"/><path d="M146 -116 l7 12 l8 -11 Z M164 -116 l5 10 l7 -11 Z" fill="#fff"/>'
    elif mood == "shy":
        g += f'<path d="M142 -110 Q154 -118 166 -110" stroke="{INK}" stroke-width="5" fill="none" stroke-linecap="round"/><path d="M108 -186 Q122 -190 136 -176" stroke="{INK}" stroke-width="5" fill="none" stroke-linecap="round"/>'
    else:
        g += f'<path d="M140 -112 Q156 -100 170 -112" stroke="{INK}" stroke-width="5" fill="none" stroke-linecap="round"/>'
    g += f'<path d="M66 -112 Q90 -94 122 -102" stroke="{RED}" stroke-width="13" fill="none" stroke-linecap="round"/></g>'
    return g + '</g>'


def hunter(x, y, s=1.0, mood="smile", lh=(-70, -70), rh=(70, -70), flip=1):
    body = man(0, 0, 1.0, "#5a8a5a", "none", "#9a7a5a", mood, lh, rh, pants="#6a5040")
    hat = '<ellipse cx="0" cy="-258" rx="68" ry="14" fill="#6a4a30"/><path d="M-42 -258 Q-38 -304 0 -302 Q38 -304 42 -258 Z" fill="#8a6440"/><path d="M26 -286 Q70 -326 58 -272" stroke="#e0564a" stroke-width="9" fill="none" stroke-linecap="round"/>'
    bag = '<path d="M-44 -166 L46 -80" stroke="#8a5a30" stroke-width="11"/><rect x="30" y="-100" width="52" height="48" rx="14" fill="#a8703a"/>'
    return f'<g transform="translate({x} {y}) scale({s*flip} {s})">{body}{bag}{hat}</g>'


def birch(x, y, h, lean=0, w=46, crown_=True):
    g = f'<path d="M{x-w/2} {y} L{x-w*.34+lean} {y-h} H{x+w*.34+lean} L{x+w/2} {y} Z" fill="#f8f8f2"/>'
    r = R(int(x + h))
    for i in range(int(h // 70)):
        yy = y - 40 - i * 70
        k = (y - yy) / h
        xx = x + lean * k
        side = r.choice((-1, 1))
        g += f'<path d="M{xx+side*w*.36:.0f} {yy:.0f} l{-side*r.randint(14,28)} 6" stroke="#4a4a48" stroke-width="9" stroke-linecap="round"/>'
    if crown_:
        for dx, dy, rr, c in ((-80, 20, 86, "#8cd070"), (70, 10, 92, "#a4dc7c"), (0, -60, 104, "#8cd070"), (-20, 60, 62, "#a4dc7c")):
            g += f'<circle cx="{x+lean+dx}" cy="{y-h+dy}" r="{rr}" fill="{c}"/>'
    return g


def avenue(path=True):
    b = cloud(420, 110, .7) + cloud(1120, 90, .55) + hills("#c4ecac", "#aede98")
    if path:
        b += '<path d="M200 900 L760 560 H840 L1400 900 Z" fill="#efd8a4"/>'
    for x, y, h, w in ((690, 590, 170, 16), (910, 590, 170, 16), (560, 650, 290, 26), (1040, 650, 290, 26), (330, 750, 480, 40), (1270, 750, 480, 40), (70, 890, 700, 62), (1530, 890, 700, 62)):
        b += birch(x, y, h, 14, w)
    return b


def leaves(seed, n=22, x0=100, x1=1500, y0=60, y1=500):
    r = R(seed)
    out = ""
    for _ in range(n):
        x, y, a = r.randint(x0, x1), r.randint(y0, y1), r.randint(-70, 70)
        out += f'<ellipse cx="{x}" cy="{y}" rx="17" ry="9" fill="{r.choice(("#8cd070", "#c8e070", "#f0d060"))}" transform="rotate({a} {x} {y})"/>'
    return out


def wind(y0=120):
    return "".join(f'<path d="M{x} {y} q120 -30 240 0 q60 14 40 -26" stroke="#fff" stroke-width="9" fill="none" opacity=".85" stroke-linecap="round"/>' for x, y in ((320, y0), (900, y0 + 70), (560, y0 + 170)))


def sky(body):
    return svg(body, "#bfe3ff", "#fff8e0")


def ground(c="#aede98"):
    """A closer view: a few big birches and the sandy path across the front."""
    b = cloud(500, 120, .8) + cloud(1150, 90, .6) + hills("#c4ecac", c)
    b += birch(90, 780, 640, 20, 70) + birch(1520, 780, 600, -20, 66) + birch(420, 640, 330, 8, 30) + birch(1180, 630, 320, 8, 30)
    return b + f'<path d="M-20 760 Q800 700 1620 770 V900 H-20 Z" fill="#efd8a4"/>'


@art("1_alley", "A man in a hunting hat walks home along an avenue of birches while his dog runs ahead", [[0.62, 0.75], [0.32, 0.68], [0.5, 0.3]], "leaves")
def a1():
    b = sun_face(800, 190, 62) + avenue()
    return sky(b + hunter(600, 860, 1.15, rh=(80, -90)) + dog_(1000, 830, 1.05))


@art("2_creeping", "The dog slows down and creeps forward low to the ground, as if he has scented something", [[0.4, 0.75], [0.75, 0.6], [0.17, 0.55]])
def a2():
    b = ground() + hunter(300, 840, 1.0, "open") + dog_(780, 860, 1.5, mood="creep")
    return sky(b + flowers(R(2), 24, 800, 890))


@art("3_chick", "A young sparrow with a yellow beak sits on the path, spreading his tiny wings, while the wind shakes the birches", [[0.5, 0.62], [0.35, 0.22], [0.75, 0.4]], "leaves")
def a3():
    b = ground() + wind() + leaves(3) + sparrow(800, 830, 1.9, chick=True, wings="spread")
    return sky(b + flowers(R(3), 36, 780, 890))


@art("4_swoop", "The old black-breasted sparrow drops from the tree between his chick and the surprised dog", [[0.5, 0.52], [0.78, 0.72], [0.2, 0.65]], "leaves")
def a4():
    b = ground() + leaves(4, 14) + dog_(330, 850, 1.55)
    b += "".join(f'<path d="M{x} {y} v{h}" stroke="#fff" stroke-width="14" stroke-linecap="round" opacity=".9"/>' for x, y, h in ((860, 90, 150), (950, 60, 190), (1040, 130, 130)))
    b += sparrow(950, 540, 1.7, -1, mood="cheep", wings="spread") + sparrow(1260, 860, 1.05, -1, chick=True)
    return sky(b)


@art("5_shield", "The little father sparrow stands with ruffled feathers and spread wings in front of his chick, facing the big open-mouthed dog", [[0.62, 0.65], [0.28, 0.5], [0.82, 0.75]])
def a5():
    ruff = "".join(f'<path d="M{1000+108*math.cos(a):.0f} {700+100*math.sin(a):.0f} L{1000+150*math.cos(a):.0f} {700+140*math.sin(a):.0f}" stroke="#9a6a42" stroke-width="14" stroke-linecap="round"/>' for a in (-2.6, -2.1, -1.6, -1.1, -.6, -.1, .4))
    b = ground() + dog_(330, 860, 1.9, mood="open") + ruff + sparrow(1000, 830, 1.75, -1, mood="cheep", wings="spread")
    return sky(b + sparrow(1320, 850, 1.05, -1, chick=True))


@art("6_branch", "High on a safe birch branch, the sparrow looks down at the dog, who seems enormous from there", [[0.32, 0.3], [0.7, 0.75], [0.55, 0.5]], "leaves")
def a6():
    b = cloud(900, 110, .8) + hills("#c4ecac", "#aede98") + birch(110, 900, 760, 20, 90)
    b += '<path d="M140 400 Q400 380 620 340" stroke="#f8f8f2" stroke-width="34" fill="none" stroke-linecap="round"/><path d="M300 392 l60 -60" stroke="#f8f8f2" stroke-width="18" stroke-linecap="round"/>'
    b += "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#8cd070"/>' for x, y, r in ((640, 300, 46), (690, 350, 36), (370, 320, 40)))
    b += sparrow(500, 344, 1.0, mood="brave")
    return sky(b + dog_(1180, 880, 2.0, -1))


@art("7_back", "The dog stops and backs shyly away, and the two sparrows stand close together", [[0.3, 0.65], [0.72, 0.75], [0.5, 0.3]], "leaves")
def a7():
    b = ground() + dog_(420, 860, 1.5, mood="shy") + sparrow(1090, 840, 1.45, -1, mood="brave") + sparrow(1290, 850, 1.0, -1, chick=True)
    b += "".join(f'<path d="M{x} {y} h-70" stroke="#fff" stroke-width="11" stroke-linecap="round"/>' for x, y in ((230, 650), (190, 720), (240, 790)))
    return sky(b)


@art("8_away", "The man calls his dog and they walk quietly away down the avenue, leaving the sparrows in peace", [[0.45, 0.65], [0.8, 0.82], [0.5, 0.3]], "leaves")
def a8():
    b = avenue() + hunter(730, 800, .85, lh=(-90, -90), flip=1) + dog_(560, 820, .75, -1, "shy")
    return sky(b + sparrow(1240, 860, .8, -1) + sparrow(1370, 868, .55, -1, chick=True) + flowers(R(8), 24, 800, 890))


@art("9_reverence", "The man takes off his hat to the small brave bird", [[0.35, 0.55], [0.72, 0.62], [0.5, 0.3]])
def a9():
    b = ground() + sun_face(800, 160, 64)
    hatless = man(0, 0, 1.0, "#5a8a5a", "none", "#9a7a5a", "smile", (-60, -60), (60, -130), pants="#6a5040")
    held = '<g transform="translate(60 -118)"><ellipse cx="0" cy="0" rx="58" ry="13" fill="#6a4a30"/><path d="M-34 0 Q-30 40 0 40 Q30 40 34 0 Z" fill="#8a6440"/></g>'
    b += at(520, 870, 1.55, hatless + held)
    b += '<path d="M1060 850 L1076 660 H1270 L1288 850 Z" fill="#b07a42"/><ellipse cx="1173" cy="660" rx="98" ry="30" fill="#e8c088"/><ellipse cx="1173" cy="660" rx="56" ry="16" fill="none" stroke="#b07a42" stroke-width="6"/>'
    return sky(b + sparrow(1170, 660, 1.15, -1) + dog_(260, 880, .8, 1, "shy") + sparkles(R(9), 12, 960, 1360, 360, 600, "#ffe070"))


def heart(x, y, s, col="#ff8f9c"):
    return at(x, y, s, f'<path d="M0 30 C-60 -10 -50 -60 -22 -56 C-8 -55 0 -42 0 -34 C0 -42 8 -55 22 -56 C50 -60 60 -10 0 30 Z" fill="{col}"/>')


@art("10_love", "At sunset the father sparrow and his chick sit side by side on a birch branch under a little heart", [[0.5, 0.6], [0.5, 0.25], [0.8, 0.45]])
def a10():
    b = sun_face(1300, 230, 90) + hills("#b8d898", "#9cc884") + birch(120, 900, 760, 20, 90)
    b += '<path d="M150 650 Q600 700 1300 620" stroke="#f8f8f2" stroke-width="42" fill="none" stroke-linecap="round"/>'
    b += "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#8cd070"/>' for x, y, r in ((1300, 590, 56), (1360, 640, 44), (1240, 570, 36), (330, 620, 40)))
    b += sparrow(640, 660, 1.5) + sparrow(940, 652, 1.05, -1, chick=True) + heart(800, 370, 1.4) + heart(900, 290, .8) + heart(710, 280, .6)
    return svg(b, "#ffc8b0", "#fff0c8")


def cover(ru=False):
    b = at(-100, 1180, 1.0, "") + '<path d="M-20 2500 Q800 2360 1500 2520 T3020 2440 V3000 H-20 Z" fill="#9ad088"/>'
    b += birch(170, 2700, 1500, 40, 150) + birch(2830, 2700, 1400, -40, 140)
    b += dog_(760, 2860, 3.1, mood="smile") + sparrow(2020, 2760, 3.9, -1, mood="brave", wings="spread") + sparrow(2520, 2830, 2.1, -1, chick=True)
    if ru:
        return cover_svg(b, "ИВАН ТУРГЕНЕВ", ["Воробей"], "#2f5a8a", "#e4f4d8", size=330)
    return cover_svg(b, "IVAN TURGENEV", ["The Sparrow"], "#2f5a8a", "#e4f4d8", size=310)


if __name__ == "__main__":
    write()
    for n, fn in (("cover", cover), ("cover_ru", lambda: cover(True))):
        open(f"art/{n}.svg", "w", encoding="utf-8").write(fn())
    render()
