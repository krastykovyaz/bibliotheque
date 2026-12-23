#!/usr/bin/env python3
"""raw/az.html (az.lib.ru/b/bunin_i_a/text_1390.shtml, windows-1251; the same text is on ru.wikisource.org «Суходол (Бунин)», word-for-word identical)
-> source_clean.json. Compared with raw/il_1.html ... il_10.html (ilibrary.ru/text/1859, Bunin, Collected works in 9 volumes, vol. 3): the list of differences is printed by
compare_source.py; where the two copies differ and az is simply a scan error it is fixed, otherwise az is kept (the ilibrary copy drops some lines of chapter VII).
Mechanical changes: "--" -> "—", straight quotes -> «», html removed. Bunin's chapters I-X are kept as published; the last line «Васильевское. 1911» is kept.
Fixes (the only ones; each restores a word, nothing real is deleted):
 1 I   «когда было не пасть замертво» -> «как было не пасть замертво»
 2 I   «^источнику» -> «к источнику»  (stray ^ for the preposition к)
 3 I   «едщинении» -> «единении»
 4 I   az starts a new paragraph after «снова»: «снова» + «воротилась она в Суходол» are one paragraph (joined)
 5 II  «крьшьцами» -> «крыльцами»
 6 II  French «Ou etes-vous» -> «Où êtes-vous»  (accents lost)
 7 IV  French «Maitre corbeau sur un arbre perche» -> «Maître corbeau sur un arbre perché»; the footnote star after it removed
 8 IV  the editors' footnote paragraph «* - Ворон, взобравшись на дерево' (франц.)» removed (not Bunin's text)
 9 IV  «Дарья Установив» -> «Дарья Устиновна»
10 V   «очень неясным и красивым» -> «очень нежным и красивым»
11 V   «те очаровательные глаза, который долго» -> «глаза, которых долго»
12 VI  «не антсресно» -> «не антересно»
13 VII «суходольны» (people) -> «суходольцы» (3 places; «суходольцев» stands elsewhere in the text)
14 VII «осаде неверными Нечаева» -> «Почаева» (the song itself says «над Почаевом»)
15 VII the song lines az sets as separate paragraphs are joined with their sentence (two songs)
16 VIII «суходолвскую» -> «суходольскую»
17 IX  «часе/сидя» -> «часе, сидя»
18 X  az breaks the paragraph after «обитательницы»: «обитательницы» + «Суходола — Клавдия Марковна...» joined
19b IV the quotes of Natalya's account of Gervaska (az leaves the outer quote unclosed after the song «Закатилось солнце...») are set as «...„...“»
20 IV  «измывался, -а надо мной» -> «измывался, а надо мной» (stray hyphen); 21 I  « - » used as a dash -> « — » (5 places)
22 V  «доправ-лю» -> «доправлю» (a line-break hyphen)
23 VII «по-нашему,. немного» -> «по-нашему, немного»; «стоила — ее. белизна» -> «стоила — ее белизна» (stray full stops)
19 IV  the nested quote «То-то "сударь"!» is set as «То-то „сударь“!»"""
import html, json, re

ROM = "I II III IV V VI VII VIII IX X".split()
az = open("raw/az.html", "rb").read().decode("cp1251")
body = az.split("<b>СУХОДОЛ</b>")[1]
chs = re.split(r"<b>(I|II|III|IV|V|VI|VII|VIII|IX|X)</b>", body)
raw = {}
for i in range(1, len(chs), 2):
    ps = re.findall(r"<dd>(.*?)(?=<dd>|</dl>|<h4>|$)", chs[i + 1], flags=re.S)
    out = []
    for p in ps:
        p = html.unescape(re.sub(r"<[^>]+>", "", p)).replace("\xa0", " ")
        p = re.sub(r"\s+", " ", p).strip()
        if p:
            out.append(p)
    raw[chs[i]] = out
assert list(raw) == ROM


def sub(paras, old, new, n=1):
    t = "\n".join(paras)
    assert t.count(old) == n, (old, t.count(old))
    return t.replace(old, new).split("\n")


def join_at(paras, first_start, last_start, sep=" "):
    """joins the paragraphs from the one starting with first_start to the one starting with last_start"""
    i = next(k for k, p in enumerate(paras) if p.startswith(first_start))
    j = next(k for k, p in enumerate(paras) if p.startswith(last_start))
    assert j > i
    return paras[:i] + [sep.join(paras[i:j + 1])] + paras[j + 1:]


