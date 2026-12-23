#!/usr/bin/env python3
"""Writes book.json. Scene starts come from scenes.json and the row table (build_inputs.py); picture names from make_art.py."""
import json
from make_art import NAMES

K = ["I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX"]
EN = ["Judas Comes", "The Money Box", "The Stones", "Three Denarii", "Thirty Pieces of Silver", "Who Is Right?", "The Kiss", "The Cross", "The Tree"]
RU = ["Приходит Иуда", "Денежный ящик", "Камни", "Три динария", "Тридцать серебреников", "Кто прав?", "Поцелуй", "Крест", "Дерево"]

ALT = {
    "01_sunset_gathering": "At sunset the disciples sit together on a hill before the red city of Jerusalem; Jesus in a cream robe, Peter, John and Thomas beside him",
    "02_judas_arrives": "Judas, red-haired and thin, bows low as he comes toward the seated Jesus and his disciples at dusk; John draws back",
    "03_peter_octopus": "In a lamplit room broad Peter laughs with raised arms; an octopus lies on a mat, Judas sits near, Jesus smiles",
    "04_thomas_studies": "Thomas stands narrowing his eyes at Jesus and Judas sitting side by side; faint tentacle lines curl under Judas’s robe",
    "05_moon_roof": "Night on a flat roof: Judas sits coughing into his hand under a full moon, while small white figures walk below",
    "06_judas_tales": "By a campfire at night Judas tells his stories with raised arms; the disciples laugh, the money chest at his feet",
    "08_peter_aside": "Peter bends and tugs Judas by the sleeve to ask in a whisper; far off Jesus sits under an olive tree",
    "09_thomas_questions": "At dusk on a wall Thomas stands calmly questioning Judas; a donkey stands tied behind him",
    "11_village_goat": "An old woman points an accusing arm in a village street; a small white kid stands in the bushes, and Judas and Thomas arrive",
    "13_crowd_stones": "Judas, arms thrown wide, stands between a crowd with raised stones and the distant Jesus and disciples walking away",
    "14_road_thomas": "On a dusty road at sunset Judas leans close to Thomas and whispers; the other disciples are small figures ahead",
    "15_ravine_stones": "Judas sits motionless in a grey stony ravine, his head against a rock; a scorpion crawls near",
    "16_noon_tent": "Noon heat on a stony road: cloaks stretched between two rocks make a tent for Jesus; John brings a blue lizard",
    "17_stone_throwing": "Peter heaves a huge stone down the slope as boulders tumble; Jesus and John watch from the shade",
    "18_judas_throws": "Peter and Judas strain over an enormous stone while the disciples watch in surprise",
    "20_bethany_house": "In Lazarus’s lamplit house at Bethany Jesus speaks, Mary sits at his feet, John and Peter listen; Judas is a dark shape in the doorway",
    "22_night_groans": "Night on the roof: Judas lies tormented on his bed while Thomas sits by him under the moon",
    "23_theft_discovered": "Peter drags Judas toward Jesus, who sits in a bright doorway; the other disciples look on",
    "25_counting_coins": "Judas counts coins out of the chest in lamplight while Thomas stands over him",
    "26_judas_quiet": "Judas sits quiet in a corner while Jesus speaks and Matthew raises a finger",
    "27_who_is_first": "Behind the house Peter bends toward Judas, his hand on him, as John stands near",
    "28_judas_thinks": "Judas sits on a roof at night, a dark dome of heavy blocks rising above his head as he thinks; Peter calls from afar",
    "32_annas_house": "Judas bows low before old Annas, who sits stern in a dark cap in a lamplit hall",
    "33_annas_waits": "Night: Judas knocks at the closed door of Annas’s house, lamps burning on either side",
    "34_haggling": "Annas and Judas face each other across a low table with a few coins",
    "34b_the_frenzy": "Judas throws his arms wide in a bargaining frenzy, coins flying, while Annas leans back stamping",
    "35_jesus_sleeps": "Jesus sleeps against a rough wall by a window over the city; Judas bends gently to touch his hair",
    "36_judas_tenderness": "Judas brings flowers and a small child to Jesus; Mary Magdalene stands by in the sun",
    "38_judas_warns": "Judas raises a warning finger before smiling disciples; two swords lie in the dust",
    "40_judas_and_mary": "At dusk Judas and Mary Magdalene sit talking, a white lily in a jar between them",
    "41_hosanna": "Jesus rides a donkey into Jerusalem between palms; the crowd spreads garments and cries Hosanna, Judas stands to one side",
    "42_peter_exults": "In a lamplit room Peter roars with joy, arms flung wide, while Judas presses Thomas aside",
    "44_before_the_feast": "A low table with bread and cups after the last supper; Thomas and Judas stand by in the dim room",
    "45_evening_farewell": "Evening: Jesus sits silent under long shadows as Judas turns to go",
    "47_moonlit_streets": "Jesus and four disciples walk through a narrow moonlit street of Jerusalem, their shadows on the white wall",
    "48_gethsemane_sleep": "In an olive garden at night three disciples lie asleep on their cloaks while Jesus prays in the distance",
    "50_the_kiss": "In torchlight among olive trees Judas leans to kiss the cheek of Jesus, soldiers standing around",
    "51_flight_in_garden": "The disciples flee through the olive garden in the moonlight, a dropped sword on the ground, Jesus held by the soldiers",
    "52_courtyard_fires": "In the high priest’s courtyard Judas warms his hands at a fire, soldiers near, Peter slipping away at the back",
    "53_guardroom_window": "Judas stands at a small barred window glowing yellow in a dark wall, peering in",
    "54_dawn_over_courtyard": "Dawn over the courtyard: embers smoulder and Judas stands alone as the sun comes up",
    "55_judas_the_betrayer": "In a narrow street people point at Judas, who walks on indifferent",
    "56_thomas_in_alley": "In a narrow sunlit alley Thomas holds out both hands against Judas",
    "57_pilate_balcony": "Pilate in white and crimson stands on the terrace washing his hands before a dark crowd with raised arms; Jesus stands between soldiers",
    "59_road_to_golgotha": "At sunset a small procession with spears climbs the road; Mary Magdalene and another woman weep, Judas strides after",
    "61_cross_on_hilltop": "Far on the hilltop three crosses stand against the sunset, small figures beneath; Judas stands apart with his back turned",
    "62_judas_alone_on_hill": "Judas walks alone and upright over a red evening hill, the sun low behind him",
    "63_before_sanhedrin": "Judas bows low before the seated priests and judges of the Sanhedrin in a pillared hall",
    "64_the_silver_thrown": "Judas flings handfuls of silver coins at Annas and Caiaphas, who shield their faces",
    "65_disciples_hiding": "The disciples sit hushed in a shuttered room, John comforted by Mary and Matthew",
    "66_judas_accuses": "Judas in the bright doorway points and accuses the disciples; Peter raises his hands, John and Thomas recoil",
    "67_remains_of_supper": "Judas stares in amazement at the remains of a meal on the table; Peter stands with bowed head",
    "68_climb_to_the_tree": "Judas climbs a stony hill at dusk, Jerusalem below and a crooked tree on the summit",
    "69_tree_above_the_city": "A crooked half-dry tree on the cliff edge above Jerusalem at dusk, the wind moving",
    "71_the_word_goes_out": "Dawn over the city and the hills; roads lead away and birds fly out in every direction",
}
D = [[0.5, 0.55], [0.3, 0.62], [0.72, 0.6]]
FOCUS = {n: D for n in ALT}
FOCUS.update({
    "01_sunset_gathering": [[0.5, 0.62], [0.72, 0.5], [0.3, 0.7]], "02_judas_arrives": [[0.27, 0.45], [0.62, 0.6], [0.85, 0.65]], "03_peter_octopus": [[0.2, 0.5], [0.37, 0.88], [0.75, 0.65]],
    "04_thomas_studies": [[0.25, 0.4], [0.68, 0.6], [0.87, 0.62]], "05_moon_roof": [[0.2, 0.6], [0.7, 0.2], [0.55, 0.65]], "06_judas_tales": [[0.78, 0.55], [0.5, 0.7], [0.3, 0.6]],
    "15_ravine_stones": [[0.5, 0.6], [0.7, 0.9], [0.3, 0.3]], "22_night_groans": [[0.3, 0.6], [0.72, 0.6], [0.2, 0.15]], "25_counting_coins": [[0.45, 0.82], [0.75, 0.5], [0.4, 0.55]],
    "34_haggling": [[0.3, 0.55], [0.5, 0.85], [0.75, 0.55]], "50_the_kiss": [[0.45, 0.45], [0.55, 0.5], [0.15, 0.4]], "53_guardroom_window": [[0.5, 0.4], [0.2, 0.55], [0.8, 0.3]],
    "57_pilate_balcony": [[0.65, 0.45], [0.33, 0.45], [0.5, 0.9]], "61_cross_on_hilltop": [[0.62, 0.55], [0.22, 0.45], [0.8, 0.8]], "64_the_silver_thrown": [[0.15, 0.35], [0.65, 0.5], [0.5, 0.4]],
    "69_tree_above_the_city": [[0.86, 0.38], [0.35, 0.65], [0.6, 0.5]], "71_the_word_goes_out": [[0.5, 0.65], [0.5, 0.15], [0.3, 0.8]], "68_climb_to_the_tree": [[0.45, 0.8], [0.9, 0.2], [0.2, 0.6]],
})
FX = {n: "flicker" for n in ("06_judas_tales", "03_peter_octopus", "20_bethany_house", "25_counting_coins", "26_judas_quiet", "32_annas_house", "33_annas_waits", "34_haggling", "34b_the_frenzy",
                              "42_peter_exults", "44_before_the_feast", "50_the_kiss", "51_flight_in_garden", "52_courtyard_fires", "53_guardroom_window", "63_before_sanhedrin",
                              "64_the_silver_thrown", "65_disciples_hiding", "66_judas_accuses", "67_remains_of_supper")}

