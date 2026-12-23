#!/usr/bin/env python3
"""Writes book.json. Scene starts come from scenes.json (build_inputs.py)."""
import json
from make_art import PICTURES

P = "The_Shot"
K = ["I", "II"]
EN = ["Silvio", "The Count"]
RU = ["Сильвио", "Граф"]
ALT = {
    "01_hut": "Silvio in a black frock coat cleaning a pistol at a table in his bare clay-walled room, the walls pitted with bullet holes like honeycomb, a rack of pistols on the wall, an old soldier by the stove",
    "02_faro": "Officers around a green card table lit by two candelabra; Silvio, pale, deals, while a young officer in a blue jacket hurls a brass candlestick",
    "03_ace": "Silvio in the sunny yard aiming at an ace of spades pasted to the gate, riddled with bullet holes, two officers watching",
    "04_postday": "The regimental office on post-day: officers reading letters, Silvio in the middle with a torn seal and blazing eyes",
    "05_pipes": "Silvio and the narrator smoking pipes across a table in the stripped, bullet-pocked room, one candle between them",
    "06_redcap": "Silvio in the red cap with a gold tassel and a bullet hole above the brow, beside an open box lit by a candle",
    "07_ball": "A ball under candle chandeliers: Silvio and a young hussar face to face, ladies gasping with their hands to their faces",
    "08_cherries": "A dawn field: Silvio with his pistol lowered and his seconds on one side, the young officer on the other holding a cap of cherries, cherries scattered in the grass",
    "09_letter": "Silvio striding up and down the bare room, his cap flung to the floor, the narrator seated at a table with the letter",
    "10_solitude": "The narrator alone at a candlelit table in a country house on a winter evening, a decanter beside him, stars in the window",
    "11_manor": "The narrator walking up the avenue at sunset to the Count's pillared country house",
    "12_study": "The Count's study: bookcases with bronze busts, a marble fireplace, the narrator pointing at a Swiss landscape with two bullet holes, one on the other, the Count and Countess seated near",
    "13_fly": "Silvio in his room firing at a fly on the wall, his servant Kuzka beside him, a smoking mark where the fly was",
    "14_return": "Silvio, dusty and bearded, by the fireplace of the Count's study at night; the Count stands pale on the other side",
    "15_masha": "The Countess clinging to her husband while Silvio, his pistol pointing at the floor, looks at them; the Swiss picture on the wall",
}
FOCUS = {"01_hut": [[0.40, 0.55], [0.72, 0.2], [0.16, 0.7]], "02_faro": [[0.5, 0.42], [0.64, 0.45], [0.27, 0.5]],
         "03_ace": [[0.43, 0.5], [0.72, 0.32], [0.15, 0.7]], "04_postday": [[0.5, 0.6], [0.15, 0.62], [0.9, 0.6]],
         "05_pipes": [[0.66, 0.5], [0.35, 0.52], [0.5, 0.6]], "06_redcap": [[0.44, 0.42], [0.44, 0.78], [0.76, 0.62]],
         "07_ball": [[0.5, 0.65], [0.18, 0.75], [0.82, 0.75]], "08_cherries": [[0.3, 0.72], [0.74, 0.72], [0.5, 0.3]],
         "09_letter": [[0.55, 0.6], [0.23, 0.62], [0.7, 0.92]], "10_solitude": [[0.4, 0.66], [0.5, 0.58], [0.82, 0.2]],
         "11_manor": [[0.5, 0.4], [0.5, 0.88], [0.8, 0.6]], "12_study": [[0.31, 0.45], [0.78, 0.74], [0.16, 0.75]],
         "13_fly": [[0.8, 0.45], [0.55, 0.62], [0.28, 0.76]], "14_return": [[0.62, 0.68], [0.24, 0.74], [0.37, 0.3]],
         "15_masha": [[0.3, 0.72], [0.62, 0.7], [0.78, 0.3]]}
