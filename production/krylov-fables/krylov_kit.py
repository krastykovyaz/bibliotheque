#!/usr/bin/env python3
"""Drawing kit for "Krylov's Fables for Children": the round friendly animals of the Ushinsky kit (fox, crow, crane, cat, mouse, bird, goat, dog, hen ...)
plus the creatures the fables add (monkey, bear, elephant, pug, donkey, pig, wolf, lamb, lion, ant, dragonfly, pike, swan, rat, kite, barrels, casket, glasses ...)
in the same soft picture-book style. Every creature faces right with its feet at (x, y); flip=-1 turns it. No frightening shapes: wolf and lion are shown gently."""
import sys, os, re, random, math
KIT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(KIT, "..", "ushinsky-stories"))
import ush_kit as U
from ush_kit import *            # noqa: F401,F403  (G, eye, smile, cheek, legs, fox, crow, crane, cat, mouse, bird, goat, cow, dog, person, tree, hills, cloud, sun, ...)
from ush_kit import G, eye, smile, cheek, legs, INK, ROSE, GOLD, GREEN, BROWN, svg, hills, tree, cloud, sun, flowers, bush, sparkles, glow, person, fence, water, reeds, lily, lbl, R, cat, mouse, bird
from make_art_the_scarlet_flower import room, table
os.chdir(KIT)
OUT = os.path.join(KIT, "art")
os.makedirs(OUT, exist_ok=True)
REG = {}


def pic(name, alt, focus=None, fx=None):
    def deco(fn):
        REG[name] = (lambda: re.sub(r"<text .*?</text>", "", fn()), alt, focus or [[.5, .5], [.3, .65], [.7, .6]], fx)
        return fn
    return deco


def face_(x, y, r=1.0, look=1, mouth="smile"):
    """eye + cheek + mouth for a small face centred at (x, y)"""
    m = smile(x + 8 * r * look, y + 20 * r, 11 * r, 3) if mouth == "smile" else f'<ellipse cx="{x+8*r*look}" cy="{y+22*r}" rx="{6*r}" ry="{8*r}" fill="#b04a3a"/>'
    return eye(x, y, 8 * r, look) + cheek(x - 14 * r * look, y + 14 * r, 6 * r) + m


def monkey(x, y, s=1.0, flip=1, mood="smile", col="#b8804a", hold=""):
    g = G(x, y, s, flip, 70)
    g += f'<path d="M-44 -50 Q-120 -40 -108 -110 Q-100 -150 -66 -138" stroke="{col}" stroke-width="16" fill="none" stroke-linecap="round"/>'
    g += legs((-26, 22), col, -40, 26, 40, "#8a5a32") + f'<ellipse cx="0" cy="-86" rx="46" ry="52" fill="{col}"/><ellipse cx="8" cy="-76" rx="28" ry="34" fill="#f2d6a8"/>'
    g += f'<path d="M-30 -110 Q-62 -90 -50 -52" stroke="{col}" stroke-width="16" fill="none" stroke-linecap="round"/><path d="M30 -110 Q62 -96 54 -60" stroke="{col}" stroke-width="16" fill="none" stroke-linecap="round"/>'
    g += hold
    g += f'<circle cx="-30" cy="-162" r="19" fill="{col}"/><circle cx="-30" cy="-162" r="11" fill="#f2c8a0"/><circle cx="36" cy="-162" r="19" fill="{col}"/><circle cx="36" cy="-162" r="11" fill="#f2c8a0"/>'
    g += f'<circle cx="3" cy="-152" r="40" fill="{col}"/><ellipse cx="7" cy="-140" rx="30" ry="26" fill="#f2d6a8"/>' + eye(-8, -158, 6.5) + eye(20, -158, 6.5) + cheek(-16, -140, 5) + cheek(34, -140, 5)
    g += smile(8, -134, 10, 3) if mood == "smile" else f'<ellipse cx="8" cy="-130" rx="6" ry="8" fill="#b04a3a"/>'
    return g + "</g>"


