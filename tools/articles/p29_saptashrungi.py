"""/blog/saptashrungi-funicular-trolley-guide/: the funicular at Saptashrungi Gad (Vani). Operator, state tourism and district pages. Added 28 December 2026: fares and hours as two travel guides report them, shown as Sources differ because the operator's page we read gives neither."""
from . import kit
from .b04 import CHECKED, REP, NV, DIS, DIST_SAPT, MT_VANI, SGFRL, SAPT_TRUST

NASHIKGUIDE = ("NashikGuide: Saptashrungi ropeway guide (independent; checked 13 Dec 2026)", "https://nashikguide.in/guides/saptashrungi-devi-vani-ropeway-guide")
TRIPSAFFRON = ("TripSaffron: Saptashrungi ropeway fare (a taxi and tour seller)", "https://tripsaffron.com/blog/nashik/saptashrungi-ropeway-vip-darshan-from-nashik")
PATH = "/blog/saptashrungi-funicular-trolley-guide/"


def body(fig):
    dist = kit.table("Distances to Saptashrungi Gad: the pages differ", ["Source", "What it says", "Status"], [
        ["District page, summary", "About 60 km from Nashik, in Kalwan taluka", DIS],
        ["District page, road", "Nashik to the temple by road about 65 km", DIS],
        ["District page, rail", "Nashik Road station about 75 km away", DIS],
        ["Maharashtra Tourism", "Nashik Road station around 70 km away", DIS],
    ])
    status = kit.table("What each source says about the ride", ["Detail", "Source and wording", "Status"], [
        ["Funicular alternative to the steps", "Maharashtra Tourism: a climb of over 500 steps was once the only way; a funicular trolley system has been introduced", REP],
        ["Online ride tickets", "SGFRL home page: &ldquo;You can now book your ride ticket online&rdquo;; booking note &ldquo;all rides are round trips&rdquo;", REP],
        ["Current fare, availability, hours", "Not read: depends on the booking system on your date", NV],
        ["Step-free access end to end", "Not stated by any source we read", NV],
    ])
    price = kit.table("Saptashrungi ropeway fares and hours: unofficial reports, checked 28 December 2026", ["Detail", "What travel guides report", "Status"], [
        ["Adult, round trip", "&#8377;90 (TripSaffron); &#8377;90 to &#8377;150 across guides (NashikGuide)", DIS],
        ["Child, round trip", "&#8377;45 (TripSaffron); &#8377;45 to &#8377;75 across guides (NashikGuide)", DIS],
        ["Hours", "6 am to 9.30 pm daily (TripSaffron); other guides report an opening around 8 am (NashikGuide)", DIS],
        ["Maintenance", "The operator says it takes regular maintenance breaks and asks visitors to check its calendar", REP],
        ["Tickets", "Every ride is sold as a round trip (operator)", REP],
    ])
    return """
    %(fig)s
    <h2 id="price">Saptashrungi ropeway ticket price and timings</h2>
    <p>The operator&rsquo;s home page gives no fare and no opening hours. Travel guides most often report &#8377;90 for an adult and &#8377;45 for a child, round trip, but they do not all agree %(dis)s. Use these to plan, not as a quote: the fare shown when you book, or at the counter, is the one that counts.</p>
    %(price)s
    <p>The ropeway does not run every day of the year. Before you leave Nashik, check that it is running on your date and ask for the time of the last ride down.</p>

    <h2 id="what-is-it">Is the Saptashrungi trolley a cable car?</h2>
    <p>The operator, SGFRL, calls it a &ldquo;funicular ropeway&rdquo;: a rail-guided car on a steep slope, not a hanging cable car. Maharashtra Tourism says a climb of more than 500 steps was once the only way up to the temple at Vani and that a funicular trolley system has since been introduced, making the visit easier especially for elderly and differently-abled devotees %(rep)s. SGFRL describes the route as running from the base of the mountain to the temple, which it puts at about 100 metres above the base, and describes the service as &ldquo;India&rsquo;s first Funicular Ropeway&rdquo; %(rep)s. That ranking is the operator&rsquo;s own claim.</p>
    %(status)s
    <p>One thing to note: SGFRL&rsquo;s &ldquo;About&rdquo; text still reads as though the ropeway is under construction, while its home page offers ride tickets. That inconsistency is a reason to confirm that the service is running on your date before you plan around it.</p>

    <h2 id="booking">Where do you book, and what is a darshan pass?</h2>
    <p>SGFRL&rsquo;s site has a ride-ticket section; its booking note says all rides are round trips %(rep)s. Check the date, passenger count, displayed fare and terms before you pay, and book only through the operator&rsquo;s own site or counter. The temple&rsquo;s separate trust website carries worship information and a link for online darshan pass registration, as shown on the site when we read it %(rep)s. A ride ticket is a transport ticket; we found nothing saying it gives priority at the sanctum, so do not assume it does.</p>

    <h2 id="getting-there">How far is Saptashrungi Gad from Nashik?</h2>
    %(dist)s
    <p>The district page says Nanduri village lies at the foot of the hill, and that large fairs are held in Chaitra and Ashwin Navratri; Maharashtra Tourism places Chaitra Navratri in March&ndash;April and Sharadiya Navratri in September&ndash;October and advises booking accommodation and travel well in advance %(rep)s. We do not know why the figures differ, whether from the points they measure between or the routes they assume, so measure from your own address. Confirm with your driver or bus that you are going to Saptashrungi Gad, not only to Vani town, and arrange the return before you start darshan.</p>

    <h2 id="access">Is it suitable for elderly or wheelchair-using visitors?</h2>
    <p>The trolley reduces the climb, but none of the sources we read describes boarding, ramps, lifts, mobility devices or any steps after the ride, so we cannot call the route step-free %(nv)s. Ask the operator about boarding and the way to the shrine, and ask the trust about the darshan queue and facilities. If queues matter more to you than the festival atmosphere, a non-Navratri weekday is worth considering. For a wider checklist, see our <a href="/kumbh-mela-2027/elderly-children-wheelchair-guide/">elderly, children and wheelchair guide</a>; for other places in the district, see <a href="/discover-nashik/">Discover Nashik</a> and our <a href="/blog/nashik-2-day-itinerary/">two-day itinerary</a>.</p>
    """ % {"fig": fig, "price": price, "dis": DIS, "status": status, "dist": dist, "rep": REP, "nv": NV}


