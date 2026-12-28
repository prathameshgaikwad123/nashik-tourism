"""/blog/harihar-fort-nashik-trek-safety/: a closure and safety guide. Read on 14 Dec 2026: Free Press Journal (20 Aug 2026, order of 19 Aug), Deshdoot (Marathi, same order), the Treks and Trails alerts tracker (checked 8 Dec 2026). No official reopening notice was found. The tracker's post-reopening rules (cap, permission, 2 pm cut-off) are shown as reported by it, not confirmed. Re-read on 28 Dec 2026 with the Free Press Journal reports of 26 June and 17 July, which give the cap, permission and 2 pm rules in force before the closure. No step count, route time or village approach is stated: none was found in a source we read. The forest officer named in the reports is not named here."""
from . import access, kit
from .b08 import CHECKED, REP, NV, DIS, FPJ_HARIHAR, DESHDOOT_HARIHAR, TNT_ALERTS

PATH = "/blog/harihar-fort-nashik-trek-safety/"


def body(fig):
    t = kit.table("Harihar Fort access: what the reports say", ["Item", "What we know", "What to do"], [
        ["Closure order", "The Trimbakeshwar forest range order of 19 August 2026 closed the fort to tourists until further notice", "Do not travel to climb it"],
        ["Reasons given", "Bad weather and safety. Deshdoot lists slippery steps in rain, dense fog, overcrowding, visitors getting lost in the forest and dangerous selfies", "Treat these as ongoing risks, not only a monsoon matter"],
        ["Reopening", "None found: we searched on 28 December 2026, and a trek tracker found none on 8 December", "Ask the forest range office before any plan"],
        ["Rules before the closure", "From June 2026: 300 visitors a day, prior permission, and no entry after 2 pm (Free Press Journal). A trek tracker expects the same rules after reopening", "Ask whether they still apply"],
        ["Tour operators", "A tour taking bookings is not evidence that access is allowed", "Ask for the current order, not a promise"],
    ])
    return """
    %(fig)s
    <h2 id="open">Is Harihar Fort open now?</h2>
    <p><strong>No, not that we can confirm.</strong> Harihar Fort was closed on 19 August 2026 until further notice, and we found no reopening notice when we checked on 28 December 2026. The Free Press Journal reported on 20 August 2026 that the Forest Range Officer of Trimbakeshwar issued an order on 19 August closing Harihar Fort to tourists until further notice, because of adverse weather and safety concerns %(rep)s. Deshdoot (in Marathi) reports the same order and says a legal action can follow if people ignore it %(rep)s.</p>
    %(t)s
    <p>The order was copied to the Trimbakeshwar forester and forest guards, the Joint Forest Management Committee at Harshwadi, and the Kalamurte gram panchayat, so those are the local bodies that would be asked to enforce it %(rep)s. The Free Press Journal adds that recent discussion about large crowds and congestion on the narrow steps is understood to have led to the decision. Some tour and travel pages describe the fort as open or say no permission is needed. None that we read cites an order lifting the closure, so do not rely on them %(nv)s.</p>

    <h2 id="rules">Do you need permission for Harihar Fort?</h2>
    <p>Before the August closure, yes. The Free Press Journal reported on 26 June 2026 that only 300 tourists a day would be allowed, that prior permission was mandatory and that nobody could enter after 2 pm. Groups of more than 20 had to register 72 hours ahead by calling 9420352395 %(rep)s. The same report says selfies, photos and reels were banned near forts and waterfalls, alcohol was banned, and the Joint Forest Management Committee would collect an entry fee; it gives no amount. We do not know whether these rules will return when the fort reopens, so ask for the current order %(nv)s.</p>

    <h2 id="why">Why is Harihar Fort so well known?</h2>
    <p>Deshdoot describes it as a historic fort famous for monsoon scenery and for breathtaking, near-vertical steps %(rep)s. That staircase is the reason for both the fame and the risk. Photographs can make it look shorter or easier than it is, and we have no sourced step count, walking time or gradient, so we give none. This is not a route guide, and a short video is not a safe basis for planning.</p>

    <h2 id="who">Who should think twice, even when it reopens?</h2>
    <p>Choose something else if you are not used to steep, exposed terrain, have balance problems, fear heights, or are travelling with small children. Wet rock, fog, crowding and tiredness make the descent harder than the climb, and the forest department&rsquo;s own reasons for closing point to these hazards. A fit person who likes walking can still be uncomfortable with exposure, so decide before you leave home, not on the steps.</p>

    <h2 id="after">If access is restored</h2>
    <p>Follow whatever order the forest department publishes, including any permission, daily limit or turnaround time. Go in clear, dry weather, take drinking water, food, sun protection and a charged phone, and do not count on mobile signal. Do not overtake or stop for photos on a narrow staircase, and do not try another village or unofficial path to get around a closure. If you are unsure about a local guide, ask the forest range office who is authorised.</p>

    <h2 id="instead">Which other forts near Nashik are open?</h2>
    %(acc)s
    <p>The Nashik West Forest Division also issued guidelines in July 2026 for several nature spots, including Harihar, Brahmagiri and Anjaneri, which our <a href="/blog/anjaneri-hills-trek-guide-nashik/">Anjaneri guide</a> covers. For an outing without a steep climb, see the <a href="/blog/coin-museum-anjaneri-money-history/">Coin Museum</a>, the <a href="/blog/gargoti-museum-sinnar-family-guide/">Gargoti Museum</a> or the <a href="/discover-nashik/things-to-do-in-trimbakeshwar/">things to do in Trimbakeshwar</a>. Do not confuse Harihar with <a href="/blog/salher-fort-unesco-nashik-guide/">Salher</a>, the Nashik fort in the 2025 World Heritage listing. Check access at any of them before you travel.</p>
    """ % {"fig": fig, "t": t, "acc": access.table("harihar"), "rep": REP, "nv": NV, "dis": DIS}


