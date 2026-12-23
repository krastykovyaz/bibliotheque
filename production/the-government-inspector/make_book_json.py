#!/usr/bin/env python3
"""Writes book.json. Scene starts come from scenes.json (build_inputs.py); picture names from make_art.py; the figures of the PDF are placed before the scene that starts with
their picture."""
import json, os, sys
sys.dont_write_bytecode = True
os.chdir(os.path.dirname(os.path.abspath(__file__)))
from make_art import NAMES, SCENES

K = ["I", "II", "III", "IV", "V"]
EN = ["The News", "The Inn", "The Mayor’s House", "The Bribes", "The Letter"]
RU = ["Известие", "Трактир", "В доме городничего", "Взятки", "Письмо"]
ART = {"I": "01_officials", "II": "12_inn_osip", "III": "21_women_window", "IV": "31_officials_tiptoe", "V": "44_mayor_dreams"}
ALT = {
    "00_mirror": "A gilt mirror in candlelight shows a crooked, grimacing face: the epigraph, “Don’t blame the mirror if your own mug is crooked”",
    "00b_actors": "On a stage with red curtains and footlights stand the Mayor, his wife and daughter, and Khlestakov, as in the author’s remarks for the actors",
    "01_officials": "In the Mayor’s room the stout Mayor, pointing, addresses the Judge, the Trustee, the Superintendent of Schools, the Doctor and the Police Superintendent",
    "02_letter": "The Mayor holds out Chmykhov’s letter to the Trustee, the Judge and the Superintendent of Schools",
    "03_hospital_caps": "The Mayor instructs the fat Trustee and the Doctor; a clean white nightcap hangs between them",
    "04_court_geese": "The Mayor scolds the Judge about the geese that waddle in the courtroom",
    "04b_assessor": "The Mayor and the Judge discuss an assessor who smells of vodka, who stands holding his nose",
    "05_teachers": "The Mayor tells the timid Superintendent of Schools what is wrong with his teachers",
    "06_postmaster_news": "The Postmaster arrives, one arm raised, and the officials gather round the Mayor",
    "07_twins_burst": "Bobchinsky and Dobchinsky, short and round, burst in at an open door with raised arms, the officials staring",
    "08_inspector_inn": "The Mayor clutches his head at the news of an inspector at the inn; the officials stand in alarm",
    "09_mayor_constable": "The Mayor gives hurried orders to a policeman while the two Pyotr Ivanoviches beg to help",
    "10_hat_box": "The Mayor points at the policeman’s hat box, put on his head instead of a hat",
    "11_women_burst": "Anna Andreyevna and Marya Antonovna burst in with raised arms, the Mayor turning to them",
    "12_inn_osip": "In a bare inn room Osip lies across the bed beside a table with an empty bottle",
    "13_khlestakov_osip": "Khlestakov, hand raised, complains while his servant Osip stands sullenly in the inn room",
    "14_inn_servant": "Khlestakov orders the inn servant to bring dinner while Osip looks on",
    "15_dinner_soup": "Khlestakov claps his hands over a very small dinner while the servant points at the plates",
    "16_khlestakov_afraid": "Khlestakov shrinks back in fright as the door handle turns",
    "17_mayor_meets": "The Mayor and Khlestakov stare at each other in fear while Dobchinsky bows and Bobchinsky peeps round the door",
    "18_mayor_money": "The Mayor offers Khlestakov money from his own pocket; Dobchinsky waits behind",
    "18b_mayor_pleads": "The Mayor bows to Khlestakov and invites him to move to his own house",
    "19_bill": "Khlestakov, the inn servant with the bill, Osip and the Mayor in the inn room",
    "20_door_falls": "Bobchinsky falls through the door as Khlestakov and the Mayor turn round",
    "21_women_window": "Anna Andreyevna and Marya Antonovna watch from the window of the Mayor’s room",
    "22_dobchinsky_note": "Dobchinsky brings the Mayor’s note to Anna Andreyevna and her daughter",
    "23_mishka_sweeps": "The servant Mishka sweeps the room as Osip arrives carrying his master’s suitcase",
    "24_inspection_tour": "Khlestakov, the bowing Mayor, the Trustee, the Superintendent of Schools and the two Pyotr Ivanoviches after the tour of the town",
    "25_ladies_meet": "Khlestakov bows to Anna Andreyevna and Marya Antonovna, introduced by the Mayor",
    "26_khlestakov_boasts": "Khlestakov, hand high, boasts of his friendship with Pushkin before the astonished family",
    "27_watermelon": "Khlestakov boasts of the seven-hundred-rouble watermelon while the Mayor and officials tremble",
    "28_twins_admire": "Bobchinsky and Dobchinsky marvel at the great man before the ladies",
    "29_mayor_doubts": "The Mayor, thinking hard, talks with his wife and daughter",
    "30_osip_asked": "Anna Andreyevna questions Osip, who stands by the table with a coin held out",
    "30b_eyes_money": "Anna Andreyevna presses money on Osip and asks what eyes his master likes",
    "31_officials_tiptoe": "The officials tiptoe into the room in a bunch, one behind another, outside Khlestakov’s door",
    "32_judge_bribe": "The Judge, trembling, hands Khlestakov money across the table",
    "33_postmaster_bribe": "The Postmaster in uniform bows to Khlestakov over a sealed letter",
    "34_khlopov_cigar": "The terrified Superintendent of Schools is offered a cigar by Khlestakov",
    "35_zemlyanika_bribe": "The fat Trustee bows and offers Khlestakov money",
    "36_twins_request": "Bobchinsky and Dobchinsky ask Khlestakov to tell the Tsar about them",
    "37_khlestakov_writes": "At a table by candlelight Khlestakov writes a letter while Osip stands by",
    "37b_noise_door": "Derzhimorda holds back the petitioners at the door as Osip and Khlestakov look on",
    "38_merchants_gifts": "Three bearded merchants offer Khlestakov a tray, wine and sugar loaves",
    "39_women_petition": "Two women of the people beg Khlestakov for justice, their hands raised",
    "40_marya_khlestakov": "Khlestakov makes love to Marya Antonovna by the window",
    "41_anna_catches": "Anna Andreyevna catches Khlestakov with her daughter and points at him",
    "42_proposal": "Khlestakov takes Marya Antonovna’s hand before her parents, the Mayor bowing",
    "43_departure": "Khlestakov takes borrowed money from the Mayor before leaving, Osip and Anna Andreyevna by",
    "44_mayor_dreams": "The Mayor and his wife dream aloud of Petersburg and a general’s rank",
    "45_merchants_cringe": "The Mayor, pointing, rebukes three cringing merchants",
    "46_guests_gather": "Guests in frock coats and gowns gather round Anna Andreyevna and Marya Antonovna",
    "47_congratulations": "The Mayor with arm raised receives congratulations from the town’s notables",
    "47b_hubbub": "A hubbub of congratulations: arms are raised round the Mayor and his wife",
    "48_postmaster_letter": "The Postmaster rushes in with an opened letter before the Mayor and Anna Andreyevna",
    "49_letter_reading": "The officials crowd round the letter as the Superintendent of Schools reads it",
    "49b_letter_crowd": "The notables press round Korobkin as he reads Khlestakov’s letter",
    "50_mayor_rage": "The Mayor in a rage, both arms raised, before the shrinking Bobchinsky and Dobchinsky",
    "52_silent_scene": "The silent scene: the Mayor in the middle like a pillar with outstretched arms, the others frozen around him",
}
FIG = {"04_court_geese": ("The Judge’s geese", "Гуси судьи"), "07_twins_burst": ("Bobchinsky and Dobchinsky", "Бобчинский и Добчинский"), "08_inspector_inn": ("“An inspector!”", "«Ревизор!»"),
       "10_hat_box": ("A hat, or a box?", "Шляпа или коробка?"), "11_women_burst": ("Anna Andreyevna and Marya Antonovna", "Анна Андреевна и Марья Антоновна"),
       "13_khlestakov_osip": ("Khlestakov and Osip", "Хлестаков и Осип"), "15_dinner_soup": ("A very small dinner", "Очень скромный обед"), "17_mayor_meets": ("The Mayor meets Khlestakov", "Городничий и Хлестаков"),
       "22_dobchinsky_note": ("The note", "Записка"), "24_inspection_tour": ("After the tour of the town", "После осмотра города"), "27_watermelon": ("The seven-hundred-rouble watermelon", "Арбуз в семьсот рублей"),
       "30b_eyes_money": ("What eyes does your master like?", "Какие глаза любит ваш барин?"), "32_judge_bribe": ("The Judge’s loan", "Заём судьи"),
       "35_zemlyanika_bribe": ("The Trustee’s loan", "Заём попечителя"), "38_merchants_gifts": ("The merchants’ gifts", "Подношения купцов"), "40_marya_khlestakov": ("Khlestakov and Marya Antonovna", "Хлестаков и Марья Антоновна"),
       "42_proposal": ("“Bless us!”", "«Благословите!»"), "43_departure": ("The departure", "Отъезд"), "45_merchants_cringe": ("The merchants, now", "Купцы теперь"),
       "47_congratulations": ("Congratulations", "Поздравления"), "49_letter_reading": ("The letter", "Письмо"), "50_mayor_rage": ("“What are you laughing at?”", "«Чему смеетесь?»"),
       "52_silent_scene": ("The silent scene", "Немая сцена")}
