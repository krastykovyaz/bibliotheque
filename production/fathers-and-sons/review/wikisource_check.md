# Second-source check of the Russian text against ru.wikisource.org

Source compared: «Отцы и дети (Тургенев)», chapters 1-28 (wikitext via the MediaWiki API; Wikisource itself cites ilibrary.ru as its source). Compared with `source_clean.json` (az.lib.ru text_0040) after the 11 earlier fixes.

Method: wiki markup, footnotes, templates and editor notes stripped; ё/е, stress marks, dash and quote types, nbsp normalised; word-level difflib per chapter, once ignoring punctuation and once punctuation-sensitive.

## Counts
- Chapters compared: 28 of 28 (I-XXVIII).
- Chapters with no difference after normalisation: 14 in the punctuation-sensitive pass.
- Fixes applied: 10 (see `source_fixes_wikisource.json`). Paragraph counts and order unchanged.

## Fixes applied (az.lib.ru errors, Wikisource right)
1. VI p19: «Шиллер, что ли. Гетте» -> «что ли, Гетте» (broken punctuation)
2. VI p23: «Так-с, такс.» -> «так-с» (lost hyphen)
3. X p72: «не русский.» -> «не русский?» (question mark lost)
4. XIV p16: «сказал она» -> «сказала она» (wrong ending; speaker is Odintsova)
5. XXI p10: «Такс.» -> «Так-с.» (lost hyphen)
6. XXI p180: «Велика завтра» -> «Вели-ка завтра» (lost hyphen, changes the sense)
7. XXIV p125: «Точно такс.» -> «Точно так-с.» (lost hyphen)
8. XXVI p17: «Словно обаяние» -> «Слово обаяние» (previously rejected doubt; Wikisource and the sense of the sentence, Bazarov corrects the word «обаяние», both say «Слово»)
9. XXVII p127: «machtig» -> «mächtig» (German, umlaut lost)
10. XXVIII p8: «Х... я» -> «Х...я» (previously rejected doubt; matches «Х...ю» in XV and «Х...я» in XVI and Wikisource)

## Earlier doubts decided
- «Conchez-vous» (XXIV p115): Wikisource has the same spelling (with a footnote translating it). Left unchanged.
- «***» vs «...»: Wikisource also uses «***» for the town and the road (I, X, XI, XII, XIII, XV, XX). Left unchanged.
- «Словно обаяние»: changed, see 8. «Х... я»: changed, see 10.

## Variants kept (az.lib.ru wording or spelling retained)
- IV p10 «сьют» vs «съют»; IV p11 closing quote placement after «hands"»; «т.д.», «т.п.» vs «т. д.», «т. п.» (IV, XIV, XXVIII).
- XXIV p187 «belle-sœur» vs «belle-soeur»; XII p0 «l'energie» (Wikisource has a Latin «i» there, an error on their side).
- XX p73 quotes round «Алексиса, или Хижины в лесу» kept (Wikisource has a stray «;» and no quotes).

## Wikisource errors, not copied (az.lib.ru kept)
- XX p13 «нагиная» (az «нагибая»), XXI p61 «на конец», XXIII p31 «не много» (these match the pre-fix az text, so the two copies share a common ancestor error; the earlier fixes stay).

## Paragraphs in one text only
- Wikisource merges a dialogue line into the previous paragraph, words identical, az.lib.ru structure kept: VI (az p «А теперь нам, я полагаю, брат…»), VII («Знаете ли, что это очень лестно?…»), XXI («Я хоть теперь и сдан в архив…»), XXIII («Лекаря, вы сами знаете…»), XXIV (two: «Но после любезной готовности…» and «— продолжал Павел Петрович, указывая…»).
- Wikisource has extra `{{poemx1}}` wrapper lines in III and XIII (markup, not text).
- No text present in only one copy; word counts equal after normalisation.

## Doubts not changed
- None open. XXVIII «Х...я» is the one spacing judgement; the rest is clear.

## Verdict
The az.lib.ru text is a faithful copy: no omitted or added sentences, no missing words, no Latin look-alikes remaining. After the 11 earlier plus these 10 fixes it agrees with Wikisource except for spelling conventions and the variants above.
