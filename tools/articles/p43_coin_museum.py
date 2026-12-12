"""/blog/coin-museum-anjaneri-money-history/: the Coin Museum near Anjaneri. INHCRF's own site and the 1987 date could not be read; Incredible India is the base."""
from . import kit
from .b06 import CHECKED, REP, NV, II_COIN, DIST_PLACES

PATH = "/blog/coin-museum-anjaneri-money-history/"


def body(fig):
    t = kit.table("Coin Museum: practical details from Incredible India", ["Detail", "What the page says"], [
        ["Location", "On the Nashik-Trimbakeshwar Road, in the campus of the institute, 19 km from Nashik city and 3 km from Anjaneri"],
        ["Timings (as printed)", "09:30 AM to 01:00 PM and 02:00 PM to 05:30 (the page prints 'AM', which we read as a typo). Closed on Sundays and public holidays"],
        ["Size", "About 12,000 sq ft after an expansion of almost 9,000 sq ft in 2018"],
        ["Entry price and photography rules", "Check before you go"],
    ])
    return """
    %(fig)s
    <h2 id="why">Why visit a museum about money?</h2>
    <p>A coin&rsquo;s shape, metal, symbols and lettering can show who held political authority, how trade worked and how makers worked. Numismatics is the study of money and related objects, and it helps historians where written records are thin. Incredible India says the museum was started by numismatic enthusiasts and established in 1980 under an institute for numismatic research, giving visitors a view of how Indian currency changed over time %(rep)s.</p>

    <h2 id="name">What is it called now?</h2>
    <p>Incredible India says the museum, formerly known as the Nane Sangrahalaya or Coin Museum, took a new identity in 2018 as the Shanti-Krishna Museum of Money &amp; History, with an expansion that took it to about 12,000 sq ft and widened it beyond numismatics %(rep)s. We could not read the operator&rsquo;s own website on 11 December 2026, so we do not state the year it opened to the public or describe its full collection from that source %(nv)s.</p>

    <h2 id="see">What can you see?</h2>
    <p>Incredible India lists moulds, dies, replicas and photographs of coins from ancient times, machines used for casting and striking, tableaux of minting, punch-marked and cast coins, Holkar coins, and relics of the Delhi Sultanate, the Malwa Sultan and the Mughals. It also lists bronze and terracotta objects, copper-hoard artefacts, paintings and antiques, a reference index of one lakh cards, and regular workshops for coin collectors %(rep)s. Exhibits may be rotated, so do not plan a visit around one specific coin.</p>
    <p>Rather than trying to memorise rulers and denominations, pick a few objects and ask three questions: who issued it, how was it made, and what do its symbols say? Children can compare a display with a coin from their pocket, without touching the cases.</p>

    <h2 id="plan">Practical visitor information</h2>
    %(t)s
    <p>Confirm hours before you travel, especially on holidays and for school groups, and ask about accessible entrances, guided tours and whether photography is allowed. The museum sits on the road to Trimbakeshwar, so it combines with the <a href="/blog/anjaneri-hills-trek-guide-nashik/">Anjaneri hills</a> or <a href="/discover-nashik/things-to-do-in-trimbakeshwar/">things to do in Trimbakeshwar</a>; do not assume a trek suits every museum visitor. It is not the same as the mineral museum in Sinnar (see the <a href="/blog/gargoti-museum-sinnar-family-guide/">Gargoti Museum guide</a>) and is a different institution from the Reserve Bank of India&rsquo;s museum.</p>
    """ % {"fig": fig, "t": t, "rep": REP, "nv": NV}


SPEC = {
    "path": PATH, "parent": ("Guides", "/blog/"), "label": "Museums", "published": CHECKED,
    "title": "Coin Museum Near Anjaneri, Nashik: Money and History",
    "h1": "Coin Museum Near Nashik: Discover Indian History Through Money",
    "lede": "The Shanti-Krishna Museum of Money & History on the Trimbakeshwar road: what Incredible India lists, and what to confirm before you go.",
    "desc": "The Coin Museum near Anjaneri, now the Shanti-Krishna Museum of Money & History, is 19 km from Nashik. What it holds, reported hours and what to confirm.",
    "quick": "Nashik's Coin Museum, now the Shanti-Krishna Museum of Money & History, is on the Nashik-Trimbakeshwar Road, 19 km from the city and 3 km from Anjaneri, according to Incredible India. It reports 9:30 to 1 and 2 to 5:30, closed Sundays and public holidays. Entry price and photography rules are not verified.",
    "hero": ("/img/blog/coin-museum-anjaneri-money-history-hero.webp",
             "AI-generated close-up of ancient punch-marked silver and copper coins on red velvet in a museum display case.",
             "Illustration: AI-generated image, not a photograph and not a picture of the actual museum or its exhibits."),
    "body": body,
    "faq": [
        ("What is the official name of the Coin Museum?", "Incredible India says it is now the Shanti-Krishna Museum of Money & History, renamed in 2018 from the Nane Sangrahalaya or Coin Museum."),
        ("Where is it?", "On the Nashik-Trimbakeshwar Road, 19 km from Nashik city and 3 km from Anjaneri, per Incredible India."),
        ("When is it open?", "Incredible India prints 09:30 AM to 01:00 PM and 02:00 PM to 05:30, closed on Sundays and public holidays. Confirm before travelling."),
        ("Is there a confirmed ticket price?", "No. We could not verify a current entry price."),
        ("Is it the same as the Gargoti Museum?", "No. The Gargoti Museum is a mineral museum in Sinnar. The Coin Museum is about money and cultural history."),
        ("Does it only show coins?", "No. Incredible India also lists bronze and terracotta objects, copper-hoard artefacts, paintings and antiques."),
    ],
    "sources": [
        ("Name, 1980 and 2018 dates, location, timings, size and the exhibit list", [II_COIN]),
        ("The comparison with Sinnar's mineral museum", [DIST_PLACES]),
    ],
    "related": [("/blog/gargoti-museum-sinnar-family-guide/", "Gargoti Museum guide"), ("/blog/anjaneri-hills-trek-guide-nashik/", "Anjaneri Hills guide"),
                ("/blog/heritage-day-trips-near-nashik/", "Heritage day trips near Nashik"), ("/discover-nashik/things-to-do-in-trimbakeshwar/", "Things to do in Trimbakeshwar")],
}
