# Radishchev, «Путешествие из Петербурга в Москву» (1790): a new complete English translation

Input: mt/in/chunk_N.json, an object {"<part>:<paragraph index>": "Russian paragraph"}, in reading order.
Output: files mt/out/chunk_N_part_01.json, _02.json, ... each an object with THE SAME ids -> English.
Write one part file per about 2,000-3,000 Russian words as you go (never the whole chunk in one write). Make sure each file is valid JSON.

Translate from the Russian yourself. Do not use or copy any published English translation.
- Complete: every sentence and clause, one English entry per Russian entry; never merge, split, summarise, skip or soften. The violent, sexual, anti-religious and political passages are translated as they stand.
- The Russian is archaic (18th century, heavy Church Slavonic, long inverted periods). Work out the meaning carefully. Render it in dignified, readable literary English with a restrained period flavour; long sentences may be re-ordered for clarity but their rhetoric (exclamations, apostrophes, repetitions) is kept. No fake "thee-thou" except where addressing God, personified abstractions, or in verse/high apostrophe.
- British spelling; curly quotes “ ” ‘ ’; em dash —. Direct speech introduced by a dash in Russian goes into quotation marks in English (narrator's "said he" interruptions outside the quotes). Where a whole chapter or manuscript is one quoted speech, keep it consistent.
- Latin, French, German etc. stay in the original language as Radishchev wrote them.
- A line break "\n" inside an entry means verse: keep exactly the same number of lines with "\n". Verse (including the ode «Вольность») is translated line for line, faithfully, with rhythm (loose iambic tetrameter where it comes naturally); no forced rhyme.
- A leading "§ " (subheading) and a leading "* ", "† " (author's footnote) stay; the same * or † marks inside the text stay at the same place in the sentence.
- Where the Russian remarks on Russian words, sounds or metres (the ode discussion, Lomonosov), keep the Russian expression transliterated and add the meaning, briefly, so that the point is understandable.
- Where a passage is truly obscure or looks like a scan error, translate the most likely sense and list the id with a note in your final report.
Names and terms (use exactly): Petersburg, Moscow, Sofia, Tosna, Lyubani, Chudovo, Spasskaya Polest, Podberezye, Novgorod, Bronnitsy, Zaitsovo, Kresttsy, Yazhelbitsy, Valdai, Yedrovo, Khotilov, Vyshny Volochok, Vydropusk, Torzhok, Mednoye, Tver, Gorodnya, Zavidovo, Klin, Peshki, Chornaya Gryaz. People: Anyuta; Vanyukha (Ivan); Ch…; Mr. Krestyankin; Karp Dementyich; Aksinya Parfentyevna; Lomonosov; Sumarokov; Trediakovsky.
- "кибитка" = kibitka; "верста" = verst; "ямщик" = coachman (post-driver); "станция/стан" = post-station/stage; "барин" = master/sir; "помещик" = landowner; "крепостной" = serf; "вольность" = liberty; "свобода" = freedom; "самодержавство" = autocracy; "ценсура" = censorship; "барщина" = corvée; "оброк" = quit-rent.
Final report: only the number of entries written and the list of doubtful ids with one line each.
