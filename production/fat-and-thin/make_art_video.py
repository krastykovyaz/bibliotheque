#!/usr/bin/env python3
"""Extra pictures for the video only (make_art.py draws the ones of the book). Run in this folder."""
import os, sys, importlib.util
_s = importlib.util.spec_from_file_location("base", os.path.join(os.path.dirname(os.path.abspath(__file__)), "make_art.py")); base = importlib.util.module_from_spec(_s); _s.loader.exec_module(base)
globals().update({k: v for k, v in vars(base).items() if not k.startswith("__")})


def s_farewell():
    b = station(9)
    b += shadow(470, 820, 110) + fat(470, 820, 1.6, -1)                                     # turned away
    b += line(505, 608, 640, 650, BLUE, 30) + circ(650, 654, 17, SKIN)                        # the hand given behind him
    b += shadow(790, 820) + thin(790, 820, 1.55, -1, bow=34, eyes="shut")
    b += line(728, 610, 662, 655, GREEN, 18) + circ(660, 658, 11, SKIN)
    b += shadow(1080, 800) + wife(1080, 800, 1.45, -1) + shadow(1240, 800) + boy(1240, 800, 1.45, -1, cap=False)
    b += ell(1165, 806, 34, 14, "#22304e") + ell(1165, 799, 22, 10, "#2c3c60")
    b += shadow(1450, 850, 180) + g(luggage(0, 0), 1450, 850, .72)
    return b


PICTURES = {"4_farewell": s_farewell}

for name, f in PICTURES.items():
    gb._ids[0] = 0
    open(f"art/{name}.svg", "w", encoding="utf-8").write(svg(f()))
print(len(PICTURES), "extra pictures")

