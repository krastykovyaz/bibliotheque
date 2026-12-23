#!/usr/bin/env python3
"""Writes book.json. Scene starts come from scenes.json and the row table (build_inputs.py); picture names, alt texts, key pictures and figures from the art_b*.py modules (make_art.py)."""
import json
from make_art import NAMES, ALT, FOCUS as FOCUS_IN, FX, PART_ART, FIGS as FIGS_IN

K = ["0"] + "I II III IV V VI VII VIII IX X XI XII XIII XIV XV XVI XVII XVIII XIX XX XXI XXII XXIII XXIV XXV".split()
EN = ["The Thistle", "The Night at Sado’s", "The Ambush in the Forest", "A Card Evening", "The Flight", "Hadji Murat Comes Over", "The Prince’s Welcome", "Avdeev’s Death", "News from the Village",
      "An Evening in Tiflis", "Hadji Murat in Tiflis", "Loris-Melikov", "The Tale of the Khans", "The Letters", "Vorontsov Writes", "The Emperor", "The Raid", "The Ruined Aul",
      "Butler Meets Hadji Murat", "Shamil’s Council", "Hadji Murat in the Fort", "The Farewell Dinner", "Nukha", "The Decision", "The Last Evening", "The Last Ride"]
RU = ["Репей", "Ночь у Садо", "Секрет в лесу", "Карточный вечер", "Бегство", "Выход к русским", "Приём у князя", "Смерть Авдеева", "Весть из деревни",
      "Вечер в Тифлисе", "Хаджи-Мурат в Тифлисе", "Лорис-Меликов", "Рассказ о ханах", "Письма", "Письмо Воронцова", "Император", "Набег", "Разорённый аул",
      "Бутлер и Хаджи-Мурат", "Совет Шамиля", "Хаджи-Мурат в крепости", "Прощальный обед", "Нуха", "Решение", "Последний вечер", "Последняя скачка"]
assert len(K) == len(EN) == len(RU) == 26

D = [[0.5, 0.55], [0.3, 0.62], [0.72, 0.6]]
FOCUS = {n: FOCUS_IN.get(n, D) for n in NAMES}

SRC_EN = ("Russian text from ru.wikisource.org («Хаджи-Мурат (Толстой)», after the 22-volume Collected Works, vol. 14, Moscow 1983, = rvb.ru), compared word for word with az.lib.ru; "
          "eight scan errors of the Wikisource copy were restored from the other copy and the context (each restores a word; none removes one). The introduction about the thistle, "
          "which the edition leaves unnumbered, is here part 0; chapters I-XXV are numbered as in the edition. "
          "The English translation was made for this edition, paragraph for paragraph; French phrases are left as written and explained in the notes.")
SRC_RU = ("Текст из русской Викитеки («Хаджи-Мурат (Толстой)», по Собранию сочинений в 22 т., т. 14, М., 1983, = rvb.ru), сверенный слово в слово с az.lib.ru; "
          "восемь ошибок распознавания викитечного текста исправлены по второй копии и по смыслу (каждая правка восстанавливает слово, ни одно не удалено). Вступление о репейнике, "
          "которое в издании не нумеруется, здесь часть 0; главы I-XXV пронумерованы как в издании. "
          "Английский перевод сделан для этого издания, абзац за абзацем; французские фразы оставлены как в оригинале и объяснены в примечаниях.")

rows = json.load(open("Hadji_Murat_voice_script.json"))
byid = {r["id"]: r for r in rows}
scenes = json.load(open("scenes.json"))
first_para = {}
for s in scenes:
    first_para.setdefault(s["art"], (byid[s["id"]]["part"], byid[s["id"]]["paragraph"]))
EXTRA = {"114_makhket_night": ("I", 3), "115_door_and_vavilo": ("III", 36), "116_the_couple_after_guests": ("III", 31), "117_midsummer_bouquet": ("0", 2),
         "217_chase_night": ("IV", 12), "218_avdeev_fog": ("V", 10), "219_hadji_alone": ("VI", 55), "220_khan_magoma_dawn": ("IV", 29), "315_church_bread": ("VIII", 29),
         "316_opera_first_row": ("X", 26), "317_hadji_ashamed": ("XI", 21), "412_watch_still": ("XII", 3), "413_saddle_wall": ("XII", 12), "414_letter_desk": ("XIII", 23),
         "613_kitchen_marya": ("XVIII", 30), "614_yusuf_pit": ("XIX", 35), "615_shamil_to_aminet": ("XIX", 36), "616_hadji_tea_window": ("XX", 5), "813_memory_aul": ("XXV", 25),
         "814_fort_gate": ("XXV", 3)}
