#!/usr/bin/env python3
"""Runs production/pipeline/make_ru_script.py for this book, leaving the section marks ("§ ...") out of the spoken text."""
import os, sys

sys.dont_write_bytecode = True
path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "pipeline", "make_ru_script.py")
code = open(path, encoding="utf-8").read()
for old, new in (("        key = (p[\"part\"], n)\n", "        key = (p[\"part\"], n)\n        if text.startswith(\"§ \"):\n            continue\n"),
                 ("for x in p[\"paragraphs\"]))\n", "for x in p[\"paragraphs\"] if not x.startswith(\"§ \")))\n")):
    assert code.count(old) == 1, old
    code = code.replace(old, new)
sys.argv = [path, "averchenko-stories"]
exec(compile(code, path, "exec"), {"__file__": path, "__name__": "__main__"})
