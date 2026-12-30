// Booka, the helper in the corner (markup: components/Booka.astro).
// Visitors cannot talk to her. They can only move the mouse (she turns toward it, mouse left: left, right: right)
// and touch her (hover or tap: she jumps and says something). Everything she says is static text from the page.
interface Offer { text: string; url: string }
interface Cfg { hello: string[]; tips: string[]; offers: Offer[]; gift: { text: string; textThis: string; url: string; item: string; param: string }; doll: string; heroes: Record<string, Other> }
interface Box { l: number; t: number; w: number; h: number; c: string }
interface Other { still: string; wave: string; name: string; hello: string[]; male: boolean; eyes: Box[]; mouth: Box }

const root = document.querySelector<HTMLElement>('[data-booka]');
const reopen = document.querySelector<HTMLElement>('[data-booka-reopen]');
if (root && reopen) {
  const cfg: Cfg = JSON.parse(root.dataset.cfg ?? '{}');
  const hero = root.querySelector<HTMLElement>('.booka-hero')!;
  const bubble = root.querySelector<HTMLElement>('.booka-bubble')!;
  const closeBtn = root.querySelector<HTMLElement>('.booka-close')!;
  const calm = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const touch = matchMedia('(hover: none)').matches;
  const pick = <X,>(a: X[]): X => a[Math.floor(Math.random() * a.length)];

  // ---- which hero stands in the corner: the doll or the lucky cat (chosen in the settings)
  const face = hero.querySelector<HTMLImageElement>('img')!;
  const small = reopen.querySelector<HTMLImageElement>('img')!;
  const dollName = root.getAttribute('aria-label') ?? '';
  let cat: Other | undefined;
  const box = (el: HTMLElement, b: Box | undefined) => {
    for (const [k, v] of [['left', b?.l], ['top', b?.t], ['width', b?.w], ['height', b?.h]] as const) el.style.setProperty(k, v === undefined ? '' : `${v}%`);
    el.style.background = b?.c ?? '';
  };
  const setHero = (name: string | null) => {
    cat = cfg.heroes[name ?? ''];
    root.classList.toggle('cat', !!cat);
    face.src = small.src = cat ? cat.still : cfg.doll;
    hero.setAttribute('aria-label', cat ? cat.name : dollName);
    root.setAttribute('aria-label', cat ? cat.name : dollName);
    box(hero.querySelector<HTMLElement>('.eye.l')!, cat?.eyes[0]);
    box(hero.querySelector<HTMLElement>('.eye.r')!, cat?.eyes[1]);
    box(hero.querySelector<HTMLElement>('.mouth')!, cat?.mouth);
    if (cat && !calm) new Image().src = cat.wave;
  };
  try { setHero(localStorage.getItem('booka-hero')); } catch {}
  // the cat moves its paw only while it is touched
  const paw = (on: boolean) => { if (cat && face.getAttribute('src') !== (on ? cat.wave : cat.still)) face.src = on ? cat.wave : cat.still; };

  // ---- hide / show
  const setOff = (off: boolean) => {
    root.toggleAttribute('data-off', off);
    reopen.hidden = !off;
    try { off ? localStorage.setItem('booka-off', '1') : localStorage.removeItem('booka-off'); } catch {}
  };
  let off = false;
  try { off = localStorage.getItem('booka-off') === '1'; } catch {}
  setOff(off);
  closeBtn.addEventListener('click', () => { bubble.classList.remove('on'); setOff(true); });
  reopen.addEventListener('click', () => setOff(false));
  addEventListener('booka-hero', (e) => { setHero((e as CustomEvent<string>).detail); setOff(false); });

  // ---- turning toward the mouse
  if (!calm && !touch) {
    document.addEventListener('mousemove', (e) => {
      const r = hero.getBoundingClientRect();
      const k = Math.max(-1, Math.min(1, (e.clientX - (r.left + r.width / 2)) / (innerWidth * 0.35)));
      hero.style.transform = `perspective(800px) rotateY(${-k * 32}deg)`;
    });
  }

  // ---- blinking
  if (!calm) {
    const blink = () => { hero.classList.add('blink'); setTimeout(() => hero.classList.remove('blink'), 130); };
    const loop = () => setTimeout(() => { if (!document.hidden) { blink(); if (Math.random() < 0.25) setTimeout(blink, 260); } loop(); }, 2200 + Math.random() * 4300);
    loop();
  }

  // ---- talking: a greeting, a tip or an offer of a book (a link); always static text
  let speaking = false;
  let hush: ReturnType<typeof setTimeout> | undefined;
  let n = 0;
  const speak = (text: string, url?: string) => {
    if (speaking) return;
    speaking = true;
    if (cat?.male) text = text.replace('я бы выбрала', 'я бы выбрал');
    if (url) { const a = document.createElement('a'); a.href = url; a.textContent = text; bubble.replaceChildren(a); }
    else bubble.textContent = text;
    bubble.classList.add('on');
    if (!calm) hero.classList.add('talk');
    const ms = Math.max(3000, text.length * 85) + (url ? 2500 : 0);
    setTimeout(() => hero.classList.remove('talk'), Math.min(ms - 300, 3800));
    clearTimeout(hush);
    hush = setTimeout(() => { bubble.classList.remove('on'); speaking = false; }, ms);
  };
  // Every third time she says hello; otherwise a tip or an offer, different each time.
  const say = () => {
    n++;
    if (n % 3 === 1) return speak(pick(cat ? cat.hello : cfg.hello));
    if (n % 3 === 2 && cfg.offers.length) { const o = pick(cfg.offers); return speak(o.text, o.url); }
    speak(pick(cfg.tips.length ? cfg.tips : cat ? cat.hello : cfg.hello));
  };
  // A click or tap on her: she offers to give a book as a present (this one, on a book's own pages).
  const offerGift = () => {
    if (location.pathname.includes('/gift/')) return say();
    const id = location.pathname.match(new RegExp(cfg.gift.item))?.[1];
    speaking = false;
    speak(id ? cfg.gift.textThis : cfg.gift.text, id ? `${cfg.gift.url}?${cfg.gift.param}=${id}` : cfg.gift.url);
  };
  let rest: ReturnType<typeof setTimeout> | undefined;
  const jump = () => {
    if (calm) return;
    hero.classList.add('jump'); paw(true);
    clearTimeout(rest);
    rest = setTimeout(() => { hero.classList.remove('jump'); paw(false); }, cat ? 1560 : 1200);
  };


  // ---- moving her over the page: press, drag, release (a click without moving is a touch). The place is remembered.
  let moved = false;
  const place = (x: number, y: number) => {
    const w = root.offsetWidth, hgt = root.offsetHeight;
    x = Math.max(4, Math.min(innerWidth - w - 4, x));
    y = Math.max(4, Math.min(innerHeight - hgt - 4, y));
    root.style.left = x + 'px'; root.style.top = y + 'px'; root.style.right = 'auto'; root.style.bottom = 'auto';
    root.classList.toggle('below', y < 120);
    return [x, y];
  };
  try {
    const s = JSON.parse(localStorage.getItem('booka-pos') ?? 'null');
    if (s) place(s.x * innerWidth, s.y * innerHeight);
  } catch {}
  addEventListener('resize', () => { if (root.style.left) { const r = root.getBoundingClientRect(); place(r.left, r.top); } });
  hero.addEventListener('pointerdown', (e) => {
    if (e.button !== 0) return;
    const r = root.getBoundingClientRect();
    const dx = e.clientX - r.left, dy = e.clientY - r.top, sx = e.clientX, sy = e.clientY;
    moved = false;
    hero.setPointerCapture(e.pointerId);
    const move = (m: PointerEvent) => {
      if (!moved && Math.hypot(m.clientX - sx, m.clientY - sy) < 6) return;
      if (!moved) { moved = true; root.classList.add('dragging'); hero.classList.remove('jump'); paw(false); bubble.classList.remove('on'); speaking = false; }
      place(m.clientX - dx, m.clientY - dy);
    };
    const up = () => {
      hero.removeEventListener('pointermove', move); hero.removeEventListener('pointerup', up); hero.removeEventListener('pointercancel', up);
      root.classList.remove('dragging');
      if (moved) { const b = root.getBoundingClientRect(); try { localStorage.setItem('booka-pos', JSON.stringify({ x: b.left / innerWidth, y: b.top / innerHeight })); } catch {} }
    };
    hero.addEventListener('pointermove', move); hero.addEventListener('pointerup', up); hero.addEventListener('pointercancel', up);
  });

  // Touch: the pointer over her (or a tap) makes her jump; a click or tap makes her speak.
  hero.addEventListener('mouseenter', () => { if (!calm && !touch && !root.classList.contains('dragging')) { clearTimeout(rest); hero.classList.add('jump'); paw(true); } });
  hero.addEventListener('mouseleave', () => { hero.classList.remove('jump'); paw(false); });
  hero.addEventListener('click', () => { if (moved) { moved = false; return; } jump(); offerGift(); });

  // On her own, now and then (not while the page is hidden).
  const idle = () => setTimeout(() => { if (!document.hidden && !root.hasAttribute('data-off')) say(); idle(); }, 14000 + Math.random() * 14000);
  idle();
  // A hello shortly after the page opens, once per visit.
  let greeted = false;
  try { greeted = sessionStorage.getItem('booka-hello') === '1'; sessionStorage.setItem('booka-hello', '1'); } catch {}
  // On a book's page she pops up with the offer to give it, after a short pause; elsewhere she greets once.
  const onBook = /\/(book|music|paintings)\/[^/]+/.test(location.pathname) && !location.pathname.includes('/gift/');
  if (onBook) setTimeout(() => { if (!root.hasAttribute('data-off')) { jump(); offerGift(); } }, 3000);
  else if (!greeted && !root.hasAttribute('data-off')) setTimeout(() => { n = 0; say(); }, 2500);
}
