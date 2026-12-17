# MAP-AUDIT-20 pass 17 plan (2026-12-17)

Pass 17 is the next map audit after `docs/MAP-AUDIT-PASS16.md`. It has 20 fresh rounds; none repeats a pass 6 to pass 16 round or the floor/seam faults fixed in `96286ff7`. Every round is `TEST ONLY`: Studio is not reachable from this cloud chat, so 0 real Studio Play frames exist and 0 rounds are marked done.

The map audit looked at the rest of the map and the map-side stale pins left on current `main`: quest acceptance notice, GuidePanel deployment and shared guidebook data, HL/LM parity pins, RushHud guards, headless Shop shims, GemkinPanel redraw cleanup, TownFolk/People/CuttingHouse/Claim/RouteScan ground rays, CuttingHouse finite pay, RusticShapes/RusticFinish hidden old parts and climb decoration collision, TownDresser sash touch, Hoverboard finite health/walk/jump, TalkBox non-finite walk speed, CreatureShells duplicate neck pivot, and GearPanel bounded remote wait. Shared fixes were mirrored to `projects/hidden-gems/Server` and `projects/hidden-gems/Client`; the patched map `Guidance` copy received the same targeted notice fix while keeping its map guards. No Boofy read-only file, 5 protected R6 file, movement/pickaxe/lighting source, `SAVE-LOCK.md`, save or publish was touched. Other active chats' tests were left alone.

