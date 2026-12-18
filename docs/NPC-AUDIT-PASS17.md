# NPC audit - pass 17 on the v794 baseline (2026-12-18, BUCK)

**Status: CLOSED on the repo side - TEST ONLY, 0 Studio Play frames.** No save, no publish.
`SAVE-LOCK.md` read only, never edited. Pass 17 keeps R6 only, joint C0 only, never
`Right Shoulder.Transform`, no R15, no Boofy read-only file edit and no other lane edit.
Studio Play stays owed on TahaLaptop.

Pass 17 was the next free number on newest main at claim time (passes 1-16 were closed; the
highest NPC audit pass on newest main was pass 16 close `875a7ea9`).

## What pass 17 adds beyond passes 1-16

| Round | New ground vs passes 1-16 |
|---|---|
| 1 | People.build guards the descendant BasePart IsA check inside pcall |
| 2 | People.build guards the root PrimaryPart IsA check inside pcall |
| 3 | People.place guards the root IsA check inside pcall |
| 4 | People.stand guards the descendant BasePart IsA check inside pcall |
| 5 | TownFolk.cacheDoors rejects a non-string door Name |
| 6 | TownFolk.start guards the Humanoid count IsA check inside pcall |
| 7 | TownFolk.start guards the builtFolder.Parent read inside pcall |
| 8 | NpcTalk.lastLineFor guards the said IsA check inside pcall |
| 9 | NpcTalk.start guards the existing prompt IsA check inside pcall |
| 10 | NpcTalk.start guards the child prompt IsA check inside pcall |
| 11 | TalkBox.panelOpen guards the panel child IsA check inside pcall |
| 12 | TalkBox.stopWalk reads the Humanoid WalkSpeed inside pcall |
| 13 | TalkBox.watch guards the layout calls inside pcall |
| 14 | Guidance.starterSpot guards the rock IsA checks inside pcall |
| 15 | Guidance.creatureDown guards a non-table daily list and slot |
| 16 | Guidance.sweepCheck guards a non-table daily slot |
| 17 | Guidance.attach guards the child IsA check inside pcall |
| 18 | DeepWell.pulse guards the ring stone IsA check inside pcall |
| 19 | DeepWell.rankAtLeast rejects an unknown rank or floor letter |
| 20 | DeepWell.push guards a non-table GIRLS list |

## Rounds

## Round 1 - People.build guards the descendant BasePart IsA check inside pcall

- **Fault / gap:** People.build called d:IsA on every descendant raw, so a malformed descendant errored the build. Fix: Call d:IsA inside pcall and accept only a BasePart entry before clearing CanQuery and CanTouch.
- **Test:** `scripts/test/test_npc_pass17_round01.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `3a3426b6`.

## Round 2 - People.build guards the root PrimaryPart IsA check inside pcall

- **Fault / gap:** People.build called root:IsA raw when choosing the PrimaryPart, so a malformed root errored the build. Fix: Call root:IsA inside pcall and set PrimaryPart only when the call succeeds and the root is a BasePart.
- **Test:** `scripts/test/test_npc_pass17_round02.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `f185fd21`.

## Round 3 - People.place guards the root IsA check inside pcall

- **Fault / gap:** People.place called root:IsA raw, so a malformed root errored placement. Fix: Call root:IsA inside pcall and return when the read fails or the value is not a BasePart.
- **Test:** `scripts/test/test_npc_pass17_round03.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `f185fd21`.

## Round 4 - People.stand guards the descendant BasePart IsA check inside pcall

- **Fault / gap:** People.stand called d:IsA on every descendant raw, so a malformed descendant errored stand. Fix: Call d:IsA inside pcall and clear CanCollide only on a BasePart descendant.
- **Test:** `scripts/test/test_npc_pass17_round04.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `f185fd21`.

## Round 5 - TownFolk.cacheDoors rejects a non-string door Name

- **Fault / gap:** TownFolk.cacheDoors passed d.Name straight to string.lower, so a non-string Name errored the door scan. Fix: Read d.Name and only lower and match it when it is a string.
- **Test:** `scripts/test/test_npc_pass17_round05.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `f185fd21`.

## Round 6 - TownFolk.start guards the Humanoid count IsA check inside pcall

- **Fault / gap:** TownFolk.start called d:IsA on every holder descendant raw in the Humanoid count, so a malformed entry errored start. Fix: Call d:IsA inside pcall and count only a validated Humanoid.
- **Test:** `scripts/test/test_npc_pass17_round06.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `f185fd21`.

