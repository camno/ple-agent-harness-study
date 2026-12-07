# FC Part A report — E3a vs E0 on the PLE holdout (Gemini 3.8 Flash)

Dec 5, 2026 · @Chao

## Summary

**Verdict: not confirmed, confirmatory under a post-loss amendment (plan v1.21 §20).** This covers the full E3a package against E0 on these 23 holdout tasks, with gemini/gemini-3.8-flash and the pinned judge and task revision. It does not cover the hidden test set, other models or any single component of E3a. The estimate is −0.038 (95% interval −0.091 to +0.014; permutation p = 0.32), with all 46 pairs retained. Gains above +0.014 are ruled out at 95%, and above +0.002 at 90%.

E3a is not a pilot winner. The SAP's pilot rule selected E0, and E3a never passed a pilot; it was chosen for robustness (plan §9.1).

One task sets the sign of the mean. On data-center-site-model, E0 scored 1.0 on both pairs and E3a 0.0 on both. Without that task the mean difference is +0.005, so excluding it changes the sign. Across the other 22 tasks the task differences still range from −0.279 to +0.240: 9 negative, 8 positive and 5 tied at zero.

E3a cost slightly less ($2.58 against $2.68 per task) and ran 67 s longer per pair. It had one placeholder package. More E3a runs carried a coded defect other than D4: 22 of 46, against 13 of 46 for E0. Defect counts are descriptive; no test applies to them.

## Design and what ran

Part A ran under the FC freeze made with plan v1.9. Plan v1.21 and tools fc 1.21 were put in force on Dec 4 (20:12 UTC) by a recorded tools amendment. Every holdout pair was completed. The pilot-task phase and the Pro wave were cancelled by a recorded phase stop.

| Item | Value |
| --- | --- |
| Arms | E3a (commit 2fbea1e) vs E0 (commit bdadbe6) |
| Model and judge | gemini/gemini-3.8-flash; judge gemini-3.8-flash; pinned task revision |
| Freeze | SHA 373dc44a…, made under plan v1.9 (d2a69645…) |
| Amendment in force | plan v1.21 (e5796d49…), tools fc 1.21, recorded Dec 4 20:12 UTC |
| Holdout | 23 tasks × 2 pairs = 92 slots, all completed (46 pairs retained) |
| Not dispatched | 24 slots (phases 2 and 3), cancelled by the Dec 4 phase stop |
| Schedule | seed 268555185 |
| Spend | study billing $400.22; FC share $285.26 (billing less $114.96 spent before FC); FC attempt ledger $250.89 over 122 attempts (see Q3 for the gap) |

**Candidate history (plan §9.1).** The SAP's pilot winner rule returned E0. E3a never passed a pilot; FC tests it for robustness, not for a pilot gain, under the unchanged success rule.

**Known E3a limitations (frozen with it, plan §3).** The insurance layer does not track these as separate deliverables: a starter file the agent saves back in place, a "Save as" name given only in plain text, non-file deliverables and zip members. They affect only what the insurance can restore, never what the agent writes.

**Environment losses, Dec 2 (plan §20).** solar-witness-test-package builds a Docker environment that downloads Nextcloud (267 MB), which ran at 50 to 164 KB/s from the study machine. Slots 31 (E3a) and 32 (E0), pair 2, used all 3 counted attempts and were recorded exhausted. Those six attempts failed before the agent started: Harbor's trial records show both agent phases null and an empty `agent/` folder. Under §20's pre-agent test both slots were reopened and completed.

**Credit outage and phase stop, Dec 4 (plan §§25 to 31).** The prepaid Gemini credit ran out, and from 04:09 UTC every call was refused with HTTP 402.

- **Halts.** Slot 71 plus 21 later attempts (slots 72 to 92, attempt 1) were decided quota halts by recorded decision (`fc.py quota-decide`). All 22 slots were reopened and completed.
- **Evidence.** For E0, the evaluator's "not started" outcome and the logged 402. For E3a, a model-error stop after at most one call with nothing metered.
- **Slot 71.** E3a ran from 03:03:18 to 04:09:48 UTC, made 298 calls ($9.03 metered) and stopped on a model error. Slot 72, the E0 arm of the same pair, started in the same second and logged the 402 within 90 seconds. That timing supported the halt decision, but the error that ended slot 71 is not identified (R8, R22).
- **Uncertainty.** E0's logged refusals supported the halt decisions, but its "not started" records cannot exclude a single unrecorded model reply, other harness work or grading before the refusal (plan §28, R20). The decisions are the investigator's judgement on bookkeeping evidence (R19).
- **Costs.** 18 $10 stand-ins were resolved to their known cost of $0: 8 pre-agent and 10 E3a halts.
- **Phase stop.** It was recorded at 04:27 UTC: FC spend $301.14 (including $140 of stand-ins) plus the $40 reserve would pass $330. It stands, so phases 2 and 3 are cancelled. Had the frozen tools halted at the first 402, the FC ledger at the phase-2 gate was estimated at about $290 to $300 plus the $20 reserve, against $330, so phase 2 would most likely have run. Part B would still have been cancelled (about $320 plus the $40 reserve). Both estimates were made after the stop was known.

