#!/usr/bin/env python3
"""Cleans raw/chNN.html (Wikisource parse output) into raw/clean.json: [{num, title, paras}]."""
import re, json, html, unicodedata
out = []
TITLES = ["Учитель Карл Иваныч", "Maman", "Папа", "Классы", "Юродивый", "Приготовления к охоте", "Охота", "Игры", "Что-то в роде первой любви",
          "Что за человек был мой отец?", "Занятия в кабинете и гостиной", "Гриша", "Наталья Савишна", "Разлука", "Детство", "Стихи", "Княгиня Корнакова",
          "Князь Иван Иваныч", "Ивины", "Собираются гости", "До мазурки", "Мазурка", "После мазурки", "В постели", "Письмо", "Что ожидало нас в деревне", "Горе",
          "Последние грустные воспоминания"]
for i in range(1, 29):
    t = open(f"raw/ch{i:02d}.html", encoding="utf-8").read()
    t = re.sub(r'<ol class="references".*?</ol>', "", t, flags=re.S)
    t = re.sub(r'<div class="mw-references-wrap.*?</div>', "", t, flags=re.S)
    t = re.sub(r'<sup[^>]*class="reference".*?</sup>', "", t, flags=re.S)
    t = re.sub(r'<span class="noprint ws-noexport pagenumber".*?</span></span>', "", t, flags=re.S)
    t = re.sub(r'<span[^>]*pagenumber.*?</span>', "", t, flags=re.S)
    m = re.search(r'<div class="drama text">(.*)', t, flags=re.S)
    body = m.group(1) if m else t
    # title
    tm = re.search(r'<big>(.*?)</big>', body, flags=re.S)
    title = html.unescape(re.sub(r"<[^>]+>", "", tm.group(1))).strip().rstrip(".") if tm else ""
    title = TITLES[i - 1]
    body = re.sub(r'<div class="div-center">.*?</div>', "", body, flags=re.S)
    body = re.sub(r"</?(p|div|br|dd|li)[^>]*>", "\n", body)
    body = re.sub(r"<[^>]+>", "", body)
    body = html.unescape(body).replace("\xa0", " ")
    body = unicodedata.normalize("NFC", body.replace("́", "").replace("̀", ""))
    paras = [re.sub(r"\s+", " ", p).strip() for p in body.split("\n")]
    paras = [p for p in paras if p and p not in ("*", "* * *") and not p.startswith(".mw-parser-output") and not p.startswith(("В седьмой главе первого тома", "В данном случае Редакция")) and p != "Редакция."]
    out.append({"num": i, "title": title, "paras": paras})
    print(i, title, len(paras), sum(len(p.split()) for p in paras))
for c in out:
    open(f"raw/ch{c['num']:02d}.txt", "w", encoding="utf-8").write("".join(f"[{j}] {p}\n\n" for j, p in enumerate(c["paras"])))
json.dump(out, open("raw/clean.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(sum(sum(len(p.split()) for p in c["paras"]) for c in out))