R = raw
k_ = next(i for i, p in enumerate(R["X"]) if p.startswith("Васильевское"))
R["X"] = R["X"][:k_ + 1]      # the page footer (comments) after the date line is not the text
R["I"] = sub(R["I"], "когда было не пасть замертво", "как было не пасть замертво")
R["I"] = sub(R["I"], "^источнику", "к источнику")
R["I"] = sub(R["I"], "едщинении", "единении")
R["I"] = join_at(R["I"], "Молочная сестра нашего отца", "воротилась она в Суходол")
R["II"] = sub(R["II"], "крьшьцами", "крыльцами")
R["II"] = sub(R["II"], "Ou etes-vous", "Où êtes-vous")
R["IV"] = sub(R["IV"], 'Maitre corbeau sur un arbre perche"*', 'Maître corbeau sur un arbre perché"')
R["IV"] = [p for p in R["IV"] if not p.startswith("* - Ворон")]
R["IV"] = sub(R["IV"], "Дарья Установив", "Дарья Устиновна")
R["IV"] = sub(R["IV"], '"То-то "сударь"!', "§NEST§")
R["IV"] = sub(R["IV"], 'скажут: "Ну, давай, Гервасий, на балалайках! Выучи ты меня, за ради бога, "Закатилось солнце красное за лес...".',
              'скажут: «Ну, давай, Гервасий, на балалайках! Выучи ты меня, за ради бога, „Закатилось солнце красное за лес...“».')
R["V"] = sub(R["V"], "очень неясным и красивым", "очень нежным и красивым")
R["V"] = sub(R["V"], "очаровательные глаза, который долго", "очаровательные глаза, которых долго")
R["V"] = sub(R["V"], "доправ-лю", "доправлю")
R["VI"] = sub(R["VI"], "антсресно", "антересно")
R["VII"] = sub(R["VII"], "суходольны прозвали", "суходольцы прозвали")
R["VII"] = sub(R["VII"], "любят суходольны играть", "любят суходольцы играть")
R["VII"] = sub(R["VII"], "по-нашему,. немного", "по-нашему, немного")
R["VII"] = sub(R["VII"], "стоила -- ее. белизна", "стоила -- ее белизна")
R["VII"] = sub(R["VII"], "осаде неверными Нечаева", "осаде неверными Почаева")
R["VII"] = join_at(R["VII"], "А хохлушку Марину", "как сама Божья Матерь")
R["VII"] = join_at(R["VII"], "В кiнцi греблi", "Що я полюбила")
R["IV"] = sub(R["IV"], "измывался, -а надо мной", "измывался, а надо мной")
R["I"] = [p.replace(" - ", " — ") for p in R["I"]]      # hyphens used as dashes in az (5 places; ilibrary has dashes)
R["VIII"] = sub(R["VIII"], "суходолвскую", "суходольскую")
R["IX"] = sub(R["IX"], "часе/сидя", "часе, сидя")
R["IX"] = sub(R["IX"], "Былоочень", "Было очень")
R["X"] = sub(R["X"], "Росли суходольны среди", "Росли суходольцы среди")
R["X"] = join_at(R["X"], next(p for p in R["X"] if p.endswith("старые обитательницы"))[:20], "Суходола -- Клавдия")


def fin(p):
    n = 0
    parts = re.split("(§NEST§|\")", p)
    res = []
    for t in parts:
        if t == "§NEST§":
            res.append("«То-то „сударь“!"); n += 1        # an opening quote with a nested word; the speech is closed by the next straight quote
        elif t == '"':
            res.append("«" if n % 2 == 0 else "»"); n += 1
        else:
            res.append(t)
    p = "".join(res).replace("--", "—")
    return re.sub(r"\s+", " ", p).strip()


out = [{"part": k, "paragraphs": [fin(p) for p in R[k]]} for k in ROM]
for x in out:
    for p in x["paragraphs"]:
        assert '"' not in p and "--" not in p and "§" not in p and p.count("«") == p.count("»") - 0 or "„" in p, (x["part"], p[:80])
json.dump(out, open("source_clean.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print([len(x["paragraphs"]) for x in out], sum(len(p.split()) for x in out for p in x["paragraphs"]), "words")
