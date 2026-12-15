"""Guards for the automation itself (preventive rules in CLAUDE.md): workflow hygiene, bounded retries, honest exit codes,
deploy waiting and the expired-notice TOC cleanup. No network: sockets and sleeps are replaced."""
import importlib.util
import io
import json
import os
import re
import sys
import unittest
import urllib.error
from contextlib import redirect_stdout
from unittest import mock

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.normpath(os.path.join(HERE, "..", ".."))
TOOLS = os.path.join(REPO, "tools")
WORKFLOWS = os.path.join(REPO, ".github", "workflows")
sys.path.insert(0, TOOLS)


def load(name, filename):
    spec = importlib.util.spec_from_file_location(name, os.path.join(TOOLS, filename))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def workflows():
    for n in sorted(os.listdir(WORKFLOWS)):
        if n.endswith(".yml"):
            with open(os.path.join(WORKFLOWS, n), encoding="utf-8") as fh:
                yield n, fh.read()


class WorkflowHygiene(unittest.TestCase):
    def test_every_action_is_pinned_to_a_full_commit_sha(self):
        for n, t in workflows():
            for m in re.finditer(r"^\s*-?\s*uses:\s*(?!\./\.github/workflows/)(\S+)", t, re.M):   # a local reusable workflow is this repo's own code
                with self.subTest(workflow=n, uses=m.group(1)):
                    self.assertRegex(m.group(1), r"@[0-9a-f]{40}$", "a moving tag makes a run depend on whatever the action's owner publishes today")

    def test_every_workflow_declares_least_privilege_permissions_and_every_job_a_timeout(self):
        for n, t in workflows():
            with self.subTest(workflow=n):
                self.assertRegex(t, r"(?m)^permissions:\n", "top-level permissions (the default token is read/write on older repos)")
                jobs = re.split(r"(?m)^jobs:\n", t)[1]
                names = re.findall(r"(?m)^  ([\w-]+):\n", jobs)
                self.assertTrue(names)
                callers = len(re.findall(r"(?m)^    uses: \./\.github/workflows/", jobs))   # a job that calls a workflow cannot carry a timeout; the called jobs do
                self.assertEqual(len(re.findall(r"(?m)^    timeout-minutes: \d+", jobs)), len(names) - callers, "every job needs timeout-minutes (default is 6 hours)")

    def test_no_workflow_runs_twice_for_one_push(self):
        for n, t in workflows():
            on = re.split(r"(?m)^(?:permissions|concurrency|jobs|env):", t)[0]
            if re.search(r"(?m)^  pull_request:", on) and re.search(r"(?m)^  push:", on):
                with self.subTest(workflow=n):
                    self.assertRegex(on, r"(?m)^  push:\n    branches: \[main\]", "push + pull_request on the same branch starts two identical runs")

    def test_every_workflow_that_writes_or_submits_serialises_itself(self):
        for n, t in workflows():
            if re.search(r"contents: write", t) or n in ("indexnow.yml", "monitor-sources.yml"):
                with self.subTest(workflow=n):
                    self.assertRegex(t, r"(?m)^\s*concurrency:\n\s+group: \S+\n\s+cancel-in-progress: false", "writers queue; cancelling one mid-push loses work")

    def test_ci_runs_the_shared_preflight_and_a_single_gate_job(self):
        t = dict(workflows())["ci.yml"]
        self.assertIn("python3 tools/preflight.py", t)
        self.assertIn("tools/simulate-dates.py", t)
        self.assertRegex(t, r"(?s)gate:.*if: always\(\).*needs: \[check, lifecycle\]")


class Preflight(unittest.TestCase):
    def test_preflight_covers_everything_ci_used_to_run_and_the_sync_check(self):
        src = open(os.path.join(TOOLS, "preflight.py"), encoding="utf-8").read()
        for needed in ("unittest", "validate-data.py", "check-generated.py", "build-all.py", "check-redirects.py", "seo-check.py", "content-health.py"):
            self.assertIn(needed, src)


