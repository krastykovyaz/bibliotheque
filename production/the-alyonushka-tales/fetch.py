#!/usr/bin/env python3
"""Fetches the wikitext of the cycle from ru.wikisource.org into raw/ (skips files already there)."""
import json, os, time, urllib.request, urllib.parse
HERE = os.path.dirname(os.path.abspath(__file__))
def get(t):
    u = "https://ru.wikisource.org/w/api.php?" + urllib.parse.urlencode({"action": "parse", "page": t, "prop": "wikitext", "format": "json", "redirects": 1})
    return json.load(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "book-fetch/1.0"})))["parse"]["wikitext"]["*"]
TITLES = {
 "00": "Алёнушкины сказки. Присказка (Мамин-Сибиряк)",
 "01": "Сказка про храброго Зайца — длинные уши, косые глаза, короткий хвост (Мамин-Сибиряк)",
 "02": "Сказочка про Козявочку (Мамин-Сибиряк)",
 "03": "Сказка про Комара Комаровича — длинный нос и про мохнатого Мишу — короткий хвост (Мамин-Сибиряк)",
 "04": "Ванькины именины (Мамин-Сибиряк)",
 "05": "Сказка про Воробья Воробеича, Ерша Ершовича и веселого трубочиста Яшу (Мамин-Сибиряк)",
 "06": "Сказка о том, как жила-была последняя муха (Мамин-Сибиряк)",
 "07": "Сказочка про Воронушку — черную головушку и желтую птичку Канарейку (Мамин-Сибиряк)",
 "08": "Умнее всех (Мамин-Сибиряк)",
 "09": "Притча о Молочке, овсяной Кашке и сером котишке Мурке (Мамин-Сибиряк)",
 "10": "Пора спать (Мамин-Сибиряк)",
 "index": "Алёнушкины сказки (Мамин-Сибиряк)",
}
for k, t in TITLES.items():
    p = os.path.join(HERE, "raw", k + ".wiki")
    if not os.path.exists(p):
        w = get(t); open(p, "w", encoding="utf-8").write(w); print(k, len(w.split())); time.sleep(25)
