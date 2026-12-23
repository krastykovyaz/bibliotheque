#!/usr/bin/env python3
"""Writes book.json. Scene starts come from scenes.json (build_inputs.py); picture names from make_art.py."""
import json
from make_art import PICTURES

P = "Viy"
K = ["I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X"]
EN = ["The Seminary", "A Night on the Steppe", "The Ride", "The Summons", "The Centurion’s Farmstead", "Supper in the Kitchen", "The First Night",
      "The Second Night", "The Third Night", "In Kyiv Again"]
RU = ["Бурса", "Ночь в степи", "Верхом", "Вызов", "Хутор сотника", "Ужин на кухне", "Первая ночь", "Вторая ночь", "Третья ночь", "Снова в Киеве"]

ALT = {
    "01_seminary_gate": "A bright Kyiv morning at the monastery gate with its bell: schoolboys and bursaks hurrying in, and market women holding out trays of bubliks",
    "02_classroom_brawl": "A low classroom with small windows: bursaks with raised fists in the middle of a great battle of the classes, a tall theologian on the right",
    "03_garden_raid": "A moonlit kitchen garden among pumpkins and melons: a tall theologian with a sack, a small rhetorician and a philosopher creeping toward the fence",
    "04_road_home": "A summer road across green hills: three seminarians walking home with their boots hung on sticks over their shoulders, a farmstead ahead",
    "05_steppe_dusk": "A darkening steppe under a scarlet western glow: three small travellers standing lost, a distant wolf-like shape on a hill",
    "06_farm_gate": "A night farmstead with two lit cottages and wagons in the yard; an old woman with a lantern at the gate, three students waiting outside",
    "08_sheep_pen": "A dark wattle sheep-pen: the philosopher backing away, the old woman in the low doorway with arms outstretched and glittering eyes, a pig peering in",
    "09_witch_ride": "A moonlit plain and a black forest: the philosopher running bent double with the old woman riding on his back and a broom in her hand",
    "10_moon_ride": "A strange glowing meadow like a shining sea: the philosopher galloping with the witch on his back while a pale mermaid rises in the water below",
    "11_witch_beaten": "Dawn over the golden domes of Kyiv: a beautiful girl lying senseless on the grass and the philosopher standing over her with a log",
    "12_empty_bursa": "The great empty dormitory of the bursa: the philosopher alone among bare benches with an empty sack, light falling through a hole in the roof",
    "14_rector_study": "The rector's study by candlelight: the stern rector with a bundle of birch rods behind the table, the philosopher at the door scratching behind his ear",
    "15_wagon_departure": "A huge covered wagon with two horses at the gates of Kyiv, six grey-moustached Cossacks and the philosopher sitting up in it",
    "16_dorosh_asks": "A low tavern with barrels, mugs and sausages on a table: a row of Cossacks in coloured coats, one of them leaning toward the philosopher with questions",
    "17_night_arrival": "A night yard of the centurion's village: a wagon, a dog barking and a dark house that looks like a bear; the philosopher peering at it",
    "18_manor_yard": "The centurion's yard by day: a low thatched manor with a painted gable, two painted cellars, cannon, a pear tree and a steep clay hill behind",
    "18b_hill_view": "A wide view over green meadows to the Dnieper from the top of the yard: the philosopher musing and a Cossack with a hand on his shoulder",
    "19_centurion_hall": "The centurion in his front room, grey-moustached and gloomy at a table with his head in his hand; the philosopher and an old Cossack bowing at the door",
    "20_dead_girl_room": "The dead girl on a blue velvet bier in a room with a red floor, candles twined with guelder-rose, the grieving centurion and the philosopher at a lectern",
    "21_procession": "A sunset procession: Cossacks carrying a black coffin on their shoulders toward a dark wooden church, the philosopher and the centurion among them",
    "22_kitchen_supper": "Evening outside the kitchen: the household sitting in a ring on the ground around a pot of dumplings while a woman in a red cap serves",
    "22b_the_circle": "Faces around a pot of dumplings in firelight: Cossacks and a young shepherd in a ring, the philosopher in the middle listening",
    "23_spirid_mikita": "A moonlit field: a girl in white riding on the back of a man crawling on all fours, dogs running behind them",
    "24_sheptunikha": "A cottage at night: a great shadow bends over a hanging cradle, a woman with a poker at the door",
    "25_church_door": "A wooden church with three cones and glowing windows at night; Cossacks going away with lanterns, the philosopher on the steps",
    "26_church_interior": "Inside the church: a gilded iconostasis, the black coffin in the middle and rows of candles lit by the philosopher",
    "27_corpse_walks": "The philosopher inside a chalk circle by his lectern while the pale dead girl, arms stretched out and eyes closed, searches for him across the church",
    "28_coffin_flies": "The coffin flying through the candlelit church, tilted in the air, while the philosopher reads inside his chalk circle",
    "29_game_yard": "A sunny yard where the household plays at piggyback: men riding on men, laughter, the philosopher watching glumly",
    "30_second_night": "The church at night: dark shapes of wings and claws pressing on the windows, the dead girl standing at the line of the circle",
    "31_grey_hair": "In the kitchen the philosopher stares at his reflection in a scrap of mirror hung with flowers: half his hair has turned white",
    "32_centurion_threat": "The centurion on his feet with a stern raised hand, the philosopher with his cap in his hands and shadowy Cossacks with whips in the doorway",
    "34_garden_escape": "A neglected sunny orchard of cherry trees and burdock: the philosopher climbing over the fence into the weeds",
    "35_spring_yavtukh": "A little spring under a willow: the philosopher kneeling to drink and the old Cossack Yavtukh looming behind him",
    "36_tropak": "An evening yard: the philosopher dancing the tropak with arms spread while the household watches in a ring",
    "37_third_night": "The coffin lid burst open and the dead girl rising, icons falling, dark winged shapes streaming in through the doors; the philosopher in his circle",
    "38_swarm": "A swarm of monsters in the church seen only as black shapes: a huge hairy figure along the wall, a bladder with pincers, winged silhouettes, a small man in a circle",
    "39_viy_led_in": "A squat figure of black earth led into the candlelit church, its eyelids hanging to the ground, shadows leading it by the arms",
    "40_viy_eyelids": "The earthen figure, its face of iron, its eyelids raised by dark clawed hands; the philosopher far off in his circle",
    "41_viy_finger": "The great earthen figure pointing an iron finger at the philosopher, who falls back; shadows crowd the dark",
    "42_church_ruin": "Dawn mist over the abandoned church, overgrown with forest and thorns, monster shapes stuck in its doors and windows, a priest standing back",
    "43_tavern_epilogue": "A tavern in Kyiv: the bell-ringer Khalyava with a mug, the young philosopher Tiberius opposite him, the bell tower in the window",
}
FOCUS = {"01_seminary_gate": [[0.2, 0.35], [0.5, 0.62], [0.88, 0.78]], "02_classroom_brawl": [[0.5, 0.55], [0.82, 0.6], [0.2, 0.5]],
         "03_garden_raid": [[0.38, 0.65], [0.74, 0.75], [0.85, 0.2]], "04_road_home": [[0.27, 0.62], [0.5, 0.55], [0.83, 0.45]],
         "05_steppe_dusk": [[0.42, 0.72], [0.22, 0.4], [0.84, 0.66]], "06_farm_gate": [[0.56, 0.8], [0.78, 0.8], [0.28, 0.55]],
         "08_sheep_pen": [[0.33, 0.68], [0.62, 0.68], [0.18, 0.8]], "09_witch_ride": [[0.5, 0.7], [0.58, 0.5], [0.8, 0.2]],
         "10_moon_ride": [[0.28, 0.7], [0.68, 0.7], [0.56, 0.3]], "11_witch_beaten": [[0.44, 0.88], [0.74, 0.8], [0.82, 0.5]],
         "12_empty_bursa": [[0.5, 0.85], [0.5, 0.2], [0.8, 0.6]], "14_rector_study": [[0.55, 0.55], [0.19, 0.7], [0.65, 0.7]],
         "15_wagon_departure": [[0.5, 0.7], [0.83, 0.8], [0.3, 0.5]], "16_dorosh_asks": [[0.5, 0.68], [0.3, 0.68], [0.75, 0.68]],
         "17_night_arrival": [[0.66, 0.88], [0.6, 0.5], [0.33, 0.8]], "18_manor_yard": [[0.5, 0.45], [0.8, 0.9], [0.82, 0.3]],
         "18b_hill_view": [[0.3, 0.85], [0.72, 0.85], [0.5, 0.45]], "19_centurion_hall": [[0.55, 0.55], [0.22, 0.75], [0.18, 0.4]],
         "20_dead_girl_room": [[0.47, 0.7], [0.84, 0.7], [0.3, 0.7]], "21_procession": [[0.45, 0.7], [0.2, 0.75], [0.82, 0.55]],
         "22_kitchen_supper": [[0.3, 0.7], [0.76, 0.78], [0.8, 0.5]], "22b_the_circle": [[0.5, 0.85], [0.15, 0.75], [0.85, 0.75]],
         "23_spirid_mikita": [[0.44, 0.7], [0.78, 0.82], [0.15, 0.6]], "24_sheptunikha": [[0.35, 0.6], [0.55, 0.5], [0.86, 0.85]],
         "25_church_door": [[0.5, 0.55], [0.2, 0.85], [0.85, 0.85]], "26_church_interior": [[0.5, 0.5], [0.2, 0.88], [0.5, 0.2]],
         "27_corpse_walks": [[0.25, 0.82], [0.52, 0.7], [0.75, 0.88]], "28_coffin_flies": [[0.5, 0.88], [0.65, 0.45], [0.25, 0.58]],
         "29_game_yard": [[0.5, 0.78], [0.55, 0.55], [0.25, 0.85]], "30_second_night": [[0.24, 0.85], [0.58, 0.85], [0.1, 0.4]],
         "31_grey_hair": [[0.7, 0.65], [0.7, 0.35], [0.3, 0.85]], "32_centurion_threat": [[0.62, 0.55], [0.2, 0.75], [0.85, 0.7]],
         "34_garden_escape": [[0.66, 0.8], [0.3, 0.6], [0.5, 0.3]], "35_spring_yavtukh": [[0.35, 0.78], [0.66, 0.7], [0.48, 0.9]],
         "36_tropak": [[0.49, 0.7], [0.2, 0.8], [0.8, 0.78]], "37_third_night": [[0.2, 0.82], [0.65, 0.75], [0.9, 0.4]],
         "38_swarm": [[0.46, 0.9], [0.68, 0.45], [0.3, 0.4]], "39_viy_led_in": [[0.5, 0.5], [0.13, 0.88], [0.78, 0.7]],
         "40_viy_eyelids": [[0.5, 0.4], [0.12, 0.88], [0.88, 0.75]], "41_viy_finger": [[0.7, 0.65], [0.22, 0.82], [0.4, 0.7]],
         "42_church_ruin": [[0.5, 0.7], [0.5, 0.45], [0.87, 0.9]], "43_tavern_epilogue": [[0.37, 0.78], [0.68, 0.78], [0.88, 0.65]]}
