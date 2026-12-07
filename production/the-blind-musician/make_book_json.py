#!/usr/bin/env python3
"""Writes book.json for The Blind Musician (run after build_inputs.py and make_art.py; run again after changing either).
Scene and figure positions are written as paragraph numbers of the Russian original (show.py prints them) and turned into voice-script row ids here.
Camera focus points are taken from where the figures stand in each picture."""
import json, re
P = "The_Blind_Musician"
PARTS = "I II III IV V VI VII VIII".split()
rows = json.load(open(f"{P}_voice_script.json", encoding="utf-8"))
ru = json.load(open("chapters_ru.json", encoding="utf-8"))
NAMES = {"I": "Born in the Dark", "II": "Iokhim's Pipe", "III": "Evelina", "IV": "The Colours", "V": "By the Old Mill", "VI": "The Bell-Tower and the Road",
         "VII": "The Son", "VIII": "Epilogue: The Debut"}
RU_NAMES = {"I": "Рождение во тьме", "II": "Дудка Иохима", "III": "Эвелина", "IV": "Краски", "V": "У старой мельницы", "VI": "Колокольня и дорога",
            "VII": "Сын", "VIII": "Эпилог. Дебют"}
ART = {"I": "flood_panorama", "II": "stable_moon", "III": "sunset_two", "IV": "stork_piano", "V": "mill_hands", "VI": "two_blind", "VII": "doctor_infant", "VIII": "kiev_hall"}

SC = """
I 2 birth, 16 cradle, 25 doctor, 31 contracts, 32 battle, 36 library, 42 needlework, 53 fingers_face, 56 wall_fly, 60 spring_window, 70 hillock_climb, 74 flood_panorama, 77 hillock_climb, 80 faint, 83 books_lamp, 89 stork_porch, 94 yard_stick
II 2 crag, 8 yard_stick, 11 night_window, 21 garden_pipe, 25 tavern, 27 willow_pipe, 29 song_hay, 32 stable_moon, 38 boarding_piano, 45 piano_cart, 48 playing, 56 window_evening, 67 playing, 73 carried, 78 child_keys, 84 stable_maxim, 97 song_hay, 102 cossacks, 109 khvedko
III 2 horse_ride, 5 steppe_pipe, 9 boys_garden, 12 yaskulsky_cottage, 14 evelina_doll, 16 girl_hillock, 37 girl_hillock, 65 touch_face, 73 girl_hillock, 83 sunset_two, 116 iokhim_calls, 134 yard_handshake, 145 yaskulsky_speech, 151 storm_cloud
IV 2 swan_pond, 8 morning_dream, 18 stork_piano, 27 closed_piano, 35 bright_window, 45 kurgan, 49 meteor
V 2 old_estate, 11 britzka, 14 cossacks, 21 evening_garden, 36 pyotr_portrait, 47 evening_garden, 53 beech_alley, 58 smoke_room, 61 evening_garden, 78 night_bench, 91 old_mill, 105 bandurist, 114 mill_hands, 142 embrace, 148 lamp_room, 154 piano_lamp, 158 fingers_music, 161 table_debate, 167 music_vision, 178 hand_on_keys
VI 2 morning_bed, 7 mill_morning, 10 autumn_steppe, 14 riders, 19 wattle_fence, 23 old_grave, 33 reading_stone, 44 monastery_gate, 55 riders, 65 novice, 83 dark_stair, 94 wall_verse, 98 belfry_view, 100 two_blind, 111 small_bells, 139 roman, 147 ride_home, 153 family_evening, 167 smoke_room, 182 maxim_comfort, 190 snow_estate, 192 winter_mill, 200 snow_estate, 207 sunbeam, 217 moon_yard, 220 family_evening, 228 colour_talk, 242 piano_peal, 254 colour_talk, 267 late_autumn, 275 outburst, 289 pilgrim_church, 295 blind_beggars, 301 maxim_blaze, 309 alms, 315 sickroom, 327 convalescent, 345 piano_dusk, 348 july_dawn, 350 three_blind, 353 coin_road, 365 fair_band, 366 night_camp, 368 snow_return, 370 piano_lamp
VII 2 decision, 4 kandyba_cottage, 8 doctor_infant, 16 radiance, 24 vision
VIII 1 kiev_hall, 8 maxim_back, 18 beggars_music, 24 maxim_tears
"""


