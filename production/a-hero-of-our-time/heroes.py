#!/usr/bin/env python3
"""The people of A Hero of Our Time: one function per character, the same look in every picture. All take (x, y, s=1.0, flip=1, **man/woman options); (x, y) = the feet.
Faces look right when flip=1; flip=-1 mirrors the figure. Extra options: sit=True with seat="#colour", arm=[(dx,dy),(dx,dy)] (elbow, hand), hat=, cloak="#colour"."""
from artlib import *


def pechorin(x, y, s=1.0, flip=1, **k):
    """About 25-30, slender, pale, fair hair, dark moustache: a dark-blue officer's frock-coat (or a black Circassian coat with hat='papakha' and cloak)."""
    k.setdefault("coat", "#2f3850")
    k.setdefault("trousers", "#1d2030")
    return man(x, y, s * 1.02, flip, hair="#b79a5e", style="short", moust="#3a2a1c", wide=.86, tall=1.06, **k)


def maxim(x, y, s=1.0, flip=1, **k):
    """About fifty, stocky, grey moustache, weathered; an old plain officer's coat without epaulettes, often a papakha."""
    k.setdefault("coat", "#59593e")
    k.setdefault("trousers", "#2a2a24")
    k.setdefault("hat", "papakha")
    return man(x, y, s * .98, flip, hair="#a8a8a0", style="short", moust="#b6b6ae", wide=1.18, tall=.94, **k)


def narrator(x, y, s=1.0, flip=1, **k):
    """The young travelling officer-writer: brown travelling coat, forage cap or bare head, no moustache."""
    k.setdefault("coat", "#6a5642")
    k.setdefault("trousers", "#2a2420")
    return man(x, y, s, flip, hair="#4a3624", style="short", wide=.95, **k)


def bela(x, y, s=1.0, flip=1, **k):
    """A young Circassian princess: long black hair in plaits, a long plum-and-gold gown with a bright sash."""
    k.setdefault("dress", "#7a3c78")
    return woman(x, y, s * .92, flip, hair="#15101a", style="long", collar="#e8c46a", **k)


def kazbich(x, y, s=1.0, flip=1, **k):
    """A lean, dark, hawk-nosed mountaineer: black cherkeska with silver cartridge-holders, papakha, mail shirt under it."""
    k.setdefault("coat", "#2c2420")
    k.setdefault("trousers", "#1c1816")
    k.setdefault("hat", "papakha")
    return man(x, y, s * 1.02, flip, hair="#16121a", style="short", beard=("#1d1612", 44), wide=.95, tall=1.04, **k)


def azamat(x, y, s=1.0, flip=1, **k):
    """A fifteen-year-old Circassian boy, quick and handsome: a pale-brown cherkeska, a papakha."""
    k.setdefault("coat", "#a07c4c")
    k.setdefault("trousers", "#3a2e22")
    k.setdefault("hat", "papakha")
    return man(x, y, s * .76, flip, hair="#2a1c14", style="short", wide=.78, **k)


