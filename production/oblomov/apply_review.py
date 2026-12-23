#!/usr/bin/env python3
"""Applies the second readers' work (review/reader_NN.json) to alignment_machine.json (English sentences per Part):
 - 'starts' of every Russian paragraph -> English runs (a run = from its start to the sentence before the next start in the Part; -1 = no English); coverage and order are checked;
 - English typo fixes (review/en_fixes_applied in applied_log.json), Russian scan fixes -> raw/fixes_ru.json (then clean_source.py again);
 - writes translation_en.json (paragraph n = Hogarth's English for Russian paragraph n; empty string where Hogarth has nothing), alignment.json, differences.json."""
raise SystemExit("translation_en.json is now our own translation (mt/assemble.py); this script rebuilds the old Hogarth alignment and must not overwrite it")
import glob, json, re
al = json.load(open("alignment_machine.json", encoding="utf-8"))
ru = {x["part"]: x["paragraphs"] for x in json.load(open("source_clean.json", encoding="utf-8"))}
readers = {int(f[-7:-5]): json.load(open(f, encoding="utf-8")) for f in glob.glob("review/reader_*.json")}
chunks = json.load(open("review/chunks.json"))
assert sorted(readers) == list(range(1, len(chunks) + 1)), sorted(readers)
log = {"skipped": [], "en_fixes": []}
starts = {}
for n, d in readers.items():
    for k, s in d["starts"].items(): starts[k] = s
# reconciliation of two readers: ids 305-307 render 3.VI paragraphs 61-62 (reader 12, checked against the Russian); reader 13 had also given them to 3.VII 0-4
starts["3.VII"] = [(-1 if 305 <= v <= 307 else v) for v in starts["3.VII"]]
U = {p: [list(u) for u in al[p]["en_units"]] for p in al}
for n, d in sorted(readers.items()):
    for x in d["en_fixes"]:
        part = chunks[n - 1]["part"]; j = x["sentence"]
        if U[part][j][0].count(x["old"]) != 1: log["skipped"].append(["en_fix", n, j, x["old"]]); continue
        U[part][j][0] = U[part][j][0].replace(x["old"], x["new"]); log["en_fixes"].append([part, j, x["old"], x["new"]])
rf = []
for n, d in sorted(readers.items()):
    for x in d["ru_fixes"]: rf.append([x["chapter"], x["old"], x["new"], x["ru_index"]])
json.dump(rf, open("raw/fixes_ru.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
T, AL, empties = {}, {}, 0
for part in "1234":
    keys = [k for k in ru if k.startswith(part + ".")]
    flat = [(k, i, s) for k in keys for i, s in enumerate(starts[k])]
    assert all(len(starts[k]) == len(ru[k]) for k in keys), part
    pos = [(k, i, s) for k, i, s in flat if s >= 0]
    assert [s for _, _, s in pos] == sorted(s for _, _, s in pos), part
    m = len(U[part]); assert pos[0][2] == 0, (part, pos[0])
    run = {}
    for a, (k, i, s) in enumerate(pos):
        e = pos[a + 1][2] if a + 1 < len(pos) else m
        run[(k, i)] = list(range(s, e))
    used = sorted(j for r in run.values() for j in r); assert used == list(range(m)), part
    for k in keys:
        T[k], AL[k] = [], []
        for i in range(len(ru[k])):
            r = run.get((k, i), [])
            if ru[k][i].startswith("§ "): raise SystemExit("heading paragraph in " + k)
            T[k].append(" ".join(U[part][j][0] for j in r))
            if not r: empties += 1
            paras = sorted({U[part][j][1] for j in r})
            part_ = [p for p in paras if not {j for j, u in enumerate(U[part]) if u[1] == p} <= set(r)]
            AL[k].append({"ru": i, "en_paragraphs": paras, **({"partial": part_} if part_ else {})})
json.dump(T, open("translation_en.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump({"note": "Paragraph n of translation_en.json is Russian paragraph n of source_clean.json. 'en_paragraphs' lists the paragraphs (0-based, counted through the whole Part: Hogarth's text of one Part is a single stream; raw/en_paras.json[Part]) whose sentences make up the English of that Russian paragraph; 'partial' names those of them that are shared with a neighbouring Russian paragraph or only partly used. An empty list: Hogarth has no English for the paragraph (see differences.json). Hogarth's words are unchanged except the typo fixes of applied_log.json.",
           "chapters": AL}, open("alignment.json", "w", encoding="utf-8"), ensure_ascii=False)
diffs = [dict(x, reader=n) for n, d in sorted(readers.items()) for x in d["differences"]]
json.dump({"note": "Differences between C. J. Hogarth's abridged English and Goncharov's Russian found by 18 second readers (one per chunk of 1-4 chapters). ru_index is the 0-based Russian paragraph of the chapter (or a range 'a-b'). Not exhaustive: stretches of omission are described, not every empty paragraph.", "differences": diffs}, open("differences.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump(log, open("review/applied_log.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump({n: d["summary"] for n, d in readers.items()}, open("review/summaries.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
tot = sum(len(v) for v in T.values())
words = sum(len(p.split()) for v in T.values() for p in v)
print(tot, "paragraphs,", empties, "without English,", words, "English words,", len(log["en_fixes"]), "en fixes,", len(log["skipped"]), "skipped,", len(rf), "ru fixes,", len(diffs), "differences")
print(log["skipped"])
