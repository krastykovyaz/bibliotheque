"""The recurring people of The Cossacks: always the same look. All take (x, y, s=1.0, flip=1, **man/woman kwargs), feet at (x, y), facing right unless flip=-1.
OLEN  Olenin: slim young Moscow gentleman, short dark hair, thin dark moustache; army-green cadet coat + cap (mode="army"), later a brown cherkeska + papakha (mode="cossack"), in the house "home" (shirt, no hat).
ERO   Uncle Eroshka: huge old hunter, white hair and wide white beard, patched dark-red ragged beshmet over an open shirt, bare grey chest, wide.
LUK   Lukashka: slim, handsome, black hair, thin black moustache, dark brown cherkeska with silver cartridge-cases (gazyrs), black papakha with a red crown, silver dagger belt.
MAR   Maryanka: tall, strong young woman, white kerchief, dark eyes/hair, pink-rose dress (the shirt) with a dark-blue beshmet-like vest.
UST   Ustenka: smaller, merry, red kerchief, yellow-ochre dress.
ULI   Mother Ulita: old, broad, grey-dark dress, grey kerchief.
ILY   Cornet Ilya Vasilyevich: stout, grey, blue-grey Cossack coat with silver trim, round moustache, cap.
BEL   Beletsky: slim worldly officer, light-brown curls, army coat dark blue-grey with a red collar, cap.
VAN   Vanyusha: round-faced young servant, fair hair, brown livery coat.
NAZ   Nazarka: young lad, plain brown coat, papakha.
COS   any other Cossack man: colour set by args.
GIRL  any Cossack woman or girl."""
from artlib import *

OLIVE, CHERK, PAPA = "#3b4a3c", "#3a2a22", "#241a14"


def OLEN(x, y, s=1.0, flip=1, mode="army", **k):
    if mode == "army":
        k.setdefault("coat", OLIVE); k.setdefault("hat", cap("#3b4a3c", "#b03a2a"))
    elif mode == "cossack":
        k.setdefault("coat", "#4a3a2c"); k.setdefault("hat", papakha("#2a2018")); k.setdefault("gaz", "#c9c2b0")
    else:
        k.setdefault("coat", "#d9d2c2")
    return man(x, y, s, flip, trousers="#26222a", hair="#2a1d16", style="short", moust="#2a1d16", tall=1.0, wide=.92, **k)


def ERO(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#7a3a30"); k.setdefault("shirt", "#d8cdb4")
    return man(x, y, s, flip, trousers="#3a3228", hair="#e4e0d6", style="short", beard=("#e4e0d6", 58), moust="#e4e0d6", wide=1.3, tall=1.05, **k)


def LUK(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", CHERK); k.setdefault("hat", papakha(PAPA, "#a62a2a")); k.setdefault("gaz", "#d4d0c4"); k.setdefault("sword", "#c9c2b0")
    return man(x, y, s, flip, trousers="#241c18", hair="#15100d", style="short", moust="#15100d", wide=.88, tall=1.02, **k)


def MAR(x, y, s=1.0, flip=1, **k):
    k.setdefault("dress", "#b8506c")
    return woman(x, y, s, flip, hair="#ece6d6", style="scarf", wide=1.05, **k)


def UST(x, y, s=1.0, flip=1, **k):
    k.setdefault("dress", "#c9923e")
    return woman(x, y, s * .96, flip, hair="#b03a3a", style="scarf", **k)


def ULI(x, y, s=1.0, flip=1, **k):
    k.setdefault("dress", "#4a3e52")
    return woman(x, y, s * .96, flip, hair="#9a9a90", style="scarf", wide=1.2, **k)


def ILY(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#4a5668"); k.setdefault("hat", cap("#4a5668", "#c9c2b0"))
    return man(x, y, s, flip, trousers="#26222a", hair="#9a9288", style="short", moust="#9a9288", wide=1.22, tall=.95, **k)


def BEL(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#3e4a5c"); k.setdefault("hat", cap("#3e4a5c", "#a62a2a"))
    return man(x, y, s, flip, trousers="#26222a", hair="#7a5a3a", style="short", moust="#7a5a3a", wide=.9, tall=1.0, **k)


def VAN(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#6a5a48")
    return man(x, y, s, flip, trousers="#3a3228", hair="#d8b068", style="short", wide=1.05, tall=.92, **k)


def NAZ(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#5a4a38"); k.setdefault("hat", papakha("#3a2e24"))
    return man(x, y, s * .94, flip, trousers="#2a221c", hair="#8a6a44", style="short", wide=.92, tall=.98, **k)


def COS(x, y, s=1.0, flip=1, coat="#4a3a2c", hat_col="#2a2018", hair="#3a2a1c", **k):
    k.setdefault("hat", papakha(hat_col)); k.setdefault("gaz", "#c9c2b0")
    return man(x, y, s, flip, coat=coat, trousers="#241c18", hair=hair, style="short", moust=hair, **k)


def GIRL(x, y, s=1.0, flip=1, dress="#7a4a8a", kerchief="#e9e1d0", **k):
    return woman(x, y, s, flip, dress=dress, hair=kerchief, style="scarf", **k)


def HORSE(x, y, s=1.0, flip=1, col="#6a3c24"):
    return horse(x, y, s, flip, col)
