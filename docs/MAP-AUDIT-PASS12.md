# MAP-AUDIT-20 pass 12 plan (2026-12-17)

Pass 12 is the next free map pass after `docs/MAP-AUDIT-PASS11.md` and `docs/MAP-AUDIT-PASS11-CARRY.md`. It has 20 fresh rounds; none repeats a pass 6 to pass 11 round. Every round is `TEST ONLY`: Studio is not reachable from this cloud chat, so 0 real Studio Play frames exist and 0 rounds are marked done.

| round | fault | fix | tests and proof |
| --- | --- | --- | --- |
| 1 | `server/Guidance.luau`: `Guidance.start` had no started guard, so a second call connected a second `Players.PlayerAdded` watcher and a second tick loop, doubling every guide update and welcome. | Added `local started = false`; `Guidance.start` returns early when started and sets `started = true` before the `Players.PlayerAdded:Connect` call. | `test_map_pass12_round1` 3 tests: source pins the guard at the top of start and before the PlayerAdded connection; second-start simulation runs the body once; existing guidance tests pass. Studio Play frame owed. |
| 2 | `server/GreatTreeRoute.luau`: `Route.start` had no started guard and never reset module `count`, so a second call destroyed and rebuilt `HG_TreeRoute` and reported the cumulative part total. | Added `local started = false`; `Route.start` returns early when started, sets `started = true`, and resets `count = 0` before the old folder lookup. | `test_map_pass12_round2` 3 tests: source pins guard, started and `count = 0` before the old lookup; second-start simulation reports the same total and rebuilds once. Studio Play frame owed. |
| 3 | `server/FindGround.luau`: `Ground.start` had no started guard, so a second call destroyed and rebuilt `HG_FindGround` and re-ran its ground survey. | Added `local started = false`; `Ground.start` returns early when started and sets `started = true` before the old `HG_FindGround` lookup. | `test_map_pass12_round3` 3 tests: source pins guard and started before the old lookup; second-start simulation builds once with one folder. Studio Play frame owed. |
| 4 | `server/FloorPatch.luau`: `FloorPatch.start` had no started guard, so a second call destroyed and rebuilt `HG_FloorPatch` and re-applied every patch. | Added `local started = false`; `FloorPatch.start` returns early when started and sets `started = true` before the old `HG_FloorPatch` lookup. | `test_map_pass12_round4` 3 tests: source pins guard and started before the old lookup; second-start simulation builds once and removes one old folder once. Studio Play frame owed. |
| 5 | `server/HoleGrid.luau`: `HoleGrid.start(walkOnly)` had no started guard, so a second call destroyed and rebuilt `HG_HoleGrid` and re-filled every hole slab. | Added `local started = false`; `HoleGrid.start` returns early when started and sets `started = true` before the old `HG_HoleGrid` lookup. | `test_map_pass12_round5` 3 tests: source pins guard and started before the old lookup; second-start simulation builds once and removes one old folder once. Studio Play frame owed. |
| 6 | `server/SeamFloor.luau`: `SeamFloor.start` had no started guard, so a second call destroyed and rebuilt `HG_SeamFloor`. | Added `local started = false`; `SeamFloor.start` returns early when started, keeps the missing-shard early return before `started = true` so a later shard can still start it, then sets `started = true` before the `HG_SeamFloor` lookup. | `test_map_pass12_round6` 3 tests: source pins guard at top, the missing-shard return before started, and started before the old lookup; headless start with and without a shard behaves correctly and a second start is a no-op. Studio Play frame owed. |
| 7 | `server/FindTruth.luau`: `Truth.start` had no started guard, so a second call re-hid and rebuilt `HG_FindTruth` and re-ran the find report. | Added `local started = false`; `Truth.start` returns early when started, keeps the missing-module early return before `started = true`, then sets `started = true` before `report("before", mod)`. | `test_map_pass12_round7` 3 tests: source pins guard at top, module check before started, started before the report; headless module-missing retry and second-start no-op pass. Studio Play frame owed. |
| 8 | `server/VaultFix.luau`: `Vault.start` had no started guard, so a second call recoloured and rebuilt `HG_Narrow` and re-ran its brightest-light search. | Added `local started = false`; `Vault.start` returns early when started, keeps the missing-tier early return before `started = true`, then sets `started = true` before `brightest("before")`. | `test_map_pass12_round8` 3 tests: source pins guard at top, tier check before started, started before brightest; headless tier-missing retry and second-start no-op pass. Studio Play frame owed. |
| 9 | `server/VaultDress.luau`: `Vault.start` had no started guard, so a second call destroyed and rebuilt `HG_VaultDress`. | Added `local started = false`; `Vault.start` returns early when started and sets `started = true` before the old `HG_VaultDress` lookup. | `test_map_pass12_round9` 3 tests: source pins guard and started before the old lookup; second-start simulation builds once and removes one old folder once. Studio Play frame owed. |
| 10 | `server/VaultSurfaces.luau`: `Vault.start` had no started guard, so a second call re-ran its census print and surface recolour pass. | Added `local started = false`; `Vault.start` returns early when started and sets `started = true` before `census("before")`. | `test_map_pass12_round10` 3 tests: source pins guard and started before census; second-start simulation runs the census once. Studio Play frame owed. |
| 11 | `server/RusticShapes.luau`: `Shapes.start` had no started guard, so a second call destroyed and rebuilt `HG_RusticShapes`. | Added `local started = false`; `Shapes.start` returns early when started and sets `started = true` before the old `HG_RusticShapes` lookup. | `test_map_pass12_round11` 3 tests: source pins guard and started before the old lookup; second-start simulation builds once and removes one old folder once. Studio Play frame owed. |
| 12 | `server/FallRig.luau`: `FallRig.start` had no started guard, so a second call re-ran `FallRig.build()` and rebuilt the fall rig. | Added `local started = false`; `FallRig.start` returns early when started and sets `started = true` before `FallRig.build()`. | `test_map_pass12_round12` 3 tests: source pins guard and started before build; second-start simulation builds once. Studio Play frame owed. |
| 13 | `server/WorldPaint.luau`: `Paint.start` had no started guard, so a second call re-ran every paint batch, and the PaintOff / HollowRings refusals could leave a guard set if placed before them. | Added `local started = false`; `Paint.start` returns early when started, keeps the `HG_PaintOff` and `HollowRings` early returns before `started = true`, then sets `started = true` before the stats reset and paint batches. | `test_map_pass12_round13` 3 tests: source pins guard at top, both refusal returns before started, and started before `stats.painted`; headless refusal then retry and second-start no-op pass. Studio Play frame owed. |
| 14 | `server/VillageCavern.luau`: `Cavern.start` had no started guard, so a second call destroyed and rebuilt the live `VillageCavern` mine. | Added `local started = false`; `Cavern.start` returns early when started and sets `started = true` before the `VillageCavern` lookup and `existing:Destroy()`. | `test_map_pass12_round14` 3 tests: source pins guard and started before the existing lookup; second-start simulation builds once and removes one old folder once. Studio Play frame owed. |
| 15 | `server/ServerGuard.luau`: `ServerGuard`'s delayed spawn-fix callback returned early when the player was still present with the same character (`if player.Parent and player.Character ~= char then return end`), so the fix ran only for a leaving or replaced player instead of for a valid one. | Changed the condition to `if not player.Parent or player.Character ~= char then` before `LoadCharacter()`, so a nil parent or replaced character returns and a valid player gets the load. | `test_map_pass12_round15` 3 tests: source pins the inverted check and its place before `LoadCharacter()`; the old condition is gone; headless watch body runs the fix for a valid player. Studio Play frame owed. |
| 16 | `server/RouteScan.luau`: `RouteScan.run` decided to fill each gap cell one at a time and only reported the region gap share after filling, so a wrong floor guess could still lay slabs across a region before the share check could refuse them. | Reworked the region loop in two passes: the scan collects `gapCells` and counts gaps, then computes `share` and `allowFill = fill and share <= FILL_SHARE_LIMIT`; slabs are created only when `allowFill`, and the report line is built after the share is known. | `test_map_pass12_round16` 3 tests: source pins the collected gap list, the share-before-allowFill order, the fill loop inside allowFill, and the old per-cell fill phrase gone; headless RouteScan spec over village spawn gaps finds 100 gaps and fills 0 slabs when share exceeds the limit. Studio Play frame owed. |
| 17 | `client/GaleWind.luau`: `Gale.play` accepted `seconds` when it was NaN or infinite because both `NaN <= 0` and `+inf <= 0` are false, starting a wind timer that never ends. | Added `if seconds ~= seconds or seconds == math.huge or seconds == -math.huge or seconds <= 0 then return false end` before the state and timer are set. | `test_map_pass12_round17` 3 tests: source pins the NaN and infinity guard; headless GaleWind spec refuses NaN, +inf, -inf and 0 without setting active, and accepts 2 seconds. Studio Play frame owed. |
| 18 | `client/RadiantRing.luau`: `RadiantRing.stop` cleared `HG_DawnRingActive` but left `HG_DawnRingSeconds` and `HG_DawnRingParts` at their last values, so readers saw a stale remaining time after the ring stopped. | Reset `HG_DawnRingSeconds` and `HG_DawnRingParts` to 0 in `stop()` before clearing `HG_DawnRingActive`. | `test_map_pass12_round18` 3 tests: source pins both resets before Active false; headless RadiantRing spec sees zeroed seconds and parts after stop. Studio Play frame owed. |
| 19 | `client/GaleWind.luau`: `Gale.stop` cleared `HG_GaleWindActive` and the visual clock but left `HG_GaleWindSeconds` and `HG_GaleWindParts` at their last values. | Reset `HG_GaleWindSeconds` and `HG_GaleWindParts` to 0 in `stop()` before clearing `HG_GaleWindActive`. | `test_map_pass12_round19` 3 tests: source pins both resets before Active false; headless GaleWind spec sees zeroed wind seconds and parts after stop. Studio Play frame owed. |
| 20 | `server/OreNodes.luau`: `OreNodes.dress` tested an existing string grade with `string.upper(shown)` but never normalised `shown` itself, so a lowercase `"ii"` was treated as worked and left lowercase on the node, and unknown letters were only rewritten when not worked. | Uppercase `shown` when it is a string, compute `worked` from the normalised `shown` (`shown == "I" or GradeLabel.number(shown) > 1`), fall back to the index letter when not worked, and write `Grade` back only when the node's current grade differs from `shown`. | `test_map_pass12_round20` 3 tests: source pins the uppercase step before `worked` and the guarded `Grade` write; headless OreNodes spec maps `"ii"` to `"II"`, `"III"` stays, missing gets index letter `"II"`, unknown `"X"` becomes `"I"`; existing ore grade tests pass. Studio Play frame owed. |

