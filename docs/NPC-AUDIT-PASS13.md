# NPC audit - pass 13 on the v794 baseline (2026-12-18, BUCK)

**Status: CLOSED on the repo side - TEST ONLY, 0 Studio Play frames.** No save, no publish.
`SAVE-LOCK.md` read only, never edited. Pass 13 keeps R6 only, joint C0 only, never
`Right Shoulder.Transform`, no R15, no Boofy read-only file edit and no other lane edit.
Studio Play stays owed on TahaLaptop.

Pass 13 was the next free number on newest main at claim time (passes 1-12 were closed; the
highest NPC audit pass on newest main was pass 12 close `de5a658e`).

## What pass 13 adds beyond passes 1-12

| Round | New ground vs passes 1-12 |
|---|---|
| 1 | People.waypointOk reads waypoint fields inside pcall |
| 2 | People.place checks foot size and feet position are finite |
| 3 | People.stand passes the validated safeHome to place |
| 4 | People.blinkEyes requires finite eye width and height |
| 5 | TownFolk.start validates loop waypoints with pathPointOk |
| 6 | NpcTalk Triggered wraps both FireClient sends in pcall |
| 7 | TalkBox.bindRemote stores the live remote only after a valid IsA check |
| 8 | People heartbeat skips a non-BasePart player HumanoidRootPart |
| 9 | Guidance.snapshot keeps only whole awarded step keys |
| 10 | Guidance.restore requires whole awarded indices |
| 11 | Guidance.seamSpot reads a model pivot inside pcall and checks it is finite |
| 12 | Guidance.sweepCheck rejects non-Instance seam entries before IsA |
| 13 | Guidance.award ignores a non-finite beforeDust |
| 14 | Guidance.payDaily ignores a non-finite beforeDust |
| 15 | DeepWell.addDust profile branch rejects a negative Wallet.add balance |
| 16 | DeepWell.start replaces a wrong-class DeepWellControl |
| 17 | DeepWell.pulse bumpLight ignores a non-finite Brightness |
| 18 | Guidance.snapshot keeps only whole awardPartial keys |
| 19 | Guidance.boardPad rejects a pad Z that overflows |
| 20 | DeepWell.push calls onReady only when it is a function |

## Rounds

## Round 1 - People.waypointOk reads waypoint fields inside pcall

- **Fault / gap:** People.waypointOk indexed wp.X, wp.Y and wp.Z raw, so a number or string waypoint errored instead of being refused. Fix: Read wp.X, wp.Y and wp.Z inside pcall and return false when the read fails.
- **Test:** `scripts/test/test_npc_pass13_round01.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `727932db`.

## Round 2 - People.place checks foot size and feet position are finite

- **Fault / gap:** People.place read foot.Size.Y without a finite check, so a corrupt foot size made the floor offset NaN and PivotTo NaN. Fix: Read foot.Size.Y into sizeY and require finite sizeY and foot.Position.Y before computing feetY.
- **Test:** `scripts/test/test_npc_pass13_round02.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `994edb35`.

## Round 3 - People.stand passes the validated safeHome to place

- **Fault / gap:** People.stand validated home into safeHome but called place(model, home) with the raw value, so a home whose LookVector errors still reached place. Fix: Call place(model, safeHome) so only the validated home CFrame is used.
- **Test:** `scripts/test/test_npc_pass13_round03.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `994edb35`.

## Round 4 - People.blinkEyes requires finite eye width and height

- **Fault / gap:** People.blinkEyes passed eye.width and eye.height straight to UDim2.fromScale, so a corrupt tracked eye entry wrote a NaN Size. Fix: Use finite eye.width and eye.height with 0.1 x 0.14 fallbacks before writing Size.
- **Test:** `scripts/test/test_npc_pass13_round04.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `994edb35`.

## Round 5 - TownFolk.start validates loop waypoints with pathPointOk

- **Fault / gap:** TownFolk.start read wp.X and wp.Z for each loop waypoint without pathPointOk, so a malformed loop entry errored before being skipped. Fix: Check pathPointOk(wp) at the top of the loop waypoint loop and clear loopPath before reading X or Z.
- **Test:** `scripts/test/test_npc_pass13_round05.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `994edb35`.

## Round 6 - NpcTalk Triggered wraps both FireClient sends in pcall

- **Fault / gap:** NpcTalk Triggered called remote:FireClient without pcall, so a destroyed or replaced remote errored the talk handler in both branches. Fix: Wrap both remote:FireClient calls in pcall so a stale remote cannot error the handler.
- **Test:** `scripts/test/test_npc_pass13_round06.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `994edb35`.

