"""Status SENTENCES, built from data/facts.json.

A page may say "these dates are Verified" or "dates are still being confirmed" only if the fact file says so.
Templates call these functions; they never type the claim. If an editor flips a fact (verified -> reported, or the
reverse), every sentence below changes with it on the next build.
"""
from . import store
from .render import FACT_BADGES, esc, fmt_date

DEVANAGARI = '<span lang="mr">सिंहस्थ कुंभमेळा</span> / <span lang="hi">सिंहस्थ कुंभ मेला</span>'
SNAN_DATES = ["kumbh.mela.opening", "kumbh.snan.1", "kumbh.snan.2", "kumbh.snan.3.nashik", "kumbh.snan.3.trimbak", "kumbh.mela.closing"]
ARRANGEMENTS = ["kumbh.pass.general", "kumbh.parking.plan", "kumbh.portal.status", "kumbh.health.plan", "kumbh.entry.charge"]


def facts(ids):
    idx = {f["id"]: f for f in store.load("facts")["facts"]}
    return [idx[i] for i in ids]


def label(status, verified_at=None):
    """'Verified 22 Nov 2026' / 'Reported by sources' / ... (the one vocabulary, render.FACT_BADGES)."""
    text = FACT_BADGES[status][1]
    return "%s %s" % (text, fmt_date(verified_at, short=True)) if status == "verified" and verified_at else text


def summary(ids=SNAN_DATES):
    fs = facts(ids)
    ver = [f for f in fs if f["status"] == "verified"]
    return {"total": len(fs), "verified": len(ver), "all": len(ver) == len(fs),
            "when": max([f.get("verifiedAt") or "" for f in ver] + [""]) or None,
            "source": (ver[0].get("source") or {}).get("name") if ver else None}


def dates_card_sentence(ids=SNAN_DATES):
    """The homepage card: one sentence about the dates, one about the arrangements, both from the facts."""
    s = summary(ids)
    if s["all"]:
        d = "These dates are marked Verified: checked on %s against the Authority&rsquo;s official FAQ." % esc(fmt_date(s["when"]))
    elif s["verified"]:
        d = "%d of these %d dates are marked Verified; the others show how sure we are." % (s["verified"], s["total"])
    else:
        d = "These dates are not yet confirmed; each one shows how sure we are."
    return "%s %s" % (d, arrangements_sentence())


def arrangements_sentence():
    open_ = [f for f in facts(ARRANGEMENTS) if f["status"] != "verified"]
    if open_:
        return "Passes, roads and other arrangements are still being confirmed."
    return "Passes, roads and other arrangements are marked Verified."


def hub_lede(ids=SNAN_DATES):
    s = summary(ids)
    lead = "A guide to the Simhastha Kumbh Mela (%s) at Nashik and Trimbakeshwar: Amrit Snan dates, where to stay, how to get there and what is confirmed so far. " % DEVANAGARI
    tail = "Every fact here shows how sure we are and where it comes from."
    if s["all"] and not arrangements_open():
        return lead + tail
    if s["all"]:
        return lead + "The Mela dates are verified; other arrangements are still being confirmed. " + tail
    return lead + "Dates and arrangements are still being confirmed, so every fact here shows how sure we are and where it comes from."


def arrangements_open():
    return any(f["status"] != "verified" for f in facts(ARRANGEMENTS))


def hub_notice(ids=SNAN_DATES):
    s = summary(ids)
    if s["all"]:
        return "The Mela dates on this page were verified by our editors on %s against the Authority&rsquo;s official FAQ." % esc(fmt_date(s["when"]))
    return "%d of the %d Mela dates on this page are verified; the others are marked with how sure we are." % (s["verified"], s["total"])


def dates_sec_sub(ids=SNAN_DATES):
    s = summary(ids)
    if s["all"]:
        return "All of these dates are <strong>Verified</strong>: our editors checked them on %s against the Authority&rsquo;s official FAQ" % esc(fmt_date(s["when"]))
    if s["verified"]:
        return "%d of these %d dates are <strong>Verified</strong> (checked %s); the rest are marked Reported or Check before you go" % (s["verified"], s["total"], esc(fmt_date(s["when"])))
    return "None of these dates is Verified yet; each is marked with how sure we are"


def live_sub(ids=SNAN_DATES):
    s = summary(ids)
    if s["all"]:
        return "Verified against the Authority&rsquo;s official FAQ on %s." % esc(fmt_date(s["when"]))
    return "%d of %d dates verified; the rest are marked Reported or Check before you go." % (s["verified"], s["total"])


def plans_clause():
    """', and Kumbh Mela plans in particular are still being finalised' only while the facts say arrangements are open."""
    return ", and Kumbh Mela plans in particular are still being finalised" if arrangements_open() else ""


def faq_dates_sentence(ids=SNAN_DATES):
    s = summary(ids)
    if s["all"]:
        return "These dates are <strong>verified against the Authority&rsquo;s official FAQ</strong> (checked %s)" % esc(fmt_date(s["when"]))
    return "%d of these %d dates are verified against the Authority&rsquo;s official FAQ; the rest are marked Reported or Check before you go" % (s["verified"], s["total"])
