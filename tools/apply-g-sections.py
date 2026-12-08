#!/usr/bin/env python3
"""
PR G: facts-driven sections on hand-written guides, placed between markers so a rebuild is idempotent.

Nothing here types a date, time or distance: Kumbh dates come from data/facts.json (with each fact's own status chip), the Ramkund to
Trimbakeshwar distance from data/distances.json, and the Goda Aarti wording is a Reported lead with its named sources. Nothing is marked Verified here.
Runs before build-article-nav so the new headings reach the in-article contents.

Usage:  python3 tools/apply-g-sections.py [--check]
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "dest_extra"))
from nt import aeo, render, store  # noqa: E402
from nt.paths import ROOT  # noqa: E402
from nt.render import esc, fmt_date  # noqa: E402
from dest_extra import common  # noqa: E402

CHECKED = "2026-12-08"


def _markers(name):
    return "<!-- BEGIN:NT-%s -->" % name, "<!-- END:NT-%s -->" % name


def _put(html, name, block, anchor=None, replace_re=None, before=None):
    """Replace the marked block if present; otherwise insert it after `anchor` (a regex) or in place of `replace_re`."""
    b, e = _markers(name)
    full = "%s\n%s\n%s\n" % (b, block.strip("\n"), e)
    pat = re.compile(r"[ \t]*" + re.escape(b) + r".*?" + re.escape(e) + r"\n?", re.S)
    if pat.search(html):
        return pat.sub(lambda m: full, html, count=1)
    if replace_re is not None:
        m = re.search(replace_re, html, re.S)
        if not m:
            raise SystemExit("ERROR: %s: no place to put the block" % name)
        return html[:m.start()] + full + html[m.end():]
    if before is not None:
        m = re.search(before, html)
        if not m:
            raise SystemExit("ERROR: %s: no anchor" % name)
        return html[:m.start()] + full + "\n" + html[m.start():]
    m = None
    for m in re.finditer(anchor, html):
        pass
    if m is None:
        raise SystemExit("ERROR: %s: no anchor" % name)
    return html[:m.end()] + "\n" + full + html[m.end():]


def _f(fid):
    return render.facts_index()[fid]


def snan_dates_sentence():
    ids = ("kumbh.snan.1", "kumbh.snan.2", "kumbh.snan.3.nashik")
    fs = [_f(i) for i in ids]
    parts = [esc(re.sub(r"\s*\(.*\)", "", f["display"])) for f in fs]
    st = "verified" if all(f["status"] == "verified" for f in fs) else "reported"
    when = fs[0].get("verifiedAt")
    return parts, render.fact_badge(st, when if st == "verified" else None), _f("kumbh.snan.3.trimbak")


# ── G2: Ramkund ──────────────────────────────────────────────────────────────
def ramkund_top():
    r = next(x for x in store.load("distances")["rows"] if x["id"] == "ramkund")
    rep = aeo.claim("reported", short=True)
    nv = aeo.claim("not_verified", short=True)
    items = [
        ("<strong>Evening Goda Aarti:</strong> most often listed at about 7:00 to 8:00 PM, around sunset. One guide says daily; another says it shifts a little with the season. We found no time from the temple trust or the municipal corporation.", rep),
        ("<strong>Morning aarti:</strong> no time found. Check at the ghat.", nv),
        ("<strong>Ghat hours:</strong> sources differ (open at all hours in one listing, about 5:30 AM to 9:30 PM in our earlier copy).", aeo.claim("disputed", short=True)),
    ]
    lis = "".join("<li>%s %s</li>" % (t, c) for t, c in items)
    trawell = ("Trawell: Ram Kund", "https://www.trawell.in/maharashtra/nashik/ram-kund")
    ease = ("EaseIndiaTrip: Ramkund guide", "https://www.easeindiatrip.com/blog/?p=19949")
    ir = ("Incredible India: Ramkund", "https://www.incredibleindia.gov.in/en/maharashtra/nashik/ramkund")
    gm = r["sources"][0]
    rows = [
        ("Evening Goda Aarti", "About 7:00 to 8:00 PM, around sunset; varies by season", "reported", trawell, CHECKED),
        ("Seasonal variation", "A second guide: around sunset, shifting slightly with the season", "reported", ease, CHECKED),
        ("Morning aarti", "No time found", "not_verified", ("No source found", None), None),
        ("Ghat open hours", "Open at all hours (one listing) versus about 5:30 AM to 9:30 PM (our earlier copy)", "disputed", ir, CHECKED),
        ("Ramkund to Trimbakeshwar", "%s; %s by road" % (esc(r["km"].lower()), esc(r["time"].lower())), r["status"], (gm["name"], gm["url"]), r["verifiedAt"]),
    ]
    box = ('<aside class="quick-answer answer-box" aria-label="Goda Aarti answers"><p class="qa-label">Goda Aarti answers</p><ul class="answer-list">%s</ul></aside>' % lis)
    return ('<section class="x-top">\n<h2 id="goda-aarti-timings">Goda Aarti timings</h2>\n%s\n'
            '<p class="prose">If the time matters, treat 7:00 to 8:00 PM as a starting point and arrive early; do not rely on it on festival days or Amrut Snan days. More on how to confirm it is in the <a href="#godavari-aarti-time-at-ramkund">aarti section below</a>.</p>\n'
            '<h3>Ramkund key facts</h3>\n%s\n</section>' % (box, common.facts_table(rows, "Ramkund key facts")))


def ramkund_kumbh():
    parts, badge, trimb = snan_dates_sentence()
    return ('<p>The Amrut Snan dates for 2027 at Ramtirth (Ramkund), Nashik are <strong>%s</strong>, <strong>%s</strong> and <strong>%s</strong> %s, with the third snan also on '
            '<strong>%s</strong> at Kushavarta Tirth, Trimbakeshwar, according to the Nashik&ndash;Trimbakeshwar Authority&rsquo;s official FAQ. Procession timings, the order of bathing and when general public '
            'bathing opens have not been announced. See our <a href="/kumbh-mela-2027/#dates">Kumbh Mela 2027 dates</a>, <a href="/kumbh-mela-2027/#safety">safety notes</a> and <a href="/updates/">latest updates</a>.</p>'
            % (parts[0], parts[1], parts[2], badge, esc(re.sub(r"\s*\(.*\)", "", trimb["display"]))))


def apply_ramkund(html):
    html = _put(html, "G2-TOP", ramkund_top(), before=r'<h2 id="history-and-significance-of-ramkund">')
    old = re.compile(r"<p>The Amrut Snan dates for 2027 are <strong>2 August</strong>.*?</p>", re.S)
    html = _put(html, "G2-KUMBH", ramkund_kumbh(), replace_re=old.pattern) if "NT-G2-KUMBH" not in html else _put(html, "G2-KUMBH", ramkund_kumbh())
    return html


def refresh_toc(html):
    """build-article-nav only builds the 'On this page' card once; keep it in step with the headings this script adds."""
    import importlib.util
    spec = importlib.util.spec_from_file_location("ban", os.path.join(os.path.dirname(os.path.abspath(__file__)), "build-article-nav.py"))
    ban = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(ban)
    m = ban.BODY_RE.search(html)
    nav = re.search(r'(<nav aria-labelledby="on-this-page" data-section-nav>\s*<ul class="toc-list">)(.*?)(</ul>)', html, re.S)
    if not (m and nav):
        return html
    article = html[m.end():html.index("</article>", m.end())]
    items = []
    for h in ban.H2_RE.finditer(article):
        i = re.search(r'\bid="([^"]+)"', h.group("attrs"))
        if i:
            items.append('          <li><a href="#%s">%s</a></li>' % (i.group(1), ban.label(h.group("text"))))
    return html[:nav.start(2)] + "\n" + "\n".join(items) + "\n          " + html[nav.end(2):]


# ── G6: Kumbh quick answers on the e-pass and helicopter pages ────────────────
def _qa_box(rows):
    items = "".join("<li>%s <strong>%s</strong> %s</li>" % (render.fact_badge(_f(fid)["status"], _f(fid).get("verifiedAt")), lead, rest) for fid, lead, rest in rows)
    stamp = max(_f(fid).get("lastCheckedAt") or "" for fid, _, _ in rows)
    return '<ul class="answer-list">%s</ul>\n<p class="qa-checked">Last checked %s.</p>' % (items, esc(fmt_date(stamp)))


def epass_qa():
    return ('<h2 id="kumbh-registration-and-volunteer-registration">Kumbh Mela Registration and Volunteer Registration: What Has Been Announced?</h2>\n'
            '<p><strong>No registration or pass for general visitors has been announced, and volunteer registration is only reported in the press.</strong> Here is each question with its status.</p>\n'
            + _qa_box([
                ("kumbh.pass.general", "General visitors:", "no e-pass or registration requirement announced in sources we could locate."),
                ("kumbh.registration.volunteer", "Volunteers:", "registration for student volunteers (&ldquo;Kumbhdoot&rdquo;) is reported in the press. We found no public sign-up page and the official portal lists none."),
                ("kumbh.portal.status", "Official portal:", "the website is reported live; a mobile app was reported as approved, and its launch is not confirmed."),
            ])
            + '\n<p>If you want to volunteer, ask the Authority directly through the channels on <a href="/sources/">our sources page</a> before sharing personal details. See also the <a href="/kumbh-mela-2027/#quick-answers">Kumbh quick answers</a>.</p>')


EPASS_FAQS = [
    ("Where can I register for Nashik Kumbh Mela 2027?",
     "Not yet verified: no registration for general visitors has been announced, so there is nothing to register for and no official page to do it on. Registration is reported only for religious organisations and student volunteers. Check the Authority&rsquo;s own channels on <a href=\"/sources/\">our sources page</a> before you travel."),
    ("How do I register as a volunteer for Nashik Kumbh Mela 2027?",
     "Reported, not confirmed: the press describes registration for student volunteers called &ldquo;Kumbhdoot&rdquo;, but we found no public sign-up page, and the official portal lists none. Ask the Authority through the channels on <a href=\"/sources/\">our sources page</a> before sharing any personal details."),
]


def heli_qa():
    return ('<h2 id="can-you-book-a-helicopter-for-nashik-kumbh-mela-2027">Can You Book a Helicopter for Nashik Kumbh Mela 2027?</h2>\n'
            '<p><strong>Not yet: a helicopter service is reported as under planning, and there is nothing to book.</strong></p>\n'
            + _qa_box([
                ("kumbh.helicopter.plan", "Status:", "reported as under planning in press coverage of tourism-department plans."),
                ("kumbh.helicopter.plan", "Operator, routes, prices, booking system:", "none located in any source."),
            ])
            + '\n<p>Be wary of anyone selling seats now. If a service is announced, confirm it through <a href="/sources/">our sources page</a> before paying. For the Mela itself see the <a href="/kumbh-mela-2027/#quick-answers">Kumbh quick answers</a>.</p>')


HELI_FAQS = [
    ("How much will a helicopter ride for Nashik Kumbh Mela 2027 cost?",
     "Not yet verified: no price has been announced. The helicopter service is only reported as under planning, and we found no operator, route or fare. Be wary of any figure quoted now, since none has a source. We will add a price here only if the Authority or an operator publishes one."),
    ("When will helicopter booking open for Nashik Kumbh Mela 2027?",
     "Not yet verified: no booking date has been announced. A helicopter service is reported as under planning, but no operator or booking system has been located. Confirm any future announcement through the Authority&rsquo;s own channels on <a href=\"/sources/\">our sources page</a> before you pay anyone."),
]
FAQ_ANCHOR = r'<p style="font-size:\.82rem;color:var\(--muted\);border-top'


def _faq_block(pairs):
    return "\n".join("    <h3>%s</h3>\n    <p>%s</p>" % (q, a) for q, a in pairs)


def apply_epass(html):
    html = _put(html, "G6-QA", epass_qa(), before=r'<h2 id="frequently-asked-questions">')
    return _put(html, "G6-FAQ", _faq_block(EPASS_FAQS), before=FAQ_ANCHOR)


def apply_heli(html):
    html = _put(html, "G6-QA", heli_qa(), before=r'<h2 id="expected-routes-and-timings">')
    return _put(html, "G6-FAQ", _faq_block(HELI_FAQS), before=FAQ_ANCHOR)


PAGES = {
    "/blog/ramkund-ghat-nashik-guide/": apply_ramkund,
    "/blog/nashik-kumbh-mela-e-pass-registration-2027/": apply_epass,
    "/blog/nashik-kumbh-mela-helicopter-tour-2027/": apply_heli,
}


def main():
    check = "--check" in sys.argv
    changed = 0
    for path, fn in PAGES.items():
        full = os.path.join(ROOT, path.strip("/"), "index.html")
        before = open(full, encoding="utf-8").read()
        after = refresh_toc(fn(before))
        if after != before:
            changed += 1
            if not check:
                open(full, "w", encoding="utf-8").write(after)
    print("%s %d page(s)" % ("would update" if check else "updated", changed))


if __name__ == "__main__":
    main()