## Round 7 - TownFolk.start guards the builtFolder.Parent read inside pcall

- **Fault / gap:** TownFolk.start read builtFolder.Parent raw in the second-start guard, so a malformed folder errored start. Fix: Read builtFolder.Parent inside pcall and reuse the folder only when the read succeeds and it is alive.
- **Test:** `scripts/test/test_npc_pass17_round07.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `f185fd21`.

## Round 8 - NpcTalk.lastLineFor guards the said IsA check inside pcall

- **Fault / gap:** NpcTalk.lastLineFor called said:IsA raw, so a malformed HG_LastLine child errored the line store. Fix: Call said:IsA inside pcall and destroy and replace the child when the read fails or the class is wrong.
- **Test:** `scripts/test/test_npc_pass17_round08.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `f185fd21`.

## Round 9 - NpcTalk.start guards the existing prompt IsA check inside pcall

- **Fault / gap:** NpcTalk.start called prompt:IsA raw on an existing HG_TalkPrompt, so a malformed prompt errored prompt setup. Fix: Call prompt:IsA inside pcall and destroy and replace the prompt when the read fails or the class is wrong.
- **Test:** `scripts/test/test_npc_pass17_round09.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `f185fd21`.

## Round 10 - NpcTalk.start guards the child prompt IsA check inside pcall

- **Fault / gap:** NpcTalk.start called child:IsA raw on every HG_TalkPrompt child, so a malformed child errored prompt setup. Fix: Call child:IsA inside pcall and keep only a validated ProximityPrompt, destroying the rest.
- **Test:** `scripts/test/test_npc_pass17_round10.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `f185fd21`.

## Round 11 - TalkBox.panelOpen guards the panel child IsA check inside pcall

- **Fault / gap:** TalkBox.panelOpen called child:IsA raw on every panel descendant, so a malformed entry errored the panel check. Fix: Call child:IsA inside pcall and accept only a GuiObject before the visible and tall checks.
- **Test:** `scripts/test/test_npc_pass17_round11.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `f185fd21`.

## Round 12 - TalkBox.stopWalk reads the Humanoid WalkSpeed inside pcall

- **Fault / gap:** TalkBox.stopWalk read and wrote hum.WalkSpeed raw, so a malformed Humanoid errored the walk stop. Fix: Read hum.WalkSpeed inside pcall for the saved speed and write the zero inside pcall.
- **Test:** `scripts/test/test_npc_pass17_round12.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `f185fd21`.

## Round 13 - TalkBox.watch guards the layout calls inside pcall

- **Fault / gap:** TalkBox.watch called the HudLayout helpers raw every frame, so corrupt layout data errored the watch loop. Fix: Call the layout helpers and the overlap test inside pcall and skip the attribute write when either fails.
- **Test:** `scripts/test/test_npc_pass17_round13.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `f185fd21`.

## Round 14 - Guidance.starterSpot guards the rock IsA checks inside pcall

- **Fault / gap:** Guidance.starterSpot called rock:IsA raw for the Model and BasePart branches, so a malformed rock errored the spot scan. Fix: Call both rock:IsA checks inside pcall and take only a validated Model or BasePart branch.
- **Test:** `scripts/test/test_npc_pass17_round14.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `f185fd21`.

## Round 15 - Guidance.creatureDown guards a non-table daily list and slot

- **Fault / gap:** Guidance.creatureDown indexed s.daily[2] raw, so a corrupt daily list or slot errored a creature kill. Fix: Replace a non-table s.daily with an empty table and a non-table slot with a blank slot before the win check.
- **Test:** `scripts/test/test_npc_pass17_round15.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `f185fd21`.

## Round 16 - Guidance.sweepCheck guards a non-table daily slot

- **Fault / gap:** Guidance.sweepCheck indexed s.daily[3] raw, so a corrupt daily list or slot errored the sweep reward. Fix: Replace a non-table s.daily with an empty table and a non-table slot with a blank slot before the win check.
- **Test:** `scripts/test/test_npc_pass17_round16.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `f185fd21`.

## Round 17 - Guidance.attach guards the child IsA check inside pcall

