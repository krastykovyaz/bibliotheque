#!/usr/bin/env python3
"""Runs one of the pipeline's local build scripts for this book: run_local.py <script.py>. Headless Chrome may leave with an error after
writing a good file on a busy machine, so its exit code is not trusted: the output file is checked and the call is made again."""
import os, runpy, subprocess, sys

_run = subprocess.run


def run(cmd, *a, **k):
    if not (isinstance(cmd, list) and "Chrome" in cmd[0]):
        return _run(cmd, *a, **k)
    out = next(x.split("=", 1)[1] for x in cmd if x.startswith(("--screenshot=", "--print-to-pdf=")))
    k.update(check=False, timeout=240)
    for attempt in range(4):
        if os.path.exists(out):
            os.remove(out)
        try:
            r = _run(cmd, *a, **k)
        except subprocess.TimeoutExpired:
            r = None
        if os.path.exists(out) and os.path.getsize(out) > 2000:
            with open(out, "rb") as f:
                data = f.read()
            if (b"%%EOF" in data[-1024:]) if out.endswith(".pdf") else (b"IEND" in data[-16:]):
                return r
        print("Chrome gave no good file, again:", out)
    raise SystemExit("Chrome failed: " + out)


subprocess.run = run
script = sys.argv[1]
sys.path.insert(0, os.path.dirname(os.path.abspath(script)))
sys.argv = [script]
sys.dont_write_bytecode = True
runpy.run_path(script, run_name="__main__")
