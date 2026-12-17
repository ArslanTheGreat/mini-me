# MAP-AUDIT-20 pass 16 plan (2026-12-17)

Pass 16 is the next map audit after `docs/MAP-AUDIT-PASS15.md` and the floor/seam fixes at `96286ff7`. It has 20 fresh rounds; none repeats a pass 6 to pass 15 round or the floor/seam faults already fixed in `96286ff7`. Every round is `TEST ONLY`: Studio is not reachable from this cloud chat, so 0 real Studio Play frames exist and 0 rounds are marked done.

The map audit looked at the rest of the map: spawn, travel doors, rescue ground, the Deep Well portal and runes, ore node grades, seam walking bounds, vault dressing and the narrow vault room, rustics (look, hidden old trees/rocks), quest board/NPC retry, guidance saves and ticks, find plinths and rebuilds, mine air effects, rush vein height, and area-light rig checks. Shared fixes were mirrored to `projects/hidden-gems/Server`; the patched HL/LM copies of `ServerGuard`, `FallSave`, `Guidance` and `GirlCards` received the same targeted fixes while keeping their map guards. No Boofy read-only file, 5 protected R6 file, movement/pickaxe source, `SAVE-LOCK.md`, save or publish was touched. Other active chats' tests were left alone.

| round | fault | fix | tests and proof |
| --- | --- | --- | --- |
| 1 | `server/ServerGuard.luau`: both spawn levelling rays ignored `CanCollide`, so invisible decoration could become the floor; the spawn plate was not explicitly queryable/non-touching. | Added `params.RespectCanCollide = true` to the shared spawn params and made `HG_SpawnFloor` queryable and non-touching. Mirrored to the map `ServerGuard`. | `test_map_pass16_round1` 3 tests: source pins the ray params and both rays, plate flags; simulation skips non-colliding decor. Studio Play frame owed. |
| 2 | `server/TravelDoors.luau`: `groundAt` rays ignored `CanCollide`, so door feet and arrival points could sit on non-colliding decor above the street. | Added `ray.RespectCanCollide = true` after the exclusion list and before the ground ray. Mirrored to the map copy. | `test_map_pass16_round2` 3 tests: source pins the ray flag before the cast and the exclusions; simulation picks the real floor. Studio Play frame owed. |
| 3 | `server/FallSave.luau`: the remembered-ground ray used shared `params` without `RespectCanCollide`, recording decoration as rescue ground. | Added `params.RespectCanCollide = true` in the shared raycast params; the rescue overlap column already respected it. Mirrored to the patched map copy. | `test_map_pass16_round3` 3 tests: source pins the flag before the remembered ray and keeps the overlap guard. Studio Play frame owed. |
| 4 | `server/DeepWell.luau`: the 13x13 `Portal face` and four `Rune` cubes kept default collision/query/touch on the portal step. | Made the portal face and runes non-colliding, non-queryable and non-touchable; ring stone, feet and step stay solid. Mirrored to the map copy. | `test_map_pass16_round4` 3 tests: source pins all three flags on face and runes and checks the ring/step stay solid. Studio Play frame owed. |
| 5 | `server/DeepWell.luau`: `addDust` passed a NaN or infinite amount into `math.floor` and `Wallet.add`. | Added a `tonumber` and finite guard at the top of `addDust`; bad amounts return the current balance without paying. Mirrored to the map copy. | `test_map_pass16_round5` 3 tests: source pins the guard before profile/floor; simulation rejects NaN/infinity and pays finite amounts. Studio Play frame owed. |
| 6 | `server/OreNodes.luau`: `dress` overwrote map-authored `Hits` with `Config.seamHits`, and `start` assigned letters in unsorted `GetChildren()` order. | Kept an existing `Hits` attribute and sorted model children by name before grading. Mirrored to the map copy. | `test_map_pass16_round6` 3 tests: source pins conditional Hits and sorted grading; simulation keeps authored Hits and assigns letters in name order. Studio Play frame owed. |
| 7 | `server/SeamWalk.luau`: `clamp` used unvalidated home/range, so a NaN or infinite home/range produced NaN steps; `next`/`pullOut` could return non-finite points. | Added a finite helper; sanitized home, range, positions, need and clamp inputs in `clamp`, `next` and `pullOut`. Mirrored to the map copy. | `test_map_pass16_round7` 3 tests: source pins the helper and sanitizers in clamp/next/pullOut; simulation returns finite points. Studio Play frame owed. |
| 8 | `server/VaultDress.luau`: dressing built at `floorY = -117` while the vault floor top is `-118`, floating pack stones, props, sacks, rail and lantern one stud. | Changed the dressing floor to `-118`, matching `VillageCavern`'s vault tier. Mirrored to the map copy. | `test_map_pass16_round8` 3 tests: source pins `-118` and no old `-117`; simulation checks sack/cart bottom heights. Studio Play frame owed. |
| 9 | `server/VaultDress.luau`: seam light scan gathered every part under `seam_vault`, repainted arbitrary parts and added a second `PointLight` instead of using the actual `Core` and existing `Glow`. | Filtered the gather to parts named `Core` and reused each core's `Glow` light (named fallback only if absent), keeping the three-core cap. Mirrored to the map copy. | `test_map_pass16_round9` 3 tests: source pins Core-only gather, existing Glow reuse and the three-core cap; simulation lights only Cores. Studio Play frame owed. |
| 10 | `server/VaultFix.luau`: the narrow room's walls, beams, props and shaft used `floorY = -117` above the `-118` vault floor. | Changed the narrow-room floor to `-118`. Mirrored to the map copy. | `test_map_pass16_round10` 3 tests: source pins `-118` and no old `-117`; simulation checks wall/beam bottoms. Studio Play frame owed. |
| 11 | `server/RusticLook.luau`: `groundAt` rays ignored `CanCollide`, so decoration could seat on non-colliding parts. | Added `rayParams.RespectCanCollide = true` to the shared ground ray. Mirrored to the map copy. | `test_map_pass16_round11` 3 tests: source pins the flag before `groundAt`, keeps invisible-part skipping; simulation skips non-colliding decor. Studio Play frame owed. |
| 12 | `server/RusticForms.luau`: hidden old canopies/trunks and old rock spheres left `CanCollide`, `CanQuery` and `CanTouch` active as invisible blockers. | Cleared all three flags and marked `HG_HidBy` in `hide` and the rock-sphere hiding branch. Mirrored to the map copy. | `test_map_pass16_round12` 3 tests: source pins the flags in both hide paths and the hidden attribute; simulation checks hidden trees stop blocking. Studio Play frame owed. |
| 13 | `server/Guidance.luau`: `boardPad` always returned a fallback pad at spawn, so `buildGivers` thought givers existed and stopped retrying before the map board and NPCs loaded. | `boardPad` now returns nil without a real board BasePart; `buildGivers` only marks `builtGivers` when the board and all three NPCs are present. Mirrored to the patched map copy. | `test_map_pass16_round13` 3 tests: source pins the board guard, removed spawn fallback and full-ready check; simulation retries until board plus three NPCs exist. Studio Play frame owed. |
| 14 | `server/Guidance.luau`: `restore` accepted NaN/infinite saved step, counters, daily values and `lastDust`, which could make the step nil or stop dust earning. | Added `finiteNumber` and used it for step, all counters, daily win/have and `lastDust`. Mirrored to the patched map copy. | `test_map_pass16_round14` 3 tests: source pins the helper and guarded assignments; simulation falls back on NaN/infinity and keeps valid values. Studio Play frame owed. |
| 15 | `server/Guidance.luau`: `tick` accepted any numeric `DUST_ATTR`/`PULL_ATTR`, including NaN/infinity, poisoning progress and dust earning. | Added finite checks to both attribute guards before updating state. Mirrored to the patched map copy. | `test_map_pass16_round15` 3 tests: source pins both guards before state writes; simulation ignores bad attributes and keeps finite updates. Studio Play frame owed. |
| 16 | `server/GirlCards.luau`: find plinths and find ground were solid but had `CanQuery = false`; the plinth also did not clear `CanTouch`. | Made plinth and ground queryable, kept them solid, and made them non-touching. Mirrored to the patched map copy. | `test_map_pass16_round16` 3 tests: source pins plinth/ground query and touch flags and checks no old `CanQuery = false`. Studio Play frame owed. |
| 17 | `server/GirlCards.luau`: `buildFinds` created new find parts without removing old ones, stacking duplicate plinths, ground slabs and crests on rebuild. | Added `clearFinds`, removing the generated find/ground/crest names for placed girls before rebuilding. Mirrored to the patched map copy. | `test_map_pass16_round17` 3 tests: source pins the cleanup names and order; simulation rebuilds twice with one part set. Studio Play frame owed. |
| 18 | `server/MineAir.luau`: `dust`, `hit` and `settle` wrote non-finite points into pooled CFrames/emitters; `hum` attached a Sound to a destroyed or parentless core. | Added `finitePoint` guards before slot use in all three effects and a parent check at the top of `hum`. Mirrored to the map copy. | `test_map_pass16_round18` 3 tests: source pins the helper, all point guards before `slotFor`, hum parent guard; simulation rejects bad points. Studio Play frame owed. |
| 19 | `server/SeamRush.luau`: `freeSpot` returned `tier.floor + 2` while `buildVein`'s rock bottom sits at `spot.Y - 0.4`, so the rush vein floated above the tier floor. | Returned `tier.floor` for the rush spot so the rock embeds slightly in the floor and chunks/sign/glow sit at the right height. Mirrored to the map copy. | `test_map_pass16_round19` 3 tests: source pins `tier.floor` and no `+ 2`; simulation compares old floating bottom with seated bottom. Studio Play frame owed. |
| 20 | `server/AreaLight.luau`: `Light.check` raycast ignored `CanCollide`, could hit its own rig/decor, and crashed when `folder` was missing. | Added a nil folder guard, excluded the rig folder, and set `RespectCanCollide = true` on the check ray. Mirrored to the map copy. | `test_map_pass16_round20` 3 tests: source pins the guard, exclusion, `RespectCanCollide` and params ray; simulation ignores own rig/decor. Studio Play frame owed. |