def bear(x, y, s=1.0, flip=1, mood="smile", col="#9a6a46"):
    g = G(x, y, s, flip, 100)
    g += legs((-52, 38), col, -50, 38, 50, "#6a4a30") + f'<ellipse cx="0" cy="-110" rx="80" ry="72" fill="{col}"/><ellipse cx="12" cy="-100" rx="48" ry="50" fill="#e8c490"/>'
    g += f'<path d="M-52 -140 Q-90 -120 -78 -80" stroke="{col}" stroke-width="28" fill="none" stroke-linecap="round"/><path d="M52 -140 Q92 -122 82 -82" stroke="{col}" stroke-width="28" fill="none" stroke-linecap="round"/>'
    g += f'<circle cx="-34" cy="-228" r="22" fill="{col}"/><circle cx="-34" cy="-228" r="12" fill="#e8c490"/><circle cx="42" cy="-228" r="22" fill="{col}"/><circle cx="42" cy="-228" r="12" fill="#e8c490"/>'
    g += f'<circle cx="4" cy="-196" r="54" fill="{col}"/><ellipse cx="12" cy="-176" rx="30" ry="24" fill="#e8c490"/><ellipse cx="14" cy="-186" rx="10" ry="7" fill="#4a3326"/>' + eye(-14, -208, 7.5) + eye(26, -208, 7.5) + cheek(-24, -186, 6) + cheek(46, -186, 6)
    g += smile(14, -170, 12, 3) if mood == "smile" else ""
    return g + "</g>"


def elephant(x, y, s=1.0, flip=1, col="#a8b4c8"):
    g = G(x, y, s, flip, 170)
    g += f'<path d="M-150 -170 Q-190 -150 -176 -100" stroke="{col}" stroke-width="12" fill="none" stroke-linecap="round"/>'
    g += legs((-96, -34, 40, 98), col, -90, 52, 90, "#7a8498") + f'<ellipse cx="0" cy="-170" rx="160" ry="100" fill="{col}"/><ellipse cx="0" cy="-120" rx="110" ry="40" fill="#bcc6d8" opacity=".7"/>'
    g += f'<ellipse cx="108" cy="-220" rx="66" ry="84" fill="#97a3b8"/><ellipse cx="108" cy="-216" rx="46" ry="62" fill="#f0b8c0" opacity=".7"/>'
    g += f'<circle cx="170" cy="-230" r="64" fill="{col}"/><path d="M200 -200 Q256 -190 244 -120 Q240 -80 214 -86" stroke="{col}" stroke-width="42" fill="none" stroke-linecap="round"/><path d="M226 -140 q18 -4 30 14" stroke="#fff" stroke-width="12" fill="none" stroke-linecap="round"/>'
    g += eye(182, -246, 9) + cheek(168, -214, 8)
    return g + "</g>"


def pug(x, y, s=1.0, flip=1, col="#e8c48a", mood="smile", bark=False):
    g = G(x, y, s, flip, 56)
    g += f'<path d="M-44 -50 Q-70 -80 -50 -96" stroke="{col}" stroke-width="12" fill="none" stroke-linecap="round"/>'
    g += legs((-30, -6, 20, 40), col, -34, 18, 34, "#c9a066") + f'<ellipse cx="0" cy="-52" rx="46" ry="30" fill="{col}"/><circle cx="46" cy="-82" r="32" fill="{col}"/>'
    g += f'<ellipse cx="22" cy="-100" rx="14" ry="22" fill="#9a7a50" transform="rotate(-20 22 -100)"/><ellipse cx="66" cy="-98" rx="12" ry="18" fill="#9a7a50" transform="rotate(20 66 -98)"/>'
    g += f'<ellipse cx="58" cy="-70" rx="22" ry="16" fill="#6a5a48"/><circle cx="64" cy="-76" r="5" fill="#2a2018"/>' + eye(38, -88, 6) + eye(58, -90, 5)
    g += (f'<path d="M50 -62 Q60 -50 72 -62 Z" fill="#b04a3a"/>' if bark else smile(58, -62, 8, 2.5))
    return g + "</g>"


