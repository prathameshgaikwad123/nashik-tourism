"""Advertiser report from a private GA4 export (ENG-001). Standard library only.

Input: a CSV exported from a GA4 Exploration (free-form table; see docs/analytics/ADVERTISER-REPORTING.md) with the columns
Event name, content_id, Event count and, optionally, placement, link_domain, Date, Total users. Comment lines (#) and blank lines, as
GA4 writes them, are ignored. The export holds commercial data and stays OUTSIDE the repository (or in the git-ignored reports/).
Output: Markdown + CSV, totals only, written to a git-ignored folder. Nothing here can reach a visitor: GA4 never holds one.
"""
import csv
import io
import os
import re
import subprocess

from . import sponsors
from .paths import REPO

EVENTS = ("sponsor_impression", "sponsor_click", "sponsor_article_view", "partner_click")
ALIASES = {
    "event_name": "event_name", "event": "event_name",
    "content_id": "content_id", "content id": "content_id", "contentid": "content_id",
    "placement": "placement",
    "link_domain": "link_domain", "link domain": "link_domain",
    "event_count": "event_count", "event count": "event_count", "events": "event_count",
    "total_users": "total_users", "total users": "total_users", "users": "total_users",
    "date": "date", "sponsor_id": "sponsor_id", "sponsor id": "sponsor_id",
}


class ReportError(Exception):
    pass


def _norm(h):
    return ALIASES.get(re.sub(r"\s+", " ", h.strip().lower()), ALIASES.get(re.sub(r"[^a-z0-9]+", "_", h.strip().lower()), None))


def _num(v):
    v = (v or "").strip().replace(",", "")
    if v in ("", "(not set)", "-"):
        return 0
    try:
        return int(float(v))
    except ValueError:
        raise ReportError("not a number: %r" % v)


def _clean(v):
    v = (v or "").strip()
    return "" if v == "(not set)" else v


def parse(text):
    """-> (rows, has_date). rows: dicts with event_name, content_id, placement, link_domain, event_count, total_users (None if absent)."""
    lines = [l for l in io.StringIO(text).read().splitlines() if l.strip() and not l.lstrip().startswith("#")]
    if not lines:
        raise ReportError("the export has no data rows")
    reader = csv.reader(lines)
    head = next(reader)
    cols = {}
    for i, h in enumerate(head):
        k = _norm(h)
        if k and k not in cols:
            cols[k] = i
    for need in ("event_name", "content_id", "event_count"):
        if need not in cols:
            raise ReportError("the export has no %r column (found: %s). Build the Exploration as described in ADVERTISER-REPORTING.md" % (need, ", ".join(head)))
    rows = []
    for r in reader:
        if len(r) < len(head):
            r += [""] * (len(head) - len(r))
        g = lambda k: r[cols[k]] if k in cols else ""   # noqa: E731
        if g("event_name").strip().lower() in ("grand total", "total") or not g("event_name").strip():
            continue
        rows.append({"event_name": g("event_name").strip(), "content_id": _clean(g("content_id")), "placement": _clean(g("placement")),
                     "link_domain": _clean(g("link_domain")), "event_count": _num(g("event_count")),
                     "total_users": _num(g("total_users")) if "total_users" in cols else None, "date": g("date").strip()})
    return rows, "date" in cols


def ratio(a, b):
    return None if not b else a / b


def compute(rows, has_date, sponsor_id):
    reg = {s["id"]: s for s in sponsors.registry()}
    if sponsor_id not in reg:
        raise ReportError("unknown sponsor %r (known: %s)" % (sponsor_id, ", ".join(sorted(reg))))
    mine = {p["contentId"]: p for p in reg[sponsor_id]["placements"]}
    every = {p["contentId"] for _, p in sponsors.placements()}
    out = {"sponsor": reg[sponsor_id], "content": {}, "unknown": sorted({r["content_id"] for r in rows if r["content_id"] and r["content_id"] not in every}),
           "other_sponsors": sorted({r["content_id"] for r in rows if r["content_id"] in every and r["content_id"] not in mine}),
           "has_date": has_date, "warnings": []}
    for cid, p in mine.items():
        mine_rows = [r for r in rows if r["content_id"] == cid and r["event_name"] in EVENTS]
        c = {"path": p["path"], "partner_domains": p["partnerDomains"], "counts": {e: 0 for e in EVENTS}, "users": {e: None for e in EVENTS}, "partner": {}, "rows": len(mine_rows)}
        for e in EVENTS:
            er = [r for r in mine_rows if r["event_name"] == e]
            c["counts"][e] = sum(r["event_count"] for r in er)
            if len(er) == 1 and er[0]["total_users"] is not None and not has_date:
                c["users"][e] = er[0]["total_users"]
        for r in mine_rows:
            if r["event_name"] == "partner_click":
                d = r["link_domain"] or "(not set)"
                c["partner"][d] = c["partner"].get(d, 0) + r["event_count"]
                if r["link_domain"] and r["link_domain"] not in p["partnerDomains"]:
                    out["warnings"].append("%s: partner clicks to %s, which is not in data/sponsors.json partnerDomains" % (cid, r["link_domain"]))
        k = c["counts"]
        c["card_ctr"] = ratio(k["sponsor_click"], k["sponsor_impression"])
        c["partner_rate"] = ratio(k["partner_click"], k["sponsor_article_view"])
        if not mine_rows:
            out["warnings"].append("%s: no events for this content in the export (check the date range and the content_id filter)" % cid)
        out["content"][cid] = c
    return out


