#!/usr/bin/env python3
"""Eugene Onegin: Russian text (ru.wikisource.org, parse_ru.py) + Henry Spalding's English verse (Project Gutenberg #23997, parse_en.py),
aligned stanza by stanza -> source_clean.json, translation_en.json, both voice scripts (+ .md), voices_kokoro.json, align_report.txt, stats.json.
Parts are the eight chapters (cantos).  A "unit" is one stanza (or one paragraph of a letter, or the girls' song); a unit has the same paragraph
number in both voice scripts.  A unit that exists in one language only (see ALIGN) is left out of the other language's script and PDF.
Speakers: TATYANA (her letter, ch. 3), ONEGIN (his letter, ch. 8), LENSKY (his elegy, ch. 6, XXI.3 - XXII), everything else NARRATOR.
Run in this folder: python3 build_inputs.py"""
import json, re, collections, sys
sys.dont_write_bytecode = True
import parse_ru as PR, parse_en as PE

PREFIX = "Eugene_Onegin"
PARTS = ["I", "II", "III", "IV", "V", "VI", "VII", "VIII"]
NAMES = {"I": "The Spleen", "II": "The Poet", "III": "The Country Damsel", "IV": "Rural Life", "V": "The Name-Day", "VI": "The Duel", "VII": "Moscow", "VIII": "The Great World"}
NAMES_RU = {"I": "Хандра", "II": "Поэт", "III": "Барышня", "IV": "Деревня", "V": "Именины", "VI": "Поединок", "VII": "Москва", "VIII": "Большой свет"}
ORD_EN = ["One", "Two", "Three", "Four", "Five", "Six", "Seven", "Eight"]
ORD_RU = ["первая", "вторая", "третья", "четвёртая", "пятая", "шестая", "седьмая", "восьмая"]
TITLE_EN = "Eugene Onegin. A Novel in Verse. By Alexander Pushkin."
TITLE_RU = "Александр Сергеевич Пушкин. Евгений Онегин. Роман в стихах."

# ---- the only changes to the Russian text (obvious slips of the page): (chapter, what the page has, what it should be, how many times)
FIXES_RU = [
    (3, "O свадьбе Ленского давно", "О свадьбе Ленского давно", 1),            # a Latin O in a Russian word
    (3, "Певец Пиров и грусти томной ,", "Певец Пиров и грусти томной,", 1),    # a space before a comma
    (5, "Его с разрозненной  Мальвиной", "Его с разрозненной Мальвиной", 1),    # a double space
    (7, "«Pachette!» —  Алина!", "«Pachette!» — Алина!", 1),
    (8, "Du comme il faut…   (Шишков", "Du comme il faut… (Шишков", 1),
    (8, "Madame de Staёl", "Madame de Staël", 1),                                # a Cyrillic ё inside a Latin name
]
# ---- the English: the typesetting marks of the e-text are removed (underscores for italics, footnote stars), nothing else
def clean_en(l):
    l = l.replace("_", "").replace("(*)", "")
    return re.sub(r"\s{2,}", " ", l).strip()

# ---- alignment: for each chapter a list of (RU position 1-based among the chapter's items with text, EN key)
# EN keys are Spalding's stanza numerals ("XII"), "XXXIII.a" = the stanza part, "XXXIII.L" = the letter or song part of a block he prints under one numeral.
def rng(a, b, f):
    return [(k, f(k)) for k in range(a, b + 1)]
def rom(n):
    return PR.int_to_roman(n)
