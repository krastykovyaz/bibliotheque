#!/usr/bin/env python3
"""Recurring cast of The Idiot, drawn with artlib: use these (never re-invent them) so the same person looks the same in every picture.
Every function: name(x, y, s=1.0, flip=1, **k) with (x, y) = the feet; s = scale (1.0 = about 280 px tall; 1.3-2.2 for people in a 1600x900 picture); flip=-1 faces left; k = the artlib options (sit, seat, arm, arm2, tilt, coat/dress, ...)."""
from artlib import *

def myshkin(x, y, s=1.0, flip=1, **k):       # Prince Lev Nikolaevich: young, slim, very fair hair, a thin pointed fair beard; a wide dark-grey sleeveless mantle with a cape (his Swiss travelling cloak); later a plain dark frock coat
    k.setdefault("coat", "#6a6e7c")
    return man(x, y, s, flip, hair="#d8c27a", style="short", beard=("#d8c27a", 40), wide=.88, tall=1.02, **k)

def myshkin_town(x, y, s=1.0, flip=1, **k):  # the same, in a dark frock coat (after the first days)
    k.setdefault("coat", "#2c2e3c")
    return man(x, y, s, flip, hair="#d8c27a", style="short", beard=("#d8c27a", 40), wide=.88, tall=1.02, **k)

def rogozhin(x, y, s=1.0, flip=1, **k):      # Parfen Semenovich: thick-set, black curling hair, small fiery eyes; a heavy dark fur-trimmed overcoat
    k.setdefault("coat", "#3a2c28")
    return man(x, y, s * .98, flip, hair="#1c1618", style="short", wide=1.12, tall=.98, **k)

def nastasya(x, y, s=1.0, flip=1, **k):      # Nastasya Filippovna: tall, very pale, black hair worn up, a dark wine or black silk dress
    k.setdefault("dress", "#3a1e34")
    return woman(x, y, s * 1.02, flip, hair="#17121a", style="bun", wide=1.0, **k)

def aglaya(x, y, s=1.0, flip=1, **k):        # Aglaya Epanchina: young, proud, light-brown hair, a pale-blue or white summer dress
    k.setdefault("dress", "#a8bcd2")
    return woman(x, y, s * 1.0, flip, hair="#9a7a54", style="long", wide=.95, **k)

def alexandra(x, y, s=1.0, flip=1, **k):     # her elder sister: a soft green dress, fair hair in a bun
    k.setdefault("dress", "#7a9a7e")
    return woman(x, y, s * .98, flip, hair="#c8a460", style="bun", wide=.98, **k)

def adelaida(x, y, s=1.0, flip=1, **k):      # the middle sister: a rose dress, brown hair in a bun
    k.setdefault("dress", "#c08a98")
    return woman(x, y, s * .98, flip, hair="#6a4a34", style="bun", wide=.98, **k)

def lizaveta(x, y, s=1.0, flip=1, **k):      # Lizaveta Prokofyevna, the General's wife: stout, dark hair in a bun, a heavy plum dress
    k.setdefault("dress", "#5a2e48")
    return woman(x, y, s * .96, flip, hair="#4a3a34", style="bun", wide=1.3, **k)

def epanchin(x, y, s=1.0, flip=1, **k):      # General Ivan Fyodorovich Epanchin: stout, grey whiskers, a dark general's frock coat
    k.setdefault("coat", "#2a2c3a")
    return man(x, y, s, flip, hair="#a8a8a0", style="short", moust="#a8a8a0", wide=1.3, tall=.98, chain=True, **k)

def ganya(x, y, s=1.0, flip=1, **k):         # Gavril Ardalionovich Ivolgin: young, handsome, fair hair, a trim dark coat
    k.setdefault("coat", "#34364a")
    return man(x, y, s, flip, hair="#c8aa66", style="short", wide=.92, tall=1.03, **k)

def varya(x, y, s=1.0, flip=1, **k):         # his sister Varvara Ardalionovna: dark hair, a plain grey-blue dress
    k.setdefault("dress", "#6a7690")
    return woman(x, y, s * .97, flip, hair="#2e2220", style="bun", wide=.95, **k)

def nina(x, y, s=1.0, flip=1, **k):          # their mother Nina Alexandrovna: thin, grey-brown hair, a faded brown dress
    k.setdefault("dress", "#6a5a4e")
    return woman(x, y, s * .94, flip, hair="#7a6a5e", style="bun", wide=.9, **k)

