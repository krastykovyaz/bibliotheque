#!/usr/bin/env python3
"""Illustrations and covers for "The Lion and the Little Dog" as SVG, in the soft, bright, rounded picture-book style of the other children's books
(helpers reused from the Scarlet Flower and Filipok): a friendly golden lion, a small round dog, a warm menagerie wagon, no words in the pictures
(only on the covers). The sad moments are shown gently: closed eyes, soft light, a quiet night.
Also holds REG (name -> alt text, camera focus points, fx) which build_inputs / make_book_json.py use."""
import sys, os, random, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "the-scarlet-flower")); sys.path.insert(0, os.path.join(HERE, "..", "filipok"))
import make_art_the_scarlet_flower as A
from make_art_the_scarlet_flower import svg, hills, tree, flowers, face, sun, cloud, glow, sparkles, bubble, SKIN, ROSE, INK, GOLD, RED, GREEN, BROWN
import make_art_filipok as F
OUT = "art"; os.makedirs(OUT, exist_ok=True)
REG = {}
def R(s): return random.Random(s)
def art(name, alt, focus, fx=None):
    def deco(fn): REG[name] = (fn, alt, focus, fx); return fn
    return deco

BODY, BODY2, MANE, MANE2, FACE, MUZ = "#ecb458", "#d89a40", "#cf7a2c", "#e69a3c", "#f6cd80", "#fff1d2"
SKY = ("#cfeaff", "#fff0d0")


