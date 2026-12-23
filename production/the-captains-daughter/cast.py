#!/usr/bin/env python3
"""The people of The Captain's Daughter, drawn the same way in every picture (flat-colour figures from artlib: man()/woman(); feet at (x, y), facing right unless flip=-1).
Use these functions, never man()/woman() directly, so that everyone keeps their look:
  grinyov (young, fair-brown hair, green army coat; also grinyov_fur for the road), grinyov_old (the narrator as an old man), savelich (old, white beard, brown zipun),
  masha (Marya Ivanovna: slim, fair, light rose dress, hair in a bun), mironov (the commandant, old, grey, faded green uniform), vasilisa (broad, grey, quilted jacket, headscarf),
  shvabrin (short, dark, thin, dark-blue officer's coat), ivan_ignatyich (small old veteran, grey), pugachev (broad, black beard, red caftan, tall fur cap), zurin (hussar captain: blue dolman, moustache),
  general (old general of Orenburg), beaupre (thin Frenchman in a plum coat), father (Andrei Petrovich, grey, dressing-gown), mother (Avdotya Vasilyevna), catherine (the lady in white,
  grey-fair hair, a white cap), khlopusha, beloborodov, gerasim (priest), akulina (priest's wife), palashka (maid), bashkir, yulai, cossack, hussar, soldier (garrison veteran), peasant, clerk,
  judge_old, judge_young, maksimych, anna (Anna Vlasyevna, a Petersburg lady), courtier, footman.
hat(kind, x, y, s, flip, ...) draws a cap on top of a figure of the same x, y, s, flip (tall/sit as for the figure)."""
import artlib
from artlib import *


def _m(x, y, s, flip, d, k, sit=False):
    return man(x, y, s * d.pop("sz", 1.0), flip, **{**d, **k})


def grinyov(x, y, s=1.0, flip=1, **k):
    return man(x, y, s * .98, flip, **{**dict(coat="#3f5e3c", trousers="#d8d0b8", hair="#8a6238", style="short", wide=.95, tall=1.0), **k})


def grinyov_fur(x, y, s=1.0, flip=1, **k):
    return man(x, y, s * .98, flip, **{**dict(coat="#7a5a3a", trousers="#2a2420", hair="#8a6238", style="short", wide=1.12, tall=1.0), **k})


def grinyov_old(x, y, s=1.0, flip=1, **k):
    return man(x, y, s, flip, **{**dict(coat="#4a3a3a", trousers="#2a2420", hair="#d8d8d4", style="bald", beard=("#d8d8d4", 40), wide=1.0, tall=.97, tilt=3), **k})


def savelich(x, y, s=1.0, flip=1, **k):
    return man(x, y, s * .95, flip, **{**dict(coat="#6a4a34", trousers="#3a2c22", hair="#e0e0d8", style="short", beard=("#e0e0d8", 64), wide=.92, tall=.95), **k})


def masha(x, y, s=1.0, flip=1, **k):
    return woman(x, y, s * .94, flip, **{**dict(dress="#d9a8b4", hair="#b8905a", style="bun"), **k})


def mironov(x, y, s=1.0, flip=1, **k):
    return man(x, y, s * 1.0, flip, **{**dict(coat="#566a4a", trousers="#b8b09a", hair="#a8a8a2", style="short", moust="#a8a8a2", wide=1.12, tall=.96), **k})


def vasilisa(x, y, s=1.0, flip=1, **k):
    return woman(x, y, s * .98, flip, **{**dict(dress="#8a6a3a", hair="#8a8a86", style="scarf", wide=1.3, collar="#e8e0cc"), **k})


def shvabrin(x, y, s=1.0, flip=1, **k):
    return man(x, y, s * .94, flip, **{**dict(coat="#2a3a58", trousers="#d8d0b8", hair="#14100e", style="short", wide=.82, tall=.96), **k})


def ivan_ignatyich(x, y, s=1.0, flip=1, **k):
    return man(x, y, s * .88, flip, **{**dict(coat="#6a6a52", trousers="#4a4638", hair="#cfcfc8", style="short", wide=.9, tall=.9, tilt=2), **k}) + _patch(x, y, s * .88, flip)


def _patch(x, y, s, flip):
    return g(circ(17, -292 * .9, 8, "#17121a"), x, y, s, flip)


