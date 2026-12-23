#!/usr/bin/env python3
"""Writes book.json. Scene starts come from scenes.json and the row table (build_inputs.py); picture names from make_art.py."""
import json
from make_art import NAMES

K = ["I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX"]
EN = ["The Village in the Ravine", "The Matchmaking", "The Wedding", "Anisim’s Farewell", "The Pilgrimage", "The False Roubles", "The Keys", "The Night Road", "Three Years On"]
RU = ["Село в овраге", "Сватовство", "Свадьба", "Прощание Анисима", "Богомолье", "Фальшивые рубли", "Ключи", "Ночная дорога", "Три года спустя"]

ALT = {
    "01_ukleyevo_ravine": "Two travellers on the highway look down toward the hollow where only a belfry and factory chimneys show above the fields",
    "02_tsybukin_house": "The two-storey stone house of old Tsybukin opposite the white church, with the factory chimneys smoking behind and the old man standing in the street",
    "03_varvara_alms": "Varvara in the doorway of the house gives alms to a beggar woman, an old man and a wanderer waiting in the yard, geraniums in the windows",
    "04_morning_droshky": "Early morning: old Tsybukin in a big cap in the racing droshky behind a black stallion, his wife and daughter-in-law watching from the house",
    "05_khryminy_joyride": "At dusk the mill-owners’ sons race a pair of horses through the village while Aksinya strolls in starched skirts with a parasol, a moon rising",
    "06_anisim_letters": "In the parlour old Tsybukin reads aloud a long letter from his son while Varvara listens by the samovar",
    "07_anisim_sleigh": "Sleet and slush on the road: a horse draws a sleigh with Anisim to the house, where his father and stepmother watch from the window",
    "08_bride_viewing": "The viewing of the bride: Lipa in a new pink dress with a scarlet ribbon stands by the door, the old man and Anisim sit at the table, her frightened mother peeks from the kitchen",
    "09_dressmakers": "Two dressmaker sisters sit on a little mound in the fields with bundles of candles and sardines and weep",
    "10_samorodov_talk": "Anisim in shiny galoshes and a red cord for a tie tells his stories at the table, new silver coins shining before his father and stepmother",
    "11_wedding_morning": "The wedding morning: tables laden with fish and hams in the yard, the old man whetting knives, Aksinya running about and a horse with ribbons at the gate",
    "12_church_wedding": "In the packed church the priest marries Anisim in a black frock coat and dazed Lipa in pink, candles and a chandelier burning before the icon wall",
    "13_wedding_feast": "The wedding dinner: a long table full of guests while tall, thin Yelizarov raises his glass",
    "13b_samorodov_toast": "Anisim, drunk, raises a glass to the aunt across the table while Lipa sits beside him turned to stone",
    "14_wedding_dance": "The evening dance: Aksinya in green whirls with her train, a Khrymin holds a bottle in each hand, the deaf Stepan cracks nuts",
    "15_varvara_unbelief": "Varvara in her room of icon lamps knits a red stocking while Anisim stands before her and says he does not believe",
    "15b_anisim_bows": "Anisim bows down to the floor at Varvara’s feet in farewell, she sits startled among the icon lamps",
    "16_leaving_ukleyevo": "A white horse draws the carriage with the old man and Anisim up out of the ravine, the village, the church and the herd far below",
    "17_lipa_stairs": "Barefoot Lipa, sleeves rolled, scrubs the porch steps and sings, an old workman and the old man watching",
    "18_pilgrims_road": "In the evening light Yelizarov and Lipa walk home from the pilgrimage along the road, Praskovya far behind",
    "19_grove_rest": "In a young aspen grove at sunset they rest by a boundary post, girls’ voices in the trees",
    "20_ravine_view": "From the hill above the village on a sultry evening: the church and mills in the hollow, rye in stooks, the fair crowd, a boy blowing a toy trumpet and distant thunder",
    "20b_crutch_tells": "Yelizarov, tall and white-bearded, tells his story on the grass while Lipa and her mother put on their shoes, the village below",
    "21_fog_hill": "Lipa and Praskovya sit on the hill above a sea of white fog in the ravine, with lights and the cross of the belfry showing through",
    "22_tea_at_the_gate": "Night in the yard: old Tsybukin and Aksinya at tea by the lamp under the birch, hired mowers sitting in the dark at the gate",
    "24_shed_moon": "Moonlight in the shed: Lipa and her mother lie by the sleigh, Aksinya lies by the door, the old man in white stands in the doorway",
    "25_prison_shadow": "The house has darkened and the roof has rusted; old Tsybukin, grey and unkempt, stands in the yard, and in a roundel a barred window of the prison",
    "26_baby_nikifor": "In the warm room Lipa bows to the baby in his cradle and greets him as grown-up Nikifor Anisimych, Varvara looking on",
    "27_cart_with_news": "A cart rattles by full of peasants, the old workman has jumped down to tell the news, Aksinya comes from the shop with a bottle and a funnel",
    "28_old_man_fears": "Night by the lamp: the old man sits bent over the false roubles and tells his troubles to Varvara",
    "29_keys_thrown": "Aksinya, red-faced, flings a bunch of keys at the feet of the old man and Varvara at their tea under the birch, a crowd gathering at the gate",
    "30_steam_and_shadow": "The kitchen from the yard: steam pouring from the window and door, two shadows standing still behind it, the deaf Stepan with washing in his arms",
    "31_hospital_pond": "At sunset the hospital windows blaze on the hill; below by the pond a woman with a horse that will not drink, a boy washing boots, and Lipa sitting alone",
    "32_night_field": "Under a half-moon and stars Lipa walks fast along the field road with her bundle, her kerchief lost behind her",
    "33_carters_fire": "By the road at night two carts and a dying fire: the old carter lights his face with an ember to look at Lipa, tall Vavila and a dog beside him",
    "34_cart_under_stars": "Two carts roll along the night road under the stars, Lipa and the old carter on one, Vavila ahead",
    "35_funeral_table": "The funeral meal: the guests and the priest with a salted mushroom on his fork, Lipa waiting at table in black",
    "36_aksinya_works": "Three years on: Aksinya in her carriage with a parasol, a naive smile, the brick works and the women carrying bricks",
    "36b_old_man_fur_coat": "In an autumn village the old man walks alone in his fur coat with the collar turned up",
    "37_church_gate_bench": "On the bench by the church gates Yelizarov, the toothless watchman Yakov and old Tsybukin in his fur coat talk at sunset",
    "38_brick_girls_road": "The women, their faces red with brick dust, come singing home, Lipa in front looking up at the sky; the old man meets them and Lipa gives him a piece of pie",
}
D = [[0.5, 0.55], [0.3, 0.62], [0.72, 0.6]]
FOCUS = {n: D for n in ALT}
FOCUS.update({
    "01_ukleyevo_ravine": [[0.32, 0.5], [0.76, 0.42], [0.55, 0.7]], "02_tsybukin_house": [[0.45, 0.58], [0.85, 0.6], [0.25, 0.55]], "03_varvara_alms": [[0.25, 0.55], [0.7, 0.8], [0.4, 0.7]],
    "04_morning_droshky": [[0.78, 0.65], [0.15, 0.7], [0.55, 0.7]], "08_bride_viewing": [[0.83, 0.65], [0.42, 0.72], [0.62, 0.68]], "09_dressmakers": [[0.38, 0.7], [0.55, 0.7], [0.8, 0.35]],
    "12_church_wedding": [[0.5, 0.65], [0.5, 0.2], [0.82, 0.75]], "13_wedding_feast": [[0.52, 0.5], [0.2, 0.7], [0.8, 0.65]], "14_wedding_dance": [[0.5, 0.65], [0.2, 0.6], [0.78, 0.7]],
    "16_leaving_ukleyevo": [[0.78, 0.7], [0.2, 0.75], [0.5, 0.7]], "17_lipa_stairs": [[0.27, 0.7], [0.7, 0.8], [0.4, 0.4]], "18_pilgrims_road": [[0.5, 0.7], [0.2, 0.8], [0.7, 0.55]],
    "20_ravine_view": [[0.5, 0.62], [0.85, 0.85], [0.1, 0.3]], "21_fog_hill": [[0.3, 0.8], [0.5, 0.6], [0.85, 0.65]], "22_tea_at_the_gate": [[0.4, 0.68], [0.85, 0.75], [0.6, 0.45]],
    "24_shed_moon": [[0.7, 0.45], [0.35, 0.9], [0.75, 0.9]], "26_baby_nikifor": [[0.48, 0.8], [0.72, 0.6], [0.28, 0.7]], "30_steam_and_shadow": [[0.5, 0.45], [0.72, 0.65], [0.9, 0.8]],
    "31_hospital_pond": [[0.35, 0.5], [0.75, 0.75], [0.62, 0.9]], "32_night_field": [[0.5, 0.72], [0.82, 0.2], [0.15, 0.62]], "33_carters_fire": [[0.58, 0.72], [0.22, 0.72], [0.82, 0.75]],
    "34_cart_under_stars": [[0.6, 0.72], [0.82, 0.2], [0.2, 0.75]], "35_funeral_table": [[0.52, 0.65], [0.7, 0.8], [0.2, 0.65]], "36_aksinya_works": [[0.4, 0.7], [0.75, 0.75], [0.2, 0.6]],
    "37_church_gate_bench": [[0.42, 0.7], [0.75, 0.3], [0.2, 0.75]], "38_brick_girls_road": [[0.25, 0.75], [0.6, 0.72], [0.88, 0.75]],
})
FX = {n: "flicker" for n in ("06_anisim_letters", "08_bride_viewing", "10_samorodov_talk", "12_church_wedding", "13_wedding_feast", "13b_samorodov_toast", "14_wedding_dance", "15_varvara_unbelief",
                             "15b_anisim_bows", "22_tea_at_the_gate", "26_baby_nikifor", "28_old_man_fears", "33_carters_fire", "35_funeral_table")}