def lion(x, y, s=1.0, flip=1, pose="stand", mood="calm", head="up", reach=False, puff=1.0, lantern=False):
    """A big friendly lion facing right, feet (or belly) at (x, y), about 330 units wide at scale 1."""
    g = f'<g transform="translate({x} {y}) scale({s*flip} {s})"><ellipse cx="0" cy="6" rx="190" ry="16" fill="#000" opacity=".09"/>'
    if pose == "stand":
        hx, hy = (150, -215) if head == "up" else (185, -140)
        g += f'<path d="M-150 -170 Q-250 -170 -240 -270" stroke="{BODY2}" stroke-width="20" fill="none" stroke-linecap="round"/><ellipse cx="-240" cy="-285" rx="24" ry="34" fill="{MANE}"/>'
        for lx in (-110, -62, 60):
            g += f'<rect x="{lx-20}" y="-110" width="40" height="112" rx="18" fill="{BODY2 if lx<0 else BODY}"/><ellipse cx="{lx}" cy="-4" rx="30" ry="14" fill="{BODY}"/>'
        g += f'<ellipse cx="0" cy="-160" rx="168" ry="80" fill="{BODY}"/><ellipse cx="10" cy="-120" rx="120" ry="34" fill="{MUZ}" opacity=".55"/>'
        if reach:
            g += f'<path d="M100 -120 L205 -64" stroke="{BODY}" stroke-width="42" stroke-linecap="round"/><ellipse cx="214" cy="-58" rx="30" ry="18" fill="{BODY}" transform="rotate(25 214 -58)"/>'
        else:
            g += f'<rect x="80" y="-110" width="40" height="112" rx="18" fill="{BODY}"/><ellipse cx="100" cy="-4" rx="30" ry="14" fill="{BODY}"/>'
    else:   # lying
        hx, hy = (170, -130) if head == "up" else (205, -62)
        g += f'<path d="M-170 -50 Q-250 -30 -262 -92" stroke="{BODY2}" stroke-width="20" fill="none" stroke-linecap="round"/><ellipse cx="-262" cy="-106" rx="22" ry="30" fill="{MANE}"/>'
        g += f'<ellipse cx="-10" cy="-72" rx="185" ry="66" fill="{BODY}"/><ellipse cx="-90" cy="-70" rx="52" ry="40" fill="{BODY2}"/>'
        g += f'<ellipse cx="105" cy="-24" rx="62" ry="25" fill="{BODY}"/><ellipse cx="190" cy="-22" rx="52" ry="24" fill="{BODY}"/><path d="M142 -40 V-6 M178 -38 V-6" stroke="{BODY2}" stroke-width="4" opacity=".5"/>'
    # mane + head
    r0 = 98 * puff
    g += f'<circle cx="{hx}" cy="{hy}" r="{r0}" fill="{MANE}"/>'
    n = 12
    for i in range(n):
        a = i * 2 * math.pi / n
        g += f'<circle cx="{hx+math.cos(a)*r0*.86:.0f}" cy="{hy+math.sin(a)*r0*.86:.0f}" r="{34*puff:.0f}" fill="{MANE if i%2 else MANE2}"/>'
    g += f'<circle cx="{hx}" cy="{hy}" r="{r0*.82}" fill="{MANE2}"/><circle cx="{hx-14}" cy="{hy-20}" r="{r0*.5}" fill="#fff" opacity=".1"/>'
    g += f'<circle cx="{hx-38}" cy="{hy-64}" r="21" fill="{BODY2}"/><circle cx="{hx-38}" cy="{hy-64}" r="11" fill="{ROSE}"/><circle cx="{hx+32}" cy="{hy-72}" r="21" fill="{BODY2}"/><circle cx="{hx+32}" cy="{hy-72}" r="11" fill="{ROSE}"/>'
    g += f'<circle cx="{hx+6}" cy="{hy}" r="64" fill="{FACE}"/><ellipse cx="{hx+44}" cy="{hy+20}" rx="38" ry="29" fill="{MUZ}"/><ellipse cx="{hx+70}" cy="{hy+4}" rx="15" ry="11" fill="#b8504a"/>'
    g += f'<ellipse cx="{hx+30}" cy="{hy+30}" rx="9" ry="6" fill="{ROSE}" opacity=".5"/><ellipse cx="{hx-18}" cy="{hy+22}" rx="14" ry="10" fill="{ROSE}" opacity=".5"/>'
    ex, ey = hx + 14, hy - 14
    if mood in ("sad", "sleep", "cry", "roar"):
        g += f'<path d="M{ex-14} {ey} Q{ex} {ey+12} {ex+14} {ey}" stroke="{INK}" stroke-width="5" fill="none" stroke-linecap="round"/>'
    else:
        g += f'<circle cx="{ex}" cy="{ey}" r="9" fill="{INK}"/><circle cx="{ex+3}" cy="{ey-3}" r="3.5" fill="#fff"/>'
    if mood == "sad":
        g += f'<path d="M{ex-18} {ey-14} Q{ex} {ey-26} {ex+16} {ey-16}" stroke="{INK}" stroke-width="4" fill="none" stroke-linecap="round"/><path d="M{hx+34} {hy+36} q16 -10 34 0" stroke="{INK}" stroke-width="4" fill="none" stroke-linecap="round"/>'
    elif mood == "cry":
        g += f'<path d="M{ex-18} {ey-14} Q{ex} {ey-28} {ex+16} {ey-14}" stroke="{INK}" stroke-width="4" fill="none" stroke-linecap="round"/><path d="M{hx+30} {hy+40} q18 -14 38 0" stroke="{INK}" stroke-width="4" fill="none" stroke-linecap="round"/>'
        g += f'<path d="M{ex+2} {ey+10} q-10 22 0 34 q10 -12 0 -34 Z" fill="#8fd0f6"/><path d="M{ex+26} {ey+18} q-8 18 0 28 q8 -10 0 -28 Z" fill="#8fd0f6"/>'
    elif mood == "roar":
        g += f'<path d="M{hx+34} {hy+30} Q{hx+54} {hy+62} {hx+78} {hy+34} Z" fill="#a8453c"/><path d="M{hx+48} {hy+42} Q{hx+58} {hy+54} {hx+70} {hy+40} Z" fill="#ff9c8c"/>'
    elif mood == "sleep":
        g += f'<path d="M{hx+34} {hy+34} q18 12 36 0" stroke="{INK}" stroke-width="4" fill="none" stroke-linecap="round"/>'
    else:
        g += f'<path d="M{hx+30} {hy+34} Q{hx+52} {hy+54} {hx+78} {hy+30}" stroke="{INK}" stroke-width="4.5" fill="none" stroke-linecap="round"/>'
    return g + '</g>'


