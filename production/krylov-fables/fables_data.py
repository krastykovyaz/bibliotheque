# -*- coding: utf-8 -*-
"""Krylov's Fables for Children: the selection (23 fables in 4 parts), the English verse (our own, light, for a child to follow), the speakers.

Each fable: key (raw/clean.json), part, en/ru title, art, captions, paras = [(first line, last line, English text)], spk = [(first, last, SPEAKER)] for the
Russian voice (everything else: the narrator) and mix = {line: [(substring, SPEAKER), ...]} where a line changes speaker in the middle (the text before the
first substring is spoken by the line's base speaker). Line numbers are the 0-based numbers in raw/numbered.txt (the Wikisource text, markup removed).
English text: "[SPEAKER] words" starts a piece; plain lines go on with the current speaker."""

PARTS = {
    "I": ("Flatterers, Boasters and Sour Grapes", "Льстецы, хвастуны и зелёный виноград", "Part One", "Часть первая"),
    "II": ("Work, Friends and Thanks", "Труд, дружба и благодарность", "Part Two", "Часть вторая"),
    "III": ("The Strong, the Small and the Proud", "Сильные, слабые и гордые", "Part Three", "Часть третья"),
    "IV": ("Clever Heads and Simple Ways", "Умные головы и простые дела", "Part Four", "Часть четвёртая"),
}

F = []
def fable(**k): F.append(k)

fable(key="Ворона_и_Лисица", part="I", en="The Crow and the Fox", ru="Ворона и Лисица", art="01_crow_fox",
      cap="The Fox sweet-talks the Crow, who is holding a big piece of cheese.", cap_ru="Лисица льстит Вороне, которая держит большой кусок сыра.",
      spk=[(13, 20, "FOX")], mix={}, paras=[
 (0, 2, """[N] We're told so often: flattery is bad,
It does us harm, and yet we never learn.
The flatterer will always find a corner
In someone's heart, and wait there for his turn."""),
 (3, 9, """[N] A Crow was given a piece of cheese one day,
And flew up to a spruce to eat it there.
She almost started, then she stopped to think,
With the cheese held tight in her beak, up in the air.
Just then a Fox came running through the wood;
The smell of cheese stopped her where she stood.
She looked at the cheese, and oh, how she wanted it!"""),
 (10, 12, """[N] The cunning Fox crept up the tree on tiptoe,
She wagged her tail, and never took her eyes off the Crow,
And spoke so sweetly, in a gentle whisper:"""),
 (13, 20, """[FOX] “Dear little dove, how beautiful you are!
What a neck, and what bright eyes!
Why, it is like a fairy tale!
What feathers! What a beak!
And surely such an angel's voice you have!
Sing, darling, don't be shy! For if, dear sister,
You sing as well as you are fair,
You would be queen of all the birds!”"""),
 (21, 25, """[N] The Crow's head spun with all this praise.
She lost her breath for joy, and in reply
To the Fox's kind and friendly words
She opened her beak and cawed with all her might.
The cheese fell down, and off the Fox ran with it.""")])

fable(key="Лисица_и_Виноград", part="I", en="The Fox and the Grapes", ru="Лисица и Виноград", art="02_fox_grapes",
      cap="The hungry Fox cannot reach the grapes.", cap_ru="Голодная Лисица не может достать виноград.",
      spk=[(10, 12, "FOX")], mix={9: [("«Ну", "FOX")]}, paras=[
 (0, 7, """[N] A hungry Fox once crept into a garden
Where bunches of grapes hung ripe and rosy.
Her eyes lit up, and her teeth got ready;
The juicy bunches shone like little jewels.
But oh, the trouble: they hung too high!
However she tried, and from every side,
She could see the grapes, but could not reach them."""),
 (8, 12, """[N] She tried for a whole hour, and then gave up,
And went away, and said, a little cross:
[FOX] “Well, they look good, but they are green!
There isn't a ripe berry there.
They'd only make my teeth feel sour.”""")])

