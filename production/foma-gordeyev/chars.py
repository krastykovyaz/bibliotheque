"""Recurring cast of «Foma Gordeyev». name(x, y, s, flip, **artlib options), (x, y) = feet."""
from artlib import *

BLACK = "#17121a"

def _boots(x, y, s, flip, sit, tall=1.0):
    """High boots over the trouser legs (Russian merchant / working dress)."""
    if sit:
        b = path("M87 -62 L89 -10", "none", BLACK, 38) + ell(104, -7, 30, 11, BLACK)
    else:
        b = path("M-17 -62 L-18 -10", "none", BLACK, 36) + path("M20 -62 L22 -10", "none", BLACK, 36) + ell(-8, -7, 28, 11, BLACK) + ell(32, -7, 28, 11, BLACK)
    return g(b, x, y, s, flip)

def ignat(x, y, s=1.0, flip=1, grey=False, **k):   # huge, broad, thick beard, long dark-blue coat, boots
    k.setdefault("coat", "#26344e"); k.setdefault("shirt", "#a8433a")
    hc = "#a9a6a0" if grey else "#33241c"
    k.setdefault("tall", 1.08); k.setdefault("wide", 1.42)
    return man(x, y, s, flip, hair=hc, style="short", beard=(hc, 66), moust=hc, **k) + _boots(x, y, s, flip, k.get("sit"))

def mayakin(x, y, s=1.0, flip=1, **k):             # small, dry, huge egg-shaped bald head, wedge beard, long coat
    k.setdefault("coat", "#3d3a34"); sit = k.get("sit", False)
    s *= .88
    k.setdefault("wide", .82); tall = k.setdefault("tall", .94)
    sh = (-100 if sit else -140 * tall) - 122 * tall
    b = man(x, y, s, flip, hair="#b9b4aa", style="bald", beard=("#b9b4aa", 58), moust="#b9b4aa", **k)
    dome = ell(3, sh - 61, 27, 22, SKIN) + ell(-2, sh - 72, 10, 5, "#f6d8c2", op(.8)) + path(f"M4 {sh-58:.0f} q12 -4 22 1 M6 {sh-50:.0f} q10 -4 20 1", "none", "#b4826a", 2)
    dome += path(f"M13 {sh-49:.0f} l14 -2", "none", "#6a4a3a", 3) + circ(19, sh - 43, 2.6, "#2f7a44")
    return b + g(dome, x, y, s, flip)

def foma(x, y, s=1.0, flip=1, beard=True, **k):    # young, swarthy, black-haired, short black beard, well built
    k.setdefault("coat", "#2f3f4a"); k.setdefault("wide", 1.12); k.setdefault("tall", 1.05)
    return man(x, y, s, flip, hair=BLACK, style="short", beard=("#1d161c", 34) if beard else None, **k) + _boots(x, y, s, flip, k.get("sit"))

def boy(x, y, s=1.0, flip=1, col="#a8433a", hair=BLACK, **k):   # Foma and his schoolfellows as children
    k.setdefault("wide", 1.05); k.setdefault("tall", .8); k.setdefault("trousers", "#2c2a3a")
    return man(x, y, s * .64, flip, coat=col, hair=hair, style="short", shirt=col, **k)

def natalia(x, y, s=1.0, flip=1, **k):
    k.setdefault("dress", "#4a3450"); return woman(x, y, s, flip, hair="#241818", style="scarf", **k)

def anfisa(x, y, s=1.0, flip=1, **k):              # old aunt: tall, stooped, hooked nose, grey dress, black silk cap
    k.setdefault("dress", "#75737a"); sit = k.get("sit", False)
    sh = (-108 if sit else -140) - 112
    nose = path(f"M25 {sh-47:.0f} q20 6 12 20 l-10 -6 Z", SKIN) + path(f"M-24 {sh-50:.0f} C-18 {sh-82:.0f} 24 {sh-82:.0f} 31 {sh-50:.0f} C10 {sh-60:.0f} -8 {sh-56:.0f} -24 {sh-34:.0f} Z", "#141018")
    return woman(x, y, s, flip, hair="#c9c6c0", style="bun", **k) + g(nose, x, y, s, flip)

