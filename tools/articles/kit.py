"""Shared pieces for the Kumbh articles batch (PR E).

Every status chip is read from data/facts.json (aeo.claim with the fact's own status), never typed. Prose carries a
figure only where a fact or a cited official page supports it; a gap is written as "Not yet announced".
"""
import os
import struct

from nt import aeo, articlekit, render, store
from nt.paths import ROOT, SITE
from nt.render import esc, ext_link

TODAY = "2026-12-01"
PORTAL = "https://simhasthamahakumbh.maharashtra.gov.in/"
NTKMA_FAQ = ("NTKMA official FAQ", PORTAL + "faqs")
NTKMA_ACCESS = ("NTKMA: Accessibility Guidance", PORTAL + "accessibility-guidance")
NTKMA_PARKING = ("NTKMA: Directions to Ghats and Parking", PORTAL + "directions-to-ghats-and-parking")
NTKMA_PARIKRAMA = ("NTKMA: Parikrama and Pilgrimage Routes", PORTAL + "parikrama-and-pilgrimage-routes")
NTKMA_AKHADA = ("NTKMA: What is an Akhada", PORTAL + "what-is-an-akhara")
NTKMA_SNAN = ("NTKMA: Amrut Snan Calendar 2027", PORTAL + "amrut-snan-calendar-2027")
NTKMA_GHATS = ("NTKMA: Ghat Register and Significance", PORTAL + "ghat-register-and-significance")
NTKMA_TRANSPORT = ("NTKMA: Local Transport Guide", PORTAL + "local-transport-guide")
NTKMA_TEMPLES = ("NTKMA: Temple Register and Significance", PORTAL + "temple-register-and-significance")
NTKMA_TRIMBAK = ("NTKMA: Trimbakeshwar Jyotirlinga", PORTAL + "trimbakeshwar-jyotirlinga")
NTKMA_SAFETY = ("NTKMA: Safety Guidelines", PORTAL + "safety-guidelines")
ACCESSED = "accessed 1 December 2026"


def facts():
    return render.facts_index()


def F(fid):
    return facts()[fid]


def chip(fid):
    """The status chip for a fact, whatever its status currently is."""
    f = F(fid)
    return aeo.claim(f["status"], date=f.get("verifiedAt"), short=True)


def dist(rid):
    import json
    from nt.paths import DATA
    d = json.load(open(os.path.join(DATA, "distances.json"), encoding="utf-8"))
    return next(r for r in d["rows"] if r["id"] == rid)


def dist_cell(rid):
    r = dist(rid)
    return "%s<br>%s" % (esc(r["km"]), aeo.claim(r["status"], date=r.get("measuredOn") or "2026-11-22", short=True))


def snan_date(fid):
    return render.fmt_date(F(fid)["value"], short=True)


def table(caption, headers, rows, cls="wrap-text"):
    """rows: lists of html cells; the first cell is the row header."""
    # the corner cell above the row headers is often blank; a blank <th> has no accessible name, so give it a hidden one
    head = "".join('<th scope="col">%s</th>' % (h or '<span class="sr-only">Topic</span>') for h in headers)
    body = "".join("<tr><th scope=\"row\">%s</th>%s</tr>" % (r[0], "".join("<td>%s</td>" % c for c in r[1:])) for r in rows)
    return ('<div class="table-scroll" tabindex="0" role="region" aria-label="%s"><table class="key-facts %s"><caption>%s</caption>'
            '<thead><tr>%s</tr></thead><tbody>%s</tbody></table></div>' % (esc("Table: " + caption), cls, esc(caption), head, body))


def webp_size(path):
    """(width, height) of a WebP file without PIL, or None."""
    with open(path, "rb") as fh:
        d = fh.read(64)
    if d[:4] != b"RIFF" or d[8:12] != b"WEBP":
        return None
    kind = d[12:16]
    if kind == b"VP8 ":
        w, h = struct.unpack("<HH", d[26:30])
        return w & 0x3FFF, h & 0x3FFF
    if kind == b"VP8L":
        b = d[21:25]
        v = int.from_bytes(b, "little")
        return (v & 0x3FFF) + 1, ((v >> 14) & 0x3FFF) + 1
    if kind == b"VP8X":
        return 1 + int.from_bytes(d[24:27], "little"), 1 + int.from_bytes(d[27:30], "little")
    return None


def hero(img_path, alt, caption, credit=None):
    """Return (figure_html, og_url, missing). The page reads /img/... only if the file is in the repo, so there is never a
    broken image; a missing file is reported by the build and the page renders without a hero until the file is dropped in.
    caption starts with 'Illustration:' for generated art; credit (author, licence, link) is shown under a real photo."""
    full = os.path.join(ROOT, img_path.strip("/"))
    if not os.path.isfile(full):
        return "", None, img_path
    size = webp_size(full)
    if size != (1600, 900):
        raise SystemExit("ERROR: %s must be 1600x900 WebP (found %s)" % (img_path, size))
    if os.path.getsize(full) > 200 * 1024:
        raise SystemExit("ERROR: %s is over 200 KB" % img_path)
    cap = esc(caption) + ((" " + credit) if credit else "")
    fig = ('<figure class="art-hero"><img src="%s" alt="%s" width="1600" height="900" fetchpriority="high" decoding="async" />'
           '<figcaption>%s</figcaption></figure>' % (esc(img_path), esc(alt), cap))
    og = img_path.replace("-hero.webp", "-og.webp")
    if og != img_path and os.path.isfile(os.path.join(ROOT, og.strip("/"))) and webp_size(os.path.join(ROOT, og.strip("/"))) == (1200, 630):
        return fig, SITE + og, None
    return fig, SITE + img_path, None


