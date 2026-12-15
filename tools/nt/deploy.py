"""Shared "is this commit live yet?" logic for verify-live.py and indexnow.py (standard library only).

The host serves the committed nashiktourism/ unchanged, so a deploy is confirmed by comparing live files with the committed ones.
Cloudflare injects its analytics beacon into HTML responses; that one line is removed before comparing, nothing else is normalised.
"""
import os
import sys
import time
import urllib.error
import urllib.request

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

UA = {"User-Agent": "nashiktourism-verify/1.0 (post-deploy check)"}
BEACON = "static.cloudflareinsights.com/beacon.min.js"

# llms-full.txt carries every page's text and the countdown, sitemap.xml the lastmod dates: any content or daily-rebuild change alters them.
DEPLOY_MARKERS = (("/llms-full.txt", "llms-full.txt"), ("/sitemap.xml", "sitemap.xml"), ("/robots.txt", "robots.txt"))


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


def strip_injected(text):
    """Remove the line Cloudflare adds to HTML (its web-analytics beacon). Everything else must match byte for byte."""
    if BEACON not in text:
        return text
    return "".join(l for l in text.splitlines(True) if BEACON not in l)


def differing(base, wanted, fetch=get):
    """wanted: {url_path: expected_text}. Returns the paths whose live body is not the expected text ('' list = all live)."""
    stale = []
    for url_path, want in wanted.items():
        st, _h, body = fetch(base + url_path)
        if st != 200 or strip_injected(body) != want:
            stale.append("%s (HTTP %d)" % (url_path, st))
    return stale