## Pass 12 rules

- Status: no round is done; every fixed round stays `TEST ONLY` until the Studio Play proof named for it lands.
- One fault per round; no vague map-wide item; each round is fresh against passes 6 to 11.
- No round is skipped; no Boofy read-only file, protected R6 file, movement or pickaxe source is edited.
- Pass 8 commit `180ace49` (read-only `GuidanceHud`, `BagClient`, `HudClient`) is not reverted; the breach stays recorded on both boards. The pass 9/10 round 1 `WalletHud`/`GuidanceHud` 320 px overlap stays skipped and logged for Boofy.
- Each round writes 3 tests first and shows them failing on the old source before the fix; the tests are `scripts/test/test_map_pass12_roundN.py`.
- No `SAVE-LOCK.md`, `BOARD-BOOFY.md`, save or publish work is edited.

## Round record

| round | result | proof |
| --- | --- | --- |
| 1 | FIXED test-only: `Guidance.luau` - `Guidance.start` had no started guard, so a second call connected a second `Players.PlayerAdded` watcher and a second tick loop, doubling every gui... | `test_map_pass12_round1` 3 pass; no Studio Play frame. |
| 2 | FIXED test-only: `GreatTreeRoute.luau` - `Route.start` had no started guard and never reset module `count`, so a second call destroyed and rebuilt `HG_TreeRoute` and reported the cumulativ... | `test_map_pass12_round2` 3 pass; no Studio Play frame. |
| 3 | FIXED test-only: `FindGround.luau` - `Ground.start` had no started guard, so a second call destroyed and rebuilt `HG_FindGround` and re-ran its ground survey. | `test_map_pass12_round3` 3 pass; no Studio Play frame. |
| 4 | FIXED test-only: `FloorPatch.luau` - `FloorPatch.start` had no started guard, so a second call destroyed and rebuilt `HG_FloorPatch` and re-applied every patch. | `test_map_pass12_round4` 3 pass; no Studio Play frame. |
| 5 | FIXED test-only: `HoleGrid.luau` - `HoleGrid.start(walkOnly)` had no started guard, so a second call destroyed and rebuilt `HG_HoleGrid` and re-filled every hole slab. | `test_map_pass12_round5` 3 pass; no Studio Play frame. |
| 6 | FIXED test-only: `SeamFloor.luau` - `SeamFloor.start` had no started guard, so a second call destroyed and rebuilt `HG_SeamFloor`. | `test_map_pass12_round6` 3 pass; no Studio Play frame. |
| 7 | FIXED test-only: `FindTruth.luau` - `Truth.start` had no started guard, so a second call re-hid and rebuilt `HG_FindTruth` and re-ran the find report. | `test_map_pass12_round7` 3 pass; no Studio Play frame. |
| 8 | FIXED test-only: `VaultFix.luau` - `Vault.start` had no started guard, so a second call recoloured and rebuilt `HG_Narrow` and re-ran its brightest-light search. | `test_map_pass12_round8` 3 pass; no Studio Play frame. |
| 9 | FIXED test-only: `VaultDress.luau` - `Vault.start` had no started guard, so a second call destroyed and rebuilt `HG_VaultDress`. | `test_map_pass12_round9` 3 pass; no Studio Play frame. |
| 10 | FIXED test-only: `VaultSurfaces.luau` - `Vault.start` had no started guard, so a second call re-ran its census print and surface recolour pass. | `test_map_pass12_round10` 3 pass; no Studio Play frame. |
| 11 | FIXED test-only: `RusticShapes.luau` - `Shapes.start` had no started guard, so a second call destroyed and rebuilt `HG_RusticShapes`. | `test_map_pass12_round11` 3 pass; no Studio Play frame. |
| 12 | FIXED test-only: `FallRig.luau` - `FallRig.start` had no started guard, so a second call re-ran `FallRig.build()` and rebuilt the fall rig. | `test_map_pass12_round12` 3 pass; no Studio Play frame. |
| 13 | FIXED test-only: `WorldPaint.luau` - `Paint.start` had no started guard, so a second call re-ran every paint batch, and the PaintOff / HollowRings refusals could leave a guard set if p... | `test_map_pass12_round13` 3 pass; no Studio Play frame. |
| 14 | FIXED test-only: `VillageCavern.luau` - `Cavern.start` had no started guard, so a second call destroyed and rebuilt the live `VillageCavern` mine. | `test_map_pass12_round14` 3 pass; no Studio Play frame. |
| 15 | FIXED test-only: `ServerGuard.luau` - `ServerGuard`'s delayed spawn-fix callback returned early when the player was still present with the same character (`if player.Parent and player.C... | `test_map_pass12_round15` 3 pass; no Studio Play frame. |
| 16 | FIXED test-only: `RouteScan.luau` - `RouteScan.run` decided to fill each gap cell one at a time and only reported the region gap share after filling, so a wrong floor guess could stil... | `test_map_pass12_round16` 3 pass; no Studio Play frame. |
| 17 | FIXED test-only: `GaleWind.luau` - `Gale.play` accepted `seconds` when it was NaN or infinite because both `NaN <= 0` and `+inf <= 0` are false, starting a wind timer that never ends. | `test_map_pass12_round17` 3 pass; no Studio Play frame. |
| 18 | FIXED test-only: `RadiantRing.luau` - `RadiantRing.stop` cleared `HG_DawnRingActive` but left `HG_DawnRingSeconds` and `HG_DawnRingParts` at their last values, so readers saw a stale re... | `test_map_pass12_round18` 3 pass; no Studio Play frame. |
| 19 | FIXED test-only: `GaleWind.luau` - `Gale.stop` cleared `HG_GaleWindActive` and the visual clock but left `HG_GaleWindSeconds` and `HG_GaleWindParts` at their last values. | `test_map_pass12_round19` 3 pass; no Studio Play frame. |
| 20 | FIXED test-only: `OreNodes.luau` - `OreNodes.dress` tested an existing string grade with `string.upper(shown)` but never normalised `shown` itself, so a lowercase `"ii"` was treated ... | `test_map_pass12_round20` 3 pass; no Studio Play frame. |

