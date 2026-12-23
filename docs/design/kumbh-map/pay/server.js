// The lock on the paid poster files. Runs on the server (Cloudflare Pages Functions), never in the visitor's browser.
// The owner's choice: nobody who has paid should wait. The buyer sends the 12-digit UPI transaction ID and the files open at once,
// for that browser, and each number works once. A personal UPI QR cannot tell a website that money arrived, so a made-up number
// opens them too. The owner compares the numbers with Google Pay later on the desk page and closes the ones that never came;
// that browser then has to wait for the owner next time. A missing setting or an error keeps the files closed.
const DAYS = 30, BROWSER = '__Host-np-browser', DESK = '__Host-np-desk', DESK_SECONDS = 12 * 3600;
const enc = new TextEncoder();
const hex = b => [...new Uint8Array(b)].map(x => x.toString(16).padStart(2, '0')).join('');
const unhex = s => /^[0-9a-f]{64}$/.test(s) ? Uint8Array.from(s.match(/../g), h => parseInt(h, 16)) : null;
const random = n => hex(crypto.getRandomValues(new Uint8Array(n)));
const sha = async s => hex(await crypto.subtle.digest('SHA-256', enc.encode(s)));
const key = secret => crypto.subtle.importKey('raw', enc.encode(secret), { name: 'HMAC', hash: 'SHA-256' }, false, ['sign', 'verify']);
const sign = async (secret, text) => hex(await crypto.subtle.sign('HMAC', await key(secret), enc.encode(text)));
const signed = async (secret, text, sig) => { const b = unhex(String(sig)); return !!b && crypto.subtle.verify('HMAC', await key(secret), b, enc.encode(text)); };
const cookies = r => Object.fromEntries((r.headers.get('cookie') || '').split(/;\s*/).filter(Boolean).map(c => [c.slice(0, c.indexOf('=')), c.slice(c.indexOf('=') + 1)]));
const base = { 'cache-control': 'no-store', 'x-content-type-options': 'nosniff', 'x-robots-tag': 'noindex' };
const reply = (status, body, extra = {}) => new Response(JSON.stringify(body), { status, headers: { ...base, 'content-type': 'application/json', ...extra } });
const ready = e => typeof e.DESK_KEY == 'string' && e.DESK_KEY.length >= 24 && typeof e.SITE_ORIGIN == 'string' && !!e.SITE_ORIGIN && !!e.DB && !!e.PRINTS && /^[\w.-]+@[a-z]+$/i.test(e.UPI_ID || '') && !!e.UPI_NAME;