def affiliate_slot(label, url, note):
    """A labelled Booking.com slot. Renders NOTHING until NT_AFFILIATE_BOOKING is set, so no unlabelled or tracking-free
    commercial link ever ships, and there is no empty box."""
    if not os.environ.get("NT_AFFILIATE_BOOKING", "").strip():
        return ""
    inner = ("<p>%s</p><p>%s</p>" % (esc(note), aeo.affiliate_link(url, esc(label), cls="btn btn-outline", track="booking_slot_click")))
    return ('<aside class="sponsored-block aff-slot" data-sponsored aria-label="Affiliate link">%s'
            '<div class="sb-body">%s</div><p class="sb-note">Affiliate link: we may earn a commission if you book. It does not change our advice, '
            'and the page above it is not paid for. <a href="/editorial-policy/#sponsored">How this works</a>.</p></aside>' % (aeo.sponsored_label("Affiliate link"), inner))


def square_meta(img_path, alt):
    """The 1200x1200 crop (-square.webp) as a second og:image, when the editor has supplied it."""
    sq = img_path.replace(".webp", "-square.webp")
    if not os.path.isfile(os.path.join(ROOT, sq.strip("/"))):
        return ""
    return ('<meta property="og:image" content="%s" /><meta property="og:image:width" content="1200" /><meta property="og:image:height" content="1200" />'
            % esc(SITE + sq))


