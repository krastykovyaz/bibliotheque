#!/usr/bin/env python3
"""From raw/units.json (the Russian text, made by clean_source.py) and tr/*.txt (our English, line for line: "<line number> <line>")
writes source_clean.json, translation_en.json, drama.json (the structure the PDF is set from), both voice scripts, both Gemini voice
files and book.json.  Run in this folder:  python clean_source.py && python build_inputs.py"""
import json, re
from make_art import REG

PREFIX = "The_Little_Tragedies"
PARTS = ["I", "II", "III", "IV"]
NAMES = {"I": "The Covetous Knight", "II": "Mozart and Salieri", "III": "The Stone Guest", "IV": "A Feast in Time of Plague"}
NAMES_RU = {"I": "Скупой рыцарь", "II": "Моцарт и Сальери", "III": "Каменный гость", "IV": "Пир во время чумы"}
FIXES = []          # (line number, wrong, right): no scanning errors were found

U = json.load(open("raw/units.json", encoding="utf-8"))
EN = {}
for p in PARTS:
    for l in open(f"tr/{p}.txt", encoding="utf-8").read().rstrip("\n").split("\n"):
        n, t = l.split(" ", 1)
        assert int(n) not in EN and t == t.strip() and t, l
        EN[int(n)] = t
n = 0
for u in U:
    if u["k"] == "line":
        n += 1
        u["n"] = n
        for no, bad, good in FIXES:
            if no == n:
                assert bad in u["t"]
                u["t"] = u["t"].replace(bad, good)
LINES = n
assert sorted(EN) == list(range(1, LINES + 1)), (LINES, len(EN))

# speaker heading in the Russian text -> (voice id, heading in English)
SPEAKERS = {
    "Альбер": ("ALBERT", "Albert"), "Иван": ("IVAN", "Ivan"), "Жид": ("SOLOMON", "Jew"), "Барон": ("BARON", "Baron"), "Герцог": ("DUKE", "Duke"),
    "Сальери": ("SALIERI", "Salieri"), "Моцарт": ("MOZART", "Mozart"),
    "Дон Гуан": ("DON_JUAN", "Don Juan"), "Лепорелло": ("LEPORELLO", "Leporello"), "Монах": ("MONK", "Monk"), "Дона Анна": ("DONA_ANNA", "Doña Anna"),
    "Первый гость": ("FIRST_GUEST", "First Guest"), "Первый": ("FIRST_GUEST", "First"), "Второй": ("SECOND_GUEST", "Second"), "Третий": ("THIRD_GUEST", "Third"),
    "Лаура": ("LAURA", "Laura"), "Дон Карлос": ("DON_CARLOS", "Don Carlos"), "Все": ("GUESTS", "All"), "Гость": ("GUESTS", "A Guest"), "Гости": ("GUESTS", "Guests"),
    "Статуя": ("STATUE", "Statue"),
    "Молодой человек": ("YOUNG_MAN", "Young Man"), "Председатель": ("WALSINGHAM", "Master of the Feast"), "Мери": ("MARY", "Mary"), "Луиза": ("LOUISA", "Louisa"),
    "Многие": ("REVELLERS", "Many"), "Несколько голосов": ("REVELLERS", "Several Voices"), "Женский голос": ("WOMAN", "A Woman’s Voice"), "Священник": ("PRIEST", "Priest"),
}
VOICES = {
    "NARRATOR": "Charon", "ALBERT": "Fenrir", "IVAN": "Iapetus", "SOLOMON": "Rasalgethi", "BARON": "Algenib", "DUKE": "Sadaltager",
    "SALIERI": "Orus", "MOZART": "Puck",
    "DON_JUAN": "Algieba", "LEPORELLO": "Sadachbia", "MONK": "Schedar", "DONA_ANNA": "Despina", "FIRST_GUEST": "Achird", "SECOND_GUEST": "Zubenelgenubi",
    "THIRD_GUEST": "Iapetus", "LAURA": "Aoede", "DON_CARLOS": "Alnilam", "GUESTS": "Umbriel", "STATUE": "Algenib",
    "YOUNG_MAN": "Achird", "WALSINGHAM": "Orus", "MARY": "Leda", "LOUISA": "Kore", "REVELLERS": "Umbriel", "WOMAN": "Zephyr", "PRIEST": "Schedar",
}

