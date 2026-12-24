// Hand-picked suggestions for the gift page: who the book is for and what mood. No service or model is called.
export const picks: Record<'child' | 'adult', Record<string, string[]>> = {
  child: {
    warm: ['the-scarlet-flower', 'kashtanka', 'grey-neck', 'white-poodle', 'moroz-ivanovich', 'filipok', 'the-lion-and-the-little-dog', 'wonderful-doctor'],
    funny: ['the-tale-of-the-priest-and-his-workman-balda', 'little-humpbacked-horse', 'the-frog-traveller', 'the-three-bears', 'krylov-fables', 'ushinsky-stories'],
    magic: ['the-tale-of-tsar-saltan', 'dead-princess-and-seven-knights', 'the-black-hen', 'the-sleeping-princess', 'the-girl-snow-maiden', 'ruslan-and-ludmila', 'the-tale-of-the-golden-cockerel'],
  },
  adult: {
    warm: ['wonderful-doctor', 'what-men-live-by', 'childhood', 'the-blind-musician', 'the-student', 'family-happiness'],
    funny: ['the-government-inspector', 'the-nose', 'night-before-christmas', 'the-carriage'],
    love: ['lady-with-the-little-dog', 'first-love', 'asya', 'white-nights', 'the-garnet-bracelet', 'olesya', 'eugene-onegin', 'spring-torrents', 'dark-avenues'],
    adventure: ['the-captains-daughter', 'dubrovsky', 'taras-bulba', 'a-hero-of-our-time', 'hadji-murat', 'the-shot', 'the-cossacks', 'viy'],
    deep: ['the-death-of-ivan-ilyich', 'the-dream-of-a-ridiculous-man', 'ward-no-6', 'notes-from-underground', 'fathers-and-sons', 'the-idiot', 'the-lower-depths'],
  },
};

// The same for a gift of music and of a painting: hand-picked, by who it is for and what mood.
export const musicPicks: Record<'child' | 'adult', Record<string, string[]>> = {
  child: {
    fairy: ['flight-of-the-bumblebee', 'pictures-at-an-exhibition-the-hut-on-hen-s-legs-baba-yaga', 'ruslan-and-lyudmila-overture-abridged-1911', 'night-on-bald-mountain', 'pictures-at-an-exhibition-the-old-castle'],
    calm: ['the-seasons-june-barcarolle', 'in-the-steppes-of-central-asia', 'string-quartet-no-2-iii-nocturne'],
    festive: ['the-seasons-november-troika', 'russian-easter-festival-overture', 'pictures-at-an-exhibition-the-great-gate-of-kiev', 'the-seasons-winter-concert-band'],
  },
  adult: {
    calm: ['the-seasons-june-barcarolle', 'string-quartet-no-2-iii-nocturne', 'piano-concerto-no-2-ii-adagio-sostenuto', 'in-the-steppes-of-central-asia', 'cherubic-hymn-no-7'],
    love: ['romeo-and-juliet-overture-fantasy', 'eugene-onegin-tatyana-s-letter-scene', 'none-but-the-lonely-heart-op-6-no-6', 'string-quartet-no-2-iii-nocturne'],
    festive: ['1812-overture', 'russian-easter-festival-overture', 'pictures-at-an-exhibition-the-great-gate-of-kiev', 'piano-concerto-no-1-i-allegro', 'the-seasons-november-troika'],
    deep: ['symphony-no-6-pathetique-iv-adagio-lamentoso', 'piano-concerto-no-2-i-moderato', 'prelude-in-c-sharp-minor-op-3-no-2-played-by-the-composer', 'boris-godunov-i-have-attained-supreme-power-chaliapin'],
  },
};
export const paintingPicks: Record<'child' | 'adult', Record<string, string[]>> = {
  child: {
    fairy: ['alyonushka', 'bogatyrs', 'the-flying-carpet', 'the-swan-princess', 'sadko', 'the-knight-at-the-crossroads'],
    nature: ['morning-in-a-pine-forest', 'the-rooks-have-returned', 'golden-autumn', 'march', 'a-birch-grove'],
    festive: ['the-capture-of-the-snow-fortress', 'girl-with-peaches', 'troika', 'the-rainbow'],
  },
  adult: {
    nature: ['golden-autumn', 'the-rooks-have-returned', 'evening-bells', 'rye', 'above-eternal-peace', 'spring-high-water'],
    love: ['portrait-of-an-unknown-woman', 'girl-in-the-sunlight', 'lilacs', 'a-boyar-wedding-feast'],
    sea: ['the-ninth-wave', 'the-rainbow', 'the-black-sea', 'among-the-waves', 'pushkin-s-farewell-to-the-sea'],
    history: ['boyarynya-morozova', 'barge-haulers-on-the-volga', 'reply-of-the-zaporozhian-cossacks', 'the-morning-of-the-streltsy-execution', 'the-last-day-of-pompeii'],
  },
};
