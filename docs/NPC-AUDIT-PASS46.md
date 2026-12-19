# NPC audit - pass 46 on the v794 baseline (2026-12-18, BUCK)

**Status: CLOSED on the repo side - TEST ONLY, 0 Studio Play frames.** No save, no publish. No Studio writes.
`SAVE-LOCK.md` read only, never edited. Pass 46 keeps R6 only, joint `C0` only, never `Right Shoulder.Transform`, no R15, no Boofy read-only file edit and no other lane edit.
Pass 27 to 45 guards and play-fault fixes stay intact. Outfits were not changed.

Pass 45 closed on main at `f058c631c`. This pass started on `f058c631c` (newest origin/main at start). Fix and test commit `35565fdc0`. Origin/main moved during close to `f908df5c3` (pickaxe feel pass 78, map audit pass 44, card audit pass 45) and was merged keeping both sides in `2ed1fadc7`. Final count mirror 8929.

## What pass 46 adds

20 fresh play-facing NPC fault rounds, not pcall guards.

| Round | File | Play-facing fault | Fix |
|---|---|---|---|
| 1 | TalkBox | TalkBox panelOpen did not treat HG_RevealCardOpen as open, so talk stayed over a card reveal. | panelOpen returns true when playerGui HG_RevealCardOpen is true. |
| 2 | TalkBox | TalkBox panelOpen did not treat HG_CinemaPlaying as open, so talk stayed over the ultimate cinema card. | panelOpen returns true when player HG_CinemaPlaying is true. |
| 3 | TalkBox | TalkBox watch left the box open over a dead humanoid. | watch hides when hum.Health <= 0. |
| 4 | TalkBox | TalkBox had no moved-away check after the player was pushed or teleported mid-dialog. | say anchors the starting root position and watch hides after moving more than 12 studs. |
| 5 | TalkBox | TalkBox capped shown at three lines and More always closed, dropping extra long-conversation lines. | say stores extra unique lines in moreLines and More pages them before the final close, reset on a new talk. |
| 6 | NpcTalk | NpcTalk had no workspace removal watch, so destroying an NPC mid-dialog left last state and an open client box. | closeLostSpeakers prunes dead speakers, clears last, fires an empty close, and prunes dead prompt/click entries on DescendantRemoving. |
| 7 | NpcTalk | NpcTalk had no PlayerAdded reset for a rejoining player, so stale talk state could persist. | resetPlayerTalk clears last and old speaker said/hold on PlayerAdded. |
| 8 | NpcTalk | NpcTalk trigger sent lines = {} when linesFor failed, closing instead of speaking. | trigger falls back to NpcTalk.DEFAULT when lines is empty. |
| 9 | NpcTalk | NpcTalk had no CharacterRemoving cleanup, so death or respawn kept the server talk hold and second press stale. | CharacterRemoving hooks call resetPlayerTalk for new and existing players. |
| 10 | NpcTalk | NpcTalk click host stayed in HGNPCWalker after collision group setup, outside the default query group. | attachClick restores host.CollisionGroup to Default after host.CanQuery = true. |
| 11 | People | People stuck recovery on stairs or a slope teleported to the far waypoint target.Y. | stuck recovery raycasts the nearby step floor and snaps root Y to hit floor plus 3.0 with a flat-normal guard. |
| 12 | People | People walker stuck again and again nudged forever without respawning. | stuckCycles counts blocked cycles and after three cycles respawns on the next waypoint, advancing the index. |
| 13 | People | People blocked walker teleported four studs forward through a doorway, stall or the well. | a forward raycast sets blockedAhead and skips the forward teleport so repeated blocks hand over to respawn. |
| 14 | TownFolk | TownFolk findSpot stopped its outer ring at 20 studs and skipped a townsperson in a crowded spot. | findSpot adds 22.5, 25, 27.5 and 30 stud ring offsets. |
| 15 | TownFolk | TownFolk clearOfDoors clearance was too narrow for wide door frames. | clearOfDoors adds bodyClear = max(5.5, span/2 + 3.0) and uses the wider clearance. |
| 16 | TownFolk | TownFolk clearAt treated a floor, stair tread or thin ramp under the feet as a blocking prop. | clearAt ignores low-top or thin ground parts while still rejecting stalls, wells and walls. |
| 17 | TownFolk | TownFolk loop corners had no floor-sampled points across slopes and stairs. | start adds floorAt-sampled points every 4 studs along each loop segment and passes the dense loopPath to walkLoop. |
| 18 | DeepWell | DeepWell start looked for Summon only under Portal step, so it stayed dead when buildPortal fell back to the model parent. | start falls back to direct or recursive portal Summon prompt lookup before connecting Triggered. |
| 19 | DeepWell | DeepWell girls faced away from the portal after the pinned initial stand. | spawnGirls stands each girl again facing a portalPoint at the portal X/Z on every spawn. |
| 20 | DeepWell | DeepWell girl whose stand failed stayed in the spawn folder at the origin on repeat spawns. | spawnGirls records standOk, destroys the model and clears DeepWell.girls[girl.id] when stand fails. |

