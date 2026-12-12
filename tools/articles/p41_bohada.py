"""/blog/bohada-mask-festival-surgana-nashik/: Bohada masks of Surgana. No individuals named, no email, and no UNESCO claim (page unreadable)."""
from . import kit
from .b05 import CHECKED, REP, NV, MTDC_BOHADA, MTDC_FEST

PATH = "/blog/bohada-mask-festival-surgana-nashik/"


def body(fig):
    t = kit.table("Bohada: what the MTDC pages say, and what is open", ["Question", "Answer"], [
        ["Number of traditional masks", "52 traditional &ldquo;Sohang&rdquo; masks, each a mythological character (MTDC)"],
        ["Materials", "Once heavy wood, now typically lighter papier-m&acirc;ch&eacute; (paper pulp, clay, natural adhesives)"],
        ["Nashik Living Heritage Festival 2026", "2&ndash;4 October 2026 at Shribhuvan Chinchpada and Pimpalsond villages, Surgana"],
        ["Bohada Information Centre", "Inaugurated at Pimpalsond on 2 October 2026"],
        ["Next festival or village ritual dates", "Check before you go"],
    ])
    return """
    %(fig)s
    <h2 id="what">What is Bohada?</h2>
    <p>MTDC&rsquo;s heritage-villages project describes the Bohada mask as the heart of a tribal festival in Maharashtra. The masks are presented as sacred objects, not decorations, linked to mythology, spirituality and community identity. Traditionally there are 52 &ldquo;Sohang&rdquo; masks, each representing a specific character &mdash; gods, goddesses, demons and animals &mdash; and each is often owned and kept by a single family as an heirloom. Once made of heavy wood, the masks are now typically lighter papier-m&acirc;ch&eacute;, easier for performers in all-night processions %(rep)s. Methods and meanings can vary by community and by maker.</p>

    <h2 id="where">Where can you meet the tradition?</h2>
    <p>The MTDC page names Pimpalsond, in Surgana taluka, as a village of mask-makers and describes guided workshops and meetings with artists as part of its cultural-journey offer %(rep)s. These are leads, not a guarantee that anyone is available for an unannounced visit. MTDC&rsquo;s Palghar Festival listing for 3&ndash;4 October 2026 at Jawhar also mentions Bohada traditions, a sign that the practice extends across the two districts %(rep)s.</p>

    <h2 id="festival">What is confirmed about the 2026 festival?</h2>
    %(t)s
    <p>MTDC reports that the Nashik Living Heritage Festival, held at Shribhuvan Chinchpada and Pimpalsond in Surgana, featured Thakar dance, Madal performances, Bohada masks, craft demonstrations and visitor participation, and that a Bohada Information Centre opened at Pimpalsond on 2 October 2026 to document the tradition&rsquo;s histories, masks, stories and folklore %(rep)s. A tourism festival and a community&rsquo;s own ritual calendar are not necessarily the same event. Do not extrapolate October 2026 to 2027; no 2027 schedule or workshop availability has been verified %(nv)s.</p>

    <h2 id="respect">How to visit respectfully</h2>
    <p>Use the contact route on MTDC&rsquo;s own page to ask about authorised experiences. Arrange transport in advance and do not turn up at private homes or workshops uninvited. Ask before photographing rituals, sacred masks or people; credit performers and artists accurately in any video. If craft objects are offered for sale, buy directly from makers and agree a fair price, and do not assume ritual heirlooms are for sale. For other dates and cultural events in the district, see the <a href="/events/">events calendar</a>, and for another tribal-district day out see <a href="/blog/heritage-day-trips-near-nashik/">heritage day trips</a>.</p>
    """ % {"fig": fig, "t": t, "rep": REP, "nv": NV}


SPEC = {
    "path": PATH, "parent": ("Guides", "/blog/"), "label": "Culture", "published": CHECKED,
    "title": "Bohada Masks of Surgana: Nashik's Ritual Theatre",
    "h1": "Bohada Masks of Surgana: Nashik's Living Tradition of Ritual Theatre",
    "lede": "52 traditional masks, a village of mask-makers and a new information centre: what MTDC reports, and what is not yet announced for 2027.",
    "desc": "Bohada masks of Surgana: MTDC on the 52 Sohang masks, the 2-4 October 2026 festival at Pimpalsond and Chinchpada, and what to confirm before visiting.",
    "quick": "Bohada is a masked ritual-theatre tradition of tribal communities in parts of Nashik and Palghar. MTDC describes 52 traditional Sohang masks, now usually papier-mache, and names Pimpalsond in Surgana as a mask-making village. The Nashik Living Heritage Festival ran 2 to 4 October 2026. No 2027 dates are verified.",
    "hero": ("/img/blog/bohada-mask-festival-surgana-nashik-hero.webp",
             "AI-generated painting of colourful painted ritual masks on a workshop table with brushes and paint pots.",
             "Illustration: AI-generated image, upscaled and soft. Not a photograph and not a depiction of any real performer, mask or village."),
    "body": body,
    "faq": [
        ("What is Bohada?", "A masked ritual-theatre tradition. MTDC describes its masks as sacred objects linked to mythology and community identity."),
        ("How many traditional Bohada masks are there?", "MTDC says 52 traditional Sohang masks, each representing a specific character."),
        ("Where is Pimpalsond?", "In Surgana taluka of Nashik district. MTDC names it as a mask-making village and the site of a Bohada Information Centre."),
        ("When was the Nashik Living Heritage Festival?", "2 to 4 October 2026, at Shribhuvan Chinchpada and Pimpalsond villages, per MTDC."),
        ("When is the 2027 festival?", "We found no confirmed 2027 schedule. Check MTDC and local organisers before booking."),
        ("Can I buy a mask?", "Where craft objects are offered, buy directly from makers at a fair price. Do not assume ritual heirloom masks are for sale."),
    ],
    "sources": [
        ("The 52 Sohang masks, wood to papier-mache, family ownership, Pimpalsond and the workshop offer", [MTDC_BOHADA]),
        ("The 2-4 October 2026 festival, its villages and the Bohada Information Centre; the Palghar Festival listing", [MTDC_FEST]),
    ],
    "related": [("/events/", "Events calendar"), ("/blog/heritage-day-trips-near-nashik/", "Heritage day trips near Nashik"),
                ("/blog/best-time-to-visit-nashik/", "Best time to visit Nashik"), ("/discover-nashik/trimbakeshwar/", "Trimbakeshwar guide")],
}
