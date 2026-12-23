#!/usr/bin/env python3
"""The people of The Sealed Angel: one function per character, the same look in every picture. All take (x, y, s=1.0, flip=1, **man/woman options); (x, y) = the feet.
Faces look right when flip=1; flip=-1 mirrors the figure. Extra options: sit=True with seat="#colour", arm=[(dx,dy),(dx,dy)] (elbow, hand), hat=, cloak="#colour"."""
from artlib import *


def mark(x, y, s=1.0, flip=1, **k):
    """Mark Aleksandrov, the young mason (storyteller as a young man): fair hair, beardless, a blue peasant shirt-coat, dark trousers."""
    k.setdefault("coat", "#3f5f8f"); k.setdefault("trousers", "#2a2622")
    return man(x, y, s * .98, flip, hair="#d8b060", style="short", wide=.95, **k)


def luka(x, y, s=1.0, flip=1, **k):
    """Luka Kirilov, head of the artel: tall, sturdy, long black-and-grey beard, a dark-red old-fashioned caftan, a black cap or bare head."""
    k.setdefault("coat", "#6a3430"); k.setdefault("trousers", "#242020")
    return man(x, y, s * 1.04, flip, hair="#2a2422", style="short", beard=("#35302e", 70), wide=1.12, tall=1.06, **k)


def mikhailitsa(x, y, s=1.0, flip=1, **k):
    """Mikhailitsa, Luka's wife: plump kindly peasant woman, an old sarafan in rust brown and a dark headscarf."""
    k.setdefault("dress", "#7a4a34"); k.setdefault("hat", "kerchief")
    return woman(x, y, s * .96, flip, hair="#6a5a4a", style="scarf", wide=1.25, collar="#ece4d2", **k)


def pimen(x, y, s=1.0, flip=1, **k):
    """Pimen Ivanov, the artel's bookkeeper: short, thin, curly-haired, ruddy, a town frock-coat in pale grey and a coloured waistcoat; sly."""
    k.setdefault("coat", "#8a8a84"); k.setdefault("trousers", "#3a3430"); k.setdefault("chain", True)
    return man(x, y, s * .9, flip, hair="#b86a34", style="short", moust="#a05a2c", wide=.82, tall=.92, **k)


def marai(x, y, s=1.0, flip=1, **k):
    """Old Marai (grandfather Marai), the artel's blacksmith-elder: huge, shaggy, white long beard, a black caftan, a shaved patch on the crown."""
    k.setdefault("coat", "#26232a"); k.setdefault("trousers", "#1e1c20")
    return man(x, y, s * 1.08, flip, hair="#e8e6e0", style="short", beard=("#ecebe6", 90), wide=1.3, tall=1.04, **k)


def pamva(x, y, s=1.0, flip=1, **k):
    """Pamva, a holy old wanderer: thin, long grey hair and beard, a worn dark monk's robe or sacking."""
    k.setdefault("coat", "#3a3633"); k.setdefault("trousers", "#2a2826")
    return man(x, y, s * .94, flip, hair="#b8b6b0", style="long", beard=("#c0beb8", 76), wide=.8, tall=.97, **k)


def levonty(x, y, s=1.0, flip=1, **k):
    """Levonty (Leva), a frail old man, bent: pale thin face, grey hair, a patched grey coat."""
    k.setdefault("coat", "#6a6a66"); k.setdefault("trousers", "#34322e")
    return man(x, y, s * .88, flip, hair="#cfcdc6", style="short", beard=("#d4d2cc", 40), wide=.8, tall=.9, tilt=6, **k)


def sevastyan(x, y, s=1.0, flip=1, **k):
    """Sevastyan, the strong dark-haired icon-painter with big hands: a plain brown work shirt, dark apron."""
    k.setdefault("coat", "#7a5a40"); k.setdefault("trousers", "#2a2420"); k.setdefault("apron", True)
    return man(x, y, s * 1.02, flip, hair="#241c18", style="short", beard=("#2a211c", 40), wide=1.25, tall=1.02, **k)


def yakov(x, y, s=1.0, flip=1, **k):
    """Yakov Yakovlevich, the English bridge engineer: a frock coat in dark green-grey, side whiskers, fair hair, a stiff collar."""
    k.setdefault("coat", "#3a4a44"); k.setdefault("trousers", "#26262a"); k.setdefault("chain", True)
    return man(x, y, s * 1.02, flip, hair="#c4a470", style="short", moust="#b8985c", wide=.95, tall=1.04, **k)


