# NPC audit - pass 16 on the v794 baseline (2026-12-18, BUCK)

**Status: CLOSED on the repo side - TEST ONLY, 0 Studio Play frames.** No save, no publish.
`SAVE-LOCK.md` read only, never edited. Pass 16 keeps R6 only, joint C0 only, never
`Right Shoulder.Transform`, no R15, no Boofy read-only file edit and no other lane edit.
Studio Play stays owed on TahaLaptop.

Pass 16 was the next free number on newest main at claim time (passes 1-15 were closed; the
highest NPC audit pass on newest main was pass 15 close `ad3b495e`).

## What pass 16 adds beyond passes 1-15

| Round | New ground vs passes 1-15 |
|---|---|
| 1 | People.sit guards the model IsA check inside pcall |
| 2 | People.build guards the model IsA check inside pcall |
| 3 | People.rigOf guards the joint IsA check inside pcall |
| 4 | People heartbeat reads model:GetPivot inside pcall |
| 5 | TownFolk.nearestDoorway guards the door Parent read inside pcall |
| 6 | TownFolk.clearOfDoors guards the door Parent read inside pcall |
| 7 | NpcTalk.isPerson rejects a non-string model Name |
| 8 | NpcTalk.start sanitizes a corrupt MAX_LINE |
| 9 | NpcTalk.start sanitizes a corrupt SECOND_PRESS |
| 10 | NpcTalk Triggered guards the remote IsA check inside pcall |
| 11 | TalkBox.panelOpen guards the snipe frame IsA inside pcall |
| 12 | TalkBox.panelOpen guards the panel Gui IsA inside pcall |
| 13 | TalkBox.watch guards the live remote IsA inside pcall |
| 14 | Guidance.publishDaily guards a non-table daily slot |
| 15 | Guidance.seamBroke guards a non-table daily slot |
| 16 | Guidance.seamSpot guards the node IsA inside pcall |
| 17 | DeepWell.rollRank guards corrupt RANKS and RATES |
| 18 | DeepWell.beginPaidPull sanitizes a corrupt nextPullAt entry |
| 19 | DeepWell.endPaidPull sanitizes a corrupt PULL_COOLDOWN |
| 20 | DeepWell.rollOnce guards an empty or non-table GIRLS |

## Rounds

## Round 1 - People.sit guards the model IsA check inside pcall

- **Fault / gap:** People.sit called model:IsA on any truthy model, so a non-Instance model errored sit. Fix: Guard model:IsA inside pcall and return nil when the read fails or the value is not a Model.
- **Test:** `scripts/test/test_npc_pass16_round01.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `b2b00ef3`.

## Round 2 - People.build guards the model IsA check inside pcall

- **Fault / gap:** People.build called model:IsA and FindFirstChildOfClass on the creation result raw, so a malformed return errored the build. Fix: Guard model:IsA and FindFirstChildOfClass inside pcall and refuse when either fails.
- **Test:** `scripts/test/test_npc_pass16_round02.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `aba5500e`.

## Round 3 - People.rigOf guards the joint IsA check inside pcall

- **Fault / gap:** People.rigOf called joint:IsA on any truthy joint, so a malformed joint errored the rig scan. Fix: Guard joint:IsA inside pcall and keep only a Motor6D joint.
- **Test:** `scripts/test/test_npc_pass16_round03.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `aba5500e`.

## Round 4 - People heartbeat reads model:GetPivot inside pcall

- **Fault / gap:** The People heartbeat called model:GetPivot raw, so a malformed model errored the anchor fallback. Fix: Read model:GetPivot inside pcall and use only a finite pivot Position.
- **Test:** `scripts/test/test_npc_pass16_round04.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `aba5500e`.

## Round 5 - TownFolk.nearestDoorway guards the door Parent read inside pcall

- **Fault / gap:** TownFolk.nearestDoorway read d.Parent raw on every door, so a malformed entry errored the scan. Fix: Read d.Parent inside pcall and skip a door whose parent read fails or is nil.
- **Test:** `scripts/test/test_npc_pass16_round05.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `aba5500e`.

## Round 6 - TownFolk.clearOfDoors guards the door Parent read inside pcall

- **Fault / gap:** TownFolk.clearOfDoors read d.Parent raw on every door, so a malformed entry errored the clearance check. Fix: Read d.Parent inside pcall and skip a door whose parent read fails or is nil.
- **Test:** `scripts/test/test_npc_pass16_round06.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `aba5500e`.

