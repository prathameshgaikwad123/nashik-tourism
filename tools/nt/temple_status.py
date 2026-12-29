"""Is Trimbakeshwar temple open? One answer for the temple guide's title, description, section and FAQ (data/temple-status.json).

Four states, decided from the update records and the build time, never from a typed date:
  closed       the closure notice is approved, confirmed and in force
  unconfirmed  the closure's last day has passed and nobody has confirmed that darshan resumed (an end date is not a reopening)
  reopened     an approved, confirmed update says darshan has resumed, and that update is still live
  normal       that update has expired: the ordinary temple guide
"""
import datetime as dt

from . import content, store
from .render import esc, ext_link, fmt_date

NOTICES = "https://www.trimbakeshwartrust.com/news_feed_grid"
UNI = ("UNI", "https://www.uniindia.com/west-india/religion-maha-trimbakeshwar-02by1/263749")
FPJ = ("Free Press Journal", "https://www.freepressjournal.in/lifestyle/trimbakeshwar-temple-to-remain-closed-for-58-days-ahead-of-kumbh-mela-check-dates-and-more-details")
GUIDE_TITLE = "Trimbakeshwar Temple Guide: Darshan, Pujas, How to Reach"
GUIDE_DESC = "Trimbakeshwar temple guide: darshan pass and queue, dress rules, Kaal Sarp and Narayan Nagbali pujas, how to reach, Kushavarta and Kumbh 2027."


def config():
    return store.load("temple-status")


def _approved(u):
    return bool(u and u.get("status") == "confirmed" and u.get("contentStatus") == "published" and u.get("approvedBy") and u.get("approvedAt"))


def state(when=None, cfg=None, updates=None):
    """(state name, the update record it rests on)."""
    when, cfg = when or store.now(), cfg or config()
    ups = {u["id"]: u for u in (content.all_updates() if updates is None else updates)}
    closure, opened = ups.get(cfg["closureUpdateId"]), ups.get(cfg.get("reopenedUpdateId"))
    if _approved(opened) and store.parse_dt(opened["publishedAt"]) <= when:
        live = not opened.get("expiresAt") or when <= store.parse_dt(opened["expiresAt"], end_of_day=True)
        return ("reopened" if live else "normal"), opened
    if _approved(closure) and store.parse_dt(closure["publishedAt"]) <= when < store.parse_dt(closure["expiresAt"]):
        return "closed", closure
    return "unconfirmed", closure


def last_closed_day(u):
    return (dt.date.fromisoformat(u["expiresAt"][:10]) - dt.timedelta(days=1)).isoformat()


def texts(when=None, cfg=None, updates=None):
    """title, description, HTML for the section, and the plain FAQ answer."""
    name, u = state(when, cfg, updates)
    out = {"state": name, "title": GUIDE_TITLE, "description": GUIDE_DESC}
    link = '<a href="%s">temple Trust&rsquo;s latest notices</a>' % NOTICES
    if name in ("closed", "unconfirmed"):
        end, short = fmt_date(last_closed_day(u)), fmt_date(last_closed_day(u), short=True)
        checked = fmt_date(u.get("lastCheckedAt") or u["verifiedAt"])
    if name == "closed":
        out["title"] = "Trimbakeshwar Temple: Is It Open? Closed Until %s" % short
        out["description"] = "Trimbakeshwar temple is closed to devotees until %s, says the Trust. What continues, how the darshan pass works and how to check." % end
        out["html"] = (
            '<p><strong>No. The temple is closed to devotees until %s.</strong> The %s gives these dates, under the Collector&rsquo;s order (checked %s).</p>\n'
            '        <p>We have found no announcement of the day darshan starts again. The last day of the closure is not a confirmed opening, so do not book transport for the next day on that basis alone.</p>\n'
            '        <p>Worship inside the temple was reported to continue without visitors (%s), and the Trust&rsquo;s online darshan was reported to stay available (%s). Check the Trust&rsquo;s site for both.</p>'
            % (esc(end), ext_link(u["sourceUrl"], "Trust&rsquo;s notice"), esc(checked), ext_link(FPJ[1], FPJ[0]), ext_link(UNI[1], UNI[0])))
        out["faq"] = "No. The temple Trust's notice says it is closed to all devotees until %s. We have found no announcement of the day darshan starts again, so check the Trust's notices before you travel." % end
    elif name == "unconfirmed":
        out["title"] = "Trimbakeshwar Temple: Is It Open Now? Latest Status"
        out["description"] = "Is Trimbakeshwar temple open now? The closure ran to %s. What is confirmed, how the darshan pass works and how to check before you travel." % end
        out["html"] = (
            '<p><strong>We cannot confirm it yet.</strong> The announced closure ran until %s and that date has passed, but we have not confirmed that darshan has started again. A closure end date alone does not confirm it.</p>\n'
            '        <p>Check the %s, and look for any extension, before you book transport.</p>' % (esc(end), link))
        out["faq"] = "We cannot confirm it yet. The announced closure ran until %s, but we have not confirmed that darshan has started again. Check the Trust's notices before you travel." % end
    elif name == "reopened":
        out["title"] = "Trimbakeshwar Temple Has Reopened: Darshan and How to Reach"
        out["description"] = "Trimbakeshwar temple has reopened to devotees. How the darshan pass works, queue advice, dress rules, pujas and how to reach the temple."
        out["html"] = ('<p><strong>Yes, the temple has reopened to devotees.</strong> %s (Source: %s, checked %s.)</p>\n        <p>Check the %s for the day you travel.</p>'
                       % (esc(u["summary"]), ext_link(u["sourceUrl"], esc(u["sourceName"])), esc(fmt_date(u.get("lastCheckedAt") or u["verifiedAt"])), link))
        out["faq"] = "Yes. %s Check the Trust's notices for the day you travel." % u["summary"]
    else:
        out["html"] = ('<p>Check the %s before leaving for Trimbakeshwar. Look for an order covering your travel date: the temple has closed at short notice for heavy rain and by official order.</p>' % link)
        out["faq"] = "Check the temple Trust's latest notices for your travel date. The temple has closed at short notice before, for heavy rain and by official order."
    return out
