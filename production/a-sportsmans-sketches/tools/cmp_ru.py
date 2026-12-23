#!/usr/bin/env python3
"""Compare Wikisource (raw/ru_ws.json) with az.lib.ru (raw/ru_az.json) word by word, after normalising typography; prints/writes the differences -> raw/ru_diff.json"""
import json, re, difflib
ws = json.load(open('raw/ru_ws.json', encoding='utf-8')); az = json.load(open('raw/ru_az.json', encoding='utf-8'))
ORDER = list(az.keys())  # alphabetical in az; map by title order of source_clean
ORD = ["Хорь и Калиныч", "Ермолай и мельничиха", "Малиновая вода", "Уездный лекарь", "Мой сосед Радилов", "Однодворец Овсянников", "Льгов", "Бежин луг",
       "Касьян с Красивой мечи", "Бурмистр", "Контора", "Бирюк", "Два помещика", "Лебедянь", "Татьяна Борисовна и ее племянник", "Смерть", "Певцы",
       "Петр Петрович Каратаев", "Свидание", "Гамлет Щигровского уезда", "Чертопханов и Недопюскин", "Конец Чертопханова", "Живые мощи", "Стучит!", "Лес и степь"]
def norm_az(paras):
    t = ' '.join(p for p in paras if not p.startswith('§') and not p.startswith('Комментарии'))
    t = re.sub(r'\{[^{}]*\}', ' ', t)
    return t
def words(t):
    t = t.lower().replace('ё', 'е').replace('́', '')
    t = re.sub(r'[«»„“”"…\.\,\;\:\!\?\(\)\[\]—–\-/\*]+', ' ', t)
    return t.split()
out = {}
for n, title in enumerate(ORD, 1):
    k = '%02d' % n
    a = words(norm_az(az[title])); w = words(' '.join(p for p in ws[k] if not p.startswith('§')))
    sm = difflib.SequenceMatcher(None, a, w, autojunk=False)
    diffs = [(op, ' '.join(a[i1:i2]), ' '.join(w[j1:j2]), ' '.join(w[max(0, j1-4):j1])) for op, i1, i2, j1, j2 in sm.get_opcodes() if op != 'equal']
    out[k] = diffs
    print(k, title, len(a), len(w), 'diffs', len(diffs))
json.dump(out, open('raw/ru_diff.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
