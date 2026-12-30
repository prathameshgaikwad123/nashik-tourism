/*
 * nashiktourism.com — shared behaviour.
 *
 * One deferred, cached file replaces the ~1.7 KB of navigation JavaScript that
 * used to be pasted into every page, plus the page-specific enhancements added
 * in Phase 3.
 *
 * PRINCIPLES
 *   * Progressive enhancement only. Every feature here enhances markup that is
 *     already complete and readable without JavaScript. Nothing is revealed by
 *     JS, so nothing can be lost when JS fails.
 *   * Filters start in the "everything visible" state and only ever hide in
 *     response to a deliberate user action, so the rendered DOM a crawler sees
 *     still contains all of the content.
 *   * No filter state is written to the URL: filter combinations must never
 *     become indexable duplicates of the page.
 *   * Every block is feature-detected and exits cheaply on pages that do not
 *     use it.
 */
(function () {
  'use strict';

  var reduceMotion = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  function $(sel, root) { return (root || document).querySelector(sel); }
  function $$(sel, root) { return Array.prototype.slice.call((root || document).querySelectorAll(sel)); }

  /* ─────────────────────────────────────────────────────────────────────────
     NAVIGATION — mobile menu, dropdowns, scroll state
     ───────────────────────────────────────────────────────────────────────── */
  (function nav() {
    var hb = $('#hamburger');
    var mm = $('#mobileMenu');
    var bar = $('#mainNav');

    if (hb && mm) {
      var setMenu = function (open) {
        hb.classList.toggle('open', open);
        mm.classList.toggle('open', open);
        hb.setAttribute('aria-expanded', String(open));
        hb.setAttribute('aria-label', open ? (hb.getAttribute('data-label-close') || 'Close menu') : (hb.getAttribute('data-label-open') || 'Open menu'));
        document.body.style.overflow = open ? 'hidden' : '';
      };
      hb.addEventListener('click', function () { setMenu(!mm.classList.contains('open')); });
      $$('a', mm).forEach(function (a) {
        a.addEventListener('click', function () { setMenu(false); });
      });
      document.addEventListener('keydown', function (e) {
        if (e.key === 'Escape' && mm.classList.contains('open')) { setMenu(false); hb.focus(); }
      });
    }

    // Dropdowns. CSS already covers hover and :focus-within; these buttons make
    // the submenus operable by keyboard and usable on touch.
    var openDd = null;
    function closeDd() {
      if (!openDd) return;
      openDd.menu.classList.remove('open');
      openDd.btn.setAttribute('aria-expanded', 'false');
      openDd = null;
    }
    $$('.chevron-btn').forEach(function (btn) {
      var menu = document.getElementById(btn.getAttribute('aria-controls'));
      if (!menu) return;
      btn.addEventListener('click', function (e) {
        e.preventDefault();
        var isOpen = menu.classList.contains('open');
        closeDd();
        if (!isOpen) {
          menu.classList.add('open');
          btn.setAttribute('aria-expanded', 'true');
          openDd = { btn: btn, menu: menu };
        }
      });
    });
    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape' && openDd) { var b = openDd.btn; closeDd(); b.focus(); }
    });
    document.addEventListener('click', function (e) {
      if (openDd && !openDd.menu.contains(e.target) && !openDd.btn.contains(e.target)) closeDd();
    });

    // Desktop header polish: a highlight that glides between menu items, and a
    // bar that tightens on scroll and tucks away while reading down the page.
    // Purely visual; the menu works the same without it.
    (function desktopNav() {
      if (!bar || !window.matchMedia) return;
      var wideMq = window.matchMedia('(min-width: 1200px)');
      var menu = $('.nav-menu', bar), pill = $('.nav-pill', bar);
      var links = $$('.nav-menu > li > a', bar);

      function moveTo(el) {
        if (!pill || !menu || !wideMq.matches) return;
        var m = menu.getBoundingClientRect(), r = el.getBoundingClientRect();
        pill.style.width = r.width + 'px';
        pill.style.transform = 'translateX(' + Math.round(r.left - m.left) + 'px)';
        pill.style.opacity = '1';
      }
      function rest() {
        if (pill) pill.style.opacity = '0';   // the current section keeps its own underline (style.css)
      }
      if (pill && menu) {
        links.forEach(function (a) {
          a.addEventListener('mouseenter', function () { moveTo(a); });
          a.addEventListener('focus', function () { moveTo(a); });
        });
        menu.addEventListener('mouseleave', rest);
        menu.addEventListener('focusout', function () { setTimeout(function () { if (!menu.contains(document.activeElement)) rest(); }, 0); });
        window.addEventListener('resize', rest);
        if (document.fonts && document.fonts.ready) document.fonts.ready.then(rest);
      }

      var root = document.documentElement, lastY = null, ticking = false;
      // Thin reading-progress line pinned to the top; stays visible when the bar hides.
      var progress = document.createElement('div');
      progress.className = 'nav-progress';
      progress.setAttribute('aria-hidden', 'true');
      document.body.appendChild(progress);
      function onScroll() {
        ticking = false;
        var y = window.scrollY;
        if (lastY === null) lastY = y;
        root.classList.toggle('nav-scrolled', y > 24);
        // Hide while reading down, return on any upward scroll. Same on every
        // screen size; stays put while the mobile sheet or a dropdown is open.
        var menuOpen = mm && mm.classList.contains('open');
        var busy = menuOpen || bar.matches(':focus-within') || document.querySelector('.dropdown.open') ||
          (wideMq.matches && bar.matches(':hover'));
        var minY = wideMq.matches ? 320 : 120;
        var step = wideMq.matches ? 4 : 8;
        if (busy) bar.classList.remove('nav-hidden');
        else if (y > lastY + step && y > minY) bar.classList.add('nav-hidden');
        else if (y < lastY - step || y <= minY) bar.classList.remove('nav-hidden');
        root.classList.toggle('nav-off', bar.classList.contains('nav-hidden'));
        if (Math.abs(y - lastY) > step || y <= minY) lastY = y;

        if (progress) {
          var h = document.documentElement.scrollHeight - window.innerHeight;
          progress.style.transform = 'scaleX(' + (h > 0 ? Math.min(1, Math.max(0, y / h)) : 0) + ')';
        }
      }
      function queue() { if (!ticking) { ticking = true; requestAnimationFrame(onScroll); } }
      window.addEventListener('scroll', queue, { passive: true });
      queue();   // the first run waits for the frame too: measuring here, mid-script, would lay the whole page out an extra time
    })();

    // The header is solid on every page now, so there is no scroll state to
    // manage. If the sheet is open when the window grows into the desktop bar
    // (rotating a tablet), close it so the page is never left scroll-locked.
    if (hb && mm && window.matchMedia) {
      var wide = window.matchMedia('(min-width: 1200px)');
      var onWide = function () { if (wide.matches && mm.classList.contains('open')) { hb.classList.remove('open'); mm.classList.remove('open'); hb.setAttribute('aria-expanded', 'false'); document.body.style.overflow = ''; } };
      if (wide.addEventListener) wide.addEventListener('change', onWide); else if (wide.addListener) wide.addListener(onWide);
    }
  })();

  /* ─────────────────────────────────────────────────────────────────────────
     SEARCH — the header control is a real link to /search/ (works without JS);
     here it is upgraded to open a native <dialog>. The index and the matching
     code (/search.js) are fetched only when search is first used.
     ───────────────────────────────────────────────────────────────────────── */
  function loadSearch(cb) {
    if (window.NTSearch) return cb();
    var s = document.createElement('script');
    s.src = '/search.js'; s.async = true; s.onload = cb;
    document.head.appendChild(s);
  }

  /* ─────────────────────────────────────────────────────────────────────────
     KUMBH BAR + COUNTDOWN — the date itself comes from data/facts.json at build
     time (tools/nt/countdown.py); this only keeps the day count fresh on a page
     that was built days ago, and remembers a dismissal for the session. The
     inline script in the header applies the dismissed state before first paint.
     ───────────────────────────────────────────────────────────────────────── */
  (function kumbhBar() {
    var close = $('#kumbhStripClose');
    if (close) close.addEventListener('click', function () {
      document.documentElement.classList.add('strip-off');
      try { sessionStorage.setItem('nt-strip-off', '1'); } catch (e) { /* storage blocked: stays dismissed for this page only */ }
    });
    var els = $$('[data-countdown]');
    if (!els.length) return;
    // Midnight of today's date in India, as UTC. India is UTC+5:30 all year; Intl.DateTimeFormat gives the same day but is slow to start on a phone.
    var today = Math.floor((Date.now() + 198e5) / 864e5) * 864e5;
    els.forEach(function (el) {
      var m = /^(\d{4})-(\d{2})-(\d{2})$/.exec(el.getAttribute('data-countdown') || '');
      if (!m) return;
      var n = Math.round((Date.UTC(+m[1], +m[2] - 1, +m[3]) - today) / 864e5);
      if (n < 0) return;                       // already past: keep the build-time text rather than guess
      var lang = el.getAttribute('data-lang'), mr = lang === 'mr';
      var text = lang === 'hi' ? (n === 0 ? 'आज' : n === 1 ? '1 दिन' : n + ' दिन') : mr ? (n === 0 ? 'आज' : n === 1 ? '1 दिवस' : n + ' दिवस') : (n === 0 ? 'today' : n === 1 ? '1 day' : n + ' days');
      if (el.textContent !== text) el.textContent = text;   // usually already right: the page is rebuilt daily
    });
  })();

  (function searchDialog() {
    var dlg = $('#searchDialog');
    var openers = $$('#searchOpen, [data-search-open]');
    if (!dlg || typeof dlg.showModal !== 'function' || !openers.length) return;
    var input = $('#searchInput');
    var body = $('#searchBody');
    var status = $('#searchStatus');
    var idle = body.innerHTML;
    var lastFocus = null, timer = null, tracked = '';

    function run() {
      var q = input.value.trim();
      if (!q) { body.innerHTML = idle; status.textContent = ''; return; }
      if (!window.NTSearch) return;
      NTSearch.load().then(function () {
        if (input.value.trim() !== q) return;            // a newer keystroke won
        var n = NTSearch.render(body, q, { perGroup: 4 });
        status.textContent = NTSearch.status(n, q);
      }).catch(function () {
        body.textContent = '';
        var p = document.createElement('p'); p.className = 'sd-empty';
        p.appendChild(document.createTextNode('Search is unavailable right now. '));
        var a = document.createElement('a'); a.href = '/search/#browse'; a.textContent = 'Browse everything on the site'; p.appendChild(a);
        body.appendChild(p);
      });
      clearTimeout(timer);
      timer = setTimeout(function () {
        var t = NTSearch.trackable(q);
        if (t && t !== tracked) { tracked = t; NTSearch.track('search', { search_term: t }); }
      }, 900);
    }

    function open(trigger, q) {
      lastFocus = trigger || document.activeElement;
      if (!dlg.open) dlg.showModal();
      document.body.classList.add('nt-lock');
      if (q != null) input.value = q;
      input.focus();
      loadSearch(function () { NTSearch.load().then(run, run); });
    }

    openers.forEach(function (a) {
      a.addEventListener('click', function (e) { e.preventDefault(); open(a); });
    });
    $('#searchClose').addEventListener('click', function () { dlg.close(); });
    dlg.addEventListener('close', function () {
      document.body.classList.remove('nt-lock');
      if (lastFocus && lastFocus.focus) lastFocus.focus();
    });
    dlg.addEventListener('click', function (e) { if (e.target === dlg) dlg.close(); });  // backdrop
    input.addEventListener('input', run);

    // Arrow keys move through the links; Enter on the field goes to the full
    // results page. No ARIA combobox needed: focus really moves to each link.
    dlg.addEventListener('keydown', function (e) {
      if (e.key !== 'ArrowDown' && e.key !== 'ArrowUp') return;
      var links = $$('.sr-item a, .sd-try a', body);
      if (!links.length) return;
      var i = links.indexOf(document.activeElement);
      e.preventDefault();
      if (e.key === 'ArrowDown') (links[i + 1] || links[0]).focus();
      else if (i <= 0) input.focus();
      else links[i - 1].focus();
    });
    body.addEventListener('click', function (e) {
      var a = e.target.closest ? e.target.closest('[data-search-result]') : null;
      if (a && window.NTSearch) {
        NTSearch.track('search_result_click', { search_term: NTSearch.trackable(input.value) || '', content_type: a.getAttribute('data-search-type'), item_id: a.getAttribute('data-search-result') });
      }
    });

    // Anything on the site can ask for search with ?search=1 (the 404 page does).
    if (/[?&]open-search=1/.test(location.search)) open(openers[0]);
  })();

  // The /search/ page: same engine, full-page results, query kept in the URL.
  (function searchPage() {
    var form = $('[data-search-page]');
    if (!form) return;
    var input = $('input[name="q"]', form);
    var out = $('#sp-results');
    var status = $('#sp-status');
    var browse = $('#browse');
    var timer = null, tracked = '';
    function run(push) {
      var q = input.value.trim();
      if (history.replaceState) history.replaceState(null, '', q ? '?q=' + encodeURIComponent(q) : location.pathname);
      if (!q) { out.textContent = ''; status.textContent = ''; return; }
      loadSearch(function () {
        NTSearch.load().then(function () {
          if (input.value.trim() !== q) return;
          var n = NTSearch.render(out, q, { limit: 60 });
          status.textContent = NTSearch.status(n, q);
          if (browse && n) browse.open = false;
        }).catch(function () { out.textContent = 'Search is unavailable right now. Browse everything below.'; });
        clearTimeout(timer);
        timer = setTimeout(function () {
          var t = NTSearch.trackable(q);
          if (t && t !== tracked) { tracked = t; NTSearch.track('search', { search_term: t }); }
        }, 900);
      });
    }
    form.addEventListener('submit', function (e) { e.preventDefault(); run(); });
    input.addEventListener('input', function () { run(); });
    out.addEventListener('click', function (e) {
      var a = e.target.closest ? e.target.closest('[data-search-result]') : null;
      if (a && window.NTSearch) NTSearch.track('search_result_click', { search_term: NTSearch.trackable(input.value) || '', content_type: a.getAttribute('data-search-type'), item_id: a.getAttribute('data-search-result') });
    });
    var m = /[?&]q=([^&]*)/.exec(location.search);
    if (m) { input.value = decodeURIComponent(m[1].replace(/\+/g, ' ')); run(); }
  })();

  /* ─────────────────────────────────────────────────────────────────────────
     TIME-SENSITIVE CONTENT — a page can be weeks old by the time it is read.
       * an update past its expiry is shown as Archived without a rebuild
       * the Kumbh lifecycle phase is re-evaluated, so "live mode" switches on
         the right day even if the page was built before it
     Both start from correct build-time markup; this only corrects staleness.
     ───────────────────────────────────────────────────────────────────────── */
  (function liveState() {
    var now = Date.now();
    $$('[data-expires]').forEach(function (card) {
      var t = Date.parse(card.getAttribute('data-expires'));
      if (!t || t >= now || card.getAttribute('data-status') === 'archived') return;
      if (card.hasAttribute('data-site-alert')) { card.hidden = true; return; }   // a page notice simply goes away at its expiry
      card.setAttribute('data-status', 'archived');
      var badge = $('.st', card);
      if (badge) {
        badge.className = 'st st-update st-archived';
        badge.textContent = '';
        var g = document.createElement('span'); g.className = 'st-i'; g.setAttribute('aria-hidden', 'true'); g.textContent = '▣';
        badge.appendChild(g); badge.appendChild(document.createTextNode('Archived'));
      }
    });

    var cfgEl = document.getElementById('nt-phases');
    if (!cfgEl) return;
    var cfg;
    try { cfg = JSON.parse(cfgEl.textContent); } catch (e) { return; }
    var ist = new Date(now + 5.5 * 3600 * 1000).toISOString().slice(0, 10);
    var current = null;
    if (cfg.forcePhase) current = cfg.phases.filter(function (p) { return p.id === cfg.forcePhase; })[0];
    if (!current) {
      current = cfg.phases.filter(function (p) { return (!p.from || ist >= p.from) && (!p.to || ist <= p.to); })[0];
    }
    if (!current) return;
    document.documentElement.setAttribute('data-phase', current.id);
    $$('[data-phase-id]').forEach(function (n) {
      n.hidden = (' ' + n.getAttribute('data-phase-id') + ' ').indexOf(' ' + current.id + ' ') < 0;
    });
    $$('[data-phase-flag]').forEach(function (n) {
      n.hidden = !current.profile[n.getAttribute('data-phase-flag')];
    });
  })();

  /* ─────────────────────────────────────────────────────────────────────────
     ANALYTICS EVENTS — only if the page already carries Google Analytics
     (window.NTA, from /analytics.js). Every event goes through that one gate, which scrubs
     the details and sends nothing without consent. No personal data: event names, an item
     id or path, and the link's domain. Nothing is sent if analytics is absent.
     ───────────────────────────────────────────────────────────────────────── */
  (function analytics() {
    function send(name, params, opts) {
      if (!window.NTA) return;
      try { window.NTA.track(name, params || {}, opts); } catch (e) { /* optional */ }
    }
    /* One click is one event. The first rule that matches decides; nothing is sent twice for one click. */
    var WA = /^(wa\.me|api\.whatsapp\.com|web\.whatsapp\.com|chat\.whatsapp\.com|(www\.)?whatsapp\.com)$/;
    function placement(a) {
      var p = a.getAttribute('data-track-placement'); if (p) return p;
      var c = a.closest('[data-sponsor-placement]'); if (c) return c.getAttribute('data-sponsor-placement');
      return a.closest('footer') ? 'footer' : a.closest('header, nav') ? 'header' : a.closest('aside') ? 'sidebar' : 'content';
    }
    function sponsorOf(el) {
      var c = el.closest ? el.closest('[data-sponsor]') : null;
      return c ? { sponsor_id: c.getAttribute('data-sponsor'), content_id: c.getAttribute('data-sponsor-content') || '' } : null;
    }
    document.addEventListener('click', function (ev) {
      var a = ev.target.closest ? ev.target.closest('a[href]') : null;
      if (!a) return;
      var explicit = a.getAttribute('data-track');
      var href = a.getAttribute('href') || '';
      var host = a.hostname;
      var sp = sponsorOf(a);
      var paid = /(^|\s)sponsored(\s|$)/.test(a.rel || '');
      if (a.protocol === 'tel:') {
        send('phone_click', { placement: placement(a), page_path: location.pathname });   // never the number
      } else if (WA.test(host)) {
        send('whatsapp_click', { placement: placement(a), intent: /chat\.whatsapp\.com|\/channel\//.test(a.href) ? 'channel' : 'chat', page_path: location.pathname });
      } else if (sp && a.hasAttribute('data-sponsor')) {
        // the sponsored card itself (a link to the sponsored content on this site)
        send('sponsor_click', { sponsor_id: sp.sponsor_id, content_id: sp.content_id, placement: placement(a), page_path: location.pathname });
      } else if (sp && paid) {
        // a link from sponsored content out to the sponsor's own website
        send('partner_click', { sponsor_id: sp.sponsor_id, content_id: sp.content_id, placement: placement(a), link_domain: host,
                                item_id: a.pathname, page_path: location.pathname });
      } else if (a.hasAttribute('data-stay-source') && a.closest('#stay-finder')) {
        send('stay_source_click', { page_path: location.pathname }); // no property names, source URLs or visitor inputs
      } else if (explicit) {
        send(explicit, { item_id: a.getAttribute('data-track-item') || href, link_domain: explicit === 'accommodation_click' && a.getAttribute('data-track-domain') === 'booking.com' ? 'booking.com' : host, page_path: location.pathname });
      } else if (paid) {
        send('accommodation_click', { link_domain: host, page_path: location.pathname });   // affiliate hotel-search links only
      } else if (/^\/discover-nashik\/[a-z-]+\/?(#.*)?$/.test(href)) {
        send('destination_click', { item_id: href.replace(/^\/discover-nashik\/|\/.*$/g, ''), page_path: location.pathname });
      } else if (/^\/plan-your-trip\/#(day-|itineraries)/.test(href) || a.closest('[data-planner] [data-plan]')) {
        send('itinerary_click', { item_id: href, page_path: location.pathname });
      } else if (/^\/events\//.test(href)) {
        send('event_click', { item_id: href, page_path: location.pathname });
      } else if (/^\/updates\//.test(href)) {
        send('update_click', { item_id: href, page_path: location.pathname });
      }
    }, true);

    /* Sponsored placements (attributes added by tools/apply-sponsor-tracking.py and the stay directory builder).
       sponsor_article_view: the visitor opened a sponsored article (once per page, after consent).
       sponsor_impression: a card or listing was at least half on screen for a continuous second (once per page per placement). */
    (function sponsored() {
      var els = document.querySelectorAll('[data-sponsor]');
      Array.prototype.forEach.call(els, function (el) {
        var sp = sponsorOf(el), place = el.getAttribute('data-sponsor-placement') || '';
        if (!sp) return;
        if (place === 'article') {
          send('sponsor_article_view', { sponsor_id: sp.sponsor_id, content_id: sp.content_id, page_path: location.pathname },
               { once: 'page', key: sp.content_id, defer: true });
          return;
        }
        if (!('IntersectionObserver' in window)) return;
        var timer = null;
        new IntersectionObserver(function (entries, obs) {
          entries.forEach(function (e) {
            if (e.isIntersecting && e.intersectionRatio >= 0.5) {
              if (timer) return;
              timer = setTimeout(function () {
                timer = null;
                if (document.hidden) return;
                send('sponsor_impression', { sponsor_id: sp.sponsor_id, content_id: sp.content_id, placement: place, page_path: location.pathname },
                     { once: 'page', key: place + ':' + sp.content_id, defer: true });
                obs.disconnect();
              }, 1000);
            } else if (timer) { clearTimeout(timer); timer = null; }
          });
        }, { threshold: [0, 0.5] }).observe(el);
      });
    })();

    /* AI referral channel: visits arriving from an AI answer engine are tagged with an
       `ai_referral` event (and an `ai_referrer` user property) so they can be segmented
       as their own channel in GA4. Referrer hostname only; nothing personal is read.
       ChatGPT also appends ?utm_source=chatgpt.com to links it opens. */
    (function aiReferral() {
      var AI = ['chatgpt.com', 'chat.openai.com', 'perplexity.ai', 'gemini.google.com', 'claude.ai',
                'copilot.microsoft.com', 'deepseek.com', 'chat.deepseek.com', 'you.com'];
      var host = '';
      try { host = document.referrer ? new URL(document.referrer).hostname.replace(/^www\./, '') : ''; } catch (e) { /* none */ }
      var utm = '';
      try { utm = (new URLSearchParams(location.search).get('utm_source') || '').toLowerCase(); } catch (e) { /* none */ }
      var hit = '';
      AI.forEach(function (d) { if (!hit && (host === d || host.slice(-d.length - 1) === '.' + d || utm === d)) hit = d; });
      if (!hit || !window.NTA) return;
      try {
        // once per browser session (a reload or a second page is not a second AI visit); held until the visitor accepts
        window.NTA.user({ ai_referrer: hit }, { defer: true });
        send('ai_referral', { ai_source: hit, page_path: location.pathname }, { once: 'session', key: hit, defer: true });
      } catch (e) { /* optional */ }
    })();

    // Engagement on the sections the site is built around.
    var meta = document.querySelector('meta[name="nt-section"]');
    var section = meta ? meta.getAttribute('content') : (/^\/kumbh-mela-2027\//.test(location.pathname) ? 'kumbh' : '');
    if (section) {
      var visibleMs = 0, last = Date.now(), fired30 = false;
      setInterval(function () {
        var t = Date.now();
        if (!document.hidden) visibleMs += t - last;
        last = t;
        if (!fired30 && visibleMs >= 30000) { fired30 = true; send('section_engaged', { section: section, seconds: 30, page_path: location.pathname }); }
      }, 2000);
      var fired75 = false;
      window.addEventListener('scroll', function () {
        if (fired75) return;
        var h = document.documentElement;
        if ((window.scrollY + window.innerHeight) / h.scrollHeight >= 0.75) { fired75 = true; send('section_scroll_75', { section: section, page_path: location.pathname }); }
      }, { passive: true });
    }
    // Each update is counted once, when at least half of it has been on screen.
    if ('IntersectionObserver' in window) {
      var cards = $$('.update-card');
      if (cards.length) {
        var seen = {};
        var io = new IntersectionObserver(function (entries) {
          entries.forEach(function (en) {
            if (en.isIntersecting && !seen[en.target.id]) { seen[en.target.id] = 1; send('update_view', { item_id: en.target.id, page_path: location.pathname }); io.unobserve(en.target); }
          });
        }, { threshold: 0.5 });
        cards.forEach(function (c) { io.observe(c); });
      }
    }
  })();

  /* ─────────────────────────────────────────────────────────────────────────
     HERO — settle the slow zoom once the LCP image has decoded
     ───────────────────────────────────────────────────────────────────────── */
  (function hero() {
    var img = $('#heroImg');
    if (!img) return;
    var mark = function () { img.classList.add('loaded'); };
    if (img.complete) mark();
    else img.addEventListener('load', mark, { once: true });
  })();

  /* ─────────────────────────────────────────────────────────────────────────
     SCROLL REVEAL — .fade-up is only hidden while html.js is set, so a failure
     here can never leave content permanently invisible.
     ───────────────────────────────────────────────────────────────────────── */
  (function reveal() {
    var els = $$('.fade-up');
    if (!els.length) return;
    if (reduceMotion || !('IntersectionObserver' in window)) {
      els.forEach(function (el) { el.classList.add('visible'); });
      return;
    }
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        // Anything at or above the fold, including elements already scrolled past (restored position, or a #hash landing), is shown on
        // the observer's first report, which brings each position along without a forced layout.
        if (entry.isIntersecting || entry.boundingClientRect.top < window.innerHeight) {
          entry.target.classList.add('visible');
          io.unobserve(entry.target);
        }
      });
    }, { threshold: 0.1, rootMargin: '0px 0px -40px 0px' });
    els.forEach(function (el) { io.observe(el); });
  })();

  /* ─────────────────────────────────────────────────────────────────────────
     IN-PAGE SECTION NAV — active state for .dest-nav and article TOCs.
     One observer, shared by both patterns.
     ───────────────────────────────────────────────────────────────────────── */
  (function sectionNav() {
    var navs = $$('[data-section-nav]');
    if (!navs.length || !('IntersectionObserver' in window)) return;

    navs.forEach(function (nav) {
      var links = $$('a[href^="#"]', nav);
      if (!links.length) return;
      var byId = {};
      var targets = [];
      links.forEach(function (a) {
        var id = a.getAttribute('href').slice(1);
        var el = document.getElementById(id);
        if (!el) return;
        byId[id] = a;
        targets.push(el);
      });
      if (!targets.length) return;

      var current = null;
      var setCurrent = function (id) {
        if (id === current) return;
        current = id;
        links.forEach(function (a) {
          var on = a === byId[id];
          a.classList.toggle('is-current', on);
          if (on) a.setAttribute('aria-current', 'true');
          else a.removeAttribute('aria-current');
        });
        // Keep the active chip in view on the horizontally scrolling mobile bar.
        var active = byId[id];
        if (active && nav.scrollWidth > nav.clientWidth) {
          var r = active.getBoundingClientRect(), nr = nav.getBoundingClientRect();
          if (r.left < nr.left || r.right > nr.right) {
            nav.scrollTo({ left: active.offsetLeft - 16, behavior: reduceMotion ? 'auto' : 'smooth' });
          }
        }
      };

      var visible = {};
      var io = new IntersectionObserver(function (entries) {
        entries.forEach(function (e) { visible[e.target.id] = e.isIntersecting; });
        for (var i = 0; i < targets.length; i++) {
          if (visible[targets[i].id]) { setCurrent(targets[i].id); return; }
        }
      }, { rootMargin: '-25% 0px -60% 0px', threshold: 0 });
      targets.forEach(function (t) { io.observe(t); });
    });
  })();

  /* ─────────────────────────────────────────────────────────────────────────
     READING PROGRESS — a single CSS variable driven from one passive listener.
     ───────────────────────────────────────────────────────────────────────── */
  (function progress() {
    var bar = $('[data-reading-progress]');
    var article = $('[data-reading-body]');
    if (!bar || !article) return;
    var ticking = false;
    var update = function () {
      ticking = false;
      var top = article.offsetTop;
      var span = article.offsetHeight - window.innerHeight;
      var pct = span <= 0 ? 1 : (window.scrollY - top) / span;
      pct = Math.max(0, Math.min(1, pct));
      bar.style.setProperty('--progress', (pct * 100).toFixed(1) + '%');
      bar.setAttribute('aria-valuenow', Math.round(pct * 100));
    };
    var queue = function () { if (!ticking) { ticking = true; requestAnimationFrame(update); } };
    window.addEventListener('scroll', queue, { passive: true });
    window.addEventListener('resize', update, { passive: true });
    queue();
  })();

  /* ─────────────────────────────────────────────────────────────────────────
     FILTER GROUPS — the destination explorer and the guide index.
     Markup contract:
       <div data-filter-group="dest">
         <div role="group" aria-label="…">
           <button data-filter="all" aria-pressed="true">…</button>
           <button data-filter="spiritual" id="cat-spiritual">…</button>
         </div>
         <div data-filter-items>
           <article data-tags="spiritual heritage">…</article>
         </div>
         <p data-filter-empty hidden>…</p>
         <p data-filter-status role="status" class="sr-only"></p>
       </div>
     Starts unfiltered, so the rendered DOM always contains every item.
     Optional: [data-filter-section] hides with its last item, [data-filter-idle]
     shows only while nothing is filtered, [data-filter-top] is brought back into
     view when a filter is used from further down the page, and [data-show-all]
     unfolds its section. The group carries data-filter-active ("tag" or
     "search") while filtering, for CSS.
     ───────────────────────────────────────────────────────────────────────── */
  (function filters() {
    $$('[data-filter-group]').forEach(function (group) {
      var buttons = $$('[data-filter]', group);
      // A group may have more than one pool — the guide index keeps its
      // featured guide in its own band above the chips, and it has to filter
      // with everything else or a category view shows an off-category card.
      var pools = $$('[data-filter-items]', group);
      if (!buttons.length || !pools.length) return;
      var items = pools.reduce(function (acc, pool) {
        return acc.concat($$('[data-tags]', pool));
      }, []);
      var empty = $('[data-filter-empty]', group);
      var status = $('[data-filter-status]', group);
      // The search field may sit outside the group (the guide index has it in the hero); it then names its group.
      var search = $('[data-filter-search]', group) ||
        $('[data-filter-search="' + group.getAttribute('data-filter-group') + '"]');
      var countEl = $('[data-filter-count]', group);
      var sections = $$('[data-filter-section]', group);
      var idle = $$('[data-filter-idle]', group);
      var listTop = $('[data-filter-top]', group);

      var active = 'all';
      var query = '';

      function apply() {
        var shown = 0;
        items.forEach(function (item) {
          var tags = ' ' + (item.getAttribute('data-tags') || '') + ' ';
          var matchTag = active === 'all' || tags.indexOf(' ' + active + ' ') > -1;
          var matchText = !query ||
            (item.getAttribute('data-search') || item.textContent).toLowerCase().indexOf(query) > -1;
          var on = matchTag && matchText;
          item.hidden = !on;
          if (on) shown++;
        });
        var filtering = query ? 'search' : active !== 'all' ? 'tag' : '';
        if (filtering) group.setAttribute('data-filter-active', filtering);
        else group.removeAttribute('data-filter-active');
        idle.forEach(function (el) { el.hidden = !!filtering; });
        sections.forEach(function (sec) {
          sec.hidden = !$$('[data-tags]', sec).some(function (item) { return !item.hidden; });
        });
        if (empty) empty.hidden = shown > 0;
        if (countEl) countEl.textContent = shown === items.length
          ? String(items.length)
          : shown + ' of ' + items.length;
        if (status) {
          status.textContent = shown === 1 ? '1 result' : shown + ' results';
        }
        // The filter bar is sticky, so it can be used deep in the list: show the
        // results from the top instead of leaving the reader below them.
        if (listTop && listTop.getBoundingClientRect().top < 0) {
          listTop.scrollIntoView({ block: 'start', behavior: 'instant' });
        }
      }

      $$('[data-show-all]', group).forEach(function (btn) {
        btn.addEventListener('click', function () {
          var sec = btn.closest('[data-filter-section]');
          var next = $('[data-extra]', sec);
          sec.classList.add('is-open');                // CSS unfolds the cards and removes the button
          if (next) next.focus();
        });
      });

      buttons.forEach(function (btn) {
        btn.addEventListener('click', function () {
          active = btn.getAttribute('data-filter');
          buttons.forEach(function (b) { b.setAttribute('aria-pressed', String(b === btn)); });
          apply();
        });
      });

      if (search) {
        var t = null;
        search.addEventListener('input', function () {
          clearTimeout(t);
          t = setTimeout(function () {
            query = search.value.trim().toLowerCase();
            apply();
          }, 120);
        });
      }

      // A contextual CTA elsewhere on the site can deep-link to one chip by its
      // id (#cat-spiritual). Without JS that simply scrolls to the chip row and
      // leaves every destination on screen, which is the correct fallback.
      var hash = (location.hash || '').slice(1);
      if (hash) {
        var target = buttons.filter(function (b) { return b.id === hash; })[0];
        if (target) target.click();
      }
    });
  })();

  /* ─────────────────────────────────────────────────────────────────────────
     TRIP PLANNER — chooses between itineraries that are already rendered as
     static HTML. It never generates an itinerary, so there is nothing here a
     crawler or a no-JS visitor cannot see.
     ───────────────────────────────────────────────────────────────────────── */
  (function planner() {
    var planner = $('[data-planner]');
    if (!planner) return;
    var days = $$('[data-days]', planner);
    var interests = $$('[data-interest]', planner);
    var plans = $$('[data-plan]');
    if (!days.length || !plans.length) return;

    var status = $('[data-planner-status]');
    var chosenDays = null;
    var chosenInterest = null;

    function pick() {
      if (!chosenDays) return;                       // untouched: show everything
      var want = plans.filter(function (p) {
        return p.getAttribute('data-plan-days') === chosenDays;
      });
      var narrowed = chosenInterest ? want.filter(function (p) {
        return (' ' + p.getAttribute('data-plan-interests') + ' ').indexOf(' ' + chosenInterest + ' ') > -1;
      }) : [];
      var show = narrowed.length ? narrowed : want;
      plans.forEach(function (p) { p.hidden = show.indexOf(p) === -1; });
      if (status && show.length) {
        status.textContent = 'Showing ' + show.length + ' suggested ' +
          (show.length === 1 ? 'itinerary' : 'itineraries') + ' for ' + chosenDays +
          (chosenDays === '1' ? ' day' : ' days') + '.';
      }
    }

    days.forEach(function (btn) {
      btn.addEventListener('click', function () {
        chosenDays = btn.getAttribute('data-days');
        days.forEach(function (b) { b.setAttribute('aria-pressed', String(b === btn)); });
        pick();
      });
    });
    interests.forEach(function (btn) {
      btn.addEventListener('click', function () {
        var v = btn.getAttribute('data-interest');
        chosenInterest = chosenInterest === v ? null : v;
        interests.forEach(function (b) {
          b.setAttribute('aria-pressed', String(b.getAttribute('data-interest') === chosenInterest));
        });
        pick();
      });
    });

    var hash = (location.hash || '').slice(1);
    if (hash) {
      var preset = days.filter(function (b) { return b.id === hash; })[0];
      if (preset) preset.click();
    }
  })();

  /* ─────────────────────────────────────────────────────────────────────────
     CONTACT FORM — submits to Formspree without leaving the page. Errors are
     announced in a live region rather than an alert().
     ───────────────────────────────────────────────────────────────────────── */
  /* generate_lead: sent ONLY when the server has accepted the form (res.ok), never on click or submit. Carries the kind of lead and,
     for the contact form, the topic from a fixed list; never a name, address, phone number, message or any other field.
     defer: a visitor who has not answered the consent notice yet (most first-time visitors) is held, and the lead is sent only if they
     then choose Accept on the same page; Decline or leaving the page discards it. Without this, every lead from a visitor who had not
     yet answered the notice was lost even when they accepted right after submitting (found in a live test, 17 Dec 2026). */
  var LEAD_TOPICS = { travel_query: 1, business_listing: 1, press: 1, advertising: 1, kumbh_updates: 1, content: 1, other: 1 };
  function leadEvent(kind, topic, format) {
    if (kind === 'contact' && topic === 'privacy') return;     // a privacy request is not a lead and is not recorded
    var p = { lead_type: kind, page_path: location.pathname };
    if (kind === 'contact') p.topic = LEAD_TOPICS[topic] ? topic : 'other';
    // Use only campaign codes from our catalogue, never raw form or query text.
    if (p.topic === 'advertising' && ['annual','kumbh-banner','sponsored-guide','featured-listing','newsletter'].indexOf(format) !== -1) {
      p.placement = format;
    }
    if (window.NTA) { try { window.NTA.track('generate_lead', p, { once: 'page', key: kind, defer: true }); } catch (e) { /* optional */ } }
  }
  (function contactForm() {
    var form = $('#contactForm');
    // /contact/?topic=advertising (or content, kumbh_updates...) preselects the enquiry type.
    try {
      var topic = new URLSearchParams(location.search).get('topic');
      var sel = form && form.querySelector('#subject');
      if (topic && sel && sel.querySelector('option[value="' + topic.replace(/[^a-z_]/g, '') + '"]')) sel.value = topic.replace(/[^a-z_]/g, '');
    } catch (e) { /* optional */ }
    var placement = form && form.querySelector('#placement');
    if (sel && placement) {
      var hint = form.querySelector('#brief-hint');
      var group = form.querySelector('#placement-group');
      var updateBrief = function () {
        var advertising = sel.value === 'advertising';
        var listing = sel.value === 'business_listing';
        group.hidden = placement.disabled = !advertising;
        hint.hidden = !advertising && !listing;
        hint.textContent = advertising ? 'Share your business name, the visitors you want to reach and your preferred dates. Include a budget range if you have one.' :
          listing ? 'Share your business name, location, what you offer and a website or social profile.' : '';
      };
      if (sel.value === 'advertising') {
        var requested = new URLSearchParams(location.search).get('placement');
        if (requested && Array.from(placement.options).some(function (o) { return o.value === requested; })) placement.value = requested;
      }
      sel.addEventListener('change', updateBrief);
      updateBrief();
    }
    if (!form || !window.fetch) return;
    var success = $('#formSuccess');
    var note = $('#formError');

    form.addEventListener('submit', function (e) {
      e.preventDefault();
      // Snapshot the same selections that are posted, even if edited during the request.
      var chosenTopic = sel ? sel.value : '';
      var chosenFormat = placement && !placement.disabled ? placement.value : '';
      var btn = $('.submit-btn', form);
      var label = btn ? btn.textContent : '';
      if (btn) { btn.textContent = 'Sending…'; btn.disabled = true; }
      if (note) { note.hidden = true; note.textContent = ''; }

      var fail = function (msg) {
        if (btn) { btn.textContent = label; btn.disabled = false; }
        if (note) { note.textContent = msg; note.hidden = false; note.focus(); }
      };

      fetch(form.action, {
        method: 'POST',
        body: new FormData(form),
        headers: { Accept: 'application/json' },
      }).then(function (res) {
        if (!res.ok) return fail('Something went wrong sending your message. Please try again, or email us directly.');
        leadEvent('contact', chosenTopic, chosenFormat);
        form.hidden = true;
        if (success) { success.hidden = false; success.setAttribute('tabindex', '-1'); success.focus(); }
      }).catch(function () {
        fail('We could not reach the server. Please check your connection and try again.');
      });
    });
  })();
  /* ─────────────────────────────────────────────────────────────────────────
     KUMBH TRIP ENQUIRY — same Formspree submit as the contact form, no page
     change; without JavaScript the form is an ordinary POST. Errors and success
     go to live regions. The honeypot field is never shown to a person.
     ───────────────────────────────────────────────────────────────────────── */
  (function enquiryForm() {
    var form = $('#enquiryForm');
    if (!form || !window.fetch) return;
    var success = $('#enqSuccess');
    var note = $('#enqError');
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      var btn = $('.submit-btn', form);
      var label = btn ? btn.textContent : '';
      if (btn) { btn.textContent = 'Sending…'; btn.disabled = true; }
      if (note) { note.hidden = true; note.textContent = ''; }
      var fail = function (msg) {
        if (btn) { btn.textContent = label; btn.disabled = false; }
        if (note) { note.textContent = msg; note.hidden = false; note.focus(); }
      };
      fetch(form.action, { method: 'POST', body: new FormData(form), headers: { Accept: 'application/json' } }).then(function (res) {
        if (!res.ok) return fail('Something went wrong sending your enquiry. Please try again, or use the contact page.');
        var trap = form.querySelector('[name="_gotcha"]');
        if (!trap || !trap.value) leadEvent('trip_enquiry', '');     // a filled honeypot is a bot, not a lead
        form.hidden = true;
        if (success) { success.hidden = false; success.setAttribute('tabindex', '-1'); success.focus(); }
      }).catch(function () {
        fail('We could not reach the server. Please check your connection and try again.');
      });
    });
  })();

  /* ─────────────────────────────────────────────────────────────────────────
     FOOTER — on phones, each link group folds into a tap-to-open row so the
     footer is a few lines tall instead of a long scroll. The links stay in the
     HTML; without JavaScript, or on wider screens, every group is shown.
     ───────────────────────────────────────────────────────────────────────── */
  (function footerGroups() {
    var cols = $$('footer .footer-col');
    if (!cols.length || !window.matchMedia) return;
    var mq = window.matchMedia('(max-width: 640px)');
    function apply() {
      cols.forEach(function (col, i) {
        var h = $('h3', col), ul = $('ul', col);
        if (!h || !ul) return;
        var btn = $('button.footer-toggle', h);
        if (mq.matches) {
          if (!btn) {
            btn = document.createElement('button');
            btn.type = 'button';
            btn.className = 'footer-toggle';
            btn.textContent = h.textContent;
            ul.id = ul.id || 'footer-links-' + i;
            btn.setAttribute('aria-controls', ul.id);
            btn.addEventListener('click', function () {
              var open = btn.getAttribute('aria-expanded') === 'true';
              btn.setAttribute('aria-expanded', open ? 'false' : 'true');
              ul.hidden = open;
            });
            h.textContent = '';
            h.appendChild(btn);
          }
          btn.setAttribute('aria-expanded', 'false');
          ul.hidden = true;
        } else if (btn) {
          h.textContent = btn.textContent;
          ul.hidden = false;
        }
      });
    }
    apply();
    if (mq.addEventListener) mq.addEventListener('change', apply); else if (mq.addListener) mq.addListener(apply);
  })();
})();