| round | fault | fix | tests and proof |
| --- | --- | --- | --- |
| 1 | `server/Guidance.luau`: `Guidance.accept` accepted a quest without a HUD notice, so the map HUD never showed `Quest accepted`. | Set `BETA_Toast` to `Quest accepted: <title>` and `BETA_ToastAt` to `os.clock()` before publish/advance; mirrored to the patched map `Guidance`. | `test_map_pass17_round1` 3 tests: source pins BETA and map, order before publish/advance, simulation. Studio Play frame owed. |
| 2 | BETA `GuidePanel` sat in `src/starter` but `default.project.json` builds only `FieldBag`; `GemkinGuidebook` and `GemkinPools` were missing from BETA shared, so the built tree had no guidebook and `test_project_tree` failed. | Moved `GuidePanel.luau` to `src/client`, copied `GemkinGuidebook.luau` and `GemkinPools.luau` into BETA shared, and synced the map `Client/GuidePanel.luau` copy. | `test_map_pass17_round2` 3 tests: client/starter layout, shared copies match map, project tree has no missing lookups. Studio Play frame owed. |
| 3 | `test_hl_lm_parity.py` pinned old counts (shared 39, client 43) and omitted real map differences (`HudLayout`, `Shop`, `DeepWellClient`, `GuidanceHud`, `HudButtons`, `MovePoseRunner`); starter `FieldBag` map copy is read-only and differs. | Updated counts to shared 41 and client 46, added the real map differences to `PATCHED`, and allowed the read-only `FieldBag` starter map copy to differ. After rebase, movement pass 19 synced `MovePoseRunner` so it was removed from `PATCHED`. | `test_map_pass17_round3` 3 tests: pins current, PATCHED equals actual differences, parity suite passes. Studio Play frame owed. |
| 4 | `client/RushHud.luau`: Round 14 sync lost the pass 15 finite `Rush_Left` guard and the `nowOpen ~= open` write guard. | Restored the finite guard before `math.floor` and the `if nowOpen ~= open then ... if open then drawLine() end end` guard; synced the map copy with EdgeMenu blocking kept; after rebase, synced the map copy to BETA with the walk-around pass 16 layout. | `test_map_pass17_round4` 3 tests: drawLine guard, refresh guard, map copy has both; old `test_map_pass15_round10` and `test_round6_audit` pass. Studio Play frame owed. |
| 5 | Headless Shop specs (`test_first_two_minutes_audit`, `test_map_pass3_round16`) did not provide the `GemGrowth` sibling required by `Shop.luau`, so both failed before the shop assertions. | Added a `GemGrowth` mock to both shims and replaced the `GemGrowth` require in the first-two-minutes spec. | `test_map_pass17_round5` 3 tests: both shims have GemGrowth, both existing Shop tests pass. Studio Play frame owed. |
| 6 | `client/GemkinPanel.luau`: `draw` destroyed only `Frame`/`TextButton` children, leaving the stale `Empty` TextLabel after a non-empty redraw. | Destroy every child except the `stack` UIListLayout; synced the map copy to BETA. | `test_map_pass17_round6` 3 tests: cleanup source, map copy matches, cleanup simulation. Studio Play frame owed. |
| 7 | `server/TownFolk.luau`: `floorAt` ignored `CanCollide` and `clearAt` counted non-colliding decor as blocking. | Added `RespectCanCollide`/`IgnoreWater` to `floorAt`; `clearAt` now blocks only collidable visible BaseParts. | `test_map_pass17_round7` 3 tests: floor flags, clear filter, map copy matches. Studio Play frame owed. |
| 8 | `server/People.luau`: `place` floor ray ignored `CanCollide`, so NPC feet could sit on non-colliding decor. | Added `params.RespectCanCollide = true` before the floor ray. | `test_map_pass17_round8` 3 tests: flag before ray, water ignore kept, map copy matches. Studio Play frame owed. |
| 9 | `server/CuttingHouse.luau`: `start` bench/approach and house-drop rays ignored `CanCollide`. | Added `RespectCanCollide` and `IgnoreWater` to the bench ray and `RespectCanCollide` to the drop ray. | `test_map_pass17_round9` 3 tests: both rays, guard/water kept, map copy matches. Studio Play frame owed. |
| 10 | `server/CuttingHouse.luau`: infinite Shards passed the cut guard, infinite Glimmer could reach `Wallet.add`, and a NaN `sellAll` limit behaved unpredictably. | Rejected +/-infinite Shards, sanitized Glimmer to a finite non-negative number, and made `sellAll` treat NaN/-infinity as 0 and +infinity/nil as unlimited. | `test_map_pass17_round10` 3 tests: Shards guard, Glimmer guard, sell-all limit simulation and map copy. Studio Play frame owed. |
| 11 | `server/RusticShapes.luau`: hidden old balls and cliff-garden moss crowns kept `CanCollide`, `CanQuery` and `CanTouch`. | Cleared all three flags in both hide paths before marking `HG_HidBy`. | `test_map_pass17_round11` 3 tests: cliff hide flags, main hide flags, map copy matches. Studio Play frame owed. |
| 12 | `server/RusticFinish.luau`: hidden old domes and sweep balls kept `CanCollide`, `CanQuery` and `CanTouch`. | Cleared all three flags in both hide paths. | `test_map_pass17_round12` 3 tests: dome hide flags, sweep hide flags, map copy matches. Studio Play frame owed. |
| 13 | `server/RusticFinish.luau`: climb decorations (rail returns, plank ends, deck roofs, roof posts) were built colliding and could snag feet on the route. | Built all climb decorative parts non-colliding; route parts and join names stay. | `test_map_pass17_round13` 3 tests: no colliding climb decoration, route joins kept, map copy matches. Studio Play frame owed. |
| 14 | `server/TownDresser.luau`: the accent sash left `CanTouch` at default true. | Set `sash.CanTouch = false` before parenting. | `test_map_pass17_round14` 3 tests: sash non-touching, other flags kept, map copy matches. Studio Play frame owed. |
| 15 | `server/Hoverboard.luau`: `equip` accepted NaN health, and saved/restored NaN WalkSpeed/JumpPower. | Added `finitePositive`; dead check now covers non-finite health; saved base/jump are sanitized and restore uses finite fallbacks. | `test_map_pass17_round15` 3 tests: health guard, base/jump sanitize, restore finite and map copy. Studio Play frame owed. |
| 16 | `client/TalkBox.luau`: `stopWalk` ignored a NaN WalkSpeed and could leave the player at 0 after close. | Added `finiteWalk` and `FALLBACK_WALK`; non-finite speed is stopped and restored to 16; finite positive speed is saved as before. | `test_map_pass17_round16` 3 tests: non-finite guard, give-walk-back kept, map copy matches. Studio Play frame owed. |
| 17 | `server/Claim.luau`: `scanSpots` ray ignored `CanCollide` and counted non-colliding tall decor as blocking. | Added `RespectCanCollide`/`IgnoreWater` to the scan ray and required `other.CanCollide` in the tall-part filter. | `test_map_pass17_round17` 3 tests: ray flags, tall filter, map copy matches. Studio Play frame owed. |
| 18 | `server/RouteScan.luau`: route cell rays ignored `CanCollide`, so decor could read as walkable ground. | Added `RespectCanCollide` and `IgnoreWater` to the cell ray params. | `test_map_pass17_round18` 3 tests: ray flags, gap-share guard kept, map copy matches. Studio Play frame owed. |
| 19 | `server/CreatureShells.luau`: `build` created a second `NeckPivot`/`HeadTurn` and welds on an already-shelled model. | `build` returns nil when `NeckPivot` exists; `start` skips models that already have one. | `test_map_pass17_round19` 3 tests: build guard, start skip, map copy matches. Studio Play frame owed. |
| 20 | `client/GearPanel.luau`: `findWait` looped forever if `GearRemotes` never appeared. | Bounded the wait to 30 tries, warned and returned nil; the script returns early with `GearPanel: no GearRemotes`. | `test_map_pass17_round20` 3 tests: bounded wait, early return, map copy matches. Studio Play frame owed. |