D = [[0.5, 0.55], [0.3, 0.62], [0.72, 0.6]]
FOCUS = {n: D for n in ALT}
FOCUS.update({"52_silent_scene": [[0.5, 0.55], [0.22, 0.65], [0.8, 0.65]], "00_mirror": [[0.5, 0.5], [0.5, 0.3], [0.5, 0.7]]})
FX = {n: "flicker" for n in ("00_mirror", "00b_actors", "37_khlestakov_writes", "02_letter", "49_letter_reading", "49b_letter_crowd", "48_postmaster_letter")}

plan = SCENES
T = json.load(open("translation_en.json", encoding="utf-8"))
first_unit = {}
for p, n, name, _ in plan:
    first_unit.setdefault(name, (p, n))
figs = []
for name, (en, ru) in FIG.items():
    p, n = first_unit[name]
    after = max(1, sum(1 for t in T[p][:n - 1] if not t.startswith("§ ")))
    figs.append({"part": p, "after": after, "art": name, "caption": en, "caption_ru": ru})

gl, skip = [], ("the deeds of john the mason",)
for l in open("glossary_all.txt", encoding="utf-8").read().split("\n"):
    if "|" in l:
        a, b = [x.strip() for x in l.split("|", 1)]
        if a.lower() in skip:
            continue
        if a.startswith("St. Basil"):
            b = "A church feast day, used here as a date."
        gl.append([a, b])

