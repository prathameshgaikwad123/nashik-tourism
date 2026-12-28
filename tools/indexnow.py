#!/usr/bin/env python3
"""
Tell participating search engines (Bing, Yandex and others via IndexNow) which URLs changed.

    python3 tools/indexnow.py                       # dry run: list the URLs that would be sent
    INDEXNOW_KEY=<key> python3 tools/indexnow.py --submit [--since HEAD~1]
    python3 tools/indexnow.py --submit --urls /updates/ /events/
    python3 tools/indexnow.py --reconcile [--wait-minutes 12] [--push-state]     # what the workflow runs

Setup: the key lives in data/indexnow-key.txt and tools/build-seo-files.py writes
nashiktourism/<key>.txt from it on every build, so nothing else is needed. INDEXNOW_KEY
overrides it. Run after the deploy has finished (.github/workflows/indexnow.yml does).

--reconcile is the workflow's mode and is built so a page is never silently missed and never announced before it is live:
  * the last fully submitted commit is kept in the tag "indexnow-submitted"; each run submits everything changed since that tag, so a
    run that was cancelled while queued, failed, or lost a race with another push is made up by the next one (push, daily rebuild or dispatch);
  * it submits only after the live site serves the newest main tip (marker files plus a sample of the changed pages); if main moves while
    it waits, the target moves with it (a superseded deploy is never waited for); if the deploy is not confirmed in time it submits nothing,
    leaves the tag where it was and fails the run, so the URLs stay pending;
  * the tag moves only after IndexNow accepted every batch.

Google does not use IndexNow, and its sitemap 'ping' endpoint was retired in
2023. For Google, submit /sitemap.xml once in Search Console and keep <lastmod>
honest (tools/build-sitemap.py derives it from real change records), which is
what Google reads. A Search Console API submission needs a service account and
an OAuth library; it is left as a deliberate, documented extension rather than
a half-working stub.
"""
import argparse
import json
import os
import re
import subprocess
import sys
import time
import urllib.error
import urllib.request

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from nt.deploy import DEPLOY_MARKERS, differing, get  # noqa: E402
from nt.paths import REPO, ROOT, SITE  # noqa: E402

ENDPOINT = "https://api.indexnow.org/indexnow"
ATTEMPTS = 4                  # one try plus three retries, for a timeout, a connection error, HTTP 429 or 5xx
BACKOFF = (5, 15, 45)
BATCH = 10000                 # IndexNow's limit per request; more URLs go in further requests, never truncated
STATE_TAG = "indexnow-submitted"
SAMPLE = 6                    # changed pages whose live content must match before anything is announced


def default_key():
    """The IndexNow key is public by design (it is served at /<key>.txt), so it lives in the repo."""
    try:
        return open(os.path.join(REPO, "data", "indexnow-key.txt"), encoding="utf-8").read().strip()
    except OSError:
        return None


VERSION = re.compile(r"\?v=[0-9a-f]{10}(?=\")")


def changed_urls(since, until="HEAD"):
    out = subprocess.run(["git", "diff", "--name-only", since, until, "--", "nashiktourism"], cwd=REPO,
                         capture_output=True, text=True).stdout.split()
    urls = []
    for f in out:
        if until == "HEAD":
            if not os.path.isfile(os.path.join(REPO, f)):
                continue   # deleted or renamed pages are redirected now; never submit them as changed
            text = open(os.path.join(REPO, f), encoding="utf-8", errors="ignore").read()
        else:
            text = show(until, f)
            if text is None:
                continue
        if VERSION.sub("", show(since, f) or "") == VERSION.sub("", text):
            continue   # only the ?v= of a stylesheet or script moved (tools/version-assets.py): the page itself did not change
        text = text[:4000]
        rel = f[len("nashiktourism/"):]
        if 'name="robots" content="noindex' in text:
            continue   # a noindex page (the unproofread Hindi layer, the empty stay directory) is never submitted
        if rel == "index.html":
            urls.append("/")
        elif rel.endswith("/index.html"):
            urls.append("/" + rel[:-len("index.html")])
    return sorted(set(urls))


