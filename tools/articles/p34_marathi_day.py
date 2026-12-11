"""/blog/marathi-bhasha-gaurav-din-nashik-kusumagraj/: Marathi Bhasha Gaurav Din and Kusumagraj. The date is the birth anniversary; no 2027 Nashik programme is stated."""
from . import kit
from .b04 import CHECKED, REP, NV, DIST_HIST, DIST_PROM, LOKBHAVAN, KUSUM_HOME, KUSUM_UP

PATH = "/blog/marathi-bhasha-gaurav-din-nashik-kusumagraj/"


def body(fig):
    plan = kit.table("Ways to take part (ideas, not announced events)", ["Possible activity", "What to confirm"], [
        ["A poetry or literary reading", "Organiser, date, language and whether the public can enter"],
        ["A visit to the Kusumagraj Pratishthan library or memorial", "Visitor policy and opening hours"],
        ["A cultural programme", "Venue, access and any ticket requirement"],
        ["A bookshop visit", "Whether Marathi editions or translations are in stock"],
        ["A community event", "Whether guests are welcome and registration is needed"],
    ])
    return """
    %(fig)s
    <h2 id="why-27-feb">Why is Marathi Bhasha Gaurav Din on 27 February?</h2>
    <p>The Maharashtra Lok Bhavan&rsquo;s report on the 2025 programme says that the birth anniversary of Jnanpith awardee writer and poet V. V. Shirwadkar, &ldquo;Kusumagraj&rdquo;, is celebrated as Marathi Bhasha Gaurav Din; that year&rsquo;s event at Raj Bhavan Mumbai was a recital of Marathi prose and poetry and singing %(rep)s. The Nashik district page gives his dates as 27 February 1912 to 10 March 1999, which makes 27 February 2027 the 115th anniversary of his birth %(rep)s. In 2027 the date falls on a Saturday. The Marathi name is मराठी भाषा गौरव दिन. That 2025 programme is an example of how the day is marked, not a schedule for 2027.</p>

    <h2 id="kusumagraj">What is Kusumagraj&rsquo;s link with Nashik?</h2>
    <p>The district&rsquo;s history page names V. V. Shirwadkar among Nashik&rsquo;s &ldquo;towering personalities&rdquo;, and its prominent-personalities page describes him as a poet, playwright, novelist and short-story writer whose collection <em>Vishakha</em> (1942) inspired a generation in the freedom movement. It lists the 1974 Sahitya Akademi Award for his play <em>Natsamrat</em>, the Padma Bhushan (1991) and the Jnanpith Award (1987) %(rep)s. The Kusumagraj Pratishthan, a Nashik institution, describes memorial activities in Marathi on its website: a library with more than 16,000 books and 2,524 members (undated figures), a children&rsquo;s section, art and music classes, a study room and regular poetry and cultural events %(rep)s. Those are the Pratishthan&rsquo;s own descriptions, not visits we have made.</p>

    <h2 id="experience">How can you take part in Nashik?</h2>
    %(plan)s
    <p>We found no confirmed public programme, venue or ticket arrangement in Nashik for 27 February 2027 %(nv)s. Check the Pratishthan and local organisers in the weeks before. We could not read a 2025 press report that mentioned a proposed annual Kusumagraj festival, so we do not rely on it; a past announcement would not confirm a 2027 event anyway.</p>

    <h2 id="non-marathi">If you do not speak Marathi</h2>
    <p>You can still take part respectfully. Ask whether a bookshop has English or Hindi translations, whether an event welcomes non-Marathi speakers, and whether a reading includes an introduction; do not assume translation is available. You do not need to wait for February to take an interest in Kusumagraj. This is a literary observance, not a performance listing; for plays, see our <a href="/blog/marathi-theatre-nashik-kalidas-kalamandir/">Marathi theatre guide</a>, and for other events see the <a href="/events/">events calendar</a> and <a href="/blog/nashik-2-day-itinerary/">two-day itinerary</a>.</p>
    """ % {"fig": fig, "plan": plan, "rep": REP, "nv": NV}


SPEC = {
    "path": PATH, "parent": ("Guides", "/blog/"), "label": "Events", "published": CHECKED,
    "title": "Marathi Bhasha Gaurav Din 2027 in Nashik: Kusumagraj",
    "h1": "Marathi Bhasha Gaurav Din 2027 in Nashik: Celebrating Kusumagraj's Legacy",
    "lede": "Why 27 February is Marathi Language Pride Day, Kusumagraj's Nashik connection, and what is not yet announced for 2027.",
    "desc": "Marathi Bhasha Gaurav Din on 27 February 2027: the Kusumagraj link, his Nashik connection and what visitors should confirm. No 2027 programme is announced.",
    "quick": "Marathi Bhasha Gaurav Din is marked on 27 February, the birth anniversary of the poet V. V. Shirwadkar, known as Kusumagraj, born in 1912. In 2027 it falls on a Saturday. Nashik's Kusumagraj Pratishthan runs a library and cultural activities, but we found no confirmed Nashik programme for 2027.",
    "hero": ("/img/blog/marathi-bhasha-gaurav-din-nashik-kusumagraj-hero.webp",
             "AI-generated image of a literary gathering with a garlanded portrait, a speaker at a lectern, an audience, books and a lamp, with a river ghat and temples behind.",
             "Illustration: AI-generated image, not a photograph and not a depiction of any real person, portrait, venue or event."),
    "body": body,
    "faq": [
        ("When is Marathi Bhasha Gaurav Din in 2027?", "27 February 2027, a Saturday. That is the annual observance date, not proof of a specific Nashik event."),
        ("Why is it on 27 February?", "It is the birth anniversary of the writer V. V. Shirwadkar, known as Kusumagraj, according to the Maharashtra Lok Bhavan."),
        ("Is there a confirmed Kusumagraj programme in Nashik for 2027?", "Not in the sources we read. Ask the Pratishthan and local organisers."),
        ("Can anyone visit the Kusumagraj Pratishthan?", "Its website describes a library and activities. Confirm visitor and membership rules directly."),
        ("Do I need to speak Marathi?", "Not necessarily, but do not assume translation is offered. Ask the organisers."),
        ("Is it the same as a Marathi play?", "No. The language day is a named annual observance, while theatre performances run through the year."),
    ],
    "sources": [
        ("The 27 February observance, Kusumagraj as a Jnanpith awardee, and the 2025 programme", [LOKBHAVAN]),
        ("Shirwadkar's life dates, works and awards; the Nashik link", [DIST_PROM, DIST_HIST]),
        ("The Pratishthan's website and activities", [KUSUM_HOME, KUSUM_UP]),
    ],
    "related": [("/blog/marathi-theatre-nashik-kalidas-kalamandir/", "Marathi theatre in Nashik"), ("/events/", "Events calendar"),
                ("/blog/nashik-2-day-itinerary/", "Nashik in two days"), ("/blog/best-time-to-visit-nashik/", "Best time to visit Nashik")],
}
