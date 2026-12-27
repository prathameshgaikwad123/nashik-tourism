#!/usr/bin/env python3
"""
/kumbh-mela-2027/stay-directory/ from data/listings.json (empty to start).

Every entry carries a visible Sponsored badge and rel="sponsored nofollow noopener", is never marked Verified, and shows no price
(a listing may not carry one). The page is noindex until it has at least MIN_INDEXABLE entries; while it is noindex it is also
left out of the sitemap by tools/build-sitemap.py, and nothing links to it. From MIN_INDEXABLE entries it is indexable, enters the sitemap and
receives the in-body links in data/contextual-links.json "stayDirectoryLinks" (tools/apply-contextual-links.py).
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from nt import aeo, pagekit, sponsors  # noqa: E402
from nt.paths import DATA  # noqa: E402
from nt.render import esc  # noqa: E402

PATH = "/kumbh-mela-2027/stay-directory/"
MIN_INDEXABLE = 5
AREAS = {"panchavati": "Panchavati / Ramkund", "trimbakeshwar": "Trimbakeshwar", "city": "Central Nashik", "outskirts": "Gangapur / Deolali"}
TYPES = {"dharamshala_ashram": "Dharamshala or ashram", "budget_hotel": "Budget hotel", "mid_hotel": "Mid-range hotel", "premium_hotel": "Premium hotel", "tent_city": "Tent city"}
REQUIRED = ("id", "name", "area", "type", "blurb", "url", "sponsor")
CSS = """    .listing { background: var(--white); border: 1px solid var(--border); border-radius: var(--r-lg); padding: var(--s-5); display: grid; gap: var(--s-2); }
    .listing + .listing { margin-top: var(--s-4); } .listing h3 { font-family: var(--font-display); font-size: 1.1rem; font-weight:600; margin: 0; }
    .listing .meta { color: var(--stone-ink); font-size: 0.88rem; } .listing .sb-note { font-size: 0.90rem; color: var(--stone-ink); margin: 0; }"""


def load():
    with open(os.path.join(DATA, "listings.json"), encoding="utf-8") as fh:
        return json.load(fh)["listings"]


def validate(listings):
    seen = set()
    for l in listings:
        miss = [k for k in REQUIRED if not l.get(k)]
        if miss:
            raise SystemExit("listings.json: %s is missing %s" % (l.get("id") or l.get("name") or "an entry", ", ".join(miss)))
        if l["id"] in seen:
            raise SystemExit("listings.json: duplicate id %s" % l["id"])
        seen.add(l["id"])
        if l["area"] not in AREAS or l["type"] not in TYPES:
            raise SystemExit("listings.json: %s has an unknown area or type" % l["id"])
        if not str(l["url"]).startswith("https://"):
            raise SystemExit("listings.json: %s url must be https" % l["id"])
        if any(w in json.dumps(l, ensure_ascii=False).lower() for w in ("verified", "₹", " rs.", "rs ", "per night", "from rs")):
            raise SystemExit("listings.json: %s mentions verification or a price; neither is allowed in a sponsored listing" % l["id"])


def card(l):
    return ('<article class="listing" id="l-%s" data-sponsored data-sponsor="%s" data-sponsor-content="%s" data-sponsor-placement="stay_listing">%s<h3>%s</h3><p class="meta">%s &middot; %s</p><p>%s</p>'
            '<p><a class="btn btn-outline" href="%s" rel="sponsored nofollow noopener">Visit the property&rsquo;s site</a></p>'
            '<p class="sb-note">Sponsored by %s. Not marked Verified: we have not verified its rates, availability or facilities. '
            '<a href="/editorial-policy/#sponsored">How sponsored listings work</a>.</p></article>'
            % (esc(l["id"]), esc(sponsors.slug(l["sponsor"])), esc(l["id"]), aeo.sponsored_label(), esc(l["name"]), esc(AREAS[l["area"]]), esc(TYPES[l["type"]]), esc(l["blurb"]), esc(l["url"]), esc(l["sponsor"])))


def render(listings):
    validate(listings)
    indexable = len(listings) >= MIN_INDEXABLE
    lede = ("Featured places to stay near Ramkund and Trimbakeshwar. Every listing here is sponsored and labelled as such." if listings else
            "There are no sponsored stays here yet. Compare accommodation by area in our independent Stay Finder or tell us what you need.")
    body = pagekit.page_head("Kumbh Mela 2027 stay directory", lede,
                             crumbs=[("Home", "/"), ("Kumbh Mela 2027", "/kumbh-mela-2027/"), ("Stay directory", None)], eyebrow="Sponsored listings")
    items = "".join(card(l) for l in listings) if listings else \
        ('<div class="empty-state"><h3>Do you run a hotel, guest house or dharamshala?</h3>'
         '<p>Send your property name, area, website and booking contact. We will discuss availability, fees and how a sponsored listing works before publication.</p>'
         '<a class="btn btn-primary" href="/contact/?topic=business_listing#contact-form">Apply for a property listing</a></div>')
    body += """
<section class="sec"><div class="inner">
  <div class="status-notice" role="note"><p class="sn-title">Sponsored listings</p>
  <p>Properties pay for sponsored listings. Listings do not affect our independent guides, rankings or verification status, and none is marked Verified. Prices are not shown: ask the property. <a href="/editorial-policy/#sponsored">How this works</a>. Property owners: see <a href="/advertise/#list-your-property">list your property</a>.</p></div>
  %s
</div></section>
""" % items
    robots = "index, follow, max-image-preview:large" if indexable else "noindex, follow"
    return pagekit.render(PATH, "Kumbh Mela 2027 stay directory (sponsored listings)", "Sponsored stay listings near Ramkund and Trimbakeshwar for Kumbh Mela 2027, each clearly labelled; independent advice is in our where-to-stay guide.",
                          body, crumbs=[("Home", "/"), ("Kumbh Mela 2027", "/kumbh-mela-2027/"), ("Stay directory", PATH)], css=CSS, raw_title=True, robots=robots)


if __name__ == "__main__":
    ls = load()
    pagekit.write(PATH, render(ls))
    print("built %s (%d listings, %s)" % (PATH, len(ls), "indexable" if len(ls) >= MIN_INDEXABLE else "noindex"))
