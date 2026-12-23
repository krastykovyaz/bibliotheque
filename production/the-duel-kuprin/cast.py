#!/usr/bin/env python3
"""The people of The Duel: the same person looks the same in every picture. Figures stand with their feet at (x, y), facing right (flip=-1 turns left); s = scale (1.0 = about 300 px tall).
Every function returns SVG text. Use: from cast import *  (it also exports artlib: rect, ell, circ, path, line, g, glow, vgrad, svg, room helpers ...).
Uniform of the regiment: dark green tunic and trousers, red-banded cap, officers' shoulder straps in gold; soldiers: grey-brown greatcoat or white summer blouse, belt, flat cap."""
import artlib
from artlib import *

GREEN, GREEN2, TROUS = "#34443a", "#2a372f", "#22292a"
COAT = "#6c6a5c"        # soldier's greatcoat
BLOUSE = "#d8d2bc"      # soldier's summer blouse
RED = "#9a2f32"


def cap(x, y, s=1.0, flip=1, tall=1.0, col=GREEN2, band=RED, soldier=False):
    """A peaked cap on a figure placed with man(x, y, s, flip, tall=tall): same x, y, s, flip, tall."""
    hx, hy = x + 6 * s * flip, y - 318 * tall * s
    k = s * flip
    b = path("M-26 -8 C-30 -32 -14 -42 4 -42 C22 -42 32 -30 28 -8 Z", col) + rect(-27, -10, 56, 10, band if not soldier else "#7a1e22") + path("M12 -4 L48 0 L12 6 Z", "#14100e")
    return f'<g transform="translate({hx:.0f} {hy:.0f}) scale({k:.3f} {s:.3f})">{b}</g>'


def specs(x, y, s=1.0, flip=1, tall=1.0):
    hx, hy = x + 6 * s * flip, y - 302 * tall * s
    k = s * flip
    b = circ(14, 2, 8, "none", 'stroke="#cfc9c0" stroke-width="2.5"') + line(6, 2, -6, 0, "#cfc9c0", 2)
    return f'<g transform="translate({hx:.0f} {hy:.0f}) scale({k:.3f} {s:.3f})">{b}</g>'


def _o(x, y, s, flip, k, **d):
    """An officer: the defaults d are overridden by the caller's keywords k; hat, coat, tall, wide ... may be given by the caller."""
    d.update(k)
    hair, hat = d.pop("hair"), d.pop("hat", True)
    coat, tall = d.pop("coat", GREEN), d.pop("tall", 1.0)
    out = man(x, y, s, flip, coat=coat, trousers=TROUS, hair=hair, tall=tall, **d)
    if hat:
        out += cap(x, y, s, flip, tall)
    return out


def romashov(x, y, s=1.0, flip=1, hat=True, **k):
    """Second lieutenant Yury Romashov: slight, young, thin, pale, brown hair, spectacles, a green tunic, a little stooped and shy."""
    k.setdefault("tall", .98)
    return _o(x, y, s, flip, k, hair="#6a4a30", hat=hat, wide=.85) + specs(x, y, s, flip, k.get("tall", .98))


def nazansky(x, y, s=1.0, flip=1, **k):
    """Vasily Nilych Nazansky: a ruined officer, thin, haggard, long black hair, pale, unshaven; a shabby grey civilian jacket or a shirt; no cap."""
    k.setdefault("coat", "#5a5a60")
    return man(x, y, s, flip, trousers="#2c2a30", hair="#201a1c", style="long", beard=("#3a3234", 26), wide=.8, tall=1.04, **k)


def shurochka(x, y, s=1.0, flip=1, **k):
    """Alexandra Petrovna Nikolaeva: slender, dark hair in a bun, pale oval face, large dark eyes; dress colour varies (default soft grey-blue)."""
    k.setdefault("dress", "#8d9bb4")
    return woman(x, y, s * .97, flip, hair="#241a18", style="bun", **k)


def nikolaev(x, y, s=1.0, flip=1, hat=False, **k):
    """Vladimir Yefimovich Nikolaev: tall, dry, dark, a neat black moustache, green tunic (a home jacket indoors)."""
    return _o(x, y, s, flip, k, hair="#1e1814", moust="#1e1814", tall=1.06, wide=.88, hat=hat)


def shulgovich(x, y, s=1.0, flip=1, hat=True, **k):
    """Colonel Shulgovich: heavy, red-faced, grey bristling moustache, a colonel's grey greatcoat or a green tunic."""
    k.setdefault("coat", "#5c5e5a")
    return _o(x, y, s, flip, k, hair="#b8b4aa", moust="#b8b4aa", wide=1.32, tall=.98, hat=hat)


