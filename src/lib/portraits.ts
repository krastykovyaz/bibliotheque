// Composer portraits on Wikimedia Commons, for the link preview of a piece of music (nothing is kept on our server).
const C = 'https://upload.wikimedia.org/wikipedia/commons/';
const T = 'https://thumb.wikimedia.org/wikipedia/commons/thumb/';
export const portraits: Record<string, string> = {
  'Pyotr Tchaikovsky': T + '2/20/Tchaikovsky_by_Reutlinger_%28cropped%29.jpg/960px-Tchaikovsky_by_Reutlinger_%28cropped%29.jpg',
  'Mikhail Glinka': T + '7/79/Michail_Glinka_by_Brullov.jpg/960px-Michail_Glinka_by_Brullov.jpg',
  'Modest Mussorgsky': C + 'd/db/Modest_Musorgskiy%2C_1870.jpg',
  'Nikolai Rimsky-Korsakov': C + '0/02/Rimsky-Korsakov_Serow_crop.png',
  'Alexander Borodin': C + '7/70/Borodin.jpg',
  'Mily Balakirev': C + '1/1c/Milij_Aleksejevi%C4%8D_Balakirev_%28%D0%9C%D0%B8%D0%BB%D0%B8%D0%B9_%D0%90%D0%BB%D0%B5%D0%BA%D1%81%D0%B5%D0%B5%D0%B2%D0%B8%D1%87_%D0%91%D0%B0%D0%BB%D0%B0%CC%81%D0%BA%D0%B8%D1%80%D0%B5%D0%B2%29.jpg',
  'Sergei Rachmaninoff': T + '1/18/Sergei_Rachmaninoff%2C_pianist_%28SAYRE_1608%29_%28restored%29.jpg/960px-Sergei_Rachmaninoff%2C_pianist_%28SAYRE_1608%29_%28restored%29.jpg',
  'Alexander Scriabin': C + '4/44/Scriabin_1909_Cropped.jpg',
  'Alexander Glazunov': C + '3/3d/Glazunov_by_Repin.jpg',
  'Anton Rubinstein': C + '5/57/Rubinstein_repin.jpg',
  'Vasily Kalinnikov': C + '3/39/Kalinnikov_Vassili_Postcard-1910.jpg',
};