- **Fault / gap:** Guidance.attach called child:IsA raw on every QuestPrompt child, so a malformed child errored the giver setup. Fix: Call child:IsA inside pcall and accept only a validated ProximityPrompt before reusing or destroying it.
- **Test:** `scripts/test/test_npc_pass17_round17.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `f185fd21`.

## Round 18 - DeepWell.pulse guards the ring stone IsA check inside pcall

- **Fault / gap:** DeepWell.pulse called child:IsA raw on every portal child, so a malformed entry errored the pulse. Fix: Call child:IsA inside pcall and add only a validated BasePart ring stone.
- **Test:** `scripts/test/test_npc_pass17_round18.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `f185fd21`.

## Round 19 - DeepWell.rankAtLeast rejects an unknown rank or floor letter

- **Fault / gap:** DeepWell.rankAtLeast compared order[rank] and order[floorLetter] raw, so an unknown rank or floor errored the pity check. Fix: Read both order rows, return false unless both are numbers, then compare.
- **Test:** `scripts/test/test_npc_pass17_round19.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `f185fd21`.

## Round 20 - DeepWell.push guards a non-table GIRLS list

- **Fault / gap:** DeepWell.push iterated DeepWell.GIRLS raw, so a non-table GIRLS list errored the collection mirror. Fix: Use an empty list unless GIRLS is a table and skip a non-table or non-string-id entry.
- **Test:** `scripts/test/test_npc_pass17_round20.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `f185fd21`.

## Final check

- **Claimed number:** pass 17 was the next free number on newest main at claim time (passes 1-16 were closed; pass 16 close `875a7ea9`) and stayed pass 17 through the final push.
- **Rounds:** 20 fresh rounds; rounds 2-20 all failed on the pre-fix source (`Ran 20 tests FAILED (failures=19)` with round 1 already fixed) and all 20 passed after the fixes (`Ran 20 tests OK`).
- **Regression pins:** six own-lane pins updated for the guarded source shape, each with a comment naming source commit `f185fd21`: `test_npc_pass11_round03`, `test_npc_pass14_round12`, `test_npc_pass1_round19`, `test_npc_pass2_round14`, `test_npc_pass3_round17`, `test_npc_pass6_round09`. All NPC pass 1-17 tests pass (332 tests, 114 skipped in this cloud chat because no Luau binary is present).
- **Copies:** People, TownFolk, NpcTalk, DeepWell and TalkBox BETA/map copies are byte-identical. Guidance keeps its existing map-specific branches with the same pass 17 fixes in both copies. All edited files keep LF line endings.
- **Checks before push:** `python3 scripts/queue_check.py` -> `QUEUE OK`; `python3 scripts/proof_ledger.py --check` -> `PLAY FRAME: 0 rows; PC ONLY: 4 rows; TEST ONLY: 2906 rows` (includes 20 `npc pass 17` rows). Full suite `Ran 6081 tests in 121.885s FAILED (failures=17, skipped=1836)`: 2 count-mirror failures (mirror not updated because the suite is not green), 1 outside-lane stale pin caused by pass 17 source shape (`test_world_pass9_round16` expects the old `savedWalk = hum.WalkSpeed` line in TalkBox.stopWalk; reported, not edited), and 14 outside-lane baseline failures (map pass25/26, map pass3, map pass4, movement pass37 r12/r18/r19/r20, stamina, world pass3 round19). 0 NPC failures. Log in `captures/npc-audit-pass17/final-check/checks.log`. No count mirror is written while the suite is not green.
- **Scope:** TEST ONLY, 0 Studio Play frames, no Studio work, no save, no publish. R6 C0 only, no `Right Shoulder.Transform`, no R15. `SAVE-LOCK.md`, `BOARD-BOOFY.md`, Boofy read-only files, parked chibis/mine interiors, pickaxe, movement and world source/tests were not edited.
- **Commit hashes:** round 1 fix `3a3426b6`; rounds 2-20 fix `f185fd21`; proofs, pins, doc, ledger and close-out commit follow with a FROM: BUCK heading.
- **Still owed:** real Studio Play frames on TahaLaptop for the NPC talk, prompt, walker, respawn and save behaviour covered here; no Studio Play frame was taken in this pass. Outside-lane stale pins are reported in the handoff and not edited.
