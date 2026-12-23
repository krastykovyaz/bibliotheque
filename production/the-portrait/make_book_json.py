#!/usr/bin/env python3
"""Writes book.json. Scene starts come from scenes.json and the row table (build_inputs.py); picture names from make_art.py."""
import json
from make_art import NAMES

K = ["I", "II"]
EN = ["Chartkov and the Portrait", "The Moneylender’s Tale"]
RU = ["Чартков и портрет", "Рассказ о ростовщике"]

ALT = {
    "01_picture_shop": "A cold afternoon in Shchukin Yard: a crowd before a little picture shop hung with prints and gilt-framed daubs, and the young painter Chartkov in a worn coat watching",
    "02_dealer_pitch": "The small grey dealer in a frieze overcoat holds up a varnished winter landscape to Chartkov, who stands with a patient, embarrassed look",
    "03_portrait_found": "Among heaps of dusty old canvases Chartkov holds up a portrait of an old man with a bronze face whose eyes seem alive; a woman behind him draws back",
    "04_dusk_walk": "Chartkov walks home at dusk through a Petersburg street under a red afterglow and a rising moon, the old portrait under his arm",
    "05_studio_nikita": "The poor studio at night: Nikita in a blue shirt stands by the easel, Chartkov sits tired on the narrow sofa, and the newly bought portrait looks out from the wall",
    "06_professor_warns": "In the Academy classroom the white-bearded professor warns the young Chartkov, plaster casts on the shelf behind them",
    "07_envy_rich_painter": "Chartkov alone at his easel in a bare attic dreams, in a dark bubble, of the rich painter’s world: gold coins, fine clothes and a lady",
    "08_face_in_moonlight": "In the moonlit studio a bronze face with glowing eyes looks out from behind a canvas, and Chartkov recoils",
    "09_fear_corner": "Chartkov crouches in a corner of the studio, afraid, while the portrait on the wall seems to stare at him with golden eyes",
    "10_dream_old_man": "A dream: the old man, tall in his wide robe, has stepped out of the empty frame and sits beside Chartkov’s bed, rolls of gold shining on the floor",
    "11_dream_lips": "Chartkov stands before the uncovered portrait; the glowing eyes fill the frame and the shadows seem to reach toward him",
    "12_night_window": "At the open window Chartkov looks out over moonlit rooftops and small clouds, trying to calm his heart",
    "13_morning_after": "A grey morning: Chartkov sits with his head on his hand while rolls of gold float in his imagination beside the portrait",
    "14_landlord_quarter": "The stout landlord and the quarter-officer in his three-cornered hat call on Chartkov for the rent; the portrait watches from the wall",
    "15_roll_falls": "The quarter-officer’s heavy hand breaks the frame of the portrait and a roll in blue paper falls glittering to the floor as Chartkov lunges for it",
    "16_gold_table": "Alone at night Chartkov sits before a heap of gold coins that glows on the table, the portrait in the corner",
    "17_tailor_spree": "Chartkov in a new tail-coat, with an eye-glass, struts along a Petersburg street while his old professor stares in astonishment from the bridge",
    "18_new_studio_newspaper": "In his splendid new studio on the Nevsky Prospect Chartkov reads, delighted, the first newspaper article about himself",
    "19_lady_arrives": "A society lady with an eye-glass and her pale daughter Lise arrive at the studio, a footman at the door and Chartkov bowing",
    "20_lise_sitting": "Chartkov paints the pale Lise in the sunlit studio while her mother stands over them and objects",
    "21_psyche_studio": "Chartkov, alone with a canvas of a girl in Greek dress, paints Psyche in the evening light",
    "22_ladies_see_psyche": "The mother and daughter clasp their hands before the canvas of Psyche and Chartkov bows his head, abashed",
    "23_busy_studio": "A fashionable studio crowded with sitters: an officer, a dignitary with his book, ladies; Chartkov paints in haste",
    "24_society_dinner": "At a candle-lit dinner Chartkov, now the fashion, holds forth to admiring guests about the art of the old masters",
    "25_praise_press": "Plump and pleased, Chartkov reads the journals that praise him, a laurel wreath and a pile of newspapers on the table",
    "26_miser_chests": "In a dark room Chartkov, stooped over his lamp, counts bundles of banknotes in iron chests while a huge shadow looms behind him",
    "27_rome_hermit": "A sunlit room in Rome: Chartkov’s old comrade works alone at his easel under a print of Raphael, the dome of St Peter’s and cypresses in the window",
    "28_academy_hall": "In the hall of the Academy a silent crowd stands before a luminous picture of heavenly figures while Chartkov stands before it, struck dumb",
    "29_fallen_angel": "Chartkov, in despair, tries to paint a fallen angel and the figure comes out stiff and wrong; ruined canvases lie around him",
    "30_eyes_return": "Chartkov, consumed by envy, tears up a masterpiece while the portrait’s glowing eyes watch from the wall and a great shadow rises",
    "31_illness_portraits": "Raving with fever on his bed, Chartkov sees the walls filled with portraits whose living eyes look down on him; the doctor stands by",
    "32_auction_hall": "The auction: a long hall filled with vases, furniture and pictures, a crowd of buyers seen from behind and the auctioneer at his rostrum",
    "33_auction_portrait": "Two aristocrats raise their hands in a fierce bidding for the portrait of the old Asiatic whose golden eyes shine over the crowd",
    "34_artist_b_speaks": "The artist B., slender and black-haired, steps forward with a raised hand and asks leave to tell the crowd his story",
    "35_kolomna_street": "A grey, foggy street in old Kolomna with low houses and ashen figures walking without a word",
    "36_kolomna_rooms": "A poor room in Kolomna: a pensioned widow at her tea, her silent daughter, a nasty little dog and a ticking wall-clock",
    "37_moneylender_house": "By night the tall moneylender in his wide red-brown robe stands before his stone house with iron shutters, a carriage waiting in the dark",
    "38_empress_court": "In the palace hall Empress Catherine, in blue and crowned, speaks on the dais while the courtiers listen",
    "39_wedding_beauty": "A candle-lit ball: the young prince and the beautiful bride dance, and a vast shadow stands against the wall behind them",
    "40_pedestrian_dread": "By night in a Petersburg street the moneylender strides past and passers-by shrink back, while the painter’s father stands rooted to the spot",
    "41_father_church_painting": "The painter’s father, humble and sure, works in a sunny room on a great icon with a golden halo",
    "42_moneylender_sits": "In a dim room lit only from the top of the window the moneylender sits motionless; the father paints his portrait with trembling hand, the eyes glowing on the canvas",
    "43_rival_pupil_church": "Before the judges and a clergyman the father sees with horror that every saint in his picture has been given the moneylender’s glowing eyes",
    "44_friend_fire": "The father, furious, holds the portrait over the blazing fireplace while his cheerful friend seizes his arm",
    "45_friend_tells": "The friend, waving his arms, tells the father of his sleepless nights, while in a dark bubble the portrait seems to leap from its frame",
    "46_monk_wilderness": "At dawn the father, now a monk, stands with raised hands before the rising sun, a hut of branches and stones behind him",
    "47_son_meets_father": "The young artist B., with his Academy medal, bows before his white-bearded father in a black cassock outside the monastery",
    "48_father_confides": "In his cell, by candle and icon, the old monk tells his son of the dark portrait while a shadow passes across his face",
    "49_portrait_gone": "At the auction a pale empty rectangle on the wall where the portrait hung, a faint gleam of two eyes in the air, and the crowd staring",
}
D = [[0.5, 0.55], [0.3, 0.62], [0.72, 0.6]]
FOCUS = {n: D for n in ALT}
FOCUS.update({
    "01_picture_shop": [[0.27, 0.62], [0.5, 0.35], [0.8, 0.65]], "02_dealer_pitch": [[0.62, 0.62], [0.33, 0.45], [0.88, 0.65]], "03_portrait_found": [[0.45, 0.32], [0.27, 0.62], [0.78, 0.68]],
    "04_dusk_walk": [[0.5, 0.62], [0.72, 0.15], [0.57, 0.55]], "05_studio_nikita": [[0.3, 0.62], [0.58, 0.5], [0.75, 0.62]], "08_face_in_moonlight": [[0.44, 0.52], [0.76, 0.62], [0.44, 0.45]],
    "09_fear_corner": [[0.55, 0.3], [0.17, 0.7], [0.7, 0.2]], "10_dream_old_man": [[0.6, 0.4], [0.3, 0.8], [0.4, 0.95]], "11_dream_lips": [[0.5, 0.35], [0.22, 0.7], [0.6, 0.55]],
    "12_night_window": [[0.65, 0.3], [0.33, 0.7], [0.82, 0.55]], "15_roll_falls": [[0.56, 0.85], [0.8, 0.6], [0.5, 0.45]], "16_gold_table": [[0.44, 0.7], [0.75, 0.3], [0.17, 0.7]],
    "21_psyche_studio": [[0.33, 0.55], [0.64, 0.6], [0.4, 0.3]], "26_miser_chests": [[0.46, 0.55], [0.62, 0.87], [0.12, 0.85]], "28_academy_hall": [[0.5, 0.4], [0.5, 0.75], [0.15, 0.85]],
    "31_illness_portraits": [[0.45, 0.45], [0.2, 0.2], [0.8, 0.65]], "33_auction_portrait": [[0.5, 0.35], [0.15, 0.62], [0.88, 0.62]], "37_moneylender_house": [[0.66, 0.55], [0.15, 0.3], [0.85, 0.85]],
    "38_empress_court": [[0.5, 0.4], [0.17, 0.85], [0.85, 0.85]], "39_wedding_beauty": [[0.5, 0.6], [0.88, 0.45], [0.2, 0.75]], "40_pedestrian_dread": [[0.63, 0.5], [0.27, 0.65], [0.1, 0.8]],
    "42_moneylender_sits": [[0.62, 0.55], [0.22, 0.45], [0.5, 0.1]], "43_rival_pupil_church": [[0.5, 0.4], [0.2, 0.7], [0.85, 0.7]], "44_friend_fire": [[0.76, 0.65], [0.45, 0.55], [0.3, 0.7]],
    "46_monk_wilderness": [[0.74, 0.5], [0.27, 0.8], [0.75, 0.3]], "47_son_meets_father": [[0.55, 0.6], [0.27, 0.7], [0.82, 0.3]], "48_father_confides": [[0.84, 0.55], [0.5, 0.6], [0.68, 0.55]],
    "49_portrait_gone": [[0.5, 0.35], [0.5, 0.8], [0.15, 0.85]],
})
FX = {n: "flicker" for n in ("16_gold_table", "24_society_dinner", "26_miser_chests", "42_moneylender_sits", "44_friend_fire", "48_father_confides", "10_dream_old_man", "36_kolomna_rooms",
                             "09_fear_corner", "11_dream_lips", "08_face_in_moonlight")}

