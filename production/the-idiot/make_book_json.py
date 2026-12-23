#!/usr/bin/env python3
"""Writes book.json for the site and the PDFs (reading edition: no voice scripts, scenes or episodes; art_meta_s*.json keeps the whole picture series with part + paragraph anchors for a later video).
The author numbers parts and chapters only: the headings are 'Part One · Chapter I' (no editorial chapter titles)."""
import glob, json
src = json.load(open("source_clean.json", encoding="utf-8"))
K = [x["part"] for x in src]
EN_P = {"1": "Part One", "2": "Part Two", "3": "Part Three", "4": "Part Four"}
RU_P = {"1": "Часть первая", "2": "Часть вторая", "3": "Часть третья", "4": "Часть четвёртая"}
NAMES = {k: f"{EN_P[k[0]]} · Chapter {k.split('.')[1]}" for k in K}
NAMES_RU = {k: f"{RU_P[k[0]]} · Глава {k.split('.')[1]}" for k in K}
items = [it for f in sorted(glob.glob("art_meta_s*.json")) for it in json.load(open(f, encoding="utf-8"))]
names = [it["name"] for it in items]; assert len(names) == len(set(names))
ART = {it["part"]: it["name"] for it in items if it.get("art_part")}
assert set(ART) == {"1.I", "2.I", "3.I", "4.I"}, ART
FIGS = [{"part": it["part"], "after": max(1, it["para"] - 1), "art": it["name"], "caption": it["fig"]["caption"], "caption_ru": it["fig"]["caption_ru"]}
        for it in items if it.get("fig") and not it.get("art_part")]
used = set(ART.values()) | {f["art"] for f in FIGS}
ALT = {it["name"]: it["alt"][:170] for it in items if it["name"] in used}
FOCUS = {it["name"]: it["focus"] for it in items if it["name"] in used}
FX = {it["name"]: it["fx"] for it in items if it["name"] in used and it.get("fx")}
SRC_EN = ("Russian text from ru.wikisource.org («Идиот», the text of Dostoevsky’s Complete Works in 30 volumes), checked against the az.lib.ru copy: all four parts, 50 chapters, unabridged; "
          "only markup and the editors’ footnotes (Russian renderings of the French phrases) were left out, and 58 obvious scan errors were corrected. The author numbered parts and chapters but gave them no titles, so none are added. "
          "English translation by Eva Martin (1915), from Project Gutenberg ebook #2638; the translator’s six bracketed notes are left out and her paragraphing was adapted to the Russian, so that every English paragraph faces its Russian paragraph. Where Martin left out whole paragraphs, sentences or verses of the ballad, they were translated for this edition by Claude, an AI model made by Anthropic. "
          "Her version is free and sometimes compresses the original; her wording is not rewritten, and her mistranslations and compressions are left as they are.")
SRC_RU = ("Текст с ru.wikisource.org («Идиот», по Полному собранию сочинений Достоевского в 30 томах), сверен с копией на az.lib.ru: четыре части, 50 глав, без сокращений; "
          "убраны только разметка и примечания издателей (переводы французских фраз), исправлены 58 явных ошибок распознавания. Автор нумеровал части и главы, но названий им не давал, поэтому названий здесь нет. "
          "Английский перевод Евы Мартин (1915) по изданию Project Gutenberg № 2638; абзацы приведены к русскому тексту, так что каждому английскому абзацу соответствует русский. "
          "Перевод свободный и местами короче оригинала: пропущенные переводчицей абзацы, фразы и строфы переведены для этого издания ИИ Claude (компания Anthropic); её сокращения и неточности не исправлялись.")
