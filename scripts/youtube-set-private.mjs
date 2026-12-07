// Makes videos private (used for an old version once its replacement is public). Nothing is deleted.
//   node scripts/youtube-set-private.mjs <video id> [<video id> ...]
import fs from 'node:fs';
const ids = process.argv.slice(2);
if (!ids.length) { console.error('usage: node scripts/youtube-set-private.mjs <video id> ...'); process.exit(1); }
const c = JSON.parse(fs.readFileSync(process.env.YOUTUBE_CLIENT_FILE || '.data/youtube-client.json', 'utf8'));
const client = c.installed || c.web || c;
const t = JSON.parse(fs.readFileSync(process.env.YOUTUBE_TOKEN_FILE || '.data/youtube-token.json', 'utf8'));
const tok = await (await fetch('https://oauth2.googleapis.com/token', { method: 'POST', headers: { 'content-type': 'application/x-www-form-urlencoded' },
  body: new URLSearchParams({ grant_type: 'refresh_token', refresh_token: t.refresh_token, client_id: client.client_id, client_secret: client.client_secret || '' }) })).json();
if (!tok.access_token) { console.error('sign-in failed:', tok.error_description || tok.error); process.exit(1); }
const auth = { authorization: 'Bearer ' + tok.access_token };
for (const id of ids) {
  const got = await (await fetch(`https://www.googleapis.com/youtube/v3/videos?part=status,statistics&id=${id}`, { headers: auth })).json();
  const v = got.items?.[0];
  if (!v) { console.log(id, 'video not found'); continue; }
  const st = v.status;
  console.log(id, 'was', st.privacyStatus, '| views:', v.statistics?.viewCount);
  if (st.privacyStatus === 'private') continue;
  const body = { id, status: { privacyStatus: 'private', embeddable: st.embeddable, license: st.license, publicStatsViewable: st.publicStatsViewable, selfDeclaredMadeForKids: st.selfDeclaredMadeForKids ?? st.madeForKids,
    ...(st.containsSyntheticMedia !== undefined ? { containsSyntheticMedia: st.containsSyntheticMedia } : {}) } };
  const u = await fetch('https://www.googleapis.com/youtube/v3/videos?part=status', { method: 'PUT', headers: { ...auth, 'content-type': 'application/json' }, body: JSON.stringify(body) });
  console.log(id, u.ok ? 'now private' : `failed (${u.status}): ${(await u.text()).slice(0, 300)}`);
}