# stage directions, remarks and the other words that are not verse lines
DIRS = {
    "(Сцены из Ченстоновой трагикомедии: The covetous Knight)": "(Scenes from Chenstone’s tragicomedy: The covetous Knight)",
    "(Из вильсоновой трагедии: The city of the plague)": "(From Wilson’s tragedy: The city of the plague)",
    "Сцена I": "Scene I", "Сцена II": "Scene II", "Сцена III": "Scene III", "Сцена IV": "Scene IV",
    "В башне.": "In a tower.", "Альбер и Иван": "Albert and Ivan", "Иван подает ему шлем.": "Ivan hands him the helmet.", "Стучат в дверь.": "A knock at the door.",
    "Входит жид.": "Enter a Jew.", "Жид уходит.": "Exit the Jew.", "Подвал.": "A vault.", "(Смотрит на свое золото.)": "(He looks at his gold.)",
    "(Хочет отпереть сундук.)": "(He is about to unlock a chest.)", "(Отпирает сундук.)": "(He unlocks the chest.)", "(Всыпает деньги.)": "(He pours in the money.)",
    "(Зажигает свечи и отпирает сундуки один за другим.)": "(He lights candles and unlocks the chests one after another.)", "Во дворце.": "In the palace.",
    "Альбер, герцог": "Albert, the Duke", "(Смотрит в окно.)": "(He looks out of the window.)", "Альбер уходит; входит барон.": "Exit Albert; enter the Baron.",
    "(сыну)": "(to the son)", "Альбер бросается в комнату.": "Albert rushes into the room.", "(Бросает перчатку, сын поспешно ее подымает.)": "(He throws down his glove; his son hastily picks it up.)",
    "(Сыну.)": "(To the son.)", "(отымает ее).": "(takes it from him).", "(a parte)": "(aside)", "(Альбер выходит.)": "(Albert goes out.)",
    "Комната.": "A room.", "Входит Моцарт.": "Enter Mozart.", "Входит слепой старик со скрыпкой.": "Enter a blind old man with a fiddle.",
    "Старик играет арию из Дон-Жуана; Моцарт хохочет.": "The old man plays an air from Don Giovanni; Mozart roars with laughter.", "Старик уходит.": "Exit the old man.",
    "(за фортепиано)": "(at the piano)", "(Играет.)": "(He plays.)", "(Уходит.)": "(Exit.)", "Особая комната в трактире; фортепиано.": "A private room at an inn; a piano.",
    "Моцарт и Сальери за столом.": "Mozart and Salieri at table.", "(Бросает яд в стакан Моцарта.)": "(He drops poison into Mozart’s glass.)", "(Пьет.)": "(He drinks.)",
    "(бросает салфетку на стол)": "(throws his napkin on the table)", "(Идет к фортепиано.)": "(He goes to the piano.)", "(Один.)": "(Alone.)",
    "Дон Гуан и Лепорелло": "Don Juan and Leporello", "(задумчиво)": "(pensively)", "Входит монах.": "Enter a monk.", "Входит Дона Анна.": "Enter Doña Anna.",
    "Дона Анна идет за монахом.": "Doña Anna follows the monk.", "Комната. Ужин у Лауры.": "A room. Supper at Laura’s.", "(Поет.)": "(She sings.)",
    "(встает)": "(rises)", "Выходят. Лаура останавливает Дон Карлоса.": "They go out. Laura stops Don Carlos.", "Лаура делает утвердительно знак.": "Laura nods yes.",
    "Стучат.": "A knock.", "(Отпирает двери, входит Дон Гуан.)": "(She unlocks the door; enter Don Juan.)", "(Лаура кидается ему на шею.)": "(Laura throws herself on his neck.)",
    "(Целует ее.)": "(He kisses her.)", "(ее не слушая)": "(not listening to her)", "Бьются.": "They fight.", "(Кидается на постелю.)": "(She flings herself on the bed.)",
    "Дон Карлос падает.": "Don Carlos falls.", "(осматривает тело)": "(examining the body)", "Памятник командора.": "The Commander’s monument.",
    "Лепорелло входит.": "Enter Leporello.", "(кивая головой)": "(nodding his head)", "Статуя кивает головой в знак согласия.": "The statue nods its head in assent.",
    "(Статуе.)": "(To the statue.)", "Статуя кивает опять.": "The statue nods again.", "Комната Доны Анны.": "Doña Anna’s room.", "Дон Гуан и Дона Анна.": "Don Juan and Doña Anna.",
    "(про себя)": "(to himself)", "(падая)": "(falling)", "(Слабо.)": "(Faintly.)", "(целуя ей руки)": "(kissing her hands)", "(Уходит и вбегает опять.)": "(He goes out and runs back in.)",
    "Входит статуя командора.": "Enter the statue of the Commander.", "Дона Анна падает.": "Doña Anna falls.", "Проваливаются.": "They sink into the earth.",
    "Улица. Накрытый стол. Несколько пирующих мужчин и женщин.": "A street. A table laid. Several men and women feasting.", "Все пьют молча.": "All drink in silence.",
    "(поет)": "(sings)", "Едет телега, наполненная мертвыми телами. Негр управляет ею.": "A cart filled with dead bodies drives past. A black man drives it.",
    "(приходя в чувство)": "(coming to her senses)", "Входит старый священник.": "Enter an old priest.",
    "Уходит. Пир продолжается. Председатель остается, погруженный в глубокую задумчивость.": "He goes out. The feast continues. The Master of the Feast remains, sunk in deep thought.",
}
EPI = ["Leporello. O statua gentilissima", "Del gran' Commendatore!..", "...Ah, Padrone!"]
EPI_EN = ["Leporello. O statua gentilissima", "Del gran’ Commendatore!..", "...Ah, Padrone!"]


