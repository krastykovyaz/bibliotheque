#!/usr/bin/env python3
"""Applies the second readers' work (review/reader_NN.json) to alignment_machine.json:
  1. splits (an English sentence cut between two Russian paragraphs), 2. English typo fixes, 3. realign blocks (only boundaries move; coverage is checked),
  4. writes review/ru_fixes_accepted.json (the Russian scan fixes accepted, see REJECT_RU), review/differences_all.json, review/applied_log.json,
  5. alignment.json (for every Russian paragraph: which of Garnett's paragraphs it draws on, and whether only a part of them) and translation_en.json
     (paragraph n = Garnett's English for Russian paragraph n; an empty string where Garnett has nothing; Garnett's words are never changed except the typo fixes of review/en_fixes_applied.json)."""
import glob, json, re
al = json.load(open("alignment_machine.json", encoding="utf-8"))
ru = {x["part"]: x["paragraphs"] for x in json.load(open("source_clean.json", encoding="utf-8"))}
REJECT_RU = set()   # content / style of the source: kept as printed
readers = [json.load(open(f, encoding="utf-8")) for f in sorted(glob.glob("review/reader_*.json"))]
log = {"skipped": [], "en_fixes": [], "splits": 0, "realign": 0}
# units per chapter: ordered list of ids -> text, with Garnett's paragraph number
U, S = {}, {}
for k, v in al.items():
    U[k] = {str(j): [u[0], u[1]] for j, u in enumerate(v["en_units"])}
    S[k] = [[str(j) for j in sp] for sp in v["spans"]]
def sortkey(i): m = re.fullmatch(r"(\d+)([a-z]?)", i); return (int(m.group(1)), m.group(2))
for d in readers:
    by = {}
    for s in d["splits"]: by.setdefault((s["chapter"], str(s["sentence"])), []).append(s)
    for (k, j), lst in by.items():
        text, par = U[k][j]; cuts = []
        for s in lst:
            if text.count(s["cut_before"]) != 1: log["skipped"].append(["split", k, j, s["cut_before"]]); continue
            cuts.append(text.index(s["cut_before"]))
        cuts = sorted(set(cuts))
        if not cuts: continue
        pieces = [text[a:b].strip() for a, b in zip([0] + cuts, cuts + [len(text)])]
        names = [j] + [j + "bcdefgh"[n] for n in range(len(pieces) - 1)]
        for nm, pc in zip(names, pieces): U[k][nm] = [pc, par]
        for sp in S[k]:
            if j in sp:
                at = sp.index(j); sp[at:at + 1] = names
        log["splits"] += len(cuts)
for d in readers:
    for x in d["en_fixes"]:
        k, j = x["chapter"], str(x["sentence"])
        cand = [i for i in U[k] if (i == j or re.fullmatch(re.escape(j) + r"[b-h]", i)) and U[k][i][0].count(x["old"]) == 1]
        if len(cand) != 1: log["skipped"].append(["en_fix", k, j, x["old"]]); continue
        U[k][cand[0]][0] = U[k][cand[0]][0].replace(x["old"], x["new"]); log["en_fixes"].append([k, cand[0], x["old"], x["new"]])
for d in readers:
    for r in d["realign"]:
        k, a, b = r["chapter"], r["ru_from"], r["ru_to"]
        new = [[str(i) for i in sp] for sp in r["spans"]]
        if len(new) != b - a + 1: log["skipped"].append(["realign len", k, a, b]); continue
        cur = sorted((i for sp in S[k][a:b + 1] for i in sp), key=sortkey); flat = [i for sp in new for i in sp]
        if flat != cur and k in S:   # a block that stops one paragraph too early: the rest goes to the next Russian paragraph (checked: the given ids must be a prefix of the extended block)
            ext = sorted((i for sp in S[k][a:b + 2] for i in sp), key=sortkey)
            if b + 1 < len(S[k]) and ext[:len(flat)] == flat:
                new = new + [ext[len(flat):]]; b += 1; cur = ext; flat = ext
        if flat != cur: log["skipped"].append(["realign ids", k, a, b, why if (why := r.get("why")) else ""]); continue
        S[k][a:b + 1] = new; log["realign"] += 1
# coverage: every sentence exactly once, in order
for k in S:
    flat = [i for sp in S[k] for i in sp]
    assert flat == sorted(U[k], key=sortkey) and len(set(flat)) == len(flat), k
# Russian fixes accepted
rf = []
for d in readers:
    for x in d["ru_fixes"]:
        if (x["chapter"], x["old"]) not in REJECT_RU: rf.append([x["chapter"], x["old"], x["new"]])
json.dump(rf, open("review/ru_fixes_accepted.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
diffs = [dict(x) for d in readers for x in d["differences"]]
json.dump(diffs, open("review/differences_all.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump(log, open("review/applied_log.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
# outputs
T, AL, empties = {}, {}, []
for k in ru:
    T[k], AL[k] = [], []
    for i, sp in enumerate(S[k]):
        txt = " ".join(U[k][s][0] for s in sp)
        paras = sorted({U[k][s][1] for s in sp})
        if ru[k][i].startswith("§ ") and not txt.startswith("§ "):
            log.setdefault("heading_mismatch", []).append([k, i, txt[:60]])
            if txt: txt = "§ " + txt
        if not txt: empties.append((k, i))
        T[k].append(txt)
        full = {p: {s for s in U[k] if U[k][s][1] == p} for p in paras}
        part = [p for p in paras if not full[p] <= set(sp)]
        AL[k].append({"ru": i, "en_paragraphs": paras, **({"partial": part} if part else {})})
# Garnett left out the foreword: our own (AI) translation of it lives in foreword_en.json
if not any(T["0.I"]): T["0.I"] = json.load(open("foreword_en.json", encoding="utf-8"))
json.dump(T, open("translation_en.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump({"note": "Paragraph n of translation_en.json is Russian paragraph n of source_clean.json. 'en_paragraphs' lists the paragraphs (0-based) of Eva Garnett's chapter (raw/en_paras.json) whose sentences make up the English of that Russian paragraph; 'partial' names those of them that are shared with a neighbouring Russian paragraph. An empty list: Garnett has no English for the paragraph (see differences.json). Garnett's words are unchanged except the typo fixes of review/applied_log.json.",
           "chapters": AL}, open("alignment.json", "w", encoding="utf-8"), ensure_ascii=False)
print(log["splits"], "splits,", log["realign"], "realign blocks,", len(log["skipped"]), "skipped,", len(log["en_fixes"]), "en fixes,", len(rf), "ru fixes,", len(diffs), "differences,", len(empties), "empty English paragraphs")
for s in log["skipped"]: print("SKIPPED", s)
