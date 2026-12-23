#!/usr/bin/env python3
"""Recurring cast of Crime and Punishment, drawn with artlib: use these (never re-invent them) so the same person looks the same in every picture.
Every function: name(x, y, s=1.0, flip=1, **k) with (x, y) = the feet; s = scale (1.0 = about 280 px tall; 1.3-2.2 for a figure in a 1600x900 picture); flip=-1 faces left;
k = the artlib options (sit, seat, arm, arm2, tilt, coat/dress, ...)."""
from artlib import *

def rodion(x, y, s=1.0, flip=1, **k):                # Raskolnikov: 23, tall, slender, dark-brown hair, handsome, thin and shabby: a worn dark-green coat, the summer round hat is drawn separately
    k.setdefault("coat", "#3a4438"); k.setdefault("trousers", "#2a2a30")
    return man(x, y, s, flip, hair="#3a2a22", style="short", wide=.8, tall=1.06, **k)

def razumihin(x, y, s=1.0, flip=1, **k):             # his friend: big, broad, a shock of dark hair, a student's rough brown coat
    k.setdefault("coat", "#5a4a3a"); k.setdefault("trousers", "#35302c")
    return man(x, y, s, flip, hair="#2a1e1a", style="short", wide=1.25, tall=1.04, **k)

def sonia(x, y, s=1.0, flip=1, **k):                 # Sonia: 18, small, thin, fair hair, a plain dress; the green drap-de-dames shawl is her sign
    k.setdefault("dress", "#6a6a74")
    return woman(x, y, s * .9, flip, hair="#d8bc7c", style="long", wide=.85, **k)

def dounia(x, y, s=1.0, flip=1, **k):                # Dounia (Avdotya Romanovna): tall, beautiful, dark hair, a dark blue-grey dress
    k.setdefault("dress", "#3f4a66")
    return woman(x, y, s * 1.03, flip, hair="#2a1e1e", style="bun", wide=.95, **k)

def pulcheria(x, y, s=1.0, flip=1, **k):             # the mother: grey-haired, kind, a dark dress and a white cap
    k.setdefault("dress", "#4a4a52")
    return woman(x, y, s * .94, flip, hair="#b8b4ac", style="bun", wide=1.1, **k)

def porfiry(x, y, s=1.0, flip=1, **k):               # the examining magistrate: short, plump, clean-shaven, a dark frock coat
    k.setdefault("coat", "#3a3a46")
    return man(x, y, s * .92, flip, hair="#4a3a30", style="short", wide=1.3, tall=.94, **k)

def svidrigailov(x, y, s=1.0, flip=1, **k):          # 50, fair beard, thinning hair, a well-cut light-grey summer coat, a cold smile
    k.setdefault("coat", "#8a8a8a"); k.setdefault("trousers", "#3a3a40")
    return man(x, y, s, flip, hair="#c8b890", style="short", beard=("#d4c49a", 40), wide=1.0, tall=1.03, **k)

def luzhin(x, y, s=1.0, flip=1, **k):                # the fiance: 45, dandy, dark side-whiskers, a smart dark-brown coat
    k.setdefault("coat", "#4a3830")
    return man(x, y, s, flip, hair="#2e2420", style="short", beard=("#2e2420", 30), wide=1.0, **k)

def marmeladov(x, y, s=1.0, flip=1, **k):            # the drunken clerk: old, bald, grey side-hair, a crumpled green-grey coat, a puffy face
    k.setdefault("coat", "#5a6050"); k.setdefault("trousers", "#3a3a38")
    return man(x, y, s * .96, flip, hair="#9a9488", style="bald", wide=1.0, **k)

def katerina(x, y, s=1.0, flip=1, **k):              # Katerina Ivanovna: thin, tall, consumptive, dark hair, red cheeks, a faded shawl over a brown dress
    k.setdefault("dress", "#6a4a3a")
    return woman(x, y, s, flip, hair="#3a2a28", style="long", wide=.85, **k)

def nastasya(x, y, s=1.0, flip=1, **k):              # the landlady's cook: a stout peasant woman in a scarf
    k.setdefault("dress", "#8a5a4a")
    return woman(x, y, s, flip, hair="#6a5a50", style="scarf", wide=1.25, **k)

def alyona(x, y, s=1.0, flip=1, **k):                # the old pawnbroker: tiny, dry, thin white hair greased down, a fur-edged jacket (only before the crime, never in the crime)
    k.setdefault("dress", "#6a6a54")
    return woman(x, y, s * .8, flip, hair="#cfcac0", style="bun", wide=.8, **k)

def lizaveta(x, y, s=1.0, flip=1, **k):              # her half-sister: tall, gaunt, timid, a plain dress and head-scarf
    k.setdefault("dress", "#74624e")
    return woman(x, y, s * 1.02, flip, hair="#6a5a50", style="scarf", wide=.9, **k)

def zosimov(x, y, s=1.0, flip=1, **k):               # the young doctor: fair, tall, plump, fashionable
    k.setdefault("coat", "#44505e")
    return man(x, y, s, flip, hair="#cfb078", style="short", wide=1.1, tall=1.05, **k)

def lebeziatnikov(x, y, s=1.0, flip=1, **k):         # thin, fair, silly progressive: a pale coat
    k.setdefault("coat", "#8a8a7c")
    return man(x, y, s, flip, hair="#d4b878", style="short", wide=.8, tall=1.0, **k)

def officer(x, y, s=1.0, flip=1, **k):               # a police officer: dark-green uniform, big moustache
    k.setdefault("coat", "#2e3a34")
    return man(x, y, s, flip, hair="#3a2a20", style="short", moust="#3a2a20", wide=1.1, **k)

def polenka(x, y, s=1.0, flip=1, **k):               # the eldest Marmeladov girl (10), the younger boy Kolya, little Lida: child(): use polenka(), kolya(), lida()
    k.setdefault("col", "#8a7a8a")
    return child(x, y, s * 1.1, flip, hair="#cfae72", **{a: b for a, b in k.items() if a in ("col", "arm")})

def kolya(x, y, s=1.0, flip=1, **k):
    k.setdefault("col", "#7a7a64")
    return child(x, y, s * .95, flip, hair="#a8885a", **{a: b for a, b in k.items() if a in ("col", "arm")})

def lida(x, y, s=1.0, flip=1, **k):
    k.setdefault("col", "#9a7a7a")
    return child(x, y, s * .85, flip, hair="#cfae72", **{a: b for a, b in k.items() if a in ("col", "arm")})

def peasant(x, y, s=1.0, flip=1, **k):               # a muzhik: grey zipun, beard
    k.setdefault("coat", "#6a6050")
    return man(x, y, s, flip, hair="#5a4a38", style="short", beard=("#5a4a38", 56), wide=1.02, **k)

def clerk(x, y, s=1.0, flip=1, **k):                 # any clerk or gentleman: dark frock coat
    k.setdefault("coat", "#303040")
    return man(x, y, s, flip, hair="#3a2a20", style="short", moust="#3a2a20", **k)

def lady(x, y, s=1.0, flip=1, **k):                  # any other woman of the town
    k.setdefault("dress", "#6a4a62")
    return woman(x, y, s, flip, hair="#4a3a30", style="bun", **k)

def convict(x, y, s=1.0, flip=1, **k):               # a convict in Siberia: grey coat, shaved head
    k.setdefault("coat", "#6a6a68")
    return man(x, y, s, flip, hair="#6a6a68", style="bald", **k)
