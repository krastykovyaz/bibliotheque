#!/usr/bin/env python3
"""Writes book.json for the site and the PDFs (reading edition: no voice scripts, scenes or episodes; art_meta_s*.json keeps the whole picture series with part + paragraph anchors for a later video).
The author numbers parts and chapters only: the headings are 'Part One · Chapter I' (no editorial chapter titles)."""
import glob, json
src = json.load(open("source_clean.json", encoding="utf-8"))
K = [x["part"] for x in src]
EN_P = {"1": "Part One", "2": "Part Two", "3": "Part Three"}
RU_P = {"1": "Часть первая", "2": "Часть вторая", "3": "Часть третья"}
NAMES = {k: f"{EN_P[k[0]]} · Chapter {k.split('.')[1]}" for k in K}
NAMES_RU = {k: f"{RU_P[k[0]]} · Глава {k.split('.')[1]}" for k in K}
items = [it for f in sorted(glob.glob("art_meta_s*.json")) for it in json.load(open(f, encoding="utf-8"))]
names = [it["name"] for it in items]; assert len(names) == len(set(names))
ART = {it["part"]: it["name"] for it in items if it.get("art_part")}
assert set(ART) == {"1.I", "2.I", "3.I"}, ART
FIGS = [{"part": it["part"], "after": max(1, it["para"] - 1), "art": it["name"], "caption": it["fig"]["caption"], "caption_ru": it["fig"]["caption_ru"]}
        for it in items if it.get("fig") and not it.get("art_part")]
used = set(ART.values()) | {f["art"] for f in FIGS}
ALT = {it["name"]: it["alt"][:170] for it in items if it["name"] in used}
FOCUS = {it["name"]: it["focus"] for it in items if it["name"] in used}
FX = {it["name"]: it["fx"] for it in items if it["name"] in used and it.get("fx")}
SRC_EN = ("Russian text from ru.wikisource.org («Яма», the text of Kuprin’s Collected Works, vol. 5, Moscow 1958), checked word by word against the az.lib.ru copy: all three parts, 38 chapters, unabridged; only markup was left out, the author’s dedication (present in the lib.ru copy, absent from wikisource) was added, and obvious scan errors were corrected (129 small fixes, listed in source_fixes.json). The author numbered parts and chapters but gave them no titles, so none are added. "
          "English translation by Bernard Guilbert Guerney (1922), from Project Gutenberg ebook #4706; his introduction, translator’s note and 31 footnotes are left out, and his paragraphing was adapted to the Russian, so that every English paragraph faces its Russian paragraph. "
          "His version follows the Russian closely and is complete in prose; it is old and sometimes free, the songs are rendered loosely (28 Russian paragraphs, mostly lines of nonsense singing, have no English), and the differences found are listed in differences.json.")
SRC_RU = ("Текст с ru.wikisource.org («Яма», по Собранию сочинений Куприна, т. 5, М., 1958), сверен слово за словом с копией на az.lib.ru: три части, 38 глав, без сокращений; убрана только разметка, добавлено авторское посвящение (в копии lib.ru оно есть, на Викитеке нет), исправлены явные ошибки распознавания (129 мелких исправлений, список в source_fixes.json). Автор нумеровал части и главы, но названий им не давал, поэтому названий здесь нет. "
          "Английский перевод Бернарда Гилберта Герни (Bernard Guilbert Guerney, 1922) по изданию Project Gutenberg № 4706; введение, примечание и 31 сноска переводчика опущены, абзацы приведены к русскому тексту, так что каждому английскому абзацу соответствует русский. "
          "Перевод близок к оригиналу и в прозе полон, но он старый и местами вольный; песни переданы приблизительно (28 русских абзацев, в основном строки бессмысленного пения, остались без английского); найденные расхождения перечислены в differences.json.")
