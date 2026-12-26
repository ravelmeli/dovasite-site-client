const { chromium } = require('playwright'); const D = '/tmp/claude-0/s/934350272840/scratchpad/gsv/';
const [w, h, m, z] = JSON.parse(process.argv[2]);
(async () => {
  const b = await chromium.launch(); setTimeout(() => { console.log(w, 'TROP LONG'); process.exit(2); }, 40000).unref(); const p = await b.newPage({ viewport: { width: w, height: h }, deviceScaleFactor: z || 1, isMobile: !!m, hasTouch: !!m });
  const er = []; p.on('pageerror', e => er.push(e.message.slice(0, 200))); p.on('console', c => c.type() == 'error' && er.push(c.text().slice(0, 160)));
  await p.goto('file://' + D + 'gsv-corrige.html'); await p.evaluate(() => { window._u = []; window.open = u => { window._u.push(decodeURIComponent(u.split('text=')[1])); }; }); await p.waitForTimeout(1500);
  const T = () => p.evaluate(() => { const W = document.documentElement.clientWidth; return { l: W, vue: innerWidth, large: Math.max(document.documentElement.scrollWidth, document.body.scrollWidth) - W, tete: Math.round(Math.max(...[...document.querySelectorAll('header *')].map(e => e.getBoundingClientRect().right)) - W), rarr: (document.body.innerText.match(/&\w+;/g) || []).length, vieux: (document.body.innerHTML.match(/info@|Biya|GSV-DLA-84291|Temps Réel|Real-Time/gi) || []).length }; });
  const o = { fr: await T() }; await p.screenshot({ path: D + 'k-' + w + '-haut.png' });
  await p.evaluate(() => { document.documentElement.style.scrollBehavior = 'auto'; document.querySelector('#suivi').scrollIntoView(); }); await p.waitForTimeout(500);
  await p.fill('#suivi input', 'GSV-DLA-12345'); await p.click('#suivi button[type=submit]'); await p.screenshot({ path: D + 'k-' + w + '-suivi.png' });
  const f = p.locator('#contact form'); await f.locator('input').nth(0).fill('Carine'); await f.locator('input').nth(1).fill('+237 600'); await f.locator('button[type=submit]').click(); await p.waitForTimeout(300); await p.evaluate(() => document.querySelector('#contact').scrollIntoView()); await p.waitForTimeout(300); await p.screenshot({ path: D + 'k-' + w + '-devis.png' });
  await p.locator('#tarifs button').nth(1).click(); await p.waitForTimeout(500); const d = p.locator('.fixed form').last(); await d.locator('input').nth(0).fill('Carine'); await d.locator('input').nth(1).fill('600'); await d.locator('button[type=submit]').click(); await p.waitForTimeout(400); await p.screenshot({ path: D + 'k-' + w + '-fenetre.png' });
  o.wa = await p.evaluate(() => window._u); await p.getByRole('button', { name: 'Fermer', exact: true }).click({ timeout: 4000 });
  await p.evaluate(() => scrollTo(0, 0)); await p.waitForTimeout(600); await p.locator('header button:visible', { hasText: /^EN$/ }).first().click(); await p.waitForTimeout(300); o.en = await T();
  console.log(w, JSON.stringify(o), er); await b.close();
})().catch(e => { console.log(w, 'ECHEC', e.message.slice(0, 600)); process.exit(1); });
