"""The one definition of how GA4 is loaded (data/site-config.json > analytics, nashiktourism/analytics.js).

Every page that carries analytics gets the same two-part block, built here:

  1. a tiny inline stub that runs first: the dataLayer, a queue that site.js can write to before analytics.js has loaded,
     the configuration for the loader, and Consent Mode v2 defaults with EVERY storage permission denied; and
  2. /analytics.js (deferred, cached), which decides whether anything may be sent (production hostname only, not automation,
     not the owner's own browser), asks for consent, loads Google's library, and sends events only through one scrubbing gate.

Nothing in the page builders knows the measurement ID or the consent mode: change them in data/site-config.json.
"""
import json
import re

from . import store

BEGIN = "<!-- BEGIN:NT-ANALYTICS -->"
END = "<!-- END:NT-ANALYTICS -->"
BLOCK_RE = re.compile(re.escape(BEGIN) + r".*?" + re.escape(END) + r"\n?", re.S)
# the hard-coded block this replaces (identical on every page that had it)
LEGACY_RE = re.compile(
    r'(?:<!-- Deferred third-party: analytics loads last and never blocks rendering -->\s*)?'
    r'<script async src="https://www\.googletagmanager\.com/gtag/js\?id=[^"]*"></script>\s*<script>.*?</script>\n?', re.S)


def config():
    cfg = dict(store.load("site-config").get("analytics") or {})
    consent = dict(cfg.get("consent") or {})
    mode = consent.get("mode", "basic")
    if mode not in ("basic", "advanced"):
        raise SystemExit("data/site-config.json: analytics.consent.mode must be 'basic' or 'advanced', not %r" % mode)
    return {
        "enabled": bool(cfg.get("enabled", True)),
        "id": cfg.get("measurementId", ""),
        "hosts": list(cfg.get("hosts") or []),
        "sitewide": bool(cfg.get("sitewide")),
        "excludePaths": list(cfg.get("excludePaths") or []),
        "mode": mode,
        "version": int(consent.get("version", 1)),
    }


def enabled():
    c = config()
    return bool(c["enabled"] and c["id"])


def excluded(path):
    return any(path.startswith(p) for p in config()["excludePaths"])


def runtime_config():
    """What the browser needs (and nothing else)."""
    c = config()
    return {"id": c["id"], "hosts": c["hosts"], "mode": c["mode"], "v": c["version"]}


def snippet():
    """The block placed once, before </body>, on every page that carries analytics."""
    if not enabled():
        return ""
    cfg = json.dumps(runtime_config(), separators=(",", ":"))
    return (
        BEGIN + "\n"
        "<script>\n"
        "window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments)}\n"
        "window.NTA={q:[],track:function(){this.q.push([0,arguments])},user:function(){this.q.push([1,arguments])}};\n"
        "window.NT_ANALYTICS=" + cfg + ";NT_ANALYTICS.l=location.href;NT_ANALYTICS.r=document.referrer;\n"
        "gtag('consent','default',{ad_storage:'denied',ad_user_data:'denied',ad_personalization:'denied',analytics_storage:'denied'});\n"
        "</script>\n"
        '<script src="/analytics.js" defer></script>\n'
        + END
    )


def strip(html):
    """Remove any analytics block (this one or the legacy hard-coded one) from a page."""
    html = BLOCK_RE.sub("", html)
    return LEGACY_RE.sub("", html)
