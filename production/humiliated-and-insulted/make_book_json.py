#!/usr/bin/env python3
"""book.json, the voice scripts (EN, RU) and the Gemini voice tables."""
import json
ROM = "I II III IV V VI VII VIII IX X XI XII XIII XIV XV".split()
KEYS = [f"{p}.{c}" for p, n in ((1, 15), (2, 11), (3, 10), (4, 9)) for c in ROM[:n]] + ["E"]
EN_PART = {"1": "Part One", "2": "Part Two", "3": "Part Three", "4": "Part Four"}
RU_PART = {"1": "Часть первая", "2": "Часть вторая", "3": "Часть третья", "4": "Часть четвёртая"}
names = {k: "Epilogue" if k == "E" else f"{EN_PART[k[0]]} · Chapter {k[2:]}" for k in KEYS}
names_ru = {k: "Эпилог" if k == "E" else f"{RU_PART[k[0]]} · Глава {k[2:]}" for k in KEYS}
B = {
 "slug": "humiliated-and-insulted", "prefix": "Humiliated_and_Insulted", "lang": "en",
 "title": "Humiliated and Insulted", "author": "Fyodor Dostoevsky", "author_ru": "Фёдор Достоевский", "year": 1861,
 "title_original": "Униженные и оскорблённые", "toc_num_mm": 12,
 "publication_note": "first published in the magazine «Время», 1861",
 "source_note": "Russian text from ru.wikisource.org, after F. M. Dostoevsky, Collected Works in 15 volumes, Leningrad, Nauka, 1989, vol. 4. English translation by Constance Garnett, «The Insulted and Injured», London, Heinemann, 1915, from scans at the Internet Archive.",
 "translated_from": "the Russian original",
 "translation_credit": {"translator": "Constance Garnett", "year": 1915, "work": "The Insulted and Injured", "publisher": "William Heinemann, London",
   "source": "Internet Archive scans cu31924026647549 (base), TheInsultedAndInjured and dli.bengal.10689.4253 (checks)", "url": "https://archive.org/details/cu31924026647549",
   "status": "public domain: published 1915; Constance Garnett died in 1946",
   "edits": "text recovered from page scans by OCR and corrected; the translator's page footnotes are left out; line-end hyphens joined; paragraph breaks lost in the scans restored after the Russian text"},
 "text_note": "The English text is Constance Garnett’s translation (1915), recovered from scans of the printed book; a few scanning errors may remain.",
 "parts": KEYS, "names": names,
 "art": {"1.I": "1_old_man", "2.I": "2_natasha_window", "3.I": "3_courtyard", "4.I": "4_locket", "E": "5_garden"},
 "art_alt": {
  "1_old_man": "A tall old man and his thin dog walk past a lit confectioner’s window at sunset",
  "2_natasha_window": "A young woman stands with a candle at a window above a snowy Petersburg canal",
  "3_courtyard": "A small girl in a doorway of a dark courtyard, a man holding out his hand to her",
  "4_locket": "A lamp, a samovar and an open gold locket on a table, an old couple and a girl",
  "5_garden": "A small green garden in summer, a girl in an easy-chair under old trees"},
 "glossary": [
  ["Russian names", "A person has a first name, a patronymic from the father’s name and a surname. Vanya is Ivan Petrovitch, the narrator; Natasha is Natalya Nikolaevna Ichmenyev; Alyosha is Prince Valkovsky’s son; Katya is Katerina Fyodorovna. Nellie is also called Elena."],
  ["Voznesensky Prospect, Vassilyevsky Island", "A long street in the centre of Petersburg, and the large island across the Neva where Nellie’s grandfather lived."],
  ["Rouble, kopeck", "Russian money; a rouble is a hundred kopecks."],
  ["Verst", "A measure of distance, about 1.07 kilometres (two thirds of a mile)."],
  ["Ikon (icon)", "A holy picture; a small lamp is often kept burning before it."],
  ["Samovar", "A metal urn that boils water for tea."],
  ["Serfs", "Peasants bound to an estate until 1861; an estate’s size was counted in them."],
  ["B.", "The critic whose praise launched the narrator’s first novel stands for Vissarion Belinsky."]],
 "thumb_art": "1_old_man", "thumb_position": "50% 50%", "thumb_sub": "A NOVEL<br>AUDIOBOOK", "cover_bg": ["#0b0c17", "#1e1a24"],
 "summary": "Petersburg: Vanya, a young writer, watches the girl he loves leave her parents for a prince’s weak and charming son, while he takes in Nellie, an orphan with a secret. Dostoevsky’s novel of 1861 about pride, injury and forgiveness.",
 "site_description": "Vanya, a young and poor novelist, tells the story from a hospital bed. Natasha, whom he loves, has left her father’s house for Alyosha, the kind and feckless son of Prince Valkovsky, the man who is ruining her family with a lawsuit. At the same time Vanya rescues Nellie, a proud sick child, from a brutal landlady. The two stories of fathers and daughters turn out to be closer than anyone knew. Dostoevsky’s first long novel after his return from Siberia.",
 "tags": ["Dostoevsky", "Fyodor Dostoevsky", "Humiliated and Insulted", "The Insulted and Injured", "Russian literature", "classic literature", "novel", "Constance Garnett", "public domain"],
 "hashtags": "#Dostoevsky #audiobook #classicliterature #publicdomain",
 "ru": {
  "title": "Униженные и оскорблённые", "author": "Фёдор Достоевский", "names": names_ru,
  "note": "Роман в четырёх частях с эпилогом. Издание для чтения с оригинальными иллюстрациями.",
  "source_note": "Текст с ru.wikisource.org, по изданию: Ф. М. Достоевский, Собрание сочинений в 15 томах, Л.: Наука, 1989, т. 4.",
  "contents": "Содержание", "back": "О тексте",
  "small": "Текст романа находится в общественном достоянии. Иллюстрации сделаны для этого издания. Набрано шрифтом Lora (SIL Open Font License).",
  "description": "Молодой писатель Ваня смотрит, как любимая им Наташа уходит из родительского дома к сыну князя Валковского, и берёт к себе сироту Нелли, у которой есть своя тайна. Роман Достоевского о гордости, обиде и прощении.",
  "thumb_sub": "РОМАН<br>АУДИОКНИГА", "hashtags": "#Достоевский #аудиокнига #русскаяклассика #общественноедостояние",
  "tags": ["Достоевский", "Униженные и оскорблённые", "русская классика", "роман", "аудиокнига на русском"]}}
json.dump(B, open("book.json", "w", encoding="utf-8"), ensure_ascii=False, indent=2)
EN = json.load(open("translation_en.json"))
RU = {x["part"]: x["paragraphs"] for x in json.load(open("source_clean.json"))}
for suffix, T in (("", EN), ("_ru", RU)):
    rows = []
    for k in KEYS:
        for n, p in enumerate(T[k], 1):
            rows.append({"id": len(rows) + 1, "part": k, "paragraph": n, "speaker": "NARRATOR", "text": p})
    json.dump(rows, open(f"Humiliated_and_Insulted_voice_script{suffix}.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("voice script", suffix or "_en", len(rows))
for f in ("voices_gemini.json", "voices_gemini_en.json"):
    json.dump({"NARRATOR": {"voice": "Charon", "style": ""}}, open(f, "w"), indent=1)
