#!/usr/bin/env python3
"""Recurring cast of The Life of Arseniev, drawn with artlib: use these (never re-invent them) so the same person looks the same in every picture.
Every function: name(x, y, s=1.0, flip=1, **k) with (x, y) = the feet; s = scale (1.0 = about 280 px tall; 1.6-2.4 for a close figure); flip=-1 faces left; k = the artlib options (sit, seat, arm, arm2, tilt, coat/dress, ...).
Heights are set by the scale and the factory: grown people use s about 1.3-2.2 in a 1600x900 picture; children use child() or s*0.62."""
from artlib import *

def alexei_child(x, y, s=1.0, flip=1, **k):          # about 5-8: fair-brown hair, a red cotton shirt
    k.setdefault("col", "#b84a42")
    return child(x, y, s * 1.15, flip, hair="#7a5a3a", **{a: b for a, b in k.items() if a in ("col", "arm")})

def alexei_boy(x, y, s=1.0, flip=1, **k):            # gymnasium boy, 10-16: dark-grey uniform jacket, brown hair
    k.setdefault("coat", "#3a4048"); k.setdefault("trousers", "#2a2e34")
    return man(x, y, s * .72, flip, hair="#6a4a2c", style="short", wide=.8, tall=.9, **k)

def alexei_youth(x, y, s=1.0, flip=1, **k):          # 17-22: slim, brown hair, a faint moustache, a dark-brown jacket
    k.setdefault("coat", "#4a3a34")
    return man(x, y, s * .92, flip, hair="#6a4a2c", style="short", moust="#6a4a2c", wide=.86, tall=.98, **k)

def alexei_man(x, y, s=1.0, flip=1, **k):            # the narrator grown, 23+: dark coat, short brown hair, moustache
    k.setdefault("coat", "#2c2c38")
    return man(x, y, s, flip, hair="#5a3a24", style="short", moust="#5a3a24", wide=.92, tall=1.02, **k)

def father(x, y, s=1.0, flip=1, **k):                # Alexander Sergeyevich: tall, broad, handsome, dark moustache, a green country coat
    k.setdefault("coat", "#3c4a34")
    return man(x, y, s, flip, hair="#3a2a20", style="short", moust="#3a2a20", wide=1.12, tall=1.08, **k)

def mother(x, y, s=1.0, flip=1, **k):                # Anna Grigoryevna: slight, dark hair in a bun, a soft grey-violet dress
    k.setdefault("dress", "#7a6a86")
    return woman(x, y, s * .96, flip, hair="#3a2a2a", style="bun", wide=.95, **k)

def nikolai(x, y, s=1.0, flip=1, **k):               # elder brother: thin, dark, a small dark beard, a black student coat
    k.setdefault("coat", "#202026")
    return man(x, y, s, flip, hair="#2a2020", style="short", beard=("#2a2020", 44), wide=.84, tall=1.03, **k)

def georgy(x, y, s=1.0, flip=1, **k):                # brother: fair, sturdy, an open grey jacket
    k.setdefault("coat", "#5a5a52")
    return man(x, y, s * .96, flip, hair="#b89a5a", style="short", wide=1.05, **k)

def olga(x, y, s=1.0, flip=1, **k):                  # little sister: fair braids, a pale-pink dress
    k.setdefault("col", "#d8a8a8")
    return child(x, y, s * 1.1, flip, hair="#d4b070", **{a: b for a, b in k.items() if a in ("col", "arm")})

def baskakov(x, y, s=1.0, flip=1, **k):              # the tutor: lean, grey goatee, a worn grey frock coat
    k.setdefault("coat", "#5a5a5e")
    return man(x, y, s, flip, hair="#a8a8a0", style="short", beard=("#a8a8a0", 52), wide=.84, **k)

def lika(x, y, s=1.0, flip=1, **k):                  # Lika: young, light-brown hair worn long, a grey-blue dress, a white collar
    k.setdefault("dress", "#7a8aa4")
    return woman(x, y, s * .95, flip, hair="#9a7a54", style="long", wide=.92, **k)

def nurse(x, y, s=1.0, flip=1, **k):                 # old servant women: a head-scarf, brown dress
    k.setdefault("dress", "#6a4a3a")
    return woman(x, y, s, flip, hair="#6a5a50", style="scarf", wide=1.2, **k)

def peasant(x, y, s=1.0, flip=1, **k):               # a muzhik: grey zipun, beard
    k.setdefault("coat", "#6a6050")
    return man(x, y, s, flip, hair="#5a4a38", style="short", beard=("#5a4a38", 56), wide=1.02, **k)

def baba(x, y, s=1.0, flip=1, **k):                  # a village woman: red-brown skirt, a scarf
    k.setdefault("dress", "#8a4a3a")
    return woman(x, y, s, flip, hair="#6a5a50", style="scarf", wide=1.1, **k)

def priest(x, y, s=1.0, flip=1, **k):                # a priest: a black cassock, long hair and beard
    k.setdefault("coat", "#1e1e24")
    return man(x, y, s, flip, hair="#6a5a4a", style="long", beard=("#6a5a4a", 70), wide=1.12, **k)

def gentleman(x, y, s=1.0, flip=1, **k):             # any other gentleman: dark frock coat
    k.setdefault("coat", "#303040")
    return man(x, y, s, flip, hair="#3a2a20", style="short", moust="#3a2a20", **k)

def lady(x, y, s=1.0, flip=1, **k):                  # any other lady
    k.setdefault("dress", "#6a4a62")
    return woman(x, y, s, flip, hair="#4a3a30", style="bun", **k)
