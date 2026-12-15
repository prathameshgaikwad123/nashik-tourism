#!/usr/bin/env python3
"""
Is the committed web root (nashiktourism/) exactly what the generators produce from the committed sources?

The host serves the committed files, so a data/ or tools/ change whose generated pages were not rebuilt and committed ships stale
pages, and two branches that each rebuilt can merge into a tree that neither built (the "rebuild after merge" commits).
CI built the site but never compared it, so nothing noticed.

    python3 tools/check-generated.py          # exit 1 and list the stale files
    python3 tools/check-generated.py --fix    # rebuild in place at the committed tree's own build day (smallest diff)

The only legitimate difference between two builds of the same sources is the clock (countdown days, "Page built", dateModified).
So the sources are rebuilt in a scratch copy as of each of the last WINDOW_DAYS days (NT_NOW is the one clock; see tools/nt/store.py)
and every committed file must equal its build for at least one of those days. A file that matches none is stale (or the build is not
deterministic, which is a bug too). A tree older than the window fails: the daily rebuild is not keeping up, which must be noticed.
Needs no network. Works on a working tree: stage nothing, it reads the files on disk.
"""
import argparse
import datetime as dt
import hashlib
import os
import shutil
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from nt import store  # noqa: E402
from nt.paths import REPO  # noqa: E402

WINDOW_DAYS = 7
COPY = ("data", "tools", "nashiktourism")
IGNORE = shutil.ignore_patterns("__pycache__", "*.pyc", "node_modules")


def snapshot(root):
    out = {}
    for dirpath, _dirs, files in os.walk(root):
        for name in files:
            full = os.path.join(dirpath, name)
            with open(full, "rb") as fh:
                out[os.path.relpath(full, root).replace(os.sep, "/")] = hashlib.sha256(fh.read()).hexdigest()
    return out


def build_as_of(day, work, pristine):
    """Rebuild a pristine copy of the web root in `work` as of `day`; return its snapshot."""
    site = os.path.join(work, "nashiktourism")
    shutil.rmtree(site, ignore_errors=True)
    shutil.copytree(pristine, site, ignore=IGNORE)
    env = dict(os.environ, NT_NOW="%sT12:00:00+05:30" % day.isoformat())
    r = subprocess.run([sys.executable, os.path.join(work, "tools", "build-all.py")], cwd=work, env=env,
                       stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
    if r.returncode != 0:
        print(r.stdout[-3000:])
        raise SystemExit("ERROR: the build failed as of %s; fix that first (python3 tools/build-all.py)" % day)
    return snapshot(site)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--fix", action="store_true", help="rebuild in place as of the committed tree's own build day")
    ap.add_argument("--days", type=int, default=WINDOW_DAYS)
    a = ap.parse_args()

    committed = snapshot(os.path.join(REPO, "nashiktourism"))
    today = store.today()
    days = [today - dt.timedelta(days=n) for n in range(-1, a.days)]     # tomorrow too: a runner clock a little ahead of IST
    with tempfile.TemporaryDirectory(prefix="nt-gen-") as work:
        for d in COPY:
            shutil.copytree(os.path.join(REPO, d), os.path.join(work, d), ignore=IGNORE)
        pristine = os.path.join(work, "_pristine")
        shutil.copytree(os.path.join(work, "nashiktourism"), pristine)
        builds = {d: build_as_of(d, work, pristine) for d in days}

    paths = set(committed)
    for b in builds.values():
        paths |= set(b)
    score = {d: sum(1 for p in committed if builds[d].get(p) == committed[p]) for d in days}
    best = max(days, key=lambda d: (score[d], d))
    stale = sorted(p for p in paths
                   if not any(b.get(p) == committed.get(p) and p in b and p in committed for b in builds.values()))
    if not stale:
        print("generated files OK: %d files, each equal to a build of the committed sources as of %s to %s" % (len(committed), days[-1], days[0]))
        return 0
    if a.fix:
        env = dict(os.environ, NT_NOW="%sT12:00:00+05:30" % best.isoformat())
        print("rebuilding in place as of %s (the day most of the committed files were built)" % best)
        return subprocess.call([sys.executable, os.path.join(HERE, "build-all.py")], env=env)
    print("STALE GENERATED FILES: %d file(s) in nashiktourism/ match no build of the committed sources for the last %d days." % (len(stale), a.days))
    for p in stale[:40]:
        why = "missing from the build" if p in committed and not any(p in b for b in builds.values()) else \
              "not committed" if p not in committed else "differs"
        print("  %s  (%s)" % (p, why))
    if len(stale) > 40:
        print("  ... and %d more" % (len(stale) - 40))
    print("\nFix: python3 tools/check-generated.py --fix   then commit nashiktourism/ (never edit a generated page by hand).")
    return 1


if __name__ == "__main__":
    sys.exit(main())
