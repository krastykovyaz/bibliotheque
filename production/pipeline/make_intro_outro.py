#!/usr/bin/env python3
"""Two extra cards for a video with music (run in the book folder, needs headless Chrome and the pipeline venv for the QR code):
  video_assets/intro_info.png  about the story: title, author, year, for whom it was written, who reads, the music
  video_assets/outro_card.png  the Bibliothèque colours over a blurred copy of the last picture, with a QR code to the book page
book.json may have "dedication" (one line: for whom the story was written) and "music_credit"."""
import base64, io, json, os, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import book, qrcode
B, BASE = book.load()
PIPE = book.PIPE
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
RU = os.environ.get("BOOK_LANG") == "ru"
ART_DIR = os.path.join(BASE, "video_assets")
OUT = os.path.join(BASE, "video_assets_ru" if RU else "video_assets")
R = B.get("ru", {})
SITE = "https://biblio.unilu.space"
FONTS = f"""@font-face{{font-family:Lora;src:url(file://{PIPE}/fonts/lora-latin-400-normal.woff2) format("woff2");font-weight:400}}
@font-face{{font-family:Lora;src:url(file://{PIPE}/fonts/lora-latin-600-normal.woff2) format("woff2");font-weight:600}}"""
if RU:
    FONTS += f"""@font-face{{font-family:Lora;src:url(file://{PIPE}/fonts/lora-cyrillic-wght-normal.woff2) format("woff2");font-weight:400 700;unicode-range:U+0301,U+0400-045F,U+0490-0491,U+04B0-04B1,U+2116}}"""
def _last_art():
    if B.get("scenes"):
        return f"art_{B['scenes'][-1]['art']}.png"
    pool = B.get("art_pool")
    if pool:
        return f"art_{list(pool.values())[-1][-1]}.png"
    return f"art_{list(B['art'].values())[-1]}.png"
LAST_ART = os.environ.get("OUTRO_ART") or _last_art()


def shot(html, png):
    p = os.path.join(OUT, "_tmp.html"); open(p, "w", encoding="utf-8").write(html)
    subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--force-device-scale-factor=1", "--virtual-time-budget=8000",
                    f"--screenshot={png}", "--window-size=1920,1080", f"file://{p}"], check=True, capture_output=True)
    os.remove(p)


def qr(url):
    q = qrcode.QRCode(border=2, box_size=12); q.add_data(url); q.make(fit=True)
    b = io.BytesIO(); q.make_image(fill_color="#171c3a", back_color="#f4ead2").save(b, format="PNG")
    return "data:image/png;base64," + base64.b64encode(b.getvalue()).decode()


cover = f"file://{BASE}/art/png/{'cover_ru' if RU else 'cover'}.png"
note = B.get("publication_note") or f"{B.get('year', '')}"
ded = B.get("dedication", "")
title, author, presents = B["title"], B["author"], "Bibliothèque presents"
reads = "Full-cast English audiobook, with the illustrated book free on our site"
music_word, scan = "Music", "The illustrated book and more classics"
if RU:
    title, author, presents = R["title"], R["author"], "Bibliothèque представляет"
    note, ded = R.get("publication_note", ""), R.get("dedication", "")
    reads = "Аудиокнига по ролям; иллюстрированное издание бесплатно на нашем сайте"
    music_word, scan = "Музыка", "Иллюстрированная книга и другая классика"
import choose_music
mood = choose_music.choose(B)[0]
MOOD = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "music", "moods.json")))[mood]
music = MOOD["credit_ru"] if RU else (B.get("music_credit") or MOOD["credit"])
shot(f"""<style>{FONTS}html,body{{margin:0}}body{{width:1920px;height:1080px;background:#171c3a;position:relative;overflow:hidden;font-family:Lora,serif;color:#f4ead2}}
.bg{{position:absolute;left:-240px;top:-620px;width:2400px;height:2400px;filter:blur(46px) brightness(.5);display:block}}
.box{{position:absolute;left:0;right:0;top:0;bottom:0;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center}}
.k{{font-size:26px;letter-spacing:.34em;text-transform:uppercase;color:#e3c27a}}
h1{{font-weight:600;font-size:150px;margin:26px 0 8px}}.by{{font-size:46px;color:#f4ead2}}
.line{{width:300px;border-top:2px solid #c79a4a;margin:44px 0}}
.d{{font-size:36px;line-height:1.5;max-width:1200px}}.s{{font-size:28px;color:#e3c27a;margin-top:34px;line-height:1.5;max-width:1300px}}</style>
<img class="bg" src="{cover}"><div class="box"><div class="k">{presents}</div><h1>{title}</h1>
<div class="by">{author}, {B['year']}</div><div class="line"></div>
<div class="d">{note}</div>{f'<div class="d" style="margin-top:14px;font-style:italic">{ded}</div>' if ded else ''}
<div class="s">{f'{music_word}: {music}' if music else ''}</div></div>""",
     os.path.join(OUT, "intro_info.png"))

url = f"{SITE}{'/ru' if RU else ''}/book/{B['slug']}/"
shot(f"""<style>{FONTS}html,body{{margin:0}}body{{width:1920px;height:1080px;background:#171c3a;position:relative;overflow:hidden;font-family:Lora,serif;color:#f4ead2}}
.bg{{position:absolute;left:-240px;top:-620px;width:2400px;height:2400px;object-fit:cover;filter:blur(60px) brightness(.45) saturate(.8);display:block}}
.fog{{position:absolute;inset:0;background:radial-gradient(ellipse at 50% 45%,rgba(199,154,74,.28),rgba(23,28,58,.78) 70%)}}
.box{{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center}}
.k{{font-size:28px;letter-spacing:.34em;text-transform:uppercase;color:#e3c27a}}
h1{{font-weight:600;font-size:120px;margin:22px 0 6px}}.line{{width:300px;border-top:2px solid #c79a4a;margin:30px 0}}
.row{{display:flex;align-items:center;gap:56px}}.row img{{width:330px;height:330px;display:block;border:14px solid #f4ead2;border-radius:6px;box-sizing:content-box}}
.t{{text-align:left;font-size:38px;line-height:1.5;max-width:700px}}.u{{font-size:30px;color:#e3c27a;margin-top:18px;word-break:break-all}}</style>
<img class="bg" src="file://{ART_DIR}/{LAST_ART}"><div class="fog"></div><div class="box"><div class="k">Bibliothèque</div><h1>{title}</h1>
<div class="line"></div><div class="row"><img src="{qr(url)}"><div class="t">{scan}<div class="u">{url.replace('https://', '')}</div></div></div></div>""",
     os.path.join(OUT, "outro_card.png"))
print("cards written:", OUT)
