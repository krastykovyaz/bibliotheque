#!/usr/bin/env python3
"""Writes book.json. Scenes come from scenes.json (build_inputs.py); picture names from make_art.py."""
import json
from make_art import NAMES

K = ["I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X", "XI", "XII", "XIII", "XIV"]
G = json.load(open("groups.json"))
EN = [g["en"] for g in G]
RU = [g["ru"] for g in G]

ALT = {
 "01_village_noon": "A Russian village at noon: log cottages, haystacks, an old woman in a red dress, two peasants and a child under a bright sky",
 "02_old_woman_milk": "A tall old woman with grey hair offers the narrator a jug of milk in front of a cottage and a haystack",
 "03_alpine_peaks": "Snow peaks of the Alps above a sea of cloud, the Jungfrau and the Finsteraarhorn side by side",
 "04_blind_old_woman": "A wide plain at dusk with a black hole in the ground and a blind old woman in grey beside a man who watches her",
 "05_dog_in_storm": "A room in a thunderstorm: a man at a lamp-lit table and a big dog sitting at his feet, lightning in the window",
 "06_ghost_between_windows": "A dark room with two tall windows, a pale veiled ghost standing between them and a man in white seated on a bed",
 "07_beggar_handclasp": "On a city street a young man in a blue coat clasps the hand of an old beggar with a white beard",
 "08_potato_traveller": "A ploughed field at dusk: a traveller scatters coins from a basket for two bearded peasants",
 "09_end_of_world_room": "An evening room with three dark windows full of black shapes, tired people standing and a child in red",
 "10_night_cabman": "A snowy night with street lamps, a cab and horse, and two men seated close together on the driver’s seat",
 "11_fool_critic": "A study with bookshelves: a critic in purple stands on a table lecturing, listeners around him and a lamp glowing",
 "12_blue_tree_garden": "A walled garden with a blue tree bearing a red and a white apple, an old bearded man and a young man in blue",
 "13_poet_on_pulpit": "A white-robed poet on a pulpit before a column hall, a crowd of citizens raising their hands",
 "14_julius_triumph": "A poet crowned with laurel in a crimson robe raised on a platform among rejoicing citizens",
 "15_sparrow_and_dog": "A rainy meadow: a small sparrow hopping in front of a big dark dog, a nest on a post behind",
 "16_skull_ball": "A ball at night: skulls on bright dresses standing in a row under hanging lamps",
 "17_two_hands": "Two hands, a pale one and a dark one, clasped in the glow of a lamp",
 "18_rose_garden_dusk": "A garden of roses at sunset: a woman in white and a man in dark clothes speak among the bushes, the moon rising",
 "19_two_deaths": "Two scenes: a sick man in white sitting on a bed, and a woman at a bright open door",
 "20_threshold_door": "A woman in a dark dress standing before a tall door opening on dazzling white light",
 "21_winged_visitor": "A man on a bed in a night room and a white winged figure standing at the window",
 "22_bas_relief": "Four pale robed figures in a stone bas-relief on a wall",
 "23_roadside_old_man": "A bare-headed old man with a white beard on a country road beside an old woman in red",
 "24_insect_and_soup": "Two scenes: a huge green insect on a sunny meadow, and a steaming bowl of soup on a white table",
 "25_azure_boat": "A white sail boat on a deep blue sea, a couple in it, gulls and a bright sun",
 "26_small_tales": "Three scenes: a man standing at a field edge, a man reading by a lamp at night, a woman in a long dress at dusk",
 "27_two_angels": "Two white winged angels facing each other under a starry violet sky, a small golden cross between them",
 "28_egoist_and_feast": "Two scenes: an old man alone in a bare room, and a long feast table with candles and guests",
 "29_sphinx_desert": "A stone sphinx in the desert under a red sky, the sun going down behind it",
 "30_nymphs_and_cross": "Two scenes: dancing nymphs among birches, and a man and a woman in black beside a wooden cross",
 "31_plank_over_river": "A man balancing on a plank over a river, another man in green reaching out from the bank",
 "32_christ_in_church": "A dark church: a radiant figure in white with a halo among the worshippers",
 "33_sea_stone": "A great grey stone in a calm blue sea under a pale sky, one gull above",
 "34_doves_storm": "A storm: dark clouds, rain and lightning, white doves on the grass beside a small hut",
 "35_tomorrow_and_nature": "Two scenes: a man at sunrise on a hill, and a giant stone woman among dark fir trees",
 "36_moravian_street": "A street in a Moravian town: coloured houses, a lantern, a woman, a man and a small girl",
 "37_deathbed_and_roses": "Two scenes: a dying woman sitting up in a bed by a lamp, and a garden full of red roses",
 "38_sea_monkey": "A brown monkey sitting on a sandy bank in a blue sea, a small boat far away",
 "39_woman_in_light": "A woman in white standing in a blaze of light between a man and a woman in dark coats",
 "40_monk_and_sparrows": "Two scenes: a monk with a grey beard among sparrows on a green field, and a mouse by a candle and an open book",
 "41_prayer_and_language": "Two scenes: a man praying at night by a cross, and an old man in a study with books",
 "42_white_woman_steppe": "A tall woman in white in a snowy steppe, a man looking at her, snow falling",
 "43_pity_curse_twins": "Three scenes: a woman and an old man on bleak ground, an old man cursing in a dark room, two women in a meadow",
 "44_blackbird_dawn": "A blackbird singing on an old tree at sunrise over dark fields",
 "45_war_and_nestless": "Two scenes: soldiers by a burning fire at night, and a bird before a bare tree and a ruined nest",
 "46_cup_fault_reptile": "Four small scenes: a cup on a table, a man bowed with a shadow behind him, a green reptile on the sand, two men facing each other",
 "47_writer_and_critic": "A study: a writer and an old bearded critic with a chain facing each other across a desk with a lamp",
 "48_argue_and_youth": "Two scenes: two men quarrelling in a room, and a young man and a girl in a green meadow",
 "49_swallow_and_mountains": "Two scenes: a swallow flying in a blue sky, and snow mountains seen from a plain",
 "50_when_i_am_gone": "A man at a wooden cross on a hill at dusk, a pink sky behind",
 "51_hourglass_and_window": "Two scenes: a great hourglass in a dark room, and a man at a tall window at sunset",
 "52_the_double": "A man in a dark room facing his own pale reflection in a mirror",
 "53_four_aphorisms": "Four small scenes: a man on a hill, a cup and a candle, a woman under stars, an open book and a lamp",
 "54_truth_and_partridges": "Two scenes: a woman in white radiating light between two men, and a flock of partridges in a field",
 "55_medicine_and_brook": "Two scenes: a doctor among bottles in a surgery, and a brook with a tree in summer",
 "56_alpine_climb": "Two climbers on a snow slope toward high Alpine peaks",
 "57_hut_with_baby": "A dark hut: a fire burning, a woman, a man and a baby asleep on a bed",
 "58_old_oak": "A huge old oak in a meadow, an old man with a stick standing before it",
}
FOCUS = {n: [[0.5, 0.58], [0.3, 0.62], [0.72, 0.6]] for n in ALT}
FOCUS.update({n: [[0.25, 0.55], [0.75, 0.55], [0.5, 0.5]] for n in ALT if n[:2] in ("19", "24", "28", "30", "35", "37", "40", "41", "45", "48", "49", "51", "54", "55")})
FOCUS.update({n: [[0.17, 0.5], [0.5, 0.5], [0.83, 0.5]] for n in ("26_small_tales", "43_pity_curse_twins")})
FOCUS.update({n: [[0.25, 0.25], [0.75, 0.25], [0.25, 0.75], [0.75, 0.75]][:3] for n in ("46_cup_fault_reptile", "53_four_aphorisms")})
FX = {"05_dog_in_storm": "rain", "15_sparrow_and_dog": "rain", "34_doves_storm": "rain", "10_night_cabman": "snow", "42_white_woman_steppe": "snow",
      "06_ghost_between_windows": "flicker", "37_deathbed_and_roses": "flicker", "57_hut_with_baby": "flicker", "21_winged_visitor": "flicker", "40_monk_and_sparrows": "flicker"}

