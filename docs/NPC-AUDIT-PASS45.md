# NPC audit - pass 45 on the v794 baseline (2026-12-18, BUCK)

**Status: CLOSED on the repo side - TEST ONLY, 0 Studio Play frames.** No save, no publish. No Studio writes.
`SAVE-LOCK.md` read only, never edited. Pass 45 keeps R6 only, joint `C0` only, never `Right Shoulder.Transform`, no R15, no Boofy read-only file edit and no other lane edit.
Pass 27 to 44 guards and the NPC Play fault fixes (`0a85ff126`) remain intact. No townsperson outfit was changed to uniform black; that decision stays with the owner.

Pass 44 closed on main at `928ac15dc`. This pass started on `71de6f4ff` (newest origin/main at start). Fix and test commit `cd40963a5`. Origin/main moved during the pass to `08ead204c` (map round 20, pickaxe feel pass 75, card audit pass 43 close-out) and was merged keeping both sides in `14a87593b`; origin/main then moved to `af852372a` (map audit pass 43, card audit pass 44) and was merged keeping both sides in `ed5033627`. Final count mirror 8809.

## What pass 45 adds

20 fresh play-facing NPC fault rounds, not pcall guards.

| Round | File | Play-facing fault | Fix |
|---|---|---|---|
| 1 | TalkBox | long lines wrapped at a fixed 20 px height and clipped | rows set TextWrapped = false and TextScaled = true inside the size constraint |
| 2 | TalkBox | third row ran under the More button | third row uses -62 width; rows 1 and 2 keep -24 |
| 3 | TalkBox | shortName appended ellipsis after the cap, making 21 chars | re-clip the cut to MAX_NAME - 3 before the ellipsis |
| 4 | TalkBox | speaker label had no scale limit under Close | TextScaled = true plus UITextSizeConstraint MaxTextSize TEXT |
| 5 | TalkBox | GearGui was missing from panel list, box stayed open over gear | GearGui added to panels |
| 6 | TalkBox | disabled ScreenGui with a visible tall child counted as open | check gui.Enabled ~= false before the descendant scan |
| 7 | NpcTalk | failed prompt still counted totalPrompts and dressed the model | continue when prompt is nil, before the counter and wiring |
| 8 | NpcTalk | uppercase legacy PersonId skipped NAMES and showed raw model name | lowercase fallback lookup in nameFor |
| 9 | People | place accepted steep wall/prop edge hits and floated NPCs | require hit.Normal.Y >= 0.7 |
| 10 | People | walkers set every part CanCollide false and fell through the floor | restore CanCollide = true on Left Leg and Right Leg |
| 11 | People | walkers would block players and each other | HGNPCWalker/HGPlayer collision groups: world true, walker-walker false, walker-player false; tag players |
| 12 | People | place ray hit other NPCs and stacked walkers | ignore tracked models and TownFolk/DeepWellGirls folders in the ray filter |
| 13 | People | stuck teleport set root Y to target.Y + 2.6 and floated | teleport at target.Y |
| 14 | TownFolk | floorAt accepted steep edges and placed NPCs on them | reject hit.Normal.Y < 0.7 |
| 15 | TownFolk | refused walkLoop left the walker unplaced at the origin | check People.tracked for the walking entry, fall back to People.stand(model, look) |
| 16 | TownFolk | stationary findSpot error aborted the whole town build | pcall findSpot and skip that person cleanly |
| 17 | TownFolk | fallback ring stopped at 15 studs and skipped crowded spots | add 17.5 and 20 stud rings |
| 18 | DeepWell | girls spawned floating over missing floor | floor raycast with flat-normal guard; skip and destroy if none; snap spot Y |
| 19 | DeepWell | portal prompt had no parent when Portal step was missing | parent prompt to the portal model as fallback |
| 20 | DeepWell | girls attached to nil when the girls folder failed to build | return early when folder is nil |

## Rounds

## Round 01 - TalkBox long lines wrap and clip

- **Fault:** TalkBox rows set `TextWrapped = true` at a fixed 20 px height, so a 46-character line wrapped and was clipped.
- **Fix:** rows set `TextWrapped = false` and `TextScaled = true` inside the existing `UITextSizeConstraint`.
- **Test:** `scripts/test/test_npc_pass45_round01.py` failed first, then passed; proof in `captures/npc-audit-pass45/round-01/`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 02 - TalkBox third row sits under the More button

