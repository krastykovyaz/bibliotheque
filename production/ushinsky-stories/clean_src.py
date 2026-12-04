"""The Stories of Ushinsky: the Russian text of the chosen stories from ru.wikisource.org (raw/<page>.wiki, made by fetch.py). Writes raw/clean.json
{page: [paragraphs]}: the page header template, category and interwiki lines and the roman-numeral subheadings of one story removed, whitespace
normalised, nothing else changed. (One OCR slip of the Wikisource page «Ворона и рак» is mended on the spot: Latin 'Ara!' -> «Ага!».)"""
import re, json, sys
PAGES = {   # key -> Wikisource page title
 "vaska": "Васька (Ушинский)", "korovka": "Коровка (Ушинский)", "kozel": "Козёл (Ушинский)", "bishka": "Бишка (Ушинский)", "loshadka": "Лошадка (Ушинский)",
 "petushok": "Петушок с семьёй (Ушинский)", "utochki": "Уточки (Ушинский)", "yaichko": "Чужое яичко (Ушинский)",
 "lisa": "Лиса Патрикеевна (Ушинский)", "lisa_zhuravl": "Лиса и журавль (Ушинский)", "gus": "Гусь и журавль (Ушинский)", "rak": "Ворона и рак (Ушинский)",
 "kozliki": "Два козлика (Ушинский)", "ezh": "Неладно скроен, да крепко сшит (Ушинский)", "repka": "Репка (Ушинский)",
 "les": "В лесу летом (Ушинский)", "luchi": "Утренние лучи (Ушинский)", "pchelki": "Пчёлки на разведках (Ушинский)", "zhelaniya": "Четыре желания (Ушинский)", "rubashka": "Как рубашка в поле выросла (Ушинский)",
 "veter": "Ветер и солнце (Эзоп; Ушинский)", "pluga": "Два плуга (Ушинский)", "roshcha": "Дети в роще (Ушинский)", "loshad": "Слепая лошадь (Ушинский)"}
out = {}
for k, page in PAGES.items():
    t = open("raw/" + page.replace(" ", "_") + ".wiki", encoding="utf-8").read()
    t = re.sub(r"^\{\{Отексте.*?\n\}\}", "", t, count=1, flags=re.S)
    t = re.sub(r"\[\[Категория:[^\]]*\]\]", "", t)
    t = re.sub(r"^\[\[[a-z]{2}:[^\]]*\]\]\s*$", "", t, flags=re.M)
    t = re.sub(r"^=+[IVX]+\.=+\s*$", "", t, flags=re.M)
    t = t.replace("&nbsp;", " ").replace("\xa0", " ")
    if k == "rak": t = t.replace("— Ara!", "— Ага!")
    paras = [re.sub(r"\s+", " ", p).strip() for p in t.split("\n")]
    paras = [p for p in paras if p]
    assert not any("{{" in p or "[[" in p or "<" in p or "''" in p or "&" in p for p in paras), (k, [p for p in paras if "{{" in p or "[[" in p or "<" in p or "''" in p or "&" in p])
    out[k] = paras
json.dump(out, open("raw/clean.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
if __name__ == "__main__":
    for k, v in out.items(): print(k, len(v), sum(len(p.split()) for p in v))
