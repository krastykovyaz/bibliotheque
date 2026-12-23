#!/usr/bin/env python3
"""Final Russian text = ru.wikisource (raw/ru_ws.json) + the readings of az.lib.ru where the Wikisource reading is a scan error (rows of raw/ru_diff_rows.json listed in AZ_WINS).
-> source_clean.json, source_fixes.json (every change of the Wikisource wording, with the second source), raw/ru_diff_report.json (all differences between the two sources and what was chosen)."""
import json, re
rows = {r[0]: r for r in json.load(open('raw/ru_diff_rows.json', encoding='utf-8'))}
ws = json.load(open('raw/ru_ws.json', encoding='utf-8'))
ROM = ['I','II','III','IV','V','VI','VII','VIII','IX','X','XI','XII','XIII','XIV','XV','XVI','XVII','XVIII','XIX','XX','XXI','XXII','XXIII','XXIV','XXV']
TITLES = ["Хорь и Калиныч", "Ермолай и мельничиха", "Малиновая вода", "Уездный лекарь", "Мой сосед Радилов", "Однодворец Овсянников", "Льгов", "Бежин луг", "Касьян с Красивой Мечи", "Бурмистр", "Контора", "Бирюк", "Два помещика", "Лебедянь", "Татьяна Борисовна и её племянник", "Смерть", "Певцы", "Пётр Петрович Каратаев", "Свидание", "Гамлет Щигровского уезда", "Чертопханов и Недопюскин", "Конец Чертопханова", "Живые мощи", "Стучит!", "Лес и степь"]
AZ_WINS = {53, 61, 80, 81, 102, 178, 185, 190, 193, 195, 199, 200, 145, 203, 221, 224, 234, 238, 244, 251, 255, 260, 264, 267, 271, 272, 294, 301,
           1, 39, 49, 68, 69, 77, 85, 103, 120, 121, 124, 127, 139, 142, 143, 148, 149, 152, 157, 159, 167, 198, 212, 213, 229, 230, 232, 235, 236, 237, 247, 253, 262, 265, 268, 282, 209}
EXTRA = {  # (story, wrong, right): further scan errors found by other checks
}
def flex(w):
    return re.escape(w).replace('е', '[её]')
def apply(k, text, ctxwords, wstok, aztok):
    ctx = ctxwords.split()[-2:]
    pat = r'[^\w]+'.join(flex(w) for w in ctx) + r'[^\w]+' + r'[^\w]*'.join(flex(w) for w in wstok.split()) if wstok else None
    if pat is None: return text, None
    m = re.search(pat, text.lower().replace('ё', 'е').replace('Ё', 'е') if False else text.lower())
    if not m: return text, None
    # position of the replaced token = the tail of the match
    full = text[m.start():m.end()]
    tail = len(wstok)
    # find the ws token at the end of the match
    st = m.end() - len(re.search(r'[^\w]*'.join(flex(w) for w in wstok.split()) + r'$', text.lower()[m.start():m.end()]).group(0))
    old = text[st:m.end()]
    new = aztok if not old[:1].isupper() else aztok[:1].upper() + aztok[1:]
    return text[:st] + new + text[m.end():], (old, new)
POST = [('X', "с'est", "c'est"), ('XIII', 'а имении', 'в имении'), ('XVII', 'начиная С Якова', 'начиная с Якова')]
fixes, report = [], []
out = []
for n, title in enumerate(TITLES):
    k = '%02d' % (n + 1)
    paras = list(ws[k])
    text = '\n'.join(paras)
    for r in rows.values():
        if r[1] != k: continue
        win = r[0] in AZ_WINS
        report.append({'row': r[0], 'story': ROM[n], 'op': r[2], 'az': r[3], 'ws': r[4], 'context': r[5], 'chosen': 'az.lib.ru' if win else 'wikisource'})
        if not win or r[2] != 'replace': continue
        text2, ch = apply(k, text, r[5], r[4], r[3])
        if ch is None:
            print('NOT APPLIED', r); continue
        fixes.append([ROM[n], ch[0], ch[1]]); text = text2
    for (pp, a, b) in POST:
        if pp == ROM[n] and a in text:
            text = text.replace(a, b); fixes.append([pp, a, b])
    paras = ['§ * * *' if p.strip() == '----' else re.sub(r'  +', ' ', p) for p in text.split('\n')]
    out.append({'part': ROM[n], 'title_ru': TITLES[n], 'paragraphs': paras})
json.dump(out, open('source_clean.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
json.dump(fixes, open('source_fixes.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
json.dump(report, open('raw/ru_diff_report.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(len(fixes), 'fixes;', sum(len(x['paragraphs']) for x in out), 'paragraphs;', sum(len(p.split()) for x in out for p in x['paragraphs']), 'words')
