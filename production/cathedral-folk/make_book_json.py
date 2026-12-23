#!/usr/bin/env python3
"""Writes book.json. Scene starts come from scenes.json (build_inputs.py); picture names, chapter pictures and print figures from make_art.py (art_1..art_13.py); chapter titles from tr/titles_*.txt.
The chronicle has FIVE parts; the chapters are numbered afresh in each, so the keys are "I.1" ... "V.20" (part . chapter)."""
import glob, json, re
from make_art import NAMES, PART_ART, FIGURES

src = json.load(open("source_clean.json", encoding="utf-8"))
K = [x["part"] for x in src]
EN, RU = {}, {}
for f in sorted(glob.glob("tr/titles_*.txt")):
    for l in open(f, encoding="utf-8").read().split("\n"):
        p = [x.strip() for x in l.split("|")]
        if len(p) == 3 and p[0] in K:
            EN[p[0]], RU[p[0]] = p[1], p[2]
assert set(EN) == set(K), set(K) - set(EN)

SRC_EN = ("Russian text from az.lib.ru (the 1989 Pravda edition, in modern spelling), compared word for word with the 1902-1903 collected works on ru.wikisource.org (old spelling); the differences between "
          "the two editions are left as published, and only plain scanning errors are corrected, eight in all, each restoring a word and none removing one. The chronicle has five parts and eighty-five chapters; "
          "the chapters are numbered afresh in every part, so they are marked here as I.1 to V.20. The English translation was made for this edition, paragraph for paragraph; "
          "French, Latin and Church Slavonic phrases are kept as written and explained in the notes.")
SRC_RU = ("Текст по az.lib.ru (издание «Правды» 1989 года, в современной орфографии), сверенный слово в слово с собранием сочинений 1902-1903 годов в русской Викитеке (старая орфография); "
          "расхождения между изданиями оставлены как опубликованы, исправлены только явные ошибки распознавания, всего восемь, и каждая восстанавливает слово, ни одно не удалено. В хронике пять частей и восемьдесят пять глав; "
          "в каждой части главы нумеруются заново, поэтому здесь они обозначены как I.1 … V.20. Английский перевод сделан для этого издания, абзац за абзацем; "
          "французские, латинские и церковнославянские фразы оставлены как в оригинале и объяснены в примечаниях.")


def human(n): return re.sub(r"^\d+_", "", n).replace("_", " ")
ALT = {n: "Illustration: " + human(n) for n in NAMES}
scenes = json.load(open("scenes.json"))
D = [[0.5, 0.55], [0.3, 0.62], [0.72, 0.6]]
FOCUS = {n: D for n in NAMES}
FX = {}
for n in NAMES:
    h = human(n)
    if re.search(r"candle|lamp|night|evening|fire|lit|window", h): FX[n] = "flicker"
    if re.search(r"\brain|storm|downpour", h): FX[n] = "rain"
    if re.search(r"snow|sledge|frost", h): FX[n] = "snow"

gl = []
for l in open("glossary_all.txt", encoding="utf-8").read().split("\n"):
    if "|" in l:
        a, b = [x.strip() for x in l.split("|", 1)]
        if a: gl.append([a, b])