def lyuba(x, y, s=1.0, flip=1, **k):
    k.setdefault("dress", "#55708a"); return woman(x, y, s, flip, hair="#a8743a", style="bun", wide=1.12, **k)

def palageya(x, y, s=1.0, flip=1, **k):
    k.setdefault("dress", "#a8483c"); return woman(x, y, s, flip, hair="#2a1c18", style="scarf", wide=1.15, **k)

def medynskaya(x, y, s=1.0, flip=1, **k):          # small, fine, masses of fair hair
    k.setdefault("dress", "#b9a8cc"); sit = k.get("sit", False); s *= .94
    sh = (-108 if sit else -140) - 112
    puff = circ(-18, sh - 56, 20, "#ecd28a") + circ(-4, sh - 66, 19, "#ecd28a") + circ(14, sh - 62, 15, "#ecd28a") + circ(-24, sh - 36, 15, "#ecd28a")
    return woman(x, y, s, flip, hair="#ecd28a", style="bun", wide=.95, **k) + g(puff, x, y, s, flip)

def sasha(x, y, s=1.0, flip=1, hat=False, **k):    # slim brunette all in black, wavy hair
    k.setdefault("dress", "#1e1a24"); sit = k.get("sit", False)
    sh = (-108 if sit else -140) - 112
    b = woman(x, y, s, flip, hair="#1a1216", style="long", wide=.9, **k)
    if hat:
        h = path(f"M-66 {sh-52:.0f} Q4 {sh-92:.0f} 70 {sh-66:.0f} Q10 {sh-56:.0f} -66 {sh-52:.0f} Z", "#0f0c12") + ell(0, sh - 72, 30, 20, "#0f0c12")
        h += "".join(path(f"M-6 {sh-84:.0f} q{-30-i*14} {-34+i*10} {-62-i*8} {6+i*8}", "none", "#f4efe2", 10) for i in range(3))
        b += g(h, x, y, s, flip)
    return b

def ezhov(x, y, s=1.0, flip=1, **k):               # tiny, black cropped round head
    k.setdefault("coat", "#4a4438"); k.setdefault("wide", .78)
    return man(x, y, s * .76, flip, hair="#141014", style="short", **k)

def smolin(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#2e3a52"); return man(x, y, s, flip, hair="#c2602a", style="short", moust="#c2602a", **k)

def taras(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#17151c"); return man(x, y, s, flip, hair="#1b151a", style="short", beard=("#1b151a", 46), moust="#1b151a", wide=.92, **k)

def shchurov(x, y, s=1.0, flip=1, **k):            # very old timber merchant, long white beard
    k.setdefault("coat", "#5a5048"); k.setdefault("wide", 1.15)
    return man(x, y, s, flip, hair="#dcd9d2", style="short", beard=("#eeebe4", 108), moust="#eeebe4", **k)

def merchant(x, y, s=1.0, flip=1, v=0, **k):
    coats = ["#23232c", "#3a2e28", "#2a3646", "#34302f", "#2f3a2e"]; hairs = ["#4a3a2a", "#9a9890", "#2a2020", "#7a5a3a", "#cfcac0"]
    k.setdefault("coat", coats[v % 5]); k.setdefault("wide", [1.35, 1.0, 1.2, 1.5, .95][v % 5])
    return man(x, y, s, flip, hair=hairs[v % 5], style=["bald", "short", "short", "bald", "short"][v % 5],
               beard=(hairs[v % 5], 48 + v % 3 * 10) if v % 3 != 2 else None, moust=hairs[v % 5], chain=v % 2 == 0, **k)

def worker(x, y, s=1.0, flip=1, v=0, **k):
    k.setdefault("coat", ["#9a3c30", "#42608a", "#a8552e", "#5a6a4a"][v % 4])
    hc = ["#5a4030", "#a8804a", "#2a2018"][v % 3]
    return man(x, y, s, flip, hair=hc, style="short", shirt=k["coat"], beard=(hc, 46) if v % 3 != 1 else None, **k) + _boots(x, y, s, flip, k.get("sit"))
