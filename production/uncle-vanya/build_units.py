import json, re
from align import *
def units_for(a, E_, R_):
    en = normalize(E_[a], "en"); ru = normalize(R_[a], "ru")
    eS = [x for x in en if x["k"] == "S"]; rS = [x for x in ru if x["k"] == "S"]
    mv = align(eS, rS)
    # map S index -> position in full list
    def gaps(items):
        g, cur, si = [], [], 0
        for x in items:
            if x["k"] == "S":
                g.append(cur); cur = []; si += 1
            else: cur.append(x)
        g.append(cur); return g  # g[k] = N's before S k ; g[len] = after last
    eg, rg = gaps(en), gaps(ru)
    units = []
    done_e, done_r = set(), set()  # gap lists already emitted (an unpaired speech must not re-emit the neighbouring gap)
    def add_N(i, j, use_e=True, use_r=True):  # N's before S_en[i] / S_ru[j]
        ens = eg[i] if use_e and i not in done_e else []
        rus = rg[j] if use_r and j not in done_r else []
        if use_e: done_e.add(i)
        if use_r: done_r.add(j)
        k = min(len(ens), len(rus))
        for x in ens[:len(ens) - k]: units.append({"sp": "N", "en": x["t"], "ru": None, "setting": x.get("setting", False)})
        for y in rus[:len(rus) - k]: units.append({"sp": "N", "en": None, "ru": y["t"]})
        for x, y in zip(ens[len(ens) - k:], rus[len(rus) - k:]): units.append({"sp": "N", "en": x["t"], "ru": y["t"], "setting": x.get("setting", False)})
    for m, i, j, i2, j2 in mv:
        if m == "11": add_N(i, j); x, y = eS[i], rS[j]; units.append({"sp": x["sp"], "en": x["t"], "ru": y["t"], "dir_en": x["dir"], "dir_ru": y["dir"], "mode": ""})
        elif m == "10": add_N(i, min(j, len(rS)), use_r=False); units.append({"sp": eS[i]["sp"], "en": eS[i]["t"], "ru": None, "dir_en": eS[i]["dir"], "dir_ru": "", "mode": "en_only"})
        elif m == "01": add_N(min(i, len(eS)), j, use_e=False); units.append({"sp": rS[j]["sp"], "en": None, "ru": rS[j]["t"], "dir_en": "", "dir_ru": rS[j]["dir"], "mode": "ru_only"})
        elif m == "21":
            add_N(i, j); x1, x2, y = eS[i], eS[i + 1], rS[j]
            units.append({"sp": x1["sp"], "en": x1["t"] + (" (" + x2["dir"] + ".)" if x2["dir"] else "") + " " + x2["t"], "ru": y["t"], "dir_en": x1["dir"], "dir_ru": y["dir"], "mode": "en_merged"})
        elif m == "12":
            add_N(i, j); x, y1, y2 = eS[i], rS[j], rS[j + 1]
            units.append({"sp": x["sp"], "en": x["t"], "ru": y1["t"] + " " + y2["t"], "dir_en": x["dir"], "dir_ru": y1["dir"], "mode": "ru_merged"})
    add_N(len(eS), len(rS))
    return units
if __name__ == "__main__":
    E_, R_ = en_items(), ru_items()
    for a in E_:
        us = units_for(a, E_, R_)
        print("==", a, len(us), "N-only EN:", sum(u["sp"] == "N" and u["ru"] is None for u in us), "N-only RU:", sum(u["sp"] == "N" and u["en"] is None for u in us))
        for k, u in enumerate(us):
            if u["sp"] == "N" and (u["ru"] is None or u["en"] is None): print(" ", k, "EN:", (u["en"] or "")[:70], "| RU:", (u["ru"] or "")[:70])
