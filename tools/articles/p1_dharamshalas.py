"""Page 1: /blog/dharamshalas-ashrams-nashik-kumbh-2027/ — pilgrim stay types, how booking works, what is and is not announced."""
from nt import articlekit
from . import kit
from .kit import F, chip, table

PATH = "/blog/dharamshalas-ashrams-nashik-kumbh-2027/"


def body(fig):
    types = table("Kinds of pilgrim stay and what is known for 2027", ["Kind of stay", "What it is", "Status for Kumbh 2027"], [
        ["Dharamshala", "A rest house run by a trust or community for pilgrims.", "No official list published. %s" % chip("kumbh.stay.dharamshala-list")],
        ["Ashram or math", "A religious institution that may keep rooms for visitors.", "No official list published. %s" % chip("kumbh.stay.dharamshala-list")],
        ["Community hall (samaj bhavan)", "A hall or guest house run by a community association, often for its own members.", "Not announced. Ask the association directly."],
        ["Akhada camp (Sadhugram)", "The camp town for sadhus, proposed at Tapovan in Nashik and at Trimbakeshwar.", "Locations proposed, not final. Whether pilgrims may stay has not been announced. %s" % chip("kumbh.sadhugram.locations")],
        ["Government tent city", "A fee-paying tent camp set up by the state at some large Kumbhs.", "Not yet announced for this Simhastha. %s" % chip("kumbh.stay.official-tentcity")],
        ["Private tent city", "A tent camp run by an approved private operator.", "Reported, with no approved list or prices. %s" % chip("kumbh.stay.private-tentcity")],
        ["Hotel or lodge", "A paid room in a hotel or lodge.", "Covered in our <a href=\"/blog/where-to-stay-nashik-kumbh-mela/\">where-to-stay guide</a> and <a href=\"/blog/hotels-near-trimbakeshwar/\">hotels near Trimbakeshwar</a>."],
    ])
    areas = table("Where pilgrim stays are looked for, by area", ["Area", "Why pilgrims look here", "What we can and cannot say"], [
        ["Panchavati", "Ramtirth, the Vaishnava akhadas' bathing site, is in Panchavati.", "We have no sourced list of dharamshalas here and have not named any. Distances from our <a href=\"/blog/where-to-stay-nashik-kumbh-mela/#area-by-area\">area table</a>."],
        ["Trimbakeshwar", "The temple and Kushavarta Tirth, where the Shaiva akhadas bathe, are in the town.", "The temple Trust runs one, Shivprasad Bhaktaniwas; see <a href=\"/blog/hotels-near-trimbakeshwar/#temple-trust-lodging\">what its booking page says</a>. We have no sourced list of others."],
        ["Nashik Road", "The main railway station is here. The official portal also names Deolali, Odha, Kherwadi and Kasbe Sukene stations near Nashik.", "No sourced list and none named. On snan days the Authority says to arrive the day before, not on the morning."],
    ])
    return """
    %(fig)s
    <h2 id="types">What kinds of pilgrim stay exist for Nashik Kumbh Mela 2027?</h2>
    <p>Pilgrims at the Nashik Simhastha do not only stay in hotels. Many look for a simple, low-cost room run by a trust, an ashram or a community. The table shows the main kinds and what is actually known for 2027. Where nothing has been published, we say so rather than guess.</p>
    %(types)s
    <p>There is also an old practice called <em>kalpavas</em>: staying simply on the riverbank for the period of the Mela, bathing at set times and eating one meal a day. The Authority's portal says some devotees and sadhus in Nashik take this vow for the whole parvakal. It is a personal practice, not a booking you can make through us.</p>

    <h2 id="official">What has the Authority said about staying?</h2>
    <p>The official portal's FAQ gives four pieces of advice %(c_adv)s:</p>
    <ul>
      <li>Plan accommodation in advance, and book only through official or trusted channels.</li>
      <li>Beware of fake booking websites and agents, and of calls or messages asking for money for accommodation.</li>
      <li>Arrive the day before an Amrut Snan at the latest, never on the morning itself.</li>
      <li>Rooms near Ramtirth fill early, so book months ahead.</li>
    </ul>
    <p>The same page says that at large Kumbhs the government sets up a tent city where visitors pay a fee, and asks readers to watch for the announcement of where it will be this time. That announcement has not been made %(c_tent)s.</p>

    <h2 id="booking">How does booking a dharamshala or ashram usually work?</h2>
    <p>There is no single booking system for dharamshalas and ashrams, and we have found no official one for 2027. Each place sets its own way of taking guests, so the practical route is to ask the place itself: phone the trust office, write to it, or visit if you are already in Nashik. Some may not take online bookings at all, and some may give preference to a community, so ask before you plan around a room.</p>
    <p>Whichever route you use, get the booking confirmed in writing (a message or letter is enough), note the name and number of the person you spoke to, and keep the receipt.</p>

    <h2 id="ask">What should you ask before you pay?</h2>
    <p>We cannot tell you what is &ldquo;typical&rdquo; at a given dharamshala, because we have no sourced figures. What we can give you is the list of questions that settles it:</p>
    <ul>
      <li>Are the rooms shared or private, and is the bathroom attached or shared?</li>
      <li>Is there a gate-closing time, and what happens if you return late from a snan?</li>
      <li>Is the charge a fixed rent or a donation, and will you get a receipt either way?</li>
      <li>Which identity document is needed at check-in?</li>
      <li>What is the cancellation and refund rule, in writing?</li>
      <li>Is there a ground-floor or lift-served room for elderly or disabled guests? See our <a href="/kumbh-mela-2027/elderly-children-wheelchair-guide/">elderly, children and wheelchair guide</a>.</li>
      <li>How far is it, in your own maps app, from the bathing site you plan to use?</li>
    </ul>

    <h2 id="scams">How do you spot a booking scam?</h2>
    <p>The Authority warns about fake booking websites, agents, and calls or messages that ask for money for accommodation, passes or darshan. Treat any of these as a warning sign, and add our own checks:</p>
    <ul>
      <li>You are asked to pay in full before anyone confirms the room in writing.</li>
      <li>The payment goes to a personal account, not one in the name of the trust or the business.</li>
      <li>The &ldquo;official&rdquo; website has no address on a <code>gov.in</code> domain, or the price is far below every other place.</li>
      <li>You are told a pass or registration is needed to stay. No general pass has been announced; see our <a href="/blog/nashik-kumbh-mela-e-pass-registration-2027/">e-pass guide</a>.</li>
      <li>Someone at the station or the ghat offers a room and asks for money on the spot.</li>
    </ul>
    <p>Follow official updates only on the Authority's own channels, listed on <a href="/sources/">our sources page</a>.</p>

    <h2 id="areas">Where do pilgrims look: Panchavati, Trimbakeshwar or Nashik Road?</h2>
    <p>The Simhastha has two bathing sites, Ramtirth in Nashik and Kushavarta Tirth in Trimbakeshwar, and the Authority says pilgrims are usually advised to stay in one place and bathe there %(c_two)s. That makes the choice of town more important than the choice of building. Our guide to <a href="/kumbh-mela-2027/ramkund-or-trimbakeshwar-snan/">Ramkund or Trimbakeshwar</a> helps you pick.</p>
    %(areas)s

    <h2 id="snan-days">What changes on Amrut Snan days?</h2>
    <p>The Amrut Snan dates are %(d1)s, %(d2)s, %(d3)s at Ramtirth and %(d4)s at Kushavarta %(c_dates)s. On those days the Authority says vehicles will be kept away from the ghats under a park-and-ride arrangement, and you walk the last stretch %(c_park)s. A room you can reach on foot, or one where you have already spent the night, is easier than a room you must reach by road that morning.</p>
    <p>If you are still deciding where to stay, tell us your dates, group size and budget through our <a href="/kumbh-mela-2027/plan-my-trip/">trip enquiry form</a>. It is an enquiry, not a booking.</p>
    """ % {"fig": fig, "types": types, "areas": areas, "c_adv": chip("kumbh.stay.official-advice"), "c_tent": chip("kumbh.stay.official-tentcity"),
           "c_two": chip("kumbh.sites.two"), "c_park": chip("kumbh.parking.official"), "c_dates": chip("kumbh.snan.1"),
           "d1": kit.snan_date("kumbh.snan.1"), "d2": kit.snan_date("kumbh.snan.2"), "d3": kit.snan_date("kumbh.snan.3.nashik"), "d4": kit.snan_date("kumbh.snan.3.trimbak")}


