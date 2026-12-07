#!/usr/bin/env bash
# Re-grade the 12 Pro cross-model deliverables with the Flash judge (Dec 7, 2026).
# Why: the Pro runs were judged by gemini-3.1-pro-preview (eval/run.py defaults the judge to the
# entry's own model when no JUDGE_* is set); the protocol and FC used the Flash judge. Decision (Chao, Dec 7).
# How: per arm, a scratch worktree at the frozen Pro commit (the real worktrees stay clean) receives the
# arm's 6 exported run artifacts (kit artifacts --from), then `eval/run.py --artifacts` grades them as the
# server does, with JUDGE_MODEL=gemini-3.8-flash. The harness does not run. Checks-only tasks (wind,
# heat) serve as a consistency check: their scores should equal the original runs'.
set -euo pipefail
TD=/home/chao/ple/fc_tasks/b3857a3fea39a695e18f845d4a88f29442e96e75/tasks
RUNS="$HOME/ple/runs/PRO"; OUT="$HOME/ple/runs/PRO_regrade"; SCR="$HOME/pro-regrade"
mkdir -p "$OUT" "$SCR"
cd "$HOME/ple"
regrade () {  # arm repo commit
  local arm=$1 repo=$2 commit=$3 e="$SCR/$1"
  [ -e "$e" ] && { echo "refused: $e exists"; exit 1; }
  [ -e "$OUT/$arm" ] && { echo "refused: $OUT/$arm exists"; exit 1; }
  git -C "$repo" worktree add -q --detach "$e" "$commit"
  for d in "$RUNS"/*_"$arm"_*; do
    uv run python -m kit artifacts "$e" --from "$d" > /dev/null 2>&1 || true
  done
  echo "$arm: $(ls "$e/artifacts" | grep -v manifest.json | wc -l) task folders imported"
  JUDGE_MODEL=gemini-3.8-flash uv run python eval/run.py --artifacts "$e" --env-file "$HOME/ple/local.env" \
    --tasks-dir "$TD" --out "$OUT/$arm" 2>&1 | tail -15
}
regrade E0-pro  "$HOME/harness-e0"  a86a04aa4d9c48aca7d6b312876d5d7a795594c7
regrade E3a-pro "$HOME/harness-e3a" 4ec6dfd6b7e1c9bd5f6c296b70e62fb05c861338
echo "REGRADE_DONE: results in $OUT/<arm>/results.json"
