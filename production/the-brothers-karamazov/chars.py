#!/usr/bin/env python3
"""Recurring cast of The Brothers Karamazov, drawn with artlib: use these (never re-invent them) so the same person looks the same in every picture.
Every function: name(x, y, s=1.0, flip=1, **k) with (x, y) = the feet; s = scale (1.0 = about 280 px tall; 1.3-2.2 for people in a 1600x900 picture); flip=-1 faces left; k = the artlib options (sit, seat, arm, arm2, tilt, coat/dress, ...)."""
from artlib import *

def fyodor(x, y, s=1.0, flip=1, **k):        # Fyodor Pavlovitch: old, flabby, sensual; thin hair with long locks at the temples, a long red nose, a dingy dressing-gown or old frock coat
    k.setdefault("coat", "#5a3a34")
    return man(x, y, s * .96, flip, hair="#8a8478", style="long", moust="#8a8478", wide=1.2, tall=.97, **k)

def dmitri(x, y, s=1.0, flip=1, **k):        # Dmitri (Mitya): 28, tall, broad, dark hair, dark eyes, a dark double-breasted frock coat (a former officer)
    k.setdefault("coat", "#33343c")
    return man(x, y, s * 1.02, flip, hair="#2a2220", style="short", wide=1.15, tall=1.03, **k)

def ivan(x, y, s=1.0, flip=1, **k):          # Ivan: 24, slim, pale, serious, brown hair; a grey student-like frock coat, later a dark one
    k.setdefault("coat", "#4a4e5a")
    return man(x, y, s * 1.02, flip, hair="#4a3a2e", style="short", wide=.9, tall=1.04, **k)

def alyosha(x, y, s=1.0, flip=1, **k):       # Alyosha: 20, healthy, clear-eyed, light-brown hair; the black novice's cassock (later a plain jacket via coat=)
    k.setdefault("coat", "#1e1c22"); k.setdefault("trousers", "#1e1c22")
    return man(x, y, s * .99, flip, hair="#6a4c34", style="short", wide=.92, tall=1.0, **k)

def zosima(x, y, s=1.0, flip=1, **k):        # Elder Zosima: small, frail old monk, thin white beard, bald; a black cassock with the dark schema (a band on the chest)
    k.setdefault("coat", "#1a181e"); k.setdefault("trousers", "#1a181e")
    return man(x, y, s * .9, flip, hair="#d8d4cc", style="bald", beard=("#e4e0d8", 62), wide=.8, tall=.98, **k)

def smerdyakov(x, y, s=1.0, flip=1, **k):    # Smerdyakov: slim, pale, sallow, hair combed forward; a dark servant's coat, or a cook's white apron
    k.setdefault("coat", "#3a3a42")
    return man(x, y, s * .98, flip, hair="#2a2420", style="short", wide=.85, tall=1.0, **k)

def grushenka(x, y, s=1.0, flip=1, **k):     # Agrafena Alexandrovna: 22, full-figured, fair, rosy, soft-eyed; a black silk dress with a black shawl, later a plain dark dress
    k.setdefault("dress", "#25222c")
    return woman(x, y, s * 1.0, flip, hair="#a88660", style="bun", wide=1.12, **k)

def katerina(x, y, s=1.0, flip=1, **k):      # Katerina Ivanovna: tall, proud, pale, black hair; a dark green or black dress
    k.setdefault("dress", "#2c3e3a")
    return woman(x, y, s * 1.04, flip, hair="#17121a", style="bun", wide=1.0, **k)

def lise(x, y, s=1.0, flip=1, **k):          # Lise Khokhlakova: 14, small, thin, dark hair; a light dress (she is often shown seated, in a chair)
    k.setdefault("dress", "#d8c8d4")
    return woman(x, y, s * .8, flip, hair="#3a2a24", style="long", wide=.8, **k)

