#!/usr/bin/env python3
"""Drawing kit for "The Stories of Ushinsky": round, friendly farm and forest animals in the soft picture-book style of the other children's books
(helpers reused from the Scarlet Flower, Filipok and The Frog Traveller). Every creature faces right with its feet at (x, y); flip=-1 turns it."""
import sys, os, random, math, re
HERE = os.path.dirname(os.path.abspath(__file__))
for d in ("the-scarlet-flower", "filipok", "the-frog-traveller"):
    sys.path.insert(0, os.path.join(HERE, "..", d))
os.chdir(HERE)
import make_art_the_scarlet_flower as A
from make_art_the_scarlet_flower import svg, hills, tree, flowers, bush, face, sun, cloud, glow, sparkles, bubble, forest, SKIN, ROSE, INK, GOLD, RED, GREEN, BROWN
from make_art_filipok import person, dog, izba, church, fence, road, SKY, LEAF
import make_art_frog as F
from make_art_frog import water, lily, reeds, duck, frog, haystacks, autumn_trees
os.chdir(HERE); sys.path.insert(0, HERE)
OUT = os.path.join(HERE, "art"); os.makedirs(OUT, exist_ok=True)
def R(s): return random.Random(s)


def G(x, y, s, flip, shadow=80):
    return f'<g transform="translate({x} {y}) scale({s*flip} {s})"><ellipse cx="0" cy="4" rx="{shadow}" ry="11" fill="#000" opacity=".08"/>'


def eye(x, y, r=9, look=1):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff"/><circle cx="{x+look*r*.25:.1f}" cy="{y}" r="{r*.58:.1f}" fill="{INK}"/><circle cx="{x+look*r*.42:.1f}" cy="{y-r*.28:.1f}" r="{r*.2:.1f}" fill="#fff"/>'


def smile(x, y, w=20, sw=4):
    return f'<path d="M{x-w} {y} Q{x} {y+w*.75} {x+w} {y}" stroke="{INK}" stroke-width="{sw}" fill="none" stroke-linecap="round"/>'


def cheek(x, y, r=8): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{ROSE}" opacity=".55"/>'


def legs(xs, col, top=-44, w=22, h=46, dark=None):
    return "".join(f'<rect x="{x-w/2}" y="{top}" width="{w}" height="{h}" rx="{w/2}" fill="{col}"/>' + (f'<ellipse cx="{x}" cy="{top+h-4}" rx="{w*.6}" ry="7" fill="{dark}"/>' if dark else "") for x in xs)


# ---------------------------------------------------------------------------------------------------------------- animals
def cat(x, y, s=1.0, flip=1, col="#a9b0bc", mood="smile"):
    g = G(x, y, s, flip, 84)
    g += f'<path d="M-62 -52 Q-124 -62 -112 -132 Q-106 -160 -86 -150" stroke="{col}" stroke-width="22" fill="none" stroke-linecap="round"/>'
    g += legs((-46, -16, 22, 52), col) + f'<ellipse cx="0" cy="-68" rx="72" ry="44" fill="{col}"/><ellipse cx="10" cy="-52" rx="46" ry="24" fill="#f6eee2" opacity=".85"/>'
    g += "".join(f'<path d="M{a} -100 q-4 22 6 36" stroke="#000" stroke-width="7" fill="none" opacity=".16" stroke-linecap="round"/>' for a in (-40, -14, 12))
    g += f'<circle cx="68" cy="-114" r="40" fill="{col}"/><path d="M38 -138 L42 -186 L74 -148 Z" fill="{col}"/><path d="M72 -148 L100 -184 L104 -128 Z" fill="{col}"/>'
    g += f'<path d="M46 -150 L48 -172 L62 -154 Z" fill="{ROSE}"/><path d="M82 -152 L96 -170 L96 -140 Z" fill="{ROSE}"/><ellipse cx="86" cy="-100" rx="22" ry="15" fill="#fff"/>'
    g += f'<path d="M84 -108 l9 0 l-4.5 7 Z" fill="#e8788c"/>' + eye(60, -120, 8.5) + eye(88, -120, 8.5) + cheek(48, -100) + cheek(100, -100, 7)
    g += "".join(f'<path d="M{a} -98 L{a+b} {-98+c}" stroke="{INK}" stroke-width="2.5" opacity=".6"/>' for a, b, c in ((100, 30, -8), (100, 32, 2), (74, -30, -8), (74, -32, 2)))
    g += smile(86, -94, 8, 3) if mood == "smile" else f'<ellipse cx="86" cy="-90" rx="6" ry="8" fill="#b04a3a"/>'
    return g + '</g>'


