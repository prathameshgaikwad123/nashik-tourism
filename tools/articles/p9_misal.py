"""/blog/nashik-misal-pav-food-guide/: what a Nashik misal is, the origin claim, three places named by the national tourism food guide."""
from . import kit
from .b01 import CHECKED, REP, NV, II_FOOD

PATH = "/blog/nashik-misal-pav-food-guide/"
TOI = ("Times of India: The most popular misal-pav joints of the city (2014)", "https://timesofindia.indiatimes.com/the-most-popular-misal-pav-joints-of-the-city/articleshow/34382588.cms")


def body(fig):
    parts = kit.table("The parts of a Nashik misal, as the Incredible India food guide describes them", ["Part", "What it is"], [
        ["Usal", "A mildly spiced preparation of matki (moth bean)"],
        ["Sev", "The crunchy topping"],
        ["Rassa", "The spicy liquid gravy"],
        ["Pav", "Soft, untoasted bread"],
        ["Tarri", "Optional: a layer of spicy oil skimmed off the top of the rassa"],
        ["Extras", "Optional: curd, papad, lime and onions"],
    ])
    places = kit.table("Three misal eateries named in the Incredible India food guide", ["Eatery", "Area", "How the guide describes it"], [
        ["Shree Ambika", "Panchavati", "Serving a plate of fiery misal since 1970, with kaala masala giving a darker colour and a dash of extra spice"],
        ["Shree Krishna Vijay", "Gangapur Road", "Placed between the two extremes of spice, and called a Sunday-morning institution that draws everyone from college students to middle-aged regulars"],
        ["Ovaara", "Mahatma Nagar", "A milder, homely version, with an optional multigrain pav"],
    ])
    return """
    %(fig)s
    <h2 id="what-goes-into-nashik-misal">What goes into a Nashik misal?</h2>
    <p>There is a rhythm to eating misal in Nashik: a spoonful, a tear of pav, a pause before you decide whether to add more of the fiery red topping. The meal changes as you eat it, crunchy and soft, savoury and sometimes very hot. The Ministry of Tourism&rsquo;s Incredible India food guide lists four main parts and a few optional ones %(rep)s.</p>
    %(parts)s
    <p>Recipes are not standardised across the city, and different shops use different spice blends and toppings. We have not tasted or compared the dishes ourselves, so we do not rank them.</p>

    <h2 id="rassa-and-tarri">What is the difference between rassa and tarri?</h2>
    <p>Rassa is the gravy. Tarri is a layer of spicy oil skimmed off the top of the rassa %(rep)s, so it is where much of the extra heat comes from. That is why many eaters ask for it on the side: you can add it a little at a time instead of committing to the full heat in the first spoonful.</p>

    <h2 id="was-misal-invented-in-nashik">Was misal invented in Nashik?</h2>
    <p>Nashik has a strong local origin story. The food guide says Bhagwantrao Mithai in old Nashik, founded in 1912 as a tea stall serving Maharashtrian breakfast staples, is believed to have made the first misal, a mixture of usal, sabudana khichdi, poha, potato sabji, curd and sev, sold for twelve annas, and that the founder&rsquo;s family tells it this way %(rep)s. The same guide notes that there are many claimants across misal hotspots such as Ahmednagar, Kolhapur and Pune.</p>
    <p>So the honest summary is that Nashik is one of Maharashtra&rsquo;s important misal traditions, and its origin claim is a family account, not a proven fact. The guide also says Bhagwantrao Mithai now makes misal only to order in large quantities, so do not plan a plate there; the guide describes its sweets as the favourites today.</p>

    <h2 id="where-to-try-misal-in-nashik">Where can you try misal in Nashik?</h2>
    <p>These are examples named in the national tourism food guide, not a ranking from a fresh tasting survey %(rep)s. A 2014 Times of India list of the city&rsquo;s popular misal joints also names Ambika and Shree Krishna Vijay, which tells you they have been local favourites for some time; its prices and details are out of date. We have not checked current opening status, menus or locations %(nv)s, so confirm before you go.</p>
    %(places)s

    <h2 id="how-much-does-misal-cost-in-nashik">How much does a plate of misal cost in Nashik?</h2>
    <p>The food guide says a plate of misal pav ranges from Rs 60 to Rs 120 in most Nashik restaurants %(rep)s. The page is undated, so treat the range as a guide from an older publication, not a current price. Ask what a plate costs, including any extra pav or rassa, before you order.</p>

    <h2 id="how-to-order-misal">How should you order misal if you are new to it?</h2>
    <ul>
      <li>Start with a standard plate and ask for the tarri on the side.</li>
      <li>Ask whether extra rassa or pav costs more.</li>
      <li>Keep the lemon and onion separate until you have tasted it.</li>
      <li>If you have an allergy, ask about the actual ingredients, the cooking oil and shared equipment; toppings and preparation vary by shop.</li>
    </ul>

    <h2 id="misal-in-your-itinerary">How do you fit misal into a Nashik day?</h2>
    <p>Misal works as a breakfast or early lunch. Choose an eatery on the same side of the city as your next stop instead of crossing Nashik for a meal: Shree Ambika is in Panchavati, near the <a href="/discover-nashik/panchavati/">Panchavati and Ramkund</a> area, and Shree Krishna Vijay is on Gangapur Road. Our <a href="/blog/nashik-2-day-itinerary/">two-day Nashik itinerary</a> shows how food stops can sit between the temples, caves and vineyards.</p>
    <p><strong>Looking for a whole meal, not one dish?</strong> This guide is about misal only. For what a sit-down Maharashtrian meal includes and how to order it, see the <a href="/blog/maharashtrian-thali-nashik-food-guide/">Maharashtrian thali guide</a>; for street snacks, the <a href="/blog/nashik-vada-pav-sweet-sour-chutney/">vada pav guide</a>.</p>
    <p>A fuller food guide would add current bills, original photographs and tasting notes. Until we collect those, treat published recommendations as leads, not definitive rankings.</p>
    """ % {"fig": fig, "parts": parts, "places": places, "rep": REP, "nv": NV}


