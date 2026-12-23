#!/usr/bin/env python3
"""raw/ru_base.json (Wikisource + az.lib.ru) -> raw/ru_clean0.json with the mechanical scan clean-up, each kind counted in raw/ru_clean_log.json:
stress marks removed, Latin/Cyrillic look-alike letters repaired, '―' -> '—', stray control character removed, doubled brackets of footnote translations."""
import json, re, collections, unicodedata
ru = json.load(open("raw/ru_base.json")) if __name__ == "__main__" else {}
LAT2CYR = dict(zip("aceopxykmhtbACEOPXYKMHTB", "асеорхуkмнтвАСЕОРХУКМНТВ".replace("k", "к")))
CYR2LAT = {v: k for k, v in LAT2CYR.items()}
ACC = {"ò": "о", "ó": "о", "à": "а", "á": "а", "è": "е", "é": "е", "ì": "и", "í": "и", "ù": "у", "ú": "у", "ý": "у", "ỳ": "у", "Ò": "О", "Ó": "О", "À": "А", "Á": "А", "È": "Е", "É": "Е"}
log = collections.Counter(); samples = {}
def note(kind, s=None):
    log[kind] += 1
    if s: samples.setdefault(kind, [])
    if s and len(samples[kind]) < 12: samples[kind].append(s)
def fixword(w):
    cyr_real = re.search("[бгдёжзийлпфцчшщъыьэюяБГДЁЖЗИЙЛПФЦЧШЩЪЫЬЭЮЯ]", w)   # letters that have no Latin look-alike
    lat_real = re.search("[bdfghijklmnqrstuvwzBDFGHIJKLMNQRSTUVWZàâçéèêëîïôûùüœæ]", w)
    return cyr_real, lat_real
def clean_par(p):
    q = p
    q = q.replace("\uf00f", "")
    q = q.replace("―", "—")
    q = q.replace("[[", "[").replace("]]", "]").replace("],]", ",]")
    # stress marks: combining acute/grave (after Cyrillic or Latin vowels), and precomposed accented Latin vowels inside Cyrillic words
    q2 = unicodedata.normalize("NFC", q.replace("\u0301", "").replace("\u0300", ""))
    if q2 != q: log["stress marks (combining) removed"] += 1; q = q2
    def acc(m):
        w = m.group(0)
        if re.search("[а-яёА-ЯЁ]", re.sub("[òóàáèéìíùúýỳÒÓÀÁÈÉ]", "", w)):
            r = "".join(ACC.get(c, c) for c in w)
            if r != w: note("accented Latin vowel in a Russian word -> plain Cyrillic", w + " -> " + r)
            return r
        return w
    q = re.sub(r"[A-Za-zÀ-ÿА-Яа-яЁё]+", acc, q)
    def mixed(m):
        w = m.group(0)
        if not (re.search("[А-Яа-яЁё]", w) and re.search("[A-Za-zÀ-ÿ]", w)): return w
        cyr_real, lat_real = fixword(w)
        if cyr_real and lat_real: return w
        if cyr_real or (not lat_real and sum(c in LAT2CYR for c in w) >= 1 and sum(c in "АаВвЕеКкМмНнОоРрСсТтУуХх" for c in w) < len(w) / 2 and False):
            r = "".join(LAT2CYR.get(c, c) for c in w)
        elif lat_real:
            r = "".join(CYR2LAT.get(c, c) for c in w)
        else:   # only look-alikes: decide by majority
            nc = sum("А" <= c <= "я" for c in w); r = "".join(LAT2CYR.get(c, c) for c in w) if nc * 2 < len(w) else "".join(CYR2LAT.get(c, c) for c in w)
        if r != w: note("Latin/Cyrillic look-alike letters", w + " -> " + r)
        return r
    q = re.sub(r"[A-Za-zÀ-ÿА-Яа-яЁё]+", mixed, q)
    q = re.sub(r"(?<=[A-Za-zÀ-ÿ])'(?=[A-Za-zÀ-ÿ])", "’", q)   # apostrophes in French: same form as in the rest of the text
    q = re.sub(r"\s+", " ", q).strip()
    return q
if __name__ == "__main__":
    out = {}
    for k, v in ru.items():
        out[k] = [clean_par(p) for p in v]
        out[k] = [p for p in out[k] if p]
    json.dump(out, open("raw/ru_clean0.json", "w", encoding="utf-8"), ensure_ascii=False, indent=0)
    json.dump({"counts": log, "samples": samples}, open("raw/ru_clean_log.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(dict(log))
    for k, v in samples.items(): print(k, v[:8])
    