fable(key="Лягушка_и_Вол", part="I", en="The Frog and the Ox", ru="Лягушка и Вол", art="03_frog_ox",
      cap="A little Frog puffs herself up to be as big as the Ox.", cap_ru="Лягушка надувается, чтобы стать такой же большой, как Вол.",
      spk=[(4, 4, "FROG"), (6, 7, "FROG"), (8, 8, "FROG"), (9, 9, "FROG")], mix={5: [("«Нет", "PAL")], 8: [("«Почти", "PAL")], 9: [("«Всё", "PAL"), ("Пыхтела", "N")]}, paras=[
 (0, 3, """[N] A Frog once saw an Ox out in the meadow,
And thought, “I'll be as big as he is, too!”
She was a bit jealous, and so she began
To puff herself up, and swell, and blow."""),
 (4, 9, """[FROG] “Look, friend, am I as big as he is yet?”
[N] She asked a friend. The friend said,
[PAL] “Oh no, dear, you are far from it!”
[FROG] “Then watch me puff out wider still!
Well, how is that? Am I bigger now?”
[PAL] “Hardly at all.”
[FROG] “And now?”
[PAL] “The same.”
[N] And still she puffed, and puffed, and puffed,"""),
 (10, 12, """[N] Until the foolish little thing,
Not yet as big as the Ox, could puff no more,
And went “pop,” and that was the end of her trick."""),
 (13, 16, """[N] You'll find such cases everywhere:
No wonder if a shopkeeper wants to live
Like a famous citizen, or a small fry
Would like to be a great and noble lord.""")])

fable(key="Зеркало_и_Обезьяна", part="I", en="The Mirror and the Monkey", ru="Зеркало и Обезьяна", art="04_monkey_mirror",
      cap="The Monkey does not see that the funny face is her own.", cap_ru="Мартышка не видит, что смешная рожа в зеркале — её собственная.",
      spk=[(2, 9, "MONKEY"), (10, 11, "BEAR")], mix={2: [("говорит", "N"), ("«кум", "MONKEY")]}, paras=[
 (0, 2, """[N] A Monkey saw her face in a looking-glass,
And softly nudged the Bear with her foot, and said:
[MONKEY] “Look, my dear friend! What a funny face is there!"""),
 (3, 9, """[MONKEY] What silly grimaces, what jumps and what tricks!
I would be so sad if I looked like that!
But, truly, I know five or six of my own
Friends who make faces just like that.
I could count them on my fingers!”"""),
 (10, 13, """[BEAR] “Instead of counting up your friends,
Wouldn't it be better, dear, to look at yourself?”
[N] That's what the Bear told her.
But Bruin's good advice was wasted on her."""),
 (14, 19, """[N] There are many cases like this in the world:
Nobody likes to recognise himself in a satire.
I even saw it yesterday:
Everyone knows that Klimych takes what isn't his,
They read to him about thieves and bribes,
And he quietly nods toward Peter.""")])

fable(key="Слон_и_Моська", part="I", en="The Elephant and the Pug", ru="Слон и Моська", art="05_elephant_pug",
      cap="A little Pug barks and barks at the passing Elephant.", cap_ru="Моська лает на проходящего Слона.",
      spk=[(8, 12, "SHAVKA"), (13, 19, "PUG")], mix={9: [("«тебе", "SHAVKA")], 13: [("ей Моська", "N")]}, paras=[
 (0, 7, """[N] They led an Elephant along the street,
To show him off, you see, for everyone to look at,
For elephants are rare with us,
And crowds of people followed him around.
Then out of nowhere came a little Pug,
Who saw the Elephant and ran at him,
And barked, and squealed, and strained to get at him,
As if she wanted to pick a quarrel with him."""),
 (8, 12, """[SHAVKA] “Neighbour, stop, you're making a show of yourself!
Whatever do you want with an Elephant?
Look, you are hoarse already, and he just walks on,
And does not even notice that you're barking.”"""),
 (13, 19, """[PUG] “Ha ha!” the Pug replied. “That is just it!
That's what gives me heart:
That without any fight at all
I can be known as a mighty fighter.
Let all the other dogs say:
‘Look at that Pug! She must be strong,
To bark at an Elephant!’”""")])

fable(key="Мартышка_и_очки", part="I", en="The Monkey and the Glasses", ru="Мартышка и очки", art="06_monkey_glasses",
      cap="The Monkey tries on her glasses in every wrong way.", cap_ru="Мартышка примеряет очки совсем не так, как нужно.",
      spk=[(9, 12, "MONKEY")], mix={9: [("говорит она", "N"), ("и тот", "MONKEY")]}, paras=[
 (0, 3, """[N] As the Monkey grew old, her eyes grew weak.
She had heard from people that this trouble
Is not so very bad,
If only you have glasses."""),
 (4, 8, """[N] She got herself half a dozen pairs,
And turned them this way and that:
She pressed them to her head, she hung them on her tail,
She sniffed them, and she licked them,
But the glasses simply did not work."""),
 (9, 12, """[MONKEY] “Oh, bother!” she said. “How foolish
To believe what people tell you!
They fibbed to me about glasses,
They're no use at all!”"""),
 (13, 15, """[N] The Monkey, out of vexation and sadness,
Gave them a thump on a stone, so hard
That the little pieces sparkled in the air."""),
 (16, 20, """[N] The same thing happens to people, sadly:
However useful a thing may be,
If you don't know its worth, you'll twist it into harm,
And if the fool is proud and important,
He'll even drive it away.""")])

