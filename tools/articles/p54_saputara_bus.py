"""/blog/nashik-to-saputara-bus-guide/: a booking and planning guide. Read: GSRTC enquiry directory (control point number), GSRTC reservation page (no route content visible without a search), Gujarat Tourism (location, altitude). The commercial booking pages (MakeMyTrip, AbhiBus, RedBus) refused access, so no duration, fare, frequency or stop label is stated as read; these appear only as unopened, Not yet verified."""
from . import kit
from .b07 import CHECKED, REP, NV, GSRTC_ENQ, GSRTC_BOOK, GT_SAPUTARA

PATH = "/blog/nashik-to-saputara-bus-guide/"


def body(fig):
    t = kit.table("What to confirm before you travel", ["Item", "What we know", "What to do"], [
        ["Direct bus from Nashik", "Reported in search-result summaries only", "Search GSRTC for your date"],
        ["Journey time", "Summaries suggest about two hours, but we could not open the listings", "Confirm when you book"],
        ["Fare", "No live fare was checked", "Use the official quote"],
        ["Stop name (town or border)", "A separate border stop label was reported, but we could not confirm it", "Check the stop name on the ticket"],
        ["Return service", "Not checked", "Search the reverse journey and confirm the last departure"],
        ["Enquiry line", "GSRTC enquiry directory lists a Saputara control point at 02631-237279", "Call to confirm before relying on it"],
    ])
    return """
    %(fig)s
    <h2 id="where">Where is Saputara?</h2>
    <p>Saputara is a hill station in the Dang district of Gujarat, not in Nashik district or Maharashtra. Gujarat Tourism places it in the Sahyadri range at about 1,000 metres and describes a lake and the Sarpanganga river there %(rep)s. For a Nashik traveller it is a cross-border excursion, so buses, tickets and rules follow Gujarat&rsquo;s transport system for part of the journey.</p>

    <h2 id="booking">How to look for a bus</h2>
    <p>Start with the official Gujarat State Road Transport Corporation (GSRTC) online reservation page and search Nashik to Saputara for your date. We could open that page, but it shows a search form only, with no route or timetable content, so we cannot say which services it returns on any given day. If it shows nothing suitable, GSRTC&rsquo;s enquiry directory lists a Saputara control point (02631-237279) and you can ask a depot. We have not called the number. Commercial booking sites also list this corridor, and search-result summaries suggest direct services, but those pages refused our request and we could not read them, so treat that as unconfirmed %(nv)s.</p>
    %(t)s

    <h2 id="stops">Saputara or Saputara Border?</h2>
    <p>Some booking systems reportedly use a separate destination label for the Saputara border area. We could not open those listings, so we cannot say where such a stop lies or how far it is from the lake. Treat it as a warning: before you buy, check the exact stop name on the ticket, ask whether it is near your hotel or the lake, and ask the operator about a local taxi or pickup if you arrive late or with heavy bags. Do not assume a bus labelled Saputara stops in the hill station itself.</p>

    <h2 id="return">Plan the return first</h2>
    <p>Buy or confirm the return before you leave, and do not plan a tight day. The last departure from a hill station can be early, and fog or rain can slow a mountain road. If you miss the last bus, you may need to find a hotel or a shared taxi. Keep a buffer for connections at Nashik, such as an onward bus to <a href="/blog/nashik-to-shirdi-bus-travel-guide/">Shirdi</a> or a train, and see our <a href="/blog/mumbai-to-nashik-train-guide/">Mumbai train guide</a>, <a href="/blog/pune-to-nashik-bus-guide/">Pune bus guide</a> and <a href="/blog/kasara-to-nashik-bus-shared-taxi-guide/">Kasara guide</a> if you are arriving from elsewhere first.</p>

    <h2 id="after">After you arrive</h2>
    <p>Gujarat Tourism lists Saputara Lake as an attraction. For a first trip, keep to the lake area and viewpoints that are open and staffed, avoid exposed edges in fog or rain, and do not pack an ambitious outing into a tight return window. We have not verified lake hours, entry rules or any activity there %(nv)s.</p>
    """ % {"fig": fig, "t": t, "rep": REP, "nv": NV}


SPEC = {
    "path": PATH, "parent": ("Guides", "/blog/"), "label": "Nashik to Saputara bus", "published": CHECKED,
    "title": "Nashik to Saputara by Bus: Booking and Border Stops",
    "h1": "Nashik to Saputara by Bus: Booking, Stop Names and Return Travel",
    "lede": "How to search for a bus to the Gujarat hill station, what we could not confirm, and why the stop name and the return matter.",
    "desc": "Plan a bus from Nashik to Saputara in Gujarat: how to search GSRTC, why the stop name matters, what we could not verify and how to plan the return.",
    "quick": "Saputara is a hill station in Gujarat, outside Nashik district. Search the GSRTC booking page for your date, and check whether your ticket names Saputara town or a border stop. We could not verify services, fares or journey times, and the return should be confirmed before you leave Nashik.",
    "hero": ("/img/blog/nashik-to-saputara-bus-guide-hero.webp",
             "AI-generated image of an intercity coach travelling along a green Western Ghats road.",
             "Illustration: AI-generated image, not a photograph of a real bus or route."),
    "body": body,
    "faq": [
        ("Is there a direct bus from Nashik to Saputara?", "Search-result summaries suggest direct services, but we could not open the listings. Search GSRTC for your date, or ask at a depot."),
        ("What is the difference between Saputara and Saputara Border?", "Some booking systems may use both as destination labels. Check the stop name on your ticket and ask the operator where it is."),
        ("How much is the fare?", "We did not check a live fare. Fares are date and operator specific, so use the official booking page."),
        ("How do I ask about the bus stop in Saputara?", "GSRTC enquiry directory lists a Saputara control point at 02631-237279. We have not called it, so confirm before relying on it."),
        ("Is Saputara in Maharashtra?", "No. Gujarat Tourism lists Saputara in the Dang district of Gujarat."),
        ("Can I return the same day?", "Only if you confirm a return service first. Do not assume the last bus leaves late."),
    ],
    "sources": [("Booking page for Nashik to Saputara (search form only; no route content visible)", [GSRTC_BOOK]),
                ("Saputara control point telephone number", [GSRTC_ENQ]),
                ("Location in Dang district, altitude, lake and river", [GT_SAPUTARA])],
    "related": [("/blog/nashik-to-shirdi-bus-travel-guide/", "Nashik to Shirdi by bus"), ("/blog/mumbai-to-nashik-train-guide/", "Mumbai to Nashik by train"),
                ("/blog/pune-to-nashik-bus-guide/", "Pune to Nashik by bus"), ("/blog/kasara-to-nashik-bus-shared-taxi-guide/", "Kasara to Nashik"),
                ("/blog/best-time-to-visit-nashik/", "Best time to visit Nashik")],
}