FX.update({"07_anisim_sleigh": "snow", "36b_old_man_fur_coat": "leaves", "37_church_gate_bench": "leaves", "30_steam_and_shadow": "flicker"})

SRC_EN = ("Russian text from ru.wikisource.org (taken from the Academy edition, A. P. Chekhov, Complete Works and Letters, vol. 10, Moscow, 1986), compared word for word with az.lib.ru; "
          "one scan error was corrected (“на допил” to “не допил”) and two stray stress marks were removed. Chekhov’s chapters are numbered I-IX; their titles were made for this edition. "
          "The English translation was made for this edition, paragraph for paragraph.")
SRC_RU = ("Текст из русской Викитеки (по изданию: А. П. Чехов, Полное собрание сочинений и писем, т. 10, М., 1986), сверенный слово в слово с az.lib.ru; исправлена одна ошибка сканирования "
          "(«на допил» на «не допил») и убраны два лишних знака ударения. Главы у Чехова пронумерованы I-IX; названия глав сделаны для этого издания. "
          "Перевод на английский сделан для этого издания, абзац за абзацем.")

rows = json.load(open("In_the_Ravine_voice_script.json"))
byid = {r["id"]: r for r in rows}
scenes = json.load(open("scenes.json"))
first_para = {s["art"]: (byid[s["id"]]["part"], byid[s["id"]]["paragraph"]) for s in scenes}


