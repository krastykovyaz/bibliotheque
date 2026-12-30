// The sound of a wooden matryoshka coming apart: two hollow taps of wood. Made in the browser, no files.
let context: AudioContext | undefined, wood: AudioBuffer | undefined;

// A struck piece of wood: a few resonances that are not in tune with each other and die away within
// hundredths of a second, plus the dry click of the contact.
function tap(out: Float32Array, rate: number, at: number, pitch: number, loud: number) {
  const modes = [[1, 1, 0.035], [2.57, 0.55, 0.018], [4.95, 0.25, 0.008]]; // times the pitch, strength, decay
  let seed = 7, low = 0;
  for (let i = 0, start = Math.round(at * rate); i < rate * 0.2 && start + i < out.length; i++) {
    const t = i / rate;
    let v = 0;
    for (const [k, a, d] of modes) v += a * Math.sin(2 * Math.PI * pitch * k * t) * Math.exp(-t / d);
    seed = (seed * 16807) % 2147483647;
    const noise = seed / 1073741824 - 1;
    low += (noise - low) * 0.35;
    v += 1.4 * (noise - low) * Math.exp(-t / 0.0022);
    out[start + i] += loud * v * Math.min(1, t / 0.0004);
  }
}

// A coin dropped for luck: a short bright ring of metal, two notes one after the other, with the slightly
// out-of-tune overtones of a small disc.
let metal: AudioBuffer | undefined;
function ring(out: Float32Array, rate: number, at: number, pitch: number, loud: number) {
  const modes = [[1, 1, 0.22], [2.76, 0.45, 0.12], [5.4, 0.2, 0.05]]; // times the pitch, strength, decay
  for (let i = 0, start = Math.round(at * rate); i < rate * 0.8 && start + i < out.length; i++) {
    const t = i / rate;
    let v = 0;
    for (const [k, a, d] of modes) v += a * Math.sin(2 * Math.PI * pitch * k * t) * Math.exp(-t / d);
    out[start + i] += loud * v * Math.min(1, t / 0.001);
  }
}
function coin() {
  context ??= new AudioContext();
  void context.resume();
  if (!metal) {
    metal = context.createBuffer(1, Math.round(context.sampleRate * 1), context.sampleRate);
    const out = metal.getChannelData(0);
    ring(out, context.sampleRate, 0.005, 1976, 0.07);
    ring(out, context.sampleRate, 0.09, 2637, 0.08);
  }
  const source = context.createBufferSource();
  source.buffer = metal;
  source.connect(context.destination);
  source.start();
}

export function knock() {
  try {
    if (document.querySelector('.gift-col.cat-wrap')) return coin(); // the lucky cat is pushed, not opened
    context ??= new AudioContext();
    void context.resume();
    if (!wood) {
      wood = context.createBuffer(1, Math.round(context.sampleRate * 0.9), context.sampleRate);
      const out = wood.getChannelData(0);
      tap(out, context.sampleRate, 0.005, 620, 0.1); // the twist
      tap(out, context.sampleRate, 0.62, 430, 0.12); // the hollow halves part
    }
    const source = context.createBufferSource();
    source.buffer = wood;
    source.connect(context.destination);
    source.start();
  } catch {
    // a browser without sound still opens the matryoshka
  }
}
