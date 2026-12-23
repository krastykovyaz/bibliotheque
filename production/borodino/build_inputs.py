#!/usr/bin/env python3
"""Borodino: the English rendering (written by hand, stanza for stanza), source_clean.json, the voice script and the voices.
Reads raw/clean.json (made by clean_src.py from the Wikisource wikitext). The Russian PDF keeps each stanza as one paragraph."""
import json
st = json.load(open("raw/clean.json", encoding="utf-8"))
ru = [" / ".join(s) for s in st]   # lines of a stanza separated by a slash (the PDF sets each stanza as one paragraph)
EN = [
# I: the question
"“Tell me, uncle, was it not for nothing that Moscow, burned by the fire, was handed over to the Frenchman? There were battles, were there not? Yes, so they say, and what battles! Not for nothing does all Russia remember the day of Borodino!”",
"“Yes, there were men in our time, not like the tribe of today: heroes, not you! A hard lot fell to them: not many came back from the field. If it had not been God's will, they would never have given up Moscow!”",
# II: the eve
"“We retreated for a long time, in silence. It was bitter; we were waiting for a fight. The old soldiers grumbled: ‘What are we doing, going to winter quarters? Do the commanders not dare to tear foreign uniforms on Russian bayonets?’”",
"“And then we found a great field: room enough to roam free! We built a redoubt. Our ears were pricked up. The morning had hardly lit our cannon and the blue tops of the forests, and the French were there on the spot.”",
"“I rammed the charge tight into my gun and thought: I will treat my friend! Wait a bit, brother monsieur! Why scheme? Come on to the fight; we shall go and break you like a wall, we shall stand with our heads for our own country!”",
"“For two days we skirmished. What use is a trifle like that? We waited for the third day. Everywhere the talk was the same: ‘Time to get at the grapeshot!’ And then on the field of the terrible slaughter the shadow of night fell.”",
"“I lay down to doze by the gun carriage, and until dawn I could hear the Frenchman rejoicing. But our open camp was quiet: one man cleaned his battered shako, another sharpened his bayonet, grumbling angrily and biting his long moustache.”",
# III: the battle
"“And hardly had the sky begun to glow when everything suddenly stirred and rustled, and rank after rank flashed out. Our colonel was born a daredevil: servant of the Tsar, father to his soldiers. Ah, I pity him: struck down by steel, he sleeps in the damp earth.”",
"“And he said, flashing his eyes: ‘Lads! Is not Moscow behind us? Let us die before Moscow, as our brothers died!’ And we promised to die, and we kept our oath of loyalty in the battle of Borodino.”",
"“Well, that was a day! Through the drifting smoke the French came on like clouds, and all of them at our redoubt. Lancers with bright pennants, dragoons with horsetail plumes, all flashed past us, all of them paid a visit here.”",
"“You will never see such battles! Banners swept past like shadows, fire gleamed in the smoke, steel rang, grapeshot shrieked, the fighters' hands grew tired of stabbing, and a mountain of bloody bodies kept the cannonballs from flying.”",
"“The enemy learned a good deal that day of what a bold Russian fight means, our hand-to-hand fight! The earth shook, just like our chests. Horses and men were heaped together, and the volleys of a thousand guns ran together into one long howl...”",
# IV: the evening
"“Then dusk fell. We were all ready to begin a new battle in the morning and stand to the end. Then the drums rattled, and the heathens fell back. And then we began to count our wounds, to count our comrades.”",
"“Yes, there were men in our time, a mighty, daring tribe: heroes, not you. A hard lot fell to them: not many came back from the field. If it had not been God's will, they would never have given up Moscow!”",
]
assert len(EN) == len(ru) == 14

