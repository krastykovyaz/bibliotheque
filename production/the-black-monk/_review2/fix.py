import glob
F=[("every step: all all this will end","every step: all this will end"),
("They've spoilt it, they've frozen it, they've fouled it, they've mucked it up! The garden's","They've spoilt it, they've defiled it, they've fouled it, they've mucked it up! The garden's"),
("They've fouled it, they've spoilt it, they've frozen it!","They've fouled it, they've spoilt it, they've mucked it up!"),
("the hothouses, the cold pits and his two","the hothouses, the orchard houses and his two"),
("When the deacon handed the priest","When the sexton handed the priest"),
("as at Pesotsky's Kovrin had never","as at Pesotsky's, Kovrin had never")]
files={f:open(f,encoding="utf-8").read() for f in sorted(glob.glob("tr/*.txt"))}
for a,b in F:
    h=[f for f,s in files.items() if a in s]
    assert len(h)==1 and files[h[0]].count(a)==1,(a,h)
    files[h[0]]=files[h[0]].replace(a,b); print(h[0],a)
for f,s in files.items(): open(f,"w",encoding="utf-8").write(s)
