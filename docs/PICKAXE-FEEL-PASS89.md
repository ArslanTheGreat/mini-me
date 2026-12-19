# Pickaxe Feel Pass 89: two-seam slot recycling, bad stage data, long-session cache and speed (TEST ONLY)

Pass 89 changes only `PickaxeJuiceClient.luau` (BETA and map copies), tests, proof and docs. `PickaxeJuice.luau`, `PickaxeCarry.luau`, protected `Pickaxe.luau`, `Tools.luau`, Boofy read-only files, `MineLifeClient.luau`, movement, mine and server stay untouched. TEST ONLY, 0 Studio Play frames, no save, no publish.

Fix commit: `4853381b1`. Date: 2026-12-19 00:44 CST (Saturday).

## Real faults fixed
1. **Slot recycle left the old seam's state behind.** With only two cue slots, a third seam C reused slot 1 from seam A but kept `seamStageSeen[A]`, `seamHits[A]` and `seamSlotIndex[A]`. Added `seamSlotOwner = { nil, nil }`; when a slot recycles, `dropSeamCache(oldOwner, true)` clears the old owner's weak count, stage memory, slot map, reset listeners and cue slot before C draws. Returning to A starts at A's own real stage, not a leftover.
2. **A normal stage jump could show a wrong strong look.** A plain stage jump from 0 to 3 was accepted. `onImpact` now reads `Spent` and clamps a normal, non-Spent, non-breaking jump to `prev + 1` (max 3). A real break or Spent seam still gets stage 3. Bad data (missing, string for Stage, NaN, infinite, float, unknown StageName, backwards) already clamps or falls back through `pcall` and `math.floor` without a throw; backwards stage clears the old slot and draws fresh.
3. **Per-seam caches could grow over a long session.** Added `seamLastSeen`, `SEAM_CACHE_SECONDS = 20`, `SEAM_CACHE_RANGE = 40` and `pruneSeamCaches(now, at, keepSeam)`. Each Impact prunes before slot use: a seam with no `Parent`, idle over 20 s, or over 40 studs from the hit drops out through `dropSeamCache` (state, slot owner, cue and reset listeners). `clearLook` clears `seamLastSeen`, `seamSlotOwner` and `seamStageConns`.
4. **Reset to INTACT mid-look left a ghost weak spot.** `watchSeamStage(seam)` connects `Stage`, `DamageStage` and `StageName` attribute changes once per seam. A reset to stage 0 or `StageName == "INTACT"` clears the weak count, stage memory, cue slot and active stage state at once, without waiting for the next hit. Listeners disconnect on drop, `clearLook`, respawn and rejoin.
5. **No parts per hit.** Cue pools stay two rings, cracks, weak spots and break shades, and the sound pool stays three pooled sounds. `clearStageSlot`, `dropSeamCache`, `pruneSeamCaches`, `watchSeamStage`, cue functions and `hitSound` create no instances per hit, so a long session across many seams leaves no pile in `HG_Juice`.
6. New ready print `[Juice] feel pass 89 ready:`.

## What stays out (open owner calls)
Shared CC0 tier silhouette, flat Slate contrast on obsidian and uranium, thin 0.285 stud edge, protected `Pickaxe.luau` and movement. `PickaxeCarry.luau`, `PickaxeJuice.luau` and server stay untouched.

## Tests (20 new rounds, fail first)
- `scripts/test/test_pickaxe_feel_pass89_round01..20.py`. Failing first on pre-fix source: `Ran 20 tests in 0.032s FAILED (failures=10, errors=10)` (all 20 failed or errored). After fix: `Ran 20 tests in 0.031s OK`.
- Focused pickaxe: `Ran 2101 tests in 1.887s OK (skipped=227)`.
- Movement with base: `Ran 65 tests in 0.236s OK (skipped=1)`.
- Count mirror 9509 before merge; 9509 final on the merged tree (origin card audit pass 52 and map audit pass 51 kept both sides).

## Proof (`captures/pickaxe-feel-pass89/`)
20 source SVG mockups with `frame.svg` and `note.md` each, `NOTES.md`, `LOOK-CHECK.md`, `logs/`. Source mockups, not live Studio Play. 0 Studio Play frames.

## Phone and Studio Play check for pass 89 (owed on TahaLaptop and the owner's phone)
1. Hit seam A, B, C, then A again: A's old cues are gone when C takes its slot; returning to A starts at A's real stage.
2. Hit fresh then near-breaking seams: the later seam reads stronger; no normal hit jumps straight to the strongest look.
3. Long session across many seams: no pile of rings, cracks, weak spots or shades in HG_Juice; far and gone seams drop out of the cue state.
4. Break two seams in a row: each shows one break look, one hit sound and one break knock. A seam that resets while a cue shows clears its weak spot at once; the next hit starts fresh.
5. Output shows `[Juice] feel pass 89 ready:`; R6 only, C0 only, no red errors.