def pup(x, y, s=1.0, flip=1, pose="stand", mood="happy", col="#fff3e0", ear="#b8844c", tail="up"):
    """A small round white dog with brown ears, facing right, feet at (x, y), about 130 units wide at scale 1."""
    g = f'<g transform="translate({x} {y}) scale({s*flip} {s})"><ellipse cx="0" cy="4" rx="80" ry="10" fill="#000" opacity=".09"/>'
    eye_open = f'<circle cx="64" cy="-86" r="5.5" fill="{INK}"/><circle cx="66" cy="-88" r="2" fill="#fff"/>'
    eye_shut = f'<path d="M56 -86 Q64 -80 72 -86" stroke="{INK}" stroke-width="3.5" fill="none" stroke-linecap="round"/>'
    def head(hx, hy, rot=0, shut=False, mouth="smile"):
        h = f'<g transform="translate({hx} {hy}) rotate({rot})"><circle cx="0" cy="0" r="30" fill="{col}"/><ellipse cx="-20" cy="-4" rx="12" ry="22" fill="{ear}" transform="rotate(16 -20 -4)"/><ellipse cx="14" cy="-8" rx="10" ry="19" fill="{ear}" transform="rotate(-12 14 -8)"/>'
        h += f'<ellipse cx="22" cy="10" rx="17" ry="12" fill="#fff"/><ellipse cx="34" cy="3" rx="6.5" ry="5" fill="{INK}"/>'
        h += (f'<path d="M4 -6 Q11 1 18 -6" stroke="{INK}" stroke-width="3.5" fill="none" stroke-linecap="round"/>' if shut else f'<circle cx="10" cy="-8" r="5" fill="{INK}"/><circle cx="12" cy="-10" r="1.8" fill="#fff"/>')
        if mouth == "smile": h += f'<path d="M20 18 Q30 26 38 16" stroke="{INK}" stroke-width="3" fill="none" stroke-linecap="round"/><path d="M26 21 Q31 32 36 20 Z" fill="#ff8f8f"/>'
        elif mouth == "worried": h += f'<path d="M20 22 Q30 14 38 20" stroke="{INK}" stroke-width="3" fill="none" stroke-linecap="round"/>'
        return h + '</g>'
    if pose in ("stand", "hind"):
        wrap = ("", "") if pose == "stand" else ('<g transform="rotate(-62 -30 -10)">', '</g>')
        g += wrap[0]
        tl = f'<path d="M-52 -64 Q-86 -{96 if tail=="up" else 40} -70 -{120 if tail=="up" else 14}" stroke="{col}" stroke-width="14" fill="none" stroke-linecap="round"/>' if tail != "tucked" else f'<path d="M-52 -50 Q-70 -20 -48 -12" stroke="{col}" stroke-width="14" fill="none" stroke-linecap="round"/>'
        g += tl + f'<rect x="-44" y="-34" width="20" height="36" rx="9" fill="{col}"/><rect x="20" y="-34" width="20" height="36" rx="9" fill="{col}"/><ellipse cx="-4" cy="-56" rx="56" ry="32" fill="{col}"/><rect x="-22" y="-34" width="20" height="36" rx="9" fill="#f3e6d0"/><rect x="2" y="-34" width="20" height="36" rx="9" fill="#f3e6d0"/>'
        g += head(48, -84, 0, False, "worried" if tail == "tucked" else "smile")
        g += wrap[1]
    elif pose == "back":   # on her back, paws up, wagging
        g += f'<path d="M-52 -26 Q-96 -30 -92 -64" stroke="{col}" stroke-width="14" fill="none" stroke-linecap="round"/><ellipse cx="0" cy="-30" rx="58" ry="28" fill="#f3e6d0"/><ellipse cx="0" cy="-26" rx="40" ry="16" fill="#ffd4c0" opacity=".6"/>'
        for px, py, rot in ((-30, -86, -18), (4, -92, -6), (36, -88, 10), (-52, -74, -34)):
            g += f'<rect x="{px-9}" y="{py}" width="18" height="46" rx="9" fill="{col}" transform="rotate({rot} {px} {py+40})"/>'
        g += head(70, -30, 170, False, "smile")
        g += f'<path d="M-112 -88 q-16 -18 0 -36 M-130 -80 q-24 -26 0 -54" stroke="#e0a020" stroke-width="4" fill="none" stroke-linecap="round" opacity=".7"/>'
    else:   # lie / sleep
        sh = pose == "sleep"
        g += f'<path d="M-54 -26 Q-90 -20 -84 -56" stroke="{col}" stroke-width="14" fill="none" stroke-linecap="round"/><ellipse cx="0" cy="-30" rx="58" ry="28" fill="{col}"/><ellipse cx="34" cy="-8" rx="26" ry="11" fill="#f3e6d0"/>'
        g += head(56, -38, 8, sh, "smile")
    return g + '</g>'