SPEC = {
    "path": PATH, "parent": ("Guides", "/blog/"), "label": "Food", "published": CHECKED,
    "title": "Nashik Misal Pav: What It Is & Where to Try It",
    "h1": "Nashik Misal Pav: What Makes It Special and Where to Try It",
    "lede": "The parts of a Nashik misal, rassa versus tarri, the disputed origin story, and three eateries named by the national tourism food guide.",
    "desc": "Nashik misal pav explained: matki usal, sev, rassa and tarri, the origin claim, how to order, and three eateries named in the Incredible India food guide.",
    "quick": "Nashik misal pav is built from a mildly spiced matki (moth bean) usal, sev, a spicy rassa and soft pav, with tarri, the spicy oil skimmed from the rassa, optional. Ask for tarri on the side to control the heat. Shree Ambika, Shree Krishna Vijay and Ovaara are named in the national tourism guide; menus and prices are unchecked.",
    "hero": ("/img/blog/nashik-misal-pav-food-guide-hero.webp",
             "Illustration of a steel bowl of misal with matki usal, sev, chopped onion and coriander, a small bowl of red tarri, two soft pav, a lemon wedge and chopped onions on a steel plate.",
             "Illustration: AI-generated artwork of a misal plate, not a photograph of a dish from any eatery."),
    "body": body,
    "faq": [
        ("Is Nashik misal always extremely spicy?", "No. Heat varies by eatery. The Incredible India food guide describes Shree Ambika's misal as fiery and Ovaara's as milder, and says tarri, the spicy oil, is optional. Ask for it on the side and add it gradually."),
        ("What is the difference between rassa and tarri?", "Rassa is the spiced gravy. Tarri is the layer of spicy oil skimmed off the top of the rassa, where much of the extra heat comes from. Many people ask for it separately to control the heat."),
        ("Was misal invented in Nashik?", "Nashik has a local origin story: the family of Bhagwantrao Mithai in old Nashik says it made the first misal. The food guide notes other claimants in Ahmednagar, Kolhapur and Pune, so the origin is a claim, not a settled fact."),
        ("Is misal pav a vegetarian dish?", "The parts listed in the food guide, matki usal, sev, rassa and pav, contain no meat. Ask each eatery to confirm ingredients and preparation if you have dietary requirements or allergies."),
        ("How much does a plate of misal cost in Nashik?", "The food guide gives Rs 60 to Rs 120 in most restaurants, but the page is undated. We have not verified December 2026 prices, so ask for the price, including extra pav or rassa, when you order."),
        ("Where can I eat misal in Nashik?", "The Incredible India food guide names Shree Ambika in Panchavati, Shree Krishna Vijay on Gangapur Road and Ovaara in Mahatma Nagar. We have not checked current opening status, menus or locations, so confirm before you go."),
    ],
    "sources": [
        ("The parts of a misal, rassa and tarri, the Bhagwantrao Mithai origin story and rival claimants, the price range, and the three eateries", [II_FOOD]),
        ("Ambika and Shree Krishna Vijay as long-standing local favourites (2014; prices and details out of date)", [TOI]),
    ],
    "related": [("/blog/maharashtrian-thali-nashik-food-guide/", "Maharashtrian thali: how to order a full meal"), ("/discover-nashik/panchavati/", "Panchavati and Ramkund"), ("/blog/nashik-2-day-itinerary/", "Nashik in two days"),
                ("/blog/best-time-to-visit-nashik/", "Best time to visit Nashik"), ("/blog/is-nashik-worth-visiting/", "Is Nashik worth visiting?")],
}