def donkey(x, y, s=1.0, flip=1, col="#a8a8b4", mood="smile"):
    g = G(x, y, s, flip, 100)
    g += f'<path d="M-96 -110 Q-130 -90 -122 -50" stroke="#6a6a78" stroke-width="10" fill="none" stroke-linecap="round"/>'
    g += legs((-62, -28, 30, 64), col, -66, 24, 66, "#5a5a68") + f'<ellipse cx="0" cy="-106" rx="102" ry="52" fill="{col}"/><ellipse cx="14" cy="-80" rx="58" ry="20" fill="#e0e0e8" opacity=".8"/>'
    g += f'<path d="M72 -128 Q104 -132 112 -176" stroke="{col}" stroke-width="40" fill="none" stroke-linecap="round"/>'
    g += f'<ellipse cx="96" cy="-228" rx="12" ry="38" fill="{col}" transform="rotate(-12 96 -228)"/><ellipse cx="96" cy="-226" rx="6" ry="26" fill="#f0b8c0" transform="rotate(-12 96 -226)"/><ellipse cx="128" cy="-226" rx="12" ry="36" fill="{col}" transform="rotate(14 128 -226)"/>'
    g += f'<ellipse cx="116" cy="-186" rx="40" ry="34" fill="{col}"/><ellipse cx="144" cy="-168" rx="28" ry="22" fill="#e8e0d8"/><circle cx="154" cy="-174" r="5" fill="#5a4a48"/>' + eye(116, -196, 8) + cheek(104, -176, 6)
    g += smile(144, -156, 9, 3) if mood == "smile" else f'<ellipse cx="146" cy="-152" rx="7" ry="9" fill="#b04a3a"/>'
    return g + "</g>"


def pig(x, y, s=1.0, flip=1, col="#ffb8c0", mood="smile"):
    g = G(x, y, s, flip, 90)
    g += f'<path d="M-82 -76 q-30 -10 -20 -34 q14 -8 22 14" stroke="#f08a9a" stroke-width="8" fill="none" stroke-linecap="round"/>'
    g += legs((-46, 34), col, -44, 28, 44, "#e8909c") + f'<ellipse cx="0" cy="-80" rx="88" ry="54" fill="{col}"/><ellipse cx="6" cy="-56" rx="52" ry="22" fill="#ffd4d8"/>'
    g += f'<path d="M54 -130 L66 -170 L90 -136 Z" fill="#f08a9a"/><circle cx="84" cy="-100" r="44" fill="{col}"/><ellipse cx="120" cy="-90" rx="22" ry="17" fill="#f08a9a"/><circle cx="114" cy="-90" r="4" fill="#a8505a"/><circle cx="127" cy="-90" r="4" fill="#a8505a"/>'
    g += eye(88, -112, 8) + cheek(74, -90, 6) + smile(100, -70, 9, 3)
    return g + "</g>"


def lamb(x, y, s=1.0, flip=1, mood="smile"):
    W = "#fffaf0"
    g = G(x, y, s, flip, 70)
    g += legs((-34, 30), "#5a4a42", -36, 14, 36) + "".join(f'<circle cx="{a}" cy="{b}" r="{r}" fill="{W}"/>' for a, b, r in ((-30, -66, 32), (0, -78, 36), (30, -66, 32), (-14, -50, 30), (18, -48, 30), (-48, -48, 24), (48, -50, 24)))
    g += f'<ellipse cx="62" cy="-86" rx="14" ry="20" fill="#e8c8b8" transform="rotate(-30 62 -86)"/><circle cx="80" cy="-90" r="28" fill="#f2e4d4"/><circle cx="52" cy="-114" r="16" fill="{W}"/><circle cx="76" cy="-118" r="16" fill="{W}"/>'
    g += eye(78, -98, 6.5) + cheek(68, -80, 5) + smile(92, -80, 7, 2.5) + f'<circle cx="100" cy="-90" r="4" fill="#e8788c"/>'
    return g + "</g>"