# episodes: (from part, from paragraph, to part, to paragraph, title, title_ru, blurb, blurb_ru); extra chapter marks inside the long diary chapter I.5
EP = [("I.1", None, "I.3", None, "Three Men of the Cathedral", "Три соборных лица",
       "Stargorod, a provincial town of old Russia, and its three men of the cathedral: the lion-like Archpriest Savely Tuberozov, meek Father Zakhary, and the giant Deacon Akhilla, who weeps over a sermon and rides like a boy. The quarter where the clergy live, their canes, and the deacon's confession.",
       "Старгород, провинциальный городок старой России, и три соборных лица: львиный протопоп Савелий Туберозов, кроткий отец Захария и великан дьякон Ахилла, который плачет над проповедью и ездит верхом, как мальчишка. Поповка, где живёт причт, трости и исповедь дьякона."),
      ("I.4", None, "I.5", 41, "A Summer Night and the Diary Opens", "Летний вечер и начало дневника",
       "A summer evening in Stargorod, and then the Archpriest's own notebook, the «Demikoton Diary»: his youth, his arrival in the town with his wife, his first quarrels with the authorities and the first years of the long struggle.",
       "Летний вечер в Старгороде, а затем собственная тетрадь протопопа, «Демикотонная книга»: его молодость, приезд в город с женой, первые столкновения с властями и первые годы долгой борьбы."),
      ("I.5", 42, "I.5", 163, "The Demikoton Diary", "Демикотонная книга",
       "The diary of Archpriest Tuberozov goes on: his dreams and his sins, a strange visit to the great lady of the district and her dwarfs, the bishop's disfavour, and the slow years of a man who cannot stop speaking the truth.",
       "Дневник протопопа Туберозова продолжается: его сны и грехи, странный визит к великой барыне уезда и её карликам, немилость архиерея и медленные годы человека, который не может не говорить правды."),
      ("I.5", 164, "I.5", 228, "The Diary Goes On", "Дневник продолжается",
       "The years 1841 to 1863 in the diary: the barrel-organ and the siskin, the exiled Poles, the new police chiefs, Akhilla's pranks, and the day the Archpriest flogs no one but pays dearly for words.",
       "Годы с 1841 по 1863-й в дневнике: органчик и чижик, ссыльные поляки, новые исправники, шалости Ахиллы и дни, когда протопоп ни на кого не поднимает руку, но дорого платит за слова."),
      ("I.5", 229, "I.7", None, "The Bathers and the Deacon's War", "Купальщики и война дьякона",
       "The end of the diary; then the bathers of Stargorod, a quarrel at the river, and Akhilla declares war on the new schoolteacher Varnava Preepotensky, a freethinker who has come to teach the town's boys.",
       "Конец дневника; затем купальщики Старгорода, ссора на реке, и Ахилла объявляет войну новому учителю Варнаве Препотенскому, вольнодумцу, приехавшему учить городских мальчиков."),
      ("I.8", None, "I.14", None, "The Skeleton Goes Missing", "Пропавший скелет",
       "Varnava's skeleton vanishes from his lodgings; a small scandal grows in the town; the old Prosphora-woman, Varnava's mother, is in tears, the police are drawn in, and the lady behind the cherry bush sees more than she should.",
       "Скелет Варнавы пропадает из его комнаты; в городе растёт маленький скандал; старая просвирня, мать Варнавы, плачет, подключается полиция, а дама за вишней видит больше, чем следует."),
      ("I.15", None, "II.2", None, "The Procession of Bones", "Шествие с костями",
       "The teacher renounces his faith in public; the skeleton is borne through the streets; a stone and a skull are exchanged; and Akhilla, in ardent pursuit, is drawn to the great house of the district, where very small guests are received.",
       "Учитель публично отрекается от веры; скелет проносят по улицам; обмениваются камнем и черепом; а Ахилла в горячей погоне оказывается в большом доме уезда, где принимают совсем маленьких гостей."),
      ("II.3", None, "II.5", None, "The Dwarf's Tale", "Рассказ карлика",
       "The little old man Nikolai Afanasyevich Plodomasov tells his story, from the great lady of the manor and the days of his service, and we see Stargorod's clergy and officials gathered at the name-day of a saint for every need.",
       "Маленький старик Николай Афанасьевич Плодомасов рассказывает свою историю, о барыне-хозяйке усадьбы и о днях своей службы, и мы видим старогородский причт и чиновников на именинах святого на всякую нужду."),
      ("II.6", None, "II.10", None, "The Political Lady", "Политическая дама",
       "Madame Bizyukina, who wishes to be a lady of ideas, and the newcomers from the capital, the cunning Termosesov and the Prince Bornovolokov, who have come to Stargorod on a business that will not leave its people in peace.",
       "Бизюкина, которая желает быть дамой с идеями, и столичные гости, хитрый Термосесов и князь Борноволоков, приехавшие в Старгород с делом, которое не оставит жителей в покое."),
      ("II.11", None, "III.5", None, "The Teacher Is Shown Out", "Учителя выставляют вон",
       "The schoolmaster is forced out; a petition is signed by force; a wild troika ends Part II. In Part III two old friends disagree, a stranger is blessed, the bishop gives a dinner, and the deacon is made to dance.",
       "Учителя выставляют вон; просьба подписана силой; лихая тройка завершает часть вторую. В части третьей двое старых друзей спорят, пришельцу дают благословение, архиерей даёт обед, а дьякона заставляют плясать."),
      ("III.6", None, "III.13", None, "The Lampopo", "Лампопо",
       "Termosesov's campaign: the bait for the postmistress, the denunciation composed, the gypsy and the envelope, and the letters that are meant to bring down the Archpriest, whose only weapon is his plain word.",
       "Кампания Термосесова: наживка для почтмейстерши, сочинённый донос, цыганка и конверт и письма, которые должны погубить протопопа, чьё единственное оружие - простое слово."),
      ("III.14", None, "III.23", None, "The Storm at the Spring", "Гроза у ключа",
       "The price of silence and the long noose; a great storm breaks above the spring and an old oak is struck down; the Archpriest preaches a sermon that starts a riot, and he is taken away from Stargorod under guard.",
       "Цена молчания и долгая петля; над ключом разражается гроза, и старый дуб повержен; протопоп произносит проповедь, из-за которой вспыхивает бунт, и его увозят из Старгорода под стражей."),
      ("IV.1", None, "IV.7", None, "The Deacon on the Porch", "Дьякон на крыльце",
       "The Archpriest is gone, and Deacon Akhilla keeps watch on the porch of his house; the old hare, the postmistress's plan, the name-day morning and the verses sung in the church, with the new Archpriest and his ways.",
       "Протопопа нет, и дьякон Ахилла дежурит на крыльце его дома; старый заяц, затея почтмейстерши, утро именин и стихи, пропетые в церкви, при новом протопопе и его порядках."),
      ("IV.8", None, "V.3", None, "The Petition in His Bosom", "Просьба за пазухой",
       "The tug at the captain's whisker, the postmistress's knife, a mistake in the dark, half of everything for the dying; then Part V begins: the Archpriest's return with his petition in his bosom, and the dog Kakvas.",
       "Выдранный ус капитана, нож почтмейстерши, ошибка впотьмах, всё вполовину для умирающей; затем начинается часть пятая: возвращение протопопа с просьбой за пазухой и собачка Каквас."),
      ("V.4", None, "V.9", None, "The Burial", "Погребение",
       "Akhilla's letters, the Archpriest's last confession, the sleepless night by his coffin, the reading over the dead and the burial of Savely Tuberozov; the deacon is stricken.",
       "Письма Ахиллы, последняя исповедь протопопа, ночь у гроба, чтение над усопшим и погребение Савелия Туберозова; дьякон уязвлён."),
      ("V.10", None, "V.20", None, "The Devil of Stargorod", "Старогородский черт",
       "A monument to Tuberozov, the eaten banknotes, the pyramid and the three sisters; and the nights of the Stargorod devil in the cemetery, the ditch and the police house, until the deacon's last hour and the last full stop.",
       "Памятник Туберозову, съеденные билеты, пирамида и три сестрицы; ночи старогородского чёрта на кладбище, в канаве и в полиции, до последнего часа дьякона и последней точки.")]

