# Book check report — 7 December 2026

All 28 books on the site were checked by a script (`production/qa/check_books.py`, raw output in `findings.json`)
and against YouTube and the two servers. Nothing was changed except the two fixes in section 0.

## What "checked" means here

| Mark | Check | How |
|---|---|---|
| T | Reading text: glued letters, lost spaces, leftover markup, broken characters, wrong alphabet, spelling (English) | script, every paragraph |
| C | English against Russian: same parts, same paragraphs, length of each paragraph | script |
| P | PDFs and covers exist, open, and hold the whole text | script |
| V | Videos: exist on YouTube, public or private, kids mark, link to the book page in the description | YouTube API |
| S | Voice script says the same words as the reading text | script (books with a production folder) |

**Not checked for any book:** listening to the sound, watching the video, the look of PDF pages and pictures,
print order of booklets, thumbnails, whether the translation is accurate sentence by sentence.

## 0. Fixed today

- The Lady with the Little Dog: "Aweek had passed" → "A week" (English), "ИАнна" → "И Анна" (Russian). Seen fixed on the live site.
- Section 2 (Russian text errors) fixed in the sources and reading texts; the Russian PDFs and booklets of Poor Folk and
  A Month in the Country were rebuilt. Still open: the Russian PDF of The Lady with the Little Dog keeps "как- то",
  "как- будто", "два- три" (that PDF was made by hand, before the pipeline). The rebuilt PDF pages were not looked at.

## 1. Checked list

`ok` = checked, nothing found. A number points to the problem in section 2. `-` = does not exist yet.

| Book | T en | T ru | C | P | V en | V ru | S |
|---|---|---|---|---|---|---|---|
| lady-with-the-little-dog | ok | 2.3 | ok | ok | public | - | ok |
| how-much-land | ok | ok | ok | ok | public | - | ok |
| poor-folk | ok | 2.1 | 2.1 | ok | public (4.3) | - | ok |
| vanka | ok | ok | ok | ok | public | - | ok |
| boy-at-christs-tree | ok | ok | ok | ok | public | - | ok |
| wonderful-doctor | ok | ok | ok | ok | public | - | ok |
| the-blizzard | ok | ok | ok | ok | public | - | ok |
| night-before-christmas | ok | ok | ok | ok | 1.1 | - | ok |
| the-overcoat | ok | ok | ok | ok | 1.1 | - | ok |
| the-girl-snow-maiden | ok | ok | 3.2 | ok | 1.1 | public | 3.2 |
| the-sleeping-princess | ok | ok | 3.3 | ok | 1.1 | public | ok |
| moroz-ivanovich | ok | ok | 3.2 | ok | 1.1 | public | ok |
| grey-neck | ok | ok | ok | ok | 1.1 | public | ok |
| dead-princess-and-seven-knights | ok | ok | 3.3 | ok | 1.1 | public | ok |
| borodino | ok | ok | ok | ok | 1.1, 1.2 | - | ok |
| makar-chudra | ok | ok | ok | ok | 1.1 | - | ok |
| a-month-in-the-country | ok | 2.2 | ok | ok | 1.1 | - | ok |
| olesya | ok | ok | ok | ok | 1.1 | - | ok |
| the-scarlet-flower | ok | ok | 3.1 | ok | public | public | ok |
| little-humpbacked-horse | ok | 4.2 | - | ok | public | - | ok |
| filipok | ok | 4.2 | - | ok | public | - | ok |
| white-poodle | ok | ok | ok | ok | public | - | ok |
| the-frog-traveller | ok | ok | ok | ok | public | - | ok |
| ushinsky-stories | ok | ok | 3.2 | ok | public | - | ok |
| the-lion-and-the-little-dog | ok | ok | ok | ok | public | - | ok |
| the-tale-of-the-priest-and-his-workman-balda | ok | ok | 3.3 | ok | public | - | ok |
| krylov-fables | ok | ok | ok | ok | public | - | ok |
| the-tale-of-tsar-saltan | ok | ok | ok | ok | 4.1 | public | ok |

Every kids book has the "made for kids" mark on all its videos. Every video description links to its book page.

## 2. Text errors to fix

2.1 **Poor Folk, Russian.** A paragraph is cut in the middle of a sentence: paragraph 120 ends "…и восхищались восторгом",
paragraph 121 starts "моим. Кусточек ли, аллея…". The English is right. Also "любезный друг,Варвара Алексеевна" has no space after the comma.

2.2 **A Month in the Country, Russian.** Nine places where a dash turned into a hyphen stuck to the word
("не гадал- цап-царап", "слушаю- просто", "хозяином- и больше ничем", "старики- а вы", "поговорить- и притом",
"нездоровыми- и больше", "послушайте- признаться", "слова- подбирай"). One stage direction is glued to the speech
("что ли?Помолчав."). One stray quote ("Пойдем» Вера."). Compare with the source before fixing.

2.3 **The Lady with the Little Dog, Russian.** "как- то", "как- будто", "два- три": a space after the hyphen, three places.
The Russian PDF has the same.

These are faults of our copy, not of the original, so fixing them brings the text back to the original.

