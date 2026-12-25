import React from 'react';
import {registerRoot, Still, AbsoluteFill, Img, staticFile, delayRender, continueRender} from 'remotion';
import QR from './qr.json';

const C = {bg: '#f6e0d8', card: '#fff4ef', text: '#3d2620', muted: '#6e4a40', wood: '#8a5a3c', accent: '#a63d4a'};
const font = (fam, file, range) => new FontFace(fam, `url(${staticFile('fonts/' + file)})`, {weight: '200 900', unicodeRange: range});
const CYR = 'U+0301,U+0400-045F,U+0490-0491,U+04B0-04B1,U+2116', LAT = 'U+0000-00FF,U+2013-2014,U+2018-201E,U+2026';
const wait = delayRender('fonts');
Promise.all([font('T', 'caveat-cyrillic-wght-normal.woff2', CYR), font('T', 'caveat-latin-wght-normal.woff2', LAT), font('B', 'nunito-cyrillic-wght-normal.woff2', CYR), font('B', 'nunito-latin-wght-normal.woff2', LAT)]
  .map((f) => f.load().then((x) => document.fonts.add(x)))).then(() => continueRender(wait));

const T = {
  ru: {title: 'Русская классика', sub: 'бесплатно, в одном месте', list: ['214 книг', '122 картины', '101 запись']},
  en: {title: 'Russian classics', sub: 'free, all in one place', list: ['214 books', '122 paintings', '101 recordings']},
};
const books = ['anna-karenina', 'night-before-christmas', 'the-white-guard', 'the-scarlet-flower'];

const Flyer = ({lang}) => {
  const t = T[lang], q = QR[lang];
  return (
    <AbsoluteFill style={{background: C.bg, color: C.text, fontFamily: 'B', alignItems: 'center'}}>
      <div style={{fontFamily: 'T', fontWeight: 700, fontSize: 66, marginTop: 70, color: C.accent}}>Bibliothèque</div>
      <div style={{fontFamily: 'T', fontWeight: 700, fontSize: 150, lineHeight: 1, marginTop: 10}}>{t.title}</div>
      <div style={{fontWeight: 600, fontSize: 48, color: C.muted, marginTop: 8}}>{t.sub}</div>
      <div style={{display: 'flex', gap: 28, marginTop: 56}}>
        {books.map((b) => <Img key={b} src={staticFile(`${lang === 'en' ? 'covers-en' : 'covers'}/${b}.webp`)} style={{width: 250, borderRadius: 14, boxShadow: '0 12px 28px rgba(61,38,32,.35)'}} />)}
      </div>
      <div style={{width: 1140, height: 16, background: C.wood, marginTop: 6}} />
      <div style={{marginTop: 54, textAlign: 'center', fontWeight: 700, fontSize: 44, lineHeight: 1.7}}>{t.list.map((l) => <div key={l}>{l}</div>)}</div>
      <div style={{position: 'absolute', left: 0, right: 0, bottom: 90, display: 'flex', flexDirection: 'column', alignItems: 'center'}}>
        <div style={{background: '#fff', borderRadius: 36, padding: 26, lineHeight: 0}}>
          <svg width="470" height="470" viewBox={`-2 -2 ${q.n + 4} ${q.n + 4}`} shapeRendering="crispEdges"><path d={q.d} fill="#000" /></svg>
        </div>
        <div style={{fontWeight: 800, fontSize: 46, color: C.accent, marginTop: 34}}>biblio.unilu.space</div>
      </div>
    </AbsoluteFill>
  );
};
registerRoot(() => <>{['ru', 'en'].map((l) => <Still key={l} id={'flyer-' + l} component={Flyer} defaultProps={{lang: l}} width={1240} height={1754} />)}</>);