- **Fault:** the third row spanned the full -24 width under the More button.
- **Fix:** the third row uses `UDim2.new(1, -62, 0, 20)`; rows 1 and 2 keep -24.
- **Test:** `scripts/test/test_npc_pass45_round02.py` failed first, then passed; proof in `captures/npc-audit-pass45/round-02/`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 03 - TalkBox shortName adds ellipsis past the name cap

- **Fault:** `shortName` clipped to `MAX_NAME` 18 and then appended three dots, making 21 characters.
- **Fix:** re-clip the cut to `MAX_NAME - 3` before appending the ellipsis.
- **Test:** `scripts/test/test_npc_pass45_round03.py` failed first, then passed; proof in `captures/npc-audit-pass45/round-03/`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 04 - TalkBox speaker header has no scale limit under Close

- **Fault:** the speaker label had no `TextScaled` or size constraint, so long uppercase names spilled under Close.
- **Fix:** set `who.TextScaled = true` and add a `UITextSizeConstraint` with `MaxTextSize = TEXT`.
- **Test:** `scripts/test/test_npc_pass45_round04.py` failed first, then passed; proof in `captures/npc-audit-pass45/round-04/`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 05 - TalkBox stays open over the gear panel

- **Fault:** the panel list had `HG_Bag`, `HG_Gems` and `HG_Shop` but not `GearGui`, so the talk box stayed open over gear.
- **Fix:** add `GearGui` to the panels list.
- **Test:** `scripts/test/test_npc_pass45_round05.py` failed first, then passed; proof in `captures/npc-audit-pass45/round-05/`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 06 - TalkBox treats a disabled ScreenGui as open

- **Fault:** `panelOpen` scanned a disabled ScreenGui and returned true from a visible tall child, closing the talk box wrongly.
- **Fix:** check `gui.Enabled` and skip the descendant scan when `Enabled == false`.
- **Test:** `scripts/test/test_npc_pass45_round06.py` failed first, then passed; proof in `captures/npc-audit-pass45/round-06/`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 07 - NpcTalk counts and wires a model with no prompt

- **Fault:** when prompt creation failed, `NpcTalk.start` kept going with `prompt` nil and still counted it.
- **Fix:** `continue` when `prompt` is nil, before `totalPrompts` and wiring.
- **Test:** `scripts/test/test_npc_pass45_round07.py` failed first, then passed; proof in `captures/npc-audit-pass45/round-07/`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 08 - NpcTalk shows raw model name for uppercase PersonId

- **Fault:** `nameFor` looked up `NAMES` only with raw `PersonId`, so a legacy uppercase value skipped the known name.
- **Fix:** retry with `string.lower(trim(personId))` and return the known name.
- **Test:** `scripts/test/test_npc_pass45_round08.py` failed first, then passed; proof in `captures/npc-audit-pass45/round-08/`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 09 - People.place floats NPCs on steep edges

- **Fault:** `place` accepted any floor ray hit within four studs, including a steep wall or prop side.
- **Fix:** require `hit.Normal.Y >= 0.7`.
- **Test:** `scripts/test/test_npc_pass45_round09.py` failed first, then passed; proof in `captures/npc-audit-pass45/round-09/`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 10 - People walkers fall through the floor

- **Fault:** `walkLoop` set `CanCollide = false` on every part, including both legs, so a walker had no collider underneath.
- **Fix:** restore `CanCollide = true` on `Left Leg` and `Right Leg` after the non-colliding loop.
- **Test:** `scripts/test/test_npc_pass45_round10.py` failed first, then passed; proof in `captures/npc-audit-pass45/round-10/`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 11 - People walkers block players and each other

- **Fault:** with legs colliding, walkers would block player characters and other walkers on the path.
- **Fix:** register `HGNPCWalker` and `HGPlayer` PhysicsService groups; walker-world collidable true, walker-walker false, walker-player false; tag walkers and player characters.
- **Test:** `scripts/test/test_npc_pass45_round11.py` failed first, then passed; proof in `captures/npc-audit-pass45/round-11/`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 12 - People.place stacks walkers on other NPCs

- **Fault:** `place` excluded only the model being placed from its ray filter, so it could hit another walker's legs or an NPC folder.
- **Fix:** ignore other tracked models plus the `TownFolk` and `DeepWellGirls` folders in `FilterDescendantsInstances`.
- **Test:** `scripts/test/test_npc_pass45_round12.py` failed first, then passed; proof in `captures/npc-audit-pass45/round-12/`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 13 - People stuck teleport floats 2.6 studs up

- **Fault:** after repeated nudges the stuck teleport set root Y to `target.Y + 2.6`, leaving the walker floating.
- **Fix:** teleport at `target.Y`.
- **Test:** `scripts/test/test_npc_pass45_round13.py` failed first, then passed; proof in `captures/npc-audit-pass45/round-13/`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 14 - TownFolk floorAt accepts steep edges

