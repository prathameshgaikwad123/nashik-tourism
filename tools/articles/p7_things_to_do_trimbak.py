"""PR G4: /discover-nashik/things-to-do-in-trimbakeshwar/ (new page). The temple and Kushavarta have their own guides and are summarised, not repeated.

SOURCING RULE (standing): nothing is Verified except what data/facts.json and data/distances.json already mark so. Gangadwar, Brahmagiri and Kushavarta are read from the
Authority's portal (Reported). Anjaneri follows the sources already cited on the Nashik places list. Neel Parvat and local food come from travel sites and are
Not yet verified. No opening hours, trek times, step counts or prices are given where no source supports them; the plans below are orders of stops, not clock times.
"""
from nt import aeo
from nt.render import esc
from . import kit
from .kit import chip

PATH = "/discover-nashik/things-to-do-in-trimbakeshwar/"
CHECKED = "2026-12-08"
REP = aeo.claim("reported", short=True)
NV = aeo.claim("not_verified", short=True)
PARIKRAMA = kit.NTKMA_PARIKRAMA
ANJ_IR = ("Incredible India: Anjaneri Hills", "https://www.incredibleindia.gov.in/en/maharashtra/nashik/anjaneri-hills")
ANJ_WIKI = ("Wikipedia: Anjaneri", "https://en.wikipedia.org/wiki/Anjaneri")
BS = ("Search summary of trek and food guides (read 8 Dec 2026; pages not opened in full)", None)


LOK_SHRAVAN = ("Lokmat Times: extra buses for Brahmagiri Pradakshina, Shravan 2024 (2 Aug 2024)", "https://www.lokmattimes.com/nashik/shravan-maas-2024-additional-buses-arranged-for-brahmagiri-pradakshina-at-trimbakeshwar-during-sawan-month-a505/amp/")
LOK_SHIVRATRI = ("Lokmat Times: Mahashivratri 2025 extra buses (24 Feb 2025)", "https://www.lokmattimes.com/nashik/maha-shivratri-2025-additional-buses-arranged-for-mahashivratri-yatra-in-nashik-a519/amp")
START_POINTS = [("cbs", "/transport/nashik-cbs-to-trimbakeshwar/", "Nashik CBS"), ("station", "/transport/nashik-road-station-to-trimbakeshwar/", "Nashik Road station"),
                ("shirdi", "/transport/shirdi-to-trimbakeshwar/", "Shirdi"), ("mumbai", "/transport/mumbai-to-trimbakeshwar/", "Mumbai"),
                ("pune", "/transport/pune-to-trimbakeshwar/", "Pune"), ("igatpuri", "/transport/igatpuri-to-trimbakeshwar/", "Igatpuri"),
                ("airport", "/transport/nashik-airport-to-trimbakeshwar/", "Nashik (Ozar) airport")]
PLAN_FOR = {"cbs": "Half day is easy; a full day if you add Gangadwar or Anjaneri.", "station": "Half day if you arrive by an early train; the bus change at the CBS adds time.",
            "shirdi": "A long day. Treat Trimbakeshwar as the whole trip, not an add-on.", "mumbai": "Stay a night if you want more than the temple and Kushavarta.",
            "pune": "Stay a night near Nashik; the drive leaves little room for the hills.", "igatpuri": "Half day works; combine with Igatpuri sights on another day.",
            "airport": "Plan a half day and confirm which flights operate first."}


def _plan_table():
    rows = []
    for rid, path, label in START_POINTS:
        r = kit.dist(rid)
        rows.append(['<a href="%s">%s</a>' % (path, label), esc(r["km"]) + "<br>" + aeo.claim(r["status"], date=r.get("measuredOn"), short=True), esc(PLAN_FOR[rid])])
    return kit.table("Which Trimbakeshwar plan fits where you start", ["Starting point", "By road to Trimbakeshwar", "Plan that fits"], rows)


