#!/usr/bin/env python3
"""
Generate the Kumbh hub (/kumbh-mela-2027/) and /kumbh-mela-2027/live-updates/.

URL stays /kumbh-mela-2027/ — it is the page that already ranks — but the
content is built to outlive 2027:

  * every date and figure is a fact from data/facts.json, shown with its status
    (verified / reported / not verified / disputed) and its source
  * the 'live band' and the navigation label follow the lifecycle phase in
    data/site-config.json, so the hub reads correctly before, during and after
    the Mela without hand-editing
  * information that has not been announced says so ('No official plan located')
    instead of being filled in

The removed claims are recorded in data/changelog.json and surface in the
corrections log on /editorial-policy/.
"""
import datetime as dt
import os
from datetime import date
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from nt import aeo, content, departures, kumbhcal, lifecycle, pagekit, render, statuslang, store  # noqa: E402
import chrome  # noqa: E402

CSS = """    .k-sec h2 { font-family: var(--font-display); font-size: clamp(1.3rem, 4.6vw, 1.9rem); font-weight:600; letter-spacing: var(--ls-heading); line-height: var(--lh-heading); color: var(--ink); margin-bottom: var(--s-2); scroll-margin-top: calc(var(--nav-h) + var(--tap) + var(--s-3)); }
    .k-sec h3 { font-family: var(--font-display); font-size: 1.05rem; font-weight:600; color: var(--ink); margin: var(--s-5) 0 var(--s-2); }
    .answer { background: var(--white); border: 1px solid var(--border); border-left: 4px solid var(--primary); border-radius: 0 var(--r-lg) var(--r-lg) 0; padding: var(--s-4) var(--s-5); margin-bottom: var(--s-5); }
    .answer .a-q { font-family: var(--font-display); font-size: 0.90rem; font-weight:600; color: var(--saffron-deep); margin-bottom: var(--s-1); }
    .answer p { color: var(--ink); line-height: 1.6; font-size: 1rem; margin: 0; }
    .answer a { color: var(--primary); text-decoration: underline; text-underline-offset: 2px; }
    .glance { display: grid; gap: var(--s-3); grid-template-columns: minmax(0, 1fr); }
    .glance .answer { margin: 0; }
    .date-rows { list-style: none; display: grid; gap: var(--s-3); }
    .date-rows li { display: grid; gap: var(--s-2); background: var(--white); border: 1px solid var(--border); border-radius: var(--r-lg); padding: var(--s-4) var(--s-5); }
    .dr-l { font-family: var(--font-display); font-size: 0.90rem; font-weight:600; color: var(--stone-ink); }
    .dr-d { font-family: var(--font-display); font-size: 1.2rem; font-weight:600; letter-spacing: var(--ls-heading); color: var(--ink); line-height: 1.25; }
    .dr-n { font-size: 0.86rem; color: var(--stone-ink); line-height: 1.5; }
    .loc-grid { display: grid; gap: var(--s-4); }
    .loc { background: var(--white); border: 1px solid var(--border); border-radius: var(--r-lg); padding: var(--s-5); }
    .loc h3 { margin-top: 0; }
    .loc p { color: var(--body-clr); line-height: 1.65; font-size: 0.96rem; }
    .loc a.nc-link { margin-top: var(--s-2); }
    .k-map { display: block; margin: var(--s-4) 0; max-width: 760px; } .k-map img { display: block; width: 100%; height: auto; border-radius: var(--r-lg); }
    .guide-links { list-style: none; display: grid; gap: var(--s-3); }
    .guide-links a { display: block; background: var(--white); border: 1px solid var(--border); border-radius: var(--r-lg); padding: var(--s-4) var(--s-5); min-height: var(--tap); }
    .guide-links a:hover { border-color: var(--primary); }
    .gl-k { display: block; font-family: var(--font-display); font-size: 0.86rem; font-weight:600; color: var(--saffron-deep); }
    .gl-t { display: block; font-family: var(--font-display); font-size: 0.98rem; font-weight:600; line-height: 1.3; color: var(--ink); margin-top: 2px; }
    .gl-d { display: block; font-size: 0.86rem; line-height: 1.5; color: var(--muted-strong); margin-top: 2px; }
    @media (min-width: 720px) { .glance { grid-template-columns: repeat(2, minmax(0, 1fr)); } .loc-grid { grid-template-columns: repeat(2, minmax(0, 1fr)); } .date-rows li { grid-template-columns: 14rem minmax(0, 1fr); align-items: start; } .guide-links { grid-template-columns: repeat(2, minmax(0, 1fr)); } }
    @media (min-width: 1024px) { .guide-links { grid-template-columns: repeat(3, minmax(0, 1fr)); } }"""

# Hub only, so /live-updates/ does not carry it. Phones: event and date columns are both visible without scrolling the table.
HUB_CSS = """
    .k-answer { padding-bottom: 0; } .k-answer .quick-answer { margin-bottom: var(--s-5); }
    @media (max-width: 719px) { #dates .key-facts { table-layout: fixed; width: 56rem; } #dates .key-facts tbody th { white-space: normal; } #dates .key-facts thead th:nth-child(1) { width: 9.5rem; } #dates .key-facts thead th:nth-child(2) { width: 11rem; } #dates .key-facts thead th:nth-child(3) { width: 11rem; } }"""

SOURCES = ["ntka", "divcom-gr", "divcom-approvals", "dgipr", "pib"]

TITLE = "Nashik Kumbh Mela 2027: Amrit Snan Dates & Guide"

QUICK_ANSWER = "Nashik Kumbh Mela 2027 runs from 31 October 2026 to 24 July 2028. The first two Amrit Snan (holy bathing) days are 2 August and 31 August 2027. The third is on 11 September at Ramtirth (Ramkund), Nashik, and 12 September at Kushavarta Tirth, Trimbakeshwar. See the <a href=\"https://simhasthamahakumbh.maharashtra.gov.in/amrut-snan-calendar-2027\">official Amrut Snan calendar</a>."


