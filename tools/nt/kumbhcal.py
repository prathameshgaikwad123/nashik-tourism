"""The Authority's snan calendar as kept in data/kumbh-calendar.json, and the counts every page quotes from it.

The Authority's Parvakal Muhurat lists are PER SITE: 65 entries for Ramtirth (Nashik) and 41 for Kushavarta Tirth (Trimbakeshwar).
They are not 106 additional bathing days: some dates are in both lists, and three Ramtirth entries are the Amrut Snan dates themselves.
Pages quote these counts from here so the wording cannot drift."""
import datetime as dt

from . import store

AMRUT = ("2027-08-02", "2027-08-31", "2027-09-11", "2027-09-12")


def load():
    return store.load("kumbh-calendar")


def stats(cal=None):
    cal = cal or load()
    n, t = set(cal["nashik"]), set(cal["trimbakeshwar"])
    both = sorted(n & t)
    return {"n": len(cal["nashik"]), "t": len(cal["trimbakeshwar"]), "entries": len(cal["nashik"]) + len(cal["trimbakeshwar"]),
            "different": len(n | t), "both": both, "amrut_listed": sorted((n | t) & set(AMRUT)),
            "first": min(n | t), "last": max(n | t), "last_nashik": max(n), "last_trimbak": max(t)}


def month_rows(cal=None):
    """[(year, month, nashik days, trimbakeshwar days)] in date order; days are ints."""
    cal = cal or load()
    months = sorted({d[:7] for d in cal["nashik"]} | {d[:7] for d in cal["trimbakeshwar"]})
    out = []
    for m in months:
        out.append((int(m[:4]), int(m[5:]), [int(d[8:]) for d in cal["nashik"] if d[:7] == m], [int(d[8:]) for d in cal["trimbakeshwar"] if d[:7] == m]))
    return out


def is_amrut(y, m, d):
    return dt.date(y, m, d).isoformat() in AMRUT


def table_html(months, caption, head, n, t, empty="&ndash;"):
    """The by-month table of both Parvakal Muhurat lists. months = the 12 month names of the page's language; head = (month, site 1, site 2) column titles.
    Amrut Snan dates are bold. Used by the Marathi and Hindi pages; the English page builds its own with the same data (tools/articles/parvakal.py)."""
    rows = []
    for y, m, nd, td in month_rows():
        cell = lambda days: ", ".join("<strong>%d</strong>" % d if is_amrut(y, m, d) else str(d) for d in days) or empty
        rows.append('<tr><th scope="row">%s %d</th><td>%s</td><td>%s</td></tr>' % (months[m - 1], y, cell(nd), cell(td)))
    return ('<div class="table-scroll" tabindex="0" role="region" aria-label="%s"><table class="key-facts parvakal-table"><caption>%s</caption><thead><tr>'
            '<th scope="col">%s</th><th scope="col">%s (%d)</th><th scope="col">%s (%d)</th></tr></thead><tbody>%s</tbody></table></div>'
            % (caption, caption, head[0], head[1], n, head[2], t, "".join(rows)))