def pct(x):
    return "n/a" if x is None else "%.1f%%" % (100 * x)


def n(x):
    return "{:,}".format(x)


def markdown(res, period):
    s = res["sponsor"]
    L = ["# Sponsored content report: %s" % s["name"], "", "Period: **%s**. Source: Google Analytics 4 export, totals only. Generated by `tools/advertiser-report.py`." % period, ""]
    L += ["| Content | Card impressions | Card clicks | Card click rate | Article views | Partner-site clicks | Partner click rate |", "|---|---:|---:|---:|---:|---:|---:|"]
    for cid, c in res["content"].items():
        k = c["counts"]
        L.append("| `%s` | %s | %s | %s | %s | %s | %s |" % (cid, n(k["sponsor_impression"]), n(k["sponsor_click"]), pct(c["card_ctr"]),
                                                          n(k["sponsor_article_view"]), n(k["partner_click"]), pct(c["partner_rate"])))
    for cid, c in res["content"].items():
        L += ["", "## `%s`" % cid, "", "Page: `%s`" % c["path"], ""]
        if c["partner"]:
            L += ["Partner-site clicks by destination:", ""] + ["- %s: %s" % (d, n(v)) for d, v in sorted(c["partner"].items(), key=lambda x: -x[1])]
        else:
            L += ["No partner-site clicks recorded."]
        have = {e: u for e, u in c["users"].items() if u is not None}
        if have:
            L += ["", "Unique users (GA4, whole period): " + ", ".join("%s %s" % (e.replace("_", " "), n(u)) for e, u in have.items())]
    L += ["", "## How to read these numbers", "",
          "- **Card impressions**: a sponsored card was at least half on screen for a continuous second (once per visit to the page). **Card clicks**: clicks on that card. **Card click rate** = clicks ÷ impressions.",
          "- **Article views**: a visitor opened the sponsored article. **Partner-site clicks**: clicks on the sponsor's own links inside it. **Partner click rate** = partner-site clicks ÷ article views.",
          "- Only visitors who accepted analytics are counted, so every figure is a **lower bound** on real activity. Automated traffic, previews and the publisher's own visits are excluded at source.",
          "- Totals only: no individual visitor, device or form detail is held or shown. Small numbers move a lot; compare periods, not single days.",
          "- Partner-site clicks are clicks, not enquiries or sales: this site cannot see what happens on the sponsor's site."]
    if res["has_date"]:
        L += ["- Unique-user figures are omitted because the export was split by date (GA4 cannot add daily users without double counting). Export without the Date column to include them."]
    if res["warnings"] or res["unknown"] or res["other_sponsors"]:
        L += ["", "## Data checks (for the publisher, not the advertiser)", ""]
        L += ["- " + w for w in res["warnings"]]
        if res["unknown"]:
            L.append("- content_id values in the export that are not in data/sponsors.json: " + ", ".join(res["unknown"]))
        if res["other_sponsors"]:
            L.append("- the export also contained other sponsors' content, which was left out: " + ", ".join(res["other_sponsors"]))
    return "\n".join(L) + "\n"


def csv_text(res, period):
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator="\n")
    w.writerow(["period", "sponsor_id", "content_id", "card_impressions", "card_clicks", "card_click_rate", "article_views", "partner_clicks", "partner_click_rate"])
    for cid, c in res["content"].items():
        k = c["counts"]
        w.writerow([period, res["sponsor"]["id"], cid, k["sponsor_impression"], k["sponsor_click"], "" if c["card_ctr"] is None else round(c["card_ctr"], 4),
                    k["sponsor_article_view"], k["partner_click"], "" if c["partner_rate"] is None else round(c["partner_rate"], 4)])
    return buf.getvalue()


def inside_repo_and_tracked(path):
    """True if `path` is inside this repository and would NOT be ignored by git (so it could end up in a commit)."""
    real = os.path.realpath(path)
    repo = os.path.realpath(REPO)
    if not (real == repo or real.startswith(repo + os.sep)):
        return False
    r = subprocess.run(["git", "-C", repo, "check-ignore", "-q", real], capture_output=True)
    return r.returncode != 0
