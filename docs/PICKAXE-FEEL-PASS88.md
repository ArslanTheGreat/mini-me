# Pickaxe Feel Pass 88: seam stage cues, clearing, per-face state and one sound per click (TEST ONLY)

Pass 88 changes only `PickaxeJuiceClient.luau` (BETA and map copies), tests, proof and docs. `PickaxeJuice.luau`, `PickaxeCarry.luau`, protected `Pickaxe.luau`, `Tools.luau`, Boofy read-only files, `MineLifeClient.luau`, movement, mine and server stay untouched. TEST ONLY, 0 Studio Play frames, no save, no publish.

Fix commit: `eb216702c`. Date: 2026-12-19 00:38 CST (Saturday).

## Seam stage source (read from files outside the lane, none changed)
- `PhysicalMining.luau` has `STAGES = { "INTACT", "CRACKED", "CHIPPED", "BROKEN" }`. Before Impact it writes `Stage` (0-3), `DamageStage` (0-3) and `StageName` (INTACT/CRACKED/CHIPPED/BROKEN) on the seam, and `Spent = true` on a break.
- No server order fault found. The fault was that the client never read these seam attributes; it used the character swing stage `HG_ImpactStage`/`HG_ComboStage` and a single weak-spot hit count.

## Real faults fixed
1. **Seam stage feedback was missing.** Added `seamStageNow(seam, breakingHit)`: reads `Stage`, falls back to `DamageStage`, then `StageName`, clamps 0-3, and treats `Spent` or a breaking hit as stage 3. `onImpact` stores it on `state.impactStage` before flash and all cues.
2. **Cues did not change with the seam stage.** Crack length and width scale by `impactCrackStageGain` (0.12), ring size by `impactRingStageGain` (0.10), dust adds a puff from stage 2 and grows by `impactDustStageGain` (0.08), the weak spot uses the seam stage when larger than the hit count, the break shade grows by `breakShadeStageGain` (0.06), and the hit sound pitch rises by `soundStagePitch` (0.03 per stage) with an ore warp `oreSoundPitch` (0.92). A seam one hit from breaking reads stronger than a fresh one.
3. **One shared weak-spot slot swapped between seam faces.** The pool now builds two rings, cracks, weak spots and break shades. `seamSlotIndex` gives each seam face its own slot (1 or 2) and each cue picks `((seamStageCue.slot or 1) - 1) % #list + 1`, so two seam faces hit in the same frame keep separate state and cues.
4. **Old stage cues were not cleared on collapse or reset.** `seamStageSeen` keeps each seam's last stage. When the new stage is lower than the old one, or stage 0, `onImpact` clears that seam's weak count and calls `clearStageSlot(slotNow)` (cancels tweens, bumps tokens, hides ring, crack, weak spot and shade) before the new look draws. `weakSpot` clears `seamHits[seam]` on a breaking hit.
5. **Leaving a seam could leave its cue state behind.** Added `clearActiveSeamCue()`; a miss on air clears the active seam's weak count, stage memory, slot cues and stage state.
6. **Respawn and rejoin clear every seam cue.** `clearLook` now clears `seamHits`, `seamStageSeen`, `seamSlotIndex`, `seamSlotCount`, `seamStageCue` and the `impactStage`/`impactSlot` state, alongside the existing cue part reset. The next hit builds from zero.
7. **Sound stays one per click.** `onImpact` keeps one `hitSound()` call; a duplicate break echo returns before any cue or sound. The break knock still fires once when `impactBreakHit` is true, and ore uses one hit sound with its own pitch.
8. New ready print `[Juice] feel pass 88 ready:`.

## What stays out (open owner calls)
Shared CC0 tier silhouette, flat Slate contrast on obsidian and uranium, thin 0.285 stud edge, protected `Pickaxe.luau` and movement. `PickaxeCarry.luau`, `PickaxeJuice.luau` and server stay untouched.

## Tests (20 new rounds, fail first)
- `scripts/test/test_pickaxe_feel_pass88_round01..20.py`. Failing first on pre-fix source: `Ran 20 tests in 0.029s FAILED (failures=17, errors=3)` (all 20 failed or errored). After fix: `Ran 20 tests in 0.034s OK`.
- Focused pickaxe: `Ran 2081 tests in 2.884s OK (skipped=227)`.
- Movement with base: `Ran 65 tests in 0.365s OK (skipped=1)`.
- Count mirror 9429 before merge; final merged count recorded after the origin merge (origin merges keep both sides).

## Proof (`captures/pickaxe-feel-pass88/`)
20 source SVG mockups with `frame.svg` and `note.md` each, `NOTES.md`, `LOOK-CHECK.md`, `logs/`. Source mockups, not live Studio Play. 0 Studio Play frames.

## Phone and Studio Play check for pass 88 (owed on TahaLaptop and the owner's phone)
1. Fresh seam hits: first hit small chip, next hit weak spot and wider ring/crack; a seam near breaking reads clearly stronger than a fresh one.
2. Breaking blow: wide break crack, ring, break dust, shade and one break knock; no doubled hit sound.
3. Break a seam and hit the next segment: old weak spot and shade gone, new seam starts fresh.
4. Swing at air after leaving a seam: no leftover weak spot, crack, ring or shade on the old seam.
5. Respawn and rejoin: all seam cues clear and the next hit builds from zero.
6. Fast swings on two seam faces: each face keeps its own cue and stage. Output shows `[Juice] feel pass 88 ready:`; R6 only, C0 only, no red errors.
