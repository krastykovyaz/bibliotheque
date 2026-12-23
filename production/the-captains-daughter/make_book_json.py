#!/usr/bin/env python3
"""Writes book.json. Scene starts come from scenes.json (build_inputs.py); picture names and descriptions from scenes_def.py / make_art.py."""
import json
from make_art import NAMES
from scenes_def import SCENES

K = ["I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X", "XI", "XII", "XIII", "XIV"]
EN = ["Sergeant of the Guard", "The Guide", "The Fortress", "The Duel", "Love", "The Pugachev Rising", "The Assault", "The Uninvited Guest", "Parting", "The Siege of the City",
      "The Rebel Settlement", "The Orphan", "The Arrest", "The Trial"]
RU = ["Сержант гвардии", "Вожатый", "Крепость", "Поединок", "Любовь", "Пугачёвщина", "Приступ", "Незваный гость", "Разлука", "Осада города",
      "Мятежная слобода", "Сирота", "Арест", "Суд"]

ALT = {}
for _p, _n, name, desc in SCENES:
    ALT.setdefault(name, desc)
D = [[0.5, 0.55], [0.3, 0.62], [0.72, 0.6]]
FOCUS = {n: D for n in ALT}
FX = {n: "flicker" for n, d in ALT.items() if "candle" in d.lower() or "lamp" in d.lower() or "tallow" in d.lower()}
FX.update({"10_buran": "snow", "11_guide_in_snow": "snow"})

SRC_EN = ("Russian text from ru.wikisource.org (the 1960 edition, after the 1959 Russian Virtual Library), compared word for word with az.lib.ru and with the 1978 Wikisource edition; "
          "six scan errors of the first copy were restored from the other two (each restores a word; none removes one). The proverb epigraph of the whole book and the epigraphs of the chapters are kept. "
          "The appendix «Пропущенная глава» (the Omitted Chapter, not part of the standard text) is left out. "
          "The English translation was made for this edition, paragraph for paragraph; verse epigraphs are translated, and foreign words are left as written and explained in the notes.")
SRC_RU = ("Текст из русской Викитеки (издание 1960 года по РВБ 1959), сверенный слово в слово с az.lib.ru и с изданием 1978 года в Викитеке; "
          "шесть ошибок распознавания первой копии исправлены по двум другим (каждая правка восстанавливает слово, ни одно не удалено). Эпиграф ко всей книге и эпиграфы глав сохранены. "
          "Приложение «Пропущенная глава» (не входит в основной текст) опущено. "
          "Английский перевод сделан для этого издания, абзац за абзацем; стихотворные эпиграфы переведены, иностранные слова оставлены как в оригинале и объяснены в примечаниях.")

rows = json.load(open("The_Captains_Daughter_voice_script.json"))
byid = {r["id"]: r for r in rows}
scenes = json.load(open("scenes.json"))
first_para = {}
for s in scenes:
    first_para.setdefault(s["art"], (byid[s["id"]]["part"], byid[s["id"]]["paragraph"]))


def fig(art, cap, cap_ru):
    part, p = first_para[art]
    return {"part": part, "after": max(1, p - 1), "art": art, "caption": cap, "caption_ru": cap_ru}


ART = {"I": "03_beaupre_arrives", "II": "10_buran", "III": "17_commandants_room", "IV": "26_duel_river", "V": "29_father_letter", "VI": "34_cannon_cleaning", "VII": "45_oath_cross",
       "VIII": "50_pugachev_talk", "IX": "55_horse_and_coat", "X": "58_orenburg_council", "XI": "65_pugachev_hut", "XII": "74_masha_reunion", "XIII": "79_parting_masha", "XIV": "90_masha_at_feet"}
