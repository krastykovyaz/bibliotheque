// Falling snow for the winter holidays (1 December to 15 January). It never catches clicks,
// stops while the tab is hidden and stays off for readers who asked for less motion.
const now = new Date();
const season = now.getMonth() === 11 || (now.getMonth() === 0 && now.getDate() <= 15);

if (season && !document.documentElement.hasAttribute('data-quiet') && !matchMedia('(prefers-reduced-motion: reduce)').matches) {
  const canvas = document.createElement('canvas');
  canvas.setAttribute('aria-hidden', 'true');
  canvas.style.cssText = 'position:fixed;inset:0;width:100%;height:100%;pointer-events:none;z-index:60';
  const ctx = canvas.getContext('2d')!;
  let w = 0;
  let h = 0;
  const resize = () => {
    const k = window.devicePixelRatio || 1;
    w = innerWidth;
    h = innerHeight;
    canvas.width = w * k;
    canvas.height = h * k;
    ctx.setTransform(k, 0, 0, k, 0, 0);
  };
  const flake = (y: number) => {
    const r = 1.5 + Math.random() ** 2 * 5;
    return { x: Math.random() * w, y, r, fall: 12 + r * 6, sway: 8 + Math.random() * 18, phase: Math.random() * 7, turn: Math.random() * 7 };
  };
  resize();
  addEventListener('resize', resize);
  const flakes = Array.from({ length: Math.min(70, Math.round(w / 18)) }, () => flake(Math.random() * h));
  document.body.append(canvas);

  let last = performance.now();
  const step = (t: number) => {
    const dt = Math.min(0.05, (t - last) / 1000);
    last = t;
    ctx.clearRect(0, 0, w, h);
    for (const f of flakes) {
      f.y += f.fall * dt;
      if (f.y > h + 8) Object.assign(f, flake(-8));
      const x = f.x + Math.sin(t / 1400 + f.phase) * f.sway;
      ctx.strokeStyle = ctx.fillStyle = 'rgba(130,165,205,0.7)';
      if (f.r < 3.5) {
        ctx.beginPath();
        ctx.arc(x, f.y, f.r * 0.8, 0, Math.PI * 2);
        ctx.fill();
        continue;
      }
      // the big ones are real six-armed flakes, slowly turning
      ctx.lineWidth = 1.1;
      ctx.beginPath();
      for (let a = 0; a < 3; a++) {
        const q = f.turn + t / 2600 + (a * Math.PI) / 3;
        const dx = Math.cos(q) * f.r;
        const dy = Math.sin(q) * f.r;
        ctx.moveTo(x - dx, f.y - dy);
        ctx.lineTo(x + dx, f.y + dy);
      }
      ctx.stroke();
    }
    requestAnimationFrame(step);
  };
  requestAnimationFrame(step);
}
