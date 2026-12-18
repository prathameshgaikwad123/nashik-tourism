#!/usr/bin/env python3
"""Build an importable snapshot of the verified principal Amrut Snan dates.

No event time, venue, price or booking information is inferred. Each all-day
entry cites its individual verified fact and reminds visitors to recheck before
travel. The file is not a subscription. Omit unverified or disputed dates,
and remove the download links if there are no verified dates.
"""
import datetime as dt
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from nt import statuslang  # noqa: E402
from nt.paths import ROOT, SITE  # noqa: E402

IDS = ("kumbh.snan.1", "kumbh.snan.2", "kumbh.snan.3.nashik", "kumbh.snan.3.trimbak")
FILE = "/kumbh-mela-2027/amrut-snan-dates.ics"
HUB = "/kumbh-mela-2027/"
GUIDE = "/blog/kumbh-mela-2027-all-snan-dates/"
B, E = "<!-- BEGIN:NT-SNAN-DOWNLOAD -->", "<!-- END:NT-SNAN-DOWNLOAD -->"
BLOCK = re.compile(r"^[ \t]*" + re.escape(B) + r".*?" + re.escape(E) + r"\n?", re.S | re.M)


def verified_dates(facts):
    """Use only owner-approved, unambiguous date values with an explicit source."""
    return [f for f in facts if f.get("status") == "verified" and f.get("verifiedAt")
            and f.get("source", {}).get("url") and isinstance(f.get("value"), str)
            and re.fullmatch(r"\d{4}-\d{2}-\d{2}", f["value"])]


def escape(value):
    """Escape iCalendar TEXT property values."""
    return str(value).replace("\\", "\\\\").replace("\r\n", "\n").replace("\r", "\n").replace("\n", "\\n").replace(";", "\\;").replace(",", "\\,")


def fold(line):
    """Fold at 75 UTF-8 octets, including the continuation space."""
    out, buf = [], ""
    for c in line:
        if len((buf + c).encode("utf-8")) > 75:
            out.append(buf)
            buf = " "
        buf += c
    out.append(buf)
    return "\r\n".join(out)


def calendar(facts):
    lines = ["BEGIN:VCALENDAR", "VERSION:2.0", "PRODID:-//NashikTourism.com//Amrut Snan dates//EN",
             "CALSCALE:GREGORIAN"]
    for f in sorted(verified_dates(facts), key=lambda x: (x["value"], x["id"])):
        date = dt.date.fromisoformat(f["value"])
        # A reproducible DTSTAMP reflecting the recorded verification date,
        # never an invented time for the religious event itself.
        checked = (f.get("lastCheckedAt") or f["verifiedAt"])[:10]
        stamp = dt.date.fromisoformat(checked).strftime("%Y%m%dT000000Z")
        description = (
            "%s. Verified by NashikTourism.com on %s. Source: %s — %s. "
            "This all-day reminder is not a bathing time, booking or pass. "
            "Arrangements can change; check the Authority's current notices before travel. "
            "Saved calendar imports do not update automatically. Full guide: %s%s"
            % (f["display"], f["verifiedAt"], f["source"]["name"], f["source"]["url"], SITE, GUIDE))
        lines.extend([
            "BEGIN:VEVENT",
            "UID:" + f["id"] + "@nashiktourism.com",
            "DTSTAMP:" + stamp,
            "DTSTART;VALUE=DATE:" + date.strftime("%Y%m%d"),
            "DTEND;VALUE=DATE:" + (date + dt.timedelta(days=1)).strftime("%Y%m%d"),
            "SUMMARY:" + escape("Nashik Kumbh Mela: " + f["fact"]),
            "DESCRIPTION:" + escape(description),
            "URL:" + SITE + GUIDE,
            "TRANSP:TRANSPARENT",
            "END:VEVENT",
        ])
    lines.append("END:VCALENDAR")
    return "\r\n".join(fold(line) for line in lines) + "\r\n"


def link_block(count):
    return (B + '\n<p class="link-row"><a class="btn btn-outline" href="' + FILE +
            '" download="nashik-kumbh-amrut-snan-dates.ics" data-track="snan_calendar_download" '
            'data-track-item="amrut-snan-dates">Download Amrut Snan dates (.ics)</a></p>\n'
            '<p class="prose">Import %d verified principal date %s into your calendar. '
            'This is a saved copy, not a live subscription; it excludes other calendar occasions '
            'and does not update automatically. Recheck dates and arrangements with the Authority before travelling.</p>\n'
            % (count, "entry" if count == 1 else "entries") + E + "\n")


def apply(html, path, count):
    html = BLOCK.sub("", html)
    if not count:
        return html
    if path == HUB:
        section = re.search(r'<section\b[^>]*\bid="dates"[^>]*>.*?</section>', html, re.S)
        if not section:
            raise SystemExit("ERROR: missing Kumbh hub date section")
        pos = html.rfind("</div>", section.start(), section.end())
        if pos < section.start():
            raise SystemExit("ERROR: missing Kumbh hub dates wrapper")
    else:
        anchor = re.search(r"(?m)^[ \t]*<!-- BEGIN:NT-PARVAKAL -->", html)
        if not anchor:
            raise SystemExit("ERROR: missing Parvakal calendar anchor")
        pos = anchor.start()
    return html[:pos] + link_block(count) + html[pos:]


def main():
    facts = statuslang.facts(IDS)
    count = len(verified_dates(facts))
    with open(os.path.join(ROOT, FILE.lstrip("/")), "wb") as fh:
        fh.write(calendar(facts).encode("utf-8"))
    for path in (HUB, GUIDE):
        full = os.path.join(ROOT, path.strip("/"), "index.html")
        with open(full, encoding="utf-8") as fh:
            before = fh.read()
        after = apply(before, path, count)
        if before != after:
            with open(full, "w", encoding="utf-8") as fh:
                fh.write(after)
    print("built %s (%d verified date entries), linked from Kumbh hub and dates guide" % (FILE, count))


if __name__ == "__main__":
    main()
