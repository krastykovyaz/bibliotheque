// The painting postcard to take away: a picture for the screen, or an A4 sheet to print and fold in half.
// Drawn in the browser, so the names and the greeting are never sent anywhere.
import { signature } from './roomy.ts';
import { PDFDocument } from 'pdf-lib';
import { lines, qr, save } from './giftpdf';

export interface PaintCard { image: string; title: string; artist: string; to: string; from: string; message: string; link: string; file: string; extra?: boolean }

const script = "'Caveat Variable', cursive";
const serif = "'Lora Variable', Georgia, serif";

// A poster's address only redirects to the file, and a page may not read through that redirect:
// Commons is asked for the file's own address first.
async function direct(src: string) {
  const name = src.match(/Special:FilePath\/([^?]+)/)?.[1];
  if (!name) return src;
  const query = `action=query&format=json&formatversion=2&origin=*&prop=imageinfo&iiprop=url&iiurlwidth=1280&titles=File:${name}`;
  const found = await (await fetch(`https://commons.wikimedia.org/w/api.php?${query}`)).json();
  const info = found.query?.pages?.[0]?.imageinfo?.[0];
  return info?.thumburl ?? info?.url ?? src;
}

async function painting(src: string) {
  const response = await fetch(await direct(src));
  if (!response.ok) throw new Error(`painting: ${response.status}`);
  const image = new Image();
  image.src = URL.createObjectURL(await response.blob());
  await image.decode();
  return image;
}

async function ready(g: PaintCard) {
  const all = [g.to, g.from, g.message, g.title, g.artist].join(' ');
  await Promise.all([document.fonts.load(`700 80px ${script}`, all), document.fonts.load(`40px ${serif}`, all)]);
  return painting(g.image);
}

function sheet(w: number, h: number) {
  const canvas = document.createElement('canvas');
  canvas.width = w;
  canvas.height = h;
  const c = canvas.getContext('2d')!;
  c.fillStyle = '#fffaf1';
  c.fillRect(0, 0, w, h);
  c.textAlign = 'center';
  return { canvas, c };
}

/** The painting, whole, in the middle of the box, with its title and painter under it. */
function picture(c: CanvasRenderingContext2D, image: HTMLImageElement, g: PaintCard, x: number, y: number, w: number, h: number) {
  const room = h - 110;
  const k = Math.min(w / image.naturalWidth, room / image.naturalHeight);
  const iw = image.naturalWidth * k, ih = image.naturalHeight * k;
  const top = y + (room - ih) / 2;
  c.drawImage(image, x + (w - iw) / 2, top, iw, ih);
  c.fillStyle = '#6b5a4a';
  c.font = `34px ${serif}`;
  c.fillText(`${g.title} · ${g.artist}`, x + w / 2, top + ih + 70, w);
}

/** The greeting, centred in the box; a long one gets smaller letters. */
function greeting(c: CanvasRenderingContext2D, g: PaintCard, x: number, y: number, w: number, h: number, start = 84) {
  let size = start;
  const block = () => {
    c.font = `700 ${size}px ${script}`;
    return [...(g.to ? [`${g.to}!`] : []), ...lines(c, g.message || 'С праздником!', w), ...(signature(g.message, g.from) ? [signature(g.message, g.from)] : [])];
  };
  while (size > 30 && block().length * size * 1.2 > h) size -= 2;
  const text = block();
  c.fillStyle = '#3d2620';
  text.forEach((line, i) => c.fillText(line, x + w / 2, y + (h - text.length * size * 1.2) / 2 + size * (i * 1.2 + 0.9)));
}

const file = (canvas: HTMLCanvasElement, type: string) =>
  new Promise<Blob>((done, fail) => canvas.toBlob((b) => (b ? done(b) : fail(new Error('canvas'))), type, 0.92));

export async function downloadScreenCard(g: PaintCard) {
  const image = await ready(g);
  const { canvas, c } = sheet(1240, 1754);
  picture(c, image, g, 80, 80, 1080, 960);
  greeting(c, g, 120, 1140, 1000, 520);
  save(await file(canvas, 'image/png'), `${g.file}.png`);
}

/** The second sheet of a card that comes with a subscription: a small card to cut out of the top half of A4. */
function spotifyCard(g: PaintCard) {
  const W = 2480, H = 3508, half = H / 2;
  const { canvas, c } = sheet(W, H);
  const x = 120, y = 110, w = W - 240, h = half - 220;
  // Drawn for the whole half page, then printed at half that size in the middle of it.
  c.save();
  c.translate(W / 4, half / 4);
  c.scale(0.5, 0.5);
  c.fillStyle = '#10231a';
  c.beginPath();
  c.roundRect(x, y, w, h, 80);
  c.fill();
  c.fillStyle = '#1db954';
  c.font = `700 150px ${serif}`;
  c.fillText('Spotify subscription', W / 2, y + 240, w - 200);
  c.font = `90px ${serif}`;
  c.fillText('for 1 year', W / 2, y + 380, w - 200);
  c.fillStyle = '#fffaf1';
  c.font = `700 170px ${script}`;
  c.fillText(g.to ? `A gift for ${g.to}` : 'A gift for you', W / 2, y + 820, w - 200);
  if (signature(g.message, g.from)) {
    c.font = `700 120px ${script}`;
    c.fillText(`— ${g.from}`, W / 2, y + h - 180, w - 200);
  }
  c.restore();
  // the line to cut along, just outside the card
  c.strokeStyle = '#be9182';
  c.lineWidth = 3;
  c.setLineDash([24, 18]);
  c.strokeRect(W / 4 + x / 2 - 30, half / 4 + y / 2 - 30, w / 2 + 60, h / 2 + 60);
  return canvas;
}

export async function downloadPrintCard(g: PaintCard) {
  const image = await ready(g);
  const W = 2480, H = 3508, half = H / 2; // A4 at 300 dpi
  const { canvas, c } = sheet(W, H);
  // The upper half is printed upside down: folded back, the painting stands upright on the other side of the card.
  c.save();
  c.translate(W, half);
  c.rotate(Math.PI);
  picture(c, image, g, 150, 150, W - 300, half - 300);
  c.restore();
  greeting(c, g, 250, half + 150, W - 500, half - 750, 150);
  // The QR code of the electronic gift.
  const code = qr([g.link]), n = code.getModuleCount(), cell = Math.floor(360 / n), left = (W - cell * n) / 2, top = H - 500;
  c.fillStyle = '#3d2620';
  for (let row = 0; row < n; row++) for (let col = 0; col < n; col++) if (code.isDark(row, col)) c.fillRect(left + col * cell, top + row * cell, cell, cell);
  c.strokeStyle = '#be9182';
  c.lineWidth = 3;
  c.setLineDash([24, 18]);
  c.beginPath();
  c.moveTo(0, half);
  c.lineTo(W, half);
  c.stroke();
  const pdf = await PDFDocument.create();
  const page = pdf.addPage([595.28, 841.89]);
  const jpg = await pdf.embedJpg(new Uint8Array(await (await file(canvas, 'image/jpeg')).arrayBuffer()));
  page.drawImage(jpg, { x: 0, y: 0, width: 595.28, height: 841.89 });
  if (g.extra) {
    const card = await pdf.embedJpg(new Uint8Array(await (await file(spotifyCard(g), 'image/jpeg')).arrayBuffer()));
    pdf.addPage([595.28, 841.89]).drawImage(card, { x: 0, y: 0, width: 595.28, height: 841.89 });
  }
  save(new Blob([(await pdf.save()) as BlobPart], { type: 'application/pdf' }), `${g.file}-print.pdf`);
}