FX = {k: "flicker" for k in ("08_sheep_pen", "14_rector_study", "16_dorosh_asks", "19_centurion_hall", "20_dead_girl_room", "22b_the_circle", "24_sheptunikha", "26_church_interior",
                             "27_corpse_walks", "28_coffin_flies", "30_second_night", "31_grey_hair", "37_third_night", "38_swarm", "39_viy_led_in", "40_viy_eyelids",
                             "41_viy_finger", "43_tavern_epilogue")}

SRC_EN = ("Russian text from ilibrary.ru, compared with ru.wikisource.org (Academy Complete Works, vol. 2); a few scanning errors were corrected. "
          "Gogol's note on the name Viy opens part I. The ten parts and their titles were made for this edition, and so was the English translation.")
SRC_RU = ("Текст с сайта ilibrary.ru (Гоголь, «Миргород», «Вий»), сверен слово в слово с русской Викитекой (текст Академического собрания сочинений, т. 2); исправлено около "
          "десятка явных ошибок распознавания в копии ilibrary и восстановлено одно пропущенное предложение по Викитеке. Примечание Гоголя к слову «Вий» помещено в начале, "
          "первым абзацем первой части. У автора повесть не делится на главы: десять частей и их названия сделаны для этого издания. Английский перевод сделан для этого издания.")

