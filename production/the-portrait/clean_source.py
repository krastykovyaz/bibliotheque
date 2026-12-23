#!/usr/bin/env python3
"""raw/wikisource_portrait.html (ru.wikisource.org, «Портрет (Гоголь)»: the 1842 text, second edition, from «Собрание сочинений Н. В. Гоголя в семи томах»,
М., «Художественная литература», 1967) -> source_clean.json. Two parts, I and II; this edition has no numbered chapters inside the parts.
Wikisource's footnote marks [n] and edit links are removed; the editors' notes at the end are left out. Nothing else is changed (see compare_source.py, PROGRESS.md)."""
import html, json, re

t = open("raw/wikisource_portrait.html", encoding="utf-8").read()
a, m2, b = t.find('id="Часть_I"'), t.find('id="Часть_II"'), t.find('id="Примечания"')


def paras(s):
    s = re.sub(r"<sup\b.*?</sup>", "", s, flags=re.S)
    s = re.sub(r'<span class="mw-editsection".*?</span></span>', "", s, flags=re.S)
    out = []
    for p in re.findall(r"<p\b[^>]*>(.*?)</p>", s, flags=re.S):
        x = html.unescape(re.sub(r"<[^>]+>", "", p)).replace("́", "").replace("\xa0", " ")
        x = re.sub(r"\s+", " ", x).strip()
        if x:
            out.append(x)
    return out


# The only fixes: obvious scanning errors of the Wikisource copy, each confirmed by the ilibrary.ru copy and by the sense (old/new spellings are NOT touched)
FIXES = [("свежестью. краски. С грустью", "свежестью краски. С грустью"), ("кисть его заставала выступить", "кисть его заставила выступить"),
         ("Сломленные им черты", "Уловленные им черты"), ("холодно-идеальные, видимое на", "холодно-идеальные, видимые на"),
         ("которую тогда-то давно", "которую когда-то давно"), ("Это были живые, эти были человеческие", "Это были живые, это были человеческие"),
         ("эти чудные глазам", "эти чудные глаза"), ("странным выраженьем в лица", "странным выраженьем в лице"), ("платья и кармены", "платья и карманы"),
         ("Как ни странным вам покажутся", "Как ни странны вам покажутся"), ("Жизнь к Коломне", "Жизнь в Коломне"), ("вошел и нему ужасный", "вошел к нему ужасный"),
         ("не наносившийся", "не заносившийся"), ("божественным чадом", "божественным чудом"), ("всякого заставало бы", "всякого заставило бы"),
         ("взгляде и выражений старика", "взгляде и выражении старика"), ("какие образом", "каким образом"), ("знакомым и приятелями", "знакомым и приятелям"),
         ("в один мгновенье придвинул", "в одно мгновенье придвинул"), ("копиями кое-какие классических", "копиями кое-каких классических"), ("сказала дама, побежала к", "сказала дама, побежав к")]
parts = [{"part": "I", "paragraphs": paras(t[a:m2])}, {"part": "II", "paragraphs": paras(t[m2:b])}]
blob = json.dumps(parts, ensure_ascii=False)
for a_, b_ in FIXES:
    assert blob.count(a_) == 1, a_
    blob = blob.replace(a_, b_)
parts = json.loads(blob)
json.dump(parts, open("source_clean.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print([len(x["paragraphs"]) for x in parts], [sum(len(p.split()) for p in x["paragraphs"]) for x in parts], "words")
