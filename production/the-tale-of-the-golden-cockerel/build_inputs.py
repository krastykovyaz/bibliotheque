#!/usr/bin/env python3
"""The Tale of the Golden Cockerel: the English verse (our own, line for line against Pushkin, in couplets), parts, speakers, scenes, book.json."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "the-tale-of-the-fisherman-and-the-fish"))
import make_art_cockerel  # noqa: F401  (registers the pictures)
from kids_inputs import build

EN = [
# 1
"""Somewhere, thrice nine lands away,
In the thrice tenth realm, they say,
Lived the famous Tsar Dadon.
Fierce he was when he was young,
And his neighbours, time and again,
Boldly he would wrong and pain;
But as he grew old, he sought
Rest from all the wars he fought,
And a quiet life to make.
Then his neighbours, wide awake,
Started troubling the old Tsar,
Doing dreadful harm, near and far.
So, to keep his borders sound,
Guarded from attack all round,
He was forced to feed and pay
Soldiers, a most huge array.
His commanders did not doze,
Yet could never catch their foes:
From the south they wait, and lo! —
From the east there comes the foe!
Mend things here, — bold guests, you see,
Come in from the sea. And he,
Tsar Dadon, would weep with spite,
Even lose his sleep at night.
What is life in such alarm!
So, to ask for help from harm,
To a wise man he applied,
Eunuch, reader of the sky.
Off a bowing herald ran.""",
# 2
"""Soon before Dadon the man,
Wise, stood up, and from his sack
Drew a golden cockerel back.
“Take this bird and set it high,
Tsar,” said he, “against the sky;
This my golden cockerel, he
Will your faithful watchman be:
While all round is peace, then he
Will sit quiet as can be;
But if once from any side
War is coming you must bide,
Or a raid of armed men,
Or some other ill, why then
In a flash my cockerel bright
Will raise up his comb upright,
Crow aloud and flutter free,
Turning where the harm will be.”
And the Tsar the eunuch thanks,
Promising him gold in banks.
“For a kindness such as this,”
So he says, all full of bliss,
“The first wish that you design
I will grant as if 'twere mine.”""",
# 3
"""Then the cockerel on his spire
Guarded all the Tsar's empire.
Let but danger show somewhere,
Then, as waking from a doze,
He will stir and shake and pose,
Turn toward that side, and so
Crow out: “Cock-a-doodle-doo!
Reign while lying down, Tsar, do!”
And the neighbours soon grew tame,
Never dared make war again:
Such a firm reply Dadon
Gave on all sides, every one!""",
# 4
"""One year, then another, passed;
Still the cockerel sat fast.
Then one day the Tsar Dadon
Woke: a fearful din goes on!
“Tsar of ours! The people's father!”
Cries a captain, in a lather,
“Sire, awake! Misfortune's here!”
“Gentlemen, what's this I hear?”
Says Dadon, with yawning jaw.
“Eh?.. Who's there?.. What's wrong? What for?”
And the captain makes reply:
“Hark, the cockerel's crowing high;
Fear and uproar fill the town.”
To the window; on the spire,
Sees the cockerel, all afire,
Beating, turned towards the east.
Not to linger in the least:
“Quick! To horse, men! Look alive!”
Eastward goes the army's drive,
And his elder son is head.
Then the cockerel, quieted,
Hushed; the Tsar dozed off in bed.""",
# 5
"""Now eight days have come and gone,
From the army tidings, none:
Was there fighting, was there not, —
No report Dadon has got.
Once again the cockerel cries.
Calls the Tsar fresh troops to rise;
Now the younger son goes forth
To the rescue of the first.
Once again the cockerel's still.
No news comes from them, no word!
Once again eight days go by;
People pass the days in fright;
Once again the cockerel cries;
Calls the Tsar a third army to rise,
And he leads it east, although
Whether it will help, who can know.""",
# 6
"""Day and night the soldiers go;
It is more than they can do.
Not a battlefield, nor tent,
Nor a grave-mound monument
Does the Tsar Dadon behold.
“What's this wonder?” thinks the old.
Now the eighth day too is past,
Into mountains come at last,
And among the peaks the Tsar
Sees a silken tent afar.
All is wondrous hush around
By the tent; on narrow ground
In the gorge the beaten army lies.
Tsar Dadon to the tent now hies...
What a dreadful sight is there!
His two sons before him, bare
Of their helmets, with no mail,
Both lie lifeless, cold and pale,
Each with sword in the other thrust.
Midst the meadow, in the dust,
Roam their horses, tread the ground,
Trampled grass with blood around...
Howled the Tsar: “Oh, children, children!
Woe is me! The snares have hidden
And have caught our falcons two!
Woe! My death has come, 'tis true.”
All howled after Tsar Dadon,
With a heavy groaning moan
Valleys deep, the mountains' heart
Shook. All at once the tent drew apart,
Flung wide open... and a maid,
Queen of Shamakhan, arrayed
Shining like the break of day,
Softly met him on his way.
As before the sun night's bird,
Hushed the Tsar, without a word,
Gazing in her eyes, forgot
His two sons, their death, their lot.
And she smiled before Dadon,
And she bowed to him anon,
Took him gently by the hand,
Led him to her tent so grand.
There she sat him down to dine,
Treated him to dishes fine;
Laid him down to take his rest
On a bed of gold brocade, the best.
Then, for one whole week, no less,
Yielding to her, with no redress,
Spellbound, full of sheer delight,
Feasted there Dadon, day and night.""",
# 7
"""Then at last, to journey back,
With his soldiers on the track
And the maiden young and fair,
Homeward did the Tsar repair.
Rumour ran ahead of him,
Spreading truth and idle whim.
By the city, near the gate,
Noisy crowds are there to wait, —
All run by the chariot's side,
After Dadon and his bride;
Greeting all, Dadon goes on...
In the crowd he spies anon,
In a Saracen white hat,
Hoary as a swan at that,
His old friend, the eunuch sage.
“Ah, good day, my father in age,”
Said the Tsar, “what news have you?
Come up closer! What shall I do?”
“Tsar!” the wise man makes reply,
“Let us settle, you and I.
You remember? For my aid
You did promise, as friend, you said,
That the first wish I should name
You would grant, your own the same.
Give me, then, the maiden's hand,
Queen of Shamakhan's far land.”
Greatly was the Tsar amazed.
“What?” he asked the elder, dazed.
“Has a demon got in you?
Have you lost your senses too?
What's this notion in your head?
True, a promise I have said,
But there is a limit still!
What's a maiden to your will?
Come, do you know who I am?
Ask me anything you can:
Treasure, or a boyar's place,
Or a horse of royal race,
Even half of all my land!”
“Nothing else do I demand!
Give me, then, the maiden's hand,
Queen of Shamakhan's far land,”
Says the wise man in reply. —
Spat the Tsar: “Then no, say I!
Not a thing for you, not one.
You torment yourself, old man;
Off, while you are safe and sound!
Drag the old man from this ground!”
The old man would still contend,
But with some it's ill to bend;
With his staff the Tsar then smote
Him upon the brow; he dropped,
And his breath was gone. — The town
Shuddered; but the maid looked down —
Hee-hee-hee! and ha-ha-ha!
Fears no sin, it seems, so far.
Though the Tsar was much dismayed,
Fondly he smiled upon the maid.
Now into the town he rides;
Sudden a light ringing glides,
And before the whole town's eyes
From the spire the cockerel flies;
To the chariot winged his way,
On the Tsar's own crown he lay,
Ruffled, pecked him on the head,
Soared aloft... and, as he fled,
From the chariot fell Dadon!
Sighed but once, — and he was gone.
And the queen was seen no more,
As though she'd never been before.
Tales aren't true, yet hints they hold!
A lesson for good lads, young and bold.""",
]

