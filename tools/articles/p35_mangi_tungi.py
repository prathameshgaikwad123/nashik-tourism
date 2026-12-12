"""/blog/mangi-tungi-jain-pilgrimage-guide/: Mangi Tungi, the Jain pilgrimage site in Satana taluka. Guinness and single-rock claims dropped (source unreadable)."""
from . import kit
from .b05 import CHECKED, REP, NV, DIST_MANGI, PIB_AHIMSA

PATH = "/blog/mangi-tungi-jain-pilgrimage-guide/"


def body(fig):
    t = kit.table("Mangi Tungi at a glance", ["Detail", "What we found"], [
        ["Taluka and base village", "Satana taluka; Bhilwadi is the base village (district page)"],
        ["Distance from Nashik city", "About 125 km by road, a district estimate rather than a live route"],
        ["Distance from Nashik Road station", "About 130 km (district page)"],
        ["Peaks", "Mangi (west, 4,343 ft) and Tungi (east, 4,366 ft), as listed by the district"],
        ["Entry, lift or vehicle arrangements, opening hours, step counts", "Check before you go: ask the pilgrimage management"],
    ])
    return """
    %(fig)s
    <h2 id="sacred">Why is Mangi Tungi sacred?</h2>
    <p>The Nashik district tourism page describes Mangi Tungi as a Siddha Kshetra, a place of Jain pilgrimage, with two pinnacles: Mangi on the west and Tungi on the east %(rep)s. In Jain tradition a Siddha Kshetra is a site linked with souls that attained liberation. That is a matter of religious tradition, not an independently dated historical event. The landscape offers a very different pilgrimage from the Godavari ghats of Nashik: it is centred on Jain heritage, contemplation and hillside shrines, not the bathing rituals of Simhastha.</p>

    <h2 id="statue">What is the 108-foot statue?</h2>
    <p>A Press Information Bureau release on the Vishwashanti Ahimsa Sammelan held at Mangi Tungi on 22 October 2018 describes a 108-foot statue of Bhagwan Rishabhdev, planned by a statue-construction committee, as a symbol of the values associated with him %(rep)s. Rishabhdev, also called Rishabhanatha, is regarded in Jain tradition as the first Tirthankara; <em>ahimsa</em> means non-violence, a central Jain principle. The district tourism page does not mention the statue, and we could not read a 2016 news report that some online summaries cite for record claims, so we make no claim here that it is a record holder or carved from a single rock %(nv)s.</p>

    <h2 id="plan">Planning the journey from Nashik</h2>
    %(t)s
    <p>The distances are the district&rsquo;s own approximations. Treat the trip as a full day at minimum, or consider an overnight stay near the site if you want to go at an unhurried pace; this is our judgement, not a published itinerary. Do not assume that every shrine is equally accessible, or that transport to one part of the complex removes every climb. If you travel with older relatives, ask the management about the route to the statue and the hill shrines, resting places, toilets and medical help before you set out.</p>

    <h2 id="manners">Visiting respectfully</h2>
    <p>Carry water, sun protection and suitable footwear, and remove footwear where asked. Follow the temple&rsquo;s food and photography rules and stay on permitted paths. In heavy rain or extreme heat, reconsider strenuous climbing. For a different kind of day out in the district, see our <a href="/discover-nashik/">destination guide</a> and the <a href="/blog/heritage-day-trips-near-nashik/">heritage day trips</a>.</p>
    """ % {"fig": fig, "t": t, "rep": REP, "nv": NV}


SPEC = {
    "path": PATH, "parent": ("Guides", "/blog/"), "label": "Pilgrimage", "published": CHECKED,
    "title": "Mangi Tungi Jain Temple Near Nashik: Visit Guide",
    "h1": "Mangi Tungi Near Nashik: A Guide to the Jain Sacred Peaks and the 108-Foot Statue",
    "lede": "Twin peaks, a Siddha Kshetra and a 108-foot statue of Bhagwan Rishabhdev: what the district and PIB say, and what to confirm before you go.",
    "desc": "Mangi Tungi in Satana taluka: twin sacred peaks about 125 km from Nashik, the 108-foot Rishabhdev statue and what to confirm before a Jain pilgrimage.",
    "quick": "Mangi Tungi is a Jain pilgrimage site in Nashik district's Satana taluka. The district page places it about 125 km from Nashik city, with Bhilwadi as the base village and two peaks, Mangi and Tungi. A 108-foot Rishabhdev statue is described by PIB. Confirm access, climbing and stay arrangements before travelling.",
    "hero": ("/img/blog/mangi-tungi-jain-pilgrimage-guide-hero.webp",
             "AI-generated painting of two rocky hill pinnacles with a path and a small shrine on the slope.",
             "Illustration: AI-generated image, upscaled and soft. Not a photograph and not an exact depiction of Mangi Tungi or its statue."),
    "body": body,
    "faq": [
        ("Is Mangi Tungi part of Nashik Kumbh Mela?", "No. It is a separate Jain pilgrimage destination in the district, not one of the Simhastha bathing centres."),
        ("How far is Mangi Tungi from Nashik?", "The district page gives about 125 km by road and about 130 km from Nashik Road station. These are estimates, not a live route."),
        ("Can I visit without climbing both peaks?", "Ask the temple management about the statue approach and any accessible alternatives. We have not verified a step-free route."),
        ("Is one day enough?", "A day trip is possible in principle, but depends on your starting point, road conditions and how much you climb. Avoid a rushed return."),
        ("Which village is the base for the pilgrimage?", "The district page names Bhilwadi as the base village."),
        ("Is the statue the tallest or a record holder?", "We could not verify any record claim, so we do not make one. PIB describes it as a 108-foot statue."),
    ],
    "sources": [
        ("Location, distances, peaks, the Siddha Kshetra description and Bhilwadi", [DIST_MANGI]),
        ("The 2018 Vishwashanti Ahimsa Sammelan and the 108-foot statue", [PIB_AHIMSA]),
    ],
    "related": [("/discover-nashik/", "Discover Nashik"), ("/blog/heritage-day-trips-near-nashik/", "Heritage day trips near Nashik"),
                ("/blog/saptashrungi-funicular-trolley-guide/", "Saptashrungi funicular guide"), ("/transport/", "Transport hub")],
}
