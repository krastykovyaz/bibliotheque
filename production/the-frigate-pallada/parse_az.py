import re, html, json, sys
def load(n):
    t=open(f"raw/az_{n}.html","rb").read().decode("cp1251",errors="replace")
    i=t.find("<h4>"); 
    body=t[i:]
    end=body.find("<!--Section Begins")  # unlikely
    return body
def parse(n):
    body=load(n)
    out=[];cur=None
    # tokens: h4 blocks and dd lines
    for m in re.finditer(r'<h4>(.*?)</h4>|<dd>(.*?)(?=<dd>|<h4>|</dl>|<hr|$)',body,re.S|re.I):
        if m.group(1) is not None:
            raw=m.group(1)
            parts=re.findall(r'<b>(.*?)</b>',raw,re.S)
            it=re.findall(r'<i>(.*?)</i>',raw,re.S)
            title=" ".join(html.unescape(re.sub('<[^>]+>','',p)).strip() for p in parts if re.sub('<[^>]+>','',p).strip())
            sub=" ".join(html.unescape(re.sub('<[^>]+>','',p)).strip() for p in it)
            cur={"heading":title,"sub":sub,"paras":[]}; out.append(cur)
        else:
            p=html.unescape(re.sub(r'<[^>]+>','',m.group(2))).replace("\xa0"," ").strip()
            if p and cur is not None: cur["paras"].append(p)
    return out
if __name__=="__main__":
    for n in ("0082","0084"):
        s=parse(n); 
        for x in s:
            w=sum(len(p.split()) for p in x["paras"])
            print(n,w,len(x["paras"]),x["heading"][:60])
