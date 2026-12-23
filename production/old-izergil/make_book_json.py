#!/usr/bin/env python3
"""Writes book.json. Scene starts come from scenes.json (build_inputs.py). No "episodes": the English runs about an hour, one video."""
import json
from make_art import PICTURES

K = ["I", "II", "III"]
EN = ["Larra", "The Life of Izergil", "The Heart of Danko"]
RU = ["Ларра", "Жизнь Изергиль", "Сердце Данко"]
ART = ["01_vineyard", "10_boat", "29_heart"]
ALT = {
    "01_vineyard": "Evening in a vineyard by the sea: singers walk down to the shore, an old woman and a young man stay behind on the ground",
    "02_red_moon": "A huge red moon rising over the steppe, the old woman pointing and the young man lying under the vines",
    "03_larra_shadow": "A moonlit steppe where the shadow of a cloud has the shape of a lonely man",
    "04_great_river": "A land of a great river: an eagle carries a girl away while the men of her tribe shoot arrows in vain",
    "05_return": "A woman and her tall son come back from the mountains and stand before the seated elders",
    "06_judgment": "A proud young man, bound, stands alone between two fires with the whole tribe around him",
    "33_council": "By night the tribe deliberates: the bound youth, his mother on her knees and an old wise man with a staff",
    "07_alone": "A man in a cloak alone on the dark plain under lightning, the tents and people far behind him",
    "34_eagles": "A man lies on the steppe looking up at eagles circling high in the sky, a broken knife in the grass",
    "08_singers": "Women and men singing on the moonlit seashore, their song rising in coloured ribbons",
    "09_loom": "A young woman weaving a carpet at a tall loom in the evening light",
    "10_boat": "A moonlit river: a young fisherman in a white shirt and red sash stands in his boat below a girl's lit window",
    "11_hutsul": "A red-haired Hutsul with great moustaches and a girl at a mountain camp, armed comrades behind them",
    "12_pipe": "The red-haired man walks calmly smoking his pipe between lines of soldiers, a woman watching",
    "13_scutari": "Domes and minarets across the water at sunset, a Turk in a turban in an archway, a woman and a boy on the terrace",
    "14_convent": "A bright convent room: a woman lying ill, a young nun bringing a cup, a young monk at the door",
    "15_polish_river": "A strong woman on a river bank has just flung a small man, hat and all, into the water",
    "16_shadows": "The old woman sits in the night while the pale shapes of the men she loved stand around her in the mist",
    "17_bochnia": "A candlelit room where a gentleman empties a sack of gold coins over a woman's head",
    "18_scarred": "A man with a sabre-scarred face and a black eye patch against an evening sky",
    "19_krakow": "A snowy night in Krakow: a proud nobleman in a four-cornered cap walks away from a woman",
    "20_sentry": "A rainy night: a woman creeps between garden beds towards a sentry with a bayonet and a barn with light in its cracks",
    "21_barn": "Figures steal away from the barn into the stormy forest, the woman leading",
    "22_meadow": "In a grey meadow the woman stands unmoved while the nobleman starts back from her, three men behind",
    "23_sparks": "The dark steppe under storm clouds, dotted with little blue flames, the old woman pointing to them",
    "24_swamp_forest": "A people huddled by their fires in a marsh among giant trees",
    "25_danko_calls": "A young man stands up by the fire and calls his people to go forward",
    "26_march": "A young man leads a line of people through the dark marshy forest",
    "27_storm": "Lightning over the forest: tree branches reach like arms for the small figures struggling on",
    "28_trial": "In the storm an angry crowd with gleaming eyes closes round the young man",
    "29_heart": "Danko holds his burning heart high above his head and the whole forest is flooded with light",
    "30_steppe_open": "The forest ends: a sunlit steppe after rain, a red river, people following the light",
    "31_last_look": "Danko alone, arms open, looking over the free steppe at sunset",
    "32_sleep": "Night by the sea: the old woman asleep on the ground and the young man covering her",
}
FOCUS = {"01_vineyard": [[0.44, 0.7], [0.65, 0.85], [0.15, 0.55]], "02_red_moon": [[0.68, 0.68], [0.5, 0.58], [0.3, 0.85]],
         "03_larra_shadow": [[0.47, 0.52], [0.82, 0.82], [0.8, 0.18]], "04_great_river": [[0.52, 0.3], [0.2, 0.7], [0.75, 0.75]],
         "05_return": [[0.3, 0.7], [0.72, 0.75], [0.5, 0.18]], "06_judgment": [[0.5, 0.55], [0.15, 0.75], [0.84, 0.7]],
         "33_council": [[0.28, 0.65], [0.73, 0.6], [0.5, 0.75]], "07_alone": [[0.29, 0.6], [0.8, 0.65], [0.72, 0.3]],
         "34_eagles": [[0.45, 0.2], [0.55, 0.85], [0.8, 0.3]], "08_singers": [[0.35, 0.72], [0.75, 0.2], [0.82, 0.85]],
         "09_loom": [[0.4, 0.6], [0.68, 0.7], [0.82, 0.28]], "10_boat": [[0.38, 0.6], [0.8, 0.6], [0.5, 0.18]],
         "11_hutsul": [[0.58, 0.4], [0.72, 0.65], [0.18, 0.65]], "12_pipe": [[0.64, 0.4], [0.15, 0.8], [0.85, 0.55]],
         "13_scutari": [[0.83, 0.55], [0.45, 0.8], [0.5, 0.35]], "14_convent": [[0.2, 0.75], [0.5, 0.6], [0.77, 0.65]],
         "15_polish_river": [[0.25, 0.45], [0.58, 0.4], [0.62, 0.85]], "16_shadows": [[0.5, 0.7], [0.15, 0.55], [0.82, 0.55]],
         "17_bochnia": [[0.5, 0.5], [0.65, 0.5], [0.15, 0.55]], "18_scarred": [[0.6, 0.35], [0.18, 0.7], [0.6, 0.75]],
         "19_krakow": [[0.43, 0.65], [0.74, 0.65], [0.2, 0.3]], "20_sentry": [[0.55, 0.6], [0.2, 0.85], [0.8, 0.55]],
         "21_barn": [[0.65, 0.75], [0.27, 0.55], [0.85, 0.3]], "22_meadow": [[0.3, 0.55], [0.57, 0.65], [0.85, 0.7]],
         "23_sparks": [[0.4, 0.68], [0.75, 0.78], [0.7, 0.3]], "24_swamp_forest": [[0.35, 0.78], [0.72, 0.75], [0.5, 0.35]],
         "25_danko_calls": [[0.65, 0.5], [0.22, 0.75], [0.85, 0.75]], "26_march": [[0.65, 0.65], [0.25, 0.75], [0.5, 0.4]],
         "27_storm": [[0.42, 0.35], [0.5, 0.82], [0.15, 0.3]], "28_trial": [[0.5, 0.62], [0.2, 0.7], [0.8, 0.7]],
         "29_heart": [[0.5, 0.25], [0.2, 0.75], [0.8, 0.75]], "30_steppe_open": [[0.5, 0.65], [0.7, 0.45], [0.25, 0.75]],
         "31_last_look": [[0.5, 0.4], [0.5, 0.7], [0.75, 0.35]], "32_sleep": [[0.55, 0.85], [0.7, 0.7], [0.15, 0.6]]}
