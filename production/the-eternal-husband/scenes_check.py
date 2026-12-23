#!/usr/bin/env python3
"""scenes_check.py [N ...]: checks the scene plan of art_N.py (all found if none given): positions exist, in order, every chapter starts a scene, no scene longer than 520 Russian words
(about 4 minutes of English audio), every picture used has a drawing and an alt text. Prints the scenes per chapter."""
import json, sys, importlib, glob, re
sys.dont_write_bytecode = True
from picreg import PICS, SCENES, ALT
src = {x["part"]: x["paragraphs"] for x in json.load(open("source_clean.json", encoding="utf-8"))}
mods = [int(a) for a in sys.argv[1:]] or sorted(int(re.findall(r"\d+", f)[0]) for f in glob.glob("art_[0-9]*.py"))
for n in mods:
    importlib.import_module(f"art_{n}")
KEYS = list(src)
order = lambda s: (KEYS.index(s[0]), s[1])
sc = sorted(SCENES, key=order)
ok = True
if sc != SCENES: print("NOT IN ORDER (sorting for the check)")
seen = {}
for p, n, nm in sc:
    if not 1 <= n <= len(src[p]): ok = False; print("BAD POSITION", p, n, nm)
    if nm not in PICS: ok = False; print("NO DRAWING", nm)
    if nm not in ALT: ok = False; print("NO ALT", nm)
for k in set(KEYS) & {s[0] for s in sc}:
    if not any(s[0] == k and s[1] == 1 for s in sc): ok = False; print("CHAPTER", k, "does not start with a scene at paragraph 1")
# length of each scene in Russian words
flat = [(k, i + 1, len(t.split())) for k in KEYS for i, t in enumerate(src[k])]
pos = {(k, i): j for j, (k, i, w) in enumerate(flat)}
starts = [pos[(p, n)] for p, n, _ in sc]
for (p, n, nm), a, b in zip(sc, starts, starts[1:] + [len(flat)]):
    w = sum(x[2] for x in flat[a:b])
    nxt = a  # chapter ends also end a scene only if the next scene is the next chapter (plan includes paragraph 1 of each chapter)
    if w > 520: ok = False; print("LONG SCENE", p, n, nm, w, "words")
for k in KEYS:
    c = [s for s in sc if s[0] == k]
    if c: print(k, len(c), "scenes:", ", ".join(f"{n}:{nm}" for _, n, nm in c))
print(len(sc), "scenes", len({s[2] for s in sc}), "pictures;", "OK" if ok else "PROBLEMS")
