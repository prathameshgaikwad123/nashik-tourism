"""/blog/why-nashik-wine-capital-india/: an industry-history explainer. Read on 14 Dec 2026: the Indian Express 2026 feature (1998 planting, 2000 first bottle, 2001 Grape Processing Policy, about 30 wineries, Vinchur Wine Park, visitor figures, wine below 1% of alcohol), the RBI working paper on grapes (Maharashtra 78% of grape production, cooperatives), the Maharashtra Tourism Nashik page and the Nashik district about page (the 'Wine Capital' description and its 'half' claim). The supplied draft's APEDA percentages and Sula's incorporation, tasting-room and festival years are not in any page that loaded, so they are not used. The share figures in the sources differ and are shown in a Sources differ table. Only Sula is named; the founder and winemakers are not."""
from . import kit
from .b10 import CHECKED, REP, NV, DIS, IE_WINE, RBI_GRAPES
from .b08 import MT_NASHIK, DIST_ABOUT

PATH = "/blog/why-nashik-wine-capital-india/"


def body(fig):
    t = kit.table("How big is Nashik in Indian wine? Where the sources differ", ["Question", "What the sources say"], [
        ["Share of the country's wineries", "The district site says half of India's vineyards and wineries are in Nashik. The Indian Express says about 30 wineries in the Nashik region supply nearly 80 per cent of the country's wine, and that Maharashtra has 40 to 50 wineries"],
        ["Share of the country's wine", "Nearly 80 per cent for the Nashik region, and about 90 per cent for Maharashtra (Indian Express). It also says one winery makes about 60 per cent of the country's wine"],
        ["Area under wine grapes", "Roughly 8,000 acres (Indian Express). We found no official figure"],
        ["Wine's place in the market", "Wine is still below 1 per cent of India's alcohol consumption (Indian Express)"],
    ])
    return """
    %(fig)s
    <h2 id="before">Before the wineries: a grape-growing region</h2>
    <p>The farming came first. The Reserve Bank of India&rsquo;s 2024 working paper says grape growing in Maharashtra took off from the 1960s with seedless varieties, that the state now grows 78 per cent of India&rsquo;s grapes, and that the Nashik belt has long had grower institutions, including a marketing partner since 1958 and the Mahagrapes cooperative from 1991 %(rep)s. Those growers knew vines, irrigation, pests and harvests, which made it easier for wine producers to work with them. India is mainly a table-grape country, so the wine story should not hide the importance of ordinary grapes.</p>

    <h2 id="start">How the wine industry began</h2>
    <p>The Indian Express (2026) says the region&rsquo;s first wine venture began when a returning entrepreneur saw healthy table-grape orchards on family land in 1994, planted wine grapes in 1998 and sold the first bottle of white wine in 2000 %(rep)s. It credits Nashik&rsquo;s conditions: warm days near 35&deg;C and cool nights near 10&deg;C, red laterite and sandy loam soils, and the Godavari, Gangapur lake and the Sahyadri hills softening the monsoon. We use Sula&rsquo;s name only because it has its own guide on this site, <a href="/discover-nashik/sula-vineyards/">Sula Vineyards</a>. This is a journalist&rsquo;s account, and not evidence that it was the first winery in India.</p>
    <p>The same feature says that in 2001 Maharashtra&rsquo;s Grape Processing Policy added tax breaks and subsidies, that other entrepreneurs arrived, and that growers were offered contracts to switch from table grapes to wine varieties %(rep)s. It says Nashik had &ldquo;earned its crown&rdquo; by 2010, and that a state-developed wine park near the city has operated since 2005 with shared production, testing and storage, home to about a dozen wineries %(rep)s. Growers, processors, policy, investment and hospitality together explain it, and no single company does.</p>

    <h2 id="size">How large is it? The sources do not agree</h2>
    <p>Both the state tourism page and the district site use the title &ldquo;Wine Capital of India&rdquo; %(rep)s. The numbers behind it vary, so we show them side by side %(dis)s.</p>
    %(t)s
    <p>These are journalistic and promotional figures, and we cannot say which is right. Do not read them as current district market shares.</p>

    <h2 id="tourism">Why tourism matters as much as tasting</h2>
    <p>The Indian Express says the leading estate turned into a lifestyle destination, with rooms, restaurants, tastings and a music-and-wine festival, drawing over 3.5 lakh visitors a year, and that its February 2026 festival drew 12,500 people %(rep)s. Other estates copied the model, and better connections helped. You can learn about table versus wine grapes, fermentation and the link between farms and wineries without drinking: ask an estate about non-tasting visits. If you do drink, follow the rules and arrange a sober driver. For visit details, see the <a href="/discover-nashik/sula-vineyards/">Sula guide</a>, the <a href="/blog/nashik-grape-harvest-season-2027/">grape harvest guide</a> and our <a href="/blog/romantic-things-to-do-nashik-couples/">couples guide</a>.</p>

    <h2 id="future">Past growth is not a promise</h2>
    <p>The same article calls the industry fragile: wine is below 1 per cent of alcohol consumption, producers face complicated taxes and weak distribution, and it describes a proposed EU&ndash;India trade deal that could lower duties on imported wine, which may pressure Indian producers %(rep)s. Nashik is also a pilgrimage and heritage city, and wine is one part of its identity.</p>
    """ % {"fig": fig, "t": t, "rep": REP, "nv": NV, "dis": DIS}