def bars(x0, x1, y0, y1, col="#8a6a4a", gap=46, w=12):
    g = ""
    for x in range(int(x0), int(x1) + 1, gap):
        g += f'<rect x="{x}" y="{y0}" width="{w}" height="{y1-y0}" rx="{w/2}" fill="{col}"/>'
    return g


def tophat(x, y, s=1.0, col="#3a3a52"):   # y = top of the head
    return f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="0" cy="8" rx="62" ry="12" fill="{col}"/><rect x="-38" y="-70" width="76" height="80" rx="10" fill="{col}"/><rect x="-38" y="-14" width="76" height="14" fill="#e0364a"/><ellipse cx="-14" cy="-50" rx="8" ry="20" fill="#fff" opacity=".13"/></g>'


def man_hat(x, y, s=1.0, coat="#8a5a3a", flip=1, mood="smile", lh=(-62, -80), rh=(62, -80), hat="top", scarf=None, hold=""):
    g = F.person(x, y, s, coat, "#4a3a42", None, hair="#6a4a34", mood=mood, lh=lh, rh=rh, flip=flip, scarf=scarf, hold=hold)
    if hat == "top": g += tophat(x, y - 252 * s, s * .95)
    return g


def lady(x, y, s=1.0, coat="#b78cff", flip=1, mood="smile"):
    g = F.person(x, y, s, coat, skirt=True, hat=None, hair="#7a5a3a", mood=mood, lh=(-60, -90), rh=(60, -90), flip=flip)
    g += f'<g transform="translate({x} {y-252*s}) scale({s})"><ellipse cx="0" cy="6" rx="66" ry="14" fill="#fff0f6"/><path d="M-44 4 Q0 -64 44 4 Z" fill="#ff9cc0"/><circle cx="26" cy="-24" r="12" fill="#ffd36b"/></g>'
    return g


def keeper(x, y, s=1.0, flip=1, mood="smile", lh=(-62, -80), rh=(62, -80), hold=""):
    g = F.person(x, y, s, "#4a8f6a", "#4a3a42", "cap", hat_col="#2f6a50", hair="#6a4a34", mood=mood, lh=lh, rh=rh, flip=flip, hold=hold, belt="#fff3d0")
    return g


def straw(y0=680, col="#f0d27a"):
    r = R(5); b = f'<rect y="{y0}" width="1600" height="{900-y0}" fill="{col}"/>'
    for _ in range(70):
        x, y = r.uniform(0, 1600), r.uniform(y0 + 10, 890)
        b += f'<path d="M{x:.0f} {y:.0f} l{r.uniform(30,70):.0f} {r.uniform(-8,8):.0f}" stroke="#d8b048" stroke-width="5" stroke-linecap="round" opacity=".7"/>'
    return b


def wagon(night=False):
    """The inside of the menagerie wagon: a warm striped tent wall, a back wall of bars, straw on the floor."""
    wall, wall2 = ("#2f3e74", "#3a4a86") if night else ("#ffe6b8", "#ffd68a")
    b = f'<rect width="1600" height="900" fill="{wall}"/>'
    for i in range(0, 1600, 160): b += f'<rect x="{i}" y="0" width="80" height="690" fill="{wall2}" opacity=".6"/>'
    b += f'<rect x="0" y="0" width="1600" height="80" fill="{"#a8323a" if not night else "#6a2a52"}"/>' + "".join(f'<path d="M{x} 80 q40 60 80 0" fill="{"#a8323a" if not night else "#6a2a52"}"/>' for x in range(0, 1600, 80))
    b += bars(30, 1580, 80, 700, "#8a6a4a" if not night else "#6a5a8a", 64, 14) + f'<rect x="0" y="330" width="1600" height="16" fill="{"#8a6a4a" if not night else "#6a5a8a"}"/>'
    b += straw(690, "#f0d27a" if not night else "#8a8a7a")
    return b


