"""/blog/khandeshi-food-nashik-kala-masala/: Khandeshi food and kala masala. Incredible India and one third-party listing; no ranking, prices or hours."""
from . import kit
from .b04 import CHECKED, REP, NV, II_FOOD, LOCAL_SAMOSA

PATH = "/blog/khandeshi-food-nashik-kala-masala/"


def body(fig):
    dishes = kit.table("Dishes the sources name", ["Dish", "What the source says", "Status"], [
        ["Mutton bhakri", "A thin mutton curry (rassa) eaten with crumbled bajra bhakri; slow-cooked in kaala masala (Incredible India)", REP],
        ["Chicken sukka", "A greenish chicken dish with a green chilli and coriander base, as a break from kaala masala (Incredible India)", REP],
        ["Tadka pithla and bharli vangi", "Vegetarian dishes that the same guide says vegetarians swear by: pithla, and stuffed brinjal", REP],
        ["Fried waadis", "A freshwater fish found near Gangapur dam, if available (Incredible India)", REP],
    ])
    return """
    %(fig)s
    <h2 id="what-is-it">What is Khandeshi food?</h2>
    <p>Incredible India&rsquo;s Nashik food guide places the Khandesh region just north of Nashik and describes a distinct cuisine built around <em>kaala</em> (black) masala. It adds that Khandeshi food is not as widely known across Maharashtra as Kolhapuri thalis or Saoji fare from Vidarbha, but has found its way into Nashik&rsquo;s food scene %(rep)s. Misal is a different dish, and so are the snacks and sweets we cover elsewhere; see our <a href="/blog/nashik-misal-pav-food-guide/">misal guide</a> and <a href="/blog/nashik-chivda-local-food-souvenir/">chivda guide</a>.</p>

    <h2 id="kala-masala">What is kala masala?</h2>
    <p>The same guide calls kaala masala a potent mixture of spices and says much of its potency comes from red chillies, cloves and cinnamon, in a mutton curry that does without the onions and cream used as a base in Mughlai curries %(rep)s. Beyond that we found no standard recipe: the mix and roasting vary by cook, and colour alone does not tell you how hot a dish is. Ask how hot a dish is before you order, and ask for the mildest version if you are unsure.</p>
    %(dishes)s

    <h2 id="where">Where can you try it?</h2>
    <p>Incredible India profiles one restaurant, Divtya Budhlya, saying it began in 2003 in a small apartment garage and that a larger waada-style family restaurant followed in 2010; its mutton bhakri is described as the dish it is proudest of, and the menu now also has chicken, fish and vegetarian dishes %(rep)s. A separate Local Samosa listing names Sayantara&rsquo;s Shree Khandesh Darbar as serving a black mutton curry made with kaala masala, with vegetarian options such as shev bhaji and brinjal sabzi %(rep)s. Both are descriptions in other people&rsquo;s write-ups. We have not eaten at either, they are not ranked, and we do not give an address, price, hours or branch list %(nv)s. Call before a special trip.</p>

    <h2 id="ordering">Ordering tips for a first visit</h2>
    <p>Pair a hot curry with plain bhakri or rice, and ask which dishes are cooked in the regional style rather than relying on a generic thali label. If you have an allergy or follow a strict vegetarian or Jain diet, ask about shared utensils, oil and what goes into the spice blend. If you want to take a spice mix home, choose a sealed pack with an ingredient list and best-before date; a darker powder is not evidence of authenticity. This guide does not claim a restaurant is the best, and it is not sponsored.</p>
    """ % {"fig": fig, "dishes": dishes, "rep": REP, "nv": NV}


SPEC = {
    "path": PATH, "parent": ("Guides", "/blog/"), "label": "Food", "published": CHECKED,
    "title": "Khandeshi Food in Nashik: Kala Masala and Bhakri",
    "h1": "Beyond Misal: A Guide to Khandeshi Food and Kala Masala in Nashik",
    "lede": "What Incredible India says about Khandesh's black-masala cooking in Nashik, the dishes it names, and how to order sensibly.",
    "desc": "Khandeshi food in Nashik: kaala masala, mutton bhakri and other dishes as described by Incredible India, plus tips for first-time visitors.",
    "quick": "Khandesh, the region just north of Nashik, has a cuisine built around kaala (black) masala, a potent spice mix. Incredible India highlights mutton bhakri, a thin mutton curry eaten with bajra bhakri, at a Nashik restaurant, Divtya Budhlya. We have not eaten there, so confirm its address, menu and hours before travelling.",
    "hero": ("/img/blog/khandeshi-food-nashik-kala-masala-hero.webp",
             "AI-generated image of a brass thali with a bowl of dark mutton curry, millet flatbread, onion slices, lemon, green chilli and small side bowls.",
             "Illustration: AI-generated image, not a photograph of any dish or restaurant."),
    "body": body,
    "faq": [
        ("What is kaala masala?", "A dark, potent spice mixture associated with Khandesh. Incredible India says much of its potency comes from red chillies, cloves and cinnamon. Recipes vary by cook."),
        ("Is Khandeshi food the same as Nashik misal?", "No. Misal is a different dish. Khandeshi food comes from the region north of Nashik."),
        ("Is Khandeshi food always non-vegetarian?", "No. The guide names vegetarian dishes such as tadka pithla and bharli vangi. Check preparation and ingredients at the restaurant."),
        ("Where can I try it in Nashik?", "Incredible India profiles Divtya Budhlya, and a Local Samosa listing names Sayantara's Shree Khandesh Darbar. Neither has been tested or ranked by us."),
        ("How spicy is it?", "There is no fixed level. Ask for the mildest preparation if you are unsure."),
        ("Can I take kala masala home?", "Buy a sealed pack with an ingredient list and best-before date. Colour alone does not prove authenticity."),
    ],
    "sources": [
        ("Khandesh north of Nashik, kaala masala, mutton bhakri, Divtya Budhlya's 2003 and 2010 history, the other dishes named", [II_FOOD]),
        ("A second restaurant serving a kaala masala mutton curry (third-party listing)", [LOCAL_SAMOSA]),
    ],
    "related": [("/blog/nashik-misal-pav-food-guide/", "Nashik misal pav"), ("/blog/nashik-chivda-local-food-souvenir/", "Nashik chivda"),
                ("/blog/lasalgaon-onion-market-nashik/", "Lasalgaon onion market"), ("/blog/nashik-2-day-itinerary/", "Nashik in two days")],
}
