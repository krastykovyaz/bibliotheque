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
