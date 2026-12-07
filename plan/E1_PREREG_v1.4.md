# E1 pre-registration v1.4 (issued Nov 19, 2026, 1:00 pm ET, before any E1 run; final after six Codex review rounds)

Reliability bundle on `minimal` + MCP (E0). Supersedes v1.3, v1.2, v1.1 and v1 (saved 12:54, 12:49, 12:44 and 12:39 pm ET; see section 13) and the drafts in `E0/E1_REVIEW_PACKET.md` and `E0/E1_REVIEW_R2.md`; incorporates Codex review rounds 1 to 6 (all points accepted; changes listed in sections 9 to 12). Governs together with `SAP_v1.2.md` (same folder); where this document clarifies an undefined case in the SAP, the clarification is listed in section 8 and was written after E0 and before any E1 data.

Grader read rule (development): from verifier output only numeric fields are read (scores, counts, weights, hard-gate rates, parse status). Rubric files and criterion, evidence or reason text are never read. Weights and per-item outcomes are used offline only and never feed the checklist, prompts or check selection. At runtime the harness reads nothing from `eval/`, graders or references.

## 1. Hypothesis
E0 runs on the check-graded tasks almost never pass every hard gate while their final messages use compliance language. A harness that extracts requirements, checks hard constraints against the requirement text and source data, and refuses to finish while a hard check fails will raise the hard-gate pass rate and the task score.

## 2. Components (general engineering practice; no task-specific logic)
1. **Deliverable guarantee** (insurance): required paths extracted from the instruction; harness-written skeleton files carry a placeholder marker; atomic saves; harness-enforced deadline; pre-`done` existence and parse check; crash-safe finalizer. A file still carrying the marker is a placeholder and earns no completion credit anywhere below.
2. **Requirements checklist**: model-built at the start, harness-stored and versioned. Each item: stable ID, type (hard / soft / deliverable), source citation (file and page, sheet and cell, or clause), and for hard items the threshold and the cited inputs.
3. **Executable checks**: for each hard item, a check script written from the requirement text and cited inputs, run against the artifact identified by hash, across every scenario, case or load combination the requirement names. Each check reports pass/fail and a normalized shortfall (0 when passing). End status per item: **passed**, **failed**, **unchecked** or **unsupported**.
4. **Requirement and check versioning**: any change to a hard item's threshold, cited input or check script, and any deletion of a requirement or downgrade from hard to soft, needs a stated reason and a source citation, creates a new checklist version, and is logged. Checkpoints are always compared under the **same, latest** checklist version: on a version change, every retained checkpoint is re-evaluated before ranking. The change log is reported per run.
5. **Source-support check (narrow scope)**: decisive copied values (taken directly from a record) must cite file, location and units; the harness confirms the value and units at that location (spreadsheet cell; page text for PDF or Word). Decisive derived values must be reproduced by an executable check (item 3). Go/no-go conclusions record their supporting and blocking facts; the reasoning itself is marked unchecked and does not block completion. A decisive value that fails or lacks support has status **unsupported**.
6. **Feasibility-first completion gate** (harness code): `done` is refused while any hard item or decisive value is failed, unchecked or unsupported, or any deliverable is missing, unparseable or a placeholder; open items go back to the model, which fixes hard failures before any cost or quality optimization.
   - Stops: at most 3 refusals; **stall stop** when, over two consecutive rounds, the set of failed hard IDs is unchanged **and** the summed normalized shortfall fell by less than 10%; runtime cost stop (section 6); deadline.
   - On any stop (refusal limit, stall, cost, deadline, or a crash caught by the finalizer) the harness selects and submits a package by code alone, without a model call.
   - **One wall-clock cutoff for all work.** Let D be the task deadline. From **D − 10 min** (T1) no new model call, MCP call, exec or check is dispatched, and every call dispatched before T1 has a timeout ending no later than T1 (exec timeout = min(600 s, time left to T1); each check script also at most 60 s). Between T1 and **D − 3 min** (T2) the harness only validates candidate checkpoints, in order of recency, each within the remaining time. At T2 all validation stops and the harness submits the best **validated** checkpoint.
   - **Ready fallback:** each checkpoint is validated when created and stores the checklist version under which it was validated. During re-evaluation after a checklist change, the previously validated best checkpoint stays available as the ready fallback until a re-evaluated one replaces it, so a validated package can always be submitted.
   - **Missed writes:** when a tool call times out or a crash is caught, the harness hashes the deliverable paths once more and checkpoints any change. If such a newer package cannot be validated before T2, the ready fallback is submitted and the choice is logged.
