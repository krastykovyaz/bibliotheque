import React from 'react';
import {registerRoot, Still, AbsoluteFill, Img, staticFile, delayRender, continueRender} from 'remotion';

const C = {bg: '#f6e0d8', card: '#fff4ef', text: '#3d2620', muted: '#6e4a40', wood: '#8a5a3c', accent: '#a63d4a'};
const font = (fam, file, range) => new FontFace(fam, `url(${staticFile('fonts/' + file)})`, {weight: '200 900', unicodeRange: range});
const CYR = 'U+0301,U+0400-045F,U+0490-0491,U+04B0-04B1,U+2116', LAT = 'U+0000-00FF,U+2013-2014,U+2018-201E,U+2026';
const wait = delayRender('fonts');
Promise.all([font('T', 'caveat-cyrillic-wght-normal.woff2', CYR), font('T', 'caveat-latin-wght-normal.woff2', LAT), font('B', 'nunito-cyrillic-wght-normal.woff2', CYR), font('B', 'nunito-latin-wght-normal.woff2', LAT)]
  .map((f) => f.load().then((x) => document.fonts.add(x)))).then(() => continueRender(wait));

import QR from './qrvk.json';
const books = ['anna-karenina', 'night-before-christmas', 'the-white-guard', 'the-scarlet-flower'];
const GOLD = '#f2c879', CREAM = '#fdf0dc', SOFT = '#e9cbb0';
const rnd = (i, k) => { const x = Math.sin(i * 127.1 + k * 311.7) * 43758.5453; return x - Math.floor(x); };
const Snow = () => (
  <svg width="1080" height="1080" style={{position: 'absolute', inset: 0}}>
    {Array.from({length: 150}, (_, i) => (Math.abs(rnd(i, 1) * 1080 - 540) < 135 && rnd(i, 2) * 1080 > 720) ? null : <circle key={i} cx={rnd(i, 1) * 1080} cy={rnd(i, 2) * 1080} r={1.2 + rnd(i, 3) * 3.2} fill="#fff" opacity={0.18 + rnd(i, 4) * 0.42} />)}
  </svg>
);
// a string of warm lights across the top
const Lights = () => (
  <svg width="1080" height="110" style={{position: 'absolute', top: 0, left: 0}}>
    <path d="M-20 6 Q 135 88 270 14 Q 405 88 540 14 Q 675 88 810 14 Q 945 88 1100 6" fill="none" stroke="#2c1a12" strokeWidth="3" />
    {Array.from({length: 4}, (_, k) => [0.2, 0.4, 0.6, 0.8].map((t) => {
      const x0 = k * 270, x = x0 + 270 * t, y = 14 + 4 * 37 * t * (1 - t) + 12;
      return <g key={k + '-' + t}><circle cx={x} cy={y} r="19" fill={GOLD} opacity="0.22" /><ellipse cx={x} cy={y} rx="6.5" ry="9" fill="#ffdf9b" /></g>;
    }))}
  </svg>
);
const Fir = ({x, h, o}) => (
  <svg width={h * 0.62} height={h} viewBox="0 0 62 100" style={{position: 'absolute', left: x, bottom: 38, opacity: o}}>
    <path d="M31 0 L48 30 H40 L55 58 H45 L62 88 H0 L17 58 H7 L22 30 H14 Z" fill="#1f3a30" /><rect x="27" y="88" width="8" height="12" fill="#2c1a12" />
  </svg>
);
const Post = () => (
  <AbsoluteFill style={{background: 'radial-gradient(circle at 50% 46%, #8d3b34 0%, #5c2229 48%, #2e1420 100%)', color: CREAM, fontFamily: 'B', alignItems: 'center'}}>
    <Snow />
    <Lights />
    <div style={{position: 'absolute', left: 0, right: 0, bottom: 0, height: 46, background: 'linear-gradient(#f4ece6, #dfd3d3)', borderRadius: '50% 50% 0 0 / 40px 40px 0 0'}} />
    <Fir x={16} h={190} o={1} /><Fir x={108} h={120} o={0.85} /><Fir x={950} h={180} o={1} /><Fir x={902} h={108} o={0.85} />
    <div style={{fontFamily: 'T', fontWeight: 700, fontSize: 50, marginTop: 80, color: GOLD, position: 'relative'}}>Bibliothèque</div>
    <div style={{fontFamily: 'T', fontWeight: 700, fontSize: 116, lineHeight: 1, position: 'relative'}}>Русская классика</div>
    <div style={{fontWeight: 600, fontSize: 34, color: SOFT, marginTop: 4, position: 'relative'}}>к зимним праздникам, бесплатно</div>
    <div style={{display: 'flex', gap: 26, marginTop: 28, position: 'relative'}}>
      {books.map((b) => <Img key={b} src={staticFile(`covers/${b}.webp`)} style={{width: 214, borderRadius: 10, boxShadow: '0 0 34px rgba(255,200,120,.28), 0 14px 26px rgba(0,0,0,.45)'}} />)}
    </div>
    <div style={{width: 990, height: 12, background: '#a5714a', borderRadius: 4, marginTop: 6, position: 'relative'}} />
    <div style={{fontWeight: 700, fontSize: 36, marginTop: 22, textAlign: 'center', lineHeight: 1.55, position: 'relative'}}>
      214 книг · 18 аудиокниг<br />122 картины · 101 запись
    </div>
    <div style={{display: 'flex', flexDirection: 'column', alignItems: 'center', marginTop: 24, position: 'relative'}}>
      <svg width="184" height="184" viewBox={`0 0 ${QR.n} ${QR.n}`} shapeRendering="crispEdges"><path d={QR.d} fill={CREAM} /></svg>
      <div style={{fontWeight: 700, fontSize: 30, marginTop: 14, color: GOLD}}>biblio.unilu.space</div>
    </div>
  </AbsoluteFill>
);
registerRoot(() => <Still id="vk" component={Post} width={1080} height={1080} />);
