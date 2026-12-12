"""/blog/nashik-vada-pav-sweet-sour-chutney/: a snack guide. No outlet is named or ranked and no price is stated; the Incredible India food pages could not be opened and are not cited."""
from . import kit
from .b07 import CHECKED, REP, NV, JUSTNASHIK, LOCALSAMOSA, SOCITY

PATH = "/blog/nashik-vada-pav-sweet-sour-chutney/"


def body(fig):
    t = kit.table("What is on the plate (general descriptions; every stall differs)", ["Component", "What to expect"], [
        ["Vada", "A seasoned potato filling in a gram-flour batter, fried"],
        ["Pav", "A soft bread roll; usually contains wheat"],
        ["Wet chutney", "Sweet, sour or chilli-based depending on the stall"],
        ["Dry chutney", "Often spicy; ingredients vary"],
        ["Fried green chilli", "Sometimes served on the side"],
    ])
    return """
    %(fig)s
    <h2 id="what-is-it">What is inside a vada pav?</h2>
    <p>Vada pav is a fried potato fritter (<em>batata vada</em>) in a split bread roll. It is a snack found across Maharashtra, not a Nashik invention. Unlike <a href="/blog/nashik-misal-pav-food-guide/">misal</a>, which is built around a bowl of sprouts, farsan and gravy, vada pav is meant to be eaten in the hand. Depending on the vendor you may get a dry garlic chutney, a green chilli or a wetter tangy chutney.</p>

    <h2 id="chutney">The chutney is the Nashik point</h2>
    <p>Just Nashik, a local guide, says vada pav is found in almost every part of the country and that the difference in Nashik&rsquo;s version is the chutney served with it, a combination of sweet and sour %(rep)s. A Local Samosa food trail, describing one stall near the central bus stand, says the pav is soft, the vada hot and crisp, the chutneys flavourful, and that it comes with a fried green chilli %(rep)s. An older So City article describes vada pav as found in practically every restaurant and many stalls in the city, served with sweet and spicy chutneys %(rep)s.</p>
    <p>That is three secondary sources, not a recipe. Not every stall uses tamarind or the same spice mix, and we found no source for a single standard Nashik chutney, so ask what is being served rather than expecting one %(nv)s.</p>
    %(t)s

    <h2 id="where">Where to try it</h2>
    <p>You do not need a special trip for one snack. The sources above describe vada pav as widely available, with stalls and sweet shops spread across the city, and name individual outlets. We do not repeat those names: we have not tasted or ranked any outlet, and two of the three sources are travel and food listings of uncertain age, so confirm any stall&rsquo;s location, hours and menu before making a dedicated trip %(nv)s. Busy neighbourhood markets and food streets are useful places to start. If you are already near the old city, pair it with <a href="/blog/old-nashik-sweets-jalebi-khurchan-wadi/">Old Nashik sweets</a>.</p>

    <h2 id="ordering">How to order</h2>
    <p>Ask for a freshly fried vada if you can wait. Ask for the chutney on the side if you are unsure of the heat; &ldquo;कमी तिखट द्या&rdquo; means &ldquo;give it less spicy&rdquo;, though a pre-mixed filling may already contain chilli. For allergies, ask about peanuts, wheat, gram flour and shared frying oil or utensils: no stall should be assumed allergen-safe. Vegetarian is not the same as suitable for a fast, so do not treat ordinary vada pav as an <a href="/blog/nashik-upvas-food-sabudana-bhagar/">upvas dish</a>. For other local flavours, see the <a href="/blog/khandeshi-food-nashik-kala-masala/">Khandeshi food</a> and <a href="/blog/nashik-chivda-local-food-souvenir/">chivda</a> guides.</p>
    """ % {"fig": fig, "t": t, "rep": REP, "nv": NV}


SPEC = {
    "path": PATH, "parent": ("Guides", "/blog/"), "label": "Food", "published": CHECKED,
    "title": "Nashik Vada Pav: Chutneys and Local Street Food",
    "h1": "Nashik Vada Pav: A Street-Food Guide to the City's Sweet, Sour and Spicy Chutneys",
    "lede": "What goes into a Nashik vada pav, why the chutney is the talking point, and how to order for your spice level and allergies.",
    "desc": "Nashik-style vada pav: what is inside, how the sweet and sour chutneys vary, how to ask for less spice and what to check about allergies and fasting.",
    "quick": "Vada pav in Nashik is a potato fritter in a bread roll, and a local guide says the difference in Nashik is the sweet and sour chutney served with it. Recipes vary stall to stall, so ask what chutney you are getting. We name no outlet and state no price.",
    "hero": ("/img/blog/nashik-vada-pav-sweet-sour-chutney-hero.webp",
             "AI-generated close-up of a potato vada in a pav with red chutney, dry chutney and a fried green chilli on a steel plate.",
             "Illustration: AI-generated image, not a photograph of any real stall or dish."),
    "body": body,
    "faq": [
        ("Is Nashik vada pav different from Mumbai vada pav?", "The basic snack is the same. A local guide says the difference in Nashik is the chutney, a sweet and sour combination, but recipes vary from stall to stall."),
        ("How much does a vada pav cost in Nashik?", "Prices differ by vendor, and we have verified no current price, so we state none."),
        ("Is vada pav vegan?", "Many potato vadas are plant-based, but check the bread, butter and chutneys before assuming a serving is vegan."),
        ("Can I eat vada pav while fasting?", "Not automatically. Vegetarian is not the same as suitable for a fast, so ask exactly what is in it or choose a dish made for your fast."),
        ("Is vada pav a meal or a snack?", "It is commonly eaten as a snack or a light meal. Pair it with other food according to appetite."),
        ("What if I have a food allergy?", "Ask about peanuts, wheat, gram flour and shared frying oil or utensils. No stall is assumed allergen-safe."),
    ],
    "sources": [("Nashik's sweet and sour chutney, and where vada pav is available", [JUSTNASHIK]),
                ("A stall's vada pav described with chutneys and a fried green chilli", [LOCALSAMOSA]),
                ("Vada pav with sweet and spicy chutneys (older article)", [SOCITY])],
    "related": [("/blog/nashik-misal-pav-food-guide/", "Nashik misal pav guide"), ("/blog/old-nashik-sweets-jalebi-khurchan-wadi/", "Old Nashik sweets"),
                ("/blog/nashik-upvas-food-sabudana-bhagar/", "Upvas food in Nashik"), ("/blog/khandeshi-food-nashik-kala-masala/", "Khandeshi food in Nashik")],
}
