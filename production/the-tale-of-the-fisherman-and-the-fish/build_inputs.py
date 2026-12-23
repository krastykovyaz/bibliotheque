#!/usr/bin/env python3
"""The Tale of the Fisherman and the Fish: the English verse (our own, line for line against Pushkin), parts, speakers, scenes, book.json."""
import make_art_fisherman  # noqa: F401  (registers the pictures)
from kids_inputs import build

EN = [
# 1
"""There lived an old man with his old woman
Beside the very blue sea;
They lived in a tumbledown dugout
For thirty years and three years exactly.
The old man caught fish with a seine net,
The old woman spun her yarn.
Once he cast his net into the sea, —
The net came up with nothing but slime.
He cast his net a second time,
The net came up with the grass of the sea.
A third time he cast his net, —
The net came up with a single fish,
No common fish, — a golden one.
How the golden fish began to plead!
She spoke to him with a human voice:
“Let me go, old man, into the sea,
A costly ransom I will pay for myself:
I will pay whatever you may wish.”
The old man marvelled, and he was frightened:
He had been fishing thirty years and three
And had never heard of a fish that could speak.
He let the golden fish go free
And said a kindly word to her:
“God be with you, golden fish!
I have no need of your ransom;
Go your way into the blue sea,
Swim and play there in the wide open water.”""",
# 2
"""The old man went back to his old woman
And told her of the great wonder.
“Today I very nearly caught a fish,
A golden fish, no common one;
The fish could speak the way we do,
She begged to go home to the blue sea,
She offered a costly price for herself:
She would pay me whatever I wished.
I did not dare to take her ransom;
I simply let her go into the blue sea.”
The old woman fell to scolding the old man:
“You great fool, you simpleton!
You could not even take a ransom from a fish!
You might at least have got a wash trough from her,
Ours is split clean in two.”""",
# 3
"""So off he went to the blue sea;
He sees the sea is a little ruffled.
He began to call the golden fish,
The fish swam up to him and asked:
“What is it you need, old man?”
The old man bows and answers her:
“Have mercy, my lady fish,
My old woman has given me a scolding,
She gives an old man like me no peace:
She needs a new wash trough;
Ours is split clean in two.”
The golden fish answers him:
“Do not grieve, go your way, and God be with you,
You shall have a new wash trough.”""",
# 4
"""The old man went back to his old woman,
The old woman has a new wash trough.
The old woman scolds him harder still:
“You great fool, you simpleton!
You begged for a trough, you great fool!
Is there much profit in a trough?
Go back, you fool, go back to the fish;
Bow to her, and this time beg for a cottage.”""",
# 5
"""So off he went to the blue sea
(The blue sea had grown cloudy).
He began to call the golden fish,
The fish swam up to him, and asked:
“What is it you need, old man?”
The old man bows and answers her:
“Have mercy, my lady fish!
My old woman scolds me harder still,
She gives an old man like me no peace:
The quarrelsome woman asks for a cottage.”
The golden fish answers him:
“Do not grieve, go your way, and God be with you,
So be it: you shall have your cottage.”
He went back towards his dugout,
But of the dugout there is not a trace;
Before him stands a cottage with a bright upper room,
With a chimney of brick, all whitewashed,
With gates of oak, of good sawn boards.
The old woman sits beneath the window,
Abusing her husband for all she is worth.
“You fool, you downright simpleton!
You begged for a cottage, you simpleton!
Go back, go and bow to the fish:
I will not be a common peasant woman,
I will be a high-born noble lady.”""",
# 6
"""The old man went to the blue sea
(The blue sea is not calm).
He began to call the golden fish.
The fish swam up to him, and asked:
“What is it you need, old man?”
The old man bows and answers her:
“Have mercy, my lady fish!
My old woman is wilder than before,
She gives an old man like me no peace:
She will not be a peasant any longer,
She will be a high-born noble lady.”
The golden fish answers him:
“Do not grieve, go your way, and God be with you.”""",
# 7
"""The old man went back to his old woman.
And what does he see? A tall, fine mansion.
On the porch his old woman stands
In a costly sleeveless jacket of sable,
A headdress of brocade upon her head,
Strings of pearls weigh down her neck,
On her fingers golden rings,
On her feet red leather boots.
Before her stand her eager servants;
She beats them, she drags them by the forelock.
The old man says to his old woman:
“Good day to you, my lady, noble madam!
I expect your dear soul is contented now.”
The old woman shouted at him
And sent him to serve in the stables.""",
# 8
"""So one week passes, and then another,
The old woman grows wilder than ever:
Again she sends the old man to the fish.
“Go back, go and bow to the fish:
I will not be a high-born noble lady,
I will be a free and sovereign tsaritsa.”
The old man took fright and pleaded with her:
“Woman, have you been eating henbane?
You do not know how to walk or how to talk,
You will make the whole tsardom laugh.”
The old woman grew angrier still,
She struck her husband on the cheek.
“How dare you, peasant, argue with me,
With me, a high-born noble lady? —
Go to the sea, I am asking you politely,
If you will not go, you will be taken there.”""",
# 9
"""The poor old man set out for the sea
(The blue sea had turned black).
He began to call the golden fish.
The fish swam up to him, and asked:
“What is it you need, old man?”
The old man bows and answers her:
“Have mercy, my lady fish!
My old woman is up in arms again:
She will not be a noblewoman any longer,
She will be a free and sovereign tsaritsa.”
The golden fish answers him:
“Do not grieve, go your way, and God be with you!
Very well! The old woman shall be tsaritsa!”""",
# 10
"""The poor old man came back to his old woman.
What now? Before him stands a royal palace.
In the palace he sees his old woman,
She sits at table as tsaritsa,
Boyars and noblemen wait upon her,
They pour her wines from over the sea;
She nibbles stamped honey-cakes with them;
Around her stands a fearsome guard,
Holding little axes on their shoulders.
When the old man saw it, — he was frightened!
He bowed to the very feet of his old woman
And said: “Good day to you, dread tsaritsa!
Well, now your dear soul is contented.”
The old woman never even looked at him,
She only ordered him out of her sight.
The boyars and the noblemen ran up,
They pushed the old man out by the scruff of his neck.
And at the doors the guard came running,
They very nearly chopped him with their axes.
And all the people laughed at him:
“It serves you right, you old know-nothing!
Let this be a lesson to you, know-nothing:
Do not go sitting in a sleigh that is not yours!”""",
# 11
"""So one week passes, and then another,
The old woman grows wilder than ever:
She sends her courtiers to find her husband,
They found the old man and brought him to her.
The old woman says to the old man:
“Go back, go and bow to the fish.
I will not be a free and sovereign tsaritsa,
I will be the mistress of the seas,
So that I may live in the Ocean-sea,
And have the golden fish to serve me
And run to and fro upon my errands.”""",
# 12
"""The old man did not venture to object,
He did not dare to say a word against it.
So off he goes to the blue sea,
He sees a black storm upon the water:
The angry waves have swollen up,
They heave and toss, they howl and howl.
He began to call the golden fish.
The fish swam up to him, and asked:
“What is it you need, old man?”
The old man bows and answers her:
“Have mercy, my lady fish!
What am I to do with that wretched woman?
She will not be a tsaritsa any longer,
She will be the mistress of the seas;
So that she may live in the Ocean-sea,
So that you yourself may serve her
And run to and fro upon her errands.”
The fish said nothing at all,
She only splashed her tail upon the water
And went away into the deep sea.
Long he waited by the sea for an answer,
He waited in vain, and went back to his old woman —
And look: there is the dugout before him again;
On the doorstep sits his old woman,
And in front of her the broken trough.""",
]