ALIGN = {
    1: rng(1, 54, rom),
    2: rng(1, 40, rom),
    3: rng(1, 2, rom) + [(3, None)] + rng(4, 10, lambda k: rom(k - 1)) + rng(11, 24, rom) + rng(25, 30, lambda k: rom(k + 2)) + [(31, "XXXIII.a"), (32, "XXXIII.L")]
       + rng(33, 39, lambda k: rom(k + 1)) + [(40, "XLI.a"), (41, "XLI.L"), (42, "XLII"), (43, "XLIII")],
    4: rng(1, 25, rom) + [(26, None), (27, None)] + rng(28, 43, lambda k: rom(k - 2)),
    5: rng(1, 36, rom) + rng(37, 42, lambda k: rom(k + 2)),
    6: rng(1, 43, rom),
    7: rng(1, 52, rom),
    8: rng(1, 24, rom) + [(25, None)] + rng(26, 31, lambda k: rom(k - 1)) + [(32, "XXXI.a"), (33, "XXXI.L")] + rng(34, 52, lambda k: rom(k - 2)),
}
EN_ONLY = {3: ["X", "XXV", "XXVI"], 5: ["XXXVII", "XXXVIII"], 6: ["XLIV"]}     # Spalding's stanzas with no counterpart in the final Russian text

RU_ALL = {c: [i for i in PR.chapter(c) if i["lines"]] for c in range(1, 9)}
EN_RAW = PE.load()


def fix_ru():
    """Applies FIXES_RU to the parsed Russian; returns the list of fixes made."""
    done = []
    for c, bad, good, n in FIXES_RU:
        hit = 0
        for it in RU_ALL[c]:
            for p in it["paras"]:
                for k, l in enumerate(p):
                    if bad in l:
                        p[k] = l.replace(bad, good); hit += 1
            it["lines"] = [l for p in it["paras"] for l in p]
        assert hit == n, (bad, hit)
        done.append(f"chapter {c}: «{bad}» -> «{good}»")
    for c in RU_ALL:
        for it in RU_ALL[c]:
            for p in it["paras"]:
                for k, l in enumerate(p):
                    if l.startswith(": "):
                        p[k] = l[2:]
            it["lines"] = [l for p in it["paras"] for l in p]
    return done
FIX_LOG = fix_ru()


def en_blocks(c):
    """Spalding's blocks of chapter c by key; the three blocks that hold a stanza plus a letter/song are split."""
    out = {}
    for it in EN_RAW[c]:
        lab = it["label"]
        if (c, lab) in (("3", "XXXIII"),):
            pass
        out[lab] = it
    split = {(3, "XXXIII"): "letter", (3, "XLI"): "song", (8, "XXXI"): "letter"}
    for (cc, lab), kind in split.items():
        if cc != c: continue
        it = out.pop(lab)
        paras = it["paras"]
        assert len(paras[1]) == 1, paras[1]                    # the one-line heading ("Tattiana's Letter to Onéguine", "The Maidens' Song", ...)
        stanza = paras[0]
        body = [l for p in paras[2:] for l in p]
        out[lab + ".a"] = {"label": lab + ".a", "paras": [stanza], "lines": stanza}
        out[lab + ".L"] = {"label": lab + ".L", "paras": [body], "lines": body, "kind": kind}
    return out


def split_paras(lines, sizes):
    out, k = [], 0
    for n in sizes:
        out.append(lines[k:k + n]); k += n
    assert k == len(lines), (k, len(lines))
    return out


# ---------------------------------------------------------------- units
UNITS = {p: [] for p in PARTS}       # each: {"ru": [lines] or None, "en": [lines] or None, "kind", "label", "ru_label", "en_label", "speakers": [(speaker, a, b)] by line ranges}
REPORT = []
used_en = collections.defaultdict(set)
for c in range(1, 9):
    part = PARTS[c - 1]
    ENB = en_blocks(c)
    for rp, ek in ALIGN[c]:
        it = RU_ALL[c][rp - 1]
        en = ENB[ek] if ek else None
        if ek: used_en[c].add(ek.split(".")[0])
        kind = "stanza"
        if it["kind"] == "letter": kind = "letter"
        if it["kind"] == "song": kind = "song"
        ru_label = it["label"]
        if kind in ("letter", "song"):
            ru_paras = it["paras"]
            en_lines = [clean_en(l) for l in en["lines"]] if en else None
            en_paras = split_paras(en_lines, [len(p) for p in ru_paras]) if en_lines else [None] * len(ru_paras)
            spk = "TATYANA" if c == 3 and kind == "letter" else "ONEGIN" if c == 8 and kind == "letter" else "NARRATOR"
            for k, (rpara, epara) in enumerate(zip(ru_paras, en_paras)):
                UNITS[part].append({"ru": rpara, "en": epara, "kind": kind, "ru_label": f"{ru_label} ({k + 1})", "en_label": ek, "speakers": [(spk, 0, len(rpara), 0, len(epara) if epara else 0)]})
            continue
        ru_lines = list(it["lines"])
        en_lines = [clean_en(l) for l in en["lines"]] if en else None
        spk = [("NARRATOR", 0, len(ru_lines), 0, len(en_lines) if en_lines else 0)]
        if c == 6 and rp == 19:        # Lensky's elegy begins at line 3 «Куда, куда вы удалились»
            assert ru_lines[2].startswith("«Куда, куда") and en_lines[2].startswith("“Oh! whither")
            spk = [("NARRATOR", 0, 2, 0, 2), ("LENSKY", 2, 14, 2, 14)]
        if c == 6 and rp == 20:
            spk = [("LENSKY", 0, 14, 0, 14)]
        UNITS[part].append({"ru": ru_lines, "en": en_lines, "kind": kind, "ru_label": ru_label, "en_label": ek, "speakers": spk})
