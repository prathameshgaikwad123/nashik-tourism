"""NEWS_SITEMAP_ENABLED — one switch for /news-sitemap.xml.

Default OFF: the site does not publish news daily, so the 48-hour window is usually empty and Search Console reports an
empty news sitemap as an error ("Missing XML tag"). Switch it on during the Mela, when updates are daily:

  * set `news.NEWS_SITEMAP_ENABLED` to true in data/site-config.json, or
  * set the environment variable NEWS_SITEMAP_ENABLED=true (wins over the file; useful in CI).

Even when enabled, the build writes the file only if it has at least one <url> entry, and robots.txt lists it only when
the file exists. The NewsArticle schema and timestamps on /updates/ pages are unaffected by this flag.
"""
import os

from . import store

_TRUE = ("1", "true", "yes", "on")


def enabled():
    env = os.environ.get("NEWS_SITEMAP_ENABLED")
    if env is not None and env.strip() != "":
        return env.strip().lower() in _TRUE
    return bool(store.load("site-config").get("news", {}).get("NEWS_SITEMAP_ENABLED", False))