def cow(x, y, s=1.0, flip=1, col="#fffaf0", patch="#8a5a3a", mood="smile"):
    g = G(x, y, s, flip, 130)
    g += f'<path d="M-100 -118 Q-136 -90 -128 -40" stroke="{patch}" stroke-width="12" fill="none" stroke-linecap="round"/><ellipse cx="-128" cy="-34" rx="12" ry="22" fill="{patch}"/>'
    g += legs((-72, -36, 46, 80), col, -66, 28, 68, "#5a4a3a") + f'<ellipse cx="0" cy="-112" rx="112" ry="58" fill="{col}"/><ellipse cx="22" cy="-60" rx="26" ry="18" fill="#ffb8b0"/>'
    g += f'<ellipse cx="-50" cy="-130" rx="36" ry="26" fill="{patch}"/><ellipse cx="34" cy="-96" rx="26" ry="20" fill="{patch}"/><ellipse cx="-86" cy="-96" rx="18" ry="14" fill="{patch}"/>'
    g += f'<ellipse cx="108" cy="-148" rx="48" ry="42" fill="{col}"/><path d="M84 -178 Q76 -214 92 -216" stroke="#f2e4c0" stroke-width="12" fill="none" stroke-linecap="round"/><path d="M126 -178 Q130 -214 114 -218" stroke="#f2e4c0" stroke-width="12" fill="none" stroke-linecap="round"/>'
    g += f'<ellipse cx="66" cy="-158" rx="24" ry="12" fill="{patch}" transform="rotate(20 66 -158)"/><ellipse cx="150" cy="-130" rx="32" ry="26" fill="#ffc8c0"/>'
    g += f'<ellipse cx="142" cy="-134" rx="5" ry="7" fill="#c06a6a"/><ellipse cx="162" cy="-134" rx="5" ry="7" fill="#c06a6a"/>' + eye(112, -166, 8) + cheek(104, -140) + smile(150, -112, 14, 3)
    g += f'<path d="M70 -108 Q90 -96 110 -108" stroke="#e0a020" stroke-width="9" fill="none"/><circle cx="90" cy="-96" r="9" fill="#ffd36b"/>'
    return g + '</g>'


def goat(x, y, s=1.0, flip=1, col="#fffaf0", mood="smile", kid=False):
    k = .6 if kid else 1.0
    g = G(x, y, s * k, flip, 74)
    g += f'<path d="M-66 -86 Q-84 -108 -74 -116" stroke="{col}" stroke-width="14" fill="none" stroke-linecap="round"/>' + legs((-40, -12, 24, 50), col, -56, 16, 58, "#6a5a4a")
    g += f'<ellipse cx="0" cy="-88" rx="70" ry="38" fill="{col}"/><path d="M-30 -110 Q0 -128 30 -110" stroke="#d8c8a8" stroke-width="5" fill="none"/>'
    g += f'<path d="M56 -100 Q76 -110 84 -140" stroke="{col}" stroke-width="28" fill="none" stroke-linecap="round"/><ellipse cx="94" cy="-142" rx="34" ry="28" fill="{col}"/><ellipse cx="116" cy="-132" rx="20" ry="17" fill="#f2e4d0"/>'
    g += f'<path d="M80 -164 Q66 -204 90 -210" stroke="#d8b878" stroke-width="10" fill="none" stroke-linecap="round"/><path d="M100 -166 Q104 -204 126 -204" stroke="#d8b878" stroke-width="10" fill="none" stroke-linecap="round"/>'
    g += f'<ellipse cx="68" cy="-148" rx="22" ry="9" fill="{col}" transform="rotate(26 68 -148)"/><path d="M104 -118 L112 -84 L124 -118 Z" fill="#fff"/>'
    g += eye(100, -150, 7.5) + cheek(92, -130, 7) + f'<circle cx="126" cy="-138" r="4" fill="{INK}"/>' + smile(112, -126, 9, 3)
    return g + '</g>'


