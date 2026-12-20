#!/usr/bin/env python3
"""
One clear call-to-action block (no pop-ups) linking to the Kumbh trip enquiry form, on the Kumbh hub, where-to-stay,
how-to-reach and the stay directory. Marker based and idempotent; run before apply-chrome.

Usage:  python3 tools/apply-enquiry-cta.py [--check]
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from nt.paths import ROOT  # noqa: E402

B, E = "<!-- BEGIN:NT-ENQUIRY-CTA -->", "<!-- END:NT-ENQUIRY-CTA -->"
BLOCK = re.compile(r"[ \t]*" + re.escape(B) + r".*?" + re.escape(E) + r"\n?", re.S)
PAGES = {  # path -> anchor to insert BEFORE (first match); article pages fall back to the end of the article
    "/kumbh-mela-2027/": r'<section class="sec k-sec" id="updates-signup">',
    # After visitors compare the stay areas, put the existing single enquiry CTA before accommodation types.
    "/blog/where-to-stay-nashik-kumbh-mela/": r'(?m)^[ \t]*<h2 id="budget">',
    "/blog/how-to-reach-nashik-for-kumbh-mela/": r'<h2 id="[^"]*">\s*Frequently [Aa]sked [Qq]uestions\s*</h2>|<h2[^>]*>Frequently [Aa]sked [Qq]uestions</h2>|<h2[^>]*>\s*FAQs?\s*</h2>',
    "/kumbh-mela-2027/stay-directory/": r'<section class="sec"><div class="inner">',
}
CTA = (B + '\n<aside class="trip-cta" aria-labelledby="trip-cta-h"><h2 id="trip-cta-h">Planning a Kumbh trip?</h2>'
       '<p>Estimate your trip budget using your own quotes, or tell us your dates and group size. With your consent, a verified travel partner may contact you. This is an enquiry, not a booking, and not a pass.</p>'
       '<p><a class="btn btn-primary" href="/kumbh-mela-2027/plan-my-trip/" data-track="enquiry_cta">Plan my Kumbh trip</a> &nbsp; <a href="/kumbh-mela-2027/plan-my-trip/#trip-budget">Estimate trip budget</a></p></aside>\n' + E + "\n")


def apply(html, path):
    html = BLOCK.sub("", html)
    m = re.search(PAGES[path], html)
    if m:
        return html[:m.start()] + CTA + html[m.start():]
    j = html.rfind("</article>")
    if j == -1:
        raise SystemExit("ERROR: %s: no anchor for the enquiry CTA" % path)
    return html[:j] + CTA + html[j:]


def main():
    check = "--check" in sys.argv
    changed = 0
    for path in PAGES:
        full = os.path.join(ROOT, path.strip("/"), "index.html")
        before = open(full, encoding="utf-8").read()
        after = apply(before, path)
        if after != before:
            changed += 1
            if not check:
                open(full, "w", encoding="utf-8").write(after)
    print("%s %d page(s)" % ("would update" if check else "updated", changed))


if __name__ == "__main__":
    main()