# accurate titles and blurbs written from the text (episodes_text.json) replace the first drafts above
_ET = json.load(open("episodes_text.json", encoding="utf-8"))
assert len(_ET) == len(EP)
EP = [(a, pa, b, pb, e["title"], e["title_ru"], e["blurb"], e["blurb_ru"]) for (a, pa, b, pb, *_), e in zip(EP, _ET)]

# the chapter list of an episode (for the YouTube description): "I.4 Title" for every chapter, plus the diary years inside I.5
DIARY = {42: ("1832-1835", "1832-1835"), 164: ("1841-1850", "1841-1850")}
para = {x["part"]: len(x["paragraphs"]) for x in src}


def chapters(a, pa, b, pb, ru):
    out = []
    i, j = K.index(a), K.index(b)
    for k in K[i:j + 1]:
        t = (RU if ru else EN)[k]
        first = pa if (k == a and pa) else 1
        out.append([k, first, f"{k} {t}"])
    return out


EPS = []
for a, pa, b, pb, t, tr, bl, blr in EP:
    e = {"title": t, "from_part": a, "to_part": b, "thumb_art": PART_ART[a if not pa else a], "blurb": bl, "title_ru": tr, "blurb_ru": blr}
    if pa: e["from_paragraph"] = pa
    if pb: e["to_paragraph"] = pb
    e["chapters"] = chapters(a, pa, b, pb, False)
    e["chapters_ru"] = chapters(a, pa, b, pb, True)
    EPS.append(e)
# episodes cut inside the diary chapter I.5 get the picture of a scene that lies in their range
art_at = {}
for sc in json.load(open("scenes_plan.json")):
    art_at.setdefault((sc["part"], sc["paragraph"]), sc["art"])
for e in EPS:
    if e.get("from_paragraph"):
        cand = [v for (p, q), v in art_at.items() if p == e["from_part"] and q >= e["from_paragraph"] and (e["to_part"] != p or q <= e.get("to_paragraph", 10 ** 6))]
        if cand: e["thumb_art"] = cand[0]