fable(key="Стрекоза_и_Муравей", part="II", en="The Dragonfly and the Ant", ru="Стрекоза и Муравей", art="07_dragonfly_ant",
      cap="In the cold winter the Dragonfly knocks at the Ant's door.", cap_ru="Зимой Стрекоза стучится к Муравью.",
      spk=[(15, 18, "DRAGONFLY"), (19, 20, "ANT"), (22, 25, "DRAGONFLY"), (26, 26, "ANT"), (27, 27, "DRAGONFLY"), (28, 29, "ANT")], mix={26: [("«Я без", "DRAGONFLY")]}, paras=[
 (0, 7, """[N] The merry Dragonfly
Sang the whole bright summer through,
And before she knew it, winter
Was staring her in the face.
The fields were bare and cold,
And gone were those happy days
When under every leaf
There was a table and a home."""),
 (8, 14, """[N] All that was gone. With the cold winter
Came hunger, and need.
The Dragonfly sang no more:
For who would think of singing
On an empty stomach?
Sad and weary, she crept
To the Ant's house, and said:"""),
 (15, 21, """[DRAGONFLY] “Dear neighbour, don't leave me!
Help me gather my strength,
And until the spring, just feed me
And keep me warm!”
[ANT] “Neighbour, I'm surprised.
Did you do any work in summer?”
[N] the Ant asked her."""),
 (22, 29, """[DRAGONFLY] “Who had time for that, my dear?
In the soft grass we had
Songs and play all day,
Till my head was in a whirl.”
[ANT] “Oh, so you...”
[DRAGONFLY] “I sang
All the summer long, with all my heart.”
[ANT] “You sang? That's fine, then:
Go on and dance now!”""")])

fable(key="Квартет", part="II", en="The Quartet", ru="Квартет", art="08_quartet",
      cap="The Monkey, the Donkey, the Goat and the Bear want to play a quartet.", cap_ru="Мартышка, Осёл, Козёл и Мишка затеяли играть квартет.",
      spk=[(9, 14, "MONKEY"), (17, 17, "DONKEY"), (19, 19, "DONKEY"), (27, 30, "MONKEY"), (31, 32, "NIGHTINGALE"), (34, 35, "NIGHTINGALE")],
      mix={9: [("кричит Мартышка", "N"), ("Погодите", "MONKEY")], 18: [("мы, верно", "DONKEY")], 27: [("говорят", "N"), ("возьми", "MONKEY")]}, paras=[
 (0, 8, """[N] The playful Monkey,
The Donkey,
The Goat,
And the clumsy Bear
Decided to play a quartet.
They got their music, a bass, an alto, two fiddles,
And sat down on the meadow under the lindens,
To charm the whole wide world with their art.
They struck their bows and scraped, but no good came of it."""),
 (9, 14, """[MONKEY] “Stop, friends, stop! Wait!” cried the Monkey.
“How can the music go? You're not sitting right!
You, Bruin, take the bass and sit across from the alto,
And I, first fiddle, will sit across from the second.
Then the music will go quite differently:
The forest and the mountains will dance for us!”"""),
 (15, 19, """[N] They changed their seats, and started the quartet.
But still it would not go.
[DONKEY] “Wait! I have found the secret!” cried the Donkey.
“We'll surely do it if we sit
Side by side!”"""),
 (20, 26, """[N] They did what the Donkey said, and sat in a neat row,
But still the quartet would not go.
Then they started squabbling more than ever
About who ought to sit, and where.
It happened that a Nightingale flew by
And heard the noise. They all asked him
To settle their doubts, and said:"""),
 (27, 30, """[MONKEY] “Please, spare us an hour of patience,
And help us put our quartet in order.
We have the music, we have the instruments,
Only tell us how to sit!”"""),
 (31, 35, """[NIGHTINGALE] “To be musicians, you need skill,
And you need sensitive ears,”
[N] the Nightingale replied.
[NIGHTINGALE] “But you, my friends, however you sit,
You'll never be fit to be musicians.”""")])

