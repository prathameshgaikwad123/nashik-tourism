"""/blog/kalaram-temple-satyagraha-nashik-1930/: the 1930 temple-entry movement, using the Museums of India record and the district's temple page.

The BAWS letters cited in the draft would not load, and the one account of an April 1930 clash we found rests on a single source, so neither is relied on.
"""
from . import kit
from .b02 import CHECKED, REP, NV, MUSEUMS, DIST_KALARAM

PATH = "/blog/kalaram-temple-satyagraha-nashik-1930/"


def body(fig):
    tl = kit.table("The Kalaram Mandir Satyagraha: what the Museums of India record says", ["When", "What the record says", "Status"], [
        ["3 March 1930", "Dr B. R. Ambedkar started the satyagraha at Kalaram Mandir, Nashik", REP],
        ["3 March 1930", "The first group of satyagrahis had 125 men and 25 women", REP],
        ["1930 to 1935", "The satyagraha was carried on under Ambedkar&rsquo;s guidance by local leaders, among them Amrutrao Rankhambe and Anantrao Gadre, &ldquo;until 1935&rdquo;", REP],
    ])
    return """
    %(fig)s
    <h2 id="what-was-the-satyagraha">What was the Kalaram Temple Satyagraha?</h2>
    <p>The Museums of India repository, in a record from the Dr Babasaheb Ambedkar Museum &amp; Memorial in Pune, says Dr B. R. Ambedkar started a satyagraha at Kalaram Mandir in Nashik on 3 March 1930 so that the &ldquo;depressed class&rdquo; should get the right to equality and humanity and enjoy the same privileges as other people %(rep)s. &ldquo;Depressed classes&rdquo; was the term of the time; today these communities are generally called Dalit. The movement was a public claim for equal dignity: it challenged the idea that caste could decide who may enter a place of worship.</p>
    %(tl)s
    <p>This is one catalogue record, and the sources for a movement like this do not all agree on every date or sequence. We follow the record and have not reconciled it with every other account. A short page cannot replace a historian: for Ambedkar&rsquo;s own account, read his collected <em>Writings and Speeches</em>, which we did not cite page by page because the digital copies would not open for us.</p>

    <h2 id="who-sustained-it">Who kept the campaign going?</h2>
    <p>The same record credits local leaders &mdash; the record names Amrutrao Rankhambe and Anantrao Gadre, among others &mdash; with carrying the satyagraha forward until 1935, and says the first group included women as well as men %(rep)s. That detail matters. A movement is often remembered through its best-known leader, but it lasts because people organise meetings, keep in contact and return day after day.</p>

    <h2 id="what-we-leave-out">What this page does not claim</h2>
    <p>We do not say the campaign opened the temple on its first day, or give a date for later access: the record says only that the satyagraha continued until 1935. We also leave out a reported clash during a chariot procession in April 1930, because we found it in only one source and could not check it %(nv)s. If you want a full chronology, use specialist historical work.</p>

    <h2 id="the-temple-today">Kalaram Mandir today</h2>
    <p>The district describes Kalaram Mandir as being in the Panchavati area, about 3 km from the Central Bus Stand, and says it is supposed to stand where Lord Ram lived during his exile. It says the temple was built in 1782 by Sardar Rangrao Odhekar on the site of an older wooden temple, and that its standing images of Ram, Sita and Lakshman are of black stone and about two feet high %(rep)s. The Ram Navami festival is celebrated there in Chaitra. For the annual chariot processions from the temple, see our <a href="/blog/nashik-ram-rath-yatra-2027-guide/">Ram Rath Yatra guide</a>; for the area, see our <a href="/discover-nashik/panchavati/">Panchavati guide</a>.</p>
    <p>It is a living place of worship. Follow the temple&rsquo;s current instructions on entry, footwear and photography; we publish no timings. If you want to reflect on its place in social history, read the record first, then visit without interrupting worship. Do not present a photograph of the modern temple as a picture of the 1930 protest.</p>
    """ % {"fig": fig, "tl": tl, "rep": REP, "nv": NV}


SPEC = {
    "path": PATH, "parent": ("Guides", "/blog/"), "label": "History", "published": CHECKED,
    "title": "Kalaram Temple Satyagraha, Nashik: The 1930 Movement",
    "h1": "Kalaram Temple Satyagraha: Why Nashik Is a Landmark in India's Equality Movement",
    "lede": "What the Museums of India record says about the 1930 temple-entry satyagraha at Kalaram Mandir, who carried it on, and what this page does not claim.",
    "desc": "Kalaram Temple Satyagraha in Nashik: Dr Ambedkar's 3 March 1930 temple-entry movement, the local leaders named, and what the sources do not settle.",
    "quick": "The Kalaram Temple Satyagraha was a temple-entry movement that Dr B. R. Ambedkar started at Kalaram Mandir in Nashik on 3 March 1930, per a Museums of India record. The first group had 125 men and 25 women, and local leaders carried it on until 1935. We do not claim it opened the temple at once.",
    "hero": ("/img/blog/kalaram-temple-satyagraha-nashik-1930-hero.webp",
             "Illustration of a dark stone Hindu temple with domed and spired roofs, a pillared porch and steps, under green trees and a blue sky with a cloister behind.",
             "Illustration: AI-generated artwork inspired by dark-stone temple architecture, not a photograph of Kalaram Mandir and not a picture of the 1930 events. It was enlarged from a smaller original."),
    "body": body,
    "faq": [
        ("When did the Kalaram Temple Satyagraha begin?", "The Museums of India record says Dr Ambedkar started it on 3 March 1930. Other accounts may describe preparatory stages or a different first day, and we have not reconciled them."),
        ("Who led the Kalaram Temple Satyagraha?", "The record says Dr B. R. Ambedkar started it, and that local leaders including Amrutrao Rankhambe and Anantrao Gadre carried it on under his guidance until 1935."),
        ("Where is Kalaram Temple?", "In the Panchavati area of Nashik, about 3 km from the Central Bus Stand according to the district administration."),
        ("Why is the satyagraha historically important?", "It was a public claim by Dalit communities to equal dignity and the right to enter a place of worship, and it made that claim part of a wider national argument about caste."),
        ("Did the satyagraha open the temple immediately?", "We found no source saying so. The record says only that the movement continued until 1935; for what followed, consult specialist historical work."),
        ("Can I visit Kalaram Temple, and what are the timings?", "It is a living place of worship and open to devotees, but we publish no timings. Follow the temple's current instructions on the day."),
    ],
    "sources": [
        ("3 March 1930; the first group of 125 men and 25 women; the local leaders it names; the movement continuing until 1935", [MUSEUMS]),
        ("The temple's location in Panchavati, its 1782 construction by Sardar Rangrao Odhekar, the black-stone images and the Ram Navami festival", [DIST_KALARAM]),
    ],
    "related": [("/blog/nashik-ram-rath-yatra-2027-guide/", "Ram Rath Yatra guide"), ("/discover-nashik/panchavati/", "Panchavati and Ramkund"),
                ("/blog/nashik-2-day-itinerary/", "Nashik in two days"), ("/blog/is-nashik-worth-visiting/", "Is Nashik worth visiting?")],
}
