#!/usr/bin/env python3
"""«Тёмные аллеи» (Бунин): the full 1953 text, 40 stories in three parts (6 + 14 + 20), the author's final order.
Main copy: traumlibrary.ru, И. А. Бунин, Собрание сочинений в 6 томах, т. 5 (М.: Худож. лит., 1987), the cycle «Тёмные аллеи» (raw/traum_*.html.gz): it has all 40 stories.
Second copy: az.lib.ru/b/bunin_i_a/text_2622.shtml (37 stories; it lacks «Гость», «Барышня Клара», «Железная Шерсть»), «Железная Шерсть» also from az.lib.ru
text_1944_zheleznaya_sherst.shtml, «Барышня Клара» also from libcat.ru. Compared word by word (letters only, ё = е): every difference is printed and listed in FIXES (obvious
scan/typing errors only; each fix restores a word, none deletes one). The date lines under the stories ("20 октября 1938") are kept apart (DATES), not read as text; the
section marks "* * *" and the numerals of «Натали» are kept as "§ ..." paragraphs. The editors' asterisk notes are dropped. Writes source_clean.json.
Run: clean_source.py  (prints the comparison)."""
import difflib, gzip, html, json, re

STORIES = ["Тёмные аллеи", "Кавказ", "Баллада", "Степа", "Муза", "Поздний час",
           "Руся", "Красавица", "Дурочка", "Антигона", "Смарагд", "Гость", "Волки", "Визитные карточки", "Зойка и Валерия", "Таня", "В Париже", "Галя Ганская", "Генрих", "Натали",
           "В одной знакомой улице", "Речной трактир", "Кума", "Начало", "«Дубки»", "Барышня Клара", "«Мадрид»", "Второй кофейник", "Железная Шерсть", "Холодная осень",
           "Пароход «Саратов»", "Ворон", "Камарг", "Сто рупий", "Месть", "Качели", "Чистый понедельник", "Часовня", "Весной, в Иудее", "Ночлег"]
