# CLAUDE.md — mandatory rules for every session

NashikTourism.com is a static site. `data/` + `tools/` generate `nashiktourism/`, which the host (Cloudflare Pages) serves **as committed**.
Architecture, URLs, SEO/AEO, analytics, multilingual pages and sponsored content are not to be changed unless the task says so.
Background: `docs/DEPLOYMENT.md`, `README.md`, `VERIFY.md`.
Goals: read and follow `docs/project-goals.md`; before a task, name the goal it should move.

## Before you push (all of it, every time)

1. `python3 -m pip install -r requirements-test.txt` (Pillow is pinned; the tests need it).
2. After any change to `data/`, `tools/` or a page: `python3 tools/build-all.py`, then **commit `nashiktourism/` with the change**.
   The host serves committed files; CI fails if they differ from what the sources generate. Never hand-edit a generated page.
3. `python3 tools/preflight.py` must exit 0. It is the exact gate CI and the daily rebuild run. If it says generated files are stale:
   `python3 tools/check-generated.py --fix`, commit, re-run. Do not push on a red preflight, and do not push "to see what CI says".
4. Never weaken, skip, delete or loosen a test, check or workflow step to get green. Fix the cause. A flaky test is a bug.

## Time and the Kumbh lifecycle

5. Never call the wall clock in a generator, page or test: use `tools/nt/store.py` (`now()`, `today()`; `NT_NOW` pins it).
6. Anything time-limited (an update's expiry, a site alert, a phase, a countdown target, "until 31 Jan") must have been tested for
   **before, during and after**. A test that only passes while some date is live is a time bomb: assert the live behaviour while live and the
   inverse (or a loud skip that still checks what remains true) after. Never hard-code a snan, an alert or an update id as "the current one".
   Tests must restore, never delete, `NT_NOW`.
7. Run `python3 tools/simulate-dates.py <dates around your change>` (CI runs the full list). Add a date to `DEFAULT` in that tool when data
   introduces a new transition (new expiry, phase, event).
8. Generated pages must not keep links to content that can expire (a TOC entry for a temporary notice dangles when it goes).

## Workflows and automation (`.github/workflows/`, `tools/ci/`)

9. Every `uses:` is pinned to a full commit SHA with a `# vX.Y.Z` comment. Every workflow declares top-level `permissions:` (least privilege)
   and every job `timeout-minutes`. Dependabot proposes updates; do not float tags. `test_ci_hardening.py` enforces this.
10. One trigger per event: `pull_request` + `push` only on `main`. Never both on every branch (duplicate runs).
11. Anything that writes to `main` or submits externally uses a `concurrency` group with `cancel-in-progress: false`. A writer never rebases
    generated files onto changed sources: it rebuilds from the new tip (`tools/ci/daily-rebuild.sh`). Only the daily rebuild may push to `main`
    and only IndexNow may push its state tag (the monitor pushes only `monitor/candidates`); no other workflow gets `contents: write` (a test enforces it).
11a. A `GITHUB_TOKEN` push triggers no workflow. Anything that must follow it (live check, IndexNow) is **called** from the same workflow with
    `uses: ./.github/workflows/...`. Never add a PAT, `repository_dispatch` or any trigger that could re-run the writer.
11b. External submissions are state-based and idempotent: submit what changed since the last *fully accepted* commit, only after the live site
    serves the newest `main` tip, and move the state only after success (`tools/indexnow.py --reconcile`). Never submit an unconfirmed deploy.
11c. Required checks are **CI gate** and **Browser QA**; keep both names and run both on every pull request (no path filters, no renames
    without updating the ruleset).
12. Retry only transient network trouble (timeout, connection error, 429, 5xx), a bounded number of times with backoff, and print every
    failed attempt. Never retry tests, builds or 4xx. After the bound, **fail the run with `::error`**; never exit 0 on a failure, never
    `continue-on-error` without a visible `::warning` that says what to do.
13. Do not rely on GitHub's scheduler being on time: it runs late or drops runs. Scheduled work must be idempotent and run more than once a
    day, and something independent (`verify-live.yml`) must notice if it stopped.
14. A workflow change is untested until it has run on GitHub. Validate syntax (`actionlint`), run it on the branch (the PR triggers CI and QA;
    `daily-build` has a `dry_run` input), and state in the PR what ran and what could not be run. Never claim success without a run URL.
15. Do not disable or filter notifications, required checks or tests. Do not merge, deploy, change repository settings or secrets without
    the owner's approval; list them as owner actions in the PR instead.

## Content and dependencies

16. Python standard library only for the site build. The only third-party package is the pinned `Pillow` in `requirements-test.txt`
    (tests only). Add a dependency only with an exact pin and a stated need; Node tooling (Playwright) is pinned in `qa.yml`.
17. Keep generated output deterministic: no timestamps, randomness, dict/set ordering or locale dependence outside `store.now()`.
    Build variables (`NT_*`) come from repository variables and must be passed identically in `ci.yml`, `daily-build.yml` and the host.
18. Facts, dates, closures and sponsor content follow the verification policy (`tools/validate-data.py`); never invent or "round" a source claim.
19. For content, SEO or AI-search (AEO/GEO) work, follow `docs/ai-seo-checklist.md` (11 AI SEO terms, our status on each, and the limits Google sets).
    Say in the summary which of them the change touched. Update a status there only with evidence. The checklist does not authorise SEO changes outside the task.

## When something fails

Read the failing log first; fix the root cause in the smallest change; add a test or check that would have caught it; keep PR text short and
evidence-based (commands run, run URLs, remaining risks).
