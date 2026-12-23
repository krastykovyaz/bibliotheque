#!/usr/bin/env python3
"""raw/ru_parts.json + raw/en_clean.json -> source_clean.json (the Russian), translation_en.json (the English), alignment.json (the differences between the two)."""
import json
ru = json.load(open("raw/ru_parts.json", encoding="utf-8"))
en = {x["part"]: x["paragraphs"] for x in json.load(open("raw/en_clean.json", encoding="utf-8"))}
KEYS = [x["part"] for x in ru]
assert KEYS == list(en), (KEYS, list(en))
for x in ru:
    assert len(x["paragraphs"]) == len(en[x["part"]]), x["part"]
json.dump(ru, open("source_clean.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump(en, open("translation_en.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
align = {
  "note": "Paragraph n of translation_en.json is paragraph n of source_clean.json in every part. Three places where the translators cut a Russian paragraph in two were joined here, and one Russian paragraph is not in the 1920 translation (an empty string stands in its place).",
  "joined": [
    {"part": "I", "russian_paragraph": 22, "english_paragraphs_in_the_1920_text": [22, 23], "where_cut": "after «…и мне говорили, что это — умственный труд;» (English: “…was intellectual work.” / “My activity in the education department…”)"},
    {"part": "III", "russian_paragraph": 8, "english_paragraphs_in_the_1920_text": [8, 9], "where_cut": "before “We beat up flocks of starlings…” (Cheprakov, the school friend)"},
    {"part": "VIII", "russian_paragraph": 9, "english_paragraphs_in_the_1920_text": [9, 10], "where_cut": "before “Raising and dropping his formidable axe…” (the butcher’s shop)"}],
  "omitted_in_translation": [
    {"part": "XIX", "russian_paragraph": 27, "russian": "— Что же делать, — пошутил доктор, — надо быть кому-нибудь и в аду.", "gloss": "“What is to be done,” the doctor joked, “somebody must be in hell too.” (the reply to Radish’s words, “Your honour, you will not enter the kingdom of heaven!”)", "note": "Left out in the 1920 translation; we do not add a translation of our own."}],
}
json.dump(align, open("alignment.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("EN words", sum(len(p.split()) for v in en.values() for p in v), "RU words", sum(len(p.split()) for x in ru for p in x["paragraphs"]))
