#!/usr/bin/env python3
"""From raw/units.json (the Russian text, made by clean_source.py) and tr/NN.txt (our English, line for line: "<line number> <line>", one file per
scene) writes source_clean.json, translation_en.json, drama.json (the structure the PDF is set from), both voice scripts, the two Gemini voice
files and book.json.  Run in this folder:  python clean_source.py && python make_art.py && python build_inputs.py
The voice tables voices_gemini_en.json / voices_gemini.json are NOT overwritten: ids that are already in them keep their hand-set voice and style;
only new ids are added (and ids no longer used are left alone)."""
import json, os, re
from make_art import REG

PREFIX = "Boris_Godunov"
ROMAN = ["I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X", "XI", "XII", "XIII", "XIV", "XV", "XVI", "XVII", "XVIII", "XIX", "XX", "XXI", "XXII", "XXIII"]
PARTS = ROMAN
NAMES_L = ["Kremlin Chambers", "Red Square", "The Maiden’s Field. Novodevichy Convent", "Kremlin Chambers", "Night. A Cell in the Miracles Monastery", "The Patriarch’s Chambers",
           "The Tsar’s Chambers", "An Inn on the Lithuanian Border", "Moscow. Shuisky’s House", "The Tsar’s Chambers", "Cracow. Vishnevetsky’s House", "Mnishek’s Castle at Sambor",
           "Night. A Garden. A Fountain", "The Lithuanian Border", "The Tsar’s Council", "A Plain near Novgorod-Seversky", "The Square before the Cathedral in Moscow", "Sevsk", "A Forest",
           "Moscow. The Tsar’s Chambers", "Headquarters", "The Lobnoye Mesto", "The Kremlin. Boris’s House. A Guard at the Porch"]
NAMES_RU_L = ["Кремлевские палаты", "Красная площадь", "Девичье поле. Новодевичий монастырь", "Кремлевские палаты", "Ночь. Келья в Чудовом монастыре", "Палаты патриарха",
              "Царские палаты", "Корчма на литовской границе", "Москва. Дом Шуйского", "Царские палаты", "Краков. Дом Вишневецкого", "Замок воеводы Мнишка в Самборе",
              "Ночь. Сад. Фонтан", "Граница литовская", "Царская дума", "Равнина близ Новгорода-Северского", "Площадь перед собором в Москве", "Севск", "Лес",
              "Москва. Царские палаты", "Ставка", "Лобное место", "Кремль. Дом Борисов. Стража у крыльца"]
NAMES, NAMES_RU = dict(zip(ROMAN, NAMES_L)), dict(zip(ROMAN, NAMES_RU_L))
NUM_EN = ["one", "two", "three", "four", "five", "six", "seven", "eight", "nine", "ten", "eleven", "twelve", "thirteen", "fourteen", "fifteen", "sixteen", "seventeen", "eighteen",
          "nineteen", "twenty", "twenty-one", "twenty-two", "twenty-three"]
NUM_RU = ["первая", "вторая", "третья", "четвертая", "пятая", "шестая", "седьмая", "восьмая", "девятая", "десятая", "одиннадцатая", "двенадцатая", "тринадцатая", "четырнадцатая",
          "пятнадцатая", "шестнадцатая", "семнадцатая", "восемнадцатая", "девятнадцатая", "двадцатая", "двадцать первая", "двадцать вторая", "двадцать третья"]

# scanning errors of the ilibrary.ru text, found by comparing it with rvb.ru (every fix must hit exactly once): (wrong, right, what)
FIXES = [
    ("Ухе давно", "Уже давно", "line 96: letter"),
    ("под начало тцу Пимену", "под начал отцу Пимену", "line 421: a word broken in the wrong place (rvb.ru: «под начал отцу»)"),
    ("Дан высказать", "Дай высказать", "line 1051: letter"),
    ("На, ha! voici", "Ha, ha! voici", "line 1416: Cyrillic На for Latin Ha"),
    ("ДЕВИЧЬЕ ПОЛЕНОВОДЕВИЧИЙ МОНАСТЫРЬ", "ДЕВИЧЬЕ ПОЛЕ. НОВОДЕВИЧИЙ МОНАСТЫРЬ", "scene title: space lost"),
    ("Самозванецидет", "Самозванец идет", "stage direction: space lost"),
    ("отходит.Все смеются", "отходит. Все смеются", "stage direction: space lost"),
]
DEDICATION = ("ДРАГОЦЕННОЙ ДЛЯ РОССИЯН ПАМЯТИ НИКОЛАЯ МИХАЙЛОВИЧА КАРАМЗИНА сей труд, гением его вдохновенный, с благоговением и благодарностию посвящает Александр Пушкин")
DEDICATION_EN = ("TO THE MEMORY, PRECIOUS TO RUSSIANS, OF NIKOLAI MIKHAILOVICH KARAMZIN this work, inspired by his genius, is dedicated with reverence and gratitude by Alexander Pushkin")

U = json.load(open("raw/units.json", encoding="utf-8"))
hit = {f[0]: 0 for f in FIXES}
for u in U:
    for wrong, right, _ in FIXES:
        if "t" in u and wrong in u["t"]:
            u["t"] = u["t"].replace(wrong, right)
            hit[wrong] += 1
    u["part"] = ROMAN[u["page"] - 1]
assert all(v == 1 for v in hit.values()), hit

EN = {}
for p in range(1, 24):
    for l in open(f"tr/{p:02d}.txt", encoding="utf-8").read().rstrip("\n").split("\n"):
        n, t = l.split(" ", 1)
        assert int(n) not in EN and t == t.strip() and t, l
        EN[int(n)] = t
n = 0
for u in U:
    if u["k"] == "line":
        n += 1
        u["n"] = n
