// The personal gift book: the book's own PDF with a dedication page after the cover (or, in the booklet made for
// printing, on the blank inside of the cover). Everything happens in the browser,
// so the names and the message are never sent anywhere. The page is drawn on a canvas (any alphabet, the site's fonts).
import { PDFDocument } from 'pdf-lib';

export interface Gift { url: string; fileName: string; doll: string; to: string; from: string; message: string; title: string; author: string; labels: { to: string; from: string }; booklet?: boolean }

const W = 1240, H = 1754; // A5 at 210 dpi

function lines(c: CanvasRenderingContext2D, text: string, width: number): string[] {
  const out: string[] = [];
  for (const paragraph of text.split('\n')) {
    let line = '';
    for (let word of paragraph.split(/\s+/).filter(Boolean)) {
      const next = line ? `${line} ${word}` : word;
      if (c.measureText(next).width <= width) { line = next; continue; }
      if (line) out.push(line);
      while (c.measureText(word).width > width) { // a word longer than the page
        let n = word.length - 1;
        while (n > 1 && c.measureText(word.slice(0, n)).width > width) n--;
        out.push(word.slice(0, n));
        word = word.slice(n);
      }
      line = word;
    }
    out.push(line);
  }
  return out;
}

async function dedication(g: Gift): Promise<Uint8Array> {
  const script = "'Caveat Variable', cursive";
  const serif = "'Lora Variable', Georgia, serif";
  const all = [g.to, g.from, g.message, g.title, g.author, g.labels.to, g.labels.from].join(' ');
  await Promise.all([document.fonts.load(`700 80px ${script}`, all), document.fonts.load(`40px ${serif}`, all)]);
  const doll = new Image();
  doll.src = g.doll;
  await doll.decode();
  const canvas = document.createElement('canvas');
  canvas.width = W;
  canvas.height = H;
  const c = canvas.getContext('2d')!;
  c.fillStyle = '#fff';
  c.fillRect(0, 0, W, H);
  c.strokeStyle = '#be9182';
  c.lineWidth = 3;
  c.strokeRect(70, 70, W - 140, H - 140);
  c.textAlign = 'center';
  c.textBaseline = 'alphabetic';
  const dollW = 300, dollH = dollW * (doll.naturalHeight / doll.naturalWidth);
  c.drawImage(doll, (W - dollW) / 2, 150, dollW, dollH);
  let y = 150 + dollH + 110;
  const write = (text: string, font: string, color: string, step: number) => {
    c.font = font;
    c.fillStyle = color;
    for (const line of lines(c, text, W - 280)) { c.fillText(line, W / 2, y); y += step; }
  };
  if (g.to) write(`${g.labels.to} ${g.to}`, `700 78px ${script}`, '#3d2620', 90);
  if (g.message) {
    y += 40;
    // A long message gets smaller letters, so it stays on the page.
    let size = 72;
    const room = H - y - 430;
    c.font = `700 ${size}px ${script}`;
    while (size > 30 && lines(c, g.message, W - 280).length * size * 1.2 > room) c.font = `700 ${(size -= 2)}px ${script}`;
    write(g.message, `700 ${size}px ${script}`, '#3d2620', size * 1.2);
  }
  if (g.from) { y += 40; write(`${g.labels.from} ${g.from}`, `700 64px ${script}`, '#7a2e22', 76); }
  y = Math.max(y + 60, H - 260);
  write(g.title, `600 40px ${serif}`, '#3d2620', 52);
  write(g.author, `34px ${serif}`, '#6b5a4a', 44);
  const blob = await new Promise<Blob>((done, fail) => canvas.toBlob((b) => (b ? done(b) : fail(new Error('canvas'))), 'image/png'));
  return new Uint8Array(await blob.arrayBuffer());
}

export async function downloadGiftBook(g: Gift): Promise<void> {
  const [response, page] = await Promise.all([fetch(g.url), dedication(g)]);
  if (!response.ok) throw new Error(`book file: ${response.status}`);
  const pdf = await PDFDocument.load(await response.arrayBuffer(), { updateMetadata: false });
  const { width, height } = pdf.getPage(0).getSize();
  const image = await pdf.embedPng(page);
  if (g.booklet) {
    // make_booklet.py --fold: the back of the first sheet is blank, and its left half is the inside of the cover. The same
    // shrink and margins as there (SCALE 0.94, the spare width split 25 % outside and 75 % at the fold).
    const half = width / 2, spare = half * 0.06;
    pdf.getPage(1).drawImage(image, { x: spare * 0.25, y: height * 0.03, width: half * 0.94, height: height * 0.94 });
  } else {
    pdf.insertPage(1, [width, height]).drawImage(image, { x: 0, y: 0, width, height });
  }
  const bytes = await pdf.save({ objectsPerTick: 100 });
  const link = document.createElement('a');
  link.href = URL.createObjectURL(new Blob([bytes as BlobPart], { type: 'application/pdf' }));
  link.download = g.fileName;
  document.body.append(link);
  link.click();
  link.remove();
  setTimeout(() => URL.revokeObjectURL(link.href), 60_000);
}
