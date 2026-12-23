#!/usr/bin/env python3
"""
/kumbh-mela-2027/map/: the painted map of Nashik, Trimbakeshwar and the district.

One full-screen page without the site's header and footer (nt/paths.py: STANDALONE). The page is tools/kumbh-map/page.html; this script
puts in what must not be typed there:

  * the bathing dates and helplines from data/facts.json, the parking table from data/kumbh-map.json
  * the Trimbakeshwar temple notice, only while its update in data/updates.json is live (the browser drops it at the expiry time too)
  * the head (title, share picture, structured data), analytics, and a plain-HTML version of what the map says, for readers and crawlers
    without JavaScript
  * lang/mr.json and lang/hi.json from tools/kumbh-map/text.txt (English, Marathi, Hindi on three lines). A text without a translation
    stops the build.

The pictures in map/img/ are committed files painted by docs/design/kumbh-map (see its README); nothing here changes them.

Usage:  python3 tools/build-kumbh-map.py
        python3 tools/build-kumbh-map.py --preview <folder>    the private design preview: links point to the live site, and the parts
                                                               between "//#if sales" and "//#endif" (paid print files) are kept
"""
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from nt import analytics, content, pagekit, render, store  # noqa: E402
from nt.paths import ROOT, SITE, TOOLS  # noqa: E402
from nt.render import esc  # noqa: E402

PATH = "/kumbh-mela-2027/map/"
SRC = os.path.join(TOOLS, "kumbh-map")
TITLE = "Nashik Kumbh Mela 2027 Map: Ghats, Temples, Parking"
DESC = ("An illustrated map of Nashik and Trimbakeshwar for Kumbh Mela 2027: bathing ghats, temples, parking by arrival road, "
        "and a plan for your snan day.")
SHARE = SITE + PATH + "img/share.jpg"
SHARE_ALT = "Painted map of Panchavati in Nashik with Ramkund on the Godavari and the temples around it"
SNANS = [("kumbh.snan.1", "First Amrut Snan", "nt"), ("kumbh.snan.2", "Second Amrut Snan", "nt"),
         ("kumbh.snan.3.nashik", "Third Amrut Snan", "n"), ("kumbh.snan.3.trimbak", "Third Amrut Snan", "t")]
HELPLINES = "safety.helplines.official"
CALLS = [("108", "Ambulance"), ("1098", "Child helpline"), ("181", "Women’s helpline"), ("104", "Health advice"), ("101", "Fire"),
         ("1077", "Disaster control room")]
WHERE = {"nt": "Nashik and Trimbakeshwar", "n": "Only at Nashik", "t": "Only at Trimbakeshwar"}

CSS = """
main{display:contents}.skip-link{position:absolute;left:8px;top:-60px;z-index:99;background:#fff;color:var(--ind);padding:12px 16px;border-radius:5px;font-weight:700}.skip-link:focus{top:8px}
#src nav{display:flex;flex-wrap:wrap;gap:0 18px;padding:4px 24px 0;border-top:1px solid var(--line)}#src nav a,#src div a[href*=privacy]{display:inline-flex;align-items:center;min-height:44px;font-weight:700}#src nav+details summary{border-top:0}#src summary{min-height:44px;line-height:24px}#lng button{min-height:44px;min-width:42px;text-align:center}#body :is(.note,p) a:not(.main){display:inline-block;padding:10px 0;margin:-6px 0}#gap::before{content:"";position:absolute;inset:-9px}
@media(max-width:379px){#top h1,html:is(:lang(mr),:lang(hi)) #top h1{font-size:17px}}
@media(max-width:760px){#src nav{padding-inline:18px}}
.nt-consent{position:fixed;left:12px;right:12px;bottom:12px;z-index:60;max-width:700px;margin-inline:auto;padding:12px 16px;background:#fff;color:var(--ink);border:1px solid var(--ind);border-radius:8px;box-shadow:0 6px 24px #1a1a2e38;font-size:14px;line-height:1.5;display:flex;flex-wrap:wrap;align-items:center;gap:10px 16px}.nt-consent-text{margin:0;flex:1 1 280px}.nt-consent-actions{display:grid;grid-auto-flow:column;grid-auto-columns:1fr;gap:8px}.nt-consent-actions button{min-height:44px;min-width:120px;padding:0 14px;text-align:center;font-weight:700;color:var(--ind);border:1.5px solid var(--ind);border-radius:5px;background:#fff}
@media(min-width:761px){.nt-consent{left:412px}}@media(max-width:760px){.nt-consent{top:12px;bottom:auto}.nt-consent-actions{width:100%}.nt-consent-actions button{min-width:0}}
/* until the script has run (and without one) the panel holds the same information as plain text */
.js #static{visibility:hidden}html:not(.js),html:not(.js) body{height:auto;overflow:auto}html:not(.js) body{display:block}html:not(.js) #map{position:relative;height:min(60vw,460px);background:#f1eee6 url(img/s.webp) 68% 40%/cover}html:not(.js) #map>*,html:not(.js) :is(#lng,#toran,#grab){display:none}html:not(.js) #panel{position:static;height:auto;box-shadow:none;max-width:760px;margin:auto}html:not(.js) #scr{overflow:visible}
#static h2{margin:26px 0 8px}#static li{margin-bottom:8px}#static ul{padding-left:20px}
"""