## Round 7 - TalkBox.bindRemote stores the live remote only after a valid IsA check

- **Fault / gap:** TalkBox.bindRemote set remote = event before the IsA check, so a non-RemoteEvent event became the live remote and hide() could error reading FireServer. Fix: Set remote = event inside the okRemote and isRemote branch.
- **Test:** `scripts/test/test_npc_pass13_round07.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `994edb35`.

## Round 8 - People heartbeat skips a non-BasePart player HumanoidRootPart

- **Fault / gap:** People heartbeat read hrp.Position from any child named HumanoidRootPart, so a Folder or other non-BasePart player root errored the loop. Fix: Check hrp:IsA("BasePart") inside pcall and clear hrp when it is not a BasePart before reading Position.
- **Test:** `scripts/test/test_npc_pass13_round08.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `994edb35`.

## Round 9 - Guidance.snapshot keeps only whole awarded step keys

- **Fault / gap:** Guidance.snapshot copied any key from s.awarded into the saved profile, including string, fractional or out-of-range keys. Fix: Keep only a whole step index from 1 to #STEPS in the saved awarded table.
- **Test:** `scripts/test/test_npc_pass13_round09.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `994edb35`.

## Round 10 - Guidance.restore requires whole awarded indices

- **Fault / gap:** Guidance.restore accepted a fractional awarded index as a whole step because it lacked the i == math.floor(i) check. Fix: Require a finite whole index from 1 to #STEPS in restore's awarded loop.
- **Test:** `scripts/test/test_npc_pass13_round10.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `994edb35`.

## Round 11 - Guidance.seamSpot reads a model pivot inside pcall and checks it is finite

- **Fault / gap:** Guidance.seamSpot read m:GetPivot().Position raw, so a malformed node model errored or sent a non-finite candidate into the distance test. Fix: Read m:GetPivot().Position inside pcall and accept only finite X, Y and Z before the distance test.
- **Test:** `scripts/test/test_npc_pass13_round11.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `994edb35`.

## Round 12 - Guidance.sweepCheck rejects non-Instance seam entries before IsA

- **Fault / gap:** Guidance.sweepCheck note() called m:IsA("Model") on any truthy entry, so a non-Instance seam list entry errored the sweep check. Fix: Check typeof(m) == "Instance" before seen[m] and IsA.
- **Test:** `scripts/test/test_npc_pass13_round12.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `994edb35`.

## Round 13 - Guidance.award ignores a non-finite beforeDust

- **Fault / gap:** Guidance.award compared total with a NaN or infinite beforeDust from DUST_ATTR, so a real reward could look unpaid and retry forever. Fix: Sanitize beforeDust through finiteNumber before comparing the reward total.
- **Test:** `scripts/test/test_npc_pass13_round13.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `994edb35`.

## Round 14 - Guidance.payDaily ignores a non-finite beforeDust

- **Fault / gap:** Guidance.payDaily compared total with a NaN or infinite beforeDust from DUST_ATTR, so a daily reward could look unpaid and retry forever. Fix: Sanitize beforeDust through finiteNumber before comparing the daily reward total.
- **Test:** `scripts/test/test_npc_pass13_round14.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `994edb35`.

## Round 15 - DeepWell.addDust profile branch rejects a negative Wallet.add balance

- **Fault / gap:** DeepWell.addDust profile branch stored any numeric Wallet.add balance, including negative values, as the new dust total. Fix: Return p.dust when Wallet.add returns a negative balance.
- **Test:** `scripts/test/test_npc_pass13_round15.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `994edb35`.

## Round 16 - DeepWell.start replaces a wrong-class DeepWellControl

- **Fault / gap:** DeepWell.start reused an existing DeepWellControl object without checking it is a BindableFunction, so a wrong-class control failed on OnInvoke. Fix: Check control == nil or control:IsA("BindableFunction") inside pcall and destroy and replace a wrong-class control.
- **Test:** `scripts/test/test_npc_pass13_round16.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `994edb35`.