LINES = n
assert sorted(EN) == list(range(1, LINES + 1)), (LINES, len(EN))
# every scene file holds exactly the lines of its scene
for p in range(1, 24):
    ours = [int(l.split(" ", 1)[0]) for l in open(f"tr/{p:02d}.txt", encoding="utf-8").read().rstrip("\n").split("\n")]
    theirs = [u["n"] for u in U if u["k"] == "line" and u["page"] == p]
    assert ours == theirs, (p, ours[:3], theirs[:3])

# speaker heading in the Russian text -> (voice id, heading in English)
SPEAKERS = {
    "Воротынский": ("VOROTYNSKY", "Vorotynsky"), "Шуйский": ("SHUISKY", "Shuisky"), "Князь Шуйский": ("SHUISKY", "Prince Shuisky"),
    "Один": ("ONE", "One"), "Другой": ("TWO", "Another"), "Третий": ("THREE", "Third"), "Четвертый": ("FOUR", "Fourth"), "Пятый": ("FIVE", "Fifth"), "Шестой": ("SIX", "Sixth"),
    "Первый": ("ONE", "First"), "Второй": ("TWO", "Second"),
    "Народ": ("PEOPLE", "The People"), "Все": ("PEOPLE", "All"), "Щелкалов": ("SHCHELKALOV", "Shchelkalov"), "Баба": ("PEASANT_WOMAN", "Peasant Woman"),
    "Борис": ("BORIS", "Boris"), "Царь": ("BORIS", "The Tsar"), "Бояре": ("BOYARS", "Boyars"), "Пимен": ("PIMEN", "Pimen"), "Григорий": ("GRIGORY", "Grigory"),
    "Патриарх": ("PATRIARCH", "The Patriarch"), "Игумен": ("ABBOT", "The Abbot"), "Хозяйка": ("HOSTESS", "The Hostess"), "Варлаам": ("VARLAAM", "Varlaam"), "Мисаил": ("MISAIL", "Misail"),
    "Пристав": ("BAILIFF", "Bailiff"), "Один пристав": ("BAILIFF", "A Bailiff"), "Другой пристав": ("BAILIFF2", "Another Bailiff"), "Первый пристав": ("BAILIFF", "First Bailiff"),
    "Второй пристав": ("BAILIFF2", "Second Bailiff"), "Приставы": ("BAILIFFS", "Bailiffs"), "Мальчик": ("BOY", "Boy"),
    "Пушкин": ("PUSHKIN_G", "Pushkin"), "Ксения": ("XENIA", "Xenia"), "Мамка": ("NURSE", "Nurse"), "Феодор": ("FYODOR", "Fyodor"), "Семен Годунов": ("SEMYON", "Semyon Godunov"),
    "Самозванец": ("GRIGORY", "The Pretender"), "Pater": ("PATER", "Pater"), "Гаврила Пушкин": ("PUSHKIN_G", "Gavrila Pushkin"), "Курбский": ("KURBSKY", "Kurbsky"),
    "Поляк": ("SOBANSKY", "A Pole"), "Хрущов": ("KHRUSHCHOV", "Khrushchov"), "Карела": ("KARELA", "Karela"), "Поэт": ("POET", "Poet"),
    "Мнишек": ("MNISHEK", "Mnishek"), "Вишневецкий": ("VISHNEVETSKY", "Vishnevetsky"), "Марина": ("MARINA", "Marina"), "Кавалер": ("CAVALIER", "Cavalier"), "Дама": ("LADY", "Lady"),
    "Димитрий": ("GRIGORY", "Dimitri"), "Лжедимитрий": ("GRIGORY", "The False Dimitri"), "Басманов": ("BASMANOV", "Basmanov"), "Один боярин": ("BOYAR", "A Boyar"),
    "Первый боярин": ("BOYAR", "First Boyar"), "Воины": ("SOLDIERS", "Soldiers"), "Маржерет": ("MARGERET", "Margeret"), "Один из беглецов": ("FUGITIVE", "A Fugitive"),
    "В. Розен": ("ROSEN", "W. Rosen"), "Немцы": ("GERMANS", "Germans"), "Ляхи": ("POLES", "Poles"), "Мальчишки": ("BOYS", "Boys"), "Старуха": ("OLD_WOMAN", "Old Woman"),
    "Юродивый": ("HOLY_FOOL", "The Holy Fool"), "Один из них": ("BOY2", "One of Them"), "Мальчишка": ("BOY2", "A Boy"), "Лях": ("POLE", "A Pole"), "Пленник": ("PRISONER", "Prisoner"),
    "Боярин": ("BOYAR", "A Boyar"), "Мужик на амвоне": ("MUZHIK", "A Peasant on the Pulpit"), "Нищий": ("BEGGAR", "Beggar"), "Стража": ("GUARD", "Guard"),
    "Один из народа": ("ONE", "One of the People"), "Мосальский": ("MOSALSKY", "Mosalsky"),
}


def speaker(name, part):
    """voice id and English heading; the same heading can mean another person in another scene"""
    sid, en = SPEAKERS[name]
    if part == "VIII" and name in ("Первый", "Второй"):
        sid, en = ("BAILIFF", "First") if name == "Первый" else ("BAILIFF2", "Second")
    if part == "IX" and name == "Пушкин":
        sid = "PUSHKIN_A"
    if part == "XV" and name == "Другой":          # the second boyar, not "Two" of the crowd
        sid = "BOYARS"
    return sid, en


