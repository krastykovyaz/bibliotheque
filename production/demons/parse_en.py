#!/usr/bin/env python3
"""raw/pg8117.txt (Project Gutenberg #8117, "The Possessed", Constance Garnett) -> raw/en_parts.json {key "P.CH": {"title", "paras"}} and raw/en_epigraph.json.
Mechanical changes only: line breaks joined, _italic_ marks dropped, '--' becomes the em dash, section numbers (I, II ...) become '§ I'; verse (short indented lines)
becomes one paragraph per line, like the Russian text; chapter-opening words printed in capitals are set in ordinary case (list in raw/caps_fixed.json)."""
import json, re, collections
t = open("raw/pg8117.txt", encoding="utf-8").read().replace("\r", "")
t = t[t.index("PART I\n\n\n\n\nCHAPTER I. INTRODUCTORY"):t.index("THE END\n") + 8]
epi_src = open("raw/pg8117.txt", encoding="utf-8").read().split("\n")[75:108]
blocks = re.split(r"\n[ \t]*\n", t)
parts, cur, part = {}, None, 0
ROM = ["I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X"]
chap_no = 0
caps_log = []
def clean(s):
    s = s.replace("_", "")
    s = s.replace("--", "—")
    s = re.sub(r"\s+", " ", s).strip()
    return s
for b in blocks:
    b0 = b.strip("\n")
    if not b0.strip(): continue
    lines = [l for l in b0.split("\n")]
    first = lines[0].strip()
    if re.fullmatch(r"PART [IVX]+", first):
        part += 1; chap_no = 0; continue
    m = re.match(r"CHAPTER ([IVX]+)\. (.*)", first)
    if m:
        chap_no += 1
        cur = f"{part}.{ROM[chap_no-1]}"
        parts[cur] = {"title": clean(" ".join(l.strip() for l in lines)[len(m.group(1)) + 10:]), "paras": []}
        continue
    if cur is None: continue
    if re.fullmatch(r"[IVX]+", first) and len(lines) == 1:
        parts[cur]["paras"].append("§ " + first); continue
    if first == "THE END": continue
    indented = all(l.startswith("  ") for l in lines)
    if indented and len(lines) > 1 and sum(len(l.strip()) for l in lines) / len(lines) < 46:
        for l in lines:
            if l.strip(): parts[cur]["paras"].append(clean(l))
        continue
    parts[cur]["paras"].append(clean(" ".join(l.strip() for l in lines)))
# subtitles in capitals right after a chapter title (Part I chapter I): merge into the title
for k, v in parts.items():
    if v["paras"] and v["paras"][0].isupper() and not v["paras"][0].startswith("§"):
        v["title"] += ": " + v["paras"].pop(0).capitalize()
# proper nouns for the caps fix
words = collections.Counter(w for v in parts.values() for p in v["paras"] for w in re.findall(r"(?<=[a-z,;] )[A-Z][a-z]+", p))
low = collections.Counter(w for v in parts.values() for p in v["paras"] for w in re.findall(r"\b[a-z]+\b", p))
def fix_caps(p):
    toks = p.split(" ")
    n = 0
    while n < len(toks):
        core = re.sub(r"[^A-Za-z'’]", "", toks[n])
        if core and core.upper() == core and (len(core) > 1 or core in ("A", "I")) and any(c.isalpha() for c in core):
            n += 1
        else: break
    if n < 2 and not (n == 1 and len(re.sub(r"[^A-Za-z]", "", toks[0])) > 2): return p
    if n == len(toks): return p
    out = []
    for i, w in enumerate(toks[:n]):
        core = re.sub(r"[^A-Za-z]", "", w)
        lw = w.lower()
        cap = (i == 0) or core in ("I",) or words.get(core.capitalize(), 0) > low.get(core.lower(), 0) or core.lower() in ("russia", "russian", "english", "french", "german")
        if core == "I": lw = w
        out.append(lw[:1].upper() + lw[1:] if cap and core != "I" else lw)
    r = " ".join(out + toks[n:])
    caps_log.append([p[:len(" ".join(toks[:n]))], r[:len(" ".join(toks[:n]))]])
    return r
for k, v in parts.items():
    v["paras"] = [fix_caps(p) if not p.startswith("§") else p for p in v["paras"]]
# epigraph
epi = []
for l in epi_src:
    s = l.strip()
    if s: epi.append(clean(s))
json.dump(parts, open("raw/en_parts.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump(caps_log, open("raw/caps_fixed.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump(epi, open("raw/en_epigraph_lines.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(parts), [len(v["paras"]) for v in parts.values()], sum(len(p.split()) for v in parts.values() for p in v["paras"]), "words")
