#!/usr/bin/env python3
"""raw/ru_parts.json + raw/en_parts.json + the epigraph -> source_clean.json (RU), translation_en_raw.json (EN before the reviewed fixes), titles.json.
Reviewed fixes (review/ru_fixes.json, review/en_fixes.json) are applied here as exact string replacements."""
import json, os
ru = json.load(open("raw/ru_parts.json", encoding="utf-8")); en = json.load(open("raw/en_parts.json", encoding="utf-8"))
EPI_EN = ["Strike me dead, the track has vanished,", "Well, what now? We’ve lost the way,", "Demons have bewitched our horses,", "Led us in the wilds astray.",
          "What a number! Whither drift they?", "What’s the mournful dirge they sing?", "Do they hail a witch’s marriage", "Or a goblin’s burying?", "A. Pushkin.",
          "And there was one herd of many swine feeding on this mountain; and they besought him that he would suffer them to enter into them. And he suffered them. Then went the devils out of the man and entered into the swine; and the herd ran violently down a steep place into the lake and were choked. When they that fed them saw what was done, they fled, and went and told it in the city and in the country. Then they went out to see what was done; and came to Jesus and found the man, out of whom the devils were departed, sitting at the feet of Jesus, clothed and in his right mind; and they were afraid.",
          "Luke, ch. viii. 32-37."]
EPI_RU = ["Хоть убей, следа не видно,", "Сбились мы, что делать нам?", "В поле бес нас водит, видно,", "Да кружит по сторонам.", "* * *", "Сколько их, куда их гонят,", "Что так жалобно поют?", "Домового ли хоронят,", "Ведьму ль замуж выдают?", "А. Пушкин",
          "Тут на горе паслось большое стадо свиней, и они просили Его, чтобы позволил им войти в них. Он позволил им. Бесы, вышедши из человека, вошли в свиней; и бросилось стадо с крутизны в озеро и потонуло. Пастухи, увидя случившееся, побежали и рассказали в городе и по деревням. И вышли жители смотреть случившееся и, пришедши к Иисусу, нашли человека, из которого вышли бесы, сидящего у ног Иисусовых, одетого и в здравом уме, и ужаснулись. Видевшие же рассказали им, как исцелился бесновавшийся.",
          "Евангелие от Луки. Глава VIII, 32-36"]
def apply(fixes, d, lang):
    for k, old, new in fixes:
        hit = [i for i, p in enumerate(d[k]["paras"]) if old in p]
        assert len(hit) == 1, (lang, k, old, hit)
        d[k]["paras"][hit[0]] = d[k]["paras"][hit[0]].replace(old, new)
for lang, d, fn in (("ru", ru, "review/ru_fixes.json"), ("en", en, "review/en_fixes.json")):
    if os.path.exists(fn): apply(json.load(open(fn, encoding="utf-8")), d, lang)
# the epigraphs become two paragraphs each language (the verse joined with " / ", the Gospel text with its reference); they are 11 paragraphs in the machine
# alignment the second readers saw: apply_review.py and make_book_json.py (EPI_SHIFT) translate the old numbers
ru["1.I"]["paras"] = ["§ " + " / ".join(EPI_RU[:9]) + " — " + EPI_RU[9], "§ " + EPI_RU[10] + " " + EPI_RU[11]] + ru["1.I"]["paras"]     # 12 -> 2 paragraphs
en["1.I"]["paras"] = ["§ " + " / ".join(EPI_EN[:8]) + " — " + EPI_EN[8], "§ " + EPI_EN[9] + " " + EPI_EN[10]] + en["1.I"]["paras"]            # 11 -> 2 paragraphs
KEYS = list(ru); assert KEYS == list(en)
json.dump([{"part": k, "paragraphs": ru[k]["paras"]} for k in KEYS], open("source_clean.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump({k: en[k]["paras"] for k in KEYS}, open("raw/en_fixed.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump({"ru": {k: ru[k]["title"] for k in KEYS}, "en": {k: en[k]["title"] for k in KEYS}}, open("titles.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("RU words", sum(len(p.split()) for v in ru.values() for p in v["paras"]), "EN words", sum(len(p.split()) for v in en.values() for p in v["paras"]))
