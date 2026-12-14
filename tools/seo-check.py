#!/usr/bin/env python3
"""
SEO, structured-data and link audit for the built site. No network.

    python3 tools/seo-check.py            # report; exit 1 on errors
    python3 tools/seo-check.py --json reports/seo.json

Errors (fail):
  missing/duplicate <title>, missing/duplicate meta description, missing or wrong
  canonical, accidental noindex on an indexable page, an indexable page missing
  from sitemap.xml (or a noindex/missing page IN it), invalid JSON-LD, broken
  breadcrumb, missing Open Graph / Twitter tags, anything other than exactly one
  <h1>, broken internal links and broken #anchors, images without alt/size.
  Crawl and identity rules (Step 01): sitemap.xml parses, every <loc> is an absolute
  https URL on the production origin with no query, lastmod is a real past date and
  equals the page's Article dateModified; robots.txt names the sitemap and lets
  Googlebot, Bingbot and OAI-SearchBot fetch every sitemap URL and the CSS/JS;
  /preview/ stays disallowed, noindex and header-protected; og:url equals the
  canonical; share images are absolute https and local ones exist; one name per
  JSON-LD @id; no "</script" inside JSON-LD; every Article has an image; the 404
  page is noindex; _redirects has no wildcard rules and a no-slash 301 for every
  page; every indexable /blog/ guide is listed on /blog/; every indexable,
  non-sponsored page is in the site search index.
Warnings: heading-level skips, orphan pages (no inbound link), title/description
length, links to pages carrying noindex.
"""
import json
import os
import re
import sys
from collections import defaultdict
from html.parser import HTMLParser
from urllib.parse import unquote, urlparse

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from nt.paths import ROOT, SITE, REPORTS  # noqa: E402

SKIP_FILES = {"nav-template.html"}
VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "param", "source", "track", "wbr"}


