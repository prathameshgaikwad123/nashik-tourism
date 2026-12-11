"""/blog/nashik-kumbh-nagar-pradakshina-2027/: the Authority's Nagar Pradakshina entry; the date is the site's existing verified fact, everything else is unannounced."""
from . import kit
from .kit import chip
from .b03 import CHECKED, REP, NV, NTKMA_LIVE, NTKMA_FAQ, NTKMA_CAL

PATH = "/blog/nashik-kumbh-nagar-pradakshina-2027/"


def body(fig):
    status = kit.table("Nagar Pradakshina 2027: what the Authority has published", ["Detail", "What is published", "Status"], [
        ["Date", "%s (Thursday)" % kit.snan_date("kumbh.nagar-pradakshina"), chip("kumbh.nagar-pradakshina")],
        ["What it is", "&ldquo;The traditional procession around Nashik before the Amrut Snans&rdquo;", REP],
        ["Start time", "&ldquo;To be notified&rdquo;", REP],
        ["Route, viewing points, entry rules, diversions", "None found", NV],
    ])
    seq = kit.table("Where it falls in the 2027 Mela calendar", ["Date", "Event", "Status"], [
        ["15 June 2027", "Major Mela period begins (ends 30 September 2027)", REP],
        ["29 July 2027", "Nagar Pradakshina, Nashik", chip("kumbh.nagar-pradakshina")],
        ["%s" % kit.snan_date("kumbh.snan.1"), "First Amrut Snan", chip("kumbh.snan.1")],
        ["%s" % kit.snan_date("kumbh.snan.2"), "Second Amrut Snan", chip("kumbh.snan.2")],
        ["%s and %s" % (kit.snan_date("kumbh.snan.3.nashik"), kit.snan_date("kumbh.snan.3.trimbak")), "Third Amrut Snan, Nashik then Trimbakeshwar", chip("kumbh.snan.3.nashik")],
    ])
    return """
    %(fig)s
    <h2 id="what-is-nagar-pradakshina">What is the Nagar Pradakshina?</h2>
    <p>The Nashik&ndash;Trimbakeshwar Kumbh Mela Authority describes the Nagar Pradakshina as the traditional procession around Nashik before the Amrut Snans, and says that in this Simhastha it falls on 29 July 2027, with its timing to be notified %(rep)s. In plain terms, <em>nagar</em> means town or city and <em>pradakshina</em> means walking round a sacred object or place with it kept on your right. The Authority&rsquo;s wording is short: it tells you the event exists, when it is and that it comes before the bathing days. It does not tell visitors where it goes or how to take part.</p>
    %(status)s
    <p>We have not found a published route, a list of viewing points, entry rules or traffic diversions for the day, so this page gives none %(nv)s. The Authority&rsquo;s live schedule and notices are where they will appear.</p>

    <h2 id="calendar">Where does it fall in the Mela calendar?</h2>
    %(seq)s
    <p>The Nagar Pradakshina is four days before the first Amrut Snan. The Authority&rsquo;s FAQ lists it inside the major Mela period, which it gives as 15 June to 30 September 2027 %(rep)s. Those dates are the Authority&rsquo;s at the time we read them (11 December 2026) and can be revised. For all the bathing dates, see our <a href="/blog/kumbh-mela-2027-all-snan-dates/">snan dates guide</a>.</p>

    <h2 id="not-the-same-as">Is it the same as an Amrut Snan, or the Ram Rath Yatra?</h2>
    <p>No. The Authority&rsquo;s calendar lists the Nagar Pradakshina and the Amrut Snans as separate entries, so a viewing area for one should not be assumed to be a bathing area for the other, and a transport plan announced for one date will not necessarily apply to the other. It is also not the Ram Rath Yatra: that is the annual chariot procession from Kalaram Mandir held with Ram Navami in spring; see our <a href="/blog/nashik-ram-rath-yatra-2027-guide/">Ram Rath Yatra guide</a>.</p>

    <h2 id="planning">How to plan before the details are published</h2>
    <p>If the procession is the main reason for your trip, book refundable arrangements first. Do not pay extra for a room advertised as &ldquo;on the Nagar Pradakshina route&rdquo; until you can compare the claim with an official notice. Keep a second plan for the day, and a flexible gap between this event and an Amrut Snan if you want both; the Authority&rsquo;s own advice for the Mela is to arrive early and follow police and volunteers, and not to count on moving quickly between sites. On the day, follow officers and event staff rather than an old social-media map, do not push against a dense crowd or enter a closed street, and keep clear of the participants&rsquo; path when you photograph. A photo or video from an earlier Kumbh is not evidence of how the 2027 procession will look.</p>
    <p>For the choice between the two bathing sites, see <a href="/kumbh-mela-2027/ramkund-or-trimbakeshwar-snan/">Ramkund or Trimbakeshwar</a>; for official notices as they arrive, see our <a href="/kumbh-mela-2027/live-updates/">live updates</a>.</p>
    """ % {"fig": fig, "status": status, "seq": seq, "rep": REP, "nv": NV}


