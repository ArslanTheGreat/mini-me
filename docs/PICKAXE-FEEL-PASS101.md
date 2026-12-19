# Pickaxe Feel Pass 101 (TEST ONLY)

Four targets: death mid-swing then respawn, teleport or zone change while stowed, tier swap while stowed, and juice after respawn. TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish. R6 only, C0 only, no `Right Shoulder.Transform`. Pass 98 Part A parity report stands; no origin file edited and no map copy synced outside the lane.

## Target 1: death in the middle of a swing, then respawn
- `PickaxeCarry.luau`: the Humanoid `Died` callback now clears every carry motion and pose field on the dying state (`wasSwinging`, `shoulderWake`, `returnHold`, `drop`, `swingLean`, `swingLift`, `weight`, `swapAbort` and all eight pose fields), calls `PickaxeCarry.detach`, writes `HG_PickSwingReset` once and calls `PickaxeCarry.reset()`. No ghost carry state survives the death, and a fresh respawn attach seeds zero lean and one reset.
- Protected `MineLifeClient.luau` stays unedited. Respawn resets the three-swing pattern through its existing `CharacterAdded` / `CharacterRemoving` `PickaxeClip.patternReset(pattern)` calls. The pass 100 owner decision stands: an in-place tier swap still needs a `MineLifeClient` listener on `HG_PickSwingReset`; that listener was not added.

## Target 2: teleport or zone change while the pickaxe is stowed
- `PickaxeCarry.luau`: the teleport branch (over `TELEPORT_DIST`, which catches street, plaza, Cutting House and Great Tree zone jumps) reads `stowedBefore` (not swinging and carry weight at full), keeps `keptTierKey`, clears swing motion, and restores `st.weight = 1`, `st.shoulderWake = 1` and `st.tierKey = keptTierKey`. The carry keeps the stow pose and tier key instead of snapping to the hand. No `restore(st)` runs on this path.

## Target 3: tier swap while stowed
- `PickaxeCarry.luau`: `stowedNow(st)` detects the full-weight non-swinging stow pose. `noteTierChange` sets `keepStow`, resolves the new grip and shoulder geometry at once, clears pose, keeps `weight = 1` and `shoulderWake = 1`, and keeps `swapAbort = false` so no swing or pull forward starts. A cross-tool tier swap remembers `keepStow` before detach and seeds the fresh state at `weight = 1`, `shoulderWake = 1`, `swapAbort = false`, so the new tier starts stowed on its own grip.
- `PickaxeJuiceClient.luau` stays silent during the stowed swap through its existing tier sync and no-swing state.

## Target 4: juice after respawn
- `PickaxeJuiceClient.luau`: Humanoid `Died` calls `stopHitSounds()` (which stops and destroys the pool and bumps `soundEpoch`), bumps `state.tierEpoch`, clears `impactTier` and `lastArcWall`, then clears the character and look and closes connections. The `CharacterAdded` callback also calls `stopHitSounds()`, bumps `tierEpoch`, clears `impactTier` and `lastArcWall` before the bind wait. Delayed layer, tail and break callbacks keep both `soundEpoch` and `tierEpoch` plus tool-parent guards. On respawn, `bindTool` applies the held tier key, `hitSound` uses `syncTierNow() or state.tierKey`, and `pickaxeHeadPoint` syncs the tier in hand before reading the head spot.

## Files changed (lane only)
- `projects/hidden-gems-beta/src/client/PickaxeCarry.luau` and byte-identical `projects/hidden-gems/Client/PickaxeCarry.luau` (hash `01b48b93b37f1183`).
- `projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau` and byte-identical `projects/hidden-gems/Client/PickaxeJuiceClient.luau`.
- Carry hash pins refreshed across pass tests. Pass 101 tests `scripts/test/test_pickaxe_feel_pass101_round01.py` .. `round20.py` and `captures/pickaxe-feel-pass101/gen_tests.py`.

## Checks
- Fail-first on pre-fix lane source: `Ran 20 tests in 0.059s FAILED (failures=20)`.
- After fix: `Ran 20 tests in 0.090s OK`.
- Focused pickaxe `test_pickaxe*.py`: `Ran 2341 tests in 3.060s FAILED (failures=195, errors=56, skipped=227)`; same total 251 baseline failures and errors, 0 new failure names.

## Outside-lane faults (reported only)
- Target 1 pattern reset: protected `MineLifeClient.luau` still has no `HG_PickSwingReset` listener; owner decision, not edited. Respawn path already calls `PickaxeClip.patternReset` on character add and remove.
- Pass 98 Part A stands: 37 BETA/map mismatch files, origin commits `cd93ddcee`, `8f0f137a2`, `439ef1ae3`, PickaxeSwing `RENDER_PRIORITY` +16 and old price/glimmer pins. Decision stays with Arslan and Boofy.
- `MineLifeClient` still does not read ride, card open or TalkOpen; `ToolOwn.equip` still drops second fast double tap as equip busy.
- Protected Pickaxe.luau, Tools.luau, PickaxeJuice.luau, MineLifeClient.luau, Save.luau, ride, movement, mine, origin files, Boofy's 13 HUD files and `SAVE-LOCK.md` untouched.


## Close-out (2026-12-19 17:32 CST (Saturday))

Fix commit `78b632d6d`. TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish.

### Checks
- Fail-first on pre-fix lane source: `Ran 20 tests in 0.059s FAILED (failures=20)`.
- After fix: `Ran 20 tests in 0.090s OK`.
- Focused pickaxe: `Ran 2341 tests in 3.060s FAILED (failures=195, errors=56, skipped=227)`; same total 251 baseline failures and errors, 0 new failure names.
- Pass 95/96/97/98 set: `Ran 80 tests in 0.329s FAILED (failures=20)`; all 20 are pass 95 outside-lane PhysicalMining parity failures.
- Parser test: `Ran 3 tests in 0.001s OK (skipped=3)` (no Luau parser binary).

### Proof (`captures/pickaxe-feel-pass101/`)
20 source SVG mockups with `frame.svg` and `note.md` each, `NOTES.md`, `LOOK-CHECK.md`, `logs/`. Source mockups, not live Studio Play. TEST ONLY, 0 Studio Play frames, no save, no publish.

### Studio Play check for pass 101 (owed on TahaLaptop and the owner's phone)
1. Death mid-swing then respawn: no ghost carry, no leftover lean, first swing starts down.
2. Teleport or zone change while stowed: stow pose and tier key stay, no snap to hand.
3. Tier swap while stowed: stowed look uses new tier, no pull forward or swing.
4. Respawn juice: no old sound, arc or delayed callback fires; next swing uses held tier.
5. Ready prints: `[Carry] feel pass 101 ready:` and `[Juice] feel pass 101 ready:`; no red errors. R6 only, C0 only, no Right Shoulder.Transform, no R15.


## Fresh origin merge

- Origin/main `881f2fde3` (map audit pass 58 and card audit pass 63) merged into pass 101 keeping both sides at `2e713f295`; final merged test count `10229`.
- Merged tree: pass 101 rounds `Ran 20 tests in 0.060s OK`; focused pickaxe `Ran 2341 tests in 3.064s FAILED (failures=195, errors=56, skipped=227)` (same baseline total 251, 0 new); proof ledger `TEST ONLY: 6662 rows`; `QUEUE OK`; merged count mirror 10229.
- Merge kept both sides of docs, README, handoff, board, queue and progress feed; duplicate exact progress check entries were collapsed so maintain could mirror the merged count.