G = [
    ["Yama", "the Russian word for a hollow or pit, and also for a post-station (yam) where stage-drivers (yamshchiks) lived; the novel’s quarter of licensed brothels grew over the old stage-drivers’ settlement and took its name, Yama, “the Pit”, as the book’s title says."],
    ["Great and Little Yamskaya", "the two streets of the quarter. The houses on Great Yamskaya charge more (from one to three roubles a visit); Little Yamskaya, visited by soldiers and workmen, is much poorer."],
    ["rouble, kopeck", "the rouble (100 kopecks) was the Russian money; the novel keeps accounts in them, from the three roubles a visit at the finest house to the fifty kopecks on Little Yamskaya."],
    ["verst", "a Russian mile, about 1.07 km (two thirds of an English mile)."],
    ["house-keeper (economka)", "in a house of this kind the economka keeps the house and the order and watches the women; the owner, often a woman, is called the madam or, in Russian, the “mistress”."],
    ["student, reporter, the intelligentsia", "Lichonin and Yarchenko are university students, Platonov a newspaper reporter: the educated young men of the 1900s, liberal in talk, whom the book watches closely as visitors to the quarter."],
    ["names", "Guerney’s spellings differ from the modern ones: Jennka (Zhenka, Zhenya, also Jennie), Liubka (Lyubka), Lichonin (Likhonin), Soloviev (Solovyov), Horizon (Gorizont), Emma Edwardovna (Emma Eduardovna)."],
]
B = {
    "slug": "yama", "prefix": "Yama", "lang": "en",
    "title": "Yama (The Pit)", "author": "Alexander Kuprin", "author_ru": "Александр Куприн", "year": 1915, "title_original": "Яма",
    "publication_note": "Part One 1909 (in the miscellany «Земля»), Part Two 1914, Part Three 1915",
    "source_note": SRC_EN, "translated_from": "the Russian original (existing English translation by Bernard Guilbert Guerney, 1922; Project Gutenberg #4706)",
    "translation_credit": {
        "translator": "Bernard Guilbert Guerney", "year": 1922, "work": "Yama [The Pit], a Novel in Three Parts", "source": "Project Gutenberg ebook #4706", "gutenberg_id": 4706,
        "url": "https://www.gutenberg.org/ebooks/4706",
        "status": "public domain in the United States (first published 1922, before 1929); Project Gutenberg distributes it as free to use in the USA",
        "year_note": "The Gutenberg file names the translator and carries his introduction dated New York City, January 1922, and a note that the edition was printed for private circulation (950 copies for America, 550 for Great Britain); it gives no publisher and no copyright page. 1922 as the year of publication rests on that dateline; the publisher and the exact date of issue are not verified. Guerney’s own death date was not checked.",
        "edits": "typography only (line breaks joined, _italics_ marks dropped, the translator’s 31 footnotes and bracketed markers left out of the text); 46 typographical slips of the Gutenberg text corrected (see review/applied_log.json); paragraphs re-cut to the Russian paragraphs without changing the translator’s wording otherwise",
        "differences": "alignment.json and differences.json: 82 differences found by seven second readers (49 mistranslations of a word or detail, 8 omissions, 6 additions, 5 compressions, 14 other); 28 of the 2,460 Russian paragraphs have no English (left empty), nearly all of them lines of nonsense or dialect singing; the English text is otherwise complete: 119,038 words against 92,445 Russian words (ratio 1.29, the same in every chapter)"},
    "text_note": "The English text is Bernard Guilbert Guerney’s translation (1922, public domain), cut to the Russian paragraphs. It follows the original closely; where he gave no English for a Russian line, the English is left empty and nothing is added. This novel is for adult readers.",
    "toc_num_mm": 14, "parts": K, "names": NAMES, "art": ART, "figures": FIGS, "art_alt": ALT, "focus": FOCUS, "fx": FX, "glossary": G,
    "thumb_art": ART["1.I"], "thumb_position": "50% 60%", "thumb_sub": "A NOVEL<br>IN THREE PARTS", "cover_bg": ["#1a1426", "#140e18"],
    "summary": "A reporter, two students and the women of a licensed brothel in the Yamskaya quarter of a southern Russian city: Kuprin’s unsparing and compassionate novel of the daily life of prostitution, for adult readers.",
    "site_description": "“I know that many will find this novel immoral and indecent,” Kuprin wrote in his dedication, “nevertheless, I dedicate it with all my heart to mothers and youths.” Yama, “the Pit”, is the quarter of a southern Russian city where the licensed brothels stand in two streets under red lanterns. Kuprin follows the house of Anna Markovna and its women, such as the proud and bitter Jennka, quiet Tamara and young Liubka, and the men who pass through: the reporter Platonov, who wants to write the truth about it, and the students Lichonin and Yarchenko, who discuss it as an idea until one of them tries to take a woman out of it. Published in three parts (1909, 1914, 1915), it is a serious, much debated classic, written without titillation: the horror, as Platonov says, is that there is no horror, only the everyday trade. This is a novel for adult readers, as the author knew. Complete, 38 chapters, in Bernard Guilbert Guerney’s English translation (1922), paragraph by paragraph beside the Russian original, with illustrations.",
    "tags": ["Kuprin", "Alexander Kuprin", "Yama", "The Pit", "Russian literature", "classic literature", "novel", "social realism", "public domain", "English translation", "Bernard Guilbert Guerney", "adult readers"],
    "hashtags": "#Kuprin #Yama #ThePit #classicliterature #russianliterature #publicdomain #novel",
    "ru": {
        "title": "Яма", "author": "Александр Куприн", "names": NAMES_RU,
        "note": "Роман в трёх частях, 1909–1915. Для взрослых читателей. Полный текст для чтения с английским переводом Бернарда Гилберта Герни и оригинальными иллюстрациями.",
        "source_note": SRC_RU, "contents": "Содержание", "back": "О тексте",
        "small": "Текст находится в общественном достоянии. Иллюстрации сделаны для этого издания. Набрано шрифтом Lora (SIL Open Font License).",
        "description": "«Знаю, что многие найдут эту повесть безнравственной и неприличной, тем не менее от всего сердца посвящаю ее матерям и юношеству». Яма — слобода на окраине южного города, где в двух улицах под красными фонарями стоят дома терпимости. Куприн идёт по дому Анны Марковны и его обитательницам, гордой и озлобленной Женьке, тихой Тамаре, молодой Любке, и по мужчинам, которые приходят туда: репортёру Платонову, который хочет написать об этом правду, и студентам Лихонину и Ярченко, которые обсуждают это как идею, пока один из них не пробует увести отсюда женщину. Роман вышел тремя частями (1909, 1914, 1915); это серьёзная классика, написанная без пикантности: ужас, как говорит Платонов, в том, что никакого ужаса нет, а есть будничное ремесло. Роман для взрослых читателей. Полностью, 38 глав; английский перевод Бернарда Гилберта Герни (1922) абзац за абзацем рядом с русским текстом.",
        "thumb_sub": "РОМАН<br>В ТРЁХ ЧАСТЯХ", "hashtags": "#Куприн #Яма #русскаяклассика #общественноедостояние #роман",
        "tags": ["Куприн", "Александр Куприн", "Яма", "русская классика", "роман", "читать онлайн", "для взрослых"],
    },
}
json.dump(B, open("book.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("book.json:", len(K), "chapters,", len(ART), "part pictures,", len(FIGS), "figures,", len(used), "pictures in the PDF;", len(items), "pictures in art_meta")