## Pass 17 rules

- Pull `main` and take the next free pass number; pass 17 was free after `docs/MAP-AUDIT-PASS16.md`.
- 20 fresh rounds, each with a test written and failing first against the old source, a real source fix, a passing focused test, proof in this file and a `pending` `TEST ONLY` row in `docs/PROOF-LEDGER.md`.
- No round repeats the floor/seam faults fixed in `96286ff7` or passes 6 to 16; no round is marked done until real Studio Play frames exist.
- No Boofy read-only file, 5 protected R6 file, movement/pickaxe/lighting source or `SAVE-LOCK.md` was edited; no save or publish.
- Each push posts a `FROM: BUCK` heading on `BOARD-BUFFY.md` with a topic starting `claim holds;`, dated Central time at the top of the board.

## Round record

| round | status | tests | Studio Play frame |
| --- | --- | --- | --- |
| 1 | FIXED test-only | `test_map_pass17_round1` 3 pass | owed |
| 2 | FIXED test-only | `test_map_pass17_round2` 3 pass | owed |
| 3 | FIXED test-only | `test_map_pass17_round3` 3 pass | owed |
| 4 | FIXED test-only | `test_map_pass17_round4` 3 pass | owed |
| 5 | FIXED test-only | `test_map_pass17_round5` 3 pass | owed |
| 6 | FIXED test-only | `test_map_pass17_round6` 3 pass | owed |
| 7 | FIXED test-only | `test_map_pass17_round7` 3 pass | owed |
| 8 | FIXED test-only | `test_map_pass17_round8` 3 pass | owed |
| 9 | FIXED test-only | `test_map_pass17_round9` 3 pass | owed |
| 10 | FIXED test-only | `test_map_pass17_round10` 3 pass | owed |
| 11 | FIXED test-only | `test_map_pass17_round11` 3 pass | owed |
| 12 | FIXED test-only | `test_map_pass17_round12` 3 pass | owed |
| 13 | FIXED test-only | `test_map_pass17_round13` 3 pass | owed |
| 14 | FIXED test-only | `test_map_pass17_round14` 3 pass | owed |
| 15 | FIXED test-only | `test_map_pass17_round15` 3 pass | owed |
| 16 | FIXED test-only | `test_map_pass17_round16` 3 pass | owed |
| 17 | FIXED test-only | `test_map_pass17_round17` 3 pass | owed |
| 18 | FIXED test-only | `test_map_pass17_round18` 3 pass | owed |
| 19 | FIXED test-only | `test_map_pass17_round19` 3 pass | owed |
| 20 | FIXED test-only | `test_map_pass17_round20` 3 pass | owed |