## Round log

### Round 1

- **Owner:** `projects/hidden-gems-beta/src/server/Guidance.luau`
- **Roasted:** `Guidance.start` had no started guard, so a second call connected a second `Players.PlayerAdded` watcher and a second tick loop, doubling every guide update and welcome.
- **Fixed:** Added `local started = false`; `Guidance.start` returns early when started and sets `started = true` before the `Players.PlayerAdded:Connect` call.
- **Verified:** `test_map_pass12_round1` 3 pass: source pins the guard at the top of start and before the PlayerAdded connection; second-start simulation runs the body once; existing guidance tests pass. No Studio Play frame.
- **New problems:** none in this round. Pass 9 round 4, pass 10 round 1 and pass 11 carry round 1 stay skipped in Boofy read-only `WalletHud`/`GuidanceHud` (320 px overlap); read-only breach `180ace49` stays recorded and is not reverted; `SAVE-LOCK.md` was not touched and no save or publish was done.

### Round 2

- **Owner:** `projects/hidden-gems-beta/src/server/GreatTreeRoute.luau`
- **Roasted:** `Route.start` had no started guard and never reset module `count`, so a second call destroyed and rebuilt `HG_TreeRoute` and reported the cumulative part total.
- **Fixed:** Added `local started = false`; `Route.start` returns early when started, sets `started = true`, and resets `count = 0` before the old folder lookup.
- **Verified:** `test_map_pass12_round2` 3 pass: source pins guard, started and `count = 0` before the old lookup; second-start simulation reports the same total and rebuilds once. No Studio Play frame.
- **New problems:** none in this round. Pass 9 round 4, pass 10 round 1 and pass 11 carry round 1 stay skipped in Boofy read-only `WalletHud`/`GuidanceHud` (320 px overlap); read-only breach `180ace49` stays recorded and is not reverted; `SAVE-LOCK.md` was not touched and no save or publish was done.

