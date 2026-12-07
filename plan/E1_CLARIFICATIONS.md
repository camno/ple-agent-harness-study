# E1 pre-registration v1.4: clarifications recorded before any E1 run

E1_PREREG_v1.4.md is frozen and unchanged. These clarifications were approved and logged in the lab notebook's decision log on Nov 19, 2026, before any E1 data existed (C3.4, C3.5 and C5 added after Codex round 7 and amended after rounds 8 and 9; C6 approved after round 9, same evening). Where they apply, they take precedence over the wording of v1.4.

## C1. Read rule (v1.4 section 0): integrity hashing
Rubric and grader content is never read for any purpose that could inform the harness or the analysis: viewing, printing, parsing, or deriving any value from it. One exception: SHA-256 integrity hashes, of a task folder with eval/run.py's own `tree_sha256` algorithm (eval/run.py computes the same hash itself on every run), and of the run files the analysis already reads for that task (C3.4); grader files the analysis does not read are not opened. Only the hashes are stored or shown.

## C2. Fault handling (SAP v1.2 fault rules, as applied by analyze.py v7 and run_slot.py)
1. Rate-limit cut-offs (`ApiRateLimitError`), `no reward` outcomes, and `grader failed` after an agent timeout ("the verifier left no result after …") are scored as reported, never retried.
2. `ApiUsageLimitError` and `ModelNotFoundError` stop the experiment. After the fix, the slot resumes; the stopped attempt is kept and does not count toward the three attempts.
3. A non-zero exit of eval/run.py before any result is written is a local setup stop, not an external fault. It is handled like item 2.
4. An interrupted attempt, including eval/run.py's `not run` checkpoint and a dispatch interrupted before its output folder exists, counts as an attempt.

