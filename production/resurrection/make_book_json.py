#!/usr/bin/env python3
"""Writes translation_en.json and book.json for Resurrection (reading edition; voicing comes later)."""
import json, re, glob
en = json.load(open("raw/en_paras_fixed.json", encoding="utf-8"))
ru = {x["part"]: x["paragraphs"] for x in json.load(open("source_clean.json", encoding="utf-8"))}
al = json.load(open("alignment.json"))
json.dump(en, open("translation_en.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
K = list(en)
# ---- chapter titles: Maude's own headings (English), Russian ones made for this edition
SMALL = {"a", "an", "the", "of", "in", "on", "at", "to", "for", "and", "or", "by", "from", "with", "is", "why", "but", "not", "as"}
def tc(s):
    s = s.strip().rstrip(".").replace("--", ": ").replace("“", "“").lower()
    out = []; first = True
    for w in s.split(" "):
        segs = []
        for i, p in enumerate(w.split("-")):
            core = re.sub(r"^[“‘]+", "", p); lead = p[:len(p) - len(core)]
            segs.append(lead + (core if (core in SMALL and not first and i == 0 and not out[-1:] == [None]) else core[:1].upper() + core[1:]))
            first = False
        w2 = "-".join(segs)
        out.append(w2)
        if w2.endswith(":"): first = True
    t = " ".join(out)
    t = re.sub(r"\bTo\b(?=-)", "to", t).replace("Up-To-Date", "Up-to-Date").replace("No. 21", "No. 21")
    return t
EN_T = json.load(open("raw/en_titles.json", encoding="utf-8"))
EN_N = {k: tc(v) for k, v in EN_T.items()}
EN_N["1.LII"] = "No. 21"
RU_N = dict(zip(K, """Маслова в тюрьме|Ранняя жизнь Масловой|Нехлюдов|Мисси|Присяжные|Судьи|Служащие суда|Присяга присяжных|Суд: допрос подсудимых|Суд: обвинительный акт|Суд: допрос Масловой|Двенадцать лет назад|Служба в армии|Вторая встреча с Катюшей|Пасхальная заутреня|Первый шаг|Нехлюдов и Катюша|После|Суд: продолжение|Суд: заключение врача|Суд: прокурор и защитники|Суд: напутствие председателя|Суд: вердикт|Суд: приговор|Нехлюдов у адвоката|Дом Корчагиных|Мать Мисси|Пробуждение|Маслова в тюрьме|Камера|Арестантки|Ссора в тюрьме|Закваска: перемены в доме Нехлюдова|Бессмыслица закона: мысли присяжного|Прокурор: Нехлюдов отказывается от присяжничества|Нехлюдов пытается увидеть Маслову|Маслова вспоминает прошлое|Воскресенье в тюрьме: приготовления к обедне|Тюремная церковь: слепые вожди слепых|Шелуха веры|Свидание: мужское отделение|Свидание: женское отделение|Нехлюдов у Масловой|Взгляд Масловой на жизнь|Адвокат Фанарин: прошение|Порка в тюрьме|Нехлюдов снова у Масловой|Маслова не хочет замуж|Вера Богодуховская|Помощник начальника тюрьмы|Камеры|№ 21|Жертвы власти|Арестанты и друзья|Вера Богодуховская объясняет|Нехлюдов и арестанты|Приём у помощника начальника|Помощник начальника подозревает|Третье свидание Нехлюдова с Масловой|Земельная собственность|Попытки отдать землю|Старые воспоминания|Доля крестьян|Тётка Масловой|Размышления помещика|Обездоленные|Мир Божий в сердце|Передача земли|Нехлюдов возвращается в город|Мысли адвоката о судьях и прокурорах|Почему крестьяне идут в город|Нянька Маслова|Аристократический круг|Средний сановник|Современный сенатор|Обед у графини Катерины Ивановны|Чиновничество|Старый заслуженный генерал|Кассация Масловой|Кассация отклонена|Старый друг|Товарищ прокурора|Мариетта соблазняет Нехлюдова|Дом Лидии Шустовой|Тётка Лидии|Церковь и народ|Смысл влечения к Мариетте|Ради неё и ради Бога|Удивительное учреждение, называемое уголовным правом|Сестра Нехлюдова и её муж|Анархизм Нехлюдова|Цель закона|Арестанты отправляются в Сибирь|Не люди, а странные и страшные существа?|Милосердие Господне|Пролиты, как вода на землю|Этап|Брат и сестра|Основной закон человеческой жизни|Рассказ Тараса|Le vrai grand monde|Маслова находит новых друзей|Случай на переходе|Мария Павловна|Симонсон|Политические|Рассказ Крыльцова|Нехлюдов добивается свидания с Масловой|Нехлюдов и офицер|Политические|Макар Девкин|Маслова и её спутницы|Набатов и Маркел|Любовные дела ссыльных|Разговоры на этапе|Новодворов|Симонсон говорит с Нехлюдовым|«Мне больше нечего сказать»|Судьба Неверова|Зачем это делается?|Путь продолжается|«Просто негодный бродяга»|Нехлюдов у генерала|Приговор смягчён|В доме генерала|Решение Масловой|Английский гость|Покой Крыльцова|Начало новой жизни Нехлюдова""".split("|")))
assert len(RU_N) == 129 and len(EN_N) == 129
PART_EN = {"1": "Part One", "2": "Part Two", "3": "Part Three"}; PART_RU = {"1": "Часть первая", "2": "Часть вторая", "3": "Часть третья"}
names = {k: ((PART_EN[k[0]] + ": ") if k.endswith(".I") else "") + EN_N[k] for k in K}
ru_names = {k: ((PART_RU[k[0]] + ": ") if k.endswith(".I") else "") + RU_N[k] for k in K}
# ---- pictures
meta = sum((json.load(open(f, encoding="utf-8")) for f in sorted(glob.glob("art_meta_r*.json"))), [])
ART, ALT, FIGS = {}, {"cover": "", }, []
def en_after(ch, ru_idx):
    """number of English paragraphs up to and including the group that holds Russian paragraph ru_idx (0-based), at least 1"""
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
ALT.pop("cover")
assert set(ART) == {"1.I", "2.I", "3.I"}, ART
GL = [
 ["Russian names", "A Russian has a first name, a patronymic from the father’s name and a surname: Dmitri Ivanovitch Nekhludoff is Dmitri, son of Ivan. Friends and family use pet forms (Dmitri is “Mitya”, Ekaterina is “Katusha” or “Katenka”, Lyubov is “Lyubonka”). Maude’s spelling of the names is kept (Nekhludoff for Нехлюдов, Kryltzoff for Крыльцов, Doukhova for Богодуховская)."],
 ["Prince, Count, Excellency", "Nekhludoff is a prince (knyaz) by birth, though he rarely uses the title. Senators and ministers are addressed as “Your Excellency”; the Emperor is addressed as “Your Majesty” and spoken of with great reverence."],
 ["Verst, desyatin, pood", "A verst is about two thirds of a mile (1.07 km); a desyatin (Maude: desiatin), the Russian measure of land, is 2.7 acres (1.09 hectares); a pood is 36 pounds (16 kg)."],
 ["Rouble, copeck", "A rouble is a hundred copecks; Maude notes that it is worth a little over two shillings."],
 ["Jury and court", "Trial by jury had been introduced in Russia by the legal reform of 1864. The twelve jurymen were chosen from landowners, merchants, officials and the well-to-do townspeople; the foreman reads the verdict, and the jury may add “but without intent to rob”, which changes the sentence, as it does in Maslova’s case."],
 ["Procureur, advocate", "The procureur is the public prosecutor (in the story, his assistant), the advocate a defence lawyer. The Senate is the highest court of appeal (cassation): it can only quash a verdict for a fault of form, not reconsider the facts."],
 ["The Mirror of Justice", "A three-sided prism topped by an eagle that stood on the table of every Russian court; its faces carried the decrees of Peter the Great on justice."],
 ["Etape, transit prison", "Convicts were marched to Siberia from transit prisons (peresylnaya tyurma, Maude: “forwarding prison”) in parties of several hundred, with stages of 20 to 30 versts a day and a night in a halting-station (etape). Political prisoners had better conditions than ordinary convicts."],
 ["Political prisoners", "Revolutionaries of the 1870s–90s (members of “The People’s Will” and other circles, who had aimed at the assassination of Emperor Alexander II in 1881), exiled to Siberia or the far north without or after trial. Nekhludoff meets them for the first time in the transit prisons."],
 ["Easter night", "Easter is the chief feast of the Russian Church. At the midnight service the congregation greets one another with “Christ is risen!” and kisses three times; people bring koulitch (a tall sweet bread) and paska (a sweet curd cheese) to be blessed."],
 ["Single tax", "Nekhludoff’s idea in Part Two, giving the land to the peasants, rests on Henry George’s teaching (1879) that the land belongs to all and that a tax on land value should replace other taxes. Tolstoy accepted it as a practical step."],
 ["Doukhobors", "Spirit-wrestlers, a peaceful sect persecuted in the Caucasus for refusing military service. Tolstoy gave the proceeds of the novel to help their emigration to Canada, and the first English translator, Louise Maude, gave hers to the same cause."],
 ["Translator’s notes", "Maude’s short explanations printed in square brackets in the 1900 text have been left out of the English text; the useful ones are covered in this glossary."],
]
TC = {"translator": "Louise Maude", "year": 1900, "work": "Resurrection", "publisher": "Dodd, Mead and Company, New York (authorised by Tolstoy: his note “This English version of Resurrection is published by Dodd, Mead and Company by my authority” opens the book)",
      "source": "Project Gutenberg ebook #1938", "gutenberg_id": 1938, "url": "https://www.gutenberg.org/ebooks/1938",
      "status": "public domain in the United States (published in 1900, before 1929) and worldwide by the age of the work; Project Gutenberg #1938 lists it as public domain in the USA",
      "edits": ("typography only: line breaks joined, italics marks dropped, “--” set as an em dash, the translator’s preface and the bracketed explanations in the text left out (31 of them), Maude’s chapter headings kept as the chapter titles. "
                "Added by us in front of chapter 1.I: Tolstoy’s four Gospel epigraphs of Part One, which Maude does not print (Matt. 18:21-22 in Maude’s own wording from Part Three, the rest from the King James Bible). "
                "69 scan errors corrected after a second reading (e.g. ‘cars’ for ‘ears’, ‘Norableva’ for ‘Korableva’)."),
      "differences": "Maude’s version follows Tolstoy’s Russian closely in 129 chapters but cuts and softens some passages (about 220 differences were logged in the second reading: omissions, additions, mistranslations, softenings; the largest cuts are the seduction in 1.XVII, the fight and “turn the other cheek” scene in 3.XXVI and a paragraph of 1.XLIV); see review/differences_all.json."}
B = {
 "slug": "resurrection", "prefix": "Resurrection", "lang": "en", "title": "Resurrection", "author": "Leo Tolstoy", "author_ru": "Лев Толстой", "year": 1899, "title_original": "Воскресение",
 "publication_note": "first published in 1899 in the weekly Niva (Нива), with cuts by the censors; the English version by Louise Maude, authorised by Tolstoy, was published by Dodd, Mead in 1900; Tolstoy gave all the proceeds to help the Doukhobors emigrate to Canada",
 "source_note": ("Russian text from ru.wikisource.org («Воскресение», from the Collected Works in eight volumes, Aleksei Komarov’s library): the full novel, three parts, 129 chapters, checked against a second copy (az.lib.ru, the 1983 edition of the Collected Works in 22 volumes). "
                 "Twenty-four obvious scan errors were corrected; the editors’ Russian renderings of French words and the stress marks were left out. "
                 "English text: «Resurrection», translated by Louise Maude (New York: Dodd, Mead and Company, 1900), from Project Gutenberg, ebook #1938; public domain. Tolstoy numbered the chapters only; the chapter titles are those of the English edition."),
 "translated_from": "the Russian original (existing English translation by Louise Maude, 1900; Project Gutenberg #1938)",
 "translation_credit": TC,
 "text_note": ("The English text is Louise Maude’s 1900 translation (public domain), kept as it is with only scan errors corrected. It is not word-for-word: Maude cuts or softens some passages of Tolstoy’s Russian, "
               "notably the seduction scene in Part One, chapter XVII, the cell fight with the “other cheek” exchange in Part Three, chapter XXVI, and some of Tolstoy’s sharpest remarks on law, land and the Church; "
               "the Russian edition has the complete text. The four Gospel epigraphs of Part One are supplied in English from the Bible."),
 "toc_num_mm": 19,
 "parts": K, "names": names, "art": ART, "figures": FIGS, "art_alt": ALT, "glossary": GL,
 "thumb_art": "r07_convoy_road", "thumb_position": "50% 55%", "thumb_sub": "A NOVEL", "cover_bg": ["#1a1d36", "#7a5a4a"],
 "summary": "Prince Nekhludoff, serving on a jury, recognises the prostitute on trial for murder as Katusha, the girl he seduced and abandoned ten years ago, and sees that his own act began her ruin. He sets out to save her: through the courts, the prisons, the Petersburg offices, and then on foot behind the convoy to Siberia. Tolstoy’s last great novel.",
 "site_description": ("Sitting as a juryman in a provincial court, Prince Dmitri Nekhludoff recognises the woman accused of poisoning a merchant: she is Katusha Maslova, the ward of his aunts whom he seduced at nineteen and left with a hundred-rouble note, and whose fall began with that night of Easter fog and breaking ice. "
   "A mistake of the jury sends her to Siberia, and Nekhludoff resolves to atone: he decides to marry her, gives away his land, tours prisons, ministries and drawing-rooms to win her appeal, and follows the convoy east. "
   "Tolstoy’s last novel (1899; three parts, 129 chapters, about 172,000 words in this English version) is both a love story of conscience and a sweeping indictment of courts, prisons, landlords and the Church. "
   "English text by Louise Maude (1900, public domain) set against the Russian original, which you can read in the Russian edition; the notes list where Maude cuts or softens."),
 "tags": ["Tolstoy", "Leo Tolstoy", "Resurrection", "Voskresenie", "Louise Maude", "Nekhludoff", "Maslova", "Russian literature", "classic literature", "novel", "19th century novel", "public domain", "English translation"],
 "hashtags": "#Tolstoy #Resurrection #classicliterature #russianliterature #publicdomain #novel",
 "ru": {"title": "Воскресение", "author": "Лев Толстой", "names": ru_names,
   "note": "Роман 1899 года. Полный текст в трёх частях, 129 глав. Издание для чтения с оригинальными иллюстрациями.",
   "source_note": ("Текст с ru.wikisource.org («Воскресение», по Собранию сочинений в 8 томах, библиотека Алексея Комарова): полный роман, три части, 129 глав, сверен со вторым экземпляром (az.lib.ru, Собрание сочинений в 22 томах, 1983). "
                   "Исправлены двадцать четыре явные ошибки распознавания; редакторские русские переводы французских слов и знаки ударения опущены. Толстой нумеровал главы, но названий им не давал; названия глав взяты из английского издания и переведены для этого издания. "
                   "Эпиграфы к первой части (четыре евангельских места) помещены перед первой главой."),
   "contents": "Содержание", "back": "О тексте", "small": "Текст романа находится в общественном достоянии. Названия глав и иллюстрации сделаны для этого издания. Набрано шрифтом Lora (SIL Open Font License).",
   "description": ("Присяжный заседатель князь Дмитрий Нехлюдов узнаёт в подсудимой, обвиняемой в отравлении купца, Катюшу Маслову, воспитанницу своих тётушек, которую он соблазнил в девятнадцать лет и бросил, оставив сто рублей, и падение которой началось с той пасхальной ночи, тумана и ломающегося льда. "
     "Ошибка присяжных отправляет её в Сибирь, и Нехлюдов решает искупить вину: хочет жениться на ней, раздаёт землю, обходит тюрьмы, министерства и гостиные, чтобы добиться пересмотра дела, и едет следом за этапом. "
     "Последний роман Толстого (1899; три части, 129 глав) — одновременно история любви-совести и приговор судам, тюрьмам, помещикам и церкви. Полный текст по Собранию сочинений."),
   "thumb_sub": "РОМАН", "hashtags": "#Толстой #Воскресение #русскаяклассика #общественноедостояние #роман",
   "tags": ["Толстой", "Лев Толстой", "Воскресение", "Нехлюдов", "Маслова", "русская классика", "роман", "читать онлайн", "общественное достояние"]},
}
json.dump(B, open("book.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("book.json:", len(K), "parts,", len(FIGS), "figures,", len(ART), "openers")
for k in ("1.I", "1.IX", "1.XXXIII", "2.XXXV", "3.XVII", "2.I"): print(k, "|", names[k], "|", ru_names[k])
