#!/usr/bin/env python3
"""python3 show.py <part> [from to]: the numbered Russian paragraphs of a part with the English next to them (numbers = keys of en/<part>.py)."""
import json, sys, os
p = sys.argv[1]
ps = json.load(open("chapters_ru.json", encoding="utf-8"))[p]
ns = {}
if os.path.exists(f"en/{p}.py"): exec(open(f"en/{p}.py", encoding="utf-8").read(), ns)
a, b = (int(sys.argv[2]), int(sys.argv[3])) if len(sys.argv) > 3 else (1, len(ps))
for i in range(a, b + 1): print(f"[{i}] {ps[i-1]}\n    {ns.get('EN', {}).get(i, '')}")