def wolf(x, y, s=1.0, flip=1, col="#9aa0b0", mood="smile"):
    g = G(x, y, s, flip, 94)
    g += f'<path d="M-72 -76 Q-130 -70 -118 -30" stroke="{col}" stroke-width="24" fill="none" stroke-linecap="round"/>'
    g += legs((-52, -16, 24, 56), col, -50, 22, 52, "#6a7080") + f'<ellipse cx="0" cy="-80" rx="78" ry="42" fill="{col}"/><ellipse cx="12" cy="-62" rx="50" ry="22" fill="#e0e4ec"/>'
    g += f'<path d="M36 -142 L44 -186 L72 -146 Z" fill="{col}"/><path d="M64 -146 L98 -182 L98 -132 Z" fill="{col}"/><path d="M48 -152 L50 -172 L62 -154 Z" fill="#f0b8c0"/>'
    g += f'<circle cx="72" cy="-112" r="38" fill="{col}"/><ellipse cx="108" cy="-96" rx="30" ry="20" fill="#e0e4ec"/><circle cx="130" cy="-100" r="7" fill="{INK}"/>' + eye(68, -120, 8) + cheek(54, -98, 6)
    g += (smile(106, -80, 12, 3) if mood == "smile" else f'<path d="M92 -76 Q108 -88 124 -78" stroke="{INK}" stroke-width="3.5" fill="none" stroke-linecap="round"/>')
    return g + "</g>"


def lion(x, y, s=1.0, flip=1, mood="smile", mane="#d8862a", col="#f2c262", caged=False):
    g = G(x, y, s, flip, 110)
    g += f'<path d="M-100 -70 Q-150 -60 -138 -20" stroke="{col}" stroke-width="16" fill="none" stroke-linecap="round"/><circle cx="-138" cy="-16" r="16" fill="{mane}"/>'
    g += legs((-60, -20, 32, 70), col, -60, 28, 60, "#c89a3a") + f'<ellipse cx="0" cy="-100" rx="100" ry="54" fill="{col}"/>'
    g += f'<circle cx="80" cy="-166" r="76" fill="{mane}"/><circle cx="80" cy="-166" r="62" fill="{mane}" stroke="#e8a048" stroke-width="6"/>'
    g += f'<circle cx="46" cy="-224" r="15" fill="{col}"/><circle cx="112" cy="-224" r="15" fill="{col}"/><circle cx="80" cy="-160" r="48" fill="{col}"/><ellipse cx="94" cy="-142" rx="26" ry="20" fill="#fff0cc"/><ellipse cx="96" cy="-152" rx="9" ry="6" fill="#5a3a2a"/>'
    g += eye(64, -174, 7.5) + eye(98, -176, 7.5) + cheek(52, -150, 6) + cheek(110, -150, 6) + (smile(96, -132, 11, 3) if mood == "smile" else f'<path d="M86 -128 Q96 -138 108 -128" stroke="{INK}" stroke-width="3.5" fill="none" stroke-linecap="round"/>')
    return g + "</g>"


def ant(x, y, s=1.0, flip=1, col="#c8503a", mood="smile"):
    g = G(x, y, s, flip, 60)
    g += "".join(f'<path d="M{a} -34 L{a+b} 0" stroke="#6a2a20" stroke-width="6" stroke-linecap="round"/>' for a, b in ((-30, -14), (-6, 0), (18, 12), (42, 18)))
    g += f'<ellipse cx="-50" cy="-52" rx="40" ry="32" fill="{col}"/><ellipse cx="0" cy="-48" rx="26" ry="22" fill="{col}"/><circle cx="48" cy="-62" r="30" fill="{col}"/>'
    g += f'<path d="M58 -88 Q66 -118 90 -122 M44 -90 Q40 -122 62 -134" stroke="#6a2a20" stroke-width="5" fill="none" stroke-linecap="round"/>' + eye(56, -66, 7) + cheek(46, -50, 5) + smile(66, -48, 8, 2.5)
    return g + "</g>"


