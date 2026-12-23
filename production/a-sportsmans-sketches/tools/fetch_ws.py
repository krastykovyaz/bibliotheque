#!/usr/bin/env python3
"""Polite fetch of the 25 stories from ru.wikisource (action=raw), slow, with backoff. -> raw/ws/NN.wiki"""
import re, subprocess, time, os, urllib.parse
U = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 Chrome/120 Safari/537.36"
idx = open('raw/ws_index.json', encoding='utf-8').read()
titles = re.findall(r'^\* \[\[([^|\]]+)\|', idx, re.M)
os.makedirs('raw/ws', exist_ok=True)
for n, t in enumerate(titles, 1):
    f = 'raw/ws/%02d.wiki' % n
    if os.path.exists(f) and os.path.getsize(f) > 500: continue
    url = 'https://ru.wikisource.org/w/index.php?title=' + urllib.parse.quote(t.replace(' ', '_')) + '&action=raw'
    for attempt in range(12):
        r = subprocess.run(['curl', '-s', '-m', '40', '-A', U, '-o', f + '.tmp', '-w', '%{http_code}', url], capture_output=True, text=True)
        if r.stdout.strip() == '200':
            os.rename(f + '.tmp', f); print(n, t, os.path.getsize(f), flush=True); break
        time.sleep(25 + attempt * 10)
    time.sleep(8)