SPEC = {
    "path": PATH, "parent": ("Guides", "/blog/"), "label": "Harihar Fort", "published": CHECKED,
    "title": "Harihar Fort Trek: Closure, Steps and Safety",
    "h1": "Harihar Fort Trek Near Nashik: Closure, Steep Steps and Safety",
    "lede": "What the August 2026 forest order says, why the steps are a safety issue, and how to check before planning a trip.",
    "desc": "Harihar Fort near Trimbakeshwar was closed to tourists by a forest order in August 2026. What reports say, why the steps are risky and what to check first.",
    "quick": "Harihar Fort, in the Trimbakeshwar forest range, is known for near-vertical steps. A forest department order of 19 August 2026 closed it to tourists until further notice, and we found no reopening notice on 28 December 2026. Do not travel to climb it until the forest department confirms access.",
    "hero": ("/img/blog/harihar-fort-nashik-trek-safety-hero.webp",
             "AI-generated image of steep stone steps on a green basalt mountain face.",
             "Illustration: AI-generated image, not a photograph of the fort, a route map or current conditions."),
    "body": body,
    "faq": [
        ("Is Harihar Fort open?", "No, not that we can confirm. A forest order of 19 August 2026 closed Harihar Fort to tourists until further notice, and we found no reopening notice on 28 December 2026. Check with the Trimbakeshwar forest range office."),
        ("Why was Harihar Fort closed?", "Reports give bad weather and safety. Deshdoot lists slippery steps, fog, overcrowding, visitors getting lost and dangerous selfies."),
        ("Is Harihar Fort safe?", "It carries real risk. The steps are steep and exposed, and the reported reasons for the closure include slippery steps, fog, overcrowding and dangerous selfies. Do not climb it while the closure order stands."),
        ("Is Harihar suitable for beginners?", "Not necessarily. The steps are steep and exposed, so choose a less demanding outing first if you are new to hill terrain."),
        ("How many steps are there?", "We have no sourced count, and travel accounts vary. Conditions and the current order matter more than the number."),
        ("Can I visit in the monsoon?", "Only if the forest department allows it. Heavy rain, fog and slippery rock are reasons to postpone, not to push on."),
        ("What are the rules when it reopens?", "Not announced. Before the closure, the Free Press Journal reported a cap of 300 visitors a day, mandatory prior permission and no entry after 2 pm. Ask the forest range office for the current order."),
    ],
    "sources": [("The closure order of 19 August 2026, the reasons, who it was copied to", [FPJ_HARIHAR]),
                ("The same order, reasons listed, steps and legal action (Marathi)", [DESHDOOT_HARIHAR]),
                ("The June 2026 rules: 300 a day, prior permission, 2 pm cut-off, group registration, photo and alcohol bans, entry fee", [access.FPJ_JUNE, access.FPJ_JULY]),
                ("No reopening notice by 8 December 2026, and the cap, permission and 2 pm rule (secondary tracker)", [TNT_ALERTS])],
    "related": [("/blog/anjaneri-hills-trek-guide-nashik/", "Anjaneri Hills guide"), ("/blog/dhodap-fort-nashik-trek-hatti/", "Dhodap Fort trek"),
                ("/blog/ramshej-fort-nashik-trek-history/", "Ramshej Fort"), ("/blog/salher-fort-unesco-nashik-guide/", "Salher Fort"),
                ("/discover-nashik/things-to-do-in-trimbakeshwar/", "Things to do in Trimbakeshwar")],
}
