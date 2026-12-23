#!/usr/bin/env python3
"""Writes book.json. Scene starts come from scenes.json and the row table (build_inputs.py); picture names from make_art.py."""
import json
from make_art import NAMES

K = ["I", "II", "III", "IV", "V", "VI", "VII", "VIII"]
EN = ["The Cuirassier", "The Betrothed", "The Monastery", "Shrovetide", "The Night Visitor", "The Healer", "The Merchant’s Daughter", "Pashenka"]
RU = ["Кирасир", "Невеста", "Монастырь", "Масленица", "Гостья", "Целитель", "Дочь купца", "Пашенька"]

ALT = {
    "01_petersburg_news": "St Petersburg on a winter evening: a lit palace front, a cuirassier officer in white beside his sleigh and a knot of gossiping guests in the snow",
    "02_cadet_fury": "The cadets’ dining hall: a furious cadet hurls a dish of cutlets at the steward, who ducks, while the others stand at the long table",
    "03_emperor_cadets": "The tall Emperor Nicholas wags a warning finger at the young cadet Kasatsky while rows of cadets look on",
    "04_court_ball": "A great ball under chandeliers: couples dance between white columns, among them the young guards officer and a lady in white",
    "04b_korotkova_courtship": "A drawing-room at tea: the handsome officer bows to the countess’s daughter in white while her mother watches beside the samovar",
    "05_linden_bench": "A shady avenue of limes in May: the bride in white muslin sits on a bench and the huge officer stands before her, his hands on his sabre",
    "06_mary_confesses": "The same bench: the bride hides her face in her hands while the officer, white as death, steps back from her",
    "07_to_monastery": "Autumn birches and a road to a monastery with golden and blue domes: Kasatsky walks there in a plain dark coat with a small bag",
    "08_monastery_elder": "In the elder’s log cell, under the icon and its lamp, the young Kasatsky stands before the white-bearded elder who sits in a chair",
    "09_memory_of_mary": "A lamplit cell: the young monk sits with bowed head while the faint figures of his bride and the Emperor drift behind him like a memory",
    "09b_tonsure": "In a great church the abbot takes the first lock of the kneeling monk’s hair at his tonsure, with monks and candles round them",
    "10_vigil_ladies": "The all-night vigil in the great church: elegant ladies in bonnets whisper and point as the monk Sergius passes through the crowd",
    "11_abbot_general": "In the sanctuary the plump abbot in gold vestments smiles beside a general in a decorated uniform while Father Sergius stands pale and stiff",
    "12_hermit_cave": "A snowy hillside with the cave-cell of the recluse: Sergius stands at its door and a young monk brings a basket of food",
    "13_troika_sleigh": "Sleighs with bells and ladies in white furs race along a snowy road between firs under a bright winter sky",
    "15_cell_night_prayer": "Night in the cave cell: Father Sergius prays by the lamp before the icon of Christ in the crown of thorns",
    "16_face_at_window": "A woman’s face in a white fur cap looks in at the cell window out of the fog; the lamp glows in the dark room",
    "17_door_hook": "In the dark passage Sergius lifts the hook of the door and the snowy night opens on a woman in white fur",
    "18_woman_in_cell": "In the cave cell the visitor in white fur stands in the lamplight and looks about her at the bare walls and the icon",
    "18b_she_laughs": "The visitor sits on the plank bed and laughs; her wet shoes stand on the floor and a dark partition hides the closet behind her",
    "18c_closet_prayer": "In the closet behind the partition Sergius stands with folded hands and lowered eyes, praying before the icon",
    "19_finger_in_flame": "A hand held over the flame of the lamp, one finger reaching into the fire",
    "20_woodshed_axe": "The dark passage where wood is chopped: a block with an axe in it and the shadow of a man on the wall",
    "21_dawn_sleigh_leaves": "Dawn in the snow: the sleighs drive away from the cell whose window still glows, the lawyer standing by",
    "22_hermit_visitors": "Autumn at the hermit’s hill: pilgrims wait in a line before the cave, a small church and huts stand beside it",
    "23_mother_and_boy": "A mother in a dark shawl brings her pale boy; Father Sergius lays a hand on his head before the cave in the autumn evening",
    "24_barrier_blessing": "In the reception room women press against the railing with outstretched hands while Father Sergius blesses them from behind it",
    "25_peasant_clothes": "In the cell Sergius sits and looks at a peasant’s shirt, coat and cap laid out on the table; an old soldier tells him about tramping",
    "26_vigil_cave_church": "In the little cave church, among candles and icons, Father Sergius in gold vestments staggers and is caught by the merchant and the monk",
    "27_elm_crowd": "Under the blossoming elm the weary Sergius sits on the bench while the stout merchant waves back the crowd of pilgrims",
    "28_merchant_kneels": "At sunset the bearded merchant kneels with his hands cupped before Father Sergius, begging healing for his daughter",
    "29_may_evening_elm": "A May evening: Sergius sits alone on the bench under the elm with his bowl while the attendant walks away",
    "29a_nightingale_evening": "A river valley at sunset under a bough of white bird-cherry blossom; a nightingale sings and the small figure of the hermit sits far off",
    "29c_sparrow_prayer": "Close to the bench a sparrow hops in the sand beside the praying monk’s boots",
    "29b_girl_at_the_cell": "In the dusk the merchant leads his fair, plump daughter up the path to the lit cave while Sergius waits on the bench",
    "30_dawn_path_to_river": "Dawn: a man in peasant clothes with cropped hair goes down the path from the cave to the river, the cell glowing behind him",
    "31_riverbank_despair": "A grey dawn on the river bank: the man in peasant clothes lies on the grass with his head on his arm",
    "32_pashenka_child": "A nursery long ago: boys laugh in a ring round a little girl lying on the floor to show how she can swim, while the boy Stepan looks on ashamed",
    "33_angel_in_the_dream": "Asleep on the bank, the wanderer sees a great white angel with a halo in the night sky",
    "34_pashenka_kitchen": "A kitchen: the old Praskovya Mikhailovna kneads bread at the table beside the samovar and the cook, her small grandson in the doorway",
    "35_stranger_at_the_door": "At the kitchen door a thin bearded wanderer with a bag looks at the old woman who holds out bread and a coin",
    "36_confession_lamp": "A small room by lamplight: the wanderer sits on a chair with his elbows on his knees and the old woman sits facing him",
    "36b_misha_in_arms": "The old woman stands with a grandchild in her arms, talking, while the wanderer listens on his chair",
    "37_leaving_in_the_dark": "A moonlit night in a small town: the old woman stands in a lit doorway and the wanderer walks away, a dog barking by the fence",
    "38_pilgrim_road": "A road across summer fields: the wanderer walks with two old women and a soldier",
    "39_french_chaise": "Gentry in a light trap and on horseback, with a Frenchman, stop on the road to stare at the pilgrims; the bald wanderer bows",
    "40_siberian_garden": "A Siberian farmstead in the evening: the old white-bearded man works in the cabbage beds while two children and the log house wait beyond",
}
D = [[0.5, 0.55], [0.3, 0.62], [0.72, 0.6]]
FOCUS = {n: D for n in ALT}
FOCUS.update({
    "01_petersburg_news": [[0.64, 0.7], [0.3, 0.3], [0.2, 0.75]], "03_emperor_cadets": [[0.68, 0.55], [0.35, 0.65], [0.15, 0.4]],
    "05_linden_bench": [[0.5, 0.65], [0.7, 0.6], [0.4, 0.4]], "07_to_monastery": [[0.35, 0.6], [0.7, 0.55], [0.5, 0.3]],
    "16_face_at_window": [[0.47, 0.5], [0.3, 0.4], [0.7, 0.6]], "19_finger_in_flame": [[0.47, 0.5], [0.47, 0.8], [0.7, 0.4]],
    "20_woodshed_axe": [[0.3, 0.6], [0.7, 0.5], [0.36, 0.75]], "29a_nightingale_evening": [[0.4, 0.2], [0.83, 0.75], [0.3, 0.7]],
    "29c_sparrow_prayer": [[0.78, 0.9], [0.6, 0.4], [0.3, 0.7]], "31_riverbank_despair": [[0.55, 0.9], [0.85, 0.35], [0.3, 0.5]],
    "33_angel_in_the_dream": [[0.5, 0.35], [0.5, 0.85], [0.7, 0.4]], "40_siberian_garden": [[0.4, 0.55], [0.7, 0.7], [0.15, 0.85]],
})
FX = {"01_petersburg_news": "snow", "12_hermit_cave": "snow", "13_troika_sleigh": "snow", "17_door_hook": "snow", "21_dawn_sleigh_leaves": "snow",
      "09_memory_of_mary": "flicker", "09b_tonsure": "flicker", "10_vigil_ladies": "flicker", "11_abbot_general": "flicker", "15_cell_night_prayer": "flicker",
      "18_woman_in_cell": "flicker", "18b_she_laughs": "flicker", "18c_closet_prayer": "flicker", "19_finger_in_flame": "flicker", "20_woodshed_axe": "flicker",
      "25_peasant_clothes": "flicker", "26_vigil_cave_church": "flicker", "36_confession_lamp": "flicker", "36b_misha_in_arms": "flicker", "37_leaving_in_the_dark": "flicker"}

