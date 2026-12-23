#!/usr/bin/env python3
"""check_tr.py tr/07_rusya.txt [more files]: checks a translation file against the Russian source (paragraph count, cuts, speakers, scene lines, length)."""
import runpy, sys, os
sys.argv[0] = os.path.join(os.path.dirname(os.path.abspath(__file__)), "trparse.py")
runpy.run_path(sys.argv[0], run_name="__main__")
