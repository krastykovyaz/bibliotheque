#!/usr/bin/env python3
"""Runs the shared pipeline/make_video_assets.py (and, with "thumb", make_package.py in thumbnail mode) for this book. The label under the
pictures shows the poet's own headings instead of "PART I · name"; a Chrome exit code after a good screenshot is accepted.
Usage in this folder:  [BOOK_LANG=ru] python build_video_assets.py [thumb]"""
import os, subprocess, sys
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
PIPE = os.path.abspath(os.path.join(HERE, "..", "pipeline"))
LANG = os.environ.get("BOOK_LANG", "en")
os.environ["BOOK_DIR"] = HERE
_run = subprocess.run


def run(cmd, *a, **kw):
    out = next((c.split("=", 1)[1] for c in cmd if str(c).startswith("--screenshot=")), None)
    if not out:
        return _run(cmd, *a, **kw)
    from PIL import Image
    size = tuple(int(x) for x in next(c for c in cmd if c.startswith("--window-size=")).split("=")[1].split(","))
    kw["check"] = False
    for _ in range(4):
        if os.path.exists(out):
            os.remove(out)
        try:
            r = _run(cmd, *a, timeout=240, **kw)
            with Image.open(out) as im:
                im.load()
                if im.size == size:
                    return r
        except Exception as e:
            print("retrying", os.path.basename(out), type(e).__name__)
    sys.exit("Chrome did not write " + out)


subprocess.run = run
thumb = "thumb" in sys.argv[1:]
name = "make_package.py" if thumb else "make_video_assets.py"
if thumb:
    os.environ["PKG_MODE"] = "thumb"
src = open(os.path.join(PIPE, name), encoding="utf-8").read()
if not thumb:
    old = 'STRIPS = {p: (f"ЧАСТЬ {p} · {name.upper()}" if LANG == "ru" else f"PART {p} · {name.upper()}") for p, name in NAMES.items()}'
    assert old in src
    labels = ({"I": "ВСТУПЛЕНИЕ", "II": "ЧАСТЬ ПЕРВАЯ · НАВОДНЕНИЕ", "III": "ЧАСТЬ ВТОРАЯ · ВСАДНИК", "IV": "ПРИМЕЧАНИЯ АВТОРА"} if LANG == "ru" else
              {"I": "INTRODUCTION", "II": "PART ONE · THE FLOOD", "III": "PART TWO · THE HORSEMAN", "IV": "THE AUTHOR’S NOTES"})
    src = src.replace(old, f"STRIPS = {labels!r}")
sys.path.insert(0, PIPE)
exec(compile(src, os.path.join(PIPE, name), "exec"), {"__name__": "__main__", "__file__": os.path.join(PIPE, name)})
