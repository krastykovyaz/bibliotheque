Task: check Juliet Soskice's 1917 English translation of Nekrasov's "Who Is Happy in Russia?" against the Russian, part by part, and translate what is missing.

For each part NN given to you, read ../ru_parts/NN.txt (Russian, numbered lines) and NN.soskice.txt (English, numbered lines) in full, side by side
(in chunks of a few hundred lines). Do not judge by line counts only: Soskice's lines are often split differently. Find
 - Russian passages (from about 2 lines up) that have no English counterpart,
 - passages she condensed so much that content is lost (e.g. 8 Russian lines rendered as 2, a song cut short),
 - rows "* * *" (censored in her source) where our Russian now has the text, or rows of dots,
 - serious blocks of mistranslation (whole passage says something else). Ignore small liberties and single words.
Then translate those passages yourself from the Russian, into English verse close to Soskice's manner (short lines, line for line with the Russian,
natural rhythm, rhyme not required; her spellings of names: Pakhom, Prov, Matrona, Vlasuchka, Grisha, Pomyeshchick etc.).

Write NN.add.txt (only if something is needed) in this exact format, blocks separated by their directive lines:
    @after 123          <- insert the following lines after line 123 of NN.soskice.txt (0 = at the very start)
    ...english lines, blank lines = stanza breaks...
    @replace 200 205    <- replace Soskice lines 200..205 inclusive (also use this to replace a "* * *" row: @replace 57 57)
    ...english lines...
    @ru 31-48           <- REQUIRED as the last line of every block: the Russian line numbers this block translates
No other text in the file. Include a leading/trailing blank line inside a block where a stanza break is wanted there. Blocks must not overlap.
Speaker labels or song titles that stand on their own line in the Russian ("§ ..." lines) need no translation unless missing from the English and needed to follow who speaks.
Do not edit the soskice or Russian files. Do not use outside English translations.

Final report (short): per part, Russian lines total, number of Russian lines you had to translate, what the main gaps were, and anything you could not verify
(including places where the English has text the Russian file lacks). Say honestly if you did not read some part closely.
