#!/usr/bin/env python3
"""raw/ws_index.html (ru.wikisource.org «Вечный муж (Достоевский)», imported from az.lib.ru) -> source_clean.json.
Compared word for word with raw/lib_eh.html (az.lib.ru/d/dostoewskij_f_m/text_0310.shtml, cp1251): the two copies agree in every word (compare_source.py).
Only the paragraphs (<p>) of the 17 chapters are taken, exactly as published. Removed: Wikisource's footnote call marks and its two editorial footnote paragraphs
(not Dostoevsky's text: «Здесь: повеса (франц.)», «Здесь: Честь не позволяет? (франц.)»; the meanings go to the glossary). Scan fixes: FIXES below (each restores a word; the same errors stand in both copies)."""
import json
from extract_ws import wikisource

FIXES = [   # (wrong, right): each restores the word the author wrote (scan errors present in both copies); applied exactly once
    ("всё чаше и чаще", "всё чаще и чаще"), ("отставил стол я пыхтя", "отставил стол и пыхтя"), ("Нет-с Алексеи Иванович", "Нет-с Алексей Иванович"),
    ("Попоной из Покровской", "Половой из Покровской"), ("квартировал прежнему в номерах", "квартировал по-прежнему в номерах"), ("Он накосился взглядом", "Он покосился взглядом"),
    ("ее лицами цвет волос", "ее лица и цвет волос"), ("Дли меня она", "Для меня она"), ("— Непременное! —", "— Непременно! —"), ("тот час же прерывая", "тотчас же прерывая"),
    ("тотчас не вы держала", "тотчас не выдержала"), ("и решив шейся наконец", "и решившейся наконец"), ("лицо, по бледневшее от злости", "лицо, побледневшее от злости"),
    ("я вам сейчас при шлю платок", "я вам сейчас пришлю платок"), ("минута, и од прогнал бы", "минута, и он прогнал бы"), ("в настоящую мину ту у вас", "в настоящую минуту у вас"),
    ("управлении рас строенными", "управлении расстроенными"), ("успели, коли так, пере говорить", "успели, коли так, переговорить"), ("во-вторых, от личное", "во-вторых, отличное"),
    ("друзья с дества", "друзья с детства")]
DROP = [("XV", "116")]   # a stray page number of the scan standing alone as a paragraph (not a word of the text)
TITLES = ["Вельчанинов", "Господин с крепом на шляпе", "Павел Павлович Трусоцкий", "Жена, муж и любовник", "Лиза", "Новая фантазия праздного человека",
          "Муж и любовник целуются", "Лиза больна", "Привидение", "На кладбище", "Павел Павлович женится", "У Захлебининых", "На чьем краю больше",
          "Сашенька и Наденька", "Сквитались", "Анализ", "Вечный муж"]   # the headings as published, in sentence case
parts = []
for k, title, paras, notes in wikisource():
    parts.append({"part": k, "title": TITLES[len(parts)], "paragraphs": paras})
for wrong, right in FIXES:
    hits = 0
    for x in parts:
        for i, p in enumerate(x["paragraphs"]):
            hits += p.count(wrong); x["paragraphs"][i] = p.replace(wrong, right)
    assert hits == 1, (wrong, hits)
for k, t in DROP:
    x = next(x for x in parts if x["part"] == k)
    assert x["paragraphs"].count(t) == 1
    x["paragraphs"].remove(t)
json.dump(parts, open("source_clean.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print([len(x["paragraphs"]) for x in parts], sum(len(p.split()) for x in parts for p in x["paragraphs"]), "words")
for x in parts: print(x["part"], x["title"])
