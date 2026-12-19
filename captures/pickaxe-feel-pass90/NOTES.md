# Pickaxe Feel Pass 90 notes (TEST ONLY)

Closed 2026-12-19 00:53 CST (Saturday). Fix commit `5bca6000c`. TEST ONLY, 0 Studio Play frames, no save, no publish.

Focus: swing stage vs seam stage collisions, carry agreement after passes 86-89, all nine swing x seam combinations, watchSeamStage listeners and stale ready prints or constant lists.

Faults fixed:
1. Carry read swing stage as `HG_ComboStage` then `HG_SwingStage`; Juice read `HG_ImpactStage` then `HG_ComboStage` and missed `HG_SwingStage`. Both now use the same order `HG_ImpactStage`, `HG_ComboStage`, `HG_SwingStage` through `PickaxeCarry.swingStageFor` and `swingStageNow`, clamped 1-3 with pcall and bad-data guards.
2. Seam stage reading in `seamStageNow` stays separate (`Stage`, `DamageStage`, `StageName`, clamp 0-3, break or Spent stage 3); neither reader touches the other kind of stage. `PickaxeCarry.SWING_STAGE_ATTRS` and `SEAM_STAGE_ATTRS` list the two families.
3. Carry writes only `HG_PickCarry*` and `HG_PickSwingReset`; it never writes or clears seam `Stage`, `DamageStage` or `StageName` on equip, unequip, tier swap, respawn or cancel. Juice contains no `SetAttribute`.
4. `watchSeamStage` connects only attribute-changed signals on `Stage`, `StageName` and `DamageStage`, writes no attributes, stores connections in `seamStageConns`, and disconnects on drop, death, respawn, rejoin and reset through `dropSeamCache` and `clearLook`.
5. New ready prints `[Carry] feel pass 90 ready:` and `[Juice] feel pass 90 ready:`; markers `PickaxeCarry.FEEL_PASS_90 = 90` and `local FEEL_PASS_90 = 90`.

## What stays out (open owner calls)
Shared tier silhouette, flat Slate contrast, thin edge, protected `Pickaxe.luau`, `Tools.luau` and `PickaxeJuice.luau`, movement, mine, Boofy's 13 read-only files, `MineLifeClient.luau` and `SAVE-LOCK.md`.

## Files
- `projects/hidden-gems-beta/src/client/PickaxeCarry.luau` and map copy (byte-identical).
- `projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau` and map copy (byte-identical).
- `scripts/test/test_pickaxe_feel_pass90_round01..20.py`; old pass 85-89 scope hash pins refreshed to the new carry hash `012e982426ac7f2b`.

## Checks
- Failing first on pre-fix source: `Ran 20 tests in 0.036s FAILED (failures=17, errors=3)`.
- After fix: `Ran 20 tests in 0.024s OK`.
- Focused pickaxe: `Ran 2121 tests in 1.806s OK (skipped=227)`.
- Movement: `Ran 65 tests in 0.253s OK (skipped=1)`.
- Count mirror 9529 before merge; updated to the final merged count in `docs/PICKAXE-FEEL-PASS90.md` after origin merge.