SRC_EN = ("Russian text from ilibrary.ru, checked word for word against az.lib.ru (the Collected Works in six volumes, vol. 2, Moscow, 1990, the same text as on Russian Wikisource). "
          "The ilibrary copy keeps the paragraphs; the az.lib.ru copy had lost many paragraph breaks and had many scan errors, which were not taken over. Only obvious scan errors were fixed, "
          "the author’s date line was left out, and Andreyev’s nine numbered parts are kept as I-IX; their titles were made for this edition. "
          "The English translation was made for this edition, paragraph for paragraph. "
          "Content note: the story contains harsh anti-Jewish language in the mouths of its characters and in its portrait of Judas; it belongs to the 1907 text and to its setting and is not endorsed by this edition.")
SRC_RU = ("Текст с ilibrary.ru, сверенный слово в слово с az.lib.ru (Собрание сочинений в шести томах, т. 2, М., 1990; тот же текст в русской Викитеке). "
          "Абзацы взяты из копии ilibrary: в копии az.lib.ru потеряны многие абзацные отступы и есть ошибки распознавания, они не перенесены. Исправлены только очевидные ошибки распознавания, "
          "авторская датировка опущена, девять пронумерованных автором частей сохранены как I-IX; названия частей сделаны для этого издания. "
          "Перевод на английский сделан для этого издания, абзац за абзацем. "
          "Примечание: в повести есть резкие антиеврейские высказывания в речи героев и в портрете Иуды; они принадлежат тексту 1907 года и его эпохе, издание их не разделяет.")

