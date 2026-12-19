# Pickaxe Feel Pass 90 - swing stage and seam stage separation, carry agreement (TEST ONLY)

Date: 2026-12-19 00:53 CST (Saturday). Fix commit `5bca6000c`. TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish.

## What changed
1. **Two swing stage orders disagreed.** `PickaxeCarry.luau` read `HG_ComboStage` then `HG_SwingStage`; `PickaxeJuiceClient.luau` read `HG_ImpactStage` then `HG_ComboStage` only. Added `PickaxeCarry.swingStageFor(character, current)` and `local function swingStageNow(character, current)`; both read `HG_ImpactStage`, then `HG_ComboStage`, then `HG_SwingStage`, guard with `pcall` and type checks, reject NaN and infinity, and clamp `math.floor` to 1-3. All four Juice swing reads (slash, sparks, impact frame, head point) and the Carry step use the same order.
2. **Swing stage and seam stage stay separate.** `seamStageNow` still reads only seam `Stage`, `DamageStage` and `StageName`, clamps to 0-3, and gives stage 3 for a break or Spent seam. Carry's swing reader never reads seam attributes, and seam reading never uses `HG_ImpactStage`, `HG_ComboStage` or `HG_SwingStage`. `PickaxeCarry.SWING_STAGE_ATTRS` and `PickaxeCarry.SEAM_STAGE_ATTRS` name the two families; the new pass 90 tests cover all nine swing 1-3 x seam 0-2 combinations.
3. **Carry still agrees with juice passes 86-89.** Carry was unchanged since pass 83. It writes only `HG_PickCarry*` and `HG_PickSwingReset` on the character or tool. It never writes or clears seam `Stage`, `DamageStage` or `StageName`, nor any Juice state, on equip, unequip, tier swap, respawn or cancel. `PickaxeJuiceClient.luau` has zero `SetAttribute` lines.
4. **watchSeamStage listeners are clean.** Pass 89's `watchSeamStage` connects only `GetAttributeChangedSignal` for `Stage`, `StageName` and `DamageStage`; it writes no attributes and does not use Boofy names. Connections live in `seamStageConns` and disconnect in `dropSeamCache` and `clearLook`, which run on drop, death, respawn, rejoin and reset.
5. **Ready prints and constants.** Added `PickaxeCarry.FEEL_PASS_90 = 90` with `[Carry] feel pass 90 ready:` after pass 83 and `local FEEL_PASS_90 = 90` with `[Juice] feel pass 90 ready:` after pass 89. Existing pass 8/54/72-83/84-89 lines stay as history.

## What stays out (open owner calls)
Shared tier silhouette, flat Slate contrast, thin edge, protected `Pickaxe.luau`, `Tools.luau` and `PickaxeJuice.luau`, movement, mine, Boofy's 13 read-only files, `MineLifeClient.luau`, `SAVE-LOCK.md`.

## Tests (20 new rounds, fail first)
- `scripts/test/test_pickaxe_feel_pass90_round01..20.py`. Failing first on pre-fix source: `Ran 20 tests in 0.036s FAILED (failures=17, errors=3)` (all 20 failed or errored). After fix: `Ran 20 tests in 0.024s OK`.
- Focused pickaxe: `Ran 2121 tests in 1.806s OK (skipped=227)`.
- Movement with base: `Ran 65 tests in 0.253s OK (skipped=1)`.
- Count mirror 9529 before merge; 9549 final on the merged tree (origin card audit pass 53 kept both sides).

## Proof (`captures/pickaxe-feel-pass90/`)
20 source SVG mockups with `frame.svg` and `note.md` each, `NOTES.md`, `LOOK-CHECK.md`, `logs/`. Source mockups, not live Studio Play. 0 Studio Play frames.

## Phone and Studio Play check for pass 90 (owed on TahaLaptop and the owner's phone)
1. Click each swing one, two and three beside seams at Stage 0, 1 and 2 (all nine pairs): arc down/left/right by swing, seam look by its own Stage 0-2, hit number by swing; nothing swapped.
2. Equip, unequip, tier swap, respawn and cancel: carry returns clean; seam looks stay on seams and never appear on the character.
3. Output shows `[Carry] feel pass 90 ready:` and `[Juice] feel pass 90 ready:`; no red errors.
4. Reset or break a seam while a cue shows: old cue and listener drop; next hit starts fresh.
5. R6 only, C0 only, no `Right Shoulder.Transform`, no R15; phone touch swing and rest still read right.
