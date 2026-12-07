# PLE harness experiments: Statistical analysis plan v1.2 (frozen)

Frozen Nov 18, 2026, 11:55 pm ET, before any E0 result was viewed. Supersedes v1.1 (11:45 pm) and v1 (11:30 pm). No further changes before data; any later change is a post-hoc amendment, dated and labelled as such in the writeup.

Context: Google's PLE agent-harness competition. Model fixed (Gemini 3.8 Flash); we compare harness versions. E0 = Google's `minimal` + task MCP support; E1 = reliability bundle (protect delivery, requirements checklist, executable checks); E2 = E1 + one fresh-context reviewer and repair pass. Pilot: 6 dev tasks (structural 1, civil 1, electrical 2, mechanical 2). Budget $300.

The primary estimate is the unweighted mean paired change in task score on the six pilot tasks, from fresh runs whose order is randomized within each task, tested with a two-sided Fisher randomization test; a frozen candidate is then confirmed against E0 on the 23 untouched dev tasks under a success rule fixed here.

## Changes from v1.1 (second review by Codex)

| Area | v1.2 rule |
| --- | --- |
| Test | Two-sided, statistic is the absolute value of the estimate; ties count as at least as extreme; only assignments the scheduler permits are enumerated. Minimum p with 12 independent AB/BA choices: 2/4,096 (about 0.0005); with fewer non-zero pair differences it is coarser (5 non-zero: 0.0625). |
| Interval | Standard error from within-task pair differences with a Welch-Satterthwaite t interval; fallbacks fixed below. |
| Faults | Retry only verifiable external faults, keep the assigned arm, at most 2 retries; exhausted slots drop their pair and are reported. Faults caused by the harness's own behavior count against that version. |
| Hard-constraint pass rate | Defined only for tasks whose grader output reports constraint results; otherwise hard-constraint failures are judged from transcripts and labelled as our assessment. |
| Cost limits | Absolute ceiling $4.00 per task; cost per task at most 2x the comparator's. Both routes to advancement must meet them. |
| Screening meaning | A screening pass allocates further testing only; it supports no claim. |
| Winner selection | Executable rule fixed below. |
| Confirmation success | Point estimate at least +0.02 and two-sided Monte Carlo p below 0.05; interval reported alongside. |
| Shared environments | Holdout results reported overall and split by whether a task shares a project environment with any pilot task. |
| Cross-model claim | Leaderboard cited only for "harness sensitivity varies by model" (Gemini Flash spans 0.174 to 0.282 across harnesses); any own claim rests on a defined Flash-versus-Pro interaction. |
| Power note | The "44% power" figure in v1.1 illustrates v1's six-task sign-flip test, not v1.1 or v1.2. |

## Estimand

- Primary: the equal-task average change in expected score over fresh runs of the six pilot tasks, with model (Gemini 3.8 Flash), judge (Gemini Flash) and budget policy pinned. It is a *Flash-judged* effect.
- Contrasts: E1 - E0 estimates the whole reliability bundle; E2 - E1 estimates the reviewer plus its repair pass, including the extra compute it spends; the final candidate minus E0 estimates the full package.
- Secondary outcomes: cost per task, zero-score rate, missing-deliverable rate (separately from files graded zero), runtime; hard-constraint pass rate only where the grader reports it.
- Sensitivity: the same effect reweighted to the hidden test mix (structural 6, civil 9, electrical 18, mechanical 23 of 56), read as "if each pilot task represented its discipline".

## Design

- Blocked on task: every comparison runs both versions on the same six tasks, in the same time window, in fresh containers.
- Randomized order: within each task and each replicate pair, AB or BA is drawn independently with probability 1/2 by a seeded generator; seed and schedule are recorded in the notebook before the first run.
- Screening size: two replicate pairs per task per comparison (four runs per task).
- The first E0 runs (two per task, Nov 18 to 19) calibrate run-to-run noise and profile the baseline; they are not the comparator for E1.
- Drift check: E0 re-run on two pilot tasks late in the project.
- Holdout: the 23 non-pilot dev tasks stay untouched until confirmation.

## Analysis

