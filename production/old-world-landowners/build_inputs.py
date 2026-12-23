#!/usr/bin/env python3
"""Old World Landowners: from source_clean.json (the Russian) and tr/*.txt (the English, one paragraph a line, speaker marks |A| |P| |S| |N|,
picture marks @name) writes translation_en.json, scenes.json, the English and Russian voice scripts and the Gemini voices.
The Russian text is cut into speakers by pipeline/ru_split.py without changing a letter."""
import glob, json, re, sys
sys.path.insert(0, "../pipeline")
import ru_split

P = "Old_World_Landowners"
KEYS = ["I", "II", "III", "IV", "V"]
SPK = {"N": "NARRATOR", "A": "AFANASY IVANOVICH", "P": "PULKHERIA IVANOVNA", "S": "NICHIPOR"}

source = json.load(open("source_clean.json", encoding="utf-8"))
T, rows, scenes, part, art = {}, [], [], None, None
# a picture that starts in the middle of a paragraph, at the first row of that speaker
EXTRA = {("IV", 6, "PULKHERIA IVANOVNA"): "19b_cat_returns"}
for line in "\n".join(open(f, encoding="utf-8").read() for f in sorted(glob.glob("tr/*.txt"))).split("\n"):
    if not line.strip():
        continue
    if line.startswith("== "):
        part = line[3:].strip(); T[part] = []; continue
    if line.startswith("@"):
        art = line[1:].strip(); continue
    bits = re.split(r"\|([A-Z])\|", line)
    segs = ([("N", bits[0])] if bits[0] else []) + list(zip(bits[1::2], bits[2::2]))
    segs = [(SPK[s], t.strip()) for s, t in segs if t.strip()]
    T[part].append(" ".join(t for _, t in segs).replace("” —", "”—"))      # no space where narration resumes with a dash after a quotation
    n = len(T[part])
    for s, t in segs:
        rows.append({"id": len(rows) + 1, "part": part, "paragraph": n, "speaker": s, "text": t})
        art = EXTRA.pop((part, n, s), art)
        if art:
            scenes.append({"id": rows[-1]["id"], "art": art}); art = None
assert not EXTRA, EXTRA

assert list(T) == KEYS
for x in source:
    e = T[x["part"]]
    assert len(e) == len(x["paragraphs"]), (x["part"], len(x["paragraphs"]), len(e))
    for n, (r_, e_) in enumerate(zip(x["paragraphs"], e), 1):
        a_, b_ = len(r_.split()), len(e_.split())
        if a_ > 6 and not (1.0 <= b_ / a_ <= 1.9):
            print("CHECK length", x["part"], n, a_, b_, r_[:60], "|", e_[:60])

# Russian rows. Paragraphs with guillemet speech or two characters are given as exact pieces of the source; the rest are cut at the dashes.
A, Pu = "AFANASY IVANOVICH", "PULKHERIA IVANOVNA"
src = {(x["part"], n): t for x in source for n, t in enumerate(x["paragraphs"], 1)}


def key_of(start):
    ks = [k for k, t in src.items() if t.startswith(start)]
    assert len(ks) == 1, (start, ks)
    return ks[0]


QUOTES = {
    "Нельзя было глядеть": [(Pu, "«Это вы продавили стул, Афанасий Иванович?»"), (A, "«Ничего, не сердитесь, Пульхерия Ивановна: это я».")],
    "Оба старичка": [(A, "«Киш, киш! пошли, гуси, с крыльца!»")],
    "За садом находился": [(Pu, "«Кис, кис!»")],
    "Задумалась старушка": [(Pu, "«Это смерть моя приходила за мною!»")],
    "Бедная старушка!": [(A, "«Может быть, вы чего-нибудь бы покушали, Пульхерия Ивановна?»")],
    "Покойницу положили": [(A, "«Так вот это вы уже и погребли ее! зачем?!»")],
    "Когда мы сели за стол": [(A, "«Что это так долго не несут кушанья?»")],
    "«Вот это то кушанье": [(A, "«Вот это то кушанье,"), (A, "— это то кушанье,"),
                            (A, "— Это то кушанье, которое по... по... покой... покойни...»")],
    "Он не долго после того": [(A, "«Это Пульхерия Ивановна зовет меня!»")],
    "Он весь покорился": [(A, "«Положите меня возле Пульхерии Ивановны»,")],
    "— Грех плакать": [(Pu, "— Грех плакать, Афанасий Иванович! Не грешите и Бога не гневите своею печалью. Я не жалею о том, что умираю. Об одном только жалею я"),
                       (Pu, ": я жалею о том, что не знаю, на кого оставить вас, кто присмотрит за вами, когда я умру. Вы как дитя маленькое: нужно, чтобы любил вас тот, кто будет ухаживать за вами.")],
}
quotes = {key_of(k): v for k, v in QUOTES.items()}
ru_split.ATTR = re.compile(ru_split.ATTR.pattern[:-1] + "|прерывала|подхватывала|говорила|отвечал|сказала|говарив|прибавлял)", re.I)
KINDS = {}
by = {}
for r in rows:
    by.setdefault((r["part"], r["paragraph"]), []).append(r["speaker"])