### Round 3

- **Owner:** `projects/hidden-gems-beta/src/server/FindGround.luau`
- **Roasted:** `Ground.start` had no started guard, so a second call destroyed and rebuilt `HG_FindGround` and re-ran its ground survey.
- **Fixed:** Added `local started = false`; `Ground.start` returns early when started and sets `started = true` before the old `HG_FindGround` lookup.
- **Verified:** `test_map_pass12_round3` 3 pass: source pins guard and started before the old lookup; second-start simulation builds once with one folder. No Studio Play frame.
- **New problems:** none in this round. Pass 9 round 4, pass 10 round 1 and pass 11 carry round 1 stay skipped in Boofy read-only `WalletHud`/`GuidanceHud` (320 px overlap); read-only breach `180ace49` stays recorded and is not reverted; `SAVE-LOCK.md` was not touched and no save or publish was done.

### Round 4

- **Owner:** `projects/hidden-gems-beta/src/server/FloorPatch.luau`
- **Roasted:** `FloorPatch.start` had no started guard, so a second call destroyed and rebuilt `HG_FloorPatch` and re-applied every patch.
- **Fixed:** Added `local started = false`; `FloorPatch.start` returns early when started and sets `started = true` before the old `HG_FloorPatch` lookup.
- **Verified:** `test_map_pass12_round4` 3 pass: source pins guard and started before the old lookup; second-start simulation builds once and removes one old folder once. No Studio Play frame.
- **New problems:** none in this round. Pass 9 round 4, pass 10 round 1 and pass 11 carry round 1 stay skipped in Boofy read-only `WalletHud`/`GuidanceHud` (320 px overlap); read-only breach `180ace49` stays recorded and is not reverted; `SAVE-LOCK.md` was not touched and no save or publish was done.

