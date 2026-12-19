# Pickaxe Feel Pass 92 - pooled hit sounds (TEST ONLY)

Date: 2026-12-19 01:20 CST (Saturday). Fix commit `6d05e5962`. TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish.

## What changed
1. Pool comment now says three pooled sounds, matching the `for i = 1, 3` build.
2. Added `soundEpoch`; `stopHitSounds` bumps it, and delayed layer, tail and break callbacks check it plus GUI alive/enabled before any pool ensure or play. A cleanup cannot be followed by a late delayed sound or a rebuilt pool.
3. Added `watchSoundGui`: GUI `Enabled` false, `Destroying` or removal from the game stops the pool and cancels delayed callbacks. Wired on startup and on rebuilt GUI.
4. Added `SOUND_PITCH_MIN = 0.5`, `SOUND_PITCH_MAX = 2.0` and `soundPitch(value)` (`finiteNumber(value, 1)` plus clamp). All four play sites (main, layer, tail, break) use it; pitch is set before stop/play on every play. Pass 88 stage gain (0.03 per stage) and ore pitch (0.92, clamp 0.7-1.1) stay.
5. Added `local FEEL_PASS_92 = 92` and `[Juice] feel pass 92 ready:` listing pool size 3, built count, root state, cleanup list and pitch limits.
6. Old source-pin tests refreshed for the `soundPitch(...)` wrapper.

## Sound coverage
- Three, four and six rapid hits on one seam and two seams: three pooled sounds cycle, each hit stops before rewind and play, no new Sound per hit. Pool rebuilds only when root changes or a pooled sound loses its parent, and destroys old sounds first.
- One hit sound per click; duplicate echo returns before sound; break knock once when the breaking blow is flagged; ore uses its own pitch; bare hand and air miss play nothing.
- Rare banner has no sound in this file: `showBanner` and `onCorePop` contain no Sound, SoundId or Play call. This file has one Sound creation site (the pool).
- Cleanup: unequip/put away, tier swap, respawn, teleport/reset, rejoin/player leave, and GUI hide/remove/destroy stop and release the pool and cancel delayed sounds. No sound plays after respawn.

## Sound creation outside this lane (finding only, untouched)
WorldMotion swim, FootDust footsteps/crater (Boofy read-only), TreeDepthClient rustle, VillageSnipeHud click, SprintWind wind, map HGReadout footstep, server MineAir, TravelDoors hum, PhysicalMining hit, CreatureLife call. `MineLifeClient.luau` has no sound creation in this repo copy. None edited.

## What stays out (open owner calls)
Shared tier silhouette, flat Slate contrast, thin edge, protected `Pickaxe.luau`, `Tools.luau` and `PickaxeJuice.luau`, movement, mine, Boofy's 13 read-only files, `MineLifeClient.luau` and `SAVE-LOCK.md`.

## Tests (20 new rounds, fail first)
- `scripts/test/test_pickaxe_feel_pass92_round01..20.py`. Failing first on pre-fix source: `Ran 20 tests in 0.047s FAILED (failures=19, errors=1)`. After fix: `Ran 20 tests in 0.035s OK`.
- Focused pickaxe: `Ran 2161 tests in 2.962s OK (skipped=227)`.
- Movement: `Ran 65 tests in 0.283s OK (skipped=1)`.
- Count mirror 9629 before merge; 9689 final on the merged tree (origin map audit pass 53, card audit pass 54 and NPC audit pass 52 kept both sides).

## Proof (`captures/pickaxe-feel-pass92/`)
20 source SVG mockups with `frame.svg` and `note.md` each, `NOTES.md`, `LOOK-CHECK.md`, `logs/`. Source mockups, not live Studio Play. 0 Studio Play frames.

## Studio Play check for pass 92 (owed on TahaLaptop and the owner's phone)
1. Hit one seam three times fast: one clean tick per click; no cut-off click or double playback.
2. Four rapid hits and six rapid hits across two seams: pool wraps cleanly, no new sound pile.
3. Break a seam: one break knock under the hit sound; ore hit is lower; bare hand and air miss are silent.
4. Pitch rises with seam stage, stays valid, and a recycled slot does not keep the last seam pitch.
5. Unequip, tier swap, respawn, teleport, rejoin, hide/destroy GUI: sounds stop; no sound after respawn.
6. Output shows `[Juice] feel pass 92 ready:` with pool size 3, built count, root state and cleanup list; no red errors.
7. R6 only, joint `C0` only, no `Right Shoulder.Transform`, no R15.
