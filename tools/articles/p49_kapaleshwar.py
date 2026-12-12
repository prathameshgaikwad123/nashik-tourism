"""/blog/kapaleshwar-temple-nashik-nandi-tradition/: the Nandi tradition. The trust's 'unique in the universe' claim is attributed, not endorsed;
the Authority's register notes differing versions. No hours, fees or priests are stated."""
from . import kit
from .b07 import CHECKED, REP, NV, DIS, KAP_TRUST, NTKMA_REGISTER, MT_KALARAM, DIST_POI

PATH = "/blog/kapaleshwar-temple-nashik-nandi-tradition/"


def body(fig):
    t = kit.table("Planning a Kapaleshwar visit", ["Question", "What we know"], [
        ["Where", "In Panchavati, near Ramkund, per the temple trust; Maharashtra Tourism puts it about 1.8 km from Kalaram Temple"],
        ["Opening hours", "Not verified; confirm locally"],
        ["Photography", "Not verified; ask before photographing worship or the sanctum"],
        ["Access and steps", "Not verified; check queues and access on the day"],
    ])
    return """
    %(fig)s
    <h2 id="what-is-different">What makes Kapaleshwar different?</h2>
    <p>At most Shiva temples a Nandi, the sacred bull, sits facing the sanctum. Kapaleshwar Mahadev Mandir in <a href="/discover-nashik/panchavati/">Panchavati</a> is known for a tradition that it does not. The temple&rsquo;s own website says it is known for a unique tradition where Nandi is not present before the Shivalinga %(rep)s, and Maharashtra Tourism calls it a rare Shiva temple that lacks a Nandi idol %(rep)s. This guide is about what that tradition says and how its sources differ, not about proving it.</p>

    <h2 id="nandi-as-guru">The story: Nandi as Shiva&rsquo;s guru</h2>
    <p>The Kumbh Authority&rsquo;s temple register describes it as one of the oldest Shiva temples in Nashik and tells a popular belief: Shiva stayed here to be freed of the sin of killing a Brahmin, and took Nandi as his guru, so Nandi sat near Ramtirth instead of before him. The same register adds that there are different versions of the story and that some local sources mention a Nandi idol in front of the temple, so a visitor should look for themselves %(rep)s. Maharashtra Tourism says legend holds that Shiva himself decreed the arrangement %(rep)s.</p>
    <p>So the useful distinction is between a tradition and a layout. The tradition concerns the customary Nandi facing Shiva; whether any image of Nandi exists anywhere in the complex is a separate question the sources do not settle %(dis)s.</p>

    <h2 id="unique-claim">&ldquo;The only temple in the universe&rdquo;</h2>
    <p>The temple website describes Kapaleshwar as the one and only temple in the universe where there is no Nandi before Mahadev %(rep)s. That is the trust&rsquo;s devotional claim. We have not compared Shiva temples worldwide and cannot confirm that no other shrine shares the arrangement, and the Authority&rsquo;s register itself notes differing accounts. Treat it as a tradition worth understanding, not as a verified record.</p>

    <h2 id="where">Where is Kapaleshwar and what is nearby?</h2>
    <p>The temple website places it near the holy Ramkund in the heart of Panchavati, and the district site lists it among the temples of the Panchavati area %(rep)s. Maharashtra Tourism&rsquo;s Kalaram page puts it about 1.8 km from Kalaram Temple, and the Authority&rsquo;s register calls it nearby %(rep)s. That makes it easy to pair with <a href="/blog/ramkund-ghat-nashik-guide/">Ramkund</a> and the <a href="/blog/kalaram-temple-satyagraha-nashik-1930/">Kalaram Temple</a>, though we have no sourced walking time %(nv)s.</p>
    %(t)s
    <p>Kapaleshwar is in Nashik city. It is not <a href="/discover-nashik/trimbakeshwar/">Trimbakeshwar</a>, a separate pilgrimage town and Jyotirlinga shrine, about 30&ndash;31 km by road from Ramkund on our Google Maps check of 22 November 2026 (see <a href=\"/transport/trimbakeshwar-to-panchavati-ramkund/\">Trimbakeshwar to Panchavati and Ramkund</a>).</p>

    <h2 id="respectfully">How to visit respectfully</h2>
    <p>Allow time for worshippers rather than standing in the doorway to study the layout. Dress modestly, remove footwear where asked and follow staff directions on routes. Do not assume a viewpoint is open or that photography of idols is allowed. During major festivals, such as the <a href="/blog/nashik-dev-deepawali-tripurari-purnima/">Dev Deepawali</a> lamp-lighting along the ghats, follow police and temple directions, as walking routes may be restricted. This is general courtesy, not an official notice.</p>
    """ % {"fig": fig, "t": t, "rep": REP, "nv": NV, "dis": DIS}


