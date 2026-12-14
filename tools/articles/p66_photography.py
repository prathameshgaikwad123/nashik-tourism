"""/blog/nashik-photography-locations-guide/: a photography planning guide. Read on 14 Dec 2026: the Archaeological Survey of India FAQ (photographs of protected monuments allowed; stands, extra lights and filming need permission) and, earlier in the project, the Nashik district and Maharashtra Tourism pages. Light advice is editorial, not a site survey, and is labelled so. No location is given an access claim beyond what our own guides already state."""
from . import kit
from .b09 import CHECKED, REP, NV, DIS, ASI_FAQ
from .b08 import DIST_POI, MT_NASHIK

PATH = "/blog/nashik-photography-locations-guide/"


def body(fig):
    t = kit.table("Eight subjects for a Nashik photo walk", ["Location or area", "What to photograph", "Light, access and what to do"], [
        ["Panchavati and Ramkund", "Stone steps, river reflections, architectural detail", "Early daylight; do not interrupt rituals"],
        ["Pandavleni Caves", "Rock-cut facades and shadow patterns", "Soft morning light; check notices on equipment"],
        ["Old Nashik market streets", "Textiles, shopfronts and food details", "Ask before close portraits"],
        ["Gondeshwar Temple, Sinnar", "Sculpture and shrine composition", "Side light; stay on permitted paths"],
        ["Vineyard estates", "Repeating vine rows and rural scenery", "Late afternoon, with the estate&rsquo;s approval"],
        ["Gangapur reservoir area", "Water and changing skies", "Public viewpoints only, and check access first"],
        ["Nandur Madhmeshwar", "Wetland scenery and birds", "Early daylight where the forest authorities allow"],
        ["Igatpuri countryside", "Layered hills, clouds, rural textures", "Safe, legal stops only; skip rain-alert travel"],
    ])
    return """
    %(fig)s
    <h2 id="eight">Eight subjects for a Nashik photo walk</h2>
    <p>The district and state tourism pages list riverside temples, caves and vineyards among Nashik&rsquo;s places of interest %(rep)s, and our own guides cover the rest of the list below. The light advice is editorial photography guidance, not a measured sun-path survey, and we have not tested each spot. Pick one subject and a time of day, then check that access and photography are allowed before you go.</p>
    %(t)s
    <p>Each place has its own guide: <a href="/discover-nashik/panchavati/">Panchavati</a> and <a href="/blog/ramkund-ghat-nashik-guide/">Ramkund</a>, <a href="/discover-nashik/pandavleni-caves/">Pandavleni</a>, <a href="/blog/gondeshwar-temple-sinnar-panchayatana-architecture/">Gondeshwar</a>, <a href="/discover-nashik/sula-vineyards/">Sula</a>, <a href="/blog/gangapur-dam-nashik-boating-sunset/">Gangapur Dam</a>, <a href="/blog/nandur-madhmeshwar-bird-sanctuary-guide/">Nandur Madhmeshwar</a> and <a href="/discover-nashik/igatpuri/">Igatpuri</a>. Check each one&rsquo;s access status first.</p>

    <h2 id="brief">A simple brief for each stop</h2>
    <p>For heritage, take one wide frame that shows the setting, one medium frame of how the structures relate, and one detail. Side light brings out carving. In busy markets, shoot patterns and textures instead of strangers at close range. For landscapes, foreground vegetation and a distant ridge give depth, but never step off a permitted path to improve a frame. A phone is enough for most of this; keep highlights under control and clean the lens. A moderate wide-angle and a standard zoom cover most heritage scenes, and a longer lens lets you watch birds without approaching them. Do not disturb wildlife for a pose.</p>

    <h2 id="rules">Photography rules and respect</h2>
    <p>The Archaeological Survey of India&rsquo;s FAQ says one can photograph any protected monument, but cannot bring a camera stand, extra lights or similar equipment without written permission from an archaeological officer %(rep)s. It adds that filming at protected monuments needs a licence, with some exceptions for non-commercial video from the outside, and that the licence conditions include not obstructing visitors %(rep)s. Local signs and site rules still apply. Religious spaces can be stricter, especially inside a sanctum, so ask staff before photographing a ceremony, and do not photograph mourners or private rituals.</p>
    <p>Do not assume that paid shoots, staged portraits, tripods, lights or drones are allowed. Confirm the site&rsquo;s rules and any aviation requirements first, and do not fly near crowds, airports or sensitive sites without legal permission. Never block a public passage for a shot.</p>

    <h2 id="plan">A half-day plan</h2>
    <p>Pick one compact heritage area for the morning, take a break, and add a second place only if you have arranged it. A long list creates pressure to rush or stop at unsafe roadsides. When you edit, keep documentary pictures truthful: do not add landmarks, change a monument&rsquo;s shape or pass generated images off as photographs. In rain, prefer indoor subjects with permission, and avoid waterfall edges, steep forts and unsafe roads; see <a href="/blog/dugarwadi-waterfall-nashik-access-safety/">Dugarwadi</a> and <a href="/blog/harihar-fort-nashik-trek-safety/">Harihar</a> for places that were closed in 2026.</p>
    """ % {"fig": fig, "t": t, "rep": REP, "nv": NV, "dis": DIS}