def khokhlakova(x, y, s=1.0, flip=1, **k):   # Madame Khokhlakova: young still, fussy, fashionable; a pale-lilac dress
    k.setdefault("dress", "#a894b4")
    return woman(x, y, s * .97, flip, hair="#6a5040", style="bun", wide=1.02, **k)

def miusov(x, y, s=1.0, flip=1, **k):        # Pyotr Alexandrovitch Miusov: elegant, grey, a fine dark coat, with a pointed grey beard
    k.setdefault("coat", "#26262e")
    return man(x, y, s, flip, hair="#a8a8a2", style="short", beard=("#a8a8a2", 34), wide=.98, **k)

def ivan_miusov(x, y, s=1.0, flip=1, **k):   # alias
    return miusov(x, y, s, flip, **k)

def paissy(x, y, s=1.0, flip=1, **k):        # Father Paissy: tall, stern, a long grey beard; a black cassock and a high cap
    k.setdefault("coat", "#1a181e"); k.setdefault("trousers", "#1a181e")
    return man(x, y, s * 1.02, flip, hair="#8a8680", style="short", beard=("#8a8680", 52), wide=.96, tall=1.06, **k)

def ferapont(x, y, s=1.0, flip=1, **k):      # Father Ferapont: gaunt ascetic, white hair and beard, a rough brown peasant shirt tied with a rope
    k.setdefault("coat", "#6a5a48"); k.setdefault("trousers", "#6a5a48")
    return man(x, y, s * 1.0, flip, hair="#e0dcd4", style="short", beard=("#e0dcd4", 56), wide=.8, tall=1.04, **k)

def monk(x, y, s=1.0, flip=1, **k):          # any other monk or novice
    k.setdefault("coat", "#1e1c22"); k.setdefault("trousers", "#1e1c22")
    return man(x, y, s, flip, hair="#4a4036", style="short", beard=("#4a4036", 44), **k)

def rakitin(x, y, s=1.0, flip=1, **k):       # Rakitin: a seminarian, dark hair, a shrewd narrow face; a worn dark coat
    k.setdefault("coat", "#36363e")
    return man(x, y, s * .95, flip, hair="#2a2220", style="short", wide=.85, **k)

def kolya(x, y, s=1.0, flip=1, **k):         # Kolya Krasotkin: a schoolboy of 13, light-brown hair, a grey school coat
    k.setdefault("coat", "#5a5e6a"); k.setdefault("trousers", "#2a2a34")
    return man(x, y, s * .72, flip, hair="#7a5a3c", style="short", wide=.8, tall=.9, **k)

def ilyusha(x, y, s=1.0, flip=1, **k):       # Ilyusha Snegiryov: a sick boy of 9, thin and pale, in a worn blue-grey coat or in bed
    k.setdefault("col", "#6a7490")
    return child(x, y, s * 1.05, flip, hair="#4a3a2e", **k)

def boy(x, y, s=1.0, flip=1, **k):           # another schoolboy
    k.setdefault("col", "#5a6a7a")
    return child(x, y, s, flip, hair="#6a5a40", **k)

def snegiryov(x, y, s=1.0, flip=1, **k):     # Captain Snegiryov: thin, ragged, a little pointed beard, a worn summer coat
    k.setdefault("coat", "#5a5448")
    return man(x, y, s * .94, flip, hair="#6a5a48", style="short", beard=("#6a5a48", 30), wide=.82, **k)

def grigory(x, y, s=1.0, flip=1, **k):       # old Grigory Vassilyevitch: stocky servant, grey beard, a long dark peasant coat
    k.setdefault("coat", "#4a4036")
    return man(x, y, s * .98, flip, hair="#9a9690", style="short", beard=("#9a9690", 40), wide=1.1, **k)

def marfa(x, y, s=1.0, flip=1, **k):         # Marfa Ignatyevna: elderly servant woman, a headscarf and a plain dress
    k.setdefault("dress", "#5a4e48")
    return woman(x, y, s * .94, flip, hair="#7a7068", style="scarf", wide=1.1, **k)