def bek(x, y, s=1.0, flip=1, hat=True, **k):
    """Bek-Agamalov: small, sinewy, dark-faced, hooked nose, a small black moustache, the adjutant's tunic."""
    return _o(x, y, s * .94, flip, k, hair="#14100e", moust="#14100e", wide=.9, tall=.96, hat=hat)


def vetkin(x, y, s=1.0, flip=1, hat=True, **k):
    """Lieutenant Vetkin: young but early bald, fair moustache, stout and jolly."""
    return _o(x, y, s, flip, k, hair="#c8a870", moust="#c8a870", style="bald", wide=1.12, hat=hat)


def lbov(x, y, s=1.0, flip=1, hat=True, **k):
    """Ensign Lbov: young, slender, fair, clean-shaven, big lips."""
    return _o(x, y, s * .97, flip, k, hair="#d6b878", wide=.82, hat=hat)


def osadchy(x, y, s=1.0, flip=1, hat=True, **k):
    """Captain Osadchy: huge, broad, black beard and heavy brows, a deep chest."""
    return _o(x, y, s * 1.05, flip, k, hair="#16100e", beard=("#16100e", 40), wide=1.5, tall=1.07, hat=hat)


def sliva(x, y, s=1.0, flip=1, hat=True, **k):
    """Captain Sliva: stooped, heavy, brown drooping moustache, tired grey face."""
    return _o(x, y, s, flip, k, hair="#5a4632", moust="#5a4632", wide=1.18, tilt=0, hat=hat)


def archakovsky(x, y, s=1.0, flip=1, hat=True, **k):
    """Lieutenant Archakovsky: stocky, dark, cheerful, a Ukrainian moustache."""
    return _o(x, y, s * .95, flip, k, hair="#241a14", moust="#241a14", wide=1.15, hat=hat)


def bobetinsky(x, y, s=1.0, flip=1, hat=True, **k):
    return _o(x, y, s, flip, k, hair="#b08a50", moust="#b08a50", wide=1.0, hat=hat)


def peterson(x, y, s=1.0, flip=1, hat=True, **k):
    return _o(x, y, s, flip, k, hair="#bfae80", moust="#bfae80", wide=.8, tall=1.03, hat=hat)


def lekh(x, y, s=1.0, flip=1, hat=False, **k):
    """Lieutenant-Colonel Lekh: old, drunken, white moustache, red nose."""
    return _o(x, y, s, flip, k, hair="#e0ded8", moust="#e0ded8", wide=1.1, hat=hat)


def brem(x, y, s=1.0, flip=1, hat=True, **k):
    """Colonel Brem: tall, dignified, grey side whiskers."""
    return _o(x, y, s, flip, k, hair="#a8a8a2", beard=("#a8a8a2", 24), tall=1.05, wide=1.0, hat=hat)


def officer(x, y, s=1.0, flip=1, hair="#4a3624", moust=None, hat=True, **k):
    """Any other officer (Mikhin, Zegrzht, Diz, Rafalsky, Fedorovsky, Leshchenko ...): vary hair and moustache."""
    return _o(x, y, s, flip, k, hair=hair, moust=moust, hat=hat)


def soldier(x, y, s=1.0, flip=1, summer=False, hat=True, hair="#7a5a3a", **k):
    """A private: crop hair, flat cap, greatcoat (or the white summer blouse with a belt)."""
    out = man(x, y, s * .97, flip, coat=BLOUSE if summer else COAT, trousers="#4a4a42", hair=hair, style="short", wide=.95, shirt=BLOUSE, **k)
    if hat:
        out += cap(x, y, s * .97, flip, 1.0, col="#4a4a40", band="#6a2a2a", soldier=True)
    return out


def gaynan(x, y, s=1.0, flip=1, hat=False, **k):
    """Gaynan, Romashov's Cheremis orderly: short, stocky, broad flat face, black cropped hair, a plain tunic; no cap in the room."""
    out = man(x, y, s * .86, flip, coat=BLOUSE, trousers="#4a4a42", hair="#12100e", style="short", wide=1.0, shirt=BLOUSE, **k)
    if hat:
        out += cap(x, y, s * .86, flip, 1.0, col="#4a4a40", soldier=True)
    return out


