"""Our own translations of what Dole and Skidelsky (1886) left out, condensed, softened or mistook, made from the Russian.
Each entry: (section, operation, anchor, text).  Sections are numbered as in the Russian text (chapter.section).
  replace  anchor (found once in the section's English) is replaced by text
  after    new paragraphs are added after the paragraph that holds anchor
  section  a section the English does not have at all"""

P = []
def rep(s, a, t): P.append((s, "replace", a, t))
def after(s, a, t): P.append((s, "after", a, t))

# 1.II, 1.VII
rep("1.II", "compliment on my figure", "compliment on my bust")
rep("1.II", "See here! Now you will know that I am not all that I seem! I have to wear a padded dress, just as I wear a petticoat, not because I like it.",
    "Do you feel that this is not flesh? Try here too, and here: now do you know? I wear a false bust, just as I wear a dress, a petticoat, a chemise, not because I like it.")
rep("1.II", "But my figure!", "But my bust!")
rep("1.VII", "The thought about Viérotchka took possession of Storeshnikof after the theatre with more power than ever before.",
    "Storeshnikof had grown used to dreaming of how he would “possess” Viérotchka. Like Julie, I like to call coarse things by the plain names of the coarse and vulgar language in which almost all of us think and speak almost all the time. For several weeks now Storeshnikof had been occupied in imagining Viérotchka in various poses, and he wanted these pictures to be realized. It turned out that she would not realize them in the character of a mistress; well, then, let her realize them in the character of a wife; it is all the same; the chief thing is not the character, but the poses, that is, possession. O filth! O filth! “to possess!” Who dares to possess a human being? One possesses a dressing-gown, or slippers. Nonsense: almost every one of us men possesses some one of you, our sisters. Nonsense again: what sisters of ours are you? You are our lackeys! Some of you, many of you, rule over us; that is nothing: many lackeys, too, lord it over their masters. After the theatre the thought of those poses ran riot in Storeshnikof with more force than ever before.")

# 2.VII (the corset is turned into the eyes in the 1886 text)
rep("2.VII", "For instance, how can one tell amorous intentions? By noticing the way in which a young man looks at a girl.",
    "For instance, by what can one tell at once that there is an amorous affair? By the peeping down the corset.")
rep("2.VII", "watching the direction in which he turns his eyes.",
    "watching whether he does not let his eye slip down inside the corset; no, he does not even think of letting it!")

# 3.VII, 3.XII (mistakes)
rep("3.VII", "“Under the present circumstances, I beg of you to leave us entirely to ourselves.”", "“In that case, forgive me, but I ask you to go; I ask you most decidedly.”")
rep("3.XII", "two or three times more on the Lopukhóf’s every day", "two or three times more on the Lopukhófs in the next few days")

# 3.XIV
rep("3.XIV", "but I had nothing to do, and I had no money.",
    "but I had nothing to do: you see, we are given special tickets; where could I show myself with a ticket like that? And I had no money.")
rep("3.XIV", "after all, it was hard; and I want to tell you this. You know me;",
    "after all, it was hard; and I will tell you something: you will think it was hard because I had many friends, some five of them. No, for I had an affection for every one of them, so that was nothing to me. Forgive me for speaking so, only I am open with you: I think so still. You know me;")
rep("3.XIV", "And so I lived in this way.",
    "Only I am open with you, Viéra Pavlovna, and I think so still: if you have an affection, it is all one, so long as there is no deceit in it; it would be another matter if there were deceit. And so I lived in this way.")
rep("3.XIV", "“You know, Viéra Pavlovna, that the look of even",
    "“And how did he never grow tired of it: he would kiss my eyes, my hands, then he would begin to kiss my breast, my feet, all of me, and yet I was not ashamed; and even then I was already just such as I am now. You know, Viéra Pavlovna, that the look of even")
rep("3.XIV", "and how strange it is, you would scarcely believe it. But you know all about it",
    "and how strange it is, you would not believe it, that when he gazed at me and kissed me I was not in the least ashamed, but it was only so pleasant, and it was so easy to breathe. Why is it, Viéra Pavlovna, that I am ashamed before my own girls, and not ashamed before his gaze? Is it not, I think, because he no longer seemed to me another person, but it was as though we two were one person; as though it were not he looking at me, but I looking at myself, not he kissing me, but I kissing myself; really, so it seemed to me; that is why I was not ashamed. But you know all about it")

# 3.XV (the liaison is softened, the parting is left out)
rep("3.XV", "She lived at Kirsánof’s house about two years.", "She and Kirsánof lived together about two years.")
rep("3.XV", "The doctor thought that if she went away, she might count on staving off her death for a long while.",
    "To go on living with Kirsánof would have meant, for Nástenka, to doom herself to a speedy death. By giving up this union she might still count on the disease dying down again for a long time.")