def horse(x, y, s=1.0, flip=1, col="#a86a3a", mane="#3a2a22", saddle=False, mood="smile", closed=False):
    g = G(x, y, s, flip, 130)
    g += f'<path d="M-100 -150 Q-170 -140 -160 -60 Q-140 -100 -104 -110 Z" fill="{mane}"/>'
    g += legs((-72, -38, 46, 82), col, -80, 26, 80, mane) + f'<ellipse cx="0" cy="-132" rx="112" ry="56" fill="{col}"/>'
    g += f'<path d="M64 -150 Q88 -200 110 -236 L170 -216 Q150 -190 128 -150 Q100 -112 64 -118 Z" fill="{col}"/><ellipse cx="148" cy="-226" rx="42" ry="30" fill="{col}" transform="rotate(24 148 -226)"/>'
    g += f'<ellipse cx="176" cy="-212" rx="24" ry="18" fill="#e8c8a0" transform="rotate(24 176 -212)"/><path d="M104 -250 L98 -282 L126 -256 Z" fill="{col}"/><path d="M64 -150 Q70 -220 112 -250 Q86 -206 84 -150 Z" fill="{mane}"/>'
    g += (f'<path d="M134 -236 Q144 -228 154 -236" stroke="{INK}" stroke-width="4" fill="none" stroke-linecap="round"/>' if closed else eye(144, -236, 8)) + f'<ellipse cx="190" cy="-208" rx="4" ry="6" fill="{INK}"/>' + (smile(178, -196, 9, 3) if not closed else f'<path d="M170 -192 Q178 -196 186 -192" stroke="{INK}" stroke-width="3" fill="none"/>') + cheek(160, -216, 7)
    if saddle: g += f'<path d="M-40 -178 Q0 -196 40 -178 L36 -122 Q0 -108 -36 -122 Z" fill="#c8383a"/><path d="M-36 -168 Q0 -184 36 -168" stroke="#ffd36b" stroke-width="6" fill="none"/><path d="M0 -122 V-70" stroke="#a02a2a" stroke-width="8"/><circle cx="0" cy="-68" r="10" fill="#ffd36b"/>'
    return g + '</g>'


def hen(x, y, s=1.0, flip=1, col="#d89a58", rooster=False, mood="smile"):
    g = G(x, y, s * (1.25 if rooster else 1.0), flip, 56)
    tail = ("#2f8a8a", "#e0a020", "#c8383a") if rooster else (col, "#b87a3a", col)
    g += "".join(f'<ellipse cx="-52" cy="-82" rx="14" ry="46" fill="{c}" transform="rotate({a} -52 -60)"/>' for a, c in zip((-50, -20, 10), tail))
    g += f'<path d="M-12 -20 L-12 4 M12 -20 L12 4" stroke="#e0a020" stroke-width="6"/><path d="M-26 6 L-12 4 L-2 6 M-2 6 L12 4 L24 6" stroke="#e0a020" stroke-width="5" fill="none" stroke-linecap="round"/>'
    g += f'<ellipse cx="0" cy="-54" rx="50" ry="40" fill="{col}"/><ellipse cx="-6" cy="-48" rx="30" ry="22" fill="#00000018"/><path d="M-20 -62 Q4 -80 26 -60 Q6 -34 -20 -62" fill="#fff" opacity=".35"/>'
    g += f'<circle cx="38" cy="-108" r="24" fill="{col}"/><path d="M26 -128 q4 -22 12 -4 q6 -20 12 -2 q8 -18 6 6 Z" fill="#e0364a"/><path d="M58 -112 L82 -104 L58 -98 Z" fill="#f2a626"/><ellipse cx="54" cy="-90" rx="6" ry="9" fill="#e0364a"/>'
    g += eye(40, -112, 6.5) + cheek(34, -98, 5.5)
    return g + '</g>'


def chick(x, y, s=1.0, flip=1, col="#ffe27a", duck_=False):
    g = G(x, y, s, flip, 26)
    g += f'<path d="M-6 -4 v6 M8 -4 v6" stroke="#f2a626" stroke-width="3"/><ellipse cx="0" cy="-20" rx="22" ry="19" fill="{col}"/><circle cx="14" cy="-42" r="14" fill="{col}"/>'
    g += (f'<ellipse cx="30" cy="-38" rx="12" ry="6" fill="#f2a626"/>' if duck_ else f'<path d="M25 -43 L38 -38 L25 -34 Z" fill="#f2a626"/>') + eye(17, -45, 4) + f'<ellipse cx="-4" cy="-20" rx="9" ry="7" fill="#00000012"/>'
    return g + '</g>'


