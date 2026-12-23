#!/usr/bin/env python3
"""en/NN.soskice.txt + en/NN.add.txt (our own translation of what Soskice lacks) -> translation_en.json and additions.json.
Our passages are marked with a dagger at their first and last line.  "@move a b" drops lines that an earlier block has put elsewhere.
Run after parse_ru.py and parse_en.py, in this folder."""
import json, os, re

EM = "\u2003"


def read_add(path):
    blocks, cur = [], None
    for l in open(path, encoding="utf-8").read().split("\n"):
        m = re.match(r"@(after|replace|move) (\d+)(?: (\d+))?\s*$", l)
        if m:
            cur = {"op": m[1], "a": int(m[2]), "b": int(m[3] or m[2]), "lines": [], "ru": None}
            blocks.append(cur)
        elif l.startswith("@ru "):
            cur["ru"] = l[4:].strip()
        elif cur is not None and cur["ru"] is None:
            cur["lines"].append(l)
        else:
            assert not l.strip(), (path, l)
    return blocks


out, log = {}, []
for p in range(1, 24):
    src = {}
    for row in open(f"en/{p:02d}.soskice.txt", encoding="utf-8").read().split("\n"):
        if row:
            n, s = row.split("\t", 1)
            src[int(n)] = s
    path = f"en/{p:02d}.add.txt"
    blocks = read_add(path) if os.path.exists(path) else []
    drop, after, ours = set(), {}, []
    for b in blocks:
        assert b["ru"], (path, b)
        if b["op"] == "move":
            drop |= set(range(b["a"], b["b"] + 1))
            continue
        lines = list(b["lines"])
        while lines and not lines[-1].strip() and b["op"] == "replace":
            lines.pop()
        verse = [i for i, l in enumerate(lines) if l.strip() and not re.fullmatch(r"_[^_]+_", l.strip())]
        v0 = lines[verse[0]]
        lines[verse[0]] = v0[:len(v0) - len(v0.lstrip())] + "†" + v0.lstrip()
        lines[verse[-1]] += " †"
        if b["op"] == "replace":
            assert not drop & set(range(b["a"], b["b"] + 1))
            drop |= set(range(b["a"], b["b"] + 1))
            after[b["a"] - 1] = after.get(b["a"] - 1, []) + lines
        else:
            after[b["a"]] = after.get(b["a"], []) + lines
        log.append({"part": str(p), "op": b["op"], "soskice_lines": [b["a"], b["b"]], "russian_lines": b["ru"], "lines": len(verse)})
    text = list(after.get(0, []))
    for n in sorted(src):
        if n not in drop:
            text.append(src[n])
        text += after.get(n, [])
    paras, cur = [], []
    def flush():
        if cur:
            paras.append("\n".join(cur)); cur.clear()
    for l in text + [""]:
        s = l.strip()
        if not s:
            flush()
        elif s == "* * *":
            flush(); paras.append("§ * * *")
        elif re.fullmatch(r"_[^_]+_", s):
            flush(); paras.append("§ " + s.strip("_"))
        else:
            lead = len(l) - len(l.lstrip(" "))
            cur.append(EM * min(8, (lead + 1) // 2) + s.replace("_", ""))
    flush()
    while paras and paras[-1] == "§ * * *":
        paras.pop()
    paras = [x for i, x in enumerate(paras) if not (x == "§ * * *" and i and paras[i - 1] == x)]
    out[str(p)] = paras

json.dump(out, open("translation_en.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump(log, open("additions.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
# part 19: the dedication, which the Russian file we cut from does not carry
T = json.load(open("source_clean.json", encoding="utf-8"))
if not T[18]["paragraphs"][0].startswith("§ Посвящается"):
    T[18]["paragraphs"].insert(0, "§ Посвящается Сергею Петровичу Боткину")
json.dump(T, open("source_clean.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
if not out["19"][0].startswith("§ Dedicated"):
    out["19"].insert(0, "§ Dedicated to Serge Petrovitch Botkin")
    json.dump(out, open("translation_en.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("our lines:", sum(x["lines"] for x in log), "in", len(log), "blocks")
print("EN lines:", sum(len(x.split("\n")) for v in out.values() for x in v if not x.startswith("§ ")))