FIGS = [fig("04_beaupre_thrown_out", "Monsieur Beaupré goes out", "Мосье Бопре выходит вон"), fig("07_billiards_zurin", "Zurin’s billiard-room", "Бильярдная Зурина"),
        fig("12_dream_axe", "The dream", "Сон"), fig("19_masha_dinner", "Dinner at the commandant’s", "Обед у коменданта"), fig("21_poem_shvabrin", "The verses", "Стихи"),
        fig("24_haystack_dawn", "The haystacks at dawn", "Стога на заре"), fig("33_secret_letter", "The secret letter", "Секретное письмо"),
        fig("42_assault_gate", "The assault on the gate", "Приступ у ворот"), fig("44_savelich_pleads", "Savelich pleads", "Савельич просит"),
        fig("49_pugachev_feast", "The feast", "Пир у Пугачёва"), fig("57_general_apple_trees", "The general among the apple trees", "Генерал среди яблонь"),
        fig("63_road_to_berda", "The road to Berda", "Дорога в Берду"), fig("69_raven_eagle", "The raven and the eagle", "Ворон и орёл"),
        fig("72_masha_on_floor", "Masha on the floor", "Маша на полу"), fig("75_pugachev_farewell", "Pugachev’s farewell", "Прощание с Пугачёвым"),
        fig("82_commission_hall", "The commission", "Комиссия"), fig("87_garden_lady", "The lady in the garden", "Дама в саду"), fig("89_empress_toilette", "The Empress’s toilette", "Туалет императрицы")]
FIGS = [f for f in FIGS if f["art"] not in ART.values()]

gl, seen = [], set()
for l in open("glossary_all.txt", encoding="utf-8").read().split("\n"):
    if "|" in l:
        a, b = [x.strip() for x in l.split("|", 1)]
        if a and a.lower() not in seen and a.lower() not in {"verst", "monsieur beaupré"}:
            seen.add(a.lower()); gl.append([a, b])

EP = [("I", "II", "10_buran", "The Sergeant and the Guide", "Сержант и вожатый",
       "A country boy of the Simbirsk estate is sent to serve, loses a hundred roubles at billiards, and is saved in a blizzard by a stranger to whom he gives his hareskin coat.",
       "Недоросль из симбирской деревни отправлен на службу, проигрывает сто рублей на бильярде и в буран спасён незнакомцем, которому дарит заячий тулуп."),
      ("III", "V", "26_duel_river", "The Fortress, the Duel, Love", "Крепость, поединок, любовь",
       "Banished to the lonely Belogorsk fortress, Grinyov meets the commandant’s family and Masha, quarrels with Shvabrin, fights him, and is wounded.",
       "Сосланный в глухую Белогорскую крепость, Гринёв знакомится с семьёй коменданта и Машей, ссорится со Швабриным, дерётся и бывает ранен."),
      ("VI", "VIII", "45_oath_cross", "The Rising and the Uninvited Guest", "Пугачёвщина и незваный гость",
       "The rebel Pugachev approaches. The fortress falls, the commandant is hanged, and Grinyov is spared by the very guide to whom he once gave a coat.",
       "Пугачёв подступает к крепости. Крепость взята, коменданта вешают, а Гринёва щадит тот самый вожатый, которому он когда-то подарил тулуп."),
      ("IX", "XI", "58_orenburg_council", "Parting, Siege, the Rebel Settlement", "Разлука, осада, мятежная слобода",
       "Sent away to Orenburg, Grinyov sits through the siege, learns of Masha’s peril, and, refused troops by the general, sets out alone for the fortress, is seized at the rebel settlement of Berda, and begs Pugachev himself to protect the orphan.",
       "Отправленный в Оренбург, Гринёв проводит там осаду, узнаёт об опасности Маши и, не получив войска от генерала, едет в крепость один, попадает в плен в мятежной Берде и просит самого Пугачёва заступиться за сироту."),
      ("XII", "XIV", "90_masha_at_feet", "The Orphan, the Arrest, the Trial", "Сирота, арест, суд",
       "Masha is rescued, Grinyov is arrested as a traitor, and in a garden at Tsarskoye Selo she pleads for him with a stranger, who proves to be the Empress, and wins his pardon.",
       "Машу удаётся спасти, Гринёва арестовывают как изменника, и в саду Царского Села она, не зная, что перед ней императрица, просит за него и добивается помилования.")]