FX = {"01_hut": "flicker", "02_faro": "flicker", "05_pipes": "flicker", "06_redcap": "flicker", "10_solitude": "flicker", "14_return": "flicker"}

SRC_EN = ("Russian text from ru.wikisource.org (Complete Works of Pushkin, 1977-79, vol. 6), compared with the copy at az.lib.ru; no corrections were needed. "
          "The two epigraphs open part I. The English translation was made for this edition.")
SRC_RU = ("Текст из русской Викитеки (по Полному собранию сочинений Пушкина, 1977-79, т. 6), сверен с копией на az.lib.ru; исправлений не потребовалось. "
          "Два эпиграфа открывают первую часть. Части и иллюстрации сделаны для этого издания.")

scenes = json.load(open("scenes.json"))
B = {
    "slug": "the-shot",
    "prefix": P,
    "lang": "en",
    "title": "The Shot",
    "author": "Alexander Pushkin",
    "author_ru": "Александр Пушкин",
    "year": 1830,
    "title_original": "Выстрел",
    "publication_note": "written in Boldino in autumn 1830; first published in 1831 in «The Tales of the Late Ivan Petrovich Belkin», where it is credited to Lieutenant-Colonel I. L. P.",
    "source_note": SRC_EN,
    "translated_from": "the Russian original",
    "parts": K,
    "names": dict(zip(K, EN)),
    "art": {"I": "01_hut", "II": "10_solitude"},
    "figures": [
        {"part": "I", "after": 4, "art": "02_faro", "caption": "The bank at faro", "caption_ru": "Банк за картами"},
        {"part": "I", "after": 19, "art": "06_redcap", "caption": "The cap shot through", "caption_ru": "Простреленная шапка"},
        {"part": "I", "after": 22, "art": "08_cherries", "caption": "Cherries at dawn", "caption_ru": "Черешни на рассвете"},
        {"part": "II", "after": 4, "art": "12_study", "caption": "The Count’s study", "caption_ru": "Кабинет графа"},
        {"part": "II", "after": 13, "art": "13_fly", "caption": "“Kuzka, a pistol!”", "caption_ru": "«Кузька, пистолет!»"},
        {"part": "II", "after": 28, "art": "15_masha", "caption": "“Get up, Masha”", "caption_ru": "«Встань, Маша»"},
    ],
    "scenes": scenes,
    "art_alt": ALT,
    "focus": FOCUS,
    "fx": FX,
    "glossary": [
        ["Lieutenant-Colonel I. L. P.", "the narrator. In «The Tales of the Late Ivan Petrovich Belkin» each tale is said to have been heard from someone, and the publisher names the source of this one as a lieutenant-colonel with these initials."],
        ["***, R***, asterisks", "Pushkin hides the names of the town, the regiment and the lieutenant, as was the custom."],
        ["hussars", "light cavalry in showy uniforms, famous for dash, drinking and duels."],
        ["open house, open table", "a household where officers might come to dine or spend the evening without an invitation."],
        ["faro (“a bank”)", "a card game. The keeper of the bank deals; the punters stake money on cards and turn down a corner of a card to double the stake; the banker keeps the score in chalk on the table."],
        ["Excellency", "“ваше сиятельство”, the form of address for a count or a prince."],
        ["slap in the face", "the gravest insult an officer could suffer; honour demanded a duel."],
        ["second", "a friend who acts for a duellist, measures the ground and sees that the rules are kept."],
        ["twelve paces, lots, “the shot is owing”", "the opponents stand twelve paces apart; lots decide who shoots first. A man who has fired and missed may be shot at in turn, and a shot he has not yet used remains owing to him: Silvio’s shot is a debt."],
        ["bonnet de police", "French for the plain forage cap an officer wore off parade."],
        ["Burtsov and Denis Davydov", "Alexei Burtsov was a hussar famed as a carouser; his friend, the hussar poet Denis Davydov, wrote verses about him."],
        ["Etairists, Ypsilanti, Skulyany", "in 1821 Alexander Ypsilanti, a Russian officer of Greek descent, led an uprising against the Turks, in the name of the secret society of Etairists. It was crushed at the Prut, near Skulyany, in June 1821."],
        ["verst", "about 1.07 kilometres."],
        ["post-day", "in the provinces letters and newspapers came by post on fixed days, here Tuesday and Friday."],
        ["rittmeister (captain of cavalry)", "a cavalry captain."],
        ["Kirilovna", "the housekeeper’s patronymic (daughter of Kirill), used as her name."]],
    "thumb_art": "08_cherries",
    "thumb_position": "50% 60%",
    "thumb_sub": "A TALE<br>FULL-CAST AUDIOBOOK",
    "cover_bg": ["#101630", "#3a4a2e"],
    "summary": "A garrison town, a card table, a brass candlestick and a man who would not fight. Silvio, the finest pistol shot in the regiment, keeps an old score for six years, and its last chapter is played out in a rich country house.",
    "site_description": "Officers in a small garrison town admire the mysterious Silvio, a retired hussar who lives modestly, gives splendid dinners and does nothing but shoot at walls. When an officer throws a candlestick at him and he does not challenge the man, his reputation suffers. Then, on the eve of his departure, he tells the narrator why. Years later, in a remote village, the narrator hears the other half of the story from the Count himself, in the very study where a picture hangs shot through by two bullets, one on top of the other. Pushkin wrote «The Shot» in 1830, in the autumn at Boldino; it opens «The Tales of the Late Ivan Petrovich Belkin». This is a full-cast reading of a new English translation.",
    "tags": ["Pushkin", "Alexander Pushkin", "The Shot", "Belkin Tales", "audiobook", "full cast audiobook", "Russian literature", "classic literature", "short story", "public domain", "English audiobook"],
    "hashtags": "#Pushkin #audiobook #classicliterature #russianliterature #publicdomain",
    "ru": {
        "title": "Выстрел",
        "author": "Александр Пушкин",
        "names": dict(zip(K, RU)),
        "note": "Повесть 1830 года из «Повестей покойного Ивана Петровича Белкина». Издание для чтения с оригинальными иллюстрациями.",
        "source_note": SRC_RU,
        "contents": "Содержание",
        "back": "О тексте",
        "small": "Текст находится в общественном достоянии. Иллюстрации сделаны для этого издания. Набрано шрифтом Lora (SIL Open Font License).",
        "description": "В маленьком гарнизонном городке офицеры восхищаются таинственным Сильвио, отставным гусаром: он живёт скромно, даёт роскошные обеды и целыми днями стреляет в стену. Когда один офицер бросает в него шандалом, а Сильвио не вызывает обидчика на дуэль, слава его меркнет. Накануне отъезда он рассказывает рассказчику, почему. Спустя годы, в глухой деревне, рассказчик слышит вторую половину истории от самого графа, в том самом кабинете, где висит картина, простреленная двумя пулями, одна на другой. Повесть Пушкина (Болдино, 1830), первая в цикле «Повести покойного Ивана Петровича Белкина».",
        "thumb_sub": "ПОВЕСТЬ<br>АУДИОКНИГА ПО РОЛЯМ",
        "hashtags": "#Пушкин #аудиокнига #русскаяклассика #выстрел #общественноедостояние",
        "tags": ["Пушкин", "Александр Пушкин", "Выстрел", "Повести Белкина", "аудиокнига", "аудиокнига на русском", "аудиокнига по ролям", "русская классика", "повесть", "слушать книгу"],
    },
}
used = {s["art"] for s in scenes}
assert used == set(PICTURES) == set(ALT) == set(FOCUS) and set(B["art"].values()) <= used and set(FX) <= used and {f["art"] for f in B["figures"]} <= used, (used ^ set(PICTURES))
json.dump(B, open("book.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("book.json:", len(scenes), "scenes,", len(used), "pictures")