SUMMARY_EN = "Leskov's 1872 chronicle of a provincial cathedral town: the stern Archpriest Tuberozov, meek Father Zakhary and the giant Deacon Akhilla against the petty tyrants and new men of Stargorod."
DESC_EN = ("Stargorod, a provincial town of old Russia, in the 1860s. Its cathedral has three men: the Archpriest Savely Tuberozov, a stern, learned, lion-like old man who keeps a secret diary and cannot be silent "
           "before a lie; Father Zakhary Benefaktov, small and meek and wise in his own way; and Deacon Akhilla Desnitsyn, a giant with a child's heart, who rides, fights, weeps at sermons and murders long words. "
           "Around them: the lady of the district and her dwarf, a freethinking schoolteacher, a police captain, a fashionable excise officer's wife, and the clever, soulless intriguers sent from the capital who set out "
           "to remove the old Archpriest. Nikolai Leskov's Cathedral Folk (1872) is the first great chronicle of the Russian clergy, with comedy, tenderness, a famous diary and a great deal of Russian speech. "
           "In five parts and eighty-five chapters, with the English translation made for this edition, a full cast of voices and a picture for every scene.")
DESC_RU = ("Старгород, провинциальный городок старой России, 1860-е годы. В его соборе три лица: протопоп Савелий Туберозов, суровый, учёный старик с львиной гривой, который ведёт тайный дневник и не умеет молчать "
           "перед ложью; отец Захария Бенефактов, маленький, кроткий и по-своему мудрый; и дьякон Ахилла Десницын, великан с детским сердцем, который ездит верхом, дерётся, плачет над проповедями и коверкает длинные слова. "
           "Вокруг них: помещица и её карлик, вольнодумный учитель, исправник, модная акцизная дама и умные, бездушные интриганы, присланные из столицы, чтобы убрать старого протопопа. "
           "«Соборяне» Николая Лескова (1872) - первая большая хроника русского духовенства, с комедией, нежностью, знаменитым дневником и богатой русской речью. "
           "Пять частей и восемьдесят пять глав, английский перевод, сделанный для этого издания, полный состав голосов и картина к каждой сцене.")

B = {
    "slug": "cathedral-folk", "prefix": "Cathedral_Folk", "lang": "en", "title": "Cathedral Folk", "author": "Nikolai Leskov", "author_ru": "Николай Лесков", "year": 1872, "title_original": "Соборяне",
    "publication_note": "a chronicle in five parts, written in 1866-1872 and first published in 1872 in the magazine «Русский вестник»",
    "source_note": SRC_EN, "translated_from": "the Russian original", "parts": K, "names": EN, "art": {k: PART_ART[k] for k in K}, "figures": FIGURES, "scenes": scenes,
    "art_alt": ALT, "focus": FOCUS, "fx": FX, "glossary": gl, "thumb_art": PART_ART["I.1"], "thumb_position": "50% 45%", "thumb_sub": "A CHRONICLE<br>FULL-CAST AUDIOBOOK", "cover_bg": ["#2a3a5a", "#d88a6a"],
    "summary": SUMMARY_EN, "site_description": DESC_EN,
    "tags": ["Leskov", "Nikolai Leskov", "Cathedral Folk", "Soborjane", "audiobook", "full cast audiobook", "Russian literature", "classic literature", "novel", "public domain", "English audiobook", "Russian clergy"],
    "hashtags": "#Leskov #CathedralFolk #audiobook #classicliterature #russianliterature #publicdomain",
    "episodes": EPS,
    "ru": {"title": "Соборяне", "author": "Николай Лесков", "names": RU,
           "note": "Хроника 1872 года. Издание для чтения с оригинальными иллюстрациями.", "source_note": SRC_RU, "contents": "Содержание", "back": "О тексте",
           "small": "Текст находится в общественном достоянии. Названия глав и иллюстрации сделаны для этого издания. Набрано шрифтом Lora (SIL Open Font License).",
           "description": DESC_RU, "thumb_sub": "ХРОНИКА<br>АУДИОКНИГА ПО РОЛЯМ", "hashtags": "#Лесков #Соборяне #аудиокнига #русскаяклассика #общественноедостояние",
           "tags": ["Лесков", "Николай Лесков", "Соборяне", "аудиокнига", "аудиокнига на русском", "аудиокнига по ролям", "русская классика", "хроника", "слушать книгу"]},
}
used = {s["art"] for s in scenes}
assert used == set(NAMES), used ^ set(NAMES)
assert set(B["art"].values()) <= used and {f["art"] for f in FIGURES} <= used
json.dump(B, open("book.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("book.json:", len(scenes), "scenes,", len(used), "pictures,", len(FIGURES), "figures,", len(gl), "glossary entries,", len(EPS), "episodes")
