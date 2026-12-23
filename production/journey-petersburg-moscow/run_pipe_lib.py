"""Importing this makes Chrome calls tolerant of a busy Mac (same wrapper as run_pipe.py)."""
import os, subprocess, sys, time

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
