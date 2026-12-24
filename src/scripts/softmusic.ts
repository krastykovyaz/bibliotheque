// Quiet music under a painting: it fades in when the picture comes out and stops with one tap.
let audio: HTMLAudioElement | undefined, fade: ReturnType<typeof setInterval> | undefined;

export function softStart(src: string) {
  softStop();
  const a = (audio = new Audio(src));
  a.volume = 0;
  void a.play().catch(() => {});
  fade = setInterval(() => {
    a.volume = Math.min(0.35, a.volume + 0.01);
    if (a.volume >= 0.35) clearInterval(fade);
  }, 100);
}

export function softStop() {
  clearInterval(fade);
  audio?.pause();
  audio = undefined;
}