### Round 5

- **Owner:** `projects/hidden-gems-beta/src/server/HoleGrid.luau`
- **Roasted:** `HoleGrid.start(walkOnly)` had no started guard, so a second call destroyed and rebuilt `HG_HoleGrid` and re-filled every hole slab.
- **Fixed:** Added `local started = false`; `HoleGrid.start` returns early when started and sets `started = true` before the old `HG_HoleGrid` lookup.
- **Verified:** `test_map_pass12_round5` 3 pass: source pins guard and started before the old lookup; second-start simulation builds once and removes one old folder once. No Studio Play frame.
- **New problems:** none in this round. Pass 9 round 4, pass 10 round 1 and pass 11 carry round 1 stay skipped in Boofy read-only `WalletHud`/`GuidanceHud` (320 px overlap); read-only breach `180ace49` stays recorded and is not reverted; `SAVE-LOCK.md` was not touched and no save or publish was done.

### Round 6

- **Owner:** `projects/hidden-gems-beta/src/server/SeamFloor.luau`
- **Roasted:** `SeamFloor.start` had no started guard, so a second call destroyed and rebuilt `HG_SeamFloor`.
- **Fixed:** Added `local started = false`; `SeamFloor.start` returns early when started, keeps the missing-shard early return before `started = true` so a later shard can still start it, then sets `started = true` before the `HG_SeamFloor` lookup.
- **Verified:** `test_map_pass12_round6` 3 pass: source pins guard at top, the missing-shard return before started, and started before the old lookup; headless start with and without a shard behaves correctly and a second start is a no-op. No Studio Play frame.
- **New problems:** none in this round. Pass 9 round 4, pass 10 round 1 and pass 11 carry round 1 stay skipped in Boofy read-only `WalletHud`/`GuidanceHud` (320 px overlap); read-only breach `180ace49` stays recorded and is not reverted; `SAVE-LOCK.md` was not touched and no save or publish was done.

### Round 7

- **Owner:** `projects/hidden-gems-beta/src/server/FindTruth.luau`
- **Roasted:** `Truth.start` had no started guard, so a second call re-hid and rebuilt `HG_FindTruth` and re-ran the find report.
- **Fixed:** Added `local started = false`; `Truth.start` returns early when started, keeps the missing-module early return before `started = true`, then sets `started = true` before `report("before", mod)`.
- **Verified:** `test_map_pass12_round7` 3 pass: source pins guard at top, module check before started, started before the report; headless module-missing retry and second-start no-op pass. No Studio Play frame.
- **New problems:** none in this round. Pass 9 round 4, pass 10 round 1 and pass 11 carry round 1 stay skipped in Boofy read-only `WalletHud`/`GuidanceHud` (320 px overlap); read-only breach `180ace49` stays recorded and is not reverted; `SAVE-LOCK.md` was not touched and no save or publish was done.

### Round 8

- **Owner:** `projects/hidden-gems-beta/src/server/VaultFix.luau`
- **Roasted:** `Vault.start` had no started guard, so a second call recoloured and rebuilt `HG_Narrow` and re-ran its brightest-light search.
- **Fixed:** Added `local started = false`; `Vault.start` returns early when started, keeps the missing-tier early return before `started = true`, then sets `started = true` before `brightest("before")`.
- **Verified:** `test_map_pass12_round8` 3 pass: source pins guard at top, tier check before started, started before brightest; headless tier-missing retry and second-start no-op pass. No Studio Play frame.
- **New problems:** none in this round. Pass 9 round 4, pass 10 round 1 and pass 11 carry round 1 stay skipped in Boofy read-only `WalletHud`/`GuidanceHud` (320 px overlap); read-only breach `180ace49` stays recorded and is not reverted; `SAVE-LOCK.md` was not touched and no save or publish was done.

### Round 9

