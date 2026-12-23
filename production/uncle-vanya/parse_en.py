import re, json
txt = open("raw/en.txt", encoding="utf-8").read()
body = txt.split("UNCLE VANYA\n\n\n\n\nACT I", 1)[1]
body = "ACT I" + body.split("*** END OF THE PROJECT")[0]
paras = [re.sub(r"\s*\n\s*", " ", p.strip()) for p in re.split(r"\n\s*\n", body) if p.strip()]
LAB = re.compile(r"^(SEREBRAKOFF|HELENA|SONIA|MME\. VOITSKAYA|VOITSKI|ASTROFF|TELEGIN|MARINA|WORKMAN|THE WORKMAN)\.\s*(.*)$", re.S)
for p in paras:
    if LAB.match(p): continue
    print(repr(p[:110]))
