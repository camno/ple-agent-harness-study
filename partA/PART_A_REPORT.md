# Kaggle writeup draft — PLE agent harness (E3a on Gemini 3.8 Flash)

Dec 6, 2026 · @Chao

**Commit:** `e201702eedc0b51dc7309f5f7b3009b13853f036` · **Repo:** github.com/camno/ple-agent-harness · **Model:** `google-cloud/gemini-3.8-flash` · **Study records:** github.com/camno/ple-agent-harness-study

## Summary

We tested whether wrapping a minimal Flash agent in *delivery insurance* improves its score on unseen tasks, in a pre-registered trial. Delivery insurance means deliverable paths resolved from the instruction, a checkpoint after every tool call, a finalizer on exit, and spend and deadline guards.

**Verdict: not confirmed** (confirmatory under a post-loss amendment, plan v1.21 §20). On the 23 dev tasks held out from all development, E3a scored 0.038 below the baseline E0 (95% interval −0.091 to +0.014; p = 0.32; 46 pairs, 92 runs). Gains above +0.014 are ruled out at 95%. This holds for the full E3a package against E0 with gemini-3.8-flash and the pinned judge and task revision. One task carries the deficit; without it the difference is +0.005. Blind defect coding found few delivery failures in either arm. A number with neither source nor working shown appeared in about 80% of runs in both. A descriptive wave on Gemini 3.1 Pro also scored E3a below E0. We submit E3a as pre-registered, for robustness.

## The harness

E3a is the kit's `minimal` agent with task MCP support added (our baseline, E0), plus a delivery-insurance layer that never touches the model's reasoning (Figure 1).

- **E0 core, unchanged:** E0's system prompt word for word; the tools bash, read\_file, write\_file and the task's MCP apps; the run ends on the model's final reply.
- **Deliverable paths:** resolved from the instruction against the task folder. Inputs and temporary paths are never treated as deliverables.
- **Checkpoints:** copy-on-change after every tool call. A later broken write is rolled back to the last complete package.
- **Finalizer:** on exit (done, crash, cost check, deadline), restores the last complete checkpoint by code, or writes a placeholder if there is none, when time and container access allow.
- **Guards:** a $10 check on the harness's own spend estimate before each model call (priced for Flash; the last call can take a run past $10), and no new calls in the last 10 minutes.

&#91;image: Figure 1. E3a architecture\]

*Figure 1. E3a = E0's unchanged agent loop plus a delivery-insurance layer that runs in code; all task operations pass through the evaluator.*

**How we got here.** Heavier components came first. E1 added a requirements checklist with a completion gate; its pre-registered 6-task pilot gave −0.125 against E0 (p = 0.19). Exploratory variants with a reviewer, a provenance ledger and executable checks did not beat E0 in screening. On one cost-optimisation task E0 scored 0.68 and 1.00, while E1 to E3 runs scored 0.000 to 0.371. Our hypothesis, not a tested mechanism, is that in-loop process work drew the model away from optimising the design. E3a keeps E0's behaviour and adds only delivery protection. It was chosen for robustness: the pilot rule picked E0, and E3a never won a pilot.

## How we evaluated

The comparison was frozen before the first run: plan, analysis code, schedule seeds, harness commits, task revision and coding prompt. Codex reviewed every version of the plan and tools until no high-severity issue remained.

