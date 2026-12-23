#!/usr/bin/env python3
"""Writes book.json. Scene starts come from scenes.json and the row table (build_inputs.py); titles, picture descriptions and the glossary pieces from meta.json."""
import json
from make_art import NAMES

meta = json.load(open("meta.json", encoding="utf-8"))
K = [x["part"] for x in json.load(open("source_clean.json", encoding="utf-8"))]
EN = [meta["names"][k] for k in K]
RU = [meta["names_ru"][k] for k in K]
ALT = {n: meta["art_desc"][n] for n in NAMES}
D1 = [[0.5, 0.55], [0.3, 0.62], [0.72, 0.6]]
D2 = [[0.5, 0.52], [0.7, 0.62], [0.28, 0.58]]
D3 = [[0.38, 0.6], [0.62, 0.55], [0.8, 0.65]]
FOCUS = {n: [D1, D2, D3][i % 3] for i, n in enumerate(sorted(NAMES))}
CANDLE = ("blindage", "shelter", "room", "ward", "hospital", "dressing", "hut", "letter", "inn", "sleepless", "prayer", "lots", "card", "quarrel", "lodging", "porter", "commissary", "operating",
          "piano", "song", "tea", "kalugin", "lodging", "dinner", "lodging")
FX = {n: "flicker" for n in NAMES if any(w in n for w in CANDLE) and not any(w in n for w in ("night_outside", "street", "on_the_road", "porch"))}

SRC_EN = ("Russian text from ru.wikisource.org (the three sketches: «Севастополь в декабре месяце» after the 12-volume Collected Works of 1972-76, «Севастополь в мае» and «Севастополь в августе 1855 года» "
          "after lib.ru), compared word for word with the lib.ru copies; the editors' Russian renderings of the French, Polish and Latin phrases and the rows of dots between sections were left out, "
          "Tolstoy's own footnotes are kept in square brackets; two typing slips were mended. The sketches are parts I (December), II.1-16 (May) and III.1-27 (August); the chapters are numbered as in the original "
          "(December has none), the chapter titles were made for this edition. The English translation was made for this edition, paragraph for paragraph, and the foreign phrases are given in English.")
SRC_RU = ("Текст из русской Викитеки (три рассказа: «Севастополь в декабре месяце» по двенадцатитомному Собранию сочинений 1972-1976, «Севастополь в мае» и «Севастополь в августе 1855 года» по lib.ru), "
          "сверенный слово в слово с копиями lib.ru; русские переводы французских, польских и латинских фраз, сделанные издателями, и ряды точек между разделами опущены, собственные сноски Толстого оставлены "
          "в квадратных скобках; исправлены две опечатки. Рассказы обозначены так: I (декабрь), II.1-16 (май), III.1-27 (август); главы пронумерованы, как у автора (в «Декабре» их нет), "
          "названия глав сделаны для этого издания. Перевод на английский сделан для этого издания, абзац за абзацем, иноязычные фразы даны по-английски.")

rows = json.load(open("Sevastopol_Sketches_voice_script.json", encoding="utf-8"))
byid = {r["id"]: r for r in rows}
scenes = json.load(open("scenes.json", encoding="utf-8"))
first_para = {}
for s in scenes:
    first_para.setdefault(s["art"], (byid[s["id"]]["part"], byid[s["id"]]["paragraph"]))


def fig(art, cap, cap_ru):
    part, p = first_para[art]
    return {"part": part, "after": max(1, p - 1), "art": art, "caption": cap, "caption_ru": cap_ru}


# opening picture (a new page) for these parts: the first picture that starts in the part
OPEN = ["I", "II.1", "II.3", "II.5", "II.9", "II.10", "II.12", "II.13", "II.15", "II.16", "III.1", "III.3", "III.6", "III.9", "III.10", "III.12", "III.15", "III.17", "III.18", "III.21", "III.22", "III.25", "III.27"]
ART = {}
for p in OPEN:
    arts = [s["art"] for s in scenes if byid[s["id"]]["part"] == p]
    ART[p] = arts[0]
FIGS = [fig("d03_quay_square", "The Count's Quay", "Графская пристань"), fig("d05_hospital_wards", "The hospital", "Госпиталь"), fig("d10_mud_slope", "The slope to the Fourth Bastion", "Склон к четвёртому бастиону"),
        fig("d12_gun_fires", "On the battery", "На батарее")]
FIGS = [f for f in FIGS if f["art"] not in ART.values()]

