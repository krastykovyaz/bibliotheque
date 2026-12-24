# Second reader brief (Anna Karenina, RU vs EN)
Work ONLY in production/anna-karenina (run commands with that as cwd). Write ONLY your own file review/readerNN.json (NN = your group number + 1, two digits). Do not edit any other file. No git, no network.
Text: RU = ru.wikisource.org (Nauka 1970), EN = Constance Garnett (Gutenberg #1399). `python3 show.py --group G` prints every machine alignment group of your chapters (review/groups.json line G), full text, with indices (R = Russian paragraph, E = English paragraph, 0-based, per chapter). Read ALL of it (use `python3 show.py <chapter>` per chapter if output is cut off).
Your jobs, per chapter:
1. ALIGNMENT. Machine groups come from a length-based aligner. Where a group is wrong (paragraphs shifted/merged/split wrongly), give a replacement. Garnett's paragraphing often differs from Tolstoy's: 2 RU : 1 EN is fine if the EN really covers both. An RU paragraph Garnett left out = group with "en": []. An EN paragraph absent in RU = "ru": []. Every RU and EN paragraph index must stay in order and be covered exactly once.
2. DIFFERENCES (substantive only): omissions, additions, mistranslations, softenings (kind in: omission, addition, mistranslation, softened). Garnett's wording is NOT to be edited; just list honestly. Do not list free style choices, idioms rendered naturally, or tiny word-order changes. Short quotes (ru/en) of the relevant words.
3. ru_fixes: obvious scan/typing errors in the RUSSIAN only (stray digits, mixed Latin/Cyrillic letters inside a word, doubled word, glued/split words, broken punctuation). NOT edition variants or old spelling. "old" must be a short exact substring occurring in exactly ONE paragraph of that chapter; "new" its fix. When unsure, do not fix.
4. en_fixes: obvious scan errors in the English (typos like "bands" for "hands"). Same exactness rules. Do not change Garnett's wording or spelling variants.
Never invent. Keep the epigraph paragraph of 1.I (R0 and E0, added by us) as is.
Output JSON (UTF-8) in review/readerNN.json:
{"alignment_fixes":[{"chapter":"1.II","replace_groups_from_index":A,"replace_groups_to_index":B,"new_groups":[{"ru":[..],"en":[..]},...],"why":"..."}],
 "differences":[{"chapter":"1.II","ru_par":14,"en_par":11,"kind":"omission","ru":"...","en":"","note":"..."}],
 "ru_fixes":[{"chapter":"..","old":"..","new":"..","why":".."}],
 "en_fixes":[{"chapter":"..","old":"..","new":"..","why":".."}],
 "coverage":"honest one paragraph: what you read, how, what may have been missed"}
alignment_fixes: indices are MACHINE group indices as shown by show.py (inclusive range); new_groups must cover exactly the same RU and EN paragraphs as the replaced range; do not give overlapping ranges within one chapter. Validate your JSON with python3 -c "import json;json.load(open('review/readerNN.json'))" and check coverage with a small script of your own before finishing. Final answer: 3 lines (counts, anything odd).