## Pass 16 rules

- Pull `main` and take the next free pass number; pass 16 was free after `docs/MAP-AUDIT-PASS15.md`.
- 20 fresh rounds, each with a test written and failing first against the old source, a real source fix, a passing focused test, proof in this file and a `pending` `TEST ONLY` row in `docs/PROOF-LEDGER.md`.
- No round repeats the floor/seam faults fixed in `96286ff7`; no round is marked done until real Studio Play frames exist.
- No Boofy read-only file, 5 protected R6 file, movement/pickaxe source or `SAVE-LOCK.md` was edited; no save or publish.
- Each push posts a `FROM: BUCK` heading on `BOARD-BUFFY.md` with a topic starting `claim holds;`, dated Central time at the top of the board.

## Round record

| round | status | tests | Studio Play frame |
| --- | --- | --- | --- |
| 1 | FIXED test-only | `test_map_pass16_round1` 3 pass | owed |
| 2 | FIXED test-only | `test_map_pass16_round2` 3 pass | owed |
| 3 | FIXED test-only | `test_map_pass16_round3` 3 pass | owed |
| 4 | FIXED test-only | `test_map_pass16_round4` 3 pass | owed |
| 5 | FIXED test-only | `test_map_pass16_round5` 3 pass | owed |
| 6 | FIXED test-only | `test_map_pass16_round6` 3 pass | owed |
| 7 | FIXED test-only | `test_map_pass16_round7` 3 pass | owed |
| 8 | FIXED test-only | `test_map_pass16_round8` 3 pass | owed |
| 9 | FIXED test-only | `test_map_pass16_round9` 3 pass | owed |
| 10 | FIXED test-only | `test_map_pass16_round10` 3 pass | owed |
| 11 | FIXED test-only | `test_map_pass16_round11` 3 pass | owed |
| 12 | FIXED test-only | `test_map_pass16_round12` 3 pass | owed |
| 13 | FIXED test-only | `test_map_pass16_round13` 3 pass | owed |
| 14 | FIXED test-only | `test_map_pass16_round14` 3 pass | owed |
| 15 | FIXED test-only | `test_map_pass16_round15` 3 pass | owed |
| 16 | FIXED test-only | `test_map_pass16_round16` 3 pass | owed |
| 17 | FIXED test-only | `test_map_pass16_round17` 3 pass | owed |
| 18 | FIXED test-only | `test_map_pass16_round18` 3 pass | owed |
| 19 | FIXED test-only | `test_map_pass16_round19` 3 pass | owed |
| 20 | FIXED test-only | `test_map_pass16_round20` 3 pass | owed |