fable(key="Лебедь,_Щука_и_Рак", part="II", en="The Swan, the Pike and the Crab", ru="Лебедь, Щука и Рак", art="09_swan_pike_crab",
      cap="The Swan pulls up, the Crab pulls back, the Pike pulls toward the water.", cap_ru="Лебедь рвётся в облака, Рак пятится назад, а Щука тянет в воду.",
      spk=[], mix={}, paras=[
 (0, 2, """[N] When friends don't work together,
Their work will never go well,
And all they get is trouble."""),
 (3, 9, """[N] One day a Swan, a Crab, and a Pike
Agreed to pull a loaded cart,
And all three of them got into the harness.
They pull and strain with all their might, but the cart won't budge.
The load would seem quite light to them,
But the Swan flies up into the clouds,
The Crab crawls backward, and the Pike pulls to the water."""),
 (10, 11, """[N] Who is right, and who is wrong, it is not for us to say;
But the cart is standing there to this day.""")])

fable(key="Листы_и_Корни", part="II", en="The Leaves and the Roots", ru="Листы и Корни", art="10_leaves_roots",
      cap="The proud Leaves forget about the Roots that feed them.", cap_ru="Гордые Листья забыли о Корнях, которые их кормят.",
      spk=[(5, 17, "LEAVES"), (18, 18, "ROOTS"), (20, 22, "LEAVES"), (24, 24, "ROOTS"), (26, 33, "ROOTS")], mix={}, paras=[
 (0, 4, """[N] One lovely summer day,
Casting shade across the valley,
The Leaves on a tree whispered to the breezes,
Boasting of their green and their thickness,
And this is what they said about themselves:"""),
 (5, 17, """[LEAVES] “Isn't it true that we are the beauty of the valley?
That because of us the tree is so full and curly,
So wide and so grand?
What would it be without us? Truly,
We may praise ourselves without a sin!
Don't we shade the shepherd from the heat,
And the traveller, in the cool?
Don't we draw the shepherd girls here to dance
With our beauty? And at dawn and dusk
The nightingale sings in our branches.
And you, breezes, you hardly
Ever leave us alone!”"""),
 (18, 23, """[ROOTS] “Perhaps you could say thank you to us, too,”
[N] said a voice from under the ground, quite humbly.
[LEAVES] “Who dares to speak so boldly and so rudely!
Who are you down there,
To count yourselves along with us?”
[N] The Leaves rustled on the tree."""),
 (24, 33, """[ROOTS] “We are the ones,”
[N] came the answer from below,
[ROOTS] “Who dig here in the dark
And feed you. Don't you know us?
We are the roots of the tree you bloom on.
Show off, and welcome!
But remember the difference between us:
Next spring a new leaf will be born,
But if the root dries up,
There will be no tree, and no you.”""")])

fable(key="Свинья_под_Дубом", part="II", en="The Pig under the Oak", ru="Свинья под Дубом", art="11_pig_oak",
      cap="The Pig digs up the Oak's roots, and the Raven warns her.", cap_ru="Свинья подрывает корни Дуба, а Ворон её предостерегает.",
      spk=[(5, 5, "RAVEN"), (7, 7, "RAVEN"), (8, 12, "PIG"), (13, 16, "OAK")], mix={8: [("говорит Свинья", "N")], 13: [("примолвил", "N")]}, paras=[
 (0, 4, """[N] A Pig under an ancient Oak
Ate acorns till she could eat no more.
When she had eaten, she slept beneath it,
And then she rubbed her eyes, and got up,
And started digging at the Oak's roots with her snout."""),
 (5, 7, """[RAVEN] “That is bad for the tree,”
[N] said the Raven from the Oak.
[RAVEN] “If you bare its roots, it may dry up.”"""),
 (8, 12, """[PIG] “Let it dry up,” said the Pig,
“I don't mind at all.
I see little use in it.
If it were gone for ever, I would not be sorry,
So long as there are acorns: they make me fat.”"""),
 (13, 16, """[OAK] “How ungrateful!” said the Oak.
“If you could only lift your snout,
You would see
That these acorns grow on me!”"""),
 (17, 20, """[N] A fool is just as blind,
When he scolds science and learning
And all the work of the wise,
And doesn't know he is eating their fruit.""")])