- **Owner:** `projects/hidden-gems-beta/src/server/VaultDress.luau`
- **Roasted:** `Vault.start` had no started guard, so a second call destroyed and rebuilt `HG_VaultDress`.
- **Fixed:** Added `local started = false`; `Vault.start` returns early when started and sets `started = true` before the old `HG_VaultDress` lookup.
- **Verified:** `test_map_pass12_round9` 3 pass: source pins guard and started before the old lookup; second-start simulation builds once and removes one old folder once. No Studio Play frame.
- **New problems:** none in this round. Pass 9 round 4, pass 10 round 1 and pass 11 carry round 1 stay skipped in Boofy read-only `WalletHud`/`GuidanceHud` (320 px overlap); read-only breach `180ace49` stays recorded and is not reverted; `SAVE-LOCK.md` was not touched and no save or publish was done.

### Round 10

- **Owner:** `projects/hidden-gems-beta/src/server/VaultSurfaces.luau`
- **Roasted:** `Vault.start` had no started guard, so a second call re-ran its census print and surface recolour pass.
- **Fixed:** Added `local started = false`; `Vault.start` returns early when started and sets `started = true` before `census("before")`.
- **Verified:** `test_map_pass12_round10` 3 pass: source pins guard and started before census; second-start simulation runs the census once. No Studio Play frame.
- **New problems:** none in this round. Pass 9 round 4, pass 10 round 1 and pass 11 carry round 1 stay skipped in Boofy read-only `WalletHud`/`GuidanceHud` (320 px overlap); read-only breach `180ace49` stays recorded and is not reverted; `SAVE-LOCK.md` was not touched and no save or publish was done.

### Round 11

- **Owner:** `projects/hidden-gems-beta/src/server/RusticShapes.luau`
- **Roasted:** `Shapes.start` had no started guard, so a second call destroyed and rebuilt `HG_RusticShapes`.
- **Fixed:** Added `local started = false`; `Shapes.start` returns early when started and sets `started = true` before the old `HG_RusticShapes` lookup.
- **Verified:** `test_map_pass12_round11` 3 pass: source pins guard and started before the old lookup; second-start simulation builds once and removes one old folder once. No Studio Play frame.
- **New problems:** none in this round. Pass 9 round 4, pass 10 round 1 and pass 11 carry round 1 stay skipped in Boofy read-only `WalletHud`/`GuidanceHud` (320 px overlap); read-only breach `180ace49` stays recorded and is not reverted; `SAVE-LOCK.md` was not touched and no save or publish was done.

### Round 12

- **Owner:** `projects/hidden-gems-beta/src/server/FallRig.luau`
- **Roasted:** `FallRig.start` had no started guard, so a second call re-ran `FallRig.build()` and rebuilt the fall rig.
- **Fixed:** Added `local started = false`; `FallRig.start` returns early when started and sets `started = true` before `FallRig.build()`.
- **Verified:** `test_map_pass12_round12` 3 pass: source pins guard and started before build; second-start simulation builds once. No Studio Play frame.
- **New problems:** none in this round. Pass 9 round 4, pass 10 round 1 and pass 11 carry round 1 stay skipped in Boofy read-only `WalletHud`/`GuidanceHud` (320 px overlap); read-only breach `180ace49` stays recorded and is not reverted; `SAVE-LOCK.md` was not touched and no save or publish was done.

### Round 13

- **Owner:** `projects/hidden-gems-beta/src/server/WorldPaint.luau`
- **Roasted:** `Paint.start` had no started guard, so a second call re-ran every paint batch, and the PaintOff / HollowRings refusals could leave a guard set if placed before them.
- **Fixed:** Added `local started = false`; `Paint.start` returns early when started, keeps the `HG_PaintOff` and `HollowRings` early returns before `started = true`, then sets `started = true` before the stats reset and paint batches.
- **Verified:** `test_map_pass12_round13` 3 pass: source pins guard at top, both refusal returns before started, and started before `stats.painted`; headless refusal then retry and second-start no-op pass. No Studio Play frame.
- **New problems:** none in this round. Pass 9 round 4, pass 10 round 1 and pass 11 carry round 1 stay skipped in Boofy read-only `WalletHud`/`GuidanceHud` (320 px overlap); read-only breach `180ace49` stays recorded and is not reverted; `SAVE-LOCK.md` was not touched and no save or publish was done.

### Round 14

- **Owner:** `projects/hidden-gems-beta/src/server/VillageCavern.luau`
- **Roasted:** `Cavern.start` had no started guard, so a second call destroyed and rebuilt the live `VillageCavern` mine.
- **Fixed:** Added `local started = false`; `Cavern.start` returns early when started and sets `started = true` before the `VillageCavern` lookup and `existing:Destroy()`.
- **Verified:** `test_map_pass12_round14` 3 pass: source pins guard and started before the existing lookup; second-start simulation builds once and removes one old folder once. No Studio Play frame.
- **New problems:** none in this round. Pass 9 round 4, pass 10 round 1 and pass 11 carry round 1 stay skipped in Boofy read-only `WalletHud`/`GuidanceHud` (320 px overlap); read-only breach `180ace49` stays recorded and is not reverted; `SAVE-LOCK.md` was not touched and no save or publish was done.