def git(*args):
    return subprocess.run(["git", *args], cwd=REPO, capture_output=True, text=True, encoding="utf-8", errors="replace")


def rev(ref):
    return git("rev-parse", "-q", "--verify", ref + "^{commit}").stdout.strip() or None


def show(commit, path):
    r = git("show", "%s:%s" % (commit, path))
    return r.stdout if r.returncode == 0 else None


def rel_of(url_path):
    return "nashiktourism" + url_path + "index.html"


def deploy_stale(base, tip, paths, fetch=get):
    """Live files that differ from the committed ones at `tip`: the crawler markers plus a spread sample of the pages being announced."""
    step = max(1, len(paths) // SAMPLE)
    wanted = {}
    for up, rel in DEPLOY_MARKERS:
        text = show(tip, "nashiktourism/" + rel)
        if text is not None:
            wanted[up] = text
    for p in paths[::step][:SAMPLE] + paths[-1:]:
        text = show(tip, rel_of(p))
        if text is not None:
            wanted[p] = text
    return differing(base, wanted, fetch)


def fetch_tip(branch):
    git("fetch", "-q", "origin", branch)
    return rev("origin/" + branch)


def save_state(sha, push):
    """Move the tag to `sha`; with push, also on GitHub (needs contents: write; the token is only ever in this command line)."""
    git("tag", "-f", STATE_TAG, sha)
    if not push:
        return True
    token, repo = os.environ.get("GH_TOKEN"), os.environ.get("GITHUB_REPOSITORY")
    if not token or not repo:
        return False
    r = git("push", "--force", "https://x-access-token:%s@github.com/%s.git" % (token, repo), "refs/tags/" + STATE_TAG)
    if r.returncode:
        print(r.stderr.replace(token, "***"))
    return r.returncode == 0


def send(urls):
    key = os.environ.get("INDEXNOW_KEY") or default_key()
    if not key:
        print("::error title=No IndexNow key::set INDEXNOW_KEY or add data/indexnow-key.txt; nothing was sent")
        return 1
    if not os.path.isfile(os.path.join(ROOT, key + ".txt")):
        print("warning: %s.txt is missing from the web root; the engines will reject the key" % key)
    for i in range(0, len(urls), BATCH):
        body = json.dumps({"host": "nashiktourism.com", "key": key, "keyLocation": "%s/%s.txt" % (SITE, key),
                           "urlList": urls[i:i + BATCH]}).encode()
        req = urllib.request.Request(ENDPOINT, data=body, headers={"Content-Type": "application/json; charset=utf-8"}, method="POST")
        rc = submit(req)
        if rc:
            return rc
    return 0


def reconcile(branch="main", fallback=None, wait_minutes=12, push_state=False, sleep=time.sleep, fetch=get, tip_fn=None,
              sender=None, clock=time.time, base=SITE):
    """Submit every page changed since the last fully submitted commit, once the newest tip of `branch` is live. 0 = nothing pending or
    done; 1 = still pending (deploy not confirmed, or IndexNow refused) and the tag was NOT moved."""
    tip_fn = tip_fn or (lambda: fetch_tip(branch))
    sender = sender or send
    tip = tip_fn()
    if not tip:
        print("::error title=IndexNow::cannot resolve origin/%s" % branch)
        return 1
    since = rev("refs/tags/" + STATE_TAG)
    if not since or not git("merge-base", "--is-ancestor", since, tip).returncode == 0:
        why = "no %s tag yet" % STATE_TAG if not since else "%s is not an ancestor of %s" % (STATE_TAG, tip[:7])
        since = None
        if fallback and rev(fallback) and git("merge-base", "--is-ancestor", fallback, tip).returncode == 0:
            since = rev(fallback)
        since = since or rev(tip + "~1") or tip
        print("%s; starting from %s" % (why, since[:7]))
    deadline = clock() + wait_minutes * 60
    while True:
        if since == tip:
            print("nothing pending: everything up to %s was already submitted" % tip[:7])
            return 0
        paths = changed_urls(since, tip)
        if not paths:
            print("no indexable page changed between %s and %s; marking it done" % (since[:7], tip[:7]))
            return 0 if save_state(tip, push_state) else _state_error()
        stale = deploy_stale(base, tip, paths, fetch)
        if not stale:
            break
        if clock() >= deadline:
            print("::error title=IndexNow not sent: deploy not confirmed::%d URL(s) stay pending since %s (live differs: %s). Nothing was "
                  "submitted and the %s tag did not move; the next push, daily rebuild or manual run submits them." %
                  (len(paths), since[:7], ", ".join(stale), STATE_TAG))
            return 1
        print("waiting for the host to serve %s; still different: %s" % (tip[:7], ", ".join(stale)), flush=True)
        sleep(30)
        newer = tip_fn()
        if newer and newer != tip:
            print("main moved to %s while waiting; the superseded deploy is not waited for" % newer[:7])
            tip = newer
    urls = [base + p for p in paths if not p.startswith("/search/")]
    print("%d URL(s) changed since %s, live at %s:" % (len(urls), since[:7], tip[:7]))
    for u in urls:
        print("  " + u)
    if urls and sender(urls):
        print("::error title=IndexNow submission failed::%d URL(s) stay pending (tag not moved); the next run retries them" % len(urls))
        return 1
    return 0 if save_state(tip, push_state) else _state_error()


def _state_error():
    print("::error title=IndexNow state not saved::submitted, but the %s tag could not be moved (needs contents: write, and no ruleset "
          "blocking that tag); the next run will resubmit the same URLs" % STATE_TAG)
    return 1


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--since", default="HEAD~1")
    ap.add_argument("--urls", nargs="*")
    ap.add_argument("--submit", action="store_true")
    ap.add_argument("--reconcile", action="store_true", help="submit everything changed since the last fully submitted commit, once live")
    ap.add_argument("--branch", default="main")
    ap.add_argument("--fallback-since", default="", help="where to start when the state tag does not exist yet")
    ap.add_argument("--wait-minutes", type=float, default=12)
    ap.add_argument("--push-state", action="store_true", help="also move the state tag on GitHub (GH_TOKEN, GITHUB_REPOSITORY)")
    a = ap.parse_args()
    if a.reconcile:
        return reconcile(a.branch, a.fallback_since or None, a.wait_minutes, a.push_state)
    paths = a.urls if a.urls else changed_urls(a.since)
    urls = [SITE + p for p in paths if not p.startswith("/search/")]
    print("%d URL(s):" % len(urls))
    for u in urls:
        print("  " + u)
    if not a.submit:
        print("dry run — add --submit (and set INDEXNOW_KEY) to send")
        return 0
    key = os.environ.get("INDEXNOW_KEY") or default_key()
    if not key:
        print("No IndexNow key (set INDEXNOW_KEY or add data/indexnow-key.txt); nothing sent")
        return 0
    if not urls:
        return 0
    return send(urls)


def submit(req, sleep=time.sleep):
    """0 = accepted (HTTP 200/202). Anything else is a real failure and exits 1, so the workflow run is red and says why:
    a rejected key or a dead endpoint must not look like a successful run."""
    last = "no attempt made"
    for attempt in range(ATTEMPTS):
        try:
            with urllib.request.urlopen(req, timeout=20) as r:
                print("IndexNow accepted the submission (HTTP %d)" % r.status)
                return 0
        except urllib.error.HTTPError as e:
            last = "HTTP %d" % e.code
            if e.code != 429 and e.code < 500:
                break                                    # 400/403/422: the request itself is wrong; retrying cannot help
        except (urllib.error.URLError, OSError) as e:
            last = "unreachable: %s" % getattr(e, "reason", e)
        print("IndexNow attempt %d/%d failed (%s)" % (attempt + 1, ATTEMPTS, last))
        if attempt + 1 < ATTEMPTS:
            sleep(BACKOFF[attempt])
    print("::error title=IndexNow submission failed::%s" % last)
    return 1


if __name__ == "__main__":
    sys.exit(main())