fable(key="Волк_и_Ягнёнок", part="III", en="The Wolf and the Lamb", ru="Волк и Ягнёнок", art="12_wolf_lamb",
      cap="The Wolf looks for a reason to scold the little Lamb at the brook.", cap_ru="Волк ищет, к чему бы придраться, у ручья, где пьёт Ягнёнок.",
      spk=[(10, 14, "WOLF"), (15, 19, "LAMB"), (20, 24, "WOLF"), (25, 25, "LAMB"), (27, 27, "LAMB"), (28, 28, "WOLF"), (29, 32, "WOLF"), (33, 33, "LAMB"), (34, 35, "WOLF")],
      mix={9: [("«Как", "WOLF")], 26: [("«Так", "WOLF")], 27: [("«Так", "WOLF")], 33: [("«Молчи", "WOLF")]}, paras=[
 (0, 3, """[N] The strong are always right, the weak are wrong:
History has many examples of it.
But we are not writing history,
So here is what the Fables say about it."""),
 (4, 8, """[N] One hot day a Lamb went to a brook to drink.
And as bad luck would have it, a hungry Wolf
Was prowling near that place.
He saw the Lamb, and came up quickly,
But wanted to give his wish a proper reason."""),
 (9, 14, """[WOLF] “How dare you muddy my clean water
With your dirty snout,
With sand and with mud?
For such cheek,
I will teach you a lesson!”"""),
 (15, 19, """[LAMB] “If your Brightness will allow me,
I'll venture to report that I drink
A hundred steps below, down the stream from you.
It's no use for you to be angry:
I cannot muddy your water at all.”"""),
 (20, 24, """[WOLF] “So I am lying!
You rascal! What cheek, in all the world!
And I remember, you were rude to me
Right here, the summer before last!
I haven't forgotten, my friend!”"""),
 (25, 28, """[LAMB] “Dear me, I am not even a year old!”
[WOLF] “Then it was your brother.”
[LAMB] “I have no brothers.”
[WOLF] “Then your godfather, or someone else
Of your family."""),
 (29, 36, """[WOLF] You, and your dogs, and your shepherds,
You all wish me ill,
And do me harm, whenever you can.
But I'll settle with you for them.”
[LAMB] “But what have I done?”
[WOLF] “Hush! I'm tired of listening.
I've no time to go through all your faults, little one!
You're to blame, because I want my dinner.”
[N] And off into the dark wood he took the Lamb.""")])

fable(key="Лев_и_Мышь", part="III", en="The Lion and the Mouse", ru="Лев и Мышь", art="13_lion_mouse",
      cap="A little Mouse asks the proud Lion if she may live near him.", cap_ru="Мышка просит гордого Льва позволить ей поселиться поблизости.",
      spk=[(3, 9, "MOUSE"), (10, 14, "LION")], mix={2: [("«Хотя", "MOUSE")], 10: [("вскрикнул Лев", "N"), ("Ты, жалкое", "LION")]}, paras=[
 (0, 4, """[N] A Mouse once asked the Lion, very humbly,
To let her build a home in a hollow near him,
And said:
[MOUSE] “Here in the woods you are strong and famous,
Nobody equals the Lion in strength,"""),
 (5, 9, """[MOUSE] And only his roar makes everyone afraid.
But who can tell the future?
Who knows who will need whom?
Small as I am, I may be useful
To you some day.”"""),
 (10, 14, """[LION] “You!” the Lion cried. “You, silly little thing!
How dare you say such things?
Run away, run away from here at once,
Or you'll be sorry!”"""),
 (15, 19, """[N] The poor Mouse, half out of her wits with fright,
Ran off as fast as her legs could go, and vanished.
But the Lion's pride did not go unpunished:
He went out to hunt for his dinner
And was caught in a net."""),
 (20, 27, """[N] His strength was no use, and his roaring was in vain,
However he struggled, however he strained,
He remained the hunter's prize,
And was taken away in a cage, for people to see.
Then, too late, he remembered the little Mouse:
That she could have helped him,
That the net would not have lasted against her teeth,
And that it was his own pride that had trapped him."""),
 (28, 32, """[N] Dear reader, I love the truth,
So I'll add a saying, not my own, to the fable:
People say it, and not for nothing:
Don't spit in the well, you may
Need a drink from it one day.""")])

