/*
 * Browser checks for the event layer (nashiktourism/site.js on top of /analytics.js): the right event, the right parameters,
 * exactly one event per click, nothing personal, nothing without consent.
 *
 *   python3 tools/qa/serve.py 8099 &
 *   node tools/qa/analytics-events.js [--port 8099]
 *
 * Same setup as analytics.js: nashiktourism.com is mapped to the local server, Google's library is a stub, form posts are answered
 * locally, and outbound links never leave the machine (the click is cancelled after the page's own handler has run).
 */
const { chromium } = require('playwright');
const args = process.argv.slice(2);
const PORT = (args.indexOf('--port') >= 0 ? args[args.indexOf('--port') + 1] : '8099');
const PROD = 'http://nashiktourism.com:' + PORT;
const PNG = Buffer.from('iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mNkYPhfDwAChwGA60e6kgAAAABJRU5ErkJggg==', 'base64');
const POST2 = '/blog/kaal-sarp-dosh-types-remedies-puja-trimbakeshwar/';
const POST3 = '/blog/kaal-sarp-dosh-puja-trimbakeshwar-pilgrim-guide/';
const POST1 = '/blog/trimbakeshwar-pilgrimage-guide-kaal-sarp-pitra-dosh-puja/';

let pass = 0, fail = 0;
function ok(cond, name, detail) {
  if (cond) { pass++; console.log('  PASS  ' + name); }
  else { fail++; console.log('  FAIL  ' + name + (detail !== undefined ? '   -> ' + JSON.stringify(detail) : '')); }
}

async function open(browser, consent, o) {
  o = o || {};
  const ctx = await browser.newContext({ viewport: { width: 1280, height: 900 } });
  await ctx.route(/googletagmanager\.com\/gtag\/js/, r => r.fulfill({ status: 200, contentType: 'text/javascript', body: '/* stub */' }));
  await ctx.route(/res\.cloudinary\.com|images\.unsplash\.com|fonts\.(googleapis|gstatic)\.com/, r => r.fulfill({ status: 200, contentType: 'image/png', body: PNG }));
  await ctx.route(/trimbakpurohit\.com|trimbakeshwarpandit\.org|trimbakeshwarpujapandit\.com|example-partner\.test|wa\.me|makemytrip|goibibo|tkqlhce\.com|dpbolvw\.net/, r => r.fulfill({ status: 200, contentType: 'text/html', body: '<p>external</p>' }));
  await ctx.route(/formspree\.io/, r => r.fulfill({ status: o.formStatus || 200, contentType: 'application/json', body: '{"ok":true}' }));
  await ctx.addInitScript(() => Object.defineProperty(navigator, 'webdriver', { get: () => false }));
  if (consent !== null) {
    await ctx.addInitScript(a => { try { localStorage.setItem('nt_consent', JSON.stringify({ v: 1, a: a, t: new Date().toISOString() })); } catch (e) { /* ignore */ } }, consent);
  }
  const page = await ctx.newPage();
  // let the page's own click handlers run, then stop the navigation so the event layer can be read
  await page.addInitScript(() => document.addEventListener('DOMContentLoaded', () => document.addEventListener('click', e => { if (e.target.closest && e.target.closest('a[href]')) e.preventDefault(); })));
  return { ctx, page };
}
async function ready(page, path) {
  await page.goto(PROD + path, { waitUntil: 'load' });
  await page.waitForFunction(() => window.NTA && window.NTA.state && window.NTA.state().configured, null, { timeout: 8000 });
}
const dl = page => page.evaluate(() => Array.from(window.dataLayer || [], e => Array.from(e)));
const ev = async (page, name) => (await dl(page)).filter(e => e[0] === 'event' && e[1] === name).map(e => e[2]);
const allEvents = async page => (await dl(page)).filter(e => e[0] === 'event' && e[1] !== 'page_view').map(e => e[1]);