PARTS = [
    ("I", "The Gift of the Wise Man", "Подарок мудреца", "1_dadon", [1, 2]),
    ("II", "The Faithful Watchman", "Верный сторож", "3_spire", [3, 4]),
    ("III", "Off to the East", "На восток", "5_march", [5]),
    ("IV", "The Silken Tent", "Шёлковый шатёр", "6_mountains", [6]),
    ("V", "The Road Home", "Дорога домой", "10_return", [7]),
]
SCENES = [(1, 1, "1_dadon"), (1, 10, "1b_trouble"), (2, 1, "2_astrologer"), (3, 1, "3_spire"), (3, 7, "3b_crow"), (4, 3, "4_wake"),
          (4, 14, "4b_window"), (5, 1, "5b_waiting"), (5, 13, "5_march"), (6, 1, "6_mountains"), (6, 7, "7_tent"), (6, 20, "7b_horses"),
          (6, 31, "8_queen"), (6, 43, "9_feast"), (7, 1, "10_return"), (7, 12, "11_sage"), (7, 27, "11b_quarrel"), (7, 59, "12_flight"),
          (7, 69, "13_vanished"), (7, 71, "14_lesson")]
FIGURES = [
    (1, None, "1b_trouble", "Enemies from every side, and no rest for the Tsar.", "Враги со всех сторон, и нет царю покоя."),
    (2, None, "2_astrologer", "The wise man brings a golden cockerel.", "Мудрец приносит золотого петушка."),
    (4, None, "4_wake", "“Sire, awake! The cockerel is crowing!”", "«Государь! проснись!»"),
    (5, None, "5b_waiting", "In the city they wait and watch for news from the east.", "В столице ждут вестей с востока."),
    (6, 10, "7_tent", "A silken tent among the high mountains.", "Шёлковый шатёр среди высоких гор."),
    (6, 34, "8_queen", "The Queen of Shamakhan, shining like the dawn.", "Шамаханская царица, вся сияя как заря."),
    (7, 26, "11_sage", "The wise man asks the Tsar to keep his promise.", "Мудрец просит царя сдержать слово."),
    (7, 58, "11b_quarrel", "The Tsar will not keep his word.", "Царь не хочет держать своё слово."),
    (7, None, "14_lesson", "“Tales aren't true, yet hints they hold!”", "«Сказка ложь, да в ней намек!»"),
]
SPEECH = {
    2: [(4, 17, "ASTROLOGER"), (20, 23, "TSAR")],
    3: [(7, 8, "COCKEREL")],
    4: [(5, 7, "CAPTAIN"), (8, 10, "TSAR"), (12, 13, "CAPTAIN"), (17, 18, "TSAR")],
    6: [(23, 26, "TSAR")],
    7: [(16, 18, "TSAR"), (19, 26, "ASTROLOGER"), (28, 39, "TSAR"), (40, 43, "ASTROLOGER"), (44, 48, "TSAR"), (55, 55, "QUEEN")],
}

