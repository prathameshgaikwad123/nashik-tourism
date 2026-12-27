"""The prominent page notice (one component): shows a published, live update at the top of the pages named in data/site-alerts.json.

Everything it says is read from the update record: the headline, the summary, the source name and link, the verified and checked dates
and the expiry. Nothing is typed here, so the notice cannot say more than the editor approved. It never says a closed place reopens:
it repeats the record's dates and adds only a statement of what the site does not know.

It has two parts, both generated from the same record: a one-line chip directly under the page title (so the notice is on the first
screen on every phone, where the title block is tall) that links to the full notice, which is the first element of the article body.
Placed by tools/apply-site-alert.py. An alert exists only while its update is live (published, not expired, not archived); the
browser also hides it at the update's expiry time (site.js), so a page built before the expiry does not keep showing it.
"""
import json
import os

from . import content, render, store
from .paths import DATA

B, E = "<!-- BEGIN:NT-SITE-ALERT -->", "<!-- END:NT-SITE-ALERT -->"
CB, CE = "<!-- BEGIN:NT-SITE-ALERT-CHIP -->", "<!-- END:NT-SITE-ALERT-CHIP -->"


def config():
    with open(os.path.join(DATA, "site-alerts.json"), encoding="utf-8") as fh:
        return json.load(fh)["alerts"]


def pages():
    """Every path any alert names (live or not), in file order."""
    seen, out = set(), []
    for a in config():
        for p in a["pages"]:
            if p not in seen:
                seen.add(p)
                out.append(p)
    return out


def live_for(path, when=None):
    """The live update records whose alert is placed on `path`."""
    live = {u["id"]: u for u in content.live_updates(when=when)}
    return [live[a["updateId"]] for a in config() if path in a["pages"] and a["updateId"] in live]


def html(u):
    uid = u["id"]
    exp = (' data-expires="%s"' % render.esc(store.parse_dt(u["expiresAt"], end_of_day=True).isoformat())) if u.get("expiresAt") else ""
    source = (render.ext_link(u["sourceUrl"], render.esc(u["sourceName"]), item=uid) if u.get("sourceUrl") else render.esc(u["sourceName"]))
    checked = u.get("lastCheckedAt") or u.get("verifiedAt")
    when = ("Checked %s." % render.esc(render.fmt_date(checked, short=True))) if checked else ""
    return (B + '\n<section class="site-alert" id="site-alert-%s" role="region" aria-labelledby="sa-h-%s" data-site-alert="%s"%s>\n'
            '  <p class="sa-label"><span class="sa-icon" aria-hidden="true">!</span> Important notice</p>\n'
            '  <h2 class="sa-title" id="sa-h-%s">%s</h2>\n'
            '  <p class="sa-meta">Source: %s. %s</p>\n'
            '  <details class="sa-details"><summary>Full notice and travel advice</summary>\n'
            '  <p class="sa-text">%s</p>\n'
            '  <p class="sa-meta">We have no information about what happens after the dates above, so check the source before you travel. '
            '<a href="/updates/#u-%s">All verified updates</a></p></details>\n'
            '</section>\n' % (render.esc(uid), render.esc(uid), render.esc(uid), exp, render.esc(uid), render.esc(u["title"]),
                              source, when, render.esc(u["summary"]), render.esc(uid))) + E + "\n"


def chip_html(u):
    """The one-line pointer under the page title: link to the dated notice without printing the headline twice."""
    uid = u["id"]
    exp = (' data-expires="%s"' % render.esc(store.parse_dt(u["expiresAt"], end_of_day=True).isoformat())) if u.get("expiresAt") else ""
    # Keep the warning itself visible above the fold. The dated heading and source are always open below.
    label = u["title"].partition(" until ")[0] if " closed to devotees until " in u["title"] else u["title"]
    return (CB + '<p class="sa-chip" data-site-alert="%s"%s><a href="#site-alert-%s"><span class="sa-icon" aria-hidden="true">!</span>'
            '<span class="sa-chip-text"><strong>%s</strong> <span class="sa-chip-more">See dates and notice</span></span></a></p>' % (
                render.esc(uid), exp, render.esc(uid), render.esc(label))) + CE + "\n"