def ivolgin(x, y, s=1.0, flip=1, **k):       # General Ardalion Alexandrovich Ivolgin: old, red-faced, dyed black whiskers, a shabby military frock coat
    k.setdefault("coat", "#3c3a46")
    return man(x, y, s, flip, hair="#201a1c", style="short", moust="#201a1c", wide=1.15, **k)

def kolya(x, y, s=1.0, flip=1, **k):         # Kolya Ivolgin: a schoolboy of 13, brown hair, a grey student jacket
    k.setdefault("coat", "#5a5e6a"); k.setdefault("trousers", "#2a2a34")
    return man(x, y, s * .7, flip, hair="#6a4a30", style="short", wide=.8, tall=.9, **k)

def lebedev(x, y, s=1.0, flip=1, **k):       # Lukian Timofeevich Lebedev: small, thin, bald with a few grey hairs, a shabby brown coat; he fusses and bows
    k.setdefault("coat", "#6a5440")
    return man(x, y, s * .92, flip, hair="#8a8680", style="bald", wide=.86, tall=.96, **k)

def ippolit(x, y, s=1.0, flip=1, **k):       # Ippolit Terentiev: a wasted, very pale youth of 17, hollow cheeks, dark hair, a thin dark coat
    k.setdefault("coat", "#3a3a44")
    return man(x, y, s * .9, flip, hair="#2e2622", style="short", wide=.74, tall=1.0, **k)

def ferdyshchenko(x, y, s=1.0, flip=1, **k): # Ferdyshchenko: thick, red-faced buffoon, curly brown hair, a loud checked waistcoat feel (brown-green coat)
    k.setdefault("coat", "#5a5030")
    return man(x, y, s, flip, hair="#5a3a28", style="short", moust="#5a3a28", wide=1.15, **k)

def totsky(x, y, s=1.0, flip=1, **k):        # Afanasy Ivanovich Totsky: elegant, grey, well-fed, a fine dark coat
    k.setdefault("coat", "#26262e")
    return man(x, y, s, flip, hair="#a0a09c", style="short", moust="#a0a09c", wide=1.0, **k)

def evgeny(x, y, s=1.0, flip=1, **k):        # Evgeny Pavlovich Radomsky: tall, elegant, fair, a light grey frock coat
    k.setdefault("coat", "#7a7a86")
    return man(x, y, s, flip, hair="#b89a5e", style="short", moust="#b89a5e", wide=.95, tall=1.08, **k)

def prince_s(x, y, s=1.0, flip=1, **k):      # Prince Shch., Adelaida's fiance: a quiet young gentleman in a dark coat
    k.setdefault("coat", "#34384a")
    return man(x, y, s, flip, hair="#3a2a20", style="short", moust="#3a2a20", **k)

def burdovsky(x, y, s=1.0, flip=1, **k):     # the 'son of Pavlishchev', an ill-dressed young man in a cheap grey coat
    k.setdefault("coat", "#6a6a68")
    return man(x, y, s * .96, flip, hair="#4a4034", style="short", wide=.9, **k)

def keller(x, y, s=1.0, flip=1, **k):        # Keller, retired lieutenant, a boxer: broad, moustached, a loud checked coat
    k.setdefault("coat", "#6a3a30")
    return man(x, y, s, flip, hair="#2a2220", style="short", moust="#2a2220", wide=1.25, **k)

def servant(x, y, s=1.0, flip=1, **k):       # a footman or servant: a dark livery coat
    k.setdefault("coat", "#262a3a")
    return man(x, y, s, flip, hair="#4a3a2e", style="short", wide=.95, **k)

def gentleman(x, y, s=1.0, flip=1, **k):     # any other gentleman
    k.setdefault("coat", "#303040")
    return man(x, y, s, flip, hair="#3a2a20", style="short", moust="#3a2a20", **k)

def lady(x, y, s=1.0, flip=1, **k):          # any other lady
    k.setdefault("dress", "#6a4a62")
    return woman(x, y, s, flip, hair="#4a3a30", style="bun", **k)

def peasant(x, y, s=1.0, flip=1, **k):       # a muzhik, a cabman
    k.setdefault("coat", "#6a6050")
    return man(x, y, s, flip, hair="#5a4a38", style="short", beard=("#5a4a38", 56), wide=1.02, **k)
