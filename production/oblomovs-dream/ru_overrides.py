# Overrides for build_inputs.py (only where ru_split cannot tell by itself). Keys are (section, paragraph number in the section).
QSPK = {("XIII", 20): ["FATHER", "MOTHER"]}
KINDS = {("XII", 61): "QNQNN", ("XII", 65): "QNQN", ("XIII", 10): "QN"}
# paragraphs that begin with speech but not with a dash: cut at the dashes, the first piece being speech
FORCE_DASH = ["Да, — заметит отец"]