def old_prince(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#4a4a52")
    k.setdefault("hat", "papakha")
    return man(x, y, s, flip, hair="#d8d8d0", style="short", beard=("#d0d0c8", 62), wide=1.05, **k)


def grushnitsky(x, y, s=1.0, flip=1, **k):
    """A cadet (junker) of the Caucasus army: a thick grey soldier's greatcoat worn like a hero, curly dark hair, a heavy ring, a small black moustache."""
    k.setdefault("coat", "#7d7e82")
    k.setdefault("trousers", "#2e2e34")
    return man(x, y, s * 1.03, flip, hair="#2a1c18", style="short", moust="#2a1c18", wide=1.08, tall=1.03, **k)


def werner(x, y, s=1.0, flip=1, **k):
    """Doctor Werner: small, thin, crooked, ugly and clever; black hair, a dark frock-coat, a bit lame."""
    k.setdefault("coat", "#232830")
    k.setdefault("trousers", "#1a1c22")
    return man(x, y, s * .88, flip, hair="#141018", style="short", wide=.78, tilt=3, **k)


def mary(x, y, s=1.0, flip=1, **k):
    """Princess Mary: about seventeen, slender, a dark-haired girl with a pale face, light summer dresses, often a straw hat."""
    k.setdefault("dress", "#e3d9e4")
    return woman(x, y, s * .96, flip, hair="#241a1c", style="bun", **k)


def ligovskaya(x, y, s=1.0, flip=1, **k):
    """Her mother: a stout, talkative lady of forty-five in a dark plum gown and a lace cap."""
    k.setdefault("dress", "#4b3a5a")
    return woman(x, y, s * 1.0, flip, hair="#5a4a48", style="bun", wide=1.3, hat="kerchief", **k)


def vera(x, y, s=1.0, flip=1, **k):
    """Vera: about thirty, tall and thin, pale, dark hair, a small mole on the cheek; a soft blue-grey dress."""
    k.setdefault("dress", "#8a9ab4")
    return woman(x, y, s * 1.04, flip, hair="#2a1e1c", style="bun", **k)


def vera_husband(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#3a3a34")
    return man(x, y, s, flip, hair="#7a6a5a", style="bald", wide=.9, **k)


def vulich(x, y, s=1.0, flip=1, **k):
    """Lieutenant Vulich: a tall Serbian-born officer, black hair, pale, an Eastern face; a dark officer's frock-coat."""
    k.setdefault("coat", "#37303f")
    return man(x, y, s * 1.04, flip, hair="#100c14", style="short", moust="#100c14", wide=.9, tall=1.08, **k)


def dragoon(x, y, s=1.0, flip=1, **k):
    """The dragoon captain: huge, red-moustached, bluff; a green dragoon coat."""
    k.setdefault("coat", "#3f5e3c")
    return man(x, y, s * 1.04, flip, hair="#b86a2c", style="short", moust="#b86a2c", wide=1.32, **k)


def yanko(x, y, s=1.0, flip=1, **k):
    """The smuggler: a dark, broad man in a sailor's shirt and baggy trousers, a sheepskin hat (Tatar/Greek look)."""
    k.setdefault("coat", "#e0d8c4")
    k.setdefault("trousers", "#3a342c")
    k.setdefault("hat", "papakha")
    return man(x, y, s * 1.02, flip, hair="#1a1410", style="short", moust="#1a1410", wide=1.05, **k)


def undine(x, y, s=1.0, flip=1, **k):
    """The smuggler girl, about eighteen: slim, loose long chestnut hair, a pale-grey shift and a bright kerchief at the neck, bare feet; wild and graceful."""
    k.setdefault("dress", "#cfcfc8")
    return woman(x, y, s * .94, flip, hair="#7a4a2c", style="long", collar="#c0503c", **k)


def blind_boy(x, y, s=1.0, flip=1, **k):
    """A blind boy of about fourteen with white, sightless eyes, a ragged brown shirt."""
    k.setdefault("coat", "#7a5a3a")
    k.setdefault("trousers", "#4a3a2a")
    return man(x, y, s * .64, flip, hair="#3a2a1c", style="short", wide=.7, **k)


def old_woman(x, y, s=1.0, flip=1, **k):
    k.setdefault("dress", "#5a4a3a")
    return woman(x, y, s * .9, flip, hair="#bcbcb4", style="scarf", wide=1.0, **k)


def cossack(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#3a4a64")
    k.setdefault("trousers", "#2a2e44")
    k.setdefault("hat", "papakha")
    return man(x, y, s, flip, hair="#4a3624", style="short", moust="#4a3624", **k)


def soldier(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#6a6a60")
    k.setdefault("hat", "cap")
    return man(x, y, s, flip, hair="#4a3a2a", style="short", moust="#3a2a1c", **k)


def servant(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#5a4a3a")
    return man(x, y, s, flip, hair="#4a3a2a", style="short", **k)
