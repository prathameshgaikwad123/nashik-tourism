"""/blog/nashik-shopping-markets-local-guide/: a market comparison. The supplied draft rested on an Incredible India page that now returns "not found", so it is rewritten from three travel sites that were opened on 14 Dec 2026 (So City, 2018; Holidify; TravelTriangle). Their descriptions differ and are shown as such. No shop, brand or mall is named; no price, hours or closing day is given because none was found."""
from . import kit
from .b08 import CHECKED, REP, NV, DIS, SOCITY_SHOP, HOLIDIFY_SHOP, TT_SHOP

PATH = "/blog/nashik-shopping-markets-local-guide/"


def body(fig):
    t = kit.table("Three markets: what the travel sites say", ["Market", "What the sites describe", "What to do"], [
        ["Saraf Bazaar (Panchavati)", "Described as the city&rsquo;s jewellery hub, best known for gold, with other metals too", "Compare like for like and ask for an itemised bill"],
        ["Tibetan Market (Anandvan and Sahjeevan colonies)", "Described as best known for woollens and clothes, with food stalls and a winter collection", "Check stitching, zips and fabric, and the season"],
        ["Deolali Camp market (about 16 km from Nashik)", "Described variously as a shopping complex with brands, and as a place for souvenirs, clothes, bead jewellery and handicrafts", "Confirm what is on sale and the hours before the trip"],
    ])
    t2 = kit.table("What we could not confirm", ["Item", "What we know", "What to do"], [
        ["Opening days and hours", "No sourced schedule for any of the three", "Ask the shops, and avoid assuming one closing day"],
        ["Prices", "No current price range", "Compare two or three sellers before paying"],
        ["Which items are in stock", "Site descriptions are general", "Do not treat a description as a promise of a product"],
    ])
    return """
    %(fig)s
    <h2 id="which">Which market should you visit?</h2>
    <p>Three markets come up again and again in travel write-ups: Saraf Bazaar for jewellery, Tibetan Market for woollens and clothes, and Deolali Camp market in a separate neighbourhood %(rep)s. They also name other areas, including College Road, Main Road, M.G. Road and a cloth market, which we do not rank. This is a comparison of what each place is known for, not a ranking from visits, and the sources are travel sites, one of them from 2018, so details may be out of date.</p>
    %(t)s

    <h2 id="saraf">Saraf Bazaar: jewellery</h2>
    <p>Two of the sites describe Saraf Bazaar as the city&rsquo;s jewellery hub, always busy, best known for gold %(rep)s, and both place it in Panchavati. If you are buying jewellery, compare like with like: weight, purity, making charges, tax and exchange terms all change the final bill, and a low price says little about quality. Ask for a hallmark and an itemised bill, and ask permission before photographing traders.</p>

    <h2 id="tibetan">Tibetan Market: clothes and woollens</h2>
    <p>The sites describe woollen clothing such as scarves and sweaters, other clothes, a winter collection and food stalls %(rep)s, and give the area as Anandvan and Sahjeevan colonies. Stock varies by stall and season. Check stitching, zips, lining and fabric, and if a seller says something is handmade or imported, ask where it was actually made.</p>

    <h2 id="deolali">Deolali Camp market: a separate outing</h2>
    <p>The sources describe this place differently: one as a shopping complex with many brands, another as a place for souvenirs, clothes, bead jewellery and handicrafts, and the 2018 article lists it as 16 km from Nashik %(dis)s. We cannot say which description is current, so confirm the location, hours and return transport before you go, and treat it as its own trip. Our <a href="/blog/deolali-doolally-history-nashik/">Deolali history guide</a> has background on the area.</p>
    %(t2)s

    <h2 id="souvenirs">Souvenirs and sensible buying</h2>
    <p>Lightweight edible gifts such as chivda travel well; see our <a href="/blog/nashik-chivda-local-food-souvenir/">chivda guide</a>, and check ingredients, expiry and packaging. For a Paithani sari, learn how it is woven and where it comes from before paying a premium, and see the <a href="/blog/yeola-paithani-weaving-nashik-guide/">Yeola Paithani guide</a>, which is the better place for a buying trip. Grapes depend on season, so read the <a href="/blog/nashik-grape-harvest-season-2027/">grape harvest guide</a> first. For silver, see our <a href="/blog/nashik-saraf-bazaar-silver-jewellery/">Saraf Bazaar silver guide</a>, and for old-city copperware the <a href="/blog/nashik-tambat-ali-copper-craft/">Tambat Ali guide</a>. Be cautious about anything sold as an antique, and ask where it came from and what paperwork exists.</p>
    <p>Set a budget, carry a reusable bag, keep your phone and wallet secure in crowded lanes, and ask whether a price is fixed before you bargain. Check goods and return terms before you pay, and park in a proper area, not in narrow market streets.</p>
    """ % {"fig": fig, "t": t, "t2": t2, "rep": REP, "nv": NV, "dis": DIS}


