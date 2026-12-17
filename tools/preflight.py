#!/usr/bin/env python3
"""
The one gate. CI (.github/workflows/ci.yml) and the daily rebuild run exactly this, so "passes locally" means "passes in CI".

    python3 tools/preflight.py              # the whole gate; exit 1 if anything fails
    python3 tools/preflight.py --list       # print the steps
    python3 tools/preflight.py --only unit  # one step (by name prefix)
    python3 tools/preflight.py --skip generated   # leave out steps whose name contains this (the daily rebuild, after rebuilding)

Every step runs even if an earlier one failed, and the summary at the end names each failure, so one run shows everything that is wrong.
Nothing is retried and nothing is skipped: a flaky test is a bug to fix, not to hide. Pip installs and other network use are NOT here.
Run `python3 -m pip install -r requirements-test.txt` once first (Pillow, pinned).

The build step rewrites nashiktourism/ in place (as the real clock says). check-generated runs BEFORE it, against the files as committed,
which is the point: if it fails, run `python3 tools/check-generated.py --fix` and commit the result.
"""
import os
import subprocess
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(HERE)
PY = sys.executable
STEPS = [
    ("unit tests", [PY, "-m", "unittest", "discover", "-s", "tools/tests"]),
    ("data validation", [PY, "tools/validate-data.py"]),
    ("generated files in sync", [PY, "tools/check-generated.py"]),
    ("build", [PY, "tools/build-all.py"]),
    ("redirects", [PY, "tools/check-redirects.py"]),
    ("seo and links", [PY, "tools/seo-check.py"]),
    ("event JSON-LD", [PY, "tools/check-event-jsonld.py"]),
    ("content health", [PY, "tools/content-health.py"]),
]


def main():
    args = sys.argv[1:]
    if "--list" in args:
        for name, cmd in STEPS:
            print("%-26s %s" % (name, " ".join(cmd[1:])))
        return 0
    only = args[args.index("--only") + 1] if "--only" in args else None
    skip = args[args.index("--skip") + 1] if "--skip" in args else None
    ci = os.environ.get("GITHUB_ACTIONS") == "true"
    results = []
    for name, cmd in STEPS:
        if (only and not name.startswith(only)) or (skip and skip in name):
            continue
        print(("::group::" if ci else "\n=== ") + name, flush=True)
        t = time.time()
        rc = subprocess.call(cmd, cwd=REPO)
        results.append((name, rc, time.time() - t))
        if ci:
            print("::endgroup::")
            if rc:
                print("::error title=preflight step failed::%s (exit %d); see its log group above" % (name, rc))
        sys.stdout.flush()
    print("\npreflight summary")
    for name, rc, secs in results:
        print("  %-26s %s  (%.0fs)" % (name, "ok" if rc == 0 else "FAILED (exit %d)" % rc, secs))
    failed = [n for n, rc, _ in results if rc]
    if failed:
        print("\nFAILED: " + ", ".join(failed))
        return 1
    print("\nall %d steps passed" % len(results))
    return 0


if __name__ == "__main__":
    sys.exit(main())