PARTS = [
    ("I", "The Golden Fish", "Золотая рыбка", "1_hut", [1, 2]),
    ("II", "A New Trough", "Новое корыто", "5_calling", [3, 4]),
    ("III", "A Cottage", "Изба", "7_cottage", [5]),
    ("IV", "The Noble Lady", "Столбовая дворянка", "8_lady", [6, 7]),
    ("V", "The Tsaritsa", "Царица", "10_tsaritsa", [8, 9, 10]),
    ("VI", "Mistress of the Seas", "Владычица морская", "11_storm", [11, 12]),
]
SCENES = [(1, 1, "1_hut"), (1, 7, "2_net"), (1, 14, "3_goldfish"), (2, 1, "4_scold"), (3, 1, "5_calling"), (4, 1, "6_newtrough"),
          (5, 1, "5b_cloudy"), (5, 14, "7_cottage"), (6, 1, "5c_restless"), (7, 1, "8_lady"), (8, 1, "9_angry"), (9, 1, "9b_black"),
          (10, 1, "10_tsaritsa"), (10, 14, "10b_door"), (11, 1, "9_angry"), (12, 1, "11_storm"), (12, 18, "12_gone"), (12, 23, "13_trough")]
FIGURES = [
    (1, None, "3_goldfish", "The golden fish asks to go home to the sea.", "Золотая рыбка просится домой, в море."),
    (2, None, "4_scold", "“You might at least have got a trough!”", "«Хоть бы взял ты с нее корыто!»"),
    (4, None, "6_newtrough", "A new trough, and still she is not pleased.", "Корыто новое, а старуха всё недовольна."),
    (10, None, "10b_door", "The old man is sent away from the palace.", "Старика прогоняют из палат."),
    (12, None, "13_trough", "Once more the old hut, and the broken trough.", "Опять землянка и разбитое корыто."),
]
SPEECH = {
    1: [(16, 18, "FISH"), (24, 27, "OLD MAN")],
    2: [(3, 10, "OLD MAN"), (12, 15, "OLD WOMAN")],
    3: [(5, 5, "FISH"), (7, 11, "OLD MAN"), (13, 14, "FISH")],
    4: [(4, 8, "OLD WOMAN")],
    5: [(5, 5, "FISH"), (7, 10, "OLD MAN"), (12, 13, "FISH"), (21, 25, "OLD WOMAN")],
    6: [(5, 5, "FISH"), (7, 11, "OLD MAN"), (13, 13, "FISH")],
    7: [(12, 13, "OLD MAN")],
    8: [(4, 6, "OLD WOMAN"), (8, 10, "OLD MAN"), (13, 16, "OLD WOMAN")],
    9: [(5, 5, "FISH"), (7, 10, "OLD MAN"), (12, 13, "FISH")],
    10: [(12, 13, "OLD MAN"), (21, 23, "PEOPLE")],
    11: [(6, 11, "OLD WOMAN")],
    12: [(9, 9, "FISH"), (11, 17, "OLD MAN")],
}

