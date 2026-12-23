#!/usr/bin/env python3
"""raw/pg13417.txt (Garnett) -> translation_en.json, one paragraph per Russian paragraph. Run in this folder."""
import re, json
def paras(path, head, stop):
    L = open(path, encoding="utf-8-sig").read().replace("\r\n","\n")
    i = [m.end() for m in re.finditer(r"^%s\n" % head, L, re.M)][-1]
    j = L.index("\n"+stop+"\n", i)
    return [" ".join(p.split()) for p in L[i:j].split("\n\n") if p.strip()]
def typo(t):
    t = t.replace("--", "—").replace("_", "")
    t = re.sub(r"(?<=[!?])( \.)+", "", t) if False else t
    t = re.sub(r" \. \. \.( \.)?", "…", t)          # spaced ellipsis after a word
    t = re.sub(r"(?<=[.!?,])…", "…", t)
    t = re.sub(r"\. \. \.( \.)?", "…", t)
    t = re.sub(r"([!?]) (\.)? ?\. \. \.", r"\1…", t).replace(" !", "!")
    t = re.sub(r'(^|[\s(—])"', r"\1“", t).replace('"', "”")
    t = re.sub(r"(^|[\s(—“])'", r"\1‘", t).replace("'", "’")
    t = t.replace("… ?", "…?")
    return re.sub(r"^THE ", "The ", t)
for slug, gid, head, stop, merge in ((".", "13417", "A CHAMELEON", "THE DEPENDENTS", ["He sees the aforementioned"]),):
    ps = paras(f"{slug}/raw/pg{gid}.txt", head, stop)
    out=[]
    for p in ps:
        if any(p.startswith(m) for m in merge): out[-1]+=" "+p
        else: out.append(p)
    if True:
        for a,b in (("\"'Well, I never!","\"Well, I never!"), ("Has he come on a visit?", "Has he come on a visit?\"")):
            k=[i for i,p in enumerate(out) if a in p]; assert len(k)==1,(a,k); out[k[0]]=out[k[0]].replace(a,b)
    out=[typo(p) for p in out]
    ru=json.load(open(f"{slug}/source_clean.json"))[0]["paragraphs"]
    assert len(ru)==len(out)
    json.dump({"I":out}, open("translation_en.json","w",encoding="utf-8"), ensure_ascii=False, indent=1)
    print(len(out), "paragraphs")
