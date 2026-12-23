#!/usr/bin/env python3
"""raw/en_parts.json (en.wikisource.org text of the 1920 Koteliansky and Cannan translation, taken from OCR) -> raw/en_clean.json.
1. FIXES: obvious OCR errors, each listed (part, paragraph, old -> new) and asserted to be present. Only misread letters, split words and stray marks are corrected: no word of the translation is changed.
2. punctuation: spaces before ! ? ; : , removed, ". . ." -> "…", straight quotes -> typographic quotes (per paragraph, a paragraph that ends with an open quote continues in the next one).
3. alignment with the Russian paragraphs (ALIGN): paragraphs that the translators cut in two are joined, the one Russian paragraph that the 1920 text leaves out is left as an empty slot.
Writes raw/fixes_en.json (the list that is shown in the report)."""
import json, re
en = {x["part"]: x["paragraphs"] for x in json.load(open("raw/en_parts.json", encoding="utf-8"))}
log = []

# (part, paragraph, old, new): paragraph numbers are those of raw/en_parts.json, before the alignment below
FIXES = [
 ("I", 15, "God! '", 'God!"'), ("I", 22, "A f liking", "A liking"), ("I", 22, "monoto nous", "monotonous"), ("I", 13, "talk ing", "talking"),
 ("I", 27, "some how", "somehow"), ("I", 28, "some how", "somehow"), ("I", 27, "fire place", "fireplace"), ("I", 27, "stair cases", "staircases"), ("I", 30, "news papers", "newspapers"),
 ("I", 36, "nickered", "flickered"), ("I", 14, "room end compete", "room and compete"), ("II", 2, "easting of", "casting of"),
 ("II", 25, "hand. ' But", 'hand. "But'), ("IV", 2, ".*'", '."'), ("IV", 14, "Blagavo", "Blagovo"), ("VI", 1, "Blagavo", "Blagovo"),
 ("IV", 12, "charm ing", "charming"), ("V", 2, "made nay life", "made my life"), ("V", 6, "with out", "without"), ("V", 11, "ochre! '", 'ochre!"'),
 ("VI", 4, "productive? '", 'productive?"'), ("VI", 5, "'\"We talked", "We talked"), ("VI", 6, "with out", "without"), ("VI", 17, "our selves", "ourselves"), ("VI", 23, "with out", "without"),
 ("VI", 12, "' possible '", "‘possible’"), ("VI", 14, "'not knowing'", "‘not knowing’"), ("VI", 14, "'knowing'", "‘knowing’"),
 ("VII", 6, "Barely a clay", "Rarely a day"), ("VII", 16, "happen! '", 'happen!"'), ("VII", 47, "' one.'", "‘one.’"), ("VII", 49, "to science!", 'to science!"'), ("VII", 50, "talk about it.", 'talk about it."'), ("VII", 53, "cultivate 'convictions", "cultivate convictions"),
 ("VIII", 3, "upset end could", "upset and could"), ("VIII", 5, "thirteeen", "thirteen"), ("VIII", 12, ": 'Your", ": ‘Your"),
 ("IX", 1, "Badish's", "Radish's"), ("IX", 5, "Yictorovna", "Victorovna"), ("IX", 19, "Yictorovna", "Victorovna"), ("VII", 20, "Yictorovna", "Victorovna"), ("VII", 23, "Yictorovna", "Victorovna"),
 ("X", 8, "'our Misail.'", "‘our Misail.’"), ("X", 15, "gar den", "garden"),
 ("XII", 5, "Cheprahov", "Cheprakov"), ("XII", 6, ": ' Here guard ! Here ! '", ': ‘Here guard! Here!’'), ("XII", 7, "and lie wailed", "and he wailed"), ("XII", 18, "wretches ! '", 'wretches!"'), ("XII", 25, "badly ! '", 'badly!"'),
 ("XIII", 17, "'You have a wife.'", "‘You have a wife.’"), ("XIII", 17, "'You are obliged to live at home with your wife.'", "‘You are obliged to live at home with your wife.’"),
 ("XIII", 15, "with out", "without"), ("XIII", 21, "silence. f They", 'silence. "They'), ("XIII", 27, "oould", "could"),
 ("XV", 3, "bright end warm", "bright and warm"), ("XVI", 24, "out side", "outside"), ("XVI", 37, "I eat near", "I sat near"), ("XVI", 40, "young est", "youngest"), ("XVI", 40, "up stairs", "upstairs"),
 ("XVII", 2, "worrying : 'What", "worrying: ‘What"), ("XVII", 2, "week.' 'The", "week.’ ‘The"), ("XVII", 2, "oversalted !'", "oversalted!’"), ("XVII", 6, "Azhougins'", "Azhoguins'"),
 ("XVII", 25, "superstititions", "superstitions"), ("XVIII", 1, "avoiding-", "avoiding"), ("XIX", 4, ": 'Everything passes.'", ": ‘Everything passes.’"),
 ("III", 23, "brea'th", "breath"),
 ("IX", 5, '"I have always remembered', "I have always remembered"), ("XII", 1, '"When I was busy', "When I was busy"),   # stray opening quotes in the narration (the Russian has none)
 ("XII", 14, "I'll go with you.", 'I\'ll go with you."'), ("XIII", 19, "when she was young.", 'when she was young."'), ("XVII", 24, "at once. . . .", 'at once. . . ."'), ("XIX", 18, "Are you sorry for her?", 'Are you sorry for her?"'),
 # ---- second reading: checked against the two independent OCR texts of the 1920 print (raw/en_a.txt, raw/en_b.txt)
 # dashes that the wiki text lost (both OCR texts have a dash there)
 ("II", 36, "hill that was", "hill—that was"), ("III", 4, "embarrassment physical", "embarrassment—physical"),
 ("III", 9, "agony I can", "agony—I can"), ("III", 9, "my cage and some", "my cage—and some"),
 ("III", 26, "peasant an idiot", "peasant—an idiot"), ("III", 28, "blinking the habit", "blinking—the habit"),
 ("V", 3, "barefoot and found", "barefoot—and found"), ("VI", 10, "moral law would", "moral law—would"),
 ("VI", 27, "painters which", "painters—which"), ("VII", 47, "currents all", "currents—all"), ("VII", 47, "interests and one", "interests—and one"),
 ("VII", 58, "tea-chest the keys", "tea-chest—the keys"), ("IX", 17, "abroad duty free", "abroad—duty free"),
 ("XII", 29, "garden dew", "garden—dew"), ("XIII", 17, "Dubechnia he is rich", "Dubechnia—he is rich"),
 ("XIII", 21, "Kurilovka what about", "Kurilovka—what about"), ("XIII", 23, "convincingly and this", "convincingly—and this"),
 ("XV", 4, "for it all honour", "for it—all honour"), ("XVII", 25, "day Monday", "day—Monday"),
 ("XIX", 50, "man not one", "man—not one"), ("XX", 11, "behind on purpose", "behind—on purpose"),
 # misplaced or stray quotation marks and stray marks
 ("II", 8, '"Without taking', "Without taking"), ("II", 15, 'hands"—then', 'hands—"then'), ("III", 3, 'butter. "Or', 'butter." Or'),
 ("VI", 5, "—.the", "—the"), ("VI", 14, "‘knowing’ I am", "‘knowing.’ I am"),
 ("VIII", 12, 'agree with him."', "agree with him.'\""), ("IX", 21, "my; sister", "my sister"), ("XII", 30, 'right ! "she', 'right ! " she'),
 ("XV", 3, "creaking!", "creaking"), ("XVI", 22, "dark window", "dark window."), ("XVI", 42, '::"Why', '"Why'),
 ("XIX", 35, "began? to", "began to"), ("XIX", 39, "his. desk", "his desk"),
 # letters misread or words wrongly split or run together
 ("III", 8, "gold finches", "goldfinches"), ("III", 10, "catch some thing", "catch something"),
 ("V", 2, "ret-hot", "red-hot"), ("V", 2, "every thing", "everything"), ("V", 13, "you 'm sorry", "you I'm sorry"),
 ("VI", 17, "for him self", "for himself"), ("VII", 6, "work men", "workmen"), ("VII", 49, "know ledge", "knowledge"),
 ("VII", 53, "took of?", "took off"), ("VII", 58, "side board", "sideboard"), ("VIII", 2, "him self", "himself"),
 ("IX", 1, "Some times", "Sometimes"), ("X", 3, "be ginning", "beginning"), ("X", 5, "em braced", "embraced"),
 ("XII", 8, "an other", "another"), ("XVII", 4, "No a bit", "Not a bit"), ("XVII", 5, "her self", "herself"), ("XIX", 51, "your self", "yourself"),
 # spelling and wording that the wiki text had changed away from the print (both OCR texts agree with the print)
 ("VI", 9, "fulfillment", "fulfilment"), ("XVII", 19, "someone", "some one"), ("VIII", 2, "to morrow", "to-morrow"),
 ("VI", 27, "rallies", "railies"), ("X", 16, "I used go", "I used to go"), ("XII", 29, "sky. and", "sky, and"),
 # a stop or a comma that is missing or stray in the print (checked against the Russian)
 ("VII", 13, "no time However", "no time. However"), ("VII", 34, "she, got", "she got"), ("VII", 41, "I too, drank", "I too drank"),
 ("VIII", 14, 'extreme measures,"', 'extreme measures."'), ("IX", 8, "unsatisfied Does", "unsatisfied? Does"), ("IX", 18, "and Drinking", "and drinking"),
 ("XVII", 15, "mistake You", "mistake. You"), ("XIX", 44, "traditions, must", "traditions must"),
]
for part, n, old, new in FIXES:
    p = en[part][n - 1]
    assert p.count(old) >= 1, (part, n, old)
    en[part][n - 1] = p.replace(old, new)
    log.append({"part": part, "paragraph": n, "old": old, "new": new})
