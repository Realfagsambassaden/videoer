// Hjelpefunksjoner for sluttskjermredigering i YouTube Studio (lastes med eval i Studio-fanen av Claude).
// YT.open() åpner sluttskjermredigeringen, YT.collect() lister elementer som skal ha start = slutt − 5.05 s,
// YT.sel(i) velger element i, YT.setVideo(tittel) velger en bestemt video i videoelementet, YT.save() lagrer.
window.YT = (() => {
  const w = ms => new Promise(r => setTimeout(r, ms));
  const items = () => [...document.querySelectorAll('ytve-endscreen-editor-preview-overlay-item')];
  const panel = () => document.querySelector('ytve-endscreen-editor-options-panel');
  const cs = x => { const [m, s, f] = x.split(':').map(Number); return (m * 60 + s) * 100 + f };
  const fmt = c => { const t = Math.floor(c / 100); return Math.floor(t / 60) + ':' + String(t % 60).padStart(2, '0') + ':' + String(c % 100).padStart(2, '0') };
  const sel = async i => { const it = items()[i]; const r = it.getBoundingClientRect(); const o = { bubbles: true, clientX: r.x + r.width / 2, clientY: r.y + r.height / 2, pointerId: 1 };
    ['pointerdown', 'mousedown', 'pointerup', 'mouseup', 'click'].forEach(t => it.dispatchEvent(new (t.startsWith('pointer') ? PointerEvent : MouseEvent)(t, o))); await w(600) };
  const info = () => { const P = panel().innerText; const [a, b] = document.querySelectorAll('ytve-formatted-input input');
    return { type: P.split('\n')[1], mal: P.includes('Video: ') ? P.split('Video: ')[1].split('\n')[0] : P.includes('Spilleliste: ') ? P.split('Spilleliste: ')[1].split('\n')[0] : '', a: a.value, b: b.value } };
  return {
    w, sel, info,
    async open() { await w(4000); const row = [...document.querySelectorAll('div')].find(e => e.children.length < 4 && e.innerText && e.innerText.trim() === 'Sluttskjerm'); let p = row; while (p && !p.querySelector('button')) p = p.parentElement; p.querySelector('button').click(); await w(3500); return items().length },
    async list() { const out = []; for (let i = 0; i < items().length; i++) { await sel(i); const x = info(); out.push([i, x.type, x.mal, x.a + '-' + x.b]) } return out },
    async collect() { const out = [], seen = new Set(); for (let i = 0; i < items().length; i++) { await sel(i); const x = info(); const key = x.type + x.mal + x.b; const d = cs(x.b) - cs(x.a);
        if (!seen.has(key) && (d > 520 || d < 505)) out.push([i, fmt(cs(x.b) - 505), x.type + ' ' + x.mal]); seen.add(key) } return out },
    async setVideo(tittel) { for (let i = 0; i < items().length; i++) { await sel(i); if (info().type === 'Videoelement') break }
      [...panel().querySelectorAll('*')].find(e => e.children.length === 0 && e.innerText && e.innerText.trim() === 'Velg en bestemt video').click(); await w(2500);
      const dlg = [...document.querySelectorAll('tp-yt-paper-dialog,ytcp-dialog')].find(d => d.offsetParent && d.innerText.includes('Velg en bestemt video'));
      const inp = dlg.querySelector('input'); inp.focus(); document.execCommand('insertText', false, tittel); inp.dispatchEvent(new KeyboardEvent('keydown', { key: 'Enter', code: 'Enter', keyCode: 13, bubbles: true })); await w(3000);
      [...document.querySelectorAll('ytcp-entity-card')].find(e => e.offsetParent && e.innerText.includes(tittel)).click(); await w(2000); return info().mal },
    async save() { await w(800); const L = [...document.querySelectorAll('ytcp-button')].find(x => x.innerText.trim() === 'Lagre'); const d = L.hasAttribute('disabled'); L.click(); await w(5000);
      return 'disabled:' + d + ' panel:' + !!panel() + (document.body.innerText.includes('minst fem sekunder') ? ' FEM-SEK-FEIL' : '') }
  };
})();
'YT lastet';