GUIDES = [
    ("Dates", "All Kumbh Mela 2027 snan dates", "The full calendar of bathing dates in our earlier guide.", "/blog/kumbh-mela-2027-all-snan-dates/"),
    ("Senior citizens", "Kumbh Mela for senior citizens", "Planning, health and ghat safety for older pilgrims.", "/blog/nashik-kumbh-mela-for-senior-citizens-2027/"),
    ("Women and solo travellers", "Kumbh Mela for women and solo travellers", "Practical guidance for travelling alone or as a woman.", "/blog/nashik-kumbh-mela-for-women-solo-travellers/"),
    ("International visitors", "Kumbh Mela for international tourists", "Visas, arrival and what to expect from abroad.", "/blog/nashik-kumbh-mela-for-international-tourists/"),
    ("Budget", "How to budget for the Kumbh Mela", "What to budget for and how to estimate it, in our where-to-stay guide.", "/blog/where-to-stay-nashik-kumbh-mela/#how-to-budget-for-kumbh-mela-2027"),
    ("Packing", "What to pack for the Kumbh Mela", "A packing checklist for crowds, weather and bathing.", "/kumbh-mela-2027/#what-to-pack"),
    ("Passes", "E-pass and registration guide", "What has and has not been announced about passes.", "/blog/nashik-kumbh-mela-e-pass-registration-2027/"),
    ("Where to stay", "Where to stay near Ramkund", "Areas and options, and what to book early.", "/blog/where-to-stay-nashik-kumbh-mela/"),
    ("Akharas", "Naga Sadhus at the Kumbh Mela", "Who the akharas are and what the processions are.", "/blog/naga-sadhus-kumbh-mela-nashik-2027/"),
    ("Sadhugram", "Sadhugram visitor guide", "The sadhu village inside the Mela.", "/blog/sadhugram-nashik-kumbh-mela-2027-visitor-guide/"),
    ("Rituals", "Pind daan at Nashik", "Ancestral rites at the ghats.", "/blog/pind-daan-nashik-kumbh-mela-2027/"),
    ("Comparison", "Nashik Kumbh vs Prayagraj Kumbh", "How the two differ: rivers, sites and setting.", "/blog/nashik-kumbh-mela-vs-prayagraj-kumbh/"),
    ("Helicopter", "Helicopter service: what has been reported", "A service reported as under planning; nothing confirmed.", "/blog/nashik-kumbh-mela-helicopter-tour-2027/"),
    ("Between the two sites", "Nashik to Trimbakeshwar distance", "Distance, bus, jeep and cab between the Kumbh sites.", "/blog/trimbakeshwar-to-nashik-distance-route/"),
    ("From the station", "Nashik Road station to Trimbakeshwar", "The last leg from Nashik's main railhead.", "/transport/nashik-road-station-to-trimbakeshwar/"),
    ("Ramkund to Trimbak", "Trimbakeshwar to Panchavati and Ramkund", "Travelling between the two bathing sites.", "/transport/trimbakeshwar-to-panchavati-ramkund/"),
    ("From Shirdi", "Shirdi to Trimbakeshwar", "Route, travel time and options by cab, bus or self-drive.", "/transport/shirdi-to-trimbakeshwar/"),
    ("From the airport", "Nashik airport to Trimbakeshwar", "The last leg from Ozar airport.", "/transport/nashik-airport-to-trimbakeshwar/"),
    ("Sula and Trimbak", "Trimbakeshwar to Sula Vineyards", "Pairing the temple with a vineyard visit.", "/transport/trimbakeshwar-to-sula-vineyards/"),
]

FAQS_RAW = [
    ("What does Simhastha mean?",
     "The Simhastha Kumbh is held when Jupiter (Guru) is in Leo (Simha Rashi). In the traditional account, drops of amrit fell at Nashik, and bathing in the Godavari during this period is held to be spiritually meritorious."),
    ("When is the Nashik Kumbh Mela?",
     "The Mela opens with the Dhwajarohan (flag-hoisting) on 31 October 2026 and concludes with the Dhwajavatarana (flag-lowering) on 24 July 2028. The main Amrit Snan dates are 2 August, 31 August and 11&ndash;12 September 2027. @@DATES_STATUS@@ &mdash; see <a href=\"#dates\">dates and sources</a>."),
    ("Is there a charge to attend the Kumbh Mela?",
     "We have not been able to confirm. Earlier versions of this guide said there is no charge; we have not found an official statement either way. Ask the Authority &mdash; see <a href=\"/sources/\">our sources</a>."),
    ("Do I need a pass or to register?",
     "No general-visitor pass or registration requirement has been announced in any official source we could locate. Registration has been reported for religious organisations and for student volunteers only. Read <a href=\"#passes\">passes and registration</a> and check with the Authority."),
    ("Is it safe to attend?",
     "Safety arrangements are set by the Authority, the police and the district administration, and are not yet published in a form we can verify. Follow official announcements and the instructions of police and volunteers on the day. See <a href=\"#safety\">safety, medical and emergencies</a>."),
    ("Can foreign nationals attend?",
     "We have found no announcement restricting foreign visitors, but have not been able to confirm the position with the Authority. Foreign nationals need a valid Indian visa to enter India &mdash; see our <a href=\"/blog/nashik-kumbh-mela-for-international-tourists/\">guide for international visitors</a>."),
]


def WA_ROW():
    url = aeo.whatsapp_url()
    return '<p class="link-row">%s</p>' % aeo.whatsapp_cta() if url else ""


def _lab(fid):
    f = render.facts_index()[fid]
    return render.FACT_BADGES[f["status"]][1].split(",")[0]


def hub_description(facts):
    """The search description. Its dates are read from facts.json, so it cannot disagree with the table."""
    d = [dt.date.fromisoformat(facts[x]["value"]) for x in ("kumbh.snan.1", "kumbh.snan.2", "kumbh.snan.3.nashik", "kumbh.snan.3.trimbak")]
    day = lambda x: "%d %s" % (x.day, x.strftime("%b"))  # noqa: E731
    third = "%d\u2013%s" % (d[2].day, day(d[3])) if d[2].month == d[3].month else "%s\u2013%s" % (day(d[2]), day(d[3]))
    return "Nashik Kumbh Mela 2027 Amrit Snan dates: %s, %s and %s. Plan your stay, route and parking for Ramkund and Trimbakeshwar." % (day(d[0]), day(d[1]), third)