class Retries(unittest.TestCase):
    def test_indexnow_retries_transient_failures_then_succeeds(self):
        ix = load("indexnow", "indexnow.py")
        ok = mock.MagicMock()
        ok.__enter__.return_value.status = 202
        calls = [urllib.error.HTTPError("u", 503, "x", {}, None), urllib.error.URLError("down"), ok]
        sleeps = []
        with mock.patch("urllib.request.urlopen", side_effect=calls), redirect_stdout(io.StringIO()):
            self.assertEqual(ix.submit(object(), sleep=sleeps.append), 0)
        self.assertEqual(len(sleeps), 2)

    def test_indexnow_gives_up_after_the_bound_and_reports_failure(self):
        ix = load("indexnow", "indexnow.py")
        err = urllib.error.HTTPError("u", 500, "x", {}, None)
        out = io.StringIO()
        with mock.patch("urllib.request.urlopen", side_effect=err) as up, redirect_stdout(out):
            self.assertEqual(ix.submit(object(), sleep=lambda s: None), 1)
        self.assertEqual(up.call_count, ix.ATTEMPTS)
        self.assertIn("::error", out.getvalue())

    def test_indexnow_does_not_retry_a_rejected_request(self):
        ix = load("indexnow", "indexnow.py")
        with mock.patch("urllib.request.urlopen", side_effect=urllib.error.HTTPError("u", 422, "x", {}, None)) as up, redirect_stdout(io.StringIO()):
            self.assertEqual(ix.submit(object(), sleep=lambda s: None), 1)
        self.assertEqual(up.call_count, 1)

    def test_monitor_fetch_retries_transient_but_not_client_errors(self):
        from nt import net
        with mock.patch.object(net.time, "sleep"):
            seq = [(None, "", "timed out"), (503, "", "HTTP 503"), (200, "ok", None)]
            with mock.patch.object(net, "_fetch_once", side_effect=seq):
                self.assertEqual(net.fetch("https://x.test/"), (200, "ok", None))
            with mock.patch.object(net, "_fetch_once", return_value=(404, "", "HTTP 404")) as once:
                self.assertEqual(net.fetch("https://x.test/")[0], 404)
                self.assertEqual(once.call_count, 1)
            with mock.patch.object(net, "_fetch_once", return_value=(None, "", "timed out")) as once:
                self.assertEqual(net.fetch("https://x.test/")[2], "timed out")      # reported, never hidden
                self.assertEqual(once.call_count, net.RETRIES + 1)


class DeployWait(unittest.TestCase):
    def test_wait_returns_once_the_live_files_equal_the_checkout_and_names_what_differs_otherwise(self):
        vl = load("verify_live", "verify-live.py")
        want = {p: open(os.path.join(vl.ROOT, rel), encoding="utf-8").read() for p, rel in vl.DEPLOY_MARKERS}
        state = {"n": 0}

        def fetch(url):
            state["n"] += 1
            path = "/" + url.split("//", 1)[1].split("/", 1)[1]
            return 200, {}, (want[path] if state["n"] > 3 else "old build")
        self.assertEqual(vl.wait_for_deploy("https://h.test", 5, sleep=lambda s: None, fetch=fetch), [])
        with redirect_stdout(io.StringIO()):
            stale = vl.wait_for_deploy("https://h.test", 0, sleep=lambda s: None, fetch=lambda u: (200, {}, "old"))
        self.assertEqual(len(stale), len(vl.DEPLOY_MARKERS))


class ExpiredNoticeLeavesNoDanglingLink(unittest.TestCase):
    def test_toc_entry_goes_with_the_expired_notice_but_a_live_one_stays(self):
        a = load("apply_site_alert", "apply-site-alert.py")
        li = '          <li><a href="#sa-h-x">Closed&hellip;</a></li>\n'
        live = '<h2 id="sa-h-x">T</h2>' + li + '<li><a href="#other">Other</a></li>'
        self.assertEqual(a.drop_dead_toc_links(live), live)
        gone = li + '<li><a href="#other">Other</a></li>'
        self.assertEqual(a.drop_dead_toc_links(gone), '<li><a href="#other">Other</a></li>')


if __name__ == "__main__":
    unittest.main()


