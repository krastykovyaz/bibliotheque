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
function ring(out: Float32Array, rate: number, at: number, pitch: number, loud: number) {
  const modes = [[1, 1, 0.22], [2.76, 0.45, 0.12], [5.4, 0.2, 0.05]]; // times the pitch, strength, decay
  for (let i = 0, start = Math.round(at * rate); i < rate * 0.8 && start + i < out.length; i++) {
    const t = i / rate;
    let v = 0;
    for (const [k, a, d] of modes) v += a * Math.sin(2 * Math.PI * pitch * k * t) * Math.exp(-t / d);
    out[start + i] += loud * v * Math.min(1, t / 0.001);
  }
}
// ---- every other figure has its own sound; each is drawn into a buffer once and then replayed
type Draw = (out: Float32Array, rate: number) => void;
const noiser = (seed = 11) => () => { seed = (seed * 16807) % 2147483647; return seed / 1073741824 - 1; };
// a tone whose pitch moves: `hz(t)` gives the pitch, `amp(t)` the loudness, `shape` the overtones (strength of 1st, 2nd…)
function voice(out: Float32Array, rate: number, at: number, len: number, hz: (t: number) => number, amp: (t: number) => number, shape = [1]) {
  let phase = 0;
  for (let i = 0, start = Math.round(at * rate); i < rate * len && start + i < out.length; i++) {
    const t = i / rate;
    phase += (2 * Math.PI * hz(t)) / rate;
    let v = 0;
    shape.forEach((a, k) => (v += a * Math.sin(phase * (k + 1))));
    out[start + i] += v * amp(t) * Math.min(1, t / 0.004, (len - t) / 0.01);
  }
}
// a burst of hiss, brighter with a higher `bright` (0..1)
function hiss(out: Float32Array, rate: number, at: number, len: number, loud: number, bright: number, decay: number, seed = 3) {
  const noise = noiser(seed);
  let low = 0;
  for (let i = 0, start = Math.round(at * rate); i < rate * len && start + i < out.length; i++) {
    const t = i / rate, n = noise();
    low += (n - low) * (1 - bright);
    out[start + i] += loud * (n - low) * Math.exp(-t / decay) * Math.min(1, t / 0.002);
  }
}
const SOUNDS: Record<string, [number, Draw]> = {
  // the lucky cat: a coin dropped for luck, two bright notes
  cat: [1, (out, rate) => { ring(out, rate, 0.005, 1976, 0.07); ring(out, rate, 0.09, 2637, 0.08); }],
  // the Nutcracker: its wooden jaw snaps shut twice, and a nutshell cracks
  nutcracker: [1.3, (out, rate) => {
    for (const at of [0.3, 0.98]) {
      tap(out, rate, at, 980, 0.11);
      tap(out, rate, at + 0.012, 1460, 0.07);
      hiss(out, rate, at, 0.05, 0.09, 0.5, 0.006, 5);
    }
  }],
  // the magic lamp: a breath of smoke and a run of small bells going up an eastern scale
  lamp: [1.8, (out, rate) => {
    hiss(out, rate, 0, 0.9, 0.012, 0.25, 0.35, 9);
    [587.3, 622.3, 740, 784, 880, 932.3, 1108.7, 1174.7].forEach((hz, i) => ring(out, rate, 0.12 + i * 0.085, hz, 0.035 + i * 0.003));
  }],
  // the pinata: it rattles as it swings, then the sweets patter out
  pinata: [1.6, (out, rate) => {
    [0.02, 0.2, 0.36, 0.72, 0.9].forEach((at, i) => hiss(out, rate, at, 0.12, 0.05, 0.75, 0.03, 13 + i));
    const noise = noiser(29);
    for (let i = 0; i < 16; i++) tap(out, rate, 1.02 + i * 0.03 + noise() * 0.008, 1500 + noise() * 500, 0.02 + (16 - i) * 0.0015);
  }],
  // the kangaroo: a springy hop up and a soft thump on landing
  kangaroo: [1.4, (out, rate) => {
    voice(out, rate, 0.26, 0.42, (t) => 190 + 520 * Math.sin((Math.PI * t) / 0.84) ** 1.4 + 14 * Math.sin(2 * Math.PI * 24 * t), (t) => 0.09 * Math.exp(-t / 0.25), [1, 0.25]);
    voice(out, rate, 1.1, 0.16, (t) => 95 - 220 * t, (t) => 0.2 * Math.exp(-t / 0.04));
    hiss(out, rate, 1.1, 0.06, 0.04, 0.2, 0.012, 7);
  }],
  // the elephant: a short trumpet call sliding up, with the rasp of the trunk, and two heavy steps
  elephant: [1.5, (out, rate) => {
    const brass = [1, 0.8, 0.7, 0.5, 0.4, 0.25, 0.15];
    voice(out, rate, 0.05, 0.75, (t) => (t < 0.18 ? 330 + 1100 * t : 528 - 90 * (t - 0.18)) * (1 + 0.012 * Math.sin(2 * Math.PI * 31 * t)),
      (t) => 0.035 * Math.min(1, t / 0.05) * (0.78 + 0.22 * Math.sin(2 * Math.PI * 43 * t)) * Math.min(1, (0.75 - t) / 0.2), brass);
    for (const at of [0.35, 1.05]) voice(out, rate, at, 0.2, (t) => 70 - 120 * t, (t) => 0.22 * Math.exp(-t / 0.05));
  }],
};
const made = new Map<string, AudioBuffer>();
function play(kind: string) {
  context ??= new AudioContext();
  void context.resume();
  if (!made.has(kind)) {
    const [seconds, draw] = SOUNDS[kind];
    const buffer = context.createBuffer(1, Math.round(context.sampleRate * seconds), context.sampleRate);
    draw(buffer.getChannelData(0), context.sampleRate);
    made.set(kind, buffer);
  }
  const source = context.createBufferSource();
  source.buffer = made.get(kind)!;
  source.connect(context.destination);
  source.start();
}

export function knock() {
  try {
    // a figure that is pushed, not opened, makes its own sound
    const kind = document.querySelector('.gift-col.cat-wrap')?.className.match(/\bw-(\S+)/)?.[1];
    if (kind && SOUNDS[kind]) return play(kind);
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