def fox(x, y, s=1.0, flip=1, mood="smile", dressed=False):
    C, W = "#f08a34", "#fff6e6"
    g = G(x, y, s, flip, 90)
    g += f'<path d="M-62 -64 Q-150 -40 -130 -120 Q-100 -130 -70 -90 Z" fill="{C}"/><path d="M-130 -120 Q-112 -130 -100 -112 Q-106 -96 -124 -100 Z" fill="{W}"/>'
    g += legs((-40, -12, 24, 52), C, -50, 20, 52, "#5a3a2a") + f'<ellipse cx="0" cy="-70" rx="68" ry="38" fill="{C}"/><ellipse cx="14" cy="-58" rx="44" ry="22" fill="{W}"/>'
    g += f'<path d="M36 -146 L44 -190 L72 -150 Z" fill="{C}"/><path d="M64 -150 L96 -186 L98 -134 Z" fill="{C}"/><path d="M48 -158 L50 -176 L62 -160 Z" fill="#5a3a2a"/><path d="M82 -158 L92 -174 L92 -148 Z" fill="#5a3a2a"/>'
    g += f'<circle cx="70" cy="-112" r="38" fill="{C}"/><path d="M50 -96 Q84 -66 124 -92 Q112 -118 74 -118 Z" fill="{W}"/><ellipse cx="124" cy="-96" rx="22" ry="15" fill="{C}"/><circle cx="140" cy="-98" r="7" fill="{INK}"/>'
    g += eye(66, -122, 8) + cheek(54, -100) + (smile(112, -88, 11, 3) if mood == "smile" else f'<path d="M96 -80 Q112 -92 128 -82" stroke="{INK}" stroke-width="3.5" fill="none" stroke-linecap="round"/>')
    if dressed: g += f'<path d="M-36 -100 Q0 -112 34 -100 L30 -46 Q0 -34 -30 -46 Z" fill="#6a9ad8"/><path d="M0 -100 V-44" stroke="#fff" stroke-width="3"/><path d="M44 -84 L60 -62 L76 -84 L60 -76 Z" fill="#fff"/>'
    return g + '</g>'


def crane(x, y, s=1.0, flip=1, col="#d8dce4", mood="smile"):
    g = G(x, y, s, flip, 70)
    g += f'<path d="M-14 -4 L-14 -150 M16 -4 L16 -150" stroke="#e0a020" stroke-width="9" stroke-linecap="round"/><path d="M-34 -2 L-14 -4 L4 -2 M-4 -2 L16 -4 L34 -2" stroke="#e0a020" stroke-width="8" fill="none" stroke-linecap="round"/>'
    g += f'<path d="M-56 -170 Q-110 -150 -96 -128 Q-60 -140 -40 -150 Z" fill="#3a3a48"/><ellipse cx="0" cy="-176" rx="62" ry="42" fill="{col}"/><path d="M-30 -170 Q0 -214 40 -170 Q10 -140 -30 -170" fill="#b8bcc8"/>'
    g += f'<path d="M30 -190 Q70 -236 60 -290" stroke="{col}" stroke-width="22" fill="none" stroke-linecap="round"/><circle cx="62" cy="-304" r="22" fill="{col}"/><path d="M50 -318 Q62 -330 76 -318 Q64 -312 50 -318 Z" fill="#e0364a"/>'
    g += f'<path d="M80 -306 L160 -290 L80 -290 Z" fill="#e0a020"/>' + eye(64, -308, 6.5) + cheek(56, -294, 5)
    return g + '</g>'


def goose(x, y, s=1.0, flip=1, col="#fffdf6", mood="smile", proud=False):
    g = G(x, y, s, flip, 80)
    g += f'<path d="M-14 -22 v22 M14 -22 v22" stroke="#f2a626" stroke-width="8"/><path d="M-32 4 H-6 M-4 4 H24" stroke="#f2a626" stroke-width="8" stroke-linecap="round"/>'
    g += f'<path d="M-66 -66 Q-114 -78 -100 -108 Q-70 -92 -50 -86 Z" fill="{col}"/><ellipse cx="0" cy="-68" rx="70" ry="44" fill="{col}"/><ellipse cx="-4" cy="-72" rx="44" ry="26" fill="#e4dcc8" opacity=".6"/>'
    top = -176 if proud else -150
    g += f'<path d="M42 -86 Q84 -96 66 {top+30} Q60 {top+10} 74 {top}" stroke="{col}" stroke-width="22" fill="none" stroke-linecap="round"/><circle cx="82" cy="{top-6}" r="20" fill="{col}"/>'
    g += f'<path d="M96 {top-12} L134 {top-2} L96 {top+6} Z" fill="#f2a626"/>' + eye(84, top - 10, 5.5) + cheek(78, top + 2, 4.5)
    return g + '</g>'


