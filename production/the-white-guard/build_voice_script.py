#!/usr/bin/env python3
"""The English and Russian voice scripts and the voice tables. Run in this folder.
Speech is split from narration. A speaker is named only where the text itself says who speaks (a speech verb beside a name in the
same paragraph, or a lead-in ending with a colon that names one person); every other line of speech stays with NARRATOR."""
import json, re, collections
RU = {x["part"]: x["paragraphs"] for x in json.load(open("source_clean.json", encoding="utf-8"))}
EN = json.load(open("translation_en.json", encoding="utf-8"))
PEOPLE = {"TURBIN": r"(?:Doctor )?Turbin|Alexei(?: Vasilyevich)?|Alyosha|the doctor", "ELENA": r"Elena(?: Vasilyevna)?|Lena|Lenochka",
          "NIKOLKA": r"Nikolka|Nikol\b|Nikolai Turbin", "MYSHLAEVSKY": r"Myshlaevsky|Viktor|Vitka", "SHERVINSKY": r"Shervinsky",
          "KARAS": r"Karas", "TALBERG": r"Talberg", "LARIOSIK": r"Lariosik", "VASILISA": r"Vasilisa|Lisovich", "WANDA": r"Wanda(?: Mikhailovna)?",
          "ANYUTA": r"Anyuta", "NAI_TURS": r"Nai-Turs|Nai\b|Nai’s", "MALYSHEV": r"Malyshev", "STUDZINSKY": r"Studzinsky", "KOZYR": r"Kozyr(?:-Leshko)?",
          "BOLBOTUN": r"Bolbotun", "SHPOLYANSKY": r"Shpolyansky", "RUSAKOV": r"Rusakov", "SHCHUR": r"Shchur", "JULIA": r"Julia|Reiss", "IRINA": r"Irina"}
ANY = "|".join(f"(?P<{k}>{v})" for k, v in PEOPLE.items())
VERB = (r"(?:said|asked|answered|replied|shouted|cried|whispered|muttered|began|continued|went on|put in|remarked|observed|added|exclaimed|"
        r"groaned|growled|grumbled|roared|yelled|sang|sighed|repeated|responded|objected|explained|inquired|ordered|snapped|hissed|wheezed|"
        r"spoke|interrupted|agreed|screamed|called|croaked|murmured|bellowed|hissed|barked|drawled|sobbed|wailed|interposed|declared)")
QUOTE = re.compile(r"“[^”]*(?:”|$)")


def who(part, n):
    t = EN[part][n]
    bare = " | ".join(QUOTE.split(t))
    found = set()
    for pat in (rf"\b{VERB}\b(?:\s+\w+ly)?\s+(?:{ANY})", rf"\b(?:{ANY})(?:\s+\w+ly)?\s+{VERB}\b"):
        for m in re.finditer(pat, bare):
            found.add(m.lastgroup or next(k for k, v in m.groupdict().items() if v))
    if len(found) == 1:
        return found.pop()
    if not found and n and EN[part][n - 1].rstrip().endswith(":"):
        near = {next(k for k, v in m.groupdict().items() if v) for m in re.finditer(ANY, QUOTE.sub(" ", EN[part][n - 1]))}
        if len(near) == 1:
            return near.pop()
    return "NARRATOR"


def cut_en(t, sp):
    out, pos = [], 0
    for m in QUOTE.finditer(t):
        q, before = m.group(0), t[:m.start()].rstrip()
        if not (m.start() == 0 or before.endswith((":", ",")) or re.search(r"[.,!?…—]”?$", q)):
            continue                      # a title or a quoted word inside the narration
        out += [("NARRATOR", t[pos:m.start()]), (sp, q)]
        pos = m.end()
    return out + [("NARRATOR", t[pos:])]