def _kf():
    d = kit.dist("cbs")
    rows = [
        ("Distance from Nashik CBS", esc(d["km"]) + "; " + esc(d["time"].lower()), d["status"], ("Google Maps, measured by us", d["sources"][0]["url"]), d["measuredOn"]),
        ("Trimbakeshwar temple timings", "The Trust lists puja times, not opening hours; see the temple guide", "reported", ("Temple Trust: daily programme", "https://trimbakeshwartrust.com/daily_programme"), "2026-12-29"),
        ("Kushavarta Kund hours", "Not yet announced", kit.F("kumbh.kushavarta.timings")["status"], ("NTKMA portal", kit.PORTAL), CHECKED),
        ("Gangadwar and Brahmagiri", "On the Brahmagiri plateau; source of the Godavari per the Authority", "reported", ("NTKMA: Parikrama and Pilgrimage Routes", kit.PORTAL + "parikrama-and-pilgrimage-routes"), CHECKED),
        ("Third Amrut Snan at Kushavarta", kit.snan_date("kumbh.snan.3.trimbak"), kit.F("kumbh.snan.3.trimbak")["status"], ("NTKMA calendar", kit.PORTAL + "amrut-snan-calendar-2027"), kit.F("kumbh.snan.3.trimbak").get("verifiedAt")),
    ]
    from dest_extra import common
    return common.facts_table(rows, "Trimbakeshwar at a glance")


