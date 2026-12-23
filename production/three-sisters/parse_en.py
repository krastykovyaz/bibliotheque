#!/usr/bin/env python3
"""Julius West's English text (Project Gutenberg #7986, raw/en_raw.txt = the lines of «THE THREE SISTERS») -> raw/en_units.json:
per act a list of {k: 'sp'|'dir', who, t} where t keeps the bracketed stage directions inline as [..]. Text is kept exactly (line breaks joined with a space)."""
import json, re
raw = open("raw/en_raw.txt", encoding="utf-8").read()
acts = re.split(r"\n(?=ACT (?:I|II|III|IV)\n)", raw)
assert len(acts) == 5, len(acts)
SP = re.compile(r"^([A-Z][A-Z’' -]*[A-Z])\.\s*(.*)$", re.S)
out = {}
for blk, name in zip(acts[1:], ["I", "II", "III", "IV"]):
    paras = [re.sub(r"\s*\n\s*", " ", p.strip()) for p in re.split(r"\n\s*\n", blk) if p.strip()]
    assert paras[0] == "ACT " + name, paras[0]
    units, i = [], 1
    while i < len(paras):
        p = paras[i]
        if p.startswith("[") and p.endswith("]") and p.count("[") == 1:
            units.append({"k": "dir", "t": p[1:-1].strip()})
        elif p.startswith("[") and p.endswith("]"):
            units.append({"k": "dir", "t": p[1:-1].strip()})
        elif p.startswith("(") and p.endswith(")"):
            # West's «(..[All go out] ANFISA ..[The nurse sings] ..)»: brackets inside a direction in parentheses become sentences (brackets removed, a stop added)
            units.append({"k": "dir", "t": re.sub(r"\[([^\[\]]*)\]", lambda m: m.group(1).strip().rstrip(".") + ".", p[1:-1]).strip()})
        elif p in ("Curtain.", "Curtain"):
            units.append({"k": "dir", "t": "Curtain."})
        else:
            m = SP.match(p)
            if m and m.group(2) == "" and i + 1 < len(paras) and not SP.match(paras[i + 1]) and not paras[i + 1].startswith("["):
                units.append({"k": "sp", "who": m.group(1), "t": paras[i + 1]}); i += 1        # «MASHA.» alone, the words in the next paragraph
            elif m:
                units.append({"k": "sp", "who": m.group(1), "t": m.group(2)})
            elif units and units[-1]["k"] == "sp":      # a further paragraph of the same speech
                units[-1].setdefault("more", []).append(p)
            else:
                units.append({"k": "?", "t": p})
        i += 1
    out[name] = units
json.dump(out, open("raw/en_units.json", "w", encoding="utf-8"), ensure_ascii=False, indent=0)
for k, v in out.items():
    print(k, len(v), sum(u["k"] == "sp" for u in v), [u["t"][:80] for u in v if u["k"] == "?"])