def dragonfly(x, y, s=1.0, flip=1, col="#4abf8f", mood="smile", fly=True):
    g = f'<g transform="translate({x} {y}) scale({s*flip} {s})"><ellipse cx="-44" cy="-50" rx="64" ry="20" fill="#d8f4ff" opacity=".8" transform="rotate(-20 -44 -50)"/><ellipse cx="-20" cy="-40" rx="64" ry="18" fill="#cfeeff" opacity=".8" transform="rotate(8 -20 -40)"/>'
    g += f'<path d="M-30 -20 Q-110 0 -150 -34" stroke="{col}" stroke-width="14" fill="none" stroke-linecap="round"/><ellipse cx="0" cy="-20" rx="38" ry="20" fill="{col}"/><circle cx="46" cy="-28" r="25" fill="{col}"/>'
    g += eye(54, -34, 8) + cheek(42, -18, 5) + smile(62, -16, 7, 2.5) + f'<path d="M-4 -38 V2 M-22 -36 V0" stroke="#2a8f6a" stroke-width="5" opacity=".6"/>'
    return g + "</g>"


def pike(x, y, s=1.0, flip=1, col="#6aa860"):
    g = f'<g transform="translate({x} {y}) scale({s*flip} {s})"><path d="M-150 0 L-190 -34 L-190 34 Z" fill="{col}"/><ellipse cx="-30" cy="0" rx="124" ry="40" fill="{col}"/><ellipse cx="-20" cy="16" rx="90" ry="18" fill="#e8f4c8"/>'
    g += f'<path d="M-90 -36 L-60 -64 L-30 -36 Z" fill="#4a8848"/><path d="M60 -14 Q130 -24 150 4 Q130 22 70 22 Z" fill="{col}"/>' + eye(90, -8, 8) + smile(130, 6, 10, 3) + f'<path d="M-100 -10 q10 14 0 28 M-70 -12 q10 14 0 28" stroke="#4a8848" stroke-width="4" fill="none"/>'
    return g + "</g>"


def swan_(x, y, s=1.0, flip=1):
    W = "#fffdf8"
    g = f'<g transform="translate({x} {y}) scale({s*flip} {s})"><path d="M-110 -30 Q-170 -70 -140 -110 Q-110 -80 -60 -60 Z" fill="{W}"/><ellipse cx="0" cy="-34" rx="108" ry="46" fill="{W}"/><path d="M-30 -50 Q40 -90 70 -50" stroke="#d8d0c0" stroke-width="6" fill="none"/>'
    g += f'<path d="M70 -50 Q124 -60 100 -118 Q86 -156 112 -176" stroke="{W}" stroke-width="30" fill="none" stroke-linecap="round"/><circle cx="116" cy="-184" r="26" fill="{W}"/><path d="M134 -190 L172 -182 L134 -172 Z" fill="#f2a626"/>' + eye(120, -192, 6)
    return g + "</g>"


def rat(x, y, s=1.0, flip=1):
    return mouse(x, y, s * 1.3, flip).replace("#b8b4bc", "#a89a8a").replace("#d8d4dc", "#c8b8a8")


def frog_(x, y, s=1.0, flip=1, big=1.0, col="#7ccf6a"):
    g = G(x, y, s, flip, 70 * big)
    g += f'<ellipse cx="-40" cy="-24" rx="34" ry="20" fill="#5aab4a"/><ellipse cx="0" cy="-48" rx="{58*big}" ry="{46*big}" fill="{col}"/><ellipse cx="12" cy="-34" rx="{36*big}" ry="{28*big}" fill="#f2f4c0"/>'
    g += f'<circle cx="{-4*big}" cy="{-92*big}" r="{20*big}" fill="{col}"/><circle cx="{34*big}" cy="{-92*big}" r="{20*big}" fill="{col}"/>' + eye(-4 * big, -92 * big, 10 * big) + eye(34 * big, -92 * big, 10 * big)
    g += f'<path d="M{-10*big} {-50*big} Q{22*big} {-30*big} {50*big} {-52*big}" stroke="{INK}" stroke-width="3.5" fill="none" stroke-linecap="round"/>' + cheek(-16 * big, -60 * big, 6) + cheek(52 * big, -66 * big, 6)
    return g + "</g>"


def ox(x, y, s=1.0, flip=1):
    return U.cow(x, y, s, flip, "#e8c8a0", "#9a6a46").replace('<ellipse cx="22" cy="-60" rx="26" ry="18" fill="#ffb8b0"/>', "")