GLOSS_ORDER = ["staff-captain", "ensign", "junker", "adjutant", "orderly", "Sister of Mercy", "the Fourth Bastion", "Malakhov Kurgan", "Sapun Hill", "the Count's Quay", "Duvanka", "rifle-pits", "sortie",
               "gabions", "traverse", "blindage", "mortar", "sentry's cry", "dressing station", "flag of truce", "zouave", "golden sword", "Cross of St. George", "post station", "travel allowance",
               "commissary agent", "bank", "Kazarsky monument", "Totleben", "Pelissier", "cadet corps", "eight bells", "nankeen", "the Yazonovsky Redoubt"]
gl = dict(meta["glossary"])
GLOSSARY = [["the siege of Sevastopol", "In the Crimean War Britain, France, Turkey and Sardinia besieged the Russian naval base of Sevastopol from October 1854 until the Russians left the southern part of the city on 8 September 1855 (new style: 9 September). Tolstoy served there as an artillery officer and wrote the three sketches while the siege was still going on."],
            ["Admiral Kornilov", "The commander of the naval defence, mortally wounded on the first day of the bombardment, 5 October 1854; his words «We shall die, lads, but we shall not give up Sevastopol» are quoted in the December sketch."]] + \
           [[k, gl[k]] for k in GLOSS_ORDER if k in gl]
assert len(GLOSSARY) >= 30, len(GLOSSARY)

EPS = [("I", "II.2", "d11_fourth_bastion", "Sevastopol in December", "Севастополь в декабре",
        "A winter morning in the besieged town: the ferry across the bay, the hospital, the tavern, the Fourth Bastion under fire. Then the first spring evening of the second sketch, on the Boulevard, with Staff-Captain Mikhailov.",
        "Зимнее утро в осаждённом городе: ялик через бухту, госпиталь, трактир, четвёртый бастион под огнём. Затем первый весенний вечер второго рассказа, на бульваре, со штабс-капитаном Михайловым."),
       ("II.3", "II.9", "m05d_window_watching_shells", "Vanity and Fear", "Тщеславие и страх",
        "In May the Boulevard is full of vain officers, and the night brings the attack. Mikhailov writes his last letter, the officers drink tea at the window, the wounded stream back and the adjutant Kalugin goes under fire.",
        "В мае бульвар полон тщеславных офицеров, а ночью начинается штурм. Михайлов пишет последнее письмо, офицеры пьют чай у окна, с позиций несут раненых, и адъютант Калугин идёт под огонь."),
       ("II.10", "III.2", "m16b_soldiers_talk", "The Sortie and the Truce", "Вылазка и перемирие",
        "The night battle in the rifle-pits and the long walk of the wounded Mikhailov, the morning of the truce when French and Russian soldiers talk across the white flags. The August sketch opens on a hot dusty road.",
        "Ночной бой в ложементах и долгий путь раненого Михайлова; утро перемирия, когда французы и русские разговаривают под белыми флагами. Рассказ об августе начинается на жаркой пыльной дороге."),
       ("III.3", "III.10", "a06b_porch_talk", "The Brothers", "Братья",
        "At a post station in August the two Kozeltsov brothers meet. The elder is going back to the war, the younger, Volodya, has asked to be sent into the siege, and together they drive to Sevastopol.",
        "На почтовой станции в августе встречаются братья Козельцовы: старший возвращается на войну, младший, Володя, сам попросился в осаждённый город; и вместе они едут в Севастополь."),
       ("III.11", "III.19", "a16a_company_blindage", "The Young Ensign", "Юный прапорщик",
        "Volodya's first night in Sevastopol: the dressing station, the dark streets, a prayer, the bastion, the card game and the long argument among the artillery officers over horses and profits.",
        "Первая ночь Володи в Севастополе: перевязочный пункт, тёмные улицы, молитва, бастион, карточная игра и долгий спор батарейных офицеров о лошадях и доходах."),
       ("III.20", "III.27", "a25a_the_run_to_the_company", "The Twenty-Seventh of August", "Двадцать седьмое августа",
        "The lots are drawn, Volodya goes up to the Kornilov battery, and on the morning of the assault the brothers are separated. The last chapter crosses the bridge of boats with the retreating army.",
        "Бросают жребий, Володя идёт на батарею Корнилова, и утром, в день штурма, братья разлучаются. Последняя глава переходит с отступающей армией по мосту.")]
episodes = []
for a, b, t_art, t, tr, bl, blr in EPS:
    assert a in K and b in K and t_art in NAMES
    episodes.append({"title": t, "from_part": a, "to_part": b, "thumb_art": t_art, "blurb": bl, "title_ru": tr, "blurb_ru": blr})

