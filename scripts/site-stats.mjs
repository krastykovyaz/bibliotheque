#!/usr/bin/env node
// Prints what visitors opened and pressed:  node scripts/site-stats.mjs [days, default 30] [--local]
import { execFileSync } from 'node:child_process';
import { readFileSync } from 'node:fs';
import { homedir } from 'node:os';

const n = Number(process.argv.find((a) => /^\d+$/.test(a)) || 30);
const raw = process.argv.includes('--local')
  ? readFileSync('.data/stats.json', 'utf8')
  : execFileSync('ssh', ['-n', '-i', process.env.SERVER_KEY || `${homedir()}/.ssh/id_ed25519_bibliotheque_server`, '-o', 'IdentitiesOnly=yes', '-o', 'BatchMode=yes', process.env.SERVER || `root@${readFileSync(`${homedir()}/.bibliotheque-server`, 'utf8').trim()}`, 'cat /opt/bibliotheque/.data/stats.json 2>/dev/null || echo "{}"'], { encoding: 'utf8' });
const days = Object.entries(JSON.parse(raw)).sort().slice(-n);
if (!days.length) {
  console.log('Nothing counted yet.');
  process.exit(0);
}
const pictures = {}, pieces = {}, sheets = {};
const views = {}, books = {}, clicks = {}, clicked = {}, perDay = {}, fresh = {}, froms = {};
const add = (o, k, v) => (o[k] = (o[k] || 0) + v);
for (const [day, keys] of days)
  for (const [key, v] of Object.entries(keys)) {
    const [type, what, book] = key.split('|');
    if (type === 'new') add(fresh, what, v);
    else if (type === 'from') add(froms, `${what}  ${book}`, v);
    else if (type === 'view') {
      add(views, what, v);
      add(perDay, day, v);
      if (book) add(what === 'painting' ? pictures : what === 'piece' ? pieces : what === 'poster' ? sheets : books, book, v);
    } else {
      add(clicks, what, v);
      if (book) add(clicked, `${what}  ${book}`, v);
    }
  }
const table = (title, o, top = 20) => {
  console.log(`\n${title}`);
  for (const [k, v] of Object.entries(o).sort((a, b) => b[1] - a[1]).slice(0, top)) console.log(`${String(v).padStart(7)}  ${k}`);
};
console.log(`${days[0][0]} to ${days.at(-1)[0]} (UTC days)`);
console.log('\nPage views per day');
for (const [d, v] of Object.entries(perDay).sort()) console.log(`${String(v).padStart(7)}  ${d}`);
table('First visits, by where they came from', fresh);
table('What visitors from the flyers and VK did', froms, 40);
table('Pages', views);
table('Books (book and reading pages)', books);
table('Paintings (their own pages)', pictures);
table('Posters (their own pages)', sheets);
table('Music (their own pages)', pieces);
table('Buttons', clicks);
table('Buttons by book', clicked, 30);

// what readers searched for and did not find (src/pages/api/wish.ts), most asked first
const wished = process.argv.includes('--local')
  ? (() => { try { return readFileSync('.data/wishes.json', 'utf8'); } catch { return '{}'; } })()
  : execFileSync('ssh', ['-n', '-i', process.env.SERVER_KEY || `${homedir()}/.ssh/id_ed25519_bibliotheque_server`, '-o', 'IdentitiesOnly=yes', '-o', 'BatchMode=yes', process.env.SERVER || `root@${readFileSync(`${homedir()}/.bibliotheque-server`, 'utf8').trim()}`, 'cat /opt/bibliotheque/.data/wishes.json 2>/dev/null || echo "{}"'], { encoding: 'utf8' });
console.log('\nAsked for and not found');
for (const w of Object.values(JSON.parse(wished)).sort((a, b) => b.count - a.count).slice(0, 30)) console.log(`${String(w.count).padStart(7)}  ${w.q}  (last ${w.last})`);