B = {
    "slug": "the-captains-daughter", "prefix": "The_Captains_Daughter", "lang": "en", "title": "The Captain’s Daughter", "author": "Alexander Pushkin", "author_ru": "Александр Пушкин", "year": 1836,
    "title_original": "Капитанская дочка",
    "publication_note": "first published in 1836 in the magazine «Современник»",
    "source_note": SRC_EN, "translated_from": "the Russian original", "parts": K, "names": dict(zip(K, EN)), "art": ART, "figures": FIGS, "scenes": scenes, "art_alt": ALT, "focus": FOCUS, "fx": FX,
    "glossary": gl, "thumb_art": "10_buran", "thumb_position": "50% 45%", "thumb_sub": "A NOVEL<br>FULL-CAST AUDIOBOOK", "cover_bg": ["#0e1426", "#2a3350"],
    "summary": "A young nobleman sent to a lonely fortress falls in love with the commandant’s daughter, and the Pugachev rebellion sweeps over them all. Pushkin’s only finished novel, told by an old man looking back.",
    "site_description": "Pyotr Grinyov, a sixteen-year-old sent to serve at the end of the world, gives his hareskin coat to a stranger who guides him through a blizzard. At the Belogorsk fortress he meets Masha, the commandant’s daughter, and the jealous officer Shvabrin; then the rebel Pugachev sweeps over the steppe. Honour, love and an old debt of kindness carry Grinyov through the rising, the siege of Orenburg and, at the end, an accusation of treason. Pushkin’s only completed novel (1836), told as the memoir of an old man.",
    "tags": ["Pushkin", "Alexander Pushkin", "The Captain's Daughter", "audiobook", "full cast audiobook", "Russian literature", "classic literature", "novel", "Pugachev", "public domain", "English audiobook"],
    "hashtags": "#Pushkin #TheCaptainsDaughter #audiobook #classicliterature #russianliterature #publicdomain",
    "episodes": [{"title": t, "from_part": a, "to_part": b, "thumb_art": art, "blurb": bl, "title_ru": tr, "blurb_ru": blr} for a, b, art, t, tr, bl, blr in EP],
    "ru": {
        "title": "Капитанская дочка", "author": "Александр Пушкин", "names": dict(zip(K, RU)),
        "note": "Роман 1836 года. Издание для чтения с оригинальными иллюстрациями.",
        "source_note": SRC_RU, "contents": "Содержание", "back": "О тексте",
        "small": "Текст находится в общественном достоянии. Названия глав и иллюстрации сделаны для этого издания. Набрано шрифтом Lora (SIL Open Font License).",
        "description": "Шестнадцатилетний Пётр Гринёв, отправленный служить на край света, дарит заячий тулуп незнакомцу, который вывел его из бурана. В Белогорской крепости он встречает Машу, дочь коменданта, и ревнивого офицера Швабрина; потом по степи прокатывается пугачёвщина. Честь, любовь и старый долг доброты проводят Гринёва через бунт, осаду Оренбурга и, наконец, через обвинение в измене. Единственный завершённый роман Пушкина (1836), рассказанный как записки старика.",
        "thumb_sub": "РОМАН<br>АУДИОКНИГА ПО РОЛЯМ", "hashtags": "#Пушкин #Капитанскаядочка #аудиокнига #русскаяклассика #общественноедостояние",
        "tags": ["Пушкин", "Александр Пушкин", "Капитанская дочка", "аудиокнига", "аудиокнига на русском", "аудиокнига по ролям", "русская классика", "роман", "Пугачёв", "слушать книгу"]},
}
used = {s["art"] for s in scenes}
assert used == set(NAMES) - {"cover", "cover_ru"} or used <= set(NAMES), (used ^ set(NAMES))
assert set(B["art"].values()) <= used and set(FX) <= used and {f["art"] for f in B["figures"]} <= used
json.dump(B, open("book.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("book.json:", len(scenes), "scenes,", len(used), "pictures,", len(FIGS), "figures,", len(gl), "glossary entries")
