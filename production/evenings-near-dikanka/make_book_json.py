#!/usr/bin/env python3
"""Writes book.json of the reading edition (no episodes, no voices)."""
import json

K = ["I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX"]
EN = ["Preface to Part One", "The Fair at Sorotchintsy", "Saint John’s Eve", "A May Night, or the Drowned Maiden", "The Lost Letter", "Preface to Part Two",
      "A Terrible Revenge", "Ivan Fyodorovitch Shponka and His Aunt", "A Place Bewitched"]
RU = ["Предисловие к первой части", "Сорочинская ярмарка", "Вечер накануне Ивана Купала", "Майская ночь, или Утопленница", "Пропавшая грамота",
      "Предисловие ко второй части", "Страшная месть", "Иван Фёдорович Шпонька и его тётушка", "Заколдованное место"]
T = {x["part"]: x["paragraphs"] for x in json.load(open("source_clean.json", encoding="utf-8"))}
ART = dict(zip(K, ["01_beekeeper_evening", "02_fair_road", "06_pidorka", "08_serenade", "11_night_tavern", "13_apiary_winter", "14_dnieper", "18_road_home", "21_melon_field"]))


def fig(art, part, start, cap, cap_ru):
    """the picture goes after the Russian paragraph that begins with (or contains) `start`; the English has the same paragraphs."""
    hit = [i for i, p in enumerate(T[part]) if start in p]
    assert hit, (art, start)
    return {"part": part, "after": sum(1 for p in T[part][:hit[0] + 1] if not p.startswith("§ ")), "art": art, "caption": cap, "caption_ru": cap_ru}


def nth(part, head, k=2):
    """the k-th paragraph after the chapter head."""
    return T[part][T[part].index(head) + k]


FIGS = [
    fig("03_fair_booths", "II", nth("II", "§ II", 3), "At the fair", "На ярмарке"),
    fig("04_red_jacket", "II", nth("II", "§ VII", 6), "The snout at the window", "Свиное рыло в окне"),
    fig("05_wedding_dance", "II", nth("II", "§ XIII", 4), "The wedding dance", "Свадебная пляска"),
    fig("07_fern_flower", "III", T["III"][11], "The flower of the fern", "Цветок папоротника"),
    fig("09_head_hut", "IV", nth("IV", "§ II. Голова", 3), "At the village head's", "У головы"),
    fig("10_mermaid_pond", "IV", nth("IV", "§ V. Утопленница", 4), "The drowned maiden", "Утопленница"),
    fig("12_cards_in_hell", "V", T["V"][7], "Cards with the witches", "Игра в дурачки с ведьмами"),
    fig("15_wedding_icons", "VII", nth("VII", "§ I", 2), "The icons are brought out", "Есаул выносит иконы"),
    fig("16_wizard_castle", "VII", nth("VII", "§ VI", 6), "The wizard calls a soul", "Колдун вызывает душу"),
    fig("17_carpathian_rider", "VII", T["VII"][-3], "The horseman on the Carpathians", "Всадник на Карпате"),
    fig("19_dinner", "VIII", nth("VIII", "§ IV. Обед", 8), "Dinner at Storchenko's", "Обед у Сторченко"),
    fig("20_wife_dream", "VIII", T["VIII"][-5], "Shponka's dream", "Сон Шпоньки"),
    fig("22_cauldron", "IX", T["IX"][-14], "The treasure", "Клад"),
]
ALT = {
    "01_beekeeper_evening": "An evening in the beekeeper's hut: men at a table with a candle, pots and melons, a woman by the white stove",
    "02_fair_road": "A summer road with sunflowers: an ox draws a cart of pots, a girl with red ribbons sitting on top",
    "03_fair_booths": "Booths of pots, melons and ribbons at a village fair",
    "04_red_jacket": "A hut at night: a pig's snout looks in at the window while guests sit beside a red jacket",
    "05_wedding_dance": "A fiddler plays and young people dance between whitewashed huts at sunset",
    "06_pidorka": "A girl with red ribbons and a young Cossack in the snow, a church and a lit hut behind them",
    "07_fern_flower": "A dark forest at night, a young man before a fern with one glowing red flower, eyes among the firs",
    "08_serenade": "A moonlit May night: a Cossack with a bandura sings to a girl outside her hut, blossom and a willow",
    "09_head_hut": "Men at the table of the village head by candlelight",
    "10_mermaid_pond": "A pale drowned maiden rises from a moonlit pond before a young Cossack, an old white house behind",
    "11_night_tavern": "A Cossack with a horse and cart at a lit tavern on a dark night",
    "12_cards_in_hell": "An old Cossack playing cards with devils among flames",
    "13_apiary_winter": "A beekeeper in the snow beside straw hives and his hut",
    "14_dnieper": "A Cossack boat on the Dnieper under the moon, dark hills behind",
    "15_wedding_icons": "A wedding: the old captain holds up two icons while a stranger turns into an old man with a tusk",
    "16_wizard_castle": "A wizard in a tall cap calls up the pale shape of a woman beside a dark castle",
    "17_carpathian_rider": "A horseman standing on a snowy Carpathian peak at dusk",
    "18_road_home": "A covered cart and horse on a summer road between fields",
    "19_dinner": "A long dinner table with a roast, pots and melons, the guests seated behind it",
    "20_wife_dream": "A dream: many women with goose beaks float around a man in his nightshirt",
    "21_melon_field": "A melon field on a bright day, an old man dancing among the melons",
    "22_cauldron": "At night a man with a spade beside a cauldron full of gold, a devil in the tree and a pig's head in the sky",
}
SRC_EN = ("Russian text from ru.wikisource.org (mostly the 2001 Academy edition of Gogol's works; A Terrible Revenge after az.lib.ru). English: Constance Garnett's translation "
          "of 1926 (public domain), taken from a scan and checked against the Russian. Gogol's two word lists, a few of his footnotes, a few missed or mistaken "
          "phrases and some words unreadable in the scan were supplied by AI (Claude). «The Night Before Christmas» is published separately and is not included here.")