def row_of(part, par):
    return next(r["id"] for r in rows if r["part"] == part and r["paragraph"] >= par)


scenes = []
for ln in SC.strip().split("\n"):
    part, rest = ln.split(" ", 1)
    for item in rest.split(","):
        par, art = item.split()
        scenes.append({"id": row_of(part, int(par)), "art": art})
assert [s["id"] for s in scenes] == sorted(set(s["id"] for s in scenes)), "two scenes start on the same row, or out of order"
used = sorted({s["art"] for s in scenes} | set(ART.values()))

FIG = [("I", 36, "library", "Uncle Maxim among his books", "Дядя Максим среди книг"),
       ("I", 60, "spring_window", "The first sounds of spring", "Первые звуки весны"),
       ("II", 27, "willow_pipe", "Iokhim chooses a willow stem", "Иохим выбирает вербу для дудки"),
       ("II", 48, "playing", "The piano from the city", "Венское фортепиано"),
       ("II", 102, "cossacks", "“On the hill the reapers reap”", "«Ой, там на горі, тай женці жнуть»"),
       ("III", 16, "girl_hillock", "A girl on the hillock", "Девочка на холме"),
       ("III", 65, "touch_face", "He comes to know her face", "Он узнаёт её лицо"),
       ("IV", 49, "meteor", "The falling star", "Упавшая звезда"),
       ("V", 21, "evening_garden", "An evening in the garden", "Вечер в саду"),
       ("V", 91, "old_mill", "The old mill at night", "Старая мельница ночью"),
       ("V", 154, "piano_lamp", "Pyotr at the piano", "Пётр за фортепиано"),
       ("VI", 23, "old_grave", "The grave of the blind bandura player", "Могила слепого бандуриста"),
       ("VI", 94, "wall_verse", "The verse cut in the wall", "Стих на стене колокольни"),
       ("VI", 192, "winter_mill", "Winter by the mill", "Зима у мельницы"),
       ("VI", 295, "blind_beggars", "The blind beggars by the pillar", "Слепые нищие у столба"),
       ("VI", 350, "three_blind", "On the road with the blind", "В дороге со слепцами"),
       ("VII", 4, "kandyba_cottage", "At Fyodor Kandyba’s cottage", "У хаты Фёдора Кандыбы"),
       ("VIII", 18, "beggars_music", "The song of the blind", "Песня слепых")]
figures = [{"part": p, "after": sum(1 for x in ru[p][:par] if not x.startswith("§")), "art": a, "caption": c, "caption_ru": cr} for p, par, a, c, cr in FIG]


def focus_of(name):
    """up to three points of interest: the figures (or large faces) of the picture"""
    s = open(f"art/{name}.svg", encoding="utf-8").read()
    pts = []
    for m in re.finditer(r'<g transform="translate\((-?[\d.]+) (-?[\d.]+)\) scale\((-?[\d.]+) ([\d.]+)\)">', s):       # people
        x, y, k = float(m[1]), float(m[2]), float(m[4])
        pts.append((k, x / 1600, (y - 130 * k) / 900))
    for m in re.finditer(r'<g transform="translate\((-?[\d.]+) (-?[\d.]+)\) scale\(([\d.]+)\) rotate\(-?[\d.]+\)">', s):        # large faces
        pts.append((float(m[3]) * 5, float(m[1]) / 1600, float(m[2]) / 900))
    pick = []
    for _, x, y in sorted(pts, key=lambda p: -p[0]):
        x, y = min(.85, max(.15, x)), min(.82, max(.25, y))
        if all(abs(x - q[0]) > .14 for q in pick):
            pick.append([round(x, 2), round(y, 2)])
        if len(pick) == 3:
            break
    for d in ([0.3, 0.5], [0.7, 0.55], [0.5, 0.65]):
        if len(pick) < 3:
            pick.append(d)
    return pick