// Desktop enhancement. Retain the server-rendered navigation for small screens,
// printing and no-JS readers. Do not request the postcard on compact layouts.
(function postcardFooter() {
  'use strict';
  const footer = document.querySelector('footer');
  if (!footer || !footer.querySelector('.footer-cols')) return;
  const wide = matchMedia('(min-width: 1024px)');
  const codes = ['en', 'mr', 'hi'];
  const home = document.querySelector('#languages');
  const packages = document.querySelector('#pkg-lang');
  const privacy = footer.querySelector('[data-privacy-choices]');
  const slot = privacy && privacy.parentNode;
  const originalPrivacy = privacy && privacy.textContent;
  const originalLinks = new Map(Array.from(footer.querySelectorAll('a'), a => [a.getAttribute('href'), a]));
  let root, selected;
  // Labels follow the same en/mr/hi order as the language picker.
  const groups = [
  ['Discover Nashik|नाशिक फिरा|नाशिक घूमें',
  'discover-nashik/ All destinations|सर्व ठिकाणे|सभी जगहें',
  'discover-nashik/trimbakeshwar/ Trimbakeshwar|त्र्यंबकेश्वर|त्र्यंबकेश्वर',
  'discover-nashik/panchavati/ Panchavati & Ramkund|पंचवटी व रामकुंड|पंचवटी और रामकुंड',
  'discover-nashik/sula-vineyards/ Sula Vineyards|सुला व्हाइनयार्ड्स|सुला वाइनयार्ड्स',
  'events/ Events in Nashik|नाशिकमधील कार्यक्रम|नाशिक के कार्यक्रम',
  'blog/ Travel guides|प्रवास मार्गदर्शिका|यात्रा गाइड'],
  ['Plan a visit|प्रवासाचे नियोजन|यात्रा की योजना',
  'plan-your-trip/ Trip planner|सहल आखा|यात्रा की योजना बनाएं',
  'transport/ Transport & routes|वाहतूक व मार्ग|परिवहन और रास्ते',
  'blog/trimbakeshwar-to-nashik-distance-route/,mr/trimbakeshwar-te-nashik-antar/,hi/trimbakeshwar-se-nashik-doori/ Trimbak route|त्र्यंबकचा मार्ग|त्र्यंबक का रास्ता',
  'blog/best-time-to-visit-nashik/ When to visit|कधी यावे|कब आएं',
  'accessible-nashik/ Accessible travel|सुलभ प्रवास|सुलभ यात्रा',
  'nashik-now/ Nashik now|आजचे नाशिक|आज का नाशिक'],
  ['Kumbh 2027|कुंभमेळा २०२७|कुंभ मेला २०२७',
  'kumbh-mela-2027/#dates,mr/kumbhmela-2027-snan-tarkha/,hi/kumbh-mela-2027-snan-tithiyan/ Bathing dates|स्नानाच्या तारखा|स्नान की तिथियां',
  'kumbh-mela-2027/map/ Interactive map|कुंभमेळा नकाशा|कुंभ का नक्शा',
  'blog/where-to-stay-nashik-kumbh-mela/,mr/kumbhmela-nivas-vyavastha/,hi/kumbh-mela-mein-rehne-ki-vyavastha/ Where to stay|कुठे राहावे|कहां ठहरें',
  'blog/nashik-kumbh-mela-e-pass-registration-2027/,mr/kumbhmela-e-pass/,hi/kumbh-mela-e-pass/ E-pass & registration|ई-पास व नोंदणी|ई-पास और पंजीकरण',
  'kumbh-mela-2027/live-updates/ Latest updates|ताज्या घडामोडी|ताज़ा जानकारी',
  'kumbh-mela-2027/plan-my-trip/#trip-enquiry,kumbh-mela-2027/plan-my-trip/?lang=mr#trip-enquiry,kumbh-mela-2027/plan-my-trip/?lang=hi#trip-enquiry Compare trip options →|पर्यायांची तुलना करा →|विकल्पों की तुलना करें →'],
  ['About & contact|आमच्याविषयी|हमारे बारे में',
  'about/ About us|आमची ओळख|हमारी जानकारी',
  'contact/ Contact us|संपर्क करा|संपर्क करें',
  'editorial-policy/ Editorial policy|संपादकीय धोरण|संपादकीय नीति',
  'sources/ Our sources|माहितीचे स्रोत|हमारे स्रोत',
  'press/ Press & media|प्रसारमाध्यमे|प्रेस और मीडिया',
  'updates/ Site updates|नवीन माहिती|नई जानकारी']];
  function display(code) {
    selected = codes.includes(code) ? code : 'en';
    const i = codes.indexOf(selected);
    const t = labels => labels.split('|')[i];
    const q = sel => root.querySelector(sel);
    root.lang = selected;
    q('.pc-langs').setAttribute('role', 'group');
    q('.pc-langs').setAttribute('aria-label', t('Guide language|मार्गदर्शिकेची भाषा|गाइड की भाषा'));
    root.querySelectorAll('.pc-langs button').forEach(b => b.setAttribute('aria-pressed', b.lang === selected));
    q('#pc-ask').textContent = t('Find your way around Nashik|नाशिकमध्ये काय शोधत आहात?|नाशिक में क्या ढूंढ रहे हैं?');
    q('#aboutN').textContent = t('An independent travel guide to Nashik. No government affiliation.|नाशिकसाठी स्वतंत्र प्रवास मार्गदर्शिका. शासकीय संकेतस्थळ नाही.|नाशिक की स्वतंत्र यात्रा गाइड। यह सरकारी वेबसाइट नहीं है।');
    q('strong').textContent = t('Nashik Tourism|नाशिक पर्यटन|नाशिक पर्यटन');
    q('small').textContent = '© 2026 ' + t('NashikTourism.com|नाशिक पर्यटन|नाशिक पर्यटन');
    q('input').placeholder = t('Temples, routes, stays…|मंदिरे, मार्ग, निवास शोधा…|मंदिर, रास्ते, ठहरने की जगह खोजें…');
    q('input').setAttribute('aria-label', q('input').placeholder);
    q('form button').setAttribute('aria-label', t('Search|शोधा|खोजें'));
    q('.pc-top').setAttribute('aria-label', t('Back to top|वर जा|ऊपर जाएं'));
    q('nav').setAttribute('aria-label', t('Footer|तळातील दुवे|फ़ुटर'));
    function link(item) {
      const split = item.indexOf(' ');
      const paths = item.slice(0, split).split(',');
      const path = '/' + (paths[i] || paths[0]);
      const source = originalLinks.get(path);
      const a = source ? source.cloneNode(false) : document.createElement('a');
      if (!source) a.href = path;
      a.textContent = t(item.slice(split + 1));
      return a;
    }
    q('nav').replaceChildren(...groups.map(([heading,...items], index) => {
      const column = document.createElement('section');
      const title = document.createElement('h3');
      title.textContent = t(heading);
      const links = document.createElement('div');
      links.className = 'pc-links';
      if (index === 3 && !document.querySelector('.home-partnership')) {
        items[items.length - 1] = 'advertise/ Advertise with us →|जाहिरात द्या →|विज्ञापन दें →';
      }
      links.append(...items.map(link));
      column.append(title, links);
      return column;
    }));
    const social = q('.pc-social');
    social.replaceChildren();
    // Localised guides keep the shared icons in a template to preserve their compact footer.
    const profiles = footer.querySelector('.postcard-profiles')?.content || footer.querySelector('.footer-social');
    for (const [name, labels] of [['instagram','Instagram|इन्स्टाग्राम|इंस्टाग्राम'],['facebook','Facebook|फेसबुक|फ़ेसबुक']]) {
      const src = profiles?.querySelector('a[href*="' + name + '"]');
      if (!src) continue;
      const a = src.cloneNode(true);
      a.setAttribute('aria-label', t(labels) + t(' (opens in a new tab)| (नवीन टॅबमध्ये उघडेल)| (नए टैब में खुलेगा)'));
      social.append(a);
    }
    const legal = q('.pc-legal');
    const bottom = [link('privacy/ Privacy|गोपनीयता|गोपनीयता')];
    if (privacy) {
      if (!home) privacy.textContent = t('Privacy choices|गोपनीयता पर्याय|गोपनीयता विकल्प');
      bottom.push(privacy);
    }
    bottom.push(link('disclaimer/ Disclaimer|अस्वीकरण|अस्वीकरण'));
    legal.replaceChildren(q('small'), ...bottom, q('.pc-top'));
  }
  function sync() {
    if (!wide.matches) {
      if (!root) return;
      if (privacy) {
        if (!home) privacy.textContent = originalPrivacy;
        slot.append(privacy);
      }
      root.remove();
      root = null;
      footer.classList.remove('has-postcard');
      return;
    }
    if (!root) {
      const template = document.createElement('template');
      template.innerHTML = `<div class="pc-wrap">
<div class="pc-find"><b id="pc-ask"></b><form action="/search/" role="search"><svg width="21" height="21" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="10" cy="10" r="7"/><path d="m15 15 6 6"/></svg><input name="q" required><button aria-label="Search">→</button></form>
      <div class="pc-langs"><button aria-label="English" lang="en">EN</button><button lang="mr">मराठी</button><button lang="hi">हिन्दी</button></div></div>
<div class="pc-pages">
      <div class="pc-post"><a class="pc-card" href="/"><img alt="" src="/godavari/ghats-phone-440.webp" loading="lazy" width="440" height="312"><strong></strong><svg class="pc-stamp" viewBox="0 0 100 100" aria-hidden="true"><defs><path id="pc-ring" d="M15 50a35 35 0 1 1 70 0a35 35 0 1 1-70 0"/></defs><circle cx="50" cy="50" r="47" fill="#fff2da" stroke="#a1431c" stroke-width="2"/><circle cx="50" cy="50" r="30" stroke="#a1431c" fill="none"/><text fill="#963818" font-size="12" letter-spacing="2.25" font-weight="700"><textPath href="#pc-ring">NASHIK • MAHARASHTRA • </textPath></text><text x="50" y="55" text-anchor="middle" font-size="18" font-weight="700" fill="#963818">नाशिक</text><path d="M34 62Q42 59 50 62T66 62M34 66Q42 63 50 66T66 66" fill="none" stroke="#963818"/></svg></a><p id="aboutN"></p>
      <div class="pc-social"></div></div><nav></nav></div>
<div class="pc-legal"><small></small><button class="pc-top" aria-label="Back to top" >↑</button></div></div>`;
      root = template.content.firstElementChild;
      root.querySelector('.pc-top').onclick = () => window.scrollTo(0, 0);
      root.querySelectorAll('.pc-langs button').forEach(b => b.onclick = () => {
        const picker = home || packages;
        const alternate = document.querySelector('.lang-toggle a[hreflang="' + b.lang + '"]');
        if (!picker && alternate) {
          alternate.click();
          return;
        }
        if (picker) picker.querySelector('button[lang="' + b.lang + '"]').click();
        if (!home) display(b.lang);
      });
      footer.append(root);
    }
    const trip = packages && document.querySelector('#trip-enquiry');
    const pageLang = document.documentElement.lang.split('-')[0];
    display(home ? pageLang : (trip && trip.lang) || selected || pageLang);
    footer.classList.add('has-postcard');
  }
  if (wide.addEventListener) wide.addEventListener('change', sync);
  else wide.addListener(sync);
  document.addEventListener('nt-lang', sync);
  if (packages) packages.addEventListener('click', sync);
  if (packages) window.addEventListener('load', sync);
  sync();
})();