SRC_EN = ("Russian text from ru.wikisource.org, the 1842 version (the second and final edition, from the seven-volume Collected Works of Gogol, Moscow, 1967), compared word for word "
          "with ilibrary.ru; 21 plain scanning errors of the Wikisource copy were corrected and the editors’ notes were left out. This is not the 1835 text of Arabesques. "
          "In this edition the story has two parts and no numbered chapters; the part titles were made for this edition. The English translation was made for this edition, paragraph for paragraph.")
SRC_RU = ("Текст из русской Викитеки, редакция 1842 года (вторая, окончательная; по «Собранию сочинений Н. В. Гоголя в семи томах», М., 1967), сверенный слово в слово с ilibrary.ru; "
          "исправлены 21 явная описка сканирования в копии Викитеки, примечания составителей опущены. Это не текст 1835 года из «Арабесок». "
          "В этом издании повесть состоит из двух частей без нумерованных глав; названия частей сделаны для этого издания. Перевод на английский сделан для этого издания, абзац за абзацем.")

rows = json.load(open("The_Portrait_voice_script.json"))
byid = {r["id"]: r for r in rows}
scenes = json.load(open("scenes.json"))
first_para = {s["art"]: (byid[s["id"]]["part"], byid[s["id"]]["paragraph"]) for s in scenes}


