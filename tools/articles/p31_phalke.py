"""/blog/dadasaheb-phalke-nashik-cinema-history/: Phalke's Nashik connection. District and PIB pages; birthplace shown as 'Sources differ'; memorial access unconfirmed."""
from . import kit
from .b04 import CHECKED, REP, NV, DIS, DIST_PROM, DIST_PLACES, PIB_PHALKE, WIKI_PHALKE, TOI_PHALKE

PATH = "/blog/dadasaheb-phalke-nashik-cinema-history/"


def body(fig):
    birth = kit.table("Where was Phalke born? The sources differ", ["Source", "What it says", "Status"], [
        ["Nashik district page (important places)", "&ldquo;He born at Nashik on 30th April 1870&rdquo;", DIS],
        ["Wikipedia (secondary source)", "Born 30 April 1870 at Trimbak", DIS],
        ["Nashik district page (prominent personalities)", "Gives the dates 30 April 1870 &ndash; 16 February 1944; no birthplace given", REP],
    ])
    films = kit.table("Films the district page names", ["Film", "Year"], [
        ["Raja Harishchandra", "1913"], ["Mohini Bhasmasur", "1913"], ["Satyavan Savitri", "1914"],
        ["Lanka Dahan", "1917"], ["Shri Krishna Janma", "1918"], ["Kaliya Mardan", "1919"],
    ])
    return """
    %(fig)s
    <h2 id="who">Who was Dadasaheb Phalke, and what is his Nashik link?</h2>
    <p>The Nashik district page describes Dhundiraj Govind Phalke, popularly Dadasaheb Phalke (30 April 1870 &ndash; 16 February 1944), as an Indian producer-director-screenwriter known as the &ldquo;Father of Indian cinema&rdquo;. It says his debut film, <em>Raja Harishchandra</em> (1913), is now known as India&rsquo;s first full-length feature, and that over a career of about 19 years he made 95 movies and 26 short films %(rep)s. Those counts are the district&rsquo;s and we have not checked them. A second district page says he produced films in a studio set-up at Nashik until 1932 %(rep)s.</p>
    <p>His birthplace is not settled between the sources we read:</p>
    %(birth)s
    <p>We read no primary record, so we state both. The district&rsquo;s pages tie his life and work to Nashik, while Wikipedia names Trimbak, the pilgrimage town covered in our <a href="/blog/trimbakeshwar-to-nashik-distance-route/">Nashik to Trimbakeshwar guide</a>.</p>

    <h2 id="films">Why does Raja Harishchandra matter?</h2>
    <p>A Press Information Bureau release of 29 April 2023 calls <em>Raja Harishchandra</em> &ldquo;India&rsquo;s first feature film&rdquo; and a silent film, and says Phalke was inspired by Raja Ravi Varma&rsquo;s paintings and chose one of the most popular mythological stories; it was a commercial success at the time %(rep)s. The claim is about the first <em>feature</em>; it does not say no moving images existed in India before 1913. The district page lists several other films:</p>
    %(films)s
    <p>The district page also says the Dadasaheb Phalke Award for lifetime contribution to cinema was instituted by the Government of India in 1969 and that a postage stamp with his likeness was issued in 1971 %(rep)s. The National Museum of Indian Cinema, where the 2023 screening took place, is in Mumbai (Peddar Road), not Nashik.</p>

    <h2 id="smarak">What is the Phalke Smarak in Nashik?</h2>
    <p>The district&rsquo;s important-places page describes the Dadasaheb Phalke memorial as within Nashik city on Mumbai Road (NH 3), about 8 km from the Central Bus Stand, spread across 29 acres, with a place for meditation, a conference hall and an exhibition centre that displays Phalke&rsquo;s works, plus a Buddha memorial, a garden and dancing fountains %(rep)s. That page is undated and describes the plan of the site, not what is open today.</p>
    <p>The Times of India reported on 16 November 2025 that the Nashik Municipal Corporation had started a redevelopment project for the memorial under a build-operate-transfer model, with a request for proposals floated for private bidders. It describes the park as set up in 2000&ndash;01 as an amusement and recreation centre, now with the Buddha memorial, a musical fountain, an open-air theatre, exhibition halls and a children&rsquo;s play area, and says the memorial &ldquo;has been in shambles for years&rdquo; %(rep)s. That is the newspaper&rsquo;s description. We do not know what is open today, or the entry fee and timings, so contact the municipal authority before a special trip %(nv)s.</p>
    <p>For a different layer of the same city&rsquo;s history, see our <a href="/blog/pandavleni-caves-history-nashik/">Pandavleni Caves history</a> and <a href="/discover-nashik/pandavleni-caves/">destination page</a>; we have not confirmed how the two sites relate on a map, so plan each as its own stop.</p>
    """ % {"fig": fig, "birth": birth, "films": films, "rep": REP, "dis": DIS, "nv": NV}


