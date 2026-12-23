/*
 * The painted map (/kumbh-mela-2027/map/) in a real browser: it opens, answers the main questions, and tells the truth about time.
 *
 *   python3 tools/qa/serve.py 8099 &
 *   node tools/qa/kumbh-map.js [--base http://127.0.0.1:8099]
 *
 * Time: the browser's clock is set to before, during and after the temple notice and each bathing day. The dates are read from data/,
 * so nothing here goes out of date. The deeper checks (positions, zoom, walking, every screen in three languages) are in
 * docs/design/kumbh-map/check-*.js; they take minutes and are run when the map itself is changed.
 */
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');
const at = process.argv.indexOf('--base'), BASE = at > 0 ? process.argv[at + 1] : 'http://127.0.0.1:8099';
const URL_ = BASE + '/kumbh-mela-2027/map/', data = n => JSON.parse(fs.readFileSync(path.join(__dirname, '..', '..', 'data', n + '.json'), 'utf8'));
let pass = 0, fail = 0;
const ok = (name, cond, extra) => { cond ? pass++ : fail++; console.log((cond ? '  PASS  ' : '  FAIL  ') + name + (!cond && extra !== undefined ? '  [' + extra + ']' : '')); };

const facts = Object.fromEntries(data('facts').facts.map(f => [f.id, f]));
const snans = ['kumbh.snan.1', 'kumbh.snan.2', 'kumbh.snan.3.nashik', 'kumbh.snan.3.trimbak'].map(i => facts[i]).filter(f => ['verified', 'reported'].includes(f.status) && f.value).map(f => f.value);
const DAY = 864e5, noon = iso => new Date(iso + 'T12:00:00+05:30').getTime();

(async () => {
  const b = await chromium.launch();
  async function open(w, h, opts = {}) {
    const c = await b.newContext({ viewport: { width: w, height: h }, isMobile: w < 700, hasTouch: w < 700, reducedMotion: 'reduce', ...opts.context });
    // nothing outside the site is needed, so nothing outside can fail the run
    await c.route('**/*', r => r.request().url().startsWith(BASE) || /^(data|blob):/.test(r.request().url()) ? r.continue() : r.abort());
    const p = await c.newPage(); p.setDefaultTimeout(10000); p.problems = [];
    p.on('pageerror', e => p.problems.push(e.message));
    p.on('response', r => { if (r.status() >= 400) p.problems.push(r.status() + ' ' + r.url()); });
    if (opts.time) await p.clock.setFixedTime(new Date(opts.time));
    await p.goto(URL_, { waitUntil: 'load' });
    await p.waitForSelector('.boards');
    return p;
  }
  const home = async p => { for (let i = 0; i < 6 && !await p.locator('.boards').isVisible(); i++) await p.locator('#bk').click(); };
  const jobs = [];

  for (const [w, h] of [[1280, 900], [390, 844], [320, 640]]) jobs.push((async () => {
    const p = await open(w, h);
    ok(w + ' the plain text has given way to the map menu', await p.locator('#static').count() === 0 && await p.locator('.bd').count() === 4);
    ok(w + ' the painting is there', await p.locator('#cm').evaluate(e => e.decode().then(() => e.naturalWidth > 1000)));
    ok(w + ' leads back to the site', await p.locator('#src nav a').count() === 2);
    const notice = p.locator('#nt-consent');
    ok(w + ' the analytics notice asks and fits', await notice.isVisible() && await notice.evaluate(e => { const q = e.getBoundingClientRect(); return q.left >= 0 && q.right <= innerWidth && q.top >= 0 && q.bottom <= innerHeight; }));
    await p.click('[data-nt-consent=decline]');
    ok(w + ' the notice goes away', !await notice.isVisible());
    await p.click('[data-t=park]'); await p.click('.rows [data-r="0"]');
    const first = data('kumbh-map').parking.roads[0], text = await p.textContent('#body');
    ok(w + ' parking for a road', text.includes(first.outer) && text.includes(first.inner) && text.includes(first.ghat));
    await home(p); await p.click('[data-t=help]');
    ok(w + ' help shows 112', await p.locator('a[href="tel:112"]').isVisible());
    await home(p); await p.click('button[data-t=find]'); await p.fill('#q', 'kala ram mandir');
    ok(w + ' search forgives spelling', (await p.locator('.hits button').first().textContent()).includes('Kalaram'));
    await home(p);
    for (const [lang, word] of [['mr', 'कुंभ नकाशा'], ['hi', 'कुंभ नक्शा']]) {
      await p.click(`#lng [data-l=${lang}]`); await p.waitForFunction(l => document.documentElement.lang === l, lang);
      ok(w + ' in ' + lang, (await p.textContent('h1')).includes(word));
    }
    ok(w + ' nothing wider than the screen', await p.evaluate(() => document.documentElement.scrollWidth <= innerWidth + 1));
    ok(w + ' no errors', p.problems.length === 0, p.problems.join(' | '));
    await p.context().close();
  })());

  // where am I: the pilgrim stands on the map, and the page says how far
  jobs.push((async () => {
    const p = await open(390, 844, { context: { geolocation: { latitude: 20.00695, longitude: 73.79522 }, permissions: ['geolocation'] } });
    await p.click('[data-nt-consent=decline]'); await p.click('#me');
    await p.waitForSelector('#wk:not([hidden])', { state: 'attached' });
    ok('where am I', /Kalaram/.test(await p.textContent('.near')), await p.textContent('.near'));
    ok('where am I: no errors', p.problems.length === 0, p.problems.join(' | '));
    await p.context().close();
  })());

  // the temple notice: what this build knows, and what the browser does with it as time passes
  jobs.push((async () => {
    const html = await (await b.newContext().then(c => c.request.get(URL_))).text();
    const closed = JSON.parse(html.match(/CLOSED=(\{.*?\}),DAYS=/)[1]);
    const said = async time => { const p = await open(1280, 900, { time }); await p.click('[data-t=see]'); await p.click('.pl [data-p=tri]'); const t = await p.textContent('.warn'); await p.context().close(); return t; };
    if (closed.until) {
      ok('temple: closed while the notice is live', (await said(closed.until - 60e3)) === closed.now);
      ok('temple: the notice ends by itself', (await said(closed.until + 60e3)) === closed.then);
    } else {
      console.log('  NOTE  the temple notice is not live in this build; checking that it is gone');
      ok('temple: no old notice', (await said(Date.now())) === closed.then);
    }
  })());

  // bathing days: the day before, the day itself and the day after each one
  const over = async time => { const p = await open(1280, 900, { time }); await p.click('[data-t=snan]'); const l = await p.locator('.days button').evaluateAll(e => e.map(q => q.disabled)); await p.context().close(); return l; };
  jobs.push((async () => {
    for (const [i, d] of snans.entries()) for (const [name, shift] of [['before', -DAY], ['on', 0], ['after', DAY]]) {
      const now = noon(d) + shift, want = snans.map(q => noon(q) + DAY / 2 <= now), got = await over(now);
      ok(`snan ${i + 1}, ${name} the day: only days that are over are closed`, JSON.stringify(got) === JSON.stringify(want), got);
    }
  })());

  await Promise.all(jobs.map(j => j.catch(e => ok('ran to the end', false, e.message.slice(0, 300)))));
  await b.close();
  console.log(`\n${pass} passed, ${fail} failed`);
  process.exit(fail ? 1 : 0);
})();
