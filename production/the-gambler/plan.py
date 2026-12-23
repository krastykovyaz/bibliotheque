#!/usr/bin/env python3
"""Scene plan of The Gambler: (anchor "PART:paragraph" where the scene starts, picture name, description for the artist; the description is given at the picture's first use).
Writes scenes_plan.json (read by build_inputs.py) and art_brief.json (names, descriptions, anchors)."""
import json

PLAN = [
 ("I:1", "01_hotel_arrival", "Alexei Ivanovich arrives with his valise at the grand hotel of the German spa Roulettenburg on a late afternoon: broad hotel front with columns and lit windows, a fountain, a carriage, a porter, the General's party glimpsed on the steps (the General, Marya Filippovna)."),
 ("I:3", "02_general_study", "In the General's hotel study the stout General at a bureau counts out thalers and a little account-book for Alexei, who stands with the two children Misha and Nadya at his side."),
 ("I:9", "03_cavalcade", "A cavalcade on a park road: Mademoiselle Blanche in an open carriage with her mother Madame Cominges, Polina on a horse, Des Grieux and the General riding beside them; Alexei with the children on the verge watching."),
 ("I:12", "04_railway_astley", "Inside a railway carriage in Prussia: tall mute Mr. Astley sitting opposite Alexei, who tries to talk; both look away, a window with passing fields."),
 ("I:13", "05_table_dhote", "The table d'hote dinner in the hotel dining room: long table, the General, Des Grieux, Blanche and her mother, Polina, Mr. Astley, Alexei at the end; waiters in black; chandelier."),
 ("I:15", "06_dinner_outburst", "At dinner Alexei has risen and speaks insolently; the General, Des Grieux and Blanche stare at him in astonishment, Polina looks down, Astley watches coolly."),
 ("I:22", "07_abbe_cardinal", "The anecdote of the little abbé: a French railway-carriage salon scene, a small fussy abbé in black with a lamp, a cardinal's red hat visible through a door, Alexei (as a young man) facing him with arms folded."),
 ("I:30", "08_park_walk_polina", "Alexei and Polina walking together in the spa park on a sunny afternoon, a path with chestnuts and benches; she is proud and tense, he talks and gestures."),
 ("I:61", "09_schlangenberg_cliff", "The Schlangenberg lookout: Polina and Alexei beside a railing on a rocky height over a valley with a village; Alexei leaning towards the edge, Polina watching."),
 ("I:70", "10_kursaal_exterior", "The Kursaal at evening: white classical gaming house with columns and gas lamps lit, a flight of steps, elegant crowds going in, a coach at the door."),
 ("II:1", "11_hall_first_look", "Alexei enters the gaming hall: big salon, chandeliers, crowds around the tables, he stands at the edge watching with a gold coin in his hand."),
 ("II:2", "12_roulette_wheel_croupier", "A close picture of the roulette table: the wheel with the ball, the croupier with his rake, the green cloth with stakes, gold coins, hands of the players."),
 ("II:4", "13_rabble_players", "The Russian rabble at the table: an old woman with a lorgnette, a shabby gentleman, a red-faced fat man and a lady in a plumed hat, all greedy, all leaning over their stakes."),
 ("II:5", "14_first_stakes", "Alexei stakes his first coins: a hand with gold on the cloth, the croupier calling, Alexei tense behind an older seated gambler, a pile of notes."),
 ("II:6", "15_supper_polina", "In the hotel dining room after supper: Polina and Alexei at a small table apart, candles, she is cool and demanding, he is flushed."),
 ("III:1", "16_hotel_terrace", "Evening on the hotel terrace under lamps: the General's party sits at tables, Polina turned away from Alexei, who stands apart with the children."),
 ("III:3", "17_telegram_talk", "At a table in the salon the General, Des Grieux and Blanche's mother talk eagerly over a telegram paper (about Babushka's health); Alexei listens from the doorway."),
 ("III:4", "18_blanche_carriage", "Mademoiselle Blanche in a magnificent open carriage with her mother and the little prince, passing in front of the hotel, Blanche in crimson with a feathered hat and a parasol; Des Grieux riding beside."),
 ("III:6", "19_astley_bench", "Mr. Astley and Alexei on a park bench in the evening; Astley says little, looks at Polina walking far away."),
 ("IV:1", "20_kursaal_loss", "Alexei at the roulette table after losing: his pockets turned out, a croupier sweeping gold with the rake, he stares blankly."),
 ("IV:2", "21_dinner_telegram", "Dinner at the table d'hote the next day: the General fussily noticing Alexei, Blanche laughing, Des Grieux smug, Polina silent."),
 ("IV:8", "22_german_debate", "Alexei standing and speaking at table to the Frenchman Des Grieux and the General about Germans and Russians; Blanche's mother knitting, Astley listening."),
 ("IV:20", "23_german_farm", "Alexei's story of the German Herr Vater: a neat German farmstead, an industrious grey-haired father in a nightcap and breeches and a boy working; fields, a barn, cows."),
 ("V:1", "24_park_lake_polina", "Polina and Alexei at the edge of a small park lake with swans, evening light; she asks him questions, he is excited."),
 ("V:14", "25_polina_close_talk", "Close two-figure scene on a path: Polina cold and straight, Alexei speaking passionately to her, golden evening light, chestnut trunks behind."),
 ("V:30", "26_slave_bench", "On a bench in front of the children's playing place: Polina sitting stiffly, Alexei kneeling-forward with his hat in hand, intense; the children play in the distance."),
 ("V:45", "27_polina_angry", "Polina angry, standing, her fingers clenched, Alexei before her with his hands open; a big tree behind."),
 ("V:66", "28_polina_points_baroness", "Polina points with her parasol toward a stout baroness walking in the park; Alexei beside her, amazed."),
 ("V:72", "29_baroness_promenade", "Baroness Wurmerhelm and Baron Wurmerhelm walking along a park avenue (the baroness with a huge silk dress, the baron stout and red with a stick), other promenaders; Polina and Alexei on a bench in the foreground laughing."),
 ("VI:1", "30_alexei_alone_thinking", "Alexei alone at his window in the hotel room late at night, the lamp lit, writing, a pale face, rain on the glass."),
 ("VI:4", "31_bow_to_baroness", "In the avenue Alexei in the middle of the path takes off his hat and bows low with a smile to the baron and baroness who stand astonished; the baroness lifts her skirts; passers-by stop."),
 ("VI:15", "32_jawohl", "Alexei shouting 'Jawohl' with both hands open at the baron who brandishes his stick; the baroness has turned to flee; park public turn to look."),
 ("VI:24", "33_general_suite", "The General's hotel suite: a big salon with sofa, the General standing furious, Des Grieux at the window, Alexei at the door; Blanche's lorgnette on a table."),
 ("VI:35", "34_general_scolds", "The General, red-faced, lectures Alexei, who stands calm; Des Grieux leans on the table with an ironic smile."),
 ("VI:45", "35_general_pleads", "The General seizes Alexei's hands pleading; Alexei looks down calmly."),
 ("VI:49", "36_nanny_news", "In the hotel corridor the old nanny in a shawl whispers news to Alexei, who has a dumbstruck face; a maid carries a tray."),
 ("VII:1", "37_alexei_room_morning", "Alexei's small fourth-floor hotel room in the morning: bed unmade, a washstand, trunk and papers, Alexei dressing with the window open."),
 ("VII:3", "38_desgrieux_visit", "Des Grieux comes into Alexei's room, hat in hand, ironic polite; Alexei is sitting on the bed's edge."),
 ("VII:10", "39_desgrieux_lolling", "Des Grieux lolling back in the armchair, head tilted, listening condescendingly; Alexei before him on his feet explains."),
 ("VII:26", "40_desgrieux_threat", "Des Grieux, standing, threatens with a stern haughty face and pointing finger; Alexei rises and takes his hat."),
 ("VII:34", "41_polina_note", "Alexei reading Polina's note in the hotel room, lips white; the paper trembles in his hand; Des Grieux waits near the door."),
 ("VIII:1", "42_promenade_astley", "The promenade, the chestnut avenue by the Kursaal: Alexei meets Mr. Astley in a straw hat; people strolling; a band stand far away."),
 ("VIII:8", "43_cafe_coffee", "In a café at a small table Astley and Alexei with coffee and cigarette, Astley listening motionless; waiter near."),
 ("VIII:21", "44_astley_eyes", "Close shot: Alexei staring hard at Astley, who sits impassive; two cups on the table."),
 ("VIII:33", "45_blanche_story", "A memory drawn: Mademoiselle Blanche two years ago with a little Italian prince in a carriage in front of the hotel, a historical-looking crest on the carriage door; Astley (not seen)."),
 ("VIII:55", "46_cry_from_hotel", "Street in front of the hotel: Astley and Alexei look up; at a hotel window women wave and shout; a big carriage with trunks has stopped."),
 ("IX:1", "47_porch_babushka_chair", "Babushka (Antonida Vasilyevna) arrives: carried up the broad hotel porch steps in her wheeled chair by four porters, with Potapych and Marfa following, trunks and bags, a crowd of astonished guests."),
 ("IX:9", "48_babushka_orders", "Babushka in her chair in the hotel hall giving orders to the head waiter and to Potapych, her stick pointing; Marfa with bundles."),
 ("IX:18", "49_staircase_procession", "The procession up the wide hotel staircase: Alexei in front, Babushka carried in her chair, Potapych and Marfa behind, servants peeping over the balustrade."),
 ("IX:22", "50_babushka_enters_suite", "Babushka is carried into the General's salon: the General, Des Grieux, Blanche and her mother frozen in shock, Polina with a faint smile, Alexei at the door."),
 ("IX:36", "51_blanche_curtsy", "Blanche curtsies sweetly before Babushka, the General fluttering; Babushka looks her over with her stick raised."),
 ("IX:43", "52_babushka_questions", "Babushka at the centre of the room asking questions loudly; the General abashed, Des Grieux mouth open, Polina and Astley (just entered) at the side."),
 ("IX:63", "53_babushka_astley", "Babushka pointing at Mr. Astley and asking Polina to translate; Astley bows stiffly."),
 ("IX:70", "54_babushka_polina", "Babushka takes Polina's hand and approves of her; Polina softens."),
 ("X:1", "55_rooms_inspection", "Babushka carried through a magnificent hotel apartment (four rooms, a painting of a classical subject, a bath); the elderly head waiter bows, Babushka scowls."),
 ("X:21", "56_babushka_scolds_general", "Babushka scolding the General in her chair, her stick waving, 'milksop'; the General cringes, Alexei hides a smile."),
 ("X:28", "57_babushka_wants_roulette", "Babushka in her chair in her new apartment demanding to be taken to the roulette at once; Marfa fussing, the General pleading, Potapych in the corner."),
 ("X:42", "58_chair_avenue_procession", "Babushka in her chair is carried along the chestnut avenue to the Kursaal: porters, Potapych and Marfa at her sides, the General, Des Grieux and Blanche following in confusion; passers-by turn their heads."),
 ("X:43", "59_kursaal_triumph", "Babushka carried up the Kursaal steps; porters and footmen bow; the doorman salutes."),
 ("X:44", "60_babushka_hall_gaze", "Babushka in her chair in the gaming hall, glaring around with wild curiosity at the tables and the crowds; Alexei by her side."),
 ("X:46", "61_babushka_examines_players", "Babushka examining the players at the table, asking sharp questions; the croupiers politely wait; a lady in plumes smirks."),
 ("X:55", "62_zero_explained", "Alexei explains zero to Babushka at the table, pointing at the green zero on the cloth; Babushka scowls."),
 ("X:61", "63_potapych_stakes", "Potapych staking a friedrich d'or with a trembling hand at Babushka's order; Babushka leans forward gripping her stick."),
 ("X:70", "64_zero_comes_up", "The ball in the zero pocket: the croupier calls, Babushka's face triumphant, Alexei amazed, the coins being pushed to her."),
 ("X:77", "65_babushka_wins_big", "Babushka at the table winning enormous piles of gold on zero again and again; croupiers counting out rouleaux of gold; the crowd packing round."),
 ("X:90", "66_settled_with_attention", "The bank settles with Babushka specially: a bank official hands her notes and rouleaux; the crowd watches in awe."),
 ("XI:1", "67_babushka_beaming", "Babushka's chair rolls away from the table; the General, Des Grieux, Blanche pushing through the crowd with congratulations; Babushka beaming, lifting a purse."),
 ("XI:10", "68_porters_tipped", "Babushka tips the porters with gold; a ragged Frenchman begs; Blanche curtsies for a coin; Babushka handing gold with a wave."),
 ("XI:28", "69_wooden_leg_old_man", "On the avenue the old grey-haired man with a wooden leg in a long blue coat takes Babushka's coin; she is carried on."),
 ("XI:38", "70_babushka_dinner_marfa", "Babushka at dinner in her apartment; Marfa chatters and trembles, Potapych behind the chair; gold on the cloth."),
 ("XI:41", "71_alexei_staircase_thoughts", "Alexei alone on the grand staircase going up, thinking, the hotel quiet; a long flight of red carpeted stairs."),
 ("XI:43", "72_polina_letter", "On the third-floor corridor Polina gives Alexei a sealed letter with a worried frown; a lamp on the wall."),
 ("XI:50", "73_astley_search", "Alexei running through the park with the letter looking for Astley at the English hotel door; dusk."),
 ("XI:52", "74_conclave_study", "The conclave in the General's study: the General, Des Grieux, Blanche and her mother crowded together talking at Alexei, who stands at the door; the General pleads."),
 ("XI:67", "75_blanche_pleads", "Blanche seizes both of Alexei's hands with a bewitching smile; the General wrings his hands."),
 ("XII:1", "76_babushka_second_day", "Babushka's chair on the avenue next day to the Kursaal; Babushka impatient, her stick tapping; Alexei trudging beside Potapych."),
 ("XII:3", "77_cleared_for_babushka", "At the Kursaal a place is cleared for Babushka at the roulette table; croupiers rise; a crowd of onlookers."),
 ("XII:13", "78_red_lost", "Babushka stakes on red and loses; the croupier rakes in the gold; Alexei and Potapych look sick; Babushka's mouth open."),
 ("XII:22", "79_four_thousand_on_red", "Babushka thrusts her wallet at Alexei and orders another four thousand gulden on red; the crowd gasps; the ball spins."),
 ("XII:31", "80_calm_of_fury", "Babushka calm with fury, her face grey; Alexei and Potapych carrying her chair out between staring people."),
 ("XII:40", "81_avenue_meeting_company", "On the avenue the carried Babushka meets the General, Des Grieux, Blanche, her mother and the prince; they bow and mumble; Babushka swings her stick."),
 ("XII:53", "82_bank_office", "A banker's office with a counter and a bored clerk; Babushka in her chair outside the door; Alexei counting banknotes inside."),
 ("XII:64", "83_babushka_impatient_play", "Babushka at the roulette table jostling Alexei, impatient, putting stake after stake of gold; the croupiers wait."),
 ("XII:66", "84_desgrieux_darts_up", "Des Grieux darts up to Babushka's chair with honeyed words and a bow; Blanche and her mother watch from behind."),
 ("XII:75", "85_babushka_scolds_desgrieux", "Babushka scolding Des Grieux with her stick raised; he shrugs, offended; the crowd laughs."),
 ("XII:90", "86_babushka_lost_all", "Babushka in her chair with empty hands, a glass of water, Potapych beside her; gold spills on the green cloth behind."),
 ("XII:91", "87_family_at_babushka", "Babushka's hotel salon: the General on his knees almost, Des Grieux, Blanche, her mother and Polina, Babushka in the middle shouting; Marfa blocking the door."),
 ("XII:98", "88_babushka_polina_talk", "Babushka and Polina alone: Babushka in her chair pointing a finger, Polina standing straight with her hands clasped; lamp light."),
 ("XII:115", "89_alexei_lying_room", "Alexei lying on his bed in his room staring at the ceiling, night, a candle; half an hour on his back."),
 ("XII:134", "90_potapych_report", "Late at night Potapych reports to Alexei in the corridor outside Babushka's door: the old man, in his coat, hands raised, talking."),
 ("XIII:1", "91_alexei_writes", "Alexei at his table writing in a notebook by candlelight, a month later: stacks of papers, a pen, a clock, exhausted face."),
 ("XIII:5", "92_babushka_loses_all", "Babushka at the Kursaal gambling all day: she sits grey and furious, Potapych standing guard, little Poles pressing around her."),
 ("XIII:7", "93_poles_babushka", "Little Polish gamblers in shabby coats crowd round Babushka's chair at the table and steal a coin from the cloth; Babushka catches one by the hair."),
 ("XIII:9", "94_general_blanche_prince", "On the Kursaal steps the General runs after Blanche, who walks away on the little prince's arm; Madame Cominges does not recognise him."),
 ("XIII:10", "95_astley_morning_search", "Alexei searches for Astley: through the park to the English hotel; Astley's trunk and bags in the hall."),
 ("XIII:18", "96_polina_park_children", "Polina walks with the children and the nanny in the park, thoughtful, Alexei watching from a bench far away."),
 ("XIII:23", "97_alexei_writes_polina", "Alexei writing a note to Polina at his table; the corridor footman waits at the door."),
 ("XIII:26", "98_general_study_madness", "The General in his study dressed to go out, hat and stick on the sofa, waving his arms, tearful and mad; Alexei sits confounded."),
 ("XIII:40", "99_babushka_summons", "Babushka in her room tidy and grave, bags packed, saying farewell; Astley bowing; Potapych and Marfa with parcels; Alexei at the door."),
 ("XIII:44", "100_station_babushka", "At the railway station: Alexei seats Babushka in a family carriage; Potapych and Marfa bustle, a conductor's whistle, steam."),
 ("XIV:1", "101_desgrieux_letter", "Polina holds out Des Grieux's letter to Alexei, face white; hotel room at night, one lamp."),
 ("XIV:10", "102_polina_asks_money", "Polina and Alexei in his room: she sits at the table, he stands before her, desperate; the lamp between them."),
 ("XIV:22", "103_polina_asks_astley", "Polina looks into Alexei's face: 'do you want me to leave you for the Englishman?'; two figures in a dark room, one lit window."),
 ("XIV:28", "104_alexei_night_resolve", "Alexei standing at his window at night, a hand on his chin, deciding; the Kursaal lights in the distance."),
 ("XIV:29", "105_kursaal_night", "Alexei hurrying along the dark avenue to the Kursaal at night, its lit windows glowing; a few late gamblers."),
 ("XIV:33", "106_gold_rolls", "At the table: three rolls of fifty friedrichs d'or and ten gold coins counted out to Alexei; the croupier calls, a crowd round."),
 ("XIV:41", "107_whispering_jew", "A Frankfurt money-lender whispers in Alexei's ear to go away; a Jewish gambler with side-curls at his left shoulder; Alexei staring at the wheel."),
 ("XIV:44", "108_trente_et_quarante", "The trente et quarante table: aristocrats in evening dress, cards laid in rows, a bank in the middle; Alexei staking a heap of gold."),
 ("XIV:48", "109_hundred_thousand", "Alexei with a heap of notes and gold, pushing it into his pockets at the closing hour, hands trembling, croupiers rising."),
 ("XIV:50", "110_dark_avenue_run", "Alexei running through the dark avenue with a bag of money, black trees, one lamp far off."),
 ("XV:1", "111_polina_on_sofa", "Polina sitting on Alexei's sofa in a candlelit room as he bursts in and throws a heap of banknotes and gold on the floor."),
 ("XV:13", "112_offer_my_life", "Polina and Alexei close, he kneels offering his life; the money lies in heaps on the table."),
 ("XV:19", "113_polina_hysterics", "Polina in hysterics, laughing and weeping, Alexei holding her; lamp light and shadows."),
 ("XV:24", "114_going_away", "Polina and Alexei embracing, planning to go away; dawn at the window."),
 ("XV:26", "115_morning_money_thrown", "Morning: Polina hurls the fifty thousand francs at Alexei and runs out; banknotes flying through the room, sun in the window."),
 ("XV:38", "116_hotel_rumour", "The hotel hall in the morning: the porter, the head waiter and maids whispering about the story, Alexei passing with his head down."),
 ("XV:39", "117_astley_study", "Mr. Astley's room at the English hotel: he sits tall and tense with a letter and a trunk; Alexei before him; morning."),
 ("XV:64", "118_blanche_door", "A door opens by the General's lodgings: Mademoiselle Blanche in a night-gown calling to Alexei; a servant."),
 ("XV:71", "119_blanche_in_bed", "Blanche lolling under a pink satin quilt in her room, stretching out a little foot to Alexei, who is putting her stocking on; Madame Cominges at the door."),
 ("XV:89", "120_train_family_carriage", "A railway family carriage: Alexei, Blanche and her mother sitting together, Blanche laughing, Alexei stiff; trunks overhead; window with countryside."),
 ("XVI:1", "121_paris_apartment", "Blanche's new Paris apartment: opulent salon, sofa, carpets, Blanche arranging flowers, Alexei lying bored on the couch."),
 ("XVI:2", "122_paris_party", "A Paris party given by Blanche: guests in fashionable tailcoats and gowns, champagne; Alexei sprawled drunk at the back."),
 ("XVI:4", "123_blanche_bored", "Alexei pushing Blanche away saying 'I'm bored'; she laughs; a room in the Paris apartment."),
 ("XVI:22", "124_general_arrives_paris", "The General arrives at the Paris apartment in a cab, with an enormous bouquet, wet-eyed; Blanche and Alexei greeting him at the door."),
 ("XVI:24", "125_walking_general_paris", "Alexei walks the General on a Paris boulevard as a lackey walks a lapdog; the General with a hat and cane, shop windows, gas lamps."),
 ("XVI:30", "126_wedding", "The quiet family wedding in a Paris town hall: Blanche in white, the General in a frock coat with all his medals, Madame Cominges and Albert as witnesses."),
 ("XVI:33", "127_blanche_farewell", "Blanche tearfully saying goodbye to Alexei on the station platform, handkerchief to her eyes."),
 ("XVII:1", "128_homburg_street", "Alexei, years later, thin and shabby, walking in a Homburg street at dusk with the lights of the Kursaal ahead."),
 ("XVII:2", "129_baden_valet", "Alexei as a valet in Baden, carrying the councillor Hintze's coat and bags down a hotel staircase, a young frivolous gentleman ahead."),
 ("XVII:3", "130_baden_roulette_night", "In Baden Alexei at the roulette table with seventy gulden, his heart pounding, the croupier calling; a magnificent hall with ladies."),
 ("XVII:5", "131_homburg_small_stakes", "Alexei playing the smallest stakes in the Homburg Kursaal, thin and shabby, with a few silver coins; a croupier."),
 ("XVII:6", "132_astley_meets_alexei", "Mr. Astley meets Alexei in the Homburg park under the trees: tall Astley in a black frock coat, Alexei shabby; autumn leaves."),
 ("XVII:21", "133_you_have_turned_wooden", "Astley and Alexei on a bench; Astley severe, Alexei turned away in vexation; autumn park."),
 ("XVII:36", "134_polina_in_switzerland", "A memory/vision: Polina by a Swiss lake with mountains, in a plain dress, thoughtful, a letter in her hand."),
 ("XVII:41", "135_astley_reveals", "Astley, trembling with emotion and flashing eyes, tells Alexei that Polina sent him; Alexei in tears at his feet."),
 ("XVII:45", "136_ten_louis", "Astley presses ten louis d'or into Alexei's hand ('Ta-ake them!'); Alexei looks at the gold, defeated; a gas lamp."),
 ("XVII:49", "137_homburg_last_night", "Alexei alone hurrying to the Kursaal at night, the lights ahead, the ten louis in his pocket; 'tomorrow everything will end'."),
]