## Round 7 - NpcTalk.isPerson rejects a non-string model Name

- **Fault / gap:** NpcTalk.isPerson passed model.Name straight to string.sub, so a non-string Name errored the person scan. Fix: Return false when model.Name is not a string before the Girl_ and inTownFolk checks.
- **Test:** `scripts/test/test_npc_pass16_round07.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `aba5500e`.

## Round 8 - NpcTalk.start sanitizes a corrupt MAX_LINE

- **Fault / gap:** NpcTalk.start left MAX_LINE raw, so a corrupt cap errored clipLine comparisons and length math. Fix: Reset a non-number, non-finite or sub-one MAX_LINE to 46 and floor it in start.
- **Test:** `scripts/test/test_npc_pass16_round08.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `aba5500e`.

## Round 9 - NpcTalk.start sanitizes a corrupt SECOND_PRESS

- **Fault / gap:** NpcTalk Triggered compared now with SECOND_PRESS raw, so a corrupt window errored the second-press test. Fix: Reset a non-number, non-finite or non-positive SECOND_PRESS to 12 in start.
- **Test:** `scripts/test/test_npc_pass16_round09.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `aba5500e`.

## Round 10 - NpcTalk Triggered guards the remote IsA check inside pcall

- **Fault / gap:** NpcTalk Triggered called remote:IsA raw, so a malformed remote errored the talk handler. Fix: Call remote:IsA inside pcall and return when the read fails or is not a RemoteEvent.
- **Test:** `scripts/test/test_npc_pass16_round10.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `aba5500e`.

## Round 11 - TalkBox.panelOpen guards the snipe frame IsA inside pcall

- **Fault / gap:** TalkBox.panelOpen called frame:IsA raw in the SnipeHud loop, so a malformed frame errored the panel check. Fix: Call frame:IsA inside pcall and accept only a GuiObject frame.
- **Test:** `scripts/test/test_npc_pass16_round11.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `aba5500e`.

## Round 12 - TalkBox.panelOpen guards the panel Gui IsA inside pcall

- **Fault / gap:** TalkBox.panelOpen called gui:IsA raw on each panel, so a malformed entry errored the panel check. Fix: Call gui:IsA inside pcall and accept only a ScreenGui panel.
- **Test:** `scripts/test/test_npc_pass16_round12.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `aba5500e`.

## Round 13 - TalkBox.watch guards the live remote IsA inside pcall

- **Fault / gap:** TalkBox.watch called live:IsA raw on the HG_Talk child, so a malformed entry errored the watch loop. Fix: Call live:IsA inside pcall and bind only a validated RemoteEvent.
- **Test:** `scripts/test/test_npc_pass16_round13.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `aba5500e`.

## Round 14 - Guidance.publishDaily guards a non-table daily slot

- **Fault / gap:** Guidance.publishDaily indexed s.daily and slot fields raw, so a corrupt daily list or slot errored the publish tick. Fix: Replace a non-table s.daily with an empty table and replace a non-table slot with a blank slot.
- **Test:** `scripts/test/test_npc_pass16_round14.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `aba5500e`.

## Round 15 - Guidance.seamBroke guards a non-table daily slot

- **Fault / gap:** Guidance.seamBroke indexed s.daily and slot fields raw, so a corrupt daily list or slot errored a seam break. Fix: Replace a non-table s.daily with an empty table and replace a non-table slot with a blank slot.
- **Test:** `scripts/test/test_npc_pass16_round15.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `aba5500e`.

## Round 16 - Guidance.seamSpot guards the node IsA inside pcall

- **Fault / gap:** Guidance.seamSpot called m:IsA raw on each BETA_Nodes child, so a malformed entry errored the target scan. Fix: Call m:IsA inside pcall and accept only a Model before reading its attributes.
- **Test:** `scripts/test/test_npc_pass16_round16.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `aba5500e`.

## Round 17 - DeepWell.rollRank guards corrupt RANKS and RATES