B = {
    "slug": "sevastopol-sketches",
    "prefix": "Sevastopol_Sketches",
    "lang": "en",
    "title": "Sevastopol Sketches",
    "author": "Leo Tolstoy",
    "author_ru": "Лев Толстой",
    "year": 1855,
    "title_original": "Севастопольские рассказы",
    "publication_note": "three sketches written during the siege of Sevastopol: «Sevastopol in December» (1855), «Sevastopol in May» (1855) and «Sevastopol in August 1855» (1856); Tolstoy served as an artillery officer in the besieged city",
    "source_note": SRC_EN,
    "translated_from": "the Russian original",
    "parts": K,
    "names": dict(zip(K, EN)),
    "art": ART,
    "figures": FIGS,
    "scenes": scenes,
    "art_alt": ALT,
    "focus": FOCUS,
    "fx": FX,
    "glossary": GLOSSARY,
    "thumb_art": "d13_homeward_sunset",
    "thumb_position": "50% 60%",
    "thumb_sub": "THREE SKETCHES<br>OF THE SIEGE",
    "cover_bg": ["#10142c", "#0e1020"],
    "summary": "Three sketches of the siege of Sevastopol, written by Tolstoy on the spot: a winter morning in the hospitals and bastions, a May night in which vain officers go under fire, and the August days of two brothers who lose each other on the day the city falls. War without glory, and with a hero Tolstoy names at the end: truth.",
    "site_description": "In 1855 the young artillery officer Leo Tolstoy sent from the besieged city of Sevastopol three sketches that made him famous. «Sevastopol in December» walks the reader from the Count's Quay through the hospital to the Fourth Bastion. «Sevastopol in May» follows the vain officers of the Boulevard and the shy staff-captain Mikhailov through a night attack, a wounded man's crawl back for a comrade, and the truce when the two armies talk across the white flags. «Sevastopol in August 1855» is the story of the Kozeltsov brothers, the young ensign Volodya and the veteran Mikhail, until the day the army leaves the city. Spoken in a full cast, in six episodes of about fifty minutes each. Content note: the siege is shown without glory, with wounded men, hospitals, and the deaths of soldiers and officers; nothing is shown graphically, but the subject is war.",
    "tags": ["Tolstoy", "Leo Tolstoy", "Sevastopol Sketches", "Sevastopol in December", "Sevastopol in May", "Sevastopol in August", "audiobook", "full cast audiobook", "Russian literature", "classic literature",
             "war stories", "Crimean War", "public domain", "English audiobook"],
    "hashtags": "#Tolstoy #audiobook #classicliterature #russianliterature #crimeanwar #publicdomain",
    "episodes": episodes,
    "ru": {
        "title": "Севастопольские рассказы",
        "author": "Лев Толстой",
        "names": dict(zip(K, RU)),
        "note": "Три рассказа 1855-1856 годов, написанные во время обороны Севастополя. Издание для чтения с оригинальными иллюстрациями.",
        "source_note": SRC_RU,
        "contents": "Содержание",
        "back": "О тексте",
        "small": "Текст находится в общественном достоянии. Названия глав и иллюстрации сделаны для этого издания. Набрано шрифтом Lora (SIL Open Font License).",
        "description": "В 1855 году молодой артиллерийский офицер Лев Толстой прислал из осаждённого Севастополя три очерка, которые сделали его известным. «Севастополь в декабре месяце» ведёт читателя от Графской пристани через госпиталь на четвёртый бастион. «Севастополь в мае» следует за тщеславными офицерами бульвара и робким штабс-капитаном Михайловым через ночной бой, возвращение за раненым товарищем и перемирие, когда две армии разговаривают под белыми флагами. «Севастополь в августе 1855 года» рассказывает о братьях Козельцовых, юном прапорщике Володе и бывалом Михаиле, вплоть до дня, когда армия оставляет город. Читают по ролям, шесть серий примерно по пятьдесят минут. Примечание: осада показана без славы, с ранеными, госпиталями и гибелью солдат и офицеров; ничего не показано натуралистично, но тема произведения - война.",
        "thumb_sub": "ТРИ РАССКАЗА<br>ОБ ОСАДЕ",
        "hashtags": "#Толстой #аудиокнига #русскаяклассика #Севастополь #общественноедостояние",
        "tags": ["Толстой", "Лев Толстой", "Севастопольские рассказы", "Севастополь в декабре месяце", "Севастополь в мае", "Севастополь в августе 1855 года", "аудиокнига", "аудиокнига на русском",
                 "аудиокнига по ролям", "русская классика", "Крымская война", "слушать книгу"],
    },
}
used = {s["art"] for s in scenes}
assert used == set(NAMES) == set(ALT) == set(FOCUS), (used ^ set(NAMES))
assert set(B["art"].values()) <= used and set(FX) <= used and {f["art"] for f in B["figures"]} <= used
json.dump(B, open("book.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("book.json:", len(scenes), "scenes,", len(used), "pictures,", len(FIGS), "figures,", len(ART), "opening pictures,", len(FX), "fx, glossary", len(GLOSSARY))
