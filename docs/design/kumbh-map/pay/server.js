// The lock on the paid poster files. Runs on the server (Cloudflare Pages Functions), never in the visitor's browser.
// The print-quality art sits in a private bucket. It is sent only to a browser whose payment Razorpay itself confirms.
// Every check fails closed: a missing setting, an odd answer or a network error means "not paid".
export const PRICE = 9900; // paise, Rs 99. The browser never sends a price.
const DAYS = 30, PASS_SECONDS = 6 * 3600, WHAT = 'nashik-poster-files', API = 'https://api.razorpay.com/v1';
const BROWSER = '__Host-np-browser', ORDER = '__Host-np-order', PASS = '__Host-np-pass';
const enc = new TextEncoder();
const hex = b => [...new Uint8Array(b)].map(x => x.toString(16).padStart(2, '0')).join('');
const unhex = s => /^[0-9a-f]{64}$/.test(s) ? Uint8Array.from(s.match(/../g), h => parseInt(h, 16)) : null;
const sha = async s => hex(await crypto.subtle.digest('SHA-256', enc.encode(s)));
const hmacKey = secret => crypto.subtle.importKey('raw', enc.encode(secret), { name: 'HMAC', hash: 'SHA-256' }, false, ['sign', 'verify']);
const sign = async (secret, text) => hex(await crypto.subtle.sign('HMAC', await hmacKey(secret), enc.encode(text)));
const signed = async (secret, text, sig) => { const b = unhex(String(sig)); return !!b && crypto.subtle.verify('HMAC', await hmacKey(secret), b, enc.encode(text)); };
const cookie = (n, v, age) => `${n}=${v}; Path=/; Max-Age=${age}; Secure; HttpOnly; SameSite=Lax`;
const cookies = r => Object.fromEntries((r.headers.get('cookie') || '').split(/;\s*/).filter(Boolean).map(c => [c.slice(0, c.indexOf('=')), c.slice(c.indexOf('=') + 1)]));
const reply = (status, body, set = []) => { const h = new Headers({ 'content-type': 'application/json', 'cache-control': 'no-store', 'x-content-type-options': 'nosniff' }); set.forEach(c => h.append('set-cookie', c)); return new Response(JSON.stringify(body), { status, headers: h }); };
const ready = e => [e.RAZORPAY_KEY_ID, e.RAZORPAY_KEY_SECRET, e.SITE_ORIGIN].every(v => typeof v == 'string' && v) && typeof e.PASS_SECRET == 'string' && e.PASS_SECRET.length >= 32 && !!e.PRINTS;