# the notes page holds about sixty entries: keep those whose phrase occurs in the English text, the shortest explanations first
_all = " ".join(" ".join(v) for v in T.values()).lower()
_in = [g for g in gl if g[0].lower().split(",")[0] in _all or g[0].lower() in _all]
if len(_in) > 58:
    _drop = sorted(_in, key=lambda g: -len(g[1]))[:len(_in) - 58]
    _in = [g for g in _in if g not in _drop]
gl = _in

SRC_EN = ("Russian text from ru.wikisource.org («Ревизор (Гоголь)»: the cast page and Acts I-V; the text of the Academy of Sciences edition of Gogol’s Complete Works, vol. 4, Moscow-Leningrad 1951, "
          "the final text of 1842), compared word for word with az.lib.ru (the 1967 seven-volume edition): the two differ only in editorial spelling and a few words, and no scanning errors were found. "
          "The groups bracketed in the cast list (the two Pyotr Ivanoviches; Lyulyukov, Rastakovsky, Korobkin; the policemen) are set as one line each. The English translation was made for this edition, speech for speech; "
          "the scenes are the author’s «явления», and the Roman numeral of each act is the part number.")
SRC_RU = ("Текст из русской Викитеки («Ревизор (Гоголь)»: «Действующие лица» и «Действия» I—V; по изданию Академии наук: Н. В. Гоголь, Полное собрание сочинений, т. 4, М.—Л., 1951, окончательный "
          "текст 1842 года), сверенный слово в слово с az.lib.ru (издание 1967 года): тексты различаются только редакторской орфографией и несколькими словами, ошибок распознавания не найдено. "
          "Скобки в списке действующих лиц (оба Петра Ивановича; Люлюков, Растаковский, Коробкин; полицейские) переданы одной строкой. Английский перевод сделан для этого издания, реплика за репликой; "
          "явления — авторские, а римская цифра каждого действия — номер части.")