## Round log

### Round 1

- **Owner:** `projects/hidden-gems-beta/src/server/ServerGuard.luau` and `projects/hidden-gems/Server/ServerGuard.luau`
- **Roasted:** The spawn levelling rays ignored `CanCollide`, and `HG_SpawnFloor` had no explicit query/touch settings.
- **Fixed:** Added `params.RespectCanCollide = true` and made the plate queryable and non-touching.
- **Verified:** `test_map_pass16_round1` 3 tests pass; Studio Play frame owed.

### Round 2

- **Owner:** `projects/hidden-gems-beta/src/server/TravelDoors.luau` and `projects/hidden-gems/Server/TravelDoors.luau`
- **Roasted:** `groundAt` could place a door frame or arrival point on non-colliding decor.
- **Fixed:** `ray.RespectCanCollide = true` before the ground ray.
- **Verified:** `test_map_pass16_round2` 3 tests pass; Studio Play frame owed.

### Round 3

- **Owner:** `projects/hidden-gems-beta/src/server/FallSave.luau` and `projects/hidden-gems/Server/FallSave.luau`
- **Roasted:** The remembered-ground ray used params that still allowed non-colliding decor.
- **Fixed:** Added `params.RespectCanCollide = true` to the shared raycast params.
- **Verified:** `test_map_pass16_round3` 3 tests pass; Studio Play frame owed.

