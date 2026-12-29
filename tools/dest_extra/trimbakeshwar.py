"""PR E4: extra sections that turn /discover-nashik/trimbakeshwar/ into the site's main temple guide.

SOURCING RULE (standing): nothing here is marked Verified. A timing or rule that no source we hold supports reads "Not yet verified",
with the reason and the date we reviewed it. Kumbh statements are read from data/facts.json at build time, with the fact's own status.
No distance (the transport pages and distances.json own those). A price or clock time only if data/temple-status.json records it with the Trust page it was read from. The ritual descriptions are general,
tradition-level descriptions and say so.
"""
from nt import aeo, render, temple_status
from nt.render import esc

REVIEWED = "2026-12-07"
PUBLISHED = "2026-11-21"           # first commit of this page
NV = aeo.claim("not_verified", short=True)
REP = aeo.claim("reported", short=True)
STATUS = temple_status.texts()                     # closed, unconfirmed, reopened or normal (data/temple-status.json)
_CFG = temple_status.config()
OF = {k: v["value"] for k, v in _CFG["officialFacts"].items()}
URL = {k: v["source"] for k, v in _CFG["officialFacts"].items()}
TRUST_CHECKED = _CFG["officialFactsCheckedAt"]
STAY_URL = "https://trimbakeshwartrust.com/bhaktniwas"

NAV = [("darshan-timings", "Is it open?"), ("darshan-pass", "Darshan pass"), ("dress-and-entry-rules", "Dress and entry"), ("pujas-at-trimbakeshwar", "Pujas"),
       ("kushavarta-and-nearby-temples", "Kushavarta"), ("where-to-stay-near-trimbakeshwar", "Where to stay"),
       ("kumbh-2027-changes-at-trimbakeshwar", "Kumbh 2027 changes")]

TITLE = STATUS["title"]
DESCRIPTION = STATUS["description"]

# Questions added to the FAQ (the visible FAQ and the FAQPage schema both read destinations.json > faqs; these are appended there).
FAQS = [
    ("Is Trimbakeshwar temple open now?", STATUS["faq"]),
    ("What are the Trimbakeshwar temple timings?",
     "Reported (the temple Trust's website): the morning puja is from %(pujaMorningFrom)s to %(pujaMorningTo)s and the midday puja from %(pujaMiddayFrom)s to %(pujaMiddayTo)s, and times can change on festival days. These are puja times. The pages we read do not give the temple's opening and closing hours, so confirm those with the Trust." % OF),
    ("How much is the Trimbakeshwar darshan pass?",
     "Reported (the temple Trust's website): the donation darshan pass is %(passPrice)s per person, and children under 10 are exempt. Bring photo ID. Check the Trust's site for the current amount and whether passes are being issued." % OF),
    ("How long is the darshan queue at Trimbakeshwar?",
     "We have no verified queue time. Queues lengthen considerably on auspicious days, so an ordinary weekday is very different from a festival day. If your dates are flexible, avoid festival and Amrut Snan dates."),
    ("Is there a dress code at Trimbakeshwar temple?",
     "Temples in Maharashtra generally expect modest dress. We have not verified the temple's own written rules on clothing, footwear, phones, cameras or bags, so check on arrival."),
    ("What is the Kaal Sarp puja at Trimbakeshwar?",
     "In tradition it is a ritual performed for what is called Kaal Sarp Dosh, an astrological condition. Trimbakeshwar is one of the places where it is traditionally performed. This is a general description, not verified against the temple trust. We publish no prices; confirm what is involved and what is included with the priest or the temple trust."),
    ("What is Narayan Nagbali?",
     "In tradition it is a ritual associated with ancestors and with remedies for ancestral or serpent-related afflictions, and Trimbakeshwar is one of the places it is traditionally performed. Priests and families differ on the details, so ask what it involves, how many days it takes and what is included. We have not verified how booking works."),
    ("What is Tripindi Shraddha?",
     "In tradition it is a ritual of offerings for ancestors, performed at Trimbakeshwar by priests. This is a general description, not verified against the temple trust. We have not verified how booking works and we publish no prices."),
    ("Which is the nearest railway station and airport to Trimbakeshwar?",
     "We have not found a direct rail service to Trimbakeshwar. The nearest major station is Nashik Road, and the usual approach is to reach Nashik and continue by bus, shared jeep or cab. Nashik (Ozar) airport is the nearest airport; confirm which flights operate. See our <a href=\"/transport/nashik-road-station-to-trimbakeshwar/\">Nashik Road station guide</a> and <a href=\"/transport/nashik-airport-to-trimbakeshwar/\">Nashik airport guide</a> for the distances, which are kept in one place."),
    ("What is Kushavarta Kund?",
     "Reported (official Kumbh FAQ): a square tank with stone ghats and a mandapa, close to the Trimbakeshwar temple, regarded as the visible source of the Godavari, and the bathing site at Trimbakeshwar during the Kumbh. Visiting hours and rules have not been announced. See the <a href=\"/discover-nashik/kushavarta-kund/\">Kushavarta Kund guide</a>."),
    ("How will Kumbh Mela 2027 change a visit to Trimbakeshwar?",
     "The Authority's calendar places the third Amrut Snan at Kushavarta Tirth, Trimbakeshwar, on 12 September 2027 (Verified 22 Nov 2026 against the official FAQ). Roads, parking, access and queue rules for the temple have not been announced in a form we could verify. See the section on Kumbh 2027 changes above and the <a href=\"/kumbh-mela-2027/\">Kumbh Mela 2027 guide</a>."),
]


