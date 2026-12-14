#!/usr/bin/env python3
"""
Builds an advertiser report from a PRIVATE Google Analytics 4 export (see docs/analytics/ADVERTISER-REPORTING.md).

    python3 tools/advertiser-report.py --sponsor beecodes --period 2026-12 --input ~/private/ga4-sponsored-2026-12.csv

The input (commercial data) must live outside the repository or in a git-ignored place; the output goes to reports/advertisers/
(git-ignored). The script refuses to read or write a path that git would track. Totals only; no price or contract value is read or written.
"""
import argparse
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from nt import advreport  # noqa: E402
from nt.paths import REPO  # noqa: E402


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[1], formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--sponsor", required=True, help="sponsor id from data/sponsors.json")
    ap.add_argument("--period", required=True, help="label for the period, e.g. 2026-12 or 2026-12-01_to_2026-12-31")
    ap.add_argument("--input", required=True, help="GA4 Exploration CSV export (outside the repository)")
    ap.add_argument("--out", default=os.path.join(REPO, "reports", "advertisers"), help="output folder (must be git-ignored)")
    a = ap.parse_args()
    if not re.match(r"^[A-Za-z0-9._-]{1,60}$", a.period):
        sys.exit("ERROR: --period may contain only letters, digits, dot, underscore and hyphen")
    if advreport.inside_repo_and_tracked(a.input):
        sys.exit("ERROR: %s is inside the repository and not git-ignored. Keep analytics exports outside Git." % a.input)
    os.makedirs(a.out, exist_ok=True)
    if advreport.inside_repo_and_tracked(a.out):
        sys.exit("ERROR: output folder %s is inside the repository and not git-ignored. Reports hold commercial data." % a.out)
    try:
        with open(a.input, encoding="utf-8-sig") as fh:
            rows, has_date = advreport.parse(fh.read())
        res = advreport.compute(rows, has_date, a.sponsor)
    except (advreport.ReportError, OSError) as e:
        sys.exit("ERROR: %s" % e)
    base = os.path.join(a.out, "%s-%s" % (a.sponsor, a.period))
    with open(base + ".md", "w", encoding="utf-8") as fh:
        fh.write(advreport.markdown(res, a.period))
    with open(base + ".csv", "w", encoding="utf-8") as fh:
        fh.write(advreport.csv_text(res, a.period))
    print("wrote %s.md and %s.csv" % (base, base))
    for w in res["warnings"]:
        print("  note: " + w)


if __name__ == "__main__":
    main()
