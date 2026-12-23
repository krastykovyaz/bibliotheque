#!/usr/bin/env python3
"""A Month in the Country (a play): the Russian voice script from source_clean.json. Every paragraph is either 'NAME. speech' (the name label is not read) or a stage
direction in brackets (read by the narrator, without the brackets). A direction at the start of a speech ('(язвительно) Ты думаешь?') is not read. The words
of the speeches are not changed. The 'paragraph' of each row is taken from the English script by aligning the two speaker sequences (the pipeline maps
scenes from the English script to this one by part + paragraph)."""
import difflib, json, os, re, sys, collections
HERE = os.path.dirname(os.path.abspath(__file__))
src = json.load(open(os.path.join(HERE, "source_clean.json"), encoding="utf-8"))
en = json.load(open(os.path.join(HERE, "A_Month_in_the_Country_voice_script.json"), encoding="utf-8"))
MAP = {"НАТАЛЬЯ ПЕТРОВНА": "NP", "РАКИТИН": "RAK", "БЕЛЯЕВ": "BEL", "ВЕРОЧКА": "VER", "ВЕРА": "VER", "ШПИГЕЛЬСКИЙ": "SHP", "ИСЛАЕВ": "ISL", "АННА СЕМЁНОВНА": "ANN",
       "КАТЯ": "KAT", "БОЛЬШИНЦОВ": "BOL", "ЛИЗАВЕТА БОГДАНОВНА": "LIZ", "ШААФ": "SCH", "КОЛЯ": "KOL", "МАТВЕЙ": "MAT"}
LAB = re.compile(r"^([А-ЯЁ][А-ЯЁ ]+?)\.\s*(.*)$", re.S)
LEAD = re.compile(r"^\([^)]{1,80}\)\s*")


def long_cut(t, lim=1500):
    if len(t) <= lim:
        return [t]
    sents = re.split(r"(?<=[.!?…»])\s+(?=[А-ЯЁ«—])", t)
    out, cur = [], ""
    for x in sents:
        if cur and len(cur) + 1 + len(x) > lim:
            out.append(cur); cur = x
        else:
            cur = (cur + " " + x) if cur else x
    if cur:
        out.append(cur)
    return out


rows, unknown = [], collections.Counter()
for p in src:
    items = []
    for t in p["paragraphs"]:
        m = LAB.match(t)
        if m and m.group(1) in MAP:
            body = LEAD.sub("", m.group(2).strip()).strip()
            if body and any(c.isalnum() for c in body):
                items.append((MAP[m.group(1)], body))
        elif m and m.group(1).isupper() and len(m.group(1)) > 2:
            unknown[m.group(1)] += 1
        else:
            body = t.strip()
            if body.startswith("(") and body.endswith(")"):
                body = body[1:-1].strip()
            if any(c.isalnum() for c in body):
                items.append(("NARRATOR", body))
    # paragraph numbers from the English rows: align the two speaker sequences
    eng = [r for r in en if r["part"] == p["part"]]
    a = [s for s, _ in items]; b = [r["speaker"] for r in eng]
    para = [None] * len(items)
    for blk in difflib.SequenceMatcher(None, a, b, autojunk=False).get_matching_blocks():
        for k in range(blk.size):
            para[blk.a + k] = eng[blk.b + k]["paragraph"]
    last = 1
    for i, v in enumerate(para):
        if v is None:
            para[i] = last
        last = max(last, para[i]) if para[i] is not None else last
        para[i] = last
    for (s, t), n in zip(items, para):
        for u in (long_cut(t) if len(t) > 1500 else [t]):
            rows.append({"id": len(rows) + 1, "part": p["part"], "paragraph": n, "speaker": s, "text": u})
assert not unknown, unknown
# an English paragraph without any Russian row (the alignment skipped it) gets the first Russian row that follows it, so scenes can be mapped
for part in {r["part"] for r in rows}:
    need = sorted({r["paragraph"] for r in en if r["part"] == part})
    pr = [r for r in rows if r["part"] == part]
    for k in need:
        if not any(r["paragraph"] == k for r in pr):
            nxt = next((r for r in pr if r["paragraph"] > k), None)
            if nxt is not None:
                nxt["paragraph"] = k
out = os.path.join(HERE, "A_Month_in_the_Country_voice_script_ru.json")
json.dump(rows, open(out, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(rows), "rows,", sum(len(r["text"]) for r in rows), "characters;", dict(collections.Counter(r["speaker"] for r in rows)))
# every English scene start must find a paragraph in the Russian script
pairs = {(r["part"], r["paragraph"]) for r in rows}
book = json.load(open(os.path.join(HERE, "book.json"), encoding="utf-8"))
by_id = {r["id"]: r for r in en}
miss = [sc["id"] for sc in book.get("scenes", []) if (by_id[sc["id"]]["part"], by_id[sc["id"]]["paragraph"]) not in pairs]
print("scenes without a Russian paragraph:", miss)
V = {"NARRATOR": "Charon", "NP": "Gacrux", "RAK": "Orus", "BEL": "Puck", "VER": "Leda", "SHP": "Fenrir", "ISL": "Enceladus", "ANN": "Vindemiatrix", "KAT": "Zephyr",
     "BOL": "Algenib", "LIZ": "Kore", "SCH": "Iapetus", "KOL": "Achird", "MAT": "Alnilam"}
used = {r["speaker"] for r in rows} | {r["speaker"] for r in en}
assert used <= set(V), used - set(V)
for fn in ("voices_gemini.json", "voices_gemini_en.json"):
    if not os.path.exists(os.path.join(HERE, fn)):
        json.dump({k: {"voice": v, "style": ""} for k, v in V.items() if k in used}, open(os.path.join(HERE, fn), "w", encoding="utf-8"), indent=1)
        print(fn, "written")