SPEC = {
    "path": PATH, "parent": ("Guides", "/blog/"), "label": "Shopping markets", "published": CHECKED,
    "title": "Nashik Shopping Markets: Saraf, Tibetan, Deolali",
    "h1": "Best Shopping Markets in Nashik: Jewellery, Woollens and Local Gifts",
    "lede": "What travel sites say Saraf Bazaar, Tibetan Market and Deolali Camp market are known for, where they differ, and how to shop sensibly.",
    "desc": "Shopping markets in Nashik: what travel sites say about Saraf Bazaar, Tibetan Market and Deolali Camp, where they differ, and practical tips for buying.",
    "quick": "Travel sites name Saraf Bazaar for jewellery, Tibetan Market for woollens and clothes, and Deolali Camp market as a separate shopping area. Their descriptions of Deolali differ, and we found no sourced hours, closing day or prices, so check with the shops before you go.",
    "hero": ("/img/blog/nashik-shopping-markets-local-guide-hero.webp",
             "AI-generated image of a busy Maharashtra bazaar with textiles, fruit and brassware.",
             "Illustration: AI-generated image, not a photograph of a real market."),
    "body": body,
    "faq": [
        ("What is Nashik famous for shopping?", "Travel sites mention jewellery, woollens and clothes, and local handicrafts. Our guides also cover chivda and Paithani saris."),
        ("Where should I buy jewellery in Nashik?", "Saraf Bazaar in Panchavati is described as the jewellery hub. Compare sellers, and ask for a hallmark and an itemised bill."),
        ("Where is the Tibetan Market?", "The sites place it in the Anandvan and Sahjeevan colonies. It is described as best known for woollens and clothes."),
        ("Is Deolali Camp market worth a separate trip?", "Sources describe it differently, so confirm what is sold and when it is open before you go."),
        ("Where should I buy a Paithani?", "Yeola is the better place for a weaving and buying trip. See our Yeola Paithani guide."),
        ("Are the markets open on Sundays?", "We found no sourced opening days. Confirm with the shops."),
    ],
    "sources": [("Tibetan Market, Saraf Bazaar and Deolali Marketplace (an article from 2018)", [SOCITY_SHOP]),
                ("Markets named, including woollens and jewellery", [HOLIDIFY_SHOP]),
                ("Saraf Bazaar, Tibetan Market and Deolali Market Place descriptions and locations", [TT_SHOP])],
    "related": [("/blog/nashik-chivda-local-food-souvenir/", "Nashik chivda"), ("/blog/yeola-paithani-weaving-nashik-guide/", "Yeola Paithani"),
                ("/blog/deolali-doolally-history-nashik/", "Deolali history"), ("/blog/nashik-grape-harvest-season-2027/", "Grape harvest season"),
                ("/blog/nashik-2-day-itinerary/", "Nashik 2-day itinerary")],
}