SRC_EN = ("Russian text from ru.wikisource.org (the text of the Collected Works in 22 volumes, vol. 12, Moscow, 1978-85; the story was left unfinished in 1898 and first printed in 1911 "
          "in the posthumous works), compared word for word with az.lib.ru; seven obvious scan errors were corrected and the notes of the editors were left out. The line that "
          "divides the sections inside a chapter is shown as an ornament. Tolstoy’s chapters are numbered 1-8; their titles were made for this edition. The English translation "
          "was made for this edition, paragraph for paragraph; the French phrases of the Russian text are given in English.")
SRC_RU = ("Текст из русской Викитеки (по Собранию сочинений в 22 томах, т. 12, М., 1978-85; повесть осталась незаконченной в 1898 году и впервые напечатана в 1911 году в «Посмертных "
          "художественных произведениях»), сверенный слово в слово с az.lib.ru; исправлены семь явных ошибок распознавания, примечания составителей опущены. Черта, разделяющая "
          "куски внутри главы, дана орнаментом. Главы у Толстого пронумерованы 1-8; названия глав сделаны для этого издания. Перевод на английский сделан для этого издания, "
          "абзац за абзацем; французские фразы русского текста даны по-английски.")

rows = json.load(open("Father_Sergius_voice_script.json"))
byid = {r["id"]: r for r in rows}
scenes = json.load(open("scenes.json"))
first_para = {s["art"]: (byid[s["id"]]["part"], byid[s["id"]]["paragraph"]) for s in scenes}