def prosecutor(x, y, s=1.0, flip=1, **k):    # Ippolit Kirillovitch: a thin, sickly, pale man in a uniform frock coat
    k.setdefault("coat", "#2c3040")
    return man(x, y, s, flip, hair="#4a3a30", style="short", wide=.86, tall=1.04, **k)

def fetyukovich(x, y, s=1.0, flip=1, **k):   # the Petersburg lawyer: tall, lean, long, with a dark frock coat
    k.setdefault("coat", "#202028")
    return man(x, y, s, flip, hair="#2a2a2e", style="short", wide=.88, tall=1.08, **k)

def judge(x, y, s=1.0, flip=1, **k):         # the presiding judge: a uniform with a chain
    k.setdefault("coat", "#2a2e3a")
    return man(x, y, s, flip, hair="#7a7870", style="short", moust="#7a7870", chain=True, **k)

def official(x, y, s=1.0, flip=1, **k):      # a district official or officer (Perkhotin, Nikolai Parfenovitch, the police officer)
    k.setdefault("coat", "#2e3244")
    return man(x, y, s, flip, hair="#4a3a2e", style="short", moust="#4a3a2e", **k)

def doctor(x, y, s=1.0, flip=1, **k):        # a doctor: a dark coat and grey whiskers
    k.setdefault("coat", "#26262c")
    return man(x, y, s, flip, hair="#a8a49c", style="short", beard=("#a8a49c", 30), **k)

def kalganov(x, y, s=1.0, flip=1, **k):      # Kalganov: a graceful young man in a light coat
    k.setdefault("coat", "#8a8a98")
    return man(x, y, s * .96, flip, hair="#7a5a3c", style="short", wide=.85, **k)

def trifon(x, y, s=1.0, flip=1, **k):        # Trifon Borisovitch, the innkeeper: broad, a beard, a long blue peasant coat
    k.setdefault("coat", "#44546a")
    return man(x, y, s, flip, hair="#4a3a2e", style="short", beard=("#4a3a2e", 40), wide=1.15, **k)

def maximov(x, y, s=1.0, flip=1, **k):       # Maximov: a small, bald, grey, shabby old landowner
    k.setdefault("coat", "#6a5e4c")
    return man(x, y, s * .86, flip, hair="#9a9690", style="bald", wide=.85, **k)

def polish_pan(x, y, s=1.0, flip=1, **k):    # the Polish officer, Grushenka's former lover: moustached, a fur-trimmed coat
    k.setdefault("coat", "#4a3a54")
    return man(x, y, s, flip, hair="#3a2e28", style="short", moust="#3a2e28", **k)

def servant(x, y, s=1.0, flip=1, **k):       # a servant or footman
    k.setdefault("coat", "#262a3a")
    return man(x, y, s, flip, hair="#4a3a2e", style="short", **k)

def gentleman(x, y, s=1.0, flip=1, **k):     # any other gentleman
    k.setdefault("coat", "#303040")
    return man(x, y, s, flip, hair="#3a2a20", style="short", moust="#3a2a20", **k)

def lady(x, y, s=1.0, flip=1, **k):          # any other lady
    k.setdefault("dress", "#6a4a62")
    return woman(x, y, s, flip, hair="#4a3a30", style="bun", **k)

def peasant(x, y, s=1.0, flip=1, **k):       # a muzhik, a driver
    k.setdefault("coat", "#6a6050")
    return man(x, y, s, flip, hair="#5a4a38", style="short", beard=("#5a4a38", 56), wide=1.02, **k)

def peasant_woman(x, y, s=1.0, flip=1, **k): # a woman of the people in a headscarf (the believing women, the "klikushi")
    k.setdefault("dress", "#7a5a48")
    return woman(x, y, s * .95, flip, hair="#a89a8a", style="scarf", **k)
