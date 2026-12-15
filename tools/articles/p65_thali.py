"""/blog/maharashtrian-thali-nashik-food-guide/: a how-to-order guide. Read on 14 Dec 2026: the Incredible India Nashik food guide (Khandeshi cuisine, tadka pithla, bharli vangi). By the standing rule no restaurant is named or ranked, and no owner or manager named in the feature is named here. The supplied draft named two venues and cited a restaurant listing and a blog review; none is used. The dish descriptions are general food knowledge, not sourced to a Nashik page, and are labelled so. No price, hours or menu is stated."""
from . import kit
from .b09 import CHECKED, REP, NV, DIS, II_FOOD

PATH = "/blog/maharashtrian-thali-nashik-food-guide/"


def body(fig):
    t = kit.table("Common dishes you may see on a Maharashtrian thali", ["Dish", "What it is"], [
        ["Bhakri", "Flatbread made with grains such as jowar or bajra"],
        ["Pithla", "A savoury gram-flour preparation"],
        ["Bharli vangi", "Stuffed brinjals in a spice mixture"],
        ["Varan-bhaat", "Dal and rice, often the milder part of the meal"],
        ["Amti", "A seasoned dal that can be tangy or sweet-spicy"],
        ["Thecha", "A pungent chilli condiment, sometimes with garlic or peanuts"],
        ["Koshimbir", "A fresh salad or side"],
        ["Puran poli", "A sweet stuffed flatbread, often a festive dish"],
    ])
    return """
    %(fig)s
    <h2 id="what">What is on a Maharashtrian thali?</h2>
    <p>A traditional thali pairs bhakri or chapati with rice, dal, a few vegetable dishes, a chutney or condiment and something sweet. The pleasure is in how the dishes work together, so take a little of each, then go back for what you like. The dish list below is general food knowledge, not a menu from any Nashik restaurant, and it is not a promise of what any place serves.</p>
    %(t)s
    <p>Incredible India&rsquo;s Nashik food guide describes Khandeshi cuisine, the regional food of the area north of Nashik built around black (<em>kaala</em>) masala, and mentions tadka pithla and bharli vangi as dishes vegetarians favour %(rep)s. Those are good dishes to ask about if you want regional food, not a generic platter. Our <a href="/blog/khandeshi-food-nashik-kala-masala/">Khandeshi food guide</a> goes further.</p>

    <h2 id="where">Where should you look?</h2>
    <p>We do not name or rank restaurants. We have not eaten at any, menus and ownership change, and a named list reads like a recommendation we cannot stand behind. Search a maps app for thali or Maharashtrian restaurants near where you are staying, read recent reviews, and then check the venue&rsquo;s own page or call. One caution: some places serve a mixed Gujarati and Maharashtrian meal, which is not strictly a Maharashtrian one, so ask what the thali includes. We have confirmed no price or opening hours %(nv)s.</p>

    <h2 id="choose">Choosing a thali that suits you</h2>
    <p>Ask whether the portion is fixed or unlimited, because unlimited does not always cover sweets, drinks or every dish. For a milder meal, ask for less chilli and the thecha on the side. If you have a dietary restriction, ask about shared utensils, ghee, peanuts, onion, garlic and cross-contact. A vegetarian thali and a fasting meal are different things, and an ordinary vegetarian thali can contain ingredients left out of upvas, so see our <a href="/blog/nashik-upvas-food-sabudana-bhagar/">upvas food guide</a>. If you have a severe allergy, do not rely on a casual reassurance.</p>
    <p>Some phrases may help, though we have not had them checked by a native speaker: &ldquo;तिखट कमी ठेवा&rdquo; (keep the spice low), &ldquo;भाकरी मिळेल का?&rdquo; (is bhakri available?) and &ldquo;शेंगदाणे आहेत का?&rdquo; (does this contain peanuts?).</p>
    <p>This guide is about a sit-down thali meal. If you want one local dish instead, see our <a href="/blog/nashik-misal-pav-food-guide/">misal pav guide</a>; for more regional food, our <a href="/blog/old-nashik-sweets-jalebi-khurchan-wadi/">old Nashik sweets</a> guide is the next stop. A thali lunch also fits a couples&rsquo; day; see <a href="/blog/romantic-things-to-do-nashik-couples/">things to do in Nashik for couples</a>.</p>
    """ % {"fig": fig, "t": t, "rep": REP, "nv": NV, "dis": DIS}


SPEC = {
    "path": PATH, "parent": ("Guides", "/blog/"), "label": "Maharashtrian thali", "published": CHECKED,
    "title": "Maharashtrian Thali in Nashik: What to Order",
    "h1": "Maharashtrian Thali in Nashik: What to Order and How to Choose a Meal",
    "lede": "What a Maharashtrian thali includes, the Khandeshi dishes Incredible India mentions, and how to order for spice, diet and portion.",
    "desc": "Maharashtrian thali in Nashik: the dishes to expect, Khandeshi pithla and bharli vangi, how to ask about spice and allergies, and how to choose a meal.",
    "quick": "A Maharashtrian thali usually has bhakri or chapati, rice, dal, vegetables, a condiment and a sweet. Incredible India mentions Khandeshi tadka pithla and bharli vangi in Nashik. Menus differ, and some thalis are mixed Gujarati and Maharashtrian, so ask what is included. We name no restaurants.",
    "hero": ("/img/blog/maharashtrian-thali-nashik-food-guide-hero.webp",
             "AI-generated image of a thali with rice, breads, curries and sweets on a restaurant table.",
             "Illustration: AI-generated image, not a photograph of any restaurant or meal."),
    "body": body,
    "faq": [
        ("What should I order first?", "Bhakri with pithla or bharli vangi is a good start for regional flavours, if available."),
        ("Are all Nashik thalis unlimited?", "No. Ask about portions, refills and exclusions before you order."),
        ("Is a Maharashtrian thali very spicy?", "Not necessarily. Heat varies by dish and kitchen, so ask for a milder preparation."),
        ("Can I get an upvas thali?", "Some places may offer one. Check the ingredients, and see our upvas food guide."),
        ("Which restaurant is best?", "We do not name or rank restaurants. Use a maps app, read recent reviews and check with the venue."),
        ("Is a mixed Gujarati thali Maharashtrian?", "Not strictly. Ask what the meal includes."),
    ],
    "sources": [("Khandeshi cuisine, kaala masala, tadka pithla and bharli vangi", [II_FOOD])],
    "related": [("/blog/khandeshi-food-nashik-kala-masala/", "Khandeshi food"), ("/blog/nashik-misal-pav-food-guide/", "Nashik misal pav"),
                ("/blog/nashik-upvas-food-sabudana-bhagar/", "Upvas food"), ("/blog/old-nashik-sweets-jalebi-khurchan-wadi/", "Old Nashik sweets"),
                ("/blog/nashik-vada-pav-sweet-sour-chutney/", "Nashik vada pav")],
}