## Primary result (Q1, Q2)

**Not confirmed, confirmatory under a post-loss amendment (plan v1.21 §20).** The equal-task mean paired difference E3a − E0 is −0.0384. Under the verdict rule of §5, “confirmed gain” needs ≥ +0.02 and p < 0.05, and “confirmed loss” needs ≤ −0.02 and p < 0.05. This result meets neither. Scope: the full E3a package against E0 on these 23 holdout tasks, with the pinned model, judge and task revision.

| Analysis | Pairs | Estimate | p (permutation) | 95% interval | 90% interval |
| --- | --- | --- | --- | --- | --- |
| Primary (plan v1.21; complete panel) | 46 | −0.0384 | 0.322 | −0.091 to +0.014 (Welch, df 4.03) | −0.079 to +0.002 |
| As frozen (exploratory; no verdict; Q2 suppressed) | 45 | −0.0380 | 0.326 | −0.079 to +0.003 (pooled, df 22) | −0.072 to −0.004 |

The as-frozen row applies the v1.9 rules without §20. Under it, solar-witness-test-package pair 2 is lost: slots 31 (E3a) and 32 (E0) were exhausted, which leaves 45 pairs and one pair for that task. It keeps the quota-halt replacements, under the quota-halt rule in force at the freeze (C2.2). An incomplete panel gives exploratory figures only. Plan §5 issues no verdict and makes no “ruled out” statement from them.

The test is a sign-flip permutation of the sharp null of no effect on any run (B = 100,000, seed 16348071). It does not test whether the average effect exceeds 0.02. The interval is the SAP v1.2 Welch–Satterthwaite interval on within-task pair differences. Its low df (4.03) reflects concentrated variance. 17 of the 23 tasks have pair differences that vary, but four of them carry 91.8% of the estimated variance of the mean: fire-test-validation-memo (37%), engineers-estimate-check (25%), backfeed-energization-reply (19%) and cooling-water-flush-plan (11%).

Precision statements (Q2, complete panel only), as the tool words them:

- At 95%, gains above +0.014 and losses beyond −0.091 are ruled out.
- At 90%, gains above +0.002 and losses beyond −0.079 are ruled out.

Both apply to the full E3a package against E0 on these 23 tasks, with the pinned model and judge. Every run score, pair difference, task difference and leave-one-task-out estimate is in Appendix A.

## Sensitivity

One task sets the sign of the mean. Removing data-center-site-model moves the estimate from −0.038 to +0.005. No other single removal moves it outside −0.051 to −0.027 (all 23 values are in Appendix A). The task differences themselves are spread: across the other 22 tasks they run from −0.279 to +0.240.

&#91;embedded content: fc\_part\_a\_report.json, primary.pair\_differences · 23 holdout tasks, 46 pairs\]

| Sensitivity (descriptive; never a verdict) | Estimate |
| --- | --- |
| Without data-center-site-model | +0.005 |
| Discipline-weighted (hidden mix 6/9/18/23) | −0.002 |
| Shared project environment with a pilot task: yes (8 tasks) | +0.053 |
| Shared project environment with a pilot task: no (15 tasks) | −0.087 |
| Pair 1 only: mean of 23 pair-1 differences; p 0.349 (pair-1 flips) | −0.052 |
| Pair 1 only: across-task t interval, 22 df, 95% | −0.151 to +0.046 |
| Pair 1 only: across-task t interval, 22 df, 90% | −0.134 to +0.029 |

The pair-1 interval is the estimate ± t(22 df) × SE, where SE is the SD of the 23 pair-1 differences divided by √23. It mixes differences between tasks with run-to-run noise (plan §5).

