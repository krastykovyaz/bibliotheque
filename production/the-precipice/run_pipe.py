#!/usr/bin/env python3
"""Runs one pipeline script (build_pdf.py, make_video_assets.py, make_package.py) for this book on a busy Mac: headless Chrome may exit with an
error after writing a good file, so its exit code is ignored, the fresh output is checked instead and the call repeated if needed.
  run_pipe.py <script.py>        (BOOK_LANG / PKG_MODE as usual; run in this folder)"""
import os, runpy, subprocess, sys, time

sys.dont_write_bytecode = True
_run = subprocess.run


def run(cmd, *a, **k):
    out = next((c.split("=", 1)[1] for c in cmd if str(c).startswith(("--screenshot=", "--print-to-pdf="))), None)
    if not out:
        return _run(cmd, *a, **k)
    k["check"] = False
    k.setdefault("timeout", 240)
    for attempt in range(5):
        t = time.time() - 1
        try:
            r = _run(cmd, *a, **k)
        except subprocess.TimeoutExpired:
            r = None
        if os.path.exists(out) and os.path.getmtime(out) >= t and os.path.getsize(out) > 2000:
            with open(out, "rb") as f:
                f.seek(max(0, os.path.getsize(out) - 1024))
                tail = f.read()
            if (b"%%EOF" in tail) if out.endswith(".pdf") else (b"IEND" in tail):
                return r
        print("retrying Chrome for", os.path.basename(out))
    sys.exit("Chrome did not write " + out)


subprocess.run = run
script = os.path.abspath(os.path.join("../pipeline", sys.argv[1]))
sys.argv = [script]
if os.path.basename(script) == "build_pdf.py":
    # this book has 102 chapters: the contents list is set tighter and in two columns (the shared build_pdf.py is not edited; the change is made in memory)
    src = open(script, encoding="utf-8").read().replace(".toc li{display:flex;align-items:baseline;margin:0 0 3.3mm;", ".toc li{display:flex;align-items:baseline;margin:0 0 .9mm;")
    exec(compile(src, script, "exec"), {"__file__": script, "__name__": "__main__"})
else:
    runpy.run_path(script, run_name="__main__")
