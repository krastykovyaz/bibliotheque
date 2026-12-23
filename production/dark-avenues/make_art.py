#!/usr/bin/env python3
"""The illustrations of Dark Avenues: art/<name>.svg (1600x900), one function per picture. Every art_*.py module (art_1.py ... art_8.py) defines PICS = {"03a_christmas_house": function, ...};
the function returns the SVG body (a string); this script wraps it with artlib.svg() and writes art/<name>.svg. The covers are made by make_covers.py.
  make_art.py            all modules
  make_art.py art_3      only the pictures of art_3.py (to test one's own block)
Names are checked against scenes.json: missing / unused pictures are reported."""
import glob, importlib, json, os, sys
sys.dont_write_bytecode = True
import artlib

mods = sys.argv[1:] or sorted(os.path.splitext(f)[0] for f in glob.glob("art_*.py"))
os.makedirs("art", exist_ok=True)
done = []
for m in mods:
    mod = importlib.import_module(m)
    for name, fn in mod.PICS.items():
        artlib._ids[0] = 0
        body = fn()
        out = artlib.svg(body)
        if not (os.path.exists(f"art/{name}.svg") and open(f"art/{name}.svg").read() == out):      # keep the mtime of an unchanged picture (the PNG stays valid)
            open(f"art/{name}.svg", "w").write(out)
        done.append(name)
want = [s["art"] for s in json.load(open("scenes.json"))]
print(len(done), "pictures written;", "missing from these modules:" if len(mods) > 1 else "(checking all names only with all modules)", [n for n in want if n not in done][:400] if len(mods) > 1 or not sys.argv[1:] else "")
extra = [n for n in done if n not in want]
if extra:
    print("not in scenes.json (fine for extras):", extra)