SPEC = {
    "path": PATH, "parent": ("Guides", "/blog/"), "label": "Kumbh 2027 stay",
    "title": "Dharamshalas & Ashrams in Nashik for Kumbh 2027",
    "h1": "Dharamshalas and Ashrams in Nashik for Kumbh Mela 2027",
    "lede": "Low-cost pilgrim stays, how booking works, what the Authority has and has not announced, and how to avoid fake bookings.",
    "desc": "Dharamshala and ashram stays in Nashik for Kumbh 2027: what is announced, what to ask before paying, and how to spot booking scams.",
    "quick": "No official list of dharamshalas or ashrams for Kumbh Mela 2027 has been published, and no government tent city has been announced. Book directly with the trust or ashram, get confirmation in writing, and beware fake booking sites. The Authority advises arriving the day before an Amrut Snan.",
    "hero": ("/img/blog/dharamshalas-ashrams-hero.webp", "Illustration of a simple pilgrim dharamshala courtyard at dawn with a shared verandah, bedding rolls and a tulsi plant", "Illustration: a generic pilgrim dharamshala courtyard, not a specific property."),
    "body": body,
    "faq": [
        ("Is there an official list of dharamshalas for Kumbh Mela 2027?", "Not yet announced. We found no official list on the Authority's portal on 1 December 2026, and we have not published or endorsed any property. Ask each trust or ashram directly."),
        ("Will there be a government tent city at Nashik Kumbh 2027?", "Not yet announced. The Authority's FAQ says that at large Kumbhs the government sets up a fee-paying tent city and asks readers to watch for the announcement of where it will be. Separately, press reports say private tent cities may be approved; see our <a href=\"/blog/where-to-stay-nashik-kumbh-mela/#tent-cities\">where-to-stay guide</a>."),
        ("Can pilgrims stay in akhada camps?", "Not announced. The Authority proposes Sadhugram camp areas at Tapovan in Nashik and at Trimbakeshwar for the akhadas, and asks visitors not to enter akhada camps without permission."),
        ("How do I book a dharamshala or ashram?", "Ask the place itself. There is no single booking system we know of. Get the booking confirmed in writing, note who you spoke to, and keep the receipt. Some places may not take online bookings."),
        ("When should I arrive for an Amrut Snan?", "The Authority advises arriving the day before an Amrut Snan at the latest, never on the morning itself, because rooms fill up and roads near the ghats are restricted."),
        ("How do I know a booking website is fake?", "Warning signs include a request to pay in full before written confirmation, payment to a personal account, a price far below everything else, and any claim that a pass is needed to stay. The Authority also warns of fake booking websites and agents."),
    ],
    "sources": [
        ("Stay advice, fake-booking warning, arrive-the-day-before and the tent city statement", [kit.NTKMA_FAQ]),
        ("Kalpavas practice", [("NTKMA: Kalpavas and the Practice of Stay", kit.PORTAL + "kalpavas-and-the-practice-of-stay")]),
        ("Proposed Sadhugram locations; please do not enter akhada camps without permission", [("NTKMA official FAQ: where will the akhadas and sadhus camp?", kit.PORTAL + "faqs")]),
        ("Amrut Snan dates and the third snan at two sites", [kit.NTKMA_SNAN]),
        ("Park-and-ride on snan days; railway stations near Nashik", [kit.NTKMA_PARKING]),
        ("Private tent cities (press report, 29 September 2026)", [("Free Press Journal: private tent cities for Simhastha 2027", "https://www.freepressjournal.in/pune/nashik-private-tent-cities-to-expand-accommodation-for-simhastha-2027-pilgrims")]),
    ],
    "related": [("/blog/where-to-stay-nashik-kumbh-mela/", "Where to stay in Nashik for Kumbh 2027"), ("/blog/hotels-near-trimbakeshwar/", "Hotels near Trimbakeshwar"),
                ("/kumbh-mela-2027/ramkund-or-trimbakeshwar-snan/", "Ramkund or Trimbakeshwar: where to bathe"), ("/kumbh-mela-2027/elderly-children-wheelchair-guide/", "Kumbh with elderly parents, children or a wheelchair")],
    "dates_card": True,
}
