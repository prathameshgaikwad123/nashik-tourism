"""/blog/someshwar-dudhsagar-waterfall-nashik/: Someshwar (Dudhsagar) waterfall. The Incredible India itinerary page was unreadable, so only the district's 8 km figure is used."""
from . import kit
from .b06 import CHECKED, REP, NV, DIST_PLACES, DIST_POI, TOI_MONSOON

PATH = "/blog/someshwar-dudhsagar-waterfall-nashik/"


def body(fig):
    t = kit.table("Someshwar waterfall at a glance", ["Detail", "What we found"], [
        ["Where", "Close to Someshwar Temple on the Godavari, on the way to Gangapur dam"],
        ["Distance", "About 8 km from Nashik (district page); the temple is also given as 8 km from the Central Bus Stand"],
        ["Size", "A cascade about 10 m wide, as the district page describes it"],
        ["Fee, hours, parking, current access", "Check before you go"],
        ["Swimming or crossing rocks in the flow", "Our advice: do not"],
    ])
    return """
    %(fig)s
    <h2 id="names">Two waterfalls with the same name</h2>
    <p><em>Dudhsagar</em> means &ldquo;sea of milk&rdquo;, for white foaming water. The Nashik district page lists Dudhsagar Waterfall as a popular picnic spot near Someshwar Temple, 8 km from Nashik, and describes a roughly 10 m stretch of creamy white cascade with carved steps in the rock that make the top easy to reach %(rep)s. It is not the better-known Dudhsagar on the Goa&ndash;Karnataka border. Search for &ldquo;Someshwar Waterfall Nashik&rdquo; when arranging a ride or using a map.</p>

    <h2 id="temple">The temple next door</h2>
    <p>The district&rsquo;s places-of-interest page describes Shri Someshwar Temple, a Shiva and Hanuman temple on the Godavari bank on the way to <a href="/blog/gangapur-dam-nashik-boating-sunset/">Gangapur dam</a>, 8 km from the Central Bus Stand, in a green area that has often been used for film shoots %(rep)s. If you visit the temple, follow its footwear and photography rules and allow extra time for worship. For other riverside stops see our <a href="/blog/ramkund-ghat-nashik-guide/">Ramkund guide</a>.</p>

    <h2 id="when">When should you go, and when should you not?</h2>
    <p>The falls are most striking when the river is full, and that is also when the risk is highest. A Times of India report from July 2024 says the Nashik civic chief appealed to people to be cautious at the Someshwar waterfalls, Ramkund and Ram Setu areas, the riverbank and Takli during the monsoon, and that the Nashik Municipal Corporation warned against visiting waterbodies when the Godavari is in spate %(rep)s. That is a 2024 warning, not a current notice. A dry-season visit gives a calmer outing but less water over the rocks, and the upstream catchment can receive rain when the city is dry. Check district and municipal notices before a rainy-season visit.</p>

    <h2 id="plan">Practical planning</h2>
    %(t)s
    <p>The district&rsquo;s places-of-interest page says tourists can swim and boat in the river at Someshwar; given monsoon flows and dam releases, we advise against entering the water or the channels below the falls, and we have verified no designated swimming facility %(nv)s. Plan a short visit, agree the exact drop-off and return pickup with your driver, and check current local bus or taxi options.</p>

    <h2 id="safety">River safety comes first</h2>
    <p>Stay behind barriers and well back from wet edges, fast water and downstream channels. Never stand on rocks surrounded by flowing water, even for a photograph, and keep children beside an adult. If the authorities close the area, choose another outing. In an emergency alert local responders; do not enter fast water to attempt an untrained rescue. For other days out see <a href="/blog/is-nashik-worth-visiting/">is Nashik worth visiting?</a> and the <a href="/blog/nashik-2-day-itinerary/">two-day itinerary</a>.</p>
    """ % {"fig": fig, "t": t, "rep": REP, "nv": NV}


SPEC = {
    "path": PATH, "parent": ("Guides", "/blog/"), "label": "Nature", "published": CHECKED,
    "title": "Someshwar Waterfall Nashik (Dudhsagar): Visit Safely",
    "h1": "Someshwar Waterfall in Nashik: How to Visit Dudhsagar Safely",
    "lede": "Nashik's own Dudhsagar, 8 km from the city beside Someshwar Temple: what the district says, and why monsoon visits need extra caution.",
    "desc": "Someshwar (Dudhsagar) Waterfall in Nashik is about 8 km from the city near Someshwar Temple. Not the Goa falls. River safety and what is unverified.",
    "quick": "Someshwar Waterfall, also called Dudhsagar, is a picnic spot beside Someshwar Temple on the Godavari, about 8 km from Nashik according to the district page. It is not Goa's Dudhsagar. Fees, hours and current access are not verified. In the monsoon the river can be dangerous, so watch only from permitted, safe areas.",
    "hero": ("/img/blog/someshwar-dudhsagar-waterfall-nashik-hero.webp",
             "AI-generated image of a broad low river cascade over dark basalt rocks surrounded by green trees at sunset.",
             "Illustration: AI-generated image, not a photograph and not an exact depiction of the Someshwar waterfall or its surroundings."),
    "body": body,
    "faq": [
        ("Is Someshwar Waterfall the same as Dudhsagar Falls in Goa?", "No. The Nashik district page uses the name Dudhsagar for its own cascade, which is a different place from the Goa-Karnataka falls."),
        ("How far is it from Nashik?", "The district page says about 8 km from Nashik, close to Someshwar Temple. That is an estimate, not a live route."),
        ("Can I swim there?", "The district page mentions swimming and boating, but we advise against entering the waterfall or river channels, and we found no safe designated facility."),
        ("When is the best time to visit?", "The falls are fuller in the monsoon, when the river is also most dangerous. Check municipal notices first."),
        ("Is there an entry fee?", "We could not verify any fee, hours or parking arrangement."),
        ("Is it worth a visit outside the monsoon?", "It can be a short local outing if access is permitted, but the amount of water varies."),
    ],
    "sources": [
        ("The waterfall's location near Someshwar Temple, 8 km from Nashik, its 10 m cascade and carved steps", [DIST_PLACES]),
        ("Someshwar Temple, its distance from the Central Bus Stand, and the mention of swimming and boating", [DIST_POI]),
        ("The July 2024 monsoon caution (a historical warning, not a current notice)", [TOI_MONSOON]),
    ],
    "related": [("/blog/ramkund-ghat-nashik-guide/", "Ramkund ghat guide"), ("/blog/is-nashik-worth-visiting/", "Is Nashik worth visiting?"),
                ("/blog/nashik-2-day-itinerary/", "Nashik in two days"), ("/blog/best-time-to-visit-nashik/", "Best time to visit Nashik")],
}
