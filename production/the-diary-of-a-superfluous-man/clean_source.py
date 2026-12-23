#!/usr/bin/env python3
"""raw/wikisource.wiki (ru.wikisource.org, «Дневник лишнего человека (Тургенев)»; it is taken there from az.lib.ru) -> source_clean.json.
Compared word for word and sign for sign with raw/az_lib_ru.html (az.lib.ru/t/turgenew_i_s/text_0062.shtml, cp1251): the same text. Corrections (scan errors):
  FIXES below. Left as published: «дирами / в дирах» (both copies), the pre-reform spelling of the scribbled note at the end, the Russian gloss of the German verse and the
  translations of the French words in the notes of the wiki are NOT part of the text and are dropped; the final line «1849» (date of writing) is dropped.
The author's twelve dated entries are the twelve parts; each date line is the first paragraph of its part and is marked «§ » (the build files read it as a heading)."""
import html, json, re

FIXES = [("До завтра,\n", "До завтра.\n"), ("пососёшь- как", "пососёшь — как"), ("предводитель- господин", "предводитель — господин"),
         ("снегирей?»-\"Я предпочитаю чижей\",", "снегирей?» — «Я предпочитаю чижей»,"), ("на Другой день", "на другой день"),
         ("существо!»-восклицал", "существо!» — восклицал"), ("— -теперь я понимаю", "— теперь я понимаю"), ("всё потерял- Нет", "всё потерял. Нет"),
         ("не произносил. звука", "не произносил звука"), ("а во-вторых-бревенчатый", "а во-вторых — бревенчатый"), ("приняв это решение. уверял", "приняв это решение, уверял"),
         ("невыразимо глупо:", "невыразимо глупо."), ("счастливы!»-как вдруг", "счастливы!» — как вдруг"), ("приготовления: Один косметик", "приготовления: один косметик"),
         ("да-. же", "даже"), ("начала вдруг- от изумления", "начала вдруг — от изумления"), ("\"то тот невольно", "что тот невольно"), ("которое. странным образом", "которое, странным образом"),
         ("моего врага-в это", "моего врага — в это"), ("раз-с её маменькой", "раз — с её маменькой"), ("«Она погибла!»-воскликнул", "«Она погибла!» — воскликнул"),
         ("«А? это вы?»-и тотчас", "«А? это вы?» — и тотчас"), ("наконец -в беседку", "наконец в беседку"), ("её нс находили", "её не находили"), ("— Ив самом деле", "— И в самом деле"),
         ("притом БЫ мне его", "притом вы мне его"), ("из моей засады, Бизьменков", "из моей засады. Бизьменков"), ("песнь, -песнь", "песнь — песнь"), ("как берёг от взоров", "как берег от взоров"),
         ("придётся умереть, Я взял", "придётся умереть. Я взял"),
         ("— Ас Лизаветой Кирилловной он..,", "— А с Лизаветой Кирилловной он…"), ("князь. позвольте", "князь, позвольте"), ("0-ох, батюшка", "О-ох, батюшка"),
         ("наблюдал за ним< День был великолепный-не хуже", "наблюдал за ним. День был великолепный — не хуже"),   # both copies: a full stop scanned as «<», a dash as «-»
         ("терпеть не моту…", "терпеть не могу…"),            # az.lib.ru: «не могу»
         ("Терентьевна, О-ох", "Терентьевна. О-ох")]           # az.lib.ru: full stop, like «Я.» «Она.» after it
raw = open("raw/wikisource.wiki", encoding="utf-8").read()
body = raw.split('<div class="text">')[1].split("== Примечания")[0]
body = re.sub(r"<ref[^>]*>.*?</ref>", "", body, flags=re.S)                    # footnotes: editors' glosses
body = re.sub(r"\{\{lang(?:-\w+)?\|(?:\w+\|)?([^{}]*)\}\}", r"\1", body)
body = re.sub(r"\{\{Razr\|([^}]*)\}\}", r"\1", body)
body = re.sub(r"\{\{poemx1\|\|(.*?)\|\}\}", lambda m: re.sub(r"\s*\n\s*", " ", m.group(1).strip()), body, flags=re.S)
body = body.replace('<div style="text-align: center;">', "").replace("</div>", "").replace("&nbsp;", " ").replace("''", "")
bad = [f for f, t in FIXES if body.count(f) != 1]
assert not bad, bad
for f, t in FIXES:
    body = body.replace(f, t)
body = body.replace("Н *", "Н*")                                                  # «князь Н*»: a space scanned into the asterisk
assert not re.search(r"\{\{|\}\}|<|&\w+;", body), re.findall(r".{20}(?:\{\{|\}\}|<|&\w+;).{20}", body)
paras = [re.sub(r"\s+", " ", p).strip() for p in body.split("\n")]
paras = [p for p in paras if p]
# paragraphs cut in the middle of a sentence (a page break in the old scan) are joined
j = []
for p in paras:
    if j and (p[0].islower() and j[-1][-1] not in ".!?…»:" and not j[-1].startswith("§") or j[-1].endswith("Бизьменков, вероятно, сказал")):
        print("joined:", j[-1][-30:], "+", p[:30]); j[-1] += " " + p
    else:
        j.append(p)
paras = j
assert paras[-1] == "1849"; paras.pop()
parts, DATE = [], re.compile(r"^(Сельцо Овечьи Воды\. )?\d+ (марта|апреля)\b")
for p in paras:
    if len(p) < 70 and DATE.match(p):
        parts.append({"part": None, "paragraphs": ["§ " + p]})
    else:
        parts[-1]["paragraphs"].append(p)
ROM = ["I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X", "XI", "XII"]
assert len(parts) == 12
for r, x in zip(ROM, parts):
    x["part"] = r

# check against the az.lib.ru copy
def tok(s):
    s = s.replace("ё", "е").replace("Ё", "Е").replace("’", "'").replace("„", '"').replace("“", '"').replace("§ ", "")
    s = re.sub(r"[—–]|--", " - ", s).replace("«", '"').replace("»", '"').replace("…", "...")
    return re.findall(r"[^\W_]+|[^\w\s]", s)
d = open("raw/az_lib_ru.html", "rb").read().decode("cp1251", errors="replace")
d = d[d.index("Сельцо Овечьи"):]; d = d[:d.index("1849") + 4]
d = html.unescape(re.sub(r"<[^>]*>", " ", d))
a = tok(d)
d = d.replace("ним< День", "ним. День")
w = tok(" ".join(p for x in parts for p in x["paragraphs"]) + " 1849")
import difflib
bad = [(op, " ".join(w[i1 - 3:i2 + 3]), " ".join(a[j1 - 3:j2 + 3])) for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, w, a, autojunk=False).get_opcodes() if op != "equal"]
for b in bad:
    print("differs from az.lib.ru:", b)
json.dump(parts, open("source_clean.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print([len(x["paragraphs"]) for x in parts], sum(len(p.split()) for x in parts for p in x["paragraphs"]), "words")