- **Holdout.** The 23 dev tasks never used in development, each run twice per arm (46 pairs) in a seeded order, one task at a time. Everything ran on gemini-3.8-flash with a Flash judge at a pinned task revision.
- **Primary analysis.** The equal-task mean of paired differences (E3a − E0); a sign-flip permutation test (B = 100,000); a Welch–Satterthwaite interval on within-task differences. A gain is confirmed only if the estimate is at least +0.02 with p < 0.05. Precision statements say which effects the interval rules out.
- **Blind defect coding.** All 92 holdout deliverable packets were coded for six observable defects (D1–D6), blind to arm and score. Each packet went to a fresh Claude agent with only the frozen prompt and the packet. Codex second-coded one packet per task. Fresh agents adjudicated disagreements before the arm key was opened, and the code table was hashed and locked before the join.
- **Losses and amendments.** A download fault in one task's environment exhausted two slots before the agent started. A credit outage then made the provider refuse calls. 22 attempts were adjudicated as quota halts by recorded decision, including slot 71: it had done model work (298 calls, $9.03), and the error that ended it is unidentified. Amendments re-ran these attempts, hence the label. The as-frozen analysis is exploratory, with no verdict: solar-witness-test-package pair 2 is lost (45 pairs), giving −0.038, p 0.33. The outage's $10 stand-in costs also tripped a recorded spending stop ($301.14 FC spend + $40 reserve > $330), which cancelled the pilot and Pro waves.

## Results

**Not confirmed** (confirmatory under a post-loss amendment). E3a − E0 = −0.038; p = 0.32. At 95% (−0.091 to +0.014), gains above +0.014 and losses beyond −0.091 are ruled out. At 90% (−0.079 to +0.002), gains above +0.002 and losses beyond −0.079 are ruled out. The p-value tests the sharp null of no effect on any run, not whether the average effect exceeds 0.02. The scope is the full E3a package against E0 on these 23 tasks, with the pinned model, judge and task revision. It does not extend to the hidden test set, other models or any single component.

**One task sets the sign.** On data-center-site-model E0 scored 1.0 on both runs and E3a 0.0 on both, though all four packages were complete and parseable. Without that task the mean is +0.005. The other 22 task differences range from −0.279 to +0.240 (9 negative, 8 positive, 5 tied).

**Pre-set sensitivities** (descriptive):

- Pair 1 only: −0.052 (p 0.35; across-task t interval −0.151 to +0.046).
- Tasks sharing an environment with a pilot task: +0.053 (8 tasks); the rest: −0.087 (15).
- Weighted to the hidden set's discipline mix: −0.002.

Four tasks carry 92% of the variance estimate, so the interval has about 4 degrees of freedom. Every run score, pair difference and leave-one-task-out estimate is in the study records.

## Efficiency

The two harnesses cost about the same: $2.58 per run for E3a against $2.68 for E0, with E3a 67 s longer per pair (Figure 2). These figures compare whole harnesses. They do not isolate the cost of the insurance layer, which runs in code rather than in model calls.

&#91;image: Figure 2. Score against cost\]

*Figure 2. Score against cost on the 23 holdout tasks (2 runs per task and arm).*

Cost per task ranges from $0.27 to $13.01. The three data-hall tasks cost $7.84 to $13.01 per run in either arm, past the $4.00 ceiling; every other E0 task stays under it. On the two routing tasks every run in both arms scored 0. E3a's spend check stopped three of these runs near $10; E0, which has no check, spent up to $14.75 on one. Stopping runs that show no progress might save that spend; we did not test it.

## Failure analysis

Coded defects were common in both arms, while delivery failures were rare (Figure 3). The codes record what is observable in a deliverable; they do not explain why a run lost points.

&#91;image: Figure 3. Failure breakdown\]

*Figure 3. Failure breakdown on all 29 dev tasks: blind codes for the 23 holdout tasks, scores for the 6 pilot tasks.*

