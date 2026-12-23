#!/usr/bin/env python3
"""Shared drawing code for the illustrations of Notes from the House of the Dead (1600x900, flat-colour figures after artlib): the cast and the common places.
Every picture module (art_1.py ... art_17.py) does  from dead_common import *.  The same person looks the same everywhere (man()/woman() of artlib).
Convicts wear the grey-brown jacket, grey trousers, leg-irons (irons()) and the cap; the head is half shaved (the cap hides it). Cast:
goryanchikov: the narrator, thin, pale, dark hair, small dark beard, convict jacket; akim: Akim Akimych, tall, stiff, thin, sparse fair beard; petrov: broad, dark, quick-eyed, 40; sirotkin: very young, fair, slight;
gazin: huge Tatar, black hair, drunk and cruel; isai: Isai Fomich, small, thin, grey beard, dark skullcap; aley: young Dagestani, slim, black hair, red cap; orlov: calm, broad, bearded;
baklushin: lively, fair; skuratov: sly, red-haired; major: the fat red-faced Major in a dark uniform; sergeant, officer, doctor, nastasya, soldier (sentry with musket), convict(), pole() (nobleman exile), tatar(), peasant()."""
import json, math, os
import artlib
from artlib import *

CONV, CONV2, CONVT = "#77716a", "#8a7a5a", "#5a5650"      # jacket grey, the brown sleeve/patch, trousers


def irons(x, y, s=1.0, flip=1, **k):
    """leg-irons and the chain between the ankles; (x, y) = feet like man()"""
    return g(rect(-22, -22, 20, 14, "#3a3a40", 4) + rect(16, -22, 20, 14, "#3a3a40", 4) + path("M-12 -14 Q10 6 26 -14", "none", "#2a2a30", 4), x, y, s, flip)


def convict(x, y, s=1.0, flip=1, chained=True, **k):
    d = dict(coat=CONV, trousers=CONVT, hair="#3a2a1a", style="short", wide=1.0)
    d.update(k)
    return man(x, y, s, flip, **d) + (irons(x, y, s, flip) if chained else "")


def goryanchikov(x, y, s=1.0, flip=1, **k):
    return convict(x, y, s, flip, **{**dict(hair="#2a1e16", beard=("#2a1e16", 30), wide=.85, tall=1.04), **k})


def akim(x, y, s=1.0, flip=1, **k):
    return convict(x, y, s * 1.04, flip, **{**dict(hair="#b89a6a", beard=("#b89a6a", 26), wide=.9, tall=1.08), **k})


def petrov(x, y, s=1.0, flip=1, **k):
    return convict(x, y, s * .98, flip, **{**dict(hair="#241a14", moust="#241a14", wide=1.3, tall=.97), **k})


def sirotkin(x, y, s=1.0, flip=1, **k):
    return convict(x, y, s * .92, flip, **{**dict(hair="#c8a860", wide=.72, tall=.98), **k})


def gazin(x, y, s=1.0, flip=1, **k):
    return convict(x, y, s * 1.1, flip, **{**dict(hair="#0e0c0c", moust="#0e0c0c", wide=1.6, tall=1.02, shirt="#b04a3a"), **k})


def isai(x, y, s=1.0, flip=1, **k):
    return convict(x, y, s * .86, flip, **{**dict(hair="#2a2a2c", beard=("#8a8a86", 34), wide=.8, tall=.98), **k})


def aley(x, y, s=1.0, flip=1, **k):
    return convict(x, y, s * .95, flip, **{**dict(hair="#0e0c0c", wide=.75, tall=1.0), **k})


def orlov(x, y, s=1.0, flip=1, **k):
    return convict(x, y, s * 1.05, flip, **{**dict(hair="#3a2a20", beard=("#3a2a20", 40), wide=1.35), **k})


def baklushin(x, y, s=1.0, flip=1, **k):
    return convict(x, y, s, flip, **{**dict(hair="#d0b070", wide=.95), **k})


def skuratov(x, y, s=1.0, flip=1, **k):
    return convict(x, y, s, flip, **{**dict(hair="#b0602a", moust="#b0602a", wide=1.0), **k})


