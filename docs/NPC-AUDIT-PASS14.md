# NPC audit - pass 14 on the v794 baseline (2026-12-18, BUCK)

**Status: CLOSED on the repo side - TEST ONLY, 0 Studio Play frames.** No save, no publish.
`SAVE-LOCK.md` read only, never edited. Pass 14 keeps R6 only, joint C0 only, never
`Right Shoulder.Transform`, no R15, no Boofy read-only file edit and no other lane edit.
Studio Play stays owed on TahaLaptop.

Pass 14 was the next free number on newest main at claim time (passes 1-13 were closed; the
highest NPC audit pass on newest main was pass 13 close `4bf2bfa2`).

## What pass 14 adds beyond passes 1-13

| Round | New ground vs passes 1-13 |
|---|---|
| 1 | People.place reads floorCF.LookVector inside pcall |
| 2 | People.rigOf reads joint.C0 inside pcall before storing a base |
| 3 | People.animateWalk reads root AssemblyLinearVelocity inside pcall on a BasePart |
| 4 | People heartbeat sanitizes a corrupt pause timer |
| 5 | People.place reads root.Position inside pcall for the floor offset |
| 6 | TownFolk.clearAt guards part:IsA inside pcall |
| 7 | TownFolk.nearestDoorway reads door Position inside pcall |
| 8 | TownFolk.start reads cfg.look only when it is a table |
| 9 | NpcTalk.isPerson rejects a non-Instance model before IsA |
| 10 | NpcTalk.linesFor only chooses a table role line list |
| 11 | NpcTalk.start sanitizes a corrupt prompt range |
| 12 | TalkBox.panelOpen reads AbsoluteSize.Y through a finite helper |
| 13 | TalkBox.bindRemote wraps the OnClientEvent connect in pcall |
| 14 | TalkBox.humanoid guards the character lookup with pcall |
| 15 | Guidance.restore clamps a negative saved lastDust to 0 |
| 16 | Guidance.sweepCheck reads entry.model only on a table entry |
| 17 | Guidance.tick rejects a non-Instance player Character |
| 18 | DeepWell.push sanitizes a corrupt lastDust |
| 19 | DeepWell.addDust guards a non-table profile collection |
| 20 | Guidance.snapshot replaces a corrupt non-table daily slot |

## Rounds

## Round 1 - People.place reads floorCF.LookVector inside pcall

- **Fault / gap:** People.place read floorCF.LookVector raw after only a pcall on Position, so a malformed home CFrame with no LookVector errored placement. Fix: Read floorCF.LookVector inside pcall and treat a failed read as no look vector before the fallback.
- **Test:** `scripts/test/test_npc_pass14_round01.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `3ae240b2`.

## Round 2 - People.rigOf reads joint.C0 inside pcall

- **Fault / gap:** People.rigOf stored joint.C0 raw on a Motor6D, so a joint whose C0 read failed errored every idle or walk pose. Fix: Read joint.C0 inside pcall and store the joint only when the base reads cleanly and is not nil.
- **Test:** `scripts/test/test_npc_pass14_round02.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `44d9d566`.

## Round 3 - People.animateWalk reads root velocity inside pcall

- **Fault / gap:** People.animateWalk read entry.root.AssemblyLinearVelocity raw, so a malformed or non-BasePart root errored the walk gait. Fix: Check entry.root is a BasePart and read AssemblyLinearVelocity inside pcall before using its magnitude.
- **Test:** `scripts/test/test_npc_pass14_round03.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `44d9d566`.

## Round 4 - People heartbeat sanitizes a corrupt pause timer

- **Fault / gap:** The People heartbeat compared and subtracted entry.pause raw, so a non-number pause value errored the heartbeat. Fix: Reset a non-number, NaN or infinite entry.pause to 0 before the pause logic.
- **Test:** `scripts/test/test_npc_pass14_round04.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `44d9d566`.

## Round 5 - People.place reads root.Position inside pcall

- **Fault / gap:** People.place read root.Position.Y raw for the floor offset after only checking the root class. Fix: Read root.Position inside pcall and use its Y only when the read succeeds and is finite.
- **Test:** `scripts/test/test_npc_pass14_round05.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `44d9d566`.

## Round 6 - TownFolk.clearAt guards part:IsA inside pcall

- **Fault / gap:** TownFolk.clearAt called part:IsA on any overlap entry, so a non-Instance entry errored the clearance check. Fix: Call part:IsA inside pcall and skip an entry that fails or is not a BasePart.
- **Test:** `scripts/test/test_npc_pass14_round06.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `44d9d566`.