BOOK = {
    "slug": "the-tale-of-the-golden-cockerel", "prefix": "The_Golden_Cockerel", "lang": "en",
    "title": "The Tale of the Golden Cockerel", "author": "Alexander Pushkin", "author_ru": "Александр Пушкин", "year": 1834,
    "title_original": "Сказка о золотом петушке", "publication_note": "a tale in verse, written in September 1834, first published in 1835",
    "source_note": "Text from ru.wikisource.org, after A. S. Pushkin, Complete Works in 10 volumes (Leningrad, Nauka, 1977-1979), vol. 4.",
    "translated_from": "the Russian original",
    "glossary": [
        ["thrice nine lands away", "the way Russian fairy tales say “very, very far away”."],
        ["Dadon", "the name of the tsar (say da-DON)."],
        ["tsar", "the king of old Russia."],
        ["eunuch", "a man who could never have a family of his own; in old eastern courts such men often served as advisers."],
        ["reader of the sky", "a stargazer, who tries to learn what will happen by watching the stars."],
        ["spire", "a tall thin point on top of a tower, where a weathercock sits."],
        ["comb", "the red crest on a cockerel's head."],
        ["mail", "a shirt of little iron rings that protected a soldier."],
        ["Shamakhan", "from Shemakha, an old city in the east, famous for its silk."],
        ["Saracen hat", "a tall hat of an eastern kind."],
        ["boyar", "a great lord at the tsar's court."],
        ["brocade", "heavy cloth woven with gold or silver threads."],
    ],
    "thumb_art": "3b_crow", "thumb_position": "50% 40%", "thumb_sub": "A FAIRY TALE IN VERSE FOR CHILDREN<br>FULL-CAST AUDIOBOOK",
    "cover_bg": ["#2a2f6e", "#e8a860"],
    "summary": "A golden cockerel on a tall spire crows whenever danger comes, and old Tsar Dadon promises its maker anything he wishes. Pushkin's last fairy tale in verse, about keeping your word.",
    "site_description": "Old Tsar Dadon is tired of wars. A wise stargazer gives him a golden cockerel that will crow from a tall spire whenever danger comes, and the Tsar promises him anything in return. When the time comes to keep that promise, will he? Pushkin's last fairy tale in verse, for children and for listening together; it has a sad ending and a few sad moments, told as a fairy tale tells them.",
    "text_note": "An English verse translation from the Russian original, line for line, in rhyming couplets.",
    "tags": ["Pushkin", "Alexander Pushkin", "The Golden Cockerel", "fairy tale", "fairy tale in verse", "bedtime story", "children's audiobook",
             "audiobook", "full cast audiobook", "Russian fairy tale", "public domain", "English audiobook"],
    "hashtags": "#fairytale #bedtimestory #audiobook #Pushkin #publicdomain", "playlist": "PLVuswr3XMg9E",
    "ru": {
        "title": "Сказка о золотом петушке", "author": "Александр Пушкин",
        "note": "Сказка в стихах в издании для чтения с иллюстрациями.",
        "source_note": "Текст с ru.wikisource.org, по изданию: А. С. Пушкин, Полное собрание сочинений в 10 томах (Л.: Наука, 1977—1979), т. 4.",
        "contents": "Содержание", "back": "О тексте",
        "small": "Текст сказки находится в общественном достоянии. Названия частей и иллюстрации сделаны для этого издания.",
        "description": "Старый царь Дадон устал воевать. Мудрец дарит ему золотого петушка, который кричит со спицы, лишь только где беда, а царь обещает исполнить любое желание. Но сдержит ли он слово? Последняя сказка Пушкина в стихах, для детей и для чтения всей семьёй.",
        "thumb_sub": "СКАЗКА В СТИХАХ<br>АУДИОКНИГА", "hashtags": "#сказка #аудиокнига #длядетей #Пушкин #сказкавстихах",
        "tags": ["Пушкин", "Александр Пушкин", "Сказка о золотом петушке", "золотой петушок", "сказка в стихах", "сказки Пушкина", "сказка на ночь", "аудиокнига для детей", "аудиосказка"],
    },
}
VOICES = {"NARRATOR": "Sulafat", "TSAR": "Charon", "ASTROLOGER": "Enceladus", "CAPTAIN": "Orus", "COCKEREL": "Puck", "QUEEN": "Aoede"}

build(BOOK, "cock", PARTS, EN, True, SCENES, FIGURES, SPEECH, VOICES, VOICES,
      "The Tale of the Golden Cockerel. A fairy tale in verse by Alexander Pushkin.",
      "Сказка о золотом петушке. Александр Пушкин.")
