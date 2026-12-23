import json,re
ws=json.load(open("raw/ws_paras.json"))
EXC={"oấ":"où","d’ếsprit":"d’esprit","goệt":"goût","gaillaard-lấ":"gaillaard-là"}
MAP=str.maketrans("ấếềệ","àéèê")
log=[]
def fixword(w,k,i):
    core=re.match(r"^(\W*)(.*?)(\W*)$",w)
    pre,c,post=core.groups()
    n=EXC.get(c) or c.translate(MAP)
    if "ấ" in c or "ế" in c or "ề" in c or "ệ" in c:
        return pre+n+post
    return w
SPEC=[("IX",15,"бонмо хотя","бонмо, хотя","missing comma (az.lib.ru and azbyka.ru have it)"),("IX",15,"находил,«qu","находил, «qu","missing space"),("III",10,"на, себя","на себя","stray comma"),("XXV",102,"на, него","на него","stray comma"),("XXVIII",62,"для, виду","для виду","stray comma"),
      ("XXVIII",0,"она Объявила","она объявила","capital letter in the middle of a sentence"),
      ("XXXVI",82,"-Твою","— Твою","hyphen instead of dash"),
      ("XXXI",38,"лица.,. Что","лица… Что","scan error in the ellipsis"),
      ("II",65,"индивидуум!","индивидуй!","word as in az.lib.ru and azbyka.ru and as in XXXIII (Paklin's mock-vulgar word); Wikisource has a different form")]
out={}
for k,v in ws.items():
    nv=[]
    for i,p in enumerate(v):
        q=re.sub(r"\S+",lambda m:fixword(m.group(),k,i),p)
        if q!=p:
            for a,b in zip(p.split(),q.split()):
                if a!=b: log.append([k,i,a,b])
        for kk,ii,a,b,why in SPEC:
            if kk==k and a in q:
                assert a in q,(k,i,a); q=q.replace(a,b,1); log.append([k,i,a,b])
        q=re.sub(r' {2,}',' ',q); nv.append(q)
    out[k]=nv
json.dump(out,open("raw/ru_clean.json","w",encoding="utf-8"),ensure_ascii=False,indent=1)
json.dump(log,open("source_fixes.json","w",encoding="utf-8"),ensure_ascii=False,indent=1)
print(len(log))