def tr(t, lang):
    return t if lang == "ru" else DIRS[t]


# ---- blocks: the same list for both languages (a block is one paragraph of the reading text)
def blocks(lang):
    """[{"part", "type": sub|epi|head|star|dir|speech, ...}]"""
    out, cur, who, i = [], None, None, 0
    while i < len(U):
        u, k = U[i], U[i]["k"]
        i += 1
        p = u["part"]
        if k == "title":
            cur, who = None, None
        elif k == "sub":
            out.append({"part": p, "type": "sub", "t": tr(u["t"], lang)})
        elif k == "epi":
            if out[-1]["type"] != "epi":
                out.append({"part": p, "type": "epi", "lines": [], "src": "Don Giovanni."})
            out[-1]["lines"].append((EPI if lang == "ru" else EPI_EN)[len(out[-1]["lines"])])
            assert u["t"] == EPI[len(out[-1]["lines"]) - 1]
        elif k == "epiw":
            assert u["t"] == "Don Giovanni."
        elif k == "head":
            out.append({"part": p, "type": "head", "t": tr(u["t"], lang)})
            cur, who = None, None
        elif k == "sp":
            sid, name = SPEAKERS[u["t"]]
            who = (sid, u["t"] if lang == "ru" else name)
            cur = {"part": p, "type": "speech", "who": sid, "name": who[1], "rem": tr(u["rem"], lang) if u["rem"] else "", "items": []}
            out.append(cur)
        elif k == "dir":
            # a direction inside a speech (more verse of the same speaker follows) stays in the speech
            j = i
            while j < len(U) and U[j]["k"] == "dir":
                j += 1
            if cur is not None and j < len(U) and U[j]["k"] == "line":
                cur["items"].append({"dir": tr(u["t"], lang)})
            else:
                out.append({"part": p, "type": "dir", "t": tr(u["t"], lang)})
                cur = None
        elif k == "gap":
            if u["star"]:
                out.append({"part": p, "type": "star"})
            cur = None
        elif k == "line":
            if cur is None:          # after a stanza break the same speaker goes on
                cur = {"part": p, "type": "speech", "who": who[0], "name": "", "rem": "", "items": []}
                out.append(cur)
            cur["items"].append({"n": u["n"], "t": u["t"] if lang == "ru" else EN[u["n"]], "cont": bool(u.get("cont"))})
    return out


