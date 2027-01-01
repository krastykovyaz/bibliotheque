// Sending a present: the phone's own "Share" sheet, or WhatsApp and Telegram directly. The messenger opens with the
// link ready; the giver picks the person there. Nothing is sent from here.
const row = document.querySelector<HTMLElement>('.send-row');
if (row) {
  const link = () => document.querySelector<HTMLInputElement>('[data-link]')!.value;
  const words = row.dataset.present!;
  const share = row.querySelector<HTMLButtonElement>('[data-send="share"]')!;
  share.hidden = !navigator.share;
  row.addEventListener('click', (e) => {
    const b = (e.target as Element).closest<HTMLElement>('[data-send]');
    if (b === share) navigator.share({ title: words, text: words, url: link() }).catch(() => { /* the sheet was closed */ });
    else if (b instanceof HTMLAnchorElement) b.href = b.dataset.send === 'whatsapp'
      ? `https://wa.me/?text=${encodeURIComponent(`${words}: ${link()}`)}`
      : `https://t.me/share/url?url=${encodeURIComponent(link())}&text=${encodeURIComponent(words)}`;
  });
}