# ---------------------------------------------------------------------------------------------------------------- the pictures
def street(r, tent_x=1050, autumn=True):
    b = sun(1380, 140, 62) + cloud(300, 140, 1.1) + cloud(820, 100, .8)
    b += f'<path d="M0 640 H1600 V900 H0 Z" fill="#e8d4b0"/>'
    cols = ["#f2b8a0", "#bcd8f0", "#f4e0a0", "#c8e0b0", "#e8c0d8"]
    for i in range(7):
        x = -20 + i * 240; h = 260 + (i * 53) % 90
        b += f'<rect x="{x}" y="{640-h}" width="220" height="{h}" rx="10" fill="{cols[i%5]}"/><path d="M{x-12} {640-h+6} L{x+110} {640-h-80} L{x+232} {640-h+6} Z" fill="#b8683a"/><rect x="{x+150}" y="{640-h-100}" width="26" height="60" fill="#a85a3a"/>'
        for wx in (30, 120):
            for wy in (40, 130):
                b += f'<rect x="{x+wx}" y="{640-h+wy}" width="52" height="64" rx="8" fill="#fff6d8" stroke="#fff" stroke-width="6"/>'
    b += f'<rect x="160" y="150" width="120" height="380" rx="10" fill="#e8c890"/><path d="M148 156 L220 70 L292 156 Z" fill="#a85a3a"/><circle cx="220" cy="230" r="42" fill="#fff"/><path d="M220 230 V202 M220 230 L240 240" stroke="{INK}" stroke-width="6" stroke-linecap="round"/>'
    b += f'<path d="M0 760 Q800 700 1600 760 V900 H0 Z" fill="#d8c09a"/>' + "".join(f'<ellipse cx="{x}" cy="{y}" rx="60" ry="14" fill="#c8ae88" opacity=".5"/>' for x, y in ((200, 820), (600, 850), (1000, 810), (1400, 850)))
    return b


def tent(x, y, s=1.0):
    g = f'<g transform="translate({x} {y}) scale({s})"><rect x="-260" y="-250" width="520" height="250" fill="#fff3d8"/>'
    for i in range(-260, 260, 80): g += f'<rect x="{i}" y="-250" width="40" height="250" fill="#e0364a" opacity=".85"/>'
    g += f'<path d="M-300 -240 L0 -420 L300 -240 Z" fill="#e0364a"/><path d="M-300 -240 L0 -420 L300 -240" stroke="#a8243a" stroke-width="10" fill="none"/>'
    g += "".join(f'<path d="M{-300+k*100} -240 q50 50 100 0" fill="#fff3d8" stroke="#e0364a" stroke-width="6"/>' for k in range(6))
    g += f'<path d="M-64 0 V-130 Q0 -190 64 -130 V0 Z" fill="#7a4a6a"/><path d="M0 -156 V0" stroke="#e0b0c8" stroke-width="5"/>'
    g += f'<circle cx="0" cy="-330" r="52" fill="#ffe08a"/><circle cx="0" cy="-330" r="40" fill="{MANE}"/><circle cx="0" cy="-330" r="30" fill="{FACE}"/><circle cx="-10" cy="-336" r="4" fill="{INK}"/><circle cx="10" cy="-336" r="4" fill="{INK}"/><path d="M-8 -318 q8 8 16 0" stroke="{INK}" stroke-width="3" fill="none"/>'
    g += f'<path d="M0 -420 V-480" stroke="#8a6a4a" stroke-width="6"/><path d="M0 -480 L60 -462 L0 -444 Z" fill="{GOLD}"/>'
    return g + '</g>'


@art("1_london", "A sunny London street with pastel houses and a clock tower; a big red-and-white striped show tent with a golden lion on its front, and a lady and a gentleman in tall hats walking toward it",
     [[.6, .5], [.2, .45], [.85, .7]], "leaves")
def a1():
    r = R(1); b = street(r) + tent(1020, 780, 1.1) + lady(520, 860, .9) + man_hat(660, 870, 1.0, "#6a8ad8", lh=(-60, -70), rh=(75, -100))
    b += lady(1390, 870, .75, "#2fa5a0", -1) + sparkles(r, 8, 700, 1500, 100, 420, "#fff6c0", 14)
    return svg(b, *SKY)


