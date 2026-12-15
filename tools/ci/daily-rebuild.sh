#!/usr/bin/env bash
# The daily rebuild, as one testable script (called by .github/workflows/daily-build.yml).
#
#   1. rebuild the site as of the real clock (countdown, expiries, lifecycle phases)
#   2. run the whole gate on the result (tools/preflight.py minus the "in sync" check, which is meaningless on a tree that was just rebuilt)
#   3. commit only if the output changed, and push
#   4. if main moved while this ran, throw the work away and redo it from the new tip (never rebase generated files onto changed sources),
#      at most MAX_ATTEMPTS times, then fail loudly
#
# A failed gate means nothing is committed and the run is red: the live site keeps its previous, still-valid build and someone is told.
# DRY_RUN=true runs everything except the push (for workflow_dispatch trials and tests).
set -euo pipefail

BRANCH="${BRANCH:-main}"
REMOTE="${REMOTE:-origin}"
MAX_ATTEMPTS="${MAX_ATTEMPTS:-3}"
DRY_RUN="${DRY_RUN:-false}"
SLEEP_UNIT="${SLEEP_UNIT:-5}"
export PYTHONDONTWRITEBYTECODE=1

# Tell the workflow whether a commit reached the branch, so it can chain "Verify live site" and IndexNow explicitly: a push made with
# GITHUB_TOKEN deliberately does not trigger other workflows (GitHub's loop guard), so their push triggers never fire for this commit.
output() { if [ -n "${GITHUB_OUTPUT:-}" ]; then echo "$1=$2" >> "$GITHUB_OUTPUT"; fi; }
output pushed false

# The whole logic is one function and the last line calls it, so bash has parsed the entire script before anything runs: the hard reset
# below can replace this very file (a new tip may edit it) without the running shell reading half of the old and half of the new one.
main() {
  for attempt in $(seq 1 "$MAX_ATTEMPTS"); do
    python3 tools/build-all.py
    python3 tools/preflight.py --skip "generated"

    if [ -z "$(git status --porcelain)" ]; then
      echo "nothing changed: the committed build is already current"
      exit 0
    fi
    if [ -n "$(git status --porcelain | grep -v ' nashiktourism/' || true)" ]; then
      echo "::error title=Unexpected change::the rebuild changed files outside nashiktourism/; refusing to commit them:"
      git status --porcelain | grep -v ' nashiktourism/'
      exit 1
    fi

    git config user.name "nashiktourism-bot"
    git config user.email "bot@users.noreply.github.com"
    base="$(git rev-parse HEAD)"
    git add -A nashiktourism
    git commit -q -m "chore: daily rebuild (expiry and Kumbh lifecycle)"

    if [ "$DRY_RUN" = "true" ]; then
      echo "dry run: would push this commit to $BRANCH"
      git show --stat --format=%s HEAD | tail -3
      exit 0
    fi

    if git push "$REMOTE" "HEAD:$BRANCH"; then
      echo "pushed on attempt $attempt"
      output pushed true
      output sha "$(git rev-parse HEAD)"
      exit 0
    fi

    git fetch -q "$REMOTE" "$BRANCH"
    if [ "$(git rev-parse "$REMOTE/$BRANCH")" = "$base" ]; then
      # Refused although the branch did not move: not a race, so rebuilding cannot help (a ruleset or branch protection, or the token's rights).
      echo "::error title=Push refused::$BRANCH did not move, so this is not a race: a branch ruleset or protection rejected the push (see the message above). The gate passed and nothing was published; docs/DEPLOYMENT.md says which bypass the rebuild needs."
      exit 1
    fi
    echo "::warning title=Push rejected::$BRANCH moved during the rebuild (attempt $attempt of $MAX_ATTEMPTS); rebuilding from the new tip"
    git reset -q --hard "$REMOTE/$BRANCH"
    sleep $((attempt * SLEEP_UNIT))
  done

  echo "::error title=Daily rebuild could not push::$BRANCH kept moving for $MAX_ATTEMPTS attempts. Nothing was published; re-run the workflow."
  exit 1
}

main "$@"; exit $?