ART = dict(PART_ART)
assert set(ART) == set(K), set(K) ^ set(ART)
FIGS = []
for name, cap, cap_ru in FIGS_IN:
    if name in ART.values():
        continue
    part, p = EXTRA[name] if name in EXTRA else first_para[name]
    FIGS.append({"part": part, "after": max(1, p if name in EXTRA else p - 1), "art": name, "caption": cap, "caption_ru": cap_ru})
FIGS.sort(key=lambda f: (K.index(f["part"]), f["after"]))

gl = []
for l in open("glossary_all.txt", encoding="utf-8").read().split("\n"):
    if "|" in l:
        a, b = [x.strip() for x in l.split("|", 1)]
        if a:
            gl.append([a, b])

EP = [("0", "IV", "103_ride_into_makhket", "The Thistle and the Flight", "Репей и бегство",
       "A crushed thistle on a field road starts the story; a hunted Avar chieftain rides into a Chechen village, finds a host, and escapes by night from the villagers who would stop him.",
       "Раздавленный репей на полевой дороге начинает рассказ; преследуемый аварский предводитель въезжает в чеченский аул, находит хозяина и ночью уходит от тех, кто хочет его остановить."),
      ("V", "IX", "209_hadji_murat_arrives", "Among the Russians", "Среди русских",
       "Hadji Murat comes over to the Russians at the fort; the young Prince Semyon Vorontsov receives him at the fort, Avdeev’s family at home is shown (chapter VIII), a soldier dies in the hospital, and in the Viceroy’s society at Tiflis the hunted man becomes the talk of the season.",
       "Хаджи-Мурат выходит к русским; в крепости его принимает молодой князь Семён Воронцов, показана семья Авдеева дома (глава VIII), в госпитале умирает солдат, а в обществе наместника в Тифлисе беглый наиб становится новостью сезона."),
      ("X", "XIV", "404_tale_begins", "The Tale of Hadji Murat", "Рассказ Хаджи-Мурата",
       "In Tiflis Hadji Murat tells Loris-Melikov his life: the khans of Khunzakh, the killing of Gamzat in the mosque, Shamil’s rise, and the quarrel with the Imam that made him a fugitive.",
       "В Тифлисе Хаджи-Мурат рассказывает Лорис-Меликову свою жизнь: ханов Хунзаха, убийство Гамзата в мечети, возвышение Шамиля и ссору с имамом, сделавшую его беглецом."),
      ("XV", "XVII", "504_masquerade", "The Emperor and the Raid", "Император и набег",
       "At the court in St Petersburg the Emperor Nicholas decides the fate of the Caucasus; in Chechnya the order is carried out, and a village is razed.",
       "При дворе в Петербурге император Николай решает судьбу Кавказа; в Чечне приказ исполняют, и аул разоряют."),
      ("XVIII", "XXI", "606_council", "The Fort and the Imam", "Крепость и имам",
       "Butler, a young officer, befriends the guest in the fort; in Vedeno Shamil threatens the family of the man who left him; Hadji Murat rides away, and at the farewell dinner for the old commander Butler gambles away money he does not have.",
       "Молодой офицер Бутлер сближается с гостем крепости; в Ведено Шамиль угрожает семье человека, который ушёл от него; Хаджи-Мурат уезжает, а на прощальном обеде старого начальника Бутлер проигрывается в карты."),
      ("XXII", "XXV", "812_papakha_and_thistle", "The Last Ride", "Последняя скачка",
       "In Nukha Hadji Murat learns that his friends will not rescue his family, and one spring morning he flees with his five men; surrounded in a thicket by militia, he dies fighting, and his head is carried round the forts.",
       "В Нухе Хаджи-Мурат узнаёт, что друзья не решаются выручить его семью, и весенним утром уходит в бега с пятью нукерами; окружённый в кустах милицией, он гибнет в бою, а его голову возят по крепостям.")]
for a, b, art, *_ in EP:
    assert art in NAMES, art