def data():
    return store.load("kumbh-map")


def texts():
    """{English: (Marathi, Hindi)} from text.txt, in file order."""
    out = {}
    with open(os.path.join(SRC, "text.txt"), encoding="utf-8") as fh:
        blocks = fh.read().strip().split("\n\n")
    for block in blocks:
        rows = [r for r in block.split("\n") if not r.startswith("#")]
        if not rows:
            continue
        if len(rows) != 3:
            raise SystemExit("ERROR: text.txt: an entry needs three lines (English, Marathi, Hindi): %s" % block[:80])
        en, mr, hi = rows
        if en in out:
            raise SystemExit("ERROR: text.txt has this text twice: %s" % en)
        if any(("{%d}" % k in en) != ("{%d}" % k in t) for k in range(3) for t in (mr, hi)):
            raise SystemExit("ERROR: text.txt: a {number} place is lost in the translation of: %s" % en)
        out[en] = (mr, hi)
    return out


def days(facts):
    """The Amrut Snans as the page wants them: ['2 Aug', 'Monday', 'First Amrut Snan', 'nt', '2027-08-02']. A date that is no longer
    verified or reported is left out rather than shown as if it were certain."""
    out = []
    for fid, name, where in SNANS:
        f = facts[fid]
        if f["status"] in ("verified", "reported") and f.get("value"):
            d = store.parse_dt(f["value"]).date()
            out.append(["%d %s" % (d.day, d.strftime("%b")), d.strftime("%A"), name, where, d.isoformat()])
    return out


def temple_notice(when=None):
    """What the map says about the closed temple. Never says that it is open: when the update is no longer live, it says to check."""
    n = data()["templeNotice"]
    u = next((u for u in content.live_updates(when=when) if u["id"] == n["updateId"]), None)
    until, when = 0, when or store.now()
    if u and u.get("expiresAt") and store.parse_dt(u["publishedAt"]) <= when < store.parse_dt(u["expiresAt"]):
        until = int(store.parse_dt(u["expiresAt"]).timestamp() * 1000)
    return {"until": until, "now": n["now"] if until else "", "then": n["then"]}


def calls(facts):
    f = facts[HELPLINES]
    known = set(re.findall(r"\d+", f["display"] + " " + f.get("notes", "")))
    gone = [n for n, _ in [("112", "")] + CALLS if n not in known]
    if gone:
        raise SystemExit("ERROR: the map shows helpline %s, which fact %s no longer lists" % (", ".join(gone), HELPLINES))
    return [list(c) for c in CALLS]


def places(page):
    """(name, Marathi name, text, guide path, warning) for every place that the page describes in full."""
    row = re.compile(r"""^(?:Object\.assign\(DP,\{)?(\w+):\['([^']+)','([^']+)',-?\d+,-?\d+,'[^']+',-?\d+,-?\d+,[\d.]+,'([^']+)',(?:([SB])\+'([^']+)'|''),'[^']*'(?:,'([^']*)')?""", re.M)
    out, seen = [], set()
    for _id, en, mr, text, base, tail, warn in row.findall(page):
        if en not in seen:
            seen.add(en)
            out.append((en, mr, text, ({"S": "", "B": "/blog/"}[base] + tail) if base else "", warn))
    return out


