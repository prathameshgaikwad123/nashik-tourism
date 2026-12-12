"""The contextual "Going for Kumbh 2027?" block (PR E3): ONE component, placed after a page's first answer section by
tools/apply-kumbh-block.py. Every status in it is read from data/facts.json at build time through nt/statuslang.py;
no template types the claim. Four descriptive links: Kumbh hub, snan dates, where to stay, the plan-my-trip enquiry form.
"""
from . import statuslang
from .render import esc, fact_badge, fmt_date

B, E = "<!-- BEGIN:NT-KUMBH-BLOCK -->", "<!-- END:NT-KUMBH-BLOCK -->"
HUB = "/kumbh-mela-2027/"
SNAN = "/blog/kumbh-mela-2027-all-snan-dates/"
STAY = "/blog/where-to-stay-nashik-kumbh-mela/"
PLAN = "/kumbh-mela-2027/plan-my-trip/"


def status_sentence():
    """One sentence, from facts.json: how sure we are of the Amrut Snan dates, and of passes, roads and other arrangements."""
    s = statuslang.summary()
    if s["all"]:
        dates = "The Mela and Amrut Snan dates are marked Verified (checked %s against the Authority&rsquo;s official FAQ)." % esc(fmt_date(s["when"], short=True))
    elif s["verified"]:
        dates = "%d of the %d Mela dates are marked Verified; the rest show how sure we are." % (s["verified"], s["total"])
    else:
        dates = "The Mela dates are not yet confirmed; each one shows how sure we are."
    return "%s %s" % (dates, statuslang.arrangements_sentence())


def snan_badge():
    s = statuslang.summary(["kumbh.snan.1", "kumbh.snan.2", "kumbh.snan.3.nashik", "kumbh.snan.3.trimbak"])
    fs = statuslang.facts(["kumbh.snan.1", "kumbh.snan.2", "kumbh.snan.3.nashik", "kumbh.snan.3.trimbak"])
    if s["all"]:
        return fact_badge("verified", s["when"])
    return fact_badge("reported" if any(f["status"] in ("reported", "verified") for f in fs) else "not_verified")


def html():
    return (B + '\n<aside class="kumbh-go" data-kumbh-block aria-labelledby="kumbh-go-h">\n'
            '  <h2 id="kumbh-go-h">Going for Kumbh 2027?</h2>\n'
            '  <p class="kg-status">%s</p>\n'
            '  <ul class="kg-links">\n'
            '    <li><a href="%s">Kumbh Mela 2027 guide: dates, passes, roads and safety</a></li>\n'
            '    <li><a href="%s">Amrut Snan dates for 2027, day by day</a> %s</li>\n'
            '    <li><a href="%s">Where to stay for the Nashik Kumbh Mela</a></li>\n'
            '    <li><a href="%s" data-track="kumbh_block_enquiry">Plan my Kumbh trip: send an enquiry</a></li>\n'
            '  </ul>\n</aside>\n' % (status_sentence(), HUB, SNAN, snan_badge(), STAY, PLAN)) + E + "\n"
