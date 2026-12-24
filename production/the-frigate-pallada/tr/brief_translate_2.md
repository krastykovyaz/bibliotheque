# Brief for the translators of blocks 6-14 (The Frigate Pallada, Goncharov)

You translate ONE block of the Russian text into English for an audiobook and a reading edition. The Russian is `source_clean.json` (never edit it); the block is entry N of `blocks.json`; print the Russian with
`../pipeline/.venv/bin/python show_block.py N` (run it in production/the-frigate-pallada ; long blocks: pipe through `sed -n 'a,bp'`).
Read in full first, in this order: tr/style_sheet.md, tr/style_sheet_2.md (the rules, names, speaker codes, output format), and look at ONE finished example: the start of tr/04_II.1-46.txt (`head -c 6000`) and tr/gloss_04.txt, tr/speakers_04.txt.
Write ONLY your own three-four files, named by your block number NN (two digits): tr/<block file name from blocks.json>.txt (the translation), tr/gloss_NN.txt, tr/names_NN.txt, tr/speakers_NN.txt (only if someone speaks who is named). No other file. No git. Never pkill/killall.
Temporary files only in <tmp> .
Translate fresh from the Russian, the WHOLE block, every paragraph, one line per paragraph, in order (check_tr.py counts); write it in several pieces (append with cat >> or Write of pieces of ~10-12 paragraphs): a block is 5,000-6,000 Russian words
(7,000-8,000 English) and must not be rushed or abridged: the ratio English/Russian words is about 1.2-1.45 per paragraph. Keep Goncharov's long sentences, jokes, irony, lyrical passages and the mock-heroic tone. Quote marks: curly “ ”.
Mark real dialogue with |X| as in the style sheet (check every conversation; untagged dialogue is the commonest fault). Run `../pipeline/.venv/bin/python check_tr.py tr/<your file>.txt` until it says OK; read its LEN / DIALOGUE-UNTAGGED / QUOTES lines: fix real faults.
Words in Latin letters in the Russian (French, German, English, Latin, Dutch) stay exactly as printed; each distinct phrase gets a line in gloss_NN.txt (`phrase | meaning`); also glossary lines for realia, historical figures, songs, verse, jokes (10-50 lines).
Final report (short, in English): block number, lines/paragraphs and words (from check_tr), speakers used, what you are unsure of (unidentified names, quotations, puns, offensive period terms and how you rendered them), nothing else.