def quick_faqs():
    """G6: quick-answer FAQ entries. Dates come from facts.json; each answer opens with its status label."""
    F = render.facts_index()
    strip = lambda x: re.sub(r"\s*\(.*?\)", "", F[x]["display"])  # noqa: E731
    return [
        ("Which river is the Nashik Kumbh Mela held on?",
         "%s: the Nashik&ndash;Trimbakeshwar Simhastha is held on the banks of the Godavari, according to the Authority&rsquo;s official FAQ. The two bathing sites are Ramtirth (Ramkund) in Nashik and Kushavarta Tirth at Trimbakeshwar, where the Godavari is traditionally said to rise." % _lab("kumbh.river")),
        ("Where is the Nashik Kumbh Mela held?",
         "%s: at two sites on the Godavari, Ramtirth (Ramkund) in Nashik and Kushavarta Tirth in Trimbakeshwar. The Authority&rsquo;s FAQ puts them about 28 km apart. Our own Google Maps reading is 30&ndash;31 km by road; the two figures count different things, so we show both." % _lab("kumbh.sites.two")),
        ("How long does the Nashik Kumbh Mela 2027 last?",
         "%s: the Mela runs from the flag-hoisting on %s to the flag-lowering on %s. The official major Mela period is %s. The three main Amrit Snan dates fall inside that window; see the dates section for each one." % (
             _lab("kumbh.mela.opening"), strip("kumbh.mela.opening"), strip("kumbh.mela.closing"), strip("kumbh.major-period"))),
        ("How many people are expected at the Nashik Kumbh Mela 2027?",
         "%s: no single official estimate has been confirmed. Published figures differ by scale: over 3 crore in a Ministry of Railways planning figure for stations, and 4&ndash;5 crore in press coverage of tourism planning. Treat both as planning projections, not counts, and do not rely on either for your own planning." % _lab("kumbh.attendance.estimate")),
        ("How do I register as a volunteer for the Nashik Kumbh Mela?",
         "%s: registration for student volunteers (&ldquo;Kumbhdoot&rdquo;) has been reported in the press, but we found no public sign-up page, and the official portal lists none. Ask the Authority through the channels on <a href=\"/sources/\">our sources page</a> before sharing any personal details with a third party." % _lab("kumbh.registration.volunteer")),
        ("Can I book a helicopter for the Nashik Kumbh Mela 2027?",
         "%s: a pilgrim helicopter service has been reported as under planning, but we found no operator, routes, prices or booking system, so there is nothing to book yet, and anyone selling seats now should be treated with caution. See our <a href=\"/blog/nashik-kumbh-mela-helicopter-tour-2027/\">helicopter guide</a> for what has been reported." % _lab("kumbh.helicopter.plan")),
    ]


def faq_pairs():
    """The FAQ with its one status sentence supplied by nt/statuslang.py (read from facts.json at build time)."""
    return [(q, a.replace("@@DATES_STATUS@@", statuslang.faq_dates_sentence())) for q, a in FAQS_RAW] + quick_faqs()


def fact_row(label, fid, facts, note=None):
    f = facts[fid]
    n = '<p class="dr-n">%s</p>' % note if note else ""
    return """<li><span class="dr-l">%s</span><div><p class="dr-d">%s</p><p class="dr-n">%s &middot; Source: %s</p>%s</div></li>""" % (
        render.esc(label), render.fact_value_html(f), render.fact_badge(f["status"], f.get("verifiedAt")), render.fact_source_html(f), n)


def fact_li(f):
    return """<li><span class="t-fl">%s &mdash; %s</span><span class="t-fv">%s</span><span class="t-fs">%s &middot; Source: %s</span></li>""" % (
        render.esc(f["subject"]), render.esc(f["fact"]), render.fact_value_html(f), render.fact_badge(f["status"], f.get("verifiedAt")), render.fact_source_html(f))


def live_band(prof, *, on_feed=False, on_hub=False):
    """'NASHIK — LIVE': only rendered visible in the live phase, but always in
    the markup so /site.js can switch it on the right day on a stale page."""
    # Keep the link useful on cached pages without repeating a headline that can expire.
    if on_feed:
        text = '<a class="lb-link" href="#notices">Travel notices</a> &middot; <a class="lb-link" href="#next-dates">Next dates</a>'
    elif on_hub:
        text = '<a class="lb-link" href="/kumbh-mela-2027/live-updates/">Kumbh travel notices and next dates</a>'
    else:
        latest = content.live_updates(limit=1)
        text = ('Latest: <a class="lb-link" href="/updates/#u-%s">%s</a>' % (render.esc(latest[0]["id"]), render.esc(latest[0]["title"]))
                if latest else 'Verified notices, transport and safety information are on <a class="lb-link" href="/kumbh-mela-2027/live-updates/">Kumbh live updates</a>.')
    return """<div class="live-band" data-phase-flag="liveBand"%s role="region" aria-label="Kumbh live status">
  <div class="lb-inner"><span class="lb-tag"><span class="lb-dot" aria-hidden="true"></span>Nashik &mdash; Live</span>
  <span class="lb-text">%s</span></div></div>""" % ("" if prof["liveBand"] else " hidden", text)


HUB_PUBLISHED = "2026-11-21"   # first commit of the hub generator


def phase_json():
    import json
    return '<script type="application/json" id="nt-phases">%s</script>' % json.dumps(lifecycle.client_payload()).replace("</", "<\\/")


def parva_counts():
    """'65 entries for Ramtirth and 41 for Kushavarta Tirth', from data/kumbh-calendar.json (the one place those dates live)."""
    st = kumbhcal.stats()
    return "%d entries for Ramtirth and %d for Kushavarta Tirth" % (st["n"], st["t"])


def bathing_calendar(facts):
    """Four visit choices, from the same records used by the source table."""
    days = []
    for fid, label, site in (
        ("kumbh.snan.1", "First bath", "Both sites"),
        ("kumbh.snan.2", "Second bath", "Both sites"),
        ("kumbh.snan.3.nashik", "Third bath", "Ramkund, Nashik"),
        ("kumbh.snan.3.trimbak", "Third bath", "Kushavarta, Trimbakeshwar"),
    ):
        fact = facts[fid]
        day = date.fromisoformat(fact["value"])
        days.append('<li><span>%s &middot; %s</span><time datetime="%s">%d %s %d</time>'
                    '<strong>%s</strong>%s</li>' % (label, day.strftime("%a"), day.isoformat(),
                    day.day, day.strftime("%b"), day.year, site, render.fact_badge(fact["status"], fact.get("verifiedAt"))))
    return '<ol class="bath-days">%s</ol>' % "".join(days)


def guide_panel(section):
    """Retain the original section anchors and content inside native disclosures."""
    match = re.search(r"<h2[^>]*>.*?</h2>", section, re.S)
    if not match or not section.endswith("</div></section>"):
        raise ValueError("Expected a hub section with a heading")
    return (section[:match.start()] + '<details class="hub-panel"><summary>' + match.group()
            + '</summary>' + section[match.end():-len("</div></section>")] + '</details></div></section>')