def fig(art, cap, cap_ru):
    part, p = first_para[art]
    return {"part": part, "after": max(1, p - 1), "art": art, "caption": cap, "caption_ru": cap_ru}


ART = {"I": "01_picture_shop", "II": "32_auction_hall"}
FIGS = [fig("05_studio_nikita", "The studio", "Мастерская"), fig("08_face_in_moonlight", "The eyes in the moonlight", "Глаза в лунном свете"),
        fig("11_dream_lips", "“Can this too have been a dream?”", "«Неужели и это был сон?»"), fig("14_landlord_quarter", "The landlord and the quarter-officer", "Хозяин и квартальный"),
        fig("16_gold_table", "A thousand gold pieces", "Тысяча червонных"), fig("19_lady_arrives", "The lady and her daughter", "Дама с дочерью"),
        fig("21_psyche_studio", "Psyche", "Психея"), fig("24_society_dinner", "The fashion", "Мода"), fig("28_academy_hall", "The Academy", "Академия"),
        fig("30_eyes_return", "The eyes return", "Глаза вернулись"),
        fig("33_auction_portrait", "The bidding", "Торг"), fig("36_kolomna_rooms", "Kolomna", "Коломна"), fig("38_empress_court", "The Empress", "Государыня"),
        fig("42_moneylender_sits", "The sitting", "Сеанс"), fig("45_friend_tells", "The friend’s tale", "Рассказ приятеля"), fig("47_son_meets_father", "The blessing", "Благословение")]