def crow(x, y, s=1.0, flip=1, beak_shut=True):
    C = "#4a4a58"
    g = G(x, y, s, flip, 50)
    g += f'<path d="M-10 -10 v16 M12 -10 v16" stroke="#2a2a32" stroke-width="6"/><path d="M-40 -60 L-86 -34 L-52 -36 Z" fill="#2a2a32"/><ellipse cx="0" cy="-54" rx="44" ry="38" fill="{C}"/><path d="M-22 -56 Q10 -86 32 -48 Q6 -30 -22 -56" fill="#2a2a38"/>'
    g += f'<circle cx="30" cy="-100" r="24" fill="{C}"/>' + (f'<path d="M48 -108 L84 -96 L48 -88 Z" fill="#2a2a32"/>' if beak_shut else f'<path d="M48 -110 L86 -112 L50 -100 Z" fill="#2a2a32"/><path d="M48 -98 L82 -88 L48 -92 Z" fill="#2a2a32"/>') + eye(34, -106, 6.5) + cheek(28, -90, 5)
    return g + '</g>'


def crab(x, y, s=1.0, flip=1, mood="smile"):
    C = "#f0644a"
    g = G(x, y, s, flip, 70)
    g += "".join(f'<path d="M{a*38} -26 L{a*70} {b} M{a*34} -18 L{a*66} {b+14}" stroke="{C}" stroke-width="7" stroke-linecap="round"/>' for a in (-1, 1) for b in (-4,))
    g += f'<path d="M-52 -50 Q-90 -86 -66 -106" stroke="{C}" stroke-width="10" fill="none" stroke-linecap="round"/><circle cx="-62" cy="-112" r="20" fill="{C}"/><path d="M-62 -112 L-48 -126 L-42 -104 Z" fill="#fff6e6"/>'
    g += f'<path d="M52 -50 Q90 -86 66 -106" stroke="{C}" stroke-width="10" fill="none" stroke-linecap="round"/><circle cx="62" cy="-112" r="20" fill="{C}"/><path d="M62 -112 L48 -126 L42 -104 Z" fill="#fff6e6"/>'
    g += f'<ellipse cx="0" cy="-44" rx="54" ry="34" fill="{C}"/><ellipse cx="0" cy="-36" rx="36" ry="18" fill="#ff9a7a" opacity=".6"/><path d="M-18 -70 v-22 M18 -70 v-22" stroke="{C}" stroke-width="6"/>'
    g += eye(-18, -96, 8) + eye(18, -96, 8) + smile(0, -50, 14, 3.5)
    return g + '</g>'


def hedgehog(x, y, s=1.0, flip=1, mood="smile"):
    B = "#8a6a4a"
    g = G(x, y, s, flip, 70)
    g += f'<path d="M-66 -8 Q-76 -100 -4 -102 Q64 -100 60 -8 Z" fill="{B}"/>'
    for i in range(13):
        a = math.pi * (0.96 + 1.08 * i / 12)
        px, py = -4 + 68 * math.cos(a), -10 + 92 * math.sin(a)
        g += f'<path d="M{px*.8-0.8:.0f} {-10+(py+10)*.8:.0f} L{px*1.12:.0f} {-10+(py+10)*1.12:.0f}" stroke="#5a4028" stroke-width="9" stroke-linecap="round"/>'
    g += f'<path d="M-30 -80 q10 -14 22 -4 M10 -90 q12 -10 22 0 M-50 -50 q8 -12 20 -4" stroke="#a88a68" stroke-width="5" fill="none" stroke-linecap="round"/>'
    g += f'<path d="M24 -10 Q40 -74 100 -50 Q108 -24 92 -10 Z" fill="#f2d6b0"/><circle cx="104" cy="-34" r="7" fill="{INK}"/>' + eye(64, -50, 7) + cheek(56, -30, 5) + smile(82, -24, 8, 3)
    g += f'<ellipse cx="-22" cy="-6" rx="16" ry="8" fill="#f2d6b0"/><ellipse cx="22" cy="-6" rx="16" ry="8" fill="#f2d6b0"/>'
    return g + '</g>'


