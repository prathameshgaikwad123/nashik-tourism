/*
 * Horizontal-overflow scan of every page in sitemap.xml, at phone, tablet and desktop widths.
 *
 *   python3 tools/qa/serve.py 8099 &
 *   node tools/qa/overflow-scan.js [--base http://127.0.0.1:8099] [--widths 320,360,390,412,768,1024,1280,1920] [--pages /a/,/b/]
 *
 * A page fails when its document is wider than the viewport (documentElement.scrollWidth > clientWidth). On a phone that
 * stretches the layout (the fixed header and the Kumbh bar grow with it) or makes the page pan sideways. This is the class of bug
 * behind a long note inside a white-space: nowrap element. The report names the likely culprit: the widest element that is not
 * inside its own horizontal scroller, and any no-wrap text wider than the screen.
 *
 * Images from Cloudinary / Unsplash are replaced by a 1x1 PNG (layout comes from width/height attributes, not the file), and every
 * other external request is blocked, so the result does not depend on the network. Exit status 1 if any page overflows.
 */
const { chromium } = require('playwright');
const { widthWorkers, mapWidths } = require('./width-workers');
const fs = require('fs');
const path = require('path');
const args = process.argv.slice(2);
const arg = (n, d) => { const i = args.indexOf('--' + n); return i >= 0 ? args[i + 1] : d; };
const BASE = arg('base', 'http://127.0.0.1:8099');
const WIDTHS = arg('widths', '320,360,390,412,768,1024,1280,1920').split(',').map(Number);
const PNG = Buffer.from('iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mP8z8BQDwAEhQGAhKmMIQAAAABJRU5ErkJggg==', 'base64');

function sitemapPaths() {
  const xml = fs.readFileSync(path.join(__dirname, '..', '..', 'nashiktourism', 'sitemap.xml'), 'utf8');
  return [...xml.matchAll(/<loc>https:\/\/nashiktourism\.com([^<]*)<\/loc>/g)].map(m => m[1]);
}
const PAGES = arg('pages', null) ? arg('pages').split(',') : sitemapPaths();

(async () => {
  const browser = await chromium.launch();
  const workers = widthWorkers();
  console.log('Overflow QA: ' + WIDTHS.length + ' widths x ' + PAGES.length + ' pages; ' + workers + ' width workers');
  let results;
  try {
    results = await mapWidths(WIDTHS, workers, async (w) => {
    const bad = [];
    let checked = 0;
    const mobile = w < 700;
    const ctx = await browser.newContext({ viewport: { width: w, height: mobile ? 800 : 900 }, isMobile: mobile, hasTouch: mobile, deviceScaleFactor: 1 });
    try {
    await ctx.route('**/*', r => {
      const u = r.request().url();
      if (u.startsWith(BASE)) return r.continue();
      if (/res\.cloudinary\.com|images\.unsplash\.com/.test(u)) return r.fulfill({ status: 200, contentType: 'image/png', body: PNG });
      return r.abort();
    });
    const page = await ctx.newPage();
    for (const p of PAGES) {
      try { await page.goto(BASE + p, { waitUntil: 'load', timeout: 30000 }); } catch (e) { bad.push({ w, p, why: 'did not load: ' + String(e).slice(0, 80) }); continue; }
      await page.waitForTimeout(120);
      checked++;
      const r = await page.evaluate(() => {
        const W = document.documentElement.clientWidth, S = document.documentElement.scrollWidth;
        if (S <= W + 1) return null;
        const inScroller = e => { for (let a = e.parentElement; a && a !== document.body; a = a.parentElement) { const o = getComputedStyle(a).overflowX; if (o === 'auto' || o === 'scroll') return true; } return false; };
        const name = e => e.tagName.toLowerCase() + (e.id ? '#' + e.id : '') + (typeof e.className === 'string' && e.className ? '.' + e.className.trim().split(/\s+/).join('.') : '');
        const wide = [...document.querySelectorAll('body *')].map(e => ({ e, b: e.getBoundingClientRect(), s: getComputedStyle(e) }))
          .filter(x => x.s.position !== 'fixed' && x.b.width > 0 && x.b.right > W + 1 && !inScroller(x.e)).sort((a, b) => b.b.right - a.b.right).slice(0, 3)
          .map(x => name(x.e) + ' right=' + Math.round(x.b.right) + ' white-space=' + x.s.whiteSpace + ' "' + (x.e.textContent || '').trim().slice(0, 50) + '"');
        return { S, W, wide };
      });
      if (r) bad.push({ w, p, why: 'scrollWidth ' + r.S + ' > ' + r.W, wide: r.wide });
    }
    console.log('width ' + String(w).padEnd(5) + 'pages overflowing: ' + new Set(bad.map(x => x.p)).size);
    return { bad, checked };
    } finally { await ctx.close(); }
    });
  } finally { await browser.close(); }
  const bad = results.flatMap(r => r.bad);
  const checked = results.reduce((sum, r) => sum + r.checked, 0);
  if (!bad.length && checked !== WIDTHS.length * PAGES.length) throw new Error('Incomplete overflow coverage');
  console.log('\nchecked ' + checked + ' page loads (' + PAGES.length + ' pages x ' + WIDTHS.length + ' widths)');
  if (!bad.length) { console.log('No horizontal overflow.'); process.exit(0); }
  const byPage = {};
  bad.forEach(b => { (byPage[b.p] ||= []).push(b); });
  for (const [p, rows] of Object.entries(byPage)) {
    console.log('\nOVERFLOW ' + p + ' at widths ' + rows.map(r => r.w).join(', '));
    const first = rows[0]; console.log('   ' + first.why); (first.wide || []).forEach(x => console.log('   ' + x));
  }
  process.exit(1);
})();
