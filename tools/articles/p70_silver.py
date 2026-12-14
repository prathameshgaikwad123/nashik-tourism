"""/blog/nashik-saraf-bazaar-silver-jewellery/: a silver-buying guide. Read on 14 Dec 2026: PIB 4 Sep 2025 and PIB 5 Nov 2026 (silver hallmarking voluntary; a hallmarked article must carry a HUID from 1 Sep 2025; BIS Care app; purity grades, which the two releases list differently), the Antiquity study (Nashik known for gold jewellery for over 300 years, Saraf Bazaar over 250 showrooms, putali dies), and the So City and TravelTriangle pages already used for the market guide (location: Panchavati). The supplied draft's 'near Raviwar Karanja' location and the Incredible India page are not used: neither could be read. No jeweller is named; the price example is arithmetic on labelled inputs."""
from . import kit
from .b10 import CHECKED, REP, NV, DIS, PIB_SILVER_2025, PIB_HALLMARK_2026, ANTIQUITY
from .b08 import SOCITY_SHOP, TT_SHOP

PATH = "/blog/nashik-saraf-bazaar-silver-jewellery/"


def body(fig):
    t = kit.table("Silver purity grades: where the two PIB releases differ", ["Source", "Grades listed under IS 2112:2025 (parts per thousand)"], [
        ["PIB, 4 September 2025", "Seven: 800, 835, 925, 958, 970, 990 and 999"],
        ["PIB, 5 November 2026", "Eight: 800, 835, 900, 925, 958, 970, 990 and 999"],
    ])
    t2 = kit.table("What the marks mean", ["Marking", "What it indicates"], [
        ["925", "925 parts per thousand, or 92.5 per cent silver by mass (often called sterling)"],
        ["990", "99 per cent silver by mass"],
        ["999", "99.9 per cent silver by mass"],
        ["HUID", "A unique six-digit alphanumeric code for a hallmarked article"],
    ])
    return """
    %(fig)s
    <h2 id="why">Why Saraf Bazaar is worth a look</h2>
    <p>Two travel sites place Saraf Bazaar in Panchavati and call it the city&rsquo;s jewellery hub, best known for gold %(rep)s. A study in <em>Antiquity</em> based on 2019 fieldwork says Nashik has been known for gold jewellery made and sold for over 300 years, that the bazaar houses over 250 showrooms, and that goldsmiths still use old dies to strike <em>putali</em> coin-style pendants for traditional necklaces %(rep)s. That study is about gold ornament traditions, and it does not tell you the origin or purity of any silver item in a shop today. Our <a href="/blog/nashik-shopping-markets-local-guide/">shopping markets guide</a> covers the wider picture.</p>

    <h2 id="look">What to look for</h2>
    <ul>
      <li><strong>Wearable pieces:</strong> anklets, earrings, rings, bangles and pendants. Ask whether a piece is solid silver, plated or another alloy.</li>
      <li><strong>Ceremonial objects:</strong> small bowls, lamps, plates and devotional accessories. Ask how they are made and finished.</li>
      <li><strong>Decorative silverware:</strong> boxes, keepsakes and engraved gifts. Ask whether the surface is plated and whether other metals are used.</li>
    </ul>
    <p>Not everything sold in a market is made locally. Ask where an item was produced before calling it Nashik craft.</p>

    <h2 id="hallmark">What silver hallmarking means in 2026</h2>
    <p>The Press Information Bureau says silver hallmarking is voluntary, but any silver article hallmarked under the Bureau of Indian Standards (BIS) scheme must carry a Hallmark Unique Identification (HUID) code as of 1 September 2025 %(rep)s. A hallmark under IS 2112:2025 has the BIS mark with the word &lsquo;SILVER&rsquo;, a purity grade and the HUID, and the BIS Care app lets you check an article by entering its HUID %(rep)s. The two releases we read list the purity grades differently %(dis)s.</p>
    %(t)s
    %(t2)s
    <p>A number stamped on an item is not, on its own, proof of a genuine BIS hallmark. Ask to see the full marking and check the HUID in the app. An older piece may predate the scheme, so ask how any claim about it can be checked, and do not assume it must carry a HUID. We have not audited any shop.</p>

    <h2 id="compare">Comparing two quotes</h2>
    <p>As an arithmetic example only: a hypothetical &#8377;100 a gram for 20 grams of silver at a stated purity, plus a &#8377;400 making charge, gives &#8377;2,400 before taxes and other charges. Another shop may quote on a different purity basis or fold labour into the rate. This is an illustration, not a Nashik silver rate. Ask for an itemised quote that shows purity, net silver weight, stones or other parts, labour, taxes and the final price. Keep the invoice, and ask about exchange and repair terms before you buy. Price alone does not establish workmanship, origin or authenticity.</p>

    <h2 id="visit">Planning your visit</h2>
    <p>Walk between shops instead of treating the market as one showroom, and go in daylight so it is easier to compare. We found no common closing day or opening hours, so ask the shops you plan to visit. For old-city copperware rather than jewellery, see our <a href="/blog/nashik-tambat-ali-copper-craft/">Tambat Ali guide</a>, and for edible gifts the <a href="/blog/nashik-chivda-local-food-souvenir/">chivda guide</a>.</p>
    """ % {"fig": fig, "t": t, "t2": t2, "rep": REP, "nv": NV, "dis": DIS}


