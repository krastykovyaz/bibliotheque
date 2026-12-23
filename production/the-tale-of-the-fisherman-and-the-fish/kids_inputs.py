"""Shared by the four short children's books made together (fisherman, cockerel, three bears, sparrow): reads raw/source.wiki, and from the
translation, the part plan, the speakers and the scene list writes source_clean.json, translation_en.json, book.json, both voice scripts and
both Gemini voice files. Run each book's build_inputs.py from its own folder."""
import json, re


def clean_source(kind):
    """The Russian text from raw/source.wiki: only the wiki markup is stripped. Verse keeps its lines and stanzas."""
    w = open("raw/source.wiki", encoding="utf-8").read()
    if kind in ("fish", "cock"):
        end = "\n|14 октября 1833}}" if kind == "fish" else "\n|1834}}"
        t = w[w.index("{{indent|2"):w.index(end)]
        t = re.sub(r"\{\{Rfloat\|[^}]*\}\}", "", t)
        t = re.sub(r"\{\{indent\|2\|([^}]*)\}\}", r"\1", t).replace("{{indent|2}}", "")
    elif kind == "bears":
        t = w[w.index("}}\nОдна девочка") + 3:w.index("[[Категория")]
    else:
        t = w[w.index("| ТЕКСТ"):w.rindex("}}")].split("=", 1)[1]
    assert not re.search(r"\{\{|\[\[|<|''", t), "markup left"
    return ["\n".join(l.strip() for l in b.strip().split("\n")) for b in re.split(r"\n\s*\n", t.strip()) if b.strip()]


def quote_pieces(text, speakers, q):
    """Prose: narrator and quoted speech as separate pieces; `speakers` names the quotations in order."""
    out, pos, it = [], 0, iter(speakers)
    for m in re.finditer(q, text):
        before = text[pos:m.start()].strip(" —")
        if before: out.append(("NARRATOR", before))
        out.append((next(it), m.group(0)))
        pos = m.end()
    rest = text[pos:].strip().lstrip("—").strip()
    if rest: out.append(("NARRATOR", rest))
    assert next(it, None) is None, ("unused speaker", text[:40])
    return out


