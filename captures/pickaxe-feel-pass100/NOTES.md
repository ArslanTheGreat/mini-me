# Pickaxe Feel Pass 100 notes (TEST ONLY)

Closed 2026-12-19 17:20 CST (Saturday). Fix commit `d01c23a00`. TEST ONLY, 0 Studio Play frames, no save, no publish.

Focus: target 1 three-swing pattern reset after tier swap and rejoin, target 2 tier swap during the third beat, target 3 drop and pickup inside one swing, target 4 pick head position on rapid higher and back tier swaps twice inside one second. Pass 98 Part A parity report stands and no origin file or map copy outside the lane was touched.

## Target 1
Outside-lane fault in protected `MineLifeClient.luau`: the three-swing pattern (`down, left, right`) is a local `pattern` reset by `PickaxeClip.patternReset` on Tool.Equipped, Tool.Unequipped, CharacterAdded, death and a 1.0 s pause. `MineLifeClient` never reads `HG_PickSwingReset`; Carry writes it once on tier swap and reset, so an in-place tier swap that does not re-equip the Tool can leave the next swing on left or right. Cannot fix in lane; reported in doc. A fix needs a `MineLifeClient` listener on `HG_PickSwingReset` calling `PickaxeClip.patternReset(pattern)` and `publishPattern(0, "idle", false)`.

## Fixes in lane
1. Target 2: Carry `thirdBeatActive` detects stage 3 with active phase or live swing; `noteTierChange` sets `st.swapAbort` and `restore(st)`; `step` holds rest target and stage one while `swapAbort` is set, clears after the old beat ends, and clears all blended pose fields. Juice keeps clearLook arc, timing, impact and sound epoch cleanup.
2. Target 3: Carry `attach` connects `character.ChildRemoved` (`st.removedConn`) and `tool.Unequipped` (`st.unequipConn`) to synchronous `detach`; both disconnect in `dropDiedConn`, `detach` and `reset`. Fresh pickup detaches old state first, so no second carry state or ghost swing.
3. Target 4: `noteTierChange` calls `resolve(st)` immediately for current grip, handle, shoulder and `restC0` and zeroes pose fields so head follows each swap; Juice `pickaxeHeadPoint` calls `syncTierNow()` before reading the head spot.
4. Carry hash pins refreshed to `f82d25204d05df23` in pass 85 to 91 and pass 99 round 20.

## Outside-lane findings (reported only)
- Target 1 pattern reset needs protected `MineLifeClient.luau` listener as above.
- Target 3 duplicate Tool retirement belongs to server `ToolOwn.luau`; any server duplicate copy in hand is outside lane.
- Pass 98 Part A stands: 37 BETA/map mismatch files, origin commits `cd93ddcee`, `8f0f137a2`, `439ef1ae3`, PickaxeSwing `RENDER_PRIORITY` +16 and old price/glimmer pins. Decision stays with Arslan and Boofy.
- `MineLifeClient` still does not read ride, card open or TalkOpen; `ToolOwn.equip` still drops second fast double tap as equip busy.
- Protected Pickaxe.luau, Tools.luau, PickaxeJuice.luau, MineLifeClient.luau, Save.luau, ride, movement, mine, origin files, Boofy's 13 HUD files and `SAVE-LOCK.md` untouched.

## Checks
- Fail-first on pre-fix lane source: `Ran 20 tests in 0.063s FAILED (failures=20)`.
- After fix: `Ran 20 tests in 0.059s OK`.
- Focused pickaxe: `Ran 2321 tests in 5.367s FAILED (failures=195, errors=56, skipped=227)`; same total 251 baseline failures and errors as pass 99, 0 new failure names.
- Pass 95/96/97/98 set: `Ran 80 tests in 0.315s FAILED (failures=20)`; all 20 are pass 95 outside-lane PhysicalMining parity failures.
- Parser test: `Ran 3 tests in 0.002s OK (skipped=3)` (no Luau parser binary).

## Fresh origin merge
- Origin/main `c79fee319` (card audit pass 59 and 62) merged keeping both sides at `53b0923a8`; final merged count mirror `10169`.
- Merged tree pass 100 `Ran 20 tests in 0.083s OK`; focused pickaxe `Ran 2321 tests in 4.468s FAILED (failures=196, errors=56, skipped=227)` (old board heading style pin fixed; no new lane failure); proof ledger `TEST ONLY: 6602 rows`; `QUEUE OK`.
