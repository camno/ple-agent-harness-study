# E0 pilot history (input to fc.py analyze --part A --e0-history)

E0's four earlier runs (Nov 18 to 20, 2026) on each of the 6 pilot tasks, in this order per task (plan v1.21 section 6, Q3 pilot tasks; descriptive only):
1. E0/results_run1.json (minimal-20261118-215143; tasks[].score)
2. E0/results_run2.json (minimal-20261119-034112; tasks[].score)
3. E1_results/report.json raw_pairs, pair 1, field `old` (the fresh E0 run of the E1 pilot, E0 commit bdadbe6)
4. E1_results/report.json raw_pairs, pair 2, field `old`

All 24 runs are kind ok and none was dropped. Only numeric score fields were read.