rurows = []
for key, text in src.items():
    S = [s for s in dict.fromkeys(by[key]) if s != "NARRATOR"]
    if key in quotes:
        segs, rest = [], text
        for s, q in quotes[key]:
            assert q in rest, (key, q)
            before, rest = rest.split(q, 1)
            segs += [("NARRATOR", before), (s, q)]
        segs.append(("NARRATOR", rest))
    elif S:
        assert len(S) == 1 and text.startswith("—"), (key, S, text[:50])
        segs = [("NARRATOR" if k == "N" else S[0], t) for k, t in ru_split.cut_dash(text)]
    else:
        segs = [("NARRATOR", text)]
    merged = []
    for s, t in segs:
        if merged and (not any(c.isalnum() for c in t) or merged[-1][0] == s and key not in quotes):
            merged[-1] = (merged[-1][0], merged[-1][1] + t)
        elif any(c.isalnum() for c in t):
            merged.append((s, t))
    assert ru_split.norm("".join(t for _, t in merged)) == ru_split.norm(text), key
    rurows += [{"id": 0, "part": key[0], "paragraph": key[1], "speaker": s, "text": t.strip()} for s, t in merged]
for n, r in enumerate(rurows, 1):
    r["id"] = n

for key in src:
    a = [r["speaker"] for r in rows if (r["part"], r["paragraph"]) == key]
    b = [r["speaker"] for r in rurows if (r["part"], r["paragraph"]) == key]
    if a != b:
        print("SHAPE", key, a, b, [r["text"][:50] for r in rurows if (r["part"], r["paragraph"]) == key])


def dump(o, f):
    json.dump(o, open(f, "w", encoding="utf-8"), ensure_ascii=False, indent=1)


dump(T, "translation_en.json")
dump(scenes, "scenes.json")
dump(rows, f"{P}_voice_script.json")
dump(rurows, f"{P}_voice_script_ru.json")
with open(f"{P}_voice_script.md", "w", encoding="utf-8") as f:
    cur = None
    for r in rows:
        if r["part"] != cur:
            cur = r["part"]; f.write(f"\n## {cur}\n\n")
        f.write(f"**{r['speaker']}**: {r['text']}\n\n")

V = {"NARRATOR": "Charon", A: "Algieba", Pu: "Vindemiatrix", "NICHIPOR": "Algenib"}
assert {r["speaker"] for r in rows} == set(V) == {r["speaker"] for r in rurows} | {"NICHIPOR"}
voices = {k: {"voice": v, "style": ""} for k, v in V.items()}
dump(voices, "voices_gemini_en.json")
dump(voices, "voices_gemini.json")

we = sum(len(t.split()) for k in KEYS for t in T[k])
wr = sum(len(p.split()) for x in source for p in x["paragraphs"])
print("paragraphs", sum(map(len, T.values())), "| RU words", wr, "| EN words", we, "| about", round(we / 150), "min | rows", len(rows), len(rurows), "| scenes", len(scenes))
cw, cum = 0, {}
for r in rows:
    cum[r["id"]] = cw; cw += len(r["text"].split())
cuts = [cum[s["id"]] for s in scenes] + [cw]
print("scene minutes:", [(s["art"][:3], round((b - a) / 150, 1)) for s, a, b in zip(scenes, cuts, cuts[1:])])
