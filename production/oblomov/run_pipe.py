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
code = open(script, encoding="utf-8").read()
# empty English paragraphs (Martin has nothing for a Russian paragraph) are not printed, but still count for the figure positions
old = "ps.append(f'<p class=\"{\"\" if seen"
if "build_pdf" in script and old in code:
    code = code.replace(old, "if t.strip(): ps.append(f'<p class=\"{\"\" if seen", 1)
    assert "if t.strip(): ps.append" in code
# chapters with no English at all (Hogarth omits them): a small marker line instead of an empty chapter; a chapter without any paragraph does not break the opening block
oldk = "k = next(i for i, x in enumerate(ps) if \"lh\" not in x[:12])"
if "build_pdf" in script and oldk in code:
    code = code.replace(oldk, "if LANG == 'en' and not any(x.startswith('<p class=\"first') or x.startswith('<p class=\"\"') for x in ps): ps.insert(0, '<p class=\"lh\">Omitted in Hogarth\u2019s abridged translation</p>')\n        k = next((i for i, x in enumerate(ps) if \"lh\" not in x[:12]), -1)", 1)
    assert "Omitted in Hogarth" in code
g = {"__name__": "__main__", "__file__": script}
exec(compile(code, script, "exec"), g)
