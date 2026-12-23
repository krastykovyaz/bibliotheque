#!/usr/bin/env python3
"""Fetches the wikitext of every chapter of ru.wikisource.org «Обрыв (Гончаров)» (raw/ws/<part>.<chapter>.txt) with a polite delay and a descriptive User-Agent."""
import urllib.request, urllib.parse, json, time, os, re
UA = "BibliothequeReader/1.0 (public-domain reading edition; polite; contact via repository owner)"
titles = json.load(open("raw/ws_titles.json"))
os.makedirs("raw/ws", exist_ok=True)
for t in titles:
    m = re.match(r".*/Часть (\w+)/Глава (\w+)$", t)
    if not m: continue
    fn = f"raw/ws/{m.group(1)}.{m.group(2)}.txt"
    if os.path.exists(fn) and os.path.getsize(fn) > 200: continue
    u = "https://ru.wikisource.org/w/index.php?action=raw&title=" + urllib.parse.quote(t.replace(" ", "_"))
    for a in range(8):
        try:
            d = urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": UA}), timeout=60).read().decode("utf-8"); break
        except Exception as e:
            print("retry", t, e); time.sleep(25)
    else: raise SystemExit("fail " + t)
    open(fn, "w", encoding="utf-8").write(d); time.sleep(1.5)
print(len(os.listdir("raw/ws")), "files")
