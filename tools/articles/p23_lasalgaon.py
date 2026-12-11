"""/blog/lasalgaon-onion-market-nashik/: the wholesale onion market, the GI registration, and how to read a wholesale price. One dated press price is quoted as an example."""
from . import kit
from .b03 import CHECKED, REP, NV, GI_ONION, APEDA_MH, TOI_ONION

PATH = "/blog/lasalgaon-onion-market-nashik/"


def body(fig):
    conv = kit.table("Reading a price in rupees per quintal (a quintal is 100 kg)", ["Quoted price", "Per kilogram"], [
        ["Rs 1,000 per quintal", "Rs 10 per kg"],
        ["Rs 2,500 per quintal", "Rs 25 per kg"],
        ["Rs 4,100 per quintal", "Rs 41 per kg"],
    ])
    gi = kit.table("Lasalgaon Onion in the GI Registry (read 11 December 2026)", ["Detail", "Registry entry", "Status"], [
        ["Application number and status", "491; Registered", REP],
        ["Filed", "22 July 2014", REP],
        ["Certificate", "Number 258, dated 31 March 2016", REP],
        ["Registration valid until", "21 July 2034 (renewal letter dated 22 December 2023)", REP],
        ["Applicant and area", "Baliraja Shetkari Gat, Lasalgaon, Niphad taluka; geographical area Maharashtra", REP],
    ])
    return """
    %(fig)s
    <h2 id="why-lasalgaon">Why is Lasalgaon famous for onions?</h2>
    <p>Lasalgaon, in Niphad taluka of Nashik district, is the home of an agricultural produce market committee (APMC) that is widely reported on because its wholesale onion prices are watched across the country. The Times of India described Lasalgaon APMC on 23 October 2026 as &ldquo;India&rsquo;s largest wholesale onion market&rdquo; %(rep)s. That is the newspaper&rsquo;s description. A &ldquo;largest&rdquo; claim depends on the date and the measure, such as arrivals, volume or turnover, so we do not repeat any permanent ranking. The same report said new kharif-crop arrivals had started, at only 30&ndash;40 quintals a day, selling at an average of about Rs 2,500 per quintal, against about Rs 4,100 for the stored summer crop; those are figures for that day, not today&rsquo;s prices.</p>

    <h2 id="gi-tag">What does the Lasalgaon Onion GI mean?</h2>
    <p>A geographical indication identifies goods whose origin and associated reputation or qualities are linked to a defined area. The Geographical Indications Registry lists Lasalgaon Onion as a registered agricultural GI:</p>
    %(gi)s
    <p>APEDA&rsquo;s Maharashtra list names the same registered proprietor %(rep)s. The filing date and the certificate date mark different stages of the registration, so they are not interchangeable. The registry gives the geographical area as Maharashtra, and the GI protects a defined product, not every onion sold in Nashik: a retailer using the name should be able to say where their onions came from.</p>

    <h2 id="prices">What can a wholesale price tell you?</h2>
    <p>A wholesale price is not what you pay at a vegetable stall. Grade, quantity, market fees, transport and storage all sit between them, and reports usually quote rupees per quintal.</p>
    %(conv)s
    <p>Onion prices move with arrivals, weather, quality, storage and demand. For a real figure, use a dated report and note the market, the grade and the price type: a report on another market in the region is not a report on the main Lasalgaon yard.</p>

    <h2 id="visiting">Can tourists visit the market?</h2>
    <p>We have not found a confirmed public visitor programme, opening hours or photography rules %(nv)s. A wholesale yard is a workplace with vehicles, loading and negotiation, not a sightseeing set, so contact the market administration before you travel and, if entry is allowed, ask where observers may stand. A more useful visit can be a pre-arranged talk with a farmer, trader or agricultural educator about grading, storage and what changes when a new crop arrives. If no visit is possible, buy locally from a regular shop, or see our other agricultural stops: <a href="/blog/nashik-grape-harvest-season-2027/">grape harvest season</a> and <a href="/blog/nandur-madhmeshwar-bird-sanctuary-guide/">Nandur Madhmeshwar</a>, which is in the same taluka.</p>
    """ % {"fig": fig, "gi": gi, "conv": conv, "rep": REP, "nv": NV}


SPEC = {
    "path": PATH, "parent": ("Guides", "/blog/"), "label": "Food", "published": CHECKED,
    "title": "Lasalgaon Onion Market: GI Tag and How Prices Work",
    "h1": "Why Lasalgaon's Onion Market Matters: A Guide to Nashik's GI-Tagged Onion",
    "lede": "What the GI Registry says about Lasalgaon Onion, how to read a wholesale price, and why a working market is not a ticketed attraction.",
    "desc": "Lasalgaon onion market near Nashik: the GI registration details, how to read a price in rupees per quintal, and why visiting needs permission.",
    "quick": "Lasalgaon, in Niphad taluka of Nashik district, has a wholesale onion market that the Times of India calls India's largest. Lasalgaon Onion is a registered GI (application 491, certificate 258 dated 31 March 2016). It is a working yard, and we found no public visitor programme, hours or photography rules.",
    "hero": ("/img/blog/lasalgaon-onion-market-nashik-hero.webp",
             "Illustration of a worker sorting heaps of red onions in an open market yard, with trucks, a roofed shed and a flat-topped hill behind.",
             "Illustration: AI-generated artwork, not a photograph of the Lasalgaon market. It was enlarged from a smaller original."),
    "body": body,
    "faq": [
        ("Is Lasalgaon Onion GI registered?", "Yes. The Geographical Indications Registry lists application 491 as Registered, with certificate number 258 dated 31 March 2016; it was filed on 22 July 2014."),
        ("Is Lasalgaon the largest onion market in the world?", "A Times of India report calls it India's largest wholesale onion market. Such claims depend on the date and the measure, so we do not state a permanent ranking."),
        ("Can tourists visit the Lasalgaon onion market?", "We found no public visitor programme. Contact the market administration first, and treat the yard as a workplace."),
        ("Why do onion prices change so much?", "Arrivals, storage, quality, transport and demand all affect wholesale rates. Check a dated report for the market and grade you care about."),
        ("What is a quintal?", "A quintal is 100 kg, so a price of Rs 2,500 per quintal is Rs 25 per kg before costs that separate wholesale from retail."),
        ("Can I buy onions at the wholesale market?", "We have not confirmed retail sales or minimum quantities. A local retail shop is the practical choice for a small amount."),
    ],
    "sources": [
        ("Application 491, status, filing date, certificate number and date, validity, renewal, applicant and area", [GI_ONION]),
        ("The registered proprietor of the Lasalgaon Onion GI", [APEDA_MH]),
        ("Lasalgaon APMC described as India's largest wholesale onion market; the 23 October 2026 arrivals and prices (a dated example)", [TOI_ONION]),
    ],
    "related": [("/blog/nashik-grape-harvest-season-2027/", "Nashik grape harvest season"), ("/blog/nandur-madhmeshwar-bird-sanctuary-guide/", "Nandur Madhmeshwar"),
                ("/blog/nashik-chivda-local-food-souvenir/", "Nashik chivda"), ("/discover-nashik/", "Discover Nashik")],
}