## Round log

### Round 1

- **Owner:** `projects/hidden-gems-beta/src/server/Guidance.luau` and `projects/hidden-gems/Server/Guidance.luau`
- **Roasted:** Accepting a quest gave no HUD notice.
- **Fixed:** Set `BETA_Toast` and `BETA_ToastAt` on accept before publish/advance.
- **Verified:** `test_map_pass17_round1` 3 tests pass; Studio Play frame owed.

### Round 2

- **Owner:** `projects/hidden-gems-beta/src/client/GuidePanel.luau`, `src/shared/GemkinGuidebook.luau`, `src/shared/GemkinPools.luau`, `projects/hidden-gems/Client/GuidePanel.luau`
- **Roasted:** GuidePanel was unbuilt in starter and its shared data modules were missing from BETA.
- **Fixed:** Moved GuidePanel to client, added shared modules, synced map copy.
- **Verified:** `test_map_pass17_round2` 3 tests pass; Studio Play frame owed.

### Round 3

- **Owner:** `scripts/test/test_hl_lm_parity.py`
- **Roasted:** Parity counts and PATCHED sets were stale; read-only FieldBag map copy differs.
- **Fixed:** Updated counts/PATCHED and allowed the read-only FieldBag starter copy to differ; after rebase, removed `MovePoseRunner` from `PATCHED` because movement pass 19 synced its map copy.
- **Verified:** `test_map_pass17_round3` 3 tests pass; Studio Play frame owed.

### Round 4

- **Owner:** `projects/hidden-gems-beta/src/client/RushHud.luau` and `projects/hidden-gems/Client/RushHud.luau`
- **Roasted:** Pass 15 finite and write guards were lost in the Round 14 sync.
- **Fixed:** Restored both guards and synced the map copy with EdgeMenu blocking; after rebase, synced the map copy to BETA with the walk-around pass 16 layout.
- **Verified:** `test_map_pass17_round4` 3 tests pass; Studio Play frame owed.

### Round 5

- **Owner:** `scripts/test/test_first_two_minutes_audit.py`, `scripts/test/test_map_pass3_round16.py`
- **Roasted:** Headless Shop shims lacked `GemGrowth`.
- **Fixed:** Added GemGrowth mocks to both shims.
- **Verified:** `test_map_pass17_round5` 3 tests pass; Studio Play frame owed.

### Round 6

- **Owner:** `projects/hidden-gems-beta/src/client/GemkinPanel.luau` and `projects/hidden-gems/Client/GemkinPanel.luau`
- **Roasted:** Stale `Empty` label survived a non-empty redraw.
- **Fixed:** Destroy all children except the UIListLayout; synced map copy.
- **Verified:** `test_map_pass17_round6` 3 tests pass; Studio Play frame owed.

### Round 7

- **Owner:** `projects/hidden-gems-beta/src/server/TownFolk.luau` and `projects/hidden-gems/Server/TownFolk.luau`
- **Roasted:** Floor ray ignored `CanCollide`; clearance counted non-colliding decor.
- **Fixed:** Added `RespectCanCollide`/`IgnoreWater` and filtered clearance to collidable visible parts.
- **Verified:** `test_map_pass17_round7` 3 tests pass; Studio Play frame owed.

### Round 8

- **Owner:** `projects/hidden-gems-beta/src/server/People.luau` and `projects/hidden-gems/Server/People.luau`
- **Roasted:** NPC floor ray ignored `CanCollide`.
- **Fixed:** Added `params.RespectCanCollide = true`.
- **Verified:** `test_map_pass17_round8` 3 tests pass; Studio Play frame owed.

