#!/usr/bin/env python3
"""raw/ru_az.json (az.lib.ru) -> source_clean.json + source_fixes.json + raw/ru_notes_removed.json
Mechanical changes: inline {editors' / Turgenev's footnotes} taken out (listed), site junk removed, '--' -> '—', straight double quotes -> « » („ “ inside),
'§ ' marks for numbered sections; obvious scan errors fixed (listed in source_fixes.json)."""
import json, re
d = json.load(open('raw/ru_az.json', encoding='utf-8'))
ORDER = ["Хорь и Калиныч", "Ермолай и мельничиха", "Малиновая вода", "Уездный лекарь", "Мой сосед Радилов", "Однодворец Овсянников", "Льгов", "Бежин луг",
         "Касьян с Красивой мечи", "Бурмистр", "Контора", "Бирюк", "Два помещика", "Лебедянь", "Татьяна Борисовна и ее племянник", "Смерть", "Певцы",
         "Петр Петрович Каратаев", "Свидание", "Гамлет Щигровского уезда", "Чертопханов и Недопюскин", "Конец Чертопханова", "Живые мощи", "Стучит!", "Лес и степь"]
ROM = ['I','II','III','IV','V','VI','VII','VIII','IX','X','XI','XII','XIII','XIV','XV','XVI','XVII','XVIII','XIX','XX','XXI','XXII','XXIII','XXIV','XXV']
NAMES_RU = {"Петр Петрович Каратаев": "Пётр Петрович Каратаев", "Татьяна Борисовна и ее племянник": "Татьяна Борисовна и её племянник"}
FIX = {  # (title, old, new)
    ("Бурмистр", "с'est impauable", "c'est impauable"),
}
removed, fixes = [], []
def quotes(p):
    out, depth = [], 0
    for i, ch in enumerate(p):
        if ch != '"': out.append(ch); continue
        prev = p[i-1] if i else ' '
        nxt = p[i+1] if i + 1 < len(p) else ' '
        opening = (i == 0 or prev in ' —(«„[…-\u00a0' ) and nxt != ' '
        if prev in '.,;:!?)»“…' and nxt in ' ,.;:!?—)' : opening = False
        if opening:
            out.append('«' if depth == 0 else '„'); depth += 1
        else:
            depth = max(0, depth - 1) if depth else 0
            out.append('»' if depth == 0 else '“')
    return ''.join(out), depth
res, unb = [], []
for n, title in enumerate(ORDER):
    paras = []
    for p in d[title]:
        if p in ('§', ) or p.startswith('§ Из цикла'): continue
        if p.startswith('Комментарии:'): continue
        p2 = p
        for m in re.findall(r'\s?\{[^{}]*\}', p2):
            removed.append([ROM[n], m.strip()])
        p2 = re.sub(r'\s*\{[^{}]*\}', '', p2)
        p2 = p2.replace('\xa0', ' ')
        for (t, a, b) in FIX:
            if t == title and a in p2:
                p2 = p2.replace(a, b); fixes.append([ROM[n], len(paras), a, b])
        p2 = re.sub(r'\s*--\s*', lambda m: ' — ' if (m.start() > 0 and m.end() < len(p2)) else ('—' + (' ' if m.end() < len(p2) else '')), p2) if '--' in p2 else p2
        p2 = re.sub(r'^— ?', '— ', p2) if p2.startswith('—') else p2
        p2 = re.sub(r'\s+', ' ', p2).strip()
        if p2.startswith('§'): paras.append(p2); continue
        p2, dep = quotes(p2)
        paras.append(p2)
    res.append({"part": ROM[n], "title_ru": NAMES_RU.get(title, title), "paragraphs": paras})
json.dump(res, open('source_clean.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
json.dump(fixes, open('source_fixes.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
json.dump(removed, open('raw/ru_notes_removed.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
for r in res:
    print(r['part'], r['title_ru'], len(r['paragraphs']), sum(len(x.split()) for x in r['paragraphs']))
print('notes removed', len(removed), 'fixes', len(fixes), 'total words', sum(len(x.split()) for r in res for x in r['paragraphs']))
