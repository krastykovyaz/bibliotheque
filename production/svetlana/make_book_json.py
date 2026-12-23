#!/usr/bin/env python3
"""Writes book.json for Svetlana (reading edition: no voices or video yet, so "scenes" is empty)."""
import json
parts = ["I", "II", "III", "IV"]
alt = {
 "1_fortune": "Girls telling fortunes by candlelight on a winter night: a ring in a bowl of water, a hen pecking grain, and Svetlana sitting silent with her eyes closed",
 "2_mirror": "Svetlana before an oval mirror between two candles, with two places laid on the white cloth and a pale young man behind her in the glass",
 "3_sledge": "Two dark horses carry a sledge with Svetlana and her beloved over the snow under a ringed moon",
 "4_church": "The sledge passes a lighted church in a snowstorm while ravens fly overhead",
 "5_hut": "In a dark hut a coffin under a white cloth, an icon with a candle, a white dove, and Svetlana holding her cross",
 "6_dove": "A white dove rests on the breast of the sleeping Svetlana, with a candle beside her",
 "7_morning": "Morning: Svetlana at the window sees a sledge arriving over the snow in the rosy sunlight",
 "8_wedding": "Svetlana and her bridegroom among friends in the sunshine before the church"}
book = {
 "slug": "svetlana", "prefix": "Svetlana", "lang": "en", "title": "Svetlana", "author": "Vasily Zhukovsky", "author_ru": "Василий Жуковский", "year": 1813,
 "title_original": "Светлана", "publication_note": "a ballad written in 1808–1812, first printed in the journal Vestnik Evropy in 1813",
 "source_note": "English verse translation made with AI (Claude) for this edition from the Russian original, stanza for stanza and line for line. Russian text from ru.wikisource.org, after V. A. Zhukovsky, Collected Works in four volumes, vol. 2 (Moscow, 1959).",
 "text_note": "English verse translation made with AI (Claude) from the Russian original, stanza for stanza and line for line.",
 "translated_from": "the Russian original", "parts": parts,
 "names": {"I": "Fortunes by Candlelight", "II": "The Night Ride", "III": "The Hut and the Dove", "IV": "Morning"},
 "art": {"I": "1_fortune", "II": "3_sledge", "III": "5_hut", "IV": "7_morning"}, "art_alt": alt, "focus": {}, "fx": {}, "scenes": [],
 "figures": [
  {"part": "I", "after": 3, "art": "2_mirror", "caption": "Two places are laid, and the mirror waits.", "caption_ru": "Два прибора на столе и зеркало со свечою."},
  {"part": "II", "after": 3, "art": "4_church", "caption": "Past the lonely church the horses fly.", "caption_ru": "Кони мчатся мимо одинокого храма."},
  {"part": "III", "after": 2, "art": "6_dove", "caption": "The white dove settles on her breast.", "caption_ru": "Белоснежный голубок садится к ней на грудь."},
  {"part": "IV", "after": 3, "art": "8_wedding", "caption": "Gather, young and old, and wish them long life.", "caption_ru": "Соберитесь, стар и млад, пойте: многи леты!"}],
 "glossary": [
  ["Epiphany Eve", "the night of 5 January (old style), the end of the Christmas season, when girls in Russia told fortunes about their future husbands."],
  ["fortune-telling", "throwing a shoe over the gate, listening under windows, letting a hen peck grain, pouring melted wax: the old ways of asking who the bridegroom would be."],
  ["the fortune-singers’ songs", "short songs sung over a covered bowl of water holding the girls’ rings; the ring drawn out during a song told its owner’s fate."],
  ["round-song", "a song sung by all the girls in a circle."],
  ["crown", "at a Russian Orthodox wedding crowns are held over the bride and groom."],
  ["mirror fortune", "at midnight a girl sat alone before a mirror, with candles and a table laid for two, to see her future husband."],
  ["icon", "a holy picture, before which a candle or lamp is lit."],
  ["wreath on the dead man’s head", "a paper band laid on the forehead of the dead at an Orthodox funeral."],
  ["Svetlana", "a name Zhukovsky made popular, from the Russian word for light. The ballad is dedicated in its last stanzas to a young woman he calls “my Svetlana”: Alexandra Protasova, his niece."]],
 "thumb_art": "cover", "cover_bg": ["#0b1230", "#dfe6f7"],
 "summary": "On a winter night before Epiphany a girl tries to learn her fate in a mirror: her long-absent beloved comes to carry her off by sledge, and the ride turns into a nightmare. Vasily Zhukovsky's best-loved ballad.",
 "site_description": "On the eve of Epiphany the girls tell fortunes, but Svetlana is sad: for a year she has had no word from the man she loves. At midnight, before the mirror, he appears and carries her off in a sledge through the snow, past a church with a black coffin, to a lonely hut. Vasily Zhukovsky's famous ballad (1813), in a new English verse translation made with AI (Claude).",
 "tags": ["Zhukovsky", "Vasily Zhukovsky", "Svetlana", "ballad", "poem", "Russian poetry", "Epiphany", "Christmas", "Russian literature", "public domain"],
 "hashtags": "#Zhukovsky #Svetlana #ballad #russianliterature #publicdomain",
 "ru": {"title": "Светлана", "author": "Василий Жуковский", "names": {"I": "Гаданье", "II": "Ночная дорога", "III": "Хижина и голубок", "IV": "Утро"},
        "note": "Баллада в издании для чтения с оригинальными иллюстрациями.",
        "source_note": "Текст с ru.wikisource.org, по изданию: В. А. Жуковский. Собрание сочинений в 4 томах, т. 2 (М.: Гослитиздат, 1959).",
        "contents": "Содержание", "back": "О тексте", "small": "Текст баллады находится в общественном достоянии. Названия частей и иллюстрации сделаны для этого издания. Набрано шрифтом Lora (SIL Open Font License).",
        "description": "В крещенский вечерок девушки гадают, а Светлана грустит: уже год нет вестей от милого. В полночь перед зеркалом он является и увозит её в санях сквозь метель, мимо храма с чёрным гробом, к одинокой хижине. Знаменитая баллада Василия Жуковского (1813)."}}
json.dump(book, open("book.json", "w", encoding="utf-8"), ensure_ascii=False, indent=2)
print("book.json written")
