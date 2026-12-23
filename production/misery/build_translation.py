#!/usr/bin/env python3
"""raw/pg1732.txt (Constance Garnett, «The Schoolmistress and Other Stories») -> translation_en.json, paragraph for paragraph with the Russian.
Only the typography is changed, and two misprints of the transcription are put right ("looks as his fare", "sets of"). Run in this folder."""
import re, json
L = open("raw/pg1732.txt", encoding="utf-8-sig").read().replace("\r", "")
i = L.index("\nMISERY\n\n“To whom") + len("\nMISERY\n\n")
j = i + re.search(r"\n\n\n\n+[A-Z][A-Z ’\-]+\n", L[i:]).start()
ps = [" ".join(p.split()) for p in L[i:j].split("\n\n") if p.strip()]
for a, b in (("looks as his fare", "looks at his fare"), ("hesitatingly sets of....", "hesitatingly sets off....")):
    k = [n for n, p in enumerate(ps) if a in p]; assert len(k) == 1, a; ps[k[0]] = ps[k[0]].replace(a, b)
# Garnett joins two pairs of the Russian paragraphs; they are parted again, so that both languages run paragraph for paragraph
for mark in ("“My son… er", "“My son... er", "Iona is carried away"):
    k = [n for n, p in enumerate(ps) if mark in p]
    if k:
        n = k[0]; c = ps[n].index(mark); ps[n:n + 1] = [ps[n][:c].strip(), ps[n][c:].strip()]
def typo(t):
    t = re.sub(r"([!?])\.\.\.", r"\1…", t)
    return re.sub(r"\.{3,4}", "…", t).replace(",…", ",…").replace("--", "—")
ps = [typo(p) for p in ps]
ps[0] = "§ " + ps[0].strip("“”")
ps[1] = re.sub(r"^THE ", "The ", ps[1])
ru = json.load(open("source_clean.json", encoding="utf-8"))[0]["paragraphs"]
print(len(ru), len(ps))
assert len(ru) == len(ps)
json.dump({"I": ps}, open("translation_en.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
for n, (a, b) in enumerate(zip(ru, ps)): print(n, a[:34], "|", b[:40], "|", round(len(b) / len(a), 1))