SRC_RU = ("Текст из русской Викитеки (в основном по Полному собранию сочинений 2001 года; «Страшная месть» по az.lib.ru). Примечания редакторов опущены, "
          "примечания и словарики Гоголя сохранены. Английский перевод: Констанс Гарнетт (1926), пропуски дополнены искусственным интеллектом (Claude). "
          "«Ночь перед Рождеством» издана отдельной книгой и сюда не входит.")

B = {
    "slug": "evenings-near-dikanka", "prefix": "Evenings_Near_Dikanka", "lang": "en",
    "title": "Evenings on a Farm near Dikanka", "author": "Nikolai Gogol", "author_ru": "Николай Гоголь", "year": 1831,
    "title_original": "Вечера на хуторе близ Диканьки",
    "publication_note": "published in St Petersburg in two parts, in 1831 and 1832, as tales collected by the beekeeper Rudy Panko",
    "source_note": SRC_EN,
    "text_note": "Translated by Constance Garnett (1926); gaps filled by AI (Claude).",
    "translated_from": "the Russian original",
    "parts": K, "names": dict(zip(K, EN)), "art": ART, "art_alt": ALT, "figures": FIGS,
    "glossary": [
        ["Dikanka", "a village near Poltava, in what Gogol calls Little Russia, now Ukraine."],
        ["Rudy Panko", "“Red-haired Panko”, the beekeeper who is supposed to have collected the tales."],
        ["khutor", "a farm or hamlet standing by itself in the steppe."],
        ["Zaporozhets", "a Cossack of the free host beyond the rapids of the Dnieper."],
        ["gopak", "a lively Cossack dance."],
    ],
    "cover_bg": ["#0a0f2e", "#12242c"],
    "summary": "Gogol's tales of a Ukrainian village, told by the beekeeper Rudy Panko: a fair and a devil's red jacket, a fern flower, drowned maidens, a lost letter, a wizard on the Dnieper.",
    "site_description": ("Gogol's first book: tales of the Ukrainian countryside supposedly collected by the beekeeper Rudy Panko. A red jacket that brings bad luck "
                         "to a country fair; a treasure bought with blood on St John's Eve; a drowned maiden on a May night; a game of cards in hell; a wizard's "
                         "terrible crime on the Dnieper; a shy landowner and his formidable aunt. Both parts with their prefaces. The volume holds every tale except "
                         "The Night Before Christmas, which is on the shelf as a book of its own."),
    "ru": {
        "title": "Вечера на хуторе близ Диканьки", "author": "Николай Гоголь", "names": dict(zip(K, RU)),
        "note": "Повести, изданные пасичником Рудым Паньком. Обе части с предисловиями, без «Ночи перед Рождеством».",
        "source_note": SRC_RU, "contents": "Содержание", "back": "О тексте",
        "small": "Текст находится в общественном достоянии. Иллюстрации сделаны для этого издания. Набрано шрифтом Lora (SIL Open Font License).",
        "description": ("Первая книга Гоголя: повести, будто бы собранные пасичником Рудым Паньком. Красная свитка на Сорочинской ярмарке, клад в ночь накануне "
                        "Ивана Купала, утопленница в майскую ночь, игра в дурачки в пекле, колдун на Днепре, робкий помещик и его грозная тётушка. Обе части "
                        "с предисловиями. В этот том не вошла «Ночь перед Рождеством»: она стоит на полке отдельной книгой."),
    },
}
assert set(ART.values()) | {f["art"] for f in FIGS} == set(ALT), set(ALT) ^ (set(ART.values()) | {f["art"] for f in FIGS})
json.dump(B, open("book.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("book.json written,", len(FIGS), "figures")
