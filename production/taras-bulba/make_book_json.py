#!/usr/bin/env python3
"""Writes book.json. Scene starts come from scenes.json and the row table (build_inputs.py); pictures, alt texts, focus points and effects from the art_*.py modules;
the glossary from tr/gloss_*.gloss (terms that occur in the text, minus a few too obscure to keep)."""
import glob, json, re
from make_art import NAMES, INFO

K = ["I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X", "XI", "XII"]
EN = ["The Sons Come Home", "Across the Steppe", "The Sech", "The Sech Goes to War", "The Siege of Dubno", "The Underground Way", "The Sortie", "The Parting Toast",
      "Father and Son", "The Road to Warsaw", "The Square in Warsaw", "The Last Ride"]
RU = ["Сыновья возвращаются", "Степью на Сечь", "Сечь", "Сечь идёт на войну", "Осада Дубна", "Подземный ход", "Вылазка", "Прощальный ковш",
      "Отец и сын", "Дорога на Варшаву", "Площадь в Варшаве", "Последний поход"]

NOTE_EN = "Content note: the tale contains battles, killing and executions, and it voices the ethnic and religious prejudices of its time and of its characters (against Poles, Jews and Tatars); the translation keeps them as Gogol wrote them."
NOTE_RU = "Предупреждение: в повести есть сражения, убийства и казни, а также предрассудки своего времени и своих героев (против поляков, евреев и татар); перевод сохраняет их такими, как у Гоголя."
SRC_EN = ("Russian text of the 1842 edition (Gogol’s revised text, prepared for the second volume of his Collected Works; not the shorter 1835 Mirgorod version): ru.wikisource.org "
          "(a copy of az.lib.ru, text_0040), compared word for word with az.lib.ru; fifteen obvious scan errors were corrected (restored letters and words, dashes, spaces), nothing was cut. "
          "Gogol’s chapters are numbered I-XII; their titles were made for this edition. The English translation was made for this edition, paragraph for paragraph. " + NOTE_EN)
SRC_RU = ("Текст редакции 1842 года (переработанный Гоголем текст для второго тома Сочинений, а не краткая миргородская редакция 1835 года): ru.wikisource.org "
          "(копия az.lib.ru, text_0040), сверенный слово в слово с az.lib.ru; исправлены пятнадцать очевидных ошибок распознавания (восстановлены буквы и слова, тире, пробелы), ничего не сокращено. "
          "Главы у Гоголя пронумерованы I-XII; названия глав сделаны для этого издания. Перевод на английский сделан для этого издания, абзац за абзацем. " + NOTE_RU)

ALT = {n: INFO[n][0] for n in NAMES}
FOCUS = {n: INFO[n][1] for n in NAMES}
FX = {n: INFO[n][2] for n in NAMES if INFO[n][2]}

rows = json.load(open("Taras_Bulba_voice_script.json"))
byid = {r["id"]: r for r in rows}
scenes = json.load(open("scenes.json"))
first_para = {}
for s in scenes:
    first_para.setdefault(s["art"], (byid[s["id"]]["part"], byid[s["id"]]["paragraph"]))


def fig(art, cap, cap_ru):
    part, p = first_para[art]
    return {"part": part, "after": max(1, p - 1), "art": art, "caption": cap, "caption_ru": cap_ru}


ART = {"I": "01_homecoming", "II": "14_steppe_green", "III": "19_kuren_morning", "IV": "27_rada_orator", "V": "36_dubno_camp", "VI": "45_ladys_house", "VII": "55_town_rampart_crowd",
       "VIII": "66_ladles_wagon", "IX": "71_cossacks_charge", "X": "85_yankel_uman", "XI": "93_warsaw_dawn", "XII": "103_fortress_cliff"}
FIGS = [fig("02_fistfight", "Father and son", "Отец и сын"), fig("07_mother_night", "The mother’s night", "Ночь матери"), fig("12_seminary_ostap", "The Kiev seminary", "Киевская бурса"),
        fig("16_dnieper_ferry", "The ferry over the Dnieper", "Паром через Днепр"), fig("20_sech_church_revel", "The Sech at prayer and at play", "Сечь молится и гуляет"),
        fig("23_election_crowd", "The election of the Koshevoi", "Выборы кошевого"), fig("30_jews_seized", "At the ferry", "У переправы"), fig("34_abbey_fire", "The abbey burns", "Горит монастырь"),
        fig("38_apparition_tatar_woman", "The Tatar woman", "Татарка"), fig("43_church_night", "The church at night", "Церковь ночью"), fig("47_andriy_declares", "Andriy and the lady", "Андрий и панночка"),
        fig("54_ambush_wood", "The ambush in the wood", "Засада в лесу"), fig("62_rada_pursuit", "The council", "Рада"), fig("67_ladles_toast", "The ladles", "Ковши"),
        fig("75_fallen_flower", "Kukubenko", "Кукубенко"), fig("78_taras_andriy_forest", "In the forest", "В лесу"), fig("87_cart_bricks", "The cart of bricks", "Телега с кирпичом"),
        fig("92_count_disguise", "The foreign count", "Иноземный граф"), fig("94_prison_gate", "The prison gate", "У тюрьмы"), fig("97_ostap_procession", "The procession", "Шествие"),
        fig("101_taras_farewell", "Taras and the hetman", "Тарас и гетьман"), fig("104_cossack_leap", "The leap", "Прыжок")]