def hare(x, y, s=1.0, flip=1, col="#f4f0e8", mood="smile"):
    g = G(x, y, s, flip, 64)
    g += f'<circle cx="-60" cy="-52" r="18" fill="#fff"/><ellipse cx="-30" cy="-32" rx="34" ry="24" fill="{col}"/><ellipse cx="0" cy="-60" rx="48" ry="40" fill="{col}"/><ellipse cx="14" cy="-46" rx="30" ry="22" fill="#fff" opacity=".7"/>'
    g += f'<ellipse cx="34" cy="-8" rx="26" ry="10" fill="{col}"/><circle cx="36" cy="-100" r="28" fill="{col}"/><ellipse cx="24" cy="-152" rx="12" ry="40" fill="{col}" transform="rotate(-8 24 -152)"/><ellipse cx="24" cy="-150" rx="6" ry="30" fill="{ROSE}" transform="rotate(-8 24 -150)"/>'
    g += f'<ellipse cx="50" cy="-148" rx="12" ry="38" fill="{col}" transform="rotate(14 50 -148)"/><ellipse cx="50" cy="-146" rx="6" ry="28" fill="{ROSE}" transform="rotate(14 50 -146)"/>'
    g += f'<circle cx="58" cy="-96" r="5" fill="#e8788c"/>' + eye(42, -108, 6.5) + cheek(36, -92, 5.5) + smile(54, -86, 7, 3)
    return g + '</g>'


def mouse(x, y, s=1.0, flip=1):
    g = G(x, y, s, flip, 30)
    g += f'<path d="M-26 -12 Q-60 -4 -50 -30" stroke="#e8a8a8" stroke-width="4" fill="none" stroke-linecap="round"/><ellipse cx="0" cy="-18" rx="26" ry="18" fill="#b8b4bc"/><circle cx="22" cy="-30" r="14" fill="#b8b4bc"/><circle cx="14" cy="-44" r="9" fill="#e8a8a8"/><circle cx="14" cy="-44" r="6" fill="#d8d4dc"/>'
    return g + eye(26, -33, 4) + f'<circle cx="36" cy="-28" r="3" fill="#e8788c"/></g>'


def squirrel(x, y, s=1.0, flip=1):
    C = "#d8742a"
    g = G(x, y, s, flip, 50)
    g += f'<path d="M-22 -30 Q-86 -40 -60 -112 Q-30 -150 -4 -118 Q-30 -90 -8 -62 Z" fill="{C}"/><ellipse cx="0" cy="-36" rx="30" ry="34" fill="{C}"/><ellipse cx="8" cy="-30" rx="18" ry="22" fill="#f6dcb4"/>'
    g += f'<circle cx="18" cy="-82" r="22" fill="{C}"/><path d="M6 -98 L4 -122 L22 -102 Z" fill="{C}"/><path d="M26 -102 L40 -120 L38 -92 Z" fill="{C}"/>' + eye(22, -86, 5.5) + f'<circle cx="38" cy="-78" r="3.5" fill="{INK}"/>' + cheek(14, -72, 4.5)
    return g + '</g>'


def bird(x, y, s=1.0, flip=1, body="#c8a070", breast="#fff0d0", beak="#f2a626", mood="smile", song=False):
    g = G(x, y, s, flip, 34)
    g += f'<path d="M-8 -8 v12 M8 -8 v12" stroke="#a87a4a" stroke-width="3.5"/><path d="M-26 -34 L-60 -18 L-60 -40 Z" fill="{body}"/><ellipse cx="0" cy="-34" rx="30" ry="26" fill="{body}"/><ellipse cx="10" cy="-28" rx="20" ry="17" fill="{breast}"/>'
    g += f'<ellipse cx="-8" cy="-38" rx="16" ry="11" fill="#00000018"/><circle cx="18" cy="-60" r="16" fill="{body}"/>' + (f'<path d="M30 -64 L48 -68 L32 -58 Z M30 -56 L46 -52 L31 -56 Z" fill="{beak}"/>' if song else f'<path d="M30 -62 L46 -58 L30 -53 Z" fill="{beak}"/>') + eye(21, -63, 4.4)
    return g + '</g>'