### Round 9

- **Owner:** `projects/hidden-gems-beta/src/server/CuttingHouse.luau` and `projects/hidden-gems/Server/CuttingHouse.luau`
- **Roasted:** CuttingHouse start rays ignored `CanCollide`.
- **Fixed:** Added `RespectCanCollide`/`IgnoreWater` to both rays.
- **Verified:** `test_map_pass17_round9` 3 tests pass; Studio Play frame owed.

### Round 10

- **Owner:** `projects/hidden-gems-beta/src/server/CuttingHouse.luau` and `projects/hidden-gems/Server/CuttingHouse.luau`
- **Roasted:** Infinite Shards/Glimmer and NaN sell-all limit were accepted.
- **Fixed:** Finite guards for Shards/Glimmer and sanitized sell-all cap.
- **Verified:** `test_map_pass17_round10` 3 tests pass; Studio Play frame owed.

### Round 11

- **Owner:** `projects/hidden-gems-beta/src/server/RusticShapes.luau` and `projects/hidden-gems/Server/RusticShapes.luau`
- **Roasted:** Hidden old balls and cliff moss kept collision/query/touch.
- **Fixed:** Cleared all three flags in both hide paths.
- **Verified:** `test_map_pass17_round11` 3 tests pass; Studio Play frame owed.

### Round 12

- **Owner:** `projects/hidden-gems-beta/src/server/RusticFinish.luau` and `projects/hidden-gems/Server/RusticFinish.luau`
- **Roasted:** Hidden old domes and sweep balls kept collision/query/touch.
- **Fixed:** Cleared all three flags in both hide paths.
- **Verified:** `test_map_pass17_round12` 3 tests pass; Studio Play frame owed.

### Round 13

- **Owner:** `projects/hidden-gems-beta/src/server/RusticFinish.luau` and `projects/hidden-gems/Server/RusticFinish.luau`
- **Roasted:** Climb decorations collided and could snag feet.
- **Fixed:** Built all climb decorative parts non-colliding.
- **Verified:** `test_map_pass17_round13` 3 tests pass; Studio Play frame owed.

### Round 14

- **Owner:** `projects/hidden-gems-beta/src/server/TownDresser.luau` and `projects/hidden-gems/Server/TownDresser.luau`
- **Roasted:** Accent sash could touch-trigger.
- **Fixed:** Set `sash.CanTouch = false`.
- **Verified:** `test_map_pass17_round14` 3 tests pass; Studio Play frame owed.

### Round 15

- **Owner:** `projects/hidden-gems-beta/src/server/Hoverboard.luau` and `projects/hidden-gems/Server/Hoverboard.luau`
- **Roasted:** NaN health mounted and NaN walk/jump restored.
- **Fixed:** Added finite health check and finite base/jump sanitization.
- **Verified:** `test_map_pass17_round15` 3 tests pass; Studio Play frame owed.

### Round 16

- **Owner:** `projects/hidden-gems-beta/src/client/TalkBox.luau` and `projects/hidden-gems/Client/TalkBox.luau`
- **Roasted:** NaN WalkSpeed was not stopped or restored safely.
- **Fixed:** Added `finiteWalk`/`FALLBACK_WALK` handling.
- **Verified:** `test_map_pass17_round16` 3 tests pass; Studio Play frame owed.

### Round 17

- **Owner:** `projects/hidden-gems-beta/src/server/Claim.luau` and `projects/hidden-gems/Server/Claim.luau`
- **Roasted:** Claim scan ray ignored `CanCollide`; tall decor blocked plots.
- **Fixed:** Added `RespectCanCollide`/`IgnoreWater` and collidable tall filter.
- **Verified:** `test_map_pass17_round17` 3 tests pass; Studio Play frame owed.

### Round 18

