"""/blog/nashik-dev-deepawali-tripurari-purnima/: Dev Deepawali at the Godavari ghats. The 2026 account is a Hindi press report; no 2027 programme is claimed."""
from . import kit
from .b06 import CHECKED, REP, NV, NAVBHARAT, TEMPLECITY, DIST_POI

PATH = "/blog/nashik-dev-deepawali-tripurari-purnima/"


def body(fig):
    t = kit.table("Dev Deepawali in Nashik: what is known", ["Question", "Answer"], [
        ["Timing", "Full moon of Kartik; the civil date moves each year"],
        ["2026 celebration", "Tuesday 24 November 2026, reported by Navbharat Times"],
        ["Places named in the report", "Ramkund, Gandhi Talav and the Godavari ghats; Kalaram, Kapaleshwar, Naroshankar and other temples"],
        ["2027 local programme", "Check before you go"],
    ])
    return """
    %(fig)s
    <h2 id="what">What is Tripurari Purnima?</h2>
    <p>It falls on the full moon of the Hindu month of Kartik and is also called Kartik Purnima and Dev Deepawali. Temple City Nashik, a secondary local source, says the day commemorates Shiva&rsquo;s destruction of the three cities of the demon Tripurasura with a single arrow, which is why he is called Tripurari, and that lamps are lit to mark the victory of light over darkness; the same page gives 24 November 2026 as the date %(rep)s. The story belongs to religious tradition. Dev Deepawali is not the main Diwali earlier in the season and not a daily aarti. For the daily riverside ritual see our <a href="/blog/ramkund-ghat-nashik-guide/">Ramkund guide</a>.</p>

    <h2 id="2026">What happened in Nashik in 2026?</h2>
    <p>A Navbharat Times report published on 25 November 2026 (in Hindi) says that on Tuesday evening, 24 November, the Godavari ghats, Ramkund and Gandhi Talav were lit with lamps, families lit flour and clay lamps and floated them, and the Godavari aarti followed. It names special lamp-lighting at Panchavati&rsquo;s Kalaram, Kapaleshwar and Naroshankar temples and Sita Gufa, and at temples such as Sundarnarayan, Bhadrakali and Someshwar, with worship at district shrines including Trimbakeshwar, Saptashrungi and Mangi Tungi %(rep)s. The headline speaks of lakhs of lamps; that is the paper&rsquo;s description, not a count we can confirm. See our guides to the <a href="/blog/naroshankar-bell-nashik-portuguese-history/">Naroshankar bell</a> and <a href="/blog/mangi-tungi-jain-pilgrimage-guide/">Mangi Tungi</a> for two of the places mentioned.</p>

    <h2 id="plan">How to plan a future visit</h2>
    %(t)s
    <p>Check a current panchang for the Purnima date and ask temple organisers about public arrangements. A religious calendar does not tell you the time, crowd size or traffic plan. The district page also says the Ganga Godavari Temple beside Ramkund, built in 1775, stays closed for 11 years, opens on Kartik Purnima once in 12 years, and stays open for a year in the Simhastha period %(rep)s; we have not verified how that applies to the 2026&ndash;28 Simhastha, so check locally. Dev Deepawali is not automatically a Kumbh bathing day; see the <a href="/blog/kumbh-mela-2027-all-snan-dates/">official snan dates</a>.</p>

    <h2 id="safe">Respectful and safe participation</h2>
    <p>Watch from permitted areas, keep children close, and do not step around burning lamps in a crowd. Keep emergency pathways clear. Do not float plastic decorations or other waste into the river, and use any lamp-lighting arrangement the organisers provide instead of improvising beside moving water. Ask before photographing worshippers at close range and avoid flash during rituals; for a fuller itinerary use the <a href="/blog/nashik-2-day-itinerary/">two-day plan</a>. We could not confirm how many people attend or any event time for 2027 %(nv)s.</p>
    """ % {"fig": fig, "t": t, "rep": REP, "nv": NV}


SPEC = {
    "path": PATH, "parent": ("Guides", "/blog/"), "label": "Festivals", "published": CHECKED,
    "title": "Dev Deepawali in Nashik: Tripurari Purnima at Ramkund",
    "h1": "Dev Deepawali in Nashik: Why the Godavari Ghats Glow on Tripurari Purnima",
    "lede": "How Nashik marked Kartik Purnima on 24 November 2026, what the festival means, and how to plan for next year without assuming a programme.",
    "desc": "Dev Deepawali in Nashik: lamps at Ramkund, Gandhi Talav and Panchavati temples on 24 November 2026, what Tripurari Purnima means and safe participation.",
    "quick": "Dev Deepawali, also called Tripurari or Kartik Purnima, is marked in Nashik with lamps and worship at the Godavari ghats and temples. Navbharat Times reported celebrations at Ramkund and Gandhi Talav on 24 November 2026. The 2027 local programme and timings have not been confirmed, so check with temple organisers.",
    "hero": ("/img/blog/nashik-dev-deepawali-tripurari-purnima-hero.webp",
             "AI-generated image of glowing clay lamps along river ghat steps at dusk, with worshippers and temples beside the water.",
             "Illustration: AI-generated image, not a photograph and not a depiction of any real event, person or place."),
    "body": body,
    "faq": [
        ("Does Nashik celebrate Dev Deepawali like Varanasi?", "Both cities have Kartik Purnima traditions, but programmes and scale differ. We have not compared them first-hand."),
        ("When was it in 2026?", "Tuesday 24 November 2026, according to Navbharat Times and Temple City Nashik."),
        ("What time does the lamp-lighting begin?", "The 2026 report describes evening lamp-lighting. Check future start times with organisers."),
        ("Is it a Kumbh bathing day?", "Not automatically. Consult the Authority's snan calendar separately."),
        ("Where in Nashik should I go?", "The 2026 report names Ramkund, Gandhi Talav and several Panchavati temples. A future programme may differ."),
        ("Can I float lamps in the river?", "Follow the organisers' arrangements, avoid plastic decorations and do not improvise beside moving water."),
    ],
    "sources": [
        ("The 24 November 2026 celebrations at Ramkund, Gandhi Talav and the temples named (a press report in Hindi; lamp numbers not counted)", [NAVBHARAT]),
        ("The Tripurasura story, the 24 November 2026 date and the Purnima tithi (secondary source)", [TEMPLECITY]),
        ("The Ganga Godavari Temple's opening pattern", [DIST_POI]),
    ],
    "related": [("/blog/ramkund-ghat-nashik-guide/", "Ramkund ghat guide"), ("/discover-nashik/panchavati/", "Panchavati guide"),
                ("/blog/kumbh-mela-2027-all-snan-dates/", "All snan dates"), ("/events/", "Events calendar")],
}
