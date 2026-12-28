"""One access table for the forts and the forest waterfall near Trimbakeshwar and Nashik, shown on each of their guides.

A status is written here once, so the guides cannot disagree. Read on 28 December 2026: Free Press Journal (26 June and 17 July 2026), and searches for a
reopening notice in English and Marathi, which found none. "No closure order found" is not the same as open, and the table says so. Update CHECKED and the
rows together when a notice changes.
"""
from . import kit
from .b08 import REP, NV

CHECKED = "2026-12-28"
CHECKED_TEXT = "28 December 2026"
FPJ_JUNE = ("Free Press Journal, 26 June 2026: entry limits at Trimbakeshwar spots, 300 a day at Harihar",
            "https://www.freepressjournal.in/pune/nashik-tourist-entry-restricted-at-trimbakeshwar-spots-amid-heavy-rain-only-300-allowed-at-harihar-fort-daily")
FPJ_JULY = ("Free Press Journal, 17 July 2026: forest department curbs at Harihar Fort, waterfalls and other sites",
            "https://www.freepressjournal.in/pune/nashik-forest-department-imposes-strict-curbs-at-harihar-fort-waterfalls-after-tourist-attack-near-bhavli-dam")
TREKSHITIZ_ANJANERI = ("Trekshitiz: Anjaneri Fort (trekkers' website)", "https://trekshitiz.com/fort/index.php?slug=anjaneri-fort")
TREKSHITIZ_RAMSHEJ = ("Trekshitiz: Ramshej Fort (trekkers' website)", "https://trekshitiz.com/fort/index.php?slug=ramshej-fort")

ROWS = [
    ("harihar", "/blog/harihar-fort-nashik-trek-safety/", "Harihar Fort", "Closed by a forest order of 19 August 2026 until further notice; no reopening notice found " + REP, "Do not go to climb it"),
    ("dugarwadi", "/blog/dugarwadi-waterfall-nashik-access-safety/", "Dugarwadi Waterfall", "Closed by a forest order of 17 July 2026 until further orders; no reopening order found " + REP, "Do not go to the waterfall"),
    ("anjaneri", "/blog/anjaneri-hills-trek-guide-nashik/", "Anjaneri Fort", "No closure order found, but forest rules apply; not confirmed open " + NV, "Ask the forest office first"),
    ("ramshej", "/blog/ramshej-fort-nashik-trek-history/", "Ramshej Fort", "No closure order found; not confirmed open " + NV, "Ask locally at Ashewadi village"),
]


def table(here):
    """The table for the guide `here` (a key in ROWS); its own row is not a link."""
    assert here in [r[0] for r in ROWS], here
    rows = [[name if key == here else '<a href="%s">%s</a>' % (path, name), "%s<br><strong>%s</strong>" % (status, todo)] for key, path, name, status, todo in ROWS]
    return kit.table("Open or closed: forts and a forest waterfall near Nashik, checked " + CHECKED_TEXT, ["Place", "Status and what to do"], rows)