def body(fig):
    d = kit.dist("cbs")
    return """
    %(fig)s
    <h2 id="things-to-do-in-trimbakeshwar">Things to do in Trimbakeshwar</h2>
    <p>Trimbakeshwar is a pilgrim town, %(km)s from the Nashik CBS by road %(dchip)s. Most visits are built around the Jyotirlinga temple, Kushavarta Kund beside it and the Brahmagiri hill behind it, with Anjaneri Hill on the road from Nashik. Opening hours for most of these are not announced or verified, so the plans below give an order, not clock times.</p>
    %(kf)s

    <h2 id="trimbakeshwar-temple">Trimbakeshwar temple</h2>
    <p>The Jyotirlinga temple is the main reason people come. We keep its darshan, dress rules, pujas and queue advice in one place, so read the <a href="/discover-nashik/trimbakeshwar/">Trimbakeshwar temple guide</a> rather than a summary here. It also says whether the temple is open and how the darshan pass works.</p>

    <h2 id="kushavarta-kund">Kushavarta Kund</h2>
    <p>A short distance from the temple is Kushavarta Tirth, which the Authority&rsquo;s portal calls the visible source of the Godavari, a square tank with stone ghats and a mandapa %(c_k)s. The Shaiva akhadas bathe here during the Kumbh. Visiting hours are %(c_t)s. See the <a href="/discover-nashik/kushavarta-kund/">Kushavarta Kund guide</a> for rules and what changes on snan days.</p>

    <h2 id="brahmagiri-and-gangadwar">Brahmagiri and Gangadwar</h2>
    <p>The Authority says that on the Brahmagiri plateau there is a place called Gangadwar, where a stream emerges from a cleft in the hill and is believed to reach Kushavarta in Trimbakeshwar. At the summit it describes the Brahmagiri temple and the original source of the Godavari, with three old udumbar (cluster fig) trees and water flowing from a gomukh %(rep)s. On every Monday of Shravan, thousands walk the Brahmagiri circuit, which the Authority describes as several kilometres long, hilly and slippery in the monsoon.</p>
    <ul>
      <li><strong>Safety:</strong> the Authority advises against climbing Brahmagiri at night, in the rain or alone (see our <a href="/discover-nashik/kushavarta-kund/#nearby">Kushavarta guide</a> for its wording).</li>
      <li><strong>How long it takes:</strong> trek listings give different durations and difficulty, and we have no verified figure %(nv)s. Ask locally and start early on a dry day.</li>
      <li><strong>Steps and facilities:</strong> we publish no step count or fee. Our Kushavarta guide reports the Authority&rsquo;s figure for the climb to Gangadwar.</li>
    </ul>

    <h2 id="anjaneri-hill">Anjaneri Hill</h2>
    <p>Anjaneri is a hill fort on the Nashik&ndash;Trimbakeshwar road that tradition links to Hanuman&rsquo;s birth, with a hilltop temple and caves on the trek %(rep)s. It is a physical climb; check conditions, go in good weather, and expect monkeys on the trail, so keep food covered. Trek durations in listings differ, so we give none. Sources: <a href="%(ir)s" rel="noopener noreferrer" target="_blank">Incredible India</a>; <a href="%(wiki)s" rel="noopener noreferrer" target="_blank">Wikipedia</a>.</p>

    <h2 id="neel-parvat">Neel Parvat</h2>
    <p>Neel Parvat is a hill near Trimbakeshwar that travel guides describe as a quiet spot with views, and some link it with a temple on the route. We found no official source, trail length or timings, so we cannot confirm anything about it %(nv)s. Ask locally before you go.</p>

    <h2 id="local-food-in-trimbakeshwar">Local food in Trimbakeshwar</h2>
    <p>Travel guides mention simple local dishes at modest food joints: misal pav, puran poli and bhakri with zunka %(nv)s. We name no restaurant, price or opening hour. Pilgrim towns are commonly vegetarian by custom; ask locally if it matters to you.</p>

    <h2 id="trimbakeshwar-half-day-plan">Trimbakeshwar half-day plan</h2>
    <ol>
      <li>Reach Trimbakeshwar early by bus, shared jeep or cab (see how to reach below).</li>
      <li>Temple darshan. Build in time for a queue, which is longer on festival days.</li>
      <li>Kushavarta Kund, a short distance away.</li>
      <li>A simple meal, then start back to Nashik before dark; do not assume a late bus.</li>
    </ol>

    <h2 id="trimbakeshwar-full-day-plan">Trimbakeshwar full-day plan</h2>
    <ol>
      <li>Start early. Temple darshan and Kushavarta Kund first.</li>
      <li>If the weather is dry and you are fit, go on to Gangadwar on Brahmagiri with a companion, and be back before dusk. Skip it in rain.</li>
      <li>Return towards Nashik and stop at Anjaneri Hill only if you have the energy and daylight for the climb; otherwise save it for another day.</li>
      <li>Back in Nashik, finish at <a href="/discover-nashik/panchavati/">Panchavati and Ramkund</a>, or at <a href="/discover-nashik/sula-vineyards/">Sula Vineyards</a> for a different evening.</li>
    </ol>
    <p>This is an order of stops, not a timetable: we have no verified hours or travel times for the hills, so allow generous time.</p>

    <h2 id="which-plan-fits">Which plan fits where you start?</h2>
    <p>The half-day and full-day plans above assume you start from Nashik. If you come from further away, the journey decides how much of Trimbakeshwar you can fit in. Every figure is a published road distance with its status; each start point has its own guide for the road, the bus and the Kumbh notes.</p>
    %(plan)s

    <h2 id="shravan-mondays-and-festival-days">Shravan Mondays and festival days</h2>
    <p>The Brahmagiri circuit is busiest on the Mondays of Shravan, and the state transport corporation adds buses for it. For Shravan 2024 the Nashik division arranged 33 extra buses on the special Mondays, at the New CBS (Thakkar Bus Station): 25 from Nashik, 5 from Igatpuri via Mhasurti and Vaitrana, and 3 from Peth via Amboli %(lok1)s. For Mahashivratri 2025 it reported 45 buses on the Nashik&ndash;Trimbakeshwar route %(lok2)s. These are past arrangements, so they show what to expect, not what will run: we have not found the Shravan or Mahashivratri plan for 2026 or 2027. On those days allow far more time, go early, and keep a way home that does not depend on the last bus.</p>

    <h2 id="combine-with-other-trips">Combine Trimbakeshwar with other trips</h2>
    <ul>
      <li><strong>Shirdi:</strong> many pilgrims pair the two; see <a href="/transport/shirdi-to-trimbakeshwar/">Shirdi to Trimbakeshwar</a> for the road and the distance figures that differ between sites.</li>
      <li><strong>Igatpuri:</strong> a waterfall, fort and Vipassana base on the Mumbai line. Read the <a href="/transport/igatpuri-to-trimbakeshwar/">Igatpuri to Trimbakeshwar</a> guide for the road, the <a href="/discover-nashik/igatpuri/">Igatpuri guide</a> for what to see and the <a href="/blog/dhamma-giri-igatpuri-vipassana-guide/">Dhamma Giri guide</a> if you want a retreat.</li>
      <li><strong>Bhandardara:</strong> a lake-and-falls weekend further on; see the <a href="/discover-nashik/bhandardara/">Bhandardara guide</a>, and <a href="/blog/igatpuri-vs-bhandardara/">Igatpuri vs Bhandardara</a> to decide between them.</li>
    </ul>

    <h2 id="how-to-reach-trimbakeshwar">How to reach Trimbakeshwar</h2>
    <ul>
      <li><a href="/blog/trimbakeshwar-to-nashik-distance-route/">Nashik to Trimbakeshwar distance and routes</a>: bus, jeep, cab and self-drive.</li>
      <li><a href="/transport/nashik-road-station-to-trimbakeshwar/">Nashik Road station to Trimbakeshwar</a> and <a href="/transport/nashik-airport-to-trimbakeshwar/">Nashik airport to Trimbakeshwar</a>.</li>
      <li><a href="/transport/trimbakeshwar-to-panchavati-ramkund/">Trimbakeshwar to Panchavati and Ramkund</a>.</li>
      <li>From further away: <a href="/transport/mumbai-to-trimbakeshwar/">Mumbai</a>, <a href="/transport/pune-to-trimbakeshwar/">Pune</a> and <a href="/transport/nashik-cbs-to-trimbakeshwar/">the Nashik CBS bus</a>.</li>
    </ul>
    <p>Visiting during the Kumbh? Third Amrut Snan at Kushavarta is %(d4)s %(c_d4)s. Roads and parking are not yet announced; see the <a href="/kumbh-mela-2027/">Kumbh Mela 2027 hub</a> and <a href="/blog/hotels-near-trimbakeshwar/">hotels near Trimbakeshwar</a>.</p>
    """ % {"fig": fig, "km": esc(d["km"].lower()), "dchip": aeo.claim(d["status"], date=d["measuredOn"], short=True), "kf": _kf(), "nv": NV, "rep": REP,
           "c_k": chip("kumbh.kushavarta.description"), "c_t": chip("kumbh.kushavarta.timings") + " (not yet announced)",
           "ir": ANJ_IR[1], "wiki": ANJ_WIKI[1], "d4": kit.snan_date("kumbh.snan.3.trimbak"), "c_d4": chip("kumbh.snan.3.trimbak"), "plan": _plan_table(), "lok1": aeo.claim("reported", short=True), "lok2": aeo.claim("reported", short=True)}