def fig(art, cap, cap_ru):
    part, p = first_para[art]
    return {"part": part, "after": max(1, p - 1), "art": art, "caption": cap, "caption_ru": cap_ru}


ART = {"I": "01_ukleyevo_ravine", "II": "08_bride_viewing", "III": "12_church_wedding", "IV": "16_leaving_ukleyevo", "V": "20_ravine_view", "VI": "26_baby_nikifor", "VII": "29_keys_thrown",
       "VIII": "32_night_field", "IX": "37_church_gate_bench"}
FIGS = [fig("04_morning_droshky", "The racing droshky", "Беговые дрожки"), fig("06_anisim_letters", "Anisim’s letters", "Письма Анисима"), fig("10_samorodov_talk", "Samorodov and the shirt", "Самородов и рубаха"),
        fig("13_wedding_feast", "The wedding dinner", "Свадебный обед"), fig("14_wedding_dance", "Aksinya dances", "Аксинья пляшет"), fig("17_lipa_stairs", "Lipa and the lark", "Липа и жаворонок"),
        fig("22_tea_at_the_gate", "Tea at the gate", "Чай у ворот"), fig("24_shed_moon", "The shed in the moonlight", "Сарай при луне"), fig("28_old_man_fears", "The false roubles", "Фальшивые рубли"),
        fig("33_carters_fire", "The fire by the road", "Костёр у дороги"), fig("35_funeral_table", "After the funeral", "После похорон"), fig("38_brick_girls_road", "Coming home from the brick works", "С кирпичного завода")]