### Round 4

- **Owner:** `projects/hidden-gems-beta/src/server/DeepWell.luau` and `projects/hidden-gems/Server/DeepWell.luau`
- **Roasted:** The portal face and four rune cubes collided/queried on the portal step.
- **Fixed:** Set `CanCollide = false`, `CanQuery = false` and `CanTouch = false` on the face and runes.
- **Verified:** `test_map_pass16_round4` 3 tests pass; Studio Play frame owed.

### Round 5

- **Owner:** `projects/hidden-gems-beta/src/server/DeepWell.luau` and `projects/hidden-gems/Server/DeepWell.luau`
- **Roasted:** `addDust` let NaN/infinite amounts reach `math.floor` and `Wallet.add`.
- **Fixed:** Added a `tonumber` and finite guard returning the current balance without paying.
- **Verified:** `test_map_pass16_round5` 3 tests pass; Studio Play frame owed.

### Round 6

- **Owner:** `projects/hidden-gems-beta/src/server/OreNodes.luau` and `projects/hidden-gems/Server/OreNodes.luau`
- **Roasted:** `dress` overwrote authored `Hits` and `start` graded children in unsorted order.
- **Fixed:** Kept non-nil `Hits` and sorted model children by name before grading.
- **Verified:** `test_map_pass16_round6` 3 tests pass; Studio Play frame owed.

### Round 7

- **Owner:** `projects/hidden-gems-beta/src/server/SeamWalk.luau` and `projects/hidden-gems/Server/SeamWalk.luau`
- **Roasted:** Unvalidated home/range in `clamp`, `next` and `pullOut` could produce NaN steps.
- **Fixed:** Added finite sanitization for home, range, positions, need and clamp inputs.
- **Verified:** `test_map_pass16_round7` 3 tests pass; Studio Play frame owed.

### Round 8

- **Owner:** `projects/hidden-gems-beta/src/server/VaultDress.luau` and `projects/hidden-gems/Server/VaultDress.luau`
- **Roasted:** Vault dressing floated one stud at `floorY = -117` above the `-118` vault floor.
- **Fixed:** Changed the dressing floor to `-118`.
- **Verified:** `test_map_pass16_round8` 3 tests pass; Studio Play frame owed.

### Round 9

