# Pickaxe Feel Pass 92 notes (TEST ONLY)

Closed 2026-12-19 01:20 CST (Saturday). Fix commit `6d05e5962`. TEST ONLY, 0 Studio Play frames, no save, no publish.

Focus: pooled pickaxe sounds in `PickaxeJuiceClient.luau` (pool size and rapid hits, one sound per event, stage/ore pitch range, cleanup on unequip, tier swap, respawn, teleport, rejoin and GUI hide/destroy, ready print pool state).

## Faults fixed (source was wrong)
1. **Pool comment said two sounds while the pool builds three.** Comment corrected to three pooled Sound instances.
2. **Delayed layer, tail and break sounds could fire after cleanup.** They only checked the character and root. Added a `soundEpoch` token bumped by `stopHitSounds`; each delayed callback captures the epoch, checks `soundEpoch ~= hitSoundEpoch`, and checks the GUI is alive and enabled before any pool ensure or play.
3. **GUI hide or destroy did not stop the pool.** Added `watchSoundGui`: `Enabled` false, `Destroying`, and removal from the game stop the pool. Wired on the initial GUI and on `buildJuiceGui`.
4. **PlaybackSpeed had no overall valid range.** Added `SOUND_PITCH_MIN = 0.5`, `SOUND_PITCH_MAX = 2.0` and `soundPitch(value)` using `finiteNumber(value, 1)` plus `math.clamp`; main, layer, tail and break plays all use it, so zero, negative, NaN and over-limit values cannot reach Roblox. Pitch is set before stop and play on every play, so a recycled voice never keeps the last seam pitch. Stage and ore gains still match pass 88.
5. **Ready print did not list sound pool state.** Added `local FEEL_PASS_92 = 92` and `[Juice] feel pass 92 ready:` with pool size 3, built count at ready, root bound/unbound, cleanup list and pitch limits.
6. Old sound-line pins in pass 4/54/55/58 and `test_pickaxe_juice.py` refreshed for the `soundPitch(...)` wrapper.

## Verified behavior (20 rounds, fail first)
- **Pool size and rapid hits:** three rapid hits, four rapid hits, six rapid hits on two seams and root rebuild checks; three pooled sounds, one stop/rewind/play path, no `Instance.new` in `hitSound`, pool rebuilt only stale.
- **Sound per event:** one `hitSound()` call in `onImpact`, duplicate echo returns before it, break knock once when `impactBreakHit` is true and `soundBreak` on, ore uses its own pitch, bare hand and air miss play nothing (only server impact event calls hitSound).
- **Rare banner:** `showBanner` and `onCorePop` have no Sound, SoundId or Play call; this file has one `Instance.new("Sound")` pool site. No banner sound was added.
- **Pitch and volume:** stage rise and ore pitch match pass 88; final pitch clamps 0.5-2.0; every play sets PlaybackSpeed before stop/play.
- **Cleanup:** `stopHitSounds` bumps epoch, stops and destroys pooled sounds, clears pool, root and index. Clear sites: unequip/put away, tier swap, death, respawn/`CharacterAdded`, character removed, teleport/reset (`HG_PickSwingReset`), rejoin/`CharacterRemoving` path, player leaving and GUI hide/remove/destroy. Delayed sounds cannot recreate the pool after cleanup.

## Sound creation outside this lane (finding only, not edited)
The pickaxe lane creates only its three pooled `HG_HitTick` sounds in `PickaxeJuiceClient.luau`. Other files create their own sounds and were left untouched: `client/WorldMotion.luau` (swim), `client/FootDust.luau` (Boofy read-only footstep/crater), `client/TreeDepthClient.luau` (rustle), `client/VillageSnipeHud.luau` (UI click), `client/SprintWind.luau` (wind), map `Client/HGReadout.luau` (footstep copy), and server `MineAir.luau`, `TravelDoors.luau`, `PhysicalMining.luau`, `CreatureLife.luau`. `MineLifeClient.luau` was checked and has no sound creation in this repo copy. None of these are touched by pass 92.

## What stays out (open owner calls)
Shared tier silhouette, flat Slate contrast, thin edge, protected `Pickaxe.luau`, `Tools.luau` and `PickaxeJuice.luau`, movement, mine, Boofy's 13 read-only files, `MineLifeClient.luau` and `SAVE-LOCK.md`.

## Files
- `projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau` and map copy (byte-identical).
- `scripts/test/test_pickaxe_feel_pass92_round01..20.py`; old pins refreshed in pass 4 round 15, pass 54 round 12, pass 55 round 12, pass 58 round 12 and `test_pickaxe_juice.py`.

## Checks
- Failing first on pre-fix source: `Ran 20 tests in 0.047s FAILED (failures=19, errors=1)`.
- After fix: `Ran 20 tests in 0.035s OK`.
- Focused pickaxe: `Ran 2161 tests in 2.962s OK (skipped=227)`.
- Movement: `Ran 65 tests in 0.283s OK (skipped=1)`.
- Count mirror 9629 before merge; 9689 final on the merged tree (origin map audit pass 53, card audit pass 54 and NPC audit pass 52 kept both sides).
