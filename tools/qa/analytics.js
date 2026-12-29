/*
 * Browser checks for the analytics loader and consent notice (nashiktourism/analytics.js).
 *
 *   python3 tools/qa/serve.py 8099 &
 *   node tools/qa/analytics.js [--port 8099]
 *
 * Google's library is never contacted: its URL is answered by a stub, and every request that reaches it is counted. The
 * production hostname is simulated by mapping nashiktourism.com to the local server (Chromium host-resolver rule), and the
 * automation flag is switched off for the scenarios that need to exercise sending.
 */
const { chromium } = require('playwright');
const args = process.argv.slice(2);
const PORT = (args.indexOf('--port') >= 0 ? args[args.indexOf('--port') + 1] : '8099');
const LOCAL = 'http://127.0.0.1:' + PORT;
const PROD = 'http://nashiktourism.com:' + PORT;
const WWW = 'http://www.nashiktourism.com:' + PORT;
const PREVIEW = 'http://abc123.nashik-preview.example:' + PORT;
const RULES = 'MAP nashiktourism.com 127.0.0.1, MAP www.nashiktourism.com 127.0.0.1, MAP abc123.nashik-preview.example 127.0.0.1';
const PNG = Buffer.from('iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mNkYPhfDwAChwGA60e6kgAAAABJRU5ErkJggg==', 'base64');

let pass = 0, fail = 0;
function ok(cond, name, detail) {
  if (cond) { pass++; console.log('  PASS  ' + name); }
  else { fail++; console.log('  FAIL  ' + name + (detail !== undefined ? '   -> ' + JSON.stringify(detail) : '')); }
}

async function context(browser, o) {
  o = o || {};
  const ctx = await browser.newContext({ viewport: { width: o.width || 1280, height: o.height || 900 }, isMobile: !!o.mobile, hasTouch: !!o.mobile });
  const seen = { gtag: 0, collect: 0 };
  await ctx.route(/googletagmanager\.com\/gtag\/js/, r => { seen.gtag++; r.fulfill({ status: 200, contentType: 'text/javascript', body: '/* stub */' }); });
  await ctx.route(/google-analytics\.com|analytics\.google\.com|doubleclick\.net/, r => { seen.collect++; r.fulfill({ status: 204, body: '' }); });
  await ctx.route(/res\.cloudinary\.com|images\.unsplash\.com|fonts\.(googleapis|gstatic)\.com/, r => r.fulfill({ status: 200, contentType: 'image/png', body: PNG }));
  if (o.mode) {   // flip the consent mode without rebuilding: patch the configuration as the inline block assigns it
    await ctx.addInitScript(m => {
      let v; Object.defineProperty(window, 'NT_ANALYTICS', { configurable: true, get: () => v, set: x => { x.mode = m; v = x; } });
    }, o.mode);
  }
  if (!o.automation) await ctx.addInitScript(() => Object.defineProperty(navigator, 'webdriver', { get: () => false }));
  if (o.gpc) await ctx.addInitScript(() => Object.defineProperty(navigator, 'globalPrivacyControl', { get: () => true }));
  return { ctx, seen };
}
const dl = page => page.evaluate(() => Array.from(window.dataLayer || [], e => Array.from(e)));
const events = (d, name) => d.filter(e => e[0] === 'event' && e[1] === name);
const st = page => page.evaluate(() => window.NTA && window.NTA.state && window.NTA.state());
const banner = page => page.locator('#nt-consent');