- **Fault / gap:** DeepWell.rollRank iterated RANKS and added RATES[rank] raw, so a corrupt table or non-number rate errored the roll. Fix: Use table guards for RANKS and RATES and treat a non-number rate as zero.
- **Test:** `scripts/test/test_npc_pass16_round17.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `aba5500e`.

## Round 18 - DeepWell.beginPaidPull sanitizes a corrupt nextPullAt entry

- **Fault / gap:** DeepWell.beginPaidPull compared now with a raw stored ready time, so a corrupt entry errored the cooldown check. Fix: Treat a non-number or non-finite ready time as zero before the comparison.
- **Test:** `scripts/test/test_npc_pass16_round18.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `aba5500e`.

## Round 19 - DeepWell.endPaidPull sanitizes a corrupt PULL_COOLDOWN

- **Fault / gap:** DeepWell.endPaidPull added PULL_COOLDOWN raw to os.clock, so a corrupt cooldown errored the ready-time store. Fix: Reset a non-number, non-finite or negative cooldown to 0.5 before storing.
- **Test:** `scripts/test/test_npc_pass16_round19.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `aba5500e`.

## Round 20 - DeepWell.rollOnce guards an empty or non-table GIRLS

- **Fault / gap:** DeepWell.rollOnce called NextInteger(1, #GIRLS) raw, so an empty or non-table GIRLS list errored every pull. Fix: Use a table guard for GIRLS, return a refused result when empty, and index the checked list.
- **Test:** `scripts/test/test_npc_pass16_round20.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `aba5500e`.

## Final check

- **Claimed number:** pass 16 was the next free number on newest main at claim time (passes 1-15 were closed; pass 15 close `ad3b495e`) and stayed pass 16 through the final push.
- **Rounds:** 20 fresh rounds; all 20 new tests failed on the pre-fix source (round 1 failed first; rounds 2-20 failed or errored on old source, 19 failures/errors) and passed after the fixes (`Ran 20 tests OK`).
- **Regression pins:** six own-lane pins updated for the guarded source shape, each with a comment naming source commit `aba5500e`: `test_npc_pass9_round02`, `test_npc_pass9_round11`, `test_npc_pass10_round06`, `test_npc_pass10_round12`, `test_npc_pass14_round07`, `test_npc_pass14_round12`. All NPC pass 1-16 tests pass (312 tests, 114 skipped in this cloud chat because no Luau binary is present).
- **Copies:** People, TownFolk, NpcTalk, DeepWell and TalkBox BETA/map copies are byte-identical. Guidance keeps its existing map-specific branches with the same pass 16 fixes in both copies. All edited files keep LF line endings.
- **Checks before push:** `python3 scripts/queue_check.py` -> `QUEUE OK`; `python3 scripts/proof_ledger.py --check` -> `PLAY FRAME: 0 rows; PC ONLY: 4 rows; TEST ONLY: 2866 rows` (includes 20 `npc pass 16` rows). Full suite `Ran 6001 tests in 117.340s FAILED (failures=16, skipped=1836)`: 2 count-mirror failures (README/progress mirror not updated because the suite is not green), 1 outside-lane stale pin caused by pass 16 source shape (`test_map_pass4_round6` expects the old `nextPullAt[player] = os.clock() + DeepWell.PULL_COOLDOWN` line; reported, not edited), and 13 outside-lane baseline failures (map pass25/26, map pass3, movement pass37, stamina, world pass3 round19 TalkBox viewport pin). 0 NPC failures. Log in `captures/npc-audit-pass16/final-check/checks.log`. No count mirror is written while the suite is not green.
- **Scope:** TEST ONLY, 0 Studio Play frames, no Studio work, no save, no publish. R6 C0 only, no `Right Shoulder.Transform`, no R15. `SAVE-LOCK.md`, `BOARD-BOOFY.md`, Boofy read-only files, parked chibis/mine interiors, pickaxe, movement and world source/tests were not edited.
- **Commit hashes:** round 1 fix `b2b00ef3`; rounds 2-20 fix `aba5500e`; proofs, pins, doc, ledger and close-out commit follow with a FROM: BUCK heading.
- **Still owed:** real Studio Play frames on TahaLaptop for the NPC talk, prompt, walker, respawn and save behaviour covered here; no Studio Play frame was taken in this pass. Outside-lane stale pins, if any appear in the full suite, are reported in the handoff and not edited.
