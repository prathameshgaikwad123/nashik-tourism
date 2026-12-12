"""/blog/muktidham-nashik-marble-temple-jyotirlingas/: Muktidham at Nashik Road. The builder is described as a local industrialist and the muralist is not named."""
from . import kit
from .b07 import CHECKED, REP, NV, DIST_POI, II_MUKTI

PATH = "/blog/muktidham-nashik-marble-temple-jyotirlingas/"


def body(fig):
    t = kit.table("Muktidham visiting information", ["Item", "What is known"], [
        ["Area", "Nashik Road, near the railway station (district site and Incredible India)"],
        ["Published hours", "6:00 am to 7:00 pm per Incredible India; reconfirm before you go"],
        ["Admission charge", "Not verified"],
        ["Photography", "Not verified; ask staff before taking pictures"],
        ["Accommodation", "Incredible India says there is a dharamshala for at least 200 pilgrims; booking method, tariff and availability are not verified"],
    ])
    return """
    %(fig)s
    <h2 id="why-visit">Why visit Muktidham?</h2>
    <p>Most pilgrims know Nashik through <a href="/discover-nashik/trimbakeshwar/">Trimbakeshwar</a> and <a href="/discover-nashik/panchavati/">Panchavati</a>. Muktidham is a different kind of stop: a modern white marble temple in the Nashik Road area. The district administration says it is built in white Makrana marble, which it says signifies holiness and peace %(rep)s. Incredible India calls it an imposing white marble building in Rajput style with carved exteriors, and says a local industrialist built it in 1971 %(rep)s. Next to the older dark-stone temples of the old city, it is an easy contrast to see.</p>

    <h2 id="replicas">Are these the original Jyotirlingas?</h2>
    <p>No. They are replicas. The district site says the twelve Jyotirlinga replicas were built to the dimensions of the original deities and were sanctified by sending them to their respective pilgrimage centres %(rep)s. Incredible India describes them the same way %(rep)s. Trimbakeshwar is itself one of the twelve, so visiting Muktidham should not be described as visiting all twelve original shrines; many pilgrims see it as a way to pay respects when travelling to each is not possible.</p>

    <h2 id="walls">Read the walls, not just the shrines</h2>
    <p>The district page says the eighteen chapters of the Gita are inscribed on the walls %(rep)s. Incredible India adds that the complex has shrines to several deities, including a Krishna temple whose walls carry murals of Krishna&rsquo;s life and scenes from the Mahabharata %(rep)s. If you want to read rather than rush, plan a quieter hour. Access to individual rooms and photography may vary.</p>

    <h2 id="visiting">Visiting information</h2>
    %(t)s
    <p>We give no suggested visit length: none of the sources states one, and our <a href="/blog/nashik-2-day-itinerary/">two-day itinerary</a> slot is an editorial plan, not a measured time %(nv)s.</p>

    <h2 id="train">Making the most of a railway arrival</h2>
    <p>Because Muktidham is near Nashik Road station, it can fit a long wait between trains, but check opening times first. Arrange luggage storage separately and do not assume the temple provides lockers %(nv)s. Ask your driver for the temple by name rather than a generic destination, and allow a margin if you have a return train. For the onward journey, see <a href="/transport/nashik-road-station-to-trimbakeshwar/">Nashik Road station to Trimbakeshwar</a>. Visitors with limited mobility should confirm entrance steps and seating beforehand.</p>
    <p>Muktidham is in Nashik Road, a different area from the old-city ghats; plan a separate transfer if you are combining it with <a href="/blog/ramkund-ghat-nashik-guide/">Ramkund</a>.</p>
    """ % {"fig": fig, "t": t, "rep": REP, "nv": NV}


SPEC = {
    "path": PATH, "parent": ("Guides", "/blog/"), "label": "Muktidham", "published": CHECKED,
    "title": "Muktidham Nashik: Jyotirlinga Replicas and Visitor Guide",
    "h1": "Muktidham Nashik: The White Marble Temple with 12 Jyotirlinga Replicas",
    "lede": "A modern marble temple at Nashik Road: what its replicas are, what is inscribed on its walls, and what to check before you go.",
    "desc": "Muktidham near Nashik Road station: its white marble architecture, the twelve Jyotirlinga replicas, Gita inscriptions and what to check before visiting.",
    "quick": "Muktidham is a white marble temple in the Nashik Road area. The district administration describes replicas of the twelve Jyotirlingas and Gita inscriptions, and Incredible India dates it to 1971 and lists 6 am to 7 pm. The replicas are not the original shrines. Confirm the current schedule locally.",
    "hero": ("/img/blog/muktidham-nashik-marble-temple-jyotirlingas-hero.webp",
             "AI-generated image of a white marble temple with a central spire, smaller shrines and a polished courtyard at sunset.",
             "Illustration: AI-generated image, not a photograph of Muktidham."),
    "body": body,
    "faq": [
        ("How old is Muktidham?", "Incredible India gives 1971 as the year it was built by a local industrialist. It is a modern temple, unlike many medieval Nashik shrines."),
        ("Are the Jyotirlingas at Muktidham original?", "No. They are replicas, described as built to the dimensions of the originals and sanctified by sending them to their pilgrimage centres."),
        ("Is Muktidham near Panchavati?", "No. It is in Nashik Road, near the railway station, a different area from the old-city ghats, so plan a separate transfer."),
        ("What are the Muktidham timings?", "Incredible India lists 6 am to 7 pm. We have not confirmed this, so check on the day."),
        ("Is photography allowed inside Muktidham?", "We have not verified a photography policy. Ask the temple staff before taking pictures."),
        ("Can I stay at Muktidham?", "Incredible India mentions a dharamshala for at least 200 pilgrims. We have not verified booking, tariff or availability."),
    ],
    "sources": [("Marble, location, replicas and the Gita inscriptions", [DIST_POI]),
                ("The year built, Rajput-style description, listed hours, murals and dharamshala", [II_MUKTI])],
    "related": [("/blog/nashik-2-day-itinerary/", "Nashik in two days"), ("/blog/ramkund-ghat-nashik-guide/", "Ramkund guide"),
                ("/transport/nashik-road-station-to-trimbakeshwar/", "Nashik Road station to Trimbakeshwar"), ("/discover-nashik/trimbakeshwar/", "Trimbakeshwar Temple")],
}
