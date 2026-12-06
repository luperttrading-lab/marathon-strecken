// Kopf der Seite (oben) und Karte in der Übersicht ohne Laufmodus. Server wie pruefen.js (8797).
const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  const p = await (await b.newContext({ viewport: { width: 393, height: 852 }, deviceScaleFactor: 2 })).newPage(); const fehler = [];
  p.on('console', m => { if (m.type() === 'error') fehler.push(m.text()); }); p.on('pageerror', e => fehler.push(e.message));
  await p.goto('http://localhost:8797/everest/', { waitUntil: 'networkidle' }); await p.waitForTimeout(1500);
  if (await p.isVisible('#run-close')) { await p.click('#run-close'); await p.waitForTimeout(600); }
  await p.evaluate(() => window.scrollTo(0, 0)); await p.waitForTimeout(800);
  await p.screenshot({ path: 'shots/oben.png' });
  await p.evaluate(() => { setPos(12000); }); await p.waitForTimeout(800);
  await p.screenshot({ path: 'shots/oben_km12_thukla.png' });
  console.log(await p.evaluate(() => [document.querySelector('.eyebrow')?.textContent, document.querySelector('h1')?.textContent, document.querySelector('.sub')?.textContent]));
  console.log('Fehler:', fehler.length ? fehler : 'keine'); await b.close();
})();
