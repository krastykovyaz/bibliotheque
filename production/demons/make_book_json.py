#!/usr/bin/env python3
"""Writes book.json for Demons (site-only: no voice scripts, no video assets). Pictures: art_meta_d*.json -> art (part openers) and figures; every figure carries
'after' (the number of body paragraphs of the English chapter before it) and 'after_ru' (the same for the Russian chapter, found through alignment.json);
build_pdf_verse.py (this folder) lets the shared build_pdf.py use 'after_ru' in the Russian build."""
import glob, json
T = json.load(open("titles.json", encoding="utf-8"))
en = json.load(open("translation_en.json", encoding="utf-8"))
ru = {x["part"]: x["paragraphs"] for x in json.load(open("source_clean.json", encoding="utf-8"))}
al = json.load(open("alignment.json"))
KEYS = list(en)
EN = {"1.I": "Introductory: Stepan Trofimovitch Verhovensky", "1.II": "Prince Harry. Matchmaking", "1.III": "The Sins of Others", "1.IV": "The Cripple", "1.V": "The Subtle Serpent",
      "2.I": "Night", "2.II": "Night (Continued)", "2.III": "The Duel", "2.IV": "All in Expectation", "2.V": "On the Eve of the Fête", "2.VI": "Pyotr Stepanovitch Is Busy",
      "2.VII": "A Meeting", "2.VIII": "Ivan the Tsarevitch", "2.IX": "A Raid at Stepan Trofimovitch’s", "2.X": "Filibusters. A Fatal Morning",
      "3.I": "The Fête: First Part", "3.II": "The End of the Fête", "3.III": "A Romance Ended", "3.IV": "The Last Resolution", "3.V": "A Wanderer", "3.VI": "A Busy Night",
      "3.VII": "Stepan Trofimovitch’s Last Wandering", "3.VIII": "Conclusion"}
RU = dict(T["ru"]); RU["1.I"] = "Вместо введения: Степан Трофимович Верховенский"
assert list(EN) == KEYS
meta = []
for f in sorted(glob.glob("art_meta_d*.json")): meta += json.load(open(f, encoding="utf-8"))
ART, ALT, FIG = {}, {}, []
order = {k: i for i, k in enumerate(KEYS)}
meta.sort(key=lambda m: (order[m["part"]], m["en"]))
def nbody(ps): return sum(1 for p in ps if not p.startswith("§ "))
for m in meta:
    ALT[m["name"]] = m["alt"]
    if m.get("art_part"):
        ART[m["part"]] = m["name"]; continue
    k, e = m["part"], m["en"]
    if k == "1.I" and e >= 11: e -= 9       # the 11 English epigraph paragraphs the picture makers saw are 2 now (build_inputs.py)
    a_en = max(1, nbody(en[k][:e]))
    gi = next(i for i, g in enumerate(al[k]) if e in g["en"])
    r = next((g["ru"][0] for g in al[k][gi:] if g["ru"]), len(ru[k]))
    a_ru = max(1, nbody(ru[k][:r]))
    FIG.append({"part": k, "after": a_en, "after_ru": a_ru, "art": m["name"], "caption": m["fig"]["caption"], "caption_ru": m["fig"]["caption_ru"]})
