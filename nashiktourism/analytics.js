/*
 * NashikTourism.com analytics loader, consent and the single event gate (ENG-001).
 *
 * The page carries a small inline block first (tools/nt/analytics.py): the dataLayer, a queue (window.NTA), the
 * configuration (window.NT_ANALYTICS) and Consent Mode v2 defaults with every storage permission DENIED. This file then:
 *
 *   1. decides whether anything may ever be sent from this browser: production hostname only; not a private path (/preview/, /embed/); not automation
 *      (navigator.webdriver); not the owner's own browser (?nt_internal=1 sets it, ?nt_internal=0 clears it);
 *   2. asks for consent (an equal-weight Accept / Decline notice; the choice is kept in localStorage as nt_consent and
 *      can be changed from the footer "Privacy choices" link). A browser sending Global Privacy Control counts as Decline;
 *   3. loads Google's library ("basic": only after Accept; "advanced": at once, still denied, until Accept);
 *   4. sends every event through NTA.track(), which scrubs parameters (no query strings, emails or long numbers), drops
 *      accidental repeats and lets a caller say "once per page" or "once per session".
 *
 * Preview hosts and test browsers still show the notice (so it can be reviewed) but never load or send anything.
 * No personal data is ever collected here; the site's forms are not connected to analytics.
 */
