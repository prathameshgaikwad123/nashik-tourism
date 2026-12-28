"""Shared pieces for the generated guides: the distance data and its tables."""
import json
import os
from urllib.parse import parse_qsl, urlencode, urlsplit, urlunsplit

from nt import aeo
from nt.paths import DATA
from nt.render import esc, ext_link

CHECKED = "2026-11-22"

ROUTE_STYLE = '<link rel="stylesheet" href="/godavari/routes.css" />'


def route_actions(mode_id="by-mode", *, hotel=False, return_planner=False):
    """Trip choices for the ten road guides, with a single tracked booking link on the hub."""
    links = (
        '<nav class="route-actions" aria-label="Plan this journey">'
        + ('<a href="#return-planner">Plan return time</a>' if return_planner else '')
        + '<a href="#%s">Travel options</a>'
        '<a href="/blog/where-to-stay-nashik-kumbh-mela/#stay-finder">Compare stays</a>'
        '<a href="/kumbh-mela-2027/plan-my-trip/#trip-enquiry">Trip enquiry</a>'
        '</nav>\n' % esc(mode_id))
    if hotel:
        booking = aeo.booking_cj_link("Trimbakeshwar", "distance-trimbak", "Search Trimbakeshwar hotels", cls="route-book")
        links += '<div class="route-hotel">\n%s</div>\n' % booking
    return links


def distances():
    with open(os.path.join(DATA, "distances.json"), encoding="utf-8") as fh:
        return json.load(fh)


def ext_link_s(name, url):
    return ext_link(url, esc(name), item="route-source")


def row(rid):
    return next(r for r in distances()["rows"] if r["id"] == rid)


def drive_link(route, label, reverse=False):
    """Use the same endpoints as the measured drive. Maps chooses the current route."""
    url = next(s["url"] for s in route["sources"] if s["url"].startswith("https://www.google.com/maps/dir/"))
    parts = urlsplit(url)
    params = dict(parse_qsl(parts.query))
    if reverse:
        params["origin"], params["destination"] = params["destination"], params["origin"]
    url = urlunsplit(parts._replace(query=urlencode(params)))
    return '<a href="%s">%s</a>' % (esc(url), esc(label))


def src_links(r):
    out = []
    for s in r.get("sources", []):
        out.append(ext_link(s["url"], esc(s["name"]), item="distance-" + r["id"]) if s.get("url") else esc(s["name"]))
    return out


def km_cell(r):
    return '%s<br>%s' % (esc(r["km"]), aeo.claim(r["status"], date=(r.get("measuredOn") or CHECKED), short=True, label=r.get("label")))


def time_cell(r):
    t = esc(r["time"])
    if r["time"] != "Not yet confirmed":
        t += "<br>" + aeo.claim(r["timeStatus"], date=(r.get("measuredOn") if r["timeStatus"] == "verified" else None), short=True, label=r.get("label"))
    return t


ROW_GUIDES = {"station": "/transport/nashik-road-station-to-trimbakeshwar/", "ramkund": "/transport/trimbakeshwar-to-panchavati-ramkund/",
              "shirdi": "/transport/shirdi-to-trimbakeshwar/", "airport": "/transport/nashik-airport-to-trimbakeshwar/",
              "sula": "/transport/trimbakeshwar-to-sula-vineyards/",
              "mumbai": "/transport/mumbai-to-trimbakeshwar/", "pune": "/transport/pune-to-trimbakeshwar/",
              "cbs": "/transport/nashik-cbs-to-trimbakeshwar/", "igatpuri": "/transport/igatpuri-to-trimbakeshwar/"}


def notes_cell(r):
    s = src_links(r)
    out = esc(r["notes"])
    if r["id"] in ROW_GUIDES and not r.get("_no_guide_link"):
        out += '<br><a href="%s">Full guide for this route</a>' % ROW_GUIDES[r["id"]]
    if r.get("liveMapUrl"):
        out += '<br><a href="%s" rel="noopener noreferrer" target="_blank">Check live traffic on Google Maps</a>' % esc(r["liveMapUrl"])
    if s:
        out += '<br><span class="muted">Sources: %s</span>' % "; ".join(s)
    return out


def headline():
    return distances()["headline"]


def other_figures(r):
    """'about 125 km (144 km by a longer route) (Savaari: ...); about 90 km (Kiomoi: ...)': the other published figures, from the row."""
    return "; ".join("%s (%s)" % (esc(o["km"]), ext_link(o["url"], esc(o["name"]), item="route-source")) for o in r.get("otherFigures", []))


def matrix(ids=None, caption="Road distance to Trimbakeshwar from each starting point"):
    rows = distances()["rows"]
    if ids:
        rows = [r for r in rows if r["id"] in ids]
    def row_tr(r):
        c = "" if r["status"] == "verified" else "<!-- VERIFY: %s road distance to Trimbakeshwar (%s, %s): measure on a maps app, then set status verified in data/distances.json. See VERIFY.md -->\n" % (r["id"], r["km"], r["status"])
        return c + '<tr><th scope="row">%s</th><td>%s</td><td>%s</td><td>%s</td><td>%s</td></tr>' % (
            esc(r["origin"]), km_cell(r), time_cell(r), esc(r["cheapest"]), notes_cell(r))
    body = "".join(row_tr(r) for r in rows)
    return ('<div class="table-scroll" tabindex="0" role="region" aria-label="%s">'
            '<table class="key-facts dist-matrix"><caption>%s</caption><thead><tr>'
            '<th scope="col">Starting point</th><th scope="col">By road to Trimbakeshwar</th><th scope="col">Typical drive</th>'
            '<th scope="col">Cheapest public option</th><th scope="col">Notes and sources</th></tr></thead>'
            '<tbody>%s</tbody></table></div>' % (esc("Table: " + caption), esc(caption), body))


def chooser(ids=("cbs", "station", "ramkund"), caption="Which starting point? Road distance to Trimbakeshwar, compared"):
    """A compact answer-first table over the same rows as matrix() (one source: data/distances.json): which figure applies to which start."""
    rows = {r["id"]: r for r in distances()["rows"]}
    labels = {"cbs": "Nashik city (CBS, the Central Bus Stand)", "station": "Nashik Road railway station", "ramkund": "Panchavati and Ramkund"}
    def tr(rid):
        r = rows[rid]
        return '<tr><th scope="row">%s</th><td>%s</td><td>%s</td><td><a href="%s">Guide: %s</a></td></tr>' % (
            esc(labels.get(rid, r["origin"])), km_cell(r), time_cell(r), ROW_GUIDES[rid], esc(labels.get(rid, r["origin"]).split(" (")[0]))
    return ('<div class="table-scroll" tabindex="0" role="region" aria-label="%s">'
            '<table class="key-facts dist-chooser"><caption>%s</caption><thead><tr><th scope="col">If you start from</th><th scope="col">By road to Trimbakeshwar</th>'
            '<th scope="col">Typical drive</th><th scope="col">Route guide</th></tr></thead><tbody>%s</tbody></table></div>'
            % (esc("Table: " + caption), esc(caption), "".join(tr(i) for i in ids)))


def how_we_measured():
    return '<p class="matrix-note"><strong>How we measured.</strong> %s Always check the live route on a maps app for your own starting point.</p>' % esc(distances()["method"])


SIGNUP_LINK = '<p class="matrix-note">Want a message when a Kumbh transport notice changes? See the <a href="/kumbh-mela-2027/#updates-signup">Kumbh 2027 updates</a> sign-up.</p>'