## Rounds

## Round 01 - TalkBox panelOpen did not treat HG_RevealCardOpen as open, so talk stayed over a card reveal.

- **Fix:** panelOpen adds the HG_RevealCardOpen check.
- **Test:** `scripts/test/test_npc_pass46_round01.py` failed first, then passed; proof in `captures/npc-audit-pass46/round-01/`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 02 - TalkBox panelOpen did not treat HG_CinemaPlaying as open, so talk stayed over the ultimate cinema card.

- **Fix:** panelOpen adds the HG_CinemaPlaying check.
- **Test:** `scripts/test/test_npc_pass46_round02.py` failed first, then passed; proof in `captures/npc-audit-pass46/round-02/`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 03 - TalkBox watch left the box open over a dead humanoid.

- **Fix:** watch adds the hum.Health <= 0 hide.
- **Test:** `scripts/test/test_npc_pass46_round03.py` failed first, then passed; proof in `captures/npc-audit-pass46/round-03/`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 04 - TalkBox had no moved-away check after the player was pushed or teleported mid-dialog.

- **Fix:** say stores talkAnchor and watch hides after a move over 12 studs.
- **Test:** `scripts/test/test_npc_pass46_round04.py` failed first, then passed; proof in `captures/npc-audit-pass46/round-04/`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 05 - TalkBox capped shown at three lines and More always closed, dropping extra long-conversation lines.

- **Fix:** say collects extra lines into moreLines; More pages before hide with suppressNextHide.
- **Test:** `scripts/test/test_npc_pass46_round05.py` failed first, then passed; proof in `captures/npc-audit-pass46/round-05/`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 06 - NpcTalk had no workspace removal watch, so destroying an NPC mid-dialog left last state and an open client box.

- **Fix:** closeLostSpeakers is wired to workspace.DescendantRemoving and fires an empty close to affected players.
- **Test:** `scripts/test/test_npc_pass46_round06.py` failed first, then passed; proof in `captures/npc-audit-pass46/round-06/`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 07 - NpcTalk had no PlayerAdded reset for a rejoining player, so stale talk state could persist.

- **Fix:** PlayerAdded connects resetPlayerTalk; resetPlayerTalk clears old speaker said/hold and last.
- **Test:** `scripts/test/test_npc_pass46_round07.py` failed first, then passed; proof in `captures/npc-audit-pass46/round-07/`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 08 - NpcTalk trigger sent lines = {} when linesFor failed, closing instead of speaking.

- **Fix:** trigger falls back to NpcTalk.DEFAULT when #lines == 0.
- **Test:** `scripts/test/test_npc_pass46_round08.py` failed first, then passed; proof in `captures/npc-audit-pass46/round-08/`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 09 - NpcTalk had no CharacterRemoving cleanup, so death or respawn kept the server talk hold and second press stale.

- **Fix:** CharacterRemoving hooks call resetPlayerTalk for new and existing players.
- **Test:** `scripts/test/test_npc_pass46_round09.py` failed first, then passed; proof in `captures/npc-audit-pass46/round-09/`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 10 - NpcTalk click host stayed in HGNPCWalker after collision group setup, outside the default query group.

- **Fix:** attachClick restores host.CollisionGroup to Default after host.CanQuery = true.
- **Test:** `scripts/test/test_npc_pass46_round10.py` failed first, then passed; proof in `captures/npc-audit-pass46/round-10/`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 11 - People stuck recovery on stairs or a slope teleported to the far waypoint target.Y.

- **Fix:** stuck recovery raycasts down at the step and snaps root Y to floor + 3.0 when normal.Y >= 0.7.
- **Test:** `scripts/test/test_npc_pass46_round11.py` failed first, then passed; proof in `captures/npc-audit-pass46/round-11/`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 12 - People walker stuck again and again nudged forever without respawning.