VOICES = {
    "NARRATOR": "Charon", "SHUISKY": "Orus", "VOROTYNSKY": "Sadaltager", "BORIS": "Fenrir", "PIMEN": "Rasalgethi", "GRIGORY": "Puck", "PATRIARCH": "Schedar",
    "ABBOT": "Zubenelgenubi", "SHCHELKALOV": "Algieba", "SEMYON": "Algieba", "VARLAAM": "Sadachbia", "MISAIL": "Iapetus", "BAILIFF": "Enceladus", "BAILIFF2": "Alnilam",
    "BAILIFFS": "Enceladus", "BOY": "Achird", "PUSHKIN_A": "Zubenelgenubi", "PUSHKIN_G": "Algenib", "FYODOR": "Achird", "KURBSKY": "Alnilam", "PATER": "Umbriel",
    "SOBANSKY": "Enceladus", "KHRUSHCHOV": "Iapetus", "KARELA": "Sadaltager", "POET": "Zubenelgenubi", "MNISHEK": "Iapetus", "VISHNEVETSKY": "Sadaltager",
    "CAVALIER": "Sadachbia", "BASMANOV": "Alnilam", "MARGERET": "Umbriel", "ROSEN": "Algieba", "SOLDIERS": "Sadachbia", "FUGITIVE": "Iapetus", "GERMANS": "Rasalgethi",
    "POLES": "Enceladus", "POLE": "Enceladus", "HOLY_FOOL": "Puck", "BOYS": "Achird", "BOY2": "Achird", "PRISONER": "Iapetus", "ONE": "Sadachbia", "TWO": "Achird",
    "THREE": "Iapetus", "FOUR": "Alnilam", "FIVE": "Algieba", "SIX": "Enceladus", "PEOPLE": "Umbriel", "BOYARS": "Alnilam", "BOYAR": "Enceladus", "MUZHIK": "Iapetus",
    "BEGGAR": "Zubenelgenubi", "GUARD": "Alnilam", "MOSALSKY": "Algieba",
    "PEASANT_WOMAN": "Zephyr", "HOSTESS": "Vindemiatrix", "XENIA": "Leda", "NURSE": "Despina", "MARINA": "Kore", "LADY": "Aoede", "OLD_WOMAN": "Vindemiatrix",
}