# more split words, murder (shouted in syllables is not in the Russian: the translators wrote it with a hyphen at a line end)
for part, ps in en.items():
    for n, p in enumerate(ps, 1):
        for old, new in (("Mur der", "Murder"), ("Mur- der", "Murder")):
            if old in p:
                ps[n - 1] = p = p.replace(old, new); log.append({"part": part, "paragraph": n, "old": old, "new": new})
        if re.search(r'" railies "', p) or re.search(r'"railies', p):
            pass

def tidy(p):
    p = re.sub(r"\s+([!?;:,])", r"\1", p)
    p = re.sub(r"\.\s?\.\s?\.\s?\.?", "…", p)         # ". . ."  ->  "…"
    p = re.sub(r"…\s+\.", "…", p)
    p = re.sub(r"([a-z])…", r"\1…", p)
    p = re.sub(r"\s*—\s*", "—", p)
    return p.strip()

def smart(p):
    out, openq = [], True
    for i, ch in enumerate(p):
        if ch == '"':
            out.append("“" if openq else "”"); openq = not openq
        else:
            out.append(ch)
    p = "".join(out)
    p = re.sub(r"“\s+", "“", p); p = re.sub(r"\s+”", "”", p)
    p = p.replace("'", "’")
    return p

for part, ps in en.items():
    for n, p in enumerate(ps):
        ps[n] = smart(tidy(p))