SPEC = {
    "path": PATH, "parent": ("Guides", "/blog/"), "label": "Pilgrimage", "published": CHECKED,
    "title": "Saptashrungi Ropeway: Ticket Price, Timings, Booking",
    "h1": "Saptashrungi Devi Funicular: Reaching the Shrine Without the 500-Step Climb",
    "lede": "What the operator, state tourism and the district say about the funicular at Saptashrungi Gad, and what to confirm before you go.",
    "desc": "Saptashrungi (Vani) ropeway: reported ticket prices and timings, where they differ, how to book with the operator, maintenance days and access for elders.",
    "quick": "Saptashrungi Gad in Kalwan taluka has a funicular trolley as an alternative to a climb of over 500 steps, according to Maharashtra Tourism. The operator, SGFRL, sells round-trip tickets online. Travel guides report fares from ₹90 for adults and ₹45 for children, but the operator's home page lists none, so confirm the fare and hours before you go.",
    "hero": ("/img/blog/saptashrungi-funicular-trolley-guide-hero.webp",
             "AI-generated image of a red and grey funicular car on a steep track beside a covered stairway up a green cliff to a hilltop shrine.",
             "Illustration: AI-generated image, not a photograph and not an accurate depiction of the real funicular or shrine."),
    "body": body,
    "faq": [
        ("Is the Saptashrungi ropeway a cable car?", "The operator calls it a funicular ropeway, a rail-guided car on a steep slope. Maharashtra Tourism calls it a funicular trolley."),
        ("Where do I book the ride?", "On the operator's site, SGFRL, or at its counter. Check the date, fare and terms before paying."),
        ("Can I buy a one-way ticket?", "The operator's booking note says all rides are round trips. Confirm any exception with the operator."),
        ("How much does it cost?", "Travel guides report ₹90 to ₹150 for an adult and ₹45 to ₹75 for a child, round trip. These are not operator figures, and the operator's home page lists no fare. Confirm the price when you book."),
        ("What are the Saptashrungi ropeway timings?", "One travel guide reports 6 am to 9.30 pm daily, and others report a later opening. The operator's home page gives no hours and says there are regular maintenance breaks, so check for your date."),
        ("Does a ride ticket give darshan priority?", "We found nothing saying so. The trust's website separately carries darshan pass registration."),
        ("How far is Saptashrungi Gad from Nashik?", "The district page says about 60 km, and about 65 km by road. Measure from your own starting point."),
    ],
    "sources": [
        ("The funicular as an alternative to more than 500 steps; Navratri seasons; Nashik Road station distance", [MT_VANI]),
        ("The ropeway's route and height, round-trip note, online ride tickets and the 'About' text", [SGFRL]),
        ("Reported fares and hours, and how the reports differ (unofficial travel guides)", [NASHIKGUIDE, TRIPSAFFRON]),
        ("Distances, Nanduri village, the Chaitra and Ashwin Navratri fairs and the Shakti Peetha context", [DIST_SAPT]),
        ("Darshan pass registration link and temple information", [SAPT_TRUST]),
    ],
    "related": [("/kumbh-mela-2027/elderly-children-wheelchair-guide/", "Elderly, children and wheelchair guide"), ("/discover-nashik/", "Discover Nashik"),
                ("/blog/nashik-2-day-itinerary/", "Nashik in two days"), ("/blog/best-time-to-visit-nashik/", "Best time to visit Nashik")],
}