@art("2_carried", "A man in a tall hat carries a small white dog in his arms along the street toward the striped show tent; the little dog looks around with big round eyes",
     [[.45, .5], [.25, .35], [.8, .55]], "leaves")
def a2():
    r = R(2); b = street(r) + tent(1280, 780, .9)
    b += man_hat(620, 880, 1.25, "#8a5a3a", mood="smile", lh=(-30, -90), rh=(80, -110))
    b += pup(760, 770, .62, 1, "stand", "happy", tail="up")
    b += sparkles(r, 6, 300, 1100, 120, 400, "#fff6c0", 12)
    return svg(b, *SKY)


@art("3_corner", "Inside the cozy menagerie wagon: the big golden lion walks up to the small white dog, who is pressed into the corner of the straw floor with her tail tucked in; the lion bends his head to sniff her kindly",
     [[.3, .6], [.62, .55], [.18, .72]], "flicker")
def a3():
    r = R(3); b = wagon() + glow(800, 380, 700, .35)
    b += pup(190, 850, 1.2, 1, "stand", "worried", tail="tucked")
    b += lion(900, 860, 1.5, -1, "stand", "calm", "down")
    b += sparkles(r, 6, 300, 1300, 120, 600, "#fff6c0", 12)
    return svg(b, "#ffe6b8", "#ffe6b8")


@art("4_play", "The little white dog lies on her back with her four paws up and her tail wagging, and the lion gently touches her with one big paw to roll her over, his face soft and curious",
     [[.35, .62], [.58, .55], [.8, .5]], "flicker")
def a4():
    r = R(4); b = wagon() + glow(700, 400, 700, .4)
    b += pup(480, 850, 1.7, 1, "back", "happy")
    b += lion(1200, 860, 1.5, -1, "stand", "calm", "down", reach=True)
    b += sparkles(r, 10, 300, 1000, 330, 650, "#ffd36b", 14)
    return svg(b, "#ffe6b8", "#ffe6b8")


@art("5_meat", "The keeper in a green cap tosses a piece of meat into the wagon; the lion stands calmly and leaves the piece for the little dog, who wags her tail beside him",
     [[.3, .5], [.6, .62], [.85, .6]], "flicker")
def a5():
    r = R(6); b = wagon() + glow(900, 400, 700, .35)
    b += lion(1020, 860, 1.5, -1, "stand", "calm", "up") + pup(480, 860, 1.3, 1, "stand", "happy")
    b += f'<ellipse cx="640" cy="842" rx="52" ry="26" fill="#d8706a"/><ellipse cx="628" cy="834" rx="22" ry="10" fill="#f4a4a0"/><path d="M670 836 q30 -6 44 -20" stroke="#fff6e6" stroke-width="12" stroke-linecap="round"/><circle cx="720" cy="812" r="10" fill="#fff6e6"/>'
    b += keeper(150, 890, 1.2, 1, "smile", lh=(-60, -80), rh=(80, -230)) + f'<ellipse cx="318" cy="470" rx="42" ry="22" fill="#d8706a"/><ellipse cx="308" cy="464" rx="16" ry="8" fill="#f4a4a0"/>'
    b += f'<path d="M300 520 q10 40 0 80" stroke="#fff" stroke-width="6" stroke-linecap="round" opacity=".6"/>'
    return svg(b, "#ffe6b8", "#ffe6b8")


@art("6_sleep", "A quiet evening in the wagon: the moon shines through the bars, the lion lies down to sleep with his eyes shut, and the little dog curls up beside him with her head resting on his big paw",
     [[.5, .62], [.3, .55], [.8, .4]], "flicker")
def a6():
    r = R(7); b = wagon(True) + sparkles(r, 24, 40, 1560, 90, 330, "#fff6c0", 16)
    b += f'<circle cx="1290" cy="190" r="120" fill="url(#glow)" opacity=".9"/><circle cx="1290" cy="190" r="64" fill="#fff4c0"/><circle cx="1312" cy="176" r="56" fill="#2f3e74" opacity=".0"/>'
    b += glow(800, 640, 700, .22)
    b += lion(760, 850, 1.6, 1, "lie", "sleep", "up")
    b += pup(1010, 838, 1.2, -1, "sleep", "happy")
    b += '<text x="1130" y="640" font-family="Georgia, serif" font-size="70" font-style="italic" fill="#c9c0ff" opacity=".8">z z z</text>'
    return svg(b, "#2f3e74", "#3a4a86")