assert set(ART) == {"1.I", "2.I", "3.I"}, ART
GLOSS = [
 ["Names, patronymics", "A Russian is addressed by first name and patronymic: Stepan Trofimovitch is Stepan, son of Trofim; Varvara Petrovna is Varvara, daughter of Peter. Garnett’s spellings are kept: “Verhovensky” (Verkhovensky), “Pyotr” (Pyotr), “Nikolay Vsyevolodovitch” (Nikolai Vsevolodovich)."],
 ["The Possessed, Demons, The Devils", "Dostoevsky’s title is «Бесы» (Besy), “devils” or “demons”. The Gutenberg title of this translation is “The Possessed”; the shelf title follows the modern name, “Demons”. The epigraphs are Pushkin’s poem “Demons” (1830) and the Gospel of Luke (the Gadarene swine)."],
 ["Governor, marshal of the nobility, tchinovnik", "Russia was divided into provinces (gubernias), each under a governor sent from St Petersburg. The nobles of a province elected a marshal. A tchinovnik is a civil servant, ranked on the Table of Ranks."],
 ["Verst, rouble, copeck, arshin", "A verst is about two thirds of a mile (1.07 km); a rouble is a hundred copecks; an arshin is about 28 inches (71 cm)."],
 ["Droshky, tarantass, troika", "Horse-drawn vehicles: a droshky is a light open carriage, a tarantass a heavy travelling carriage on long poles, a troika a team of three horses."],
 ["The men of the forties and the sixties", "Stepan Trofimovitch is a liberal idealist of the 1840s (a Westerner, an admirer of Granovsky, Belinsky and George Sand); his son Pyotr and the young men of the circle are nihilists and revolutionaries of the 1860s. The novel is built on this quarrel of “fathers and children”."],
 ["The emancipation of the serfs (1861)", "Alexander II freed the serfs in 1861. The great reforms (courts, local government, military service) followed; the novel’s provincial society lives in their aftermath."],
 ["Nechayev and “the five”", "Dostoevsky wrote the book after the Nechayev affair (1869): the revolutionary Sergei Nechayev and his small “group of five” murdered a student, Ivanov, who wanted to leave them. Pyotr Verhovensky’s plot and the murder of Shatov follow this case."],
 ["Karmazinov", "The famous writer Karmazinov, who reads his farewell piece “Merci” at the fête, is Dostoevsky’s parody of Turgenev."],
 ["Fête, “literary quadrille”", "The fête is a charity ball and literary matinée given by the governor’s wife for the benefit of governesses. The “literary quadrille” is a planned allegory of the Russian press."],
 ["Holy fool (yurodivy)", "A holy fool, such as Semyon Yakovlevitch or the lame Marya Timofyevna, was a person thought to speak in madness the truths that ordinary men hide; Russian peasants revered them."],
 ["Skvoreshniki, Spasov, Bogoyavlensky", "Skvoreshniki (“Starlings’ Place”) is the Stavrogin country house; Spasov is a town and a monastery in the district; Bogoyavlensky Street (Epiphany Street) is in the town’s poorer quarter."],
 ["Fourier, Louis Blanc, the International", "Names of French socialists and of the International Workingmen’s Association, 1864, which the young men of the circle quote."],
 ["Garnett’s text", "The English is Constance Garnett’s translation, from Project Gutenberg #8117. It leaves out a few sentences and one long speech of the Russian text; the differences found by the second readers are listed in the edition’s review notes. The chapter “At Tikhon’s” (“Stavrogin’s Confession”), which Dostoevsky’s editor cut from the 1871 serial, is not in this translation and is not included."],
]
SRC_EN = ("Russian text from az.lib.ru (the novel in three parts, as printed in Dostoevsky’s Collected Works in fifteen volumes, vol. 7), with the editors’ footnote marks removed and obvious scan errors corrected (about 200 small fixes, all listed in the edition’s notes). "
          "English text: «The Possessed» (The Devils), translated by Constance Garnett (William Heinemann, London, 1913; Project Gutenberg ebook #8117, whose title page is dated 1916), with obvious scan errors corrected; "
          "public domain. Chapter titles are Dostoevsky’s own, in Garnett’s English (the first title is shortened). The chapter «At Tikhon’s» (the suppressed chapter) is not in this translation and is not included.")