export async function handle(request, env, { net = fetch, now = () => Date.now() } = {}) {
  const url = new URL(request.url), path = url.pathname.replace(/^\/api\/poster\//, '').replace(/\/$/, ''), jar = cookies(request), sec = () => Math.floor(now() / 1000);
  if (!ready(env)) return reply(503, { error: 'closed' });
  const razorpay = async (p, init = {}) => {
    const r = await net(API + p, { ...init, headers: { authorization: 'Basic ' + btoa(`${env.RAZORPAY_KEY_ID}:${env.RAZORPAY_KEY_SECRET}`), 'content-type': 'application/json' } });
    if (!r.ok) throw new Error('razorpay ' + r.status);
    return r.json();
  };
  // values we hand to the browser are signed for one purpose and tied to that browser
  const browser = /^[0-9a-f]{64}$/.test(jar[BROWSER] || '') ? jar[BROWSER] : '', who = browser && await sha('browser:' + browser);
  const seal = async (kind, text) => `${text}.${await sign(env.PASS_SECRET, `${kind}:${who}:${text}`)}`;
  const open = async (kind, v) => { const i = String(v || '').lastIndexOf('.'), text = i > 0 ? v.slice(0, i) : ''; return who && text && await signed(env.PASS_SECRET, `${kind}:${who}:${text}`, v.slice(i + 1)) ? text : ''; };
  const order = async () => { const o = await open('order', jar[ORDER]); return /^order_[A-Za-z0-9]{6,40}$/.test(o) ? o : ''; };
  const holds = async () => { const [o, exp] = (await open('pass', jar[PASS])).split('|'); return !!o && Number(exp) > sec(); };
  // the only thing that unlocks anything: Razorpay's own record of this order and its payment
  const confirmed = async id => {
    const o = await razorpay('/orders/' + id);
    if (o.id !== id || o.status !== 'paid' || o.amount !== PRICE || o.currency !== 'INR' || !(o.amount_paid >= PRICE) || o.notes?.what !== WHAT || o.notes?.browser !== who) return false;
    if (!(o.created_at > sec() - DAYS * 86400)) return false;
    const { items } = await razorpay(`/orders/${id}/payments`);
    // an order stays "paid" after a refund, so the payment itself is checked too
    return Array.isArray(items) && items.some(p => p.order_id === id && p.status === 'captured' && p.captured === true && p.amount >= PRICE && p.currency === 'INR' && p.amount_refunded === 0);
  };
  const passFor = async id => [cookie(PASS, await seal('pass', `${id}|${sec() + PASS_SECONDS}`), PASS_SECONDS)], none = [cookie(PASS, '', 0)];
  const wrong = () => request.headers.get('origin') !== env.SITE_ORIGIN || !(request.headers.get('content-type') || '').startsWith('application/json');
  try {
    if (path === 'order' && request.method === 'POST') {
      if (wrong()) return reply(403, { error: 'origin' });
      const old = await order();
      if (old && await confirmed(old).catch(() => false)) return reply(200, { paid: true }, await passFor(old));
      // an unpaid order is used again, so a slow UPI payment is never lost and nobody is asked to pay twice
      if (old) { const o = await razorpay('/orders/' + old); if (o.status !== 'paid' && o.amount === PRICE && o.notes?.browser === who && o.created_at > sec() - DAYS * 86400) return reply(200, { order: old, key: env.RAZORPAY_KEY_ID, amount: PRICE, currency: 'INR' }); }
      const b = browser || hex(crypto.getRandomValues(new Uint8Array(32)));
      if (!browser) return handle(new Request(request.url, { method: 'POST', headers: { origin: env.SITE_ORIGIN, 'content-type': 'application/json', cookie: `${BROWSER}=${b}` }, body: '{}' }), env, { net, now });
      const o = await razorpay('/orders', { method: 'POST', body: JSON.stringify({ amount: PRICE, currency: 'INR', receipt: 'np-' + hex(crypto.getRandomValues(new Uint8Array(12))), notes: { what: WHAT, browser: who } }) });
      if (!/^order_[A-Za-z0-9]{6,40}$/.test(o.id) || o.amount !== PRICE) throw new Error('order');
      return reply(200, { order: o.id, key: env.RAZORPAY_KEY_ID, amount: PRICE, currency: 'INR' }, [cookie(BROWSER, b, DAYS * 86400), cookie(ORDER, await seal('order', o.id), DAYS * 86400)]);
    }
    if (path === 'verify' && request.method === 'POST') {
      if (wrong()) return reply(403, { error: 'origin' });
      const id = await order(), d = await request.json().catch(() => ({})), pay = String(d?.razorpay_payment_id || '');
      if (!id || !/^pay_[A-Za-z0-9]{6,40}$/.test(pay) || !await signed(env.RAZORPAY_KEY_SECRET, `${id}|${pay}`, d.razorpay_signature)) return reply(402, { paid: false }, none);
      return await confirmed(id) ? reply(200, { paid: true }, await passFor(id)) : reply(402, { paid: false }, none);
    }
    if (path === 'status' && request.method === 'GET') { // also finishes a payment whose page was closed half way
      const id = await order();
      return id && await confirmed(id) ? reply(200, { paid: true }, await passFor(id)) : reply(200, { paid: false }, none);
    }
    const art = /^art\/([hd][0-3][0-3])$/.exec(path);
    if (art && request.method === 'GET') {
      if (!await holds()) return reply(402, { paid: false });
      const f = await env.PRINTS.get(art[1] + '.webp');
      if (!f) return reply(404, { error: 'missing' });
      return new Response(f.body, { headers: { 'content-type': 'image/webp', 'cache-control': 'private, no-store', 'x-content-type-options': 'nosniff', 'cross-origin-resource-policy': 'same-origin', 'x-robots-tag': 'noindex' } });
    }
    return reply(404, { error: 'not found' });
  } catch { return reply(502, { paid: false, error: 'try again' }); }
}