rep("3.XV", "with one of the actresses in the Russian theatre, an excellent woman.",
    "with one of the actresses in the Russian theatre, an excellent woman. Long was her parting with Kirsánof, and they could not part: “Tomorrow I go to my place,” and one tomorrow followed another; they wept and wept, and still sat with their arms about each other, until the actress herself, who knew in what circumstances her chambermaid was coming to her, came for her in person: she had guessed why the chambermaid was so long in appearing, and she carried her off, away from a prolonging of the separation which was harmful to her.")

# 4.V
after("4.V", "“Viéra Pavlovna!”", [
    "He staggered, yes, he staggered, he caught hold of the handle of the door; but she had already run to him, had thrown her arms about him: “My dear, my dear! How noble he is! How I love thee! I could not live without thee!” And then, what happened then? How did they cross the room? She does not remember; she remembers only that she ran up to him and kissed him, but how they crossed the room she does not remember, and he does not remember; they remember only that they were already passing the armchairs, near the table, but how they came away from the door.… Yes, for some seconds both their heads swam, it grew dark before their eyes from that kiss.…",
    "“Viérotchka, my angel!”"])
after("4.V", "rattle on the plates.", [
    "“Ha, ha, ha, my dear! The first care of lovers at their first meeting is to have dinner as quickly as possible! Ha, ha, ha!” And he laughs, and helps her to set the table; he helps a great deal, but hinders more, because he keeps kissing her hands. “Akh, Viérotchka, how pale these hands are!” and he kisses them again and again. They kiss and laugh. “But, Sasha, sit quiet at the table!”"])
rep("4.V", "At dinner she relates how it all happened.",
    "At dinner she relates how it all happened. “Ha, ha, my dear, how we lovers eat! It is true that I ate nothing yesterday.”")
after("4.V", "two besides yourself.”", [
    "“Sasha, where is your cigar case? Give it to me.” She cuts a cigar for him herself, and lights it herself. “Smoke, my dear, and meanwhile I will go and make the coffee; or would you like tea? No, my dear, our dinner ought to be better; you and Stepan have taken too little care about it.” She comes back in five minutes, Stepan carries the tea service behind her, and when she has come back she sees that Aleksandr’s cigar has gone out. “Ha, ha, my dear, how lost in dreams you have been without me!” and he laughs. “Do smoke”; and she lights his cigar for him again."])
rep("4.V", "@PARA@now how prosaic our story is!",
    "And as she recalls all this, Viéra Pavlovna laughs even now: “How prosaic our romance is! The first meeting, and soup; heads swimming from the first kiss, and a good appetite: there is a love scene for you! It is most amusing! Yes, how his eyes shone! Well, they shine just so even now. And how many of his tears fell on my hands, which were then so pale; that paleness, of course, is certainly gone now; really, my hands are pretty; he tells the truth.” And Viéra Pavlovna, after a look at her hands, lets them fall upon her knee, so that it is outlined under her light peignoir, and she thinks again, “He tells the truth,” and smiles; her hand slowly glides to her breast and lies close against it, and Viéra Pavlovna thinks, “It is true.”\f“Akh, what is this I am remembering,” Viéra Pavlovna goes on thinking, and laughs; “what am I doing? as though that were connected with these recollections! Oh no, that first meeting, which consisted of having dinner, kissing of hands, my laughter and his, and tears over my pale hands, was perfectly original. I sit down to pour the tea: ‘Stepan, have you no cream? Can any good cream be got anywhere? No, there is no time, and surely it cannot be got. So be it; but tomorrow we will arrange that. Do smoke, my dear: you keep forgetting to smoke.’”")
rep("4.V", "He came in the next morning at ten o’clock.", "He came in the next morning at nine o’clock.")

# 4.VII
rep("4.VII", "must not be taken in the literal sense of the word.”",
    "must not be taken in the literal sense of the word; oh, my dear, I understand how much you suffered.… See how strongly I understand it.…”\f“Viérotchka, you will smother me; and confess that besides the strength of your feeling you wanted to show simply your strength, too? Yes, you are very strong; and how could you help being strong with such a chest.…”\f“My dear Sasha!”")