BOOK = {
    "slug": "the-tale-of-the-fisherman-and-the-fish", "prefix": "The_Fisherman_and_the_Fish", "lang": "en",
    "title": "The Tale of the Fisherman and the Fish", "author": "Alexander Pushkin", "author_ru": "Александр Пушкин", "year": 1833,
    "title_original": "Сказка о рыбаке и рыбке", "publication_note": "a tale in verse, written in October 1833, first published in 1835",
    "source_note": "Text from ru.wikisource.org, after A. S. Pushkin, Complete Works in 10 volumes (Leningrad, Nauka, 1977-1979), vol. 4.",
    "translated_from": "the Russian original",
    "glossary": [
        ["seine net", "a long fishing net that is cast into the water and drawn in with whatever it has caught."],
        ["dugout", "a very poor little home, half dug into the ground."],
        ["wash trough", "a long wooden tub for washing clothes."],
        ["cottage with an upper room", "a good wooden village house with a bright little room on top."],
        ["tsaritsa", "the queen of old Russia."],
        ["boyars", "the great lords at the tsar's court."],
        ["sable", "the soft, dark and very costly fur of a small forest animal."],
        ["brocade", "heavy cloth woven with gold or silver threads."],
        ["henbane", "a poisonous plant; “have you been eating henbane?” means “have you gone mad?”"],
        ["stamped honey-cakes", "sweet spiced cakes with a pattern pressed on top."],
        ["a sleigh that is not yours", "a Russian saying: do not try to take a place that is not meant for you."],
    ],
    "thumb_art": "3_goldfish", "thumb_position": "50% 50%", "thumb_sub": "A FAIRY TALE IN VERSE FOR CHILDREN<br>FULL-CAST AUDIOBOOK",
    "cover_bg": ["#17487c", "#f2d9a0"],
    "summary": "An old fisherman lets a golden fish go and asks for nothing. His wife wants a new trough, then a cottage, then a palace, and then still more. Pushkin's fairy tale in verse, for children and for listening together.",
    "site_description": "An old fisherman catches a golden fish that speaks. He lets her go and asks for nothing in return. But his wife sends him back to the blue sea again and again: for a new wash trough, for a cottage, to be a noble lady, to be a tsaritsa, while the sea grows darker every time. Pushkin's fairy tale in verse, translated line for line, for children and for listening together.",
    "text_note": "An unrhymed English translation from the Russian original, line for line.",
    "tags": ["Pushkin", "Alexander Pushkin", "The Fisherman and the Fish", "golden fish", "fairy tale", "fairy tale in verse", "bedtime story",
             "children's audiobook", "audiobook", "full cast audiobook", "Russian fairy tale", "public domain", "English audiobook"],
    "hashtags": "#fairytale #bedtimestory #audiobook #Pushkin #publicdomain", "playlist": "PLVuswr3XMg9E",
    "ru": {
        "title": "Сказка о рыбаке и рыбке", "author": "Александр Пушкин",
        "note": "Сказка в стихах в издании для чтения с иллюстрациями.",
        "source_note": "Текст с ru.wikisource.org, по изданию: А. С. Пушкин, Полное собрание сочинений в 10 томах (Л.: Наука, 1977—1979), т. 4.",
        "contents": "Содержание", "back": "О тексте",
        "small": "Текст сказки находится в общественном достоянии. Названия частей и иллюстрации сделаны для этого издания.",
        "description": "Старик поймал золотую рыбку и отпустил её, ничего не взяв. А старуха посылает его к синему морю снова и снова: за корытом, за избой, за боярским теремом, за царством, и море с каждым разом всё темнее. Сказка Пушкина в стихах для детей и для чтения всей семьёй.",
        "thumb_sub": "СКАЗКА В СТИХАХ<br>АУДИОКНИГА", "hashtags": "#сказка #аудиокнига #длядетей #Пушкин #сказкавстихах",
        "tags": ["Пушкин", "Александр Пушкин", "Сказка о рыбаке и рыбке", "золотая рыбка", "сказка в стихах", "сказки Пушкина", "сказка на ночь", "аудиокнига для детей", "аудиосказка"],
    },
}
VOICES = {"NARRATOR": "Sulafat", "OLD MAN": "Charon", "OLD WOMAN": "Gacrux", "FISH": "Leda", "PEOPLE": "Puck"}

build(BOOK, "fish", PARTS, EN, True, SCENES, FIGURES, SPEECH, VOICES, VOICES,
      "The Tale of the Fisherman and the Fish. A fairy tale in verse by Alexander Pushkin.",
      "Сказка о рыбаке и рыбке. Александр Пушкин.")
