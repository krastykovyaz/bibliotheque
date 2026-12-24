#!/usr/bin/env python3
"""build_pdf.py for this book: headless Chrome may exit with an error after writing a good file, so the output is checked instead.
  run_pipe.py build_pdf.py   (BOOK_LANG as usual; run in this folder)"""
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
code = open(script, encoding="utf-8").read()
g = {"__name__": "__main__", "__file__": script}
exec(compile(code, script, "exec"), g)