FIGS = [f for f in FIGS if f["art"] not in ART.values()]

DROP = {"budzhaki", "adrianople", "shklov", "breslau", "trebizond", "gaba", "kindyak", "gerfalcon", "pereyaslav, uman, kanev and the other kurens", "polish oath", "catholic monk, priests",
        "kuren ataman", "pampushki", "halushky", "ostranitsa and gunya", "kanev", "new russia", "adam kisel", "mezhigorsky monastery", "kazna shcho"}
GLOSS = [g for g in json.load(open("/private/tmp/claude-1275727263/s/253382981052/scratchpad/tb/gloss.json")) if g[0].lower() not in DROP]

EPS = [("I", "II", "The Sons Come Home", "11_steppe_riders", "Две дюжие бурсака возвращаются к отцу, старый Бульба решает ехать с ними на Сечь, мать прощается с сыновьями, и три всадника едут степью к Запорожью.", "Сыновья едут на Сечь"),
       ("III", "IV", "The Sech", "18_sech_square", "", "Сечь"),
       ("V", "VI", "The Siege of Dubno", "36_dubno_camp", "", "Осада Дубна"),
       ("VII", "VIII", "The Sortie and the Parting", "58_sortie_melee", "", "Вылазка и прощальный ковш"),
       ("IX", "X", "Father and Son", "69_taras_comradeship", "", "Отец и сын"),
       ("XI", "XII", "Warsaw", "99_cossack_host", "", "Варшава")]
BL_EN = ["Two stout seminarians come home to their father’s farmstead; old Bulba will not leave them there a week, and with their mother’s blessing the three ride out over the steppe to the Zaporozhian Sech.",
         "On the Sech Taras finds the Cossacks idle under an oath of peace. He gets the old Koshevoi turned out, a new one elected, and by the news from Ukraine drives the whole host to war against the Poles.",
         "The Cossack army burns its way through the Polish south-west and besieges Dubno. In the night Andriy follows a Tatar woman through an underground passage into the starving town, and meets the lady he once saw in Kiev.",
         "The Cossacks learn where Andriy is, and ride out in a sortie against the Poles. Then the Tatars fall on the empty Sech, half the host divides and rides away, and Taras treats his kurens to a last toast.",
         "Under the walls of Dubno the Cossacks fight the Poles, and Taras meets his son Andriy in the wood. Wounded, he is carried home to the Sech, wakes, and goes to look for the captured Ostap.",
         "Disguised as a foreign count, Taras comes to Warsaw to see his son once more on the scaffold. The Cossack host rises, and old Taras meets the end that was prepared for him."]
BL_RU = ["Два дюжих бурсака возвращаются на хутор к отцу; старый Бульба не даёт им прогостить и недели, и с материнским благословением трое едут степью на Запорожскую Сечь.",
         "На Сечи Тарас застаёт козаков без дела, связанных клятвой мира. Он добивается, чтобы сменили кошевого, и вестями с Украины поднимает всё войско на ляхов.",
         "Козацкое войско выжигает польский юго-запад и осаждает Дубно. Ночью Андрий идёт за татаркой подземным ходом в голодающий город и встречает панночку, которую видел в Киеве.",
         "Козаки узнают, где Андрий, и выходят на вылазку против ляхов. Потом татары нападают на пустую Сечь, войско делится надвое, и Тарас угощает свои курени прощальным ковшом.",
         "Под стенами Дубна козаки бьются с ляхами, и Тарас встречает в лесу сына Андрия. Раненого, его увозят на Сечь; очнувшись, он идёт искать пленного Остапа.",
         "Переодетый иноземным графом, Тарас приходит в Варшаву, чтобы ещё раз увидеть сына на помосте. Поднимается козацкое войско, и старого Тараса настигает уготованный ему конец."]
