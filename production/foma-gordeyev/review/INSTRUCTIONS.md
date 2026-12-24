# Aligner / second reader: Gorky, Фома Гордеев (1899) against Herman Bernstein's English (1901, Gutenberg #2709)

Folder: production/foma-gordeyev/
Input: review/in/<CHAPTER>.txt for your chapters: the Russian paragraphs [i], then the English cut into numbered sentences <n>. Read every line (Read tool, in slices).
Important: the Russian is Gorky's later REVISED text; Bernstein translated the earlier (1900) text. So the English often has passages, sometimes long ones, that the Russian no longer contains. Those stay unassigned. The Russian may also have things the English lacks.

Output: ONE file review/out/<CHAPTER>.json per chapter (write each when that chapter is done):
{
 "map": {"0": [0, 2], "1": [3, 3], "2": null, ...},   // EVERY Russian paragraph index -> [first, last] English sentence id (inclusive) that translates it, or null if the English has nothing for it
 "splits": [{"s": 41, "ru": [12, 13], "at": "and then he"}],  // only when ONE English sentence covers TWO Russian paragraphs: "at" = exact substring of sentence 41 where the part for paragraph 13 starts. Sentence 41 is then listed in neither range end unless it is also covered normally; give ranges for 12 and 13 that do NOT include 41 (null if nothing else).
 "differences": [{"par": 5, "kind": "omission|mistranslation|name|other", "ru": "short quote", "en": "short quote", "note": "..."}],  // omission = Russian content of a sentence or more missing in the English (also every null paragraph); report real mistranslations only
 "english_only": [{"first": 120, "last": 160, "note": "what this passage is about"}],   // runs of English sentences with no Russian counterpart
 "ru_errors": [{"par": 7, "old": "exact snippet 10-60 chars occurring once in the paragraph", "new": "corrected", "why": "..."}],  // only unmistakable OCR/scan errors in the Russian (broken word, missing letter); never style, spelling of the period, punctuation taste
 "coverage": "one candid sentence on how thoroughly you read"
}
Rules: a sentence id belongs to at most one paragraph. Ranges normally increase with the paragraph index. Sentences inside a range are ALL included, so a range must not span English-only material: if English-only sentences sit in the middle of a paragraph's translation, give a list of ranges instead: "7": [[10, 12], [15, 16]].
English sentences that loosely paraphrase the Russian (a reworded version of the same moment) DO belong to that paragraph. English-only = content the Russian simply does not have. Check carefully around the joins.
Do not edit other files, do not run git, never retype the English text. Validate each JSON with python3 -c "import json;json.load(open(...))". Final report: 5 lines max (counts of null paragraphs, English-only sentences, anything important).