- **Owner:** `projects/hidden-gems-beta/src/server/VaultDress.luau` and `projects/hidden-gems/Server/VaultDress.luau`
- **Roasted:** Seam light scan repainted arbitrary seam parts and added a second light instead of using each Core's Glow.
- **Fixed:** Gathered only `Core` parts and reused/updated each core's `Glow` PointLight.
- **Verified:** `test_map_pass16_round9` 3 tests pass; Studio Play frame owed.

### Round 10

- **Owner:** `projects/hidden-gems-beta/src/server/VaultFix.luau` and `projects/hidden-gems/Server/VaultFix.luau`
- **Roasted:** The narrow vault room used `floorY = -117` above the vault floor.
- **Fixed:** Changed the narrow-room floor to `-118`.
- **Verified:** `test_map_pass16_round10` 3 tests pass; Studio Play frame owed.

### Round 11

- **Owner:** `projects/hidden-gems-beta/src/server/RusticLook.luau` and `projects/hidden-gems/Server/RusticLook.luau`
- **Roasted:** `groundAt` ignored `CanCollide` and could seat decoration on non-colliding parts.
- **Fixed:** Added `rayParams.RespectCanCollide = true`.
- **Verified:** `test_map_pass16_round11` 3 tests pass; Studio Play frame owed.

### Round 12

- **Owner:** `projects/hidden-gems-beta/src/server/RusticForms.luau` and `projects/hidden-gems/Server/RusticForms.luau`
- **Roasted:** Hidden old trees, canopies and rock spheres left invisible collision/query/touch active.
- **Fixed:** Cleared `CanCollide`, `CanQuery` and `CanTouch` and marked `HG_HidBy` in both hide paths.
- **Verified:** `test_map_pass16_round12` 3 tests pass; Studio Play frame owed.

### Round 13

- **Owner:** `projects/hidden-gems-beta/src/server/Guidance.luau` and `projects/hidden-gems/Server/Guidance.luau`
- **Roasted:** A fallback spawn pad made `buildGivers` stop retrying before the real board and NPCs loaded.
- **Fixed:** `boardPad` requires a real board BasePart; `builtGivers` waits for the board and all three NPCs.
- **Verified:** `test_map_pass16_round13` 3 tests pass; Studio Play frame owed.

### Round 14

- **Owner:** `projects/hidden-gems-beta/src/server/Guidance.luau` and `projects/hidden-gems/Server/Guidance.luau`
- **Roasted:** `restore` accepted NaN/infinite step, counters, daily values and `lastDust`.
- **Fixed:** Added `finiteNumber` and used it for all restored numeric saves.
- **Verified:** `test_map_pass16_round14` 3 tests pass; Studio Play frame owed.

### Round 15

- **Owner:** `projects/hidden-gems-beta/src/server/Guidance.luau` and `projects/hidden-gems/Server/Guidance.luau`
- **Roasted:** `tick` accepted non-finite dust and pull attributes.
- **Fixed:** Added finite guards to both attribute checks before state writes.
- **Verified:** `test_map_pass16_round15` 3 tests pass; Studio Play frame owed.

### Round 16

- **Owner:** `projects/hidden-gems-beta/src/server/GirlCards.luau` and `projects/hidden-gems/Server/GirlCards.luau`
- **Roasted:** Find plinth and find ground were solid but not queryable; the plinth could touch.
- **Fixed:** Set `CanQuery = true` and `CanTouch = false` on the plinth and ground.
- **Verified:** `test_map_pass16_round16` 3 tests pass; Studio Play frame owed.

### Round 17

- **Owner:** `projects/hidden-gems-beta/src/server/GirlCards.luau` and `projects/hidden-gems/Server/GirlCards.luau`
- **Roasted:** `buildFinds` stacked duplicate find plinths, ground slabs and crests on rebuild.
- **Fixed:** Added `clearFinds` for generated names for placed girls and call it before building.
- **Verified:** `test_map_pass16_round17` 3 tests pass; Studio Play frame owed.

### Round 18

- **Owner:** `projects/hidden-gems-beta/src/server/MineAir.luau` and `projects/hidden-gems/Server/MineAir.luau`
- **Roasted:** Point effects accepted non-finite points and `hum` could attach to a destroyed core.
- **Fixed:** Added `finitePoint` guards before slot use and a core parent guard in `hum`.
- **Verified:** `test_map_pass16_round18` 3 tests pass; Studio Play frame owed.

