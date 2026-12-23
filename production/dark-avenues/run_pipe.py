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
    # the contents page of this book has part numerals up to XXXVIII: widen the numeral column of the contents (12 mm in the pipeline's CSS) without touching the pipeline
    src = open(script, encoding="utf-8").read().replace(".toc .n{width:12mm", ".toc .n{width:21mm")
    assert ".toc .n{width:21mm" in src
    exec(compile(src, script, "exec"), {"__name__": "__main__", "__file__": script})
else:
    runpy.run_path(script, run_name="__main__")