def fig(art, cap, cap_ru):
    part, p = first_para[art]
    return {"part": part, "after": max(1, p - 1), "art": art, "caption": cap, "caption_ru": cap_ru}


ART = {"I": "01_petersburg_news", "II": "05_linden_bench", "III": "08_monastery_elder", "IV": "13_troika_sleigh", "V": "15_cell_night_prayer", "VI": "22_hermit_visitors",
       "VII": "24_barrier_blessing", "VIII": "34_pashenka_kitchen"}
FIGS = [fig("03_emperor_cadets", "The Emperor’s finger", "Палец императора"), fig("04_court_ball", "The ball", "Бал"), fig("06_mary_confesses", "“I have loved”", "«Я любила»"),
        fig("11_abbot_general", "In the sanctuary", "В алтаре"), fig("12_hermit_cave", "The cave of the recluse", "Пещера затворника"), fig("16_face_at_window", "At the window", "У окна"),
        fig("19_finger_in_flame", "The lamp", "Лампада"), fig("21_dawn_sleigh_leaves", "Dawn", "Рассвет"), fig("23_mother_and_boy", "The first healing", "Первое исцеление"),
        fig("27_elm_crowd", "The crowd under the elm", "Толпа под вязом"), fig("29a_nightingale_evening", "A May evening", "Майский вечер"), fig("31_riverbank_despair", "The river bank", "Берег реки"),
        fig("32_pashenka_child", "Pashenka as a child", "Пашенька в детстве"), fig("35_stranger_at_the_door", "The wanderer at the door", "Странник у двери"),
        fig("39_french_chaise", "The pilgrims on the road", "Странники на дороге")]