### Round 19

- **Owner:** `projects/hidden-gems-beta/src/server/SeamRush.luau` and `projects/hidden-gems/Server/SeamRush.luau`
- **Roasted:** `freeSpot` used `tier.floor + 2`, floating the rush vein rock and sign above the floor.
- **Fixed:** Returned `tier.floor` for the spot so the rock seats into the floor.
- **Verified:** `test_map_pass16_round19` 3 tests pass; Studio Play frame owed.

### Round 20

- **Owner:** `projects/hidden-gems-beta/src/server/AreaLight.luau` and `projects/hidden-gems/Server/AreaLight.luau`
- **Roasted:** `Light.check` ignored `CanCollide`, could hit its own rig/decor and crashed without a folder.
- **Fixed:** Added a nil guard, excluded the rig folder and set `RespectCanCollide = true` with params passed to the ray.
- **Verified:** `test_map_pass16_round20` 3 tests pass; Studio Play frame owed.

## Close-out (plan side)

- **Attempted:** 20 rounds. **Fixed test-only:** 20 (rounds 1 to 20). **Skipped:** 0. **Done:** 0. **Real Studio Play frames:** 0.
- **Failing first:** all 20 test files ran against the old source as 60 tests with failures/errors; after fixes all 60 pass, 0 fail, 0 skip.
- **Focused checks:** `test_map_pass16_round1` to `round20` = 60 pass. Related old map regression subset = 105 pass. Two old map pins hit by pass 16 fixes were updated and pass: `test_map_pass11_round3` (added `RaycastParams` and `Enum.RaycastFilterType.Exclude` to its headless shim for the guarded AreaLight check) and `test_map_pass4_round12` (daily restore pins now assert `finiteNumber`). `test_all_luau_parse` checked 147 BETA source files with 0 syntax errors.
- **Ledger and mirrors:** `python3 scripts/proof_ledger.py --check` passes with **0 PLAY FRAME, 4 PC ONLY, 723 TEST ONLY** rows (20 new pass 16 rows, all `pending` / `TEST ONLY`). `python3 scripts/maintain.py --write --ack-source --tests 3267` mirrored **3267** tests in `README.md` and `projects/hidden-gems/progress.json` and reports the feed, docs and links consistent; `--check --tests 3267` passes.
- **Full suite after the rebase on latest `main`:** `Ran 3267 tests in 156 s`, `FAILED (failures=25, errors=1, skipped=8)`. **0 pass 16 tests fail.** The 2 count-mirror failures and 3 pickaxe mirror-pin failures (`test_count_mirror` 2; `test_pickaxe_pass335/336/337` round 18/18/16 count checks) were fixed by mirroring 3267 (`test_count_mirror` and those 3 modules = 62 focused tests pass), leaving **20 failures + 1 error, all outside pass 16** and left for their owners: map/parity side 9 (`test_hl_lm_parity` 2: BETA client count 45 vs 43 after client additions, and map `Shared/HudLayout.luau` differs BETA; `test_map_pass15_round10` 3 and `test_round6_audit` 1: `RushHud` guarded lines were replaced by Round 14 source sync `b47da5f1`; `test_first_two_minutes_audit` and `test_map_pass3_round16` headless Shop shims need `GemGrowth`; `test_project_tree` starter `GuidePanel` looks up `GemkinGuidebook` missing from the built tree); movement side 1 (`test_movement_pass18` round 20 pins the live README count in its report; report says 3189, live mirror 3267); old proof/save rows 9 (`test_proof_contract` 8 named old commits and `test_save_gap` BETA v300 hash `30fd8b5` missing from this repo); board/timezone 1 (`test_standing_rules`: `BOARD-BOOFY.md` 00:20 heading old against queued work); environment error 1 (`test_card_render`: no DejaVu fonts on this VM). The two pass-16-caused old map pin failures from the first full run were fixed before the rebase.
- **Prohibited files:** none of Boofy's 13 read-only files, none of the 5 protected R6 files, no movement/pickaxe source, `SAVE-LOCK.md`, `BOARD-BOOFY.md`, save or publish touched. Other chats' tests were left alone.
- **Needs:** Master's PC Studio Play frames for all 20 pass 16 rounds and all earlier `TEST ONLY` rounds (passes 7 to 15 and `96286ff7`; no round is done until real frames exist).

