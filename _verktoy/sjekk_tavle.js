// Automatisk kontroll av tavla før levering (læreren 3. desember 2026: «Du skriver over innhold»).
// Går gjennom hele animasjonen og finner
//   1) tekst som ligger oppå annen tekst,
//   2) tekst som er klemt opp mot kartet øverst (mindre enn 40 px luft),
//   3) tekst der læreren står (fra klipp/plan.json).
// Bruk: node _verktoy/sjekk_tavle.js pde/<film> [steg i s, standard 0.2]
// Skriver én linje per problem (med tid i animasjonen) og avslutter med kode 1 hvis noe er funnet.
const {chromium} = require('playwright'); const fs = require('fs'); const path = require('path');
(async () => {
  const dir = process.argv[2], steg = parseFloat(process.argv[3] || '0.2');
  let plan = [];
  try { plan = JSON.parse(fs.readFileSync(path.join(dir, 'klipp/plan.json'))); } catch (e) {}
  const b = await chromium.launch(); const p = await b.newPage({viewport: {width: 1920, height: 1080}});
  await p.goto('file://' + path.resolve(dir, 'anim.html')); await p.waitForTimeout(800);
  const res = await p.evaluate(({steg, plan}) => {
    const L = window.S.reduce((s, x) => s + x[1], 0);
    const ut = []; let bokser = [], streker = [], sti = [], start = null;
    // fang opp alle streker som tegnes (linjer, kurver, piler, sirkler) for å finne tekst som ligger oppå en strek
    const T = (u, v) => { const m = g.getTransform(); return [m.a * u + m.c * v + m.e, m.b * u + m.d * v + m.f]; };
    const oB = g.beginPath.bind(g), oM = g.moveTo.bind(g), oL = g.lineTo.bind(g), oA = g.arc.bind(g), oS = g.stroke.bind(g);
    g.beginPath = () => { sti = []; start = null; oB(); };
    g.moveTo = (u, v) => { start = T(u, v); oM(u, v); };
    g.lineTo = (u, v) => { const q = T(u, v); if (start) sti.push([start, q]); start = q; oL(u, v); };
    g.arc = (u, v, r, a0, a1, ccw) => { const n = 16; let prev = null; for (let i = 0; i <= n; i++) { const a = a0 + (Math.min(a1, a0 + 2 * Math.PI) - a0) * i / n; const q = T(u + r * Math.cos(a), v + r * Math.sin(a)); if (prev) sti.push([prev, q]); prev = q; } start = prev; oA(u, v, r, a0, a1, ccw); };
    g.stroke = () => { if (g.globalAlpha >= 0.35 && g.lineWidth >= 2.5) for (const sg of sti) streker.push(sg); oS(); };
    const otx = tx;
    window.tx = function (s, x, y, sz, col, alpha = 1, skriv = 1, align = 'left') {
      const r = otx(s, x, y, sz, col, alpha, skriv, align);
      const a = alpha * g.globalAlpha * Math.min(1, skriv * 3);
      if (a >= 0.35 && String(s).trim() && !window.FLYGER) {   // FLYGER = tekst som bevisst flyr over tavla (f.eks. tall som raser inn i en matrise)
        const w = maal(s, sz); let x0 = x; if (align === 'center') x0 -= w / 2; if (align === 'right') x0 -= w;
        const m = g.getTransform();
        const P = [[x0, y - sz * 0.75], [x0 + w, y - sz * 0.75], [x0, y + sz * 0.22], [x0 + w, y + sz * 0.22]].map(([u, v]) => [m.a * u + m.c * v + m.e, m.b * u + m.d * v + m.f]);
        const xs = P.map(q => q[0]), ys = P.map(q => q[1]);
        bokser.push({s: String(s), x0: Math.min(...xs), x1: Math.max(...xs), y0: Math.min(...ys), y1: Math.max(...ys)});
      }
      return r;
    };
    const ben = t => { for (const q of plan) { if (t >= q.fra && t < (q.til ?? 1e9)) { const h = q.hoyde, m = q.midt; return {x0: m - 0.36 * h, x1: m + 0.40 * h, y0: 1080 - h + 0.12 * h, y1: 1080}; } } return null; };
    const over = (A, B) => Math.max(0, Math.min(A.x1, B.x1) - Math.max(A.x0, B.x0)) * Math.max(0, Math.min(A.y1, B.y1) - Math.max(A.y0, B.y0));
    for (let t = 0; t < L; t += steg) {
      bokser = []; streker = []; window.render(0, t);
      for (let i = 0; i < bokser.length; i++) {
        const A = bokser[i], aA = (A.x1 - A.x0) * (A.y1 - A.y0);
        if (A.y0 < 95 && A.x0 < 760) ut.push([t, 'klemt mot kartet', A.s]);
        const B0 = ben(t); if (B0 && over(A, B0) > 0.25 * aA) ut.push([t, 'bak læreren', A.s]);
        // strek gjennom teksten: summer lengden av strekene inne i boksen (litt krympet)
        {const bx = {x0: A.x0 + 4, x1: A.x1 - 4, y0: A.y0 + 6, y1: A.y1 - 4}; let inne = 0;
         for (const [[ax, ay], [bx2, by2]] of streker) { const n = Math.max(4, Math.ceil(Math.hypot(bx2 - ax, by2 - ay) / 3)); for (let k = 0; k < n; k++) { const u = (k + 0.5) / n, X = ax + (bx2 - ax) * u, Y = ay + (by2 - ay) * u; if (X > bx.x0 && X < bx.x1 && Y > bx.y0 && Y < bx.y1) inne += Math.hypot(bx2 - ax, by2 - ay) / n; } }
         if (inne > 0.35 * Math.min(A.x1 - A.x0, A.y1 - A.y0) + 6) ut.push([t, 'strek gjennom tekst', A.s]);}
        for (let j = i + 1; j < bokser.length; j++) {
          const B = bokser[j], aB = (B.x1 - B.x0) * (B.y1 - B.y0);
          if (A.s === B.s && Math.abs(A.x0 - B.x0) < 3 && Math.abs(A.y0 - B.y0) < 3) continue;   // samme tekst tegnet to ganger (glød)
          const ow = Math.min(A.x1, B.x1) - Math.max(A.x0, B.x0), oh = Math.min(A.y1, B.y1) - Math.max(A.y0, B.y0);
          if (over(A, B) > 0.12 * Math.min(aA, aB) || (ow > 12 && oh > 0.5 * Math.min(A.y1 - A.y0, B.y1 - B.y0))) ut.push([t, 'tekst oppå tekst', A.s + '  ×  ' + B.s]);
        }
      }
    }
    return ut;
  }, {steg, plan});
  // slå sammen like funn som følger etter hverandre
  const sam = [], siste = {}; for (const [t, k, s] of res) { const key = k + '|' + s, l = siste[key]; if (l && t - l.t1 <= steg * 1.5) l.t1 = t; else { const n = {t0: t, t1: t, k, s}; sam.push(n); siste[key] = n; } }
  sam.sort((a, b) => a.t0 - b.t0);
  for (const f of sam) console.log(`${f.t0.toFixed(1)}–${f.t1.toFixed(1)} s  ${f.k}: ${f.s}`);
  console.log(sam.length ? `${sam.length} problemer` : 'OK: ingen tekst oppå tekst, ved kartet eller bak læreren');
  await b.close(); process.exit(sam.length ? 1 : 0);
})();