PART_ART = {"I": "01_village_noon", "II": "09_end_of_world_room", "III": "12_blue_tree_garden", "IV": "13_poet_on_pulpit", "V": "18_rose_garden_dusk", "VI": "25_azure_boat",
            "VII": "29_sphinx_desert", "VIII": "34_doves_storm", "IX": "37_deathbed_and_roses", "X": "38_sea_monkey", "XI": "44_blackbird_dawn", "XII": "47_writer_and_critic",
            "XIII": "52_the_double", "XIV": "58_old_oak"}

GLOSSARY = [
 ["Senilia", "Turgenev’s own title for the cycle: Latin for “things of old age”. Publishers later called them Poems in Prose; the author wrote that he did not give them out as finished works."],
 ["verst", "an old Russian measure of distance, a little more than a kilometre (about two thirds of a mile)."],
 ["Jungfrau, Finsteraarhorn", "two great peaks of the Bernese Alps in Switzerland; the Jungfrau is “the Maiden”, the Finsteraarhorn the highest of the range."],
 ["Rothschild", "the famous banking family of Europe, a name for the very rich."],
 ["Manfred", "the hero of Byron’s dramatic poem (1817), a proud and lonely man of the Alps who defies spirits and fate."],
 ["Necessitas, Vis, Libertas", "Latin: Necessity, Force, Freedom; the title of the bas-relief piece, where the three words are cut under four figures."],
 ["Nessun maggior dolore", "the opening of a line from Dante’s Inferno: “there is no greater sorrow than to recall a happy time in misery”."],
 ["Thersites", "the ugly, abusive man of Homer’s Iliad, who mocks the Greek leaders."],
 ["Oedipus", "the king of Greek tragedy who solved the Sphinx’s riddle, the answer to which was “man”."],
 ["panyova", "a Russian peasant woman’s checked skirt of homespun wool."],
 ["Pan", "the Greek god of shepherds and wild places; an old tale said that “great Pan is dead”, which Turgenev answers with “Pan is risen”."],
]