- **Fault:** `floorAt` accepted any ray hit in range, including steep walls and prop sides.
- **Fix:** read `hit.Normal` and return nil when `normal.Y < 0.7`.
- **Test:** `scripts/test/test_npc_pass45_round14.py` failed first, then passed; proof in `captures/npc-audit-pass45/round-14/`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 15 - TownFolk leaves refused loop walker at origin

- **Fault:** when `People.walkLoop` refused a loop, the loop branch did nothing and the walker stayed unplaced at the origin.
- **Fix:** check `People.tracked` for the model with waypoints; if not walking, call `People.stand(model, look)`.
- **Test:** `scripts/test/test_npc_pass45_round15.py` failed first, then passed; proof in `captures/npc-audit-pass45/round-15/`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 16 - TownFolk aborts build on stationary findSpot error

- **Fault:** the stationary `findSpot` call was unprotected and could abort the whole town build.
- **Fix:** wrap it in pcall and set `sx, sz` nil on failure so the build skips that person cleanly.
- **Test:** `scripts/test/test_npc_pass45_round16.py` failed first, then passed; proof in `captures/npc-audit-pass45/round-16/`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 17 - TownFolk ring skips NPCs in a crowded plaza

- **Fault:** the fallback ring stopped at 15 studs, so a crowded plaza skipped people with clear ground nearby.
- **Fix:** add 17.5 and 20 stud offsets in the same cardinal and diagonal pattern.
- **Test:** `scripts/test/test_npc_pass45_round17.py` failed first, then passed; proof in `captures/npc-audit-pass45/round-17/`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 18 - DeepWell girls spawn floating over missing floor

- **Fault:** `spawnGirls` used fixed offsets without checking floor, so a missing tile left the girl floating.
- **Fix:** raycast floor under each spot with a flat-normal guard, skip and destroy the model if none, and snap spot Y to the floor.
- **Test:** `scripts/test/test_npc_pass45_round18.py` failed first, then passed; proof in `captures/npc-audit-pass45/round-18/`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 19 - DeepWell portal prompt dies without Portal step

- **Fault:** the portal prompt was parented only to the `Portal step` part; if that part was missing, the prompt had no parent.
- **Fix:** parent the still-unparented prompt to the portal model as fallback.
- **Test:** `scripts/test/test_npc_pass45_round19.py` failed first, then passed; proof in `captures/npc-audit-pass45/round-19/`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Round 20 - DeepWell girls attach to nil without folder

- **Fault:** when the `DeepWellGirls` folder failed to build, `spawnGirls` still stored girls with Parent nil.
- **Fix:** return early when folder is nil, before spots and the girl loop.
- **Test:** `scripts/test/test_npc_pass45_round20.py` failed first, then passed; proof in `captures/npc-audit-pass45/round-20/`.
- **Proof:** TEST ONLY, 0 Studio Play frames.

## Checks

- Failing first on pre-fix source: `Ran 20 tests in 0.015s FAILED (failures=20)`.
- Focused pass 45 after fix: `Ran 20 tests in 0.012s OK`.
- All NPC tests after fix: `Ran 912 tests in 1.065s OK (skipped=172)` on this VM.
- BETA/map copies for all five changed files byte-identical with `cmp`.
- Proof under `captures/npc-audit-pass45/round-01..20/` with root logs.
- 20 `npc pass 45` TEST ONLY ledger rows. Final count mirror 8809.
- `scripts/proof_ledger.py --check` and `scripts/queue_check.py` pass at close.
- Origin/main `08ead204c` merged keeping both sides in `14a87593b` (map round 20, pickaxe feel pass 75, card audit pass 43 kept); final origin/main `af852372a` merged keeping both sides in `ed5033627` (map audit pass 43, card audit pass 44 kept).

## Studio Play checks owed (TEST ONLY, 0 Studio Play frames)

- Talk box: long 3-line dialog on a narrow and a wide viewport; confirm all lines stay one row and inside the box, row 3 clears More, long speaker names do not run under Close, and the box closes over the gear panel and does not close on a disabled panel.
- Town: watch walkers on their loops; confirm no one falls through the floor, no walker blocks the player or another walker, no one stands at the origin or floats after a stuck nudge, and crowded spots still seat everyone.
- Deep Well: confirm both girls stand on the floor facing the portal, the Summon prompt works, and no errors print when loading or talking.
- Check Output for any NpcTalk or People errors while walking and talking to several NPCs.