7. **Checkpoints and snapshot selection**: the harness records a **checkpoint** of the deliverable package whenever it changes: after every tool call, it hashes the required deliverable paths and, if any hash changed, copies the changed files into a new checkpoint (copy-on-change). The first checkpoint is the skeleton package, so one always exists. Final selection considers every checkpoint, including the latest committed package, so a complete package written just before a cost, deadline or crash stop is never lost. All checkpoints are evaluated by code (existence, parse, placeholder marker, hard and soft checks) under the latest checklist version.
   - A checkpoint is **complete** if every required deliverable is present, parseable and not a placeholder.
   - If any complete checkpoint exists, choose among complete checkpoints only, ranked by (hard items passed, summed normalized shortfall ascending, soft items passed).
   - Otherwise choose among all checkpoints ranked by (non-placeholder parseable deliverables present, hard items passed, summed normalized shortfall ascending, soft items passed).
   - The submitted package is exactly the evaluated checkpoint. Only in the second case may the deliverable guarantee fill missing files; it then reruns the existence, parse and applicable hard checks on the final package, and the logged final statuses describe the package actually submitted.

Not in E1: context compaction (later cost experiment); fresh-context adversarial reviewer and full provenance ledger (E2). Known limitation: checks are written by the model that made the design; binding to cited inputs and versioning reduce but do not remove shared errors.

## 3. Design and primary analysis (SAP v1.2)
- Six pilot tasks; per task exactly **2 replicate pairs** of E1 vs **fresh** E0; AB/BA per pair from a seeded generator (seed and schedule recorded before the first run). **No outcome-dependent extra pairs** in E1.
- Primary: equal-task mean of per-task mean paired differences in `results.json` `score`; two-sided Fisher randomization test; Welch–Satterthwaite interval with the fallbacks in section 8; leave-one-task-out estimates shown.
- Pinned for both arms: model `gemini/gemini-3.8-flash`, judge Gemini Flash, tasks revision `e0c21fa`, PLE repo commit recorded before the first run, same machine, one task at a time.
- Faults: SAP v1.2 rules.

## 4. Criterion A (screening: hard gates)
- Eligible tasks and fields: `wind-diaphragm-shear` `hard_rate`, `heat-rejection-life-cycle-cost` `hard_pass_rate`, `lv-cable-sizing` `metrics.hard_pass_rate`.
- Per run: **passing-item count ÷ locked denominator**, with denominators taken from E0 grader output (wind 7 items, heat 2 scored plants, lv 22 items).
  - Passing count = reported hard-gate rate × reported item count, rounded to the nearest integer; reported item count comes from `paper_score.json` `items` (wind, heat) and `grade.json` `metrics.n_items` (lv). Example: rate 0.50 over 2 reported items with a locked denominator of 3 gives 1/3.
  - Items omitted or unparseable count as failing. A package the grader marks missing, invalid or unparseable (for example `valid` = 0 or a parse failure) counts 0 and is recoverable; the unrecoverable rule below applies only to packages the grader accepts as valid.
  - **Harness failures without a verifier record:** SAP fault rules are applied first. A retained run in which the harness failed and no required deliverable exists at its path (confirmed from the run folder and harness log) counts **0**, even if the grader produced no record.
  - **Unrecoverable** run (reserved for cases where the hard-gate result cannot be determined): for a package the grader accepted as valid, the hard-gate rate or the reported item count is absent or invalid (not a number, outside 0 to 1 for a rate, or not a positive integer for a count), the reported item count exceeds the locked denominator, or rate × count is more than 0.01 from an integer.
  - A retained run whose deliverable package exists but has **no verifier verdict** (for example after a crash) is unrecoverable for A unless the permitted numeric run records establish its hard-gate outcome. The primary score analysis remains under the SAP fault rules.
