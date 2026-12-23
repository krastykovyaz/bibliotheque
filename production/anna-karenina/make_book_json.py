#!/usr/bin/env python3
"""Writes translation_en.json and book.json for Anna Karenina (reading edition)."""
import json, glob
en = json.load(open("raw/en_paras_fixed.json", encoding="utf-8"))
ru = {x["part"]: x["paragraphs"] for x in json.load(open("source_clean.json", encoding="utf-8"))}
al = json.load(open("alignment.json"))
json.dump(en, open("translation_en.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
K = list(en)
assert len(K) == 239
PART_EN = {"1": "Part One", "2": "Part Two", "3": "Part Three", "4": "Part Four", "5": "Part Five", "6": "Part Six", "7": "Part Seven", "8": "Part Eight"}
PART_RU = {"1": "Часть первая", "2": "Часть вторая", "3": "Часть третья", "4": "Часть четвёртая", "5": "Часть пятая", "6": "Часть шестая", "7": "Часть седьмая", "8": "Часть восьмая"}
names = {k: f"{PART_EN[k[0]]} · Chapter {k.split('.')[1]}" for k in K}
ru_names = {k: f"{PART_RU[k[0]]} · Глава {k.split('.')[1]}" for k in K}
meta = sum((json.load(open(f, encoding="utf-8")) for f in sorted(glob.glob("art_meta_p*.json"))), [])
ART, ALT, FIGS = {}, {}, []
def en_after(ch, ru_idx):
    last = -1
    for g in al[ch]:
        if g["en"]: last = g["en"][-1]
        if ru_idx in g["ru"]: break
    return max(1, last + 1)
for it in meta:
    ALT[it["name"]] = it["alt"]
    if it["art_part"]: ART[it["part"]] = it["name"]; continue
    if not it.get("fig"): continue
    ra = max(1, it["para"] - 1)
    FIGS.append({"part": it["part"], "after": en_after(it["part"], ra - 1), "after_ru": ra, "art": it["name"], "caption": it["fig"]["caption"], "caption_ru": it["fig"]["caption_ru"]})
assert set(ART) == {f"{i}.I" for i in range(1, 9)}, ART
GL = [
 ["Russian names", "A Russian has a first name, a patronymic from the father’s name and a surname: Stepan Arkadyevitch Oblonsky is Stepan, son of Arkady; Anna Arkadyevna is his sister. Friends and family use pet forms: Stepan is “Stiva”, Darya (Daria) Alexandrovna is “Dolly”, Ekaterina is “Kitty”, Konstantin is “Kostya”, Sergey is “Seryozha”, Nikolay “Kolya”. Garnett’s spellings are kept (Shtcherbatsky for Щербацкий, Levin, Vronsky, Karenin, Alexey Alexandrovitch, Stepan Arkadyevitch)."],
 ["Ty and vy", "Russian has an intimate “you” (ты) and a polite one (вы). In the novel a change from vy to ty marks an intimacy, a break or an insult (Stiva and Levin, Anna and Vronsky, Karenin addressing Anna). Garnett cannot show it and sometimes replaces it with a name or “my dear”; the Russian edition keeps it."],
 ["Prince, Count, Excellency", "Oblonsky, Vronsky’s friends and the Shtcherbatskys are princes (knyaz) or counts; Karenin is a high official (a “Your Excellency”) of the ministries in Petersburg. Rank (chin) governs careers: a Kammerjunker, a Marshal of the Nobility, a Master of the Horse are court or provincial posts."],
 ["Verst, dessiatine, pood", "A verst is about two thirds of a mile (1.07 km); a dessiatine, the Russian measure of land, is 2.7 acres (1.09 hectares); a pood is 36 pounds (16 kg). Garnett often turns versts into miles and changes the numbers; the differences list notes this."],
 ["Rouble, kopeck", "A rouble is a hundred kopecks. Levin’s and Oblonsky’s incomes and debts are reckoned in roubles; Oblonsky sells the forest of his wife’s estate to pay his way."],
 ["The emancipation and the village", "The serfs were freed in 1861; by the 1870s landowners such as Levin have to farm with hired labour and with the peasant commune (mir) on whose land the villagers live. Levin’s ideas on farming, the zemstvo (an elected local council, 1864) and the peasants run through the novel."],
 ["Zemstvo, marshal of nobility", "The zemstvo is the elected district council that looked after roads, schools and medicine; the marshal of nobility is the noble elected to represent the landed gentry of a district or province, and presides over the nobles’ elections (Part Six)."],
 ["Orthodox rites", "In an Orthodox wedding the couple are crowned, drink from a common cup and walk round the lectern three times; confession and communion are taken before the wedding; the family prays before the icons, and Easter and Lent mark the year. Anna’s illness in Part Four, Kitty’s confession, Nikolay’s last rites and Levin’s religious thoughts in Part Eight belong to this world."],
 ["Divorce", "A divorce in Russia needed proof of adultery before a church court, in a drawn-out process in which one party had to take the guilt. It is the reason why Karenin, Anna and Vronsky cannot simply part, and why Anna’s son and her position in society are at stake."],
 ["Steeplechase, balls, the Petersburg world", "The racing in Part Two, the ball of Part One, the opera, Princess Betsy’s salon and Countess Lidia Ivanovna’s circle show the fashionable world of Moscow and Petersburg. Vronsky is an officer of the Guards, and the regiment’s honour and gambling debts are part of his world."],
 ["The railway", "The railway was new in Russia in the 1870s: the Moscow–Petersburg line carries the lovers, a Moscow station opens and closes the story of Anna, and Levin sees in it a mark of change in the country. The Nizhegorod station and Obiralovka are real places on the Moscow lines."],
 ["The Serbian war", "In 1876 many Russians, among them volunteers like Vronsky, went to fight for the Slavs of Serbia against the Turks; Part Eight shows the Slavophile enthusiasm in Moscow and the doubts of Levin and his brother. Tolstoy’s view of it made the magazine refuse to print the last part."],
 ["Epigraph", "“Vengeance is mine; I will repay” (Rom. 12:19, from Deut. 32:35) stands in front of the novel in the Russian. Garnett prints none; the line was added here in the King James wording."],
]
TC = {"translator": "Constance Garnett", "year": 1901, "work": "Anna Karenina", "source": "Project Gutenberg ebook #1399", "gutenberg_id": 1399, "url": "https://www.gutenberg.org/ebooks/1399",
      "status": "public domain (Project Gutenberg catalogue: “Public domain in the USA”; Tolstoy died in 1910 and Garnett in 1946)",
      "year_note": "The Project Gutenberg file names the translator (Constance Garnett) but gives no year or publisher; 1901 is the year of her first English edition (William Heinemann, London) as commonly cited, not verified from the Gutenberg file itself.",
      "edits": ("typography only: line breaks joined, _italics_ marks dropped, “--” set as an em dash, the Gutenberg wrapper dropped. Added by us in front of chapter 1.I: Tolstoy’s epigraph “Vengeance is mine; I will repay”, which Garnett does not print (King James wording). "
                "17 scan errors corrected after a second reading (e.g. ‘car’ for ‘ear’, ‘Vorkuev’ for ‘Vorknev’, stray capitals after commas). Garnett’s paragraphing was kept; the machine alignment was corrected by second readers so that each English passage faces its Russian paragraphs."),
      "differences": ("Garnett’s version follows Tolstoy closely but is not word for word. 248 differences were logged in the second reading (167 mistranslations, 46 omissions, 22 additions, 13 softenings: wrong numbers and measures, misread words, ты/вы turned into names, a few dropped lines); "
                      "4 Russian paragraphs have no English at all (the English faces them empty); see review/differences_all.json.")}
B = {
 "slug": "anna-karenina", "prefix": "Anna_Karenina", "lang": "en", "title": "Anna Karenina", "author": "Leo Tolstoy", "author_ru": "Лев Толстой", "year": 1877, "title_original": "Анна Каренина",
 "publication_note": "first published in instalments in the Russian Messenger (Русский вестник), 1875–1877; the eighth part, refused by the magazine over Tolstoy’s view of the Serbian war, came out as a separate edition in 1877; the first English version by Constance Garnett followed in 1901",
 "source_note": ("Russian text from ru.wikisource.org («Анна Каренина», the Nauka 1970 edition via FEB): the full novel in eight parts and 239 chapters, checked against a second copy (az.lib.ru, a different edition: its edition variants and its own scan errors were separated from the Wikisource text). "
                 "Only markup, the editors’ Russian renderings of French, German and English phrases (footnotes) and stress marks were left out; 57 obvious scan errors were corrected (one truncated paragraph in 8.X restored from the second copy). Tolstoy’s epigraph «Мне отмщение, и аз воздам» is kept in front of the novel. "
                 "English text: «Anna Karenina», translated by Constance Garnett (1901), from Project Gutenberg, ebook #1399; public domain. Tolstoy numbered the chapters and gave them no titles, so none are added."),
 "translated_from": "the Russian original (existing English translation by Constance Garnett, 1901; Project Gutenberg #1399)",
 "translation_credit": TC,
 "text_note": ("The English text is Constance Garnett’s translation (public domain), kept as it is with only scan errors corrected. It is not word-for-word: Garnett sometimes changes figures and measures, replaces the intimate ty by a name or a pet word, renders some idioms freely and leaves out a few lines; "
               "the 248 differences found in a second reading are listed in the project notes. The Russian edition has Tolstoy’s complete text. The epigraph is supplied in English from the Bible."),
 "toc_num_mm": 19,
 "parts": K, "names": names, "art": ART, "figures": FIGS, "art_alt": ALT, "glossary": GL,
 "thumb_art": "p1_blizzard", "thumb_position": "50% 55%", "thumb_sub": "A NOVEL<br>IN EIGHT PARTS", "cover_bg": ["#121a30", "#46506e"],
 "summary": "Anna Karenina, the wife of a high Petersburg official, meets the officer Vronsky on a Moscow station platform and gives up her marriage, her son and her place in society for him; beside her story runs that of the landowner Levin and Kitty, who find a hard family happiness in the country. Tolstoy’s great novel of love, family and faith.",
 "site_description": ("Happy families are all alike; every unhappy family is unhappy in its own way. In the Oblonskys’ Moscow house the wife has found out about the governess, and Stepan Arkadyevitch’s sister Anna comes from Petersburg to make peace. "
   "On the station platform she meets Count Vronsky, the man Kitty Shtcherbatsky hopes to marry, and a night in a snowstorm begins the passion that will cost her husband, son, friends and finally her life. "
   "At the same time Konstantin Levin, a landowner who hates the town, proposes to Kitty, is refused, and finds her again; their marriage, his farming, the peasants and his doubts about faith run through the novel as the counterweight to Anna’s fate. "
   "Tolstoy’s novel (1875–77; eight parts, 239 chapters, about 349,000 words in this English version) is read here in Constance Garnett’s public-domain translation (1901) set against the Russian original, which you can read in the Russian edition; the notes list where Garnett differs."),
 "tags": ["Tolstoy", "Leo Tolstoy", "Anna Karenina", "Constance Garnett", "Vronsky", "Levin", "Kitty", "Russian literature", "classic literature", "novel", "19th century novel", "public domain", "English translation"],
 "hashtags": "#Tolstoy #AnnaKarenina #classicliterature #russianliterature #publicdomain #novel",
 "ru": {"title": "Анна Каренина", "author": "Лев Толстой", "names": ru_names,
   "note": "Роман 1875–1877 годов. Полный текст в восьми частях, 239 глав. Издание для чтения с оригинальными иллюстрациями.",
   "source_note": ("Текст с ru.wikisource.org («Анна Каренина», по изданию «Наука», 1970, через ФЭБ): полный роман, восемь частей, 239 глав, сверен со вторым экземпляром (az.lib.ru, другое издание: его редакционные варианты и собственные ошибки распознавания отделены от текста Викитеки). "
                   "Опущены только разметка, редакторские русские переводы иностранных фраз (сноски) и знаки ударения; исправлены 57 явных ошибок распознавания (оборванный абзац в 8.X восстановлен по второму экземпляру). Эпиграф «Мне отмщение, и аз воздам» помещён перед романом. "
                   "Толстой нумеровал главы и названий им не давал, поэтому названий здесь нет."),
   "contents": "Содержание", "back": "О тексте", "small": "Текст романа находится в общественном достоянии. Иллюстрации сделаны для этого издания. Набрано шрифтом Lora (SIL Open Font License).",
   "description": ("«Все счастливые семьи похожи друг на друга, каждая несчастливая семья несчастлива по-своему». В московском доме Облонских жена узнала об измене, и сестра Степана Аркадьича Анна приезжает из Петербурга мирить супругов. "
     "На вокзале она встречает графа Вронского, за которого мечтает выйти замуж Кити Щербацкая, и ночь в метели начинает страсть, которая будет стоить ей мужа, сына, друзей и в конце концов жизни. "
     "Рядом идёт история помещика Константина Левина: он делает Кити предложение, получает отказ и снова находит её; его семья, хозяйство, мужики и сомнения в вере становятся противовесом судьбе Анны. "
     "Роман Толстого (1875–1877; восемь частей, 239 глав) — о любви, семье и вере. Полный текст."),
   "thumb_sub": "РОМАН<br>В ВОСЬМИ ЧАСТЯХ", "hashtags": "#Толстой #АннаКаренина #русскаяклассика #общественноедостояние #роман",
   "tags": ["Толстой", "Лев Толстой", "Анна Каренина", "Вронский", "Левин", "Кити", "русская классика", "роман", "читать онлайн", "общественное достояние"]},
}
json.dump(B, open("book.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("book.json:", len(K), "chapters,", len(FIGS), "figures,", len(ART), "openers")