EP = [("I", "I", "07_twins_burst", "Act One: The News", "Действие первое: Известие",
       "Gogol’s epigraph, the characters and his remarks to the actors; then the Mayor tells the town’s officials that an inspector is coming, and two gossips announce that he is already at the inn.",
       "Эпиграф Гоголя, действующие лица и замечания для актёров; потом городничий сообщает чиновникам, что к ним едет ревизор, а два сплетника объявляют, что он уже в трактире."),
      ("II", "III", "27_watermelon", "Acts Two and Three: The Inn and the Mayor’s House", "Действия второе и третье: Трактир и дом городничего",
       "Khlestakov, a penniless clerk, is stuck in an inn without a kopeck; the terrified Mayor takes him for the inspector, moves him into his own house, and hears the most magnificent lies of his life.",
       "Хлестаков, безденежный чиновник, сидит в трактире без копейки; перепуганный городничий принимает его за ревизора, переселяет к себе и выслушивает самое великолепное враньё в своей жизни."),
      ("IV", "IV", "42_proposal", "Act Four: The Bribes", "Действие четвёртое: Взятки",
       "One after another the officials, merchants and petitioners come to “lend” money to the visitor; he courts the daughter and the mother in turn, is betrothed, and leaves in a hurry.",
       "Один за другим чиновники, купцы и просители «одалживают» гостю деньги; он ухаживает то за дочерью, то за матерью, объявляет себя женихом и поспешно уезжает."),
      ("V", "V", "52_silent_scene", "Act Five: The Letter", "Действие пятое: Письмо",
       "The Mayor dreams of Petersburg and a general’s rank, the town congratulates him, and the Postmaster brings an opened letter. Then a gendarme enters, and the play ends in its famous silent scene.",
       "Городничий мечтает о Петербурге и генеральском чине, город его поздравляет, а почтмейстер приносит вскрытое письмо. Потом входит жандарм, и пьеса кончается знаменитой немой сценой.")]

