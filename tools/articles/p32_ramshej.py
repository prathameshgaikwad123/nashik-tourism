"""/blog/ramshej-fort-nashik-trek-history/: Ramshej fort. Tourism, Zilla Parishad, one news report and Wikipedia; the siege outcome is shown as 'Sources differ'; trail data from Maharashtra Tourism and, since 28 December 2026, Trekshitiz (a trekkers' website)."""
from . import access, kit
from .b04 import CHECKED, REP, NV, DIS, NTKMA_SAFETY, ZP_DINDORI, MT_NASHIK, LOKSATTA_RAMSHEJ, WIKI_RAMSEJ

PATH = "/blog/ramshej-fort-nashik-trek-history/"


def body(fig):
    siege = kit.table("The siege of Ramshej: what the sources say", ["Source", "What it says", "Status"], [
        ["Maharashtra Tourism", "Maratha warriors resisted Aurangzeb's forces for over six years during Sambhaji's rule", REP],
        ["Wikipedia (secondary source)", "A siege from April 1682 to 1688, about six and a half years; the article lists the overall result as a Mughal victory", DIS],
        ["Whether the fort held, and how it ended", "Accounts differ, so we do not give an outcome", DIS],
    ])
    plan = kit.table("Planning the walk", ["Question", "What we can say"], [
        ["How long is the climb?", "About an hour: Maharashtra Tourism says nearly an hour, and Trekshitiz says one hour from Ashewadi"],
        ["Where does the path start?", "Ashewadi village, near Ashewadi Phata on the Nashik&ndash;Peth road. The path leaves from behind the village, with the fort on your left (Trekshitiz)"],
        ["Can you go by bus?", "Trekshitiz says to take a Peth bus from Nashik CBS, get off at Ashewadi Phata and walk a few minutes. Check times with MSRTC"],
        ["Is there an entry fee or parking?", "Not verified"],
        ["What should you carry?", "Water, sturdy shoes, sun protection and a charged phone"],
        ["When should you turn back?", "If rain, slippery rock, poor visibility or tiredness makes the path unsafe"],
    ])
    return """
    %(fig)s
    <h2 id="open">Is Ramshej Fort open now?</h2>
    <p>We found no closure order for Ramshej when we checked on 28 December 2026, but we also found no official page that confirms it is open %(nv)s. Ask at Ashewadi village before you climb, and go in daylight and dry weather.</p>
    %(acc)s

    <h2 id="where">Where is Ramshej Fort?</h2>
    <p>The Nashik Zilla Parishad&rsquo;s Dindori page describes Ramshej (also written Ramsej) as a small fort about 10 km from Dindori in Nashik district %(rep)s. A Loksatta report of 9 December 2024 places it north of Nashik, along the Peth road, and calls it a historic fort close to the city %(rep)s. We found no road distance from central Nashik, so check your route on a map. Maharashtra Tourism lists Ramshej among the district&rsquo;s hill forts and says it is famously known as a stopover of Lord Ram on his way to Lanka, and that a small temple dedicated to Ram stands on the way up %(rep)s. The Ram link is local tradition, separate from the historical account.</p>

    <h2 id="history">Why is it historically significant?</h2>
    <p>Maharashtra Tourism says the fort was the battleground where Maratha warriors resisted Aurangzeb&rsquo;s forces for over six years during the rule of Sambhaji. Wikipedia&rsquo;s article on the siege gives April 1682 as the start and says the fort had been part of the Maratha kingdom since the early 1670s. The two do not agree on how it ended, and we read no primary history, so we do not give a verdict or troop numbers %(dis)s.</p>
    %(siege)s
    <p>Without precise figures, the ruins still show how a modest hill fort could draw a long campaign. Compare other forts in the district in our <a href="/blog/salher-fort-unesco-nashik-guide/">Salher</a> and <a href="/blog/anjaneri-hills-trek-guide-nashik/">Anjaneri</a> guides; they are separate places with their own histories.</p>

    <h2 id="plan">Where does the Ramshej trek start, and how long is it?</h2>
    %(plan)s
    <p>Trekshitiz rates the fort as medium difficulty %(rep)s. We found no sourced trail length or fee, so none is given %(nv)s. The Kumbh Mela Authority&rsquo;s safety guidance for the district says not to climb hills at night, during rain or alone, and to stay on marked paths, and that monsoon slopes become slippery %(rep)s. We suggest following the same rules at any fort: go early in dry weather and return in daylight, go in a group, consider a local guide on a first visit, and stay away from cliff edges and unstable masonry.</p>

    <h2 id="protect">How can you help protect the site?</h2>
    <p>Loksatta reported that a fort-conservation group held its 201st conservation drive at Ramshej, clearing the footprints of soldiers&rsquo; houses of thorny bushes, restacking loose stones and collecting four sacks of plastic bottles and rubbish %(rep)s. Take your rubbish back, do not climb fragile masonry, carve names or leave flags and decorations on structures, and contact a recognised conservation group if you want to volunteer rather than doing your own repairs.</p>
    """ % {"fig": fig, "siege": siege, "plan": plan, "rep": REP, "dis": DIS, "nv": NV, "acc": access.table("ramshej")}