class IndexNowReconcile(unittest.TestCase):
    """The state-tag design: no page is dropped by a cancelled/failed run, nothing is announced before it is live."""
    BEACON = '<script type="module" src="https://static.cloudflareinsights.com/beacon.min.js/x"></script>\n'

    def setUp(self):
        import subprocess
        import tempfile
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.repo = self.tmp.name
        self.m = load("indexnow_r", "indexnow.py")
        self.m.REPO = self.repo
        self.n = 0
        self.g("init", "-q", "-b", "main")
        self.g("config", "user.email", "t@example.com")
        self.g("config", "user.name", "t")
        self.c0 = self.commit({})
        self.sent = []

    def g(self, *a):
        import subprocess
        return subprocess.run(["git", *a], cwd=self.repo, capture_output=True, text=True, check=True).stdout.strip()

    def commit(self, pages):
        self.n += 1
        files = {"llms-full.txt": "llms %d" % self.n, "sitemap.xml": "sm %d" % self.n, "robots.txt": "robots"}
        files.update({k + "/index.html" if k else "index.html": v for k, v in pages.items()})
        for rel, text in files.items():
            path = os.path.join(self.repo, "nashiktourism", rel)
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "w", encoding="utf-8") as fh:
                fh.write(text)
        self.g("add", "-A")
        self.g("commit", "-q", "-m", "c%d" % self.n)
        return self.g("rev-parse", "HEAD")

    def live(self, commit, serve=True):
        """A fetch() that serves the committed files of `commit`, with Cloudflare's beacon injected into HTML like the real host."""
        def fetch(url):
            path = "/" + url.split("//", 1)[1].split("/", 1)[1]
            rel = "nashiktourism" + (path + "index.html" if path.endswith("/") else path)
            text = self.m.show(commit, rel) if serve else None
            if text is None:
                return 404, {}, ""
            return 200, {}, text.replace("\n", "\n" + self.BEACON, 1) if rel.endswith(".html") else text
        return fetch

    def run_reconcile(self, tip, fetch, sender=None, clock=None, tip_fn=None):
        ticks = iter(range(0, 10 ** 6, 400))
        with redirect_stdout(io.StringIO()) as out:
            rc = self.m.reconcile("main", None, 12, False, sleep=lambda s: None, fetch=fetch, tip_fn=tip_fn or (lambda: tip),
                                  sender=sender or (lambda urls: self.sent.append(urls) or 0), clock=clock or (lambda: next(ticks)))
        return rc, out.getvalue()

    def test_a_run_makes_up_for_cancelled_ones_and_moves_the_tag_only_after_success(self):
        c1 = self.commit({"a": "<p>A1</p>\n"})
        self.g("tag", "indexnow-submitted", self.c0)
        self.commit({"b": "<p>B</p>\n"})            # the runs for these two pushes were cancelled while queued
        c3 = self.commit({"c": "<p>C</p>\n", "a": "<p>A2</p>\n"})
        rc, _ = self.run_reconcile(c3, self.live(c3))
        self.assertEqual(rc, 0)
        self.assertEqual(self.sent, [["https://nashiktourism.com/a/", "https://nashiktourism.com/b/", "https://nashiktourism.com/c/"]])
        self.assertEqual(self.g("rev-parse", "indexnow-submitted^{commit}"), c3)
        self.assertNotEqual(c1, c3)
        rc, out = self.run_reconcile(c3, self.live(c3))      # idempotent: nothing is pending now
        self.assertEqual((rc, len(self.sent)), (0, 1))
        self.assertIn("nothing pending", out)

    def test_nothing_is_submitted_for_a_deploy_that_is_not_live_and_the_urls_stay_pending(self):
        self.g("tag", "indexnow-submitted", self.c0)
        old = self.c0
        tip = self.commit({"a": "<p>A</p>\n"})
        rc, out = self.run_reconcile(tip, self.live(old))
        self.assertEqual(rc, 1)
        self.assertEqual(self.sent, [])
        self.assertIn("::error title=IndexNow not sent: deploy not confirmed", out)
        self.assertEqual(self.g("rev-parse", "indexnow-submitted^{commit}"), self.c0)
        rc, _ = self.run_reconcile(tip, self.live(tip))        # the next run, once it is live, sends them
        self.assertEqual((rc, self.sent), (0, [["https://nashiktourism.com/a/"]]))

    def test_a_superseded_deploy_is_not_waited_for(self):
        self.g("tag", "indexnow-submitted", self.c0)
        c1 = self.commit({"a": "<p>A</p>\n"})
        c2 = self.commit({"b": "<p>B</p>\n"})
        tips = iter([c1, c2, c2, c2])
        rc, out = self.run_reconcile(c1, self.live(c2), tip_fn=lambda: next(tips))   # host skipped c1 and deployed c2
        self.assertEqual(rc, 0, out)
        self.assertIn("superseded", out)
        self.assertEqual(self.sent, [["https://nashiktourism.com/a/", "https://nashiktourism.com/b/"]])
        self.assertEqual(self.g("rev-parse", "indexnow-submitted^{commit}"), c2)

    def test_a_refusal_leaves_the_tag_so_the_next_run_retries(self):
        self.g("tag", "indexnow-submitted", self.c0)
        tip = self.commit({"a": "<p>A</p>\n"})
        rc, out = self.run_reconcile(tip, self.live(tip), sender=lambda urls: 1)
        self.assertEqual(rc, 1)
        self.assertIn("stay pending", out)
        self.assertEqual(self.g("rev-parse", "indexnow-submitted^{commit}"), self.c0)

    def test_first_run_without_a_tag_uses_the_fallback_then_the_previous_commit(self):
        c1 = self.commit({"a": "<p>A</p>\n"})
        c2 = self.commit({"b": "<p>B</p>\n"})
        rc, _ = self.run_reconcile(c2, self.live(c2))
        self.assertEqual(self.sent, [["https://nashiktourism.com/b/"]])
        self.assertEqual(self.g("rev-parse", "indexnow-submitted^{commit}"), c2)
        self.assertNotEqual(c1, c2)

    def test_noindex_pages_are_never_announced_but_the_tag_still_moves(self):
        self.g("tag", "indexnow-submitted", self.c0)
        tip = self.commit({"hidden": '<meta name="robots" content="noindex">\n'})
        rc, _ = self.run_reconcile(tip, self.live(tip))
        self.assertEqual((rc, self.sent), (0, []))
        self.assertEqual(self.g("rev-parse", "indexnow-submitted^{commit}"), tip)

    def test_more_than_one_batch_is_sent_in_full_never_truncated(self):
        urls = ["https://nashiktourism.com/p%d/" % i for i in range(5)]
        calls = []
        with mock.patch.object(self.m, "BATCH", 2), mock.patch.object(self.m, "default_key", lambda: "k"), \
                mock.patch.object(self.m, "submit", lambda req: calls.append(json.loads(req.data)["urlList"]) or 0):
            self.assertEqual(self.m.send(urls), 0)
        self.assertEqual([u for c in calls for u in c], urls)
        self.assertEqual(len(calls), 3)


