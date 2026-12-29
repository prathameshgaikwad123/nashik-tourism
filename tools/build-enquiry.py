#!/usr/bin/env python3
"""
/kumbh-mela-2027/plan-my-trip/ (the Kumbh trip enquiry form) and /privacy/.

Backend: Formspree, which the site already uses for /contact/. No database. The form posts to NT_ENQUIRY_FORM_ACTION when
that repository variable is set, otherwise to the existing contact form with its own subject line (data/monetization.json >
enquiry). site.js submits it without leaving the page; with JavaScript off it is an ordinary POST.

Consent: a required checkbox with the plain wording below. Nothing is shared by the site itself: a person at NashikTourism.com reads each
enquiry and passes it on only to a partner, only when the enquirer ticked the box.
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from nt import aeo, analytics, departures, packages, pagekit, statuslang, store, trip_budget  # noqa: E402
from nt.render import esc, fmt_date  # noqa: E402

PATH = "/kumbh-mela-2027/plan-my-trip/"
CONSENT = ("I agree that NashikTourism.com may share these details with up to three verified travel partners, who will contact me about my trip. "
           "I can ask for my details to be deleted at any time through the contact page.")

CSS = """    .enq { max-width: 720px; }
    .enq .field { display: grid; gap: 6px; margin-bottom: var(--s-4); }
    .enq label, .enq legend { font-family: var(--font-display); font-weight:600; font-size: 0.90rem; color: var(--ink); }
    .enq .opt { font-weight: 400; color: var(--stone-ink); }
    .enq input[type=text], .enq input[type=tel], .enq input[type=email], .enq input[type=number], .enq select { width: 100%; min-height: 48px; padding: 0 var(--s-3); border: 1.5px solid var(--border-strong); border-radius: var(--r-md); background: #fff; font: inherit; color: var(--ink); }
    .enq input:focus-visible, .enq select:focus-visible, .enq .consent input:focus-visible { outline: 3px solid var(--focus); outline-offset: 2px; }
    .enq .row2 { display: grid; gap: var(--s-4); } @media (min-width: 640px) { .enq .row2 { grid-template-columns: 1fr 1fr; } }
    .enq fieldset { border: 0; padding: 0; margin: 0 0 var(--s-4); }
    #sf-review label:not([hidden]) { display:flex; gap:10px; align-items:center; min-height:46px; cursor:pointer; }
    #sf-review input[type=checkbox] { width:22px; height:22px; flex:none; }
    .enq .consent { display: flex; gap: var(--s-3); align-items: flex-start; padding: var(--s-4); background: var(--stone); border-radius: var(--r-lg); margin: var(--s-5) 0; }
    .enq .consent input { width: 24px; height: 24px; flex: none; margin-top: 2px; }
    .enq .consent label { font-weight: 400; font-size: 0.95rem; line-height: 1.55; }
    .enq .hp { position: absolute; left: -9999px; width: 1px; height: 1px; overflow: hidden; }
    .enq .fine { font-size: 0.88rem; color: var(--stone-ink); }
    .enq [role=alert] { padding: var(--s-3) var(--s-4); background: #FCE6D8; border-radius: var(--r-md); color: #8F3B0E; margin-bottom: var(--s-4); }
    .enq .ok { padding: var(--s-5); background: #E3F3EC; border-radius: var(--r-lg); color: #0B5B3D; }"""

BUDGET = ["Under ₹10,000", "₹10,000 to ₹25,000", "₹25,000 to ₹50,000", "Above ₹50,000"]
STAYS = [("dharamshala_ashram", "Dharamshala or ashram"), ("budget_hotel", "Budget hotel"), ("mid_hotel", "Mid-range hotel"),
         ("premium_hotel", "Premium hotel"), ("undecided", "Undecided"), ("none", "No accommodation needed")]
LANGS = [("hindi", "Hindi"), ("marathi", "Marathi"), ("gujarati", "Gujarati"), ("english", "English")]


def snan_options():
    """The Amrut Snan dates come from facts.json, with the status word beside each from the same data (a Reported date reads Reported)."""
    labels = [("kumbh.snan.1", "1st Amrut Snan"), ("kumbh.snan.2", "2nd Amrut Snan"), ("kumbh.snan.3.nashik", "3rd Amrut Snan (Nashik)"),
              ("kumbh.snan.3.trimbak", "3rd Amrut Snan (Trimbakeshwar)")]
    out = []
    for f, (fid, name) in zip(statuslang.facts([i for i, _ in labels]), labels):
        out.append('<option value="%s">%s: %s (%s)</option>' % (esc(fid), esc(name), esc(fmt_date(f["value"], short=True)), esc(statuslang.label(f["status"]))))
    return "".join(out)


def select(name, label, options, required=True, note=""):
    opts = "".join('<option value="%s">%s</option>' % (esc(v), esc(t)) for v, t in options)
    return ('<div class="field"><label for="%(n)s">%(l)s%(o)s</label><select id="%(n)s" name="%(n)s"%(r)s><option value="" disabled selected>Choose one</option>%(opts)s</select>%(note)s</div>'
            % {"n": name, "l": esc(label), "o": "" if required else ' <span class="opt">(optional)</span>', "r": " required" if required else "", "opts": opts, "note": note})


def form_html(action=None):
    action = action or aeo.enquiry_action()
    dates = ('<div class="field"><label for="dates">Approximate dates</label><select id="dates" name="dates" required><option value="" disabled selected>Choose one</option>%s'
             '<option value="a_month">A month, not a snan date (write it below)</option><option value="not_decided">Not decided yet</option></select></div>'
             '<div class="field"><label for="month">Month, if you chose &ldquo;a month&rdquo; <span class="opt">(optional)</span></label><input id="month" name="month" type="text" autocomplete="off" /></div>' % snan_options())
    choices = "".join(
        '<label hidden><input type="checkbox" value="%s" /> %s</label>'
        % (esc(row["name"]), esc(row["name"]))
        for row in sorted(store.load("stay-finder")["stays"], key=lambda r: r["name"]))
    return """<form id="enquiryForm" class="enq" action="%(action)s" method="POST">
  <input type="hidden" name="_subject" value="Kumbh trip enquiry" />
  <input type="hidden" name="topic" value="kumbh_trip_enquiry" />
  <div class="hp" aria-hidden="true"><label>Leave this empty <input type="text" name="_gotcha" tabindex="-1" autocomplete="off" /></label></div>
  %(quote)s
  <div class="row2">
    <div class="field"><label for="name">Your name</label><input id="name" name="name" type="text" required autocomplete="name" /></div>
    <div class="field"><label for="phone">Phone (WhatsApp)</label><input id="phone" name="phone" type="tel" required autocomplete="tel" inputmode="tel" /></div>
  </div>
  <div class="field"><label for="email">Email <span class="opt">(optional)</span></label><input id="email" name="email" type="email" autocomplete="email" /></div>
  <div class="row2">
    <div class="field"><label for="from">Travelling from (city and state)</label><input id="from" name="travelling_from" data-origins="%(origins)s" type="text" required autocomplete="address-level2" /></div>
    <div class="field"><label for="group">Group size</label><input id="group" name="group_size" type="number" min="1" max="200" inputmode="numeric" required /></div>
  </div>
  %(dates)s
  %(budget)s
  %(stay)s
  <fieldset hidden id="sf-review" style="min-width:0;border:1px solid var(--border-strong);border-radius:12px;padding:16px">
    <legend>Ask about saved stays (optional)</legend>
    <p>Tick the places you want to include in your enquiry. Availability and prices need confirmation.</p>
    %(choices)s
    <input type="hidden" name="preferred_stays" disabled />
    <a href="/blog/where-to-stay-nashik-kumbh-mela/#stay-finder">Edit saved stays</a>
  </fieldset>
  %(lang)s
  <div class="consent"><input id="consent" name="consent" type="checkbox" value="yes" required /><label for="consent">%(consent)s</label></div>
  <p id="enqError" role="alert" tabindex="-1" hidden></p>
  <button class="btn btn-purple submit-btn" type="submit">Send my enquiry</button>
  <p class="fine">NashikTourism.com does not take bookings or payments and does not sell anything on this page. See the <a href="/privacy/">privacy notice</a>.</p>
</form>
<div id="enqSuccess" class="enq ok" role="status" hidden><p><strong>Thank you. We have your enquiry.</strong> A person at NashikTourism.com reads each one. With your permission, we may share your enquiry with up to three verified travel partners who can contact you by phone.</p></div>""" % {
        "origins": esc(json.dumps(departures.origins())),
        "quote": select("quote_for", "What would you like a quote for?", [
            ("general", "General planning only"), ("cab_one_way", "One-way cab to Nashik"),
            ("cab_return", "Return cab trip"), ("stay", "Accommodation only"),
            ("package", "Transport and stay package"), ("local", "Local transfers in Nashik")],
            required=False, note='<p class="fine">We check requests manually. Quotes depend on partner coverage and availability.</p>'),
        "choices": choices, "action": esc(action), "dates": dates,
        "budget": select("budget", "Budget for the whole trip, per person, not counting travel to Nashik", [(b, b) for b in BUDGET]),
        "stay": select("accommodation", "Accommodation type", STAYS), "lang": select("language", "Language you prefer to be contacted in", LANGS),
        "consent": esc(CONSENT)}


def enquiry_page():
    pf = statuslang.facts(["kumbh.pass.general"])[0]
    facts_note = "A general-visitor Kumbh pass: %s." % esc(statuslang.label(pf["status"], pf.get("verifiedAt")))
    body = pagekit.page_head("Plan my Kumbh trip", "Compare a stay, a return cab or a combined trip. With your permission, a verified travel partner may contact you.",
                             crumbs=[("Home", "/"), ("Kumbh Mela 2027", "/kumbh-mela-2027/"), ("Plan my trip", None)], eyebrow="Kumbh Mela 2027") + """
<section class="sec"><div class="inner">
  %(packages)s
%(calculator)s
  <div id="trip-fields" tabindex="-1">
  <h2>Send a trip enquiry</h2>
  <div class="status-notice" role="note"><p class="sn-title">Before you send</p>
  <p>%(note)s This form is not a booking and not a pass. See <a href="/kumbh-mela-2027/#passes">passes and registration</a>. Anyone who asks you to pay for a Kumbh &ldquo;pass&rdquo; is not acting for the Authority.</p></div>
  %(form)s
  </div>
  <p>Travelling by road? <a href="/blog/nashik-kumbh-mela-2027-parking-shuttle-bus/#parking-route-finder">Find the published parking arrangement for your arrival route</a> before estimating your trip.</p>
  <section aria-labelledby="family-trip-budget">
    <h2 id="family-trip-budget">Can a family of four visit Nashik Kumbh from Mumbai for ₹30,000?</h2>
    <p class="prose">For three days and two nights, subtract your Mumbai–Nashik return fares and a reserve from ₹30,000 first. The rest must cover rooms, meals and local travel for all four people. The calculator above leaves out the journey to and from Nashik.</p>
    <p class="prose"><strong>Example spending limits only.</strong> If you set aside ₹6,000 for all four return tickets and ₹3,000 for unexpected costs, your Nashik budget is ₹21,000. Here is one way to divide it.</p>
    <ul class="prose">
      <li><strong>Meals</strong> — ₹500 per person per day × 4 people × 3 days = ₹6,000.</li>
      <li><strong>Local travel</strong> — allow ₹3,000 for the group, including the trip back to the station.</li>
      <li><strong>Rooms</strong> — ₹12,000 remains for two nights. That allows ₹6,000 a night for one room approved for four guests, or ₹3,000 per room per night if you need two.</li>
    </ul>
    <p class="prose">These amounts illustrate the arithmetic. Ask for a tax-inclusive quote for your dates, including extra beds and any minimum stay. If you need two rooms at ₹4,000 each per night, the same plan costs ₹34,000 including the reserve.</p>
    <h3 id="three-day-family-plan">How should we split three days with two children and one ghat visit?</h3>
    <p class="prose"><strong>Day 1.</strong> Arrive, leave your bags at the stay and rest. Check the next day’s permitted approach and return pickup point for <a href="/kumbh-mela-2027/ramkund-or-trimbakeshwar-snan/">Ramkund or Kushavarta</a>.</p>
    <p class="prose"><strong>Day 2.</strong> Make the chosen ghat your only fixed outing. Agree on a meeting point before joining the approach route. Leave the afternoon free if the return walk takes longer than expected.</p>
    <p class="prose"><strong>Day 3.</strong> Keep the return train as your first priority. If it leaves early, <a href="/blog/where-to-stay-nashik-kumbh-mela/#early-return-train">choose your last night’s stay around station access</a>.</p>
  </section>
</div></section>
""" % {"note": facts_note, "packages": packages.panel(), "form": form_html(), "calculator": trip_budget.HTML.strip()}
    html = pagekit.render(PATH, "Plan my Kumbh trip: enquiry form", "Compare Nashik Kumbh 2027 stay and transport options, estimate your budget and request a quote in English, Hindi or Marathi.",
                          body, crumbs=[("Home", "/"), ("Kumbh Mela 2027", "/kumbh-mela-2027/"), ("Plan my trip", PATH)], css=CSS + trip_budget.CSS, extra_head='<link rel="stylesheet" href="/godavari/packages.css" /><script src="/packages.js" defer></script><script src="/trip-origin.js" defer></script><script src="/trip-budget.js" defer></script><script src="/stay-finder.js" defer></script>', raw_title=True)
    pagekit.write(PATH, html)


PRIVACY = """
<section class="sec"><div class="inner prose" style="max-width:760px">
  <p>This notice covers the details you give us through the contact form and the Kumbh trip enquiry form. NashikTourism.com is an independent travel guide, published by the NashikTourism.com Editorial Team.</p>
  <h2 id="what-we-collect">What we collect</h2>
  <p><strong>Contact form:</strong> your name, email address, optional phone number, topic, optional advertising choice and message. <strong>Trip enquiry form:</strong> your name, WhatsApp phone number, email (if you give one), where you are travelling from, group size, approximate dates, budget band, requested service, accommodation type and preferred language, plus whether you ticked the consent box. Forms are handled by Formspree, which passes each submission to us by email. We keep no database of enquiries.</p>
  <p>Stay Finder keeps saved property names in this tab’s session storage when available. Untick Save to remove a property. Only properties you tick on the enquiry form are included when you submit it. We do not send your shortlist to analytics.</p>
  <h2 id="travel-partners">Sharing with travel partners</h2>
  <p>If you tick the consent box on the trip enquiry form, we may share those details with up to three verified travel partners, who will contact you about your trip. A person at NashikTourism.com does this by hand, enquiry by enquiry. We do not share the details of anyone who did not tick the box, and we do not sell your details. Partners decide their own prices and terms; we do not take bookings or payments, and a partner never changes what we publish or how we verify it (see our <a href="/editorial-policy/#affiliate">editorial policy</a>).</p>
  <h2 id="deletion">Deletion and correction</h2>
  <p>You can ask us to delete or correct your details at any time through the <a href="/contact/?topic=privacy">contact page</a> (choose &ldquo;Privacy: delete or correct my details&rdquo;). We will remove them from our email records and tell any partner who received them to do the same.</p>
  <h2 id="analytics">Analytics and cookies</h2>
  <p>We use Google Analytics 4 to count visits and see which guides are read and which links are used, so we know what to improve. With analytics consent, we count successful enquiries by form type, contact topic and selected advertising format. Privacy requests are excluded. We do not use advertising features or advertising profiles. Your name, contact details and what you type into a form are never sent to analytics.</p>
  <ul>
    <li><strong>What it records:</strong> the pages you open (without any search words or other text after a &ldquo;?&rdquo; in the address), the page you came from, the kind of device and browser, an approximate location (city or region, worked out from your network address, which Google does not store), and clicks on outbound links, partner links and sponsored links. Search words on the site&rsquo;s search page are only counted in a shortened form, with email addresses and long numbers removed.</li>
    <li><strong>Your choice:</strong> on your first visit a notice asks you to accept or decline. %(declined)s If you accept, Google Analytics may set the cookies <code>_ga</code> and <code>_ga_&hellip;</code> in your browser. We remember your answer in your browser (not on our servers) so we do not keep asking, and we ask again if this notice materially changes. A browser that sends the Global Privacy Control signal is treated as having declined.</li>
    <li><strong>Changing your mind:</strong> use &ldquo;Privacy choices&rdquo; in the footer of any page, or the button below, to accept or decline again. Declining removes the analytics cookies on this site.</li>
    <li><strong>Sponsored posts and advertisers:</strong> a sponsored post is labelled as such. If we report results to a sponsor, the figures are totals (for example, how many people opened the post). They never identify a visitor.</li>
    <li><strong>Hosting and total visit counts:</strong> the site is hosted by Cloudflare, which handles your network address to deliver pages and protect the site from abuse. We use Cloudflare Web Analytics to count page views in total. It sets no cookies, stores nothing in your browser and does not identify you, so it is not covered by the Google Analytics choice above.</li>
    <li><strong>Other storage:</strong> a browser setting remembers, for the session, that you dismissed the Kumbh bar. The Kumbh map keeps a few things too, described below.</li>
  </ul>
  <p id="analytics-choices"><button type="button" class="btn btn-outline" data-privacy-choices>Change my analytics choice</button></p>
  <h2 id="map">The Kumbh map</h2>
  <p>The <a href="/kumbh-mela-2027/map/">Kumbh map</a> can show where you are if you ask it to and your browser allows it. Your location and compass are used on your own device to draw you on the map. We do not receive them or store them. If you then open directions in Google Maps, Google&rsquo;s own terms apply.</p>
  <p>Your snan day plan, family card (including the phone numbers you type), passport stamps, found scenes, chosen language and chosen pilgrim are kept in your browser, not on our servers, until you clear this site&rsquo;s data. They leave your device only when you send or save them yourself.</p>
  <h2 id="changes">Changes and contact</h2>
  <p>If this notice changes, the new version replaces this page. Questions: <a href="/contact/?topic=privacy">contact us</a>.</p>
</div></section>
"""


def privacy_html():
    # the sentence about declining must match how the loader behaves (data/site-config.json > analytics.consent.mode)
    declined = ("If you decline, analytics stays off and no Google analytics script is loaded."
                if analytics.config()["mode"] == "basic" else
                "If you decline, no cookies are set, but Google may still receive anonymous counts of page views that do not use cookies.")
    return PRIVACY.replace("%(declined)s", declined)


def privacy_page():
    head = pagekit.page_head("Privacy notice", "What the contact and trip enquiry forms collect, who may see it, and how to have it deleted.",
                             crumbs=[("Home", "/"), ("Privacy", None)], eyebrow="Privacy")
    html = pagekit.render("/privacy/", "Privacy notice", "What the NashikTourism.com contact and Kumbh trip enquiry forms collect, who may see it, and how to ask for deletion.",
                          head + privacy_html(), crumbs=[("Home", "/"), ("Privacy", "/privacy/")], raw_title=True, modified=store.today().isoformat())
    pagekit.write("/privacy/", html)


if __name__ == "__main__":
    enquiry_page()
    privacy_page()
    print("built %s and /privacy/ (form posts to %s)" % (PATH, aeo.enquiry_action()))