B_RU, B_EN = blocks("ru"), blocks("en")
shape = lambda bs: [(b["part"], b["type"], b.get("who"), [(x.get("n"), "dir" in x) for x in b.get("items", [])]) for b in bs]
assert shape(B_RU) == shape(B_EN)
assert [x["n"] for b in B_RU if b["type"] == "speech" for x in b["items"] if "n" in x] == list(range(1, LINES + 1))
used = {u["t"] for u in U if u["k"] in ("dir", "sub", "head")} | {u["rem"] for u in U if u["k"] == "sp" and u["rem"]} | {"(Сыну.)"}
assert used == set(DIRS), (used - set(DIRS), set(DIRS) - used)


# ---- plain paragraphs (the site's reading text); stage directions stand in parentheses there, since plain text has no italics
def paren(t):
    return t if t.startswith("(") else f"({t})"


def plain(b):
    if b["type"] in ("sub", "head"):
        return "§ " + b["t"]
    if b["type"] == "star":
        return "§ *"
    if b["type"] == "epi":
        return "\n".join(b["lines"] + [b["src"]])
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
INLINE = re.compile(r"(\((?:Сыну|To the son)\.\))")


def spoken(t):
    return t[1:-1] if t.startswith("(") and t.endswith(")") else t[1:-2] + "." if t.startswith("(") and t.endswith(").") else t


def script(lang, bs, intro, titles):
    rows, line_row = [], {}

    def add(part, par, speaker, text):
        rows.append({"id": len(rows) + 1, "part": part, "paragraph": par, "speaker": speaker, "text": text})

    def sent(t):          # English only: the narrator's sentences are capitalised and closed; the Russian words are left as they are
        if lang == "ru":
            return t
        t = t[0].upper() + t[1:]
        return t if t[-1] in ".!?" else t + "."
    add("I", 0, "NARRATOR", intro)
    seen, par = set(), 0
    for b in bs:
        p = b["part"]
        if p not in seen:
            seen.add(p)
            par = 0
            add(p, 0, "NARRATOR", titles[p] + ".")
        par += 1
        if b["type"] in ("head", "dir", "sub"):
            add(p, par, "NARRATOR", sent(spoken(b["t"])))
        elif b["type"] == "epi":
            add(p, par, "NARRATOR", " ".join(b["lines"] + [b["src"]]))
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
                    buf.append(pieces[0].strip())
                    flush()
                    add(p, par, "NARRATOR", sent(spoken(pieces[1])))
                    buf.append(pieces[2].strip())
            flush()
    return rows, line_row


# ---- scenes: (first verse line, picture)
SCENES = [
    (1, "01_helmet"), (25, "02_tourney"), (64, "03_moneylender"), (133, "04_poison_offer"), (168, "05_no_wine"), (192, "06_cellar"), (229, "07_widow"),
    (264, "08_candles"), (312, "09_duke"), (394, "10_glove"), (435, "11_keys"),
    (443, "12_salieri"), (468, "13_burning"), (509, "14_fiddler"), (544, "15_piano"), (587, "16_isora"), (613, "17_inn"), (626, "18_black_man"),
    (668, "19_glass"), (678, "20_requiem"),
    (705, "21_gates"), (748, "22_monk"), (840, "21_gates"), (854, "23_supper"), (910, "24_balcony"), (958, "25_duel"), (1020, "26_monument"), (1074, "27_kneeling"),
    (1154, "28_nod"), (1219, "29_anna_room"), (1305, "30_confession"), (1386, "31_statue"),
    (1398, "32_feast"), (1431, "33_mary"), (1486, "34_village"), (1504, "35_cart"), (1540, "36_hymn"), (1576, "37_priest"), (1630, "38_thought"),
]
SCENE_LINES = {a for a, _ in SCENES}
rows, at = script("en", B_EN, "The Little Tragedies. By Alexander Pushkin.", NAMES)
rows_ru, at_ru = script("ru", B_RU, "Александр Пушкин. Маленькие трагедии.", NAMES_RU)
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
assert {r["speaker"] for r in rows} == set(VOICES), ({r["speaker"] for r in rows} ^ set(VOICES))
for path in ("voices_gemini_en.json", "voices_gemini.json"):
    json.dump({k: {"voice": v, "style": ""} for k, v in VOICES.items()}, open(path, "w"), indent=1)

