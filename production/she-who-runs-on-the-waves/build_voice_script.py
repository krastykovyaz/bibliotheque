#!/usr/bin/env python3
"""The English voice script and the voice tables, from tr/*.txt (the "[X] " speaker tags). Run in this folder, after build_translation.py."""
import json, re, collections
S = json.load(open("source_clean.json", encoding="utf-8"))
NAME = {"H": "HARVEY", "D": "DAISY", "BI": "BICHE", "G": "GUEZ", "PH": "PHILATRE", "P": "PROCTOR", "SK": "PROCTOR", "BU": "BUTLER", "CO": "COMMISSARY",
        "SY": "SYNCRITE", "TB": "TOBOGGAN", "F": "FREZI_GRANT", "BL": "BOLT", "BO": "BOTWELL", "BA": "BAVS", "PE": "PEGGY", "MK": "MASKED_MAN", "ST": "STERS",
        "BR": "BROWN", "TR": "TRAIT", "K": "COOK", "GA": "GARDEN", "AN": "ANDERSON", "S1": "SAILOR", "S2": "SECOND_SAILOR", "SA": "SAILOR", "SA2": "SECOND_SAILOR",
        "W1": "WOMAN_1", "W2": "WOMAN_2", "W3": "WOMAN_3", "WV": "WOMAN_2", "RD": "RED_DOUBLET", "OW": "OLD_LADY", "OL": "OLD_MAN", "TV": "TOVAL", "HO": "HORATIO",
        "FM": "FAT_MAN", "BM": "BOATMAN", "CL": "CLERK", "DE": "DELIA", "YM": "YOUNG_MAN", "OM": "OLD_MAN", "PA": "PARAN", "PO": "POLICEMAN", "WO": "WOMAN_1",
        "TM": "THIN_MAN", "BR2": "BRENNER", "SV": "SERVANT"}
# quoted speech in paragraphs that carry no tag
EXTRA = {(15, 12): "G", (19, 15): "H", (20, 94): "P", (20, 95): "P", (20, 96): "P", (20, 99): "P", (20, 114): "D", (20, 116): "D", (22, 3): "WV",
         (22, 58): "BA", (25, 6): "H", (26, 7): "BI", (34, 39): "D", (34, 40): "BI", (15, 14): "HO", (16, 6): "W1"}


def pieces(t, who, strict=False):
    out, pos = [], 0
    for m in re.finditer(r"“[^”]*(?:”|$)", t):
        q, before = m.group(0), t[:m.start()].rstrip()
        if not (m.start() == 0 or before.endswith(":" if strict else (":", ",")) or re.search(r"[.,!?…—]”?$", q)):
            continue
        out.append(("NARRATOR", t[pos:m.start()])); out.append((who, q)); pos = m.end()
    if not out:
        return [(who if "“" not in t and who != "NARRATOR" else "NARRATOR", t)]
    out.append(("NARRATOR", t[pos:]))
    res = []
    for s, x in out:
        x = x.strip()
        if not x:
            continue
        if not any(c.isalnum() for c in x) and res:
            res[-1] = (res[-1][0], res[-1][1] + " " + x)
        elif res and res[-1][0] == s:
            res[-1] = (s, res[-1][1] + " " + x)
        else:
            res.append((s, x))
    return res


def long_cut(t, lim=1500):
    out, cur = [], ""
    for x in re.split(r"(?<=[.!?…”])\s+(?=[A-Z“])", t):
        if cur and len(cur) + 1 + len(x) > lim:
            out.append(cur); cur = x
        else:
            cur = (cur + " " + x) if cur else x
    return out + [cur]


rows = []
for i, x in enumerate(S, 1):
    for n, line in enumerate(open(f"tr/{i:02d}.txt", encoding="utf-8").read().strip().split("\n"), 1):
        m = re.match(r"^\[([A-Z0-9]+)\] ", line)
        tag, t = (m.group(1), line[m.end():]) if m else (EXTRA.get((i, n)), line)
        if t.startswith("§ "):
            tag, t = None, t[2:]
        who = NAME[tag] if tag else "NARRATOR"
        got = pieces(t, who, bool(tag) and not m)
        assert re.sub(r"\s", "", "".join(y for _, y in got)) == re.sub(r"\s", "", t), (i, n)
        for s, y in got:
            for u in long_cut(y):
                rows.append({"id": len(rows) + 1, "part": x["part"], "paragraph": n, "speaker": s, "text": u})
for r in rows:      # the voice heard at the card table
    if (r["part"], r["paragraph"]) == ("IV", 25) and "runs on the waves" in r["text"] and r["speaker"] == "STERS":
        r["speaker"] = "FREZI_GRANT"
P = "She_Who_Runs_on_the_Waves"
json.dump(rows, open(f"{P}_voice_script.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
count = collections.Counter(r["speaker"] for r in rows)
print(len(rows), "rows,", sum(len(r["text"]) for r in rows), "characters;", dict(count))

FEMALE = {"DAISY", "BICHE", "FREZI_GRANT", "PEGGY", "WOMAN_1", "WOMAN_2", "WOMAN_3", "OLD_LADY", "DELIA"}
EN = {"NARRATOR": "bm_george", "HARVEY": "bm_lewis", "DAISY": "bf_emma", "BICHE": "bf_isabella", "FREZI_GRANT": "bf_alice", "PEGGY": "bf_lily"}
male, female = ["bm_daniel", "bm_fable", "am_michael", "am_eric", "am_liam"], ["bf_emma", "bf_lily", "bf_alice"]
kok, k, f = {}, 0, 0
for sp, _ in count.most_common():
    if sp in EN:
        v = EN[sp]
    elif sp in FEMALE:
        v = female[f % len(female)]; f += 1
    else:
        v = male[k % len(male)]; k += 1
    kok[sp] = {"voice": v, "speed": 0.95 if sp == "NARRATOR" else 1.0, "lang": "en-us" if v.startswith("a") else "en-gb"}
json.dump(kok, open("voices_kokoro.json", "w", encoding="utf-8"), indent=1)