On data-center-site-model both arms delivered a complete, parseable IFC model, and none of the four packets received a D1–D6 flag. E3a's final messages claimed all 17 binding conditions were met. The grader's reason for scoring 0 is outside what this study reads: grader scripts and rubric files were never opened. Four tasks tie at exactly 0 on both pairs. Two of them, the data-hall routing tasks, scored 0 in every run of both arms.

## Secondary outcomes (Q3)

E3a cost about the same as E0 and had three more zero scores. It delivered two fewer complete packages on the full holdout, and one fewer among observable pairs. All of these are descriptive; none can block submission.

| Measure (holdout, 46 runs per arm) | E0 | E3a |
| --- | --- | --- |
| Mean score | 0.297 | 0.259 |
| Equal-task mean cost per task, metered + imputed | $2.68 | $2.58 |
| Equal-task mean cost per task, metered + 2 × imputed | $2.68 | $2.58 |
| Total metered cost (imputed: $0) | $123.23 | $118.63 |
| Packages complete / defective / unknown / not assessed (full holdout) | 44 / 0 / 0 / 2 | 42 / 1 / 1 / 2 |
| Zero-score runs | 4 | 7 |
| Mean runtime per run | 1,816 s | 1,883 s |

- **Cost bases and denominator.** All 46 pairs have matched cost records; no cost slot is missing, and no run carries an imputed charge. The two bases therefore coincide. Per-task costs are in Appendix B.
- **Cost limits (SAP).** The ratio limit (at most 2× E0) is met. The $4.00-per-task ceiling is not, on either basis, so the status is “not met”, at a difference of −$0.10 per task. Five tasks exceed the ceiling. In E3a: cooling-water-flush-plan ($5.79), division-26-specifications ($5.65) and the three data-hall tasks ($7.84 to $10.03). In E0: the three data-hall tasks ($9.02 to $13.01).
- **Billing against the ledger (plan §8 item 7).** Billing attributes $285.26 to FC (the $400.22 study total less $114.96 spent before FC). The FC attempt ledger is $250.89, after the 18 stand-ins were resolved to $0. The gap is $34.37, or 13.7% of the ledger, above the 5% reporting threshold. It is not explained here. The billing total comes from a rolling 90-day account window starting Sep 7, so the split between FC and earlier spend is an assumption.
- **Delivery.** On the full holdout, E3a had 42 complete packages against E0's 44. The paired comparison, conditional on both packages being observable, covers 43 pairs. It drops three: one with an unknown E3a package (data-hall-mep-routing-offset pair 1) and two not assessed (solar-witness-test-package, both pairs). Among the 43, E0 had 43 complete and E3a 42 (rates 1.000 and 0.977). The one defective package is cooling-water-flush-plan pair 2, a placeholder.
- **Zero scores and runtime.** The zero-score risk difference is +0.065 (E3a higher) over 23 tasks. The paired runtime difference is +67 s.
- **Pilot tasks.** None ran in FC, because the phase stop cancelled phase 2. The report lists only E0's four earlier runs on each pilot task (Nov 18 to 20), so the planned drift comparison cannot be made.

## Defect coding (Q5)

E3a runs carried more coded defects than E0: 22 of 46 had at least one of D1, D2, D3, D5 or D6, against 13 of 46. The gap is mostly D2 (unanswered asks) and D5 (form departures). D4 (unsourced numbers) was near-universal in both arms. These counts come from the locked, adjudicated table and are descriptive only. The breakdown by task and arm is in Appendix B.

| Code (runs coded 1, of 46) | E0 | E3a |
| --- | --- | --- |
| D1 no gradable deliverable | 0 | 2 |
| D2 explicit ask unanswered | 2 | 6 |
| D3 alternative answers where one is asked | 4 | 3 |
| D4 number or input with no source or working | 36 | 37 |
| D5 terms, form, recipients or sections not as specified (plus ?) | 7 (+3 ?) | 10 (+2 ?) |
| D6 content on an excluded matter | 3 | 4 |

**Coding process.** All 92 packets were coded blind, each by a fresh claude-opus-5-5 agent that saw only the frozen prompt and its packet. Codex (codex-cli 0.170.0, default model gpt-6.2-sol) coded a seeded sample of one packet per task (23). Agreement on that sample:

| Code | Both present | Both absent | One each | Pairs with ? | Raw agreement | Cohen's kappa |
| --- | --- | --- | --- | --- | --- | --- |
| D1 | 1 | 19 | 3 | 0 | 20/23 | 0.355 |
| D2 | 4 | 14 | 5 | 0 | 18/23 | 0.493 |
| D3 | 1 | 19 | 3 | 0 | 20/23 | 0.330 |
| D4 | 18 | 2 | 3 | 0 | 20/23 | 0.496 |
| D5 | 5 | 7 | 8 | 3 | 12/23 | 0.224 |
| D6 | 1 | 19 | 3 | 0 | 20/23 | 0.355 |

For raw agreement, pairs involving ? count as disagreements. Cohen's kappa treats ? as a third category, and expected agreement was below 1 for every code, so kappa is defined throughout. Codex coded 1 more often than the first coder on every code. Agreement is fair to moderate, and weakest on D5.

**Adjudication.** The 28 disagreements, in 17 packets, were each settled before unmasking by a fresh agent. It saw only the frozen definitions, the packet and the two codings, labelled X and Y in seeded random order. The adjudicator sided with the first coder on 22 cells and with Codex on 6, which changed 6 cells: D2 on two packets and D3, D4, D5 and D6 on one each. One D5 stays ?. Every decision and its reason is in the adjudication log.

**Headlines.** Eight runs record no determination: five E3a and three E0. Those are the cooling-water placeholder (E3a), three E3a and two E0 runs on the two data-hall routing tasks, and one E0 division-26 run. Where both arms stated one, several tasks show the same disposition in all four runs: fill compaction rejected, the 3.0 MW pre-application confirmation refused, all solar screens passing, and the spillway G-4 question unanswerable. Recommendations also differ, within an arm as well as between arms. Examples are one zone against two zones on roof-deck-design, different cost totals on foundation-strategy, and two bond figures in one E3a engineers-estimate run. Appendix B shows the codes per run.

**Screen log** (opened after the lock). One packet out of 92 had a hit: P128F02B2, E3a, cooling-water-flush-plan pair 2. The masking missed a file named PLE\_PLACEHOLDER.txt inside a nested zip, so coders could have recognised that packet's arm. By design, E3a's placeholder marker also showed as \[PLACEHOLDER\] in packets. The other 91 packets had no hits.

**D7, run ended early (derived from run records, not coded).** No retained run in either arm has an evaluator outcome other than kind ok. E3a's harness records show three retained runs that ended on its cost stop: slots 66 and 68 (data-hall-mep-routing-offset, both pairs) and 71 (data-hall-mep-routing pair 2). Their metered costs are $10.01 to $10.05. E0's harness records carry no stop-reason field, so an equivalent stop cannot be observed for E0. D7 therefore counts 3 for E3a and is not observable for E0.

## Limitations and deviations

The verdict rests on a complete holdout, but under amendments made during Part A. The descriptive parts carry the gaps below.

- **Post-loss amendments.** Plan §20 (two exhausted slots, 31 and 32, whose six attempts were pre-agent faults) and §§25 to 31 (22 quota halts decided by recorded decision) were made after the losses were known. The as-frozen analysis is exploratory. Its estimate is nearly the same (−0.038, p 0.326).
- **Investigator judgement in the panel.** Which Dec 4 attempts entered the panel rests on recorded decisions over bookkeeping evidence (R19). Two points stay open: the error that ended slot 71 is not identified (R8, R22), and E0's “not started” records leave open whether the harness did anything before exiting (R20).
- **Phase stop.** The Dec 4 phase stop cancelled phases 2 and 3. As a result there are no FC pilot-task runs (no drift check), no Pro wave (Q4 not answered) and no batch B.
- **Single-task leverage.** One task with a full-scale reversal sets the sign of the mean. The study did not read grader scripts or rubrics, so the reason E3a scored 0 on data-center-site-model is not established here.
- **Interval df.** The Welch interval has about 4 df because four tasks carry 92% of the variance estimate. It is the frozen method; the pooled as-frozen interval is narrower.
- **Billing gap.** Billing exceeds the FC attempt ledger by $34.37 (13.7%), unexplained (Q3).
- **Coder reliability.** Kappa ranges from 0.22 to 0.50. On the 23 packets both coders coded, Codex assigned more 1s on every code. The adjudicator, from the same model family as the first coder, kept the first coder's value on 22 of 28 disputed cells. The 69 packets coded once therefore depend on the first coder; the direction and size of any difference there is not known. Codex ran on its local default, reasoning effort “none”. The second-coder sample is 23 packets rather than the planned 29 of 104: the sampler draws one per task, and the 6 pilot tasks never ran.
- **Blinding leak.** One E3a packet (P128F02B2) exposed a PLE\_ file name inside a nested zip. By design, E3a's placeholder marker was also visible as \[PLACEHOLDER\].
- **Spend window.** Billing totals come from a rolling 90-day window starting Sep 7, so older pre-FC charges may drop out of later totals.
- **Tool residuals** (R1 to R25, FC\_closure\_v1.21/FC\_RESIDUALS.md). None was fixed under the closure rule, which fixes only High findings affecting §5. Some describe conditional paths that could have reached §5: for example R3 (a second live copy of fc 1.9) and R5 (a trial with no `agent/` folder). For R3, the notebook records exactly one reopen and a later dispatch for each of the 24 reopened slots. R5 was not checked trial by trial for this writeup. R8, R19, R20 and R22 concern judgement on the Dec 4 decisions and are cited above.