alt = {
    "birth": "A candle-lit bedroom at midnight: the young mother asleep, the midwife holding the new-born", "cradle": "A mother bends over a cradle by a bright window with beeches outside",
    "doctor": "A doctor with a candle examines the child's eyes", "contracts": "Young Maxim among the booths of the Kiev fair", "battle": "A battlefield in smoke: Maxim falls beside his horse",
    "library": "Uncle Maxim, grey and one-legged, smokes among his books, his crutches beside him", "needlework": "The mother at her embroidery while Maxim talks to her",
    "fingers_face": "The little blind boy feels his mother's face with his fingers", "wall_fly": "The boy reaches towards a fly buzzing on the wall", "spring_window": "Icicles drip outside a sunny window; the mother and the boy stand by it",
    "hillock_climb": "The mother leads the boy up a green hillock above the river, Maxim following on crutches", "flood_panorama": "The spring flood with the last ice floes, black fields and thatched huts; three figures on the hill",
    "faint": "The boy lies in a faint on the grass under a dazzling sun", "books_lamp": "Maxim studying heaps of books by lamplight", "stork_porch": "The boy spreads his arms to show the size of a stork on its pole",
    "crag": "The boy on a high bank clinging to his mother as pebbles fall into the river", "yard_stick": "The thin boy crosses the yard, tapping with a stick", "night_window": "The boy in bed listens to a pipe from the stable on a moonlit night",
    "garden_pipe": "The mother stops in the night garden to listen to the pipe", "tavern": "Iokhim plays the fiddle at a village dance", "willow_pipe": "Iokhim on the river bank cuts a pipe by a willow and water-lilies",
    "stable_moon": "The boy finds Iokhim and his pipe in the moonlit stable", "boarding_piano": "A stern music mistress stands over a schoolgirl at the piano", "piano_cart": "Men unload a piano from a cart in the yard",
    "playing": "The mother plays the piano; Maxim and the boy listen", "window_evening": "The mother at the window listens to the pipe from the stable", "carried": "Iokhim carries the boy through the night garden to the lit window",
    "child_keys": "The boy touches the piano keys alone while his mother watches", "stable_maxim": "Maxim on crutches speaks to Iokhim in the stable", "song_hay": "Iokhim sings lying on his bench while the boy and Maxim sit on the hay",
    "cossacks": "The song as a picture: reapers on a hill and Cossack horsemen passing below at sunset", "khvedko": "The boy feels the face of an old Cossack who weeps",
    "horse_ride": "The boy rides a quiet white horse beside Iokhim", "steppe_pipe": "The boy plays his pipe alone in the evening steppe", "boys_garden": "Village boys play while the blind boy stands apart, listening",
    "yaskulsky_cottage": "The old Yaskulskys in their small clean cottage with icons and bunches of herbs", "evelina_doll": "Little Evelina with her fair plait walks among flowers with a doll",
    "girl_hillock": "A girl stops below the hillock where the boy plays his pipe at sunset", "touch_face": "The boy touches the startled girl's face", "sunset_two": "Two children sit together on the hillock as the sun goes down",
    "iokhim_calls": "Iokhim calls the children from the ridge at dusk", "yard_handshake": "Evelina gives her hand to Uncle Maxim in the yard", "yaskulsky_speech": "Pan Yaskulsky holds forth with his hand on his daughter's shoulder",
    "storm_cloud": "Evelina describes a great storm cloud to the boy", "swan_pond": "The two children sit quietly by a pond with a swan", "morning_dream": "The boy runs to his mother in the morning to tell his dream",
    "stork_piano": "The boy strokes a young stork while his mother strikes a note and Maxim stops in the doorway", "closed_piano": "Brother and sister sit gravely by the closed piano",
    "bright_window": "The boy turns his face to a bright window he cannot see", "kurgan": "The boy alone on an ancient mound in the windy steppe", "meteor": "A falling star over the terrace where the families sit",
    "old_estate": "The old house years later among dark beeches", "britzka": "The Stavruchenkos arrive in their carriage", "evening_garden": "The young people talk in the evening garden; Pyotr sits apart at a window",
    "pyotr_portrait": "Pyotr, pale, with large unmoving eyes, in the dusk", "beech_alley": "Pyotr alone in an alley of beeches; through a window his mother and Evelina", "smoke_room": "Evelina and Maxim, wreathed in pipe smoke",
    "night_bench": "Evelina comes upon Maxim and Anna Mikhailovna on a bench at night", "old_mill": "Pyotr by the old mill at night", "bandurist": "Pyotr imagines himself a blind bandura player singing to the village",
    "mill_hands": "Pyotr and Evelina by the dam at night", "embrace": "Pyotr and Evelina close together by the moonlit pond", "lamp_room": "Pyotr and Evelina come in from the terrace into the lamp-lit room",
    "piano_lamp": "Pyotr at the open piano by lamplight", "fingers_music": "Fingers reading music in raised print", "table_debate": "Old Stavruchenko argues with Maxim across the table",
    "music_vision": "Wind, forest and waves rise out of the piano", "hand_on_keys": "Evelina presses Pyotr's hand on the keys", "morning_bed": "Pyotr lies awake as the morning comes in from the garden",
    "mill_morning": "Pyotr by the mill on a bright morning", "autumn_steppe": "The family carriage crosses the autumn steppe", "riders": "Riders and the carriage approach an old monastery",
    "wattle_fence": "Pyotr on horseback stops to listen by a wattle fence", "old_grave": "The family round a sunken gravestone among thistles", "reading_stone": "Pyotr reads the carved letters with his fingers",
    "monastery_gate": "The party at the monastery gates in the low sun", "novice": "A thin blind bell-ringer unlocks the tower among children", "dark_stair": "On the dark tower stair Yegor holds a banknote to his cheek",
    "wall_verse": "Fingers on a verse cut into the tower wall, Yegor beside", "belfry_view": "The view from the belfry at sunset with a cloud in the east", "two_blind": "Two blind young men stand in the same pose in the arches of the belfry",
    "small_bells": "Yegor plays two small bright bells", "roman": "Broad, pock-marked Roman comes out to calm Yegor", "ride_home": "The carriage drives home in the dusk",
    "family_evening": "Pyotr broods at the piano while the others sit silent", "maxim_comfort": "Maxim comforts Evelina by the window", "snow_estate": "The house under deep snow",
    "winter_mill": "Pyotr walks to the dark water by the mill in winter", "sunbeam": "A beam of winter sun creeps towards the sleeping Pyotr as his mother watches", "moon_yard": "Pyotr alone in the snowy yard turns his face to the moon",
    "colour_talk": "Maxim explains the colours to Pyotr by the fire", "piano_peal": "Pyotr imitates a peal of bells on the piano", "late_autumn": "Red fruit on black earth and the first snow",
    "outburst": "Pyotr cries out while snow drives past the window", "pilgrim_church": "Crowds of pilgrims before the old church in early spring", "blind_beggars": "Three blind beggars with wooden bowls sit by a stone pillar",
    "maxim_blaze": "Maxim turns on Pyotr beside the beggars", "alms": "Pyotr puts money into a beggar's bowl", "sickroom": "Pyotr lies ill while his mother and Evelina tend him", "convalescent": "Maxim sits by the convalescent",
    "piano_dusk": "Pyotr starts up from the piano at dusk", "july_dawn": "At dawn two blind wanderers pass the family carriage", "three_blind": "Pyotr walks the road behind two blind singers",
    "coin_road": "A coin lies at the old man's feet as Maxim drives away", "fair_band": "The little band of blind musicians plays at a fair", "night_camp": "A night camp in the steppe by a fire and ox-carts",
    "snow_return": "Pyotr comes home through the snow with two blind companions", "decision": "Evelina announces her decision to her old parents", "kandyba_cottage": "Pyotr sits with Fyodor Kandyba and his kobza by a new cottage",
    "doctor_infant": "A doctor examines the infant's eyes in a shaft of daylight", "radiance": "Pyotr's face lit as sound turns into light", "vision": "A vision of sun, river, road and the line of blind singers",
    "kiev_hall": "Evelina leads the young musician onto the platform of a crowded hall in Kiev", "maxim_back": "Grey Maxim on crutches enters at the back of the hall", "beggars_music": "As Pyotr plays, the blind beggars seem to rise from the music",
    "maxim_tears": "Old Maxim bows his head and weeps"}