## Round 17 - DeepWell.pulse bumpLight ignores a non-finite Brightness

- **Fault / gap:** DeepWell.pulse bumpLight added to item.Brightness without a finite check, so a corrupt brightness became NaN and never restored. Fix: Return before adding when item.Brightness is not a finite number.
- **Test:** `scripts/test/test_npc_pass13_round17.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `994edb35`.

## Round 18 - Guidance.snapshot keeps only whole awardPartial keys

- **Fault / gap:** Guidance.snapshot copied any awardPartial key into the saved profile, including string, fractional or out-of-range keys. Fix: Keep only a whole awardPartial key from 1 to #STEPS + 1 in the saved table.
- **Test:** `scripts/test/test_npc_pass13_round18.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `994edb35`.

## Round 19 - Guidance.boardPad rejects a pad Z that overflows

- **Fault / gap:** Guidance.boardPad computed bpos.Z + 4.4 without an overflow check, so a huge finite bpos.Z could send the pad Position to infinity. Fix: Compute padZ = bpos.Z + 4.4 and return nil when padZ is not finite before placing the pad.
- **Test:** `scripts/test/test_npc_pass13_round19.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `994edb35`.

## Round 20 - DeepWell.push calls onReady only when it is a function

- **Fault / gap:** DeepWell.push called DeepWell.onReady without a function check, so a non-function onReady value errored the dust push. Fix: Call DeepWell.onReady only when type(DeepWell.onReady) == "function".
- **Test:** `scripts/test/test_npc_pass13_round20.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `994edb35`.

## Final check

- **Claimed number:** pass 13 was the next free number on newest main at claim time (passes 1-12 were closed; pass 12 close `de5a658e`) and stayed pass 13 through the final push.
- **Rounds:** 20 fresh rounds; all 20 new tests failed on the pre-fix source (`FAILED (failures=20)`, exit 1) and passed after the fixes (`Ran 20 tests OK`).
- **Regression pins:** one own-lane pin updated: `test_npc_pass12_round17.py` now expects the overflow-guarded `padZ` values in Guidance.boardPad. All NPC pass 1-13 tests pass (267 tests, 129 skipped in this cloud chat because no Luau binary is present).
- **Copies:** People, TownFolk, NpcTalk, DeepWell and TalkBox BETA/map copies are byte-identical. Guidance keeps its existing map-specific branches (IS_LM, HG_Ores, pass 18 round 14, pass 6 round 15) with the same pass 13 fixes in both copies. All edited files keep LF line endings.
- **Checks before push:** `python3 scripts/queue_check.py` -> `QUEUE OK`; `python3 scripts/proof_ledger.py --check` -> `PLAY FRAME: 0 rows; PC ONLY: 4 rows; TEST ONLY: 2496 rows` (includes 20 `npc pass 13` rows); full suite `Ran 5601 tests in 94.711s`, `FAILED (failures=5, skipped=1836)`: 2 count-mirror failures (README/progress mirror not updated because the suite is not green), 2 outside-lane failures (`test_core_chance` and `test_node_reconciliation`) and 1 outside-lane stale pin `test_world_pass6_round11` for the boardPad padZ line (reported, not edited). `python3 scripts/maintain.py --check` exited 1 for the same suite failures with the optional Pillow missing notice; the count mirror stays unchanged. 0 NPC failures. Logs in `captures/npc-audit-pass13/final-check/checks.log`.
- **Scope:** TEST ONLY, 0 Studio Play frames, no Studio work, no save, no publish. R6 C0 only, no `Right Shoulder.Transform`, no R15. `SAVE-LOCK.md`, `BOARD-BOOFY.md`, Boofy read-only files, parked chibis/mine interiors, pickaxe, movement and world source/tests were not edited.
- **Commit hashes:** round 1 fix `727932db`; rounds 2-20 fix `994edb35`; proof/doc/ledger/close-out commit follows with a FROM: BUCK heading.
- **Still owed:** real Studio Play frames on TahaLaptop for the NPC talk, prompt, walker, respawn and save behaviour covered here; no Studio Play frame was taken in this pass. The outside-lane pin `test_world_pass6_round11` still expects the old Guidance boardPad raw `bpos.Z + 4.4` line and is reported, not edited, by this lane.
