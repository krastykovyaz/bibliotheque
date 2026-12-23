"""The 40 stories: (roman part key, number, Russian title, English title, slug). Part keys I..XL = story numbers 1..40."""
RAW = [
 ("Тёмные аллеи", "Dark Avenues", "dark_avenues"), ("Кавказ", "The Caucasus", "caucasus"), ("Баллада", "Ballad", "ballad"), ("Степа", "Styopa", "styopa"),
 ("Муза", "Muza", "muza"), ("Поздний час", "A Late Hour", "late_hour"),
 ("Руся", "Rusya", "rusya"), ("Красавица", "The Beauty", "beauty"), ("Дурочка", "The Simpleton", "simpleton"), ("Антигона", "Antigone", "antigone"),
 ("Смарагд", "Smaragd", "smaragd"), ("Гость", "The Guest", "guest"), ("Волки", "Wolves", "wolves"), ("Визитные карточки", "Visiting Cards", "visiting_cards"),
 ("Зойка и Валерия", "Zoyka and Valeria", "zoyka"), ("Таня", "Tanya", "tanya"), ("В Париже", "In Paris", "in_paris"), ("Галя Ганская", "Galya Ganskaya", "galya"),
 ("Генрих", "Heinrich", "heinrich"), ("Натали", "Natalie", "natalie"),
 ("В одной знакомой улице", "In a Familiar Street", "familiar_street"), ("Речной трактир", "The River Tavern", "river_tavern"), ("Кума", "The Godmother", "godmother"),
 ("Начало", "The Beginning", "beginning"), ("«Дубки»", "“Dubki”", "dubki"), ("Барышня Клара", "Miss Clara", "miss_clara"), ("«Мадрид»", "“Madrid”", "madrid"),
 ("Второй кофейник", "The Second Coffeepot", "coffeepot"), ("Железная Шерсть", "Iron Wool", "iron_wool"), ("Холодная осень", "Cold Autumn", "cold_autumn"),
 ("Пароход «Саратов»", "The Steamer “Saratov”", "saratov"), ("Ворон", "The Raven", "raven"), ("Камарг", "Camargue", "camargue"), ("Сто рупий", "A Hundred Rupees", "rupees"),
 ("Месть", "Revenge", "revenge"), ("Качели", "The Swing", "swing"), ("Чистый понедельник", "Clean Monday", "clean_monday"), ("Часовня", "The Chapel", "chapel"),
 ("Весной, в Иудее", "In Judea, in Spring", "judea"), ("Ночлег", "A Night’s Lodging", "lodging"),
]


def roman(n):
    out = ""
    for v, r in [(40, "XL"), (10, "X"), (9, "IX"), (5, "V"), (4, "IV"), (1, "I")]:
        while n >= v:
            out += r; n -= v
    return out


STORIES = [{"n": i + 1, "part": roman(i + 1), "ru": r, "en": e, "slug": s, "file": f"{i + 1:02d}_{s}"} for i, (r, e, s) in enumerate(RAW)]
BY_PART = {s["part"]: s for s in STORIES}
BOOK_OF = lambda n: "I" if n <= 6 else "II" if n <= 20 else "III"