def _fact(fid):
    return render.facts_index()[fid]


def fact_line(fid, lead=None):
    f = _fact(fid)
    return '<li>%s%s %s <span class="muted">(%s)</span></li>' % (
        ("<strong>%s</strong> " % esc(lead)) if lead else "", esc(f["display"]), render.fact_badge(f["status"], f.get("verifiedAt")),
        esc((f.get("source") or {}).get("name", "")))


def rules_table(caption, rows):
    body = "".join('<tr><th scope="row">%s</th><td>%s</td><td>%s</td></tr>' % (row[0], row[1], row[2] if len(row) > 2 else NV) for row in rows)
    return ('<div class="table-scroll" tabindex="0" role="region" aria-label="%s"><table class="key-facts"><caption>%s</caption>'
            '<thead><tr><th scope="col">Item</th><th scope="col">What we can say</th><th scope="col">Status</th></tr></thead><tbody>%s</tbody></table></div>'
            % (esc("Table: " + caption), esc(caption), body))


def checked_note(what, day=REVIEWED):
    return ('<p class="prose"><strong>Source and last check.</strong> %s See the temple trust in '
            '<a href="/sources/">our sources</a> for current notices. Reviewed %s.</p>' % (what, esc(render.fmt_date(day, short=True))))


def after_history():
    darshan = """      <section id="darshan-timings">
        <h2>Is Trimbakeshwar Temple open today for darshan?</h2>
        %s
        %s
        <p>On days when the temple is open, allow time for the queue, a meal and the return journey to Nashik. Check your last bus before joining the queue (see <a href="/blog/trimbakeshwar-to-nashik-distance-route/#by-msrtc-bus">by MSRTC bus</a>).</p>
        <h3>Planning around the queue (general advice, not an official rule)</h3>
        <ul>
          <li>If your dates are flexible, choose an ordinary weekday and avoid festival dates and the Amrut Snan dates.</li>
          <li>Arrive with enough time that a long queue does not force you to skip the Kushavarta Kund or a meal.</li>
          <li>Ask at the temple on arrival about the day&rsquo;s arrangements; they can change without notice.</li>
          <li>Travel with a companion if you are elderly, unwell or with small children, and agree a meeting point in case you are separated.</li>
        </ul>
        %s
      </section>""" % (STATUS["html"], rules_table("Trimbakeshwar darshan: what we can and cannot say", [
        ("Temple opening and closing hours", "The Trust pages we read do not give them. Not published here."),
        ("Morning and midday puja", "%s to %s and %s to %s, on the Trust&rsquo;s <a href=\"%s\">daily programme</a>. It says times can change on festival days." % (OF["pujaMorningFrom"], OF["pujaMorningTo"], OF["pujaMiddayFrom"], OF["pujaMiddayTo"], URL["pujaMorningFrom"]), REP),
        ("Evening puja", "The Trust&rsquo;s page prints the same hours as the morning puja, which looks like a mistake, so we do not repeat them."),
        ("Paid darshan line", "The Trust issues a donation darshan pass; see <a href=\"#darshan-pass\">how the pass works</a>.", REP),
        ("Queue length on an ordinary day", "No verified figure. Expect it to be shorter on a weekday than on a festival day."),
        ("Festival-day closures", "Check for a special order covering the festival date before planning your visit.")]),
        checked_note("Puja times are the Trust&rsquo;s own; we could not confirm opening hours, so check before you go.", TRUST_CHECKED))

    passes = """      <section id="darshan-pass">
        <h2>How does the Trimbakeshwar darshan pass work?</h2>
        <p>The temple Trust issues a paid &ldquo;donation darshan&rdquo; pass. This is what its own pages said on %(when)s %(rep)s. On that day, during the closure, the page showed online booking as out of service, so check that passes are being issued before you travel.</p>
        <ul>
          <li><strong>Cost:</strong> %(passPrice)s per person.</li>
          <li><strong>Who is exempt:</strong> both Trust pages list children under 10 and disabled visitors (Divyangjan); the online page asks for UDID or certificate proof. The <a href="%(counters)s">counter page</a> also lists people above 65 and women more than six months pregnant, which the online page does not.</li>
          <li><strong>Where to get it:</strong> <a href="%(online)s">online from the Trust</a>, or at its counters %(passCounters)s.</li>
          <li><strong>What to bring:</strong> photo ID. The counter page names Aadhaar card, PAN card or passport.</li>
          <li><strong>Where to enter:</strong> the Uttar Mahadwar gate, where the pass and ID are checked.</li>
          <li><strong>Validity:</strong> the same date only, with last entry at %(passLastEntry)s, and it cannot be transferred.</li>
        </ul>
        <p>Buy only from the Trust&rsquo;s site or its counters. We found no official figure for how much waiting time the pass saves.</p>
        %(note)s
      </section>""" % dict(OF, rep=REP, when=esc(render.fmt_date(TRUST_CHECKED)), online=URL["passPrice"], counters=URL["passCounters"],
                           note=checked_note("The Trust can change the amount, the exemptions or the counters, so check before you go.", TRUST_CHECKED))

    dress = """      <section id="dress-and-entry-rules">
        <h2>What are the dress and entry rules?</h2>
        <p>Temples in Maharashtra generally expect modest dress, and Trimbakeshwar is a working pilgrimage temple with a large flow of worshippers. Beyond that general expectation we have not verified the temple&rsquo;s own written rules, so the table separates what is general advice from what we could not confirm.</p>
        %s
        <p>A practical approach: wear clothes that cover shoulders and knees and are easy to wear in a queue, expect to leave footwear outside, carry only what you need, and be ready for the possibility that bags or phones are not allowed in. These are sensible precautions, not stated rules. On a Kumbh bathing day the arrangements around the temple may be tighter still; see <a href="#kumbh-2027-changes-at-trimbakeshwar">Kumbh 2027 changes</a>.</p>
        %s
      </section>""" % (rules_table("Trimbakeshwar entry and dress rules: what we can and cannot say", [
        ("Dress code", "Modest dress is generally expected at temples in Maharashtra (general advice). The temple&rsquo;s own written rule has not been verified."),
        ("Footwear", "Usually left outside at temples; the temple&rsquo;s arrangement here has not been verified."),
        ("Mobile phones, cameras and bags", "No verified rule. Check on arrival whether they are allowed or must be deposited."),
        ("Entry fee for ordinary darshan", "Not yet confirmed (see the quick facts at the top of this page)."),
        ("Who may enter the inner sanctum", "Not verified. Ask at the temple; do not rely on a third party&rsquo;s account.")]),
        checked_note("Every rule in this section other than the general advice on modest dress is unconfirmed, so check before you go."))

    pujas = """      <section id="pujas-at-trimbakeshwar">
        <h2>Which pujas do pilgrims come to Trimbakeshwar for?</h2>
        <p>Many families travel to Trimbakeshwar not only for darshan but to have a specific ritual performed by a priest. Three come up again and again: Kaal Sarp puja, Narayan Nagbali and Tripindi Shraddha. The descriptions below are general, tradition-level descriptions so that you know what you are asking about; they are not verified against the temple trust, and priests and families differ on the details. We publish no prices, no durations and no promises about outcomes.</p>
        <h3 id="kaal-sarp-puja">Kaal Sarp puja</h3>
        <p>In tradition, a ritual performed for what is called Kaal Sarp Dosh, an astrological condition said to be read from a person&rsquo;s birth chart. Trimbakeshwar is one of the places where it is traditionally performed. %(nv)s</p>
        <h3 id="narayan-nagbali">Narayan Nagbali</h3>
        <p>In tradition, a ritual associated with ancestors and with remedies for ancestral or serpent-related afflictions, performed at Trimbakeshwar. Ask the priest what the ritual involves, how many days it takes and what the family needs to bring. %(nv)s</p>
        <h3 id="tripindi-shraddha">Tripindi Shraddha</h3>
        <p>In tradition, a ritual of offerings for ancestors, performed by priests. For the wider background on ancestral rites in Nashik, see our <a href="/blog/pind-daan-nashik-kumbh-mela-2027/">pind daan guide</a>. %(nv)s</p>
        <h3 id="booking-a-puja">How does booking a puja work?</h3>
        <p>We have not verified how booking works: whether the temple trust arranges it, whether it must be done in person, and what is included. Because we cannot confirm a process, we publish no prices. What we can offer is a checklist from our own approach to every booking on this site:</p>
        <ul>
          <li>Ask the temple trust or the priest, in person if you can, what is included and what the total will be before you agree.</li>
          <li>Get the date, the priest&rsquo;s name and what is included confirmed in writing or on a message you can keep.</li>
          <li>Be cautious with anyone who approaches you outside the temple or online and asks for payment in advance; the Authority&rsquo;s advice on stays is to book only through official or trusted channels and to beware of fake booking sites and agents, and that is a sensible rule here too.</li>
          <li>Allow time. If a ritual runs over more than one day, plan your lodging first (see <a href="#where-to-stay-near-trimbakeshwar">where to stay</a>).</li>
        </ul>
        %(note)s
      </section>""" % {"nv": NV, "note": checked_note("The descriptions are general and traditional, and how booking works is unconfirmed, so check before you go.")}

    kush = """      <section id="kushavarta-and-nearby-temples">
        <h2>What is Kushavarta Kund, and what else is near the temple?</h2>
        <ul>
          %s
          %s
        </ul>
        <p>Kushavarta is a short distance from the temple, and most visitors combine the two; our <a href="/discover-nashik/kushavarta-kund/">Kushavarta Kund guide</a> covers rules and what changes on snan days. Other places commonly mentioned along or near the Nashik&ndash;Trimbakeshwar road include Brahmagiri mountain, traditionally associated with the source of the Godavari, and Anjaneri Hill; we have not verified distances to them, and the <a href="/blog/trimbakeshwar-to-nashik-distance-route/#what-you-pass-on-the-way">route guide</a> lists what you pass. For the full list of what to do around the temple, see <a href="/discover-nashik/things-to-do-in-trimbakeshwar/">things to do in Trimbakeshwar</a>. Back in Nashik city, <a href="/discover-nashik/panchavati/">Panchavati and Ramkund</a> is the other half of the Kumbh, and <a href="/discover-nashik/pandavleni-caves/">Pandavleni Caves</a> and <a href="/discover-nashik/igatpuri/">Igatpuri</a> make quieter half-days.</p>
      </section>""" % (fact_line("kumbh.kushavarta.description", "Kushavarta Kund:"), fact_line("kumbh.kushavarta.timings", "Visiting hours:"))
    return darshan + "\n\n" + passes + "\n\n" + dress + "\n\n" + pujas + "\n\n" + kush


