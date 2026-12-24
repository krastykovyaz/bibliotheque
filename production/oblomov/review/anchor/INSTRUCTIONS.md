# Anchor reader: Oblomov (Goncharov), Russian chapters vs C. J. Hogarth's English (Gutenberg #54700, 1915)

Hogarth's English is a heavily abridged, free version: some Russian chapters are rendered nearly in full, some only in a few paragraphs of summary, some may be missing. His own chapter divisions (5 / 3 / 4 / 6 chapters in Parts I-IV) do NOT match Goncharov's (11 / 12 / 12 / 11), so we need to know where each Russian chapter begins in the English.

You get, for ONE Part N:
- review/anchor/part_N_en.txt : the whole English text of that Part as numbered sentences "[id] text" (ids 0.., "¶" marks the start of an English paragraph).
- review/anchor/part_N_ru.txt : for each Russian chapter of the Part: number of paragraphs and words, first 3 and last 2 paragraphs (shortened). If you need more of the Russian, the full text is in source_clean.json (a list of {"part": "1.IV", "paragraphs": [...]}; read it with python3, e.g. print paragraphs i..j of a chapter). Folder: production/oblomov

Task: for EVERY Russian chapter of your Part, in order, find the id of the FIRST English sentence that renders (even in compressed form) the content of that chapter, i.e. where the chapter begins in the English. Read the English properly (all of it, it is not very long) and the Russian openings; use names, events and quotations as anchors. A chapter that Hogarth leaves out completely gets null. Chapters that he squeezes into a few sentences get the start of that squeeze (and say so in the note). The starts must be non-decreasing; two chapters may share a start only if the earlier one has no English of its own (then give the earlier one null). Every English sentence belongs to the chapter whose start is the last one not after it (sentences before the first chapter's start do not exist: chapter 1 of the Part normally starts at 0), so if Hogarth has a linking sentence of his own between two chapters, put it with the chapter that follows it only if it introduces it, else leave it with the earlier one.
Also give for each chapter the end id (last English sentence that still belongs to the chapter's content, usually next start - 1) and a note: "full" (nearly all of the Russian is there), "condensed" (about half), "summary" (a fraction, mostly summarised), or "none".
Beware: Hogarth sometimes moves a thing earlier/later, and merges Russian chapters; the Russian chapter openings alone may not decide it: check the middles with the full Russian where in doubt. Do not guess blindly: if a boundary is uncertain between ids a and b, pick the best and say "uncertain a-b" in the note.

Output: write ONE JSON file review/anchor/anchors_N.json:
{"part": "N", "chapters": {"N.I": {"start": 0, "end": 185, "coverage": "condensed", "note": "..."}, ...}, "summary": "2-4 sentences: how Hogarth treats this Part, what is missing, what is moved"}
Validate it with python3 (json.load). Do not edit any other file. Final message: only the file path and the summary line.