SPEC = {
    "path": PATH, "parent": ("Guides", "/blog/"), "label": "Saraf Bazaar silver", "published": CHECKED,
    "title": "Saraf Bazaar Nashik: Silver Jewellery Buying Guide",
    "h1": "Nashik Saraf Bazaar: A Traveller's Guide to Silver Jewellery, Purity and Hallmarks",
    "lede": "What the market is known for, how silver hallmarking and HUID work, and how to compare two quotes without trusting a price alone.",
    "desc": "Saraf Bazaar in Nashik: what it is known for, how silver hallmarks and HUID work, how the two PIB releases differ and how to compare quotes.",
    "quick": "Saraf Bazaar in Panchavati is described as Nashik's jewellery hub. Silver hallmarking is voluntary, but a silver article hallmarked under the BIS scheme must carry a HUID, which you can check in the BIS Care app. Compare purity, net weight, making charge and the full invoice.",
    "hero": ("/img/blog/nashik-saraf-bazaar-silver-jewellery-hero.webp",
             "AI-generated image of ornate silver jewellery on display in a traditional shop.",
             "Illustration: AI-generated image, not a photograph of any real shop."),
    "body": body,
    "faq": [
        ("Where is Saraf Bazaar?", "Two travel sites place it in Panchavati in the old city. Confirm the address of any shop before you travel."),
        ("Is hallmarking compulsory for silver?", "No. It is voluntary, but silver hallmarked under the BIS scheme must carry a HUID from 1 September 2025."),
        ("Is a 925 stamp enough?", "No. It states a claimed purity. Check the full hallmark and the HUID in the BIS Care app."),
        ("How many purity grades are there?", "The two PIB releases we read list seven and eight grades. We do not know why, so check the current BIS standard."),
        ("Can I buy handmade silverware here?", "Silver items are sold, but local manufacture needs confirming with the seller. We audited no shop."),
        ("What is the silver price today?", "We quote none. Our worked example uses invented figures to show how to compare quotes."),
    ],
    "sources": [("Silver hallmarking is voluntary, the HUID requirement and the BIS Care app", [PIB_HALLMARK_2026]),
                ("HUID-based silver hallmarking from 1 September 2025, and the seven grades", [PIB_SILVER_2025]),
                ("Nashik's jewellery trade, over 250 showrooms and the putali dies", [ANTIQUITY]),
                ("Saraf Bazaar described as the jewellery hub in Panchavati", [SOCITY_SHOP, TT_SHOP])],
    "related": [("/blog/nashik-shopping-markets-local-guide/", "Shopping markets"), ("/blog/nashik-tambat-ali-copper-craft/", "Tambat Ali copper craft"),
                ("/blog/nashik-chivda-local-food-souvenir/", "Nashik chivda"), ("/blog/yeola-paithani-weaving-nashik-guide/", "Yeola Paithani"),
                ("/discover-nashik/panchavati/", "Panchavati")],
}