def pugachev(x, y, s=1.0, flip=1, **k):
    return man(x, y, s * 1.04, flip, **{**dict(coat="#b02a2a", trousers="#2a3a6a", hair="#17110e", style="short", beard=("#17110e", 56), wide=1.2, tall=1.0, chain=False), **k})


def zurin(x, y, s=1.0, flip=1, **k):
    return man(x, y, s * 1.05, flip, **{**dict(coat="#2a4a8a", trousers="#e8e4d8", hair="#17110e", style="short", moust="#17110e", wide=1.18, tall=1.04), **k})


def general(x, y, s=1.0, flip=1, **k):
    return man(x, y, s * 1.06, flip, **{**dict(coat="#3a4a36", trousers="#d8d0b8", hair="#ece8e0", style="short", wide=1.0, tall=1.08, chain=True), **k})


def beaupre(x, y, s=1.0, flip=1, **k):
    return man(x, y, s * .96, flip, **{**dict(coat="#7a3a5a", trousers="#e8e0d0", hair="#f0ece4", style="short", wide=.8, tall=1.0), **k})


def father(x, y, s=1.0, flip=1, **k):
    return man(x, y, s * 1.02, flip, **{**dict(coat="#6a3a2a", trousers="#3a3028", hair="#a8a8a2", style="short", wide=1.1, tall=1.0), **k})


def mother(x, y, s=1.0, flip=1, **k):
    return woman(x, y, s * .96, flip, **{**dict(dress="#7a6a8a", hair="#7a5a3a", style="bun", wide=1.12), **k})


def catherine(x, y, s=1.0, flip=1, **k):
    return woman(x, y, s * .98, flip, **{**dict(dress="#eae6ee", hair="#cfc4b4", style="bun", wide=1.1, collar="#ffffff"), **k})


def khlopusha(x, y, s=1.0, flip=1, **k):
    return man(x, y, s, flip, **{**dict(coat="#4a3a2c", trousers="#2a2420", hair="#2a1a12", style="long", beard=("#2a1a12", 44), wide=1.0, tall=1.0), **k})


def beloborodov(x, y, s=1.0, flip=1, **k):
    return man(x, y, s * .9, flip, **{**dict(coat="#3a4a6a", trousers="#2a2830", hair="#e8e8e0", style="short", beard=("#e8e8e0", 64), wide=.9, tall=.92), **k})


def gerasim(x, y, s=1.0, flip=1, **k):
    return man(x, y, s * .98, flip, **{**dict(coat="#26262c", trousers="#17121a", hair="#9a9a96", style="long", beard=("#9a9a96", 56), wide=1.05, tall=1.0), **k})


def akulina(x, y, s=1.0, flip=1, **k):
    return woman(x, y, s * .96, flip, **{**dict(dress="#5a4a3a", hair="#6a5a48", style="scarf", wide=1.15), **k})


def palashka(x, y, s=1.0, flip=1, **k):
    return woman(x, y, s * .92, flip, **{**dict(dress="#a8584a", hair="#5a3a22", style="scarf", wide=1.05), **k})


def anna(x, y, s=1.0, flip=1, **k):
    return woman(x, y, s * .98, flip, **{**dict(dress="#6a4a7a", hair="#cfc4b4", style="bun", wide=1.25), **k})


def bashkir(x, y, s=1.0, flip=1, **k):
    return man(x, y, s * .96, flip, **{**dict(coat="#9a7a3a", trousers="#3a2c22", hair="#17110e", style="short", moust="#17110e", wide=1.0), **k}) + hat("fur", x, y, s * .96, flip, "#3a2a1c")


def yulai(x, y, s=1.0, flip=1, **k):
    return man(x, y, s * .94, flip, **{**dict(coat="#4a6a8a", trousers="#2a2420", hair="#17110e", style="short", moust="#17110e", beard=("#2a2018", 22), wide=1.0), **k}) + hat("fur", x, y, s * .94, flip, "#5a4a3a")


def cossack(x, y, s=1.0, flip=1, **k):
    return man(x, y, s, flip, **{**dict(coat="#2a4a7a", trousers="#2a2a3a", hair="#2a1a12", style="short", beard=("#2a1a12", 36), wide=1.1), **k}) + hat("kolpak", x, y, s, flip, "#2a2a2e")