## C3. Provenance
1. One set of runs per freeze file. A freeze is launched under one label, from the one PLE checkout whose `runs` folder the freeze records. The label is bound to the freeze in a file written before the first launch. Starting over requires a new freeze file whose SHA-256 is recorded in the notebook.
2. While Google's dev_set.yaml names a task revision other than the pinned one, the task folders are downloaded at the pinned revision with `analyze.py fetch-tasks` immediately before the freeze, and the freeze is made from that folder.
3. The holdout test seed and B are recorded in the holdout freeze before any holdout run.
4. Outcomes are scored as first reported. A finalised slot is never regraded in place (eval/run.py `--regrade`) and none of its files is replaced: when a slot finishes, the wrapper records the digest of every file the analysis reads for it (results, cost ledger, harness log, trajectory, the grader's numeric files and the delivered-file list), and the analyzer refuses any change.
5. One study registry: each freeze records it, and every pilot and holdout analysis under that freeze must write to it. Holdout eligibility is checked against it, which records each analysis with its freeze and report digests. Every pilot comparison in the registry must be supplied, one report per contrast, matching its registered digest. If a contrast was analysed under more than one freeze, only a freeze that names the earlier ones in its own `supersedes` field (with a reason, recorded before its runs) can stand for it.
6. An attempt counts once eval/run.py has started work on it: it returned (exit code recorded) or it staged the task into its output folder. A dispatch interrupted before either is set aside and does not count.

## C4. Criterion A absence rule for wind (v1.4 section 4)
wind's grader keeps no copy of the submission, so the run folder can show only that no verdict exists. For wind, a run counts 0 when all three hold: the result kind is a harness failure, there is no verifier verdict, and the harness log reports `deliverables_present: false`. lv and heat still require the grader's copy to show absence. In every harness from E1 on, `deliverables_present` is the harness's own check that the required files exist on disk when it stops, never the model's claim.

Definition (approved by Chao Nov 20, 9:35 am, before any E1 run): `deliverables_present` is false only when no required deliverable exists at its path when the harness stops, matching v1.4's wording "no required deliverable exists". A file that still carries the harness's placeholder marker is not a deliverable. A file that exists but does not open counts as existing (judging it is the grader's job). So a run that delivered some but not all of several deliverables reports true, and its Criterion A value is missing rather than 0 when the grader gave no verdict. If the harness cannot read the disk at the end at all, it reports true (absence not shown), so a failed reading can never create a zero (Nov 20, after Codex's review of the harness).

## C5. Criterion scope and harness cost records
1. Criterion A (v1.4 section 4) applies to the E1 − E0 contrast only. A later contrast advances only by the score route unless its own preregistration names a targeted criterion.
2. From E1 on, the harness's cost ledger records `calls` (model calls made) beside `metered` and `imputed`. A run with no token record counts as a cost of 0 only when the ledger shows zero calls and zero spend, whatever the result kind (including `not started`); otherwise it is a cost gap. E0, which has no ledger, keeps the rule that a `not started` run with no tokens costs 0.

## C6. Operating rules (approved by Chao Nov 19, 11:14 pm, with the analysis tools frozen at v10)
The tools catch the slips listed in C2 to C5. These rules cover what remains:
1. Run slots only with `run_slot.py`, from the PLE checkout named in the freeze, one wrapper at a time.
2. Stop a run only between slots where possible. After any interruption, check that no `eval/run.py` is still running (`pgrep -af eval/run.py`), then resume with the same command.
3. Never edit, move, copy into or delete anything inside `runs/<label>/` or the `.freeze-*` files beside it. Copy run folders out for review; never back in.
4. Never use `eval/run.py --regrade` on an experiment slot.
5. One study registry file for the whole study; never write a second one or edit it.
6. Make every freeze, schedule and task download from a clean checkout, and record each freeze's SHA-256 in the notebook before its first run.

## C7. Harness handoff (analysis tools v11.3, approved by Chao Nov 19, 11:19 pm; tightened after Codex's reviews of v11 to v11.2, the last with no High issue)
A harness cannot write files into the run's `agent/` folder; the kit writes there only its own files, including the console file `<harness>.txt` with the harness's log messages, each prefixed `harness: ` and capped by the kit at 20,000 characters. The "cost ledger" and "harness log" named in v1.4 and above are therefore one record the harness sends as its last log message, from its finalizer:

`PLE_RECORD {"v": 1, "ledger": {"metered": $, "imputed": $, "calls": int}, "harness": {"refusals": int, "stop_reason": str, "deliverables_present": bool, "checklist_changes": int, "rounds": int}}`

1. Exactly these keys, each once (a repeated key anywhere makes the record invalid), and these types (amounts non-negative numbers, counts non-negative integers, `stop_reason` at most 100 characters, `deliverables_present` the harness's own file check), at most 4,000 characters after the tag. Anything else makes the whole record invalid.
2. The analyzer reads the console file as UTF-8, splits it only on the kit's newline, and uses the last line starting exactly `harness: PLE_RECORD `. A missing or invalid record is a cost gap (E1 and later).
3. Details (each checklist change, per-round cost) go on separate `harness: PLE_DETAIL {...}` lines, each any JSON object. All are reported in full, in order, with a count of unreadable lines (including NaN or Infinity values), whether or not the record is valid, and flagged as possibly incomplete when the kit's log-cut marker is present; they are never used in a decision.
4. The harness JSON-encodes all its log text, so no other line can start with the record tag. `run_slot.py` is unchanged at v10.

## C8. Cutoff reserves on short time limits (Nov 20, 2026)
The kit's own checks give a harness 600 s (smoke) and 420 s (MCP), less than the 10-minute T1 reserve, so with the literal v1.4 cutoff a harness would stop before doing anything and fail `kit check`. The reserves are therefore the smaller of the pre-registered value and a fraction of the task's time limit: T1 = D − min(10 min, limit/4), T2 = D − min(3 min, limit/10), with the limit measured when the harness starts. The cap on a single exec or MCP call is likewise the smaller of 600 s and a quarter of the limit (added Nov 20 after the kit's 7-minute MCP check lost 300 s to one filesystem-wide search). Every limit of 40 minutes or more keeps exactly the pre-registered 10 min, 3 min and 600 s; every PLE task has 6 hours, so no experiment run is affected.

## C9. Source-support locations (v1.4 section 2 item 5; Nov 20, 2026, after Codex's review of the harness)
A copied decisive value is confirmed only at the location it cites: spreadsheet `Sheet!B7` (units in that cell, its row, its column or a cited units cell); PDF `page N`; Word `page N` (the document converted to PDF with LibreOffice in the task container when it exists), `paragraph N`, `table N` or `section <heading>`; CSV `row N`; plain text and JSON files as a whole. A derived decisive value is supported only when its hard item's check passes and states the same value and units through `reproduce(name, value, units)`.
