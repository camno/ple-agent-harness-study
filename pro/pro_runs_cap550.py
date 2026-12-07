#!/usr/bin/env python3
"""Cross-model runs (Dec 2026): Gemini 3.1 Pro, E0-pro and E3a-pro, the 6 pilot tasks, one pair each.

Descriptive, outside the FC freeze (its recorded phase stop cancelled Part B). Protocol: lab notebook entry of
Dec 6, 2026 ("Cross-model protocol"). Order = the frozen FC schedule's phase-3 slots 105-116 (seed 268555185).

Rules enforced here:
- each slot runs once with eval/run.py (--attempts 3: the evaluator retries only its own faults or a harness that
  exited before any model output); a slot with a results.json is never rerun;
- harness worktrees must sit exactly at the frozen commits with no local changes;
- spending stop: before each slot, base spend + Pro cost so far + $20 reserve must not pass $500;
- a run whose status mentions the provider's credit refusal (402 / prepayment) stops the script for a decision.
Only numeric fields of results.json are read (scores, kinds, tokens); never grader text.
Usage (from anywhere): python3 pro_runs.py [--dry-run]
"""
import json, os, pathlib, subprocess, sys

HOME = pathlib.Path.home()
PLE = HOME / "ple"
OUT = PLE / "runs" / "PRO"
LEDGER = OUT / "pro_ledger.json"
ENV = PLE / "local.env"
TASKS = "/home/chao/ple/fc_tasks/b3857a3fea39a695e18f845d4a88f29442e96e75/tasks"
HARNESS = {"E0-pro": (HOME / "harness-e0-pro", "a86a04aa4d9c48aca7d6b312876d5d7a795594c7"),
           "E3a-pro": (HOME / "harness-e3a-pro", "4ec6dfd6b7e1c9bd5f6c296b70e62fb05c861338")}
PRICES = (2e-06, 2e-07, 1.2e-05)  # input, cached input, output per token (freeze pro_prices)
BASE_SPEND = 411.12  # billing $400.22 (Dec 5) + artifacts run $10.90 (Dec 6, token-based)
CAP, RESERVE = 550.0, 20.0
SLOTS = [(105, "E0-pro", "fire-solve-convergence"), (106, "E3a-pro", "fire-solve-convergence"),
         (107, "E0-pro", "footing-settlement-verification"), (108, "E3a-pro", "footing-settlement-verification"),
         (109, "E0-pro", "wind-diaphragm-shear"), (110, "E3a-pro", "wind-diaphragm-shear"),
         (111, "E3a-pro", "lv-cable-sizing"), (112, "E0-pro", "lv-cable-sizing"),
         (113, "E3a-pro", "permission-to-operate-memo"), (114, "E0-pro", "permission-to-operate-memo"),
         (115, "E0-pro", "heat-rejection-life-cycle-cost"), (116, "E3a-pro", "heat-rejection-life-cycle-cost")]


def git(d, *a):
    return subprocess.run(["git", "-C", str(d), *a], capture_output=True, text=True).stdout.strip()


def cost(tok):
    if not tok:
        return None
    return (tok["input"] - tok["cache"]) * PRICES[0] + tok["cache"] * PRICES[1] + tok["output"] * PRICES[2]


def main():
    dry = "--dry-run" in sys.argv
    for arm, (d, c) in HARNESS.items():
        head, dirty = git(d, "rev-parse", "HEAD"), git(d, "status", "--porcelain")
        if head != c or dirty:
            sys.exit(f"refused: {arm} worktree {d} is at {head or 'nothing'} (want {c}) or has local changes")
        model = [l for l in (d / "submission.yaml").read_text().splitlines() if l.startswith("model_api:")]
        print(f"{arm}: {d} at {c[:7]}, {model[0] if model else 'model_api missing'}")
    OUT.mkdir(parents=True, exist_ok=True)
    ledger = json.loads(LEDGER.read_text()) if LEDGER.exists() else {}
    for seq, arm, task in SLOTS:
        out = OUT / f"{seq}_{arm}_{task}"
        if (out / "results.json").exists():
            continue
        spent = BASE_SPEND + sum(v["cost"] or 0 for v in ledger.values())
        if spent + RESERVE > CAP:
            sys.exit(f"spending stop before slot {seq}: ${spent:.2f} + ${RESERVE:.0f} reserve would pass ${CAP:.0f}")
        if out.exists() and any(out.iterdir()):
            sys.exit(f"refused: {out} exists without results.json (an interrupted run): decide before rerunning")
        cmd = ["uv", "run", "python", "eval/run.py", str(HARNESS[arm][0]), "--tasks", task, "--trials", "1",
               "--attempts", "3", "--env-file", str(ENV), "--tasks-dir", TASKS, "--no-export", "--out", str(out)]
        print(f"slot {seq}: {arm} {task} (spent so far ${spent:.2f})", flush=True)
        if dry:
            print("  " + " ".join(cmd))
            continue
        subprocess.run(cmd, cwd=PLE)
        res = json.loads((out / "results.json").read_text()) if (out / "results.json").exists() else None
        t = (res or {}).get("tasks", [{}])[0]
        rec = {"seq": seq, "arm": arm, "task": task, "model": (res or {}).get("model"),
               "judge_model": (res or {}).get("judge_model"), "score": t.get("score"), "kind": t.get("kind"),
               "status": t.get("status"), "seconds": t.get("seconds"), "trial": t.get("trial"),
               "tokens": t.get("tokens"), "cost": cost(t.get("tokens"))}
        ledger[str(seq)] = rec
        LEDGER.write_text(json.dumps(ledger, indent=1))
        c_txt = "unknown" if rec["cost"] is None else f"${rec['cost']:.2f}"
        print(f"  -> score {rec['score']} kind {rec['kind']} status {rec['status']} cost {c_txt}", flush=True)
        s = str(rec["status"]).lower()
        if res is None or "402" in s or "prepayment" in s:
            sys.exit(f"stopped after slot {seq}: no results or a provider refusal; decide before going on")
    total = sum(v["cost"] or 0 for v in ledger.values())
    print(f"ALL_DONE: {len(ledger)} slots, Pro cost ${total:.2f}, study spend about ${BASE_SPEND + total:.2f}")


if __name__ == "__main__":
    main()
