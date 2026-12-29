"""PR G1: /discover-nashik/sula-vineyards/ rebuilt around the questions Google already shows us for.

SOURCING RULE (standing): nothing here is marked Verified. Timings, fees and session times are 'Reported' from Sula's own FAQ page
(https://sulavineyards.com/faq.php, read 8 Dec 2026; the page is undated and still lists a 2025 SulaFest, so it may be out of date).
Fees and timings are read from data/facts.json at build time. Anything no source supports reads 'Not yet verified'.
"""
from nt import aeo, render
from nt.render import esc, ext_link
from . import common
from guides import common as gcommon

_H = gcommon.headline()          # every Trimbakeshwar-to-Sula figure comes from data/distances.json
KM, TIME = _H["sulaKm"], _H["sulaTime"]

CHECKED = "2026-12-08"
PUBLISHED = "2026-11-21"
NV = aeo.claim("not_verified", short=True)
FAQ_URL = "https://sulavineyards.com/faq.php"
SRC = ("Sula Vineyards official FAQ", FAQ_URL)
MAPS = "https://www.google.com/maps/search/?api=1&query=Sula+Vineyards+Nashik"

TITLE = "Sula Vineyards Nashik: Timings, Entry Fee & Tours"
DESCRIPTION = "Sula Vineyards Nashik: opening hours, entry coupon, tour and tasting prices, age and kids rules, best time, and how to reach from Nashik and Trimbakeshwar."
H1 = "Sula Vineyards Nashik: Timings, Entry Fee, Tours and How to Reach"

NAV = [("sula-vineyards-timings", "Timings"), ("sula-vineyards-entry-fee", "Entry fee"), ("sula-wine-tour-and-tasting-prices", "Tour and tasting"),
       ("kids-and-age-rules", "Kids and age"), ("best-time-to-visit-sula-vineyards", "Best time"), ("how-to-reach", "How to reach"),
       ("other-nashik-wineries", "Other wineries"), ("stay-at-sula-vineyards", "Stay")]

FAQS = [("How far is Sula Vineyards from Trimbakeshwar?",     # the other FAQs live in data/destinations.json; this one reads the distance from data/distances.json
         "Our editor's estimate is about %s km, roughly %s by car. It is not a measured route and no source gives it, so check live traffic before you leave. A cab suits a half-day combining both stops. See <a href=\"/transport/trimbakeshwar-to-sula-vineyards/\">Trimbakeshwar to Sula Vineyards</a>." % (KM, TIME))]


def _f(fid):
    return render.facts_index()[fid]


def top():
    box = common.answer_box([
        ("<strong>Timings:</strong> the vineyard is open daily 10:30 am to 10:30 pm; tour and tasting sessions run every hour, up to 7 pm.", "reported", CHECKED),
        ("<strong>Entry:</strong> a coupon of &#8377;600 on weekdays and &#8377;1,000 on weekends and prime days, redeemable at the estate&rsquo;s outlets the same day.", "reported", CHECKED),
        ("<strong>Tour and tasting:</strong> winery tour &#8377;200 weekdays / &#8377;300 weekends; tour with a six-wine tasting &#8377;600 / &#8377;800.", "reported", CHECKED),
        ("<strong>Kids:</strong> Sula&rsquo;s FAQ gives no age or children&rsquo;s rule. Ask the estate before you go.", "not_verified", None),
        ("<strong>From Trimbakeshwar:</strong> about %s km, roughly %s by car. This is our editor&rsquo;s estimate, not a measured route." % (KM, TIME), "not_verified", None),
    ])
    table = common.facts_table([
        ("Vineyard hours", "Daily, 10:30 am to 10:30 pm", "reported", SRC, CHECKED),
        ("Restaurant hours", "12:30 pm to 11:30 pm weekdays; 12 pm to 12 am weekends", "reported", SRC, CHECKED),
        ("Entry coupon", "&#8377;600 weekdays; &#8377;1,000 weekends and prime days", "reported", SRC, CHECKED),
        ("Winery tour", "&#8377;200 weekdays; &#8377;300 weekends and long weekends", "reported", SRC, CHECKED),
        ("Tour and six-wine tasting", "&#8377;600 weekdays; &#8377;800 weekends and long weekends", "reported", SRC, CHECKED),
        ("Personalised tasting", "&#8377;1,500 per person, group of at least four, subject to availability", "reported", SRC, CHECKED),
        ("Tour sessions", "Hourly from 11:30 am (weekdays) or 10:30 am (weekends) up to 7 pm; first come, first served", "reported", SRC, CHECKED),
        ("Address", "Gat 36/2, Govardhan Village, Off Gangapur-Savargaon Rd, Nashik 422222", "reported", SRC, CHECKED),
        ("From Mumbai", "About 180 km, about 4 hours by road", "reported", SRC, CHECKED),
        ("Children and age rules", "Not stated on the FAQ page", "not_verified", ("No source found", None), None),
    ], "Sula Vineyards key facts")
    return ('<section id="sula-key-facts" class="x-top">%s<h2>Sula Vineyards key facts</h2>%s'
            '<p class="prose"><strong>Where this comes from.</strong> Every price and time in the table was read on 8 December 2026 from '
            '<a href="%s" rel="noopener noreferrer" target="_blank">Sula&rsquo;s own FAQ page</a>. That page carries no date and still lists a 2025 festival, so it may be out of date; '
            'we mark it Reported, not Verified. Prices and sessions change, especially on long weekends, so confirm on the day. See <a href="/sources/">our sources</a>.</p></section>'
            % (box, table, FAQ_URL))


