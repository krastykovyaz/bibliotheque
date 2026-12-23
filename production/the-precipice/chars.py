#!/usr/bin/env python3
"""Recurring cast of The Precipice (Goncharov), drawn with artlib: use these so the same person looks the same in every picture.
Every function: name(x, y, s=1.0, flip=1, **k) with (x, y) = the feet; s = scale (1.0 = about 280 px tall; 1.3-2.2 for people in a 1600x900 picture); flip=-1 faces left; k = artlib options (sit, seat, arm, arm2, tilt, coat/dress, ...)."""
from artlib import *

def raisky(x, y, s=1.0, flip=1, **k):      # Boris Pavlovich Raisky: about 35, smooth black hair, pale mobile face, slim; a grey home overcoat or a dark frock coat
    k.setdefault("coat", "#5a5e6c")
    return man(x, y, s, flip, hair="#17121a", style="short", wide=.9, tall=1.02, **k)
def raisky_young(x, y, s=1.0, flip=1, **k):  # the same as a student/boy: light jacket
    k.setdefault("coat", "#6a6a78")
    return man(x, y, s * .85, flip, hair="#17121a", style="short", wide=.8, **k)
def vera(x, y, s=1.0, flip=1, **k):         # Vera Vasilievna: 23, tall, dark-brown hair in a bun, pale serious face, a dark plain dress (deep green or black)
    k.setdefault("dress", "#2f3a3a")
    return woman(x, y, s * 1.0, flip, hair="#2a1c18", style="bun", wide=.95, **k)
def marfinka(x, y, s=1.0, flip=1, **k):     # Marfa Vasilievna (Marfenka): 19, fair, rosy, a light summer dress (pale pink or white), hair in a plait/bun
    k.setdefault("dress", "#e8c8cc")
    return woman(x, y, s * .96, flip, hair="#d0aa66", style="bun", wide=.98, **k)
def tatiana(x, y, s=1.0, flip=1, **k):      # Tatiana Markovna Berezhkova ('Grandmother', Babushka): about 60, upright, grey hair under a white cap, a dark silk dress, a shawl, keys at the belt
    k.setdefault("dress", "#4a3a4e")
    return woman(x, y, s * .98, flip, hair="#b8b4b0", style="bun", wide=1.12, **k)
def mark(x, y, s=1.0, flip=1, **k):         # Mark Volokhov: tall, black hair, unshaven, wolfish; a worn dark student coat, no collar
    k.setdefault("coat", "#3c3630")
    return man(x, y, s, flip, hair="#1c1618", style="short", moust="#1c1618", wide=1.0, tall=1.06, **k)
def tushin(x, y, s=1.0, flip=1, **k):       # Nikolai Andreevich Tushin: broad, strong, fair short beard, a long grey-green coat, forester's boots
    k.setdefault("coat", "#6a705c")
    return man(x, y, s, flip, hair="#c8aa6a", style="short", beard=("#c8aa6a", 38), wide=1.2, tall=1.02, **k)
def kozlov(x, y, s=1.0, flip=1, **k):       # Leonti Kozlov: young teacher, thin, round-shouldered, untidy fair hair, a shabby brown coat
    k.setdefault("coat", "#6a5a48")
    return man(x, y, s * .96, flip, hair="#a08a60", style="short", wide=.86, **k)
def ulyana(x, y, s=1.0, flip=1, **k):       # Ulenka (Ulyana Andreevna), his wife: small, dark, quick, a bright cheap dress
    k.setdefault("dress", "#a05a4a")
    return woman(x, y, s * .92, flip, hair="#2a1e1c", style="bun", wide=.95, **k)
def polina(x, y, s=1.0, flip=1, **k):       # Polina Karpovna Kritskaya: faded coquette in her forties, ringlets, a too-bright dress with ribbons
    k.setdefault("dress", "#b8587a")
    return woman(x, y, s, flip, hair="#7a5a4a", style="long", wide=1.0, **k)
def tit(x, y, s=1.0, flip=1, **k):          # Tit Nikonych Vatutin: neat old gentleman, white hair, a blue old-fashioned frock coat, very polite
    k.setdefault("coat", "#3c4a6a")
    return man(x, y, s, flip, hair="#d8d6d0", style="short", wide=.95, **k)
def savely(x, y, s=1.0, flip=1, **k):       # Savely, the old house-serf: grey beard, a patched coat
    k.setdefault("coat", "#5a4e3e")
    return man(x, y, s, flip, hair="#8a867e", style="short", beard=("#8a867e", 46), wide=1.0, **k)
def yakob(x, y, s=1.0, flip=1, **k):        # Yakob, the footman: a dark livery coat, a white apron when serving
    k.setdefault("coat", "#3a3a40")
    return man(x, y, s, flip, hair="#4a3a2e", style="short", moust="#4a3a2e", **k)
def marina(x, y, s=1.0, flip=1, **k):       # Marina, the maid: a kerchief, a brown dress with a white apron
    k.setdefault("dress", "#7a5a4a")
    return woman(x, y, s * .96, flip, hair="#4a3a30", style="scarf", wide=1.0, **k)
def vikentev(x, y, s=1.0, flip=1, **k):     # Nikolai Vikentev: young, fair, cheerful gentleman, a light summer coat
    k.setdefault("coat", "#8a8a96")
    return man(x, y, s, flip, hair="#b89a5e", style="short", wide=.95, **k)
def sofia(x, y, s=1.0, flip=1, **k):        # Sofia Belovodova (St Petersburg): a cold marble beauty, fair hair, an elegant pale-grey or white gown
    k.setdefault("dress", "#c8ccd4")
    return woman(x, y, s * 1.02, flip, hair="#c0a070", style="bun", wide=1.05, **k)
def ayanov(x, y, s=1.0, flip=1, **k):       # Ivan Ivanovich Ayanov: a plump, neat official of 45
    k.setdefault("coat", "#34363e")
    return man(x, y, s, flip, hair="#6a5a4a", style="short", wide=1.15, **k)
def openkin(x, y, s=1.0, flip=1, **k):      # Opyonkin: a drunken, shabby old landowner, ragged frock coat
    k.setdefault("coat", "#5a4a40")
    return man(x, y, s, flip, hair="#8a8680", style="short", moust="#8a8680", wide=1.05, **k)
def nil(x, y, s=1.0, flip=1, **k):          # Nil Andreevich Tychkov: old retired official, bald, grey side hair, a sober dark frock coat
    k.setdefault("coat", "#3c3638")
    return man(x, y, s, flip, hair="#9a968e", style="bald", moust="#9a968e", wide=1.05, **k)
def egorka(x, y, s=1.0, flip=1, **k):       # Egorka, the house boy: a red shirt
    k.setdefault("coat", "#a04a3a")
    return man(x, y, s * .7, flip, hair="#6a4a30", style="short", wide=.8, **k)
def peasant(x, y, s=1.0, flip=1, **k):      # a muzhik: a plain coat, a beard
    k.setdefault("coat", "#6a6050")
    return man(x, y, s, flip, hair="#5a4a38", style="short", beard=("#5a4a38", 56), wide=1.02, **k)
def gentleman(x, y, s=1.0, flip=1, **k):    # any other gentleman
    k.setdefault("coat", "#303040")
    return man(x, y, s, flip, hair="#3a2a20", style="short", moust="#3a2a20", **k)
def lady(x, y, s=1.0, flip=1, **k):         # any other lady
    k.setdefault("dress", "#6a4a62")
    return woman(x, y, s, flip, hair="#4a3a30", style="bun", **k)
