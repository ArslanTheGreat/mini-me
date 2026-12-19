# Pickaxe Feel Pass 91 notes (TEST ONLY)

Closed 2026-12-19 01:08 CST (Saturday). Fix commit `129dd5a23`. TEST ONLY, 0 Studio Play frames, no save, no publish.

Focus: dead code, duplicate constants, stale comments, call sites and attribute writers in `PickaxeCarry.luau` and `PickaxeJuiceClient.luau` after passes 73-90.

## Faults fixed (source was wrong in every case)
1. **PHONE_LAYOUT fields were dead constants.** `arcRadiusMin`, `arcThicknessMin`, `flashTransparencyMin`, `tintBrightnessMax`, `tintContrastMax`, `barWidthMax` and `barHeightMin` were defined but the live slash, flash and bar code used the same numbers as literals. `viewMin = 480` and `viewMax = 900` added. All phone floors and caps now read `PHONE_LAYOUT`; old pass 82/83/84 pins refreshed to the table names. Values are unchanged.
2. **Stale phone comments.** Both `phoneNow` headers said "a touch device or a small viewport" from pass 82, but pass 83 requires touch and a phone-sized viewport. Comments corrected; no behavior change.
3. **Dead state fields.** `state.impactSlot`, `state.slashFrame` and `state.impactFrame` were written and cleared but never read. Removed from state init, hits, resets, release and clear paths. Live `seamStageCue.slot`, `swingSlashDone` and local `hitFrame` stay. Old pass 81/82/88/89 pins refreshed to the live fields.
4. **Dead old stage readers and second clamps.** Slash, sparks, impact frame and head point each read `HG_ImpactStage`/`HG_ComboStage`, then immediately overwrote through `swingStageNow` and ran a second type and clamp block. Each now reads `swingStageNow(..., 1)` once. The helper from pass 90 is unchanged. Old pass 2/33/40/42/43/54/90 pins refreshed.
5. **Stale swingSlash comment** said it remembered the swing frame; that write was the dead `state.slashFrame`. Comment corrected to one arc per click.
6. New markers `PickaxeCarry.FEEL_PASS_91 = 91` and `local FEEL_PASS_91 = 91`; ready prints `[Carry] feel pass 91 ready:` and `[Juice] feel pass 91 ready:`.

## Constants that disagree
Checked pass 73-90 docs against source values (pass 75 blend constants, pass 82/83 phone values, pass 84 margin and bar gains, pass 85 clearances, pass 86 DisplayOrder 4, pass 88 stage gains, pass 90 stage lists). No source constant disagreed with its doc; all values stayed. The faults were unused duplicate literals and stale comments, not wrong numbers. Pass 82/83 docs need no value change.

## Call sites and attribute writers
- Every helper in both files is called or passed as a callback at least once (test round 17).
- Every attribute read in both files has a `SetAttribute` writer in BETA source (test round 18). All 8 Carry reads and 19 Client reads covered. `HG_PickCarry*` attributes are written by Carry for proof/tests and have no runtime reader in BETA source; that is intentional proof state, noted here.

## What stays out (open owner calls)
Shared tier silhouette, flat Slate contrast, thin edge, protected `Pickaxe.luau`, `Tools.luau` and `PickaxeJuice.luau`, movement, mine, Boofy's 13 read-only files, `MineLifeClient.luau` and `SAVE-LOCK.md`.

## Files
- `projects/hidden-gems-beta/src/client/PickaxeCarry.luau` and map copy (byte-identical).
- `projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau` and map copy (byte-identical).
- `scripts/test/test_pickaxe_feel_pass91_round01..20.py`; old pins refreshed across pass 2, 33, 40, 42, 43, 54, 81, 82, 83, 84, 88, 89, 90 tests.

## Checks
- Failing first on pre-fix source: `Ran 20 tests in 0.283s FAILED (failures=20)`.
- After fix: `Ran 20 tests in 0.278s OK`.
- Focused pickaxe: `Ran 2141 tests in 1.988s OK (skipped=227)`.
- Movement: `Ran 65 tests in 0.232s OK (skipped=1)`.
- Count mirror 9569 before merge; 9609 final on the merged tree (origin map audit pass 52 and NPC audit pass 51 kept both sides).