def bee(x, y, s=1.0, flip=1):
    g = f'<g transform="translate({x} {y}) scale({s*flip} {s})"><ellipse cx="-6" cy="-22" rx="14" ry="22" fill="#e8f4ff" opacity=".85" transform="rotate(-30 -6 -22)"/><ellipse cx="10" cy="-24" rx="14" ry="22" fill="#e8f4ff" opacity=".85" transform="rotate(10 10 -24)"/>'
    g += f'<ellipse cx="0" cy="0" rx="28" ry="20" fill="#ffd23a"/><path d="M-10 -18 q-4 18 0 36 M8 -19 q-4 19 0 38" stroke="#4a3326" stroke-width="7" fill="none"/><circle cx="26" cy="-2" r="14" fill="#ffd23a"/><circle cx="31" cy="-5" r="3.5" fill="{INK}"/><path d="M22 -14 q-4 -12 -10 -14 M28 -14 q2 -12 8 -14" stroke="{INK}" stroke-width="2.5" fill="none"/></g>'
    return g


def butterfly(x, y, s=1.0, col="#ff8fa8", col2="#ffd36b"):
    return (f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="-20" cy="-8" rx="22" ry="16" fill="{col}" transform="rotate(-20 -20 -8)"/><ellipse cx="20" cy="-8" rx="22" ry="16" fill="{col}" transform="rotate(20 20 -8)"/>'
            f'<ellipse cx="-14" cy="12" rx="14" ry="11" fill="{col2}"/><ellipse cx="14" cy="12" rx="14" ry="11" fill="{col2}"/><rect x="-3" y="-14" width="6" height="34" rx="3" fill="{INK}"/></g>')


def sunrays(x, y, r=90, n=14, col="#ffd36b"):
    g = ""
    for i in range(n):
        a = 2 * math.pi * i / n
        g += f'<path d="M{x+math.cos(a)*r*1.3:.0f} {y+math.sin(a)*r*1.3:.0f} L{x+math.cos(a)*r*2.3:.0f} {y+math.sin(a)*r*2.3:.0f}" stroke="{col}" stroke-width="14" stroke-linecap="round" opacity=".8"/>'
    return g


def sun_face(x, y, r=80):
    return glow(x, y, r * 3, .7) + sunrays(x, y, r) + f'<circle cx="{x}" cy="{y}" r="{r}" fill="#ffd84a"/>' + face(x, y, r * .8, "smile")


def window(x, y, w=260, h=300, outside="#bfe9ff"):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="14" fill="{outside}" stroke="#c8864a" stroke-width="16"/><path d="M{x+w/2} {y} V{y+h} M{x} {y+h*.5} H{x+w}" stroke="#c8864a" stroke-width="10"/>')


def sign_text(x, y, t, size=54, col="#8a6a3a", anchor="middle"):
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-family="Georgia, serif" font-size="{size}" font-style="italic" fill="{col}">{t}</text>'


def plough(x, y, s=1.0, col="#c8ccd4", rust=False):
    """A friendly plough (a big blade with a face, a beam and two handles); the face is at (x + 10 s, y - 48 s)."""
    c = "#a8683a" if rust else col
    g = f'<g transform="translate({x} {y}) scale({s})"><path d="M-140 -190 L70 -80" stroke="#8a5a3a" stroke-width="18" stroke-linecap="round"/><path d="M-140 -190 L-176 -270 M-110 -176 L-130 -250" stroke="#8a5a3a" stroke-width="16" stroke-linecap="round"/>'
    g += f'<path d="M-60 -96 Q50 -130 140 -10 L110 4 H-70 Q-100 -50 -60 -96 Z" fill="{c}"/><circle cx="96" cy="-70" r="26" fill="#8a8e96"/><circle cx="96" cy="-70" r="9" fill="#5a5e66"/>'
    g += ('<path d="M-40 -60 q10 -10 20 0 M40 -22 q10 -10 22 0 M70 -80 q8 -8 16 0" stroke="#7a3a1a" stroke-width="6" fill="none"/>' if rust else '<path d="M-48 -78 Q-20 -96 20 -96" stroke="#fff" stroke-width="8" stroke-linecap="round" opacity=".8"/>')
    return g + '</g>'