### Round 15

- **Owner:** `projects/hidden-gems-beta/src/server/ServerGuard.luau`
- **Roasted:** `ServerGuard`'s delayed spawn-fix callback returned early when the player was still present with the same character (`if player.Parent and player.Character ~= char then return end`), so the fix ran only for a leaving or replaced player instead of for a valid one.
- **Fixed:** Changed the condition to `if not player.Parent or player.Character ~= char then` before `LoadCharacter()`, so a nil parent or replaced character returns and a valid player gets the load.
- **Verified:** `test_map_pass12_round15` 3 pass: source pins the inverted check and its place before `LoadCharacter()`; the old condition is gone; headless watch body runs the fix for a valid player. No Studio Play frame.
- **New problems:** none in this round. Pass 9 round 4, pass 10 round 1 and pass 11 carry round 1 stay skipped in Boofy read-only `WalletHud`/`GuidanceHud` (320 px overlap); read-only breach `180ace49` stays recorded and is not reverted; `SAVE-LOCK.md` was not touched and no save or publish was done.

### Round 16

- **Owner:** `projects/hidden-gems-beta/src/server/RouteScan.luau`
- **Roasted:** `RouteScan.run` decided to fill each gap cell one at a time and only reported the region gap share after filling, so a wrong floor guess could still lay slabs across a region before the share check could refuse them.
- **Fixed:** Reworked the region loop in two passes: the scan collects `gapCells` and counts gaps, then computes `share` and `allowFill = fill and share <= FILL_SHARE_LIMIT`; slabs are created only when `allowFill`, and the report line is built after the share is known.
- **Verified:** `test_map_pass12_round16` 3 pass: source pins the collected gap list, the share-before-allowFill order, the fill loop inside allowFill, and the old per-cell fill phrase gone; headless RouteScan spec over village spawn gaps finds 100 gaps and fills 0 slabs when share exceeds the limit. No Studio Play frame.
- **New problems:** none in this round. Pass 9 round 4, pass 10 round 1 and pass 11 carry round 1 stay skipped in Boofy read-only `WalletHud`/`GuidanceHud` (320 px overlap); read-only breach `180ace49` stays recorded and is not reverted; `SAVE-LOCK.md` was not touched and no save or publish was done.

### Round 17

- **Owner:** `projects/hidden-gems-beta/src/client/GaleWind.luau`
- **Roasted:** `Gale.play` accepted `seconds` when it was NaN or infinite because both `NaN <= 0` and `+inf <= 0` are false, starting a wind timer that never ends.
- **Fixed:** Added `if seconds ~= seconds or seconds == math.huge or seconds == -math.huge or seconds <= 0 then return false end` before the state and timer are set.
- **Verified:** `test_map_pass12_round17` 3 pass: source pins the NaN and infinity guard; headless GaleWind spec refuses NaN, +inf, -inf and 0 without setting active, and accepts 2 seconds. No Studio Play frame.
- **New problems:** none in this round. Pass 9 round 4, pass 10 round 1 and pass 11 carry round 1 stay skipped in Boofy read-only `WalletHud`/`GuidanceHud` (320 px overlap); read-only breach `180ace49` stays recorded and is not reverted; `SAVE-LOCK.md` was not touched and no save or publish was done.

### Round 18

- **Owner:** `projects/hidden-gems-beta/src/client/RadiantRing.luau`
- **Roasted:** `RadiantRing.stop` cleared `HG_DawnRingActive` but left `HG_DawnRingSeconds` and `HG_DawnRingParts` at their last values, so readers saw a stale remaining time after the ring stopped.
- **Fixed:** Reset `HG_DawnRingSeconds` and `HG_DawnRingParts` to 0 in `stop()` before clearing `HG_DawnRingActive`.
- **Verified:** `test_map_pass12_round18` 3 pass: source pins both resets before Active false; headless RadiantRing spec sees zeroed seconds and parts after stop. No Studio Play frame.
- **New problems:** none in this round. Pass 9 round 4, pass 10 round 1 and pass 11 carry round 1 stay skipped in Boofy read-only `WalletHud`/`GuidanceHud` (320 px overlap); read-only breach `180ace49` stays recorded and is not reverted; `SAVE-LOCK.md` was not touched and no save or publish was done.

### Round 19

