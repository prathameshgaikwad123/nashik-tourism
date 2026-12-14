"""/blog/nashik-tambat-ali-copper-craft/: a craft-heritage explainer. The only source read is the DOI record of a 2017 Journal of Heritage Management study, whose abstract says Old Tambat Ali is a living heritage settlement of craftsmen making handmade copper and brass utensils, in decline from changing tastes, little publicity and rising raw-material prices. The SAGE and Academia pages returned access errors, and the Incredible India page used by the draft does not exist, so none is cited. General metalworking points are labelled as general knowledge. No workshop, artisan, price or demonstration is named or claimed; the draft's Pune comparison is dropped as unsourced."""
from . import kit
from .b10 import CHECKED, REP, NV, DIS, TAMBAT_DOI

PATH = "/blog/nashik-tambat-ali-copper-craft/"


def body(fig):
    t = kit.table("Objects you might see, and what to ask", ["Object", "Possible use", "What to ask"], [
        ["Water pot or lota", "Household or ritual", "The material and intended use"],
        ["Plate or bowl", "Serving or ceremony", "Whether it suits food and whether it is lined"],
        ["Lamp or puja vessel", "Devotional use", "The finish and how to clean it"],
        ["Hammered decorative piece", "Display", "Whether it is handmade or machine-finished"],
    ])
    return """
    %(fig)s
    <h2 id="what">What is Old Tambat Ali?</h2>
    <p>A 2017 study in the <em>Journal of Heritage Management</em> describes Tambat Ali as part of the ancient settlements of Nashik, home to craftsmen skilled in making handmade copper and brass utensils by traditional techniques, and calls it a living heritage of the city because of its craft, culture and traditional architecture %(rep)s. <em>Tambat</em> means coppersmith in Marathi, and <em>ali</em> a lane or neighbourhood, so the name joins the people, their trade and the place. The record we read does not give a founding year or a current count of active workshops, so we give none.</p>

    <h2 id="decline">Why the craft is under pressure</h2>
    <p>The study says the Tambats are suffering a sharp decline in the craft, and that the architecture of the area is affected too. It puts this down to rapid changes in consumer taste, inadequate publicity, rising raw-material prices and unexploited resources, and proposes promoting craft enterprise and rejuvenating Old Tambat Ali by conserving its &lsquo;spirit of place&rsquo; %(rep)s. It was published in 2017, so it says nothing about how many workshops work today. When a workshop closes, what is lost includes knowledge of tools, materials and processes, as well as a shop.</p>

    <h2 id="craft">What makes the craft distinctive?</h2>
    <p>These points are general metalworking knowledge, not a description of any Nashik workshop %(nv)s. A craftsperson may shape a sheet or blank, work it over a supporting form, refine its profile and finish the surface, and repeated hammering can leave a textured pattern. Copper and brass are different: brass is mainly an alloy of copper and zinc, and appearance changes with composition, polishing and oxidation. A decorative finish is not reliable evidence of purity or of handmade work.</p>
    %(t)s
    <p>The table is a set of questions, not a list of what any shop holds. Ask whether a vessel was made locally, how it was formed, whether it has a lining and how to care for it. Do not assume a copper object is suitable for every food or drink; follow the maker&rsquo;s guidance, and do not treat a traditional utensil as a medical product.</p>

    <h2 id="visit">Visiting respectfully</h2>
    <p>This is a working neighbourhood, not a museum, and we know of no public demonstration timetable. Go in daylight, and ask before entering a workshop, taking photographs or recording someone at work, as workshops can also be homes. Stand clear of tools and hot metal. If you want a demonstration or interview, agree compensation and permission to publish beforehand. A visitor who asks about workmanship and pays a fair agreed price supports the trade more than one who only photographs the lane. For other parts of the old city, see the <a href="/blog/ramkund-ghat-nashik-guide/">Ramkund guide</a>, the <a href="/blog/nashik-saraf-bazaar-silver-jewellery/">Saraf Bazaar silver guide</a> and the <a href="/blog/nashik-shopping-markets-local-guide/">shopping markets guide</a>. Do not assume that every nearby metal shop makes its own goods.</p>
    """ % {"fig": fig, "t": t, "rep": REP, "nv": NV, "dis": DIS}


SPEC = {
    "path": PATH, "parent": ("Guides", "/blog/"), "label": "Tambat Ali copper craft", "published": CHECKED,
    "title": "Old Tambat Ali Nashik: Copper and Brass Craft",
    "h1": "Old Tambat Ali in Nashik: The Living Heritage of Copper and Brass Craft",
    "lede": "What a 2017 heritage study says about Nashik's coppersmith lane, why the craft is under pressure, and how to visit respectfully.",
    "desc": "Old Tambat Ali in Nashik: what a 2017 heritage study says about its copper and brass craft, why it is declining and how to visit respectfully.",
    "quick": "Old Tambat Ali is a historic neighbourhood in Nashik whose craftsmen make handmade copper and brass utensils, according to a 2017 heritage study that calls it living heritage and describes a sharp decline. It is a working neighbourhood, not a museum, with no known visiting hours or demonstrations.",
    "hero": ("/img/blog/nashik-tambat-ali-copper-craft-hero.webp",
             "AI-generated image of a coppersmith shaping a copper vessel in a workshop.",
             "Illustration: AI-generated image, not a photograph of a real artisan or workshop."),
    "body": body,
    "faq": [
        ("What is Tambat Ali known for?", "A 2017 study describes it as a settlement of craftsmen making handmade copper and brass utensils by traditional techniques."),
        ("Can I watch a coppersmith at work?", "Only by agreement with an active workshop. We know of no public demonstration timetable."),
        ("Is every hammered copper utensil handmade?", "No. Similar textures can come from other methods. Ask about the process and where it was made."),
        ("Is the craft still active?", "The 2017 study describes a sharp decline. We have no current count of workshops."),
        ("What does Tambat mean?", "In Marathi, tambat means coppersmith and ali means a lane or neighbourhood."),
        ("Is it the same as the jewellery market?", "No. Tambat Ali is the coppersmith area, and Saraf Bazaar is the jewellery market."),
    ],
    "sources": [("Living heritage, handmade copper and brass utensils, the decline and its causes, and the proposals (abstract)", [TAMBAT_DOI])],
    "related": [("/blog/nashik-saraf-bazaar-silver-jewellery/", "Saraf Bazaar silver"), ("/blog/nashik-shopping-markets-local-guide/", "Shopping markets"),
                ("/blog/ramkund-ghat-nashik-guide/", "Ramkund guide"), ("/discover-nashik/panchavati/", "Panchavati"),
                ("/blog/yeola-paithani-weaving-nashik-guide/", "Yeola Paithani")],
}
