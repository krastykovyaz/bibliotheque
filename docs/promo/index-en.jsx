import React from 'react';
import {registerRoot, Composition, AbsoluteFill, Sequence, Img, Audio, staticFile, useCurrentFrame, useVideoConfig, interpolate, spring, delayRender, continueRender} from 'remotion';

const C = {bg: '#f6e0d8', card: '#fff4ef', text: '#3d2620', muted: '#6e4a40', wood: '#8a5a3c', accent: '#a63d4a'};
const font = (fam, file, range) => new FontFace(fam, `url(${staticFile('fonts/' + file)})`, {weight: '200 900', unicodeRange: range});
const CYR = 'U+0301,U+0400-045F,U+0490-0491,U+04B0-04B1,U+2116', LAT = 'U+0000-00FF,U+2013-2014,U+2018-201E,U+2026';
const wait = delayRender('fonts');
Promise.all([font('T', 'caveat-cyrillic-wght-normal.woff2', CYR), font('T', 'caveat-latin-wght-normal.woff2', LAT), font('B', 'nunito-cyrillic-wght-normal.woff2', CYR), font('B', 'nunito-latin-wght-normal.woff2', LAT)]
  .map((f) => f.load().then((x) => document.fonts.add(x)))).then(() => continueRender(wait));

const clamp = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'};
const rise = (frame, fps, delay = 0) => spring({frame: frame - delay, fps, config: {damping: 16}});

const Scene = ({len, children}) => {
  const f = useCurrentFrame();
  return <AbsoluteFill style={{opacity: interpolate(f, [0, 8, len - 8, len], [0, 1, 1, 0], clamp), background: C.bg, color: C.text}}>{children}</AbsoluteFill>;
};
const Title = ({big, small, top = 150, delay = 0}) => {
  const f = useCurrentFrame(), {fps} = useVideoConfig(), a = rise(f, fps, delay);
  return (
    <div style={{position: 'absolute', top, left: 60, right: 60, textAlign: 'center', opacity: a, transform: `translateY(${(1 - a) * 60}px)`}}>
      <div style={{fontFamily: 'T', fontWeight: 700, fontSize: 130, lineHeight: 1.02}}>{big}</div>
      {small && <div style={{fontFamily: 'B', fontWeight: 600, fontSize: 50, color: C.muted, marginTop: 22}}>{small}</div>}
    </div>
  );
};
// the row of book spines from the site's header
const Shelf = ({y}) => {
  const f = useCurrentFrame(), {fps} = useVideoConfig();
  const colours = ['#8a2f36', '#2f4a68', '#8a5a12', '#2f5d45', '#3d3153', '#a63d4a'];
  return (
    <div style={{position: 'absolute', left: 0, right: 0, top: y, height: 260}}>
      {Array.from({length: 24}, (_, i) => {
        const a = rise(f, fps, i * 1.2), h = 150 + ((i * 53) % 100);
        return <div key={i} style={{position: 'absolute', left: 12 + i * 44, bottom: 0, width: 38, height: h * a, background: colours[i % 6], borderRadius: 5}} />;
      })}
      <div style={{position: 'absolute', left: 0, right: 0, bottom: -18, height: 18, background: C.wood}} />
    </div>
  );
};

const books = ['anna-karenina', 'the-overcoat', 'dead-souls', 'crime-and-punishment', 'the-captains-daughter', 'night-before-christmas', 'petersburg', 'the-white-guard', 'the-twelve-chairs', 'kashtanka', 'the-scarlet-flower', 'how-much-land'];
const Books = () => {
  const f = useCurrentFrame(), {fps} = useVideoConfig();
  return (
    <>
      <Title big="214 books" small="in English and Russian" />
      <div style={{position: 'absolute', top: 540, left: 60, width: 960, height: 1380, overflow: 'hidden'}}>
        <div style={{transform: `translateY(${-interpolate(f, [30, 130], [0, 420], clamp)}px)`, display: 'grid', gridTemplateColumns: '1fr 1fr 1fr', gap: 30}}>
          {books.map((b, i) => {
            const a = rise(f, fps, 6 + i * 3);
            return <Img key={b} src={staticFile(`covers-en/${b}.webp`)} style={{width: '100%', height: 'auto', borderRadius: 14, boxShadow: '0 12px 28px rgba(61,38,32,.35)', transform: `scale(${a})`}} />;
          })}
        </div>
      </div>
    </>
  );
};