episodes = []
for (a, b, t, art, _, tru), be, br in zip(EPS, BL_EN, BL_RU):
    episodes.append({"title": t, "from_part": a, "to_part": b, "thumb_art": art, "blurb": be, "title_ru": tru, "blurb_ru": br})

B = {
    "slug": "taras-bulba", "prefix": "Taras_Bulba", "lang": "en", "title": "Taras Bulba", "author": "Nikolai Gogol", "author_ru": "Николай Гоголь", "year": 1842,
    "title_original": "Тарас Бульба",
    "publication_note": "first printed in 1835 in the collection «Mirgorod»; Gogol rewrote and greatly enlarged it in 1842 for the second volume of his Collected Works, and this later text, in twelve chapters, is the one used here",
    "source_note": SRC_EN, "translated_from": "the Russian original (1842 edition)",
    "parts": K, "names": dict(zip(K, EN)), "art": ART, "figures": FIGS, "scenes": scenes, "art_alt": ALT, "focus": FOCUS, "fx": FX, "glossary": GLOSS,
    "thumb_art": "11_steppe_riders", "thumb_position": "50% 60%", "thumb_sub": "A COSSACK EPIC<br>FULL-CAST AUDIOBOOK", "cover_bg": ["#2a0f12", "#150809"],
    "summary": "Two sons come home from the Kiev seminary, and old Taras Bulba takes them to the Zaporozhian Sech to become Cossacks. A war against Poland, a love across the walls of a besieged town, a father’s terrible judgment and a last ride across the steppe: Gogol’s epic of the Cossack brotherhood.",
    "site_description": ("Two stout young seminarians ride home to their father’s farmstead in Ukraine, and old Taras Bulba, a Cossack colonel who cannot bear peace, takes them off within the week to the Zaporozhian Sech, "
                         "the free brotherhood beyond the Dnieper rapids. There the Cossacks are stirred to war against the Poles; the elder son Ostap grows into a leader of men, the younger, Andriy, is lost for the sake of a "
                         "beautiful Polish lady in the besieged town of Dubno, and the father has to decide what he owes to his faith, his comrades and his own blood. Gogol’s Cossack epic, in a new English translation of the 1842 "
                         "edition, read by a full cast. " + NOTE_EN),
    "tags": ["Gogol", "Nikolai Gogol", "Taras Bulba", "audiobook", "full cast audiobook", "Russian literature", "classic literature", "Cossacks", "historical novel", "public domain", "English audiobook"],
    "hashtags": "#Gogol #TarasBulba #audiobook #classicliterature #russianliterature #Cossacks #publicdomain",
    "episodes": episodes,
    "ru": {
        "title": "Тарас Бульба", "author": "Николай Гоголь", "names": dict(zip(K, RU)),
        "note": "Повесть, редакция 1842 года. Издание для чтения с оригинальными иллюстрациями.",
        "source_note": SRC_RU, "contents": "Содержание", "back": "О тексте",
        "small": "Текст находится в общественном достоянии. Названия глав и иллюстрации сделаны для этого издания. Набрано шрифтом Lora (SIL Open Font License).",
        "description": ("Два дюжих бурсака возвращаются на хутор к отцу, и старый козацкий полковник Тарас Бульба не выдерживает мира: через неделю он увозит сыновей на Запорожскую Сечь, "
                        "вольное братство за днепровскими порогами. Козаков поднимают на войну против ляхов; старший, Остап, становится вождём, младший, Андрий, гибнет из-за прекрасной полячки в осаждённом Дубне, "
                        "а отцу приходится решать, чем он обязан вере, товариществу и собственной крови. Козацкая эпопея Гоголя, редакция 1842 года, в исполнении полного состава. " + NOTE_RU),
        "thumb_sub": "КОЗАЦКАЯ ЭПОПЕЯ<br>АУДИОКНИГА ПО РОЛЯМ", "hashtags": "#Гоголь #ТарасБульба #аудиокнига #русскаяклассика #козаки #общественноедостояние",
        "tags": ["Гоголь", "Николай Гоголь", "Тарас Бульба", "аудиокнига", "аудиокнига на русском", "аудиокнига по ролям", "русская классика", "повесть", "козаки", "слушать книгу"],
    },
}
used = {s["art"] for s in scenes}
assert used == set(NAMES), (used ^ set(NAMES))
assert set(B["art"].values()) <= used and set(FX) <= used and {f["art"] for f in B["figures"]} <= used and {e["thumb_art"] for e in episodes} <= used
json.dump(B, open("book.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("book.json:", len(scenes), "scenes,", len(used), "pictures,", len(FIGS), "figures,", len(GLOSS), "glossary terms")