## Round 7 - TownFolk.nearestDoorway reads door Position inside pcall

- **Fault / gap:** TownFolk.nearestDoorway read d.Position raw in the loop, so a door whose Position read failed errored the doorway report. Fix: Read d.Position inside pcall and accept only a successful finite position.
- **Test:** `scripts/test/test_npc_pass14_round07.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `44d9d566`.

## Round 8 - TownFolk.start reads cfg.look only when it is a table

- **Fault / gap:** TownFolk.start indexed cfg.look.X and cfg.look.Z raw, so a truthy non-table look value errored start. Fix: Use a safeLook that is set only when cfg.look is a table before reading X and Z.
- **Test:** `scripts/test/test_npc_pass14_round08.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `44d9d566`.

## Round 9 - NpcTalk.isPerson rejects a non-Instance model before IsA

- **Fault / gap:** NpcTalk.isPerson called model:IsA on any truthy model, so a non-Instance value errored the person test. Fix: Call model:IsA inside pcall and return false when the call fails or the model is not a Model.
- **Test:** `scripts/test/test_npc_pass14_round09.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `44d9d566`.

## Round 10 - NpcTalk.linesFor only chooses a table role line list

- **Fault / gap:** NpcTalk.linesFor accepted any truthy NpcTalk.LINES role value, so a non-table role entry errored the clip loop. Fix: Choose the role lines only when type(lines) == "table".
- **Test:** `scripts/test/test_npc_pass14_round10.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `44d9d566`.

## Round 11 - NpcTalk.start sanitizes a corrupt prompt range

- **Fault / gap:** NpcTalk.start copied NpcTalk.REACH straight to MaxActivationDistance, so a corrupt range wrote a non-finite prompt distance. Fix: Reset a non-number, non-finite or non-positive NpcTalk.REACH to 10 before wiring prompts.
- **Test:** `scripts/test/test_npc_pass14_round11.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `44d9d566`.

## Round 12 - TalkBox.panelOpen reads AbsoluteSize.Y through a finite helper

- **Fault / gap:** TalkBox.panelOpen compared frame.AbsoluteSize.Y raw, so a malformed GUI size errored the panel check. Fix: Add tallEnough(gui) that reads gui.AbsoluteSize.Y inside pcall and requires a finite value over 200.
- **Test:** `scripts/test/test_npc_pass14_round12.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `44d9d566`.

## Round 13 - TalkBox.bindRemote wraps the OnClientEvent connect in pcall

- **Fault / gap:** TalkBox.bindRemote called event.OnClientEvent:Connect raw, so a bad signal errored the remote bind. Fix: Wrap the Connect call in pcall and store boundConnection only when the connect succeeds.
- **Test:** `scripts/test/test_npc_pass14_round13.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `44d9d566`.

## Round 14 - TalkBox.humanoid guards the character lookup with pcall

- **Fault / gap:** TalkBox.humanoid called character:FindFirstChildOfClass on any truthy player.Character, so a malformed value errored the talk box. Fix: Return nil for a missing character and call FindFirstChildOfClass inside pcall.
- **Test:** `scripts/test/test_npc_pass14_round14.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `44d9d566`.

## Round 15 - Guidance.restore clamps a negative saved lastDust to 0

- **Fault / gap:** Guidance.restore accepted a negative saved lastDust through finiteNumber, so dust tracking started below zero. Fix: Clamp the restored lastDust with math.max(0, finiteNumber(saved.lastDust, s.lastDust)).
- **Test:** `scripts/test/test_npc_pass14_round15.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `44d9d566`.

## Round 16 - Guidance.sweepCheck reads entry.model only on a table entry

- **Fault / gap:** Guidance.sweepCheck indexed entry.model on any entry returned by Seams.all, so a non-table entry errored the sweep. Fix: Use the entry itself unless type(entry) == "table", and read entry.model only on a table.
- **Test:** `scripts/test/test_npc_pass14_round16.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `44d9d566`.

## Round 17 - Guidance.tick rejects a non-Instance player Character