fable(key="Мышь_и_Крыса", part="III", en="The Mouse and the Rat", ru="Мышь и Крыса", art="14_mouse_rat",
      cap="The Mouse brings news, but the Rat is more careful.", cap_ru="Мышь принесла новость, но Крыса осторожнее.",
      spk=[(0, 0, "MOUSE"), (2, 3, "MOUSE"), (4, 4, "RAT"), (6, 9, "RAT")], mix={}, paras=[
 (0, 3, """[MOUSE] “Neighbour, have you heard the good news?”
[N] The Mouse ran in and said to the Rat.
[MOUSE] “They say the Cat has fallen into the Lion's claws!
Now it is time for us to rest!”"""),
 (4, 9, """[RAT] “Don't be happy yet, my dear,”
[N] the Rat said in reply.
[RAT] “And don't hope for nothing.
If it comes to claws between them,
The Lion won't come out alive:
There is no stronger beast than the Cat!”"""),
 (10, 13, """[N] I've seen it many times, see for yourselves:
When a coward is afraid of someone,
He thinks that the whole world
Looks at that one through his own eyes.""")])

fable(key="Волк_и_Журавль", part="III", en="The Wolf and the Crane", ru="Волк и Журавль", art="15_wolf_crane",
      cap="The Crane helps the Wolf, but gets no thanks.", cap_ru="Журавль помог Волку, а благодарности не дождался.",
      spk=[(13, 18, "WOLF")], mix={13: [("зверь вскричал", "N")]}, paras=[
 (0, 7, """[N] Everyone knows that wolves are greedy:
A wolf, when he eats, never picks the bones out.
But one of them once came to grief:
He nearly choked on a bone.
He could not cough, he could not breathe,
He thought his last hour had come!
By luck a Crane was standing near."""),
 (8, 12, """[N] The Wolf somehow made signs to call her,
And asked her to help him in his trouble.
The Crane put her long beak, up to her neck,
Into the Wolf's mouth, and with some trouble
Pulled out the bone, and asked for her reward."""),
 (13, 18, """[WOLF] “You must be joking!” cried the sly beast.
“A reward? You ungrateful thing!
Isn't it enough that you took your long beak
And your silly head safely out of my throat?
Now go away, my friend,
And take care not to meet me again.”""")])

fable(key="Чиж_и_Голубь", part="III", en="The Siskin and the Dove", ru="Чиж и Голубь", art="16_siskin_dove",
      cap="A young Dove laughs at the Siskin in the trap.", cap_ru="Молодой Голубь смеётся над Чижом в ловушке.",
      spk=[(3, 6, "DOVE")], mix={3: [("говорит", "N"), ("«средь", "DOVE")]}, paras=[
 (0, 2, """[N] A little Siskin was caught in a trap.
The poor thing fluttered and struggled in it,
And a young Dove made fun of him."""),
 (3, 6, """[DOVE] “Aren't you ashamed,” he said, “to be caught
In broad daylight?
I would not be fooled like that,
I promise you that!”"""),
 (7, 9, """[N] But look, he soon got tangled in a snare himself.
Serves him right!
Never laugh at another's trouble, young Dove.""")])

fable(key="Осёл_и_Соловей", part="III", en="The Donkey and the Nightingale", ru="Осёл и Соловей", art="17_donkey_nightingale",
      cap="The Nightingale sings, and the Donkey gives his opinion.", cap_ru="Соловей поёт, а Осёл высказывает своё мнение.",
      spk=[(2, 5, "DONKEY"), (21, 25, "DONKEY")], mix={1: [("«Послушай", "DONKEY")], 20: [("говорит", "N"), ("сказать", "DONKEY")]}, paras=[
 (0, 5, """[N] A Donkey saw a Nightingale,
And said to him:
[DONKEY] “Listen, friend!
They say you are a great singing master.
I would like to hear your song myself
And judge how good your skill really is.”"""),
 (6, 18, """[N] Then the Nightingale began to show his art:
He clicked and whistled in a thousand ways,
He trilled and held his notes,
Now soft and fading, like a distant flute,
Now sprinkling the grove with tiny drops of sound.
Everything listened to the favourite of the dawn:
The breezes stopped, the birds fell silent,
The flocks lay down.
The shepherd hardly breathing, admired him,
And only now and then, listening,
Smiled at his shepherd girl."""),
 (19, 25, """[N] The singer finished. The Donkey, looking at the ground, said:
[DONKEY] “Not bad, I must say,
One can listen to you without being bored.
But it is a pity that you don't know
Our Rooster.
You would improve even more
If you learned a little from him.”"""),
 (26, 28, """[N] The poor Nightingale, hearing this verdict,
Flew away, far, far over the hills.
May heaven keep us from judges like that.""")])

