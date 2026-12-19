# Pickaxe Feel Pass 101 notes (TEST ONLY)

Closed 2026-12-19 17:32 CST (Saturday). Fix commit `78b632d6d`. TEST ONLY, 0 Studio Play frames, no save, no publish.

Focus: target 1 death mid-swing then respawn, target 2 teleport or zone change while stowed, target 3 tier swap while stowed, target 4 juice after respawn. MineLifeClient stays protected and unedited; pattern-reset need stays a reported owner decision. Pass 98 Part A parity report stands and no origin file or map copy outside the lane was touched.

## Fixes in lane
1. Target 1: Carry Humanoid Died clears all carry motion, pose and swapAbort fields on the dying state, detaches, writes one `HG_PickSwingReset` and calls `PickaxeCarry.reset()`. Respawn reset and fresh attach start clean at zero lean. Protected `MineLifeClient` resets the pattern through its existing `CharacterAdded` / `CharacterRemoving` calls; the tier-swap listener remains an owner decision and was not added.
2. Target 2: Carry teleport branch reads `stowedBefore` and `keptTierKey`, clears swing motion, and keeps `weight = 1`, `shoulderWake = 1`, `tierKey = keptTierKey` with no restore.
3. Target 3: Carry `stowedNow` drives `keepStow` in `noteTierChange` and across a cross-tool tier swap in `attach`, keeping weight one and no swing or pull forward while resolving new tier grip geometry.
4. Target 4: Juice Died and respawn CharacterAdded call `stopHitSounds()` and bump `tierEpoch`, clear `impactTier` and `lastArcWall`; delayed callbacks keep sound epoch, tier epoch and parent guards; next bind applies held tier and head point sync.
5. Carry hash pins refreshed to `01b48b93b37f1183`.

## Outside-lane findings (reported only)
- Target 1 pattern reset: protected `MineLifeClient.luau` still has no `HG_PickSwingReset` listener; owner decision, not edited.
- Pass 98 Part A stands: 37 BETA/map mismatch files, origin commits `cd93ddcee`, `8f0f137a2`, `439ef1ae3`, PickaxeSwing `RENDER_PRIORITY` +16 and old price/glimmer pins. Decision stays with Arslan and Boofy.
- `MineLifeClient` still does not read ride, card open or TalkOpen; `ToolOwn.equip` still drops second fast double tap as equip busy.
- Protected Pickaxe.luau, Tools.luau, PickaxeJuice.luau, MineLifeClient.luau, Save.luau, ride, movement, mine, origin files, Boofy's 13 HUD files and `SAVE-LOCK.md` untouched.

## Checks
- Fail-first on pre-fix lane source: `Ran 20 tests in 0.059s FAILED (failures=20)`.
- After fix: `Ran 20 tests in 0.090s OK`.
- Focused pickaxe: `Ran 2341 tests in 3.060s FAILED (failures=195, errors=56, skipped=227)`; same total 251 baseline failures and errors, 0 new failure names.
- Pass 95/96/97/98 set: `Ran 80 tests in 0.329s FAILED (failures=20)`; all 20 are pass 95 outside-lane PhysicalMining parity failures.
- Parser test: `Ran 3 tests in 0.001s OK (skipped=3)` (no Luau parser binary).


## Fresh origin merge
- Origin/main `881f2fde3` (map audit pass 58 and card audit pass 63) merged keeping both sides at `2e713f295`; final merged count mirror `10229`.
- Merged tree pass 101 `Ran 20 tests in 0.060s OK`; focused pickaxe `Ran 2341 tests in 3.064s FAILED (failures=195, errors=56, skipped=227)`; proof ledger `TEST ONLY: 6662 rows`; `QUEUE OK`.
