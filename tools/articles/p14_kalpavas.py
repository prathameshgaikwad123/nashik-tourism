"""/blog/kalpavas-nashik-kumbh-mela/: what kalpavas is, as the Authority describes it, and what is not known about 2027 arrangements."""
from . import kit
from .b02 import CHECKED, REP, NV, KALPAVAS, NTKMA_SAFETY

PATH = "/blog/kalpavas-nashik-kumbh-mela/"


def body(fig):
    terms = kit.table("Kalpavas and related terms: what each refers to", ["Term", "What it refers to"], [
        ["Kalpavas", "A vow to live simply beside the river for the period of the Mela, as the Authority describes it"],
        ["Parvakal", "The festival period; the Authority says some devotees take the Nashik vow &ldquo;for the entire parvakal&rdquo;"],
        ["Sadhugram", "A temporary township where akhadas and sadhus stay (see our <a href=\"/blog/sadhugram-nashik-kumbh-mela-2027-visitor-guide/\">Sadhugram guide</a>)"],
        ["An ordinary pilgrimage", "A visit for darshan or a ritual bath, with no long-stay vow"],
    ])
    return """
    %(fig)s
    <h2 id="what-is-kalpavas">What is kalpavas at the Kumbh Mela?</h2>
    <p>The Nashik&ndash;Trimbakeshwar Kumbh Mela Authority describes kalpavas as staying on the riverbank during the period of the Mela and living simply: bathing a fixed number of times a day, eating only one meal a day, practising <em>japa</em> and meditation, and performing acts of charity %(rep)s. It calls this an old tradition connected with the Kumbh. The Authority&rsquo;s page does not set out a rule book, so we do not either: what a particular devotee keeps is a matter for their own tradition and teacher.</p>
    <p>The point of the practice is intention. Staying near a river because a hotel is convenient is not the same as undertaking a vow, and a vow does not need a long stay by the river to be sincere. That is why kalpavas explains something a calendar of bathing dates cannot: for some participants, the weeks between the big days are themselves the pilgrimage.</p>

    <h2 id="kalpavas-in-nashik">Is kalpavas in Nashik the same as at Prayagraj?</h2>
    <p>The Authority says kalpavas is especially famous at the Magh Mela of Prayagraj, and adds that in Nashik too, some devotees and sadhus take a vow to live on the banks of the Godavari for the entire <em>parvakal</em> %(rep)s. That supports a relationship between the two, not a claim that the duration, the daily routine or the arrangements are the same. We have found no official description of what a Nashik kalpavas involves in 2027, such as plots, dates or rules %(nv)s.</p>

    <h2 id="terms">Kalpavas, parvakal and Sadhugram: what is the difference?</h2>
    %(terms)s
    <p>These are not accommodation categories. A public camp or lodge booking does not make a stay kalpavas, and a Sadhugram existing does not mean an independent visitor can walk in or stay there. For the stay options that are on offer, see <a href="/blog/dharamshalas-ashrams-nashik-kumbh-2027/">dharamshalas and ashrams for Kumbh 2027</a>.</p>

    <h2 id="planning">If you are thinking of a long devotional stay</h2>
    <p>A long stay needs a different plan from a day trip. Ask the host or institution who will accept an individual pilgrim, whether meals are included, whether there is safe drinking water, toilets and a route to medical help, which dates they can actually give you, and what the cancellation terms are. Do not rely on an online package that says a particular stay is universally required for kalpavas: the Authority does not say so.</p>
    <p>A vow does not override safety. The Authority&rsquo;s safety guidelines say the Godavari can rise within hours, that ghats may be closed at short notice, and that if a ghat is closed or the water is high you should not enter the river, even on your planned snan day %(rep)s. Restrictive eating or long bathing routines may not suit everyone; take medical advice if you have a health condition. If you are elderly or travelling with children, read our <a href="/kumbh-mela-2027/elderly-children-wheelchair-guide/">elderly, children and wheelchair guide</a>.</p>

    <h2 id="not-known">What is not yet known</h2>
    <p>We have found no official booking process, designated area, tariff or standard duration for kalpavas at the 2027 Mela %(nv)s. The Authority&rsquo;s explanation of the practice is not evidence that such a system exists. For dates, see <a href="/blog/kumbh-mela-2027-all-snan-dates/">all snan dates</a>; for the choice of bathing site, see <a href="/kumbh-mela-2027/ramkund-or-trimbakeshwar-snan/">Ramkund or Trimbakeshwar</a>. This page is a cultural explainer, not religious instruction.</p>
    """ % {"fig": fig, "terms": terms, "rep": REP, "nv": NV}