- **A number with neither source nor working shown (D4)** appeared in 36 of 46 E0 runs and 37 of 46 E3a runs.
- **Delivery.** E0 delivered 44 complete packages and E3a 42 (out of 46 each, 2 not assessable). Among the 43 pairs observable in both arms, the counts were 43 and 42. Two E3a runs lacked a gradable deliverable: a finalizer placeholder, and a run stopped by its spend check that exported nothing gradable.
- **E3a had more process codes:** unanswered asks (D2) in 6 runs against 2; form, terms or sections not as specified (D5) in 10 against 7. It also had 7 zero scores against 4. These counts are descriptive, and coder agreement was fair to moderate (Cohen's kappa 0.22 to 0.50, lowest on D5).
- **Headlines.** Where both arms stated a determination it was usually the same; eight runs (5 E3a, 3 E0) stated none.

The 6 pilot tasks were not coded. Their submitted E3a artifact runs all delivered: wind 0.097, footing 0.306, cable sizing 0.324, permit 0.068, heat 0.379, fire 0.341.

## Cross-model

After the spending stop cancelled the planned Pro wave, we ran it as a separate descriptive wave outside the trial's freeze. It reused the frozen Pro commits, which change only the model line, and the frozen run order: both harnesses on Gemini 3.1 Pro, 6 pilot tasks, one pair each. The evaluator judged these runs with Pro by default, so we re-graded them with the Flash judge. Checks-only tasks reproduced exactly, and the Pro difference moved from −0.081 to −0.086.

| Mean over the 6 pilot tasks (Flash judge) | E0 | E3a | E3a − E0 |
| --- | --- | --- | --- |
| Gemini 3.8 Flash | 0.311 (mean of 4 earlier runs per task) | 0.253 (1 later run) | −0.059 |
| Gemini 3.1 Pro | 0.209 (1 run) | 0.123 (1 run) | −0.086 |

- **Pro scored below Flash with both harnesses:** on 5 of 6 tasks with E0, on all 6 with E3a. Public hidden-set results show Pro near 0.14, but they use other harnesses and an Opus 5.5 judge, so they are context only.
- **E3a was lower on both models.** The two differences (−0.059 and −0.086) differ by −0.027. These are single runs from different waves, with no test.
- **Flash's fixed outcomes did not recur on Pro.** Flash scored the same on footing (0.306) and permit (0.068) in every earlier run. Pro scored 0.274 on footing in both arms, and 0.341 (E0) and 0.045 (E3a) on permit.
- **Cost.** Pro runs cost $13.90 for E0 and $29.77 for E3a over 6 tasks at Pro prices. One E3a heat run took 3.7 hours. Its Flash-priced spend check stayed under $10, but the run cost $23.77 at Pro prices, so a spend check must be priced per model.

## Engineering reasoning

The harness mirrors engineering QA/QC: the designer works in E0's unchanged loop, the insurance layer acts as document control, and the trial is the independent check. It found no gain from document control on unseen work, where delivery failures were already rare and unsourced numbers common. The next lever to test is checking the engineering content itself, outside the model's loop.

## Limitations

- **Small samples.** The trial covers one model, 23 tasks, two runs each; the Pro wave covers 6 tasks with one pair each. Small effects stay unresolved.
- **One task sets the sign.** Why E3a scored 0 on data-center-site-model is unknown: by our own rule we never read grader scripts or rubrics.
- **Post-loss amendments.** Two amendments were made after the losses were known and are labelled so. Which attempts entered the panel rests partly on recorded investigator decisions.
- **Coding.** Coder agreement was fair to moderate. The adjudicator was the same model family as the first coder, and one packet exposed an arm cue.
- **Cost ledger.** AI Studio billing exceeded our token-based ledger by 13.7%, and the gap is unexplained.

## Reproducibility and disclosures

- **Artifacts.** `artifacts/` was made with `gemini/gemini-3.8-flash` through AI Studio and scored with the Flash judge in development, as the Kaggle staff clarification permits. The 23 holdout tasks come from the trial's E3a pair-1 runs. For data-hall-mep-routing-offset, pair 1 exported no gradable file, so pair 2 is used. The 6 pilot tasks come from one E3a run each (Dec 6). `kit artifacts`: 29 of 29 tasks usable, no problems, no warnings.
- **Submission.** The manifest differs from the trial harness only in `model_api`. `kit check` passed (ready to submit) through a local proxy serving `gemini-3.8-flash` from AI Studio, built from the kit's proxy configuration.
- **Records.** The plan, analysis report, code tables, adjudication log, Pro results and figure code are in the study repo.
- **AI roles.** Claude agents coded and adjudicated the defects blind; Codex second-coded 23 packets and reviewed the plan, code and text. Claude and Codex helped draft code and text. Study decisions, interpretation and the final text are the author's.