def major(x, y, s=1.0, flip=1, **k):
    return man(x, y, s * 1.02, flip, **{**dict(coat="#26304a", trousers="#1e2236", hair="#2a2018", style="short", moust="#2a2018", wide=1.5, tall=1.0, chain=True), **k})


def officer(x, y, s=1.0, flip=1, **k):
    return man(x, y, s, flip, **{**dict(coat="#2c3a52", trousers="#22283a", hair="#5a3c22", style="short", moust="#5a3c22", wide=1.0, chain=True), **k})


def sergeant(x, y, s=1.0, flip=1, **k):
    return man(x, y, s, flip, **{**dict(coat="#4a4e44", trousers="#3a3c36", hair="#4a3a28", style="short", moust="#4a3a28", wide=1.1), **k})


def doctor(x, y, s=1.0, flip=1, **k):
    return man(x, y, s, flip, **{**dict(coat="#e4e2dc", trousers="#2a2a30", hair="#5a4a3a", style="short", beard=("#5a4a3a", 22), wide=1.0), **k})


def pole(x, y, s=1.0, flip=1, **k):
    return convict(x, y, s, flip, **{**dict(hair="#1a1612", moust="#1a1612", wide=.9, tall=1.04), **k})


def tatar(x, y, s=1.0, flip=1, **k):
    return convict(x, y, s, flip, **{**dict(hair="#0e0c0c", wide=1.0), **k})


def soldier(x, y, s=1.0, flip=1, **k):
    return man(x, y, s, flip, **{**dict(coat="#6a6a60", trousers="#4a4c44", hair="#3a2a1a", style="short", moust="#3a2a1a", wide=1.0), **k}) + musket(x, y, s, flip)


def musket(x, y, s=1.0, flip=1):
    return g(line(36, -300, 36, -20, "#2a1a10", 7) + path("M36 -300 L36 -360", "none", "#8a8a92", 4) + path("M36 -360 L30 -380", "none", "#8a8a92", 3), x, y, s, flip)


def nastasya(x, y, s=1.0, flip=1, **k):
    return woman(x, y, s, flip, **{**dict(dress="#5a4a58", hair="#6a5a48", style="scarf", wide=1.0), **k})


def peasant(x, y, s=1.0, flip=1, **k):
    return man(x, y, s, flip, **{**dict(coat="#6a5a44", trousers="#4a4036", hair="#6a4a2a", style="short", beard=("#6a4a2a", 50), wide=1.0), **k})


def peasantwoman(x, y, s=1.0, flip=1, **k):
    return woman(x, y, s * .94, flip, **{**dict(dress="#7a5a4a", hair="#7a6a58", style="scarf"), **k})


def lad(x, y, s=1.0, flip=1, **k):
    return child(x, y, s * 1.3, flip, col="#6a5a48", hair="#5a3a22")


# ---------------------------------------------------------------- places and things
def snow_ground(y=640, seed=3, shade=("#dfe6ee", "#c4cedc")):
    r = R(seed)
    b = rect(0, y, W, H - y, shade[0]) + ell(800, y + 60, 900, 90, shade[1], op(.5))
    b += "".join(ell(r.uniform(0, W), r.uniform(y + 20, H - 10), r.uniform(40, 120), r.uniform(5, 14), "#ffffff", op(.5)) for _ in range(14))
    return b


def sky_winter(top="#8a98b0", mid="#c9d0dc", bottom="#ece4d6", h=560):
    return vgrad(0, 0, W, h, top, mid, bottom)


def palisade(x0, x1, y, h=260, col="#4a3a2c", seed=2):
    """a wall of tall pointed stakes along y (base), from x0 to x1"""
    r = R(seed)
    b = ""
    x = x0
    while x < x1:
        hh = h + r.uniform(-14, 14)
        b += path(f"M{x} {y} L{x} {y-hh:.0f} L{x+13} {y-hh-24:.0f} L{x+26} {y-hh:.0f} L{x+26} {y} Z", col) + line(x + 13, y - hh, x + 13, y, "#00000030", 2)
        x += 27
    b += rect(x0, y - h * .7, x1 - x0, 8, "#3a2c20") + rect(x0, y - h * .25, x1 - x0, 8, "#3a2c20")
    return b