def after_history():
    return """      <section id="sula-vineyards-timings">
        <h2>Sula Vineyards timings</h2>
        <p>Sula&rsquo;s FAQ says the vineyard is open every day from 10:30 am to 10:30 pm, and the restaurants from 12:30 pm to 11:30 pm on weekdays and 12 pm to 12 am on weekends %(c)s. Tours and tastings are separate sessions that run every hour, first come first served: from 11:30 am on weekdays and 10:30 am on weekends, with the last session by 7 pm. Registration for the sessions opens at 11 am on weekdays and 10 am on weekends.</p>
        <p>Plan around that: arriving after about 6 pm means you may miss the tour and tasting, though the restaurants and grounds are still open. On long weekends and festival days, expect to register early.</p>
      </section>

      <section id="sula-vineyards-entry-fee">
        <h2>Sula Vineyards entry fee</h2>
        <p>Sula&rsquo;s FAQ says all visitors buy a redeemable coupon at the entry gate: &#8377;600 on weekdays and &#8377;1,000 on weekends and prime days %(c)s. The coupon can be redeemed at any of the estate&rsquo;s outlets the same day, so it works as credit toward food or wine, not as a pure admission charge. This replaces older figures that circulate on travel sites, which the official page does not support.</p>
        <p>You can walk in without a booking and buy at the counter. A prior booking is needed only to stay at one of the estate&rsquo;s resorts.</p>
      </section>

      <section id="sula-wine-tour-and-tasting-prices">
        <h2>Sula wine tour and tasting prices</h2>
        <p>The FAQ lists three experiences %(c)s:</p>
        <ul>
          <li><strong>Winery tour:</strong> &#8377;200 on weekdays, &#8377;300 on weekends and long weekends.</li>
          <li><strong>Wine tasting:</strong> the winery tour followed by a tasting of six flagship wines, &#8377;600 on weekdays, &#8377;800 on weekends and long weekends.</li>
          <li><strong>Personalised tasting</strong> (subject to availability): a guided tour and a tasting of six wines with a cheese platter, &#8377;1,500 per person for a group of at least four.</li>
        </ul>
        <p>These prices are separate from the entry coupon. We have not confirmed whether the coupon is deducted from a tour or tasting; ask at the counter.</p>
      </section>

      <section id="kids-and-age-rules">
        <h2>Are kids allowed in Sula Vineyards?</h2>
        <p>We cannot answer this from a source. Sula&rsquo;s FAQ page does not state a rule for children, and its website opens with an &ldquo;are you old enough to drink?&rdquo; check before showing the site. Whether children can join the vineyard walk, the grounds or the restaurants, and from what age, is not stated, so we cannot confirm it %(nv)s. Ask the estate before you bring a child, and carry photo ID if you plan to taste; the legal drinking age in Maharashtra is set by the state, not by the estate.</p>
        <p>The FAQ does say the vineyard is pet friendly, with a designated area, while the restaurants, the tasting room and some resort options are not.</p>
      </section>

      <section id="best-time-to-visit-sula-vineyards">
        <h2>Best time to visit Sula Vineyards</h2>
        <p>Sula&rsquo;s FAQ says the vineyards are &ldquo;beautiful all year around&rdquo; and that each season gives a different experience, with green rows and a full Gangapur lake as the draw %(c)s. We have no official statement on a single best month.</p>
        <p>Coming for the grapes? Our <a href="/blog/nashik-grape-harvest-season-2027/">Nashik grape harvest season guide</a> looks at the months. Making a day of it together? See <a href="/blog/romantic-things-to-do-nashik-couples/">places to visit in Nashik for couples</a>.</p>
        <p>For how Nashik became a wine region, see <a href='/blog/why-nashik-wine-capital-india/'>why Nashik is the wine capital</a>. General planning, not an official rule: the cooler months after the monsoon are the most comfortable for being outdoors, the rains turn the hills green, and weekday afternoons are usually quieter than weekends. SulaFest is the estate&rsquo;s wine and music festival. The only date on Sula&rsquo;s FAQ is a 2025 one, so we publish no SulaFest date for 2027 and have no source for harvest-season dates. See our <a href="/blog/best-time-to-visit-nashik/">month-by-month Nashik guide</a>.</p>
      </section>

      <section id="other-nashik-wineries">
        <h2>Other wineries in Nashik</h2>
        <p>Sula is the best known, not the only one. Travel press names York Winery, Soma Vine Village, Grover Zampa and Vallonne as other estates that open to visitors %(r)s. Wikipedia cites a figure of 22 wineries in Nashik in 2013. We list names only: we have not checked these estates&rsquo; hours, prices or tours, so confirm with each one. The same Business Standard piece describes Sula, York and Soma Vine Village as lying on one short stretch of road by Gangapur Lake, which makes a multi-winery day easier than driving between distant estates.</p>
        <p>Source: <a href="https://www.business-standard.com/article/beyond-business/on-a-wine-trail-in-nashik-115012301431_1.html" rel="noopener noreferrer" target="_blank">Business Standard, &ldquo;On a wine trail in Nashik&rdquo;</a>. Search-result summary read 8 December 2026; the article was not opened in full.</p>
      </section>

      <section id="stay-at-sula-vineyards">
        <h2>Nashik vineyard stay: where to stay near Sula</h2>
        <p>Sula&rsquo;s FAQ describes <strong>The Source at Sula</strong>, a boutique vineyard hotel with 56 rooms, and <strong>Beyond</strong>, which it places about 5 km ahead of the vineyard on the backwaters of Gangapur Lake, with a three-bedroom Sky Villa. Stays need a prior booking through Sula, and we do not publish room rates or availability. Sula&rsquo;s site also lists a third property, The Haven; we have not read its details. For the Kumbh period, see our <a href="/blog/where-to-stay-nashik-kumbh-mela/">where to stay in Nashik for Kumbh Mela</a> guide.</p>
      </section>
""" % {"c": aeo.claim("reported", short=True), "nv": NV, "r": aeo.claim("reported", short=True)}