# 4.VIII: missing altogether
P.append(("4.VIII", "section", None, [
    "“Sasha, but you did not let me finish what I had to say on business,” Viéra Pavlovna began, when, some two hours later, they were sitting at tea.",
    "“I did not let you finish? Am I to blame?”",
    "“Of course you are.”",
    "“Who began the nonsense?”",
    "“And are you not ashamed of that?”",
    "“Of what?”",
    "“That I began the nonsense. Fie, to compromise a modest woman so by your coolness!”",
    "“Indeed? And I believed what you preach about equality; if there is to be equality, then there must be equality of initiative, too.”",
    "“Ha, ha, ha! what a learned word! But will you really accuse me of inconsistency? Do I not try to have equality in the initiative? But, Sasha, now I take the initiative in going on with the serious conversation which we have forgotten.”",
    "“Take it, but I refuse to follow you. I shall now take the initiative in going on forgetting it. Give me your hand.”",
    "“Sasha, but we must finish what we were saying.”",
    "“There will be time enough tomorrow. Just now, as you see, I am too much interested in the investigation of this hand.”"]))

# 4.XII
rep("4.XII", "but a constant thought remains alone in her heart.",
    "but a constant thought remains alone in her mind, and it remains alone in her mind very, very often; then what is one to call this? is it thinking or dozing, is she asleep or is she not asleep? her eyes are half closed, on her cheeks is a faint flush, like the flush of sleep.… Yes, it is dozing.")
rep("4.XII", "Yes, very often Viéra Pavlovna has time to take a bath and to lie down again comfortably until Sasha should come and take upon himself the duty of attending to the morning tea.",
    "Yes, very often Viéra Pavlovna has time to take her bath and to lie down again to rest and take her ease after it until Sasha appears; and often, perhaps even oftener than not, she falls so to musing and half dozing that she has not yet made up her mind to take her bath when Sasha comes in.\fBut how good it is to take a bath every morning! At first the water is very warm, then the warm tap is turned off, the tap is opened by which the water runs away, but the cold tap is left open, and the water in the bath imperceptibly, imperceptibly grows fresher, fresher: how good that is! For half an hour, sometimes longer, sometimes for a whole hour, one does not want to part from the bath.…\fAnd she does everything herself, without a maid, and dresses herself; that is much better. Herself, that is, if she does not doze past the time; but if she lets it slip? Then there is no escaping (and why, indeed, should one escape?) from Sasha’s performing the office of lady’s maid! Sasha is terribly funny! And perhaps even the touch of the hand of the whispering guest, the singer, will not make these words appear in the imaginary diary: “Why, this is positively offensive!” But in any case her dear one has taken upon himself the unfailing duty of presiding over the morning tea.")

# 4.XV
rep("4.XV", "“Yes, it grows stronger every year.”",
    "“Yes, it grows stronger every year.”\f“You know those tales of people who eat opium: their passion grows every year. Whoever has once known the delight which it gives, in him it never grows weaker, but only stronger and stronger.”\f“Yes, and all strong passions are the same: they all develop, the longer the stronger.”\f“Satiety! Passion knows no satiety; it knows only being satisfied for a few hours.”\f“Satiety is known only to an empty fancy, not to the heart, not to a living, real human being, but to a spoiled dreamer who has gone away from life into dreams.”\f“As though my appetite grew weaker, or my taste grew dull, because I do not starve, but dine every day without hindrance and well! On the contrary, my taste is developed by the fact that my table is good. And my appetite I shall lose only with my life; without it one cannot live.” (This is coarse materialism indeed, I remark, together with the sapient reader.)")
rep("4.XV", "in the very depth of the moral life.”",
    "in the very depth of the moral life. Then the excitement penetrates the whole nervous system, and stirs it long and exceedingly strongly. Then the warmth penetrates the whole breast: it is no longer only the beating of the heart, which is excited by fancy; no, the whole breast feels an extraordinary freshness and lightness; it is as though the atmosphere which one breathes were changed, as though the air had become much purer and richer in oxygen; it is a sensation like that which is given by a warm sunny day; it is like what you feel when you warm yourself in the sun; but there is this immense difference, that the freshness and warmth are developed in the nerves themselves, are perceived by them directly, without any weakening of their caressing power by intermediate elements.”")
after("4.XV", "His smile and his kiss!", [
    "Dearest love! extinguish\nAll thy kisses now;\nEven without them, near thee,\nFire is in my blood;\nEven without them, near thee,\nHot the blushes glow,\nAnd my breast is heaving,\nAnd my eyes are shining\nLike a star at night."])

# 4.XVI (the Fourth Dream)
rep("4.XVI", "and this is my secret.\u2060\u200a\u2060\u2026",
    "and this is my secret.\u2026 You saw in the hall how cheeks burn, how eyes shine; you saw them go away and come back; they went away: it was I who drew them away; here the room of each man and woman is my refuge, in them my mysteries are inviolable; there are curtains at the doors, rich carpets that swallow sound; there is silence, there is mystery; they came back: it was I who brought them back from the realm of my mysteries to light merriment. Here I reign.")

# 5.III (mistake)
rep("5.III", "I have heard that he was a stupid.", "I have heard that he is no fool.")
