# FC residuals note (frozen with FINAL_PREREG_v1.5.md)

Points raised in the final plan review (Codex check of v1.4, Nov 30, 2026) that are not changed before the freeze, under the closure rule in section 10. Each is reported in the writeup.

| Point | Severity (Codex) | Affects primary analysis | Handling |
| --- | --- | --- | --- |
| A spend overrun found from the daily billing total may not be attributable to one attempt when several attempts lack usage records. | Medium | No | If an overrun occurs and no single attempt can be identified, the report states "attribution unknown" and lists every attempt with missing usage, with the billing totals before and after. |

Earlier accepted limits, already stated in the plan and repeated here for completeness: $500 is a planning cap, not a guarantee (section 4); E3a's known insurance-layer limitations (section 3); Part B is a between-wave comparison (section 4); defect codes are descriptive (section 7).

## Added Dec 3, 2026: amendment section 20 (Codex verifications of v1.12 and v1.13, closure rule of section 22; reworded for v1.14)
Medium findings not changed under the closure rule. None of them applies to the records on disk: all six attempts of slots 31 and 32 have a Harbor trial with both agent phases null and an `agent/` folder present and empty (`FC_ops_v2/check_reopen_v3.py`, Dec 3). Each is reported in the writeup.

| Point | Severity (Codex) | Affects primary analysis | Handling |
| --- | --- | --- | --- |
| R3. `amend-tools` checks only the retired-folder path it is given, and ties the archive only to that folder's name. A second live copy of fc 1.9 elsewhere could still be run, and it would apply fc 1.9's retry rule to the reopened slots. | Medium | Only if an old copy is run after the switch | Procedure, recorded in the lab notebook at the switch: the folder is given as an absolute path; before `amend-tools`, the operator searches the WSL home and `C:\Users\cchen\Projects` for any other `fc_run.py` with fc 1.9's SHA-256 (57b90bce…) and records the result; only `FC_tools_v1.14` is used afterwards. A relaunched fc 1.9 wrapper would not necessarily dispatch: it can read a reopened slot's three faults and write a new `exhausted` record without any event. What does show: the reopened slot then holds a `slot.json` again with only its three earlier attempts, written after its `reopen` event, and the next fc 1.14 start sets it aside again (a second `slot.superseded-<n>.json` and a second `reopen` event for the slot). Before the Part A report, the operator checks that each reopened slot has exactly one `reopen` event and one superseded record; any other finding is reported in the writeup. |
| R4. If `amend-tools` appends the amendment and the process dies before reopening, and no wrapper is started again before the Dec 30 cutoff, `close-at-cutoff` leaves the slots exhausted while `packets` asks for them to be reopened, so the Part A report is blocked. | Medium | Report availability only | The window is one locked step. Any later start of the fc 1.14 wrapper before the cutoff completes the reopening: an ordinary `reopen` event if the crash came before the rename, a `reopen` event marked reconciled if the rename had happened and only its event was lost. If the block ever occurred after the cutoff, it would be resolved by a dated amendment, reported in the writeup. |
| R5. The code treats a trial with no `agent/` folder like one with an empty folder; section 20 says "an `agent/` folder holding no file". | Medium | Only for a future attempt whose trial lacks the folder | Harbor creates `agent/` when it sets up a trial, and every Dec 2 trial has it. The writeup lists every pre-agent attempt with its evidence (Harbor record, folder present or not, files), so any attempt that relied on a missing folder is visible. |

## Added Dec 3, 2026: Codex verification of v1.14 (closure reached: no High finding affecting section 5)
| Point | Severity (Codex) | Affects primary analysis | Handling |
| --- | --- | --- | --- |
| R6. Plan section 24's opening sentence groups both Medium findings of the v1.13 verification under the residuals; one of them (identical packet ids) was fixed by fc 1.14, as the table in section 24 says. | Low | No | The table in section 24 is correct; the writeup cites the table. Plan text not changed (closure rule). |
| R7. R3's check (exactly one `reopen` event and one superseded record per reopened slot) can pass while an fc 1.9 rewrite of the slot record remains, if the only later starts were `close-at-cutoff` or a start after a recorded terminal stop (both exit before reopening). | Low | No (wording) | The check before the Part A report also confirms that each reopened slot's `slot.json` was written after its `reopen` event **and** lists at least one attempt dispatched after that event (attempt 4 or later). Any other finding is reported in the writeup. |