rows = json.load(open("Judas_Iscariot_voice_script.json"))
byid = {r["id"]: r for r in rows}
scenes = json.load(open("scenes.json"))
first_para = {s["art"]: (byid[s["id"]]["part"], byid[s["id"]]["paragraph"]) for s in scenes}


def fig(art, cap, cap_ru):
    part, p = first_para[art]
    return {"part": part, "after": max(1, p - 1), "art": art, "caption": cap, "caption_ru": cap_ru}


ART = {"I": "01_sunset_gathering", "II": "06_judas_tales", "III": "16_noon_tent", "IV": "23_theft_discovered", "V": "32_annas_house", "VI": "38_judas_warns", "VII": "47_moonlit_streets",
       "VIII": "55_judas_the_betrayer", "IX": "63_before_sanhedrin"}
FIGS = [fig("03_peter_octopus", "The octopus", "Осьминог"), fig("11_village_goat", "The white kid", "Белый козлёнок"), fig("15_ravine_stones", "The ravine of stones", "Овраг с камнями"),
        fig("18_judas_throws", "Judas and the stone", "Иуда и камень"), fig("22_night_groans", "“Why does he not love me?”", "«Почему он не любит меня?»"),
        fig("25_counting_coins", "Forty denarii", "Сорок динариев"), fig("28_judas_thinks", "What Judas builds in the dark", "Что строит Иуда в темноте"),
        fig("34b_the_frenzy", "Thirty pieces of silver", "Тридцать серебреников"), fig("36_judas_tenderness", "Quiet love", "Тихая любовь"),
        fig("40_judas_and_mary", "Judas and Mary", "Иуда и Мария"), fig("41_hosanna", "Hosanna!", "Осанна!"), fig("45_evening_farewell", "“I am going”", "«Я иду»"),
        fig("50_the_kiss", "The kiss", "Поцелуй"), fig("53_guardroom_window", "The window of the guardroom", "Окно караульни"), fig("57_pilate_balcony", "Pilate", "Пилат"),
        fig("61_cross_on_hilltop", "On the crown of the earth", "На самом темени земли"), fig("64_the_silver_thrown", "The silver thrown back", "Серебро брошено назад"),
        fig("66_judas_accuses", "“Where is Jesus?”", "«Где Иисус?»"), fig("68_climb_to_the_tree", "The climb", "Подъём")]
