#!/usr/bin/env python3
"""Writes book.json for the selection of nine Saltykov-Shchedrin tales (reading edition only: no voices, no video)."""
import json
from make_art import PICS

K = ["I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX"]
EN = ["How One Muzhik Fed Two Generals", "The Wild Landowner", "The Wise Gudgeon", "The Selfless Hare", "The Bear as Governor",
      "The Eagle, Patron of the Arts", "The Idealist Carp", "Konyaga", "The Dried Vobla"]
RU = ["Повесть о том, как один мужик двух генералов прокормил", "Дикий помещик", "Премудрый пискарь", "Самоотверженный заяц", "Медведь на воеводстве",
      "Орёл-меценат", "Карась-идеалист", "Коняга", "Вяленая вобла"]
ALT = {
    "01_generals_island": "Two bald generals in nightshirts, decorations round their necks, sit up under one blanket on the beach of a desert island",
    "02_muzhik_cooks": "A bearded muzhik cooks over a fire on the island while the two generals sit and wait, a plate of apples beside them",
    "03_patience": "The stupid landowner alone at a card table, laying out patience by candlelight, the newspaper Vest beside him",
    "04_gone_wild": "The landowner, overgrown with hair, goes on all fours in his park; a hare flees and a bear sits looking at him",
    "05_gudgeon_hole": "A frightened gudgeon hides in his hole in the river bank while a great pike swims past",
    "06_hook_and_net": "A gudgeon stares at a worm on a fish hook; a net hangs in the water nearby",
    "07_hare_runs": "A hare runs at full speed along a forest path under the moon",
    "08_wolf_den": "A hare sits trembling under a bush while the wolf and the she-wolf watch him from their den",
    "09_major_bear": "A bear with a major's epaulettes sits in the forest while birds and an owl jeer at him",
    "10_bear_den": "The bear sleeps in his den sucking his paw; a muzhik brings him a sucking pig, honey and a hen",
    "11_eagle_court": "A crowned eagle spreads his wings on a crag above the birds of his court",
    "12_eagle_lesson": "The eagle sits over an alphabet book while an owl points out the first letters",
    "13_carp_and_ruff": "A round golden carp and a sharp ruff argue under water",
    "14_the_pike": "The carp faces an enormous pike while small fish look on",
    "15_konyaga_plough": "A muzhik and his thin horse Konyaga plough a stony field",
    "16_idle_prancers": "Konyaga lies exhausted by the road while a sleek horse and two gentlemen discuss him",
    "17_vobla_drying": "Vobla fish hang drying on a line in the sun",
    "18_vobla_speaks": "The dried vobla holds forth to a circle of gentlemen in frock coats",
}


def fig(part, after, art, cap, cap_ru):
    return {"part": part, "after": after, "art": art, "caption": cap, "caption_ru": cap_ru}


SRC_EN = ("This book is a selection: nine of Saltykov-Shchedrin's tales, not the whole cycle, written between 1869 and 1886. Russian text from ru.wikisource.org "
          "(after the Collected Works, 1965-1977, vol. 16, book 1, and other editions named on its pages), with its spelling kept; editors' footnotes are left out, "
          "the author's own note is kept. The English translation is complete for these nine tales and was made for this edition from the Russian by an AI (Claude).")
SRC_RU = ("Это избранное: девять сказок Салтыкова-Щедрина, а не весь цикл, написанные в 1869—1886 годах. Текст из русской Викитеки "
          "(по Собранию сочинений 1965—1977 гг., т. 16, кн. 1, и другим изданиям, указанным на её страницах), орфография сохранена; примечания редакторов опущены, "
          "авторское примечание сохранено. Английский перевод этих девяти сказок полный и сделан для этого издания искусственным интеллектом (Claude).")