fable(key="Кот_и_Повар", part="IV", en="The Cat and the Cook", ru="Кот и Повар", art="18_cat_cook",
      cap="The Cook gives a long speech while the Cat finishes his dinner.", cap_ru="Повар читает длинную проповедь, а Кот доедает обед.",
      spk=[(10, 10, "COOK"), (12, 12, "COOK"), (14, 22, "COOK")], mix={}, paras=[
 (0, 5, """[N] A learned Cook once ran out of his kitchen
To a party at a friend's house
(He was a pious man, and this day
Was a day for remembering a friend),
And left the Cat to guard the food
From the mice."""),
 (6, 9, """[N] But when the Cook came home, what did he see?
Crumbs of pie on the floor, and Vaska the Cat in the corner,
Crouching behind a little barrel,
Purring and growling over a chicken."""),
 (10, 13, """[COOK] “Oh, you glutton! You rascal!”
[N] The Cook began to scold Vaska.
[COOK] “Aren't you ashamed, before the walls, never mind the people?”
[N] (But Vaska went on eating the chicken.)"""),
 (14, 23, """[COOK] “How is this? You were such an honest Cat,
People used to hold you up as an example of modesty,
And now... oh, what a shame!
All the neighbours will say:
‘Vaska the Cat is a cheat! Vaska is a thief!
Never let him into the kitchen,
Or even into the yard,
Like a greedy wolf into a sheepfold:
He is a plague, he is a pest of the neighbourhood!’”
[N] (But Vaska listened, and ate.)"""),
 (24, 27, """[N] The Cook let his words flow freely,
And could not find an end to his sermon.
But what happened? While he was preaching,
Vaska the Cat ate up the whole roast."""),
 (28, 31, """[N] And I would tell some other cook
To carve it on his wall:
Don't waste your breath on speeches
Where firm action is what's needed.""")])

fable(key="Две_Собаки", part="IV", en="The Two Dogs", ru="Две Собаки", art="19_two_dogs",
      cap="Barbos the yard dog meets his old friend Zhuzhu in the window.", cap_ru="Дворовый Барбос встречает старую знакомую Жужу в окне.",
      spk=[(11, 14, "BARBOS"), (15, 20, "ZHUZHU"), (21, 21, "ZHUZHU"), (23, 31, "BARBOS"), (32, 32, "BARBOS"), (34, 34, "ZHUZHU")],
      mix={15: [("Жужутка отвечает", "N")], 21: [("«Я»", "BARBOS"), ("отвечал", "N")], 32: [("«Чем служишь!", "ZHUZHU")]}, paras=[
 (0, 10, """[N] Barbos, the faithful yard dog,
Who served his master with all his heart,
Saw his old friend Zhuzhu, a curly little lapdog,
On a soft downy cushion in the window.
He fawned on her as if she were kin,
Almost crying with joy, and under the window
He whined, and wagged his tail,
And jumped about."""),
 (11, 14, """[BARBOS] “Well, Zhuzhu, how do you do,
Now that your masters have taken you into the house?
Remember how hungry we were out in the yard?
What work do you do?”"""),
 (15, 20, """[ZHUZHU] “It's a sin to complain of my luck,” said Zhuzhu.
“My master loves me dearly.
I live in comfort, and in plenty,
I eat and drink from silver,
I play with the master, and when I'm tired,
I lie on the carpets and the soft sofa."""),
 (21, 31, """[ZHUZHU] And how do you live?”
[BARBOS] “I,” said Barbos, tail drooping and nose hanging,
“I live as I always did: I bear the cold
And hunger,
And, guarding the master's house,
I sleep under the fence, and get wet in the rain;
And if I bark at the wrong time,
I get a scolding.
But how did you get in favour, Zhuzhu,
So weak and so small,
While I work myself to the bone for nothing?"""),
 (32, 34, """[BARBOS] What is your work?”
[ZHUZHU] “My work! Well, that is fine!”
[N] Zhuzhu laughed.
[ZHUZHU] “I walk on my hind legs.”"""),
 (35, 36, """[N] That is how many find their luck:
Just by walking nicely on their hind legs!""")])