FIGS = [f for f in FIGS if f["art"] not in ART.values()]

B = {
    "slug": "judas-iscariot",
    "prefix": "Judas_Iscariot",
    "lang": "en",
    "title": "Judas Iscariot",
    "author": "Leonid Andreyev",
    "author_ru": "Леонид Андреев",
    "year": 1907,
    "title_original": "Иуда Искариот",
    "publication_note": "written on Capri in 1907 (dated 24 February 1907) and first published the same year in the almanac «Знание»",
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
        ["Judas of Kerioth, Iscariot", "“Iscariot” most likely means “the man of Kerioth”, a town in southern Judea; the story uses both forms, and the author makes Judas red-haired, blind in one eye (it stays wide open under a whitish film and never closes), and born among stones."],
        ["the teacher, the Nazarene", "Jesus; Judas and his enemies call him “the Nazarene” after his home town, Nazareth in Galilee."],
        ["denarius, obol, piece of silver", "coins: a denarius is a Roman silver coin, a day’s pay; an obol is a small Greek coin; the “thirty pieces of silver” are the price for which Judas sells Jesus."],
        ["Annas and Caiaphas", "the old high priest Annas and his son-in-law Caiaphas, who was the high priest in office; they lead the Sanhedrin."],
        ["Sanhedrin", "the highest council and court of the Jews in Jerusalem, made up chiefly of priests and rich, noble Sadducees."],
        ["Pharisees, Sadducees", "two parties of the Jews: the Pharisees were strict teachers of the law; the Sadducees, the aristocratic priests, held the temple."],
        ["Pilate", "Pontius Pilate, the Roman governor of Judea, who alone could sentence a man to death."],
        ["Barabbas", "a robber whom the crowd asks Pilate to set free instead of Jesus."],
        ["Hosanna", "a Hebrew cry of praise, “save us!”, with which the people greeted Jesus entering Jerusalem."],
        ["Rabbi", "Hebrew for “my teacher”, the usual greeting to a master; Judas uses it as he kisses Jesus."],
        ["Gethsemane, the Kidron, the Mount of Olives", "the olive garden on the slope east of Jerusalem, across the brook Kidron, where Jesus spent his nights and where he is taken."],
        ["Golgotha", "“the place of the skull”, the hill outside the city where the Romans crucified; here Jesus is nailed to the cross and Judas watches him die."],
        ["the sayings of Solomon", "Matthew and Judas quote the Book of Proverbs, ascribed to King Solomon, to one another; Andreyev uses them as small weapons."],
        ["Mary Magdalene", "a woman from Magdala who follows Jesus; Judas reminds her that she was once a prostitute."],
        ["myrrh, amber", "costly perfumes with which the women anoint Jesus’s feet."]],
    "thumb_art": "02_judas_arrives",
    "thumb_position": "50% 45%",
    "thumb_sub": "A NOVELLA<br>FULL-CAST AUDIOBOOK",
    "cover_bg": ["#4a1428", "#14080c"],
    "summary": "A red-haired, ugly stranger joins the disciples of Jesus, lies, steals and jokes, and loves the teacher more than all the rest; then he sells him for thirty pieces of silver. Andreyev’s fierce, strange retelling of the betrayal, told as a drama of love and doubt. The text contains harsh anti-Jewish language in the mouths of its characters.",
    "site_description": "Everyone had warned Jesus against Judas of Kerioth: a liar, a thief, red-haired and ugly, with a skull that looks as if it had been split and put together again, and one blind, wide-open eye. Yet Jesus lets him join the chosen. Judas jokes and cheats, takes over the money box, wins Thomas’s curiosity and Peter’s laughter, and torments himself with one question: why does the teacher not love him, and love the others who will leave him? Then he goes to old Annas and haggles over the price of Jesus, “thirty pieces of silver”, and the last days begin: the garden, the kiss, the courtyard, Pilate, the hill, and a tree over Jerusalem. Leonid Andreyev wrote this short novel on Capri in 1907; it shocked and divided its first readers. Content note: the story contains harsh anti-Jewish language in the mouths of its characters and in its portrait of Judas; it belongs to the 1907 text and its setting and is not endorsed. The crucifixion and the death of Judas are only suggested in the pictures.",
    "tags": ["Andreyev", "Leonid Andreyev", "Judas Iscariot", "audiobook", "full cast audiobook", "Russian literature", "classic literature", "novella", "Judas", "betrayal", "public domain", "English audiobook"],
    "hashtags": "#Andreyev #audiobook #classicliterature #russianliterature #publicdomain",
    "episodes": [
        {"title": "Judas Comes", "from_part": "I", "to_part": "III", "thumb_art": "02_judas_arrives",
         "blurb": "Jesus has been warned against Judas of Kerioth, and still he lets him in. Peter’s octopus joke, Thomas’s measuring eye, the stone-throwing on the mountain road, and the night in Lazarus’s house when Judas begins to build something enormous in the dark.",
         "title_ru": "Приходит Иуда",
         "blurb_ru": "Иисуса предупреждали об Иуде из Кариота, но он принял его в круг избранных. Шутка Петра про осьминога, внимательный взгляд Фомы, состязание в бросании камней на горной дороге и ночь в доме Лазаря, когда Иуда начинает строить в темноте что-то огромное."},
        {"title": "Thirty Pieces of Silver", "from_part": "IV", "to_part": "VI", "thumb_art": "34b_the_frenzy",
         "blurb": "Three stolen denarii, a kiss from every disciple, the question of who will sit first beside Jesus, and Judas’s bargain with Annas. Then his strange tenderness and his warnings, until the evening on which he says: I am going.",
         "title_ru": "Тридцать серебреников",
         "blurb_ru": "Три украденных динария, поцелуй каждого ученика, спор о том, кто будет первым возле Иисуса, и торг Иуды с Анной. Потом его странная нежность и предостережения, до вечера, когда он говорит: я иду."},
        {"title": "The Kiss and the Tree", "from_part": "VII", "to_part": "IX", "thumb_art": "50_the_kiss",
         "blurb": "The garden of Gethsemane, the kiss, the courtyard fires, Pilate’s washed hands, the hill of the cross, the Sanhedrin and the disciples who must hear what Judas has to say, and the crooked tree above Jerusalem.",
         "title_ru": "Поцелуй и дерево",
         "blurb_ru": "Гефсиманский сад, поцелуй, костры во дворе, умытые руки Пилата, холм с крестом, синедрион и ученики, которым Иуда скажет всё, и кривое дерево над Иерусалимом."}],
    "ru": {
        "title": "Иуда Искариот",
        "author": "Леонид Андреев",
        "names": dict(zip(K, RU)),
        "note": "Повесть 1907 года. Издание для чтения с оригинальными иллюстрациями.",
        "source_note": SRC_RU,
        "contents": "Содержание",
        "back": "О тексте",
        "small": "Текст находится в общественном достоянии. Названия частей и иллюстрации сделаны для этого издания. Набрано шрифтом Lora (SIL Open Font License).",
        "description": "Иисуса много раз предупреждали, что Иуда из Кариота дурной человек: лжец, вор, рыжий и безобразный, с черепом, будто разрубленным и вновь составленным, и одним слепым, широко открытым глазом. Но Иисус принимает его в круг избранных. Иуда шутит и обманывает, берёт на себя денежный ящик, вызывает любопытство Фомы и смех Петра и мучается одним вопросом: почему учитель не любит его, а любит тех, кто его оставит? Потом он идёт к старому Анне и торгуется о цене Иисуса: «тридцать серебреников», — и начинаются последние дни: сад, поцелуй, двор первосвященника, Пилат, холм и дерево над Иерусалимом. Леонид Андреев написал повесть на Капри в 1907 году; она потрясла и разделила первых читателей. Примечание: в повести есть резкие антиеврейские высказывания в речи героев и в портрете Иуды; они принадлежат тексту 1907 года и его эпохе, издание их не разделяет. Распятие и смерть Иуды на картинках только угадываются.",
        "thumb_sub": "ПОВЕСТЬ<br>АУДИОКНИГА ПО РОЛЯМ",
        "hashtags": "#Андреев #аудиокнига #русскаяклассика #общественноедостояние",
        "tags": ["Андреев", "Леонид Андреев", "Иуда Искариот", "аудиокнига", "аудиокнига на русском", "аудиокнига по ролям", "русская классика", "повесть", "Иуда", "предательство", "слушать книгу"],
    },
}
used = {s["art"] for s in scenes}
assert used == set(NAMES) == set(ALT) == set(FOCUS), (used ^ set(NAMES), set(ALT) ^ used)
assert set(B["art"].values()) <= used and set(FX) <= used and {f["art"] for f in B["figures"]} <= used
json.dump(B, open("book.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("book.json:", len(scenes), "scenes,", len(used), "pictures,", len(FIGS), "figures")