- **Owner:** `projects/hidden-gems-beta/src/client/GaleWind.luau`
- **Roasted:** `Gale.stop` cleared `HG_GaleWindActive` and the visual clock but left `HG_GaleWindSeconds` and `HG_GaleWindParts` at their last values.
- **Fixed:** Reset `HG_GaleWindSeconds` and `HG_GaleWindParts` to 0 in `stop()` before clearing `HG_GaleWindActive`.
- **Verified:** `test_map_pass12_round19` 3 pass: source pins both resets before Active false; headless GaleWind spec sees zeroed wind seconds and parts after stop. No Studio Play frame.
- **New problems:** none in this round. Pass 9 round 4, pass 10 round 1 and pass 11 carry round 1 stay skipped in Boofy read-only `WalletHud`/`GuidanceHud` (320 px overlap); read-only breach `180ace49` stays recorded and is not reverted; `SAVE-LOCK.md` was not touched and no save or publish was done.

### Round 20

- **Owner:** `projects/hidden-gems-beta/src/server/OreNodes.luau`
- **Roasted:** `OreNodes.dress` tested an existing string grade with `string.upper(shown)` but never normalised `shown` itself, so a lowercase `"ii"` was treated as worked and left lowercase on the node, and unknown letters were only rewritten when not worked.
- **Fixed:** Uppercase `shown` when it is a string, compute `worked` from the normalised `shown` (`shown == "I" or GradeLabel.number(shown) > 1`), fall back to the index letter when not worked, and write `Grade` back only when the node's current grade differs from `shown`.
- **Verified:** `test_map_pass12_round20` 3 pass: source pins the uppercase step before `worked` and the guarded `Grade` write; headless OreNodes spec maps `"ii"` to `"II"`, `"III"` stays, missing gets index letter `"II"`, unknown `"X"` becomes `"I"`; existing ore grade tests pass. No Studio Play frame.
- **New problems:** none in this round. Pass 9 round 4, pass 10 round 1 and pass 11 carry round 1 stay skipped in Boofy read-only `WalletHud`/`GuidanceHud` (320 px overlap); read-only breach `180ace49` stays recorded and is not reverted; `SAVE-LOCK.md` was not touched and no save or publish was done.

## Close-out (plan side)

- **Attempted:** 20 rounds. **Fixed test-only:** 20 (rounds 1 to 20). **Skipped:** 0. **Done:** 0. **Real Studio Play frames:** 0.
- **Failing first:** all 20 test files ran against the old source as 60 tests: 54 failures and 4 errors (rounds 6, 7, 8 and 13 had 2 failures and 1 error; rounds 15 and 18 had 2 failures; the rest 3 failures). Every round 1 to 20 failed before its fix.
- **After fixes:** all 20 files `scripts/test/test_map_pass12_round1.py` to `round20.py` ran 60 tests, 60 pass, 0 fail, 0 skip. Existing `test_gale_long_wind`, `test_radiant_dawn_hold`, `test_ore_grades` and `test_node_reconciliation` ran 32 tests, all pass.
- **Tests adjusted during the round:** `test_map_pass12_round15.py` now matches the source's multi-line condition (`if not player.Parent or player.Character ~= char then` followed by `return`) instead of a one-line form; `test_map_pass12_round3.py` second-start simulation expected `(1, 2)` not `(1, 1)` because the first start makes its own folder; `round1` to `round14` simulations use `nonlocal` instead of `global`; `round20` strips the two `require` lines from the headless chunk and supplies Config/GradeLabel from its shim. No assertion was weakened.
- **Checks:** `test_all_luau_parse` (145 src files, 0 syntax errors; 274 .luau checked, 0 rejected), beta Rojo build ok, `maintain.py --check`, `day_page.py --check`, `queue_check.py`, `baseline.py verify`, `proof_ledger.py --check`.
- **Ledger:** 20 `map pass 12` rows added to `docs/PROOF-LEDGER.md`, all `TEST ONLY`, commit `pending` at the time of writing.
- **Prohibited files:** none of Boofy's 13 read-only files, none of the 5 protected R6 files, no movement or pickaxe source, `SAVE-LOCK.md`, save or publish touched.
- **Full suite after final rebase (onto `8231eeb9`, then re-run on final HEAD `b71eea92` on `4cf2141a` with 2689 tests, same failure groups):** 2669 tests, 8 skipped, 49 failures and 1 error; 0 pass 12 failures (all 60 pass 12 tests pass). Failures outside pass 12: 1 `test_card_render` import error (no DejaVu fonts), 8 `test_proof_contract` old hashes, 1 `test_save_gap` hash (`BETA v300` `30fd8b5`), 1 `test_standing_rules` board-silent on `BOARD-BOOFY.md`, 36 stale older map specs (pass 4, 5, 7, 8), and 2 specs that fail after the upstream Round 13 source sync `4badffcd` (`test_map_pass11_round9`, `test_map_pass9_round12`; both headless `findWait` yields). None is a pass 12 test or caused by pass 12 source changes.
- **Needs:** Master's PC Studio Play frames for all 20 rounds (and all earlier TEST ONLY rounds); Boofy's fixes stay the 320 px `WalletHud`/`GuidanceHud` overlap and the open `FieldBag.luau:171` price row.