FX = {n: "snow" for n in ("snow_estate", "winter_mill", "snow_return", "late_autumn")}
FX.update({n: "leaves" for n in ("riders", "wattle_fence", "old_grave", "monastery_gate", "kandyba_cottage")})
FX.update({n: "flicker" for n in ("birth", "doctor", "books_lamp", "yaskulsky_cottage", "tavern", "song_hay", "lamp_room", "piano_lamp", "table_debate", "family_evening",
                                  "colour_talk", "night_camp", "decision", "kiev_hall", "maxim_back", "beggars_music", "maxim_tears")})

# chapters inside an episode: [part, paragraph (a spoken one), title]
EPISODES = [
    {"title": "Born in the Dark", "from_part": "I", "to_part": "I", "thumb_art": "fingers_face",
     "blurb": "A child is born blind into a quiet country house in the south-west of the Empire. His mother, and an old soldier of Garibaldi with one leg, set about teaching him a world he will never see.",
     "chapters": [["I", 2, "A child is born"], ["I", 31, "Uncle Maxim"], ["I", 53, "Hands and hearing"], ["I", 60, "The first spring"], ["I", 83, "The stork"]]},
    {"title": "Iokhim's Pipe", "from_part": "II", "to_part": "II", "thumb_art": "stable_moon",
     "blurb": "From the stable at night comes the sound of a willow pipe, and the boy goes to find it. His mother, jealous, sends to the city for a piano.",
     "chapters": [["II", 3, "Fear of the unknown"], ["II", 21, "The pipe in the stable"], ["II", 38, "The piano"], ["II", 84, "The old songs"]]},
    {"title": "Evelina", "from_part": "III", "to_part": "IV", "thumb_art": "touch_face",
     "blurb": "A little girl from the neighbouring farm hears him playing on the hillock. Chapters three and four: a friendship, a stork, the colours he cannot imagine, and a falling star.",
     "chapters": [["III", 2, "Riding and the steppe"], ["III", 12, "The girl on the hillock"], ["III", 134, "A new friend"], ["IV", 2, "Questions of light"], ["IV", 49, "The falling star"]]},
    {"title": "By the Old Mill", "from_part": "V", "to_part": "V", "thumb_art": "embrace",
     "blurb": "Years pass. Young guests bring talk of a wide and busy world, and Pyotr feels how little room there is in it for him. By the old mill at night he and Evelina find their answer.",
     "chapters": [["V", 3, "Years later"], ["V", 11, "The visitors"], ["V", 53, "A hard talk"], ["V", 91, "By the mill"], ["V", 148, "At the piano"]]},
    {"title": "The Bell-Tower", "from_part": "VI", "to_part": "VI", "to_paragraph": 227, "thumb_art": "two_blind",
     "blurb": "A journey to an old monastery, a blind bandura player's grave, and in the bell-tower a blind ringer whose bitterness Pyotr recognises as his own. Then a long dark winter.",
     "chapters": [["VI", 2, "Morning and the road"], ["VI", 23, "The old grave"], ["VI", 65, "The bell-ringers"], ["VI", 153, "After the tower"], ["VI", 190, "Winter"]]},
    {"title": "The Road of the Blind", "from_part": "VI", "from_paragraph": 228, "to_part": "VIII", "thumb_art": "beggars_music",
     "blurb": "Maxim tries to explain colour; the blind beggars sing at the church wall; Pyotr takes to the road. Then a wedding, a son, and the evening in Kiev when the blind musician first plays to a crowd.",
     "chapters": [["VI", 228, "The colours"], ["VI", 289, "The beggars"], ["VI", 348, "On the road"], ["VII", 2, "The son"], ["VIII", 1, "The debut"]]},
]