@art("7_friends", "A sunny day in the wagon: the lion lies on the straw with a happy face, the little dog trots around him wagging her tail, and little golden hearts float in the warm light",
     [[.5, .62], [.25, .6], [.8, .55]], None)
def a7():
    r = R(8); b = wagon() + glow(800, 360, 800, .4)
    b += lion(1000, 850, 1.6, -1, "lie", "calm", "up") + pup(360, 850, 1.5, 1, "stand", "happy")
    for x, y, k in ((560, 520, 1.0), (680, 420, 1.3), (440, 430, .8), (780, 560, .7)):
        b += f'<g transform="translate({x} {y}) scale({k})"><path d="M0 22 C-40 -6 -24 -40 0 -18 C24 -40 40 -6 0 22 Z" fill="#ff8fa8" opacity=".9"/></g>'
    b += f'<ellipse cx="190" cy="850" rx="76" ry="22" fill="#b8c0c8"/><ellipse cx="190" cy="842" rx="62" ry="14" fill="#8fd0f6"/>'
    return svg(b, "#ffe6b8", "#ffe6b8")


@art("8_gentleman", "A gentleman in a tall hat and the keeper stand outside the wagon asking for the little dog back; inside, the lion has puffed up his mane and growls softly, standing over the little dog who peeks out between his paws",
     [[.25, .55], [.7, .55], [.62, .35]], "flicker")
def a8():
    r = R(9); b = wagon() + glow(1100, 400, 700, .35)
    b += bars(660, 800, 80, 900, "#8a6a4a", 46, 16)
    b += lion(1130, 860, 1.6, -1, "stand", "roar", "up", puff=1.12)
    b += pup(1010, 860, 1.1, -1, "stand", "worried", tail="tucked")
    b += man_hat(180, 890, 1.3, "#6a8ad8", mood="open", lh=(-60, -90), rh=(110, -190)) + keeper(470, 890, 1.15, -1, "open", lh=(-60, -70), rh=(70, -70))
    b += f'<rect x="2" y="2" width="1" height="1" fill="none"/>'
    return svg(b, "#ffe6b8", "#ffe6b8")


@art("9_farewell", "The little dog lies still on the straw as if asleep, wrapped in soft golden light, and the lion lies beside her, gently nosing her and touching her with his paw, his eyes full of love",
     [[.55, .62], [.35, .55], [.78, .5]], "flicker")
def a9():
    r = R(10); b = wagon() + glow(780, 560, 800, .55)
    b += pup(520, 846, 1.5, 1, "sleep", "happy") + lion(1250, 850, 1.6, -1, "lie", "sad", "down")
    b += sparkles(r, 16, 300, 1100, 200, 650, "#fff6c0", 18)
    return svg(b, "#ffe6b8", "#ffe6b8")


@art("10_sorrow", "The lion stands tall with his head lifted and his eyes shut, crying out his sorrow with tears on his cheeks and his tail swishing, while the little dog lies peacefully asleep on the straw behind him",
     [[.6, .45], [.4, .65], [.85, .4]], "flicker")
def a10():
    r = R(11); b = wagon() + glow(1000, 300, 800, .3)
    b += pup(380, 850, 1.3, 1, "sleep", "happy") + lion(1000, 860, 1.6, -1, "stand", "cry", "up")
    b += "".join(f'<path d="M{x} {y} q-30 {k} -62 0" stroke="#fff" stroke-width="7" fill="none" stroke-linecap="round" opacity=".6"/>' for x, y, k in ((1560, 640, -20), (1590, 700, 0), (1560, 760, 20)))
    b += "".join(f'<path d="M{x} {y} q{dx} -40 0 -80" stroke="#8fd0f6" stroke-width="7" fill="none" stroke-linecap="round" opacity=".8"/>' for x, y, dx in ((480, 330, 30), (560, 280, 40), (440, 250, 25)))
    return svg(b, "#ffe6b8", "#ffe6b8")