SPEC = {
    "path": PATH, "parent": ("Guides", "/blog/"), "label": "Heritage", "published": CHECKED,
    "title": "Ramshej Fort Trek, Nashik: Start Point, Time and History",
    "h1": "Ramshej Fort Near Nashik: A Hill Walk Through Maratha History",
    "lede": "What state tourism, the Zilla Parishad, a news report and a history article say about Ramshej, where the sources differ, and how to plan a safe visit.",
    "desc": "Ramshej (Ramsej) Fort near Nashik: is it open, where the trek starts, the one-hour climb, going by bus, safety, and the long Maratha-Mughal siege.",
    "quick": "Ramshej (Ramsej) is a small hill fort in Nashik district, about 10 km from Dindori per the Zilla Parishad, known for a long Maratha-Mughal siege from 1682. The climb takes about an hour from Ashewadi village on the Peth road. We found no closure order on 28 December 2026, but check locally before you go.",
    "hero": ("/img/blog/ramshej-fort-nashik-trek-history-hero.webp",
             "AI-generated image of a green hilltop with fort walls on the summit, a rocky path climbing the slope and a lake and hills in the distance.",
             "Illustration: AI-generated image, not a photograph of Ramshej and not an accurate depiction of its structures."),
    "body": body,
    "faq": [
        ("Is Ramshej Fort open now?", "We found no closure order for Ramshej on 28 December 2026, but no official page confirms that it is open. Ask at Ashewadi village before you climb."),
        ("Where does the Ramshej Fort trek start?", "At Ashewadi village, near Ashewadi Phata on the Nashik–Peth road, according to the trekkers' website Trekshitiz."),
        ("Where is Ramshej Fort?", "In Nashik district, about 10 km from Dindori according to the Zilla Parishad, and along the Peth road north of Nashik according to Loksatta."),
        ("How long is the climb?", "About an hour. Maharashtra Tourism says nearly an hour, and Trekshitiz says one hour from Ashewadi and rates it medium."),
        ("How long was the siege?", "Maharashtra Tourism says over six years; Wikipedia gives April 1682 to 1688. Accounts differ on the end, so we state no outcome."),
        ("Is Ramshej the same as Salher Fort?", "No. They are separate forts in Nashik district."),
        ("Is there an entry fee or parking?", "We found none sourced. Check locally before you go."),
        ("Can I visit in the monsoon?", "The Authority says monsoon slopes become slippery and advises against hill climbs in rain. Take extra care or wait for dry weather."),
    ],
    "sources": [
        ("Ramshej as a small fort about 10 km from Dindori", [ZP_DINDORI]),
        ("Ramshej among the district's hill forts; the Ram tradition; the hour-long ascent; the six-year resistance", [MT_NASHIK]),
        ("The fort's location along the Peth road and the conservation drive (December 2024)", [LOKSATTA_RAMSHEJ]),
        ("The start at Ashewadi, the bus from Nashik CBS, the one-hour climb and the medium rating (trekkers' website)", [access.TREKSHITIZ_RAMSHEJ]),
        ("The siege's start in April 1682, its duration and its listed result (secondary source)", [WIKI_RAMSEJ]),
        ("Hill-safety advice for Nashik district (night, rain, alone, marked paths; monsoon slopes)", [NTKMA_SAFETY]),
    ],
    "related": [("/blog/salher-fort-unesco-nashik-guide/", "Salher Fort"), ("/blog/anjaneri-hills-trek-guide-nashik/", "Anjaneri trek guide"),
                ("/blog/heritage-day-trips-near-nashik/", "Heritage day trips"), ("/blog/best-time-to-visit-nashik/", "Best time to visit Nashik")],
}
