"""The Kumbh countdown: ONE place that decides which date to count down to.

It reads data/facts.json and nothing else. No date is typed in here and none is invented:

  * the target is the first Amrut Snan fact (kumbh.snan.1). Once that date has passed, the countdown moves to the
    next Amrut Snan fact in order, and its label changes with it ("Second Amrut Snan"...)
  * a fact qualifies only if its status is `verified` or `reported`. A `reported` date is shown with the
    same Reported treatment as everywhere else on the site and a link to the source; a `verified` one shows its
    verification date
  * `not_verified` or `disputed` (or a missing / unparseable value) does NOT qualify: the module renders its
    'date not yet confirmed' state. The countdown never skips over an unconfirmed date to a later one.

Server-rendered with the day count as of the build; /site.js refreshes it each visit so a page built last week
is still right today. A visitor without JavaScript sees the build-time figure and the date itself.
"""
import datetime as dt

from . import i18n, store
from .render import FACT_BADGES, esc, fmt_date

ORDER = [("kumbh.snan.1", "First Amrut Snan", "पहिल्या अमृत स्नानाला"),
         ("kumbh.snan.2", "Second Amrut Snan", "दुसऱ्या अमृत स्नानाला"),
         ("kumbh.snan.3.nashik", "Third Amrut Snan (Nashik)", "तिसऱ्या अमृत स्नानाला (नाशिक)"),
         ("kumbh.snan.3.trimbak", "Third Amrut Snan (Trimbakeshwar)", "तिसऱ्या अमृत स्नानाला (त्र्यंबकेश्वर)")]
QUALIFYING = ("verified", "reported")


def target(now=None):
    """The dict describing what to count down to, or None when no date qualifies."""
    facts = {f["id"]: f for f in store.load("facts")["facts"]}
    today = (now or store.now()).date()
    for fid, en, mr in ORDER:
        f = facts.get(fid)
        if not f:
            return None
        try:
            d = dt.date.fromisoformat(str(f.get("value")))
        except ValueError:
            return None
        if d < today and f["status"] in QUALIFYING:
            continue              # that snan has taken place; the next one is the target
        if f["status"] not in QUALIFYING:
            return None
        return {"id": fid, "label_en": en, "label_mr": mr, "date": d, "days": (d - today).days, "status": f["status"],
                "verifiedAt": f.get("verifiedAt"), "source": f.get("source") or {}}
    return None


def days_text(n, lang="en"):
    if lang == "mr":
        return "आज" if n == 0 else ("1 दिवस" if n == 1 else "%d दिवस" % n)
    return "today" if n == 0 else ("1 day" if n == 1 else "%d days" % n)


def status_chip(t, lang="en"):
    """The same chip vocabulary and colours used elsewhere. `reported` carries its source link."""
    glyph = FACT_BADGES[t["status"]][0]
    if lang == "mr":
        txt = i18n.STATUS_MR[t["status"]] + ((" " + i18n.mr_date(t["verifiedAt"])) if t["status"] == "verified" and t["verifiedAt"] else "")
        src_label = "स्रोत"
    else:
        txt = "Verified %s" % fmt_date(t["verifiedAt"], short=True) if t["status"] == "verified" and t["verifiedAt"] else FACT_BADGES[t["status"]][1]
        src_label = "Source"
    chip = '<span class="st st-fact st-%s"><span class="st-i" aria-hidden="true">%s</span>%s</span>' % (t["status"], glyph, esc(txt))
    if t["status"] == "reported" and t["source"].get("url"):
        chip += ' <a class="kc-src" href="%s" rel="noopener noreferrer" data-track="official_source_click" data-track-item="countdown">%s</a>' % (esc(t["source"]["url"]), src_label)
    return chip


def date_text(t, lang="en"):
    return i18n.mr_date(t["date"], weekday=True) if lang == "mr" else fmt_date(t["date"], weekday=True)


def strip_html(lang="en"):
    """The sitewide bar above the header. Height is reserved by CSS (--strip-h), so it cannot shift layout;
    the dismissed state is read by a tiny inline script BEFORE the bar paints, so a dismissed visitor never sees it flash."""
    t = target()
    hub = "/mr/kumbhmela-2027/" if lang == "mr" else "/kumbh-mela-2027/"
    boot = ("<script>try{if(sessionStorage.getItem('nt-strip-off')==='1')document.documentElement.classList.add('strip-off')}catch(e){}</script>")
    if lang == "mr":
        label, link, close, region = "सिंहस्थ कुंभमेळा 2026–28", "कुंभ मार्गदर्शक", "कुंभमेळा पट्टी बंद करा", "कुंभमेळा उलटगणती"
        if t:
            mid = ('<span class="ks-count"><strong data-countdown="%s" data-lang="mr">%s</strong> %s</span> <span class="ks-status">%s</span>'
                   % (t["date"].isoformat(), days_text(t["days"], "mr"), esc(t["label_mr"]), status_chip(t, "mr")))
        else:
            mid = '<span class="ks-count">अमृत स्नानाची तारीख अद्याप निश्चित नाही</span>'
    else:
        label, link, close, region = "Simhastha Kumbh 2026&ndash;28", "Kumbh hub", "Dismiss the Kumbh Mela bar", "Kumbh Mela countdown"
        if t:
            mid = ('<span class="ks-count"><strong data-countdown="%s" data-lang="en">%s</strong> to the %s</span> <span class="ks-status">%s</span>'
                   % (t["date"].isoformat(), days_text(t["days"]), esc(t["label_en"][0].lower() + t["label_en"][1:]), status_chip(t)))
        else:
            mid = '<span class="ks-count">Amrut Snan date not yet confirmed</span>'
    return ('%s<div class="kumbh-strip" id="kumbhStrip" role="region" aria-label="%s">'
            '<div class="ks-inner"><span class="ks-label"><span class="ks-dot" aria-hidden="true"></span>%s</span>%s'
            '<a class="ks-link" href="%s">%s</a>'
            '<button class="ks-close" type="button" id="kumbhStripClose" aria-label="%s"><span aria-hidden="true">&times;</span></button>'
            '</div></div>' % (boot, region, label, mid, hub, link, close))


def module_html(lang="en", cls="kc-count"):
    """The larger module for the homepage hero and the Kumbh hub. Same decision, same labels."""
    t = target()
    if lang == "mr":
        title, none = "पुढील अमृत स्नानापर्यंत", "अमृत स्नानाची तारीख अद्याप निश्चित नाही. पडताळलेली तारीख जाहीर होताच ती येथे दिसेल."
    else:
        title, none = "Countdown to the Amrut Snan", "Date not yet confirmed. The countdown appears here once a verified or reported date is available."
    if not t:
        return '<div class="%s kc-count-none" data-countdown-module><p class="kc-title">%s</p><p class="kc-none">%s</p></div>' % (cls, title, none)
    label = t["label_mr"] if lang == "mr" else t["label_en"]
    return ('<div class="%s" data-countdown-module><p class="kc-title">%s</p>'
            '<p class="kc-num"><strong data-countdown="%s" data-lang="%s">%s</strong></p>'
            '<p class="kc-meta">%s &middot; %s</p><p class="kc-status">%s</p></div>'
            % (cls, title, t["date"].isoformat(), lang, days_text(t["days"], lang), esc(label), esc(date_text(t, lang)), status_chip(t, lang)))
