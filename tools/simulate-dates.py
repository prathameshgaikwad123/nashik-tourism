#!/usr/bin/env python3
"""
Does the automation survive the calendar?  Rebuilds the site in a scratch copy as of a series of future dates (in order, each build on
top of the last, exactly as the daily rebuild chains) and runs, at each date, the same gate the daily rebuild and CI use:
build, redirects, SEO/link audit and the unit tests under that pinned clock.

    python3 tools/simulate-dates.py                       # the default Kumbh 2027-28 lifecycle dates
    python3 tools/simulate-dates.py 2027-02-02 2027-08-02 # chosen dates

The dates straddle every transition that exists today: a time-limited notice expiring, Parvakal Muhurat opening (24 Jul 2027), each
Amrut Snan day and the day after, the end of the Simhastha (2028) and a year beyond it. Add a date here when data adds a new
transition (a new expiring update, a new phase). The unit tests honour NT_NOW, so a test that only passes while a given update is
live (rather than checking it while live and the inverse after) fails here, months before it would fail in CI.
Writes nothing in the repository. Exit 1 if any date fails; the failing step's output tail is printed.
"""
import datetime as dt
import os
import shutil
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from nt import store  # noqa: E402
from nt.paths import REPO  # noqa: E402

DEFAULT = ["2027-01-31", "2027-02-01", "2027-02-02", "2027-03-01", "2027-07-23", "2027-07-24", "2027-08-02", "2027-08-03",
           "2027-09-12", "2027-09-13", "2027-12-28", "2028-01-27", "2028-02-10", "2028-03-01", "2028-06-01", "2028-07-25", "2029-01-01"]
STEPS = [("build", ["tools/build-all.py"]),
         ("redirects", ["tools/check-redirects.py"]),
         ("seo-check", ["tools/seo-check.py"]),
         ("unit tests", ["-m", "unittest", "discover", "-s", "tools/tests"])]


def main():
    dates = sys.argv[1:] or ([store.today().isoformat()] + DEFAULT)
    dates = sorted(set(dates))
    bad = []
    with tempfile.TemporaryDirectory(prefix="nt-sim-") as work:
        for d in ("data", "tools", "nashiktourism", "docs", ".github", ".git"):
            shutil.copytree(os.path.join(REPO, d), os.path.join(work, d), ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
        shutil.copy(os.path.join(REPO, ".gitignore"), work)    # some tests ask git what is ignored
        for day in dates:
            dt.date.fromisoformat(day)
            env = dict(os.environ, NT_NOW="%sT12:00:00+05:30" % day)
            row = []
            for name, argv in STEPS:
                cmd = [sys.executable] + (argv if argv[0] == "-m" else [os.path.join(work, argv[0])])
                r = subprocess.run(cmd, cwd=work, env=env, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
                row.append("%s=%s" % (name, "ok" if r.returncode == 0 else "FAIL"))
                if r.returncode != 0:
                    bad.append(day)
                    print("---- %s as of %s: output tail ----\n%s" % (name, day, "\n".join(r.stdout.splitlines()[-25:])))
                    break
            print("%s  %s" % (day, "  ".join(row)), flush=True)
    if bad:
        print("\nFAILED on %d date(s): %s" % (len(set(bad)), ", ".join(sorted(set(bad)))))
        return 1
    print("\nall %d dates pass" % len(dates))
    return 0


if __name__ == "__main__":
    sys.exit(main())
