"""/blog/nashik-chivda-local-food-souvenir/: Nashik chivda as a packaged snack, using one named newspaper feature; makers' founding years are the paper's account."""
from . import kit
from .b02 import CHECKED, REP, NV, MT_CHIVDA

PATH = "/blog/nashik-chivda-local-food-souvenir/"
FSSAI = ("FSSAI (Food Safety and Standards Authority of India)", "https://www.fssai.gov.in/")


def body(fig):
    diff = kit.table("Chivda compared with related foods", ["Food", "Typical experience"], [
        ["Breakfast poha", "Soft, freshly cooked savoury meal"],
        ["Chivda", "Dry, crunchy mixture for snacking"],
        ["Bhel-bhatta", "A separate Nashik snack that the same newspaper feature names alongside chivda"],
        ["Misal pav", "A meal of sprouted-bean usal, rassa and bread; see our <a href=\"/blog/nashik-misal-pav-food-guide/\">misal guide</a>"],
    ])
    return """
    %(fig)s
    <h2 id="what-is-nashik-chivda">What is Nashik chivda?</h2>
    <p>Chivda is a dry, crunchy savoury mixture, usually built on flattened rice and finished with spices and crisp additions. A Maharashtra Times feature on Nashik&rsquo;s chivda says it is found across the country, with the taste changing from region to region, and describes it as something visitors to Nashik take away with them; it also notes that Maharashtrian homes make it all year and that it is a fixture of the Diwali <em>faral</em> plate %(rep)s. Recipes vary by maker, so read the pack, not a generic recipe: a mix may include peanuts, coconut, pulses or other ingredients.</p>
    %(diff)s

    <h2 id="makers">Which makers does the newspaper name?</h2>
    <p>The feature names Madhavji&rsquo;s chivda and Kondaji&rsquo;s Nashik chivda as the two names that have reached across the country, and also mentions Gadkari chivda in Saraf Bazaar and Bhagwantrao&rsquo;s chivda on Main Road %(rep)s. It says Kondaji chivda began around 1920 with the Vavare brothers, and Madhavji&rsquo;s in 1925 with the More brothers %(rep)s. These are the newspaper&rsquo;s account of the businesses, not figures we have tested, and they do not settle who first made chivda in Nashik. We have not tasted, priced or inspected any of them, and we cannot say whether a given shop is open now %(nv)s.</p>

    <h2 id="what-to-buy">Which kind should you buy?</h2>
    <p>Choose by preference, not by a ranking we cannot support. Ask whether the mix is made with thin or thick poha, how hot it is, whether it has sweet notes, and whether the shop will let you taste a little first. If you need a Jain, fasting-friendly or other diet-specific product, ask the maker exactly what that label means; shared equipment can differ, and a label does not remove allergy risk.</p>

    <h2 id="how-to-shop">How to shop for an edible souvenir</h2>
    <ul>
      <li>Compare sealed packs of the same weight, not packet size.</li>
      <li>Read the ingredient and allergen list, the packing date and the best-before period; the food regulator&rsquo;s labelling rules are the place to check what a label must show.</li>
      <li>Skip a pack with a damaged seal or visible moisture.</li>
      <li>On a long trip, keep it away from heat and damp and follow the storage instructions.</li>
      <li>Confirm shop hours before making a special trip. Our <a href="/blog/nashik-2-day-itinerary/">two-day itinerary</a> shows how to fit a shopping stop around the old city.</li>
    </ul>
    <p>Peanuts and tree nuts are common in chivda. If anyone in your household has a nut allergy, ask the maker about ingredients and shared equipment, and contact them again if the label is unclear.</p>
    """ % {"fig": fig, "diff": diff, "rep": REP, "nv": NV}


SPEC = {
    "path": PATH, "parent": ("Guides", "/blog/"), "label": "Food", "published": CHECKED,
    "title": "Nashik Chivda: Local Snack, Makers & Buying Tips",
    "h1": "Nashik Chivda: The Crunchy Local Snack Worth Taking Home",
    "lede": "What chivda is, how it differs from poha, the makers one Marathi newspaper feature names, and what to check when you buy a packet to take home.",
    "desc": "Nashik chivda explained: how it differs from poha, makers named in a Maharashtra Times feature, and how to check labels and allergens when you buy.",
    "quick": "Nashik chivda is a dry, crunchy savoury mix, usually of flattened rice with spices and crisp additions, sold in packets. A Maharashtra Times feature names Kondaji and Madhavji as its best-known makers. Check each pack's ingredients, allergens, packing date and best-before period; we have not tasted or priced any maker's product.",
    "hero": ("/img/blog/nashik-chivda-local-food-souvenir-hero.webp",
             "Illustration of a brass bowl of dry, yellow spiced poha chivda with peanuts, cashews and curry leaves, with a small brass cup and loose peanuts on a wooden table.",
             "Illustration: AI-generated artwork of a bowl of chivda, not a photograph of any maker's product. It was enlarged from a smaller original."),
    "body": body,
    "faq": [
        ("Which food souvenir is Nashik known for?", "Chivda is a well-documented local snack that visitors take home; a Maharashtra Times feature says Nashik visitors rarely leave without it. Always check the label of the pack you buy."),
        ("Is Nashik chivda always spicy?", "No. Spice level and ingredients vary by maker and by product, so ask for a taste or read the description on the pack."),
        ("What is the difference between chivda and poha?", "Poha is flattened rice and also a soft cooked breakfast dish. Chivda is a dry snack mixture made to stay crisp."),
        ("Is chivda safe for people with peanut allergies?", "Not automatically. Peanuts and tree nuts are common ingredients and shared equipment can cause cross-contact. Read the label and ask the maker."),
        ("How long does chivda last?", "There is no single shelf life. Use the packet's best-before date and storage instructions, and keep it away from heat and damp."),
        ("Who invented Nashik chivda?", "No source we read settles it. The Maharashtra Times feature gives starting years of about 1920 for Kondaji and 1925 for Madhavji, but those are the newspaper's account of two businesses, not proof of origin."),
    ],
    "sources": [
        ("Chivda across Maharashtra and in Nashik; the makers Kondaji, Madhavji, Gadkari and Bhagwantrao; the founding years of about 1920 and 1925", [MT_CHIVDA]),
        ("Food labelling and safety information", [FSSAI]),
    ],
    "related": [("/blog/nashik-misal-pav-food-guide/", "Nashik misal pav guide"), ("/blog/nashik-2-day-itinerary/", "Nashik in two days"),
                ("/discover-nashik/panchavati/", "Panchavati and Ramkund"), ("/blog/is-nashik-worth-visiting/", "Is Nashik worth visiting?")],
}
