# NPC audit - pass 18 on the v794 baseline (2026-12-18, BUCK)

**Status: CLOSED on the repo side - TEST ONLY, 0 Studio Play frames.** No save, no publish.
`SAVE-LOCK.md` read only, never edited. Pass 18 keeps R6 only, joint C0 only, never
`Right Shoulder.Transform`, no R15, no Boofy read-only file edit and no other lane edit.
Studio Play stays owed on TahaLaptop.

Pass 18 was the next free number on newest main at claim time (passes 1-17 were closed; the
highest NPC audit pass on newest main was pass 17 close `e0677cf18`).

## What pass 18 adds beyond passes 1-17

| Round | New ground vs passes 1-17 |
|---|---|
| 1 | People.build guards the head and arm part IsA checks inside pcall |
| 2 | People.build guards the torso IsA check inside pcall |
| 3 | People.build guards the head IsA check inside pcall |
| 4 | People.place guards the foot IsA check inside pcall |
| 5 | People.stand guards the root IsA check inside pcall |
| 6 | People.walkLoop guards the root IsA check inside pcall |
| 7 | People.walkLoop guards the descendant BasePart IsA check inside pcall |
| 8 | People.animateIdle guards the root VectorToObjectSpace call inside pcall |
| 9 | People.turnBody reads the root Position inside pcall |
| 10 | TownFolk.nearestDoorway guards the door Name read inside pcall |
| 11 | TownFolk.floorAt reads the hit Position inside pcall |
| 12 | TownFolk.clearAt rejects a non-table overlap result |
| 13 | Guidance.coreSpot guards the core IsA check inside pcall |
| 14 | DeepWell.spawnGirls guards a non-table GIRLS list and entry |
| 15 | NpcTalk.start guards the existing remote IsA check inside pcall |
| 16 | NpcTalk.start PlayerRemoving guards the said IsA check inside pcall |
| 17 | NpcTalk.start closed handler guards the said IsA check inside pcall |
| 18 | NpcTalk.start guards the orphan prompt IsA check inside pcall |
| 19 | TalkBox.giveWalkBack guards the humanoid Parent and WalkSpeed write inside pcall |
| 20 | TalkBox.watch guards the WalkSpeed reads and write inside pcall |

## Rounds

## Round 1 - People.build guards the head and arm part IsA checks inside pcall

- **Fault / gap:** People.build called p:IsA on the Head and arm entries raw, so a malformed part errored the build. Fix: Call p:IsA inside pcall and tint the part only when the call succeeds and it is a BasePart.
- **Test:** `scripts/test/test_npc_pass18_round01.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `33b916297`.

## Round 2 - People.build guards the torso IsA check inside pcall

- **Fault / gap:** People.build called torso:IsA raw, so a malformed torso errored the build. Fix: Call torso:IsA inside pcall and tint the torso only when the call succeeds and it is a BasePart.
- **Test:** `scripts/test/test_npc_pass18_round02.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `c761da9d9`.

## Round 3 - People.build guards the head IsA check inside pcall

- **Fault / gap:** People.build called head:IsA raw, so a malformed head errored the build. Fix: Call head:IsA inside pcall and draw the face only when the call succeeds and it is a BasePart.
- **Test:** `scripts/test/test_npc_pass18_round03.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `c761da9d9`.

## Round 4 - People.place guards the foot IsA check inside pcall

- **Fault / gap:** People.place called foot:IsA raw when choosing the floor offset, so a malformed foot errored placement. Fix: Call foot:IsA inside pcall and read the foot size and position only for a validated BasePart.
- **Test:** `scripts/test/test_npc_pass18_round04.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `c761da9d9`.

## Round 5 - People.stand guards the root IsA check inside pcall

- **Fault / gap:** People.stand called root:IsA raw, so a malformed root errored standing setup. Fix: Call root:IsA inside pcall and keep only a validated BasePart root before anchoring it.
- **Test:** `scripts/test/test_npc_pass18_round05.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `c761da9d9`.

## Round 6 - People.walkLoop guards the root IsA check inside pcall

- **Fault / gap:** People.walkLoop called root:IsA raw, so a malformed root errored the walker setup. Fix: Call root:IsA inside pcall and accept the walker only when the root is a validated BasePart.
- **Test:** `scripts/test/test_npc_pass18_round06.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `c761da9d9`.

## Round 7 - People.walkLoop guards the descendant BasePart IsA check inside pcall