EP = [
 {"title": "Village, Mountains and a Rose", "from_part": "I", "to_part": "V", "thumb_art": "12_blue_tree_garden",
  "blurb": "The cycle opens in a Russian village at noon, climbs to the Alpine peaks, meets a blind old woman, a beggar and the end of the world, and ends at the threshold of a rose-garden dusk.",
  "title_ru": "Деревня, горы и роза",
  "blurb_ru": "Цикл начинается в русской деревне в полдень, поднимается к вершинам Альп, встречает слепую старуху, нищего и конец света и заканчивается розами на закате и порогом."},
 {"title": "Alms, the Sphinx and the Doves", "from_part": "VI", "to_part": "IX", "thumb_art": "25_azure_boat",
  "blurb": "From the azure kingdom to the Sphinx, nymphs and a friend with a plank, doves in a storm, and Nature herself: a middle book of mercy and its limits.",
  "title_ru": "Милостыня, Сфинкс и голуби",
  "blurb_ru": "От лазурного царства к Сфинксу, нимфам и другу с доской, к голубям в грозу и к самой Природе: середина книги о милосердии и его пределах."},
 {"title": "The Monkey, the Blackbird and the Old Oak", "from_part": "X", "to_part": "XIV", "thumb_art": "58_old_oak",
  "blurb": "A monkey, a monk and the Russian language; a dream, a curse and a blackbird; a quarrel with a critic; the hourglass; and at last a cry of a child and the oak.",
  "title_ru": "Обезьяна, дрозд и старый дуб",
  "blurb_ru": "Обезьяна, монах и русский язык; сон, проклятие и дрозд; спор с критиком; песочные часы; и наконец крик младенца и дуб."},
]

SRC_EN = ("Russian text from ru.wikisource.org (the order of Turgenev’s Complete Works and Letters, vol. 13, as printed there), compared word for word with az.lib.ru (the “Nauka” edition, Moscow, 1982). "
          "Only obvious faults were mended, each restoring a word and never taking one away: «таких же, как я» (a stray tag), «зажил и» (an editors’ query mark), «протяжным стоном» (a scan error «станом») and one line break inside a sentence (piece 35). "
          "Stress marks and editors’ notes were left out. Verse pieces are set one stanza to a paragraph. The 84 pieces are grouped into 14 parts for this edition (Turgenev gave only two groups, 1878–1882 and 1882); the titles of the parts were made for this edition. "
          "The English translation was made for this edition, paragraph for paragraph.")