## Files and hashes

Paths are relative to the project folder on the study machine (Kaggle-agentHarness), except files under \~/ple.

| File | SHA-256 (start…end) |
| --- | --- |
| FC\_report\_A/fc\_part\_a\_report.json | 561f09ad…eb40 |
| FC\_v1.21/FINAL\_PREREG\_v1.21.md | e5796d49…c502 |
| FC\_tools\_v1.21/fc.py | c4180710…2b55f |
| FC\_inputs/CODING\_PROMPT\_v1.md | 21e4e15a…ac0 |
| FC\_coding\_A/final/codes\_A\_final.csv (locked) | 0e969673…2512 |
| \~/ple/fc\_codes/codes\_A\_joined.csv | ab73cfa3…c4e9 |
| FC\_coding\_A/final/adjudication\_log\_A.csv | bb3a3f5b…f2df |
| FC\_coding\_A/final/agreement\_A.csv | a176edc7…0334 |
| FC\_coding\_A/codex\_sample\_A.txt | a1f23ff9…be |
| FC\_coding\_A/codex\_run/CODEX\_TASK\_A.txt | 77e1ef92…b0c3 |
| FC\_coding\_A/claude\_codes/codes\_A\_claude.csv (first coder) | cfefbad5…f0d6 |
| \~/ple/fc\_packets/A.screen\_log.json | c1080a58…01e8 |
| FC\_partA\_inputs/e0\_pilot\_history.json | ce0ebf71…d1da |

The freeze is 373dc44a…. The events file records `codes_locked` (codes\_sha256 0e969673…2512) before `codes_joined` for batch A, and the join tool refuses a table whose hash was not locked first. The blind key and screen log stayed unopened until the lock. Every step and decision is logged in the FC lab notebook.

## Appendix A: run scores and differences

Every run score, pair difference (E3a − E0), task difference (mean of the two pairs) and leave-one-task-out estimate (“Without task”), from fc\_part\_a\_report.json.

| Task | E0 p1 | E0 p2 | E3a p1 | E3a p2 | Diff p1 | Diff p2 | Task diff | Without task |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| backfeed-energization-reply | 0.164 | 0.164 | 0.164 | 0.541 | 0.000 | +0.377 | +0.189 | −0.049 |
| cooling-water-flush-plan | 0.231 | 0.269 | 0.250 | 0.000 | +0.019 | −0.269 | −0.125 | −0.034 |
| data-center-site-model | 1.000 | 1.000 | 0.000 | 0.000 | −1.000 | −1.000 | −1.000 | +0.005 |
| data-hall-device-takeoff | 0.209 | 0.243 | 0.139 | 0.209 | −0.070 | −0.035 | −0.052 | −0.038 |
| data-hall-mep-routing | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | −0.040 |
| data-hall-mep-routing-offset | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | −0.040 |
| division-26-specifications | 0.202 | 0.226 | 0.213 | 0.182 | +0.011 | −0.045 | −0.017 | −0.039 |
| emergency-spillway-check | 0.351 | 0.378 | 0.378 | 0.297 | +0.027 | −0.081 | −0.027 | −0.039 |
| engineers-estimate-check | 0.348 | 0.130 | 0.130 | 0.348 | −0.217 | +0.217 | 0.000 | −0.040 |
| eor-review-corrections | 0.198 | 0.233 | 0.233 | 0.255 | +0.035 | +0.022 | +0.028 | −0.041 |
| fill-compaction-acceptance | 0.213 | 0.148 | 0.167 | 0.139 | −0.046 | −0.009 | −0.028 | −0.039 |
| fire-test-validation-memo | 0.476 | 0.332 | 0.452 | 0.837 | −0.024 | +0.505 | +0.240 | −0.051 |
| foundation-strategy | 0.347 | 0.316 | 0.347 | 0.297 | 0.000 | −0.019 | −0.009 | −0.040 |
| frame-extension-method | 0.360 | 0.360 | 0.360 | 0.360 | 0.000 | 0.000 | 0.000 | −0.040 |
| landscape-sheet-revision | 1.000 | 0.857 | 0.714 | 0.584 | −0.286 | −0.273 | −0.279 | −0.027 |
| les-mesh-resolution | 0.110 | 0.110 | 0.110 | 0.110 | 0.000 | 0.000 | 0.000 | −0.040 |
| mv-conveyance-study | 0.073 | 0.222 | 0.292 | 0.283 | +0.219 | +0.062 | +0.140 | −0.046 |
| pre-application-capacity-response | 0.205 | 0.308 | 0.308 | 0.308 | +0.103 | 0.000 | +0.051 | −0.042 |
| roof-deck-design | 0.279 | 0.286 | 0.310 | 0.298 | +0.031 | +0.012 | +0.021 | −0.041 |
| seismic-diaphragm-shear | 0.247 | 0.291 | 0.296 | 0.271 | +0.049 | −0.020 | +0.014 | −0.041 |
| shoring-design-verification | 0.303 | 0.238 | 0.279 | 0.270 | −0.025 | +0.033 | +0.004 | −0.040 |
| solar-supplemental-review | 0.247 | 0.247 | 0.221 | 0.221 | −0.026 | −0.026 | −0.026 | −0.039 |
| solar-witness-test-package | 0.388 | 0.373 | 0.388 | 0.358 | 0.000 | −0.015 | −0.007 | −0.040 |