def reach():
    return """        <h3 id="nearest-station-and-airport">Nearest railway station and airport</h3>
        <p>We have not found a direct rail service to Trimbakeshwar. The nearest major station is <strong>Nashik Road</strong>, and the usual approach is to reach Nashik by train or road and continue by bus, shared jeep or cab. Nashik (Ozar) airport is the nearest airport; which scheduled flights operate must be confirmed before you plan around it. We keep every distance in one place so they cannot disagree:</p>
        <ul>
          <li><a href="/transport/nashik-road-station-to-trimbakeshwar/">Nashik Road railway station to Trimbakeshwar</a></li>
          <li><a href="/transport/nashik-airport-to-trimbakeshwar/">Nashik airport to Trimbakeshwar</a></li>
          <li><a href="/transport/trimbakeshwar-to-panchavati-ramkund/">Trimbakeshwar to Panchavati and Ramkund</a></li>
          <li><a href="/transport/shirdi-to-trimbakeshwar/">Shirdi to Trimbakeshwar</a></li>
          <li><a href="/transport/trimbakeshwar-to-sula-vineyards/">Trimbakeshwar to Sula Vineyards</a></li>
          <li><a href="/blog/trimbakeshwar-to-nashik-distance-route/">The full distance table, with bus, shared jeep and cab options</a></li>
        </ul>"""


