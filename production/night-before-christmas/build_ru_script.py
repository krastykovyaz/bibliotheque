#!/usr/bin/env python3
"""Night_Before_Christmas: the Russian voice script, made ONLY by cutting the Russian source text (source_clean.json) between the narrator and the
characters (who speaks comes from the English voice script: same parts and paragraphs, so the pipeline maps scenes by part + paragraph). The text is never
changed: the pieces put back together equal each source paragraph (asserted)."""
import json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "pipeline"))
import ru_split
# a few more verbs of speaking in the author's words (the shared list stays as it is)
ru_split.ATTR = re.compile(ru_split.ATTR.pattern[:-1] + r"|произнес|кричал|вскричал|прошептал|пропищал|настаивал|толкал|прозвучал|лепетал|пропел|простонал|шептал|пискнул|пробормотал|вопил|ворчал|твердил)", re.I)
source = json.load(open(os.path.join(HERE, "source_clean.json"), encoding="utf-8"))
en = json.load(open(os.path.join(HERE, "Night_Before_Christmas_voice_script.json"), encoding="utf-8"))
# paragraphs the automatic cut cannot place: the words at which a new piece starts (the speakers come from the English rows)
CUTS = {("II", 1): ["«Что людям", "— говорила она", "— Лгут люди", "Но мелькнувшее", "«Разве черные", "— продолжала красавица", "— так хороши", "— и, отдвигая", "Нет, хороша я!"],
        ("II", 12): ["— произнес", "«Чего тебе", "Тут она поднесла"],
        ("V", 16): ["«Сделай милость", "— наступал", "— Свинины"],
        ("V", 20): ["«Это я", "— пискнул", "— Оксана будет", "— шепнул"],
        ("V", 24): ["— сказал", "— У вас", "— Тут он"],
        ("VII", 13): ["— настаивал", "— Проси", "— шепнул", "«Возьмем"],
        ("VII", 21): ["«Что за картина", "— рассуждал", "— вот, кажется", "— продолжал он, подходя", "— еще большего", "Может быть"],
        ("VII", 47): ["— отвечал", "«Хитрый", "— подумал", "— верно"],
        ("VIII", 13): ["«А, скверная", "— закричал", "«Экая", "— повторял", "— Так кузнец", "— продолжал он задумавшись", "— таких людей", "— и, будучи"],
        ("VIII", 26): ["«А чья", "— спросил", "«Кузнеца", "— сказала ему", "«Славно", "— сказал преосвященный", "он бачь", "и дитя,"]}

def long_cut(t, lim=1500):
    """A very long narrator piece is cut at sentence ends into rows of about 1000-1500 characters (one request must stay small); the words are not changed."""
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


by = {}
for r in en:
    by.setdefault((r["part"], r["paragraph"]), []).append(r["speaker"])
norm = ru_split.norm
rows = []
for p in source:
    for n, text in enumerate(p["paragraphs"], 1):
        key = (p["part"], n)
        spk = []
        for s in by[key]:                       # the English narrator chunks of one paragraph are one narrator row here
            if not (spk and spk[-1] == s == "NARRATOR"):
                spk.append(s)
        if spk == ["NARRATOR"]:
            pieces = [text]
        elif key in CUTS:
            assert all(text.count(w) == 1 for w in CUTS[key]), key
            at = [0] + [text.index(w) for w in CUTS[key]]
            assert at == sorted(at), key
            pieces = [text[a:b] for a, b in zip(at, at[1:] + [len(text)])]
        else:
            m = []
            for k, t in ru_split.cut(text):          # a piece without a letter goes to the previous one
                if m and not any(c.isalnum() for c in t):
                    m[-1] = (m[-1][0], m[-1][1] + t)
                else:
                    m.append((k, t))
            want = ["N" if s == "NARRATOR" else "Q" for s in spk]
            if len(m) == len(spk):
                pieces = [t for _, t in m]               # the English rows decide who speaks; the cut points are the dashes
            else:
                mm = []
                for k, t in m:
                    if mm and mm[-1][0] == k and k == "N":
                        mm[-1] = (k, mm[-1][1] + t)
                    else:
                        mm.append((k, t))
                if [k for k, _ in mm] != want:
                    raise SystemExit(f"ADD CUTS {key} want {''.join(want)} got {''.join(k for k, _ in m)} {[t[:25] for _, t in m]}")
                pieces = [t for _, t in mm]
        assert len(pieces) == len(spk), (key, spk, [x[:30] for x in pieces])
        assert norm("".join(pieces)) == norm(text), key
        for s, t in zip(spk, pieces):
            for u in (long_cut(t) if s == "NARRATOR" else [t]):
                rows.append({"id": len(rows) + 1, "part": p["part"], "paragraph": n, "speaker": s, "text": u.strip()})
assert norm("".join(r["text"] for r in rows)) == norm("".join(x for p in source for x in p["paragraphs"]))
assert all(any(c.isalnum() for c in r["text"]) for r in rows)
out = os.path.join(HERE, "Night_Before_Christmas_voice_script_ru.json")
json.dump(rows, open(out, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(rows), "rows,", sum(len(r["text"]) for r in rows), "characters ->", out)
import collections
print(collections.Counter(r["speaker"] for r in rows).most_common())
print("longest row:", max(len(r["text"]) for r in rows), "characters")
