#!/usr/bin/env python3
"""
Post-deploy check of the live site (run from GitHub Actions or anywhere with internet access):

  * every URL in sitemap.xml returns 200
  * every row of data/redirects.json returns a 301 whose Location resolves to a 200
  * /robots.txt, /llms.txt, /llms-full.txt, /sitemap.xml and the IndexNow key file are live and sane
  * the live robots.txt allows the AI and search crawlers and has no Cloudflare managed block
  * no personal name appears in live pages, and the old author URL is gone

    python3 tools/verify-live.py [--base https://nashiktourism.com] [--wait-minutes N]

--wait-minutes N first waits (polling every 30 s, at most N minutes) until the live llms-full.txt, sitemap.xml and robots.txt are byte-identical to
the files in this checkout, i.e. until the host has deployed this commit. The host serves the committed nashiktourism/ unchanged, so
this is an exact "the deploy finished" test, not a guess; if it never converges the run fails and says what differs.
Also fails if the live site was last built more than 2 days ago (the daily rebuild has stopped).
"""
import argparse
import datetime as dt
import json
import os
import re
import sys
import time
import urllib.error
import urllib.request
from urllib.parse import urljoin
from urllib.robotparser import RobotFileParser

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from nt import store  # noqa: E402
from nt.paths import DATA, REPO, ROOT  # noqa: E402

UA = {"User-Agent": "nashiktourism-verify/1.0 (post-deploy check)"}


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *a, **k):
        return None


OPENER = urllib.request.build_opener(NoRedirect)


def get(url, attempts=3):
    """One request; a network error or HTTP 5xx/429 is retried (bounded) so a blip is not reported as an outage. 4xx are real answers."""
    for n in range(attempts):
        req = urllib.request.Request(url, headers=UA)
        try:
            with OPENER.open(req, timeout=30) as r:
                return r.status, dict(r.headers), r.read().decode("utf-8", "replace")
        except urllib.error.HTTPError as e:
            res = e.code, dict(e.headers), e.read().decode("utf-8", "replace") if e.fp else ""
            if e.code != 429 and e.code < 500:
                return res
        except (urllib.error.URLError, OSError) as e:
            res = 0, {}, str(e)
        if n + 1 < attempts:
            time.sleep(3 * (n + 1))
    return res


# Non-HTML files only: Cloudflare injects its analytics beacon into HTML responses, so a page is never byte-identical to its source.
# llms-full.txt carries every page's text and the countdown, so any content or daily-rebuild change alters it.
DEPLOY_MARKERS = (("/llms-full.txt", "llms-full.txt"), ("/sitemap.xml", "sitemap.xml"), ("/robots.txt", "robots.txt"))