class Chaining(unittest.TestCase):
    """A GITHUB_TOKEN push triggers no workflow, so the daily rebuild must call the post-deploy workflows itself."""

    def test_daily_rebuild_calls_verify_then_indexnow_and_both_are_callable(self):
        wf = dict(workflows())
        d = wf["daily-build.yml"]
        self.assertRegex(d, r"(?s)verify:.*needs: rebuild.*pushed == 'true'.*uses: \./\.github/workflows/verify-live\.yml")
        self.assertRegex(d, r"(?s)indexnow:.*needs: \[rebuild, verify\].*uses: \./\.github/workflows/indexnow\.yml")
        self.assertIn("!inputs.dry_run", d)
        self.assertIn("needs.verify.result == 'success' || needs.verify.result == 'skipped'", d, "a failed live check must stop the announcement")
        self.assertRegex(d, r"(?m)^permissions:\n  contents: read", "only the rebuild job may write to main")
        self.assertEqual(len(re.findall(r"contents: write", d)), 2, "rebuild (push) and indexnow (state tag) only")
        for n in ("verify-live.yml", "indexnow.yml"):
            self.assertRegex(wf[n], r"(?m)^  workflow_call:", n)
        for n, t in wf.items():
            code = "\n".join(l for l in t.splitlines() if not l.lstrip().startswith("#"))
            self.assertNotRegex(code, r"(?i)repository_dispatch|secrets\.(PAT|GH_PAT|PUSH_TOKEN)", "no PATs or dispatch chains: they re-trigger workflows")

    def test_indexnow_is_state_based_and_only_moves_its_tag(self):
        t = dict(workflows())["indexnow.yml"]
        self.assertIn("--reconcile", t)
        self.assertIn("fetch-depth: 0", t)
        self.assertRegex(t, r"(?s)jobs:.*permissions:\n      contents: write.*concurrency:\n      group: indexnow\n      cancel-in-progress: false")
        self.assertNotRegex(t, r"git push|git commit")

    def test_the_required_check_names_are_pinned_in_the_workflows(self):
        wf = dict(workflows())
        self.assertRegex(wf["ci.yml"], r"(?m)^    name: CI gate")
        self.assertRegex(wf["qa.yml"], r"(?m)^    name: Browser QA")
        for n in ("ci.yml", "qa.yml"):
            self.assertNotRegex(wf[n].split("jobs:")[0], r"paths(-ignore)?:", "a path filter leaves a required check missing on some pull requests")
            self.assertRegex(wf[n].split("jobs:")[0], r"(?m)^  pull_request:")

    def test_monitor_pr_handling_never_bypasses_checks(self):
        t = dict(workflows())["monitor-sources.yml"]
        self.assertIn("compare/", t, "when the PR cannot be opened the owner gets the link to open it")
        self.assertIn("reopening this PR", t)
        self.assertNotRegex(t, r"(?i)auto-merge|--admin|--auto|enable-pull-request-automerge|gh pr review")
        self.assertIn("add-paths", t)

    def test_daily_rebuild_script_is_parsed_whole_reports_its_result_and_tells_a_refusal_from_a_race(self):
        sh = open(os.path.join(TOOLS, "ci", "daily-rebuild.sh"), encoding="utf-8").read()
        self.assertTrue(sh.rstrip().endswith('main "$@"; exit $?'), "a hard reset may replace this file while it runs")
        for needle in ("output pushed true", 'output sha "$(git rev-parse HEAD)"', "Push refused", "Push rejected"):
            self.assertIn(needle, sh)

    def test_only_the_known_writers_hold_contents_write(self):
        writers = {n for n, t in workflows() if "contents: write" in t}
        self.assertEqual(writers, {"daily-build.yml", "indexnow.yml", "monitor-sources.yml"},
                         "main is pushed by the daily rebuild only, the state tag by IndexNow only, monitor/candidates by the monitor only")
