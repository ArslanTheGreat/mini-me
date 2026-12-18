# NPC audit - pass 15 on the v794 baseline (2026-12-18, BUCK)

**Status: CLOSED on the repo side - TEST ONLY, 0 Studio Play frames.** No save, no publish.
`SAVE-LOCK.md` read only, never edited. Pass 15 keeps R6 only, joint C0 only, never
`Right Shoulder.Transform`, no R15, no Boofy read-only file edit and no other lane edit.
Studio Play stays owed on TahaLaptop.

Pass 15 was the next free number on newest main at claim time (passes 1-14 were closed; the
highest NPC audit pass on newest main was pass 14 close `ff5c0536`).

## What pass 15 adds beyond passes 1-14

| Round | New ground vs passes 1-14 |
|---|---|
| 1 | DeepWell.start creates a missing DeepWellControl instead of indexing nil |
| 2 | People.place guards the model IsA check inside pcall |
| 3 | People.stand guards the model IsA check inside pcall |
| 4 | People.walkLoop guards the model IsA check inside pcall |
| 5 | People.eyesOf guards descendant IsA inside pcall |
| 6 | People.place reads foot Size and Position inside pcall |
| 7 | People heartbeat reads root AssemblyLinearVelocity inside pcall |
| 8 | People heartbeat rejects a non-Instance player Character |
| 9 | People.turnBody reads home LookVector inside pcall |
| 10 | Guidance.snapshot guards a non-table daily list before ipairs |
| 11 | TownFolk.cacheDoors guards descendant IsA inside pcall |
| 12 | TownFolk.clearAt reads part Transparency and CanCollide inside pcall |
| 13 | TownFolk.start only iterates a table cfg.loop |
| 14 | NpcTalk.nameFor guards a non-string model Name |
| 15 | NpcTalk.start sanitizes a corrupt MAX_LINES |
| 16 | NpcTalk.start sanitizes a corrupt HOLD_SECONDS |
| 17 | TalkBox.viewport wraps the CurrentCamera ViewportSize read in pcall |
| 18 | TalkBox.watch sanitizes a corrupt hideAt timer |
| 19 | Guidance.sweepCheck guards fallback node IsA inside pcall |
| 20 | DeepWell.rollOnce guards a non-table profile collection |

## Rounds

## Round 1 - DeepWell.start creates a missing DeepWellControl

- **Fault / gap:** DeepWell.start checked `control == nil or control:IsA("BindableFunction")` inside a pcall and then only created the control when the pcall failed or the class was wrong. A missing control passed the check and the next line indexed nil, so start errored. Fix: Add `control == nil` to the creation branch so a missing control is created.
- **Test:** `scripts/test/test_npc_pass15_round01.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `250a32f9`.

## Round 2 - People.place guards the model IsA check inside pcall

- **Fault / gap:** People.place called model:IsA on any truthy model, so a non-Instance model errored placement. Fix: Call model:IsA inside pcall and return when the read fails or the value is not a Model.
- **Test:** `scripts/test/test_npc_pass15_round02.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `e9c04cee`.

## Round 3 - People.stand guards the model IsA check inside pcall

- **Fault / gap:** People.stand called model:IsA on any truthy model, so a non-Instance model errored stand. Fix: Call model:IsA inside pcall and return nil when the call fails or the model is not a Model.
- **Test:** `scripts/test/test_npc_pass15_round03.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `e9c04cee`.

## Round 4 - People.walkLoop guards the model IsA check inside pcall

- **Fault / gap:** People.walkLoop called model:IsA on any truthy model, so a non-Instance model errored the walker setup. Fix: Call model:IsA inside pcall and return nil when the call fails or the model is not a Model.
- **Test:** `scripts/test/test_npc_pass15_round04.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `e9c04cee`.

## Round 5 - People.eyesOf guards descendant IsA inside pcall

- **Fault / gap:** People.eyesOf called d:IsA on every descendant, so a malformed entry errored the eye scan. Fix: Call d:IsA inside pcall and accept only a GuiObject entry before the eye name test.
- **Test:** `scripts/test/test_npc_pass15_round05.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `e9c04cee`.

## Round 6 - People.place reads foot Size and Position inside pcall

- **Fault / gap:** People.place read foot.Size and foot.Position raw, so a malformed foot errored placement before the finite test. Fix: Read foot.Size.Y and foot.Position.Y inside pcall and require the call to succeed plus finite values.
- **Test:** `scripts/test/test_npc_pass15_round06.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `e9c04cee`.