def english_lady(x, y, s=1.0, flip=1, **k):
    """The English lady: tall, thin, a grey travelling dress and a straw bonnet or small hat, fair-grey hair."""
    k.setdefault("dress", "#7a7e86"); k.setdefault("hat", "straw")
    return woman(x, y, s * 1.04, flip, hair="#c8b890", style="bun", wide=.85, collar="#f2ede0", **k)


def traveller(x, y, s=1.0, flip=1, **k):
    """The frame narrator: a gentleman in a big bearskin coat (dark brown fur), bare head, brown hair."""
    k.setdefault("coat", "#4a3426"); k.setdefault("trousers", "#2a2420")
    return man(x, y, s, flip, hair="#4a3624", style="short", moust="#3a2a1c", wide=1.2, **k)


def storyteller(x, y, s=1.0, flip=1, **k):
    """The red-haired storyteller as he is in the inn: small, red hair, a pointed beard, a plain grey-brown coat (Mark, older)."""
    k.setdefault("coat", "#6a5a48"); k.setdefault("trousers", "#2e2a24")
    return man(x, y, s * .84, flip, hair="#c0642c", style="short", beard=("#c46a30", 50), wide=.85, tall=.92, **k)


def innkeeper(x, y, s=1.0, flip=1, **k):
    """The surly innkeeper: heavy, big black beard, an old sheepskin and a red shirt."""
    k.setdefault("coat", "#8a6a44"); k.setdefault("trousers", "#2e2a26")
    return man(x, y, s * 1.04, flip, hair="#1c1816", style="short", beard=("#1e1a18", 78), wide=1.35, **k)


def mason(x, y, s=1.0, flip=1, **k):
    """Any other mason of the artel: a bearded peasant in a pale linen shirt (coat) and dark trousers; give coat=/hair= to tell several apart."""
    k.setdefault("coat", "#b8b0a0"); k.setdefault("trousers", "#34302c")
    k.setdefault("hair", "#5a4630")
    h = k.pop("hair")
    return man(x, y, s, flip, hair=h, style="short", beard=(h, 40), wide=1.05, **k)


def official(x, y, s=1.0, flip=1, **k):
    """A government official: a dark-green uniform coat with brass buttons, a cap with a band, a moustache."""
    k.setdefault("coat", "#2f4a3a"); k.setdefault("trousers", "#222428"); k.setdefault("hat", "cap")
    return man(x, y, s, flip, hair="#4a3a2c", style="short", moust="#3a2c20", wide=1.05, **k)


def gendarme(x, y, s=1.0, flip=1, **k):
    """A gendarme or soldier: a pale-blue/grey greatcoat, a shako-like cap, a sabre or rifle can be added by the painter."""
    k.setdefault("coat", "#6a7686"); k.setdefault("trousers", "#2a2c34"); k.setdefault("hat", "shako")
    return man(x, y, s, flip, hair="#3a2c20", style="short", moust="#3a2c20", **k)


def bishop(x, y, s=1.0, flip=1, **k):
    """The bishop: tall, grey beard, long black cassock under a gold-embroidered vestment and a mitre-like cap (painter adds the cap); kindly."""
    k.setdefault("coat", "#7a5a2a"); k.setdefault("trousers", "#2a2420")
    return man(x, y, s * 1.04, flip, hair="#cfcdc6", style="long", beard=("#d4d2cc", 66), wide=1.2, tall=1.04, **k)


def monk(x, y, s=1.0, flip=1, **k):
    """A monk: a plain black cassock and a soft black hat, a short beard."""
    k.setdefault("coat", "#1e1c22"); k.setdefault("trousers", "#1e1c22")
    return man(x, y, s, flip, hair="#3a2c22", style="short", beard=("#3a2c22", 44), **k)


def jewish_trader(x, y, s=1.0, flip=1, **k):
    """A small provincial trader (the town's Jewish merchants): a long dark coat, a small cap, a short dark beard; drawn with dignity, not caricature."""
    k.setdefault("coat", "#2c2a30"); k.setdefault("trousers", "#1e1c20")
    return man(x, y, s * .92, flip, hair="#2a2220", style="short", beard=("#2e2622", 46), wide=.9, tall=.95, **k)