def dove(x, y, s=1.0, flip=1):
    return bird(x, y, s, flip, "#c8d0e0", "#f4f6fc", "#f2a626")


def siskin(x, y, s=1.0, flip=1):
    return bird(x, y, s, flip, "#b8d86a", "#ffe86a", "#f2a626")


def nightingale(x, y, s=1.0, flip=1, song=True):
    return bird(x, y, s, flip, "#b08a62", "#f4e4c8", "#f2a626", song=song)


def notes_(r, n, x0, x1, y0, y1, col="#ffb02e"):
    s = ""
    for _ in range(n):
        x, y = r.uniform(x0, x1), r.uniform(y0, y1)
        s += f'<g fill="{col}" opacity=".9"><ellipse cx="{x:.0f}" cy="{y:.0f}" rx="13" ry="10" transform="rotate(-20 {x:.0f} {y:.0f})"/><rect x="{x+9:.0f}" y="{y-46:.0f}" width="5" height="48"/><path d="M{x+12:.0f} {y-46:.0f} q22 8 18 28" stroke="{col}" stroke-width="5" fill="none"/></g>'
    return s


def kite_(x, y, s=1.0, rot=-12, tail=True):
    g = f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><path d="M0 -90 L62 0 L0 110 L-62 0 Z" fill="#ff8fa8" stroke="#e0566c" stroke-width="5"/><path d="M0 -90 V110 M-62 0 H62" stroke="#fff" stroke-width="4" opacity=".7"/>'
    g += eye(-20, -8, 7) + eye(20, -8, 7) + smile(0, 24, 14, 3) + cheek(-34, 12, 6) + cheek(34, 12, 6)
    if tail: g += f'<path d="M0 110 Q-30 160 10 200 Q50 240 10 290" stroke="#e0566c" stroke-width="5" fill="none"/>' + "".join(f'<path d="M{a} {b} l-16 -12 l0 24 Z M{a} {b} l16 -12 l0 24 Z" fill="#ffd36b"/>' for a, b in ((-8, 150), (24, 214), (-2, 270)))
    return g + "</g>"


def barrel_(x, y, s=1.0, full=True, tilt=0):
    g = f'<g transform="translate({x} {y}) rotate({tilt}) scale({s})"><ellipse cx="0" cy="-70" rx="70" ry="80" fill="#c8864a"/><path d="M-70 -70 Q0 -30 70 -70 M-66 -110 Q0 -76 66 -110 M-66 -30 Q0 4 66 -30" stroke="#8a5a2a" stroke-width="8" fill="none"/><path d="M-48 -140 Q0 -150 48 -140" stroke="#e8b078" stroke-width="8" fill="none" opacity=".7"/>'
    g += eye(-22, -84, 8) + eye(22, -84, 8) + smile(0, -58, 16, 3) + cheek(-40, -66, 7) + cheek(40, -66, 7)
    if full: g += f'<path d="M-26 -148 Q0 -160 26 -148" stroke="#e0364a" stroke-width="10" fill="none"/>'
    return g + "</g>"


def casket(x, y, s=1.0, open_=False):
    g = f'<g transform="translate({x} {y}) scale({s})"><rect x="-90" y="-90" width="180" height="90" rx="14" fill="#c8864a" stroke="#8a5a2a" stroke-width="6"/>'
    g += (f'<path d="M-90 -90 L-70 -150 L70 -150 L90 -90 Z" fill="#d89a5a" stroke="#8a5a2a" stroke-width="6"/>' if not open_ else f'<path d="M-90 -90 L-60 -170 L60 -170 L90 -90 Z" fill="#d89a5a" stroke="#8a5a2a" stroke-width="6" transform="rotate(-14 -90 -90)"/><ellipse cx="0" cy="-92" rx="70" ry="10" fill="#ffd36b"/>')
    g += f'<path d="M-90 -50 H90" stroke="#ffd36b" stroke-width="8"/><circle cx="0" cy="-48" r="13" fill="#ffd36b" stroke="#c89a20" stroke-width="4"/>'
    return g + "</g>"


