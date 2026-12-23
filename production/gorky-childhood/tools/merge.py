#!/usr/bin/env python3
"""review/out/<ch>.json + raw/en_sents.json + source_clean.json -> translation_en.json, alignment.json, review/differences_all.json.
Also removes the wiki heading "== Примечания ==" that parse_ru.py left at the end of two chapters."""
import json, re
R = "I II III IV V VI VII VIII IX X XI XII XIII".split()
S = json.load(open("source_clean.json"))
drop = {}
for x in S:
    drop[x["part"]] = [i for i, p in enumerate(x["paragraphs"]) if p.startswith("==")]
    assert all(i == len(x["paragraphs"]) - 1 for i in drop[x["part"]])
ES = json.load(open("raw/en_sents.json"))
T, AL, diffs, bad, stats = {}, {}, [], [], {"fix": 0, "replace": 0, "add": [], "supplement": []}
for part in S:
    k = part["part"]; ru = part["paragraphs"]; n = len(ru)
    d = json.load(open(f"review/out/{k}.json"))
    sent = [s[1] for s in ES[k]]
    for x in d.get("fixes", []):
        s = x["s"]
        if x["old"] and x["old"] in sent[s]: sent[s] = sent[s].replace(x["old"], x["new"], 1); stats["fix"] += 1
        else: bad.append((k, "fix", s, x["old"], sent[s][:80]))
    for x in d.get("replace", []): sent[x["s"]] = x["text"]; stats["replace"] += 1
    sp = {}
    for x in d.get("splits", []): sp.setdefault(x["s"], []).append(x)
    got = [[] for _ in range(n)]; owner = {}
    for i in range(n):
        v = d["map"].get(str(i))
        if not v: continue
        for a, b in (v if isinstance(v[0], list) else [v]):
            for s in range(a, b + 1):
                if s in sp: continue
                if s in owner: bad.append((k, "twice", s, owner[s], i)); continue
                owner[s] = i; got[i].append((s, 0, sent[s]))
    for s, lst in sp.items():
        text = sent[s]; cuts = []
        for x in lst:
            p = text.find(x["at"])
            if p < 0: bad.append((k, "split", s, x["at"], text)); continue
            cuts.append((p, x["ru"][0], x["ru"][1]))
        if not cuts: continue
        cuts.sort()
        pos = [0] + [c[0] for c in cuts] + [len(text)]; who = [cuts[0][1]] + [c[2] for c in cuts]
        for j, i in enumerate(who):
            piece = text[pos[j]:pos[j + 1]].strip()
            if piece: got[i].append((s, pos[j], piece)); owner[s] = i
    T[k] = [" ".join(t for _, _, t in sorted(g)) for g in got]
    AL[k] = [sorted({s for s, _, _ in g}) for g in got]
    for key, text in d.get("add", {}).items():
        i = int(key)
        if i in drop[k] or i >= n: continue
        if T[k][i]: bad.append((k, "add over text", i, T[k][i], text))
        T[k][i] = text; stats["add"].append((k, i, len(text.split())))
    for x in d.get("supplement", []):
        i, after, text = x["par"], x["after"], x["text"].strip()
        if not after: T[k][i] = (text + " " + T[k][i]).strip()
        elif after in T[k][i]:
            a, b = T[k][i].split(after, 1)
            sep = "" if text[:1] in ",;:.!?" else " "
            T[k][i] = a + after + sep + text + ("" if not b or b[:1] in " ,;:.!?\"'—)" else " ") + b
        else: bad.append((k, "supplement", i, after, T[k][i])); continue
        stats["supplement"].append((k, i, len(text.split())))
    used = set(owner)
    left = [(s, sent[s]) for s in range(len(sent)) if s not in used]
    if left: stats.setdefault("unused", {})[k] = left
    diffs += [dict(x, chapter=k) for x in d.get("differences", [])]
    if drop[k]:
        T[k] = T[k][:n - len(drop[k])]; AL[k] = AL[k][:len(T[k])]; part["paragraphs"] = ru[:len(T[k])]
    T[k] = [re.sub(r"\s+", " ", t).strip() for t in T[k]]
overrides = json.load(open("tools/overrides.json")) if __import__("os").path.exists("tools/overrides.json") else []
for k, i, old, new in overrides:
    if old and old in T[k][i]: T[k][i] = T[k][i].replace(old, new)
    elif not old: T[k][i] = new
    elif new not in T[k][i]: bad.append((k, "override", i, old, T[k][i]))
for k in T: T[k][0] = re.sub(r"^(I )?([A-Z])([A-Z]*)\b", lambda m: (m.group(1) or "") + (m.group(2).lower() if m.group(1) else m.group(2)) + m.group(3).lower(), T[k][0])
for k in T: T[k] = [re.sub(r"\bMichail\b", "Michael", t.replace("Kashmirin", "Kashirin").replace("Yaakov", "Jaakov")) for t in T[k]]   # the 1915 edition misprints the family name (Каширин) throughout
json.dump(S, open("source_clean.json", "w"), ensure_ascii=False, indent=1)
json.dump(T, open("translation_en.json", "w"), ensure_ascii=False, indent=1)
json.dump(AL, open("alignment.json", "w"))
json.dump(diffs, open("review/differences_all.json", "w"), ensure_ascii=False, indent=1)
for x in bad: print("BAD", x)
json.dump(stats, open("review/merge_stats.json", "w"), ensure_ascii=False, indent=1)
print("fix", stats["fix"], "replace", stats["replace"], "add", len(stats["add"]), sum(a[2] for a in stats["add"]), "supp", len(stats["supplement"]), sum(a[2] for a in stats["supplement"]))
print("unused", {k: [(s, t[:90]) for s, t in v] for k, v in stats.get("unused", {}).items()})
for part in S:
    k = part["part"]
    for i, (r, e) in enumerate(zip(part["paragraphs"], T[k])):
        rw, ew = len(r.split()), len(e.split())
        if not e: print("EMPTY", k, i, r[:100])
        elif (rw > 20 and ew < 1.0 * rw) or ew > 2.3 * rw + 15: print("CHK", k, i, rw, ew)
    assert len(part["paragraphs"]) == len(T[k])
print("words ru", sum(len(p.split()) for x in S for p in x["paragraphs"]), "en", sum(len(p.split()) for v in T.values() for p in v), "diffs", len(diffs))
