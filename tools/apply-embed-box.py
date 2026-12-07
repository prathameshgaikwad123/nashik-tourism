#!/usr/bin/env python3
"""
The "Use this on your site" box (PR E6 item 14): an <iframe> snippet for /embed/kumbh-2027-dates/ plus the ONE visible credit line,
on /kumbh-mela-2027/ and /blog/kumbh-mela-2027-all-snan-dates/. The credit is a branded anchor only (never a keyword anchor) and is
shown in plain sight, not hidden. Marker based and idempotent; run before apply-chrome.

Usage:  python3 tools/apply-embed-box.py [--check]
"""
import importlib.util
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from nt.paths import ROOT, SITE  # noqa: E402
from nt.render import esc  # noqa: E402

spec = importlib.util.spec_from_file_location("build_embed", os.path.join(HERE, "build-embed.py"))
embed = importlib.util.module_from_spec(spec)
spec.loader.exec_module(embed)

B, E = "<!-- BEGIN:NT-EMBED-BOX -->", "<!-- END:NT-EMBED-BOX -->"
BLOCK = re.compile(r"[ \t]*" + re.escape(B) + r".*?" + re.escape(E) + r"\n?", re.S)
FAQ = r'<h2 id="[^"]*">\s*Frequently [Aa]sked [Qq]uestions\s*</h2>|<h2[^>]*>Frequently [Aa]sked [Qq]uestions</h2>'
PAGES = {  # path -> anchor to insert BEFORE (first match); the guide falls back to the end of the article
    "/kumbh-mela-2027/": r'<section class="sec k-sec" id="updates-signup">',
    "/blog/kumbh-mela-2027-all-snan-dates/": FAQ,
}

IFRAME = ('<iframe src="%s%s" title="Kumbh Mela 2027 Amrut Snan dates" width="100%%" height="%d" style="border:0;max-width:480px;" loading="lazy"></iframe>'
          % (SITE, embed.PATH, embed.HEIGHT))
SNIPPET = IFRAME + "\n<p>" + embed.CREDIT + "</p>"


def box():
    return (B + '\n<aside class="embed-box" aria-labelledby="embed-box-h"><h2 id="embed-box-h">Use this on your site</h2>'
            '<p>Show the Amrut Snan dates, each with its status and last-checked date, on your own page. Copy the code below and keep the credit line visible under the card.</p>'
            '<pre class="embed-code" tabindex="0"><code>%s</code></pre>'
            '<p class="embed-credit">%s</p></aside>\n' % (esc(SNIPPET), embed.CREDIT) + E + "\n")


def apply(html, path):
    html = BLOCK.sub("", html)
    m = re.search(PAGES[path], html)
    if m:
        return html[:m.start()] + box() + html[m.start():]
    j = html.rfind("</article>")
    if j == -1:
        raise SystemExit("ERROR: %s: no anchor for the embed box" % path)
    return html[:j] + box() + html[j:]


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
