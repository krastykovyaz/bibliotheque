# Aligner / proofreader: Gorky, «Детство» against the 1915 English "My Childhood" (The Century Co.), which is an OCR scan

Folder: production/gorky-childhood/
Input: review/in/<CHAPTER>.txt for your chapters: the Russian paragraphs [i], then the OCR English cut into numbered sentences <n>. Read every line of both (Read tool, in slices).
The page images, when the OCR is unreadable: https://archive.org/download/mychildhood00gorkiala/page/n<N>.jpg where N is the number in {p.N} or a neighbour (fetch with curl into the scratchpad and Read the jpg; only when really needed).

Output: ONE file review/out/<CHAPTER>.json per chapter (write it as soon as that chapter is done):
{
 "map": {"0": [0, 2], "1": [3, 3], "2": null},   // EVERY Russian paragraph index -> [first,last] English sentence id (inclusive) translating it, or a list of ranges [[10,12],[15,16]], or null if nothing
 "splits": [{"s": 41, "ru": [12, 13], "at": "and then he"}],  // only when ONE English sentence covers TWO (or more) Russian paragraphs (common with verse and dialogue): "at" = exact substring of sentence 41 (AFTER your fixes) where the part for paragraph 13 starts; for 3 paragraphs give two entries [12,13] and [13,14]. Do not include sentence 41 in any range.
 "fixes": [{"s": 7, "old": "exact snippet of sentence 7", "new": "corrected", "why": "ocr"}],  // every OCR error: broken/garbled words, stray marks, digits or * standing for ? ! or quotes, lost or mangled quotation marks, running heads, page numbers, picture captions inside the text, line-break hyphens. "old" must occur exactly once in the sentence; to delete junk use new "". Also real dropped or duplicated lines: check against the page image and restore the printed words.
 "add": {"12": "English translation of Russian paragraph 12"},  // paragraphs whose map is null: translate them yourself, faithfully, in the style of the edition (American spelling, same name spellings)
 "supplement": [{"par": 5, "after": "exact substring of the paragraph's assembled English, or \"\" for the start", "text": "your translation"}],  // a sentence or clause of the Russian that the English LEAVES OUT inside a paragraph that is otherwise translated (cuts, censorship of coarse or religious matter, skipped verse lines): translate it
 "replace": [{"s": 30, "text": "full new sentence", "why": "..."}],  // only for a REAL mistranslation that changes the meaning (who did what, wrong number, a passage turned around); not style
 "differences": [{"par": 5, "kind": "omission|condensed|mistranslation|name|other", "note": "..."}],  // an honest list of every omission, condensation and error you found
 "coverage": "one candid sentence on how thoroughly you compared"
}
Rules: a sentence id belongs to at most one paragraph; every sentence that translates something must be assigned (leave unassigned only junk: captions, running heads, or text with no Russian counterpart). A footnote may sit in the middle of a paragraph in the English (bottom of a page): map it to the Russian "* ..." footnote paragraph and take it out of the surrounding range. The Russian footnote paragraphs start with "* "; their English starts with "* " too (fix the OCR marker to that).
Never edit the Russian. Do not edit other files, do not run git. Do not retype English that needs no change. Validate each JSON with python3 -c "import json;json.load(open(...))". Final report: at most 8 lines (null paragraphs, supplements, whether the chapter is condensed and roughly how much, anything important).