def cut_ru(t, sp):
    if not t.startswith("— "):
        return [("NARRATOR", t)]
    marks, speech, start, out = list(re.finditer(r"(?<=[,.!?…:]) (?=— )", t)), True, 0, []
    for m in marks:
        nxt = t[m.end() + 2:]
        if speech and nxt[:1].islower():
            turn = True
        elif not speech and t[m.start() - 1] in ",.:":
            turn = True
        else:
            turn = False
        if turn:
            out.append((sp if speech else "NARRATOR", t[start:m.start()]))
            speech, start = not speech, m.end()
    return out + [(sp if speech else "NARRATOR", t[start:])]


def join(got):
    res = []
    for s, x in got:
        x = x.strip()
        if not x:
            continue
        if res and (res[-1][0] == s or not any(c.isalnum() for c in x)):
            res[-1] = (res[-1][0], res[-1][1] + " " + x)
        else:
            res.append((s, x))
    return res


def long_cut(t, lim=1500):
    out, cur = [], ""
    for x in re.split(r"(?<=[.!?…”»])\s+(?=[A-ZА-ЯЁ“«—])", t):
        if cur and len(cur) + 1 + len(x) > lim:
            out.append(cur); cur = x
        else:
            cur = (cur + " " + x) if cur else x
    return out + [cur]


def script(T, cut, path):
    rows = []
    for part, ps in T.items():
        for n, t in enumerate(ps):
            if t.strip() == "*":
                continue
            song = t.startswith("§ ")
            body = t[2:] if song else t
            got = [("NARRATOR", body)] if song else join(cut(body, who(part, n)))
            assert re.sub(r"\s", "", "".join(y for _, y in got)) == re.sub(r"\s", "", body), (part, n + 1)
            for s, y in got:
                for u in long_cut(y):
                    rows.append({"id": len(rows) + 1, "part": part, "paragraph": n + 1, "speaker": s, "text": u})
    json.dump(rows, open(path, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(path, len(rows), "rows,", sum(len(r["text"]) for r in rows), "characters")
    return collections.Counter(r["speaker"] for r in rows)


P = "The_White_Guard"
count = script(EN, cut_en, f"{P}_voice_script.json")
count += script(RU, cut_ru, f"{P}_voice_script_ru.json")
print(dict(count))
GEMINI = {"NARRATOR": "Charon", "TURBIN": "Iapetus", "ELENA": "Gacrux", "NIKOLKA": "Puck", "MYSHLAEVSKY": "Fenrir", "SHERVINSKY": "Sadachbia",
          "KARAS": "Umbriel", "TALBERG": "Schedar", "LARIOSIK": "Achird", "VASILISA": "Enceladus", "WANDA": "Vindemiatrix", "ANYUTA": "Leda",
          "NAI_TURS": "Orus", "MALYSHEV": "Alnilam", "STUDZINSKY": "Rasalgethi", "KOZYR": "Algenib", "BOLBOTUN": "Algieba",
          "SHPOLYANSKY": "Zubenelgenubi", "RUSAKOV": "Sadaltager", "SHCHUR": "Achird", "JULIA": "Aoede", "IRINA": "Kore"}
tab = {s: {"voice": GEMINI[s], "style": ""} for s, _ in count.most_common()}
for f in ("voices_gemini.json", "voices_gemini_en.json"):
    json.dump(tab, open(f, "w", encoding="utf-8"), indent=1)
FEMALE = {"ELENA": "bf_emma", "WANDA": "bf_lily", "ANYUTA": "bf_alice", "JULIA": "bf_isabella", "IRINA": "bf_lily"}
male, kok, k = ["bm_lewis", "bm_daniel", "bm_fable", "am_michael", "am_eric", "am_liam"], {}, 0
for s, _ in count.most_common():
    if s == "NARRATOR":
        v = "bm_george"
    elif s in FEMALE:
        v = FEMALE[s]
    else:
        v = male[k % len(male)]; k += 1
    kok[s] = {"voice": v, "speed": 0.95 if s == "NARRATOR" else 1.0, "lang": "en-us" if v.startswith("a") else "en-gb"}
json.dump(kok, open("voices_kokoro.json", "w", encoding="utf-8"), indent=1)