SPEC = {
    "path": PATH, "parent": ("Guides", "/blog/"), "label": "Kapaleshwar Temple", "published": CHECKED,
    "title": "Kapaleshwar Temple Nashik: The Nandi Tradition",
    "h1": "Why Does Kapaleshwar Temple in Nashik Have No Nandi Facing Shiva?",
    "lede": "The tradition of Nandi as Shiva's guru, how the temple trust and the Kumbh Authority describe it, and how to visit respectfully.",
    "desc": "Kapaleshwar Mahadev temple near Ramkund: the tradition of Shiva with no Nandi facing him, the differing accounts and how to visit respectfully.",
    "quick": "Kapaleshwar Mahadev Mandir in Panchavati is known for a tradition that, unlike most Shiva temples, it has no Nandi facing the shrine. The temple trust calls this unique, while the Kumbh Authority's register notes different versions of the story. Treat it as religious tradition, and confirm hours locally.",
    "hero": ("/img/blog/kapaleshwar-temple-nashik-nandi-tradition-hero.webp",
             "AI-generated image of a dark-stone temple entrance with marigold garlands, bells and a saffron flag under a peepal tree.",
             "Illustration: AI-generated image, not a photograph of Kapaleshwar Temple."),
    "body": body,
    "faq": [
        ("Is Kapaleshwar the only Shiva temple without a Nandi?", "The temple trust describes it as the only one in the universe, but that is a devotional claim we cannot verify, and the Kumbh Authority notes differing accounts."),
        ("Why is there no Nandi facing Shiva at Kapaleshwar?", "In the tradition reported by the Authority, Shiva took Nandi as his guru, so Nandi sat near Ramtirth instead of before him. Versions differ."),
        ("Is Kapaleshwar the same as Trimbakeshwar?", "No. Kapaleshwar is in Nashik city, and Trimbakeshwar is a separate pilgrimage town and Jyotirlinga shrine."),
        ("Can I visit Kapaleshwar after Ramkund?", "Yes, the sources place it near Ramkund in Panchavati. We have no verified opening hours, so check on the day."),
        ("Does Kapaleshwar have any Nandi image at all?", "The Authority notes that some local sources mention a Nandi idol in front of the temple. The tradition concerns the usual position facing the deity."),
    ],
    "sources": [("The Nandi tradition and the 'only temple' claim (the temple trust's own claim)", [KAP_TRUST]),
                ("The story of Nandi as guru and the differing versions", [NTKMA_REGISTER]),
                ("Distance from Kalaram Temple and the legend", [MT_KALARAM]),
                ("Kapaleshwar among the temples of Panchavati", [DIST_POI])],
    "related": [("/discover-nashik/panchavati/", "Panchavati guide"), ("/blog/ramkund-ghat-nashik-guide/", "Ramkund guide"),
                ("/blog/kalaram-temple-satyagraha-nashik-1930/", "Kalaram Temple and the 1930 satyagraha"), ("/discover-nashik/trimbakeshwar/", "Trimbakeshwar Temple")],
}