# ---- spoken introduction (parts I and II) and closing note (part VII): narrator, plain facts, English and Russian
P1_EN = [
"Mikhail Lermontov was born in Moscow in 1814, two years after the battle you are about to hear about. His grandmother brought him up, and he began to write poems as a boy. He studied for a time at Moscow University, then trained as a cadet and became an officer in a Guards hussar regiment.",
"In the winter of 1837 Alexander Pushkin died after a duel. Lermontov, who was twenty-two, wrote a fierce poem about his death, and it spread across Russia in handwritten copies. For it he was arrested and sent to serve in the Caucasus.",
"Later that same year he wrote Borodino. The twenty-fifth anniversary of the battle fell in 1837, and the poem was printed in The Contemporary, the magazine Pushkin had founded. Lermontov had not seen the war, for he came after it. So he gave the story to someone who had. The poem is a conversation: a young man asks an old soldier, whom he calls uncle, why Moscow was given up, and the old soldier answers by telling him what the battle was like.",
"Writing about the war of 1812 was not new in Russian poetry. What Lermontov chose was to let an ordinary soldier speak, in plain, spoken words, with a soldier's jokes and a soldier's pride, instead of a poet describing generals from above.",
"Lermontov himself lived only a few years more. He wrote the novel A Hero of Our Time, and in 1841, at the age of twenty-six, he was killed in a duel near the town of Pyatigorsk in the Caucasus. Borodino remained one of the best loved poems in the Russian language.",
"But first, here is what happened on that field.",
]
P1_RU = [
"Михаил Лермонтов родился в Москве в 1814 году, через два года после сражения, о котором пойдёт речь. Его воспитывала бабушка, стихи он начал писать ещё мальчиком. Он недолго учился в Московском университете, затем прошёл юнкерскую школу и стал офицером гвардейского гусарского полка.",
"Зимой 1837 года после дуэли умер Александр Пушкин. Двадцатидвухлетний Лермонтов написал гневное стихотворение о его смерти, и оно разошлось по России в списках. За него поэта арестовали и отправили служить на Кавказ.",
"В том же году он написал «Бородино». В 1837 году исполнилось двадцать пять лет со дня сражения, и стихотворение было напечатано в «Современнике», журнале, основанном Пушкиным. Войны Лермонтов не видел: он родился после неё. Поэтому рассказ он доверил тому, кто видел. Стихотворение построено как разговор: молодой человек спрашивает старого солдата, которого называет дядей, почему сдали Москву, и старый солдат отвечает рассказом о бое.",
"Писать о войне 1812 года в русской поэзии было не ново. Лермонтов выбрал другое: дать слово простому солдату, живой разговорной речью, с солдатской шуткой и солдатской гордостью, вместо поэта, который описывает генералов сверху.",
"Сам Лермонтов прожил ещё совсем немного. Он написал роман «Герой нашего времени», а в 1841 году, двадцати шести лет от роду, был убит на дуэли близ Пятигорска на Кавказе. «Бородино» осталось одним из самых любимых стихотворений русской поэзии.",
"Но сначала расскажем, что случилось на том поле.",
]
P2_EN = [
"In June 1812 the army of the French emperor Napoleon crossed the river Neman and entered Russia. It was one of the largest armies Europe had ever seen, hundreds of thousands of men. The Russian armies were smaller and divided, and they fell back, mile after mile, towards the heart of the country. Soldiers and officers grew bitter. They wanted a fight, and instead they were ordered to retreat. This is the retreat the old soldier remembers.",
"In August the Tsar, Alexander the First, gave command of the whole army to Mikhail Kutuzov, an old general who had served for decades. Kutuzov chose a position on open ground near the village of Borodino, about a hundred and twenty kilometres west of Moscow, and the army dug in. Earth forts were raised on the hills, among them the great redoubt that became known as the Raevsky battery, and the works on the left wing that carried the name of General Bagration.",
"On the seventh of September, which was still the twenty-sixth of August in the Russian calendar of the time, the battle began at dawn. Each side had well over a hundred thousand men and more than a thousand guns. For about twelve hours they fought over the redoubts and the ground between them. Together the two armies lost tens of thousands of killed and wounded, by most estimates more than seventy thousand in a single day. General Bagration was mortally wounded. At nightfall the guns fell silent.",
"The fighting had begun two days earlier, on the fifth of September, at the Shevardino redoubt, which the Russians gave up at nightfall. On the day itself the first great struggle was for Bagration's works on the left, which changed hands several times before the French held them towards midday. Then the fight moved to the Raevsky battery in the centre. It fell to the French in the afternoon, after assaults by infantry and cavalry. Napoleon did not send in his Guard, his last reserve, and the Russian line, bent back but unbroken, held through the evening.",
"Neither side could say it had won. Napoleon had not destroyed the Russian army, and Kutuzov decided that the army must be saved even if the city could not. The Russians withdrew, and at a council in the village of Fili the order was given to leave Moscow without a fight.",
"The French entered Moscow on the fourteenth of September. Fires broke out and burned a large part of the city. Napoleon waited for peace talks that never came, and in October he began the retreat, and over the winter his army fell apart.",
"For Russians Borodino became a day of courage and of a terrible price. It is this day that the young man in the poem asks about. Here is the poem.",
]
P2_RU = [
"В июне 1812 года армия французского императора Наполеона перешла Неман и вступила в Россию. Это была одна из крупнейших армий, какие видела Европа: сотни тысяч человек. Русские армии были меньше и разделены, и они отступали, верста за верстой, в глубь страны. Солдаты и офицеры злились: они хотели боя, а им приказывали отходить. Это то самое отступление, о котором вспоминает старый солдат.",
"В августе царь Александр Первый поручил командование всей армией Михаилу Кутузову, старому генералу, служившему десятки лет. Кутузов выбрал позицию на открытом месте близ села Бородино, примерно в ста двадцати километрах к западу от Москвы, и армия стала укрепляться. На холмах насыпали земляные укрепления, среди них большой редут, известный как батарея Раевского, и укрепления на левом фланге, носившие имя генерала Багратиона.",
"Седьмого сентября, а по тогдашнему русскому календарю двадцать шестого августа, на рассвете начался бой. У каждой стороны было значительно больше ста тысяч человек и свыше тысячи орудий. Около двенадцати часов шла борьба за редуты и за землю между ними. Обе армии вместе потеряли десятки тысяч убитыми и ранеными, по большинству оценок более семидесяти тысяч за один день. Генерал Багратион был смертельно ранен. К ночи орудия смолкли.",
"Бои начались двумя днями раньше, пятого сентября, у Шевардинского редута, который русские оставили к ночи. В самый день сражения первая тяжёлая борьба шла за укрепления Багратиона на левом фланге: они несколько раз переходили из рук в руки, пока французы не удержали их ближе к полудню. Затем бой переместился к батарее Раевского в центре. Она пала к французам днём после атак пехоты и конницы. Наполеон не ввёл в дело гвардию, свой последний резерв, и русская линия, отогнутая, но не прорванная, устояла до вечера.",
"Ни одна сторона не могла сказать, что победила. Наполеон не разгромил русскую армию, а Кутузов решил, что армию надо сохранить, даже если нельзя сохранить город. Русские отошли, и на совете в селе Фили было решено оставить Москву без боя.",
"Французы вошли в Москву четырнадцатого сентября. Начались пожары, и значительная часть города сгорела. Наполеон ждал переговоров о мире, которых так и не последовало, в октябре начал отступление, а за зиму его армия распалась.",
"Для русских Бородино стало днём мужества и страшной цены. Именно об этом дне спрашивает молодой человек в стихотворении. Вот само стихотворение.",
]
P7_EN = [
"That was Borodino: ninety-eight lines, which many Russian schoolchildren still learn by heart. Every Russian knows its first words, Tell me, uncle.",
"It is not a poem about glory alone. The old soldier is proud, but he speaks of the dead, of the colonel who sleeps in the damp earth, and of how few came back from the field. He sets his own generation, the heroes, against the young man's, and the poem ends on the same stanza it began his answer with, as if there were nothing more to say. The battle was told again later, most famously by Leo Tolstoy in War and Peace, in 1869; but for many Russians the first picture of Borodino is this one, spoken by a soldier.",
"A note on this edition. Lermontov wrote in rhyme, in lines with a quick marching beat, seven lines to a stanza. What you have heard is a prose rendering of the verse, made for this edition by an AI model. It keeps the order, the images and the voices, but it cannot keep the rhymes or the rhythm. The Russian text is printed in the Russian edition of this book. If you can, read the original aloud. Thank you for listening.",
]
P7_RU = [
"Таково «Бородино»: девяносто восемь строк, которые многие российские школьники до сих пор учат наизусть. Каждый русский знает его первые слова: «Скажи-ка, дядя».",
"Это стихотворение не только о славе. Старый солдат гордится, но говорит о погибших, о полковнике, который спит в земле сырой, и о том, как немногие вернулись с поля. Он противопоставляет своё поколение, богатырей, поколению молодого собеседника, и стихотворение кончается той же строфой, какой начался его ответ, словно сказать больше нечего. Позже о сражении рассказал Лев Толстой в романе «Война и мир» (1869), но для многих русских первая картина Бородина именно эта, рассказанная солдатом.",
"Несколько слов об этом издании. Лермонтов писал в рифму, быстрой маршевой строкой, по семь строк в строфе. То, что вы услышали, — прозаический пересказ стихов на английском, сделанный для этого издания искусственным интеллектом. Он сохраняет порядок, образы и голоса, но не может сохранить рифму и ритм. Русский текст напечатан в русском издании этой книги. Если можете, прочтите подлинник вслух. Спасибо, что слушали.",
]
NAMES = {"I": "The Poet and the Poem", "II": "The Battle of 1812", "III": "The Question", "IV": "The Eve", "V": "The Battle", "VI": "The Evening", "VII": "After the Poem"}
POEM = {"III": (0, 1), "IV": (2, 6), "V": (7, 11), "VI": (12, 13)}
ROWS = [("I", "NARRATOR", t) for t in P1_EN] + [("II", "NARRATOR", t) for t in P2_EN] + [
    ("III", "YOUNG", EN[0]),
    ("III", "VETERAN", EN[1]),
    ("IV", "VETERAN", EN[2]), ("IV", "VETERAN", EN[3]), ("IV", "VETERAN", EN[4]), ("IV", "VETERAN", EN[5]), ("IV", "VETERAN", EN[6]),
    ("V", "VETERAN", EN[7]),
    ("V", "VETERAN", "“And he said, flashing his eyes:"),
    ("V", "COLONEL", "‘Lads! Is not Moscow behind us? Let us die before Moscow, as our brothers died!’"),
    ("V", "VETERAN", "And we promised to die, and we kept our oath of loyalty in the battle of Borodino.”"),
    ("V", "VETERAN", EN[9]), ("V", "VETERAN", EN[10]), ("V", "VETERAN", EN[11]),
    ("VI", "VETERAN", EN[12]), ("VI", "VETERAN", EN[13]),
] + [("VII", "NARRATOR", t) for t in P7_EN]
T = {"I": P1_EN, "II": P2_EN}; S = [{"part": "I", "paragraphs": P1_RU, "other_blocks": []}, {"part": "II", "paragraphs": P2_RU, "other_blocks": []}]
for part, (a, b) in POEM.items():
    T[part] = EN[a:b + 1]; S.append({"part": part, "paragraphs": ru[a:b + 1], "other_blocks": []})