B = {
    "slug": "the-blind-musician", "prefix": P, "lang": "en", "title": "The Blind Musician", "author": "Vladimir Korolenko", "author_ru": "Владимир Короленко", "year": 1886,
    "title_original": "Слепой музыкант",
    "publication_note": "first published in the newspaper «Русские ведомости», 1886; revised in «Русская мысль» the same year; enlarged for the sixth edition, 1898",
    "source_note": "Text from ru.wikisource.org, after V. G. Korolenko, Complete Works (St Petersburg: A. F. Marx, 1914), in modern spelling.",
    "translated_from": "the Russian original",
    "parts": PARTS, "names": NAMES, "art": ART, "art_alt": {n: alt[n] for n in used + [f["art"] for f in figures]},
    "figures": figures, "scenes": scenes, "focus": {**{n: focus_of(n) for n in sorted(set(used) | {f["art"] for f in figures})},
        # two close faces: keep both inside the square thumbnail crop
        "fingers_face": [[0.43, 0.47]] + focus_of("fingers_face")[1:], "touch_face": [[0.43, 0.53]] + focus_of("touch_face")[1:]},
    "fx": FX, "episodes": EPISODES,
    "glossary": [
        ["South-Western country", "the south-western provinces of the Russian Empire, now part of Ukraine, where the story is set."],
        ["the Contracts", "the once famous winter fair in Kiev (author’s note)."],
        ["stork on a wheel", "in Ukraine and Poland tall poles with old cart-wheels on top are set up for storks to build on (author’s note)."],
        ["pyka", "a mocking Ukrainian word for a face (author’s note)."],
        ["leaseholder", "in the South-Western country estates were often leased: the leaseholder paid the owner a fixed sum and managed the land for his own profit (author’s note)."],
        ["Candlemas taper", "a wax candle lit during great storms, and put into the hands of the dying (author’s note)."],
        ["Sadyk Pasha", "Czajkowski, a Ukrainian romantic who dreamed of organising the Cossacks in Turkey as an independent force (author’s note)."],
        ["Garibaldi", "the Italian general whose volunteers fought for the unification of Italy."],
        ["Pan, Pani", "the Polish and Ukrainian forms of Mr and Mrs, used for the gentry."],
        ["bandura, kobza", "Ukrainian stringed instruments of the lute family, played by wandering, often blind, singers."],
        ["kurgan", "an ancient burial mound of the steppe."],
        ["verst", "a Russian measure of distance, a little over a kilometre."],
    ],
    "thumb_art": "pyotr_portrait", "thumb_position": "50% 50%", "thumb_sub": "A NOVELLA<br>FULL-CAST AUDIOBOOK", "cover_bg": ["#0b1030", "#4a2e58"],
    "summary": "A boy born blind in a Ukrainian country house learns the world through sound: a stableman’s willow pipe, his mother’s piano, a neighbour’s daughter. Korolenko’s best-loved story is about the longing for a light one has never seen, and about the way out of one’s own sorrow.",
    "site_description": "Pyotr is born blind into a quiet landowner’s family in the south-west of the Russian Empire. His uncle Maxim, who left a leg on an Italian battlefield, resolves that the boy shall not grow up a helpless invalid. Pyotr learns the world by ear: the flood in spring, the willow pipe of the groom Iokhim, the piano, the voice of the girl Evelina. But as he grows, the longing for a light he has never seen grows with him, until he meets other blind men and learns whose sorrow is greater than his own. Vladimir Korolenko’s “study”, first printed in 1886.",
    "tags": ["Korolenko", "Vladimir Korolenko", "The Blind Musician", "audiobook", "full cast audiobook", "novella", "classic literature", "Russian literature", "Ukraine", "music", "public domain", "English audiobook"],
    "hashtags": "#Korolenko #audiobook #classicliterature #russianliterature #publicdomain",
    "playlist": "PLVuswr3XMg9E",
    "ru": {"title": "Слепой музыкант", "author": "Владимир Короленко", "names": RU_NAMES,
           "note": "Этюд. Издание для чтения с оригинальными иллюстрациями.",
           "source_note": "Текст с ru.wikisource.org, по изданию: В. Г. Короленко, Полное собрание сочинений (СПб.: Т-во А. Ф. Маркс, 1914), в современной орфографии.",
           "contents": "Содержание", "back": "О тексте",
           "small": "Текст повести находится в общественном достоянии. Названия глав и иллюстрации сделаны для этого издания. Набрано шрифтом Lora (SIL Open Font License).",
           "description": "Мальчик, родившийся слепым, узнаёт мир через звуки: дудку конюха Иохима, фортепиано матери, голос соседской девочки Эвелины. Самая известная повесть Короленко о тяге к свету, которого человек никогда не видел, и о выходе из своего горя к чужому.",
           "thumb_sub": "ПОВЕСТЬ<br>АУДИОКНИГА ПО РОЛЯМ",
           "hashtags": "#Короленко #аудиокнига #русскаяклассика #общественноедостояние",
           "tags": ["Короленко", "Слепой музыкант", "аудиокнига", "аудиокнига на русском", "русская классика", "повесть", "читаем вслух"]},
}
json.dump(B, open("book.json", "w", encoding="utf-8"), ensure_ascii=False, indent=2)

