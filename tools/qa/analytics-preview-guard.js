/*
 * Browser check: a page under /preview/ (or /embed/) served from the PRODUCTION hostname must never contact Google.
 *
 *   node tools/qa/analytics-preview-guard.js
 *
 * Fail-closed: every request to a Google collection or library endpoint is ABORTED and counted, so nothing can reach Google
 * from this test even if the guard were missing. Production is simulated by mapping nashiktourism.com to the local server
 * (Chromium host-resolver rule) and served by a throw-away local static server started here on a free port. That server answers
 * the private test paths with the homepage markup (which carries the real analytics block), so the page that runs analytics.js
 * is exactly a normal page, only at a /preview/ or /embed/ path. Nothing is written to the site and no hit is sent to production.
 * The control runs the same page at an ordinary path and expects the library to be requested (and refused), so a pass here
 * cannot be a blind test.
 */
const { chromium } = require('playwright');
const http = require('http');
const fs = require('fs');
const path = require('path');
const ROOT = path.join(__dirname, '..', '..', 'nashiktourism');
const TYPES = { '.html': 'text/html; charset=utf-8', '.js': 'text/javascript', '.css': 'text/css', '.json': 'application/json', '.webp': 'image/webp', '.png': 'image/png', '.svg': 'image/svg+xml', '.ico': 'image/x-icon' };
const FAKE = /^\/(preview\/|embed\/|blog\/qa-analytics-control\/)/i;   // paths that do not exist on disk: answered with the homepage
function serve(req, res) {
  let p = decodeURIComponent(req.url.split('?')[0]);
  let file = FAKE.test(p) ? path.join(ROOT, 'index.html') : path.join(ROOT, p);
  if (!file.startsWith(ROOT)) { res.writeHead(403); return res.end(); }
  if (fs.existsSync(file) && fs.statSync(file).isDirectory()) { file = path.join(file, 'index.html'); }
  if (!fs.existsSync(file)) { res.writeHead(404); return res.end('not found'); }
  res.writeHead(200, { 'content-type': TYPES[path.extname(file)] || 'application/octet-stream' });
  fs.createReadStream(file).pipe(res);
}
let PROD = '';
const RULES = 'MAP nashiktourism.com 127.0.0.1';
const GOOGLE = /googletagmanager\.com|google-analytics\.com|analytics\.google\.com|doubleclick\.net|googleadservices\.com|google\.com\/(ccm|pagead|g\/collect)|stats\.g\.doubleclick\.net/;

let pass = 0, fail = 0;
function ok(cond, name, detail) {
  if (cond) { pass++; console.log('  PASS  ' + name); }
  else { fail++; console.log('  FAIL  ' + name + (detail !== undefined ? '   -> ' + JSON.stringify(detail) : '')); }
}

async function run(browser, path, label, expectBlocked) {
  const ctx = await browser.newContext();
  const attempts = [];
  await ctx.route(GOOGLE, r => { attempts.push(r.request().url()); r.abort('blockedbyclient'); });
  await ctx.route(/res\.cloudinary\.com|images\.unsplash\.com|fonts\.(googleapis|gstatic)\.com/, r => r.abort());
  await ctx.addInitScript(() => Object.defineProperty(navigator, 'webdriver', { get: () => false }));   // so only the path decides
  const page = await ctx.newPage();
  await page.goto(PROD + path);
  await page.waitForFunction(() => window.NTA && window.NTA.state);
  const accept = page.locator('#nt-consent [data-nt-consent=accept]');
  if (await accept.count()) { await accept.click(); }
  await page.waitForTimeout(500);
  const state = await page.evaluate(() => window.NTA.state());
  const dl = await page.evaluate(() => Array.from(window.dataLayer || [], e => Array.from(e)[0] + ':' + Array.from(e)[1]));
  if (expectBlocked) {
    ok(state.blocked === 'path', label + ': blocked as "path"', state);
    ok(attempts.length === 0, label + ': after Accept, zero requests to any Google endpoint', attempts);
    ok(!dl.some(e => /^(config|event):(page_view|[a-z_]+)$/.test(e) && !/consent/.test(e)), label + ': no config or event queued', dl);
    ok(await page.evaluate(() => window.NTA.track('probe', { a: 1 })) === false, label + ': NTA.track refuses');
  } else {
    ok(state.blocked === null, label + ' (control): not blocked', state);
    ok(attempts.length > 0, label + ' (control): the library IS requested, and was refused by the fail-closed route', attempts);
  }
  await ctx.close();
}

(async () => {
  const server = http.createServer(serve);
  await new Promise(r => server.listen(0, '127.0.0.1', r));
  PROD = 'http://nashiktourism.com:' + server.address().port;
  const browser = await chromium.launch({ args: ['--host-resolver-rules=' + RULES, '--no-proxy-server'] });
  console.log('\n[1] private paths on the production host send nothing');
  await run(browser, '/preview/bc-0123456789ab/', 'production host, /preview/bc-0123456789ab/', true);
  await run(browser, '/preview/', 'production host, /preview/', true);
  await run(browser, '/PREVIEW/bc-0123456789ab/', 'production host, upper-case /PREVIEW/', true);
  await run(browser, '/embed/kumbh-2027-dates/', 'production host, /embed/kumbh-2027-dates/', true);
  console.log('\n[2] control: an ordinary path on the production host would send');
  await run(browser, '/blog/qa-analytics-control/', 'production host, ordinary path', false);
  await browser.close();
  server.close();
  console.log('\n%d passed, %d failed', pass, fail);
  process.exit(fail ? 1 : 0);
})();