fable(key="Любопытный", part="IV", en="The Curious Man", ru="Любопытный", art="20_museum_elephant",
      cap="A visitor sees every tiny insect in the museum, but not the Elephant.", cap_ru="Посетитель заметил в музее каждую букашку, а Слона не приметил.",
      spk=[(0, 0, "FRIEND"), (1, 12, "VISITOR"), (13, 14, "FRIEND"), (16, 16, "VISITOR")], mix={15: [("«Там»", "FRIEND"), ("«Ну", "VISITOR")]}, paras=[
 (0, 4, """[FRIEND] “Dear friend, hello! Where have you been?”
[VISITOR] “In the Museum of Curiosities, my friend! Three hours I walked there;
I saw it all, I looked at everything, and in my wonder,
Believe me, I have no skill and no strength
To tell you all about it."""),
 (5, 12, """[VISITOR] Truly, a palace of wonders!
Oh, what clever things Nature can think of!
What animals and birds I saw!
What butterflies and beetles,
Bugs and flies and tiny cockroaches!
Some are like emeralds, and some like coral!
What tiny little ladybirds!
Smaller than the head of a pin!”"""),
 (13, 16, """[FRIEND] “And did you see the elephant? What does he look like?
I suppose you thought you had met a mountain?”
[VISITOR] “Is he there?”
[FRIEND] “He is.”
[VISITOR] “Well, my friend, I am sorry:
It's the elephant that I did not notice.”""")])

fable(key="Ларчик", part="IV", en="The Little Casket", ru="Ларчик", art="21_casket",
      cap="The wise Mechanic cannot open a casket that simply has a catch.", cap_ru="Мудрый Механик не может открыть ларчик, который открывался просто.",
      spk=[(9, 13, "MECH")], mix={8: [("«Ларец", "MECH")], 22: [('"Не тут', "CROWD"), ("Механик", "N")]}, paras=[
 (0, 3, """[N] We often see great toil and wisdom
In places where all we need to do
Is guess, and simply go about it
In the simplest way."""),
 (4, 7, """[N] Someone was brought a casket from the craftsman.
Its finish was so fine and clean it caught the eye;
Everyone admired the pretty little casket.
Then into the room came a clever mechanic."""),
 (8, 13, """[N] He looked at the casket and said,
[MECH] “A casket with a secret.
It has no lock,
But I will open it, yes, yes, I am sure!
Don't laugh at me behind my back!
I'll find the secret and open it for you:
I am worth something in mechanics, too!”"""),
 (14, 20, """[N] So he took the casket in his hands:
He turned it round on every side
And racked his brain.
He pressed one little nail, then another, and the catch.
Looking at him, one man
Shook his head,
Some whispered, and some laughed among themselves."""),
 (21, 26, """[N] All he heard was:
[CROWD] “Not here, not that way, not there!”
[N] And the Mechanic worked harder still.
He sweated and sweated, but at last he grew tired,
Gave up on the casket,
And never guessed how to open it:
The casket opened quite simply.""")])

fable(key="Две_Бочки", part="IV", en="The Two Barrels", ru="Две Бочки", art="22_two_barrels",
      cap="One empty barrel clatters along, the full one rolls quietly.", cap_ru="Пустая бочка грохочет, а полная катится тихо.",
      spk=[], mix={}, paras=[
 (0, 11, """[N] Two Barrels were riding along; one full of wine,
The other empty.
The first one goes along quietly, step by step,
While the other goes at a gallop,
With a bang and a thunder over the road,
And a pillar of dust;
Passers-by shrink aside in fear
When they hear her from far away.
But however loud that Barrel is,
She's not nearly as useful as the first."""),
 (12, 17, """[N] A man who shouts about his deeds all day
Probably has little to show for them;
A man who truly does things is often quiet in words.
A great man is loud only in his deeds,
And thinks his firm thoughts
In silence.""")])

fable(key="Бумажный_Змей", part="IV", en="The Paper Kite", ru="Бумажный Змей", art="23_kite_butterfly",
      cap="The Paper Kite boasts to the Butterfly, but the Butterfly flies free.", cap_ru="Бумажный Змей хвастает перед Мотыльком, а Мотылёк летит на свободе.",
      spk=[(3, 5, "KITE"), (6, 16, "BUTTERFLY")], mix={3: [("кричит", "N"), ("«чуть-чуть", "KITE")]}, paras=[
 (0, 5, """[N] A Paper Kite, launched up to the clouds,
Spotted a little Butterfly from high above, in the valley.
[KITE] “Would you believe it!” he cried, “I can hardly see you!
Admit it, you are jealous
Looking at my high flight.”"""),
 (6, 16, """[BUTTERFLY] “Jealous? Not at all!
You think too much of yourself!
You may be high, but you fly on a string.
Such a life, my friend,
Is far from happiness;
But I, though I'm not so high,
Fly where I want to fly;
And I don't spend my whole life
Rattling and crackling as a toy
For somebody else's fun.”""")])

assert len(F) == 23