- **Fault / gap:** Guidance.tick called ch:FindFirstChild on any truthy player.Character, so a malformed character value errored the tick. Fix: Clear ch when it is not nil and typeof(ch) ~= "Instance" before searching for the root.
- **Test:** `scripts/test/test_npc_pass14_round17.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `44d9d566`.

## Round 18 - DeepWell.push sanitizes a corrupt lastDust

- **Fault / gap:** DeepWell.push compared a corrupt p.lastDust raw before the onReady threshold, so a non-number value errored the push. Fix: Read p.lastDust and reset a non-number, NaN or infinite value to 0 before the threshold check.
- **Test:** `scripts/test/test_npc_pass14_round18.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `44d9d566`.

## Round 19 - DeepWell.addDust guards a non-table profile collection

- **Fault / gap:** DeepWell.addDust read p.collection["miner"] without a table check, so a corrupt collection errored the Miner bonus test. Fix: Set p.collection to an empty table when it is not a table before reading the Miner count.
- **Test:** `scripts/test/test_npc_pass14_round19.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `44d9d566`.

## Round 20 - Guidance.snapshot replaces a corrupt non-table daily slot

- **Fault / gap:** Guidance.snapshot indexed slot.win on every ipairs slot, so a non-table daily slot errored the save snapshot. Fix: Write a blank daily slot when the source slot is not a table and keep the full copy on a table.
- **Test:** `scripts/test/test_npc_pass14_round20.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `44d9d566`.

## Final check

- **Claimed number:** pass 14 was the next free number on newest main at claim time (passes 1-13 were closed; pass 13 close `4bf2bfa2`) and stayed pass 14 through the final push.
- **Rounds:** 20 fresh rounds; all 20 new tests failed on the pre-fix source (17 failures and 3 errors, exit 1) and passed after the fixes (`Ran 20 tests OK`).
- **Regression pins:** four own-lane pins updated for the guarded source shape: `test_npc_pass7_round01`, `test_npc_pass10_round06`, `test_npc_pass10_round20`, `test_npc_pass11_round14` and `test_npc_pass12_round05` (five pin files, all NPC lane). All NPC pass 1-14 tests pass (287 tests, 129 skipped in this cloud chat because no Luau binary is present).
- **Copies:** People, TownFolk, NpcTalk, DeepWell and TalkBox BETA/map copies are byte-identical. Guidance keeps its existing map-specific branches (IS_LM, IS_HL, HG_Ores, pass 18 round 14, pass 6 round 15) with the same pass 14 fixes in both copies. All edited files keep LF line endings.
- **Checks before push:** `python3 scripts/queue_check.py` -> `QUEUE OK`; `python3 scripts/proof_ledger.py --check` -> `PLAY FRAME: 0 rows; PC ONLY: 4 rows; TEST ONLY: 2626 rows` (includes 20 `npc pass 14` rows); full suite `Ran 5801 tests`, `FAILED (failures=15, errors=1, skipped=1836)`: 2 count-mirror failures (README/progress mirror not updated because the suite is not green), 2 outside-lane stale pins caused by the new Guidance guards (`test_world_pass3_round7` expects the old `s.lastDust = finiteNumber(saved.lastDust, s.lastDust)` line and `test_world_pass5_round14` expects the old `note(entry.model or entry)` line; reported, not edited), and 11 further outside-lane failures plus 1 outside-lane error (world pass 12, lighting, verdant roots, core chance, node reconciliation and world pass 6 round 6/11/14 pins). `python3 scripts/maintain.py --check` exited 1 for the same suite failures with the optional Pillow missing notice; the count mirror stays unchanged. 0 NPC failures. Logs in `captures/npc-audit-pass14/final-check/checks.log`.
- **Scope:** TEST ONLY, 0 Studio Play frames, no Studio work, no save, no publish. R6 C0 only, no `Right Shoulder.Transform`, no R15. `SAVE-LOCK.md`, `BOARD-BOOFY.md`, Boofy read-only files, parked chibis/mine interiors, pickaxe, movement and world source/tests were not edited.
- **Commit hashes:** round 1 fix `3ae240b2`; rounds 2-20 fix `44d9d566`; proof/doc/ledger/close-out commit follows with a FROM: BUCK heading.
- **Still owed:** real Studio Play frames on TahaLaptop for the NPC talk, prompt, walker, respawn and save behaviour covered here; no Studio Play frame was taken in this pass. Outside-lane stale pins reported here but not edited: `test_map_pass6_round16` and `test_world_pass5_round14` expect the old Guidance `note(entry.model or entry)` line; `test_map_pass16_round14` and `test_world_pass3_round7` expect the old `s.lastDust = finiteNumber(saved.lastDust, s.lastDust)` line.