SPEC = {
    "path": PATH, "parent": ("Guides", "/blog/"), "label": "Photography locations", "published": CHECKED,
    "title": "Nashik Photography Locations: 8 Ideas and Rules",
    "h1": "Nashik Photography Locations: Eight Ideas for Heritage, Street and Landscape",
    "lede": "Eight places to photograph in and around Nashik, simple composition tips, and what the ASI says about cameras at protected monuments.",
    "desc": "Nashik photography locations: eight heritage, market and landscape ideas, light tips and what the ASI says about photography at protected monuments.",
    "quick": "Nashik offers riverside heritage, rock-cut caves, old markets, vineyards and countryside for photography. The ASI says photographs of protected monuments are allowed, but stands, extra lights and filming need permission. Pick one subject and a time of day, and confirm access and rules before you go.",
    "hero": ("/img/blog/nashik-photography-locations-guide-hero.webp",
             "AI-generated image of a photographer at a river ghat with an ancient temple at sunrise.",
             "Illustration: AI-generated image, not a photograph of a real place or person."),
    "body": body,
    "faq": [
        ("What is a good sunrise subject?", "Riverside architecture can look good in early light. Confirm access and avoid rituals."),
        ("Can I do a pre-wedding shoot at a vineyard or fort?", "Only with any permission required. Rules, fees and restrictions vary by venue."),
        ("Can I take photos at Pandavleni?", "Check current ASI notices on site. Stands, extra lights and filming need permission."),
        ("Which places suit a rainy day?", "Indoor subjects with permission. Avoid waterfall edges, steep forts and unsafe roads in rain alerts."),
        ("Can I use a tripod at a monument?", "The ASI says camera stands need written permission from an archaeological officer."),
        ("Can I fly a drone?", "Do not assume so. Confirm the site rules and aviation requirements first."),
    ],
    "sources": [("Photographing protected monuments, stands, lights and filming licences", [ASI_FAQ]),
                ("Temples, caves and the places of interest in Nashik district", [DIST_POI]),
                ("Vineyards, caves and sacred sites in Nashik district", [MT_NASHIK])],
    "related": [("/discover-nashik/panchavati/", "Panchavati"), ("/discover-nashik/pandavleni-caves/", "Pandavleni Caves"),
                ("/blog/gondeshwar-temple-sinnar-panchayatana-architecture/", "Gondeshwar Temple"), ("/discover-nashik/sula-vineyards/", "Sula Vineyards"),
                ("/blog/nandur-madhmeshwar-bird-sanctuary-guide/", "Nandur Madhmeshwar")],
}