## TahaLaptop Play checklist (exact, BETA plus HL/LM shared map places)

1. **Spawn (round 1):** stand, walk, jump and land on `HG_SpawnFloor`; it must be solid, flush with the ground and non-touching; invisible decor near spawn must not act as floor.
2. **Travel doors (round 2):** use every door/portal; feet and arrival points land on solid street/deck, never on decor; step off clean.
3. **Fall rescue (round 3):** fall on purpose near seams/edges/decor; rescue returns to remembered solid ground, never onto decor or void.
4. **Deep Well portal (round 4):** walk through the portal face and four runes; ring/step stays solid; face/runes never catch or block; portal activates.
5. **Deep Well dust (round 5):** pull the Well normally; dust payout is finite and wallet changes normally; no NaN/huge balance or error.
6. **Ore nodes (round 6):** hit and break all six ore nodes in HL/LM; rock Hits stay as authored and grade letters I to V follow name order; no early break or wrong grade.
7. **Seam walk (round 7):** watch seam creatures near seams; they stay in their home range and 4-stud clearance, with no teleport, freeze or NaN step.
8. **Vault dressing (round 8):** walk the vault room at `y = -118`; pack stones, sacks, cart, rail and lantern sit on the floor, not hovering one stud; no step-up snag.
9. **Vault seam lights (round 9):** look at vault seam cores; only real `Core` parts glow, no random beams/walls repainted, no duplicate lights, three-core cap respected.
10. **Narrow vault room (round 10):** walls, beams, props and shaft meet the `-118` floor flush; no gaps, floats or half-buried parts; walk the narrow room and shaft.
11. **Rustic ground (round 11):** surface props sit on real street/ground, not on non-colliding leaves or decor; no prop floats.
12. **Rustic hidden old trees/rocks (round 12):** walk through old hidden canopy/trunk/rock footprints; no invisible blocks or query/touch snags; visible trees/rocks still solid.
13. **Quest board and givers (round 13):** on join walk to the real guide board and Marlow, Sedge and Bram; pad/prompts appear at the real board, all three NPC prompts attach, no fake pad at spawn; retry works if streamed slowly.
14. **Guidance saves (round 14):** load an existing save with quest/daily progress; step, counters, daily win/have and dust memory restore without reset or stuck values.
15. **Guidance ticks (round 15):** mine/kill/collect while tracking; dust and pull counters advance and quest progresses normally; no frozen or poisoned progress.
16. **Find plinths (round 16):** stand on and aim at each find plinth and ground crest; they are solid and queryable, do not touch-trigger, and interaction/camera rays hit them.
17. **Find plinths rebuild (round 17):** trigger find rebuild/rejoin/reload; no duplicate stacked plinths, ground slabs or crests; one clean set per placed girl.
18. **Mine air (round 18):** hit, crack and break cores; dust, hit spark and settle puff appear at the hit point; core hum plays, stops on break and restarts; no origin effects or errors.
19. **Seam Rush vein (round 19):** wait for or force Seam Rush; rush vein rock, chunks, sign and glow sit on the tier floor, not floating; beam beacon works; break the vein.
20. **Area lights (round 20):** check street, plaza, mine mouth, bottom tier and climb lanterns/rig; own rig/decor never disables a light; warm pools and shadows read normally; no AreaLight load error.
21. **Earlier `96286ff7` floor/seam checks (still owed):** walk seams on timber `-34`, dark `-76` and vault `-118` (strafe/jump/land at seam foot, no fall-through/jitter/raised step); walk through decay shards/cracks/core faces; walk rails/sleepers/cart and vault arena (visual-only trim, single solid stage slab, no z-fighting); break the starter rock and confirm `CorePop` spark at the core landing point outside the rock; walk vault/surface patch routes for gaps or overlaps.
22. **Proof to bring back:** real Studio Play frames/clips for all 20 pass 16 rounds and the earlier checks, the exact place/version walked, and any `[Ground]`/`[Seam]` output lines. Until then pass 16 and passes 7 to 15 stay `TEST ONLY`.
