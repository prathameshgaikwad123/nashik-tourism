"""/blog/yeola-paithani-weaving-nashik-guide/: the Paithani craft around Yeola; district and GI-register facts, and an operator's page cited only as an example."""
from . import kit
from .b03 import CHECKED, REP, NV, DIC, GI_PAITHANI, HANDLOOM_TALES

PATH = "/blog/yeola-paithani-weaving-nashik-guide/"


def body(fig):
    ask = kit.table("Questions to put to a seller before you buy a Paithani", ["Ask the seller", "Why it matters"], [
        ["Is this handloom or powerloom?", "The process changes the cost and the value, and the answer should be written on the invoice"],
        ["What are the yarn and zari specifications?", "Silk and metallic thread vary, and so does price"],
        ["Who wove it, and where?", "Gives you a way to trace the piece"],
        ["Is there a GI authorised-user or Handloom Mark record you can check?", "Different marks certify different things; ask what each one covers"],
        ["Can I have an itemised invoice?", "It records the description and the price you agreed"],
    ])
    return """
    %(fig)s
    <h2 id="why-yeola">Why is Yeola known for Paithani?</h2>
    <p>The Nashik District Industries Centre names two products for the district under the national &ldquo;One District One Product&rdquo; scheme: grapes and the Paithani saree %(rep)s. It describes Paithani as a pure silk saree often called the &ldquo;Queen of Sarees&rdquo;, believed to date from the Satavahana era, calls Yeola an ancient town known for trade and craftsmanship and its &ldquo;birthplace&rdquo;, and says Yeola is the major hub for Paithani production, with more than 35,000 weavers associated with production and marketing %(rep)s. These are the district&rsquo;s statements, and we have not checked the weaver count or the origin claim. Other places also make Paithani, so we do not rank towns against each other.</p>
    <p>The Geographical Indications Registry lists &ldquo;Paithani Saree &amp; Fabrics&rdquo; (application 150) as a registered handicraft, filed on 5 January 2009 with a registration certificate dated 3 September 2010; the applicant is the Maharashtra State Handlooms Corporation and the geographical area is given as Maharashtra %(rep)s. As read on 11 December 2026, about 140 of the roughly 200 authorised-user entries carry a Yeola address. That is evidence that many registered users are in Yeola. It is not a guarantee about any single saree you are shown.</p>

    <h2 id="what-you-might-see">What happens at a weaving workshop?</h2>
    <p>A visit can show stages a showroom cannot: preparing the yarn, setting up the loom and working the pattern into the cloth, with repeated decisions about colour, placement and tension. What you actually see depends on the work under way on the day. A finished sari is recognisable by its woven border and decorative end panel, often with birds, flowers or geometric motifs, but a familiar motif is not proof of method or origin.</p>
    <p>Some businesses advertise visits. One example is Handloom Tales, whose own page offers a trip to meet Yeola artisans and see the weaving process, and says visitors arrange their own travel %(rep)s. We have not booked or tested it and it is not an endorsement; we publish no visit fee, hours or address %(nv)s.</p>

    <h2 id="how-to-shop">How to shop for a Paithani carefully</h2>
    %(ask)s
    <p>A high price, a decorative label or a viral &ldquo;authenticity test&rdquo; does not establish that a piece is genuine. Check the register yourself, and ask the seller to explain any mark they cite. We have not verified current shop prices and quote no range; for a large purchase, ask for written quotes on comparable specifications.</p>

    <h2 id="plan-a-craft-day">Planning a craft day from Nashik</h2>
    <p>Yeola is outside Nashik city, so confirm your route and return transport before you leave, and choose one workshop and one or two showrooms rather than rushing between unrelated stops. If you do not plan to buy, say so when you book: a demonstration is someone&rsquo;s working time and may deserve a fee. Do not touch the loom or yarn, or photograph a design, without consent. Buying direct from a maker can be rewarding when the terms and provenance are clear, but it is not the only honest way to buy. For other trips from the city, see <a href="/blog/heritage-day-trips-near-nashik/">heritage day trips</a> and <a href="/discover-nashik/">Discover Nashik</a>.</p>
    """ % {"fig": fig, "ask": ask, "rep": REP, "nv": NV}


SPEC = {
    "path": PATH, "parent": ("Guides", "/blog/"), "label": "Crafts", "published": CHECKED,
    "title": "Yeola Paithani Sarees: Weaving and Visitor Guide",
    "h1": "Yeola Paithani: A Traveller's Guide to Nashik's Silk-Weaving Tradition",
    "lede": "What the district and the GI register say about Paithani and Yeola, what a workshop visit can show, and what to ask before buying.",
    "desc": "Yeola Paithani sarees: what the district and the GI register say, how a loom visit works, and the questions to ask a seller before you buy.",
    "quick": "Yeola, in Nashik district, is described by the district industries centre as the major hub of Paithani silk-saree production. The GI register lists Paithani Saree and Fabrics, with many authorised users at Yeola addresses. A loom visit needs arranging in advance; ask sellers about handloom status, yarn, the weaver and an itemised invoice.",
    "hero": ("/img/blog/yeola-paithani-weaving-nashik-guide-hero.webp",
             "Illustration of a weaver's hands working on a handloom, with a purple silk sari woven with a gold border and a peacock motif.",
             "Illustration: AI-generated artwork, not a photograph of a real weaver or workshop. It was enlarged from a smaller original."),
    "body": body,
    "faq": [
        ("Why is Yeola famous for Paithani?", "The district industries centre calls Yeola the major hub for Paithani saree production and names Paithani one of Nashik's two One District One Product items. We have not checked its weaver count."),
        ("Does Paithani have a GI tag?", "Yes. The GI register lists Paithani Saree and Fabrics, registered in 2010 for Maharashtra. A specific seller or item still needs its own provenance check."),
        ("Can tourists watch the weaving?", "Some businesses advertise artisan visits. Arrange one in advance and confirm permission, timing and any fee directly."),
        ("How can I tell if a Paithani is handloom?", "Ask the seller to say in writing whether it is handloom or powerloom, and who made it. Do not rely on a price, a label or a home test alone."),
        ("How much does a Paithani cost?", "We have not verified current prices and quote no range. Cost depends on materials, design complexity and weaving time; ask for written quotes on comparable pieces."),
        ("Is Yeola worth visiting if I do not want to buy?", "It can be, for people interested in craft and textiles, provided a workshop visit has been arranged in advance."),
    ],
    "sources": [
        ("Grapes and Paithani as Nashik's One District One Product items; Yeola as the major hub; more than 35,000 weavers; the Queen of Sarees; the Satavahana-era belief", [DIC]),
        ("Paithani Saree & Fabrics: registration dates, applicant, area and the authorised users with Yeola addresses", [GI_PAITHANI]),
        ("An operator's advertised artisan visit (not tested or endorsed)", [HANDLOOM_TALES]),
    ],
    "related": [("/discover-nashik/", "Discover Nashik"), ("/blog/heritage-day-trips-near-nashik/", "Heritage day trips"),
                ("/blog/nashik-grape-harvest-season-2027/", "Nashik grape harvest season"), ("/blog/nashik-2-day-itinerary/", "Nashik in two days")],
}
