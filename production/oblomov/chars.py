#!/usr/bin/env python3
"""Recurring cast of Oblomov, drawn with artlib: use these (never re-invent them) so the same person looks the same in every picture.
Every function: name(x, y, s=1.0, flip=1, **k) with (x, y) = the feet; s = scale (1.0 = about 280 px tall; 1.3-2.2 for people in a 1600x900 picture); flip=-1 faces left; k = the artlib options (sit, seat, arm, arm2, tilt, coat/dress, ...)."""
from artlib import *

def oblomov(x, y, s=1.0, flip=1, **k):       # Ilya Ilyich: 32, soft, plump, pale, dark-brown hair, in his wide Persian dressing-gown (faded wine-red); no tie, soft slippers
    k.setdefault("coat", "#7a3a3e"); k.setdefault("trousers", "#6a4a48")
    return man(x, y, s * .99, flip, hair="#3a2a22", style="short", wide=1.22, tall=.96, **k)

def oblomov_town(x, y, s=1.0, flip=1, **k):  # the same, dressed to go out: dark green frock coat (Parts II-III, walks with Olga)
    k.setdefault("coat", "#2c3a34"); k.setdefault("trousers", "#26262e")
    return man(x, y, s * .99, flip, hair="#3a2a22", style="short", wide=1.15, tall=.96, **k)

def oblomov_late(x, y, s=1.0, flip=1, **k):  # Part IV: heavier, thinning hair, the quilted old dressing-gown (faded olive-brown), a skullcap feel
    k.setdefault("coat", "#6a5a3a"); k.setdefault("trousers", "#5a4a3a")
    return man(x, y, s * 1.0, flip, hair="#6a5a50", style="bald", wide=1.4, tall=.95, **k)

def zakhar(x, y, s=1.0, flip=1, **k):        # the old valet: over 50, bald crown, grey side-whiskers, a worn dark-grey livery frock coat with a hole at the elbow, heavy and slow
    k.setdefault("coat", "#4a4c4a"); k.setdefault("trousers", "#34322e")
    return man(x, y, s, flip, hair="#a8a8a0", style="bald", moust="#a8a8a0", beard=("#a8a8a0", 22), wide=1.15, **k)

def stolz(x, y, s=1.0, flip=1, **k):         # Andrei Ivanovich Stolz: lean, athletic, fair short hair, clean-shaven, a trim dark-brown travelling coat
    k.setdefault("coat", "#3a3a46"); k.setdefault("trousers", "#2a2a32")
    return man(x, y, s * 1.01, flip, hair="#c8a860", style="short", wide=.9, tall=1.05, **k)

def olga(x, y, s=1.0, flip=1, **k):          # Olga Sergeevna Ilyinskaya: 20, slim and straight, dark ash-brown hair in a bun, grey eyes; a simple pale dress (white or grey-lilac)
    k.setdefault("dress", "#c8c4d8")
    return woman(x, y, s * 1.0, flip, hair="#5a4a42", style="bun", wide=.92, **k)

def olga_married(x, y, s=1.0, flip=1, **k):  # Part IV: Olga Stolz, a rich dark-blue silk dress, hair smooth, calm
    k.setdefault("dress", "#3a4a7a")
    return woman(x, y, s * 1.02, flip, hair="#5a4a42", style="bun", wide=1.0, **k)

def agafya(x, y, s=1.0, flip=1, **k):        # Agafya Matveevna Pshenitsyna: 30, round, rosy, plump, light-brown hair under a white kerchief feel, a plain brown-grey housedress with an apron collar
    k.setdefault("dress", "#8a6a58")
    return woman(x, y, s * .97, flip, hair="#9a7a54", style="scarf", wide=1.25, collar="#f2ede0", **k)

def tarantiev(x, y, s=1.0, flip=1, **k):     # Mikhei Andreevich Tarantiev: huge, swarthy, shaggy black hair, loud and rough; an untidy brown frock coat
    k.setdefault("coat", "#5a4430"); k.setdefault("trousers", "#2e2a28")
    return man(x, y, s * 1.02, flip, hair="#17141a", style="short", moust="#17141a", wide=1.35, tall=1.02, **k)

def alexeyev(x, y, s=1.0, flip=1, **k):      # Alexeyev: indefinite, colourless, small, a pale grey-brown coat, always bowing slightly
    k.setdefault("coat", "#8a8478"); k.setdefault("trousers", "#4a463e")
    return man(x, y, s * .93, flip, hair="#7a6a56", style="short", wide=.85, tall=.96, **k)

def volkov(x, y, s=1.0, flip=1, **k):        # Volkov: young dandy, ruddy, pomaded black hair, a bright blue-black fashionable coat and light trousers
    k.setdefault("coat", "#26304a"); k.setdefault("trousers", "#c8c0aa")
    return man(x, y, s, flip, hair="#17141a", style="short", moust="#17141a", wide=.95, tall=1.03, **k)

def sudbinsky(x, y, s=1.0, flip=1, **k):     # Sudbinsky: a senior official, plump, neat, sandy whiskers, a dark official frock coat with a star-less button row
    k.setdefault("coat", "#2a2a34")
    return man(x, y, s, flip, hair="#a08850", style="short", moust="#a08850", wide=1.1, **k)

def penkin(x, y, s=1.0, flip=1, **k):        # Penkin, the writer: thin, pale, long hair, a worn dark-purple coat, ink-minded
    k.setdefault("coat", "#3a3048")
    return man(x, y, s * .96, flip, hair="#3a2e2a", style="long", wide=.8, tall=1.02, **k)

def ivan_matveich(x, y, s=1.0, flip=1, **k): # Ivan Matveich Mukhoyarov: Agafya's brother, an official, thin, sallow, black hair and sideburns, a shiny black coat
    k.setdefault("coat", "#1e1e24")
    return man(x, y, s, flip, hair="#14121a", style="short", moust="#14121a", wide=.88, **k)

def anisya(x, y, s=1.0, flip=1, **k):        # Anisya, Zakhar's wife, the cook: thin, sharp, a dark-brown dress and a kerchief
    k.setdefault("dress", "#5a4a3a")
    return woman(x, y, s * .96, flip, hair="#6a5a4a", style="scarf", wide=.9, **k)

def aunt(x, y, s=1.0, flip=1, **k):          # Olga's aunt, Marya Mikhailovna: elderly, stately, grey hair, a dark lilac gown and lace collar
    k.setdefault("dress", "#5a4a6a")
    return woman(x, y, s * .98, flip, hair="#b8b4b0", style="bun", wide=1.1, collar="#f4efe4", **k)

def vanya(x, y, s=1.0, flip=1, **k):         # Vanya (Andryusha), Agafya's little boy, or Oblomov's son Andrei: a boy in a white shirt and dark trousers
    k.setdefault("coat", "#d8d2c4"); k.setdefault("trousers", "#3a3a40")
    return man(x, y, s * .55, flip, hair="#9a7a54", style="short", wide=.8, tall=.9, **k)

def doctor(x, y, s=1.0, flip=1, **k):        # the doctor: grey, serious, a black coat and white cravat
    k.setdefault("coat", "#1c1c22")
    return man(x, y, s, flip, hair="#a8a8a0", style="short", moust="#a8a8a0", wide=1.0, **k)