T["VII"] = P7_EN; S.append({"part": "VII", "paragraphs": P7_RU, "other_blocks": []})
rows, cnt = [], {}
for n, (part, who, text) in enumerate(ROWS, 1):
    cnt[part] = cnt.get(part, 0) + 1
    rows.append({"id": n, "part": part, "paragraph": cnt[part], "speaker": who, "text": text})
json.dump(T, open("translation_en.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump(S, open("source_clean.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump(rows, open("Borodino_voice_script.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
with open("Borodino_voice_script.md", "w", encoding="utf-8") as f:
    cur = None
    for r in rows:
        if r["part"] != cur: cur = r["part"]; f.write(f"\n## {cur} · {NAMES[cur]}\n\n")
        f.write(f"**{r['speaker']}**: {r['text']}\n\n")
json.dump({"NARRATOR": {"voice": "bm_george", "speed": 0.95, "lang": "en-gb"},
           "YOUNG": {"voice": "bm_daniel", "speed": 1.04, "lang": "en-gb"},
           "VETERAN": {"voice": "bm_fable", "speed": 0.92, "lang": "en-gb"},
           "COLONEL": {"voice": "bm_lewis", "speed": 0.97, "lang": "en-gb"}}, open("voices_kokoro.json", "w"), indent=1)
w = sum(len(r["text"].split()) for r in rows)
print(len(rows), "rows,", w, "English words")
for p in NAMES: print(p, NAMES[p], [r["id"] for r in rows if r["part"] == p][0], sum(len(r["text"].split()) for r in rows if r["part"] == p))
