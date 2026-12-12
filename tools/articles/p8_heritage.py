"""/blog/heritage-day-trips-near-nashik/: four heritage stops around Nashik, with the district's and the Authority's own descriptions side by side."""
from . import kit
from .b01 import CHECKED, REP, NV, DIST_PLACES, DIST_IMPORTANT, DIST_PANDAV, NTKMA_NEARBY

PATH = "/blog/heritage-day-trips-near-nashik/"


def body(fig):
    glance = kit.table("Four heritage stops near Nashik, as listed by the district administration", ["Stop", "What it is", "Listed distance from Nashik", "Status"], [
        ["Gondeshwar Temple, Sinnar", "A Shiva temple complex of about the 12th century", "About 32 km", REP],
        ["Trimbakeshwar", "A Jyotirlinga temple and a living pilgrimage town", "About 28 km", REP],
        ["Coin Museum, Anjaneri", "Museum of the history of Indian currency", "About 20 km, on the Nashik&ndash;Trimbakeshwar road", REP],
        ["Pandavleni Caves", "Ancient Buddhist rock-cut caves", "On a hill at the city&rsquo;s outskirts, on the Nashik&ndash;Mumbai road (NH3)", REP],
    ])
    return """
    %(fig)s
    <h2 id="heritage-day-trips">Which heritage places near Nashik are worth a day trip?</h2>
    <p>A weekend in Nashik does not have to revolve around vineyards or the busiest pilgrimage streets. Within a short drive of the city are a medieval temple complex, a Peshwa-era Jyotirlinga temple, a museum of Indian coins and some of Maharashtra&rsquo;s oldest rock-cut caves. These four stops are listed by the district administration or the Kumbh Authority&rsquo;s portal, so each can be checked against a source.</p>
    %(glance)s
    <p>We give no visit durations and no opening hours, because we found no official figures for them %(nv)s. Confirm hours and any holiday closures with each place before you set out; a listing on a tourism website is not a booking or a promise that a site is open.</p>

    <h2 id="gondeshwar-temple-sinnar">1. Gondeshwar Temple, Sinnar</h2>
    <p>The district administration places Gondeshwar at Sinnar, about 32 km from Nashik city, and describes it as a Mahadev temple in the Hemadpanthi style, one of the few of that style still in good shape %(rep)s. The Authority&rsquo;s portal describes the same temple as a Nagara-style <em>panchayatana</em> temple of Shiva, said to have been built by a Yadava prince at the beginning of the 12th century CE %(rep)s. A panchayatana plan has a principal shrine with four subsidiary shrines at its corners: here the portal names shrines of Vishnu, Ganapati, Surya and Parvati, all on a raised platform inside a walled enclosure, with a separate pavilion for the Nandi. It adds that the outer walls carry scenes from the Ramayana and figures of gods, dancers and apsaras.</p>
    <p>The two sources use different style labels, and we show both rather than choose between them. A good way to see the temple is to start with the platform and the layout of the shrines before you look at individual carvings. It is also a place of worship: follow its rules on footwear, photography and access, and do not assume it has toilets or step-free paths %(nv)s. For the plan, the carving and the source differences in detail, see our <a href="/blog/gondeshwar-temple-sinnar-panchayatana-architecture/">Gondeshwar architecture guide</a>.</p>

    <h2 id="trimbakeshwar">2. Trimbakeshwar: architecture and a living tradition</h2>
    <p>The district gives Trimbakeshwar as about 28 km from Nashik, near the Brahmagiri hill from which the Godavari is said to flow, and says the temple was built by the third Peshwa, Balaji Bajirao (1740&ndash;1760), on the site of an older temple %(rep)s. It is one of the twelve Jyotirlingas. The town rewards more than a darshan queue: the temple, the Kushavarta tank and the hills form one sacred landscape. Respect ritual privacy and do not photograph worshippers without permission.</p>
    <p>For darshan rules, the tank and the hills, read our <a href="/discover-nashik/trimbakeshwar/">Trimbakeshwar temple guide</a>, the <a href="/discover-nashik/kushavarta-kund/">Kushavarta Kund guide</a> and <a href="/discover-nashik/things-to-do-in-trimbakeshwar/">things to do in Trimbakeshwar</a>. During the Simhastha Kumbh Mela ordinary travel assumptions may not apply, so check official notices before you combine it with other stops.</p>

    <h2 id="coin-museum-anjaneri">3. Coin Museum, Anjaneri</h2>
    <p>The district lists the Coin Museum at Anjaneri on the Nashik&ndash;Trimbakeshwar road, about 20 km from the city, with a collection and documented history of Indian currency. It says the museum was established in 1980 under the Indian Institute of Research in Numismatic Studies and calls it the only museum of its kind in Asia %(rep)s; that last claim is the district&rsquo;s wording and we have not tested it. We have not verified opening hours, an entry fee or whether it is open to the public today %(nv)s, so ask the museum or the institute first.</p>
    <p>Coins carry scripts, symbols and rulers&rsquo; names, which makes the museum a good companion to the caves: it turns an abstract history lesson into objects you can look at. It also sits on the road towards Trimbakeshwar, so it fits a trip in that direction (see <a href="/blog/anjaneri-hills-trek-guide-nashik/">Anjaneri Hills</a> for the hill of the same name).</p>

    <h2 id="pandavleni-caves">4. Pandavleni Caves</h2>
    <p>The caves are cut into Trirashmi hill on the outskirts of Nashik, on the Nashik&ndash;Mumbai road (NH3). The district says the nearest railway station is Nashik Road, about 10 km away by road %(rep)s. It dates the group broadly from 250 BCE to 600 CE, and the Authority&rsquo;s portal gives the 2nd century BCE to the 3rd century CE for its 24 excavations; we compare the two in our <a href="/blog/pandavleni-caves-history-nashik/">Pandavleni history guide</a>. The approach involves a climb on steps, so it suits visitors who can manage steps comfortably.</p>
    <p>Allow time to compare the entrances, pillars and interiors rather than treating every cave as the same. For how to reach the hill, timings and accessibility, see our <a href="/discover-nashik/pandavleni-caves/">Pandavleni visitor guide</a>.</p>

    <h2 id="combine-the-stops">How can you combine the stops?</h2>
    <ul>
      <li><strong>A Sinnar day:</strong> Gondeshwar Temple is the main stop. The district also lists the Gargoti Mineral Museum in Sinnar, which it puts about 28 km from Nashik %(rep)s; we have not verified its hours.</li>
      <li><strong>The Trimbakeshwar road:</strong> the Coin Museum at Anjaneri is listed about 20 km out on the road to Trimbakeshwar, which the district puts about 28 km out. Keep Anjaneri Hill for another day unless you have daylight and energy for a climb.</li>
      <li><strong>A city-edge visit:</strong> keep Pandavleni as its own half-day, away from the long drives.</li>
    </ul>
    <p>The aim is to look closely, not to collect four rushed check-ins. Bring water, sun protection and comfortable footwear, and do not climb on fragile carvings or leave marks on stone.</p>
    """ % {"fig": fig, "glance": glance, "rep": REP, "nv": NV}