def cloak_man(x, y, s=1.0, cloak=True, mood="smile", flip=1):
    """The traveller of the fable on a small brown horse is drawn by the picture itself; this is the man alone on foot, wrapped in a cloak or not."""
    return person(x, y, s, "#7a5aa8" if cloak else "#4a8fd0", hat="fur", hat_col="#8a5a3a", beard="#d8d2c4", mood=mood, flip=flip)


def barn_fence(y=700): return fence(0, 1600, y, 80)


def sky_pair(kind="day"): return {"day": ("#bfe9ff", "#fff6e6"), "dawn": ("#ffd9b0", "#fff0d8"), "dusk": ("#f4b88a", "#ffe9c0"), "snow": ("#d8e8f4", "#f4f8fc"), "green": ("#cfeaff", "#f0f8d8")}[kind]


def yard_bg(r, sky="day", y=640):
    return cloud(260, 150, 1.2) + cloud(1160, 110, 1.0) + sun(1440, 140, 60) + hills(y, "#a8d878", "#8cc868", "#c4e8a0") + tree(120, y - 20, 330, "#58b36a") + tree(1500, y - 10, 300, "#6cc072")


# ---------------------------------------------------------------------------------------------------------------- registry and small helpers
REG = {}
_bubble = bubble
def bubble(*a, **k): return ""      # speech bubbles are left out: the pictures carry no words, so the same pictures serve the English and the Russian video and PDF
think = _bubble                      # a thought bubble with a picture inside (no text) is kept


def pic(name, alt, focus=None, fx=None):
    def deco(fn):
        REG[name] = (lambda: re.sub(r"<text .*?</text>", "", fn()), alt, focus or [[.5, .5], [.3, .65], [.7, .6]], fx); return fn
    return deco


def pine(x, y, h=360, col="#3f9a5e", snow=False):
    g = f'<rect x="{x-h*.05}" y="{y-h*.2}" width="{h*.1}" height="{h*.22}" rx="4" fill="#8a5a3a"/>'
    for i, (w, yy) in enumerate(((.5, .2), (.42, .45), (.32, .68), (.2, .88))):
        g += f'<path d="M{x-h*w*.9:.0f} {y-h*yy:.0f} Q{x:.0f} {y-h*(yy+.42):.0f} {x+h*w*.9:.0f} {y-h*yy:.0f} Q{x:.0f} {y-h*yy+h*.07:.0f} {x-h*w*.9:.0f} {y-h*yy:.0f} Z" fill="{col}"/>'
        if snow: g += f'<path d="M{x-h*w*.6:.0f} {y-h*(yy+.12):.0f} Q{x:.0f} {y-h*(yy+.42):.0f} {x+h*w*.6:.0f} {y-h*(yy+.12):.0f} Q{x:.0f} {y-h*(yy+.2):.0f} {x-h*w*.6:.0f} {y-h*(yy+.12):.0f} Z" fill="#fff" opacity=".9"/>'
    return g


def birch(x, y, h=420, col="#8ccc6a"):
    g = f'<rect x="{x-h*.035}" y="{y-h*.7}" width="{h*.07}" height="{h*.72}" rx="6" fill="#f6f2e8"/>' + "".join(f'<rect x="{x-h*.035}" y="{y-h*k}" width="{h*.04}" height="{h*.025}" fill="#4a4036"/>' for k in (.1, .24, .38, .5))
    g += f'<circle cx="{x}" cy="{y-h*.82}" r="{h*.2}" fill="{col}"/><circle cx="{x-h*.14}" cy="{y-h*.68}" r="{h*.15}" fill="{col}"/><circle cx="{x+h*.15}" cy="{y-h*.7}" r="{h*.16}" fill="{col}"/>'
    return g


def lbl(x, y, t, size=54, col="#8a6a3a"): return sign_text(x, y, t, size, col)


def snowfall_ground(y=700): return f'<path d="M0 {y} Q400 {y-50} 800 {y-10} T1600 {y-30} V900 H0 Z" fill="#fff"/><path d="M0 {y+80} Q500 {y+30} 1000 {y+90} T1600 {y+60} V900 H0 Z" fill="#e4eef8"/>'


def shirt(x, y, s=1.0, col="#fff", ink="#a8c8e8"):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-40 -50 L-64 -30 L-48 -6 L-34 -18 L-34 50 L34 50 L34 -18 L48 -6 L64 -30 L40 -50 Q0 -36 -40 -50 Z" fill="{col}" stroke="{ink}" stroke-width="4"/></g>')