def stay():
    return """      <section id="where-to-stay-near-trimbakeshwar">
        <h2>Where should you stay near Trimbakeshwar?</h2>
        <p>Trimbakeshwar is a compact temple town, so staying close saves the queue-and-travel squeeze of a day trip from Nashik, particularly if you are booking a ritual or want to visit before the crowds. The choice is between a room in Trimbakeshwar and a base in Nashik with a long day each way; our <a href="/blog/hotels-near-trimbakeshwar/">hotels near Trimbakeshwar guide</a> sets out the trade-off, the <a href="/blog/dharamshalas-ashrams-nashik-kumbh-2027/">dharamshalas and ashrams guide</a> covers pilgrim stays, and <a href="/blog/where-to-stay-nashik-kumbh-mela/">where to stay for the Nashik Kumbh Mela</a> compares areas. The temple Trust also runs its own lodging, Shivprasad Bhaktaniwas, near the Trimbakeshwar bus stand. Its <a href="%s">booking page</a> says rooms are for families, not single guests, and that bookings cannot be cancelled or refunded %s. We do not track availability or prices.</p>
        <ul>
          %s
          %s
          %s
        </ul>
      </section>""" % (STAY_URL, REP, fact_line("kumbh.stay.official-advice", "Official advice:"), fact_line("kumbh.stay.official-tentcity", "Official tent city:"), fact_line("kumbh.stay.private-tentcity", "Private tent cities:"))


