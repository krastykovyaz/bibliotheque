"""Registry and shared helpers for the picture parts art_p*.py."""
import math, os, sys
import artlib
from warm import *

P = {}
def art(name):
    def deco(f):
        P[name] = f
        return f
    return deco

def hamlet(x, y, s, n=4, seed=1, smokes=True):
    r = R(seed)
    out = ""
    for i in range(n):
        out += izba(x + i * 230 * s + r.uniform(-20, 20) * s, y + r.uniform(-14, 14) * s, s, wall=r.choice(("#a8743f", "#9a6a3a", "#b88450")), roof=r.choice(("#cfa84e", "#c49a40", "#b8923a")), smokes=smokes and r.random() < .5)
    return out

def shadow(fig, x, y, k=1.4, sy=.3, o=.26):
    """Long morning shadow of a figure drawn at the origin (use dark colours)."""
    return f'<g transform="translate({x} {y}) matrix(1 0 {-k} {-sy} 0 0)" opacity="{o}">{fig}</g>'

def dovecote(x, y, s=1.0):
    b = rect(-8, -300, 16, 300, "#6b4426") + rect(-50, -380, 100, 80, "#a8743f", 6) + poly([(-62, -378), (0, -430), (62, -378)], "#8a5a30") + circ(0, -340, 14, "#2a1a10") + rect(-20, -310, 40, 6, "#6b4426")
    b += "".join(ell(dx, dy, 14, 9, "#f4f0e4") + circ(dx + 12, dy - 6, 6, "#f4f0e4") for dx, dy in ((-60, -394), (60, -386)))
    return g(b, x, y, s)

def zzz(x, y, s=1.0, o=.9):
    return g("".join(f'<text x="{i*24}" y="{-i*30}" font-family="Georgia,serif" font-size="{30 + i*10}" fill="#ffffff" opacity="{o - i*.2:.2f}">z</text>' for i in range(3)), x, y, s)