SPEC = {
    "path": PATH, "parent": ("Guides", "/blog/"), "label": "Kumbh Mela", "published": CHECKED,
    "title": "Nashik Nagar Pradakshina 2027: Date and Meaning",
    "h1": "Nashik Nagar Pradakshina 2027: What the Kumbh Procession Is",
    "lede": "The Authority's date for the procession around Nashik, how it differs from an Amrut Snan, and what has not yet been announced.",
    "desc": "Nashik Nagar Pradakshina 2027: the Authority's 29 July date, how it differs from Amrut Snan and the Ram Rath Yatra, and what is not yet announced.",
    "quick": "The Nagar Pradakshina, the traditional procession around Nashik before the Amrut Snans, falls on Thursday 29 July 2027 according to the Kumbh Mela Authority, four days before the first Amrut Snan. Its start time is still to be notified, and we found no published route, viewing points or traffic plan.",
    "hero": ("/img/blog/nashik-kumbh-nagar-pradakshina-2027-hero.webp",
             "Illustration of a crowd of devotees in white caps and saffron scarves following a flower-decorated canopy on a procession, with a stone temple and orange flags behind.",
             "Illustration: AI-generated artwork, not a photograph of any procession and not a depiction of the 2027 event. It was enlarged from a smaller original."),
    "body": body,
    "faq": [
        ("When is the Nashik Nagar Pradakshina in 2027?", "The Authority lists 29 July 2027, a Thursday, with the time to be notified. Recheck its calendar before you travel."),
        ("What time does it start?", "The Authority says the time will be notified. We have not found a start time."),
        ("What is the route?", "We have not found an official route. Look for notices from the Authority and the Nashik police closer to the date."),
        ("Is the Nagar Pradakshina the same as an Amrut Snan?", "No. The Authority lists them as separate events; the first Amrut Snan is on 2 August 2027, four days later."),
        ("Can visitors join the procession?", "We found no published rules on public participation or viewing. Follow organiser and police instructions and do not assume unrestricted access."),
        ("Is it the same as the Ram Rath Yatra?", "No. The Ram Rath Yatra is the annual chariot procession from Kalaram Mandir with the Ram Navami celebrations; the Nagar Pradakshina is a Kumbh calendar event."),
    ],
    "sources": [
        ("Nagar Pradakshina on 29 July 2027, time to be notified; the main Mela period of 15 June to 30 September 2027", [NTKMA_LIVE]),
        ("What the Nagar Pradakshina is; its date; the Amrut Snan dates; advice to arrive early and follow police", [NTKMA_FAQ]),
        ("The Nagar Pradakshina and the major Mela period as separate calendar entries", [NTKMA_CAL]),
    ],
    "related": [("/blog/kumbh-mela-2027-all-snan-dates/", "All snan dates"), ("/kumbh-mela-2027/ramkund-or-trimbakeshwar-snan/", "Ramkund or Trimbakeshwar"),
                ("/kumbh-mela-2027/live-updates/", "Kumbh live updates"), ("/blog/nashik-ram-rath-yatra-2027-guide/", "Ram Rath Yatra guide")],
}