REMOVE = {"05_table_dhote", "13_rabble_players", "36_nanny_news", "42_promenade_astley", "46_cry_from_hotel", "48_babushka_orders", "53_babushka_astley", "59_kursaal_triumph",
          "62_zero_explained", "69_wooden_leg_old_man", "70_babushka_dinner_marfa", "72_polina_letter", "73_astley_search", "76_babushka_second_day", "79_four_thousand_on_red",
          "80_calm_of_fury", "83_babushka_impatient_play", "86_babushka_lost_all", "97_alexei_writes_polina", "103_polina_asks_astley", "104_alexei_night_resolve",
          "107_whispering_jew", "109_hundred_thousand", "112_offer_my_life", "118_blanche_door", "136_ten_louis"}
# a picture used again later in the story (same place): (anchor, existing picture name)
REUSE = [("V:51", "25_polina_close_talk"), ("V:58", "26_slave_bench"), ("VI:39", "33_general_suite"), ("VIII:37", "43_cafe_coffee"), ("VIII:41", "44_astley_eyes"),
         ("VII:15", "38_desgrieux_visit"), 
         
         ]
_rm = {n for n in REMOVE}
_names = {n for _, n, _ in PLAN}
assert _rm <= _names, _rm - _names
PLAN = [p for p in PLAN if p[1] not in _rm] + [(a, n, "") for a, n in REUSE]
_order = {}
for a, n, d in PLAN:
    pass


def _key(a):
    part, par = a.split(":")
    return (["I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X", "XI", "XII", "XIII", "XIV", "XV", "XVI", "XVII"].index(part), int(par))


PLAN.sort(key=lambda p: _key(p[0]))

if __name__ == "__main__":
    plan = {a: n for a, n, _ in PLAN}
    assert len(plan) == len(PLAN)
    json.dump(plan, open("scenes_plan.json", "w"), indent=1, ensure_ascii=False)
    brief = {}
    DESC = {n: d for a, n, d in PLAN if d}
    for a, n, d in PLAN:
        brief.setdefault(n, {"anchors": [], "desc": DESC[n]})["anchors"].append(a)
    json.dump(brief, open("art_brief.json", "w"), indent=1, ensure_ascii=False)
    print(len(PLAN), "scenes", len(brief), "pictures")
