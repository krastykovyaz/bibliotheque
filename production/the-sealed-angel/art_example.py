#!/usr/bin/env python3
"""Two example pictures showing how the helpers combine (not used in the book). Every picture module defines PICTURES = {name: function() -> svg string}
and META = {name: {"alt": "...", "focus": [[x, y], [x, y], [x, y]], "fx": "rain"|"snow"|"flicker"|None}}."""
from artlib import *
from scenery import *
from heroes import *


def pass_dusk():
    b = sky("dusk") + stars(3, 40, 260) + mountains(330, ("#7a6f96", "#52507a", "#38385a"), 7, amp=190) + mist(520, 90, "#e8d8d0", .3)
    b += ground(600, "#5a6a48", "#2e3a28", 4) + road(900, 560, "#a08a66", 800, 1000, 200)
    b += conifer(160, 640, 300, seed=1) + conifer(260, 700, 380, seed=2) + conifer(1400, 650, 330, seed=3) + conifer(1500, 720, 420, seed=4)
    b += carriage(560, 800, 1.0) + horse(850, 810, 1.0)
    b += maxim(1080, 800, 1.05, -1, cloak="#4a3a2c") + narrator(1250, 820, 1.0, -1, hat="cap", cloak="#5a4a3a")
    return svg(b)


def room_night():
    b = wall("#3a2c34", "#46363f", "#2a1c18", 660) + window(1080, 160, 300, 300, ("#0c1228", "#2a3560"), rain=False, garden=False) + moon(1230, 250, 30)
    b += rug(640, 780, 380) + candle_table(640, 600, 340)
    b += pechorin(420, 790, 1.2, 1, arm=[(30, 60), (70, 40)]) + grushnitsky(860, 790, 1.2, -1) + light_pool(640, 770, 380, 50)
    return svg(b)


PICTURES = {"example_pass_dusk": pass_dusk, "example_room_night": room_night}
META = {"example_pass_dusk": {"alt": "A carriage on a mountain road at dusk", "focus": [[0.4, 0.8], [0.7, 0.8], [0.5, 0.35]], "fx": None},
        "example_room_night": {"alt": "A night room with two men by a candle", "focus": [[0.3, 0.7], [0.55, 0.7], [0.7, 0.3]], "fx": "flicker"}}
if __name__ == "__main__":
    import os
    os.makedirs("art", exist_ok=True)
    for n, f in PICTURES.items():
        open(f"art/{n}.svg", "w").write(f())