- **Fix:** stuckCycles increments per blocked cycle; after three cycles root respawns at target and index advances.
- **Test:** `scripts/test/test_npc_pass46_round12.py` failed first, then passed; proof in `captures/npc-audit-pass46/round-12/`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 13 - People blocked walker teleported four studs forward through a doorway, stall or the well.

- **Fix:** forward raycast sets blockedAhead; forward CFrame write runs only when not blockedAhead.
- **Test:** `scripts/test/test_npc_pass46_round13.py` failed first, then passed; proof in `captures/npc-audit-pass46/round-13/`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 14 - TownFolk findSpot stopped its outer ring at 20 studs and skipped a townsperson in a crowded spot.

- **Fix:** findSpot ring extends to 22.5, 25, 27.5 and 30 studs.
- **Test:** `scripts/test/test_npc_pass46_round14.py` failed first, then passed; proof in `captures/npc-audit-pass46/round-14/`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 15 - TownFolk clearOfDoors clearance was too narrow for wide door frames.

- **Fix:** clearOfDoors adds bodyClear and applies it over the old pinned clear line.
- **Test:** `scripts/test/test_npc_pass46_round15.py` failed first, then passed; proof in `captures/npc-audit-pass46/round-15/`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 16 - TownFolk clearAt treated a floor, stair tread or thin ramp under the feet as a blocking prop.

- **Fix:** clearAt ignores low top <= y + 0.75 and thin ground parts within 3 studs.
- **Test:** `scripts/test/test_npc_pass46_round16.py` failed first, then passed; proof in `captures/npc-audit-pass46/round-16/`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 17 - TownFolk loop corners had no floor-sampled points across slopes and stairs.

- **Fix:** start builds a dense section-sampled loopPath from floorAt points before walkLoop.
- **Test:** `scripts/test/test_npc_pass46_round17.py` failed first, then passed; proof in `captures/npc-audit-pass46/round-17/`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 18 - DeepWell start looked for Summon only under Portal step, so it stayed dead when buildPortal fell back to the model parent.

- **Fix:** start falls back to direct/recursive Summon lookup when Portal step lookup misses.
- **Test:** `scripts/test/test_npc_pass46_round18.py` failed first, then passed; proof in `captures/npc-audit-pass46/round-18/`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 19 - DeepWell girls faced away from the portal after the pinned initial stand.

- **Fix:** spawnGirls stands each girl again facing portalPoint; the pinned old stand line stays for compatibility.
- **Test:** `scripts/test/test_npc_pass46_round19.py` failed first, then passed; proof in `captures/npc-audit-pass46/round-19/`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 20 - DeepWell girl whose stand failed stayed in the spawn folder at the origin on repeat spawns.

- **Fix:** spawnGirls tracks standOk, destroys and unregisters a girl whose stand fails.
- **Test:** `scripts/test/test_npc_pass46_round20.py` failed first, then passed; proof in `captures/npc-audit-pass46/round-20/`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Close checks

- 20 fresh fail-first tests: `Ran 20 tests in 0.011s FAILED (failures=20)` on the pre-fix tree.
- Focused pass 46: `Ran 20 tests in 0.011s OK`.
- All NPC tests: `Ran 932 tests in 1.271s OK (skipped=172)`.
- BETA and map copies byte-identical for `TalkBox`, `NpcTalk`, `People`, `TownFolk` and `DeepWell`.
- 20 `npc pass 46` TEST ONLY ledger rows. Final count mirror 8929.
- `scripts/proof_ledger.py --check` and `scripts/queue_check.py` pass at close.
- No save, no publish, no Studio writes; SAVE-LOCK, Boofy 13 read-only files, protected `Pickaxe.luau`, `Tools.luau`, movement and mine untouched.

## Studio Play owed on TahaLaptop

1. Talk box over card reveal, ultimate cinema and open menus; Close, Escape, More on a long talk, talking to another NPC mid-dialog, walking away / dying.
2. NpcTalk prompt after leave/rejoin; NPC model removed while its talk is open; death/respawn resets server talk state.
3. People walkers on slopes/stairs, near doorways/stalls/well, repeated stuck respawn; talk prompt and ray hits still work with collision groups.
4. TownFolk crowded spot seats, wide doorway clearance, stair/ramp clearAt, dense loop heights.
5. DeepWell Summon after missing Portal step / failed or repeated Summon; both girls on the floor facing the portal across several spawns; failed stand cleanup.