def hub():
    facts = render.facts_index()
    prof = lifecycle.profile()
    f_ = lambda fid: facts[fid]  # noqa: E731
    kumbh_live = content.kumbh_notices()[:3]
    roads_live = content.live_updates(categories=["Roads", "Transport", "Railways"], limit=3)
    stamp = max([f.get("lastCheckedAt") or "" for f in facts.values() if f["id"].startswith("kumbh.")] + [""]) or None
    # The page's own "last updated" also moves when its wording or layout changes (data/changelog.json), as in sitemap.xml.
    modified = max([(stamp or HUB_PUBLISHED)[:10]] + [e["date"] for e in store.load("changelog")["entries"] if e["path"].split("#")[0] == "/kumbh-mela-2027/"])
    nav = "".join('<li><a href="#%s">%s</a></li>' % (i, l) for i, l in [
        ("dates", "Bathing dates"), ("find-a-stay", "Hotels"), ("map", "Map"),
        ("from-your-city", "From your city"), ("getting-here", "Travel"), ("passes", "Passes"), ("parking-roads", "Parking"),
        ("safety", "Safety"), ("faqs", "FAQs")])

    head = pagekit.page_head(
        "Nashik Kumbh Mela 2027: <em>Amrit Snan</em> Dates and Travel Guide",
        "Plan your Simhastha Kumbh Mela (" + statuslang.DEVANAGARI + ") visit around your bathing date and ghat.",
        crumbs=[("Home", "/"), ("Kumbh Mela 2027", None)], eyebrow="Nashik & Trimbakeshwar",
        extra='<p class="booking-stay-jump"><a class="btn btn-gold" href="#find-a-stay">Find hotels</a>'
        '<a class="btn btn-primary" href="/kumbh-mela-2027/plan-my-trip/#trip-enquiry">Plan my trip &rarr;</a></p>'
        '<p class="hub-langs"><a lang="hi" href="/hi/kumbh-mela-2027/">हिन्दी</a> &middot; '
        '<a lang="mr" href="/mr/kumbhmela-2027/">मराठी</a></p>')

    credentials = '<p class="ph-stamp"><span>Facts last checked: <strong>%s</strong></span><span>Phase: <strong>%s</strong></span></p>' % (
        render.esc(render.fmt_date(stamp) if stamp else "not recorded"), render.esc(prof["label"]))
    credentials += aeo.byline(modified, None, HUB_PUBLISHED)
    answer = '<section class="sec k-sec k-answer" aria-label="Quick answer"><div class="inner">%s</div></section>' % aeo.quick_answer(QUICK_ANSWER)
    glance = """<section class="sec k-sec" id="at-a-glance" aria-labelledby="h-glance"><div class="inner">
  <h2 id="h-glance">The Kumbh at a glance</h2>
  <p class="prose">%(lede)s</p>
  <div class="status-notice" role="note"><p class="sn-title">What is confirmed, and what is not</p>
  <p>%(notice)s Other figures, such as attendance and spending, have not been verified. Items marked <strong>Reported</strong> come from credible reporting or an official page we have located but not yet re-read; items marked <strong>Sources differ</strong> show every figure with what it counts. The Authority&rsquo;s own announcements are the source of truth &mdash; see <a href="/sources/">our sources</a>.</p></div>

  <div class="glance">
    <div class="answer"><p class="a-q">What is it?</p><p>The Simhastha Kumbh Mela, one of the four Kumbh Melas held in rotation in India, held at Nashik and Trimbakeshwar on the Godavari when Jupiter is in Leo.</p></div>
    <div class="answer"><p class="a-q">Where is it?</p><p>Ramkund in Nashik city (Panchavati) and Kushavarta Tirtha at Trimbakeshwar, %(dist)s &mdash; <a href="#locations">the two locations</a>.</p></div>
    <div class="answer"><p class="a-q">When is it?</p><p>Opens on %(open)s and concludes on %(close)s. Main bathing dates: <a href="#dates">see the calendar</a>.</p></div>
    <div class="answer"><p class="a-q">Do I need a pass?</p><p>No general-visitor pass has been announced that we could locate. <a href="#passes">Passes and registration</a>.</p></div>
    <div class="answer"><p class="a-q">How do I get there?</p><p>By rail to Nashik Road, by road, or via Nashik (Ozar) Airport. <a href="#getting-here">Getting here</a> and the <a href="/transport/">transport hub</a>.</p></div>
    <div class="answer"><p class="a-q">What has changed recently?</p><p>%(recent)s</p></div>
  </div>
</div></section>""" % {
        "dist": "about 30&ndash;31 km (Google Maps, 22 Nov 2026)",
        "open": render.fact_inline("kumbh.mela.opening", facts, flag=False),
        "close": render.fact_inline("kumbh.mela.closing", facts, flag=False),
        "notice": statuslang.hub_notice(),
        "lede": statuslang.hub_lede(),
        "recent": (('<a href="/updates/#u-%s">%s</a> (%s).' % (render.esc(kumbh_live[0]["id"]), render.esc(kumbh_live[0]["title"]), render.esc(render.fmt_date(kumbh_live[0]["publishedAt"], short=True))))
                   if kumbh_live else "Nothing new is published. See <a href=\"/kumbh-mela-2027/live-updates/\">live updates</a>.")}

    booking = aeo.booking_stay_card(
        "Stay near your bathing ghat",
        "Choose Nashik for Ramkund or Trimbakeshwar for Kushavarta. The two sites are about 30–31 km apart by road. Compare rates and availability on Booking.com.",
        [("Nashik", "kumbh-hub-nashik", "Search Nashik hotels"),
         ("Trimbakeshwar", "kumbh-hub-trimbak", "Search Trimbakeshwar hotels")],
        anchor="find-a-stay")
    hotel = """<section class="sec k-sec hub-stays" aria-label="Hotels and trip enquiries"><div class="inner">
      %s
      <div class="stay-help"><div><h2>Travelling with family or a group?</h2>
      <p>Share your dates, group size and budget. This is an enquiry, not a reservation.</p></div>
      <a class="btn btn-primary" href="/kumbh-mela-2027/plan-my-trip/#trip-enquiry">Compare trip options &amp; enquire &rarr;</a></div>
      <div class="stay-tools"><a href="/blog/where-to-stay-nashik-kumbh-mela/#stay-finder">Compare stay areas</a>
      <a href="/kumbh-mela-2027/plan-my-trip/#trip-budget">Estimate trip budget</a>
      <a href="/blog/dharamshalas-ashrams-nashik-kumbh-2027/">Dharamshalas &amp; ashrams</a></div>
    </div></section>""" % booking

    map_block = """<section class="sec sec-alt k-sec" id="map" aria-labelledby="h-map"><div class="inner">
  <h2 id="h-map">Explore the Kumbh map</h2>
  <p class="prose">We painted Nashik, Trimbakeshwar and the whole district as one map. Find the ghats and temples, see the parking listed for your road, or plan your snan day and send it to your family. In English, Marathi and Hindi.</p>
  <a class="k-map" href="/kumbh-mela-2027/map/"><img src="/kumbh-mela-2027/map/img/share.jpg" alt="Painted map of Panchavati with Ramkund, the Godavari and the temples around it" width="1200" height="630" loading="lazy" decoding="async" /></a>
  <p><a class="btn btn-primary" href="/kumbh-mela-2027/map/">Open the Kumbh map</a></p>
</div></section>"""

    def date_tr(label, fid, note=""):
        f = facts[fid]
        return "<tr><th scope=\"row\">%s</th><td>%s</td><td>%s</td><td>%s</td><td>%s</td></tr>" % (
            label, render.fact_value_html(f), render.fact_badge(f["status"], f.get("verifiedAt")), render.fact_source_html(f), render.esc(note))
    date_rows = "".join([
        date_tr("Mela opens (flag-hoisting)", "kumbh.mela.opening", "Reported as a simultaneous ceremony at Ramkund and Kushavarta."),
        date_tr("First Amrit Snan", "kumbh.snan.1"),
        date_tr("Second Amrit Snan", "kumbh.snan.2"),
        date_tr("Third Amrit Snan: Nashik (Ramtirth, Ramkund)", "kumbh.snan.3.nashik"),
        date_tr("Third Amrit Snan: Trimbakeshwar (Kushavarta Tirth)", "kumbh.snan.3.trimbak"),
        date_tr("Mela concludes (flag lowered)", "kumbh.mela.closing"),
        date_tr("Major Mela period", "kumbh.major-period"),
        date_tr("Nagar Pradakshina (Nashik)", "kumbh.nagar-pradakshina")])
    dates = """<section class="sec sec-alt k-sec" id="dates" aria-labelledby="h-dates"><div class="inner">
  <h2 id="h-dates">Amrit Snan dates for 2027</h2>
  %(calendar)s
  <p class="prose">For the third Amrit Snan, choose your ghat before booking. Ramkund in Nashik and Kushavarta in Trimbakeshwar have different dates. Check the <a href="%(official_calendar)s" data-track="official_source_click" data-track-item="ntka-snan-calendar">official Snan calendar</a> before you <a href="/blog/where-to-stay-nashik-kumbh-mela/#stay-finder">compare places to stay</a>.</p>
  <details class="hub-sources"><summary>Full calendar, sources and verification</summary>
  <p class="sec-sub">%(sub)s (<a href="https://simhasthamahakumbh.maharashtra.gov.in/faqs" rel="noopener noreferrer" data-track="official_source_click" data-track-item="ntka-faq">simhasthamahakumbh.maharashtra.gov.in/faqs</a>, last updated 17 November 2026). Amrit Snan is a common spelling. <a href="https://simhasthamahakumbh.maharashtra.gov.in/faqs" rel="noopener noreferrer" data-track="official_source_click" data-track-item="ntka-faq">The Authority</a> mainly writes Amrut Snan, and these bathing days were traditionally called Shahi Snan. All three names refer to the same days. Arrangements for each day have not been announced.</p>
  <div class="table-scroll" tabindex="0" role="region" aria-label="Table: Kumbh Mela 2027 dates with their status and source">
  <table class="key-facts"><caption>Kumbh Mela 2027 dates: verified status and the source of each</caption>
    <thead><tr><th scope="col">Event</th><th scope="col">Date</th><th scope="col">Status</th><th scope="col">Source</th><th scope="col">Note</th></tr></thead>
    <tbody>%(rows)s</tbody></table></div>
  <p class="prose" style="margin-top:var(--s-5);">The Authority&rsquo;s Snan Calendar (last updated 11 December 2026) also has Parvakal Muhurat lists for each site, %(parva)s %(parva_chip)s. These are per-site entries, not additional bathing days: some dates are in both lists and three Ramtirth entries are the Amrit Snan dates themselves. See <a href="/blog/kumbh-mela-2027-all-snan-dates/#authority-parvakal-muhurat-dates">all Amrit Snan dates and these lists by month</a> in our guide. Dates also appear as <a href="/events/">events</a>.</p>
</details>
</div></section>""" % {"calendar": bathing_calendar(facts), "official_calendar": render.esc(facts["kumbh.snan.3.nashik"]["calendarCheck"]["url"]), "rows": date_rows, "sub": statuslang.dates_sec_sub(), "parva": parva_counts(), "parva_chip": aeo.claim(f_("kumbh.snan.parvakal")["status"], short=True)}

    locations = """<section class="sec k-sec" id="locations" aria-labelledby="h-loc"><div class="inner"><span id="two-locations" class="anchor-alias"></span>
  <h2 id="h-loc">Two locations: Ramkund and Kushavarta</h2>
  <p class="sec-sub">Unlike other Kumbh Melas, the Nashik Kumbh spans two sites about %(dist)s apart. See the <a href="/blog/trimbakeshwar-to-nashik-distance-route/">Nashik to Trimbakeshwar distance and routes</a> for the table by starting point.</p>
  <!-- HUB-PHOTOS -->
  <div class="loc-grid">
    <div class="loc"><h3>Ramkund, Nashik (Panchavati)</h3><p>The principal bathing ghat on the Nashik side, associated with the Vaishnava akharas. In the Ramayana tradition, Rama bathed here during his exile.</p><a class="nc-link" href="/discover-nashik/panchavati/">Panchavati and Ramkund guide</a></div>
    <div class="loc"><h3>Kushavarta Tirtha, Trimbakeshwar</h3><p>The sacred bathing tank at the source of the Godavari, beside the Trimbakeshwar Jyotirlinga temple, associated with the Shaiva akharas.</p><a class="nc-link" href="/discover-nashik/trimbakeshwar/">Trimbakeshwar guide</a></div>
  </div>
</div></section>""" % {"dist": "30&ndash;31 km by road (Google Maps, 22 Nov 2026)"}

    getting = """<section class="sec sec-alt k-sec" id="getting-here" aria-labelledby="h-get"><div class="inner"><span id="how-to-reach" class="anchor-alias"></span>
  <h2 id="h-get">Getting to the Kumbh</h2>
  <p class="sec-sub">Rail, road and air. Special services for the Mela have not been announced in a form we could verify.</p>
  <ul class="t-facts">%(facts)s</ul>
  <ul class="t-links" style="margin-top:var(--s-4);"><li><a href="/transport/">Transport hub: air, train, bus, road, parking</a></li><li><a href="/blog/how-to-reach-nashik-for-kumbh-mela/">Our longer guide to reaching Nashik</a></li><li><a href="/blog/trimbakeshwar-to-nashik-distance-route/">Nashik to Trimbakeshwar distance, bus, jeep and cab</a></li><li><a href="/transport/nashik-road-station-to-trimbakeshwar/">From Nashik Road station to Trimbakeshwar</a></li></ul>
</div></section>""" % {"facts": "".join(fact_li(f_(x)) for x in ["kumbh.transport.special-services", "kumbh.rail.stations", "kumbh.rail.invest"])}

    passes = """<section class="sec k-sec" id="passes" aria-labelledby="h-pass"><div class="inner">
  <h2 id="h-pass">Passes and registration</h2>
  <p class="sec-sub">The most common question, and one we will not guess at.</p>
  <div class="fact-list">%(cards)s</div>
  <p class="prose" style="margin-top:var(--s-4);">Our <a href="/blog/nashik-kumbh-mela-e-pass-registration-2027/">e-pass and registration guide</a> was written before any official scheme was announced and carries a notice to that effect. Check the <a href="/sources/">Authority&rsquo;s official channels</a> before paying anyone for a &ldquo;pass&rdquo;.</p>
</div></section>""" % {"cards": "".join(render.fact_card(f_(x)) for x in ["kumbh.pass.general", "kumbh.portal.status", "kumbh.entry.charge"])}

    roads_block = ('<div class="update-list">%s</div>' % "".join(render.update_card(u, tag="h3", compact=True) for u in roads_live)) if roads_live else \
        '<p class="none">No live road, transport or railway notices right now. <a href="/updates/">See all updates</a>.</p>'
    parking = """<section class="sec sec-alt k-sec" id="parking-roads" aria-labelledby="h-park"><div class="inner">
  <h2 id="h-park">Parking, roads and traffic</h2>
  <p class="sec-sub">Parking areas, one-way systems and vehicle restrictions will be set by the police and the Authority and may change from day to day. The Authority&rsquo;s own parking page (last updated 11 December 2026) lists park-and-ride parking by entry road; shuttle timings and the final traffic plan are still to be published.</p>
  <div class="fact-list">%(card_official)s%(card)s</div>
  <p><a class="btn btn-outline" href="/blog/nashik-kumbh-mela-2027-parking-shuttle-bus/#parking-route-finder">Find parking by arrival road</a> <a href="/blog/nashik-kumbh-mela-2027-parking-shuttle-bus/">Read the full parking and shuttle guide</a></p>
  <h3>Latest road and transport notices</h3>
  %(roads)s
</div></section>""" % {"card": render.fact_card(f_("kumbh.parking.plan")), "card_official": render.fact_card(f_("kumbh.parking.official")), "roads": roads_block}

    stay = """<section class="sec k-sec" id="stay" aria-labelledby="h-stay"><div class="inner"><span id="where-to-stay" class="anchor-alias"></span>
  <h2 id="h-stay">Where to stay</h2>
  <p class="prose">Rooms near Ramkund and Trimbakeshwar are likely to be in demand around the main bathing dates, so decisions about where to stay are best made early. Our <a href="/blog/where-to-stay-nashik-kumbh-mela/">where-to-stay guide</a> covers areas and options. <a href="/blog/where-to-stay-nashik-kumbh-mela/#stay-finder">Compare hotels and pilgrim stays by area and facilities</a>, or <a href="/kumbh-mela-2027/plan-my-trip/#trip-budget">estimate your budget using your own quotes</a>. We do not track availability or prices &mdash; check the hotel or booking site directly. Official accommodation (such as Mela camps) has not been announced in a form we could verify.</p>
  <p><a class="btn btn-outline" href="#find-a-stay">Find hotels and check availability</a></p>
  <p class="sec-sub" style="margin:var(--s-3) 0 0;">We do not take bookings or handle payments.</p>
</div></section>"""

    e112 = f_("safety.emergency.number")
    safety = """<section class="sec sec-alt k-sec" id="safety" aria-labelledby="h-safe"><div class="inner">
  <h2 id="h-safe">Safety, medical and emergencies</h2>
  <div class="answer"><p class="a-q">In an emergency</p><p>Call <strong>%(num)s</strong>, India&rsquo;s single emergency number. %(badge)s</p></div>
  <h3>Reported medical arrangements</h3>
  <div class="fact-list">%(health)s</div>
  <p class="prose" style="margin-top:var(--s-4);">Crowd-management and security arrangements for the Mela will be set by the Authority and the police; we could not locate a published plan, so we do not describe one. On the day, follow the instructions of police and volunteers, agree a meeting point with your group, and keep the Authority&rsquo;s official contact details to hand &mdash; <a href="https://divcomnashik.maharashtra.gov.in/en/contact-details/" rel="noopener noreferrer" data-track="official_source_click" data-track-item="ntka-contact">Authority contact page (official)</a>.</p>
  <ul class="t-links"><li><a href="/blog/nashik-kumbh-mela-for-senior-citizens-2027/">Guide for senior citizens</a></li><li><a href="/blog/nashik-kumbh-mela-for-women-solo-travellers/">Guide for women and solo travellers</a></li></ul>
</div></section>""" % {"num": render.esc(e112["display"]), "badge": render.fact_badge(e112["status"], e112.get("verifiedAt")), "health": render.fact_card(f_("kumbh.health.plan"))}


    tips = """<section class="sec k-sec" id="tips" aria-labelledby="h-tips"><div class="inner"><span id="what-to-expect" class="anchor-alias"></span>
  <h2 id="h-tips">Practical tips for crowded days</h2>
  <p class="sec-sub">General advice for any large gathering &mdash; none of it depends on arrangements that have not been announced.</p>
  <ul class="prose" style="margin-left:1.3rem;">
    <li>Carry as little as you can, and keep valuables at your lodging.</li>
    <li>Agree a meeting point with your group before you leave, and keep each person&rsquo;s phone number written down.</li>
    <li>Download offline maps &mdash; mobile data can be slow in large crowds.</li>
    <li>Wear simple clothes you can bathe in, and shoes you can walk a long way in.</li>
    <li>Follow the instructions of police and volunteers over anything you read online, including here.</li>
  </ul>
</div></section>"""

    access = """<section class="sec k-sec" id="accessibility" aria-labelledby="h-acc"><div class="inner">
  <h2 id="h-acc">Accessibility at the Kumbh</h2>
  <p class="prose">Ramkund and Kushavarta are reached by steps, and arrangements for older and disabled pilgrims will be set by the Authority. We have not yet confirmed step-free routes, accessible toilets or assistance points. See <a href="/accessible-nashik/">Accessible Nashik</a> for how we classify access, the questions to ask, and what we are collecting.</p>
</div></section>"""

    guides = """<section class="sec sec-alt k-sec" id="guides" aria-labelledby="h-guides"><div class="inner">
  <h2 id="h-guides">Guides for every kind of visitor</h2>
  <p class="sec-sub">These guides were written before official arrangements were published. They are being checked against official sources one at a time; each shows a notice about how current it is.</p>
  <ul class="guide-links">%s</ul>
</div></section>""" % "".join('<li><a href="%s"><span class="gl-k">%s</span><span class="gl-t">%s</span><span class="gl-d">%s</span></a></li>' % (render.esc(h), render.esc(k), render.esc(t), render.esc(d)) for k, t, d, h in GUIDES)

    figures = """<section class="sec k-sec" id="figures" aria-labelledby="h-fig"><div class="inner">
  <h2 id="h-fig">Figures: attendance and spending</h2>
  <p class="sec-sub">Numbers about the Kumbh are published at very different scales depending on what they count. We show each one with its scope and source rather than choosing one &mdash; and we have <a href="/updates/#u-2026-10-04-kumbh-figure-withdrawn">withdrawn an earlier figure</a> we could not source.</p>
  <div class="fact-list">%s</div>
</div></section>""" % "".join(render.fact_card(f_(x)) for x in ["kumbh.devplan.amount", "kumbh.attendance.estimate", "kumbh.rail.invest"])


    def pk(title, items, note=""):
        return '<details class="faq-item"><summary>%s</summary><div class="faq-answer">%s<ul>%s</ul></div></details>' % (
            title, ("<p>%s</p>" % note) if note else "", "".join("<li>%s</li>" % i for i in items))
    pack = """<section class="sec sec-alt k-sec" id="what-to-pack" aria-labelledby="h-pack"><div class="inner">
  <h2 id="h-pack">What to pack for the Kumbh Mela</h2>
  <p class="sec-sub">General packing advice from an independent site, not a list of official requirements. We have found no published rules on what may be carried into the Mela area, so check notices before you travel. On a bathing day, leave almost everything at your hotel.</p>
  %(groups)s
  <div class="status-notice" role="note"><p class="sn-title">Water and food</p><p>Do not drink water directly from the Godavari or from unknown sources. The press has reported a healthcare plan with temporary facilities and ambulances on bathing days, but exact locations are not published, so carry your own water and ORS and do not assume a facility will be near you. Eat freshly cooked food from established stalls. This is general advice, not medical advice.</p></div>
</div></section>""" % {"groups": "".join([
        pk("Clothes", ["2&ndash;3 sets of light cotton clothing, plus one extra set for after the holy dip", "A light jacket or shawl for early mornings and after bathing", "Comfortable walking sandals or rubber chappals rather than shoes; rubber slippers for the ghat area", "Leave at home: jeans, leather shoes, expensive or sentimental clothing, heavy woollens (unless it is cold), synthetic fabrics that do not breathe"],
           "Expect standing in water, long walks and crowds. Light colours reflect heat and make you easier to spot for your group."),
        pk("Documents and phone", ["Government photo ID (original and a photocopy) in a waterproof pouch", "Accommodation booking confirmation and a printed train or bus ticket", "Emergency contacts written on paper as well as saved offline; 112 is India&rsquo;s single emergency number", "Phone fully charged, a power bank, a charging cable, offline Google Maps for Nashik and a waterproof phone pouch", "Some cash, but not a large amount"],
           "Never keep documents in a back pocket or loose bag in a crowd. Mobile data may be slow on Amrit Snan days."),
        pk("Health and hygiene", ["ORS sachets, paracetamol, an antacid, antiseptic cream and bandages", "Personal prescription medicines (carry extra), sunscreen, mosquito repellent, eye drops", "A reusable water bottle, hand sanitiser, wet wipes, tissues and a small quick-dry towel"],
           "Ask your doctor or pharmacist what is suitable for you."),
        pk("Ghat day bag", ["One change of clothes in a waterproof bag, and a plastic bag for wet clothes", "ID in a waterproof pouch, a small amount of cash, phone and power bank", "Water bottle, ORS sachets and a few biscuits, a small towel, rubber chappals", "Leave at the hotel: laptop, camera, valuables, jewellery, excess cash and a heavy backpack"])])}

    def qa(q, fid, text):
        f = f_(fid)
        return '<div class="qa-row"><h3>%s</h3><p>%s %s <span class="qa-checked">Checked %s</span></p></div>' % (
            q, render.fact_badge(f["status"], f.get("verifiedAt")), text, render.fmt_date(f.get("lastCheckedAt"), short=True))

    sd = lambda x: render.esc(re.sub(r"\s*\(.*?\)", "", f_(x)["display"]))  # noqa: E731
    att = f_("kumbh.attendance.estimate")["alternatives"]
    quick = """<section class="sec sec-alt k-sec" id="quick-answers" aria-labelledby="h-quick"><div class="inner">
  <h2 id="h-quick">Nashik Kumbh Mela 2027: quick answers</h2>
  <p class="sec-sub">Short answers, each with its status. Sources are on the linked pages.</p>
  <div class="qa-list">%s</div>
</div></section>""" % "".join([
        qa("When does the Kumbh Mela start and end?", "kumbh.mela.opening", "Flag-hoisting (Dhwajarohan) on %s; flag-lowering (Dhwajavatarana) on %s. The official major Mela period is %s. <a href=\"#dates\">All dates</a>." % (sd("kumbh.mela.opening"), sd("kumbh.mela.closing"), sd("kumbh.major-period"))),
        qa("Which river is it held on?", "kumbh.river", "The Godavari, according to the Authority&rsquo;s FAQ."),
        qa("Where is it held?", "kumbh.sites.two", "Two sites: Ramtirth (Ramkund) in Nashik and Kushavarta Tirth in Trimbakeshwar, about 28 km apart per the Authority&rsquo;s FAQ. <a href=\"#locations\">Locations</a>."),
        qa("How many people are expected?", "kumbh.attendance.estimate", "No single official estimate is confirmed. Published figures: %s. Planning projections, not counts. <a href=\"#figures\">Figures</a>." % "; ".join("%s (%s)" % (render.esc(a["value"]), render.esc(re.sub(r"\s*\(.*?\)", "", a["source"]["name"]))) for a in att)),
        qa("Do I need to register or have a pass?", "kumbh.pass.general", "No general-visitor pass or registration has been announced in sources we could locate. <a href=\"#passes\">Passes and registration</a>."),
        qa("How do I register as a volunteer?", "kumbh.registration.volunteer", "Registration for student volunteers (&ldquo;Kumbhdoot&rdquo;) is reported in the press; we found no public sign-up page and the official portal lists none."),
        qa("Can I book a helicopter?", "kumbh.helicopter.plan", "A service is reported as under planning; no operator, routes, prices or booking system located. <a href=\"/blog/nashik-kumbh-mela-helicopter-tour-2027/\">Helicopter guide</a>."),
    ])

    faq_items = "".join('<details class="faq-item"><summary>%s</summary><div class="faq-answer"><p>%s</p></div></details>' % (render.esc(q), a) for q, a in faq_pairs())
    faqs = """<section class="sec sec-alt k-sec" id="faqs" aria-labelledby="h-faq"><div class="inner">
  <h2 id="h-faq">Frequently asked questions</h2>
  %s
</div></section>""" % faq_items

    signup = '<section class="sec k-sec" id="updates-signup"><div class="inner">%s</div></section>' % aeo.signup_block("kumbh-hub")
    verify = render.verify_block("/kumbh-mela-2027/", "reported", "2026-11-22", stamp, SOURCES,
                                 caveat="Kumbh information may evolve. Check with the official authority before travelling.", updated_at=modified)
    updates_block = ('<div class="update-list">%s</div>' % "".join(render.update_card(u, tag="h3", compact=True) for u in kumbh_live)) if kumbh_live else \
        '<p class="none">No live Kumbh updates right now. <a href="/kumbh-mela-2027/live-updates/">Kumbh live updates</a> will show verified notices as they are published.</p>'
    latest = """<section class="sec k-sec" id="latest" aria-labelledby="h-latest"><div class="inner">
  <h2 id="h-latest">Latest Kumbh updates</h2>
  %s
  <p class="link-row"><a class="btn btn-outline" href="/kumbh-mela-2027/live-updates/">Kumbh live updates</a><a class="btn btn-outline" href="/events/">Events and dates</a></p>
</div></section>""" % updates_block

    body = (head + live_band(prof, on_hub=True) + '\n<nav class="sec-nav" aria-label="On this page" data-section-nav><ul>%s</ul></nav>\n' % nav
            + answer + dates + hotel + guide_panel(stay) + map_block
            + '<div class="inner">' + departures.panel("en") + "</div>"
            + '<div class="hub-heading"><h2>Plan your visit</h2><a href="/kumbh-mela-2027/live-updates/">Live updates &rarr;</a></div>'
            + "".join(guide_panel(part) for part in (locations, getting, passes, parking, access, tips, guides)) + pack
            + safety + guide_panel(latest) + guide_panel(glance) + guide_panel(quick) + guide_panel(figures)
            + faqs + signup + '<section class="sec hub-credit"><div class="inner">%s%s</div></section>\n' % (credentials, verify)
            + phase_json())

    faq_ld = {"@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": render.plain(a)}} for q, a in faq_pairs()]}
    # Article with dateModified, same pattern as the blog guides (PR E1). datePublished is the date the hub was first committed.
    hub_desc = hub_description(facts)
    art_ld = aeo.article_ld("/kumbh-mela-2027/", TITLE, hub_desc,
                            HUB_PUBLISHED, modified, pagekit.OG_DEFAULT)
    html = pagekit.render(
        "/kumbh-mela-2027/", TITLE, hub_desc,
        body, crumbs=[("Home", "/"), ("Kumbh Mela 2027", "/kumbh-mela-2027/")], extra_head=departures.HEAD + '<link rel="stylesheet" href="/kumbh-mela-2027/hub.css" />'
                   '<script src="/kumbh-mela-2027/hub.js" defer></script>',
        css=CSS + HUB_CSS, jsonld=[art_ld, faq_ld, aeo.organization_ld()], raw_title=True,
        modified=modified, published=HUB_PUBLISHED)
    html = html.replace("</head>", '  <meta name="nt-section" content="kumbh" />\n</head>', 1)
    pagekit.write("/kumbh-mela-2027/", html)