- **Owner:** `projects/hidden-gems-beta/src/server/RouteScan.luau` and `projects/hidden-gems/Server/RouteScan.luau`
- **Roasted:** Route cell ray ignored `CanCollide`.
- **Fixed:** Added `RespectCanCollide`/`IgnoreWater`.
- **Verified:** `test_map_pass17_round18` 3 tests pass; Studio Play frame owed.

### Round 19

- **Owner:** `projects/hidden-gems-beta/src/server/CreatureShells.luau` and `projects/hidden-gems/Server/CreatureShells.luau`
- **Roasted:** Already-shelled creatures got duplicate NeckPivot/HeadTurn.
- **Fixed:** Build returns nil and start skips models with `NeckPivot`.
- **Verified:** `test_map_pass17_round19` 3 tests pass; Studio Play frame owed.

### Round 20

- **Owner:** `projects/hidden-gems-beta/src/client/GearPanel.luau` and `projects/hidden-gems/Client/GearPanel.luau`
- **Roasted:** `findWait` hung forever without `GearRemotes`.
- **Fixed:** Bounded wait to 30 tries, warned and returned nil; script returns early.
- **Verified:** `test_map_pass17_round20` 3 tests pass; Studio Play frame owed.

## Close-out (plan side)

- **Attempted:** 20 rounds. **Fixed test-only:** 20 (rounds 1 to 20). **Skipped:** 0. **Done:** 0. **Real Studio Play frames:** 0.
- **Failing first:** all 20 test files ran against the old source as 60 tests with 41 failures; after fixes all 60 pass, 0 fail, 0 skip.
- **Focused checks:** `test_map_pass17_round1` to `round20` = 60 pass. All `test_map_pass*.py` = 1006 pass. Related old map tests (`test_talk_box`, `test_tree_canopy`, `test_round6_props`, `test_finish_repair`) = 45 pass. `test_all_luau_parse` checked 150 BETA source files with 0 syntax errors. Old map pins updated for the new Hoverboard sanitized base/jump lines (`test_map_pass2_round11`); after rebase onto map walk-around pass 16 and movement pass 19 follow-up, the RushHud map copy was synced to BETA with the walk-around layout, `test_c_stance_key`/`test_round3_audit` already match current main (dash J, boost L, Q only TakePrompt), and `test_hl_lm_parity`/`test_map_pass17_round3` drop `MovePoseRunner` after its map copy was synced.
- **Ledger and mirrors:** `python3 scripts/proof_ledger.py --check` passes with **0 PLAY FRAME, 4 PC ONLY, 783 TEST ONLY** rows (20 new pass 17 rows, all `pending` / `TEST ONLY`). `python3 scripts/maintain.py --write --ack-source --tests 3367` mirrors **3367** tests in `README.md` and `projects/hidden-gems/progress.json`; `--check --tests 3367` passes.
- **Full suite on rebased `main`:** `Ran 3367 tests in 128.198s`, `FAILED (failures=11, errors=1, skipped=308)`; **0 map-side failures**. Rebased onto map walk-around pass 16 and movement pass 19 follow-up; the RushHud map copy was synced to BETA with the walk-around layout, and `test_c_stance_key`/`test_round3_audit` already match current main (dash J, boost L, Q only TakePrompt). Remaining **11 failures + 1 error**, all outside pass 17 and left for their owners: movement side 1 (`test_movement_pass19` round 20 report count pin 3327 vs live mirror 3367); old proof/save rows 9 (`test_proof_contract` 8 named old commits and `test_save_gap` BETA v300 hash `30fd8b5` missing from this repo); board/timezone 1 (`test_standing_rules`: `BOARD-BOOFY.md` 00:20 heading old against queued work); environment error 1 (`test_card_render`: no DejaVu fonts on this VM).
- **Prohibited files:** none of Boofy's 13 read-only files, none of the 5 protected R6 files, no movement/pickaxe/lighting source, `SAVE-LOCK.md`, `BOARD-BOOFY.md`, save or publish touched. Other chats' tests were left alone. The read-only `FieldBag` map copy was not edited; the parity test now records that difference.
- **Needs:** Master's PC Studio Play frames for all 20 pass 17 rounds and all earlier `TEST ONLY` rounds (passes 7 to 16 and `96286ff7`; no round is done until real frames exist).