FIGS = [f for f in FIGS if f["art"] not in ART.values()]

B = {
    "slug": "father-sergius",
    "prefix": "Father_Sergius",
    "lang": "en",
    "title": "Father Sergius",
    "author": "Leo Tolstoy",
    "author_ru": "Лев Толстой",
    "year": 1911,
    "title_original": "Отец Сергий",
    "publication_note": "begun in 1890, left unfinished in 1898 and first printed in 1911, the year after Tolstoy’s death, in his posthumous works",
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
        ["Prince Stepan Kasatsky", "the hero. A prince and guards officer, he becomes the monk Father Sergius; his friends and kin call him Stiva."],
        ["Nicholas I", "the Emperor of Russia from 1825 to 1855. The story is set in the 1840s."],
        ["cuirassier, Life Squadron", "a heavy cavalry regiment of the Guards; its first, ‘Life’, squadron was the most distinguished."],
        ["aide-de-camp", "an officer attached to the Emperor’s own person, the surest road to a great career at court."],
        ["Corps of Cadets", "a military boarding school where the sons of the nobility were trained to be officers."],
        ["maid of honour", "a young lady of the Empress’s court. Countess Korotkova, Kasatsky’s bride, is one."],
        ["elder (starets)", "an experienced monk whom others obey in everything as their spiritual guide; obedience to him is the heart of the monastic life in the story."],
        ["abbot, archimandrite", "the head of a monastery; an archimandrite is a senior monk of higher rank."],
        ["Feast of the Intercession", "the autumn feast of the Protection of the Virgin (1 October in the old calendar), on which Kasatsky enters the monastery."],
        ["tonsure, priest-monk", "the cutting of the hair at the taking of monastic vows; a priest-monk is a monk who is also ordained to serve the liturgy. Kasatsky takes the name Sergius."],
        ["klobuk", "the black cylindrical monk’s hat with a veil that hangs down the back."],
        ["recluse", "a monk who shuts himself in a cell or cave and sees almost no one. Sergius lives for years in the cave of the dead recluse Hilarion."],
        ["prayer of the mind", "the Jesus Prayer, ‘Lord Jesus Christ, Son of God, have mercy on me, a sinner’, repeated silently."],
        ["Shrovetide", "the week before Lent, with pancakes and sleigh-rides."],
        ["troika", "a sleigh or carriage drawn by three horses abreast."],
        ["Mid-Pentecost", "a church feast in spring, half-way between Easter and Pentecost."],
        ["verst", "an old Russian measure of distance, about a kilometre."],
        ["kopeck, rouble", "a hundred kopecks make a rouble. A ten-kopeck piece is a small alms."],
        ["Pashenka", "Praskovya Mikhailovna, a playmate of Kasatsky’s childhood who has grown into a poor, worn old woman, and who is not at all what the world calls holy."]],
    "thumb_art": "15_cell_night_prayer",
    "thumb_position": "50% 60%",
    "thumb_sub": "A STORY<br>FULL-CAST AUDIOBOOK",
    "cover_bg": ["#0e1024", "#1e2450"],
    "summary": "A brilliant guards officer learns, two weeks before his wedding, whom his bride loved before him, and goes into a monastery. Years later the whole country venerates him as a saint, and he knows that he no longer has any faith. Tolstoy’s last great story.",
    "site_description": "Prince Stepan Kasatsky is handsome, gifted, proud and used to being first at everything. Two weeks before his wedding he learns that his bride was once the Emperor’s mistress, and he gives up everything and enters a monastery to be first there too. As Father Sergius he conquers one temptation after another, once at a terrible price, until crowds come to him for healing and the whole land calls him a saint. But the saint no longer feels God; he feels only the crowd. One night, in the one place where he has no defence, he finds out what he is, and he sets out on foot, in a peasant’s coat, to ask a half-forgotten cousin how one ought to live. A story of pride, of the hunger for glory in a pious disguise, and of the humble goodness that does not know its own name. Written between 1890 and 1898 and published only after Tolstoy’s death.",
    "tags": ["Tolstoy", "Leo Tolstoy", "Father Sergius", "audiobook", "full cast audiobook", "Russian literature", "classic literature", "novella", "monastery", "public domain", "English audiobook"],
    "hashtags": "#Tolstoy #audiobook #classicliterature #russianliterature #publicdomain",
    "episodes": [
        {"title": "The Renunciation", "from_part": "I", "to_part": "V", "thumb_art": "15_cell_night_prayer",
         "blurb": "A guards officer who must always be first loses his bride and his faith in the world in one afternoon and enters a monastery. Years later, on a Shrovetide night, a woman from the town knocks at the window of his cell.",
         "title_ru": "Отречение",
         "blurb_ru": "Гвардейский офицер, привыкший быть первым, за один день теряет невесту и веру в свет и уходит в монастырь. Спустя годы, в масленичную ночь, к окну его кельи стучится женщина из города."},
        {"title": "The Wanderer", "from_part": "VI", "to_part": "VIII", "thumb_art": "35_stranger_at_the_door",
         "blurb": "Crowds now come to the hermit for healing, and he can no longer tell whom he serves. One May night he leaves in a peasant’s coat and walks three hundred versts to a poor old woman who teaches music.",
         "title_ru": "Странник",
         "blurb_ru": "К отшельнику теперь идут за исцелением толпы, и он уже не знает, кому служит. Майской ночью он уходит в мужицком платье и триста вёрст идёт к бедной старушке, учительнице музыки."}],
    "ru": {
        "title": "Отец Сергий",
        "author": "Лев Толстой",
        "names": dict(zip(K, RU)),
        "note": "Повесть, начатая в 1890 году, оставшаяся незаконченной в 1898-м и напечатанная в 1911 году, после смерти Толстого. Издание для чтения с оригинальными иллюстрациями.",
        "source_note": SRC_RU,
        "contents": "Содержание",
        "back": "О тексте",
        "small": "Текст находится в общественном достоянии. Названия глав и иллюстрации сделаны для этого издания. Набрано шрифтом Lora (SIL Open Font License).",
        "description": "Князь Степан Касатский красив, талантлив, горд и привык во всём быть первым. За две недели до свадьбы он узнаёт, что его невеста была любовницей императора, оставляет всё и уходит в монастырь, чтобы и там быть первым. Став отцом Сергием, он одолевает искушение за искушением, однажды страшной ценой, и к нему идут толпы за исцелением, и вся страна зовёт его святым. Но святой не чувствует Бога, он чувствует только толпу. Ночью, там, где у него нет защиты, он узнаёт, кто он такой, и отправляется пешком, в мужицком платье, к полузабытой двоюродной сестре, чтобы спросить, как надо жить. Повесть о гордости, о жажде славы под благочестивой личиной и о смиренной доброте, которая не знает собственного имени. Написана в 1890-1898 годах, напечатана после смерти Толстого.",
        "thumb_sub": "ПОВЕСТЬ<br>АУДИОКНИГА ПО РОЛЯМ",
        "hashtags": "#Толстой #аудиокнига #русскаяклассика #общественноедостояние",
        "tags": ["Толстой", "Лев Толстой", "Отец Сергий", "аудиокнига", "аудиокнига на русском", "аудиокнига по ролям", "русская классика", "повесть", "слушать книгу"],
    },
}
used = {s["art"] for s in scenes}
assert used == set(NAMES) == set(ALT) == set(FOCUS), (used ^ set(NAMES), set(ALT) ^ used)
assert set(B["art"].values()) <= used and set(FX) <= used and {f["art"] for f in B["figures"]} <= used
json.dump(B, open("book.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("book.json:", len(scenes), "scenes,", len(used), "pictures,", len(FIGS), "figures")