def glasses(x, y, s=1.0, rot=0):
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><circle cx="-34" cy="0" r="28" fill="#e8f6ff" fill-opacity=".6" stroke="#6a5a4a" stroke-width="7"/><circle cx="34" cy="0" r="28" fill="#e8f6ff" fill-opacity=".6" stroke="#6a5a4a" stroke-width="7"/>'
            f'<path d="M-6 -2 Q0 -10 6 -2" stroke="#6a5a4a" stroke-width="6" fill="none"/><path d="M-20 -14 q8 -8 16 -4" stroke="#fff" stroke-width="5" fill="none"/></g>')


def mirror_(x, y, s=1.0, face=None):
    g = f'<g transform="translate({x} {y}) scale({s})"><rect x="-8" y="-60" width="16" height="70" rx="6" fill="#c89a3a"/><ellipse cx="0" cy="-170" rx="94" ry="118" fill="#e8c248"/><ellipse cx="0" cy="-170" rx="78" ry="102" fill="#e4f6ff"/><path d="M-50 -230 Q-30 -250 -6 -246" stroke="#fff" stroke-width="10" fill="none" stroke-linecap="round" opacity=".8"/>'
    return g + (face or "") + "</g>"


def wagon(x, y, s=1.0, hay=True):
    g = f'<g transform="translate({x} {y}) scale({s})"><rect x="-150" y="-100" width="300" height="60" rx="10" fill="#c8864a"/><rect x="-150" y="-106" width="300" height="14" fill="#8a5a2a"/>'
    if hay: g += f'<ellipse cx="0" cy="-120" rx="140" ry="50" fill="#f2cc58"/>'
    g += "".join(f'<circle cx="{a}" cy="-24" r="36" fill="#8a5a2a"/><circle cx="{a}" cy="-24" r="14" fill="#e8b078"/><path d="M{a} -60 V12 M{a-36} -24 H{a+36}" stroke="#e8b078" stroke-width="5"/>' for a in (-90, 90))
    return g + "</g>"


def acorns(x, y, n=3, s=1.0):
    return "".join(f'<g transform="translate({x+i*34*s} {y+(i%2)*10}) scale({s})"><ellipse cx="0" cy="0" rx="12" ry="16" fill="#c89050"/><path d="M-14 -8 Q0 -26 14 -8 Z" fill="#8a5a2a"/></g>' for i in range(n))


def grapes(x, y, s=1.0):
    g = f'<g transform="translate({x} {y}) scale({s})"><path d="M0 -10 q-10 -40 20 -50" stroke="#6a4a2a" stroke-width="7" fill="none"/><path d="M20 -60 q40 -20 50 10 q-30 10 -50 -10 Z" fill="#6cbf72"/>'
    for r_, row in enumerate((4, 3, 2, 1)):
        for k in range(row): g += f'<circle cx="{(k - (row - 1) / 2) * 30}" cy="{r_ * 28}" r="17" fill="#8a4ab8"/><circle cx="{(k - (row - 1) / 2) * 30 - 5}" cy="{r_ * 28 - 6}" r="5" fill="#c8a0e0" opacity=".8"/>'
    return g + "</g>"


def cheese(x, y, s=1.0):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-40 10 L40 10 L10 -34 Z" fill="#ffd23a" stroke="#e0a020" stroke-width="4"/><circle cx="-10" cy="-2" r="6" fill="#e0a020"/><circle cx="14" cy="-6" r="4" fill="#e0a020"/></g>')


def sunny(r, sky=("#bfe9ff", "#fff6e6"), y=640, trees=True):
    return cloud(260, 150, 1.2) + cloud(1160, 110, 1.0) + sun(1440, 140, 60) + hills(y, "#a8d878", "#8cc868", "#c4e8a0") + ((tree(110, y - 20, 330, "#58b36a") + tree(1500, y - 10, 300, "#6cc072")) if trees else "")


def meadow(r, y=640, extra=True):
    return sunny(r, y=y) + (flowers(r, 40, 0, 1600, y + 60, 880) if extra else "")


def write_all():
    for n, v in REG.items():
        open(f"{OUT}/{n}.svg", "w", encoding="utf-8").write(v[0]())
    print(len(REG), "pictures written to", OUT)
