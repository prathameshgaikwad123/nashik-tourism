"""Three more point-to-point route pages, built on the exact structure of /transport/trimbakeshwar-to-panchavati-ramkund/
(the page that is working): answer-first sentence, by-mode section, 'how long does it really take', Kumbh caveat,
Marathi and Hindi one-liners, a 6-8 question FAQ that matches the visible text, and the distance-table row that links back to the hub.

SOURCING RULE: every distance and time carries Reported / Sources differ / Not yet verified with its source.
Nothing here is marked Verified; that is the human editor's job. The figures come from data/distances.json
(rows shirdi, airport, sula) and from sources that were opened; nothing is derived by adding or subtracting."""
from nt import aeo, articlekit
from nt.render import ext_link

from . import common

SAVAARI = ("Savaari: Shirdi to Trimbakeshwar", "https://www.savaari.com/blog/shirdi/shirdi-to-trimbakeshwar/")


def chip(status):
    return aeo.claim(status, short=True)


def kumbh_section(local):
    """The 'What changes during Kumbh Mela 2027?' body for the new route pages. Every Kumbh statement is read from data/facts.json
    (display text and status), so no Kumbh claim is typed in a page module. `local` is the page's own, non-Kumbh advice."""
    from nt import render
    f = render.facts_index()
    pick = lambda i: "%s %s" % (render.esc(f[i]["display"]), aeo.claim(f[i]["status"], short=True))
    return ("<p>The Simhastha Kumbh Mela is at Ramkund in Nashik and Kushavarta Tirth in Trimbakeshwar; see the <a href=\"/kumbh-mela-2027/#dates\">dates table</a> "
            "for the official Amrut Snan dates, including the third snan on %s (Nashik) and %s (Trimbakeshwar) %s.</p>"
            "<ul><li><strong>Nashik to Trimbakeshwar:</strong> %s</li><li><strong>Parking:</strong> %s</li><li><strong>Rail:</strong> %s</li></ul>"
            "<p>%s Check <a href=\"/kumbh-mela-2027/live-updates/\">live updates</a> before you travel.</p>") % (
        render.esc(f["kumbh.snan.3.nashik"]["display"]), render.esc(f["kumbh.snan.3.trimbak"]["display"]), aeo.claim(f["kumbh.snan.3.nashik"]["status"], short=True),
        pick("kumbh.transport.nashik-trimbak"), pick("kumbh.parking.official"), pick("kumbh.transport.special-services"), local)


def mode_list(items):
    return "<ul>%s</ul>" % "".join("<li><strong>%s</strong> %s</li>" % (k, v) for k, v in items)


def figure():
    """The Trimbakeshwar temple photograph the repo already uses (data/destinations.json), so the sitemap carries an image entry."""
    import json, os
    from nt.paths import DATA
    from nt.render import esc
    d = next(x for x in json.load(open(os.path.join(DATA, "destinations.json"), encoding="utf-8"))["destinations"] if x["slug"] == "trimbakeshwar")
    im = d["images"][0]
    src = "https://res.cloudinary.com/duhuxaukd/image/upload/f_auto,q_auto,c_fill,g_auto,ar_3:2,w_800/" + im["cloudinary"]
    return ('<figure class="route-fig"><img src="%s" alt="%s" width="800" height="533" loading="lazy" decoding="async" />'
            '<figcaption>Trimbakeshwar Temple, the end of the route.</figcaption></figure>' % (src, esc(im["alt"])))


def side_facts(row, extra):
    """The sidebar's facts and their status chips come from the distances.json row, never from text typed in a module."""
    rows = [("Road distance", "%s<br>%s" % (common.esc(row["km"]), common.km_cell(row).split("<br>", 1)[1])),
            ("Time", "%s<br>%s" % (common.esc(row["time"]), aeo.claim(row["timeStatus"], short=True)))]
    rows += extra
    return '<ul class="date-list">%s</ul>' % "".join('<li><span class="dl">%s</span><span class="dv">%s</span></li>' % x for x in rows)


def page(spec):
    things = ("/discover-nashik/things-to-do-in-trimbakeshwar/", "Things to do in Trimbakeshwar")
    if things not in spec["next"]:
        spec = dict(spec, next=list(spec["next"]) + [things])
    row = common.row(spec["row"])
    body = """
    %(intro)s
    %(figure)s

    <h2 id="how-far">%(h_far)s</h2>
    %(table)s
    %(measured)s
    %(far_extra)s

    <h2 id="by-mode">How do you travel from %(a)s to %(b)s: bus, shared jeep, cab or self-drive?</h2>
    %(modes)s

    <h2 id="how-long">How long does it really take?</h2>
    %(long)s%(plan)s

    <h2 id="kumbh">What changes during Kumbh Mela 2027?</h2>
    %(kumbh)s

    <h2 id="mr-hi">Quick answers in Marathi and Hindi</h2>
    <p lang="mr"><strong>%(mr_h)s</strong> %(mr)s</p>
    <p lang="hi"><strong>%(hi_h)s</strong> %(hi)s</p>

    <h2 id="next">What to see and read next</h2>
    %(next)s
""" % {"intro": spec["intro"], "h_far": spec["h_far"], "a": spec["a"], "b": spec["b"], "long": spec["long"], "kumbh": spec["kumbh"], "plan": spec.get("plan", ""),
       "table": common.matrix([spec["row"]], spec["caption"]), "measured": common.how_we_measured(), "far_extra": spec["far_extra"],
       "figure": figure(), "modes": mode_list(spec["modes"]), "mr_h": spec["mr_h"], "mr": spec["mr"], "hi_h": spec["hi_h"], "hi": spec["hi"],
       "next": "<ul>%s</ul>" % "".join('<li><a href="%s">%s</a></li>' % x for x in spec["next"])}
    body += aeo.source_list(spec["sources"])
    side = articlekit.sidebar(
        articlekit.side_card("Key facts", side_facts(row, spec.get("side_extra", []))),
        articlekit.side_links("Related", spec["next"][:4]))
    articlekit.build(spec["path"], title=spec["title"], h1=spec["h1"], lede=spec["lede"], description=spec["desc"],
                     crumbs=articlekit.crumbs_for(spec["crumb"], ("Transport", "/transport/")), body=body, side=side, faq=spec["faq"],
                     quick_actions=common.route_actions(return_planner=spec["row"] == "shirdi"), extra_head=common.ROUTE_STYLE,
                     quick=spec["quick"], published=spec.get("published", "2026-11-30"), topic_label="Transport", about=spec.get("about"))


NEXT_COMMON = [("/blog/trimbakeshwar-to-nashik-distance-route/", "Nashik to Trimbakeshwar distance: the full table"),
               ("/transport/", "Transport hub"),
               ("/kumbh-mela-2027/", "Kumbh Mela 2027 hub"),
               ("/discover-nashik/trimbakeshwar/", "Trimbakeshwar Temple guide")]