SPEC = {
    "path": PATH, "parent": ("Guides", "/blog/"), "label": "Heritage", "published": CHECKED,
    "title": "4 Heritage Day Trips Near Nashik: Temples & Caves",
    "h1": "4 Heritage Day Trips Near Nashik: Ancient Caves, Temples and a Coin Museum",
    "lede": "Gondeshwar Temple in Sinnar, Trimbakeshwar, the Coin Museum at Anjaneri and the Pandavleni Caves: what each is, how far it is, and how to combine them.",
    "desc": "Four heritage day trips from Nashik: Gondeshwar Temple in Sinnar, Trimbakeshwar, the Anjaneri Coin Museum and Pandavleni Caves, with listed distances.",
    "quick": "Four heritage day trips from Nashik are Gondeshwar Temple in Sinnar (about 32 km), Trimbakeshwar (about 28 km), the Coin Museum at Anjaneri (about 20 km) and the Pandavleni Caves on the city's edge, per the district administration. Distances are official listings; opening hours are not verified, so confirm before you go.",
    "hero": ("/img/blog/heritage-day-trips-near-nashik-hero.webp",
             "Illustration of a carved Deccan stone temple with a central shrine, smaller corner shrines and a raised platform, set in a green landscape under a blue sky.",
             "Illustration: AI-generated artwork of a stone temple in a panchayatana layout, not a photograph of any specific site."),
    "body": body,
    "faq": [
        ("Which is the best architectural day trip from Nashik?", "Gondeshwar Temple in Sinnar suits a medieval temple complex; the Pandavleni Caves suit ancient rock-cut architecture. The district and the Authority's portal describe Gondeshwar with different style labels, Hemadpanthi and Nagara, so we show both."),
        ("How far is Gondeshwar Temple from Nashik?", "The district administration gives about 32 km from Nashik city; the temple is at Sinnar. Road time is not verified, so allow generously and check a maps app on the day."),
        ("What is a panchayatana temple?", "A temple plan with a principal shrine and four subsidiary shrines at its corners. The Authority's portal describes Gondeshwar this way, with shrines of Vishnu, Ganapati, Surya and Parvati around the Shiva shrine."),
        ("Where is the Coin Museum near Nashik?", "The district lists it at Anjaneri, on the Nashik-Trimbakeshwar road about 20 km from the city, and says it was established in 1980. Opening hours and fees are not verified, so confirm with the museum first."),
        ("Can children visit these heritage places?", "Usually yes, subject to each site's rules and your child's mobility. The museum may be easier than a hillside cave visit, but we have not verified facilities, so check first."),
        ("Are these places suitable during the monsoon?", "Conditions vary. Avoid slippery climbs and exposed areas in heavy rain, and confirm closures before you set out; we hold no official monsoon access notice for these sites."),
    ],
    "sources": [
        ("Gondeshwar (about 32 km, Hemadpanthi) and Trimbakeshwar (about 28 km, built by Balaji Bajirao)", [DIST_PLACES]),
        ("Coin Museum, Anjaneri (about 20 km, established 1980) and the Gargoti Mineral Museum, Sinnar", [DIST_IMPORTANT]),
        ("Gondeshwar as a Nagara-style panchayatana temple; the Coin Museum; the 24 Pandavleni excavations", [NTKMA_NEARBY]),
        ("Pandavleni location, nearest station and dating", [DIST_PANDAV]),
    ],
    "related": [("/blog/pandavleni-caves-history-nashik/", "Pandavleni Caves history"), ("/discover-nashik/pandavleni-caves/", "Pandavleni visitor guide"),
                ("/blog/anjaneri-hills-trek-guide-nashik/", "Anjaneri Hills guide"), ("/discover-nashik/trimbakeshwar/", "Trimbakeshwar Temple guide"),
                ("/blog/nashik-2-day-itinerary/", "Nashik in two days")],
}