const names = [['The Ninth Wave', 'Aivazovsky'], ['Morning in a Pine Forest', 'Shishkin'], ['Bogatyrs', 'Vasnetsov'], ['Shrovetide', 'Kustodiev'], ['Portrait of an Unknown Woman', 'Kramskoi'], ['Girl with Peaches', 'Serov']];
const Paintings = () => {
  const f = useCurrentFrame(), each = 26, i = Math.min(5, Math.floor(f / each)), t = f - i * each;
  return (
    <AbsoluteFill style={{background: '#22140f'}}>
      <Img src={staticFile(`paint/${i}.jpg`)} style={{position: 'absolute', width: '100%', height: '100%', objectFit: 'cover', filter: 'blur(34px) brightness(.55)', transform: 'scale(1.15)'}} />
      <div style={{position: 'absolute', top: 560, left: 40, width: 1000, height: 860, display: 'flex', alignItems: 'center', justifyContent: 'center'}}>
        <Img src={staticFile(`paint/${i}.jpg`)} style={{maxWidth: '100%', maxHeight: '100%', border: `14px solid ${C.card}`, boxShadow: '0 30px 60px rgba(0,0,0,.55)', transform: `scale(${1 + t * 0.0022})`}} />
      </div>
      <div style={{position: 'absolute', top: 1480, left: 0, right: 0, textAlign: 'center', fontFamily: 'B', color: C.card}}>
        <div style={{fontSize: 54, fontWeight: 800}}>{names[i][0]}</div>
        <div style={{fontSize: 42, opacity: 0.8}}>{names[i][1]}</div>
      </div>
      <div style={{position: 'absolute', top: 150, left: 60, right: 60, textAlign: 'center', color: C.card}}>
        <div style={{fontFamily: 'T', fontWeight: 700, fontSize: 130}}>122 paintings</div>
        <div style={{fontFamily: 'B', fontWeight: 600, fontSize: 50}}>each with its story</div>
      </div>
    </AbsoluteFill>
  );
};

const Record = ({size, colour, label}) => {
  const f = useCurrentFrame();
  return (
    <div style={{width: size, height: size, borderRadius: '50%', background: 'repeating-radial-gradient(circle, #191312 0 7px, #2b2321 7px 9px)', display: 'flex', alignItems: 'center', justifyContent: 'center', transform: `rotate(${f * 4}deg)`, boxShadow: '0 24px 50px rgba(61,38,32,.4)'}}>
      <div style={{width: size * 0.42, height: size * 0.42, borderRadius: '50%', background: colour, color: C.card, display: 'flex', alignItems: 'center', justifyContent: 'center', fontFamily: 'B', fontWeight: 800, fontSize: size * 0.05}}>{label}</div>
    </div>
  );
};
const Music = () => (
  <>
    <Title big="101 recordings" small="Russian classical music" />
    <div style={{position: 'absolute', top: 620, left: 140}}><Record size={800} colour="#2f4a68" label="Tchaikovsky" /></div>
    <div style={{position: 'absolute', top: 1520, left: 0, right: 0, display: 'flex', gap: 14, justifyContent: 'center'}}>
      {['Glinka', 'Mussorgsky', 'Borodin', 'Rachmaninoff'].map((n) => <div key={n} style={{fontFamily: 'B', fontWeight: 700, fontSize: 36, background: C.card, padding: '18px 24px', borderRadius: 50}}>{n}</div>)}
    </div>
  </>
);
const Gift = () => {
  const f = useCurrentFrame(), {fps} = useVideoConfig(), a = rise(f, fps, 10);
  return (
    <>
      <Title big="Give a gift" small="a book, a painting or music, with your own words" />
      <Img src={staticFile('booka.webp')} style={{position: 'absolute', left: 190, top: 720, width: 700, transform: `scale(${a}) rotate(${Math.sin(f / 7) * 3}deg)`, transformOrigin: '50% 100%'}} />
    </>
  );
};
const End = () => {
  const f = useCurrentFrame(), {fps} = useVideoConfig(), a = rise(f, fps, 18);
  return (
    <>
      <Title big="Bibliothèque" small="Russian classics to read, hear and give" top={430} />
      <Shelf y={900} />
      <div style={{position: 'absolute', top: 1340, left: 0, right: 0, display: 'flex', justifyContent: 'center', transform: `scale(${a})`}}>
        <div style={{background: C.accent, color: C.card, fontFamily: 'B', fontWeight: 800, fontSize: 60, padding: '34px 56px', borderRadius: 80}}>biblio.unilu.space</div>
      </div>
    </>
  );
};
const Intro = () => (
  <>
    <Title big="Russian classics" small="free, all in one place" top={520} />
    <Shelf y={1100} />
  </>
);

const PLAN = [[Intro, 100], [Books, 150], [Paintings, 164], [Music, 110], [Gift, 100], [End, 126]];
const TOTAL = PLAN.reduce((s, [, n]) => s + n, 0);
const Film = () => {
  let from = 0;
  return (
    <AbsoluteFill style={{background: C.bg}}>
      {PLAN.map(([S, n], i) => {
        const el = <Sequence key={i} from={from} durationInFrames={n}><Scene len={n}><S /></Scene></Sequence>;
        from += n;
        return el;
      })}
      <Audio src={staticFile('music.mp3')} volume={(f) => interpolate(f, [0, 15, TOTAL - 45, TOTAL], [0, 0.9, 0.9, 0], clamp)} />
      <div style={{position: 'absolute', bottom: 26, left: 0, right: 0, textAlign: 'center', fontFamily: 'B', fontSize: 22, color: C.muted, opacity: from ? 0.0 : 0}} />
      <Sequence from={TOTAL - 126}>
        <div style={{position: 'absolute', bottom: 60, left: 60, right: 60, textAlign: 'center', fontFamily: 'B', fontSize: 25, color: C.muted}}>Music: P. I. Tchaikovsky, Trepak. Conducted by Philip Milman, CC BY 3.0, Wikimedia Commons</div>
      </Sequence>
    </AbsoluteFill>
  );
};
registerRoot(() => <Composition id="Promo" component={Film} durationInFrames={TOTAL} fps={30} width={1080} height={1920} />);