FIGS = [f for f in FIGS if f["art"] not in ART.values()]

B = {
    "slug": "in-the-ravine",
    "prefix": "In_the_Ravine",
    "lang": "en",
    "title": "In the Ravine",
    "author": "Anton Chekhov",
    "author_ru": "Антон Чехов",
    "year": 1900,
    "title_original": "В овраге",
    "publication_note": "written in November-December 1899 and first published in 1900 in the magazine «Жизнь»; Chekhov’s last great story of village life",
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
        ["sexton", "the parish clerk (dyachok) who read and sang in church; his greed for caviar is all the village is remembered for."],
        ["calico mills", "factories that printed patterns on cotton cloth; the village lives off them, and from them comes its smell of acid and refuse."],
        ["Khlysty", "a secret Russian religious sect; the two dressmakers who sew for the wedding belong to it."],
        ["district office, elder, clerk", "the volost, the lowest unit of peasant administration: the elder (starshina) and the clerk (pisar) run it and, in the story, cheat everyone who comes."],
        ["verst", "an old Russian measure of distance, about a kilometre."],
        ["desyatina", "an old measure of land, about 1.1 hectares; Butyokino, the land at the centre of the quarrel, is forty of them."],
        ["droshky, tarantass", "light open carriages; the old man’s racing droshky and his tarantass are the signs of his standing."],
        ["Krasnaya Gorka", "“Red Hill”, the Sunday after Easter week, the traditional time for weddings."],
        ["Thomas week", "the week after Easter Sunday; Anisim brings his gift of new coins then."],
        ["an eighth of tea", "the old measure of a trader, one eighth of a pound, about fifty grams."],
        ["“God will provide!”", "the usual curt answer to a beggar, meaning: go away, God may give you something, I won’t."],
        ["Personal Honorary Citizen", "a civil rank, below the nobility, given to educated men of humble birth; Samorodov, Anisim’s friend, claims it."],
        ["Mukhtar", "a nickname, a Muslim name; Anisim gives it to Samorodov for his dark looks."],
        ["bittern", "a marsh bird whose deep, hollow booming at night sounds like a cow lowing."],
        ["requiem", "the short memorial service (panikhida) for the dead, held in the morning and evening before a funeral."]],
    "thumb_art": "12_church_wedding",
    "thumb_position": "50% 60%",
    "thumb_sub": "A STORY<br>FULL-CAST AUDIOBOOK",
    "cover_bg": ["#1a1830", "#0e1018"],
    "summary": "A village in a ravine, a rich family that cheats its neighbours, a gentle girl married into it, and what greed does to the people around it. Chekhov’s quiet, devastating story of 1900.",
    "site_description": "The village of Ukleyevo lies in a ravine, famous for nothing but a sexton who once ate all the caviar at a funeral. Its richest man, old Tsybukin, trades in vodka and rotten meat and gives his elder son Anisim, a detective in the town, a bride: Lipa, a poor and trusting girl. But the son brings home false coins, his younger brother’s wife Aksinya wants everything for herself, and a young mother’s patience is tested to the limit. In nine short chapters Chekhov sets the cruelty of money beside the endurance of simple people, and ends on an evening road, with a mother who is still able to sing. A story of loss, so be ready: a small child dies in it.",
    "tags": ["Chekhov", "Anton Chekhov", "In the Ravine", "audiobook", "full cast audiobook", "Russian literature", "classic literature", "short story", "public domain", "English audiobook"],
    "hashtags": "#Chekhov #audiobook #classicliterature #russianliterature #shortstory #publicdomain",
    "episodes": [
        {"title": "The Wedding", "from_part": "I", "to_part": "IV", "thumb_art": "14_wedding_dance",
         "blurb": "The village of Ukleyevo in its ravine, the rich Tsybukins and their trade in everything, the bride from a poor family, and a wedding feast at which no one sees clearly what is coming.",
         "title_ru": "Свадьба",
         "blurb_ru": "Село Уклеево в овраге, богатые Цыбукины, у которых торговля всем на свете, невеста из бедной семьи и свадебный пир, на котором никто не видит, что ждёт впереди."},
        {"title": "Great Is Mother Russia", "from_part": "V", "to_part": "IX", "thumb_art": "33_carters_fire",
         "blurb": "A pilgrimage, a false coin, a prison sentence and a quarrel over land that ends in a loss no one can undo; then a night road across the fields, an old carter’s kindness, and the village as it is three years later.",
         "title_ru": "Велика матушка Россия",
         "blurb_ru": "Богомолье, фальшивая монета, приговор, ссора из-за земли, после которой уже ничего нельзя вернуть; затем ночная дорога через поля, доброта старика-возчика и село три года спустя."}],
    "ru": {
        "title": "В овраге",
        "author": "Антон Чехов",
        "names": dict(zip(K, RU)),
        "note": "Рассказ 1900 года (написан в конце 1899-го). Издание для чтения с оригинальными иллюстрациями.",
        "source_note": SRC_RU,
        "contents": "Содержание",
        "back": "О тексте",
        "small": "Текст находится в общественном достоянии. Названия глав и иллюстрации сделаны для этого издания. Набрано шрифтом Lora (SIL Open Font License).",
        "description": "Село Уклеево лежит в овраге и известно разве тем, что дьячок на похоронах съел всю икру. Самый богатый человек здесь, старик Цыбукин, торгует водкой, тухлой солониной и всем, что подвернётся, а старшему сыну Анисиму, служащему в сыскном отделении, берут в жёны бедную, доверчивую Липу. Но сын привозит домой фальшивые деньги, жена младшего сына Аксинья хочет всего для себя, и терпение молодой матери испытывается до предела. В девяти коротких главах Чехов ставит рядом жестокость денег и выносливость простых людей и заканчивает вечерней дорогой, по которой мать всё-таки идёт и поёт. Это история утраты, будьте готовы: в ней умирает маленький ребёнок.",
        "thumb_sub": "РАССКАЗ<br>АУДИОКНИГА ПО РОЛЯМ",
        "hashtags": "#Чехов #аудиокнига #русскаяклассика #рассказ #общественноедостояние",
        "tags": ["Чехов", "Антон Чехов", "В овраге", "аудиокнига", "аудиокнига на русском", "аудиокнига по ролям", "русская классика", "рассказ", "слушать книгу"],
    },
}
used = {s["art"] for s in scenes}
assert used == set(NAMES) == set(ALT) == set(FOCUS), (used ^ set(NAMES), set(ALT) ^ used)
assert set(B["art"].values()) <= used and set(FX) <= used and {f["art"] for f in B["figures"]} <= used
json.dump(B, open("book.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("book.json:", len(scenes), "scenes,", len(used), "pictures,", len(FIGS), "figures")