- **Fault / gap:** People.walkLoop called d:IsA raw on every descendant, so a malformed entry errored the walker setup. Fix: Call d:IsA inside pcall and clear CanCollide only on a validated BasePart descendant.
- **Test:** `scripts/test/test_npc_pass18_round07.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `c761da9d9`.

## Round 8 - People.animateIdle guards the root VectorToObjectSpace call inside pcall

- **Fault / gap:** People.animateIdle called entry.root.CFrame:VectorToObjectSpace raw, so a malformed root CFrame errored the idle loop. Fix: Call VectorToObjectSpace inside pcall and keep the idle scan yaw when the call fails.
- **Test:** `scripts/test/test_npc_pass18_round08.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `c761da9d9`.

## Round 9 - People.turnBody reads the root Position inside pcall

- **Fault / gap:** People.turnBody read root.Position raw, so a malformed root errored the turn. Fix: Read root.Position inside pcall and return when the read fails or the value is not finite.
- **Test:** `scripts/test/test_npc_pass18_round09.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `c761da9d9`.

## Round 10 - TownFolk.nearestDoorway guards the door Name read inside pcall

- **Fault / gap:** TownFolk.nearestDoorway read d.Name raw and returned it as the doorway name, so a malformed door could carry a non-string name. Fix: Read d.Name inside pcall and return the door name only when it is a string, else none.
- **Test:** `scripts/test/test_npc_pass18_round10.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `c761da9d9`.

## Round 11 - TownFolk.floorAt reads the hit Position inside pcall

- **Fault / gap:** TownFolk.floorAt read hit.Position raw, so a malformed raycast hit errored the floor scan. Fix: Read hit.Position inside pcall and return nil when the read fails or the value is missing.
- **Test:** `scripts/test/test_npc_pass18_round11.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `c761da9d9`.

## Round 12 - TownFolk.clearAt rejects a non-table overlap result

- **Fault / gap:** TownFolk.clearAt iterated the workspace:GetPartBoundsInBox result raw, so a non-table result errored the clear check. Fix: Fail closed with false unless the overlap result is a table before iterating it.
- **Test:** `scripts/test/test_npc_pass18_round12.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `c761da9d9`.

## Round 13 - Guidance.coreSpot guards the core IsA check inside pcall

- **Fault / gap:** Guidance.coreSpot called core:IsA raw, so a malformed core errored the target spot scan. Fix: Call core:IsA inside pcall and read the core position only when it is a validated BasePart.
- **Test:** `scripts/test/test_npc_pass18_round13.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `c761da9d9`.

## Round 14 - DeepWell.spawnGirls guards a non-table GIRLS list and entry

- **Fault / gap:** DeepWell.spawnGirls iterated DeepWell.GIRLS raw and indexed girl.id, so a corrupt list or entry errored the girl spawn. Fix: Use an empty list unless GIRLS is a table and skip a non-table or non-string-id entry before reading its spot.
- **Test:** `scripts/test/test_npc_pass18_round14.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `c761da9d9`.

## Round 15 - NpcTalk.start guards the existing remote IsA check inside pcall

- **Fault / gap:** NpcTalk.start called remote:IsA raw on an existing HG_Talk, so a malformed remote errored the remote setup. Fix: Call remote:IsA inside pcall and destroy and replace the remote when the read fails or the class is wrong.
- **Test:** `scripts/test/test_npc_pass18_round15.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `c761da9d9`.

## Round 16 - NpcTalk.start PlayerRemoving guards the said IsA check inside pcall

- **Fault / gap:** NpcTalk.start called said:IsA raw in the PlayerRemoving handler, so a malformed HG_LastLine errored player cleanup. Fix: Call said:IsA inside pcall in the PlayerRemoving handler and clear the line only for a validated StringValue.
- **Test:** `scripts/test/test_npc_pass18_round16.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `c761da9d9`.

## Round 17 - NpcTalk.start closed handler guards the said IsA check inside pcall

- **Fault / gap:** NpcTalk.start called said:IsA raw in the closed action handler, so a malformed HG_LastLine errored close handling. Fix: Call said:IsA inside pcall in the closed handler and clear the line only for a validated StringValue.
- **Test:** `scripts/test/test_npc_pass18_round17.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `c761da9d9`.

## Round 18 - NpcTalk.start guards the orphan prompt IsA check inside pcall

- **Fault / gap:** NpcTalk.start called item:IsA raw on every workspace descendant in the orphan pass, so a malformed entry errored start. Fix: Call item:IsA inside pcall and collect only a validated ProximityPrompt named HG_TalkPrompt.
- **Test:** `scripts/test/test_npc_pass18_round18.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `c761da9d9`.