def live_updates_page():
    prof = lifecycle.profile()
    notices = content.kumbh_notices()
    corrections = [u for u in notices if "correction" in (u.get("tags") or [])]
    live = [u for u in notices if u not in corrections]
    up_events = content.upcoming_kumbh_dates()
    stamps = []
    for label, items in (("Latest notice check", live), ("Latest calendar check", up_events)):
        stamp = content.latest_stamp(items, "lastCheckedAt")
        if stamp:
            stamps.append('<span>%s: <strong>%s</strong></span>' % (label, render.esc(render.fmt_dt(stamp))))
    stamps.append('<span>Phase: <strong>%s</strong></span>' % render.esc(prof["label"]))
    edits = ('<h2 class="sec-title">Editorial corrections</h2><div class="update-list">%s</div>' %
             "".join(render.update_card(u) for u in corrections)) if corrections else ""
    lst = ('<div class="update-list">%s</div>' % "".join(render.update_card(u) for u in live)) if live else """<div class="empty-state"><h3>No active travel notices</h3>
      <p>Check <a href="/sources/">the official sources</a> before departure for any new restrictions.</p></div>"""
    ev = ('<div class="event-list">%s</div>' % "".join(render.event_card(e) for e in up_events)) if up_events else ""
    head = pagekit.page_head(
        "Simhastha Kumbh Mela live updates",
        "Verified notices about the Simhastha Kumbh Mela (" + statuslang.DEVANAGARI + ") &mdash; transport, roads, safety, government announcements &mdash; each with its source and the time it was last checked.",
        crumbs=[("Home", "/"), ("Kumbh Mela 2027", "/kumbh-mela-2027/"), ("Live updates", None)], eyebrow="Kumbh Mela",
        extra='<p class="ph-stamp">%s</p>' % "".join(stamps))
    body = head + live_band(prof, on_feed=True) + """
<section class="sec k-sec"><div class="inner">
  <h2 class="sec-title" id="notices">Travel notices for Nashik and Trimbakeshwar</h2>
  <p class="sec-sub">Check the dates on each notice before travelling. Expired notices move to the <a href="/updates/archive/">archive</a>.</p>
  %s
  <h2 class="sec-title" id="next-dates" style="margin-top:var(--s-10);">Next dates</h2>
  <p class="sec-sub">%s</p>
  %s
  %s
  <p class="sec-sub">Moving between the two Kumbh sites? See the <a href="/blog/trimbakeshwar-to-nashik-distance-route/">distance from Nashik to Trimbakeshwar by road</a>.</p>
  %s
  <p class="link-row"><a class="btn btn-outline" href="/kumbh-mela-2027/">Kumbh hub</a><a class="btn btn-outline" href="/updates/">All updates</a><a class="btn btn-outline" href="/sources/">Our sources</a></p>
</div></section>
""" % (lst, statuslang.live_sub(), ev, edits, WA_ROW()) + phase_json()
    html = pagekit.render(
        "/kumbh-mela-2027/live-updates/", "Simhastha Kumbh Mela live updates: verified notices",
        "Read Nashik Simhastha Kumbh Mela notices with official sources, publication dates and verification details. Check the archive for earlier updates.",
        body, crumbs=[("Home", "/"), ("Kumbh Mela 2027", "/kumbh-mela-2027/"), ("Live updates", "/kumbh-mela-2027/live-updates/")],
        css=CSS, raw_title=True, page_type="CollectionPage", extra_head='<link rel="alternate" type="application/atom+xml" title="NashikTourism.com verified updates" href="/updates/feed.xml" />')
    html = html.replace("</head>", '  <meta name="nt-section" content="kumbh" />\n</head>', 1)
    pagekit.write("/kumbh-mela-2027/live-updates/", html)


def main():
    hub()
    live_updates_page()
    print("kumbh hub + live-updates built (phase: %s)" % lifecycle.profile()["id"])


if __name__ == "__main__":
    main()