# stage directions, remarks and the other words that are not verse lines (Russian text -> English)
DIRS = {
    "(1598 года, 20 февраля)": "(1598, 20 February)", "Князья Шуйский и Воротынский.": "Princes Shuisky and Vorotynsky.", "Народ.": "The people.",
    "Народ расходится.": "The people disperse.", "(Бросает его об земь. Ребенок пищит.)": "(She flings him on the ground. The child squeals.)",
    "Борис, патриарх, бояре.": "Boris, the Patriarch, boyars.", "(Уходит, за ним и бояре.)": "(He goes out, the boyars after him.)", "(1603 года)": "(1603)",
    "Отец Пимен, Григорий спящий.": "Father Pimen; Grigory, asleep.", "(Пишет.)": "(He writes.)", "(Уходит.)": "(He goes out.)",
    "Патриарх, игумен Чудова монастыря.": "The Patriarch and the abbot of the Miracles Monastery.", "Два стольника.": "Two palace stewards.", "Уходят.": "They go out.",
    "Мисаил и Варлаам, бродяги-чернецы; Григорий Отрепьев, мирянином; хозяйка.": "Misail and Varlaam, wandering friars; Grigory Otrepyev, dressed as a layman; the hostess.",
    "(Монахи пьют; Варлаам затягивает песню: «Как во городе было во Казани...»)": "(The monks drink; Varlaam strikes up a song: “As it was in the city of Kazan...”)",
    "(Пьет и поет: «Молодой чернец постригся»).": "(He drinks and sings: “A young monk took the tonsure.”)", "Слышен шум.": "A noise is heard.", "Входят приставы.": "Enter the bailiffs.",
    "В продолжение Варлаамовой речи первый пристав значительно всматривается в Мисаила.": "During Varlaam’s speech the first bailiff looks meaningfully at Misail.",
    "Все глядят на Варлаама.": "All look at Varlaam.",
    "Во время чтения Григорий стоит потупя голову, с рукою за пазухой.": "During the reading Grigory stands with his head lowered and his hand inside his coat.",
    "Григорий вдруг вынимает кинжал; все перед ним расступаются, он бросается в окно.": "Grigory suddenly draws a dagger; all fall back before him, and he leaps out of the window.",
    "Все бегут в беспорядке.": "All run out in disorder.", "Шуйский, множество гостей. Ужин.": "Shuisky and many guests. Supper.", "Встает, за ним и все.": "He rises, and all rise after him.",
    "Гости уходят, он провожает их до дверей.": "The guests leave; he sees them to the door.", "(Идет к дверям и осматривает.)": "(He goes to the door and looks about.)",
    "(Провожает Пушкина.)": "(He sees Pushkin out.)", "Царевич, чертит географическую карту. Царевна, мамка царевны.": "The tsarevich is drawing a map. The tsarevna and her nurse.",
    "Входит Борис.": "Enter Boris.", "Входит Семен Годунов.": "Enter Semyon Godunov.", "(Ксении)": "(to Xenia)", "Ксения с мамкою уходит.": "Xenia goes out with her nurse.",
    "Годунов уходит.": "Godunov goes out.", "Входит Шуйский.": "Enter Shuisky.", "Феодор уходит.": "Fyodor goes out.", "Шуйский уходит.": "Shuisky goes out.",
    "Самозванец и pater Черниковский.": "The Pretender and Pater Chernikovsky.", "Входит слуга.": "Enter a servant.",
    "Отворяются двери; входит толпа русских и поляков.": "The doors open; a crowd of Russians and Poles comes in.", "(Курбскому.)": "(To Kurbsky.)", "(Дает ему перстень.)": "(He gives him a ring.)",
    "Ряд освещенных комнат. Музыка. Вишневецкий, Мнишек.": "A row of lighted rooms. Music. Vishnevetsky and Mnishek.",
    "Музыка играет польский. Самозванец идет с Мариною в первой паре.": "The music plays a polonaise. The Pretender walks with Marina in the first pair.",
    "Расходятся. Другая пара.": "They part. Another pair.", "Новая пара.": "A new pair.", "Расходятся. Комнаты пустеют.": "They part. The rooms empty.",
    "(Идет к ней.)": "(He goes to her.)", "(Молчание.)": "(Silence.)", "(Вслух.)": "(Aloud.)", "(бросается на колени)": "(throwing himself on his knees)",
    "(1604 года, 16 октября)": "(1604, 16 October)", "Князь Курбский и Самозванец, оба верхами.": "Prince Kurbsky and the Pretender, both on horseback.",
    "Полки приближаются к границе.": "Regiments approach the border.", "Скачут. Полки переходят через границу.": "They gallop off. The regiments cross the border.",
    "Царь, патриарх и бояре.": "The tsar, the Patriarch and boyars.", "(Уходит с Трубецким.)": "(He goes out with Trubetskoy.)",
    "Общее смущение. В продолжение сей речи Борис несколько раз отирает лицо платком.": "General confusion. During this speech Boris wipes his face with a handkerchief several times.",
    "Молчание.": "Silence.", "Уходит. За ним и все бояре.": "He goes out; all the boyars follow.", "(1604 года, 21 декабря)": "(1604, 21 December)", "Битва.": "A battle.",
    "Входят капитаны Маржерет и Вальтер Розен.": "Enter the captains Margeret and Walter Rosen.", "Входят немцы.": "Enter the Germans.", "Немцы строятся.": "The Germans form up.",
    "Сражение. Русские снова бегут.": "A fight. The Russians flee again.", "Трубят, бьют барабаны.": "Trumpets sound, drums beat.",
    "Входит юродивый в железной шапке, обвешанный веригами, окруженный мальчишками.": "Enter the holy fool in an iron cap, hung with chains, surrounded by boys.",
    "Мальчишки окружают его снова.": "The boys surround him again.", "(Вырывает копеечку и убегает.)": "(He snatches the kopeck and runs off.)",
    "Царь выходит из собора. Боярин впереди раздает нищим милостыню. Бояре.": "The tsar comes out of the cathedral. A boyar walking ahead gives alms to the beggars. Boyars.",
    "Самозванец, окруженный своими.": "The Pretender, surrounded by his men.", "Входит русский пленник.": "Enter a Russian prisoner.",
    "Самозванец задумывается. Окружающие смотрят друг на друга.": "The Pretender falls into thought. Those around him look at one another.",
    "(указывая на свою саблю)": "(pointing to his sabre)", "(показывая кулак)": "(showing his fist)",
    "Лях гордо смотрит на него и молча отходит. Все смеются.": "The Pole looks at him proudly and walks away in silence. All laugh.",
    "Лжедимитрий, Пушкин.": "The False Dimitri and Pushkin.", "В отдалении лежит конь издыхающий.": "In the distance a dying horse lies.",
    "(Разуздывает и расседлывает коня.)": "(He unbridles and unsaddles the horse.)", "Входят несколько ляхов.": "Enter several Poles.",
    "(Ложится, кладет седло под голову и засыпает.)": "(He lies down, puts the saddle under his head and falls asleep.)", "Борис, Басманов.": "Boris and Basmanov.",
    "Входит боярин.": "Enter a boyar.", "Тревога. Бояре, придворные служители в беспорядке бегут, встречаются и шепчутся.": "Alarm. Boyars and court servants run about in disorder, meet and whisper.",
    "Царя выносят на стуле; все царское семейство, все бояре.": "The tsar is carried in on a chair; the whole royal family, all the boyars.", "Все удаляются.": "All withdraw.",
    "Входит патриарх, святители, за ними все бояре. Царицу ведут под руки, царевна рыдает.": "Enter the Patriarch and the prelates, and all the boyars after them. The tsarina is led in by the arms; the tsarevna sobs.",
    "Начинается обряд пострижения. Женщин в обмороке выносят.": "The rite of tonsure begins. Women who have fainted are carried out.",
    "Басманов вводит Пушкина.": "Basmanov leads in Pushkin.", "(Задумывается.)": "(He falls into thought.)", "(Свищет.)": "(He whistles.)",
    "Пушкин идет, окруженный народом.": "Pushkin walks, surrounded by the people.", "(Кланяется.)": "(He bows.)", "(Сходит.)": "(He steps down.)", "Шум народный.": "A noise from the people.",
    "Феодор под окном.": "Fyodor at a window.", "Ксения под покрывалом подходит также к окну.": "Xenia, veiled, comes up to the window too.",
    "Голицын, Мосальский, Молчанов и Шерефединов. За ними трое стрельцов.": "Golitsyn, Mosalsky, Molchanov and Sherefedinov. Three musketeers behind them.",
    "Они входят в дом.": "They go into the house.", "Отворяются двери. Мосальский является на крыльце.": "The doors open. Mosalsky appears on the porch.",
    "Народ в ужасе молчит.": "The people are silent in horror.", "Народ безмолвствует.": "The people are silent.", "Конец": "The End",
    # remarks after a speaker's name
    "(Варлааму)": "(to Varlaam)", "(Григорию)": "(to Grigory)", "(Мисаилу)": "(to Misail)", "(бегут в беспорядке)": "(running in disorder)", "(бьет челом)": "(bowing low)",
    "(верхом)": "(on horseback)", "(встает)": "(rising)", "(входит)": "(entering)", "(вырывая бумагу)": "(snatching the paper)", "(выступает вперед)": "(stepping forward)",
    "(глядит в окно)": "(looking out of the window)", "(гордо)": "(proudly)", "(дает ему указ)": "(giving him the decree)", "(другому)": "(to the other)",
    "(едет тихо с поникшей головой)": "(riding slowly, head bowed)", "(ему вслед)": "(after him)", "(идет к своему коню)": "(going to his horse)", "(идут)": "(marching)",
    "(на амвоне)": "(on the pulpit)", "(на коленах. Вой и плач)": "(on their knees; howling and weeping)", "(на коленях)": "(on his knees)", "(несется толпою)": "(rushing off in a crowd)",
    "(останавливая Шуйского.)": "(stopping Shuisky.)", "(пишет перед лампадой)": "(writing before the icon lamp)", "(плачет)": "(weeping)", "(подает ему бумагу)": "(handing him a paper)",
    "(приближается, кланяясь низко и хватая Гришку за полу)": "(coming near, bowing low and catching Grishka by the skirt)", "(прискакав первый)": "(galloping up first)",
    "(про себя)": "(to himself)", "(пробуждается)": "(waking)", "(продолжает)": "(continuing)", "(пьет)": "(drinking)", "(с Красного крыльца)": "(from the Red Porch)",
    "(с ребенком)": "(with a child)", "(садится на землю и поет)": "(sitting on the ground and singing)", "(слугам)": "(to the servants)", "(смеясь)": "(laughing)",
    "(спокойно)": "(calmly)", "(тихо Димитрию)": "(softly, to Dimitri)", "(тихо другому)": "(softly, to another)", "(тихо)": "(softly)",
    "(тихо, указывая на Феодора)": "(softly, pointing to Fyodor)", "(хозяйке)": "(to the hostess)", "(целует портрет)": "(kissing the portrait)", "(читает)": "(reading)",
}
# stage directions that stand inside a prose speech (the English has the same words in the same place); NOT Pushkin's own asides in brackets
INLINE_PAIRS = [("(Щелкает его по железной шапке.)", "(Flicks his iron cap.)"), ("(Читает по складам.)", "(Reads by syllables.)"), ("(Монахам.)", "(To the monks.)"),
                ("(смотря на Варлаама)", "(Looking at Varlaam.)")]