## Round 7 - People heartbeat reads root AssemblyLinearVelocity inside pcall

- **Fault / gap:** The People walker heartbeat read root.AssemblyLinearVelocity raw, so a malformed root errored the stuck check. Fix: Read the velocity inside pcall and treat a failed read as no velocity.
- **Test:** `scripts/test/test_npc_pass15_round07.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `e9c04cee`.

## Round 8 - People heartbeat rejects a non-Instance player Character

- **Fault / gap:** The People heartbeat called ch:FindFirstChild on any truthy player.Character, so a malformed character errored the nearest-player scan. Fix: Clear ch when it is not nil and not an Instance before searching for the root.
- **Test:** `scripts/test/test_npc_pass15_round08.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `e9c04cee`.

## Round 9 - People.turnBody reads home LookVector inside pcall

- **Fault / gap:** People.turnBody read entry.home.LookVector raw, so a malformed home CFrame errored the turn. Fix: Read the home LookVector inside pcall and treat a failed read as no look vector.
- **Test:** `scripts/test/test_npc_pass15_round09.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `e9c04cee`.

## Round 10 - Guidance.snapshot guards a non-table daily list

- **Fault / gap:** Guidance.snapshot passed s.daily straight to ipairs, so a corrupt non-table daily list errored the save snapshot. Fix: Use an empty list unless s.daily is a table before the daily slot loop.
- **Test:** `scripts/test/test_npc_pass15_round10.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `e9c04cee`.

## Round 11 - TownFolk.cacheDoors guards descendant IsA inside pcall

- **Fault / gap:** TownFolk.cacheDoors called d:IsA on every workspace descendant, so a malformed entry errored the door scan. Fix: Call d:IsA inside pcall and accept only a BasePart entry.
- **Test:** `scripts/test/test_npc_pass15_round11.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `e9c04cee`.

## Round 12 - TownFolk.clearAt reads part fields inside pcall

- **Fault / gap:** TownFolk.clearAt read part.Transparency and part.CanCollide raw after IsA, so a malformed part errored the clearance check. Fix: Read both fields inside pcall and treat a failed read as blocked.
- **Test:** `scripts/test/test_npc_pass15_round12.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `e9c04cee`.

## Round 13 - TownFolk.start only iterates a table cfg.loop

- **Fault / gap:** TownFolk.start iterated cfg.loop with ipairs whenever it was truthy, so a non-table loop errored start. Fix: Only enter the loop branch when type(cfg.loop) is table.
- **Test:** `scripts/test/test_npc_pass15_round13.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `e9c04cee`.

## Round 14 - NpcTalk.nameFor guards a non-string model Name

- **Fault / gap:** NpcTalk.nameFor passed model.Name straight to string.gsub, so a non-string name errored the talk title. Fix: Fall back to NpcTalk.PROMPT when model.Name is not a string.
- **Test:** `scripts/test/test_npc_pass15_round14.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `e9c04cee`.

## Round 15 - NpcTalk.start sanitizes a corrupt MAX_LINES

- **Fault / gap:** NpcTalk.start used NpcTalk.MAX_LINES in math.min and loops without a number check, so a corrupt cap errored prompt setup. Fix: Reset a non-number, non-finite or sub-one MAX_LINES to 3 and floor it.
- **Test:** `scripts/test/test_npc_pass15_round15.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `e9c04cee`.

## Round 16 - NpcTalk.start sanitizes a corrupt HOLD_SECONDS

- **Fault / gap:** NpcTalk Triggered added NpcTalk.HOLD_SECONDS to os.clock without a number check, so a corrupt hold duration errored talk. Fix: Reset a non-number, non-finite or non-positive HOLD_SECONDS to 25 in start.
- **Test:** `scripts/test/test_npc_pass15_round16.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `e9c04cee`.

## Round 17 - TalkBox.viewport wraps the camera ViewportSize read in pcall

