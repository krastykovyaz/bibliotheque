#!/usr/bin/env python3
"""translation/ch_NN.txt (one line per source paragraph) -> translation_en.json and voice scripts."""
import json, os, re
os.chdir(os.path.dirname(os.path.abspath(__file__)))
src = json.load(open('source_clean.json'))
en = {}
for i, p in enumerate(src):
    lines = open(f'translation/ch_{i:02d}.txt').read().rstrip('\n').split('\n')
    assert len(lines) == len(p['paragraphs']), (p['part'], len(lines), len(p['paragraphs']))
    for a, b in zip(p['paragraphs'], lines):
        assert a.startswith('§') == b.startswith('§'), (p['part'], b)
        assert re.findall(r'\[\d+\]', a) == re.findall(r'\[\d+\]', b), (p['part'], b)
        assert not re.search('[А-Яа-яЁё]', b), (p['part'], b)
    en[p['part']] = lines
json.dump(en, open('translation_en.json', 'w'), ensure_ascii=False, indent=1)

def script(parts, name):
    rows = []
    for part, paras in parts:
        notes = False
        for n, t in enumerate(paras, 1):
            if t in ('§ Примечания автора', '§ Author’s notes'):
                notes = True
            if notes:
                continue
            text = re.sub(r'\s*\[\d+\]', '', t.removeprefix('§ '))
            rows.append({'id': len(rows) + 1, 'part': part, 'paragraph': n, 'speaker': 'NARRATOR', 'text': text})
    json.dump(rows, open(name, 'w'), ensure_ascii=False, indent=1)
    print(name, len(rows), sum(len(r['text']) for r in rows), 'characters')

script(en.items(), 'Dersu_Uzala_voice_script.json')
script([(p['part'], p['paragraphs']) for p in src], 'Dersu_Uzala_voice_script_ru.json')
for f, v in (('voices_gemini.json', {'voice': 'Sulafat', 'style': ''}),
             ('voices_gemini_en.json', {'voice': 'Sulafat', 'style': ''}),
             ('voices_kokoro.json', {'voice': 'bm_george', 'speed': 0.95, 'lang': 'en-gb'})):
    json.dump({'NARRATOR': v}, open(f, 'w'), indent=1)