INLINE_ALL = [x for p in INLINE_PAIRS for x in p]
INLINE = re.compile("(" + "|".join(re.escape(x) for x in INLINE_ALL) + ")")
EPI, EPI_EN = [], []


def tr(t, lang, who=None):
    if lang != "ru" and t == "(Уходит.)" and who in ("HOSTESS", "MARINA"):      # a woman goes out
        return "(She goes out.)"
    return t if lang == "ru" else DIRS[t]


# ---- blocks: the same list for both languages (a block is one paragraph of the reading text)
def blocks(lang):
    """[{"part", "type": ded|sub|dir|speech, ...}]; a speech has items: {"n", "t", "cont", "pr"} (verse line / prose paragraph) or {"dir"}"""
    out, cur, who, i = [], None, None, 0
    out.append({"part": "I", "type": "ded", "t": DEDICATION if lang == "ru" else DEDICATION_EN})
    while i < len(U):
        u, k = U[i], U[i]["k"]
        i += 1
        p = u["part"]
        if k == "head":
            cur, who = None, None
        elif k == "sub":
            out.append({"part": p, "type": "sub", "t": tr(u["t"], lang)})
        elif k == "sp":
            sid, name = speaker(u["t"], p)
            who = (sid, u["t"] if lang == "ru" else name)
            cur = {"part": p, "type": "speech", "who": sid, "name": who[1], "rem": tr(u["rem"], lang) if u["rem"] else "", "items": []}
            out.append(cur)
        elif k == "dir":
            # a direction inside a speech (more verse of the same speaker follows) stays in the speech
            j = i
            while j < len(U) and U[j]["k"] == "dir":
                j += 1
            if cur is not None and j < len(U) and U[j]["k"] == "line":
                cur["items"].append({"dir": tr(u["t"], lang, who and who[0])})
            else:
                out.append({"part": p, "type": "dir", "t": tr(u["t"], lang, who and who[0])})
                cur = None
        elif k == "line":
            if cur is None:          # after a direction the same speaker goes on
                cur = {"part": p, "type": "speech", "who": who[0], "name": "", "rem": "", "items": []}
                out.append(cur)
            cur["items"].append({"n": u["n"], "t": u["t"] if lang == "ru" else EN[u["n"]], "cont": bool(u.get("cont")), "pr": bool(u.get("prose"))})
    return out


B_RU, B_EN = blocks("ru"), blocks("en")
shape = lambda bs: [(b["part"], b["type"], b.get("who"), [(x.get("n"), "dir" in x) for x in b.get("items", [])]) for b in bs]
assert shape(B_RU) == shape(B_EN)
assert [x["n"] for b in B_RU if b["type"] == "speech" for x in b["items"] if "n" in x] == list(range(1, LINES + 1))
used = {u["t"] for u in U if u["k"] in ("dir", "sub")} | {u["rem"] for u in U if u["k"] == "sp" and u["rem"]}
assert used <= set(DIRS), used - set(DIRS)
assert set(DIRS) - used - {x for x, _ in INLINE_PAIRS} == set(), set(DIRS) - used
for ru_in, en_in in INLINE_PAIRS:                      # the inline remarks stand in the Russian and in the English text, once each
    assert sum(ru_in in x["t"] for b in B_RU if b["type"] == "speech" for x in b["items"] if "n" in x) == 1, ru_in
    assert sum(en_in in x["t"] for b in B_EN if b["type"] == "speech" for x in b["items"] if "n" in x) == 1, en_in


# ---- plain paragraphs (the site's reading text); stage directions stand in parentheses there, since plain text has no italics
def paren(t):
    return t if t.startswith("(") else f"({t})"


def plain(b):
    if b["type"] in ("sub", "ded"):
        return "§ " + b["t"]
    if b["type"] == "dir":
        return paren(b["t"])
    head = [b["name"].upper() + (" " + b["rem"] if b["rem"] else "")] if b["name"] else []
    return "\n".join(head + [paren(x["dir"]) if "dir" in x else x["t"] for x in b["items"]])


