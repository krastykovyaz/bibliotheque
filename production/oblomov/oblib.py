"""sentence splitter shared by the alignment scripts"""
import re
ABBR = {"Mr", "Mrs", "St", "Dr", "Mme", "M", "Messrs", "No", "Mlle", "Gen", "vs", "etc", "Co", "Prince", "Count", "Mdme", "Col", "Capt", "Lieut", "Hon", "viz", "Ilyitch", "Ivanitch"}
def sentences(p):
    parts, last = [], 0
    for m in re.finditer(r"([.!?…]+[”’\"')\]]*)\s+(?=[“‘\"'(\[A-Z0-9—…])", p):
        pre = p[last:m.start() + len(m.group(1))]
        w = re.findall(r"([A-Za-z]+)\.$", pre)
        if w and (w[-1] in ABBR or len(w[-1]) == 1) and m.group(1) == ".": continue
        parts.append(p[last:m.end() - len(m.group(0)) + len(m.group(1))]); last = m.end()
    parts.append(p[last:])
    return [x for x in parts if x.strip()]