B = {
    "slug": "hadji-murat", "prefix": "Hadji_Murat", "lang": "en", "title": "Hadji Murat", "author": "Leo Tolstoy", "author_ru": "Лев Толстой", "year": 1904, "title_original": "Хаджи-Мурат",
    "publication_note": "written between 1896 and 1904 and published after the author’s death, in 1912",
    "source_note": SRC_EN, "translated_from": "the Russian original", "parts": K, "names": dict(zip(K, EN)), "art": ART, "figures": FIGS, "scenes": scenes, "art_alt": {n: ALT[n] for n in NAMES},
    "focus": FOCUS, "fx": FX,
    "glossary": gl, "thumb_art": "209_hadji_murat_arrives", "thumb_position": "50% 40%", "thumb_sub": "A NOVELLA<br>FULL-CAST AUDIOBOOK", "cover_bg": ["#1a2038", "#4a4a7a"],
    "summary": "In 1851 a famous Avar chieftain, quarrelling with the Imam Shamil, comes over to the Russians in the hope of rescuing his family. Tolstoy’s last great work: a plain, unsparing story of a proud man between two empires, begun with a crushed thistle.",
    "site_description": "A walker on a summer field road sees a thistle crushed by a cart-wheel and is reminded of a story he once heard. In the winter of 1851 the Avar chieftain Hadji Murat, Shamil’s best "
                        "commander and now his enemy, rides into a Chechen village with two followers and asks for a night’s shelter, a step towards the Russians. In the fort he is welcomed by Prince "
                        "Vorontsov, shown off in Tiflis society, and questioned by Loris-Melikov; in St Petersburg the Emperor Nicholas I decides what shall be done with the Caucasus; in the mountains "
                        "Shamil holds Hadji Murat’s family as hostages. Hadji Murat, who has not been given the men he asked for to save them, rides out one morning to take them by himself. "
                        "Tolstoy’s last great work (written 1896-1904, published 1912) is told in short plain scenes, with soldiers, princes, mountaineers and an Emperor in turn, and with a thistle at the end.",
    "tags": ["Tolstoy", "Leo Tolstoy", "Hadji Murat", "Hadji Murad", "audiobook", "full cast audiobook", "Russian literature", "classic literature", "novella", "Caucasus", "Shamil", "public domain", "English audiobook"],
    "hashtags": "#Tolstoy #HadjiMurat #audiobook #classicliterature #russianliterature #publicdomain",
    "episodes": [{"title": t, "from_part": a, "to_part": b, "thumb_art": art, "blurb": bl, "title_ru": tr, "blurb_ru": blr} for a, b, art, t, tr, bl, blr in EP],
    "ru": {
        "title": "Хаджи-Мурат", "author": "Лев Толстой", "names": dict(zip(K, RU)),
        "note": "Повесть, написанная в 1896-1904 годах и изданная после смерти автора, в 1912 году. Издание для чтения с оригинальными иллюстрациями.",
        "source_note": SRC_RU, "contents": "Содержание", "back": "О тексте",
        "small": "Текст находится в общественном достоянии. Названия глав и иллюстрации сделаны для этого издания. Набрано шрифтом Lora (SIL Open Font License).",
        "description": "Путник на летней полевой дороге видит репей, раздавленный колесом, и вспоминает давнюю кавказскую историю. Зимой 1851 года аварский предводитель Хаджи-Мурат, лучший наиб Шамиля, "
                       "а теперь его враг, въезжает с двумя спутниками в чеченский аул и просит ночлега: это шаг к русским. В крепости его принимает князь Воронцов, в Тифлисе показывают в обществе, "
                       "Лорис-Меликов расспрашивает о жизни; в Петербурге император Николай I решает, что делать с Кавказом; в горах Шамиль держит семью Хаджи-Мурата заложниками. Не получив людей, "
                       "которых просил, чтобы её спасти, Хаджи-Мурат выезжает одним весенним утром, чтобы отбить её сам. Последнее большое произведение Толстого (1896-1904, издано в 1912) рассказано "
                       "короткими простыми сценами, где по очереди выступают солдаты, князья, горцы и император, а в конце снова репей.",
        "thumb_sub": "ПОВЕСТЬ<br>АУДИОКНИГА ПО РОЛЯМ", "hashtags": "#Толстой #ХаджиМурат #аудиокнига #русскаяклассика #общественноедостояние",
        "tags": ["Толстой", "Лев Толстой", "Хаджи-Мурат", "аудиокнига", "аудиокнига на русском", "аудиокнига по ролям", "русская классика", "повесть", "Кавказ", "Шамиль", "слушать книгу"]},
}
used = {s["art"] for s in scenes}
assert used <= set(NAMES) == set(ALT) | set(NAMES) == set(FOCUS), (used ^ set(NAMES))
assert set(B["art"].values()) <= set(NAMES) and set(FX) <= set(NAMES) and {f["art"] for f in B["figures"]} <= set(NAMES)
json.dump(B, open("book.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("book.json:", len(scenes), "scenes,", len(used), "scene pictures,", len(FIGS), "figures,", len(gl), "glossary entries")
