"""Pictures of part I-II (written by the editor): samples that fix the style for the other art_*.py modules."""
from tbart import *

PICS, INFO = {}, {}
pic = registry(PICS, INFO)


@pic("01_homecoming", "In the yard of a Ukrainian farmstead old Bulba in a sheepskin cap looks over his two sons in long seminary cassocks, their horses behind them and the mother in the doorway",
     [[0.5, 0.6], [0.28, 0.62], [0.75, 0.6]])
def homecoming():
    b = sky("day", 2, 520) + hill(470, "#7a9a48", 3, 20) + steppe(500, "summer", 5)
    b += house(1220, 560, 1.15, "#f0e8d2", "#b89a4a") + tree(150, 600, 300, seed=4) + tree(1500, 560, 240, seed=8)
    b += horse(300, 700, .8, 1, "#3a2418") + horse(520, 720, .8, 1, "#8a6a40")
    b += taras(800, 820, 1.5, -1, arm=[(30, 60), (50, 30)])
    b += cossack(1020, 840, 1.45, -1, hair="#2a1a12", moust="#2a1a12", style="short", coat="#2a2a30", baggy="#2a2a30", wide=1.1)
    b += cossack(1180, 850, 1.42, -1, hair="#3a2618", moust=None, style="short", coat="#2a2a30", baggy="#2a2a30", wide=.9)
    b += mother(1350, 760, 1.2, -1)
    return b


@pic("11_steppe_riders", "Three riders, old Taras and his two sons, cross the green steppe under a wide blue sky",
     [[0.5, 0.65], [0.3, 0.62], [0.72, 0.6]])
def steppe_riders():
    b = sky("day", 6, 480) + steppe(450, "summer", 7)
    b += rider(1060, 760, 1.05, -1, "taras", "#2a1a12") + rider(760, 800, 1.0, -1, "ostap", "#5a3a22") + rider(470, 830, .98, -1, "andriy", "#c8c2b4")
    return b


@pic("18_sech_square", "The great square of the Sech: Zaporozhians dance and drink among the turf-roofed kurens, a new arrival and Taras with his sons at the edge",
     [[0.5, 0.62], [0.3, 0.66], [0.75, 0.62]])
def sech_square():
    b = sky("day", 4, 440) + steppe(430, "gold", 3) + sech_row(520, .8, 3, 150, 560)
    b += rect(0, 600, W, 300, "#a8905a", 0, op(.5))
    for i, (x, y) in enumerate(((560, 760), (700, 790), (840, 770), (980, 800))):
        b += cossack(x, y, 1.2, 1 if i % 2 else -1, coat=["#2c4a8a", "#a8322e", "#2a6a4a", "#8a5a2a"][i], baggy=["#a8322e", "#2c4a8a", "#a8322e", "#2c4a8a"][i], arm=[(40, 20), (70, -30)] if i % 2 else None)
    b += taras(1260, 850, 1.3, -1) + ostap(1400, 860, 1.25, -1) + andriy(1500, 870, 1.2, -1)
    b += g(path("M-30 0 L30 0 L24 -60 L-24 -60 Z", "#6a4a2a") + ell(0, -60, 24, 8, "#2a1a10"), 300, 800, 1.6)
    return b