T_RU = {p: [plain(b) for b in B_RU if b["part"] == p] for p in PARTS}
T_EN = {p: [plain(b) for b in B_EN if b["part"] == p] for p in PARTS}
json.dump([{"part": p, "paragraphs": T_RU[p], "other_blocks": []} for p in PARTS], open("source_clean.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump(T_EN, open("translation_en.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump({"ru": B_RU, "en": B_EN}, open("drama.json", "w", encoding="utf-8"), ensure_ascii=False, indent=0)


# ---- voice scripts
def spoken(t):
    return t[1:-1] if t.startswith("(") and t.endswith(")") else t[1:-2] + "." if t.startswith("(") and t.endswith(").") else t


def script(lang, bs, intro, ded, titles, nums, scene_word):
    rows, line_row = [], {}

    def add(part, par, speaker_id, text):
        rows.append({"id": len(rows) + 1, "part": part, "paragraph": par, "speaker": speaker_id, "text": text})

    def sent(t):          # English only: the narrator's sentences are capitalised and closed; the Russian words are left as they are
        if lang == "ru":
            return t
        t = t[0].upper() + t[1:]
        return t if t.rstrip("”’\"")[-1] in ".!?" else t + "."
    add("I", 0, "NARRATOR", intro)
    add("I", 0, "NARRATOR", ded)
    seen, par = set(), 0
    for b in bs:
        p = b["part"]
        if p not in seen:
            seen.add(p)
            par = 0
            add(p, 0, "NARRATOR", f"{scene_word} {nums[PARTS.index(p)]}. {titles[p]}.")
        par += 1
        if b["type"] == "ded":
            continue
        if b["type"] in ("dir", "sub"):
            add(p, par, "NARRATOR", sent(spoken(b["t"])))
        elif b["type"] == "speech":
            if b["rem"]:
                add(p, par, "NARRATOR", sent(spoken(b["rem"])))
            buf = []

            def flush():
                if buf:
                    add(p, par, b["who"], "\n".join(buf))
                    buf.clear()
            for k, x in enumerate(b["items"]):
                if "dir" in x:
                    flush()
                    nxt = next((y["n"] for y in b["items"][k + 1:] if "n" in y), None)
                    if nxt in SCENE_LINES and any(r["part"] == p and r["paragraph"] == par and r["speaker"] != "NARRATOR" for r in rows):
                        par += 1
                    add(p, par, "NARRATOR", sent(spoken(x["dir"])))
                    continue
                if x["n"] in SCENE_LINES:
                    flush()
                    # a picture that changes inside a long speech starts a new paragraph of the script, so that
                    # pipeline/book.map_scene_ids puts it on the same row in the Russian voice script
                    if any(r["part"] == p and r["paragraph"] == par and r["speaker"] != "NARRATOR" for r in rows):
                        par += 1
                    line_row[x["n"]] = len(rows) + 1
                pieces = INLINE.split(x["t"])
                if len(pieces) == 1:
                    buf.append(x["t"])
                else:
                    for q, piece in enumerate(pieces):
                        if q % 2 == 0:
                            if piece.strip():
                                buf.append(piece.strip())
                        else:
                            flush()
                            add(p, par, "NARRATOR", sent(spoken(piece)))
            flush()
    return rows, line_row


# ---- scenes: (first line, picture)
SCENES = [
    (1, "01_chambers"), (67, "02_window"), (103, "03_red_square"), (129, "04_maidens_field"), (170, "05_boris_accepts"),
    (210, "06_pimen_lamp"), (261, "07_dream_tower"), (315, "08_terrible_in_cell"), (363, "09_uglich_bell"), (418, "10_patriarch"), (424, "11_boris_alone"),
    (485, "12_tavern"), (517, "13_bailiffs"), (549, "14_decree"), (567, "15_shuisky_feast"), (592, "16_shuisky_pushkin"),
    (684, "17_xenia_portrait"), (695, "18_map"), (745, "19_boris_shuisky"), (837, "20_monomakh"),
    (852, "21_cracow"), (902, "22_followers"), (955, "23_sambor_ball"),
    (997, "24_fountain_waiting"), (1027, "25_marina_arrives"), (1093, "26_confession"), (1142, "27_marina_demands"),
    (1227, "28_border"), (1262, "29_duma"), (1319, "30_blind_shepherd"),
    (1403, "31_battle"), (1422, "32_holy_fool"), (1450, "33_prisoner"), (1517, "34_forest_night"),
    (1565, "35_boris_basmanov"), (1615, "36_boris_dying"), (1648, "37_pushkin_basmanov"), (1719, "38_lobnoye"), (1760, "39_silent_people"),
]
SCENE_LINES = {a for a, _ in SCENES}
assert {art for _, art in SCENES} == set(REG), set(REG) ^ {art for _, art in SCENES}
rows, at = script("en", B_EN, "Boris Godunov. A tragedy in verse by Alexander Pushkin.", "Dedicated to the memory, precious to Russians, of Nikolai Mikhailovich Karamzin: this work, inspired by his genius, is offered with reverence and gratitude.",
                  NAMES, NUM_EN, "Scene")
rows_ru, at_ru = script("ru", B_RU, "Александр Пушкин. Борис Годунов. Трагедия.", "Драгоценной для россиян памяти Николая Михайловича Карамзина сей труд, гением его вдохновенный, с благоговением и благодарностию посвящает Александр Пушкин.",
                        NAMES_RU, NUM_RU, "Сцена")
assert [(r["id"], r["part"], r["paragraph"], r["speaker"]) for r in rows] == [(r["id"], r["part"], r["paragraph"], r["speaker"]) for r in rows_ru]
assert at == at_ru and set(at) == SCENE_LINES
json.dump(rows, open(f"{PREFIX}_voice_script.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump(rows_ru, open(f"{PREFIX}_voice_script_ru.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
with open(f"{PREFIX}_voice_script.md", "w", encoding="utf-8") as f:
    cur = None
    for r in rows:
        if r["part"] != cur:
            cur = r["part"]
            f.write(f"\n## {cur} · {NAMES[cur]}\n\n")
        f.write(f"**{r['speaker']}**: {r['text']}\n\n")
speakers_used = {r["speaker"] for r in rows}
assert speakers_used <= set(VOICES), speakers_used - set(VOICES)
for path in ("voices_gemini_en.json", "voices_gemini.json"):
    cur_v = json.load(open(path)) if os.path.exists(path) else {}
    for k in sorted(speakers_used):
        cur_v.setdefault(k, {"voice": VOICES[k], "style": ""})      # hand-set entries are kept as they are
    json.dump(cur_v, open(path, "w"), indent=1)

# a scene starts on the row where its first line is spoken; if only a heading / direction rows stand before it, on those
scene_ids = {}
for a, art in SCENES:
    i = at[a] - 1
    while i > 0 and rows[i - 1]["speaker"] == "NARRATOR" and rows[i - 1]["part"] == rows[i]["part"]:
        i -= 1
    scene_ids[a] = rows[i]["id"]
assert list(scene_ids.values()) == sorted(set(scene_ids.values()))

# ---- PDF pictures inside the long scenes: (verse line, picture, caption, caption_ru) -> after the paragraph that holds the line
FIGURES = [
    (321, "08_terrible_in_cell", "“Pensive and quiet sat the Terrible among us.”", "«Задумчив, тих сидел меж нами Грозный»."),
    (543, "14_decree", "“Then here is the tsar’s decree for you.”", "«Так вот тебе царский указ»."),
    (812, "19_boris_shuisky", "“But answer: was it the tsarevich?”", "«Но отвечай: то был царевич?»"),
    (1094, "26_confession", "“So know that your Dimitri perished long ago.”", "«Так знай же: твой Димитрий давно погиб»."),
    (1362, "30_blind_shepherd", "“And my eyes saw.”", "«Глаза мои прозрели»."),
]
figs = []
for line, art, cap, cap_ru in FIGURES:
    j = next(i for i, b in enumerate(B_EN) if any(x.get("n") == line for x in b.get("items", [])))
    p = B_EN[j]["part"]
    # build_pdf counts only the paragraphs that are not "§ " ones
    after = sum(1 for b, t in zip([b for b in B_EN if b["part"] == p], T_EN[p]) if not t.startswith("§ ") and B_EN.index(b) <= j)
    figs.append({"part": p, "after": after, "art": art, "caption": cap, "caption_ru": cap_ru})

PART_ART = ["01_chambers", "03_red_square", "04_maidens_field", "05_boris_accepts", "06_pimen_lamp", "10_patriarch", "11_boris_alone", "12_tavern", "15_shuisky_feast", "17_xenia_portrait",
            "21_cracow", "23_sambor_ball", "24_fountain_waiting", "28_border", "29_duma", "31_battle", "32_holy_fool", "33_prisoner", "34_forest_night", "35_boris_basmanov",
            "37_pushkin_basmanov", "38_lobnoye", "39_silent_people"]

cyr = lambda s: len(re.findall(r"[А-Яа-яЁё́]+(?:-[А-Яа-яЁё́]+)*", s))
lat = lambda s: len(re.findall(r"[A-Za-zÀ-ÿ]+(?:[’'-][A-Za-z]+)*", s))
EP_SPLIT = "X"            # episode 1: scenes I-X (to Boris's "Monomakh's cap"), episode 2: XI-XXIII
SRC_RU = ("Текст с ilibrary.ru (www.ilibrary.ru/text/465), сверен с изданием: А. С. Пушкин, Собрание сочинений в 10 томах (М.: ГИХЛ, 1959—1962), т. 4 "
          "(Русская виртуальная библиотека, rvb.ru).")
book = {
    "slug": "boris-godunov", "prefix": PREFIX, "lang": "en", "title": "Boris Godunov",
    "author": "Alexander Pushkin", "author_ru": "Александр Пушкин", "year": 1825, "title_original": "Борис Годунов",
    "publication_note": "a verse drama in twenty-three scenes, written at Mikhailovskoye in 1825 and first printed in 1831",
    "source_note": "Russian text from ilibrary.ru (ilibrary.ru/text/465), checked against A. S. Pushkin, Collected Works in 10 volumes (Moscow, 1959-1962), vol. 4 (rvb.ru).",
    "translated_from": "the Russian original",
    "text_note": "A new English translation from the Russian original, line for line, mostly in blank verse; the prose scenes are in prose. Pushkin’s Latin, French and German phrases are given in English. The play has no acts: its twenty-three scenes are the parts of this edition.",
    "parts": PARTS, "names": NAMES, "art": dict(zip(PARTS, PART_ART)), "figures": figs,
    "scenes": [{"id": scene_ids[a], "art": art} for a, art in SCENES],
    "art_alt": {k: v[1] for k, v in REG.items()}, "focus": {k: v[2] for k, v in REG.items()}, "fx": {k: v[3] for k, v in REG.items() if v[3]},
    "episodes": [
        {"title": "The Crown and the Pretender", "title_ru": "Венец и самозванец", "from_part": "I", "to_part": EP_SPLIT, "thumb_art": "11_boris_alone",
         "blurb": "Moscow, 1598: the people beg Boris Godunov to take the crown. In a cell at the Miracles Monastery an old monk finishes his chronicle, and a young one dreams of a tower. Soon a runaway friar crosses the border, and the tsar learns that a dead child is alive.",
         "blurb_ru": "Москва, 1598 год: народ просит Бориса Годунова принять венец. В келье Чудова монастыря старый монах дописывает летопись, а молодой видит сон о башне. Вскоре беглый чернец уходит за литовскую границу, а царь узнает, что убитый царевич жив."},
        {"title": "Marina and the Fall of Boris", "title_ru": "Марина и конец Бориса", "from_part": "XI", "to_part": "XXIII", "thumb_art": "24_fountain_waiting",
         "blurb": "In Cracow and at Sambor the Pretender wins a king’s friendship and a proud woman’s promise; at the fountain he tells her the truth. Then he rides into Russia with an army, Boris dies, and the people of Moscow have their say.",
         "blurb_ru": "В Кракове и в Самборе Самозванец находит покровителей и невесту, а у фонтана говорит ей правду. Потом он идет на Русь с войском, Борис умирает, и слово остается за московским народом."},
    ],
    "glossary": [
        ["tsar, tsarevich", "the ruler; his son. The child Dimitri, son of Ivan the Terrible, died at Uglich in 1591."],
        ["boyar, Duma", "a nobleman of the highest rank; the Duma was the tsar’s council of boyars."],
        ["Patriarch", "the head of the Russian Church."],
        ["Monomakh’s cap", "the gold, fur-trimmed crown of the Moscow tsars."],
        ["Uglich", "the town where the child Dimitri died; the play does not settle who was to blame."],
        ["Miracles Monastery", "the Chudov monastery in the Kremlin, where Grigory Otrepyev lived."],
        ["schema", "the strictest monastic vow, taken by the dying."],
        ["Saint George’s Day", "the autumn day when peasants were free to change landlords; Boris’s laws took it away."],
        ["holy fool", "a wanderer, half saint and half madman, believed free to tell tsars the truth."],
        ["kopeck", "a small coin, a hundredth of a ruble."],
        ["Lithuania, Poles", "the Polish-Lithuanian Commonwealth, where the Pretender found help; the Russian text says lyakhi."],
        ["Rank Books", "registers of noble precedence by ancestry; Boris and Basmanov wish to burn them."],
        ["Lobnoye Mesto", "the round stone platform in Red Square from which decrees were proclaimed."],
        ["Margeret, Rosen", "captains in Boris’s service, speaking French and German; their lines are given in English."],
    ],
    "thumb_art": "20_monomakh", "thumb_position": "50% 50%", "thumb_sub": "A DRAMA IN VERSE<br>FULL-CAST AUDIOBOOK", "cover_bg": ["#1a1230", "#3a1a2c"],
    "summary": "The crown, the dead child and the runaway friar: Pushkin’s great verse drama of Boris Godunov and the False Dimitri, in twenty-three scenes, with a full cast.",
    "site_description": "In 1598 the people of Moscow beg Boris Godunov to take the crown, and a monk in a cell writes down what he knows about a murdered child. A young monk, Grigory, listens, runs away across the Lithuanian border and comes back as Dimitri, the tsarevich who was never dead. Pushkin’s Boris Godunov (1825) follows the tsar and the Pretender through the courts of Moscow and Cracow, a garden by moonlight, a battlefield and a silent square, in twenty-three scenes in verse and prose. The complete play in a new English translation that follows the Russian line for line.",
    "tags": ["Pushkin", "Alexander Pushkin", "Boris Godunov", "False Dimitri", "Time of Troubles", "verse drama", "audiobook", "full cast audiobook", "classic literature",
             "Russian literature", "public domain", "English audiobook"],
    "hashtags": "#Pushkin #BorisGodunov #audiobook #russianliterature #publicdomain",
    "ru": {
        "title": "Борис Годунов", "author": "Александр Пушкин", "names": NAMES_RU,
        "note": "Драматическая трагедия в двадцати трех сценах, написанная в 1825 году. Издание для чтения с оригинальными иллюстрациями.",
        "source_note": SRC_RU, "contents": "Содержание", "back": "О тексте",
        "small": "Текст находится в общественном достоянии. Иллюстрации сделаны для этого издания. Пьеса не разделена на действия: двадцать три сцены стоят здесь на месте частей.",
        "description": "В 1598 году москвичи молят Бориса Годунова принять венец, а старый монах в келье записывает то, что знает об убитом царевиче. Молодой чернец Григорий слушает его, бежит за литовскую границу и возвращается царевичем Димитрием. Пушкин в «Борисе Годунове» ведет царя и Самозванца через палаты Москвы и Кракова, лунный сад у фонтана, поле битвы и площадь, где народ безмолвствует: двадцать три сцены в стихах и в прозе. Полный текст, читают разные голоса.",
        "thumb_sub": "ТРАГЕДИЯ В СТИХАХ<br>АУДИОКНИГА", "hashtags": "#Пушкин #БорисГодунов #аудиокнига #русскаяклассика #школьнаяпрограмма",
        "tags": ["Пушкин", "Александр Пушкин", "Борис Годунов", "Самозванец", "Смутное время", "аудиокнига", "русская классика", "школьная программа"],
    },
}
json.dump(book, open("book.json", "w", encoding="utf-8"), ensure_ascii=False, indent=2)
wr, we = sum(cyr(r["text"]) for r in rows_ru), sum(lat(r["text"]) for r in rows)
print(f"{LINES} lines/paragraphs (RU = EN); words spoken RU {wr}, EN {we} (about {we/150:.0f} min); {len(rows)} rows; {len(REG)} pictures, {len(SCENES)} scenes")
cnt = {p: sum(1 for u in U if u['k'] == 'line' and u['part'] == p) for p in PARTS}
mins = {p: sum(lat(r['text']) for r in rows if r['part'] == p) / 150 for p in PARTS}
e1 = sum(m for p, m in mins.items() if PARTS.index(p) <= PARTS.index(EP_SPLIT))
print("EN minutes at 150 wpm: episode 1", round(e1, 1), "episode 2", round(sum(mins.values()) - e1, 1))
ids = [s["id"] for s in book["scenes"]] + [len(rows) + 1]
gaps = [sum(lat(r["text"]) for r in rows[a - 1:b - 1]) / 150 for a, b in zip(ids, ids[1:])]
assert ids == sorted(set(ids)), ids
print(f"scene length min {min(gaps):.1f}, max {max(gaps):.1f} minutes")
print("speakers", len(speakers_used))