B = {
 "slug": "demons", "prefix": "Demons", "lang": "en", "title": "Demons", "subtitle": "The Possessed", "author": "Fyodor Dostoevsky", "author_ru": "Фёдор Достоевский",
 "year": 1872, "title_original": "Бесы",
 "publication_note": "first published in «The Russian Messenger» (Русский вестник), 1871–1872; as a book, 1873",
 "source_note": SRC_EN, "translated_from": "the Russian original (existing English translation by Constance Garnett, 1913; Project Gutenberg #8117)",
 "translation_credit": {"translator": "Constance Garnett", "year": 1913, "work": "The Possessed (The Devils)", "publisher": "William Heinemann, London (1913); the Project Gutenberg text carries the date 1916 on its title page",
   "source": "Project Gutenberg ebook #8117 (title on Gutenberg: “The possessed, or, The devils”)", "gutenberg_id": 8117, "url": "https://www.gutenberg.org/ebooks/8117",
   "gutenberg_title": "The Possessed", "shelf_title": "Demons", "title_note": "the Gutenberg title is “The Possessed”; the shelf title follows the modern name “Demons” (also “The Devils”)",
   "status": "public domain (Garnett died in 1946; the translation was published in 1913, before 1929; Project Gutenberg gives it as public domain in the USA)",
   "edits": "typography only: line breaks joined, italics marks dropped, chapter-opening capitals set in ordinary case, verse printed one line to a paragraph, section numbers kept as ‘§ I’; the epigraphs are kept; about 30 obvious scan errors corrected; the translator’s spelling and transliteration are kept"},
 "text_note": "The English text is Constance Garnett’s translation (1913, public domain; Project Gutenberg #8117, titled “The Possessed”). Obvious scan errors were corrected. Garnett leaves out some sentences and one long speech of the original; the chapter “At Tikhon’s” is not in this translation and is not included.",
 "parts": KEYS, "names": EN, "art": ART, "art_alt": ALT, "figures": FIG, "toc_num_mm": 19, "glossary": GLOSS,
 "thumb_art": ART["1.I"], "thumb_position": "50% 50%", "thumb_sub": "A NOVEL", "cover_bg": ["#0c0e18", "#8a90a8"],
 "summary": "A provincial Russian town in the 1860s: the old liberal Stepan Trofimovitch, his charming and monstrous pupil Stavrogin, and Stepan’s son Pyotr, who comes home to organise a revolutionary plot. Dostoevsky’s great novel of ideas, scandal, a fete that ends in fire, and a murder that holds the conspirators together.",
 "site_description": ("Stepan Trofimovitch Verhovensky, an old liberal professor, lives as the pensioned friend of the rich widow Varvara Petrovna Stavrogin in a provincial Russian town. "
   "Her son Nikolay Stavrogin, the beautiful, bored, dangerous man whom everyone loves and fears, comes home after years abroad, and with him come the ideas he has planted in others: Shatov’s Russian faith, Kirillov’s logical suicide, and the revolutionary scheme of Stepan’s own son Pyotr, who gathers a small circle of local malcontents and binds them with a crime. "
   "The governor’s wife gives a great fete; the town burns; a murder in a park and a death on the high road close the book. Dostoevsky’s 1871–1872 novel (three parts, 23 chapters, about 253,000 words in this English version) was prompted by the Nechayev murder case. "
   "English text by Constance Garnett (1913, public domain; Gutenberg title “The Possessed”), set against the Russian original, which you can read in the Russian edition."),
 "tags": ["Dostoevsky", "Fyodor Dostoevsky", "Demons", "The Possessed", "The Devils", "Besy", "Stavrogin", "Russian literature", "classic literature", "19th century novel", "public domain", "Constance Garnett"],
 "hashtags": "#Dostoevsky #Demons #ThePossessed #classicliterature #russianliterature #publicdomain",
 "ru": {"title": "Бесы", "author": "Фёдор Достоевский", "names": RU,
   "note": "Роман в трёх частях, 1871–1872. Полный текст, двадцать три главы; в этом издании нет главы «У Тихона». Издание для чтения с иллюстрациями.",
   "source_note": "Текст с az.lib.ru (Ф. М. Достоевский, «Бесы», Собрание сочинений в пятнадцати томах, т. 7): сняты сноски-звёздочки и номера редакторских примечаний, исправлены явные ошибки распознавания (около двухсот мелких исправлений, список приложен к изданию). Названия глав принадлежат Достоевскому (первое сокращено). Глава «У Тихона» (исключённая из журнального текста) в это издание не входит. Английский перевод издания: Констанс Гарнет, 1913, Project Gutenberg №8117.",
   "contents": "Содержание", "back": "О тексте", "small": "Текст романа находится в общественном достоянии. Иллюстрации сделаны для этого издания. Набрано шрифтом Lora (SIL Open Font License).",
   "description": ("Старый либерал Степан Трофимович Верховенский живёт в губернском городе на хлебах богатой вдовы Варвары Петровны Ставрогиной. Её сын Николай Ставрогин, красивый, скучающий и опасный человек, которого все любят и боятся, возвращается из-за границы, а с ним возвращаются идеи, которые он посеял в других: русская вера Шатова, логическое самоубийство Кириллова и революционный замысел сына Степана Трофимовича, Петра, который собирает кружок местных недовольных и связывает его кровью. "
     "Губернаторша даёт большой праздник, город горит, убийство в парке и смерть на большой дороге завершают книгу. Роман Достоевского (1871–1872) вызван нечаевским делом."),
   "thumb_sub": "РОМАН", "hashtags": "#Достоевский #Бесы #русскаяклассика #общественноедостояние",
   "tags": ["Достоевский", "Фёдор Достоевский", "Бесы", "Ставрогин", "роман", "русская классика", "читать онлайн", "общественное достояние"]},
}
json.dump(B, open("book.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(KEYS), "parts,", len(FIG), "figures,", len(ART), "openers")