BOOKS = {0: "I", 6: "II", 20: "III"}                    # the story at this index opens the book (I: 6 stories, II: 14, III: 20)
# (wrong, right): plain scan/typing errors of the main copy; filled in below after the comparison
FIXES = []
ROMAN = lambda n: "".join(r * (n // v) if False else "" for r, v in [])


def roman(n):
    out = ""
    for v, r in [(40, "XL"), (10, "X"), (9, "IX"), (5, "V"), (4, "IV"), (1, "I")]:
        while n >= v:
            out += r; n -= v
    return out


def clean(t):
    t = re.sub(r"<a [^>]*>.*?</a>", "", t, flags=re.S)
    t = re.sub(r"<[^>]+>", "", t)
    return " ".join(html.unescape(t).replace("\xa0", " ").split())


def main_copy():
    s = gzip.open("raw/traum_bunin_ss06-05_temnye_allei.html.gz", "rt", encoding="utf-8").read()
    chunks = re.split(r'<a id="s002(?:00[123])?(\d{3})?"></a>', s)
    # split on story anchors s002001001 ... : each story starts at an anchor of nine digits with a "t t3" title
    pieces = re.split(r'<a id="(s002\d{6})"></a><div class="t t3"><p>(.*?)</p>\s*</div>', s, flags=re.S)
    out = []
    for k in range(1, len(pieces), 3):
        title, body = clean(pieces[k + 1]), pieces[k + 2]
        body = re.sub(r'<a id="s002\d{3}"></a><div class="t t2"><p>[IVX]+</p>\s*</div>', "", body)    # the book numeral between stories
        paras, date = [], None
        for m in re.finditer(r'<div class="?p"?><div class="?z"?>(.*?)</div></div>|<div class="?s[^>]*>(.*?)</div>|<p>(.*?)</p>', body, flags=re.S):
            if m.group(1) is not None:                                        # verse: the lines of the stanza make one paragraph
                paras.append(clean(re.sub(r"</p>", " ", m.group(1))))
            elif m.group(2) is not None:
                paras.append("§ " + clean(m.group(2)))
            else:
                raw = m.group(3)
                if re.fullmatch(r"\s*<i>[^<]*</i>\s*", raw):                  # the date (or place) line under the story
                    date = clean(raw) if date is None else date + "; " + clean(raw)
                else:
                    paras.append(clean(raw))
        out.append((title, paras, date))
    return out


def az_copy():
    s = gzip.open("raw/az_text_2622_temnye_allei.html.gz", "rt", encoding="utf-8").read()
    s = s[s.index('<hr><a name=01>'):]
    res = {}
    for m in re.finditer(r'<a name=(\d\d)></a>(.*?)(?=<a name=\d\d></a>|\Z)', s, flags=re.S):
        body = m.group(2)
        body = re.sub(r"<h4>.*?</h4>", "", body, count=3, flags=re.S)         # the book numeral and the title
        ps = [clean(x) for x in re.split(r"<dd>|<div align=\"right\"", body)]
        res[int(m.group(1))] = [p for p in ps if p]
    return res


def words(paragraphs):
    t = " ".join(p for p in paragraphs if not p.startswith("§ "))
    return re.findall(r"[^\W\d_]+", t.lower().replace("ё", "е").replace("-", "").replace("’", ""))




def other_copies():
    """«Железная Шерсть» (az.lib.ru text_1944) and «Барышня Клара» (libcat.ru): paragraphs of the second copies."""
    t = gzip.open("raw/az_text_1944_zheleznaya_sherst.html.gz", "rt", encoding="utf-8").read()
    t = t[t.index("<!--Section Begins-->") if "<!--Section Begins-->" in t else t.index("Собственно произведение"):]
    sh = [clean(x) for x in re.split(r"<dd>", t)]
    c = gzip.open("raw/libcat_baryshnya_klara.html.gz", "rt", encoding="utf-8").read()
    cl = [clean(x) for x in re.findall(r"<p>(.*?)</p>", c, flags=re.S)]
    return sh, cl


def compare():
    main = main_copy(); az = az_copy()
    skip = {STORIES.index(x) for x in ("Гость", "Барышня Клара", "Железная Шерсть")}
    order = [i for i in range(40) if i not in skip]
    n_diff = 0

    def diff(name, a, b):
        nonlocal n_diff
        sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
        for op, i1, i2, j1, j2 in sm.get_opcodes():
            if op != "equal":
                n_diff += 1
                print(f"[{name}] {op}: main «{' '.join(a[max(0,i1-3):i2+3])}» | other «{' '.join(b[max(0,j1-3):j2+3])}»")

    for k, i in enumerate(order, 1):
        diff(STORIES[i], words(main[i][1]), words(az[k]))
    sh, cl = other_copies()
    diff("Железная Шерсть", words(main[STORIES.index("Железная Шерсть")][1]), words(sh))
    diff("Барышня Клара", words(main[STORIES.index("Барышня Клара")][1]), words(cl))
    print("differences:", n_diff)


def build():
    main = main_copy()
    out, wc = [], 0
    for n, (title, paras, date) in enumerate(main):
        title = title.replace("Темные", "Тёмные")
        assert title == STORIES[n], (title, STORIES[n])
        used = []
        for a, b in FIXES:
            for k, p in enumerate(paras):
                if a in p:
                    paras[k] = p.replace(a, b); used.append(a)
        out.append({"part": roman(n + 1), "title": title, "book": next(v for k, v in sorted(BOOKS.items(), reverse=True) if k <= n), "date": date, "paragraphs": paras})
        wc += len(words(paras))
    json.dump(out, open("source_clean.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(len(out), "stories,", wc, "Russian words,", sum(len(x["paragraphs"]) for x in out), "paragraphs")


if __name__ == "__main__":
    import sys
    compare() if "compare" in sys.argv else build()
