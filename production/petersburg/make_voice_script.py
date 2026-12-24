#!/usr/bin/env python3
"""English voice script from translation_en.json and the speaker labels made with the translation (translation/speakers_merged.json),
plus the Gemini voice lists. Every paragraph is cut at its top-level “…” spans; the pieces put together equal the paragraph."""
import json, os, re, sys, collections
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, D + "/translation")
sys.dont_write_bytecode = True
from check import spans
T = json.load(open(D + "/translation_en.json", encoding="utf-8"))
S = json.load(open(D + "/translation/speakers_merged.json", encoding="utf-8"))
ALIAS = {"LITTLE_GENTLEMAN": "MORKOVIN", "MATVEI_MORZHOV": "MORZHOV"}


def long_cut(t, lim=1500):
    if len(t) <= lim:
        return [t]
    out, cur = [], ""
    for x in re.split(r"(?<=[.!?…;”] )", t):
        if cur and len(cur) + len(x) > lim:
            out.append(cur); cur = x
        else:
            cur += x
    return out + [cur]


rows = []
for part, ps in T.items():
    for n, p in enumerate(ps, 1):
        if p.startswith("§ "):
            pieces = [("NARRATOR", p[2:])]
        else:
            pieces, at = [], 0
            lab = S[part].get(str(n - 1), [])
            for k, (a, b) in enumerate(spans(p) if "\n" not in p else []):
                who = ALIAS.get(lab[k], lab[k]) if k < len(lab) else "NARRATOR"
                if a > at:
                    pieces.append(("NARRATOR", p[at:a]))
                pieces.append((who, p[a:b])); at = b
            if at < len(p):
                pieces.append(("NARRATOR", p[at:]))
            merged = []
            for who, t in pieces:      # punctuation alone is not voiced on its own; same speaker twice is one row
                if merged and (merged[-1][0] == who or not re.search(r"\w", t)):
                    merged[-1] = (merged[-1][0], merged[-1][1] + t)
                elif merged and not re.search(r"\w", merged[-1][1]):
                    merged[-1] = (who, merged[-1][1] + t)
                else:
                    merged.append((who, t))
            pieces = merged
            assert "".join(t for _, t in pieces) == p, (part, n)
        for who, t in pieces:
            for c in long_cut(t):
                rows.append({"id": len(rows) + 1, "part": part, "paragraph": n, "speaker": who, "text": c})
json.dump(rows, open(D + "/Petersburg_voice_script.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)

# the main voices; everyone else borrows one of a few stock voices
MAIN = {"NARRATOR": "Sulafat", "APOLLON": "Schedar", "NIKOLAI": "Iapetus", "DUDKIN": "Algieba", "LIPPANCHENKO": "Algenib", "SOFYA": "Aoede",
        "LIKHUTIN": "Alnilam", "ANNA_PETROVNA": "Gacrux", "VARVARA": "Kore", "SEMYONYCH": "Charon", "MORKOVIN": "Puck", "STYOPKA": "Zubenelgenubi",
        "ZOYA": "Despina", "SHISHNARFNE": "Rasalgethi", "BRONZE_HORSEMAN": "Orus", "MAN": "Fenrir", "WOMAN": "Leda"}
WOMEN = re.compile(r"WOMAN|LADY|GIRL|MADAME|BARONESS|GOVERNESS|MAVRUSHKA|CHAMBERMAID|KAROLINA|LYUBOV")
voices = {k: {"voice": v, "style": ""} for k, v in MAIN.items()}
count = collections.Counter(r["speaker"] for r in rows)
for who, _ in count.most_common():
    if who not in voices:
        voices[who] = {"as": "WOMAN" if WOMEN.search(who) else "MAN"}
for f in ("voices_gemini.json", "voices_gemini_en.json"):
    json.dump(voices, open(D + "/" + f, "w", encoding="utf-8"), indent=1)
print(len(rows), "rows,", len(count), "speakers,", sum(len(r["text"].split()) for r in rows), "words;", count.most_common(12))

# Russian script: the shared pipeline/make_ru_script.py follows the English one. Silent lines («?..», rows of dots) have nothing to voice:
# the shared script refuses them, so they are left out of both voice scripts here (the book texts keep them).
import runpy, types
P = os.path.join(D, "..", "pipeline", "make_ru_script.py")
src = open(P, encoding="utf-8").read()
old = 'assert all(any(c.isalnum() for c in r["text"]) for r in rows)'
assert old in src
src = src.replace(old, 'rows = [r for r in rows if any(c.isalnum() for c in r["text"])]; [r.update(id=i) for i, r in enumerate(rows, 1)]')
sys.path.insert(0, os.path.dirname(P))
sys.argv = [P, "petersburg"]
exec(compile(src, P, "exec"), {"__name__": "__main__", "__file__": P})
rows = [r for r in rows if any(c.isalnum() for c in r["text"])]
for i, r in enumerate(rows, 1):
    r["id"] = i
json.dump(rows, open(D + "/Petersburg_voice_script.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
