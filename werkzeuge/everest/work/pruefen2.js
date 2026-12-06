// Bilder der Startansicht (Kopf, Profil, Karte), Bergstrecken-Hinweis, Tabelle „Ohne Höhenmeter“ mit Höhenlage (D.lage), Zuschauer-
// Tabelle mit dem Start, „Woher die Zahlen kommen“. Server wie pruefen.js (8797). NODE_PATH=/opt/node-tools/node_modules node pruefen2.js
const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  const ctx = await b.newContext({ viewport: { width: 393, height: 852 }, deviceScaleFactor: 2 });
  const p = await ctx.newPage(); const fehler = [];
  p.on('console', m => { if (m.type() === 'error') fehler.push(m.text()); }); p.on('pageerror', e => fehler.push(e.message));
  await p.goto('http://localhost:8797/everest/', { waitUntil: 'networkidle' }); await p.waitForTimeout(1500);
  if (await p.isVisible('#run-close')) { await p.click('#run-close'); await p.waitForTimeout(600); }
  await p.screenshot({ path: 'shots/start_kopf.png' });
  for (const [y, n] of [[500, 'start_profil'], [1000, 'start_weiter']]) { await p.evaluate(y => window.scrollTo(0, y), y); await p.waitForTimeout(600); await p.screenshot({ path: `shots/${n}.png` }); }
  console.log('Berg-Hinweis:', await p.evaluate(() => [...document.querySelectorAll('.berg-note')].filter(e => !e.hidden).map(e => e.textContent)[0]));
  // Ohne Höhenmeter: in 4310 m / auf Meereshöhe
  const bahn = await p.evaluate(() => { const r = { titel: document.getElementById('bahn-titel').textContent, m: document.getElementById('bahn-m').textContent,
    lage: document.getElementById('bahn-lage').textContent, knopf: [...document.querySelectorAll('[data-meer]')].map(b => b.textContent + ':' + b.getAttribute('aria-pressed')) };
    const b1 = document.querySelector('[data-meer="1"]'); if (b1) b1.click(); r.meerTitel = document.getElementById('bahn-titel').textContent; r.meerM = document.getElementById('bahn-m').textContent;
    const b0 = document.querySelector('[data-meer="0"]'); if (b0) b0.click(); return r; });
  console.log('Ohne Höhenmeter:', JSON.stringify(bahn));
  await p.evaluate(() => document.getElementById('bahn-titel').scrollIntoView({ block: 'center' })); await p.waitForTimeout(500);
  await p.screenshot({ path: 'shots/ohne_hoehenmeter_lage.png' });
  const z = await p.evaluate(() => { const s = [...document.querySelectorAll('section')].find(x => /Zuschauer/.test(x.getAttribute('aria-label') || x.dataset.t || ''));
    if (!s) return null; const k = s.querySelector('.klapp-kopf'); if (k && k.getAttribute('aria-expanded') !== 'true') k.click(); return s.id; });
  await p.waitForTimeout(800);
  if (z) { await p.evaluate(id => document.getElementById(id).scrollIntoView(), z); await p.waitForTimeout(500); await p.screenshot({ path: 'shots/zuschauer_start.png' }); }
  console.log('Zuschauer-Abschnitt', z, '| Plan:', await p.evaluate(() => (document.getElementById('plan-note') || {}).textContent));
  const id = await p.evaluate(() => { const s = document.getElementById('hm-methods').closest('section'); const k = s.querySelector('.klapp-kopf');
    if (k && k.getAttribute('aria-expanded') !== 'true') k.click(); return s.id; });
  await p.waitForTimeout(800);
  console.log('Höhenmeter je Messart:', await p.evaluate(() => [...document.querySelectorAll('#hm-methods tr')].map(r => r.textContent.trim().replace(/\s+/g, ' ')).join(' | ')));
  await p.evaluate(id => document.getElementById(id).scrollIntoView(), id); await p.waitForTimeout(500);
  await p.screenshot({ path: 'shots/quellen.png' });
  console.log('Fehler:', fehler.length ? fehler : 'keine'); await b.close();
})();