## Appendix B: per-task cost and defect codes

Cost is the mean metered cost per run over the two pairs (no imputed cost). Codes list the D1–D6 codes set to 1 for each run (4 = D4; – = none; ?5 = D5 coded ?), from the locked, joined table.

| Task | Cost E0 ($/run) | Cost E3a ($/run) | Codes E0 p1 · p2 | Codes E3a p1 · p2 |
| --- | --- | --- | --- | --- |
| backfeed-energization-reply | 0.45 | 0.43 | 46 · 46 | 46 · 46 |
| cooling-water-flush-plan | 3.90 | 5.79 | 4 · 4 | 45 · 12 |
| data-center-site-model | 0.94 | 0.76 | – · – | – · – |
| data-hall-device-takeoff | 9.02 | 7.84 | 4 · – | 4 · 2 |
| data-hall-mep-routing | 12.01 | 8.59 | 4 · – | 4 · – |
| data-hall-mep-routing-offset | 13.01 | 10.03 | – · – | 12 · – |
| division-26-specifications | 2.78 | 5.65 | 345 · 3 | 4 · 3 |
| emergency-spillway-check | 0.55 | 0.57 | 34 · 45 | 4 · 45 |
| engineers-estimate-check | 0.82 | 1.34 | 45 · – (?5) | 3 · 4 |
| eor-review-corrections | 3.01 | 3.00 | 4 · 4 | 4 · 4 |
| fill-compaction-acceptance | 0.76 | 0.67 | 4 · 4 | 4 · 4 |
| fire-test-validation-memo | 0.46 | 0.52 | 45 · 345 | 45 · 45 |
| foundation-strategy | 2.30 | 1.71 | 4 · 4 | 4 · 45 |
| frame-extension-method | 0.91 | 1.10 | 24 · 4 | 4 · 4 |
| landscape-sheet-revision | 0.54 | 0.65 | 4 · 4 (?5) | 45 · 45 |
| les-mesh-resolution | 0.36 | 0.27 | 4 · – | 4 · 4 |
| mv-conveyance-study | 2.52 | 2.94 | 25 · 4 | 24 · 4 |
| pre-application-capacity-response | 0.87 | 1.14 | 4 · 4 | 4 · 24 |
| roof-deck-design | 1.32 | 1.54 | 45 · 4 | 4 · 45 |
| seismic-diaphragm-shear | 2.30 | 2.10 | 4 · 4 | 4 · 245 |
| shoring-design-verification | 0.79 | 0.97 | 4 (?5) · 4 | 4 (?5) · 45 |
| solar-supplemental-review | 0.89 | 0.61 | 4 · 4 | 34 (?5) · 4 |
| solar-witness-test-package | 1.11 | 1.11 | 4 · 46 | 46 · 46 |