CRUMB = {"/blog/dharamshalas-ashrams-nashik-kumbh-2027/": "Dharamshalas and ashrams for Kumbh 2027", "/blog/hotels-near-trimbakeshwar/": "Hotels near Trimbakeshwar",
         "/kumbh-mela-2027/ramkund-or-trimbakeshwar-snan/": "Ramkund or Trimbakeshwar snan", "/discover-nashik/kushavarta-kund/": "Kushavarta Kund",
         "/kumbh-mela-2027/elderly-children-wheelchair-guide/": "Elderly, children and wheelchair guide",
         "/discover-nashik/things-to-do-in-trimbakeshwar/": "Things to do in Trimbakeshwar",
         "/blog/heritage-day-trips-near-nashik/": "Heritage day trips near Nashik", "/blog/nashik-misal-pav-food-guide/": "Nashik misal pav guide",
         "/blog/pandavleni-caves-history-nashik/": "Pandavleni Caves history", "/blog/anjaneri-hills-trek-guide-nashik/": "Anjaneri Hills guide",
         "/blog/nashik-airport-to-city-transport/": "Nashik airport to city centre", "/blog/nashik-grape-harvest-season-2027/": "Nashik grape harvest season 2027", "/blog/kalpavas-nashik-kumbh-mela/": "What is kalpavas?", "/blog/gargoti-museum-sinnar-family-guide/": "Gargoti Museum, Sinnar",
         "/blog/nashik-chivda-local-food-souvenir/": "Nashik chivda", "/blog/kalaram-temple-satyagraha-nashik-1930/": "Kalaram Temple Satyagraha",
         "/blog/nandur-madhmeshwar-bird-sanctuary-guide/": "Nandur Madhmeshwar bird sanctuary", "/blog/nashik-citilinc-city-bus-guide/": "Nashik city bus guide",
         "/blog/nashik-ram-rath-yatra-2027-guide/": "Ram Rath Yatra 2027",
         "/blog/nashik-kumbh-nagar-pradakshina-2027/": "Nagar Pradakshina 2027", "/blog/yeola-paithani-weaving-nashik-guide/": "Yeola Paithani guide", "/blog/lasalgaon-onion-market-nashik/": "Lasalgaon onion market", "/blog/deolali-doolally-history-nashik/": "Deolali and doolally", "/blog/salher-fort-unesco-nashik-guide/": "Salher Fort", "/blog/mumbai-to-nashik-train-guide/": "Mumbai to Nashik by train", "/blog/marathi-theatre-nashik-kalidas-kalamandir/": "Marathi theatre in Nashik",
         "/blog/trimbakeshwar-genealogy-family-records/": "Trimbakeshwar genealogy records", "/blog/saptashrungi-funicular-trolley-guide/": "Saptashrungi funicular", "/blog/khandeshi-food-nashik-kala-masala/": "Khandeshi food and kala masala", "/blog/dadasaheb-phalke-nashik-cinema-history/": "Dadasaheb Phalke and Nashik", "/blog/ramshej-fort-nashik-trek-history/": "Ramshej Fort", "/blog/pune-to-nashik-bus-guide/": "Pune to Nashik by bus", "/blog/marathi-bhasha-gaurav-din-nashik-kusumagraj/": "Marathi Bhasha Gaurav Din 2027", "/blog/mangi-tungi-jain-pilgrimage-guide/": "Mangi Tungi Jain pilgrimage", "/blog/dhamma-giri-igatpuri-vipassana-guide/": "Dhamma Giri Igatpuri", "/blog/old-nashik-sweets-jalebi-khurchan-wadi/": "Old Nashik sweets", "/blog/naroshankar-bell-nashik-portuguese-history/": "Naroshankar bell", "/blog/mamdapur-conservation-reserve-blackbuck-nashik/": "Mamdapur Conservation Reserve", "/blog/kasara-to-nashik-bus-shared-taxi-guide/": "Kasara to Nashik", "/blog/bohada-mask-festival-surgana-nashik/": "Bohada masks of Surgana", "/blog/nashik-kumbh-dhwajarohan-dhwajavatarana/": "Kumbh flag ceremonies", "/blog/coin-museum-anjaneri-money-history/": "Coin Museum near Anjaneri", "/blog/nashik-upvas-food-sabudana-bhagar/": "Upvas food in Nashik", "/blog/chandwad-rang-mahal-ahilyabai-holkar/": "Rang Mahal, Chandwad", "/blog/someshwar-dudhsagar-waterfall-nashik/": "Someshwar waterfall", "/blog/nashik-to-shirdi-bus-travel-guide/": "Nashik to Shirdi by bus", "/blog/nashik-dev-deepawali-tripurari-purnima/": "Dev Deepawali in Nashik", "/blog/kapaleshwar-temple-nashik-nandi-tradition/": "Kapaleshwar Temple", "/blog/muktidham-nashik-marble-temple-jyotirlingas/": "Muktidham", "/blog/nashik-vada-pav-sweet-sour-chutney/": "Nashik vada pav", "/blog/gondeshwar-temple-sinnar-panchayatana-architecture/": "Gondeshwar Temple, Sinnar", "/blog/dhodap-fort-nashik-trek-hatti/": "Dhodap Fort trek", "/blog/nashik-to-saputara-bus-guide/": "Nashik to Saputara by bus", "/blog/nashik-rang-panchami-rahad-festival/": "Rahad festival", "/blog/harihar-fort-nashik-trek-safety/": "Harihar Fort", "/blog/sita-gufa-nashik-ramayana-visitor-guide/": "Sita Gufa", "/blog/gangapur-dam-nashik-boating-sunset/": "Gangapur Dam", "/blog/how-nashik-got-its-name-history/": "How Nashik got its name", "/blog/mumbai-to-nashik-by-car-road-trip/": "Mumbai to Nashik by car", "/blog/nashik-cafes-for-couples-weekend/": "Cafés for couples", "/blog/nashik-shopping-markets-local-guide/": "Shopping markets", "/blog/dugarwadi-waterfall-nashik-access-safety/": "Dugarwadi waterfall", "/blog/maharashtrian-thali-nashik-food-guide/": "Maharashtrian thali", "/blog/nashik-photography-locations-guide/": "Photography locations", "/blog/romantic-things-to-do-nashik-couples/": "Things to do for couples", "/blog/surat-to-nashik-bus-train-road-guide/": "Surat to Nashik", "/blog/tringalwadi-fort-igatpuri-trek-history/": "Tringalwadi Fort", "/blog/why-nashik-wine-capital-india/": "Why Nashik is the wine capital", "/blog/nashik-saraf-bazaar-silver-jewellery/": "Saraf Bazaar silver", "/blog/nashik-tambat-ali-copper-craft/": "Tambat Ali copper craft", "/blog/bhandardara-fireflies-season-2027/": "Bhandardara fireflies 2027", "/blog/things-to-do-nashik-at-night/": "Things to do at night"}
MISSING = []


def build(spec):
    fig, og, missing = hero(*spec["hero"]) if spec.get("hero") else ("", None, None)
    if missing:
        MISSING.append((spec["path"], missing))
    body = spec["body"](fig)
    side = articlekit.sidebar(
        spec.get("side_extra", ""),
        "<!-- BEGIN:NT-FACT-CARD -->\n<!-- END:NT-FACT-CARD -->" if spec.get("dates_card") else "",
        articlekit.side_links("Related", spec["related"]))
    body += aeo.source_list(spec["sources"])
    articlekit.build(spec["path"], title=spec["title"], h1=spec["h1"], lede=spec["lede"], description=spec["desc"],
                     crumbs=articlekit.crumbs_for(CRUMB[spec["path"]], spec["parent"]), body=body, side=side, faq=spec["faq"],
                     quick=spec["quick"], published=spec.get("published", TODAY), topic_label=spec["label"], image=og, about=spec.get("about"),
                     css=spec.get("css", ""), extra_ld=[f() for f in spec.get("extra_ld", [])], og_size=(1200, 630) if (og and og.endswith("-og.webp")) else ((1600, 900) if og else (1200, 630)), og_alt=spec["hero"][1] if og else None,
                     extra_head=square_meta(spec["hero"][0], spec["hero"][1]) if og else "")