def hussar(x, y, s=1.0, flip=1, **k):
    return man(x, y, s * 1.02, flip, **{**dict(coat="#2a4a8a", trousers="#e8e4d8", hair="#17110e", style="short", moust="#17110e", wide=1.08, tall=1.03), **k})


def soldier(x, y, s=1.0, flip=1, **k):
    return man(x, y, s * .96, flip, **{**dict(coat="#566a4a", trousers="#c8c0a8", hair="#9a9a92", style="short", moust="#9a9a92", wide=1.0, tall=.97), **k})


def peasant(x, y, s=1.0, flip=1, **k):
    return man(x, y, s, flip, **{**dict(coat="#7a6a54", trousers="#3a3228", hair="#4a3422", style="short", beard=("#4a3422", 50), wide=1.05), **k})


def clerk(x, y, s=1.0, flip=1, **k):
    return man(x, y, s * .93, flip, **{**dict(coat="#3a3a44", trousers="#2a2830", hair="#3a2a1e", style="short", wide=.85), **k})


def judge_old(x, y, s=1.0, flip=1, **k):
    return man(x, y, s * 1.02, flip, **{**dict(coat="#2e4a3a", trousers="#d8d0b8", hair="#e8e4dc", style="short", wide=1.05, chain=True), **k})


def judge_young(x, y, s=1.0, flip=1, **k):
    return man(x, y, s * 1.0, flip, **{**dict(coat="#2a5a3a", trousers="#e8e4d8", hair="#c8a870", style="short", wide=.95), **k})


def maksimych(x, y, s=1.0, flip=1, **k):
    return man(x, y, s * 1.0, flip, **{**dict(coat="#2a4a7a", trousers="#2a2a3a", hair="#3a2a1a", style="short", moust="#3a2a1a", wide=1.0), **k})


def courtier(x, y, s=1.0, flip=1, **k):
    return man(x, y, s, flip, **{**dict(coat="#6a3a6a", trousers="#e8e4d8", hair="#f0ece4", style="short", wide=.95, chain=True), **k})


def footman(x, y, s=1.0, flip=1, **k):
    return man(x, y, s, flip, **{**dict(coat="#8a2a2a", trousers="#e8e4d8", hair="#f0ece4", style="short", wide=.95), **k})


def hat(kind, x, y, s=1.0, flip=1, col="#2a2a2e", tall=1.0, sit=False):
    """A cap drawn on the head of a man made with the same x, y, s, flip (tall as given to the figure; sit=True when seated).
    kind: tricorn (officer's cocked hat), fur (round fur cap), kolpak (tall Cossack cap), nightcap, wig (powdered curls)."""
    hy = (-262 if sit else -302 * tall)
    hx = 6
    if kind == "tricorn":
        b = path(f"M{hx-36} {hy-18} L{hx} {hy-58} L{hx+36} {hy-18} Q{hx} {hy-34} {hx-36} {hy-18} Z", col) + line(hx - 36, hy - 18, hx + 36, hy - 18, GOLD, 4)
    elif kind == "fur":
        b = ell(hx, hy - 24, 32, 16, col) + rect(hx - 26, hy - 40, 52, 26, col, 10)
    elif kind == "kolpak":
        b = rect(hx - 24, hy - 76, 50, 56, col, 8) + ell(hx, hy - 20, 30, 10, col) + path(f"M{hx-24} {hy-76} L{hx+26} {hy-50}", "none", "#a8281c", 6)
    elif kind == "nightcap":
        b = path(f"M{hx-26} {hy-14} Q{hx-10} {hy-72} {hx+34} {hy-30} Q{hx+40} {hy-70} {hx+54} {hy-50} L{hx+30} {hy-8} Z", col)
    elif kind == "wig":
        b = path(f"M{hx-28} {hy+6} C{hx-40} {hy-50} {hx+20} {hy-58} {hx+30} {hy-14} C{hx+10} {hy-24} {hx-6} {hy-14} {hx-12} {hy+10} Z", col) + ell(hx - 30, hy + 14, 10, 10, col)
    else:
        raise ValueError(kind)
    return g(b, x, y, s, flip)