@art("11_five_days", "A calm night: stars and a big moon outside the wagon, the lion lying with his paws wrapped gently around the little dog, resting his head against her, and soft golden light rising above them",
     [[.5, .62], [.3, .6], [.78, .35]], "flicker")
def a11():
    r = R(12); b = wagon(True) + sparkles(r, 30, 40, 1560, 90, 400, "#fff6c0", 18)
    b += f'<circle cx="300" cy="200" r="130" fill="url(#glow)" opacity=".9"/><circle cx="300" cy="200" r="70" fill="#fff4c0"/>'
    b += glow(800, 650, 800, .45)
    b += lion(900, 860, 1.7, 1, "lie", "sleep", "down") + pup(1070, 846, 1.1, -1, "sleep", "happy")
    b += "".join(f'<path d="M{x} {y} q18 -30 0 -60 q-18 -30 0 -60" stroke="#ffe27a" stroke-width="6" fill="none" stroke-linecap="round" opacity=".6"/>' for x, y in ((820, 600), (940, 560), (1060, 590)))
    return svg(b, "#2f3e74", "#3a4a86")


def cover(ru=False):
    r = R(99); b = sparkles(r, 40, 0, 3000, 40, 1700, "#fff6c0", 40) + glow(1500, 1900, 1400, .55)
    b += f'<path d="M0 2300 Q600 2160 1200 2260 T3000 2220 V3000 H0 Z" fill="#f0d27a"/><path d="M0 2600 Q900 2480 1700 2600 T3000 2540 V3000 H0 Z" fill="#e8c060"/>'
    b += f'<g transform="translate(1500 800) scale(2.2)">' + "".join(f'<rect x="{x}" y="-120" width="22" height="2200" rx="11" fill="#c8a070" opacity=".35"/>' for x in range(-900, 900, 120)) + '</g>'
    b += f'<g transform="translate(1150 2760) scale(3.9)">{lion(0, 0, 1.0, 1, "lie", "calm", "up")}</g>'
    b += f'<g transform="translate(2480 2800) scale(3.8)">{pup(0, 0, 1.0, -1, "stand", "happy")}</g>'
    b += "".join(f'<g transform="translate({x} {y}) scale({k})"><path d="M0 22 C-40 -6 -24 -40 0 -18 C24 -40 40 -6 0 22 Z" fill="#ff8fa8" opacity=".9"/></g>' for x, y, k in ((600, 1500, 3), (2500, 1300, 4), (900, 1100, 2), (2200, 1600, 3)))
    if ru:
        b += (f'<text x="1500" y="400" text-anchor="middle" font-family="Georgia, serif" font-size="100" letter-spacing="30" fill="#7a4a2a">ЛЕВ ТОЛСТОЙ</text>'
              f'<text x="1500" y="740" text-anchor="middle" font-family="Georgia, serif" font-weight="bold" font-size="300" fill="#b0243a">Лев</text>'
              f'<text x="1500" y="1010" text-anchor="middle" font-family="Georgia, serif" font-weight="bold" font-size="230" fill="#b0243a">и собачка</text>')
    else:
        b += (f'<text x="1500" y="400" text-anchor="middle" font-family="Georgia, serif" font-size="100" letter-spacing="30" fill="#7a4a2a">LEO TOLSTOY</text>'
              f'<text x="1500" y="740" text-anchor="middle" font-family="Georgia, serif" font-weight="bold" font-size="280" fill="#b0243a">The Lion</text>'
              f'<text x="1500" y="1010" text-anchor="middle" font-family="Georgia, serif" font-weight="bold" font-size="210" fill="#b0243a">and the Little Dog</text>')
    b += f'<rect x="1200" y="1110" width="600" height="10" rx="5" fill="#e0a020"/>'
    return svg(b, "#ffe6b8", "#fff6e0", 3000, 3000)


FILES = {n: v[0] for n, v in REG.items()}
FILES.update({"cover": cover, "cover_ru": lambda: cover(True)})
if __name__ == "__main__":
    for n, fn in FILES.items():
        open(f"{OUT}/{n}.svg", "w", encoding="utf-8").write(fn()); print("wrote", n)