def reach():
    return """        <h3>How to reach Sula Vineyards from Nashik CBS, Nashik Road and Trimbakeshwar</h3>
        <p>Sula&rsquo;s address is Gat 36/2, Govardhan Village, off Gangapur-Savargaon Road, Nashik 422222 (from its FAQ). It is on the Gangapur Lake side of the city. We have no sourced road distance or bus route from the Nashik CBS or Nashik Road station to Sula, and we do not work one out by arithmetic. A cab or auto from the city is the usual way; agree the fare first, and <a href="%(maps)s" rel="noopener noreferrer" target="_blank">check the route and live traffic on Google Maps</a>.</p>
        <ul>
          <li><strong>From Nashik Road station:</strong> take a cab or auto into the city side of Gangapur Road. See the <a href="/transport/">Nashik transport guides</a> for stations and stands.</li>
          <li><strong>From Trimbakeshwar:</strong> about %(km)s km, roughly %(tm)s by car, our editor&rsquo;s estimate and not a measurement; see <a href="/transport/trimbakeshwar-to-sula-vineyards/">Trimbakeshwar to Sula Vineyards</a>.</li>
          <li><strong>From Mumbai:</strong> about 180 km, about 4 hours by road, says Sula&rsquo;s FAQ. The nearest airports it names are Mumbai, Nashik (Ozar) and Shirdi.</li>
        </ul>
        <p>A trip to Sula pairs with a temple day: see <a href="/discover-nashik/trimbakeshwar/">the Trimbakeshwar temple guide</a> and the <a href="/blog/nashik-2-day-itinerary/">two-day Nashik itinerary</a>.</p>""" % {"maps": MAPS, "km": KM, "tm": TIME}


def stay():
    return ""


def kumbh_changes():
    return ""


def article_ld(url_path, modified, image=None):
    return aeo.article_ld(url_path, "Sula Vineyards Nashik: timings, entry fee, tours and how to reach", DESCRIPTION, PUBLISHED, modified, image,
                          about={"@id": "https://nashiktourism.com" + url_path + "#attraction"})
