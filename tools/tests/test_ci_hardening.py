"""Guards for the automation itself (preventive rules in CLAUDE.md): workflow hygiene, bounded retries, honest exit codes,
deploy waiting and the expired-notice TOC cleanup. No network: sockets and sleeps are replaced."""
import importlib.util
import io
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
            for m in re.finditer(r"^\s*-?\s*uses:\s*(\S+)", t, re.M):
                with self.subTest(workflow=n, uses=m.group(1)):
                    self.assertRegex(m.group(1), r"@[0-9a-f]{40}$", "a moving tag makes a run depend on whatever the action's owner publishes today")

    def test_every_workflow_declares_least_privilege_permissions_and_every_job_a_timeout(self):
        for n, t in workflows():
            with self.subTest(workflow=n):
                self.assertRegex(t, r"(?m)^permissions:\n", "top-level permissions (the default token is read/write on older repos)")
                jobs = re.split(r"(?m)^jobs:\n", t)[1]
                names = re.findall(r"(?m)^  ([\w-]+):\n", jobs)
                self.assertTrue(names)
                self.assertEqual(len(re.findall(r"(?m)^    timeout-minutes: \d+", jobs)), len(names), "every job needs timeout-minutes (default is 6 hours)")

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
                    self.assertRegex(t, r"(?m)^concurrency:\n  group: \S+\n  cancel-in-progress: false", "writers queue; cancelling one mid-push loses work")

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
