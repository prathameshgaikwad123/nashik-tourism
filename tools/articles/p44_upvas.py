"""/blog/nashik-upvas-food-sabudana-bhagar/: fasting food. No restaurant is named or ranked; commercial menu pages are not used."""
from . import kit
from .b06 import CHECKED, REP, NV, TASTEYATRA

PATH = "/blog/nashik-upvas-food-sabudana-bhagar/"


def body(fig):
    t = kit.table("Dishes to recognise (general descriptions; recipes vary by cook)", ["Dish", "Typical character"], [
        ["Sabudana khichdi", "Soaked sago pearls with roasted crushed peanuts, cumin, green chilli and lemon, sometimes with potato"],
        ["Sabudana vada", "Shallow- or deep-fried patties of the same mixture, often with a curd or peanut dip"],
        ["Varai (bhagar)", "Barnyard millet cooked as a light meal"],
        ["Rajgira (amaranth) sweets and sheera", "Puffed amaranth laddoos, thalipeeth and sheera"],
        ["Roasted makhana and sabudana kheer", "Lighter snacks and a sweet"],
    ])
    return """
    %(fig)s
    <h2 id="what">What is upvas food?</h2>
    <p><em>Upvas</em> means a religious fast. Some people abstain completely, while others avoid particular ingredients or meals, and a menu marked <em>farali</em> or <em>upvas special</em> is not one standard diet. TasteYatra, a secondary travel source, says Panchavati&rsquo;s stalls make dishes without cereal grain so they can be eaten on Ekadashi, Navratri and other observance days, and that the food is often made without onion or garlic %(rep)s. These dishes are Maharashtrian, not inventions exclusive to Nashik.</p>

    <h2 id="dishes">Dishes to recognise</h2>
    %(t)s
    <p>TasteYatra names the same set (sabudana khichdi and vada, rajgira laddoos, thalipeeth and sheera, varai bhagar, roasted makhana and sabudana kheer) and says the stalls around Ramkund and Kalaram Mandir cluster these dishes, with trade peaking on Ekadashi days and during Navratri %(rep)s. Confirm which oil, salt and spices a cook uses if they matter to your fast.</p>

    <h2 id="where">Where to look in Nashik</h2>
    <p>Start with vegetarian snack shops and stalls near <a href="/discover-nashik/panchavati/">Panchavati</a>, Ramkund and Kalaram Mandir, and look for menus that say <em>upvas</em>, <em>farali</em> or <em>sabudana</em>. We have not tested or ranked any outlet, and we do not know current stock or prices %(nv)s. TasteYatra advises asking for the fasting or Jain option and notes that a true Jain preparation leaves out onion, garlic and root vegetables such as potato, so ask for exactly what you need. Two Marathi questions help: &ldquo;उपवासाचे पदार्थ आहेत का?&rdquo; (Do you have fasting food?) and &ldquo;यात शेंगदाणे आहेत का?&rdquo; (Does this contain peanuts?). If you need food prepared separately, ask about shared oil and utensils. Vegetarian is not automatically suitable for a specific fast.</p>

    <h2 id="care">Hygiene and dietary needs</h2>
    <p>Prefer freshly prepared food served hot, and safe drinking water. Peanuts are common in these dishes, so tell the vendor about any allergy. If a medical condition or medication needs regular meals, follow your clinician&rsquo;s advice rather than changing your diet for a trip. This page describes food culture; it is not advice to fast. For other Nashik food see our <a href="/blog/nashik-misal-pav-food-guide/">misal pav guide</a>, <a href="/blog/nashik-chivda-local-food-souvenir/">chivda guide</a> and <a href="/blog/old-nashik-sweets-jalebi-khurchan-wadi/">Old Nashik sweets</a>.</p>
    """ % {"fig": fig, "t": t, "rep": REP, "nv": NV}


SPEC = {
    "path": PATH, "parent": ("Guides", "/blog/"), "label": "Food", "published": CHECKED,
    "title": "Upvas Food in Nashik: Sabudana, Bhagar and Farali Snacks",
    "h1": "What to Eat During Upvas in Nashik: Sabudana, Bhagar and Fasting Snacks",
    "lede": "Fasting dishes you will meet around Panchavati, how to ask for what your fast allows, and why a vegetarian label is not enough.",
    "desc": "Upvas food in Nashik: sabudana khichdi and vada, bhagar and rajgira near Panchavati, plus Marathi phrases to ask about ingredients, peanuts and shared oil.",
    "quick": "Upvas food in Nashik commonly includes sabudana khichdi and vada, varai bhagar and rajgira sweets, and Panchavati stalls near Ramkund are described as specialists. Recipes and acceptable ingredients vary by household and observance, so ask the kitchen what it uses. Vegetarian is not automatically suitable for your fast.",
    "hero": ("/img/blog/nashik-upvas-food-sabudana-bhagar-hero.webp",
             "AI-generated image of a brass plate with sabudana khichdi, sabudana vada, a rice-like portion, curd and peanuts, by a river ghat.",
             "Illustration: AI-generated image, not a photograph and not a picture of any real dish, stall or restaurant."),
    "body": body,
    "faq": [
        ("Is ordinary misal an upvas dish?", "Not necessarily. A regular misal can contain legumes, ordinary spices, bread or other ingredients your fast excludes. Ask for an explicitly suitable preparation."),
        ("Is sabudana always peanut-free?", "No. Peanuts are a common ingredient, and shared utensils can introduce cross-contact."),
        ("Where in Nashik are fasting dishes sold?", "TasteYatra describes stalls around Ramkund and Kalaram Mandir in Panchavati. We have not tested or ranked any outlet."),
        ("Does a Jain fasting dish contain potato?", "TasteYatra says a true Jain preparation leaves out onion, garlic and root vegetables such as potato. Ask for exactly what you need."),
        ("Can I get fasting food every day?", "Some outlets may serve it routinely and others only on certain days. TasteYatra says trade peaks on Ekadashi and during Navratri."),
        ("Is this advice to fast?", "No. It describes food culture. Follow your clinician's guidance if you have a medical condition."),
    ],
    "sources": [("Panchavati fasting stalls, the dish list, peak days and the Jain-preparation note (secondary source)", [TASTEYATRA])],
    "related": [("/discover-nashik/panchavati/", "Panchavati guide"), ("/blog/nashik-misal-pav-food-guide/", "Nashik misal pav guide"),
                ("/blog/nashik-chivda-local-food-souvenir/", "Nashik chivda"), ("/blog/old-nashik-sweets-jalebi-khurchan-wadi/", "Old Nashik sweets")],
}