(async () => {
  const browser = await chromium.launch({ args: ['--host-resolver-rules=' + RULES, '--no-proxy-server'] });

  console.log('\n[1] where nothing may ever be sent');
  for (const [label, url, opts, expect] of [
    ['localhost', LOCAL + '/', { automation: false }, 'host'],
    ['a preview host (not on the allowlist; Cloudflare previews are *.pages.dev)', PREVIEW + '/', { automation: false }, 'host'],
    ['production host but an automated browser', PROD + '/', { automation: true }, 'automation'],
  ]) {
    const { ctx, seen } = await context(browser, opts);
    const page = await ctx.newPage();
    await page.goto(url); await page.waitForSelector('#nt-consent');
    const s = await st(page);
    ok(s.blocked === expect, label + ': blocked as "' + expect + '"', s);
    await banner(page).locator('[data-nt-consent=accept]').click();
    await page.waitForTimeout(300);
    ok(seen.gtag === 0 && seen.collect === 0, label + ': even after Accept, Google is never contacted', seen);
    const d = await dl(page);
    ok(events(d, 'page_view').length === 0 && !d.some(e => e[0] === 'config'), label + ': no config and no page_view queued', d.map(e => e[0] + ':' + e[1]));
    ok(await page.evaluate(() => window.NTA.track('x', { a: 1 })) === false, label + ': NTA.track refuses');
    await ctx.close();
  }

  console.log('\n[2] production, basic mode: nothing before a choice; Accept loads it; page_view once, address cleaned');
  {
    const { ctx, seen } = await context(browser);
    const page = await ctx.newPage();
    await page.goto(WWW + '/search/?q=john%40example.com%209876543210&utm_source=newsletter&utm_medium=email&fbclid=abc#top', { waitUntil: 'networkidle' });
    await page.waitForSelector('#nt-consent');
    let s = await st(page);
    ok(!s.blocked && s.consent === 'unset' && s.mode === 'basic', 'unset, not blocked, basic mode', s);
    ok(seen.gtag === 0, 'before a choice: Google library not requested', seen);
    let d = await dl(page);
    ok(d.length === 1 && d[0][0] === 'consent' && d[0][1] === 'default', 'only the consent defaults are queued', d.map(e => e[0] + ':' + e[1]));
    ok(['ad_storage', 'ad_user_data', 'ad_personalization', 'analytics_storage'].every(k => d[0][2][k] === 'denied'), 'all four permissions denied by default', d[0][2]);
    const b = await banner(page).boundingBox();
    const [a, c] = [await banner(page).locator('[data-nt-consent=accept]').boundingBox(), await banner(page).locator('[data-nt-consent=decline]').boundingBox()];
    ok(a.width === c.width && a.height === c.height, 'Accept and Decline are the same size', [a, c]);
    ok(await page.evaluate(() => document.querySelector('#nt-consent').getAttribute('role') === 'region' && !document.querySelector('#nt-consent').getAttribute('aria-modal')), 'a labelled region, not a modal');
    ok(await page.evaluate(() => document.activeElement === document.body), 'focus is not stolen on load');
    await banner(page).locator('[data-nt-consent=accept]').click();
    await page.waitForFunction(() => window.NTA.state && window.NTA.state().configured);
    ok(seen.gtag === 1, 'after Accept: Google library requested once', seen);
    d = await dl(page);
    const cfg = d.filter(e => e[0] === 'config');
    ok(cfg.length === 1, 'exactly one config call', cfg.length);
    ok(cfg[0][2].send_page_view === false && cfg[0][2].allow_google_signals === false && cfg[0][2].allow_ad_personalization_signals === false, 'page_view off in config, Google signals and ad personalisation off', cfg[0][2]);
    ok(cfg[0][2].page_location === 'http://www.nashiktourism.com:' + PORT + '/search/?utm_source=newsletter&utm_medium=email', 'page_location: no q, no fbclid, no fragment; campaign parameters kept', cfg[0][2].page_location);
    const pv = events(d, 'page_view');
    ok(pv.length === 1 && !/q=|fbclid|john/.test(JSON.stringify(pv[0])), 'one page_view, free of the search text', pv);
    ok(d.some(e => e[0] === 'consent' && e[1] === 'update' && e[2].analytics_storage === 'granted' && Object.keys(e[2]).length === 1), 'consent update grants analytics_storage only');
    ok(!(await banner(page).count()), 'notice closes');
    const stored = JSON.parse(await page.evaluate(() => localStorage.getItem('nt_consent')));
    ok(stored && stored.a === true && stored.v === 1 && /^\d{4}-/.test(stored.t), 'choice stored with version and time', stored);
    // returning visitor: no notice, loads at once, one page_view
    const p2 = await ctx.newPage();
    await p2.goto(WWW + '/blog/'); await p2.waitForFunction(() => window.NTA && window.NTA.state && window.NTA.state().configured);
    ok(!(await banner(p2).count()), 'returning visitor: no notice');
    ok(events(await dl(p2), 'page_view').length === 1, 'returning visitor: one page_view');
    await ctx.close();
  }

  console.log('\n[3] Decline: nothing is ever loaded; the choice is remembered; reopening works');
  {
    const { ctx, seen } = await context(browser);
    const page = await ctx.newPage();
    await page.goto(PROD + '/');
    await page.waitForSelector('#nt-consent');
    await banner(page).locator('[data-nt-consent=decline]').click();
    await page.reload({ waitUntil: 'networkidle' });
    ok(!(await banner(page).count()), 'after Decline the notice does not return');
    ok(seen.gtag === 0 && seen.collect === 0, 'Google never contacted', seen);
    const d = await dl(page);
    ok(!d.some(e => e[0] === 'config') && !events(d, 'page_view').length, 'nothing queued but the denied defaults');
    ok(await page.evaluate(() => window.NTA.track('x', {})) === false, 'NTA.track refuses without consent');
    // reopen from the footer
    const link = page.locator('footer [data-privacy-choices]');
    ok(await link.count() === 1, 'footer has one Privacy choices control');
    await link.focus(); await page.keyboard.press('Enter');
    await page.waitForSelector('#nt-consent');
    ok(/declined/.test(await banner(page).innerText()), 'reopened notice shows the current choice');
    ok(await page.evaluate(() => document.activeElement.getAttribute('data-nt-consent')) === 'decline', 'focus moves into the notice when the visitor opens it');
    ok(!(await page.evaluate(() => location.hash)), 'the footer link did not navigate away');
    await page.keyboard.press('Escape');
    ok(!(await banner(page).count()), 'Escape closes it');
    ok(await page.evaluate(() => document.activeElement.hasAttribute('data-privacy-choices')), 'focus returns to the footer control');
    // change to Accept
    await link.click(); await banner(page).locator('[data-nt-consent=accept]').click();
    await page.waitForFunction(() => window.NTA.state && window.NTA.state().configured);
    ok(seen.gtag === 1 && events(await dl(page), 'page_view').length === 1, 'switching to Accept loads it and sends one page_view');
    // and back: cookies removed
    await page.evaluate(() => { document.cookie = '_ga=GA1.1.1.1; path=/'; document.cookie = '_ga_H04PTE8QL1=x; path=/'; });
    await link.click(); await banner(page).locator('[data-nt-consent=decline]').click();
    ok((await page.evaluate(() => document.cookie)).indexOf('_ga') < 0, 'declining removes the _ga cookies');
    ok(await page.evaluate(() => window['ga-disable-G-H04PTE8QL1']) === true, 'ga-disable flag set');
    ok((await dl(page)).some(e => e[0] === 'consent' && e[1] === 'update' && e[2].analytics_storage === 'denied'), 'consent update denied queued');
    await ctx.close();
  }

  console.log('\n[4] Global Privacy Control counts as Decline; the owner flag silences the browser');
  {
    const { ctx, seen } = await context(browser, { gpc: true });
    const page = await ctx.newPage();
    await page.goto(PROD + '/'); await page.waitForTimeout(400);
    ok(!(await banner(page).count()), 'GPC: no notice');
    ok((await st(page)).consent === 'denied' && seen.gtag === 0, 'GPC: denied, nothing loaded', seen);
    await ctx.close();
    const o = await context(browser);
    const p = await o.ctx.newPage();
    await p.goto(PROD + '/?nt_internal=1&utm_source=x'); await p.waitForTimeout(300);
    ok((await st(p)).blocked === 'internal', '?nt_internal=1: internal');
    ok(!(await banner(p).count()) && o.seen.gtag === 0, 'internal: no notice, nothing loaded');
    ok(await p.evaluate(() => location.search) === '?utm_source=x', 'flag removed from the address, other parameters kept', await p.evaluate(() => location.search));
    await p.goto(PROD + '/blog/'); await p.waitForTimeout(200);
    ok((await st(p)).blocked === 'internal', 'internal flag persists across pages');
    await p.goto(PROD + '/?nt_internal=0'); await p.waitForSelector('#nt-consent');
    ok((await st(p)).blocked === null, '?nt_internal=0 clears it');
    await o.ctx.close();
  }

  console.log('\n[5] the one gate: scrubbing, repeats, once-only, held-until-consent');
  {
    const { ctx } = await context(browser);
    const page = await ctx.newPage();
    await page.goto(PROD + '/'); await page.waitForSelector('#nt-consent');
    ok(await page.evaluate(() => window.NTA.track('x')) === false, 'before consent: refused');
    // an AI-referral style event asked to be held, then consent arrives
    await page.evaluate(() => window.NTA.track('held_event', { a: 'b' }, { defer: true }));
    await banner(page).locator('[data-nt-consent=accept]').click();
    await page.waitForFunction(() => window.NTA.state && window.NTA.state().configured);
    let d = await dl(page);
    ok(events(d, 'held_event').length === 1, 'a deferred event is sent once, after Accept', events(d, 'held_event'));
    const r = await page.evaluate(() => {
      const out = {};
      out.a = window.NTA.track('t1', { email: 'a.b@example.com', note: 'call +91 98765 43210 now', url: 'https://example.org/x?token=1#f', path: '/blog/x/?a=1#h', id: '2026-12-14-closed', n: 3, obj: { a: 1 }, long: 'x'.repeat(300) });
      out.b = window.NTA.track('t1', { email: 'a.b@example.com', note: 'call +91 98765 43210 now', url: 'https://example.org/x?token=1#f', path: '/blog/x/?a=1#h', id: '2026-12-14-closed', n: 3, obj: { a: 1 }, long: 'x'.repeat(300) });
      out.c = window.NTA.track('t2', {}, { once: 'page', key: 'k' }); out.d = window.NTA.track('t2', {}, { once: 'page', key: 'k' }); out.e = window.NTA.track('t2', {}, { once: 'page', key: 'other' });
      out.f = window.NTA.track('t3', {}, { once: 'session', key: 'k' });
      return out;
    });
    ok(r.a === true && r.b === false, 'an identical event within 400 ms is dropped');
    ok(r.c === true && r.d === false && r.e === true, 'once:page is once per key');
    ok(r.f === true, 'once:session first time sends');
    d = await dl(page);
    const t1 = events(d, 't1')[0][2];
    ok(t1.email === '[email]' && t1.note === 'call [number] now', 'email and phone number redacted', t1);
    ok(t1.url === 'https://example.org/x' && t1.path === '/blog/x/', 'query strings and fragments stripped from URLs and paths', [t1.url, t1.path]);
    ok(t1.id === '2026-12-14-closed' && t1.n === 3, 'ids that are dates and plain numbers survive', t1);
    ok(!('obj' in t1) && t1.long.length === 100, 'objects dropped, strings capped at 100', Object.keys(t1));
    await page.reload(); await page.waitForFunction(() => window.NTA.state && window.NTA.state().configured);
    ok(await page.evaluate(() => window.NTA.track('t3', {}, { once: 'session', key: 'k' })) === false, 'once:session survives a reload');
    await ctx.close();
  }

  console.log('\n[6] AI referral: held until consent, once per session');
  {
    const { ctx } = await context(browser);
    const page = await ctx.newPage();
    await page.goto(PROD + '/blog/', { referer: 'https://chatgpt.com/' }); await page.waitForSelector('#nt-consent');
    ok(events(await dl(page), 'ai_referral').length === 0, 'nothing before consent');
    await banner(page).locator('[data-nt-consent=accept]').click();
    await page.waitForFunction(() => window.NTA.state && window.NTA.state().configured); await page.waitForTimeout(200);
    let d = await dl(page);
    ok(events(d, 'ai_referral').length === 1 && events(d, 'ai_referral')[0][2].ai_source === 'chatgpt.com', 'one ai_referral after Accept', events(d, 'ai_referral'));
    ok(d.some(e => e[0] === 'set' && e[1] === 'user_properties' && e[2].ai_referrer === 'chatgpt.com'), 'ai_referrer user property set');
    await page.goto(PROD + '/blog/', { referer: 'https://chatgpt.com/' }); await page.waitForFunction(() => window.NTA.state && window.NTA.state().configured); await page.waitForTimeout(200);
    ok(events(await dl(page), 'ai_referral').length === 0, 'a second page view in the same session does not repeat it');
    await ctx.close();
  }

  console.log('\n[7] advanced mode (simulated): loads at once, still denied, no cookies; Accept only updates consent');
  {
    const { ctx, seen } = await context(browser, { mode: 'advanced' });
    const page = await ctx.newPage();
    await page.goto(PROD + '/'); await page.waitForFunction(() => window.NTA.state && window.NTA.state().configured);
    let s = await st(page);
    ok(s.mode === 'advanced' && s.loaded && seen.gtag === 1, 'library requested before any choice', [s, seen]);
    let d = await dl(page);
    ok(!d.some(e => e[0] === 'consent' && e[1] === 'update'), 'no consent grant yet');
    ok(events(d, 'page_view').length === 1, 'one page_view (a cookieless ping while denied)');
    ok(/may still receive anonymous counts/.test(await banner(page).innerText()), 'the notice says so plainly');
    await banner(page).locator('[data-nt-consent=accept]').click(); await page.waitForTimeout(200);
    d = await dl(page);
    ok(events(d, 'page_view').length === 1 && seen.gtag === 1, 'Accept does not send a second page_view or load a second library');
    ok(d.some(e => e[0] === 'consent' && e[1] === 'update' && e[2].analytics_storage === 'granted'), 'analytics_storage granted');
    await ctx.close();
  }

  console.log('\n[8] layout: the notice is not in the way (360px) and the page does not overflow');
  {
    const { ctx } = await context(browser, { width: 360, height: 740, mobile: true });
    const page = await ctx.newPage();
    for (const p of ['/', '/kumbh-mela-2027/', '/privacy/']) {
      await page.goto(PROD + p); await page.waitForSelector('#nt-consent');
      const m = await page.evaluate(() => {
        const r = document.querySelector('#nt-consent').getBoundingClientRect();
        return { h: r.height, vh: innerHeight, left: r.left, right: r.right, vw: innerWidth, overflow: document.documentElement.scrollWidth > innerWidth };
      });
      ok(m.h < m.vh * 0.45 && m.left >= 0 && m.right <= m.vw && !m.overflow, p + ': notice ' + Math.round(m.h) + 'px of ' + m.vh + 'px, inside the viewport, no horizontal scroll', m);
    }
    await ctx.close();
  }

  console.log('\n[9] arrival from an Android app (the Google app): the source is kept as the app name, never "null/", and nothing else is kept');
  for (const [from, want] of [
    ['android-app://com.google.android.googlequicksearchbox/', 'android-app://com.google.android.googlequicksearchbox/'],
    ['android-app://com.example.app/https/example.org/private?token=1#x', 'android-app://com.example.app/'],
    ['https://www.google.com/search?q=secret', 'https://www.google.com/search'],
  ]) {
    for (const choice of ['accept', 'decline']) {
      const { ctx, seen } = await context(browser, { width: 360, height: 740, mobile: true });
      await ctx.addInitScript(r => Object.defineProperty(document, 'referrer', { get: () => r }), from);
      const page = await ctx.newPage();
      await page.goto(PROD + '/blog/'); await page.waitForSelector('#nt-consent');
      ok(seen.gtag === 0, from.slice(0, 40) + ': nothing requested before a choice', seen);
      await banner(page).locator('[data-nt-consent=' + choice + ']').click(); await page.waitForTimeout(200);
      const pv = events(await dl(page), 'page_view');
      if (choice === 'accept') {
        ok(pv.length === 1 && pv[0][2].page_referrer === want, 'after Accept: page_referrer is the clean source', pv);
      } else { ok(pv.length === 0 && seen.gtag === 0, 'after Decline: nothing sent', [pv, seen]); }
      await ctx.close();
    }
  }

  await browser.close();
  console.log('\n' + pass + ' passed, ' + fail + ' failed');
  process.exit(fail ? 1 : 0);
})();