def kumbh_changes():
    return """      <section id="kumbh-2027-changes-at-trimbakeshwar">
        <h2>What will change at Trimbakeshwar during Kumbh Mela 2027?</h2>
        <p>Trimbakeshwar is one of the two bathing sites of the Nashik&ndash;Trimbakeshwar Simhastha. Everything below is read from our fact file, with the status each fact carries; the Authority&rsquo;s own announcements are the source of truth.</p>
        <ul>
          %s
          %s
          %s
          %s
          %s
          %s
          %s
        </ul>
        <p>The full calendar, with every status and source, is on the <a href="/kumbh-mela-2027/#dates">Kumbh Mela 2027 hub</a> and the <a href="/blog/kumbh-mela-2027-all-snan-dates/">snan dates guide</a>. For the other half of the Mela, see <a href="/discover-nashik/panchavati/">Panchavati and Ramkund</a>, and for the choice between the two sites on a bathing day, read <a href="/kumbh-mela-2027/ramkund-or-trimbakeshwar-snan/">Ramkund or Trimbakeshwar?</a>.</p>
      </section>""" % tuple(fact_line(i, l) for i, l in (
        ("kumbh.snan.3.trimbak", "Third Amrut Snan at Kushavarta Tirth:"), ("kumbh.sites.two", "Two bathing sites:"), ("kumbh.akhada.bathing-sites", "Akhadas:"),
        ("kumbh.parking.official", "Parking:"), ("kumbh.crowd.advice", "Crowds:"), ("kumbh.accessibility.arrangements", "Accessibility:"),
        ("kumbh.sadhugram.locations", "Sadhugram:")))


def article_ld(url_path, modified, image=None):
    return aeo.article_ld(url_path, "Trimbakeshwar Temple: darshan, pujas, how to reach and Kumbh 2027", DESCRIPTION, PUBLISHED, modified, image, about={"@id": "https://nashiktourism.com" + url_path + "#attraction"})