# a scene starts on the row where its first line is spoken; if only a heading / direction rows stand before it, on those
scene_ids = {}
for a, art in SCENES:
    i = at[a] - 1
    while i > 0 and rows[i - 1]["speaker"] == "NARRATOR" and rows[i - 1]["part"] == rows[i]["part"]:
        i -= 1
    scene_ids[a] = rows[i]["id"]

# ---- PDF pictures: (verse line, picture, caption, caption_ru) -> after the paragraph that holds the line
FIGURES = [
    (30, "02_tourney", "“And flung the Count some twenty paces off.”", "«И бросил графа на двадцать шагов»."),
    (92, "03_moneylender", "“Or is the word of a knight too little for you?”", "«Иль рыцарского слова тебе… мало?»"),
    (271, "08_candles", "“I am a king!”", "«Я царствую!..»"),
    (413, "10_glove", "“A son took up the challenge of his old father!”", "«Сын принял вызов старого отца!»"),
    (508, "12_salieri", "“O Mozart, Mozart!”", "«О Моцарт, Моцарт!»"),
    (533, "14_fiddler", "“Give us something out of Mozart!”", "«Из Моцарта нам что-нибудь!»"),
    (612, "16_isora", "“Pass over this day into the cup of friendship.”", "«Переходи сегодня в чашу дружбы»."),
    (678, "20_requiem", "“My Requiem.”", "«Мой Requiem»."),
    (753, "21_gates", "“We’ve reached the gates of Madrid!”", "«Достигли мы ворот Мадрита!»"),
    (878, "23_supper", "“Hand me the guitar.”", "«Подайте мне гитару»."),
    (973, "25_duel", "“Oh! Oh! Juan!”", "«Ай! Ай! Гуан!..»"),
    (1096, "27_kneeling", "“Here at your feet I beg you to forgive me.”", "«У ваших ног прощенья умоляю»."),
    (1215, "28_nod", "“The statue nods again.”", "«Статуя кивает опять»."),
    (1387, "31_statue", "“I have come at your call.”", "«Я на зов явился»."),
    (1423, "32_feast", "“Let us then drink in silence to his honour.”", "«Пускай в молчанье мы выпьем в честь его»."),
    (1470, "34_village", "“Now the church is all deserted.”", "«Ныне церковь опустела»."),
    (1511, "35_cart", "“Listen: I hear the sound of wheels!”", "«Послушайте: я слышу стук колес!»"),
    (1591, "37_priest", "“A godless feast, and godless madmen you!”", "«Безбожный пир, безбожные безумцы!»"),
]
figs = []
for line, art, cap, cap_ru in FIGURES:
    j = next(i for i, b in enumerate(B_EN) if any(x.get("n") == line for x in b.get("items", [])))
    p = B_EN[j]["part"]
    # build_pdf counts only the paragraphs that are not "§ " ones
    after = sum(1 for b, t in zip([b for b in B_EN if b["part"] == p], T_EN[p]) if not t.startswith("§ ") and B_EN.index(b) <= j)
    figs.append({"part": p, "after": after, "art": art, "caption": cap, "caption_ru": cap_ru})

