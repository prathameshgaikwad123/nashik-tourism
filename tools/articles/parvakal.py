"""The Authority's Parvakal Muhurat lists, shown on /blog/kumbh-mela-2027-all-snan-dates/ (URL unchanged, existing text kept).

The dates live once, in data/kumbh-calendar.json (copied from the Authority's Snan Calendar page); this block is generated from it
between markers, so a rebuild replaces it in place and never duplicates it. The status chip is read from the fact
kumbh.snan.parvakal (Reported until an editor signs it off); nothing here is typed as Verified.
"""
import datetime as dt
import json
import os
import re

from nt import render
from nt.paths import DATA, ROOT
from nt.render import esc
from . import kit

PATH = "/blog/kumbh-mela-2027-all-snan-dates/"
B, E = "<!-- BEGIN:NT-PARVAKAL -->", "<!-- END:NT-PARVAKAL -->"
BLOCK = re.compile(r"[ \t]*" + re.escape(B) + r".*?" + re.escape(E) + r"\n?", re.S)
ANCHOR = '<h2 id="complete-kumbh-mela-2027-snan-calendar">'
SECTION_ID = "authority-parvakal-muhurat-dates"
TOC_ITEM = '<li><a href="#%s">Other bathing days the Authority lists</a></li>' % SECTION_ID
TOC_ANCHOR = '<li><a href="#complete-kumbh-mela-2027-snan-calendar">'
AMRUT = {"2027-08-02", "2027-08-31", "2027-09-11", "2027-09-12"}


def calendar():
    with open(os.path.join(DATA, "kumbh-calendar.json"), encoding="utf-8") as fh:
        return json.load(fh)


def _day(iso, bold=False):
    d = int(iso[8:])
    return "<strong>%d</strong>" % d if bold else str(d)


def month_rows(cal):
    """[(month label, 'Nashik days', 'Trimbakeshwar days')] in date order, one row per month that has any date."""
    months = sorted({d[:7] for d in cal["nashik"]} | {d[:7] for d in cal["trimbakeshwar"]})
    rows = []
    for m in months:
        label = dt.date(int(m[:4]), int(m[5:]), 1).strftime("%b %Y")
        cells = []
        for key in ("nashik", "trimbakeshwar"):
            days = [d for d in cal[key] if d[:7] == m]
            cells.append(", ".join(_day(d, d in AMRUT) for d in days) if days else "&ndash;")
        rows.append((label, cells[0], cells[1]))
    return rows


def block():
    cal = calendar()
    n, t = len(cal["nashik"]), len(cal["trimbakeshwar"])
    if (n, t) != (cal["officialCounts"]["nashik"], cal["officialCounts"]["trimbakeshwar"]):
        raise SystemExit("ERROR: data/kumbh-calendar.json lists %d and %d dates; the Authority's page counts %s" % (n, t, cal["officialCounts"]))
    first, last = min(cal["nashik"] + cal["trimbakeshwar"]), max(cal["nashik"] + cal["trimbakeshwar"])
    src = cal["source"]
    table = kit.table("Dates the Authority lists as Parvakal Muhurat, by month", ["Month", "Ramtirth, Nashik (%d dates)" % n, "Kushavarta Tirth, Trimbakeshwar (%d dates)" % t],
                      [[esc(a), b, c] for a, b, c in month_rows(cal)], cls="parvakal-table")
    return """%(B)s
    <h2 id="%(sid)s">Other bathing days the Authority lists (Parvakal Muhurat)</h2>
    <p>Besides the three Amrut Snans, the Authority&rsquo;s Snan Calendar lists <strong>%(n)d Parvakal Muhurat dates at Ramtirth, Nashik</strong> and <strong>%(t)d at Kushavarta Tirth, Trimbakeshwar</strong>, between %(first)s and %(last)s %(chip)s. The page was last updated on %(asof)s and we copied it on %(read)s. It gives a date for each, with no time and no crowd or access arrangements. Its FAQ says the announced schedule counts the days of Ekadashi, Purnima and Amavasya, and of the Vaidhriti and Vyatipat yogas, as parvani and darshan days, and that coming on a day other than an Amrut Snan is the simplest way to avoid the biggest crowds.</p>
    <p>The days are shown below by month, with the Amrut Snan dates in bold. A Trimbakeshwar date that falls before today is still listed as the Authority has it. We have not compared these dates with a panchang, and an editor has not yet signed them off, so check the <a href="%(url)s" rel="noopener noreferrer" data-track="official_source_click" data-track-item="ntka-snan-calendar">Authority&rsquo;s own Snan Calendar</a> before you plan around one.</p>
    %(table)s
    <p class="matrix-note">Source: %(srcname)s. Read on %(read)s; the full list also sits in our data file, so every date on this page comes from one place.</p>
    %(E)s
""" % {"B": B, "E": E, "sid": SECTION_ID, "n": n, "t": t, "first": render.fmt_date(first), "last": render.fmt_date(last), "chip": kit.chip("kumbh.snan.parvakal"),
       "asof": render.fmt_date(cal["asOf"]), "read": render.fmt_date(cal["readOn"]), "url": esc(src["url"]), "srcname": esc(src["name"]), "table": table}


def apply(html):
    html = BLOCK.sub("", html)
    if ANCHOR not in html:
        raise SystemExit("ERROR: %s lost its '%s' anchor" % (PATH, ANCHOR))
    html = html.replace(ANCHOR, block() + "    " + ANCHOR, 1)
    if 'href="#%s"' % SECTION_ID not in BLOCK.sub("", html):
        html = html.replace(TOC_ANCHOR, TOC_ITEM + "\n          " + TOC_ANCHOR, 1)
    return html


def run():
    full = os.path.join(ROOT, PATH.strip("/"), "index.html")
    before = open(full, encoding="utf-8").read()
    after = apply(before)
    if after != before:
        open(full, "w", encoding="utf-8").write(after)