G = [
    ["Names and patronymics", "Russians address one another by first name and patronymic (Lev Nikolaevich, Nastasya Filippovna), and by diminutives among intimates (Ganya, Kolya, Varya, Parfen). Martin’s English spellings of the names differ from the modern ones: Muishkin = Myshkin, Rogojin = Rogozhin, Nastasia Philipovna = Nastasya Filippovna, Gania = Ganya, Lebedeff = Lebedev, Evgenie Pavlovitch = Evgeny Pavlovich, Hippolyte = Ippolit."],
    ["rouble, kopeck", "the rouble (100 kopecks) was the Russian money; a clerk lived on a few hundred roubles a year, so the hundred thousand that Rogozhin brings for Nastasya Filippovna is an enormous fortune."],
    ["verst", "a Russian mile, about 1.07 km (two thirds of an English mile)."],
    ["Petersburg and Pavlovsk", "St Petersburg was the capital; Pavlovsk was a fashionable summer resort a short railway journey to the south, with a great park and a concert hall (the “vauxhall”), where much of Parts Two to Four is set. A dacha is a summer house."],
    ["Holbein’s “Dead Christ”", "Hans Holbein the Younger’s painting of the dead Christ in the tomb (Basel, 1521–22), which Dostoevsky saw in 1867; Rogozhin has a copy over a door of his house, and it troubles Myshkin and Ippolit."],
    ["Ranks and titles", "the Table of Ranks gave every official a numbered rank; General Epanchin is a general of the civil service, Ganya is a junior clerk. “Prince”, “Count” are hereditary titles."],
    ["epilepsy (“the falling sickness”)", "Prince Myshkin suffers from epilepsy, which Dostoevsky himself had; his illness sent him to a Swiss clinic, and the novel gives his fits an uncanny moment of bliss before they strike."],
    ["The Poor Knight", "Pushkin’s ballad (1829) about a poor knight devoted to a vision of the Virgin, which Aglaya recites in Part Two; the letters A.M.D. on the knight’s shield stand for Ave Mater Dei, and she reads them as N.F.B."],
    ["young radicals of the 1860s", "the “sons of the nihilists” who burst into Myshkin’s villa in Part Two are poor young men of the radical generation, who demand money as a right and mock the old order."],
]
B = {
    "slug": "the-idiot", "prefix": "The_Idiot", "lang": "en",
    "title": "The Idiot", "author": "Fyodor Dostoevsky", "author_ru": "Фёдор Достоевский", "year": 1869, "title_original": "Идиот",
    "publication_note": "first published in «Русский вестник» (The Russian Messenger), January 1868 to February 1869; as a book in 1874",
    "source_note": SRC_EN, "translated_from": "the Russian original (existing English translation by Eva Martin, 1915; Project Gutenberg #2638)",
    "translation_credit": {
        "translator": "Eva Martin", "gaps_translated_by": "Claude (Anthropic), an AI model", "year": 1915, "work": "The Idiot", "source": "Project Gutenberg ebook #2638", "gutenberg_id": 2638,
        "url": "https://www.gutenberg.org/ebooks/2638",
        "status": "public domain (published 1915, before 1929; Project Gutenberg gives the work as public domain in the USA)",
        "year_note": "The Gutenberg file names the translator (Eva Martin) but gives no year or publisher; 1915 is the year in Wikipedia’s list of English translations of The Idiot (the 1913 often quoted belongs to Constance Garnett). The original edition and publisher are not verified.",
        "edits": "typography only (line breaks joined, _italics_ marks dropped, the translator’s bracketed notes left out of the text); typographical slips of the Gutenberg text corrected (27, see review/applied_log.json); paragraphs re-cut to the Russian paragraphs without rewriting her words; omissions filled with a translation by Claude (AI), listed in gaps_filled.json",
        "differences": "alignment.json and differences.json: Martin is free and often compresses; 111 Russian paragraphs that had no English of hers and about 90 omitted sentences or clauses are now supplied by Claude (gaps_filled.json); compressions and mistranslations are listed but not changed"},
    "text_note": "The English text is Eva Martin’s translation (1915, public domain). Passages she left out were translated by Claude, an AI model made by Anthropic, and added at their places; her compressions and mistranslations are left as they are.",
    "toc_num_mm": 14, "parts": K, "names": NAMES, "art": ART, "figures": FIGS, "art_alt": ALT, "focus": FOCUS, "fx": FX, "glossary": G,
    "thumb_art": ART["1.I"], "thumb_position": "50% 60%", "thumb_sub": "A NOVEL<br>IN FOUR PARTS", "cover_bg": ["#141a2a", "#0e1220"],
    "summary": "Prince Myshkin, a gentle young man back from a Swiss clinic, steps off a train in Petersburg into a world of money, pride and passion: the passionate Rogozhin, the tormented and magnificent Nastasya Filippovna, the proud Aglaya. Dostoevsky’s novel of a “positively good man” among people who cannot bear his goodness.",
    "site_description": "“Towards the end of November, during a thaw, at nine o’clock one morning, a train on the Warsaw and Petersburg railway was approaching the latter city at full speed.” On that train two young men meet: Rogozhin, a merchant’s son with a fortune and a fever of love, and Prince Lev Myshkin, just returned from a Swiss sanatorium, trusting, shy and uncannily perceptive. In Petersburg and at the summer villas of Pavlovsk he is drawn into the household of General Epanchin and his three daughters, the schemes around the beautiful and wounded Nastasya Filippovna, and a world in which a hundred thousand roubles can be thrown into a fire. Dostoevsky wrote the novel in 1867–1869, while living abroad in poverty, to portray “a positively good and beautiful man”. Complete in four parts and 50 chapters, in Eva Martin’s English translation (1915), with the passages she left out translated by Claude (AI), paragraph by paragraph beside the Russian original, with illustrations.",
    "tags": ["Dostoevsky", "Fyodor Dostoevsky", "The Idiot", "Prince Myshkin", "Nastasya Filippovna", "Rogozhin", "Russian literature", "classic literature", "novel", "Saint Petersburg", "public domain", "English translation", "Eva Martin"],
    "hashtags": "#Dostoevsky #TheIdiot #classicliterature #russianliterature #publicdomain #novel",
    "ru": {
        "title": "Идиот", "author": "Фёдор Достоевский", "names": NAMES_RU,
        "note": "Роман в четырёх частях, 1868–1869. Полный текст для чтения с английским переводом Евы Мартин (пропуски переведены ИИ Claude) и оригинальными иллюстрациями.",
        "source_note": SRC_RU, "contents": "Содержание", "back": "О тексте",
        "small": "Текст находится в общественном достоянии. Иллюстрации сделаны для этого издания. Набрано шрифтом Lora (SIL Open Font License).",
        "description": "«В конце ноября, в оттепель, часов в девять утра, поезд Петербургско-Варшавской железной дороги на всех парах подходил к Петербургу». В вагоне третьего класса встречаются двое молодых людей: Рогожин, купеческий сын с наследством и лихорадкой любви, и князь Лев Мышкин, только что вернувшийся из швейцарской лечебницы, доверчивый, застенчивый и необыкновенно проницательный. В Петербурге и на павловских дачах он оказывается среди семьи генерала Епанчина и его трёх дочерей, в круговороте вокруг прекрасной и израненной Настасьи Филипповны, в мире, где сто тысяч рублей бросают в огонь. Достоевский писал роман в 1867–1869 годах живя за границей в нужде, чтобы изобразить «положительно прекрасного человека». Полностью, четыре части, 50 глав; английский перевод Евы Мартин (1915; пропуски переведены ИИ Claude) абзац за абзацем рядом с русским текстом.",
        "thumb_sub": "РОМАН<br>В ЧЕТЫРЁХ ЧАСТЯХ", "hashtags": "#Достоевский #Идиот #русскаяклассика #общественноедостояние #роман",
        "tags": ["Достоевский", "Фёдор Достоевский", "Идиот", "князь Мышкин", "Настасья Филипповна", "русская классика", "роман", "читать онлайн", "Петербург"],
    },
}
json.dump(B, open("book.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("book.json:", len(K), "chapters,", len(ART), "part pictures,", len(FIGS), "figures,", len(used), "pictures in the PDF;", len(items), "pictures in art_meta")
