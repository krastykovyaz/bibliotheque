#!/usr/bin/env python3
"""Builds fixes.json: where the Wikisource text (clean_source.py without fixes) and the lib.ru text (raw/az_lib_ru_text_0150.html) differ, the lib.ru reading is taken
only for the places listed in TAKE_AZ (a Wikisource scan error such as «но виделись», or a word that Wikisource lost). Everything else stays as in Wikisource;
the lib.ru editor's French/Latin glosses («фр.», «лат.») are never taken. Every fix restores or corrects a word, none removes a real one.
Run once; clean_source.py applies fixes.json (exact, unique strings)."""
import difflib, html, json, re
import clean_source as cs

TAKE_AZ = """с ими случилось|у д ди вляюсь|наве ди до гру|штабс капитан федоровский|в собраний|довольна наивная|спокойными густым|отнимая рук подпоручика|ромашови|дисциплинированы
|кончено даже|ефимоввич|набоку|под тонной|василии нилыч|напра во|в выходу|эта была третья|другим дверями|олиизар|желаю господин полковник|потом господин полковник|раз полковник не|простите господин полковник|мольтке господин полковник
|пять минуть|рогони эту|только в одной роте|к великому удивленно|свяченная|кра ул|не любить одна|ни отдал|она любить|четвертаго|и вытащить|такая смелая нет не знаете|в обольстительную
|в пол аршине|кроме вас|леваго|бомбы|свои четвертый|большее|грозных|командиру полка|стройжайший|полк остановился|в накидку|фиалак|путанными|хлебннков|щаповаленку
|дадцать|брать таким|о таким|здра ав ствуйте|то третий но лица|красивым напудренным|в ромашову|докучный фальшивый|стоило двое|исторически|заплатить за
|следы пьянства|но дороге|понамарь|рунами|штабс напитан|господин полковник вы позволите|по буду|n скаго|но виделись|на бок голову|позолоченный идолища|принадлежит вам
|досвишвеция|улучай""".replace("\n", "").split("|")
MANUAL = [("XVIII", "потом опят вернулись", "потом опять вернулись"), ("IV", "как у девушки, ты вся", "как у девушки, и ты вся"),
          ("VI", "мама Меня привязывала…", "мама привязывала… Меня привязывала…"), ("XVIII", "Ленятся, рвутся", "Пенятся, рвутся"),
          ("XV", "быть, во всей русской", "быть, единственный во всей русской"), ("XXI", "непреложное, и незаменимое", "непреложное, прекрасное и незаменимое")]
TOK = re.compile(r"[^\W\d_]+|\d+")
az = open("raw/az_lib_ru_text_0150.html", encoding="utf-8").read()
az = az[az.index("<b>Поединок</b>"):az.index("<!--Section Ends-->")]
chap = re.split(r'<h4><div align="center" >\s*<p >\s*<b>([IVX]+)</b>', az)
A = {chap[i]: chap[i + 1] for i in range(1, len(chap), 2)}
fold = lambda s: s.lower().replace("ё", "е")
fixes, used = [], set()
for i, r in enumerate(cs.ROM, 1):
    ps = cs.clean(open(f"raw/ch{i}.wiki", encoding="utf-8").read())[1 if i > 1 else 2:]
    W = "\n".join(ps)
    at = html.unescape(re.sub(r"<[^>]+>", " ", A[r]))
    wt = [(fold(m.group()), m.start(), m.end()) for m in TOK.finditer(W)]
    atk = [(fold(m.group()), m.start(), m.end()) for m in TOK.finditer(at)]
    sm = difflib.SequenceMatcher(None, [t[0] for t in atk], [t[0] for t in wt], autojunk=False)
    for op, i1, i2, j1, j2 in sm.get_opcodes():
        if op in ("equal", "insert"):
            continue
        key = " ".join(t[0] for t in wt[max(0, j1 - 3):j2 + 3])
        hit = [k for k in TAKE_AZ if k in key]
        if not hit:
            continue
        used.update(hit)
        c0, c1 = wt[max(0, j1 - 1)][1], wt[min(len(wt) - 1, j2)][2]       # one word of context each side
        if "\n" in W[c0:wt[min(j1, len(wt) - 1)][1]]:
            c0 = wt[j1][1]
        if "\n" in W[wt[max(j2 - 1, 0)][2]:c1]:
            c1 = wt[j2 - 1][2]
        old = W[c0:c1]
        if op == "replace":
            new = W[c0:wt[j1][1]] + at[atk[i1][1]:atk[i2 - 1][2]] + W[wt[j2 - 1][2]:c1]
        else:   # delete: lib.ru has words that Wikisource lost; put them after the previous word
            new = W[c0:wt[j1 - 1][2]] + " " + at[atk[i1][1]:atk[i2 - 1][2]] + W[wt[j1 - 1][2]:c1]
        assert "\n" not in old, (r, old)
        fixes.append({"part": r, "old": old, "new": new})
for r, o, n in MANUAL:
    fixes.append({"part": r, "old": o, "new": n})
print("unused keys:", [k for k in TAKE_AZ if k not in used])
json.dump(fixes, open("fixes.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
for f in fixes:
    print(f["part"], "|", f["old"], "=>", f["new"])
print(len(fixes), "fixes")