scenes = json.load(open("scenes.json"))
B = {
    "slug": "viy",
    "prefix": P,
    "lang": "en",
    "title": "Viy",
    "author": "Nikolai Gogol",
    "author_ru": "Николай Гоголь",
    "year": 1835,
    "title_original": "Вий",
    "publication_note": "first published in the collection «Mirgorod», 1835; the text is that of Gogol's last edition (1842) as in the Academy Complete Works",
    "source_note": SRC_EN,
    "translated_from": "the Russian original",
    "parts": K,
    "names": dict(zip(K, EN)),
    "art": {"I": "01_seminary_gate", "II": "05_steppe_dusk", "III": "10_moon_ride", "IV": "14_rector_study", "V": "18_manor_yard", "VI": "22_kitchen_supper",
            "VII": "25_church_door", "VIII": "29_game_yard", "IX": "34_garden_escape", "X": "43_tavern_epilogue"},
    "figures": [
        {"part": "I", "after": 9, "art": "02_classroom_brawl", "caption": "The great battle of the classes", "caption_ru": "Великий бой между классами"},
        {"part": "II", "after": 26, "art": "06_farm_gate", "caption": "“Let us in to spend the night, granny”", "caption_ru": "«Пусти, бабуся, переночевать»"},
        {"part": "IV", "after": 14, "art": "15_wagon_departure", "caption": "The wagon sent for the philosopher", "caption_ru": "Брика, присланная за философом"},
        {"part": "V", "after": 30, "art": "20_dead_girl_room", "caption": "The dead girl", "caption_ru": "Усопшая панночка"},
        {"part": "VI", "after": 24, "art": "23_spirid_mikita", "caption": "Spirid's tale of the dog-keeper Mikita", "caption_ru": "Рассказ Спирида про псаря Микиту"},
        {"part": "VII", "after": 17, "art": "27_corpse_walks", "caption": "The first night", "caption_ru": "Первая ночь"},
        {"part": "VIII", "after": 11, "art": "31_grey_hair", "caption": "Half his hair had turned white", "caption_ru": "Половина волос побелела"},
        {"part": "IX", "after": 16, "art": "38_swarm", "caption": "The unclean power", "caption_ru": "Нечистая сила"},
        {"part": "IX", "after": 22, "art": "41_viy_finger", "caption": "“There he is!”", "caption_ru": "«Вот он!»"},
    ],
    "scenes": scenes,
    "art_alt": ALT,
    "focus": FOCUS,
    "fx": FX,
    "glossary": [
        ["Viy", "in Gogol's note, a colossal creation of folk imagination: the chief of the gnomes, whose eyelids reach the earth."],
        ["Little Russia", "the Russian name then used for Ukraine; “Little Russians” are Ukrainians."],
        ["bursa, bursak", "the bursa was the students' hostel of a church school (here the Kyiv seminary); a bursak was a poor student living in it. Pupils were grouped as grammarians, rhetoricians, philosophers and theologians, from the youngest to the oldest."],
        ["nativity box (vertep)", "a portable puppet theatre of the Nativity that students carried from house to house at Christmas."],
        ["khutor", "a Ukrainian farmstead standing apart from the village."],
        ["chumak", "an ox-wagon trader who carried salt and fish across Ukraine; the yard of the old woman is full of their wagons."],
        ["pan", "“master, gentleman”; the Polish and Ukrainian form of address to a landowner. “Pan philosopher” is a half-teasing title."],
        ["centurion (sotnik)", "a Cossack officer who led a hundred men; here the rich landowner whose daughter has died."],
        ["Maundy Thursday", "the Thursday before Easter; to have sinned just before it is to have sinned at the holiest time. Khoma's confession is a joke against himself."],
        ["sexton (d’yak)", "a church servant who reads the psalms and responses; the usual reader of prayers over the dead."],
        ["iconostasis, choir", "the screen of icons before the altar; the choir (kryłos) is the singers' place at its side, where Khoma stands to read."],
        ["versta, pood, arshin", "old Russian measures: a versta is about 1.07 km, a pood about 16 kg, an arshin about 71 cm."]],
    "thumb_art": "40_viy_eyelids",
    "thumb_position": "50% 50%",
    "thumb_sub": "A TALE<br>FULL-CAST AUDIOBOOK",
    "cover_bg": ["#0b1030", "#2a1a14"],
    "summary": "Three seminarians lose their way on the steppe; a witch rides the philosopher Khoma through the night, and when he beats her she is a beautiful girl. Days later he is summoned to read prayers over the dead daughter of a Cossack centurion, three nights alone in a dark church.",
    "site_description": "Three Kyiv seminarians, the theologian Khalyava, the philosopher Khoma Brut and the rhetorician Tiberius Gorobets, walk home for the holidays and lose their way on the steppe. A strange old woman takes them in for the night, and in the dark she rides Khoma through the air. He breaks free, beats her with a log and sees a beautiful girl lying where the old woman fell. Back in Kyiv he is ordered to a centurion's farmstead to read prayers over the dead daughter for three nights, alone in a wooden church. First published in 1835 in Gogol's Mirgorod, Viy is the most famous Russian horror tale: a folk legend told with comic humour and a chilling last night. Gogol's own note on the name Viy opens the reading.",
    "tags": ["Gogol", "Nikolai Gogol", "Viy", "Mirgorod", "horror", "audiobook", "full cast audiobook", "Russian literature", "classic literature", "gothic", "public domain", "English audiobook"],
    "hashtags": "#Gogol #Viy #audiobook #classicliterature #horror #publicdomain",
    "episodes": [
        {"title": "The Witch and the Summons", "from_part": "I", "to_part": "V", "thumb_art": "09_witch_ride",
         "blurb": "Three seminarians lose their way on the steppe, a witch rides the philosopher Khoma through the night, and in Kyiv he is ordered to read prayers over a dead girl whom he knows only too well.",
         "title_ru": "Ведьма и вызов",
         "blurb_ru": "Три бурсака сбились с дороги в степи, ведьма проскакала верхом на философе Хоме, а в Киеве его посылают читать молитвы над умершей, которую он слишком хорошо знает."},
        {"title": "Three Nights in the Church", "from_part": "VI", "to_part": "X", "thumb_art": "39_viy_led_in",
         "blurb": "Supper in the kitchen full of tales of the dead girl, and then three nights alone in the church, each worse than the last, until the thing from under the earth is brought in.",
         "title_ru": "Три ночи в церкви",
         "blurb_ru": "Ужин на кухне, полный рассказов о панночке, и три ночи одного в церкви, одна страшнее другой, пока не приведут того, кто из-под земли."}],
    "ru": {
        "title": "Вий",
        "author": "Николай Гоголь",
        "names": dict(zip(K, RU)),
        "note": "Повесть из сборника «Миргород» (1835). Издание для чтения с оригинальными иллюстрациями.",
        "source_note": SRC_RU,
        "contents": "Содержание",
        "back": "О тексте",
        "small": "Текст находится в общественном достоянии. Названия частей и иллюстрации сделаны для этого издания. Набрано шрифтом Lora (SIL Open Font License).",
        "description": "Три киевских бурсака, богослов Халява, философ Хома Брут и ритор Тиберий Горобець, возвращаются на вакации и сбиваются с дороги в степи. Странная старуха пускает их на ночлег, а ночью ездит на Хоме по воздуху. Он вырывается, бьёт её поленом и видит на земле красавицу. Вскоре в Киеве философа посылают на хутор богатого сотника читать молитвы над умершей дочерью три ночи подряд, одному в деревянной церкви. Повесть из «Миргорода» (1835), самая известная русская повесть ужасов: народное предание, рассказанное с юмором и с жуткой последней ночью. Примечание Гоголя к слову «Вий» читается в начале.",
        "thumb_sub": "ПОВЕСТЬ<br>АУДИОКНИГА ПО РОЛЯМ",
        "hashtags": "#Гоголь #Вий #аудиокнига #русскаяклассика #ужасы #общественноедостояние",
        "tags": ["Гоголь", "Николай Гоголь", "Вий", "Миргород", "аудиокнига", "аудиокнига на русском", "аудиокнига по ролям", "русская классика", "повесть", "ужасы", "слушать книгу"],
    },
}
used = {s["art"] for s in scenes}
assert used == set(PICTURES) == set(ALT) == set(FOCUS) and set(B["art"].values()) <= used and set(FX) <= used and {f["art"] for f in B["figures"]} <= used, (used ^ set(PICTURES))
assert B["thumb_art"] in used and all(e["thumb_art"] in used for e in B["episodes"])
src = json.load(open("source_clean.json", encoding="utf-8"))
npar = {x["part"]: len(x["paragraphs"]) for x in src}
assert all(1 <= f["after"] < npar[f["part"]] for f in B["figures"]) and list(npar) == K
json.dump(B, open("book.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("book.json:", len(scenes), "scenes,", len(used), "pictures")