def place_ld():
    return {"@type": "TouristAttraction", "@id": kit.SITE + PATH + "#place", "name": "Trimbakeshwar, Nashik district",
            "description": "A pilgrim town with the Trimbakeshwar Jyotirlinga temple, Kushavarta Kund and the Brahmagiri hill, near the source of the Godavari.",
            "touristType": "Pilgrims", "address": {"@type": "PostalAddress", "addressLocality": "Trimbakeshwar", "addressRegion": "Maharashtra", "addressCountry": "IN"},
            "url": kit.SITE + PATH}


SPEC = {
    "path": PATH, "parent": ("Discover Nashik", "/discover-nashik/"), "label": "Trimbakeshwar", "published": CHECKED,
    "title": "Things to Do in Trimbakeshwar: Temple, Brahmagiri & More",
    "h1": "Things to Do in Trimbakeshwar: Temple, Kushavarta, Brahmagiri and Anjaneri",
    "lede": "What to see in and around Trimbakeshwar, in a sensible order, with half-day and full-day plans and honest notes on what we could not confirm.",
    "desc": "Things to do in Trimbakeshwar: the temple, Kushavarta Kund, Brahmagiri and Gangadwar, Anjaneri, Neel Parvat, food, and half-day and full-day plans.",
    "quick": "The main things to do in Trimbakeshwar are the Jyotirlinga temple, Kushavarta Kund beside it, and the Brahmagiri hill with Gangadwar, the reported source of the Godavari. Anjaneri Hill lies on the road from Nashik. Most opening hours are not announced, so we give a half-day and a full-day order of stops.",
    "hero": ("/img/hero/things-to-do-trimbakeshwar-hero.webp",
             "Illustration of Trimbakeshwar at sunset: a dark stone temple with saffron flags beside a stepped water tank, whitewashed lanes with bougainvillea, and Brahmagiri hill with a waterfall behind.",
             "Illustration: AI-generated artwork, not a photograph of the place."), "body": body, "extra_ld": [place_ld],
    "faq": [
        ("What are the things to do in Trimbakeshwar?", "Visit the Jyotirlinga temple and Kushavarta Kund, then, in dry weather, climb towards Gangadwar on Brahmagiri. Anjaneri Hill is on the road from Nashik. We have no verified hours for most of these, so ask locally. See the half-day and full-day plans above."),
        ("What are the places to visit in Trimbakeshwar?", "The temple, Kushavarta Kund, Gangadwar and the Brahmagiri hill, Anjaneri Hill and, per travel guides, Neel Parvat. The first three are covered by the Authority's portal; we could not confirm anything about Neel Parvat. Our guide sets out each place with its source and status."),
        ("Which temples are in Trimbakeshwar?", "The main one is the Trimbakeshwar Jyotirlinga temple. The Authority also describes the Brahmagiri temple at the source of the Godavari, and Kushavarta has its own tank and mandapa. For rules, pujas and queue advice, see our Trimbakeshwar temple guide."),
        ("What is Kushavarta Kund?", "Kushavarta Kund, officially Kushavarta Tirth, is a square stone tank with ghats and a mandapa a short distance from the temple. The Authority calls it the visible source of the Godavari. Visiting hours are not yet announced. See our Kushavarta Kund guide for rules and snan-day changes."),
        ("What is Gangadwar and how do I reach it?", "Gangadwar is a place on the Brahmagiri plateau where a stream emerges from a cleft in the hill, per the Authority. It is reached by a climb. The Authority advises against climbing at night, in rain or alone. We have no verified duration, so ask locally and start early."),
        ("Is Trimbakeshwar busier on Shravan Mondays?", "Yes, reportedly. Lokmat Times said the Nashik division arranged 33 extra buses for the special Shravan Mondays of 2024 for the Brahmagiri circuit. That was a past arrangement; we have not found the 2026 or 2027 plan, so go early and keep a return option."),
        ("How many hours do I need for Trimbakeshwar from Nashik?", "A half day covers the temple and Kushavarta Kund; a full day can add Gangadwar or Anjaneri in dry weather. We have no verified travel or trek times, so allow generous time and avoid late-evening plans. See the distance guide for routes."),
    ],
    "sources": [
        ("Gangadwar, Brahmagiri source, the Brahmagiri pheri, Kushavarta Tirth", [kit.NTKMA_PARIKRAMA]),
        ("Third Amrut Snan at Kushavarta Tirth", [kit.NTKMA_SNAN]),
        ("Anjaneri Hill", [ANJ_IR, ANJ_WIKI]),
        ("Extra buses on Shravan Mondays and Mahashivratri", [LOK_SHRAVAN, LOK_SHIVRATRI]),
        ("Distances from other starting points", ["nashik-district"]),
        ("Nashik CBS to Trimbakeshwar distance (our measurement, 22 November 2026)", [("Google Maps: Nashik CBS to Trimbakeshwar Jyotirling Mandir", kit.dist("cbs")["sources"][0]["url"])]),
    ],
    "related": [("/discover-nashik/trimbakeshwar/", "Trimbakeshwar Temple guide"), ("/discover-nashik/kushavarta-kund/", "Kushavarta Kund"),
                ("/blog/trimbakeshwar-to-nashik-distance-route/", "Nashik to Trimbakeshwar"), ("/blog/hotels-near-trimbakeshwar/", "Hotels near Trimbakeshwar"),
                ("/discover-nashik/panchavati/", "Panchavati and Ramkund"), ("/transport/shirdi-to-trimbakeshwar/", "Shirdi to Trimbakeshwar"),
                ("/transport/igatpuri-to-trimbakeshwar/", "Igatpuri to Trimbakeshwar"), ("/discover-nashik/bhandardara/", "Bhandardara")],
    "dates_card": True,
}