def build(book, kind, parts, en, verse, scenes, figures, speech, voices_en, voices_ru, intro_en, intro_ru):
    """parts: [(numeral, name, name_ru, art, [source paragraph numbers, 1-based])]
    en: the English paragraphs, one for each Russian one (verse: line for line)
    scenes: [(paragraph, first line (1 for the start), art)]
    figures: [(paragraph, after line (None = after the whole paragraph), art, caption, caption_ru)]
    speech: verse {paragraph: [(first line, last line, SPEAKER)]}; prose {paragraph: [SPEAKER, ...] in the order of the quotations}"""
    ru = clean_source(kind)
    assert len(ru) == len(en), (len(ru), len(en))
    if verse:
        for i, (a, b) in enumerate(zip(ru, en), 1):
            x, y = len(a.split("\n")), len(b.split("\n"))
            assert x == y, f"stanza {i}: {x} Russian lines, {y} English"
    assert [n for p in parts for n in p[4]] == list(range(1, len(ru) + 1))
    prefix = book["prefix"]
    S = [{"part": p[0], "paragraphs": [ru[n - 1] for n in p[4]], "other_blocks": []} for p in parts]
    T = {p[0]: [en[n - 1] for n in p[4]] for p in parts}
    json.dump(S, open("source_clean.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    json.dump(T, open("translation_en.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)

    # a new voice-script paragraph ("block") at every stanza, and inside a stanza wherever a scene or a mid-stanza picture starts
    breaks = {i: {1} for i in range(1, len(ru) + 1)}
    for n, line, _ in scenes: breaks[n].add(line)
    total_lines = {i: len(ru[i - 1].split("\n")) for i in breaks}       # prose: always 1
    for n, line, *_ in figures:
        if line and line < total_lines[n]: breaks[n].add(line + 1)

    scene_ids = {}

    def script(lang, texts, intro):
        rows, ids = [], {}

        def add(part, par, speaker, text):
            rows.append({"id": len(rows) + 1, "part": part, "paragraph": par, "speaker": speaker, "text": text})
        add(parts[0][0], 0, "NARRATOR", intro)
        for num, name, name_ru, art, nums in parts:
            k = 0
            for n in nums:
                starts = sorted(breaks[n], key=lambda x: x != 1) if not verse else sorted(breaks[n])
                if verse:
                    lines = texts[n - 1].split("\n")
                    who = ["NARRATOR"] * len(lines)
                    for a, b, sp in speech.get(n, []):
                        who[a - 1:b] = [sp] * (b - a + 1)
                    for s, e in zip(starts, starts[1:] + [len(lines) + 1]):
                        k += 1
                        ids[(n, s)] = len(rows) + 1
                        i = s - 1
                        while i < e - 1:
                            j = i
                            while j < e - 1 and who[j] == who[i]: j += 1
                            add(num, k, who[i], "\n".join(lines[i:j]))
                            i = j
                else:
                    # a scene inside a prose paragraph is given as (first words in Russian, first words in English)
                    q = r"«[^»]*»" if lang == "ru" else r"“[^”]*”"
                    text, marks = texts[n - 1], [x for x in starts if x != 1]
                    cuts = sorted((text.index(x[0 if lang == "ru" else 1]), x) for x in marks)
                    chunks = [(1, 0)] + [(x, i) for i, x in cuts]
                    who = list(speech.get(n, []))
                    for j, (key, i) in enumerate(chunks):
                        piece = text[i:chunks[j + 1][1] if j + 1 < len(chunks) else len(text)].strip()
                        k += 1
                        ids[(n, key)] = len(rows) + 1
                        m = len(re.findall(q, piece))
                        for sp, t in quote_pieces(piece, who[:m], q):
                            add(num, k, sp, t)
                        who = who[m:]
        return rows, ids

    rows, ids = script("en", en, intro_en)
    rows_ru, ids_ru = script("ru", ru, intro_ru)
    json.dump(rows, open(f"{prefix}_voice_script.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    json.dump(rows_ru, open(f"{prefix}_voice_script_ru.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    names = {p[0]: p[1] for p in parts}
    with open(f"{prefix}_voice_script.md", "w", encoding="utf-8") as f:
        cur = None
        for r in rows:
            if r["part"] != cur: cur = r["part"]; f.write(f"\n## {cur} · {names[cur]}\n\n")
            f.write(f"**{r['speaker']}**: {r['text']}\n\n")
    speakers = {r["speaker"] for r in rows} | {r["speaker"] for r in rows_ru}
    for path, v in (("voices_gemini_en.json", voices_en), ("voices_gemini.json", voices_ru)):
        assert speakers <= set(v), speakers - set(v)
        json.dump({k: {"voice": x, "style": ""} for k, x in v.items()}, open(path, "w"), indent=1)

    # PDF pictures: "after" counts the pieces of a part as printed (verse stanzas may be split for a picture, see build_pdf_verse.py)
    figs, pdf_breaks = [], {}
    for num, name, name_ru, art, nums in parts:
        count = 0
        for n in nums:
            cuts = sorted(l for m, l, *_ in figures if m == n and l and l < total_lines[n])
            if cuts: pdf_breaks.setdefault(num, {})[str(nums.index(n) + 1)] = cuts
            pieces = cuts + [total_lines[n]]
            for m, line, fa, cap, cap_ru in figures:
                if m != n: continue
                at = min(line or total_lines[n], total_lines[n])
                figs.append({"part": num, "after": count + pieces.index(at) + 1, "art": fa, "caption": cap, "caption_ru": cap_ru})
            count += len(pieces)

    book.update({"parts": [p[0] for p in parts], "names": names, "art": {p[0]: p[3] for p in parts},
                 "figures": figs, "scenes": [{"id": ids[(n, line)], "art": a} for n, line, a in scenes], "kids": True, "shot_seconds": 15})
    if pdf_breaks: book["pdf_breaks"] = pdf_breaks
    book["ru"]["names"] = {p[0]: p[2] for p in parts}
    from kids_art import REG              # name -> (function, alt text, camera focus points, effect); filled by the book's make_art script
    book["art_alt"] = {k: v[1] for k, v in REG.items()}
    book["focus"] = {k: v[2] for k, v in REG.items()}
    book["fx"] = {k: v[3] for k, v in REG.items() if v[3]}
    used = set(book["art"].values()) | {f["art"] for f in figs} | {s["art"] for s in book["scenes"]} | {book["thumb_art"]}
    assert used <= set(REG), used - set(REG)
    json.dump(book, open("book.json", "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    print(f"{len(rows)} EN rows, {len(rows_ru)} RU rows, words RU {sum(len(re.findall(r'[А-Яа-яЁё́]+(?:-[А-Яа-яЁё]+)*', x)) for x in ru)}, "
          f"EN {sum(len(re.findall(r'[A-Za-z]+(?:[’-][A-Za-z]+)*', x)) for x in en)}; pictures {len(REG)}, scenes {len(book['scenes'])}, PDF figures {len(figs)} + {len(parts)} openings; unused art: {set(REG) - used}")