SRC_RU = ("Текст из русской Викитеки (по порядку Полного собрания сочинений и писем, т. 13), сверенный слово в слово с az.lib.ru (изд. «Наука», М., 1982). "
          "Исправлены только явные ошибки, каждая возвращает слово и ничего не убирает: «таких же, как я», «зажил и», «протяжным стоном» (в скане «станом») и разрыв строки внутри предложения. "
          "Знаки ударения и примечания опущены. Стихотворные вставки набраны по строфе в абзаце. 84 стихотворения сгруппированы здесь в 14 частей (у Тургенева две группы: 1878–1882 и 1882 года); названия частей сделаны для этого издания. "
          "Английский перевод сделан для этого издания, абзац в абзац.")

scenes = json.load(open("scenes.json"))
for s in scenes:
    assert s["art"] in NAMES, s
book = {
 "slug": "poems-in-prose", "prefix": "Poems_in_Prose", "lang": "en", "title": "Poems in Prose", "author": "Ivan Turgenev", "author_ru": "Иван Тургенев", "year": 1882,
 "title_original": "Стихотворения в прозе (Senilia)",
 "publication_note": "written between 1877 and 1882; the first fifty were printed in the “Vestnik Evropy” of December 1882, the whole cycle of 83 prose poems was prepared for print by the author and appeared after his death in 1883",
 "source_note": SRC_EN, "translated_from": "the Russian original",
 "parts": K, "names": dict(zip(K, EN)), "art": PART_ART, "figures": [], "scenes": scenes,
 "art_alt": ALT, "focus": FOCUS, "fx": FX, "glossary": GLOSSARY,
 "thumb_art": "12_blue_tree_garden", "thumb_position": "50% 60%", "thumb_sub": "PROSE POEMS<br>FULL-CAST AUDIOBOOK", "cover_bg": ["#2a1c3a", "#15101c"],
 "summary": "Eighty-four short pieces by a dying master: a village at noon, two Alpine peaks arguing about men, a beggar’s handclasp, a rose in a fire, a sparrow before a dog, a monkey, a critic and a child’s cry. Turgenev’s last book, written in prose that is nearly verse.",
 "site_description": "Turgenev’s last work, set down between 1877 and 1882 and called by him “Senilia”, the things of old age: eighty-four prose poems, some a paragraph long and some a page or two, sketches, dreams, fables and prayers. Peasants, poets, mountains and the Sphinx, love, death and the Russian language. Heard here in a new English translation with its speakers voiced in turn.",
 "tags": ["Turgenev", "Ivan Turgenev", "Poems in Prose", "Senilia", "prose poems", "audiobook", "Russian literature", "classic literature", "short pieces", "public domain", "English audiobook"],
 "hashtags": "#Turgenev #audiobook #classicliterature #russianliterature #poetry #publicdomain",
 "episodes": EP,
 "ru": {"title": "Стихотворения в прозе", "author": "Иван Тургенев", "names": dict(zip(K, RU)), "note": "Сборник 1878–1882 годов («Senilia»). Издание для чтения с оригинальными иллюстрациями.",
        "source_note": SRC_RU, "contents": "Содержание", "back": "О тексте",
        "small": "Текст находится в общественном достоянии. Названия частей и иллюстрации сделаны для этого издания. Набрано шрифтом Lora (SIL Open Font License).",
        "description": "Последняя книга Тургенева: восемьдесят четыре стихотворения в прозе, написанные в 1877–1882 годах и названные автором «Senilia», то есть «старческое». Деревня в полдень, два горных пика, рукопожатие нищего, воробей перед собакой, монах, критик, песочные часы и русский язык.",
        "thumb_sub": "СТИХОТВОРЕНИЯ В ПРОЗЕ<br>АУДИОКНИГА", "hashtags": "#Тургенев #аудиокнига #русскаяклассика #стихотворенияпрозе #общественноедостояние",
        "tags": ["Тургенев", "Иван Тургенев", "Стихотворения в прозе", "Senilia", "аудиокнига", "аудиокнига на русском", "русская классика", "слушать книгу"]},
}
json.dump(book, open("book.json", "w"), ensure_ascii=False, indent=1)
print("book.json written:", len(scenes), "scenes,", len(NAMES), "pictures")
