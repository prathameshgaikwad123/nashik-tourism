"""/blog/how-nashik-got-its-name-history/: an etymology explainer. Read: three Nashik district pages (about the district, history, tourism). The pages differ on dates, which is shown in a Sources differ table. The Nashik Municipal Corporation pages could not be opened, so a date the draft attributed to them is not used. No hill is named and no historian is cited."""
from . import kit
from .b08 import CHECKED, REP, NV, DIS, DIST_ABOUT, DIST_HISTORY, DIST_TOURISM, DIST_POI

PATH = "/blog/how-nashik-got-its-name-history/"


def body(fig):
    t = kit.table("How Nashik got its name: where the district pages differ", ["Question", "What the pages say"], [
        ["Where does the name come from?", "Two explanations: the Sanskrit nasika (nose) in the Ramayana story, and nine peaks (Nav Shikhan). The about page calls the Ramayana view more popular. The tourism page says many scholars find the nine-peaks view more plausible"],
        ["When was the name Gulshanabad given?", "1487 under Mughal rule (history page, narrative) or 1615 when the Mughals captured the city (history page, timeline)"],
        ["When did Nashik return as the name?", "1734, when Gulshanabad was given the name Nashik (history page, timeline), or 1818, when the Peshwas took control (history page, narrative)"],
        ["Nasik or Nashik?", "The about page says the Government of Maharashtra changed Nasik to Nashik, and gives no date"],
    ])
    return """
    %(fig)s
    <h2 id="ramayana">The Ramayana explanation</h2>
    <p>The Nashik district tourism page says that, according to legend, Rama, Sita and Lakshmana stayed in the forests near here, then called Janasthana, and that the episode in which Lakshmana cut off Shurpanakha&rsquo;s nose (Sanskrit <em>nasika</em>) is believed to explain the city&rsquo;s name %(rep)s. The history page tells the same story, and the about page calls this the more popular of two opinions %(rep)s. It is a tradition tied to a living pilgrimage landscape, and a tradition about a place name does not prove when or how the word entered use.</p>

    <h2 id="nine">The nine-peaks explanation</h2>
    <p>The about page gives a second reading: the Godavari flows through nine hills, <em>Nav Shikhan</em>, and the Sanskrit <em>shikha</em> means hill or peak, so Nav Shikha became Nashik %(rep)s. The tourism page adds that a Marathi proverb records that the city was settled on nine peaks, and says that according to many scholars this is the more plausible origin %(rep)s. The two district pages do not rank the explanations the same way, and we have found no early linguistic record that settles it. The sources do not list the nine hills, so we do not guess them.</p>
    %(t)s

    <h2 id="names">Other names, and when they changed</h2>
    <p>The about page lists five names for the city and area: Janasthan, Trikantak, Gulshanabad, Nasik and Nashik %(rep)s. The history page has Trikantak in one age, Janasthana in the next, and Navashikh or Nashik later, and says Nashik was known as Panchavati before the Ramayana period %(rep)s. On the dates, the history page gives different years in its narrative and in its timeline, as the table shows %(dis)s. We do not know which date is right, so we give both. A precise timeline of every name would need gazetteers, inscriptions and dated records.</p>
    <p>Panchavati has a separate explanation: the district site says it comes from <em>panch</em>, five, and <em>vati</em>, banyan, after five banyan trees %(rep)s. Names often differ by language, ruler and record, and an old spelling is not necessarily a different settlement.</p>

    <h2 id="today">Seeing the story in today&rsquo;s Nashik</h2>
    <p>Panchavati and the Godavari ghats are where these stories meet the city. They are working places of worship, so visit respectfully and listen to more than one account. For a shrine visit, see our <a href="/blog/sita-gufa-nashik-ramayana-visitor-guide/">Sita Gufa guide</a>, and for the wider walk, the <a href="/discover-nashik/panchavati/">Panchavati guide</a> and <a href="/blog/ramkund-ghat-nashik-guide/">Ramkund guide</a>. This article is about the name, so it does not repeat them.</p>
    """ % {"fig": fig, "t": t, "rep": REP, "nv": NV, "dis": DIS}


SPEC = {
    "path": PATH, "parent": ("Guides", "/blog/"), "label": "How Nashik got its name", "published": CHECKED,
    "title": "How Nashik Got Its Name: Nasika, Nine Peaks, History",
    "h1": "How Did Nashik Get Its Name? The Ramayana, Nine Peaks and Older City Names",
    "lede": "The two explanations on the district&rsquo;s own pages, the older names the city carried, and where those pages disagree on dates.".replace("&rsquo;", "’"),
    "desc": "How Nashik got its name: the Ramayana nasika story, the nine-peaks Nav Shikhan view, older names like Gulshanabad, and where district pages differ on dates.",
    "quick": "District pages give two explanations for the name. One links it to the Sanskrit nasika, meaning nose, in the Ramayana. The other says it comes from nine peaks, Nav Shikhan. Neither is proven, and the pages disagree on when older names like Gulshanabad were used.",
    "hero": ("/img/blog/how-nashik-got-its-name-history-hero.webp",
             "AI-generated image of river ghats and a temple skyline at sunset under a banyan tree.",
             "Illustration: AI-generated image inspired by Nashik, not a historical photograph."),
    "body": body,
    "faq": [
        ("What does nasika mean?", "It is the Sanskrit word for nose. The district tourism page links it to the Ramayana episode of Lakshmana and Shurpanakha."),
        ("Does Nashik mean nine hills?", "One district page offers nine peaks, Nav Shikhan, as an origin. It is an explanation, not a proven literal meaning."),
        ("Which explanation is right?", "The district pages do not agree on which is likelier, and we found no early record that settles it."),
        ("What was Nashik called before?", "The district about page lists Janasthan, Trikantak, Gulshanabad, Nasik and Nashik. The history page says it was known as Panchavati before the Ramayana period."),
        ("Is Nasik a different city?", "No. The about page says the Government of Maharashtra changed the spelling Nasik to Nashik."),
        ("When did the city become Nashik again?", "The history page gives 1734 in its timeline and 1818 in its narrative. We do not know which is correct."),
    ],
    "sources": [("Two explanations, five names and the spelling change", [DIST_ABOUT]),
                ("Gulshanabad and Nashik dates, both versions, Ramayana story, Panchavati before the Ramayana", [DIST_HISTORY]),
                ("The nasika view, the nine-peaks proverb and the scholars&rsquo; remark".replace("&rsquo;", "’"), [DIST_TOURISM]),
                ("Panchavati named for five banyans", [DIST_POI])],
    "related": [("/blog/sita-gufa-nashik-ramayana-visitor-guide/", "Sita Gufa"), ("/discover-nashik/panchavati/", "Panchavati guide"),
                ("/blog/ramkund-ghat-nashik-guide/", "Ramkund guide"), ("/blog/kalaram-temple-satyagraha-nashik-1930/", "Kalaram Temple"),
                ("/blog/is-nashik-worth-visiting/", "Is Nashik worth visiting?")],
}