# ---- checks: scene lengths and episode lengths, estimated at 175 words a minute (what Kokoro has given for earlier books)
words = {r["id"]: len(r["text"].split()) for r in rows}
starts = [s["id"] for s in scenes] + [len(rows) + 1]
lens = [sum(words[i] for i in range(a, b)) / 175 for a, b in zip(starts, starts[1:])]
print(len(scenes), "scenes,", len({s["art"] for s in scenes}), "different pictures,", len(figures), "PDF figures; minutes per scene: mean %.1f, max %.1f" % (sum(lens) / len(lens), max(lens)))
print("long scenes:", [(scenes[i]["art"], round(x, 1)) for i, x in enumerate(lens) if x > 4])


def first(part, par=None):
    return next(r["id"] for r in rows if r["part"] == part and (par is None or r["paragraph"] == par))


cuts = [first(e["from_part"], e.get("from_paragraph")) for e in EPISODES] + [len(rows) + 1]
for i, e in enumerate(EPISODES):
    w = sum(words[k] for k in range(cuts[i], cuts[i + 1]))
    for c in e["chapters"]:
        first(c[0], c[1])
    assert i == 0 or cuts[i] in [s["id"] for s in scenes], "an episode must start on a scene"
    t = f"The Blind Musician, Part {i + 1} of {len(EPISODES)}: {e['title']} | Korolenko | Audiobook (English)"
    assert len(t) <= 100, t
    print(f"EP{i + 1} {e['title']}: {w} words, about {w / 175:.0f} min (at 150 wpm {w / 150:.0f})")
