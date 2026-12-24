// Looking closer at a painting where it hangs: a click or a tap zooms into that spot and back, the wheel or two
// fingers zoom further, dragging moves around. The bigger file is fetched only when someone looks closer.
export function zoomable(frame: HTMLElement) {
  const img = frame.querySelector('img')!;
  const out = frame.querySelector<HTMLButtonElement>('[data-zoom-out]')!;
  const MAX = 6;
  let scale = 1, x = 0, y = 0, sharp = false, moved = 0, apart = 0;
  const fingers = new Map<number, { x: number; y: number }>();

  function show() {
    // the picture never leaves a gap at an edge of its frame
    x = Math.min(0, Math.max(x, frame.clientWidth * (1 - scale)));
    y = Math.min(0, Math.max(y, frame.clientHeight * (1 - scale)));
    img.style.transform = `translate(${x}px, ${y}px) scale(${scale})`;
    frame.classList.toggle('zoomed', scale > 1);
    out.hidden = scale === 1;
  }
  function sharpen() {
    if (sharp || !img.src.includes('/960px-')) return;
    sharp = true;
    const big = new Image();
    big.onload = () => (img.src = big.src);
    big.src = img.src.replace('/960px-', '/1920px-');
  }
  /** Zoom to a new scale keeping the point (px, py) of the frame under the finger. */
  function zoom(to: number, px: number, py: number) {
    to = Math.min(MAX, Math.max(1, to));
    x = px - ((px - x) / scale) * to;
    y = py - ((py - y) / scale) * to;
    scale = to;
    if (scale > 1) sharpen();
    show();
  }
  const spot = (e: { clientX: number; clientY: number }) => {
    const r = frame.getBoundingClientRect();
    return { x: e.clientX - r.left, y: e.clientY - r.top };
  };
  const span = () => {
    const [a, b] = [...fingers.values()];
    return { far: Math.hypot(a.x - b.x, a.y - b.y), x: (a.x + b.x) / 2, y: (a.y + b.y) / 2 };
  };

  frame.addEventListener('pointerdown', (e) => {
    if ((e.target as HTMLElement).closest('button')) return;
    if (!fingers.size) moved = 0;
    fingers.set(e.pointerId, spot(e));
    frame.setPointerCapture(e.pointerId);
    if (fingers.size === 2) { apart = span().far; moved = 99; }
  });
  frame.addEventListener('pointermove', (e) => {
    const was = fingers.get(e.pointerId);
    if (!was) return;
    const now = spot(e);
    fingers.set(e.pointerId, now);
    moved += Math.abs(now.x - was.x) + Math.abs(now.y - was.y);
    if (fingers.size === 2) {
      const s = span();
      if (apart) zoom(scale * (s.far / apart), s.x, s.y);
      apart = s.far;
    } else if (scale > 1) {
      x += now.x - was.x;
      y += now.y - was.y;
      show();
    }
  });
  frame.addEventListener('pointerup', (e) => {
    if (!fingers.delete(e.pointerId) || fingers.size || moved > 8) return;
    const p = spot(e);
    zoom(scale > 1 ? 1 : 2.5, p.x, p.y);
  });
  frame.addEventListener('pointercancel', (e) => fingers.delete(e.pointerId));
  frame.addEventListener('wheel', (e) => {
    // an ordinary scroll of the page passes by until the visitor has started looking closer
    if (scale === 1 && !e.ctrlKey) return;
    e.preventDefault();
    const p = spot(e);
    zoom(scale * Math.exp(-e.deltaY * (e.ctrlKey ? 0.01 : 0.002)), p.x, p.y);
  }, { passive: false });
  frame.addEventListener('keydown', (e) => {
    const middle = [frame.clientWidth / 2, frame.clientHeight / 2] as const;
    if (e.key === '+' || e.key === '=' || (e.key === 'Enter' && e.target === frame)) zoom(scale * 1.5, ...middle);
    else if (e.key === '-' || e.key === 'Escape') zoom(e.key === '-' ? scale / 1.5 : 1, ...middle);
  });
  out.addEventListener('click', () => zoom(1, 0, 0));
}
