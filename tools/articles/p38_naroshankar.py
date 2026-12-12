"""/blog/naroshankar-bell-nashik-portuguese-history/: the Naroshankar bell. Vasai origin and 1739/1747 dates are attributed ('said to'), never stated as fact."""
from . import kit
from .b05 import CHECKED, REP, NV, DH_BELLS, DEVALAYAM

PATH = "/blog/naroshankar-bell-nashik-portuguese-history/"


def body(fig):
    t = kit.table("What is reported, and by whom", ["Claim", "Source", "Status"], [
        ["Church bells taken from Portuguese churches hang in several Maharashtra temples, including Nashik's Naro Shankar (Rameshwar) temple", "Deccan Herald, 2016", "Reported"],
        ["The bells were taken as victory symbols after Maratha wins in the Vasai&ndash;Kalyan belt", "Deccan Herald, 2016", "Reported"],
        ["The temple was built in 1747; the bell is said to come from a Portuguese church at Vasai after 1739", "Devalayam (secondary)", "Check before you go"],
        ["The exact church, route and inscription", "None of the sources we read", "Not established"],
    ])
    return """
    %(fig)s
    <h2 id="question">Why would a church bell hang in a Shiva temple?</h2>
    <p>A Deccan Herald feature from December 2016 reports that bells in several Maharashtra temples, among them the Naro Shankar (Rameshwar) temple on the Godavari in Nashik, once adorned churches in the Vasai&ndash;Kalyan belt. After the Marathas defeated the Portuguese the bells were taken as victory symbols and war trophies, and a study group found at least 30 such bells, including in Nashik %(rep)s. The feature also mentions the Vasai campaign of Chimaji Appa. This is historical reporting about the aftermath of a war, not a comment on relations between communities today.</p>

    <h2 id="claims">What do the sources say?</h2>
    %(t)s
    <p>The secondary temple site Devalayam says the temple was built in 1747 by a Maratha general of the Peshwa period, that it is also called the Rameshwar temple, and that its bell is said to have come from a Portuguese church at Vasai after the 1739 capture. It also says the bell has been used as a flood-level marker on the Godavari %(nv)s. We treat those dates as unverified: we have not seen an inscription, a temple record or an archive document, and a bell&rsquo;s appearance alone cannot identify its original church.</p>

    <h2 id="see">Where can you see it?</h2>
    <p>Naroshankar stands on the Godavari bank in <a href="/discover-nashik/panchavati/">Panchavati</a>, close to the ghats described in our <a href="/blog/ramkund-ghat-nashik-guide/">Ramkund guide</a>. We have not confirmed current temple hours or whether the bell can be seen from the public area, so ask locally. Do not climb enclosure walls, touch or ring the bell without permission, or fly a drone. If photography is allowed, include the bell and its setting together; the pairing is the point.</p>

    <h2 id="matters">Why the bell matters</h2>
    <p>It shows how objects, craft and political power have moved through Nashik&rsquo;s built environment, and why a date on a temple is only the start of its story. Heritage sites often contain elements from several periods and traditions. Treat the Vasai explanation as the account most often given, and keep an eye out for archival work that could confirm or correct it.</p>
    """ % {"fig": fig, "t": t, "rep": REP, "nv": NV}


SPEC = {
    "path": PATH, "parent": ("Guides", "/blog/"), "label": "History", "published": CHECKED,
    "title": "Naroshankar Temple Bell Nashik: Portuguese Church Story",
    "h1": "Why Is There a Portuguese Church Bell at Nashik's Naroshankar Temple?",
    "lede": "A reported war-trophy bell on the Godavari: what Deccan Herald says, what a secondary source adds, and what remains unproven.",
    "desc": "The Naroshankar Temple bell in Panchavati is said to come from a Portuguese church after the Vasai campaign. What is reported and what is not verified.",
    "quick": "Naroshankar, also called Rameshwar, is a Godavari-side temple in Nashik's Panchavati with a large bell. A 2016 Deccan Herald feature reports that such bells came from Portuguese churches after Maratha victories in the Vasai belt. A secondary site says this one came from Vasai after 1739. The exact origin is not verified.",
    "hero": ("/img/blog/naroshankar-bell-nashik-portuguese-history-hero.webp",
             "AI-generated painting of a large bronze bell hanging in a carved stone gateway with a temple spire behind.",
             "Illustration: AI-generated image, upscaled and soft. Not a photograph and not an exact depiction of the Naroshankar temple or its bell."),
    "body": body,
    "faq": [
        ("Is Naroshankar Temple also called Rameshwar Temple?", "Both names appear in the sources we read for the Godavari-side Shiva temple in Nashik associated with the bell."),
        ("Was the bell brought from a Portuguese church?", "Deccan Herald reports that such bells came from Portuguese churches after Maratha wins. A secondary source says this one is said to be from Vasai. The exact church is not verified."),
        ("When was the temple built?", "Devalayam, a secondary site, gives 1747. We have not verified the date."),
        ("Can I see or ring the bell?", "We have not confirmed access. Ask locally, and do not touch or ring it without permission."),
        ("Is the bell a flood marker?", "A secondary source says it has been used as one. We have not verified that."),
        ("Where is the temple?", "On the Godavari in Panchavati, Nashik, near the ghats."),
    ],
    "sources": [
        ("Church bells in Maharashtra temples, the Vasai-Kalyan belt, and the study group's count", [DH_BELLS]),
        ("The 1747 build date, the Vasai origin, the 1739 capture and the flood-marker use (all attributed, not verified)", [DEVALAYAM]),
    ],
    "related": [("/discover-nashik/panchavati/", "Panchavati guide"), ("/blog/ramkund-ghat-nashik-guide/", "Ramkund ghat guide"),
                ("/blog/nashik-2-day-itinerary/", "Nashik in two days"), ("/discover-nashik/", "Discover Nashik")],
}
