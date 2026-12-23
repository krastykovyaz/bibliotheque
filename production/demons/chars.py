#!/usr/bin/env python3
"""Recurring cast of Demons, drawn with artlib: use these (never re-invent them) so the same person looks the same in every picture.
Every function: name(x, y, s=1.0, flip=1, **k) with (x, y) = the feet; s = scale (1.0 = about 280 px tall; 1.3-2.2 for a main figure in a 1600x900 picture); flip=-1 faces left;
k = the artlib options (sit, seat, arm, arm2, tilt, coat/dress, ...). One-off people: build them from artlib man()/woman()/child()."""
from artlib import *

def stepan(x, y, s=1.0, flip=1, **k):        # Stepan Trofimovitch Verhovensky, 53, the old liberal tutor: soft, plump, long grey hair, clean-shaven, a dark velvet jacket, white cravat
    k.setdefault("coat", "#3a2c46")
    return man(x, y, s, flip, hair="#b8b4ac", style="short", wide=1.05, **k)

def varvara(x, y, s=1.0, flip=1, **k):       # Varvara Petrovna Stavrogin, 50s, stately, dark hair going grey in a bun, a black dress, a yellow shawl
    k.setdefault("dress", "#26222c")
    return woman(x, y, s * 1.02, flip, hair="#4a4044", style="bun", wide=1.12, **k)

def stavrogin(x, y, s=1.0, flip=1, **k):     # Nikolay Vsyevolodovitch Stavrogin, 27: tall, pale, glossy black hair, a black frock coat, a fine white shirt
    k.setdefault("coat", "#1c1a22")
    return man(x, y, s * 1.04, flip, hair="#16121a", style="short", wide=.96, tall=1.06, **k)

def pyotr(x, y, s=1.0, flip=1, **k):         # Pyotr Stepanovitch Verhovensky, 27: small, quick, thin fair-brown hair, a smart checked-grey coat
    k.setdefault("coat", "#6a6670")
    return man(x, y, s * .9, flip, hair="#8a6a44", style="short", wide=.9, tall=.96, **k)

def shatov(x, y, s=1.0, flip=1, **k):        # Ivan Shatov, 27, ex-student: pale, gloomy, shaggy dark-flaxen hair, a thick untidy beard, a shabby brown coat
    k.setdefault("coat", "#4a3c30")
    return man(x, y, s, flip, hair="#6a5236", style="short", beard=("#6a5236", 50), wide=.94, **k)

def kirillov(x, y, s=1.0, flip=1, **k):      # Alexey Nilitch Kirillov, 27, engineer: slim, black hair, a small black moustache and beard, a plain dark coat
    k.setdefault("coat", "#2c2c34")
    return man(x, y, s, flip, hair="#1c1a1e", style="short", moust="#1c1a1e", beard=("#1c1a1e", 36), wide=.86, **k)

def liza(x, y, s=1.0, flip=1, **k):          # Lizaveta Nikolaevna Tushin, 22, beautiful, dark hair, a riding habit or a pale dress
    k.setdefault("dress", "#8a5a6a")
    return woman(x, y, s * .98, flip, hair="#2a1e22", style="long", wide=.92, **k)

def marya(x, y, s=1.0, flip=1, **k):         # Marya Timofyevna Lebyadkin, the lame woman: fair, thin, rouged cheeks, a white dress, a little round hat or scarf
    k.setdefault("dress", "#e8e2d6")
    return woman(x, y, s * .92, flip, hair="#b89a6a", style="bun", wide=.88, **k)

def lebyadkin(x, y, s=1.0, flip=1, **k):     # Captain Lebyadkin: heavy, red-faced, big dark moustache, a frayed black frock coat
    k.setdefault("coat", "#24202a")
    return man(x, y, s, flip, hair="#2a1e1a", style="short", moust="#2a1e1a", wide=1.12, **k)

def yulia(x, y, s=1.0, flip=1, **k):         # Yulia Mihailovna Von Lembke, the governor's wife, 40: fair, lively, a lilac dress
    k.setdefault("dress", "#8a78a8")
    return woman(x, y, s, flip, hair="#d4b070", style="bun", wide=1.0, **k)

def lembke(x, y, s=1.0, flip=1, **k):        # Andrey Antonovitch Von Lembke, the governor: fair, round, a dark-green uniform with a gold collar
    k.setdefault("coat", "#2c4638")
    return man(x, y, s * .96, flip, hair="#c8b078", style="short", moust="#c8b078", wide=1.05, **k)

def liputin(x, y, s=1.0, flip=1, **k):       # Liputin, a clerk, ~40: small, thin goatee, a grey coat
    k.setdefault("coat", "#5a5a60")
    return man(x, y, s * .94, flip, hair="#3a2e26", style="short", beard=("#3a2e26", 36), wide=.88, **k)

def virginsky(x, y, s=1.0, flip=1, **k):     # Virginsky, an earnest clerk: hair brushed up, a plain brown coat
    k.setdefault("coat", "#5a4a40")
    return man(x, y, s * .96, flip, hair="#4a3a2a", style="short", wide=.9, **k)

def mavriky(x, y, s=1.0, flip=1, **k):       # Mavriky Nikolaevitch, Liza's suitor: tall, broad, fair, a reserved grey coat
    k.setdefault("coat", "#4a5262")
    return man(x, y, s * 1.04, flip, hair="#c8a870", style="short", moust="#c8a870", wide=1.12, tall=1.08, **k)

def fedka(x, y, s=1.0, flip=1, **k):         # Fedka the convict, a runaway: lean, dark, a ragged sheepskin
    k.setdefault("coat", "#5a4636")
    return man(x, y, s, flip, hair="#1c1612", style="short", beard=("#1c1612", 30), wide=.9, **k)

def karmazinov(x, y, s=1.0, flip=1, **k):    # Karmazinov, the great writer, 55: dapper, grey side-whiskers, a smart dark coat
    k.setdefault("coat", "#3a3646")
    return man(x, y, s * .96, flip, hair="#a8a49c", style="short", beard=("#a8a49c", 30), wide=.92, **k)

def dasha(x, y, s=1.0, flip=1, **k):         # Darya Pavlovna Shatov (Dasha), Varvara's ward: quiet, brown hair, a plain grey-blue dress
    k.setdefault("dress", "#6a7a94")
    return woman(x, y, s * .96, flip, hair="#6a4a34", style="bun", wide=.9, **k)

def servant(x, y, s=1.0, flip=1, **k):       # a manservant: dark livery coat, white shirt front
    k.setdefault("coat", "#2c2a34")
    return man(x, y, s, flip, hair="#4a3a2a", style="short", wide=.95, **k)

def peasant(x, y, s=1.0, flip=1, **k):       # a muzhik: grey zipun, beard
    k.setdefault("coat", "#6a6050")
    return man(x, y, s, flip, hair="#5a4a38", style="short", beard=("#5a4a38", 56), wide=1.02, **k)

def baba(x, y, s=1.0, flip=1, **k):          # a village or town woman: red-brown skirt, a scarf
    k.setdefault("dress", "#8a4a3a")
    return woman(x, y, s, flip, hair="#5a4a40", style="scarf", wide=1.1, **k)