FX = {**{a: "rain" for a in ("20_sentry", "21_barn", "27_storm", "28_trial")}, "19_krakow": "snow",
      **{a: "flicker" for a in ("06_judgment", "33_council", "17_bochnia", "24_swamp_forest", "25_danko_calls", "29_heart")}}

SRC_EN = ("Russian text from ilibrary.ru, after M. Gorky, Stories, Essays, Memoirs, Plays (Library of World Literature, Moscow, 1975). "
          "The three parts are the author's own; their titles were made for this edition.")
SRC_RU = ("Текст с сайта ilibrary.ru, по изданию: М. Горький. Рассказы. Очерки. Воспоминания. Пьесы («Библиотека всемирной литературы», М., 1975). "
          "Деление на три части авторское; названия частей даны в этом издании.")

scenes = json.load(open("scenes.json"))
B = {
    "slug": "old-izergil",
    "prefix": "Old_Izergil",
    "lang": "en",
    "title": "Old Izergil",
    "author": "Maxim Gorky",
    "author_ru": "Максим Горький",
    "year": 1895,
    "title_original": "Старуха Изергиль",
    "publication_note": "written in 1894; first published in «Самарская газета», 1895",
    "source_note": SRC_EN,
    "translated_from": "the Russian original",
    "parts": K,
    "names": dict(zip(K, EN)),
    "art": dict(zip(K, ART)),
    "scenes": scenes,
    # a framed picture inside the long parts of the PDF, about every 1,500 words ("after": the paragraph of the part it follows)
    "figures": [{"part": p, "after": n, "art": a, "caption": c, "caption_ru": r} for p, n, a, c, r in (
        ("I", 19, "04_great_river", "An eagle came down from the sky.", "Одну из них унес орел."),
        ("I", 51, "34_eagles", "High in the sky mighty eagles sailed.", "Высоко в небе плавали могучие орлы."),
        ("II", 14, "13_scutari", "In Scutari.", "В Скутари."),
        ("II", 28, "20_sentry", "A sentry stood in my way.", "Часовой стоит на моей дороге."),
        ("III", 9, "27_storm", "A thunderstorm broke over the forest.", "Гроза грянула над лесом."))],
    "art_alt": ALT,
    "focus": FOCUS,
    "fx": FX,
    "glossary": [
        ["Akkerman", "a town on the Dniester estuary by the Black Sea, now Bilhorod-Dnistrovskyi in Ukraine."],
        ["Bessarabia", "the land between the Dniester and the Prut, then part of the Russian Empire."],
        ["Larra", "the name means, as Izergil explains, the rejected one, the cast-out."],
        ["Birlad, Prut", "rivers of Romanian Moldavia."],
        ["Dobruja", "the land between the lower Danube and the Black Sea."],
        ["Hutsuls", "highlanders of the eastern Carpathians."],
        ["Scutari", "Üsküdar, the part of Constantinople on the Asian shore."],
        ["Lom Palanka", "the town of Lom on the Bulgarian bank of the Danube."],
        ["Bochnia, Krakow", "towns of southern Poland, then under Austria."],
        ["the rising", "the Polish insurrection of 1863 against Russian rule."],
        ["Magyars", "the Hungarians; Russian troops helped to crush their revolution in 1849."],
        ["for the Greeks", "volunteers from many countries fought for Greek independence from the Turks."],
        ["Galicia", "the region north of the Carpathians, then an Austrian province."]],
    "thumb_art": "29_heart",
    "thumb_position": "50% 50%",
    "thumb_sub": "A STORY<br>FULL-CAST AUDIOBOOK",
    "cover_bg": ["#080d2a", "#110b1a"],
    "summary": "A night by the Black Sea. An old woman who has lived and loved without measure tells a young traveller of Larra, the eagle's son who cared for no one but himself, of her own stormy youth, and of Danko, who tore out his heart to light his people's way.",
    "site_description": "On the shore of the Black Sea, after a day of grape picking, old Izergil talks into the night. First comes the legend of Larra, the son of an eagle, whose punishment for pride is to live for ever alone. Then the story of her own youth: the fisherman, the Hutsul, the Turk, the Poles, the barn near Warsaw. Last, as blue sparks flicker over the steppe, the legend of Danko, who led his people out of a deadly forest by the light of his own burning heart. Gorky's story of 1895 is one of the best known works of his early, romantic years. For adult and older readers: it contains violence and speaks frankly of love, and the old woman's talk carries the prejudices of her time and place.",
    "tags": ["Gorky", "Maxim Gorky", "Old Izergil", "Old Woman Izergil", "Danko", "Larra", "audiobook", "full cast audiobook", "Russian literature", "classic literature", "short story", "public domain", "English audiobook"],
    "hashtags": "#Gorky #audiobook #classicliterature #russianliterature #publicdomain",
    "ru": {
        "title": "Старуха Изергиль",
        "author": "Максим Горький",
        "names": dict(zip(K, RU)),
        "note": "Рассказ 1895 года. Издание для чтения с оригинальными иллюстрациями.",
        "source_note": SRC_RU,
        "contents": "Содержание",
        "back": "О тексте",
        "small": "Текст находится в общественном достоянии. Названия частей и иллюстрации сделаны для этого издания. Набрано шрифтом Lora (SIL Open Font License).",
        "description": "Берег Чёрного моря, ночь после сбора винограда. Старуха Изергиль, много жившая и много любившая, рассказывает молодому спутнику легенду о Ларре, сыне орла, наказанном за гордыню вечным одиночеством, потом — о своей бурной молодости, и, наконец, когда над степью вспыхивают голубые искры, — о Данко, который вырвал из груди горящее сердце, чтобы вывести людей из гибельного леса. Один из самых известных рассказов раннего, романтического Горького (1895). Для взрослых и старших читателей: в нём есть жестокие сцены, откровенный разговор о любви и предрассудки героини и её времени.",
        "thumb_sub": "РАССКАЗ<br>АУДИОКНИГА ПО РОЛЯМ",
        "hashtags": "#Горький #аудиокнига #русскаяклассика #старухаизергиль #общественноедостояние",
        "tags": ["Горький", "Максим Горький", "Старуха Изергиль", "Данко", "Ларра", "аудиокнига", "аудиокнига на русском", "аудиокнига по ролям", "русская классика", "рассказ", "слушать книгу"],
    },
}
used = {s["art"] for s in scenes}
assert used == set(PICTURES) == set(ALT) == set(FOCUS) and set(ART) <= used and set(FX) <= used, (used ^ set(PICTURES), used ^ set(ALT), used ^ set(FOCUS))
json.dump(B, open("book.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("book.json:", len(scenes), "scenes,", len(used), "pictures")