For task k with r_k replicate pairs, let d_kj be the score difference (new minus old) in pair j. The primary estimate is the unweighted mean over the six tasks of the per-task mean difference:

$$\hat{\Delta} = \frac{1}{6}\sum_{k=1}^{6}\bar{d}_k$$

- Test: two-sided Fisher randomization test with statistic the absolute value of the estimate, enumerating every assignment the schedule permits (4,096 for 12 independent pairs); assignments as extreme or more, ties included, count toward p. It tests the sharp null of no effect on any run.
- Interval (approximate, pilot): with s_k squared the sample variance of task k's pair differences,

$$\widehat{\mathrm{SE}}^2 = \frac{1}{36}\sum_{k=1}^{6}\frac{s_k^2}{r_k}, \qquad \nu = \frac{\left(\sum_k a_k\right)^2}{\sum_k a_k^2/(r_k-1)}, \quad a_k = \frac{s_k^2}{36\,r_k}$$

  95% interval: estimate plus or minus t(0.975, nu) times SE. Fallbacks: if a task has fewer than two pairs or all s_k are zero, replace each s_k squared with the variance pooled across tasks; if that is also zero, the interval is reported as not estimable. With two pairs per task, raw scores and leave-one-task-out estimates are shown and lead the interpretation.
- Display: every run score, every pair and task difference, the six leave-one-task-out estimates.
- The task bootstrap is exploratory only. Precision is discussed through plausible scenarios, not a single MDE.
- Binary outcomes: task-level risk differences under the same assignment.

## Outcome and fault rules

- Retryable faults (verifiable from logs): evaluator errors reported by `eval/run.py` as `evaluator:`, provider HTTP 5xx or outages, and rate limits not caused by our own request rate. The slot is re-run in its assigned arm, at most 2 times; a slot still failing drops its whole pair, and dropped pairs are reported.
- Counted as outcomes: harness crashes, timeouts, missing files, and rate limits or timeouts caused by the harness's own request behavior, all scored exactly as reported.
- Scores tied at 0 or 1 are reported as such.

## Decision rules

- Minimum worthwhile gain: +0.02 mean task score.
- Cost limits for any advancement: cost per task at most $4.00 and at most 2x the comparator's cost per task.
- Screening: a component advances to further testing if it meets the cost limits and either the estimate is at least +0.02, or it meets its targeted-failure criterion named in its pre-registration (failure type, eligible runs, minimum reduction, largest tolerated score loss). No p-value threshold for screening, and a screening pass supports no claim.
- Winner selection: choose E2 if E2 - E1 is at least +0.02 within the cost limits; otherwise E1 if E1 - E0 is at least +0.02 within the cost limits; otherwise keep E0 and redesign.
- Score and cost differences are always reported together; the ICER is reported only when the score difference is at least 0.02.

## Confirmation (holdout)

- Before the holdout starts, the candidate version, judge, budget policy, analysis script and this success rule are frozen and committed.
- The frozen candidate and E0 each run once on the 23 holdout tasks, order randomized per task.
- Primary estimate: mean paired difference over the 23 tasks. Test: two-sided Monte Carlo randomization test, B = 100,000 draws with a fixed recorded seed, p = (b + 1)/(B + 1), where b counts draws at least as extreme as observed. An approximate interval is reported alongside.
- Success: point estimate at least +0.02 and p below 0.05. Anything else is reported as not confirmed, with the estimate and interval.
- Results are reported overall and split by whether each holdout task shares a project environment with a pilot task.
- A contrast registry lists every comparison attempted, its date, whether it was pre-registered, and its result.

## Positioning and tooling

- The leaderboard is cited only for the observation that harness sensitivity varies sharply by model, with Gemini Flash among the most sensitive (0.174 to 0.282 across seven harnesses). If the Gemini 3.1 Pro 2x2 is run (E0 and final harness, six tasks, two runs), the claim is the interaction: the E0-to-final lift on Flash minus the same lift on Pro, with uncertainty. Any official-judge regrade covers a pre-specified subset of both arms' artifacts.
- `analyze.py` generates the seeded schedule and computes every quantity above.