export async function handle(request, env, { now = () => Date.now() } = {}) {
  if (!ready(env)) return reply(503, { error: 'closed' });
  const path = new URL(request.url).pathname.replace(/^\/api\/poster\//, '').replace(/\/$/, ''), jar = cookies(request), t = Math.floor(now() / 1000), post = request.method === 'POST', get = request.method === 'GET';
  const same = request.headers.get('origin') === env.SITE_ORIGIN, q = (sql, ...a) => env.DB.prepare(sql).bind(...a);
  try {
    if (path === 'desk' || path.startsWith('desk/')) return await desk({ request, env, path, jar, t, post, get, same, q });
    const browser = /^[0-9a-f]{64}$/.test(jar[BROWSER] || '') ? jar[BROWSER] : '', id = browser && await sha('browser:' + browser);
    const row = id ? await q('SELECT * FROM orders WHERE id=?', id).first() : null, paid = !!row && row.sent > t - DAYS * 86400 && (row.state === 'paid' || row.state === 'waiting' && row.held === 0);
    const state = paid ? 'paid' : row?.state === 'waiting' || row?.state === 'refused' ? row.state : 'new';
    if (path === 'status' && get) return reply(200, { state, code: row && state !== 'new' ? row.code : undefined });
    if (path === 'paid' && post) {
      if (!same || !(request.headers.get('content-type') || '').startsWith('application/json')) return reply(403, { error: 'origin' });
      if (paid) return reply(200, { state: 'paid', code: row.code });
      const d = await request.json().catch(() => null), utr = typeof d?.utr == 'string' ? d.utr.replace(/\s/g, '') : '';
      if (!/^\d{12}$/.test(utr) || /^(\d)\1+$/.test(utr)) return reply(400, { error: 'number' });
      if (await q('SELECT 1 AS x FROM used WHERE utr=?', utr).first() || await q('SELECT 1 AS x FROM orders WHERE utr=? AND id<>?', utr, id || '-').first()) return reply(409, { error: 'used' });
      const b = browser || random(32), me = id || await sha('browser:' + b), code = row?.code || 'NP-' + random(3).toUpperCase();
      const held = row?.held || 0;
      // the number is spent in the same step that opens the files, so two people cannot use it together
      await env.DB.batch([q('INSERT INTO used (utr,at) VALUES (?,?)', utr, t), q("INSERT INTO orders (id,code,state,utr,sent,decided) VALUES (?,?,'waiting',?,?,NULL) ON CONFLICT(id) DO UPDATE SET state='waiting',utr=excluded.utr,sent=excluded.sent,decided=NULL", me, code, utr, t)]);
      return reply(200, { state: held ? 'waiting' : 'paid', code }, { 'set-cookie': `${BROWSER}=${b}; Path=/; Max-Age=${60 * 86400}; Secure; HttpOnly; SameSite=Lax` });
    }
    if (path === 'payee' && get) return reply(200, { upi: env.UPI_ID, name: env.UPI_NAME });
    if (path === 'qr' && get) { const f = await env.PRINTS.get('upi-qr.webp'); return f ? new Response(f.body, { headers: { ...base, 'content-type': 'image/webp' } }) : reply(404, { error: 'missing' }); }
    const art = /^art\/([hd][0-3][0-3])$/.exec(path);
    if (art && get) {
      if (!paid) return reply(402, { state });
      const f = await env.PRINTS.get(art[1] + '.webp');
      return f ? new Response(f.body, { headers: { ...base, 'content-type': 'image/webp', 'cache-control': 'private, no-store', 'cross-origin-resource-policy': 'same-origin' } }) : reply(404, { error: 'missing' });
    }
    return reply(404, { error: 'not found' });
  } catch { return reply(502, { error: 'try again' }); }
}

// ---------- the owner's desk: plain forms, no scripts
async function desk({ request, env, path, jar, t, post, get, same, q }) {
  const page = (body, status = 200, extra = {}) => new Response(`<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Payments to check</title><style>body{margin:0 auto;max-width:560px;padding:20px 16px 60px;font:17px/1.5 system-ui,sans-serif;color:#1a1a2e;background:#f1eee6}h1{font-size:24px;margin:0 0 6px}h2{font-size:18px;margin:32px 0 8px}.c{background:#fff;border-radius:14px;padding:16px;margin:14px 0}.u{font:700 26px/1.3 ui-monospace,monospace;letter-spacing:.04em}button,input[type=password]{font:700 17px system-ui;min-height:50px;border-radius:10px;border:1.5px solid #2d1b69;padding:0 18px;width:100%;box-sizing:border-box;background:#fff;color:#2d1b69}.y{background:#0f6948;border-color:#0f6948;color:#fff}label{display:flex;gap:10px;margin:12px 0}input[type=checkbox]{width:24px;height:24px;flex:none}form+form{margin-top:10px}small{color:#5a5140}</style>${body}`, { status, headers: { ...base, 'content-type': 'text/html; charset=utf-8', 'content-security-policy': "default-src 'none'; style-src 'unsafe-inline'; form-action 'self'; frame-ancestors 'none'; base-uri 'none'", 'referrer-policy': 'same-origin', ...extra } });
  const back = (extra = {}) => new Response(null, { status: 303, headers: { ...base, location: '/api/poster/desk', ...extra } });
  const [exp, sig] = String(jar[DESK] || '').split('.'), inside = Number(exp) > t && await signed(env.DESK_KEY, 'desk:' + exp, sig);
  if (post && !same) return page('<h1>Not allowed</h1>', 403);
  const form = post ? await request.formData() : null;
  if (path === 'desk/login' && post) {
    if (!await signed(env.DESK_KEY, 'login', await sign(String(form.get('key') || '-'), 'login'))) return page('<h1>Wrong password</h1><p><a href="/api/poster/desk">Try again</a></p>', 403);
    const e = String(t + DESK_SECONDS); return back({ 'set-cookie': `${DESK}=${e}.${await sign(env.DESK_KEY, 'desk:' + e)}; Path=/; Max-Age=${DESK_SECONDS}; Secure; HttpOnly; SameSite=Strict` });
  }
  if (!inside) return get && path === 'desk' ? page('<h1>Payments to check</h1><form method="post" action="/api/poster/desk/login"><p><input type="password" name="key" aria-label="Password" placeholder="Password" autocomplete="current-password" required></p><button>Open</button></form>') : page('<h1>Please sign in</h1><p><a href="/api/poster/desk">Sign in</a></p>', 403);
  if (post) {
    const code = String(form.get('code') || ''), utr = String(form.get('utr') || '');
    // the number is matched again here, so a buyer cannot swap it between your look and your tap
    if (path === 'desk/approve' && form.get('seen') === 'yes' && await q("SELECT 1 AS x FROM orders WHERE code=? AND utr=? AND state='waiting'", code, utr).first())
      await q("UPDATE orders SET state='paid',held=0,decided=? WHERE code=? AND utr=? AND state='waiting'", t, code, utr).run();
    if (path === 'desk/refuse') if (await q("SELECT 1 AS x FROM orders WHERE code=? AND utr=? AND state='waiting'", code, utr).first())
      await env.DB.batch([q("UPDATE orders SET state='refused',held=1,utr=NULL,decided=? WHERE code=? AND utr=? AND state='waiting'", t, code, utr), q('DELETE FROM used WHERE utr=?', utr)]); // free again, in case it was a typing mistake
    if (path === 'desk/close') await q("UPDATE orders SET state='closed',utr=NULL,decided=? WHERE code=? AND state='paid'", t, code).run();
    return back();
  }
  if (!get || path !== 'desk') return page('<h1>Not found</h1>', 404);
  const when = s => new Date(s * 1000).toLocaleString('en-IN', { timeZone: 'Asia/Kolkata', day: 'numeric', month: 'short', hour: 'numeric', minute: '2-digit' });
  const wait = (await q("SELECT code,utr,sent,held FROM orders WHERE state='waiting' ORDER BY sent LIMIT 100").all()).results, done = (await q("SELECT code,utr,decided FROM orders WHERE state='paid' ORDER BY decided DESC LIMIT 30").all()).results;
  const f = (a, r, body) => `<form method="post" action="/api/poster/desk/${a}"><input type="hidden" name="code" value="${r.code}"><input type="hidden" name="utr" value="${r.utr}">${body}</form>`;
  return page(`<h1>${(await q("SELECT COUNT(*) AS n FROM orders WHERE state='waiting'").first()).n} to check</h1><p>These buyers already have their files. When you have time, look for each UPI transaction ID in Google Pay.</p>${wait.map(r => `<div class="c"><div class="u">${r.utr.replace(/(\d{4})(?=\d)/g, '$1 ')}</div><small>Order ${r.code}, ${when(r.sent)}${r.held ? '. <b>Waiting for you:</b> an earlier number was not found' : ''}</small>${f('approve', r, '<input type="hidden" name="seen" value="yes"><p style="margin:12px 0 0"><button class="y">₹99 received</button></p>')}${f('refuse', r, '<button>Not received, close the files</button>')}</div>`).join('') || '<div class="c">Nothing is waiting.</div>'}${done.length ? `<h2>Received</h2>${done.map(r => `<div class="c">${r.utr}<br><small>Order ${r.code}, ${when(r.decided)}</small>${f('close', r, '<label><input type="checkbox" required> I refunded this payment</label><button>Close the files</button>')}</div>`).join('')}` : ''}`);
}