SPEC = {
    "path": PATH, "parent": ("Guides", "/blog/"), "label": "Why Nashik is the wine capital", "published": CHECKED,
    "title": "Why Nashik Is the Wine Capital of India",
    "h1": "Why Nashik Became the Wine Capital of India: Grapes, Policy and Tourism",
    "lede": "How a table-grape region became India's wine centre, what the 2001 policy did, and why the sources disagree on its size.",
    "desc": "Why Nashik is called the wine capital of India: its grape-growing base, the first wineries, the 2001 policy, tourism, and where sources differ on its size.",
    "quick": "Nashik is called India's wine capital because a strong grape-growing base, pioneering wineries from about 2000, Maharashtra's 2001 Grape Processing Policy and vineyard tourism came together. Sources disagree on its share of national wine, so we show the figures side by side.",
    "hero": ("/img/blog/why-nashik-wine-capital-india-hero.webp",
             "AI-generated image of ripe grapes on a vine, vineyard rows and a modern winery at sunset.",
             "Illustration: AI-generated image, not a photograph of any real winery."),
    "body": body,
    "faq": [
        ("Why is Nashik called the wine capital of India?", "A strong grape-growing base, early wineries, the 2001 processing policy and vineyard tourism. The title is widely used by state and district sources."),
        ("When did the Nashik wine industry begin?", "The Indian Express says wine grapes were planted in 1998 and the first bottle sold in 2000. The 2001 policy then drew more entrepreneurs."),
        ("Are all Nashik grapes used for wine?", "No. India is mainly a table-grape country, and most Nashik grapes are not made into wine."),
        ("How much of Indian wine comes from Nashik?", "Sources differ: the Indian Express says nearly 80 per cent, and the district site says half of India's wineries. Treat both as unconfirmed."),
        ("Can I learn about wine without drinking?", "Ask the estate about non-tasting tours. If you drink, follow the rules and arrange a sober driver."),
        ("Is the industry secure?", "The 2026 feature says it faces challenges, including a small domestic market and a proposed trade deal. Past growth is not a promise."),
    ],
    "sources": [("The 1994 to 2001 timeline, the policy, the wine park, visitor figures, shares, acreage and the challenges", [IE_WINE]),
                ("Maharashtra's 78 per cent of grapes, the growers' institutions since 1958 and 1991", [RBI_GRAPES]),
                ("The 'Wine Capital of India' title and winery tours", [MT_NASHIK]),
                ("Half of India's vineyards and wineries, and the title", [DIST_ABOUT])],
    "related": [("/discover-nashik/sula-vineyards/", "Sula Vineyards"), ("/blog/nashik-grape-harvest-season-2027/", "Grape harvest season"),
                ("/blog/romantic-things-to-do-nashik-couples/", "Things to do for couples"), ("/blog/nashik-photography-locations-guide/", "Photography locations"),
                ("/blog/nashik-2-day-itinerary/", "Nashik 2-day itinerary")],
}