## Added Dec 4, 2026: amendment section 25 (quota halts)
R3 to R7 carry over unchanged, with `FC_tools_v1.15` in place of `FC_tools_v1.14` and the find in R3 excluding `FC_tools_v1.10` to `FC_tools_v1.15`. R3's and R7's checks (one `reopen` event and one superseded record per reopened slot; `slot.json` written after the event with an attempt dispatched after it) apply to the quota-reopened slots 72 to 92 as well (`FC_switch_v1.15/verify_switch.py`). Findings of the Codex verification of v1.15 that are not fixed under the closure rule are added here.

## Added Dec 4, 2026: Codex verification of v1.15 (closure rule; plan v1.16 section 26)
Codex's 4 High findings are fixed in fc 1.16. The Medium findings are not changed under the closure rule. Each is reported in the writeup.

| Point | Severity (Codex) | Affects primary analysis | Handling |
| --- | --- | --- | --- |
| R8. Slots 71 (E3a) and 72 (E0) are the two arms of data-hall-mep-routing pair 2; slot 71 ended on a model error at 04:09:48 UTC, the second slot 72 began and was refused. | Medium | Resolved (plan v1.19 section 29) | Slot 71 was decided a quota halt on Dec 4 under section 28's criterion, before the switch. Both arms of the pair rerun after the switch. The writeup reports the decision and its evidence. (Reworded for v1.19.) |
| R9. The attempt record that justifies a cost resolution is matched by slot and attempt number, not by its `freeze_sha256`. | Medium | Only through the spend gate, and only with records of another freeze in this label folder | The label folder is checked to belong to this freeze. Before `amend-tools`, `check_reopen_v7.py` (v6 for v1.16) prints, for every proposed resolution, whether its attempt record names this freeze; any mismatch stops the switch. |
| R10. A quota halt detected when the wrapper stops an attempt at the terminal cutoff is written `interrupted`; the analyzer reclassifies the attempt as a halt and rejects that status, so no report would be produced. | Medium | Report availability only | Requires an outage at the moment of the cutoff. Running `close-at-cutoff` again repairs such a slot to `halted-unresolved` (Codex verified this, Dec 4); the operator does so and logs it. (Reworded for v1.17: it said a dated amendment was needed.) |
| R11. `verify_switch.py` checked only slots with a reopen event and took `started_utc` as proof of dispatch. | Medium | No (switch verification) | `FC_switch_v1.17/verify_switch.py` (updated for v1.17) also checks: exactly one `tools_amendment` event for fc 1.17; the reopened slots equal the expected list (31, 32, 72 to 92); each reopened slot has a `dispatch` event after its `reopen` event for an attempt its `slot.json` lists. |
| R12. An E3a refusal stays scored if no attempt whose own logs show the 402 ended within 60 minutes of it (E3a's harness does not log the 402 itself). | Noted by Codex within a High finding | Superseded by plan section 28 (v1.18) | No attempt is classed automatically any more. An E3a attempt with a model error and nothing metered or imputed stops the wrapper whatever its timing, and it is decided by a recorded decision. The writeup lists every suspected refusal with its decision and evidence. (Reworded for v1.18.) |

## Added Dec 4, 2026: Codex verification of v1.16 (closure rule; plan v1.17 section 27)
The remaining High finding (quota test: timing and E0's no-work evidence) is fixed in fc 1.17. R8, R10 and R12 are reworded above. Each point below is reported in the writeup.

| Point | Severity (Codex) | Affects primary analysis | Handling |
| --- | --- | --- | --- |
| R13. `close-at-cutoff` run before the cutoff sets a quota-halted slot aside (renames its record, appends a `reopen` event) and only then refuses. | Medium | Report availability only | The runbook runs `close-at-cutoff` only after Dec 30, 23:59 ET. If it happens earlier, the next ordinary wrapper run reruns the slot (it is reopened, as intended); the operator logs it. |
| R14. `verify_switch.py` accepted a dispatch that was later aborted. | Medium | No (switch verification) | `FC_switch_v1.17/verify_switch.py` ignores dispatches with a matching `dispatch_aborted` event and requires the dispatched attempt to be finished in `slot.json`. |
| R15. After a resolution that keeps a known part of a cost, the wrapper's console still says "cost known, $0". | Low | No | The ledger is correct; the events file holds the resolved amount. |
| R16. Hashes listed in the chat for v1.16 differed from the files reviewed. | Low | No | The files on disk, as listed in plan sections 26 and 27, are authoritative; each delivery is verified by SHA-256 on the study machine. |

## Added Dec 4, 2026: Codex verification of v1.17 (closure rule; plan v1.18 section 28)
Codex's remaining High finding was on the automatic quota classifier: the 402 was dated by the evaluator's end time, and E0 can act on one model reply without leaving a trajectory. It is resolved by removing the classifier. The 21 Dec 4 attempts are decided and listed in plan section 28, and any later suspected refusal stops the wrapper until it is decided. The other points:

| Point | Severity (Codex) | Affects primary analysis | Handling |
| --- | --- | --- | --- |
| R17. The v1.17 runbook said fc 1.17 "stops by itself on a 402", but it stopped only on a classified quota halt; an uncorroborated E3a refusal could be scored while the wrapper went on. | Medium | Indirect | Resolved by section 28: the wrapper stops on any suspected refusal (a 402 in the attempt's own logs, or a model error with nothing metered or imputed) and will not start again until it is decided. The runbook says so. |
| R18. The v7 preflight's docstring said it never reads `trajectory.json` while it did (E0 turn structure). | Low | No | `check_reopen_v8.py` reads no `trajectory.json`. |
| R19. A decision under section 28 is the investigator's judgement on bookkeeping evidence. The evaluator's console may show an attempt's score before the decision is made. | Not a Codex finding (recorded with the design) | Possibly, through a decision on a future refusal | Each decision is recorded with its reason and the plan it rests on. The writeup lists every suspected refusal with its evidence and decision. The 21 Dec 4 decisions are fixed in plan section 28; they were checked on bookkeeping only, and those attempts' scores were not read for them. |

## Added Dec 4, 2026: Codex verification of v1.18 (closure rule; plan v1.19 section 29)
Codex's four High findings on the decision mechanism are fixed in fc 1.19. The Medium findings:

| Point | Severity (Codex) | Affects primary analysis | Handling |
| --- | --- | --- | --- |
| R20. Plan section 28 cited E0's "not started" as showing no graded work, although it also allowed that E0 could have acted on an unrecorded reply. | Medium | Interpretation | Section 28 is reworded in v1.19. The decision rests on the direct 402 in each E0 attempt's own logs and the outage around it. Whether any work was produced or graded before the refusal remains uncertain, and the writeup says so. |
| R21. `verify_switch.py` compared every quota decision with the Dec 4 list, so a valid later `keep` would read as a failure. | Medium | No (switch verification) | `FC_switch_v1.19/verify_switch.py` checks that the 22 Dec 4 halts (slots 71 to 92, attempt 1) are present, and lists any other decision apart, with its slot, attempt and decision. |

## Added Dec 4, 2026: Codex verification of v1.19 (closure rule; plan v1.20 section 30)
Codex's two High findings on decision integrity are fixed in fc 1.20. The Medium finding:

| Point | Severity (Codex) | Affects primary analysis | Handling |
| --- | --- | --- | --- |
| R22. Slot 71's timestamps, 298 calls and $9.03 cost match the records, and with slot 72's logged 402 they make the halt plausible. They do not identify the error that ended slot 71. | Medium | Interpretation | Plan section 29 says so. The writeup keeps the distinction: slot 71 was decided a quota halt on timing evidence, and the error that ended it is reported only as a model error. |

## Added Dec 4, 2026: Codex verification of v1.20 (closure rule; plan v1.21 section 31)
Codex's High finding (records restored from another freeze) is fixed in fc 1.21. The Medium finding:

| Point | Severity (Codex) | Affects primary analysis | Handling |
| --- | --- | --- | --- |
| R23. `verify_switch.py` accepted a Dec 4 halt logged twice, a history the packet and report checks reject. | Medium | No (switch verification; reports refuse such a history) | `FC_switch_v1.21/verify_switch.py` reports any attempt with more than one logged decision and fails on it. |

## Added Dec 4, 2026: Codex verification of v1.21 (closure reached: no High finding affecting section 5)
Codex confirmed the v1.20 High finding fixed (a replay of the partial restore: fc 1.21 rejects the foreign attempt record and still finds the refusal in `slot.json` undecided). The switch proceeds with plan v1.21 and fc 1.21 as delivered.

| Point | Severity (Codex) | Affects primary analysis | Handling |
| --- | --- | --- | --- |
| R24. If an attempt record (`a<k>.json`) is lost while `slot.json` and the trial logs remain, the scan finds the undecided refusal but `quota-decide` needs the attempt record, so the decision cannot be recorded and reporting is blocked. | Medium | Report availability only | Run folders are never edited by hand, and attempt records are written by the wrapper only. If one is lost, the operator restores it from the slot record's copy of that attempt, logs this in the lab notebook, and reports it in the writeup. |
| R25. `verify_switch.py` prints `CHECK` on a duplicated decision but exits with status 0, and its wording then says `NOT ALL PRESENT` although all 22 halts are present. | Low | No | The runbook reads the verifier's printed lines, not its exit status: the switch is verified only by `all reopened slots OK` with no `CHECK` line. |