- **Fault / gap:** TalkBox.viewport read camera.ViewportSize raw, so a malformed camera errored the layout. Fix: Read workspace.CurrentCamera.ViewportSize inside pcall and fall back to 1280 x 720.
- **Test:** `scripts/test/test_npc_pass15_round17.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `e9c04cee`.

## Round 18 - TalkBox.watch sanitizes a corrupt hideAt timer

- **Fault / gap:** TalkBox.watch compared os.clock with hideAt raw, so a corrupt hide timer errored the watch loop. Fix: Reset a non-number or non-finite hideAt to 0 before the comparison.
- **Test:** `scripts/test/test_npc_pass15_round18.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `e9c04cee`.

## Round 19 - Guidance.sweepCheck guards fallback node IsA inside pcall

- **Fault / gap:** Guidance.sweepCheck called m:IsA on each BETA_Nodes child in the fallback path, so a malformed entry errored the sweep. Fix: Call m:IsA inside pcall and accept only a Model before reading Cavern.
- **Test:** `scripts/test/test_npc_pass15_round19.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `e9c04cee`.

## Round 20 - DeepWell.rollOnce guards a non-table profile collection

- **Fault / gap:** DeepWell.rollOnce indexed p.collection[girl.id] without a table check, so a corrupt collection errored every pull. Fix: Replace a non-table p.collection with an empty table before reading the owned count.
- **Test:** `scripts/test/test_npc_pass15_round20.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `e9c04cee`.

## Final check

- **Claimed number:** pass 15 was the next free number on newest main at claim time (passes 1-14 were closed; pass 14 close `ff5c0536`) and stayed pass 15 through the final push.
- **Rounds:** 20 fresh rounds; all 20 new tests failed on the pre-fix source (round 1 failed first; rounds 2-20 all failed first on old source, 19 failures) and passed after the fixes (`Ran 20 tests OK`).
- **Regression pins:** seven own-lane pins updated for the guarded source shape: `test_npc_pass9_round02`, `test_npc_pass9_round06`, `test_npc_pass9_round10`, `test_npc_pass12_round02`, `test_npc_pass13_round02`, `test_npc_pass13_round05`, `test_npc_pass13_round16`. All NPC pass 1-15 tests pass (307 tests, 129 skipped in this cloud chat because no Luau binary is present).
- **Copies:** People, TownFolk, NpcTalk, DeepWell and TalkBox BETA/map copies are byte-identical. Guidance keeps its existing map-specific branches (IS_LM, IS_HL, HG_Ores, pass 18 round 14, pass 6 round 15) with the same pass 15 fixes in both copies. All edited files keep LF line endings.
- **Checks before push:** `python3 scripts/queue_check.py` -> `QUEUE OK`; `python3 scripts/proof_ledger.py --check` -> `PLAY FRAME: 0 rows; PC ONLY: 4 rows; TEST ONLY: 2726 rows` (includes 20 `npc pass 15` rows); full suite `Ran 5842 tests`, `FAILED (failures=7, errors=0, skipped=1836)`: 2 count-mirror failures (README/progress mirror not updated because the suite is not green), 1 outside-lane failure (`test_verdant_roots`), and 4 outside-lane stale pins (`test_world_pass3_round19` expects the old TalkBox camera ViewportSize line, `test_world_pass3_round7` and `test_world_pass5_round14` expect the old Guidance lines from pass 14, and `test_world_pass6_round6` expects an old VillageCavern strict type line; all reported, not edited). `python3 scripts/maintain.py --check` exited 1 for the same suite failures with the optional Pillow missing notice; the count mirror stays unchanged. 0 NPC failures. Logs in `captures/npc-audit-pass15/final-check/checks.log`.
- **Scope:** TEST ONLY, 0 Studio Play frames, no Studio work, no save, no publish. R6 C0 only, no `Right Shoulder.Transform`, no R15. `SAVE-LOCK.md`, `BOARD-BOOFY.md`, Boofy read-only files, parked chibis/mine interiors, pickaxe, movement and world source/tests were not edited.
- **Commit hashes:** round 1 fix `250a32f9`; rounds 2-20 fix `e9c04cee`; proof/doc/ledger/close-out commit follows with a FROM: BUCK heading.
- **Still owed:** real Studio Play frames on TahaLaptop for the NPC talk, prompt, walker, respawn and save behaviour covered here; no Studio Play frame was taken in this pass. Outside-lane stale pins reported here but not edited: `test_world_pass3_round19`, `test_world_pass3_round7`, `test_world_pass5_round14`, `test_world_pass6_round6`.