## 3. Translation: English and Russian do not match in size

3.1 **The Scarlet Flower: the English is shortened.** 6,778 English words against 6,925 Russian (a full translation is
usually 1.25-1.5 times longer). 24 paragraphs are much shorter than the Russian; the repeated formulas of the tale are cut.
The English video is 36:33, the Russian 55:40. Decide: translate in full, or say on the page that it is retold.

3.2 **The Girl Snow-Maiden, Moroz Ivanovich, Ushinsky: the English adds words** to explain things to a child
(Snow-Maiden is 1.66 times longer than the Russian; "A big brown bear came by, and he asked her" is not in the original).
For Snow-Maiden the voice also says about 170 words more than the reading text on the site. Decide whether that is wanted.

3.3 **Verse books: the English has fewer or more lines** than the Russian (Sleeping Princess 276/366, Dead Princess 417/552,
Tsar Saltan 941/996, Balda 196/189). Word counts are normal, so lines were joined, not dropped. Low priority; only matters
if the two languages should stand line against line.

3.4 **Books uploaded but not on the site** (English text checked on 7 December against the Russian source, same script checks):

| Book | Result |
|---|---|
| childhood, children-chekhov, ruslan-and-ludmila, the-blind-musician | ok |
| the-islanders | ok (one "**" left in the text) |
| a-common-story | **not ok**, see below |

**A Common Story** (compared in full with the ru.wikisource text on 7 December):

- It is an abridged edition by design (`build_inputs.py`; the note in book.json says so). The novel has 97,033 Russian
  words, ours has 62,233.
- Parts I-XIII (all of Part One of the novel) and the Epilogue (XX): complete, every paragraph is the original word for word.
- Parts XIV-XIX (Part Two of the novel): 9,579 of 46,936 original words kept (20%), joined by 69 "bridge" paragraphs
  (2,596 words) **written by us in Russian**, not by Goncharov. They are printed in the Russian text without any mark.
- English against Russian: complete everywhere except part XVI, where 6 paragraphs (15, 19, 37, 41, 44, 74) are
  shortened in English although the Russian paragraph is printed whole (about 230 words missing in all).
- The nine videos (private) read this abridged text.

**Done on 7 December:** the user chose the full text. Part Two is translated in full, the book rebuilt as 28 parts in
14 videos (commit d19a799). Render queued; nothing about the new videos is verified yet. The nine old private videos of the
abridged version are still on YouTube.

## 4. Missing pieces

4.1 **Tsar Saltan has no English video.** The English page was added only so the Russian one could go up.

4.2 **Little Humpbacked Horse and Filipok have no Russian edition on the site.**

4.3 **Poor Folk** has both the 4.5-hour video and the six parts public on YouTube; the site links only to the long one.

4.4 **Uploaded but not on the site, all private:** A Common Story (9 parts), Childhood (5), Children by Chekhov (1),
Ruslan and Ludmila (2), The Islanders (3).

4.5 **Russian video missing for 19 books** (Gemini queue, a few each week).

## 1.1 / 1.2 Videos the visitor cannot see

1.1 **23 videos linked from the site are private**, so the page says "video coming soon":

| Book | Private videos |
|---|---|
| a-month-in-the-country | all 5 parts |
| olesya | all 4 parts |
| the-overcoat | both parts |
| night-before-christmas | parts 2 and 3 (part 1 is public) |
| borodino, makar-chudra | 1 each |
| grey-neck, moroz-ivanovich, the-girl-snow-maiden, the-sleeping-princess, dead-princess-and-seven-knights | English, 1 each |

Borodino, Makar Chudra and The Sleeping Princess are in the Gemini re-voicing queue, so they can wait for the new version.

1.2 **Old Borodino (3 minutes, Ah28t6eZmK8) is still public** while the newer 9-minute one is private.

## 5. System

- Automatic linking of a new upload to its book page has never run on a real upload; series parts are never linked automatically.
- The main server has 1.9 GB free (80% full); a deploy takes 15-30 minutes.
- The YouTube sign-in expires about every 7 days (the Google project is in Testing mode) and uploads then stop.
- Live site: all 298 addresses (56 book pages, the PDFs, the covers) answer 200.
- No failed-upload or failed-render markers on either server today.
- Running now: The Blind Musician (video render, 4.9 hours of audio); Gemini English voices done today for Vanka and Borodino.

## 6. Looked like errors, but are not

- "***" and "Р**" in The Blizzard: Pushkin's own.
- Closing quotes without opening ones in verse: a speech runs over several lines.
- Russian words in English PDFs: the original title on the title page.
- British spelling, and foreign words in A Month in the Country and White Poodle.

## Suggested order for the next fix

1. Set the 23 private videos public (1.1) and hide or delete old Borodino (1.2) — your action in YouTube Studio.
2. Fix the Russian text errors (2.1-2.3) and rebuild those three Russian PDFs.
3. Decide about The Scarlet Flower (3.1).
4. Publish or drop the five uploaded books that are not on the site (4.4).
5. English video for Tsar Saltan (4.1); Russian editions for the two books without one (4.2).
