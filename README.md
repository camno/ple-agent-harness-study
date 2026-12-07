# PLE agent harness: study records

Supporting records for the Kaggle entry **camno/ple-agent-harness @ e201702eedc0b51dc7309f5f7b3009b13853f036** (Gemini 3.8 Flash, harness E3a). The writeup states the findings. This repository holds the full numbers behind them, the frozen plan, and the code that drew the figures.

## Main result
A pre-registered trial on the 23 dev tasks held out from development compared E3a with E0, two runs each. The result is **not confirmed** (confirmatory under a post-loss amendment, plan v1.21 section 20): E3a minus E0 is -0.038 (95% interval -0.091 to +0.014; p = 0.32). It covers the full E3a package against E0 with the pinned model, judge and task revision.

## Contents
| Folder | What it holds |
| --- | --- |
| `plan/` | Final plan v1.21 (`FINAL_PREREG_v1.21.md`) and the residuals note (`FC_RESIDUALS.md`); the plan builds on `SAP_v1.2.md`, `E1_PREREG_v1.4.md` and `E1_CLARIFICATIONS.md` |
| `partA/` | `fc_part_a_report.json` (output of the frozen analysis tools: every run score, pair and task difference, leave-one-task-out estimates, sensitivities, cost, delivery, spend) and `PART_A_REPORT.md` (the reviewed write-up of it) |
| `coding/` | Defect coding: the frozen prompt `CODING_PROMPT_v1.md`; first-coder codes `codes_A_claude.csv`; second-coder (Codex) rows; agreement `agreement_A.csv`; blind adjudication `adjudication_log_A.csv`, `adj_label_map_A.json` and inputs/decisions; final locked table `codes_A_final.csv` (SHA-256 0e969673...2512); joined to arms `codes_A_joined.csv`; screen log `A.screen_log.json` |
| `artifacts_run/` | `results.json` of the E3a run on the 6 pilot tasks (Dec 6, outside the trial) and `e0_pilot_history.json` (E0's four earlier runs on those tasks) |
| `pro/` | Descriptive Gemini 3.1 Pro wave: `pro_runs.py` (runner and protocol) and `pro_runs_cap550.py` (the copy actually run: identical except line 28, a $550 spending cap set before the first run), `pro_ledger.json` (12 runs as judged by Pro), `regrade_pro_flash_judge.sh` and `results_*-pro.json` (the same deliverables re-graded with the Flash judge) |
| `figures/` | The three writeup figures and the code that drew them. From a checkout: `python3 figures/src/fig2.py`, `python3 figures/src/fig3.py` (matplotlib) and `dot -Tpng figures/src/arch.dot -o figures/fig1_architecture.png` (graphviz) |

## Notes
- Only numeric verifier fields were used. No grader script or rubric was read during the study.
- Costs are token-based estimates at list prices. AI Studio billing exceeded the trial ledger by 13.7%; the gap is unexplained.
- Result metadata keeps the analysis machine's absolute paths as recorded.
- The decision log (lab notebook) is summarised in the plan's amendment sections and in `PART_A_REPORT.md`.
