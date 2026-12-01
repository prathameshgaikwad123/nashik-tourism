"""Page 5: /discover-nashik/kushavarta-kund/ — what it is, where, rules, what changes on snan days. No geo: coordinates are not verified."""
from . import kit
from .kit import chip, table

PATH = "/discover-nashik/kushavarta-kund/"


def body(fig):
    facts_t = table("Kushavarta Tirth at a glance", ["Question", "Answer", "Status"], [
        ["What is it?", "A square tank with stone ghats and a mandapa, regarded as the visible source of the Godavari.", chip("kumbh.kushavarta.description")],
        ["Where is it?", "In Trimbakeshwar town, a short distance from the Trimbakeshwar temple. No coordinates are published, so we give none.", chip("kumbh.kushavarta.description")],
        ["Visiting hours", "Not yet announced.", chip("kumbh.kushavarta.timings")],
        ["Who bathes here in the Kumbh?", "The Shaiva akhadas, especially the Naga sadhus.", chip("kumbh.akhada.bathing-sites")],
        ["Snan date at Kushavarta", "%s (third Amrut Snan)" % kit.snan_date("kumbh.snan.3.trimbak"), chip("kumbh.snan.3.trimbak")],
        ["Wheelchair and toilet access", "Not yet announced.", chip("kumbh.accessibility.arrangements")],
    ])
    return """
    %(fig)s
    <h2 id="what">What is Kushavarta Kund?</h2>
    <p>Kushavarta Tirth, often called Kushavarta Kund, is the sacred tank at Trimbakeshwar that the Authority's portal describes as the visible source of the Godavari %(c_desc)s. Today it is a square tank with stone ghats and a mandapa, a pillared pavilion, around it. The portal says that the present structure is attributed to Sardar Raosaheb Parnerkar of the Indore state, and that there is a half-length statue of him and his wife at the edge of the tank.</p>
    %(facts)s

    <h2 id="meaning">What does the name mean, and why is it sacred?</h2>
    <p>According to the portal, the name joins <em>kusha</em>, darbha grass, and <em>avarta</em>, a turning or a bend. In the Puranic story it tells, Sage Gautama used darbha grass to stop the flow of the Ganga and hold it in a tank, and the water swirled around the grass. From there the Godavari flowed onward. Elsewhere the Authority notes that the Godavari is called the &ldquo;Ganga of the South&rdquo;, and that it is believed to hide underground between its source on Brahmagiri and the town, appearing at places such as Gangadwar, Ram-Lakshman Kund and Kushavarta.</p>

    <h2 id="location">Where is Kushavarta Kund, and how do you get there?</h2>
    <p>It is in Trimbakeshwar town, close to the Jyotirlinga temple. The Authority's Trimbakeshwar page says &ldquo;very close to the temple&rdquo;, and its parikrama page says &ldquo;a short distance&rdquo;. It gives no walking distance or time, and neither do we. To reach Trimbakeshwar from Nashik see our <a href="/blog/trimbakeshwar-to-nashik-distance-route/">distance and route guide</a>: our Google Maps measurement from the Nashik CBS to the temple is 29&ndash;30 km and 55&ndash;60 minutes in late-morning traffic on an ordinary day.</p>
    <p>On bathing days the Authority says that you park at the outer parking, take the official shuttle to the inner parking, and then follow the signs and the directions of the police and volunteers to Kushavarta Tirth and the ghats %(c_park)s. The new ghats planned at Trimbakeshwar have not been named yet.</p>

    <h2 id="timings">What are the visiting hours?</h2>
    <p>Not yet announced. We found no official hours for Kushavarta Tirth on the Authority's portal on 1 December 2026 %(c_time)s, and we have not asked the Trimbakeshwar Devasthan Trust. Do not rely on a time printed on another website. Ask at the temple, and check the <a href="/kumbh-mela-2027/live-updates/">live updates</a> before a snan day.</p>

    <h2 id="rules">What are the rules for bathing and etiquette?</h2>
    <p>The Authority has published these rules for bathing at the ghats. They are general safety guidance, not a notice specific to Kushavarta, but they apply to any ghat you use:</p>
    <ul>
      <li>Bathe only at officially listed ghats, within the marked area, and never in deep or fast-flowing water.</li>
      <li>Take your dip quickly and move on, so that others can bathe.</li>
      <li>Hold children's hands at all times near the water.</li>
      <li>Follow the instructions of the lifeguards, rescue teams and police. If a ghat is closed or the water is high, do not enter the river.</li>
      <li>Do not use soap, shampoo or detergent in the Godavari, and place flowers and offerings only at the designated places.</li>
      <li>Give way to akhada processions and do not cross their routes. Do not enter akhada camps without permission.</li>
    </ul>
    <p>We have found no published dress code, photography rule or entry fee for Kushavarta, so we state none. Check at the site.</p>

    <h2 id="snan-days">What changes on snan days?</h2>
    <p>Kushavarta is where the Shaiva akhadas, especially the Naga sadhus, take their Amrut Snan. The Authority's calendar places the third Amrut Snan at Kushavarta Tirth on %(d4)s %(c_d4)s, the day after the Vaishnava akhadas bathe at Ramtirth in Nashik. The calendar names no site for the first two snans on %(d1)s and %(d2)s.</p>
    <p>The Authority says that on an Amrut Snan day the akhadas go to the river in processions, in a set order, and bathe first; after them come millions of pilgrims. Roads near the ghats are restricted and pilgrims walk the last stretch. If you are elderly, unwell, pregnant or with small children, it advises avoiding the Amrut Snan days. For darshan at the Jyotirlinga it recommends a quieter day. See <a href="/kumbh-mela-2027/ramkund-or-trimbakeshwar-snan/">Ramkund or Trimbakeshwar</a> to compare the two bathing sites, and <a href="/kumbh-mela-2027/elderly-children-wheelchair-guide/">our guide for elderly pilgrims, children and wheelchair users</a>.</p>

    <h2 id="nearby">What else is near Kushavarta?</h2>
    <ul>
      <li><strong>Trimbakeshwar Jyotirlinga.</strong> One of the twelve jyotirlingas, where the linga lies in a hollow with three small mounds. See our <a href="/discover-nashik/trimbakeshwar/">Trimbakeshwar guide</a>.</li>
      <li><strong>Gangadwar on Brahmagiri.</strong> The Authority says the spring of the Godavari emerges halfway up the hill, reached by climbing about five hundred to seven hundred steps. It warns against climbing Brahmagiri at night, in the rain or alone.</li>
      <li><strong>The Brahmagiri pheri.</strong> On every Monday of Shravan, thousands of devotees walk around Brahmagiri. The circuit is several kilometres long, hilly and slippery in the monsoon.</li>
    </ul>

    <h2 id="help">Who do you call if something goes wrong?</h2>
    <p>Call 112 for emergencies and 108 for an ambulance. The Authority also lists 104 for health advice, 1098 for children and 181 for women %(c_help)s. Where to stay while you visit: <a href="/blog/hotels-near-trimbakeshwar/">hotels near Trimbakeshwar</a>. If you would like help planning your dates, use our <a href="/kumbh-mela-2027/plan-my-trip/">trip enquiry form</a>; it is an enquiry, not a booking.</p>
    """ % {"fig": fig, "facts": facts_t, "c_desc": chip("kumbh.kushavarta.description"), "c_park": chip("kumbh.parking.official"), "c_time": chip("kumbh.kushavarta.timings"),
           "c_d4": chip("kumbh.snan.3.trimbak"), "c_help": chip("safety.helplines.official"),
           "d1": kit.snan_date("kumbh.snan.1"), "d2": kit.snan_date("kumbh.snan.2"), "d4": kit.snan_date("kumbh.snan.3.trimbak")}


