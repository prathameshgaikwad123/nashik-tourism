"""Visit checks for Nashik Now. Only an approved, matching live notice may override a check."""
import datetime as dt
from html import escape
from urllib.parse import quote_plus

NOTICE = "2026-12-14-trimbakeshwar-temple-closed-to-devotees-until-31"
# The Trust order ends a day before the update leaves the archive feed.
UNTIL = "2027-02-01T00:00:00+05:30"
CSS = """
    .visit-grid { display:grid; grid-template-columns:repeat(auto-fit,minmax(min(100%,22rem),1fr)); gap:var(--s-4); }
    .visit-check { background:var(--white); border:1px solid var(--border-strong); border-radius:var(--r-lg); padding:var(--s-5); line-height:1.55; color:var(--body-clr); overflow-wrap:anywhere; }
    .visit-check h3 { font:800 1.15rem/1.35 var(--font-display); color:var(--ink); margin:.45rem 0; }
    .visit-state { font-size:.85rem; font-weight:700; background:#fff2cc; color:#674600; padding:.25rem .65rem; border-radius:1rem; display:inline-block; }
    .visit-order .visit-state { color:#852320; background:#ffe7e2; }
    .visit-links { display:flex; flex-wrap:wrap; gap:0 1rem; margin-top:.35rem; }
    .visit-check a, .visit-check summary { color:var(--primary); cursor:pointer; min-height:44px; line-height:1.5; padding:.65rem 0; font-weight:700; }
    .visit-check a { text-decoration:underline; text-underline-offset:3px; }
    .visit-check details { border-top:1px solid var(--border-strong); margin-top:.6rem; }
    .visit-check details p { margin:.5rem 0; }
    .visit-order:not([hidden]) + .visit-default { display:none; }
    .visit-order[hidden] { display:none; }"""


def active_order(updates, now):
    for u in updates:
        if (u["id"] == NOTICE and u.get("status") == "confirmed"
                and u.get("sourceId") == "trimbakeshwar-devasthan"
                and u.get("approvedAt") and u.get("approvedBy")
                and u.get("verifiedAt") and u.get("expiresAt") == "2027-02-01"
                and u.get("title") == "Trimbakeshwar temple closed to devotees until 31 January 2027"
                and dt.datetime.fromisoformat(u["publishedAt"]) <= now < dt.datetime.fromisoformat(UNTIL)):
            return u
    return None


def card(c, notice):
    e = escape
    links = [(c["guide"], "Guide"), (c["url"], c["label"])]
    if c.get("map"):
        links.append(("https://www.google.com/maps/dir/?api=1&destination=" + quote_plus(c["map"]), "Directions"))
    links.append((c["other"], c["alt"] if not c.get("map") and c["guide"] in (
        "/transport/", "/blog/nashik-kumbh-mela-e-pass-registration-2027/") else "Alternative: " + c["alt"]))
    buttons = "".join(f'<a href="{e(href)}">{e(label)}</a>' for href, label in links)
    order = ""
    if notice and c["guide"] == "/discover-nashik/trimbakeshwar/":
        order = (f'<div class="visit-order" data-visit-until="{UNTIL}">'
                 '<span class="visit-state">● Closed through 31 Jan 2027</span>'
                 '<p lang="mr">३१ जानेवारी २०२७ पर्यंत दर्शन बंद आहे.</p>'
                 '<p lang="hi">३१ जनवरी २०२७ तक दर्शन बंद हैं।</p>'
                 f'<small>Trust notice verified {e(notice["verifiedAt"])}</small></div>')
    return (f'<article class="visit-check"><h3>{e(c["name"])}</h3>{order}'
            '<span class="visit-state visit-default">? Check before travel</span>'
            f'<p>{e(c["en"])}</p><details><summary><span lang="mr">मराठी</span> · <span lang="hi">हिन्दी</span></summary>'
            f'<p lang="mr">{e(c["mr"])}</p><p lang="hi">{e(c["hi"])}</p></details>'
            f'<div class="visit-links">{buttons}</div></article>')


def section(data, live_updates, now):
    order = active_order(live_updates, now)
    cards = "\n".join(card(c, order) for c in data["cards"])
    reviewed = dt.date.fromisoformat(data["reviewed"]).strftime("%d %B %Y")
    return f"""<section class="sec now-sec" aria-labelledby="visit-checks"><div class="inner">
  <h2 id="visit-checks">What’s open in Nashik?</h2>
  <p class="sec-sub">Travel guidance reviewed {reviewed}. Only dated notices confirm a restriction. Check before travel means today’s access is unconfirmed. Confirm alternatives separately.</p>
  <div class="visit-grid">{cards}</div>
</div></section>"""
