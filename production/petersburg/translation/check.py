#!/usr/bin/env python3
"""check.py <chunk> [...]: paragraph counts, heading and verse shape, quotes and speaker lists of translated chunks."""
import json, os, re, sys
D = os.path.dirname(os.path.abspath(__file__))


def spans(t):
    """Top-level “…” spans as (start, end). A speech left open runs to the end of the paragraph."""
    out, depth, start = [], 0, 0
    for i, c in enumerate(t):
        if c == "“":
            if depth == 0:
                start = i
            depth += 1
        elif c == "”" and depth:
            depth -= 1
            if depth == 0:
                out.append((start, i + 1))
    if depth:
        out.append((start, len(t)))
    return out


if __name__ == "__main__":
    bad = 0
    for ch in sys.argv[1:] or sorted(f[:-5] for f in os.listdir(D + "/ru")):
        try:
            ru = json.load(open(f"{D}/ru/{ch}.json", encoding="utf-8"))
            en = json.load(open(f"{D}/en/{ch}.json", encoding="utf-8"))
            sp = json.load(open(f"{D}/speakers/{ch}.json", encoding="utf-8"))
        except Exception as e:
            print(ch, "MISSING/BROKEN", e); bad += 1; continue
        msg = []
        if len(ru) != len(en):
            msg.append(f"length ru {len(ru)} en {len(en)}")
        for i, (r, e) in enumerate(zip(ru, en)):
            if r.startswith("§ ") != e.startswith("§ "):
                msg.append(f"{i}: heading mismatch")
            if r.count("\n") != e.count("\n"):
                msg.append(f"{i}: verse line count {r.count(chr(10))+1} vs {e.count(chr(10))+1}")
            if re.search("[а-яё]{3}", e, re.I):
                msg.append(f"{i}: Cyrillic left")
            if '"' in e or "«" in e:
                msg.append(f"{i}: straight quote or guillemet")
            if len(r) > 80 and not 0.8 < len(e) / len(r) < 1.6:
                msg.append(f"{i}: length ratio {len(e)/len(r):.2f} (check nothing is missing or shifted)")
            n = len(spans(e))
            if "\n" not in e and n != len(sp.get(str(i), [])):
                msg.append(f"{i}: {n} quoted spans, {len(sp.get(str(i), []))} speaker labels")
        if msg:
            bad += 1
            print(ch, "|", "; ".join(msg[:25]))
    print("OK" if not bad else f"{bad} chunk(s) with remarks")