def barrack_wall(col="#8a7a62", fy=620):
    """interior of a barrack: whitewashed-brown wall, low vault, dark floor"""
    b = rect(0, 0, W, fy, col) + rect(0, fy, W, H - fy, "#3a2c22")
    b += path(f"M0 0 L{W} 0 L{W} 120 Q800 40 0 120 Z", "#6a5c48")
    b += "".join(rect(x, 120, 8, fy - 120, "#00000018") for x in range(60, W, 140))
    return b


def plank_bed(x, y, w=520, s=1.0, flip=1):
    """sleeping platform (nary): a long sloping plank shelf with a coat as pillow; (x, y) = floor under the middle"""
    return g(rect(-w / 2, -70, w, 14, "#8a6a3c") + rect(-w / 2, -56, 14, 56, "#5a3e22") + rect(w / 2 - 14, -56, 14, 56, "#5a3e22") + ell(-w / 2 + 70, -80, 56, 14, "#9a8a78") + path(f"M{-w/2+10} -72 L{w/2-10} -72", "none", "#6a5030", 3), x, y, s, flip)


def barrack_beds(y0=470, rows=2):
    b = ""
    for i in range(rows):
        b += plank_bed(300 + i * 700, y0 + 120 * i, 560) + plank_bed(1000 + i * 100, y0 + 120 * i, 520)
    return b


def tallow(x, y, s=1.0):
    return glow(x, y - 40 * s, 140 * s, "#ffcc66", .5) + g(rect(-4, -34, 8, 34, "#e8d8a8") + ell(0, 0, 14, 5, "#6a5030") + path("M0 -56 C10 -42 6 -36 0 -34 C-6 -36 -8 -44 0 -56 Z", "#ffc83a"), x, y, s)


def stove(x, y, s=1.0):
    """the great whitewashed Russian stove with an open firebox glow"""
    return g(rect(-120, -260, 240, 260, "#d8d0c0", 10) + rect(-120, -270, 240, 22, "#c0b6a2", 6) + rect(-50, -110, 100, 70, "#2a1a14", 8) + glow(0, -76, 80, "#ff8a30", .6) + ell(0, -76, 30, 20, "#ff9a3a"), x, y, s)


def window_barred(x, y, w=150, h=110, night=False):
    sky = "#1a2236" if night else "#c8d6e4"
    b = rect(x, y, w, h, "#4a3a2c") + rect(x + 8, y + 8, w - 16, h - 16, sky)
    b += "".join(rect(x + 8 + (w - 16) * k / 4 - 3, y + 8, 6, h - 16, "#1a1a1e") for k in (1, 2, 3)) + rect(x + 8, y + h / 2 - 3, w - 16, 6, "#1a1a1e")
    return b


def gate(x, y, s=1.0):
    """the prison gate in the palisade, two heavy leaves, with a sentry box"""
    return g(rect(-90, -320, 180, 320, "#3a2c22") + rect(-86, -316, 84, 312, "#4a3828") + rect(2, -316, 84, 312, "#4a3828") + line(0, -316, 0, 0, "#1a1410", 5) + rect(-70, -250, 140, 10, "#2a2018") + rect(-70, -120, 140, 10, "#2a2018") + circ(-14, -150, 6, "#8a8a92") + circ(14, -150, 6, "#8a8a92") + rect(-110, -360, 220, 44, "#4a3a2c", 6) + path("M-120 -360 L0 -420 L120 -360 Z", "#5a4a3a"), x, y, s)


def snowfall(seed, n=120, o=.8):
    r = R(seed)
    return "".join(circ(r.uniform(0, W), r.uniform(0, H), r.uniform(1.5, 4), "#ffffff", op(f"{r.uniform(.3, o):.2f}")) for _ in range(n))