# every English block is accounted for: aligned, or listed as English-only
for c in range(1, 9):
    ENB = en_blocks(c)
    left = sorted({k.split(".")[0] for k in ENB} - used_en[c], key=lambda x: PR.roman_to_int(x))
    assert left == EN_ONLY.get(c, []), (c, left)

# ---------------------------------------------------------------- scripts, texts
def voice_rows(lang):
    rows, n = [], 0
    par = {p: 0 for p in PARTS}
    def add(part, speaker, text, new_par=True):
        nonlocal n
        if new_par: par[part] += 1
        n += 1
        rows.append({"id": n, "part": part, "paragraph": par[part], "speaker": speaker, "text": text})
    first = True
    for i, part in enumerate(PARTS):
        if first:
            add(part, "NARRATOR", TITLE_RU if lang == "ru" else TITLE_EN); first = False
        add(part, "NARRATOR", f"Глава {ORD_RU[i]}. {NAMES_RU[part]}." if lang == "ru" else f"Chapter {ORD_EN[i]}. {NAMES[part]}.")
        for u in UNITS[part]:
            par[part] += 1                                  # the unit number is shared by both languages
            lines = u[lang]
            if lines is None:
                continue
            a, b = (1, 2) if lang == "ru" else (3, 4)
            for sp in u["speakers"]:
                chunk = lines[sp[a]:sp[b]]
                text = "\n".join(chunk)
                if rows and rows[-1]["paragraph"] == par[part] and rows[-1]["speaker"] == sp[0] and rows[-1]["part"] == part and False:
                    pass
                add(part, sp[0], text, new_par=False)
    return rows
ROWS_EN, ROWS_RU = voice_rows("en"), voice_rows("ru")

T_EN, T_RU = {}, {}
HEADS = {"letter": ("§ Tatyana’s Letter to Onegin", "§ Письмо Татьяны к Онегину"), "song": ("§ The Maidens’ Song", "§ Песня девушек")}
HEAD8 = ("§ Onegin’s Letter to Tatyana", "§ Письмо Онегина к Татьяне")
for part in PARTS:
    T_EN[part], T_RU[part] = [], []
    for k, u in enumerate(UNITS[part]):
        first_of_block = k == 0 or UNITS[part][k - 1]["kind"] != u["kind"] or UNITS[part][k - 1]["en_label"] != u["en_label"]
        for lang, T in (("en", T_EN), ("ru", T_RU)):
            if u[lang] is None: continue
            if u["kind"] in ("letter", "song") and (first_of_block or u["ru_label"].endswith("(1)")):
                h = HEAD8 if part == "VIII" else HEADS[u["kind"]]
                T[part].append(h[0] if lang == "en" else h[1])
            T[part].append("\n".join(u[lang]))
