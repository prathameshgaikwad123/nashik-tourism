#!/usr/bin/env python3
"""
/embed/kumbh-2027-dates/: a small, responsive, noindex page for other sites to put in an <iframe> (PR E6 item 14).

It reads the four Amrut Snan facts from data/facts.json, so each row shows the fact's own status label and last-checked date and can
never disagree with the Kumbh hub. It carries no site chrome. A visible, branded credit line sits under the card, and the same line is
in the copy-paste snippet shown on /kumbh-mela-2027/ and the snan-dates guide (tools/apply-embed-box.py). The page is noindex and is
left out of the sitemap by tools/build-sitemap.py.

Usage:  python3 tools/build-embed.py
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from nt import render, statuslang  # noqa: E402
from nt.paths import ROOT, SITE  # noqa: E402
from nt.render import esc  # noqa: E402

PATH = "/embed/kumbh-2027-dates/"
CREDIT_URL = SITE + "/blog/kumbh-mela-2027-all-snan-dates/"
CREDIT = 'Source: <a href="%s">NashikTourism.com</a>' % CREDIT_URL            # branded anchor only, never a keyword anchor
IDS = ["kumbh.snan.1", "kumbh.snan.2", "kumbh.snan.3.nashik", "kumbh.snan.3.trimbak"]
HEIGHT = 470

CSS = """    :root { --ink:#1f1b2e; --muted:#5c566b; --line:#e3dff0; --brand:#2D1B69; --bg:#fff; }
    * { box-sizing: border-box; }
    html, body { margin: 0; background: var(--bg); color: var(--ink); font: 16px/1.5 system-ui, -apple-system, "Segoe UI", Roboto, Arial, sans-serif; }
    .card { max-width: 480px; margin: 0 auto; padding: 14px 16px 12px; border: 1px solid var(--line); border-top: 5px solid #E8731A; border-radius: 10px; }
    h1 { margin: 0 0 2px; font-size: 1.1rem; line-height: 1.3; color: var(--brand); }
    .sub { margin: 0 0 10px; color: var(--muted); font-size: 0.82rem; }
    ul { list-style: none; margin: 0; padding: 0; }
    li { padding: 9px 0; border-top: 1px solid var(--line); }
    .what { font-weight: 700; font-size: 0.92rem; }
    .when { font-size: 1rem; }
    .meta { margin-top: 3px; color: var(--muted); font-size: 0.78rem; }
    .st { display: inline-flex; align-items: center; gap: 4px; padding: 2px 8px; border-radius: 999px; font-size: 0.72rem; font-weight: 700; border: 1px solid transparent; }
    .st-verified { background: #E3F3EC; color: #0B5B3D; border-color: rgba(15,105,72,0.3); }
    .st-reported { background: #FFF1D3; color: #6E4F12; border-color: rgba(127,92,24,0.35); }
    .st-not_verified { background: #EEEAF5; color: #4a4560; border-color: #cfc9de; }
    .st-disputed { background: #FCE6D8; color: #8F3B0E; border-color: rgba(169,70,17,0.4); }
    .note { margin: 10px 0 6px; color: var(--muted); font-size: 0.78rem; }
    .credit { margin: 0; padding-top: 8px; border-top: 1px solid var(--line); font-size: 0.85rem; }
    .credit a { color: var(--brand); font-weight: 700; }
    a { text-underline-offset: 2px; }"""


def rows():
    out = []
    for f in statuslang.facts(IDS):
        checked = f.get("lastCheckedAt") or f.get("verifiedAt")
        out.append('<li><div class="what">%s</div><div class="when">%s</div><div class="meta">%s &middot; Last checked %s</div></li>' % (
            esc(f["fact"]), esc(f["display"]), render.fact_badge(f["status"], f.get("verifiedAt")),
            esc(render.fmt_date(checked, short=True)) if checked else "not recorded"))
    return "\n      ".join(out)


def html():
    return """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Kumbh Mela 2027 Amrut Snan dates (embed) – NashikTourism.com</title>
  <meta name="description" content="Embeddable card with the Nashik Kumbh Mela 2027 Amrut Snan dates, each with its status and last-checked date." />
  <link rel="canonical" href="%(url)s" />
  <meta name="robots" content="noindex, follow" />
  <style>
%(css)s
  </style>
</head>
<body>
  <main class="card" id="main">
    <h1>Kumbh Mela 2027: Amrut Snan dates</h1>
    <p class="sub">Nashik&ndash;Trimbakeshwar Simhastha. Each date shows how sure we are.</p>
    <ul>
      %(rows)s
    </ul>
    <p class="note">%(note)s Dates and arrangements can change; the Authority&rsquo;s own announcements are the source of truth.</p>
    <p class="credit">%(credit)s</p>
  </main>
</body>
</html>
""" % {"url": SITE + PATH, "css": CSS, "rows": rows(), "note": statuslang.hub_notice(), "credit": CREDIT.replace('<a ', '<a target="_blank" rel="noopener" ')}


def main():
    out = os.path.join(ROOT, PATH.strip("/"))
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "index.html"), "w", encoding="utf-8") as fh:
        fh.write(html())
    print("built %s" % PATH)


if __name__ == "__main__":
    main()