SPEC = {
    "path": PATH, "parent": ("Guides", "/blog/"), "label": "History", "published": CHECKED,
    "title": "Dadasaheb Phalke and Nashik: Cinema History Guide",
    "h1": "Before Bollywood: How Dadasaheb Phalke Connected Nashik to Indian Cinema",
    "lede": "What the district and PIB pages say about Phalke, Raja Harishchandra and the Nashik memorial, where sources differ on his birthplace and what is unconfirmed.",
    "desc": "Dadasaheb Phalke and Nashik: Raja Harishchandra (1913), the memorial on Mumbai Road, a birthplace the sources dispute and redevelopment news.",
    "quick": "Dadasaheb Phalke (30 April 1870 to 16 February 1944) is called the Father of Indian cinema, and his 1913 Raja Harishchandra is now known as India's first full-length feature, per the district page. Sources differ on whether he was born in Nashik or Trimbak. The Nashik memorial is being redeveloped, so confirm access first.",
    "hero": ("/img/blog/dadasaheb-phalke-nashik-cinema-history-hero.webp",
             "AI-generated image of a film crew in early-20th-century dress with a vintage hand-cranked camera, filming a staged mythological scene on a studio set.",
             "Illustration: AI-generated image, not a photograph and not a depiction of Phalke, his crew or any real film set."),
    "body": body,
    "faq": [
        ("Was Raja Harishchandra released in 1913?", "The district page gives 1913 for the film and calls it now known as India's first full-length feature. PIB calls it India's first feature film."),
        ("Where was Dadasaheb Phalke born?", "Sources differ: a Nashik district page says Nashik, and Wikipedia says Trimbak. We found no primary record."),
        ("Is the National Museum of Indian Cinema in Nashik?", "No. The PIB release places it at Peddar Road, Mumbai. The Phalke Smarak is Nashik's local memorial."),
        ("Is the Phalke Smarak open now?", "We do not know. The Times of India reported a redevelopment in November 2025. Contact the municipal authority before travelling."),
        ("When is his birth anniversary?", "30 April, according to the district page and PIB."),
        ("What is the Dadasaheb Phalke Award?", "The district page says the Government of India instituted it in 1969 for lifetime contribution to Indian cinema."),
    ],
    "sources": [
        ("Phalke's dates, career, films, the 1969 award and the 1971 stamp", [DIST_PROM]),
        ("The memorial's location, area and facilities; the 'born at Nashik' wording; the studio until 1932", [DIST_PLACES]),
        ("Raja Harishchandra as India's first feature film; the Mumbai museum; the 30 April anniversary", [PIB_PHALKE]),
        ("Birthplace given as Trimbak (secondary source)", [WIKI_PHALKE]),
        ("The November 2025 redevelopment report for the memorial park", [TOI_PHALKE]),
    ],
    "related": [("/blog/pandavleni-caves-history-nashik/", "Pandavleni Caves history"), ("/discover-nashik/pandavleni-caves/", "Pandavleni Caves"),
                ("/blog/heritage-day-trips-near-nashik/", "Heritage day trips"), ("/blog/kalaram-temple-satyagraha-nashik-1930/", "Kalaram Temple Satyagraha")],
}
