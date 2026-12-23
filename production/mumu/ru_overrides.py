# kinds of the pieces (Q speech, N author's words) and speakers of the Russian paragraphs that ru_split cannot tell by itself; used by build_inputs.py
QSPK = {("X", 4): ["GAVRILA", "SERVANTS"]}
KINDS = {("VII", 9): "NNNQNQNQNQNQN"}
N, G, C, S = "NARRATOR", "GAVRILA", "COMPANION", "STEPAN"
RECUT = [
    (("III", 1), G, [(N, "(Гавриле хорошо"), (G, "всё же он существо")]),
    (("III", 21), N, [(N, "— возразил Гаврила"), (G, "«Нечего сказать")]),
    (("III", 16), G, [(N, "— тут он помолчал"), (G, "— барыне угодно")]),
    (("III", 57), N, [(G, "— Ну, хорошо,"), (N, "— прибавил он"), (G, "— мы еще поговорим")]),
    (("III", 59), N, [(G, "— Устинья Федоровна!"), (N, "— крикнул он громким"), (G, "— поставьте-ка")]),
    (("VI", 21), C, [(N, "(Муму в жизнь"), (C, "Ах, ах!")]),
    (("IX", 12), S, [(N, "— И Степан с невольной"), (S, "— Да,")]),
]
