import re, parse_ru as pr
ODD = re.compile(r"[^А-Яа-яЁё\s.,;:!?«»—–\-…()'’\"“”A-Za-zéèêàâçÉ\u0301]")
tot = 0
for c in range(1, 9):
    for it in pr.chapter(c):
        for l in it['lines']:
            tot += 1
            probs = []
            if re.search(r'[A-Za-z]', l): probs.append('latin')
            if re.search(r'[А-Яа-яЁё][A-Za-z]|[A-Za-z][А-Яа-яЁё]', l): probs.append('MIX')
            if re.search(r'\s[,.;:!?]', l): probs.append('space-punct')
            if re.search(r'  ', l): probs.append('dbl')
            if re.search(r'[{}\[\]<>|]', l): probs.append('markup')
            o = set(ODD.findall(l))
            if o: probs.append('odd:' + ''.join(sorted(o)))
            if probs: print(c, it['label'], probs, l[:90])
print(tot)