def wait_for_deploy(base, minutes, sleep=time.sleep, fetch=None):
    """Poll until the live site serves this checkout's files. Returns the list of paths still different ('' = deployed)."""
    fetch = fetch or get
    deadline = time.time() + minutes * 60
    while True:
        stale = []
        for url_path, rel in DEPLOY_MARKERS:
            with open(os.path.join(ROOT, rel), encoding="utf-8") as fh:
                want = fh.read()
            st, _h, body = fetch(base + url_path)
            if st != 200 or body != want:
                stale.append("%s (HTTP %d)" % (url_path, st))
        if not stale or time.time() >= deadline:
            return stale
        print("waiting for the deploy; still different: %s" % ", ".join(stale), flush=True)
        sleep(30)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--base", default="https://nashiktourism.com")
    ap.add_argument("--wait-minutes", type=float, default=0)
    args = ap.parse_args()
    base = args.base.rstrip("/")
    fails = []
    www = "https://www." + base.split("//", 1)[1]

    def check(ok, what, detail=""):
        print("%s  %s %s" % ("PASS" if ok else "FAIL", what, detail))
        if not ok:
            fails.append(what)

    if args.wait_minutes:
        stale = wait_for_deploy(base, args.wait_minutes)
        check(not stale, "the live site serves this commit's files", "still different after %g min: %s" % (args.wait_minutes, ", ".join(stale)) if stale else "")
    st, _h, nn = get(base + "/nashik-now/")
    built = re.search(r"Page built: <strong>(\d+) (\w+) (\d{4})</strong>", nn)
    try:
        age = (store.today() - dt.datetime.strptime(" ".join(built.groups()), "%d %B %Y").date()).days
    except (AttributeError, ValueError):
        age = None
    check(age is not None and age <= 2, "the live site was built within the last 2 days (the daily rebuild is running)",
          "built %s day(s) ago" % age if age is not None else "no 'Page built' stamp found")
    st, _h, sm = get(base + "/sitemap.xml")
    check(st == 200, "/sitemap.xml", "HTTP %d" % st)
    urls = re.findall(r"<loc>(.*?)</loc>", sm)
    check(len(urls) > 40, "sitemap lists %d URLs" % len(urls))
    pages = {}
    for u in urls:
        st, _h, body = get(u)
        pages[u] = body
        check(st == 200, u, "HTTP %d" % st)

    print("\n-- redirects --")
    rows = json.load(open(os.path.join(DATA, "redirects.json"), encoding="utf-8"))["redirects"]
    for r in rows:
        st, h, _b = get(base + r["from"])
        loc = urljoin(base + r["from"], h.get("Location") or h.get("location") or "")
        st2, _h2, _b2 = get(loc) if loc else (0, {}, "")
        check(st == 301 and loc.rstrip("/") == (base + r["to"]).rstrip("/") and st2 == 200,
              "%s -> %s" % (r["from"], r["to"]), "[%d -> %s -> %d]" % (st, loc.replace(base, ""), st2))

    print("\n-- crawler files --")
    st, _h, robots = get(base + "/robots.txt")
    check(st == 200, "/robots.txt", "HTTP %d" % st)
    check("Content-Signal" not in robots and "BEGIN Cloudflare Managed" not in robots, "robots.txt has no Cloudflare managed block")
    rp = RobotFileParser()
    rp.parse(robots.splitlines())
    for ua in ["OAI-SearchBot", "ChatGPT-User", "PerplexityBot", "Perplexity-User", "Claude-SearchBot", "Claude-User", "GPTBot",
               "ClaudeBot", "Google-Extended", "Bingbot", "Googlebot", "Applebot-Extended", "CCBot", "Amazonbot", "meta-externalagent"]:
        check(rp.can_fetch(ua, base + "/blog/trimbakeshwar-to-nashik-distance-route/"), "robots allows %s" % ua)
    check("Sitemap: %s/sitemap.xml" % base in robots, "robots.txt names the sitemap")
    for path in ("/llms.txt", "/llms-full.txt"):
        st, _h, body = get(base + path)
        check(st == 200 and len(body) > 2000, path, "HTTP %d, %d bytes" % (st, len(body)))
    key = open(os.path.join(REPO, "data", "indexnow-key.txt"), encoding="utf-8").read().strip()
    st, _h, body = get("%s/%s.txt" % (base, key))
    check(st == 200 and body.strip() == key, "IndexNow key file /%s.txt" % key[:6] + "...", "HTTP %d" % st)

    print("\n-- content --")
    bad = [u for u, b in pages.items() if re.search(r"(?i)" + "|".join(["prath" + "amesh", "gaik" + "wad"]), b)]
    check(not bad, "no personal name in any live page", ", ".join(bad))
    st, _h, _b = get(base + "/about/" + "prath" + "amesh" + "/")
    check(st in (404, 410), "old author URL is gone", "HTTP %d" % st)
    st, _h, b = get(base + "/about/editorial-team/")
    check(st == 200, "/about/editorial-team/", "HTTP %d" % st)
    print("\n-- content spot-checks (the deployed build is the current one) --")
    spot = [("/discover-nashik/", ["Places to Visit in Nashik: Top Tourist Places List", '"ItemList"', "places-faq"]),
            ("/events/", ['"@type": "Event"', "Amrut Snan"]),
            ("/kumbh-mela-2027/", ["Dhwajarohan", "12:02 PM", "Verified"]),
            ("/blog/trimbakeshwar-to-nashik-distance-route/", ["29–30 km", "37–39 km"]),
            ("/transport/trimbakeshwar-to-panchavati-ramkund/", ["30–31 km"]),
            ("/blog/kumbh-mela-2027-all-snan-dates/", ["Official Amrut Snan Calendar"])]
    for path, needles in spot:
        st, _h, body = get(base + path)
        for n in needles:
            check(st == 200 and n in body, "%s contains %r" % (path, n))

    print("\n-- best-places URL: 301 on the apex, then 200 --")
    st, h, _b = get(base + "/blog/best-places-to-visit-in-nashik/")
    loc = urljoin(base, h.get("Location") or h.get("location") or "")
    st2 = get(loc)[0] if loc else 0
    check(st == 301 and loc == base + "/discover-nashik/" and st2 == 200, "/blog/best-places-to-visit-in-nashik/", "[%d -> %s -> %d]" % (st, loc or "no Location", st2))

    print("\n-- deliberate 404s (no page covers them) --")
    for gone in ("/sita-guha", "/buddha-vihar", "/radha-nikunj", "/gayatri-mata-mandir"):
        st, _h, _b = get(base + gone)
        check(st == 404, gone, "HTTP %d" % st)
        st, h, _b = get(www + gone)
        loc = urljoin(www + gone, h.get("Location") or "")
        st2 = get(loc)[0] if loc else 0
        print("INFO  www%s -> HTTP %d %s then %d (a 404 here is expected)" % (gone, st, loc, st2))

    print("\n-- www host: every path 301s to the same path on the apex, query kept --")
    www_paths = ["/", "/blog/trimbakeshwar-to-nashik-distance-route/", "/discover-nashik/bhandardara/", "/robots.txt", "/sitemap.xml",
                 "/sita-guha", "/buddha-vihar", "/blog/best-places-to-visit-in-nashik/", "/blog/trimbakeshwar-distance-route/", "/blog/ramkund-ghat-nashik-guide",
                 "/blog/nashik-2-day-itinerary.html", "/this-path-does-not-exist/", "/discover-nashik/?a=1&b=2"]
    for p in www_paths:
        st, h, _b = get(www + p)
        loc = h.get("Location") or h.get("location") or ""
        check(st == 301 and loc == base + p, "www%s" % p, "[%d -> %s]" % (st, loc or "no Location"))

    print("\n%d failure(s)" % len(fails))
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
