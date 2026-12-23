#!/usr/bin/env python3
"""Runs a shared pipeline script, forgiving headless Chrome's exit status 2 on teardown when the file asked for has been written
(removed first, so a stale one cannot pass). Usage here: [BOOK_LANG=ru] python3 run_tolerant.py make_video_assets.py"""
import os, runpy, subprocess, sys
_run = subprocess.run


def run(cmd, *a, **k):
    out = next((c.split("=", 1)[1] for c in cmd if str(c).startswith(("--screenshot=", "--print-to-pdf="))), None)
    if not out:
        return _run(cmd, *a, **k)
    if os.path.exists(out):
        os.remove(out)
    k["check"] = False
    r = _run(cmd, *a, **k)
    if not os.path.exists(out) or os.path.getsize(out) < 1000:
        r = _run(cmd, *a, **k)
        assert os.path.exists(out) and os.path.getsize(out) > 1000, out
    return r


subprocess.run = run
if __name__ == "__main__":
    pipe = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "pipeline"))
    sys.path.insert(0, pipe)
    name = sys.argv.pop(1)
    runpy.run_path(os.path.join(pipe, name), run_name="__main__")
