// Lager bilder av en chat (læreren til høyre, Claude til venstre) for hver tilstand i samtalen → tmp/chat_<n>.png (860x780)
const { chromium } = require('playwright');
const M = [
 ['b','Hva er løsningen av x² + 3x − 5 = 0?'],
 ['c','Med abc-formelen: x = (−3 ± √29)/2, altså x ≈ 1.19 eller x ≈ −4.19.'],
 ['b','ok takk'],
 ['c','Bare hyggelig! 😊'],
 ['b','hvorfor?'],
 ['c','Fordi vi fullfører kvadratet: (x + 3/2)² = 29/4.'],
 ['b','hvorfor??'],
 ['c','Hmm, hva er det du lurer på? 🤔'],
 ['b','HVORFOOOOOR???!!!'],
 ['c','Haha, den klassiske hvorfor-kjeden! Helt til bunns: (−3)·(−3) = 9. Minus ganger minus blir pluss.'],
 ['b','ah, nå skjønte jeg det!'],
 ['c','Så bra! Da kom vi helt til bunns 😄'],
 ['b','LOVE YOU!!! ❤️'],
 ['c','Haha, takk! ❤️ <mark>Det var gøy å grave helt ned til minus ganger minus sammen.</mark>'],
];
// tilstand: [antall meldinger, skriver-tekst i feltet eller null]
const Q='Hva er løsningen av x² + 3x − 5 = 0?';
const S = { t1:[0,Q.slice(0,7)], t2:[0,Q.slice(0,17)], t3:[0,Q.slice(0,26)], t4:[0,Q.slice(0,32)], s0:[0,Q], s1:[2], s2:[4], s3:[5], s4:[6], s5:[7], s6:[8], s7:[9], s8:[10], s9:[11], s10:[12], s11:[13], s12:[14] };
const css = `body{margin:0;width:860px;height:780px;background:#faf9f5;font:500 38px/1.3 'DejaVu Sans',sans-serif;color:#2b2a27;overflow:hidden}
#w{position:absolute;left:0;right:0;bottom:24px;padding:0 30px;display:flex;flex-direction:column;gap:26px}
.b{align-self:flex-end;max-width:640px;background:#e9e6dc;border-radius:30px;padding:18px 28px}
.c{align-self:flex-start;max-width:760px;display:flex;gap:16px}.c i{font-style:normal;color:#d97757;font-size:44px;line-height:1.1}
mark{background:#f4e04d;padding:0 4px;border-radius:6px}
.in{position:absolute;left:24px;right:24px;bottom:24px;border:2px solid #ddd8cc;border-radius:30px;background:#fff;padding:26px 28px;min-height:120px}
.cur{display:inline-block;width:3px;height:40px;background:#2b2a27;vertical-align:middle}
.h{position:absolute;top:60px;left:0;width:100%;text-align:center;font:400 54px Georgia,serif}.h i{font-style:normal;color:#d97757}`;
(async () => {
  const br = await chromium.launch({ executablePath: '/usr/bin/google-chrome' });
  const p = await br.newPage({ viewport: { width: 860, height: 780 } });
  for (const [k, [n, skriv]] of Object.entries(S)) {
    let h;
    if (skriv) h = `<div class="h"><i>✻</i> Hei, Ben</div><div class="in">${skriv}<span class="cur"></span></div>`;
    else h = '<div id="w">' + M.slice(0, n).map(([w, t]) => w == 'b' ? `<div class="b">${t}</div>` : `<div class="c"><i>✻</i><div>${t}</div></div>`).join('') + '</div>';
    await p.setContent(`<style>${css}</style>${h}`);
    await p.screenshot({ path: `tmp/chat_${k}.png` });
  }
  await br.close();
})();
