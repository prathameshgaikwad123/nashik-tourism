#!/usr/bin/env python3
"""
One Kumbh-dates sidebar card, generated from data/facts.json, on every hand-written guide.

Before this existed each guide carried its own typed copy of the dates and its own typed status word
("official", "reported"); the copies drifted, and one page called the same dates Reported in its sidebar and
Verified in its body. Now the dates, and the status chip beside each, are read from the facts at build time, so
a card can only say what the fact file says. Legacy hand-typed cards are replaced on first run; afterwards the
marker block is regenerated. Run before apply-chrome; idempotent.

Usage:  python3 tools/apply-fact-cards.py [--check]
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from nt import aeo, store  # noqa: E402
from nt.paths import ROOT  # noqa: E402
from nt.render import esc, fmt_date  # noqa: E402

BEGIN, END = "<!-- BEGIN:NT-FACT-CARD -->", "<!-- END:NT-FACT-CARD -->"
BLOCK_RE = re.compile(r"[ \t]*" + re.escape(BEGIN) + r".*?" + re.escape(END) + r"\n?", re.S)
LEGACY_HEADINGS = ["Amrut Snan Dates (official)", "Mela Dates (reported)", "Kumbh Mela 2027 (official dates)", "Kumbh 2027 Dates (reported)", "Reported Dates"]
LEGACY_RE = re.compile(r'[ \t]*<div class="sidebar-card">\s*<h3>(?:%s)</h3>.*?</div>\n?' % "|".join(re.escape(h) for h in LEGACY_HEADINGS), re.S)
ROWS = [("Mela opens", "kumbh.mela.opening"), ("1st Amrut Snan", "kumbh.snan.1"), ("2nd Amrut Snan", "kumbh.snan.2"),
        ("3rd Amrut Snan (Nashik)", "kumbh.snan.3.nashik"), ("3rd Amrut Snan (Trimbak)", "kumbh.snan.3.trimbak"), ("Mela closes", "kumbh.mela.closing")]


def card():
    facts = {f["id"]: f for f in store.load("facts")["facts"]}
    lis = "".join('<li><span class="dl">%s</span><span class="dv">%s<br>%s</span></li>' % (
        esc(label), esc(fmt_date(facts[fid]["value"], short=True)), aeo.claim(facts[fid]["status"], date=facts[fid].get("verifiedAt"), short=True))
        for label, fid in ROWS)
    return ('%s\n    <div class="sidebar-card">\n      <h3>Kumbh Mela 2027 dates</h3>\n      <ul class="date-list">%s</ul>\n'
            '      <a href="/kumbh-mela-2027/#dates" class="btn btn-primary">Dates and sources</a>\n    </div>\n    %s\n' % (BEGIN, lis, END))


def apply(html):
    html = BLOCK_RE.sub("", html)
    first = LEGACY_RE.search(html)
    html = LEGACY_RE.sub(lambda m: "\x00" if m.start() == first.start() else "", html) if first else html
    return html.replace("\x00", card(), 1) if first else html


def main():
    check = "--check" in sys.argv
    changed = 0
    for dp, _d, files in os.walk(ROOT):
        if "index.html" not in files:
            continue
        full = os.path.join(dp, "index.html")
        before = open(full, encoding="utf-8").read()
        if BEGIN not in before and not LEGACY_RE.search(before):
            continue
        # a page that already has the block keeps it in place: regenerate in position
        if BEGIN in before:
            after = re.sub(re.escape(BEGIN) + r".*?" + re.escape(END), lambda m: card().strip().rstrip(), before, count=1, flags=re.S)
        else:
            after = apply(before)
        if after != before:
            changed += 1
            if not check:
                open(full, "w", encoding="utf-8").write(after)
    print("%s %d page(s)" % ("would update" if check else "updated", changed))


if __name__ == "__main__":
    main()