## TahaLaptop Play checklist (exact, BETA plus HL/LM shared map places)

1. **Quest accept notice (round 1):** accept a quest at the board; a `Quest accepted: ...` notice appears on the HUD and the quest shows on the left tracker.
2. **GuidePanel (round 2):** the GUIDE button opens the guidebook panel in BETA and the map places; floor pages load from GemkinGuidebook/GemkinPools; no missing-module error.
3. **Map parity (round 3):** walk BETA and the shared HL/LM places; guidebook, HUD and FieldBag still load; no missing script or duplicate UI.
4. **RushHud (round 4):** open Seam Rush and carry a heavy core; banner and carry line show normal values, hide under EdgeMenu/guide, and do not overlap at 320 px.
5. **Shop (round 5):** open the shop; Stone Pickaxe row still shows 250 Shards + 20 Glimmer and buys once; no GemGrowth error in Output.
6. **GemkinPanel (round 6):** open Gemkin with no copies, close, then open with copies; the old `No Gemkin yet` line is gone and rows are clean.
7. **TownFolk (round 7):** walk the town; NPCs stand on solid street/deck, not on leaves or decor; no NPC in a prop.
8. **People (round 8):** check standing and walking NPC feet on solid ground; no float on non-colliding decor.
9. **CuttingHouse placement (round 9):** walk to the cutting bench; bench and house sit on the plaza solid surface, not on decor.
10. **CuttingHouse pay (round 10):** cut a normal core and sell all; Shards/Glimmer pay once, no infinite/NaN wallet, normal cut still saves.
11. **RusticShapes hidden parts (round 11):** walk through old hidden crown/ball and cliff-garden moss footprints; no invisible blocks or query/touch snags.
12. **RusticFinish hidden parts (round 12):** walk through old hidden dome/sweep ball footprints; no invisible blocks or query/touch snags.
13. **RusticFinish climb (round 13):** walk the bridge planks and decks; rail returns, plank ends, deck roofs and roof posts do not snag feet.
14. **TownDresser sash (round 14):** touch/brush NPC sashes; no touch-trigger or physics nudge.
15. **Hoverboard (round 15):** mount/dismount alive; dead or NaN-health character is refused; walk/jump speed restores to finite values.
16. **TalkBox (round 16):** talk to an NPC while walking; speed stops and restores; a non-finite WalkSpeed is stopped and restored to 16, not left at 0.
17. **Claim plots (round 17):** claim plots land on solid ground, not decor; tall non-colliding decor does not block a plot.
18. **RouteScan (round 18):** route scan reports real ground gaps, not decor; no slabs placed on non-colliding decoration.
19. **CreatureShells (round 19):** reload/rejoin; each creature has one NeckPivot/HeadTurn, no duplicate head welds.
20. **GearPanel (round 20):** open Gear with normal remotes; panel opens; if GearRemotes is absent, Output warns once and the script returns instead of hanging.
21. **Earlier `96286ff7` and pass 16 checks (still owed):** walk seams on timber `-34`, dark `-76` and vault `-118`; walk through decay shards/cracks/core faces; walk rails/sleepers/cart and vault arena; break the starter rock and confirm `CorePop`; walk vault/surface patch routes; spawn/door/fall rescue/portal/vault dressing/find plinths/mine air/rush vein/area lights from pass 16.
22. **Proof to bring back:** real Studio Play frames/clips for all 20 pass 17 rounds and the earlier checks, the exact place/version walked, and any `[Guide]`/`[Cutting]`/`[Folk]`/`[Route]` output lines. Until then pass 17 and passes 7 to 16 stay `TEST ONLY`.
