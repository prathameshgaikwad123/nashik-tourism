"""/blog/old-nashik-sweets-jalebi-khurchan-wadi/: Old Nashik sweets. Founders, old prices and the unreadable NMC Pande Mithai page are left out."""
from . import kit
from .b05 import CHECKED, REP, NV, II_FOOD

PATH = "/blog/old-nashik-sweets-jalebi-khurchan-wadi/"


def body(fig):
    t = kit.table("Sweet shops named in Incredible India's Nashik food guide", ["Shop", "What the guide highlights", "What to ask on arrival"], [
        ["Mangesh Mithai (Main Road)", "Khurchan wadi; the shop is described as dating from an 1840 halwai", "Batch freshness and packing"],
        ["Bhagwantrao Mithai (Main Road)", "Diwali sweets such as anaarsa, chakli and dinka laddoos, and festival basundi", "What is in season on your dates"],
        ["Budha Halwaai Jalebiwaale (Bhadrakali)", "Jalebi, sold since 1956; a slight detour off Main Road", "Frying times and availability"],
    ])
    return """
    %(fig)s
    <h2 id="khurchan">What is khurchan wadi?</h2>
    <p>Incredible India&rsquo;s Nashik food guide says that after the founder of Mangesh Mithai, a halwai from 1840, his son invented khurchan wadi from leftover ingredients: semolina, coconut and mawa. It adds that the sweet is rarely found outside Nashik %(rep)s. That is a reported shop history, not an independently established origin, and it does not prove that only one shop makes it. Ask about the current recipe, shelf life and storage; milk-based sweets suit a long journey poorly without refrigeration.</p>

    <h2 id="shops">Which shops does the guide name?</h2>
    %(t)s
    <p>These are examples from one national tourism guide, not a ranking and not an endorsement. The guide recommends a winter morning for jalebi %(rep)s. We have not tasted at these shops, inspected their hygiene or verified current hours and prices %(nv)s.</p>

    <h2 id="order">What should you try first?</h2>
    <p>Start with a small portion of warm jalebi if a fresh batch is available, then try khurchan wadi, the sweet most closely tied to Nashik. Add a milk sweet for comparison if you like traditional dairy flavours. For an edible souvenir, ask for packing suited to your journey; do not confuse dry snacks such as <a href="/blog/nashik-chivda-local-food-souvenir/">Nashik chivda</a> with fresh mithai. If you buy for others, check for nuts, gluten and dairy. A fasting label does not guarantee suitability for your own observance.</p>

    <h2 id="walk">A simple Old Nashik sweet walk</h2>
    <p>Centre the walk on Main Road and the Bhadrakali area, and do not try to visit every shop in a morning. Use a current map for exact locations; we have not measured the route. In festival crowds, do not block doorways or photograph customers and workers intrusively. Pair the walk with the <a href="/discover-nashik/panchavati/">Panchavati area</a>, a plate of <a href="/blog/nashik-misal-pav-food-guide/">misal pav</a>, or the <a href="/blog/khandeshi-food-nashik-kala-masala/">Khandeshi food</a> guide.</p>
    """ % {"fig": fig, "t": t, "rep": REP, "nv": NV}


SPEC = {
    "path": PATH, "parent": ("Guides", "/blog/"), "label": "Food", "published": CHECKED,
    "title": "Old Nashik Sweets: Jalebi, Khurchan Wadi and Mithai",
    "h1": "Old Nashik Sweets: Where to Find Jalebi, Khurchan Wadi and Traditional Mithai",
    "lede": "Three old-city sweet shops named in Incredible India's food guide, and the Nashik sweet most people have not heard of.",
    "desc": "Old Nashik sweets: Mangesh Mithai on Main Road for khurchan wadi, Budha Halwaai for jalebi in Bhadrakali, and what to ask before you buy.",
    "quick": "For traditional Old Nashik sweets, start on Main Road and in Bhadrakali. Incredible India's food guide names Mangesh Mithai for khurchan wadi, Bhagwantrao Mithai for Diwali sweets and Budha Halwaai Jalebiwaale for jalebi, sold since 1956. Check hours, prices and freshness on the day.",
    "hero": ("/img/blog/old-nashik-sweets-jalebi-khurchan-wadi-hero.webp",
             "AI-generated painting of a brass plate of jalebi beside a bowl of white milk sweets on a wooden table.",
             "Illustration: AI-generated image, upscaled and soft. Not a photograph and not a picture of any named shop."),
    "body": body,
    "faq": [
        ("Which sweet is especially associated with Nashik?", "Khurchan wadi. Incredible India describes it as rarely found outside Nashik, though that does not mean no one else makes it."),
        ("Where is Budha Halwaai Jalebiwaale?", "Incredible India places it in the Bhadrakali area, a slight detour off Main Road. Use a current map for the exact spot."),
        ("When is the best time for jalebi?", "The guide recommends a winter morning. Availability on a given day is not verified."),
        ("Can I take mithai home?", "Ask the seller about storage and shelf life, and choose products suited to your travel time and temperature."),
        ("Are these shops ranked or endorsed?", "No. They are examples named in one national tourism guide. We have not tasted there or checked hygiene."),
        ("Is chivda the same kind of souvenir?", "No. Chivda is dry and shelf-stable, while many milk sweets are not. See our chivda guide."),
    ],
    "sources": [("Shop locations, the khurchan wadi account, Diwali sweets and the jalebi shop's start in 1956", [II_FOOD])],
    "related": [("/discover-nashik/panchavati/", "Panchavati guide"), ("/blog/nashik-chivda-local-food-souvenir/", "Nashik chivda"),
                ("/blog/nashik-misal-pav-food-guide/", "Nashik misal pav guide"), ("/blog/khandeshi-food-nashik-kala-masala/", "Khandeshi food and kala masala")],
}
