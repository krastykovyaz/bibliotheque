// Makes videos Public and sets the "altered or synthetic content" disclosure (the voices are AI). Only on the owner's word.
//   node scripts/youtube-set-public.mjs <video id> [<video id> ...]
import fs from 'node:fs';
const ids = process.argv.slice(2);
if (!ids.length) { console.error('usage: node scripts/youtube-set-public.mjs <video id> ...'); process.exit(1); }
const c = JSON.parse(fs.readFileSync(process.env.YOUTUBE_CLIENT_FILE || '.data/youtube-client.json', 'utf8'));
const client = c.installed || c.web || c;
const t = JSON.parse(fs.readFileSync(process.env.YOUTUBE_TOKEN_FILE || '.data/youtube-token.json', 'utf8'));
const tok = await (await fetch('https://oauth2.googleapis.com/token', { method: 'POST', headers: { 'content-type': 'application/x-www-form-urlencoded' },
  body: new URLSearchParams({ grant_type: 'refresh_token', refresh_token: t.refresh_token, client_id: client.client_id, client_secret: client.client_secret || '' }) })).json();
if (!tok.access_token) { console.error('sign-in failed:', tok.error_description || tok.error); process.exit(1); }
const auth = { authorization: 'Bearer ' + tok.access_token };
const read = async (id) => (await (await fetch(`https://www.googleapis.com/youtube/v3/videos?part=status&id=${id}`, { headers: auth })).json()).items?.[0]?.status;
for (const id of ids) {
  const st = await read(id);
  if (!st) { console.log(id, 'video not found'); continue; }
  const body = { id, status: { privacyStatus: 'public', embeddable: st.embeddable, license: st.license, publicStatsViewable: st.publicStatsViewable,
    selfDeclaredMadeForKids: st.selfDeclaredMadeForKids ?? st.madeForKids, containsSyntheticMedia: true } };
  const u = await fetch('https://www.googleapis.com/youtube/v3/videos?part=status', { method: 'PUT', headers: { ...auth, 'content-type': 'application/json' }, body: JSON.stringify(body) });
  if (!u.ok) { console.log(id, `failed (${u.status}): ${(await u.text()).slice(0, 300)}`); process.exitCode = 1; continue; }
  const now = await read(id);
  console.log(id, 'now', now.privacyStatus, '| made for kids:', now.madeForKids, '| AI disclosure:', now.containsSyntheticMedia);
}
