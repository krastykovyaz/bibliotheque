#!/usr/bin/env python3
"""Shared by check_tr.py and build_inputs.py: the speakers of the play, and how a paragraph (one speech or one stage direction) is cut into
rows. A speech is cut where a stage direction in brackets stands (the narrator reads the direction, the speaker the words); the direction between
the speaker's name and the full stop (rem) comes first. Pieces without a letter (a full stop or a dash after a bracket) belong to the piece before."""
import json, os, re

HERE = os.path.dirname(os.path.abspath(__file__))

# code used in the tr files -> speaker name in the voice script
SPK = {"N": "NARRATOR", "MA": "MAYOR", "AA": "ANNA ANDREYEVNA", "MR": "MARYA ANTONOVNA", "KH": "KHLESTAKOV", "OS": "OSIP", "BO": "BOBCHINSKY", "DO": "DOBCHINSKY",
       "LY": "LYAPKIN-TYAPKIN", "ZE": "ZEMLYANIKA", "LL": "KHLOPOV", "PM": "POSTMASTER", "KO": "KOROBKIN", "KW": "KOROBKINA", "MI": "MISHKA", "UK": "UKHOVERTOV",
       "IS": "INN SERVANT", "ME": "MERCHANTS", "M1": "A MERCHANT", "PO": "POSHLEPKINA", "NW": "SERGEANT'S WIFE", "DR": "COACHMAN", "CO": "CONSTABLE",
       "RA": "RASTAKOVSKY", "SV": "SVISTUNOV", "DE": "DERZHIMORDA", "LU": "LYULYUKOV", "LW": "KHLOPOVA", "GU": "GUESTS", "LG": "A LADY GUEST",
       "GD": "GENDARME", "AL": "ALL", "WW": "WOMEN'S VOICES"}
# Russian label of a speech -> (code, heading in English)
LABELS = {
    "Городничий": ("MA", "Mayor"), "Голос городничего": ("MA", "Mayor’s voice"),
    "Анна Андреевна": ("AA", "Anna Andreyevna"), "Марья Антоновна": ("MR", "Marya Antonovna"),
    "Хлестаков": ("KH", "Khlestakov"), "Голос Хлестакова": ("KH", "Khlestakov’s voice"),
    "Осип": ("OS", "Osip"), "Голос Осипа": ("OS", "Osip’s voice"),
    "Бобчинский": ("BO", "Bobchinsky"), "Голос Бобчинского": ("BO", "Bobchinsky’s voice"), "Бобчинского": ("BO", "Bobchinsky’s voice"),
    "Добчинский": ("DO", "Dobchinsky"), "Добчинского": ("DO", "Dobchinsky’s voice"),
    "Аммос Федорович": ("LY", "Ammos Fyodorovich"),
    "Артемий Филипович": ("ZE", "Artemy Filippovich"), "Артемий Филиппович": ("ZE", "Artemy Filippovich"),
    "Голос Земляники": ("ZE", "Zemlyanika’s voice"), "Артемия Филиповича": ("ZE", "Artemy Filippovich’s voice"),
    "Лука Лукич": ("LL", "Luka Lukich"), "Почтмейстер": ("PM", "Postmaster"),
    "Коробкин": ("KO", "Korobkin"), "Жена Коробкина": ("KW", "Korobkin’s Wife"), "Жены Коробкина": ("KW", "Korobkin’s wife’s voice"),
    "Мишка": ("MI", "Mishka"), "Частный пристав": ("UK", "Police Superintendent"), "Частного пристава": ("UK", "Police Superintendent’s voice"),
    "Слуга": ("IS", "Servant"), "Купцы": ("ME", "Merchants"), "Голоса купцов": ("ME", "Merchants’ voices"), "Один из купцов": ("M1", "One of the Merchants"),
    "Слесарша": ("PO", "Locksmith’s Wife"), "Унтер-офицерша": ("NW", "Sergeant’s Wife"),
    "Голос ямщика": ("DR", "Coachman’s voice"), "Квартальный": ("CO", "Constable"), "Растаковский": ("RA", "Rastakovsky"),
    "Свистунов": ("SV", "Svistunov"), "Держиморда": ("DE", "Derzhimorda"), "Голос Держиморды": ("DE", "Derzhimorda’s voice"),
    "Люлюков": ("LU", "Lyulyukov"), "Жена Луки Лукича": ("LW", "Luka Lukich’s Wife"), "Многие из гостей": ("GU", "Many of the Guests"),
    "Гостья": ("LG", "A Lady Guest"), "Одна из дам": ("LG", "One of the Ladies"), "Жандарм": ("GD", "Gendarme"), "Все": ("AL", "All"),
    "Голоса двух женщин": ("WW", "Voices of Two Women"), "Женские голоса": ("WW", "Women’s voices"),
}
BR = re.compile(r"(\([^()]*\))")
LETTER = re.compile(r"[^\W\d_]")


def pieces_ru(unit):
    """[(kind, text)] with kind N (a direction, brackets kept) or Q (the speaker's words)."""
    t = ((unit["rem"] + " ") if unit.get("rem") else "") + unit["text"]
    return merge([("N" if BR.fullmatch(p) else "Q", p.strip()) for p in BR.split(t) if p.strip()])


def merge(ps):
    out = []
    for k, t in ps:
        if out and not LETTER.search(t):
            out[-1] = (out[-1][0], out[-1][1] + " " + t if out[-1][0] == "N" else out[-1][1] + t)
        elif out and out[-1][0] == k and k == "Q":
            out[-1] = (k, out[-1][1] + " " + t)
        else:
            out.append((k, t))
    return out


def parse_en(line):
    """'|N| (aside) |MA| So!' -> [(code, text)]; the text before the first mark, if any, has the code None."""
    bits = re.split(r"\|([A-Z][A-Z0-9]?)\|", line)
    segs = ([(None, bits[0].strip())] if bits[0].strip() else []) + [(bits[i], bits[i + 1].strip()) for i in range(1, len(bits) - 1, 2)]
    return segs


def pieces_en(line, code):
    out = [(("N" if c == "N" else "Q"), t) for c, t in parse_en(line)]
    return merge(out)


def units(path=None):
    return json.load(open(path or os.path.join(HERE, "raw", "units.json"), encoding="utf-8"))
