import difflib, html, json, re
def norm(s):
    s = s.lower().replace("ё", "е").replace("…", "...").replace("’","'")
    s = re.sub(r"[—–−\-]", " ", s); s = re.sub(r"[«»“”„\"]", " ", s)
    return re.findall(r"\w+|[^\w\s]", s)
a=[w for x in json.load(open("wiki.json")) for p in x["paragraphs"] for w in norm(p)]
h=open("raw/lib.html","rb").read().decode("cp1251","replace")
h=re.sub(r"<[^>]+>"," ",h); h=html.unescape(h)
h=h[h.find("Я возвращался домой полями"):]
h=re.split(r"Конец|Примечания|Комментарии",h)[0] if False else h
b=norm(h)
print(len(a),len(b))
sm=difflib.SequenceMatcher(None,a,b,autojunk=False)
for tag,i1,i2,j1,j2 in sm.get_opcodes():
    if tag!="equal": print(tag,"|"," ".join(a[max(0,i1-4):i2+4]),"||"," ".join(b[max(0,j1-4):j2+4]))