# ---- alignment with the Russian paragraphs
ALIGN = {
  "I":    ("join", 22, 23),     # the Russian has one paragraph (about the wish to work with the hands), the English cut it after "intellectual work."
  "VIII": ("join", 9, 10),      # the Russian has one paragraph (the butcher's shop), the English cut it before "Raising and dropping his formidable axe"
  "III":  ("join", 8, 9),       # the Russian has one paragraph (Cheprakov, the school friend), the English cut it before "We beat up flocks of starlings"
  "XIX":  ("gap", 27),          # the Russian paragraph "— Что же делать, — пошутил доктор, — надо быть кому-нибудь и в аду." is not in the 1920 translation
}
for part, a in ALIGN.items():
    if a[0] == "join":
        _, i, j = a
        en[part][i - 1] = en[part][i - 1] + " " + en[part][j - 1]
        del en[part][j - 1]
    else:
        en[part].insert(a[1] - 1, "")
json.dump([{"part": k, "paragraphs": v} for k, v in en.items()], open("raw/en_clean.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump(log, open("raw/fixes_en.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
ru = {x["part"]: x["paragraphs"] for x in json.load(open("raw/ru_parts.json", encoding="utf-8"))}
for k in en:
    print(k, len(en[k]), len(ru[k]), "OK" if len(en[k]) == len(ru[k]) else "MISMATCH")
print(len(log), "fixes")