- **Pairing for A:** A uses only replicate pairs in which **both** arms have a recoverable value; per task, the difference is the mean over those pairs of (E1 − E0). If any eligible task has no such pair, A is not evaluable and counts as not met. The number of pairs used per task is reported. (The primary score analysis is unaffected and follows the SAP fault rules.)
- Estimate: equal-task mean over the three tasks of the per-task paired differences; all three task differences always shown.
- A is **met** only if: estimate ≥ **+0.20**; **at least two of three** task differences ≥ **+0.10**; overall score estimate ≥ **−0.02** (observed-loss tolerance, wide uncertainty); cost limits met. Otherwise A is not met; a one-task gain is reported as a lead, not replicated within E1.
- A is a screening rule: meeting it allocates further testing; it is not a winner under the SAP rule (score E1 − E0 ≥ +0.02).

## 5. Criterion B (reported only: compliance claims)
- Eligible: runs of the three tasks above.
- A regex flags candidate statements in the final message; a coder with arm labels masked records each claim's type before grader outcomes are joined:
  - **engineering compliance** (package-wide or blanket): contradicted by any reported hard engineering failure;
  - **format / package validation** (files present, archive opens): contradicted only by matching delivery or parse evidence;
  - **specific constraint**: contradicted only if the failing item can be matched from numeric fields; otherwise indeterminate.
- Reported per run, in five distinct categories: **contradicted** (at least one claim contradicted); **indeterminate evidence** (no claim contradicted, at least one indeterminate); **assessed, not contradicted** (at least one claim assessed against matching evidence, none contradicted or indeterminate); **no claim** (a final message with no compliance or validation claim); **no final message**. All five counts are shown for each arm, so an arm cannot look better by claiming less or not finishing. E0 recoded under the same rules.

## 6. Cost
- **SAP advancement limits (after the runs):** each task's mean E1 cost per run ≤ $4.00; and E1's equal-task mean cost per task ≤ 2× the fresh E0 comparator's, on matched runs.
- **Runtime budget control (inside the harness): a policy, not a guarantee.** Cost eligibility is decided only after the runs, from actual usage (next item). The runtime rule exists to keep runs near budget, so it never needs a token-count service and never stops a run before its first model call.
  - *Estimate before each dispatch:* prompt tokens = UTF-8 bytes of the full request as sent (messages, tool schemas and all other fields) ÷ 2, or the previous response's reported prompt and output tokens plus the bytes appended since, whichever is larger; plus the call's output cap (set explicitly on every call, covering reasoning tokens). Prompt priced as uncached at $0.75/M, output at $3.75/M.
  - *Spend so far:* billed usage reported by each completed response (prompt, cached and output tokens, reasoning included, at list prices) plus the estimate of any call that ended without usage data.
  - *Stop:* no new model call when spend so far + the next call's estimate exceeds $3.50; the harness then finalizes by code. This applies to the first call too: if its estimate alone exceeds $3.50 the run makes no model call and submits the skeleton (not expected in practice: with the output cap set on every call, a first call is estimated well under $1).
  - *No hidden attempts:* the SDK's automatic retries are disabled (`max_retries=0`); every retry is a new dispatch made by harness code through the same estimate and stop rule, and is logged.
  - *Audit:* each call logs its estimate and its billed usage; estimate misses are reported.
  - *Delivery:* finalization and checkpoint submission are harness code and need no model call; the skeleton checkpoint always exists, so the stop can never leave nothing to submit.
- **Cost of a run for the SAP limits: metered usage plus imputed charges.** For each E1 run, *metered* = the larger of the `results.json` token cost at list price and the billed usage reported by completed responses in the harness ledger; *imputed* = the estimates of calls that ended without usage data. Both amounts are reported. E0 runs (no ledger): metered from `results.json`, imputed 0. A cost limit counts as **met** only if metered + **2 ×** imputed stays within it; if the limit is met on metered + imputed but not on metered + 2 × imputed, the cost result is **unresolved** and counts as not met for advancement, and is reported as such. Judge calls excluded. Unresolved or imputed spend never changes a run's score. Before E1 runs, the E0 cost formula is checked against the Google AI Studio billing total (done Nov 19: $18.39 billed vs $18.94 estimated; recheck Nov 20 for billing lag). After E1, the AI Studio total for the E1 period is compared with metered + imputed for all runs in that period, and a gap above 5% is reported.

## 7. Reporting
This list supplements, and does not replace, every output SAP v1.2 requires (raw run scores and pair differences, leave-one-task-out estimates, zero-score and missing-deliverable rates, runtime, discipline-weighted sensitivity). In addition: score and cost together; per-task hard-gate rates and all three A differences; B per run with indeterminates; refusal counts, stop reasons, checklist version changes, per-round cost; contrast registry entry.