def khlebnikov(x, y, s=1.0, flip=1, hat=False, **k):
    """The soldier Khlebnikov: small, thin, round-shouldered, light tousled hair, a pitiful gentle face, a worn greatcoat."""
    out = man(x, y, s * .88, flip, coat="#625f52", trousers="#4a4a42", hair="#b89a68", style="short", wide=.78, **k)
    if hat:
        out += cap(x, y, s * .88, flip, 1.0, col="#4a4a40", soldier=True)
    return out


def raisa(x, y, s=1.0, flip=1, **k):
    """Raisa Alexandrovna Peterson: an officer's wife, red hair in curls, powdered face, a pink or lilac showy dress."""
    k.setdefault("dress", "#c26a8a")
    return woman(x, y, s, flip, hair="#c8582c", style="bun", wide=1.05, **k)


def lady(x, y, s=1.0, flip=1, hair="#4a3224", dress="#7a8aa0", **k):
    """Any other lady of the garrison."""
    return woman(x, y, s, flip, hair=hair, style="bun", dress=dress, **k)


def jew_trader(x, y, s=1.0, flip=1, **k):
    return man(x, y, s, flip, coat="#2a2a2e", hair="#241c18", style="short", beard=("#241c18", 36), **k)


def general(x, y, s=1.0, flip=1, **k):
    """The general of the review: stout, white moustache, grey greatcoat with red lapels, a big cap."""
    return _o(x, y, s, flip, k, hair="#e4e2dc", moust="#e4e2dc", coat="#6a6c70", wide=1.3)


def pistol_case(x, y, s=1.0):
    return g(rect(-60, -26, 120, 26, "#3a2418", 4) + rect(-56, -22, 112, 6, "#5a3a24") + rect(-8, -14, 16, 8, GOLD), x, y, s)


def soldiers_row(x0, y, n, step=64, s=.8, seed=1, summer=False, flip=1):
    """A rank of soldiers, left to right."""
    r = R(seed)
    return "".join(soldier(x0 + i * step, y + r.uniform(-4, 4), s, flip, summer=summer, hair=r.choice(["#7a5a3a", "#3a2a1c", "#b89a68", "#1c1410"])) for i in range(n))

# ---- helpers taken from the Garnet Bracelet pictures
def starsky(seed, n=70, h=520, top="#0d1030", bot="#2a2c58"):
    r = R(seed)
    return vgrad(0, 0, W, h, top, bot) + "".join(circ(r.uniform(0, W), r.uniform(0, h - 60), r.uniform(1.2, 3), "#f4efe0", op(f"{r.uniform(.4, 1):.2f}")) for _ in range(n))




def sofa(x, y, w=380, col="#5a2e34", flip=1):
    return g(rect(-w / 2, -150, w, 120, col, 22) + rect(-w / 2 - 22, -118, 52, 118, col, 18) + rect(w / 2 - 30, -118, 52, 118, col, 18) + rect(-w / 2 + 20, -60, w - 40, 56, "#6e3a40", 14), x, y, 1, flip)


def bed(x, y, s=1.0, quilt="#6a2c34", sheet="#e6dfcf", flip=1):
    return g(rect(-180, -120, 360, 34, "#4a2e1c", 6) + rect(-190, -190, 16, 190, "#4a2e1c") + rect(174, -150, 16, 150, "#4a2e1c") + rect(-170, -150, 340, 70, sheet, 14)
             + path("M-60 -140 C-20 -170 140 -170 170 -140 L170 -86 L-60 -86 Z", quilt) + ell(-120, -154, 52, 20, "#f4efe2"), x, y, s, flip)


def room(col="#8a8460", stripe="#7c7656", lit=False, night=False, win=True, seed=1, rugcol="#5a2a3c", curtain="#6a3040"):
    b = wall(col, stripe, "#3a251c", 640)
    if win:
        b += window(1090, 100, 300, 360, ("#0e1230", "#2a2c58") if night else ("#aebcc8", "#dce0dc"), rain=False, seed=seed, curtain=curtain, garden=not night)
    b += frame(160, 150, 210, 160, "#5a4a60") + frame(430, 170, 150, 120, "#4a5a50") + rug(760, 830, 700, rugcol)
    if lit:
        b += glow(800, 420, 620, "#ffc873", .35)
    return b


def dusk_sky(h=560):
    return vgrad(0, 0, W, h, "#6a78b0", "#e8a870", "#f6d890")




def _officer(x, y, s=1.0, flip=1, **d):
    return _o(x, y, s, flip, {}, **d)
