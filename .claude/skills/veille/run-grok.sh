#!/bin/bash
# Runs the weekly watch in a headless Grok agent, on a branch veille/YYYY-MM-DD.
# Grok does the sourcing only. After the run, check-scope.py rejects any decision change.
# Exit codes: 2 grok missing, 3 grok not signed in, 4 uncommitted changes in the repo,
# 5 Grok went outside its scope (a pick, another file).
set -euo pipefail

# Everything is inside main(), so bash reads the whole script before it runs anything.
# An edit of this file during the run cannot change what executes.
main() {
  SKILL_DIR="$(cd "$(dirname "$0")" && pwd)"
  REPO="$(git -C "$SKILL_DIR" rev-parse --show-toplevel)"
  DATE="$(date +%F)"
  BRANCH="veille/$DATE"
  LOG="$REPO/.git/veille-$DATE.log"
  PROMPT="$REPO/.git/veille-prompt.md"

  command -v grok >/dev/null || { echo "GROK_MISSING"; exit 2; }
  AUTH="$(grok models 2>&1 || true)"
  if echo "$AUTH" | grep -qiE "not authenticated|not signed in"; then
    echo "GROK_NOT_SIGNED_IN: run 'grok login'"
    exit 3
  fi

  cd "$REPO"
  if [ -n "$(git status --porcelain)" ]; then
    echo "DIRTY_TREE"
    git status -s
    exit 4
  fi

  git checkout -q main
  git pull -q --ff-only

  # Prompt and scope check are taken from main, before Grok starts, and kept outside the tree.
  CHECK="$(mktemp -t veille-check-scope)"
  git show main:.claude/skills/veille/check-scope.py > "$CHECK"
  git show main:.claude/skills/veille/prompt-grok.md | sed "s/{{DATE}}/$DATE/g" > "$PROMPT"

  if git show-ref --verify --quiet "refs/heads/$BRANCH"; then
    git checkout -q "$BRANCH"
  else
    git checkout -q -b "$BRANCH"
  fi

  echo "Watch started on branch $BRANCH. Report: $LOG"
  # acceptEdits: Grok can edit files, but cannot run commands without approval.
  set +e
  grok --cwd "$REPO" --prompt-file "$PROMPT" --permission-mode acceptEdits 2>&1 | tee "$LOG"
  STATUS=${PIPESTATUS[0]}
  set -e
  if grep -qiE "not signed in|not authenticated" "$LOG"; then
    echo "GROK_NOT_SIGNED_IN: run 'grok login'"
    exit 3
  fi
  [ "$STATUS" -eq 0 ] || { echo "GROK_FAILED (exit $STATUS)"; exit "$STATUS"; }

  python3 "$CHECK" "$REPO" main || exit 5
  echo "Watch finished. Diff: git -C $REPO diff main"
}

main "$@"
