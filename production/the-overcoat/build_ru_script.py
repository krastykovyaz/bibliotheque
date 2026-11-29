#!/usr/bin/env python3
"""The_Overcoat: the Russian voice script (voice_script_ru.json), made ONLY by splitting the Russian source text (source_clean.json) between the narrator
and the characters. The paragraphs and parts are the same as in the English voice script (it says who speaks), and every row is a piece of the
original text: pipeline/ru_split.py asserts that the pieces put back together equal the source, paragraph by paragraph and as a whole."""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "pipeline"))
import ru_split
source = json.load(open(os.path.join(HERE, "source_clean.json"), encoding="utf-8"))
en = json.load(open(os.path.join(HERE, "The_Overcoat_voice_script.json"), encoding="utf-8"))
ALIAS = {}      # a thought is read by the same voice as the character (fewer speaker changes, fewer requests)
KINDS = {}      # (part, paragraph): kinds of the pieces (N = the author's words, Q = speech) where the automatic cut is wrong
QSPK = {("VIII", 5): ["IMPORTANT PERSON", "MINOR", "IMPORTANT PERSON"], ("VIII", 6): ["IMPORTANT PERSON", "MINOR", "IMPORTANT PERSON"], ("X", 10): ["GHOST", "NARRATOR", "IMPORTANT PERSON"], ("X", 13): ["GHOST", "MINOR"]}      # (part, paragraph): the speaker of each speech piece where more than one character speaks
WHOLE = set()      # paragraphs kept as one row of their character
rows = ru_split.build(source, en, ALIAS, KINDS, QSPK, WHOLE)
out = os.path.join(HERE, "The_Overcoat_voice_script_ru.json")
json.dump(rows, open(out, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(rows), "rows,", sum(len(r["text"]) for r in rows), "characters ->", out)