(async () => {
  const browser = await chromium.launch({ args: ['--host-resolver-rules=MAP nashiktourism.com 127.0.0.1', '--no-proxy-server'] });

  console.log('\n[1] sponsored article: view once; partner click is a partner click, not a hotel click; the notice and own links are not');
  {
    const { ctx, page } = await open(browser, true);
    await ready(page, POST2);
    await page.waitForTimeout(300);
    const v = await ev(page, 'sponsor_article_view');
    ok(v.length === 1 && v[0].sponsor_id === 'beecodes' && v[0].content_id === 'kaal-sarp-dosh-types-remedies' && v[0].page_path === POST2, 'one sponsor_article_view with sponsor, content and path', v);
    ok((await ev(page, 'sponsor_impression')).length === 0, 'no impression event for the article itself');
    const before = (await allEvents(page)).length;
    await page.locator('.article-body a[rel~="sponsored"]').first().click();
    const pc = await ev(page, 'partner_click');
    ok(pc.length === 1, 'one partner_click per click', pc);
    ok(pc[0].sponsor_id === 'beecodes' && pc[0].content_id === 'kaal-sarp-dosh-types-remedies' && pc[0].link_domain === 'trimbakpurohit.com' && /^\/[^?#]*$/.test(pc[0].item_id) && pc[0].placement === 'article', 'partner_click parameters', pc[0]);
    ok((await ev(page, 'accommodation_click')).length === 0, 'a sponsor link is never an accommodation_click');
    ok((await allEvents(page)).length === before + 1, 'one click produced exactly one event');
    await page.locator('.article-body a[rel~="sponsored"]').first().click();
    ok((await ev(page, 'partner_click')).length === 1, 'a repeat click within 400 ms (a double-click) is one event');
    await page.waitForTimeout(500);
    await page.locator('.article-body a[rel~="sponsored"]').first().click();
    ok((await ev(page, 'partner_click')).length === 2, 'a later, separate click is a second event');
    // own links
    const own = page.locator('.spons-box a[href="/discover-nashik/trimbakeshwar/"]');
    await own.click();
    ok((await ev(page, 'destination_click')).length === 1 && (await ev(page, 'partner_click')).length === 2, 'the sponsored post\'s link to our own guide is a normal destination_click');
    const src = page.locator('.site-alert a[data-track="official_source_click"]');
    if (await src.count()) {
      await src.first().click();
      ok((await ev(page, 'official_source_click')).length === 1 && (await ev(page, 'partner_click')).length === 2, 'the closure notice\'s source link is an official_source_click, not a partner click');
    } else { console.log('  skip  closure notice not on this page in this build (see PR for the maintenance change)'); }
    await ctx.close();
  }

  console.log('\n[1b] third sponsored article: view and partner click use the correct content ID');
  {
    const { ctx, page } = await open(browser, true);
    await ready(page, POST3);
    const v = await ev(page, 'sponsor_article_view');
    ok(v.length === 1 && v[0].sponsor_id === 'beecodes' && v[0].content_id === 'kaal-sarp-dosh-puja-pilgrim-guide' && v[0].page_path === POST3, 'third article view is attributed to post 3', v);
    await page.locator('.article-body a[rel~="sponsored"]').first().click();
    const pc = await ev(page, 'partner_click');
    ok(pc.length === 1 && pc[0].sponsor_id === 'beecodes' && pc[0].content_id === 'kaal-sarp-dosh-puja-pilgrim-guide' && pc[0].link_domain === 'trimbakeshwarpujapandit.com' && pc[0].placement === 'article', 'third article partner click is attributed to post 3', pc);
    ok((await ev(page, 'accommodation_click')).length === 0, 'third article partner click is not an accommodation click');
    await ctx.close();
  }

  console.log('\n[2] /blog/ cards: impression after a continuous second at 50%; sponsor_click on the card');
  {
    const { ctx, page } = await open(browser, true);
    await ready(page, '/blog/');
    ok(await page.locator('a.gcard-spons').count() === 3 && await page.locator('a.gcard-spons[data-sponsor]').count() === 3, 'all three sponsored cards are marked');
    const card = page.locator('a.gcard-spons[href="' + POST3 + '"]');
    ok(await card.getAttribute('data-sponsor-content') === 'kaal-sarp-dosh-puja-pilgrim-guide', 'third card has the correct content ID');
    await card.evaluate(el => el.scrollIntoView({ block: 'center' }));
    await page.waitForTimeout(400);
    ok((await ev(page, 'sponsor_impression')).length === 0, 'no impression before a full second');
    await page.evaluate(() => window.scrollTo(0, 0)); await page.waitForTimeout(1300);
    ok((await ev(page, 'sponsor_impression')).length === 0, 'scrolled away within the second: no impression');
    await card.evaluate(el => el.scrollIntoView({ block: 'center' }));
    await page.waitForTimeout(1500);
    let imp = await ev(page, 'sponsor_impression');
    ok(imp.some(i => i.content_id === 'kaal-sarp-dosh-puja-pilgrim-guide') && imp.every(i => i.sponsor_id === 'beecodes' && i.placement === 'blog_card' && i.content_id), 'impression after the second, with sponsor, content and placement', imp);
    const n = imp.length;
    await page.evaluate(() => window.scrollTo(0, 0)); await card.evaluate(el => el.scrollIntoView({ block: 'center' })); await page.waitForTimeout(1500);
    ok((await ev(page, 'sponsor_impression')).length === n, 'the same card is counted once per page');
    const before = (await allEvents(page)).length;
    await card.click();
    const sc = await ev(page, 'sponsor_click');
    ok(sc.length === 1 && sc[0].placement === 'blog_card' && sc[0].sponsor_id === 'beecodes' && sc[0].content_id === 'kaal-sarp-dosh-puja-pilgrim-guide' && !('link_domain' in sc[0]), 'card click is one sponsor_click', sc);
    ok((await allEvents(page)).length === before + 1, 'and nothing else');
    ok((await ev(page, 'partner_click')).length === 0, 'it is not a partner click');
    await ctx.close();
  }

  console.log('\n[3] phone and WhatsApp (no such links exist yet: injected to prove the rules are ready)');
  {
    const { ctx, page } = await open(browser, true);
    await ready(page, '/about/');
    await page.evaluate(() => {
      const main = document.querySelector('main') || document.body;
      const add = (id, href, parent) => { const a = document.createElement('a'); a.id = id; a.href = href; a.textContent = id; (parent || main).appendChild(a); };
      add('tel', 'tel:+919876543210');
      add('wa', 'https://wa.me/919876543210?text=My%20name%20is%20Asha');
      add('chan', 'https://whatsapp.com/channel/0029VaXXXXXXXX');
      add('footwa', 'https://wa.me/919876543210', document.querySelector('footer'));
      add('affiliate', 'https://example-partner.test/hotels?aff=1');
    });
    const before = (await allEvents(page)).length;
    await page.locator('#tel').click();
    const ph = await ev(page, 'phone_click');
    ok(ph.length === 1 && ph[0].placement === 'content' && !/9876|\+91/.test(JSON.stringify(ph)), 'phone_click: one event, no number anywhere', ph);
    await page.locator('#wa').click();
    await page.locator('#chan').click();
    await page.locator('#footwa').click();
    const wa = await ev(page, 'whatsapp_click');
    ok(wa.length === 3 && wa[0].intent === 'chat' && wa[1].intent === 'channel' && wa[2].placement === 'footer', 'whatsapp_click x3 with intent and placement', wa);
    ok(!/9876|Asha|text=/.test(JSON.stringify(wa)), 'no number, name or message text in WhatsApp events');
    ok((await allEvents(page)).length === before + 4, 'four clicks, four events');
    await ctx.close();
  }

  console.log('\n[4] affiliate hotel links keep their event and are not mistaken for sponsor links');
  {
    const { ctx, page } = await open(browser, true);
    await ready(page, '/kumbh-mela-2027/');
    const a = page.locator('a[data-track="accommodation_click"]').first();
    if (await a.count()) {
      await a.click();
      const ac = await ev(page, 'accommodation_click');
      ok(ac.length === 1 && !('sponsor_id' in ac[0]) && ac[0].link_domain === 'booking.com' && ac[0].item_id === 'kumbh-hub-nashik', 'one tracked Booking.com accommodation_click', ac);
      ok((await ev(page, 'partner_click')).length === 0, 'no partner_click');
    } else { console.log('  skip  no affiliate link on this page'); }
    await ctx.close();
  }

  console.log('\n[5] trip enquiry: generate_lead only when the server accepts; nothing from the form');
  for (const [label, status, trap, want] of [['accepted', 200, '', 1], ['server error', 500, '', 0], ['spam trap filled', 200, 'x', 0]]) {
    const { ctx, page } = await open(browser, true, { formStatus: status });
    await ready(page, '/kumbh-mela-2027/plan-my-trip/');
    await page.evaluate(t => {
      const f = document.querySelector('#enquiryForm');
      const set = (n, v) => { const el = f.querySelector('[name="' + n + '"]'); if (el) el.value = v; };
      set('name', 'Asha Kulkarni'); set('phone', '+91 98765 43210'); set('email', 'asha@example.com'); set('_gotcha', t);
      f.dispatchEvent(new Event('submit', { cancelable: true, bubbles: true }));
    }, trap);
    await page.waitForTimeout(600);
    const gl = await ev(page, 'generate_lead');
    ok(gl.length === want, label + ': ' + want + ' generate_lead', gl);
    if (want) {
      ok(gl[0].lead_type === 'trip_enquiry' && gl[0].page_path === '/kumbh-mela-2027/plan-my-trip/' && Object.keys(gl[0]).sort().join() === 'lead_type,page_path', 'only lead_type and page_path', gl[0]);
    }
    ok(!/Asha|98765|example\.com|Kulkarni/.test(JSON.stringify(await dl(page))), label + ': no form value anywhere in the dataLayer');
    ok((await ev(page, 'enquiry_submit')).length === 0, label + ': the retired enquiry_submit is not sent');
    if (want) {   // a second submit on the same page must not count again
      await page.evaluate(() => { const f = document.querySelector('#enquiryForm'); f.hidden = false; f.dispatchEvent(new Event('submit', { cancelable: true, bubbles: true })); });
      await page.waitForTimeout(500);
      ok((await ev(page, 'generate_lead')).length === 1, 'a repeat submit on the same page is not a second lead');
    }
    await ctx.close();
  }

  console.log('\n[5b] trip enquiry before the consent answer: held, sent once only if the visitor then accepts');
  for (const [label, choice, want] of [['then accepts', 'accept', 1], ['then declines', 'decline', 0]]) {
    const { ctx, page } = await open(browser, null);
    await page.goto(PROD + '/kumbh-mela-2027/plan-my-trip/', { waitUntil: 'load' }); await page.waitForSelector('#nt-consent');
    await page.evaluate(() => {
      const f = document.querySelector('#enquiryForm');
      const set = (n, v) => { const el = f.querySelector('[name="' + n + '"]'); if (el) el.value = v; };
      set('name', 'Asha Kulkarni'); set('phone', '+91 98765 43210');
      f.dispatchEvent(new Event('submit', { cancelable: true, bubbles: true }));
      f.hidden = false; f.dispatchEvent(new Event('submit', { cancelable: true, bubbles: true }));   // a double submit is still one lead
    });
    await page.waitForTimeout(600);
    ok((await ev(page, 'generate_lead')).length === 0, label + ': nothing sent before the answer');
    await page.locator('#nt-consent [data-nt-consent=' + choice + ']').click();
    await page.waitForTimeout(400);
    const gl = await ev(page, 'generate_lead');
    ok(gl.length === want, label + ': ' + want + ' generate_lead', gl);
    if (want) ok(gl[0].lead_type === 'trip_enquiry' && Object.keys(gl[0]).sort().join() === 'lead_type,page_path', 'only lead_type and page_path', gl[0]);
    ok(!/Asha|98765|Kulkarni/.test(JSON.stringify(await dl(page))), label + ': no form value anywhere in the dataLayer');
    await ctx.close();
  }

  console.log('\n[6] contact form: topic from a fixed list; privacy requests are not recorded');
  for (const [topic, status, want] of [['advertising', 200, 'advertising'], ['business_listing', 200, 'business_listing'], ['privacy', 200, null], ['advertising', 500, null]]) {
    const { ctx, page } = await open(browser, true, { formStatus: status });
    await ready(page, '/contact/');
    await page.evaluate(t => {
      const f = document.querySelector('#contactForm');
      f.querySelector('#subject').value = t;
      f.querySelector('#subject').dispatchEvent(new Event('change'));
      f.querySelector('#placement').value = 'sponsored-guide';
      const set = (n, v) => { const el = f.querySelector('[name="' + n + '"]'); if (el) el.value = v; };
      set('name', 'Ravi Patil'); set('email', 'ravi@example.org'); set('message', 'Call me on 9876543210 about my hotel');
      f.dispatchEvent(new Event('submit', { cancelable: true, bubbles: true }));
    }, topic);
    await page.waitForTimeout(600);
    const gl = await ev(page, 'generate_lead');
    ok(want ? (gl.length === 1 && gl[0].lead_type === 'contact' && gl[0].topic === want) : gl.length === 0, 'topic ' + topic + ' / server ' + status + ' -> ' + (want || 'no event'), gl);
    if (want) ok(gl[0] && gl[0].placement === (want === 'advertising' ? 'sponsored-guide' : undefined),
      'placement only for an accepted advertising lead');
    ok(!/Ravi|Patil|9876|example\.org|hotel/.test(JSON.stringify(await dl(page))), 'no form value in the dataLayer');
    await ctx.close();
  }

  console.log('\n[7] no consent, no events (declined and not yet answered)');
  for (const [label, consent] of [['declined', false], ['not yet answered', null]]) {
    const { ctx, page } = await open(browser, consent);
    await page.goto(PROD + POST2, { waitUntil: 'load' }); await page.waitForTimeout(600);
    await page.locator('.article-body a[rel~="sponsored"]').first().click();
    await page.evaluate(() => { const a = document.createElement('a'); a.href = 'tel:+919876543210'; a.id = 'tel'; a.textContent = 'call'; (document.querySelector('main') || document.body).appendChild(a); });
    await page.locator('#tel').click();
    const names = (await dl(page)).filter(e => e[0] === 'event' || e[0] === 'config' || e[0] === 'js').map(e => e[1]);
    ok(names.length === 0, label + ': nothing queued for Google', names);
    await ctx.close();
  }

  console.log('\n[8] consent given later: arrival events held while waiting are sent once, clicks before consent are not replayed');
  {
    const { ctx, page } = await open(browser, null);
    await page.goto(PROD + POST1, { waitUntil: 'load' }); await page.waitForSelector('#nt-consent');
    await page.locator('.article-body a[rel~="sponsored"]').first().click();      // before consent: dropped, never replayed
    await page.locator('#nt-consent [data-nt-consent=accept]').click();
    await page.waitForFunction(() => window.NTA.state().configured); await page.waitForTimeout(300);
    const v = await ev(page, 'sponsor_article_view');
    ok(v.length === 1 && v[0].content_id === 'kaal-sarp-pitra-dosh-puja-guide', 'sponsor_article_view sent once after Accept', v);
    ok((await ev(page, 'partner_click')).length === 0, 'the click made before consent is not sent afterwards');
    await ctx.close();
  }

  console.log('\n[9] Stay Finder: useful interaction, only page path, consent required');
  const stayPath = '/blog/where-to-stay-nashik-kumbh-mela/';
  for (const [label, consent] of [['accepted', true], ['declined', false], ['unanswered', null]]) {
    const { ctx, page } = await open(browser, consent);
    if (consent) await ready(page, stayPath);
    else await page.goto(PROD + stayPath, { waitUntil: 'load' });
    ok((await ev(page, 'stay_finder_used')).length === 0, label + ': opening the page alone is not tool use');
    await page.selectOption('#sf-area', {label: 'Trimbakeshwar'});
    await page.fill('#sf-search', 'private visitor search');
    await page.locator('#sf-reset').evaluate(e => e.click());
    await page.locator('.sf-row:visible input').first().evaluate(e => e.click());
    const before = (await allEvents(page)).length;
    await page.locator('.sf-row:visible a[data-stay-source]').first().evaluate(e => e.click());
    const uses = await ev(page, 'stay_finder_used');
    const clicks = await ev(page, 'stay_source_click');
    const exact = a => a.length === 1 && JSON.stringify(a[0]) === JSON.stringify({page_path: stayPath});
    ok(consent ? exact(uses) : uses.length === 0, label + ': only one permitted use event, page path only', uses);
    ok(consent ? exact(clicks) : clicks.length === 0, label + ': source click carries no property or URL', clicks);
    ok((await allEvents(page)).length === before + (consent ? 1 : 0), label + ': no duplicate affiliate or partner event');
    ok(!/private visitor search/.test(JSON.stringify(await dl(page))), label + ': search text absent from dataLayer');
    await ctx.close();
  }

  await browser.close();
  console.log('\n' + pass + ' passed, ' + fail + ' failed');
  process.exit(fail ? 1 : 0);
})();