SRC_RU = ("Текст с ilibrary.ru, сверен с изданием: А. С. Пушкин, Собрание сочинений в 10 томах (М.: ГИХЛ, 1959—1962), т. 4 "
          "(Русская виртуальная библиотека, rvb.ru).")
book = {
    "slug": "the-little-tragedies", "prefix": PREFIX, "lang": "en", "title": "The Little Tragedies",
    "author": "Alexander Pushkin", "author_ru": "Александр Пушкин", "year": 1830, "title_original": "Маленькие трагедии",
    "publication_note": "four short plays in verse written at Boldino in the autumn of 1830",
    "source_note": "Russian text from ilibrary.ru, checked against A. S. Pushkin, Collected Works in 10 volumes (Moscow, 1959-1962), vol. 4 (rvb.ru).",
    "translated_from": "the Russian original",
    "text_note": "A new English translation from the Russian original, line for line, mostly in blank verse; the songs are unrhymed. The subtitles of the first and last plays are Pushkin’s own.",
    "parts": PARTS, "names": NAMES, "art": {"I": "01_helmet", "II": "15_piano", "III": "26_monument", "IV": "36_hymn"}, "figures": figs,
    "scenes": [{"id": scene_ids[a], "art": art} for a, art in SCENES],
    "art_alt": {k: v[1] for k, v in REG.items()}, "focus": {k: v[2] for k, v in REG.items()}, "fx": {k: v[3] for k, v in REG.items() if v[3]},
    "episodes": [
        {"title": "The Covetous Knight. Mozart and Salieri", "title_ru": "Скупой рыцарь. Моцарт и Сальери", "from_part": "I", "to_part": "II", "thumb_art": "08_candles",
         "blurb": "A young knight cannot pay for a new helmet while his father pours gold into chests in a locked vault. And in Vienna the composer Salieri, who has served music all his life, sits down to dinner with Mozart.",
         "blurb_ru": "Молодому рыцарю не на что купить новый шлем, а его отец ссыпает золото в сундуки в тайном подвале. А в Вене композитор Сальери, всю жизнь служивший музыке, садится обедать с Моцартом."},
        {"title": "The Stone Guest. A Feast in Time of Plague", "title_ru": "Каменный гость. Пир во время чумы", "from_part": "III", "to_part": "IV", "thumb_art": "31_statue",
         "blurb": "Don Juan comes back to Madrid without the King’s leave and falls in love with the widow of the man he killed. Then, in a city struck by plague, a company of revellers lays a table in the open street.",
         "blurb_ru": "Дон Гуан самовольно возвращается в Мадрид и влюбляется во вдову убитого им командора. А в зачумлённом городе компания пирует за столом прямо на улице."},
    ],
    "glossary": [
        ["Chenstone", "Pushkin ascribes the first play to a tragicomedy by William Shenstone, who wrote no such work."],
        ["Wilson", "John Wilson, whose drama The City of the Plague (1816) gave Pushkin the scene of the last play."],
        ["Jew", "in The Covetous Knight the Russian mostly uses an insulting word for a Jew, both in the speeches and as the name over the moneylender’s lines."],
        ["ducat, doubloon", "gold coins."],
        ["Gluck, Piccinni", "rival opera composers in Paris in the 1770s; Gluck wrote Iphigenia."],
        ["voi che sapete", "Cherubino’s song in Mozart’s Marriage of Figaro."],
        ["Beaumarchais", "French playwright; Salieri’s opera Tarare is set to his words."],
        ["Isora", "a woman of Salieri’s past, known only from this play."],
        ["Buonarroti", "Michelangelo, of whom a legend said that he killed a model."],
        ["Requiem", "the Mass for the dead; Mozart left his unfinished in 1791."],
        ["epigraph", "from Da Ponte’s libretto for Don Giovanni: “O most kind statue of the great Commander!.. Ah, master!”"],
        ["Escorial", "the palace and monastery of the Spanish kings near Madrid."],
        ["Master of the Feast", "the one chosen to preside over the table and give the toasts."],
    ],
    "thumb_art": "31_statue", "thumb_position": "50% 50%", "thumb_sub": "FOUR PLAYS IN VERSE<br>FULL-CAST AUDIOBOOK", "cover_bg": ["#171a35", "#2a1a2c"],
    "summary": "A miser in his vault, a composer who has carried poison for eighteen years, Don Juan before a widow and a statue, a feast in a city of the plague: Pushkin’s four short verse plays of 1830, complete, with a full cast.",
    "site_description": "In the autumn of 1830, shut in at his country estate of Boldino by a cholera quarantine, Pushkin wrote four very short plays in verse. A young knight and his miserly father; Mozart and the envious Salieri; Don Juan and the stone statue of the man he killed; revellers feasting in a city of the plague. Each turns on a single passion pressed to its end. The complete cycle in a new English translation that follows the Russian line for line.",
    "tags": ["Pushkin", "Alexander Pushkin", "The Little Tragedies", "Mozart and Salieri", "The Stone Guest", "The Miserly Knight", "A Feast in Time of Plague",
             "Don Juan", "verse drama", "audiobook", "full cast audiobook", "classic literature", "Russian literature", "public domain", "English audiobook"],
    "hashtags": "#Pushkin #audiobook #MozartAndSalieri #russianliterature #publicdomain",
    "ru": {
        "title": "Маленькие трагедии", "author": "Александр Пушкин", "names": NAMES_RU,
        "note": "«Скупой рыцарь», «Моцарт и Сальери», «Каменный гость», «Пир во время чумы». Издание для чтения с оригинальными иллюстрациями.",
        "source_note": SRC_RU, "contents": "Содержание", "back": "О тексте",
        "small": "Текст находится в общественном достоянии. Иллюстрации сделаны для этого издания.",
        "description": "Осенью 1830 года, запертый холерным карантином в Болдине, Пушкин написал четыре коротких пьесы в стихах. Скупой отец и сын-рыцарь; Моцарт и завистник Сальери; Дон Гуан и каменная статуя убитого им командора; пир в зачумлённом городе. В каждой одна страсть доходит до предела. Полный цикл, читают разные голоса.",
        "thumb_sub": "ЧЕТЫРЕ ПЬЕСЫ В СТИХАХ<br>АУДИОКНИГА", "hashtags": "#Пушкин #аудиокнига #МаленькиеТрагедии #МоцартиСальери #русскаяклассика",
        "tags": ["Пушкин", "Александр Пушкин", "Маленькие трагедии", "Моцарт и Сальери", "Скупой рыцарь", "Каменный гость", "Пир во время чумы", "аудиокнига",
                 "русская классика", "школьная программа"],
    },
}
json.dump(book, open("book.json", "w", encoding="utf-8"), ensure_ascii=False, indent=2)
cyr = lambda s: len(re.findall(r"[А-Яа-яЁё́]+(?:-[А-Яа-яЁё́]+)*", s))
lat = lambda s: len(re.findall(r"[A-Za-zÀ-ÿ]+(?:[’'-][A-Za-z]+)*", s))
wr, we = sum(cyr(r["text"]) for r in rows_ru), sum(lat(r["text"]) for r in rows)
print(f"{LINES} lines (RU = EN); words spoken RU {wr}, EN {we} (about {we/150:.0f} min); {len(rows)} rows; {len(REG)} pictures, {len(SCENES)} scenes")
cnt = {p: sum(1 for u in U if u['k'] == 'line' and u['part'] == p) for p in PARTS}
print("lines", cnt, "| EN minutes at 150 wpm", {p: round(sum(lat(r['text']) for r in rows if r['part'] == p) / 150, 1) for p in PARTS})
ids = [s["id"] for s in book["scenes"]] + [len(rows) + 1]
gaps = [sum(lat(r["text"]) for r in rows[a - 1:b - 1]) / 150 for a, b in zip(ids, ids[1:])]
assert ids == sorted(set(ids)), ids
print(f"scene length min {min(gaps):.1f}, max {max(gaps):.1f} minutes")