(function () {
  'use strict';
  var C = window.NT_ANALYTICS;
  if (!C || !C.id) { return; }

  var KEY = 'nt_consent', INTERNAL = 'nt_internal', SEEN = 'nt_once';
  var UTM = /^utm_(source|medium|campaign|term|content)$/;
  var queue = (window.NTA && window.NTA.q) || [];
  var state = { blocked: null, consent: 'unset', loaded: false, configured: false };
  var recent = {}, onceMem = {}, pending = [];
  // The address and referrer as the visitor ARRIVED (cleaned), read once: a page may rewrite its own address later (the search
  // page does), and the visitor may only answer the notice after that.
  var LANDING = null, REFERRER = '';

  // ---- storage (never throws: private mode, blocked storage) -------------------------------------------------------
  function sget(store, k) { try { return store.getItem(k); } catch (e) { return null; } }
  function sset(store, k, v) { try { store.setItem(k, v); } catch (e) { /* ignore */ } }
  function sdel(store, k) { try { store.removeItem(k); } catch (e) { /* ignore */ } }
  var LS = (function () { try { return window.localStorage; } catch (e) { return null; } })() || { getItem: function () { return null; }, setItem: function () {}, removeItem: function () {} };
  var SS = (function () { try { return window.sessionStorage; } catch (e) { return null; } })() || { getItem: function () { return null; }, setItem: function () {}, removeItem: function () {} };

  // ---- 1. may anything be sent from here? --------------------------------------------------------------------------
  (function internalFlag() {
    var m = /[?&]nt_internal=([01])(?:&|#|$)/.exec(location.search);
    if (m) {
      if (m[1] === '1') { sset(LS, INTERNAL, '1'); } else { sdel(LS, INTERNAL); }
      try { // take the flag out of the address so it is not bookmarked or shared
        var u = new URL(location.href); u.searchParams.delete('nt_internal');
        history.replaceState(null, '', u.pathname + u.search + u.hash);
      } catch (e) { /* ignore */ }
    }
  })();
  // Paths that never report, whatever the host: a private preview (/preview/...) is served from the production hostname, so the
  // host check alone would let it send. Keep equal to analytics.excludePaths in data/site-config.json (a test checks this).
  var NO_ANALYTICS_PATHS = ['/embed/', '/preview/'];
  function excludedPath() {
    var p = String(location.pathname || '').toLowerCase();
    for (var i = 0; i < NO_ANALYTICS_PATHS.length; i++) { if (p.indexOf(NO_ANALYTICS_PATHS[i]) === 0) { return true; } }
    return false;
  }
  if (sget(LS, INTERNAL) === '1') { state.blocked = 'internal'; }
  else if (C.hosts.indexOf(location.hostname) < 0) { state.blocked = 'host'; }
  else if (excludedPath()) { state.blocked = 'path'; }
  else if (navigator.webdriver) { state.blocked = 'automation'; }
  if (state.blocked) { window['ga-disable-' + C.id] = true; }

  // ---- scrubbing ---------------------------------------------------------------------------------------------------
  /* A URL without its query string or fragment, except the standard campaign parameters. */
  function cleanUrl(u) {
    try {
      var x = new URL(u, location.href), keep = [];
      // an Android app (the Google app sends android-app://com.google.android.googlequicksearchbox/) has no web origin: keep the app name only
      if (x.protocol === 'android-app:') { return 'android-app://' + x.host + '/'; }
      x.searchParams.forEach(function (v, k) { if (UTM.test(k)) { keep.push(k + '=' + encodeURIComponent(v.slice(0, 80))); } });
      return x.origin + x.pathname + (keep.length ? '?' + keep.join('&') : '');
    } catch (e) {
      return String(u).split('#')[0].split('?')[0];
    }
  }
  function cleanText(s) {
    s = String(s);
    if (/^(https?:)?\/\//i.test(s)) { s = cleanUrl(s); }
    else if (/^\/[^\s]*[?#]/.test(s)) { s = cleanUrl(s).replace(location.origin, ''); }   // keep a path a path
    // an email address, a run of 6+ digits, or a phone-number-shaped run of 10+ digits (dates and slugs survive)
    s = s.replace(/[^\s@]+@[^\s@]+\.[^\s@]+/g, '[email]').replace(/\+?\d(?:[\s().-]?\d){9,}/g, '[number]').replace(/\d{6,}/g, '[number]');
    return s.slice(0, 100);
  }
  function scrub(params) {
    var out = {};
    for (var k in params) {
      if (!Object.prototype.hasOwnProperty.call(params, k)) { continue; }
      var v = params[k], t = typeof v;
      if (t === 'string') { out[k] = cleanText(v); }
      else if (t === 'number' && isFinite(v)) { out[k] = v; }
      else if (t === 'boolean') { out[k] = v; }
    }
    return out;
  }

  LANDING = cleanUrl(C.l || location.href);     // C.l / C.r: read by the inline block, before any other script could change them
  REFERRER = (C.r || document.referrer) ? cleanUrl(C.r || document.referrer) : '';

  // ---- consent -----------------------------------------------------------------------------------------------------
  function readChoice() {
    try {
      var c = JSON.parse(sget(LS, KEY) || 'null');
      if (c && c.v === C.v && typeof c.a === 'boolean') { return c; }
    } catch (e) { /* ignore */ }
    return null;
  }
  function writeChoice(accepted) { sset(LS, KEY, JSON.stringify({ v: C.v, a: accepted, t: new Date().toISOString() })); }
  function gpc() { return navigator.globalPrivacyControl === true; }

  function allowed() { return state.consent === 'granted' || C.mode === 'advanced'; }

  function expireCookies() {
    var names = ['_ga', '_ga_' + C.id.replace(/^G-/, '')], host = location.hostname.split('.'), domains = [location.hostname, ''];
    if (host.length > 2) { domains.push('.' + host.slice(-2).join('.')); } else { domains.push('.' + location.hostname); }
    names.forEach(function (n) { domains.forEach(function (d) {
      document.cookie = n + '=; expires=Thu, 01 Jan 1970 00:00:00 GMT; path=/' + (d ? '; domain=' + d : '');
    }); });
  }

  function loadLibrary() {
    if (state.loaded || state.blocked) { return; }
    state.loaded = true;
    var s = document.createElement('script');
    s.async = true; s.src = 'https://www.googletagmanager.com/gtag/js?id=' + encodeURIComponent(C.id);
    document.head.appendChild(s);
  }
  function debugOn() { return /[?&]nt_debug=1(?:&|#|$)/.test(location.search) || sget(SS, 'nt_debug') === '1'; }

  /* One config call per page, page_view sent by hand with the cleaned address. */
  function configure() {
    if (state.configured || state.blocked) { return; }
    state.configured = true;
    var ref = REFERRER, loc = LANDING;
    var cfg = { send_page_view: false, allow_google_signals: false, allow_ad_personalization_signals: false, page_location: loc };
    if (ref) { cfg.page_referrer = ref; }
    if (/[?&]nt_debug=1(?:&|#|$)/.test(location.search)) { sset(SS, 'nt_debug', '1'); }
    if (debugOn()) { cfg.debug_mode = true; }
    window.gtag('js', new Date());
    window.gtag('config', C.id, cfg);
    var pv = { page_location: loc };
    if (ref) { pv.page_referrer = ref; }
    window.gtag('event', 'page_view', pv);
  }

  function apply() {
    if (state.blocked) { return; }
    if (state.consent === 'granted') {
      window.gtag('consent', 'update', { analytics_storage: 'granted' });
      loadLibrary(); configure();
    } else if (C.mode === 'advanced') {
      loadLibrary(); configure();            // still denied: Google sees cookieless pings only
    }
  }

  function decide(accepted) {
    var was = state.consent;
    writeChoice(accepted);
    state.consent = accepted ? 'granted' : 'denied';
    if (accepted) {
      apply();
      var held = pending; pending = [];
      held.forEach(function (h) { (h[0] ? user : track).apply(null, h[1]); });
    } else {
      pending = [];
      window.gtag('consent', 'update', { analytics_storage: 'denied' });
      window['ga-disable-' + C.id] = true; expireCookies();
    }
    if (accepted) { window['ga-disable-' + C.id] = false; }
    return was;
  }

  // ---- the one gate for events -------------------------------------------------------------------------------------
  /* NTA.track(name, params, opts)   opts.once: 'page' | 'session' (with opts.key to tell items apart);
     opts.defer: if not allowed yet, keep it and send it only if the visitor then accepts */
  function track(name, params, opts) {
    if (state.blocked) { return false; }
    if (!allowed() || !state.configured) {      // opts.defer: hold it until the visitor accepts (for events about the arrival)
      if (opts && opts.defer) { pending.push([0, [name, params, opts]]); }
      return false;
    }
    var p = scrub(params || {}), key = name + '|' + ((opts && opts.key) || '') + '|' + JSON.stringify(p);
    if (opts && opts.once) {
      var id = name + '|' + (opts.key || ''), mem = onceMem;
      if (opts.once === 'session') {
        var seen = sget(SS, SEEN) || '|';
        if (seen.indexOf('|' + id + '|') >= 0) { return false; }
        sset(SS, SEEN, seen + id + '|');
      } else {
        if (mem[id]) { return false; }
        mem[id] = 1;
      }
    }
    var now = Date.now();                     // the same event with the same details twice within 400 ms is one event
    if (recent[key] && now - recent[key] < 400) { return false; }
    recent[key] = now;
    window.gtag('event', name, p);
    return true;
  }
  function user(props, opts) {
    if (state.blocked) { return false; }
    if (!allowed() || !state.configured) {
      if (opts && opts.defer) { pending.push([1, [props, opts]]); }
      return false;
    }
    window.gtag('set', 'user_properties', scrub(props || {}));
    return true;
  }

  // ---- the notice --------------------------------------------------------------------------------------------------
  var TEXT = {
    basic: 'We would like to use Google Analytics to count visits and see which guides are useful. It stays off, and sets no cookies, unless you accept. We do not use advertising profiles.',
    advanced: 'We use Google Analytics to count visits and see which guides are useful. If you accept, it sets cookies. If you decline, Google may still receive anonymous counts that do not use cookies. We do not use advertising profiles.'
  };
  var box = null, opener = null;
  function closeNotice(refocus) {
    if (!box) { return; }
    document.removeEventListener('keydown', onKey);
    box.parentNode && box.parentNode.removeChild(box); box = null;
    if (refocus && opener && opener.focus) { opener.focus(); }
    opener = null;
  }
  function onKey(e) { if ((e.key === 'Escape' || e.key === 'Esc') && readChoice()) { closeNotice(true); } }
  function showNotice(userOpened) {
    if (box) { return; }
    box = document.createElement('div');
    box.className = 'nt-consent'; box.id = 'nt-consent';
    box.setAttribute('role', 'region'); box.setAttribute('aria-label', 'Privacy choices');
    var cur = readChoice();
    var status = cur ? ' Your current choice: ' + (cur.a ? 'accepted.' : 'declined.') : '';
    box.innerHTML = '<p class="nt-consent-text">' + TEXT[C.mode] + status +
      ' <a href="/privacy/#analytics">Privacy notice</a></p>' +
      '<div class="nt-consent-actions"><button type="button" data-nt-consent="decline">Decline</button>' +
      '<button type="button" data-nt-consent="accept">Accept analytics</button></div>';
    box.addEventListener('click', function (e) {
      var b = e.target.closest && e.target.closest('[data-nt-consent]');
      if (!b) { return; }
      decide(b.getAttribute('data-nt-consent') === 'accept');
      closeNotice(true);
    });
    document.body.appendChild(box);
    document.addEventListener('keydown', onKey);
    if (userOpened) { box.querySelector('button').focus(); }
  }

  // ---- start -------------------------------------------------------------------------------------------------------
  var choice = readChoice();
  if (state.blocked === 'internal') { /* the owner's own browser: no notice, nothing sent */ }
  else {
    if (choice) { state.consent = choice.a ? 'granted' : 'denied'; }
    else if (gpc()) { state.consent = 'denied'; }
  }
  apply();

  window.NTA = {
    track: track, user: user,
    state: function () { return { blocked: state.blocked, consent: state.consent, mode: C.mode, loaded: state.loaded, configured: state.configured }; },
    open: function () { showNotice(true); },
    scrub: scrub, cleanUrl: cleanUrl
  };
  // replay what the page produced before this file ran
  for (var i = 0; i < queue.length; i++) {
    try { (queue[i][0] ? user : track).apply(null, queue[i][1]); } catch (e) { /* ignore */ }
  }

  function ready() {
    if (state.blocked !== 'internal' && !choice && !gpc()) { showNotice(false); }
    document.addEventListener('click', function (e) {
      var a = e.target.closest && e.target.closest('[data-privacy-choices]');
      if (!a) { return; }
      e.preventDefault(); opener = a; if (box) { closeNotice(false); } showNotice(true);
    });
  }
  if (document.readyState === 'loading') { document.addEventListener('DOMContentLoaded', ready); } else { ready(); }
})();
