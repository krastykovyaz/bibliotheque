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
# 1) the foreword 0.I has no English in Garnett: one bracketed editorial note stands in for it (never a translation); 2) a part without a printable first paragraph must not stop the build
if "build_pdf" in script:
    code = code.replace("GLOSSARY = [", "if LANG != 'ru' and not any(t.strip() for t in T['0.I']): T['0.I'] = ['[Garnett’s translation has no English for Dostoevsky’s foreword “From the Author” (six paragraphs); it is in the Russian edition.]'] + T['0.I'][1:]\nGLOSSARY = [", 1)
    code = code.replace('k = next(i for i, x in enumerate(ps) if "lh" not in x[:12])', 'k = next((i for i, x in enumerate(ps) if "lh" not in x[:12]), 0)', 1)
    assert "T['0.I']" in code and "), 0)" in code
g = {"__name__": "__main__", "__file__": script}
exec(compile(code, script, "exec"), g)
