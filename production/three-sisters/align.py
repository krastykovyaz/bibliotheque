#!/usr/bin/env python3
"""Aligns Julius West's English (raw/en_units.json) to the Russian units (raw/units.json), speech by speech. Library + diagnostics:  python3 align.py [I|II|III|IV]"""
import json, re, sys, difflib
RU = json.load(open("raw/units.json", encoding="utf-8")); EN = json.load(open("raw/en_units.json", encoding="utf-8"))
SPK = {'Ольга': 'OLGA', 'Маша': 'MASHA', 'Ирина': 'IRINA', 'Андрей': 'ANDREY', 'Наташа': 'NATASHA', 'Кулыгин': 'KULIGIN', 'Вершинин': 'VERSHININ', 'Тузенбах': 'TUZENBACH',
       'Соленый': 'SOLENI', 'Чебутыкин': 'CHEBUTIKIN', 'Федотик': 'FEDOTIK', 'Родэ': 'RODE', 'Ферапонт': 'FERAPONT', 'Анфиса': 'ANFISA', 'Голос Андрея': 'ANDREY’S VOICE', 'Голос Вершинина': 'VERSHININ’S VOICE'}


def ru_groups(p):
    G = []
    for u in RU:
        if u["part"] != p or u["k"] not in ("sp", "cont", "dir"):
            continue
        if u["k"] == "sp" or not G:
            G.append([u])
        else:
            G[-1].append(u)
    return G


def en_groups(p):
    """a group = the speech (all its paragraphs) + the standalone directions that follow it"""
    G = []
    for u in EN[p]:
        if u["k"] == "sp" or not G:
            G.append([u])
        else:
            G[-1].append(u)
    return G


if __name__ == "__main__":
    p = sys.argv[1]
    R, E = ru_groups(p), en_groups(p)
    ra = [SPK[g[0]["name"]] if g[0]["k"] == "sp" else "-" for g in R]
    ea = [g[0]["who"] if g[0]["k"] == "sp" else "-" for g in E]
    sm = difflib.SequenceMatcher(None, ra, ea, autojunk=False)
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == "equal":
            for a, b in zip(range(i1, i2), range(j1, j2)):
                r, e = R[a], E[b]
                if len(r) > 1 or len(e) > 1 or e[0].get("more"):
                    print(f"[{a}/{b}] {ra[a]}")
                    for u in r:
                        print("   RU", u["k"], (u["t"] if u["k"] != "sp" else (u.get("rem", "") + " " + u["t"]))[:230])
                    for u in e:
                        print("   EN", u["k"], u["t"][:230], ("+%d more" % len(u["more"]) if u.get("more") else ""))
        else:
            print("!!", tag, ra[i1:i2], ea[j1:j2], i1, j1)
