#!/usr/bin/env python3
"""Writes book.json for the reading edition of «Отрочество»."""
import json, re
src = json.load(open("source_clean.json", encoding="utf-8"))
parts = [c["part"] for c in src]
ru_names = [re.sub(r"Глава [IVXL]+\.\s*<br />", "", h).strip() for h in re.findall(r"^===(.*?)===\s*$", open("raw/main.wiki", encoding="utf-8").read(), re.M)]
en_names = ["A Long Journey with Our Own Horses", "The Thunderstorm", "A New Point of View", "In Moscow", "My Elder Brother", "Masha", "Small Shot",
            "Karl Ivanych’s Story", "The Story Continued", "Continuation", "A One", "The Little Key", "The Traitress", "Eclipse", "Daydreams",
            "Grind Long Enough, and There Will Be Flour", "Hatred", "The Maids’ Room", "Boyhood", "Volodya", "Katenka and Lyubochka", "Papa",
            "Grandmother", "Myself", "Volodya’s Friends", "Discussions", "The Beginning of a Friendship"]
assert len(ru_names) == len(en_names) == len(parts) == 27
meta = {**json.load(open("art_src/meta_a.json", encoding="utf-8")), **json.load(open("art_src/meta_b.json", encoding="utf-8"))}
assert set(meta) == set(parts)
B = {
 "slug": "boyhood", "prefix": "Boyhood", "lang": "en", "title": "Boyhood", "author": "Leo Tolstoy", "author_ru": "Лев Толстой",
 "year": 1854, "title_original": "Отрочество",
 "publication_note": "first published in the magazine «Современник» (The Contemporary), St Petersburg, 1854",
 "source_note": "Russian text from ru.wikisource.org (after the az.lib.ru e-text, with modernised spelling). English translation by Claude (AI).",
 "translated_from": "the Russian original",
 "parts": parts, "names": dict(zip(parts, en_names)),
 "art": {p: meta[p]["art"] for p in parts},
 "art_alt": {meta[p]["art"]: meta[p]["alt"] for p in parts},
 "glossary": [
   ["britzka", "a light open travelling carriage."],
   ["verst", "a Russian measure of distance, about 1.07 kilometres."],
   ["Maman", "the French word for “mummy”; Papa is the father."],
   ["à genoux", "French: on your knees."],
   ["comme il faut", "French: proper, as a well-bred person should be."],
   ["amour propre", "French: self-love, vanity."],
   ["mon cher", "French: my dear fellow."],
   ["serf", "a peasant owned by the landowner; most of the servants in the book are serfs."]],
 "cover_bg": ["#f4c87e", "#748c44"],
 "summary": "Nikolenka leaves the country for Moscow after his mother’s death. A thunderstorm on the road, the history of Karl Ivanych, a bad mark, a broken key and a dark closet, the maids’ room, and a first great friendship.",
 "site_description": "The second part of Tolstoy’s autobiographical trilogy (1854), after Childhood. Nikolenka Irtenev moves to Moscow and finds the world changed: he learns that other families live otherwise, hears Karl Ivanych tell his life, is shut up in the dark closet for defying his French tutor, watches his brother become a student, and finds his first real friend in Nekhlyudov.",
 "tags": ["Tolstoy", "Leo Tolstoy", "Boyhood", "classic literature", "Russian literature", "autobiographical", "coming of age", "public domain"],
 "text_note": "French and German phrases are mostly given in English; a few are left as Tolstoy wrote them, as are the German words and repetitions in Karl Ivanych’s story.",
 "ru": {"title": "Отрочество", "author": "Лев Толстой", "names": dict(zip(parts, ru_names)),
        "note": "Повесть в издании для чтения с оригинальными иллюстрациями.",
        "source_note": "Текст с ru.wikisource.org (по электронной публикации az.lib.ru, орфография современная).",
        "contents": "Содержание", "back": "О тексте",
        "small": "Текст повести находится в общественном достоянии. Иностранные фразы даны как в оригинале. Иллюстрации сделаны для этого издания. Набрано шрифтом Lora (SIL Open Font License).",
        "description": "Вторая часть автобиографической трилогии Толстого (1854). Николенька переезжает в Москву после смерти матери: гроза в дороге, история Карла Иваныча, единица, чулан, девичья и первая настоящая дружба."}}
B["site_description_ru"] = B["ru"]["description"]
json.dump(B, open("book.json", "w", encoding="utf-8"), ensure_ascii=False, indent=2)