B = {
    "slug": "the-government-inspector", "prefix": "The_Government_Inspector", "lang": "en", "title": "The Government Inspector", "author": "Nikolai Gogol", "author_ru": "Николай Гоголь",
    "year": 1836, "title_original": "Ревизор", "publication_note": "a comedy in five acts, first performed in St Petersburg in 1836; the final text of 1842, with the epigraph, the remarks for the actors and the silent scene",
    "source_note": SRC_EN, "translated_from": "the Russian original",
    "text_note": "A play: the cast list, the speakers’ names and the stage directions are printed as in a script. In the audiobook every speaker has a voice of their own; the narrator reads only the settings and the stage directions.",
    "parts": K, "names": dict(zip(K, EN)), "art": ART, "figures": figs, "scenes": json.load(open("scenes.json")), "art_alt": ALT, "focus": FOCUS, "fx": FX,
    "glossary": gl, "thumb_art": "27_watermelon", "thumb_position": "50% 45%", "thumb_sub": "A COMEDY IN FIVE ACTS<br>FULL-CAST AUDIOBOOK", "cover_bg": ["#14202a", "#1c3a3a"],
    "summary": "A penniless clerk is mistaken for the government inspector in a district town: the Mayor and his officials bribe, flatter and betroth their way into a trap. Gogol’s comedy of 1836, complete, with a full cast.",
    "site_description": "In a district town the Mayor learns that an inspector is coming from Petersburg, incognito, to look into the town’s affairs, and every official has something to hide. Two gossips announce that he is already at the inn: a young man who has lost all his money at cards and cannot pay the bill. Khlestakov, a pleasant, empty-headed clerk, is quickly convinced that the town is afraid of him, and takes everything it offers: loans, bribes, the Mayor’s house, and the hand of the Mayor’s daughter. When the real inspector is announced at the end, the play stops in a silent scene. Gogol’s The Government Inspector (1836), complete in a new English translation, read by a full cast.",
    "tags": ["Gogol", "Nikolai Gogol", "The Government Inspector", "The Inspector General", "Revizor", "comedy", "play", "audiobook", "full cast audiobook", "Russian literature",
             "classic literature", "public domain", "English audiobook"],
    "hashtags": "#Gogol #GovernmentInspector #audiobook #classicliterature #russianliterature #publicdomain",
    "episodes": [{"title": t, "from_part": a, "to_part": b, "thumb_art": art, "blurb": bl, "title_ru": tr, "blurb_ru": blr} for a, b, art, t, tr, bl, blr in EP],
    "ru": {
        "title": "Ревизор", "author": "Николай Гоголь", "names": dict(zip(K, RU)),
        "note": "Комедия в пяти действиях (окончательный текст 1842 года) с эпиграфом, замечаниями для актёров и немой сценой. Издание для чтения с оригинальными иллюстрациями.",
        "source_note": SRC_RU, "contents": "Содержание", "back": "О тексте",
        "small": "Текст находится в общественном достоянии. Названия частей и иллюстрации сделаны для этого издания.",
        "description": "В уездный город едет ревизор из Петербурга, инкогнито, и у каждого чиновника есть что скрывать. Два сплетника объявляют, что он уже в трактире: молодой человек, проигравшийся в карты и не способный заплатить по счёту. Хлестаков, приятный пустоголовый чиновник, быстро убеждается, что город его боится, и берёт всё, что ему несут: деньги взаймы, взятки, дом городничего и руку дочери городничего. Когда в конце объявляют настоящего ревизора, пьеса застывает в немой сцене. Комедия Гоголя «Ревизор» (1836), полностью, в исполнении по ролям.",
        "thumb_sub": "КОМЕДИЯ В ПЯТИ ДЕЙСТВИЯХ<br>АУДИОКНИГА ПО РОЛЯМ", "hashtags": "#Гоголь #Ревизор #аудиокнига #русскаяклассика #общественноедостояние",
        "tags": ["Гоголь", "Николай Гоголь", "Ревизор", "комедия", "пьеса", "аудиокнига", "аудиокнига на русском", "аудиокнига по ролям", "русская классика", "школьная программа"],
    },
}
used = {s["art"] for s in B["scenes"]}
assert used == set(NAMES) == set(ALT) == set(FOCUS), (used ^ set(NAMES), set(ALT) ^ used)
assert set(B["art"].values()) <= used and set(FX) <= used and {f["art"] for f in figs} <= used
json.dump(B, open("book.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("book.json:", len(B["scenes"]), "scenes,", len(used), "pictures,", len(figs), "figures,", len(gl), "glossary entries")