def static_html(page, facts):
    d = data()
    dates = "".join("<li><strong>%s</strong>: %s. %s.</li>" % (esc(render.fmt_date(x[4], weekday=True)), esc(x[2]), esc(WHERE[x[3]])) for x in days(facts))

    def road(r):
        way = "outer parking at %s, then a shuttle to inner parking at %s" % (r["outer"], r["inner"]) if r["outer"] else "inner parking at %s" % r["inner"]
        return "<li><strong>%s</strong>: %s. %s</li>" % (esc(r["road"]), esc(way), esc("Ghat listed: %s." % r["ghat"] if r["ghat"] else "Ghat not announced yet."))
    roads = "".join("<h3>%s</h3><ul>%s</ul>" % (h, "".join(road(r) for r in d["parking"]["roads"] if r["town"] == t))
                    for t, h in (("n", "To Nashik, Ramkund side"), ("t", "To Trimbakeshwar, Kushavarta side")))
    pl = "".join('<li><strong>%s</strong> (<span lang="mr">%s</span>). %s%s%s</li>' % (
        esc(en), esc(mr), esc(text), " <strong>%s</strong>" % esc(warn) if warn else "", ' <a href="%s">Read the guide</a>' % esc(guide) if guide else "") for en, mr, text, guide, warn in places(page))
    n = temple_notice()
    notice = n["now"] or n["then"]
    return """<div id="static">
<p>%(desc)s The moving map needs JavaScript. Everything below is on it.</p>
<h2>Bathing dates</h2><ul>%(dates)s</ul><p><a href="/blog/kumbh-mela-2027-all-snan-dates/">See all bathing dates</a></p>
<h2>Parking by arrival road</h2><p>Reported from the Kumbh Mela Authority’s directions page, read %(read)s. Police may change this on the day. <a href="/blog/nashik-kumbh-mela-2027-parking-shuttle-bus/">Parking guide</a></p>%(roads)s
<h2>Places on the map</h2><p>Trimbakeshwar Temple: %(notice)s</p><ul>%(places)s</ul>
<h2>Help</h2><p><a href="tel:112">112</a> for any emergency. %(calls)s</p>
<p><a href="/kumbh-mela-2027/">Kumbh Mela 2027 guide</a></p>
</div>""" % {"desc": esc(DESC), "dates": dates, "read": esc(render.fmt_date(facts[d["parking"]["factId"]]["lastCheckedAt"])), "roads": roads,
             "notice": esc(notice), "places": pl, "calls": esc(" · ".join("%s %s" % (n, t) for n, t in calls(facts)))}


