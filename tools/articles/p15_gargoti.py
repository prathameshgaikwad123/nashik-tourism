"""/blog/gargoti-museum-sinnar-family-guide/: a visit guide to the Gargoti mineral museum at Sinnar, with the operator's fee and hours and the source that differs."""
from . import kit
from .b02 import CHECKED, REP, NV, DIS, GARGOTI_OP, II_GARGOTI, DIST_IMPORTANT

PATH = "/blog/gargoti-museum-sinnar-family-guide/"


def body(fig):
    facts = kit.table("Gargoti Museum: visitor details as listed on 11 December 2026", ["Detail", "What the listing says", "Status"], [
        ["Where", "Malegaon industrial area, Sinnar, about 28 km from Nashik city (district administration)", REP],
        ["Admission", "INR 200 per person (operator)", REP],
        ["Children", "Under 5 free; adult supervision and proof of age required (operator)", REP],
        ["Opening hours", "9.00 am to 6.00 pm (operator); 10.00 am to 10.00 pm (Incredible India)", DIS],
        ["Phone", "+91 9890655592, as listed by the operator", REP],
        ["Facilities, photography, accessibility", "We found no published information", NV],
    ])
    return """
    %(fig)s
    <h2 id="what-is-gargoti-museum">What is the Gargoti Museum?</h2>
    <p>Gargoti is a mineral museum at Sinnar, in Nashik district. The district administration describes it as an award-winning museum known for a large collection of zeolites, with exhibits including cut stones, apophyllite, calcite crystals, aquamarine and cavansite, shown in two galleries: Minerals from the Deccan Plateau on the first floor and the Prestige Gallery on the ground floor, with a souvenir shop attached %(rep)s. The operator says it holds more than 10,000 specimens of crystals, minerals, gems, fossils and handicrafts, with the Prestige Gallery showing mineral and gem specimens from around the world and the Deccan Gallery focused on India&rsquo;s geological range %(rep)s. Incredible India says the name comes from a Marathi word for pebbles %(rep)s.</p>

    <h2 id="visitor-details">Tickets, timings and other practical details</h2>
    %(facts)s
    <p>The two sources give different opening hours, so we do not choose between them. The operator&rsquo;s own page is the better starting point, but a published listing is not a promise that the museum is open on your day: call to confirm closures, school-group rules and any change in fees.</p>

    <h2 id="getting-there">How far is it, and what else is nearby?</h2>
    <p>The district gives about 28 km from Nashik city %(rep)s. We publish no journey time, because it depends on your start point and traffic. The museum is in Sinnar, not in the city, so plan a half-day. Sinnar is also where Gondeshwar Temple stands; see our <a href="/blog/heritage-day-trips-near-nashik/">heritage day trips</a> for how the two can be combined.</p>

    <h2 id="for-children">How can children get more from a visit?</h2>
    <ul>
      <li><strong>Crystals versus fossils.</strong> A mineral is a natural substance with a characteristic composition and structure; a fossil preserves evidence of past life. Ask children to find one of each and say how they differ.</li>
      <li><strong>Look before you read.</strong> Pick two specimens and describe the colour, the flat faces and the repeating patterns, then read the label to see what you missed.</li>
      <li><strong>Read the origin.</strong> The museum shows both Indian and foreign material, so check each label instead of assuming a specimen came from Nashik.</li>
    </ul>
    <p>Do not touch specimens unless the museum says you may. If you buy from the souvenir shop, treat it as separate from the exhibits and ask how a stone has been identified. We could not confirm photography rules, toilets, wheelchair access or whether food may be brought in %(nv)s, so ask before you go.</p>
    """ % {"fig": fig, "facts": facts, "rep": REP, "nv": NV}


SPEC = {
    "path": PATH, "parent": ("Guides", "/blog/"), "label": "Family travel", "published": CHECKED,
    "title": "Gargoti Museum Sinnar: Tickets, Timings & Family Guide",
    "h1": "Gargoti Museum Near Nashik: A Family Guide to Crystals, Minerals and Fossils",
    "lede": "The Sinnar mineral museum: the operator's listed fee and hours, where sources differ on opening times, and how to make the visit useful for children.",
    "desc": "Gargoti Museum in Sinnar: the operator's listed INR 200 ticket, hours that differ between sources, distance from Nashik and a family visit plan.",
    "quick": "Gargoti Museum is a mineral, crystal and fossil museum at Sinnar, about 28 km from Nashik city. Its own website lists admission at INR 200 per person, under-fives free, and hours of 9 am to 6 pm; Incredible India lists 10 am to 10 pm. Sources differ, so call the museum before you travel.",
    "hero": ("/img/blog/gargoti-museum-sinnar-family-guide-hero.webp",
             "Illustration of two children looking with delight into a museum display case at a large purple amethyst cluster, clear quartz and golden crystals, with more specimens on glass shelves behind.",
             "Illustration: AI-generated artwork of a mineral display, not a photograph of the Gargoti Museum or of real children. It was enlarged from a smaller original."),
    "body": body,
    "faq": [
        ("What is the Gargoti Museum ticket price?", "The operator's website lists INR 200 per person, and free entry for children under five with proof of age and adult supervision, as read on 11 December 2026. Reconfirm before you visit."),
        ("What are the Gargoti Museum timings?", "Sources differ. The operator lists 9 am to 6 pm; Incredible India lists 10 am to 10 pm. Call the museum rather than rely on either."),
        ("Where is the Gargoti Museum?", "In the Malegaon industrial area of Sinnar, about 28 km from Nashik city per the district administration. It is not in central Nashik."),
        ("Is the Gargoti Museum good for children?", "It can be, especially for children who like rocks, crystals or fossils. The operator requires adult supervision for young visitors. We could not confirm facilities, so check before you go."),
        ("How long should I allow for the visit?", "We found no official visit time. Allow generously, and add travel from Nashik; a short focused visit is better than reading every label with a tired child."),
        ("Is Gargoti worth visiting if I am only in Nashik for a short time?", "It suits a science or family interest, but it is a 28 km trip each way. For a first visit to Nashik, the temples and ghats come first; see our two-day itinerary."),
    ],
    "sources": [
        ("INR 200 admission; under-fives free; 9 am to 6 pm; phone number; more than 10,000 specimens; the Prestige and Deccan galleries", [GARGOTI_OP]),
        ("10 am to 10 pm opening hours; the name from a Marathi word for pebbles", [II_GARGOTI]),
        ("Location in the Malegaon industrial area of Sinnar, about 28 km from Nashik; zeolite collection; two galleries; souvenir shop", [DIST_IMPORTANT]),
    ],
    "related": [("/blog/heritage-day-trips-near-nashik/", "Heritage day trips near Nashik"), ("/blog/nashik-2-day-itinerary/", "Nashik in two days"),
                ("/blog/nashik-airport-to-city-transport/", "Nashik airport to the city"), ("/discover-nashik/", "Discover Nashik")],
}