B = {
    "slug": "shchedrin-tales", "prefix": "Shchedrin_Tales", "lang": "en",
    "title": "Tales: A Selection", "author": "Mikhail Saltykov-Shchedrin", "author_ru": "Михаил Салтыков-Щедрин",
    "year": 1869, "title_original": "Сказки",
    "publication_note": "a selection of nine of the tales, written between 1869 and 1886",
    "source_note": SRC_EN, "translated_from": "the Russian original",
    "text_note": "Our own complete translation of the nine selected tales, made by an AI (Claude).",
    "parts": K, "names": dict(zip(K, EN)),
    "art": {"I": "01_generals_island", "II": "03_patience", "III": "05_gudgeon_hole", "IV": "07_hare_runs", "V": "09_major_bear",
            "VI": "11_eagle_court", "VII": "13_carp_and_ruff", "VIII": "15_konyaga_plough", "IX": "17_vobla_drying"},
    "figures": [
        fig("I", 63, "02_muzhik_cooks", "The muzhik feeds the generals", "Мужик кормит генералов"),
        fig("II", 72, "04_gone_wild", "The landowner gone wild", "Одичавший помещик"),
        fig("III", 4, "06_hook_and_net", "Beware of the hook", "Берегись уды"),
        fig("IV", 16, "08_wolf_den", "At the wolf's den", "У волчьего логова"),
        fig("V", 68, "10_bear_den", "Toptygin the Third in his den", "Топтыгин 3-й в берлоге"),
        fig("VI", 27, "12_eagle_lesson", "The eagle learns his letters", "Орёл учится грамоте"),
        fig("VII", 89, "14_the_pike", "The carp before the pike", "Карась перед щукой"),
        fig("VIII", 17, "16_idle_prancers", "Konyaga and the Idle Prancers", "Коняга и пустоплясы"),
        fig("IX", 26, "18_vobla_speaks", "The vobla among the chosen ones", "Вобла среди излюбленных людей"),
    ],
    "art_alt": ALT,
    "glossary": [
        ["muzhik", "a Russian peasant man."],
        ["generals", "here civil officials of high rank, addressed as Your Excellency, not soldiers."],
        ["Vest", "a newspaper of the 1860s that spoke for the landowning gentry; its name means News."],
        ["temporarily bound", "peasants who, after the emancipation of 1861, still owed work or rent to their former owner."],
        ["gudgeon, ruff, carp", "small river and pond fish; the pike is the fish that eats them."],
        ["governor", "in the bear's tale the Russian word is voevoda, the old military governor of a province."],
        ["Toptygin", "a folk name for a bear, from the word for stamping."],
        ["Magnitsky", "Mikhail Magnitsky, an official of the 1820s notorious for persecuting universities."],
        ["Trediakovsky", "Vasily Trediakovsky, a learned and heavy-handed poet of the 18th century."],
        ["versta", "an old Russian measure of distance, about a kilometre."],
        ["Konyaga", "a plain word for a poor working horse, a nag."],
        ["vobla", "the Caspian roach, salted and dried in the sun; a cheap everyday food."],
        ["Makar", "where Makar never drives his calves means very far away, that is, exile."],
    ],
    "cover_bg": ["#14304a", "#0c242c"],
    "summary": "A selection of nine satirical tales by Saltykov-Shchedrin: two generals on a desert island, a landowner without peasants, a gudgeon who hid all his life, a bear sent to govern a forest, and more.",
    "site_description": "A selection of nine of Saltykov-Shchedrin's tales, written between 1869 and 1886: fairy tales for grown-up children in which fish, beasts and generals act out the manners of Russian public life. How one muzhik fed two generals; the wild landowner; the wise gudgeon; the selfless hare; the bear as governor; the eagle as patron of the arts; the idealist carp; the old horse Konyaga; the dried vobla. The English translation, complete for these nine tales, was made by an AI (Claude). Illustrated PDF.",
    "tags": ["Saltykov-Shchedrin", "Shchedrin tales", "satire", "Russian literature", "classic literature", "public domain"],
    "hashtags": "#SaltykovShchedrin #classicliterature #russianliterature #publicdomain",
    "ru": {
        "title": "Сказки. Избранное", "author": "Михаил Салтыков-Щедрин", "names": dict(zip(K, RU)),
        "note": "Девять избранных сказок М. Е. Салтыкова-Щедрина. Издание для чтения с оригинальными иллюстрациями.",
        "source_note": SRC_RU, "contents": "Содержание", "back": "О тексте",
        "small": "Тексты находятся в общественном достоянии. Иллюстрации сделаны для этого издания. Набрано шрифтом Lora (SIL Open Font License).",
        "description": "Избранное: девять сказок Салтыкова-Щедрина 1869—1886 годов. Как мужик двух генералов прокормил, дикий помещик, премудрый пискарь, самоотверженный заяц, медведь на воеводстве, орёл-меценат, карась-идеалист, Коняга и вяленая вобла.",
        "hashtags": "#СалтыковЩедрин #сказки #русскаяклассика #общественноедостояние",
        "tags": ["Салтыков-Щедрин", "сказки Щедрина", "сатира", "русская классика"],
    },
}
assert set(PICS) == set(ALT) == set(B["art"].values()) | {f["art"] for f in B["figures"]}
json.dump(B, open("book.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("book.json:", len(PICS), "pictures")
