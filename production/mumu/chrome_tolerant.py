#!/usr/bin/env python3
"""Runs a pipeline script unchanged, but does not treat Chrome's non-zero exit as a failure when the file it was asked for has been written
(headless Chrome on this Mac can end with a teardown watchdog error after doing its work).
Usage (in the book folder): <venv python> chrome_tolerant.py ../pipeline/<script>.py [args]"""
import os, runpy, subprocess, sys, time

_run = subprocess.run


def run(cmd, *a, **k):
    out = next((str(x).split("=", 1)[1] for x in cmd if str(x).startswith(("--screenshot=", "--print-to-pdf="))), None) if isinstance(cmd, list) else None
    if not out:
        return _run(cmd, *a, **k)
    k.pop("check", None)
    for attempt in range(3):
        start = time.time()
        try:
            r = _run(cmd, *a, timeout=180, **k)
        except subprocess.TimeoutExpired:
            r = subprocess.CompletedProcess(cmd, 1)
        if os.path.exists(out) and os.path.getmtime(out) >= start - 1 and os.path.getsize(out) > 1000:
            return r
        print("retry", os.path.basename(out), flush=True)
    sys.exit("Chrome could not write " + out)


subprocess.run = run
script = sys.argv[1]
sys.argv = sys.argv[1:]
runpy.run_path(script, run_name="__main__")