def head():
    d = data()
    url = SITE + PATH
    crumbs = [("Home", "/"), ("Kumbh Mela 2027", "/kumbh-mela-2027/"), ("Map", PATH)]
    ld = json.dumps({"@context": "https://schema.org", "@graph": [
        {"@type": "WebPage", "@id": url + "#webpage", "url": url, "name": TITLE, "description": DESC, "isPartOf": {"@id": SITE + "/#website"},
         "publisher": {"@id": SITE + "/#organization"}, "inLanguage": "en-IN", "datePublished": d["published"], "dateModified": d["updated"],
         "primaryImageOfPage": {"@type": "ImageObject", "url": SHARE, "width": 1200, "height": 630}},
        pagekit.breadcrumb_ld(crumbs, PATH)]}, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    return """<title>%(t)s</title>
<meta name="description" content="%(d)s" />
<link rel="canonical" href="%(u)s" />
<meta name="robots" content="index, follow, max-image-preview:large" />
<meta property="og:title" content="%(t)s" /><meta property="og:description" content="%(d)s" /><meta property="og:url" content="%(u)s" />
<meta property="og:type" content="website" /><meta property="og:site_name" content="NashikTourism.com" /><meta property="og:locale" content="en_IN" />
<meta property="og:image" content="%(i)s" /><meta property="og:image:width" content="1200" /><meta property="og:image:height" content="630" /><meta property="og:image:alt" content="%(a)s" />
<meta name="twitter:card" content="summary_large_image" /><meta name="twitter:title" content="%(t)s" /><meta name="twitter:description" content="%(d)s" /><meta name="twitter:image" content="%(i)s" />
<link rel="icon" type="image/x-icon" href="/favicon.ico" /><link rel="icon" type="image/png" sizes="192x192" href="/favicon-192.png" /><link rel="apple-touch-icon" sizes="180x180" href="/apple-touch-icon.png" />
<link rel="manifest" href="/site.webmanifest" /><meta name="theme-color" content="#2D1B69" />
<link rel="preconnect" href="https://fonts.googleapis.com" /><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
<script type="application/ld+json">%(ld)s</script>""" % {"t": esc(TITLE), "d": esc(DESC), "u": url, "i": SHARE, "a": esc(SHARE_ALT), "ld": ld}


def choose(src, sales):
    """Keep one side of every '//#if sales ... //#else ... //#endif' block."""
    out, state = [], None
    for ln in src.split("\n"):
        if ln == "//#if sales":
            if state is not None:
                raise SystemExit("ERROR: page.html: //#if inside //#if")
            state = sales
        elif ln == "//#else":
            state = not state
        elif ln == "//#endif":
            state = None
        elif state is not False:
            out.append(ln)
    if state is not None:
        raise SystemExit("ERROR: page.html: //#if without //#endif")
    return "\n".join(out)


def js(value):
    """JSON that is safe inside a <script> element."""
    return json.dumps(value, ensure_ascii=False, separators=(",", ":")).replace("<", "\\u003c")


def load(name):
    with open(os.path.join(SRC, name), encoding="utf-8") as fh:
        return json.load(fh)


def build(preview=False):
    """(html, {'mr': {...}, 'hi': {...}})"""
    facts = render.facts_index()
    d = data()
    with open(os.path.join(SRC, "page.html"), encoding="utf-8") as fh:
        raw = fh.read()
    page = choose(raw, preview)
    roads = [[r["id"], r["town"], r["road"], r["outer"], r["inner"], r["ghat"]] for r in d["parking"]["roads"]]
    dd, cc, notice = days(facts), calls(facts), temple_notice()
    outline = load("outline.json")
    text = texts()
    typed = [v for r in d["parking"]["roads"] for k, v in r.items() if k not in ("id", "town") and v]
    typed += [c[1] for c in cc] + [w for x in dd for w in (x[0].split(" ")[1], x[1], x[2])] + [d["templeNotice"]["now"], d["templeNotice"]["then"]]
    named = {p[0] for p in places(page)}          # the page itself knows the Marathi name of a place
    lost = sorted({t for t in typed if t not in text and t not in named})
    if lost:
        raise SystemExit("ERROR: tools/kumbh-map/text.txt has no Marathi and Hindi for: %s" % " | ".join(lost))
    idle = [en for en in text if en not in raw and en not in typed]
    if idle:
        raise SystemExit("ERROR: tools/kumbh-map/text.txt has texts that the page does not use (a changed sentence?): %s" % " | ".join(idle))
    used = {en: t for en, t in text.items() if en in page or en in typed}
    statics = static_html(page, facts)
    fill = {"HEAD": '<title>Nashik Kumbh map, design preview</title>' if preview else head(), "CSS": CSS, "STATIC": statics,
            "BASE": js(SITE if preview else ""), "LINES": js(load("lines.json")), "FIND": js({k: [x, y] for k, x, y in load("finds.json")}),
            "RIV": js(outline["RIV"]), "TRI": js(outline["TRI"]), "DIS": js(outline["DIS"]), "CLOSED": js(notice), "DAYS": js(dd),
            "ROADS": js(roads), "CALLS": js(cc), "READ": js(facts[d["parking"]["factId"]]["lastCheckedAt"][:10])}
    for k, v in fill.items():
        if page.count("@@%s@@" % k) != 1:
            raise SystemExit("ERROR: page.html must have @@%s@@ exactly once" % k)
        page = page.replace("@@%s@@" % k, v)
    if not preview and analytics.enabled() and not analytics.excluded(PATH):
        page = page.replace("</body>", analytics.snippet() + "\n</body>")
    return page, {"mr": {en: t[0] for en, t in used.items()}, "hi": {en: t[1] for en, t in used.items()}}


def main():
    preview = "--preview" in sys.argv
    out = sys.argv[sys.argv.index("--preview") + 1] if preview else os.path.join(ROOT, PATH.strip("/"))
    html, lang = build(preview)
    os.makedirs(os.path.join(out, "lang"), exist_ok=True)
    with open(os.path.join(out, "index.html"), "w", encoding="utf-8") as fh:
        fh.write(html)
    for name, d in lang.items():
        with open(os.path.join(out, "lang", name + ".json"), "w", encoding="utf-8") as fh:
            fh.write(js(d))
    print("built %s (%d texts in Marathi and Hindi)" % (out if preview else PATH, len(lang["mr"])))


if __name__ == "__main__":
    main()