## Round 19 - TalkBox.giveWalkBack guards the humanoid Parent and WalkSpeed write inside pcall

- **Fault / gap:** TalkBox.giveWalkBack read hum.Parent and wrote hum.WalkSpeed raw, so a malformed Humanoid errored the walk restore. Fix: Read hum.Parent inside pcall and write the saved walk speed inside pcall when the humanoid is still alive.
- **Test:** `scripts/test/test_npc_pass18_round19.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `c761da9d9`.

## Round 20 - TalkBox.watch guards the WalkSpeed reads and write inside pcall

- **Fault / gap:** TalkBox.watch read and wrote hum.WalkSpeed raw every frame, so a malformed Humanoid errored the watch loop. Fix: Read hum.WalkSpeed inside pcall for the late-humanoid save and write the zero inside pcall.
- **Test:** `scripts/test/test_npc_pass18_round20.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `c761da9d9`.

## Final check

- **Claimed number:** pass 18 was the next free number on newest main at claim time (passes 1-17 were closed; pass 17 close `e0677cf18`) and stayed pass 18 through the final push.
- **Rounds:** 20 fresh rounds; round 1 failed first on old source; rounds 2-20 failed on the pre-fix source (`Ran 19 tests FAILED (failures=16, errors=3)` with round 1 already fixed) and all 20 passed after the fixes (`Ran 20 tests OK`).
- **Regression pins:** seven own-lane pins updated for the guarded source shape, each with a comment naming source commit `c761da9d9`: `test_npc_pass12_round01`, `test_npc_pass12_round12`, `test_npc_pass1_round15`, `test_npc_pass1_round20`, `test_npc_pass9_round06`, `test_npc_pass9_round09`, `test_npc_pass9_round14`. All NPC pass 1-18 tests pass (367 tests, 129 skipped in this cloud chat because no Luau binary is present).
- **Copies:** People, TownFolk, NpcTalk, DeepWell and TalkBox BETA/map copies are byte-identical. Guidance keeps its existing map-specific branches with the same pass 18 fixes in both copies. All edited files keep LF line endings.
- **Checks before push:** `python3 scripts/queue_check.py` -> `QUEUE OK`; `python3 scripts/proof_ledger.py --check` -> `PLAY FRAME: 0 rows; PC ONLY: 4 rows; TEST ONLY: 3016 rows` (includes 20 `npc pass 18` rows). Full suite `Ran 6263 tests in 128.255s FAILED (failures=10, errors=1, skipped=1836)`: 2 count-mirror failures (mirror not updated because the suite is not green), 7 outside-lane lane failures reported not edited (movement pass 24 `test_round20_parkour_unit_nonnumber_and_closeout`, ore grades `test_six_nodes_a_map_and_one_letter_each`, pickaxe pass 42 round 16, pickaxe pass 43 round 19, pickaxe retime, and 3 outside-lane stale pins caused by pass 18 source shape: `test_r6_audit_round18` x2 and `test_world_pass9_round16` expect the old `savedWalk = hum.WalkSpeed` line in TalkBox.watch; reported, not edited), plus 1 outside-lane error (`test_pickaxe_pass9_round15`). 0 NPC failures. Log in `captures/npc-audit-pass18/final-check/checks.log`. No count mirror is written while the suite is not green.
- **Scope:** TEST ONLY, 0 Studio Play frames, no Studio work, no save, no publish. R6 C0 only, no `Right Shoulder.Transform`, no R15. `SAVE-LOCK.md`, `BOARD-BOOFY.md`, Boofy read-only files, parked chibis/mine interiors, pickaxe, movement and world source/tests were not edited.
- **Commit hashes:** round 1 fix `33b916297`; rounds 2-20 fix `c761da9d9`; proofs, pins, doc, ledger and close-out commit follow with a FROM: BUCK heading.
- **Still owed:** real Studio Play frames on TahaLaptop for the NPC talk, prompt, walker, respawn and save behaviour covered here; no Studio Play frame was taken in this pass. Outside-lane stale pins are reported in the handoff and not edited.