def place_ld():
    """TouristAttraction without geo, openingHours or isAccessibleForFree: none of those is verified."""
    return {"@type": "TouristAttraction", "@id": kit.SITE + PATH + "#place", "name": "Kushavarta Tirth (Kushavarta Kund), Trimbakeshwar",
            "description": "A square stone tank with ghats and a mandapa in Trimbakeshwar, regarded as the visible source of the Godavari and the bathing place of the Shaiva akhadas at the Nashik Simhastha.",
            "touristType": "Pilgrims", "address": {"@type": "PostalAddress", "addressLocality": "Trimbakeshwar", "addressRegion": "Maharashtra", "addressCountry": "IN"},
            "url": kit.SITE + PATH}


SPEC = {
    "path": PATH, "parent": ("Discover Nashik", "/discover-nashik/"), "label": "Trimbakeshwar",
    "title": "Kushavarta Kund, Trimbakeshwar: Guide for Pilgrims",
    "h1": "Kushavarta Kund, Trimbakeshwar: What It Is and How to Visit",
    "lede": "The sacred tank at Trimbakeshwar where the Shaiva akhadas bathe in the Kumbh Mela: meaning, location, rules and what changes on snan days.",
    "desc": "Kushavarta Kund at Trimbakeshwar: what it is, why it is sacred, where it is, bathing rules, and what changes on Kumbh snan days.",
    "quick": "Kushavarta Kund, officially Kushavarta Tirth, is a square stone tank close to the Trimbakeshwar temple, regarded as the visible source of the Godavari. The Shaiva akhadas bathe here at the Nashik Kumbh, and the third Amrut Snan is on 12 September 2027. Official visiting hours are not yet announced.",
    "hero": ("/img/discover/kushavarta-kund-hero.webp", "Illustration of a square stone temple tank with steps on all four sides, still green water and pilgrims at the water's edge, in early morning", "Illustration: a stylised tank, not a photograph of Kushavarta. A real photograph is still needed."),
    "body": body, "extra_ld": [place_ld],
    "faq": [
        ("What is Kushavarta Kund?", "A square stone tank with ghats and a mandapa at Trimbakeshwar, regarded as the visible source of the Godavari. The Authority's portal calls it Kushavarta Tirth."),
        ("Where is Kushavarta Kund?", "In Trimbakeshwar town, close to the Trimbakeshwar Jyotirlinga temple. No official coordinates or walking time are published, so we give none."),
        ("What are the timings of Kushavarta Kund?", "Not yet announced. We found no official visiting hours. Ask at the temple and check the live updates before a snan day."),
        ("Who bathes at Kushavarta in the Kumbh Mela?", "The Shaiva akhadas, especially the Naga sadhus, take the Amrut Snan here. The third Amrut Snan at Kushavarta is on 12 September 2027."),
        ("Can I bathe at Kushavarta on a snan day?", "The Authority advises that elderly, unwell and pregnant visitors and families with small children avoid Amrut Snan days. Anyone who bathes should use only officially listed ghats, stay within the marked area and follow the police and lifeguards."),
        ("What is near Kushavarta Kund?", "The Trimbakeshwar Jyotirlinga temple, and Gangadwar and Brahmagiri nearby. Gangadwar is reached by climbing roughly five hundred to seven hundred steps, per the Authority."),
    ],
    "sources": [
        ("Tank, ghats, mandapa, Parnerkar attribution, the Kusha-avarta story, Gangadwar and the Brahmagiri pheri", [kit.NTKMA_PARIKRAMA]),
        ("Kushavarta very close to the temple; Shaiva sadhus bathe there", [kit.NTKMA_TRIMBAK]),
        ("Which akhadas bathe where; roads restricted on snan days; bathing rules; helplines", [kit.NTKMA_FAQ]),
        ("Third Amrut Snan at Kushavarta Tirth on 12 September 2027", [kit.NTKMA_SNAN]),
        ("Park-and-ride and the walk to Kushavarta", [kit.NTKMA_PARKING]),
        ("Nashik CBS to Trimbakeshwar temple, 29–30 km (our measurement, 22 November 2026)", [("Google Maps: Nashik CBS to Trimbakeshwar Jyotirling Mandir", "https://www.google.com/maps/dir/?api=1&origin=Nashik+Central+Bus+Stand&destination=Trimbakeshwar+Jyotirling+Mandir&travelmode=driving")]),
    ],
    "related": [("/discover-nashik/trimbakeshwar/", "Trimbakeshwar Temple guide"), ("/kumbh-mela-2027/ramkund-or-trimbakeshwar-snan/", "Ramkund or Trimbakeshwar"),
                ("/blog/hotels-near-trimbakeshwar/", "Hotels near Trimbakeshwar"), ("/blog/naga-sadhus-kumbh-mela-nashik-2027/", "Naga sadhus at the Kumbh"), ("/blog/trimbakeshwar-to-nashik-distance-route/", "Nashik to Trimbakeshwar")],
    "dates_card": True,
}