class Page(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.title = None
        self._in_title = False
        self.meta = {}
        self.robots_metas = []      # every robots / googlebot / bingbot directive: crawlers apply the most restrictive one
        self.canonical = []
        self.headings = []
        self.ids = set()
        self.links = []
        self.imgs = []
        self.jsonld = []
        self._ld = None
        self._h = None
        self.lang = None
        self.has_main = 0
        self.has_skip = False
        self.in_head = True

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if "id" in a:
            self.ids.add(a["id"])
        if tag == "html":
            self.lang = a.get("lang")
        elif tag == "title":
            self._in_title = True
            self.title = ""
        elif tag == "meta":
            key = a.get("name") or a.get("property")
            if key:
                self.meta[key.lower()] = a.get("content", "")
                if key.lower() in ("robots", "googlebot", "bingbot"):
                    self.robots_metas.append(a.get("content", "").lower())
                    self.meta["robots"] = ", ".join(self.robots_metas)   # every rule that reads meta["robots"] sees all directives
        elif tag == "link" and "canonical" in (a.get("rel") or "").split():
            self.canonical.append(a.get("href"))
        elif tag == "script" and a.get("type") == "application/ld+json":
            self._ld = ""
        elif tag in ("h1", "h2", "h3", "h4", "h5", "h6"):
            self._h = [int(tag[1]), ""]
        elif tag == "a" and a.get("href") is not None:
            self.links.append(a["href"])
            if a.get("href") == "#main" and "skip-link" in (a.get("class") or ""):
                self.has_skip = True
        elif tag == "img":
            self.imgs.append(a)
        elif tag == "main":
            self.has_main += 1

    def handle_endtag(self, tag):
        if tag == "title":
            self._in_title = False
        elif tag == "script" and self._ld is not None:
            self.jsonld.append(self._ld)
            self._ld = None
        elif tag in ("h1", "h2", "h3", "h4", "h5", "h6") and self._h:
            self.headings.append((self._h[0], re.sub(r"\s+", " ", self._h[1]).strip()))
            self._h = None

    def handle_data(self, data):
        if self._in_title and self.title is not None:
            self.title += data
        if self._ld is not None:
            self._ld += data
        if self._h is not None:
            self._h[1] += data


def page_url(full):
    rel = os.path.relpath(full, ROOT).replace(os.sep, "/")
    if rel == "index.html":
        return "/"
    if rel.endswith("/index.html"):
        return "/" + rel[:-len("index.html")]
    return "/" + rel


def load_sitemap():
    p = os.path.join(ROOT, "sitemap.xml")
    return set(re.findall(r"<loc>%s(.*?)</loc>" % re.escape(SITE), open(p, encoding="utf-8").read()))


CRAWLERS = ("Googlebot", "Bingbot", "OAI-SearchBot")      # search engines and ChatGPT search; the training-crawler policy is the owner's and is not tested here
ESSENTIAL_ASSETS = ("/style.css", "/site.js", "/search.js")


def _ld_nodes(obj):
    if isinstance(obj, dict):
        yield obj
        for v in obj.values():
            yield from _ld_nodes(v)
    elif isinstance(obj, list):
        for v in obj:
            yield from _ld_nodes(v)


def crawl_and_identity_checks(pages, raw_pages, indexable, err):
    """Crawlability, sitemap, canonical and entity rules added in Step 01 (see the module docstring)."""
    import xml.etree.ElementTree as ET
    from urllib.robotparser import RobotFileParser
    from nt import store

    today = store.now().date().isoformat()
    origin = urlparse(SITE)

    # sitemap.xml: parses, absolute production URLs, honest lastmod
    lastmods = {}
    try:
        root = ET.parse(os.path.join(ROOT, "sitemap.xml")).getroot()
        ns = {"s": "http://www.sitemaps.org/schemas/sitemap/0.9"}
        for u in root.findall("s:url", ns):
            loc = (u.findtext("s:loc", default="", namespaces=ns) or "").strip()
            lm = (u.findtext("s:lastmod", default="", namespaces=ns) or "").strip()
            p = urlparse(loc)
            if p.scheme != "https" or p.netloc != origin.netloc or p.query or p.fragment or not p.path.endswith("/"):
                err(loc, "sitemap <loc> must be an absolute https URL on %s with a trailing slash and no query" % origin.netloc)
            if lm:
                if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", lm):
                    err(p.path, "sitemap lastmod %r is not YYYY-MM-DD" % lm)
                elif lm > today:
                    err(p.path, "sitemap lastmod %s is in the future" % lm)
                lastmods[p.path] = lm
    except (ET.ParseError, OSError) as e:
        err("/sitemap.xml", "sitemap does not parse: %s" % e)

    # robots.txt: names the sitemap, and the search crawlers can reach every sitemap URL and the assets that render it
    robots_txt = open(os.path.join(ROOT, "robots.txt"), encoding="utf-8").read()
    if "Sitemap: %s/sitemap.xml" % SITE not in robots_txt.splitlines():
        err("/robots.txt", "robots.txt must name %s/sitemap.xml" % SITE)
    rp = RobotFileParser()
    rp.parse(robots_txt.splitlines())
    for bot in CRAWLERS:
        for p in sorted(set(lastmods) | set(ESSENTIAL_ASSETS)):
            if not rp.can_fetch(bot, SITE + p):
                err(p, "robots.txt blocks %s" % bot)
    # private previews: disallowed, noindex in the page, and noindex by header (Cloudflare Pages _headers)
    if "Disallow: /preview/" not in robots_txt:
        err("/robots.txt", "robots.txt must Disallow /preview/")
    headers = open(os.path.join(ROOT, "_headers"), encoding="utf-8").read()
    if not re.search(r"^/preview/\*\n\s+X-Robots-Tag: noindex", headers, re.M):
        err("/_headers", "/preview/* must send X-Robots-Tag: noindex")
    for path, p in pages.items():
        if path.startswith("/preview/") and "noindex" not in p.meta.get("robots", ""):
            err(path, "preview page without noindex")
    if "noindex" not in pages.get("/404.html", Page()).meta.get("robots", ""):
        err("/404.html", "the 404 page must carry noindex (the host also serves it at /404 with a 200)")

    # _redirects: permanent, no wildcards that could swallow real paths, and a no-slash rule for every page
    rules = [ln.split() for ln in open(os.path.join(ROOT, "_redirects"), encoding="utf-8").read().splitlines()
             if ln.strip() and not ln.lstrip().startswith("#")]
    sources = {}
    for r in rules:
        if len(r) != 3 or r[2] != "301":
            err("/_redirects", "rule is not 'from to 301': %s" % " ".join(r))
        elif "*" in r[0] or ":" in r[0]:
            err("/_redirects", "wildcard/placeholder rule could swallow real paths: %s" % " ".join(r))
        else:
            sources[r[0]] = r[1]
    for path in sorted(pages):
        if path.endswith("/") and path != "/" and sources.get(path.rstrip("/")) != path:
            err(path, "no '%s %s 301' rule in _redirects" % (path.rstrip("/"), path))

    # page-level: canonical/og:url agreement, share images, JSON-LD identity and safety
    names_by_id = defaultdict(set)
    for path, p in sorted(pages.items()):
        raw = raw_pages[path]
        if p.canonical and p.meta.get("og:url") and p.meta["og:url"] != p.canonical[0]:
            err(path, "og:url %s != canonical %s" % (p.meta["og:url"], p.canonical[0]))
        for key in ("og:image", "twitter:image"):
            v = p.meta.get(key)
            if not v:
                continue
            u = urlparse(v)
            if u.scheme != "https":
                err(path, "%s must be an absolute https URL: %s" % (key, v[:80]))
            elif u.netloc == origin.netloc and not os.path.isfile(os.path.join(ROOT, unquote(u.path).lstrip("/"))):
                err(path, "%s points at a missing file: %s" % (key, u.path))
        for block in p.jsonld:
            if re.search(r"</script|<!--", block, re.I):
                err(path, "JSON-LD contains '</script' or '<!--' (unsafe inside a script element)")
            try:
                data = json.loads(block)
            except ValueError:
                continue      # reported above
            for n in _ld_nodes(data):
                if n.get("@id") and n.get("name") and n.get("@type"):
                    names_by_id[n["@id"]].add(n["name"])
                if n.get("@type") in ("Article", "NewsArticle", "BlogPosting") and path in indexable:
                    if not n.get("image"):
                        err(path, "%s structured data has no image" % n["@type"])
                    dm = str(n.get("dateModified", ""))[:10]
                    if dm and path in lastmods and lastmods[path] != dm:
                        err(path, "sitemap lastmod %s != %s dateModified %s" % (lastmods[path], n["@type"], dm))
    for i, names in sorted(names_by_id.items()):
        if len(names) > 1:
            err(i, "one JSON-LD @id carries several names: %s" % " | ".join(sorted(names)))

    # the guide index: every indexable /blog/ guide is listed on /blog/ (a guide published without a posts.json entry used to vanish from it)
    blog_index = set(re.findall(r'href="(/blog/[^"#?]+/)"', raw_pages.get("/blog/", "")))
    for path in sorted(indexable):
        if path.startswith("/blog/") and path != "/blog/" and path not in blog_index:
            err(path, "indexable guide not listed on /blog/ (add it to posts.json)")

    # site search: every indexable page a reader can reach must also be findable (paid posts are listed only on /blog/)
    try:
        docs = json.load(open(os.path.join(ROOT, "search-index.json"), encoding="utf-8"))["docs"]
        in_search = {d["u"] for d in docs}
        for path in sorted(indexable - {"/404.html", "/search/"}):
            if path.endswith("/") and path not in in_search and "data-sponsored-disclosure" not in raw_pages[path]:
                err(path, "indexable page missing from search-index.json")
    except (OSError, ValueError, KeyError) as e:
        err("/search-index.json", "search index unreadable: %s" % e)


def main():
    pages, errors, warnings, page_text, raw_pages = {}, [], [], {}, {}
    for dirpath, _d, files in os.walk(ROOT):
        for n in files:
            if n.endswith(".html") and n not in SKIP_FILES:
                full = os.path.join(dirpath, n)
                p = Page()
                raw_html = open(full, encoding="utf-8").read()
                p.feed(raw_html)
                pages[page_url(full)] = p
                raw_pages[page_url(full)] = raw_html
                page_text[page_url(full)] = re.sub(r"<[^>]+>", " ", re.sub(r"<(script|style).*?</\1>", " ", raw_html, flags=re.S))

    def err(path, msg):
        errors.append("%s: %s" % (path, msg))

    def warn(path, msg):
        warnings.append("%s: %s" % (path, msg))

    sitemap = load_sitemap()
    titles, descs = defaultdict(list), defaultdict(list)
    inbound = defaultdict(set)
    indexable = set()
    for path, p in sorted(pages.items()):
        robots = p.meta.get("robots", "")
        noindex = "noindex" in robots or "none" in re.split(r"[\s,]+", robots)
        if len(p.robots_metas) > 1:
            err(path, "%d robots meta tags (%s): crawlers apply the most restrictive, keep one" % (len(p.robots_metas), " | ".join(p.robots_metas)))
        if not noindex:
            indexable.add(path)
        if not p.title or not p.title.strip():
            err(path, "missing <title>")
        else:
            titles[p.title.strip()].append(path)
            if len(p.title) > 70:
                warn(path, "title is %d chars (>70)" % len(p.title))
        d = p.meta.get("description")
        if not d:
            err(path, "missing meta description")
        else:
            descs[d.strip()].append(path)
            if len(d) > 170 or len(d) < 50:
                warn(path, "meta description is %d chars" % len(d))
        if path != "/404.html":
            want = SITE + path
            if len(p.canonical) != 1:
                err(path, "expected exactly one canonical, found %d" % len(p.canonical))
            elif p.canonical[0] != want:
                err(path, "canonical %s != %s" % (p.canonical[0], want))
        standalone = path.startswith("/embed/") and noindex      # iframe card: no share cards, no site chrome, so no skip link
        for k in () if standalone else ("og:title", "og:description", "og:url", "og:image", "twitter:card"):
            if not p.meta.get(k):
                err(path, "missing " + k)
        want_lang = {"mr": "mr", "hi": "hi"}.get(path.split("/")[1], "en") if path.startswith(("/mr/", "/hi/")) else "en"
        if p.lang != want_lang:
            err(path, "html lang is %r, expected %r" % (p.lang, want_lang))
        if "viewport" not in p.meta:
            err(path, "missing viewport meta")
        if not p.has_skip and not standalone:
            err(path, "missing skip link")
        if p.has_main != 1:
            err(path, "expected one <main>, found %d" % p.has_main)
        h1 = [h for h in p.headings if h[0] == 1]
        if len(h1) != 1:
            err(path, "expected exactly one <h1>, found %d" % len(h1))
        prev = 0
        for lvl, text in p.headings:
            if prev and lvl > prev + 1:
                warn(path, "heading level jumps h%d -> h%d (%s)" % (prev, lvl, text[:40]))
                break
            prev = lvl
        for raw in p.jsonld:
            try:
                data = json.loads(raw)
            except ValueError as e:
                err(path, "invalid JSON-LD: %s" % e)
                continue
            for node in (data.get("@graph") or [data]):
                typ = node.get("@type")
                # Structured data must never claim more than the page shows: no invented
                # prices, availability, ratings or reviews.
                if typ in ("Offer", "AggregateOffer", "AggregateRating", "Review", "Rating") or any(
                        k in node for k in ("offers", "aggregateRating", "review", "priceRange", "isAccessibleForFree")):
                    err(path, "structured data carries %s — never publish prices, ratings, reviews or availability we have not verified" % (typ or "an offer/rating property"))
                if typ == "FAQPage":
                    for q in node.get("mainEntity", []):
                        if re.sub(r"\W+", " ", q.get("name", "")).strip().lower()[:50] not in re.sub(r"\W+", " ", page_text.get(path, "")).lower():
                            warn(path, "FAQ question not found in visible text: %s" % q.get("name", "")[:50])
                if typ == "Article" and not (node.get("headline") and node.get("datePublished")):
                    err(path, "Article structured data needs headline and datePublished")
                if typ in ("Article", "BlogPosting"):
                    if not node.get("dateModified"):
                        err(path, "Article needs dateModified")
                    elif node["dateModified"][:10] < node["datePublished"][:10]:
                        err(path, "dateModified is before datePublished")
                    graph = data.get("@graph") or []
                    ids = {n.get("@id"): n.get("@type") for n in graph}
                    auth = node.get("author")
                    aid = auth.get("@id") if isinstance(auth, dict) else None
                    if not (isinstance(auth, dict) and auth.get("@type") == "Organization"):
                        err(path, "Article author must be the site's Organization (no personal names)")
                    if not node.get("publisher"):
                        err(path, "Article needs a publisher")
                    if not node.get("mainEntityOfPage"):
                        err(path, "Article needs mainEntityOfPage")
                    if "data-byline" not in raw_pages[path]:
                        err(path, "Article page has no visible byline with last-updated / last-verified dates")
                    if not any(n.get("@type") == "BreadcrumbList" for n in graph):
                        err(path, "Article page has no BreadcrumbList")
                if typ == "Event":
                    for k in ("name", "startDate", "location", "eventStatus", "eventAttendanceMode"):
                        if not node.get(k):
                            err(path, "Event structured data missing %s" % k)
                    if not (node.get("location") or {}).get("address"):
                        err(path, "Event location needs an address")
                if node.get("@type") == "BreadcrumbList":
                    items = node.get("itemListElement", [])
                    if [i["position"] for i in items] != list(range(1, len(items) + 1)):
                        err(path, "breadcrumb positions are not sequential")
                    if items and items[-1]["item"].rstrip("/") != (SITE + path).rstrip("/") and path != "/404.html":
                        warn(path, "last breadcrumb item is not this page")
        for im in p.imgs:
            src = im.get("src", "")
            if im.get("alt") is None:
                err(path, "img without alt: %s" % src[:60])
            if "width" not in im or "height" not in im:
                err(path, "img without width/height: %s" % src[:60])
        if noindex and path in sitemap:
            err(path, "noindex page listed in sitemap.xml")

    # Quick answers: 40-60 words, and every guide has one.
    for path, raw in sorted(raw_pages.items()):
        m = re.search(r'data-quick-answer>.*?<p class="qa-text">(.*?)</p>', raw, re.S)
        if m:
            n = len(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", m.group(1))).split())
            if not 40 <= n <= 60:
                err(path, "quick answer is %d words (must be 40-60)" % n)
        elif "data-reading-body" in raw and "noindex" not in raw[:6000] and "data-sponsored-disclosure" not in raw:   # a partner post carries no answer box
            err(path, "guide has no quick answer")

    # Sponsored content is never "Verified", and its outbound links are sponsored + nofollow.
    for path, raw in sorted(raw_pages.items()):
        for blk in re.findall(r'<aside class="sponsored-block".*?</aside>', raw, re.S):
            if re.search(r"st-verified|st-confirmed|>\s*Verified\b", blk):
                err(path, "sponsored block carries a Verified/Confirmed status")
            for a in re.findall(r"<a\s[^>]*href=\"https?://[^\"]*\"[^>]*>", blk):
                if "nashiktourism.com" in a:
                    continue
                if not ("sponsored" in a and "nofollow" in a):
                    err(path, "sponsored block has an outbound link without rel=sponsored nofollow")

    # Redirect integrity: targets exist, sources do not, nothing internal points at a source.
    redirect_src = {}
    try:
        for r in json.load(open(os.path.join(os.path.dirname(ROOT), "data", "redirects.json"), encoding="utf-8"))["redirects"]:
            redirect_src[r["from"]] = r["to"]
            if r["to"] not in pages:
                err(r["from"], "redirect target %s does not exist" % r["to"])
            if r["from"] in pages:
                err(r["from"], "redirect source is still a live page")
            if r["from"] in sitemap:
                err(r["from"], "redirected URL is listed in sitemap.xml")
    except (OSError, ValueError):
        pass

    for t, ps in titles.items():
        if len(ps) > 1:
            for path in ps:
                if path != "/404.html":
                    err(path, "duplicate title shared with %s" % ", ".join(x for x in ps if x != path))
    for dsc, ps in descs.items():
        if len(ps) > 1:
            for path in ps:
                if path != "/404.html":
                    err(path, "duplicate description shared with %s" % ", ".join(x for x in ps if x != path))

    for path in sorted(indexable - {"/404.html"}):
        if path not in sitemap:
            err(path, "indexable page missing from sitemap.xml")
    for u in sorted(sitemap):
        if u not in pages:
            err(u, "listed in sitemap.xml but no such page")

    # Internal links and anchors.
    static_files = set()
    for dirpath, _d, files in os.walk(ROOT):
        for n in files:
            if not n.endswith(".html"):
                static_files.add("/" + os.path.relpath(os.path.join(dirpath, n), ROOT).replace(os.sep, "/"))
    for path, p in sorted(pages.items()):
        for href in p.links:
            if not href or href.startswith(("mailto:", "tel:", "javascript:", "data:")):
                continue
            u = urlparse(href)
            if u.scheme in ("http", "https"):
                if u.netloc.replace("www.", "") != "nashiktourism.com":
                    continue
                target, frag = u.path or "/", u.fragment
            elif u.netloc:
                continue
            else:
                if href.startswith("#"):
                    target, frag = path, href[1:]
                else:
                    target, frag = unquote(u.path) or path, u.fragment
                    if not target.startswith("/"):
                        base = path if path.endswith("/") else os.path.dirname(path) + "/"
                        target = os.path.normpath(base + target).replace(os.sep, "/")
                        if not target.endswith("/") and "." not in os.path.basename(target):
                            target += "/"
            if target in redirect_src or (target + "/" in redirect_src and False):
                err(path, "internal link %s points at a redirected URL; link to %s" % (href, redirect_src[target]))
                continue
            if target in static_files:
                continue
            if target not in pages:
                if target + "/" in pages:
                    warn(path, "link %s lacks trailing slash (redirect hop)" % href)
                    target += "/"
                else:
                    err(path, "broken internal link %s" % href)
                    continue
            if target != path:
                inbound[target].add(path)
            if frag and frag not in pages[target].ids and frag != "top":
                err(path, "broken anchor %s (no id=%r on %s)" % (href, frag, target))
            if (target in pages and "noindex" in pages[target].meta.get("robots", "") and target not in ("/search/",)
                    and "noindex" not in pages[path].meta.get("robots", "")):   # a noindex page may link to its own noindex siblings
                warn(path, "links to noindex page %s" % target)
    for path in sorted(indexable - {"/", "/404.html"}):
        if not inbound[path]:
            warn(path, "orphan: no internal link points here")

    # posts.json feeds the guide cards, the homepage and the search index: it must say what the page says.
    import html as _h
    try:
        for post in json.load(open(os.path.join(ROOT, "posts.json"), encoding="utf-8")):
            pg = pages.get("/blog/%s/" % post["slug"])
            if pg is None:
                err("/blog/%s/" % post["slug"], "listed in posts.json but no such page")
                continue
            if (pg.title or "").strip() != post["title"].strip():
                err("/blog/%s/" % post["slug"], "posts.json title differs from the page <title>")
            if pg.meta.get("description", "").strip() != post["excerpt"].strip():
                err("/blog/%s/" % post["slug"], "posts.json excerpt differs from the page meta description")
    except (OSError, ValueError):
        pass

    crawl_and_identity_checks(pages, raw_pages, indexable, err)

    print("pages: %d (%d indexable); sitemap URLs: %d" % (len(pages), len(indexable), len(sitemap)))
    for w in warnings:
        print("  warn  " + w)
    for e in errors:
        print("  ERROR " + e)
    print("\nseo-check: %d error(s), %d warning(s)" % (len(errors), len(warnings)))
    if "--json" in sys.argv:
        out = sys.argv[sys.argv.index("--json") + 1]
        os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
        json.dump({"errors": errors, "warnings": warnings, "pages": len(pages)}, open(out, "w"), indent=2)
    sys.exit(1 if errors else 0)


if __name__ == "__main__":
    main()