SPEC = {
    "path": PATH, "parent": ("Guides", "/blog/"), "label": "Kumbh Mela", "published": CHECKED,
    "title": "What Is Kalpavas at Kumbh Mela? Nashik Explained",
    "h1": "What Is Kalpavas at Kumbh Mela? The Tradition in Nashik",
    "lede": "What the Authority says kalpavas is, how it relates to Prayagraj, and what is not known about arrangements for a long devotional stay in 2027.",
    "desc": "Kalpavas at the Nashik Kumbh Mela: what the Authority says the vow involves, kalpavas versus Sadhugram, and what is not known about 2027 stays.",
    "quick": "Kalpavas is a vow to live simply beside the river for the period of the Mela. The Authority describes one meal a day, set baths, japa, meditation and charity, and says some devotees and sadhus keep it on the Godavari in Nashik. It is not required of visitors, and no 2027 booking system has been found.",
    "hero": ("/img/blog/kalpavas-nashik-kumbh-mela-hero.webp",
             "AI-generated image of devotees in simple robes seated at a riverside camp with tents and saffron flags at sunset, with temples across the water.",
             "Illustration: AI-generated image, not a photograph of a real person, camp or place."),
    "body": body,
    "faq": [
        ("Is kalpavas compulsory at the Nashik Kumbh?", "No. The Authority describes it as a vow some devotees take, not a requirement for visitors. Most pilgrims come for darshan or a ritual bath and do not undertake it."),
        ("What does kalpavas involve?", "The Authority describes living simply on the riverbank for the Mela period, bathing a fixed number of times a day, one meal a day, japa and meditation, and acts of charity. Individual practice follows the devotee's own tradition."),
        ("Is kalpavas the same as staying in Sadhugram?", "No. Kalpavas is a vow; Sadhugram is a temporary township for akhadas and sadhus. A visitor cannot assume they may enter or stay in one."),
        ("Can I take up kalpavas for just a few days?", "We have found no official rule on duration for Nashik. The Authority speaks of some devotees keeping it for the entire parvakal. Ask your own teacher or institution what your vow requires."),
        ("Can I book a kalpavas stay for 2027?", "We have not found an official booking system, designated area or tariff. Use the Authority's site for current notices and ask any host directly about dates and terms."),
        ("Where do I check current arrangements?", "On the Authority's website and its live notices, and with any religious institution or host you plan to stay with. Do not rely on an unofficial package."),
    ],
    "sources": [
        ("What kalpavas involves; its link to Prayagraj's Magh Mela; some devotees and sadhus taking the vow on the Godavari for the entire parvakal", [KALPAVAS]),
        ("The Godavari can rise within hours; ghats may close at short notice; do not enter the river if a ghat is closed or the water is high", [NTKMA_SAFETY]),
    ],
    "related": [("/blog/dharamshalas-ashrams-nashik-kumbh-2027/", "Dharamshalas and ashrams"), ("/blog/sadhugram-nashik-kumbh-mela-2027-visitor-guide/", "Sadhugram guide"),
                ("/kumbh-mela-2027/", "Kumbh Mela 2027 hub"), ("/kumbh-mela-2027/elderly-children-wheelchair-guide/", "Elderly, children and wheelchair guide")],
}