source = [{"part": p, "paragraphs": T_RU[p], "other_blocks": []} for p in PARTS]
json.dump(source, open("source_clean.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump(T_EN, open("translation_en.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump(ROWS_EN, open(f"{PREFIX}_voice_script.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump(ROWS_RU, open(f"{PREFIX}_voice_script_ru.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
with open(f"{PREFIX}_voice_script.md", "w", encoding="utf-8") as f:
    cur = None
    for r in ROWS_EN:
        if r["part"] != cur:
            cur = r["part"]; f.write(f"\n## Chapter {cur} · {NAMES[cur]}\n\n")
        f.write(f"**{r['speaker']}**: {r['text']}\n\n")
V = lambda v, s: {"voice": v, "speed": s, "lang": "en-gb"}
json.dump({"NARRATOR": V("bm_george", 0.97), "TATYANA": V("bf_emma", 1.0), "ONEGIN": V("bm_lewis", 0.97), "LENSKY": V("bm_fable", 0.95)}, open("voices_kokoro.json", "w"), indent=1)

# ---------------------------------------------------------------- the paragraph number of a stanza in the voice scripts (for scenes and episodes)
FIRST_ROW = {}
for r in ROWS_EN:
    FIRST_ROW.setdefault((r["part"], r["paragraph"]), r["id"])
STANZA_PAR = {}
for part in PARTS:
    k0 = 2 if part != "I" else 3                                # paragraph 1 (of part I: 1 and 2) are the spoken title and heading
    for k, u in enumerate(UNITS[part]):
        STANZA_PAR[(part, u["ru_label"])] = k0 + k
json.dump({f"{p}|{l}": v for (p, l), v in STANZA_PAR.items()}, open("stanza_paragraphs.json", "w"), indent=0)

# ---------------------------------------------------------------- statistics and the report
wc = lambda s: len(re.findall(r"[\w’'-]+", s))
stats = {"parts": {}}
for part in PARTS:
    e = sum(wc(r["text"]) for r in ROWS_EN if r["part"] == part); ru = sum(wc(r["text"]) for r in ROWS_RU if r["part"] == part)
    stats["parts"][part] = {"en_words": e, "ru_words": ru, "en_min": round(e / 150, 1), "ru_min": round(ru / 150, 1),
                            "en_lines": sum(len(u["en"]) for u in UNITS[part] if u["en"]), "ru_lines": sum(len(u["ru"]) for u in UNITS[part] if u["ru"])}
stats["en_words"] = sum(v["en_words"] for v in stats["parts"].values()); stats["ru_words"] = sum(v["ru_words"] for v in stats["parts"].values())
stats["rows_en"], stats["rows_ru"] = len(ROWS_EN), len(ROWS_RU)
stats["speakers_en"] = collections.Counter(r["speaker"] for r in ROWS_EN)
json.dump(stats, open("stats.json", "w"), ensure_ascii=False, indent=1)
if __name__ == "__main__":
    print(json.dumps(stats, ensure_ascii=False))
    print("source fixes:"); [print("  ", x) for x in FIX_LOG]

# ---------------------------------------------------------------- align_report.txt: every pair, for the second reader and for the notes
with open("align_report.txt", "w", encoding="utf-8") as f:
    f.write("Chapter | paragraph | RU stanza (lines) first line // last line  ||  EN stanza (lines) first line // last line\n")
    for c in range(1, 9):
        part = PARTS[c - 1]
        k0 = 3 if part == "I" else 2
        for k, u in enumerate(UNITS[part]):
            ru, en = u["ru"], u["en"]
            f.write(f"{part} | {k0 + k} | RU {u['ru_label']} ({len(ru)}) {ru[0][:45]} // {ru[-1][:40]}  ||  " +
                    (f"EN {u['en_label']} ({len(en)}) {en[0][:45]} // {en[-1][:40]}" if en else "EN none (Spalding has no such stanza)") + "\n")
        for lab in EN_ONLY.get(c, []):
            e = en_blocks(c)[lab]
            f.write(f"{part} | - | RU none (not in the final Russian text)  ||  EN {lab} ({len(e['lines'])}) {e['lines'][0][:45]} // {e['lines'][-1][:40]}   [English only, left out]\n")