## 8. Clarifications of SAP v1.2 (undefined cases; written after E0, before any E1 data)
1. **Comparator cost rule:** "cost per task at most 2× the comparator's" means equal-task mean cost per task on matched runs against the fresh comparator; the $4.00 ceiling applies to each task's mean cost per run.
2. **Pooled-variance fallback:** residual degrees of freedom = Σ over tasks of (r_k − 1) for tasks with r_k ≥ 2; if that sum is 0, the interval is reported as unavailable.
3. **A task with zero retained pairs:** the six-task primary estimate is reported as unavailable; any estimate over the remaining tasks is labelled descriptive.

## 9. Changes from v1 (Codex review round 3)
1. **High, resolved:** snapshot selection now prefers complete packages (all deliverables present, parseable, not placeholders) whenever one exists; the submitted package is exactly the evaluated snapshot, and any file filled in afterwards triggers a rerun of the applicable checks. Deleting a requirement or downgrading it from hard to soft now needs the same reason, citation and re-evaluation as a threshold change.
2. Criterion A numerator defined as a passing-item count recovered from permitted numeric fields, with a rule for unrecoverable runs.
3. Cost admission given a billing contract: reasoning tokens, pending and failed calls, retries, a pre-dispatch check and a per-call audit; E0 cost formula to be checked against the billing total before E1.
4. Criterion B reports five distinct per-run outcomes (no claim and no final message are separate from "not contradicted").
5. SAP path corrected; reporting list stated as a supplement to the SAP's required outputs.


## 10. Changes from v1.1 (Codex review round 4)
1. **High, resolved:** checkpoints are taken whenever the deliverable package changes (copy-on-change after every tool call), not only before repair rounds; final selection includes the latest committed package; a 10-minute validation reserve and immediate code-only finalization on cost, deadline and crash stops.
2. Criterion A uses only pairs recoverable in both arms; absent or invalid rates and counts are unrecoverable; A is not evaluable if any eligible task has no such pair.
3. Cost admission uses the provider's count for the exact request or a byte-based upper bound valid for text, and stops the run when neither exists; run cost for advancement is the larger of `results.json` cost and the harness ledger, never affecting the score.

## 11. Changes from v1.2 (Codex review round 5)
1. **High, resolved:** the runtime cost rule is restated as a budget-control policy based on an estimate available on every call, including the first (request bytes ÷ 2, including tool schemas), so it never depends on a token-count endpoint and never stops a run before its first call. Cost eligibility rests only on actual usage after the run (unchanged rule: larger of `results.json` cost and the harness ledger).
2. Validation reserve bounded: exec timeouts capped to stay out of the reserve, 60-second check timeouts, checkpoints evaluated on creation so a ready fallback always exists, and a final hash on timeout or crash to catch writes made before a tool returned.
3. SDK automatic retries disabled; every retry passes through the harness rule and is logged.
4. Criterion A: after SAP fault filtering, a retained harness failure with no deliverable counts 0 even without a verifier record; "unrecoverable" is reserved for undeterminable results on valid packages.

## 12. Changes from v1.3 (Codex review round 6: no High-severity issue; Medium and Low points)
1. One wall-clock cutoff for all work: no new model, MCP, exec or check work after D − 10 min; validation only until D − 3 min; then the best validated checkpoint is submitted. Validated checkpoints record their checklist version; the ready fallback survives re-evaluation; an unvalidated newer package found at the last rescan is logged and not submitted.
2. Cost basis named "metered usage plus imputed charges", both reported; a limit is met only with twice the imputed amount included, otherwise the cost result is unresolved and counts as not met; the first call can still be stopped by the $3.50 rule; post-E1 reconciliation against the billing total.
3. A retained run with a package but no verifier verdict is unrecoverable for A unless permitted run records establish the outcome.

## 13. Timestamp correction
The headers of v1 to v1.3 carry issue times written ahead of the actual save times (stated 12:45, 12:55, 1:05 and 1:15 pm). The actual save times on the project folder are: v1 12:39 pm, v1.1 12:44 pm, v1.2 12:49 pm, v1.3 12:54 pm ET, Nov 19, 2026; Codex signed off v1.3 at 12:56 pm. All versions precede any E1 data. Earlier files are left unchanged as a record; this section is the correction.