FIGS = [f for f in FIGS if f["art"] not in ART.values()]

B = {
    "slug": "the-portrait",
    "prefix": "The_Portrait",
    "lang": "en",
    "title": "The Portrait",
    "author": "Nikolai Gogol",
    "author_ru": "Николай Гоголь",
    "year": 1842,
    "title_original": "Портрет",
    "publication_note": "the second and final version, rewritten in 1841-42 and published in 1842; the first version appeared in the collection «Арабески» (1835)",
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
    "glossary": [
        ["Shchukin Yard", "a market court in St Petersburg with many little shops, among them print-sellers and dealers in cheap pictures."],
        ["Vasilyevsky Island, Fifteenth Line", "a district of poor lodgings for students and artists; the Lines are its numbered streets."],
        ["Nevsky Prospect", "the great main street of St Petersburg, where the fashionable shops and fine apartments are."],
        ["kopeck, rouble, gold piece", "100 kopecks make a rouble; a ‘twenty-kopeck piece’ is a small silver coin. The old man’s rolls hold a thousand червонцы each, gold coins worth far more than the rouble."],
        ["quarter-officer", "the police officer of a ‘quarter’ (a district of the city), whom a landlord could call to force a tenant to pay."],
        ["Gromoboy", "‘Thunderer’, a bold hero of an old Russian popular tale, a figure from cheap prints."],
        ["Yeruslan Lazarevich, Foma and Yerema, the Gluttons and the Tipplers", "heroes and clowns of Russian folk tales, favourite subjects of the cheap woodcut prints."],
        ["Monsieur Nol", "Nol is the Russian word for ‘zero’: the lady’s favourite painter is a nobody. In the Russian his name is a joke."],
        ["Psyche", "the Greek heroine of the myth of Cupid and Psyche; painters often showed a young woman as Psyche."],
        ["Correggio, Guido, Raphael, Titian", "Italian masters of the Renaissance and the Baroque that Chartkov and his professor speak of."],
        ["Kolomna", "a quiet, poor quarter of old St Petersburg, home of retired officials, widows and small people."],
        ["the usurer, the moneylender", "a man who lends money at heavy interest; in the story the ‘Asiatic’ moneylender has a dark power over those who borrow from him."],
        ["Empress Catherine the Second", "ruled Russia from 1762 to 1796; the story of the moneylender takes place in her time."],
        ["tonsure", "the cutting of a few hairs when a man enters a monastery and becomes a monk."]],
    "thumb_art": "33_auction_portrait",
    "thumb_position": "50% 40%",
    "thumb_sub": "A STORY<br>FULL-CAST AUDIOBOOK",
    "cover_bg": ["#1a0c14", "#0a0610"],
    "summary": "A poor young painter buys an old portrait for twenty kopecks, and the eyes in it will not leave him alone. When gold falls out of the frame his talent starts to fade, and only the second part tells where the portrait came from. Gogol’s dark, thoughtful tale of art and money.",
    "site_description": "In a little picture shop on Shchukin Yard a poor young painter, Chartkov, buys an old portrait of an Asiatic whose eyes seem to be alive. At night they do not let him sleep, and the next day a roll of gold falls out of the broken frame. With the money Chartkov becomes the fashion of Petersburg, paints what the ladies want and slowly loses the gift that was in him, until one day, in front of a work of true art, he sees what he has done. The second part, told at an auction where the portrait comes up for sale again, is the story of the old moneylender, of the painter who tried to paint him, and of the monk who made a holy picture to atone for it. This is the 1842 version, the second and final edition.",
    "tags": ["Gogol", "Nikolai Gogol", "The Portrait", "audiobook", "full cast audiobook", "Russian literature", "classic literature", "Petersburg Tales", "supernatural", "public domain", "English audiobook"],
    "hashtags": "#Gogol #audiobook #classicliterature #russianliterature #gothic #publicdomain",
    "episodes": [
        {"title": "The Portrait and the Gold", "from_part": "I", "to_part": "I", "to_paragraph": 66, "thumb_art": "08_face_in_moonlight",
         "chapters": [["I", 1, "The picture shop"], ["I", 17, "The portrait comes home"], ["I", 33, "The professor’s warning"], ["I", 36, "The eyes at night"], ["I", 44, "The landlord and the quarter-officer"], ["I", 65, "The gold"]],
         "chapters_ru": [["I", 1, "Лавочка на Щукином дворе"], ["I", 17, "Портрет приходит домой"], ["I", 33, "Предостережение профессора"], ["I", 36, "Глаза ночью"], ["I", 44, "Хозяин и квартальный"], ["I", 65, "Золото"]],
         "blurb": "A poor young painter buys an old portrait for twenty kopecks. At night the eyes of the old man will not let him rest, and the next morning a roll of gold falls out of the broken frame.",
         "title_ru": "Портрет и золото",
         "blurb_ru": "Бедный молодой художник покупает старый портрет за двугривенный. Ночью глаза старика не дают ему покоя, а наутро из сломанной рамы выпадает сверток с золотом."},
        {"title": "The Fashionable Painter", "from_part": "I", "from_paragraph": 67, "to_part": "I", "thumb_art": "21_psyche_studio",
         "chapters": [["I", 67, "The spree"], ["I", 70, "The lady and Psyche"], ["I", 103, "The fashionable painter"], ["I", 108, "The miser"], ["I", 109, "The picture from Rome"], ["I", 113, "The eyes return"]],
         "chapters_ru": [["I", 67, "Кутёж"], ["I", 70, "Дама и Психея"], ["I", 103, "Модный живописец"], ["I", 108, "Скряга"], ["I", 109, "Картина из Рима"], ["I", 113, "Глаза возвращаются"]],
         "blurb": "With the gold Chartkov becomes the fashion of Petersburg, paints what the ladies want and loses the gift that was in him, until one day in the Academy he stands before a true work of art.",
         "title_ru": "Модный живописец",
         "blurb_ru": "На золото Чартков становится модным живописцем, пишет то, что хотят дамы, и теряет свой дар, пока однажды в Академии не останавливается перед настоящей картиной."},
        {"title": "The Moneylender’s Tale", "from_part": "II", "to_part": "II", "thumb_art": "33_auction_portrait",
         "chapters": [["II", 1, "The auction"], ["II", 7, "Kolomna"], ["II", 10, "The moneylender’s victims"], ["II", 13, "The painter’s father"], ["II", 26, "The friend’s story"], ["II", 32, "The monk"], ["II", 40, "The portrait is gone"]],
         "chapters_ru": [["II", 1, "Аукцион"], ["II", 7, "Коломна"], ["II", 10, "Жертвы ростовщика"], ["II", 13, "Отец художника"], ["II", 26, "Рассказ приятеля"], ["II", 32, "Монах"], ["II", 40, "Портрет исчез"]],
         "blurb": "At an auction the old portrait comes up again, and the painter B. steps forward to tell where it came from: the moneylender of Kolomna, the father who tried to paint him, and the picture that was painted to atone.",
         "title_ru": "Рассказ о ростовщике",
         "blurb_ru": "На аукционе снова выставлен старый портрет, и художник Б. рассказывает, откуда он взялся: ростовщик из Коломны, отец, пытавшийся его написать, и картина, написанная во искупление."}],
    "ru": {
        "title": "Портрет",
        "author": "Николай Гоголь",
        "names": dict(zip(K, RU)),
        "note": "Повесть, редакция 1842 года (вторая, окончательная). Издание для чтения с оригинальными иллюстрациями.",
        "source_note": SRC_RU,
        "contents": "Содержание",
        "back": "О тексте",
        "small": "Текст находится в общественном достоянии. Названия частей и иллюстрации сделаны для этого издания. Набрано шрифтом Lora (SIL Open Font License).",
        "description": "В лавочке на Щукином дворе бедный молодой художник Чартков покупает старый портрет азиата с живыми глазами. Ночью они не дают ему уснуть, а на другой день из сломанной рамы выпадает сверток с золотом. На эти деньги Чартков становится модным живописцем Петербурга, пишет то, что хотят дамы, и понемногу теряет дар, пока однажды перед настоящим произведением искусства не видит, что с ним сделалось. Вторая часть, рассказанная на аукционе, где портрет снова выставлен на продажу, — история старого ростовщика, художника, пытавшегося его написать, и монаха, создавшего святую картину во искупление. Это редакция 1842 года, вторая и окончательная.",
        "thumb_sub": "ПОВЕСТЬ<br>АУДИОКНИГА ПО РОЛЯМ",
        "hashtags": "#Гоголь #аудиокнига #русскаяклассика #мистика #общественноедостояние",
        "tags": ["Гоголь", "Николай Гоголь", "Портрет", "аудиокнига", "аудиокнига на русском", "аудиокнига по ролям", "русская классика", "петербургские повести", "слушать книгу"],
    },
}
used = {s["art"] for s in scenes}
assert used == set(NAMES) == set(ALT) == set(FOCUS), (used ^ set(NAMES), set(ALT) ^ used)
assert set(B["art"].values()) <= used and set(FX) <= used and {f["art"] for f in B["figures"]} <= used
json.dump(B, open("book.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("book.json:", len(scenes), "scenes,", len(used), "pictures,", len(FIGS), "figures")
