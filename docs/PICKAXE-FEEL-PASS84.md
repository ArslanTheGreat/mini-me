# Pickaxe Feel Pass 84: hit number accuracy, stacking, cleanup, feedback strength and placement (TEST ONLY)

Pass 84 changes only `PickaxeJuiceClient.luau` (BETA and map copies), tests, proof and docs. `PickaxeJuice.luau`, `PickaxeCarry.luau`, protected `Pickaxe.luau`, `Tools.luau`, the 13 Boofy read-only files, `MineLifeClient.luau`, movement and the mine stay untouched. R6 only, joint `C0` only, no `Right Shoulder.Transform`, no R15. TEST ONLY, 0 Studio Play frames, no save, no publish.

Fix commit: `da1a99813`. Date: 2026-12-18 23:56 CST (Friday).

## Real faults fixed
1. **Hit number could show the previous hit's value.** The server fires Impact before it writes the new `MineStr` and `LastHitPoints`, so the old attribute was still present and overrode the number. `hitNumberPoints` now replays the server progression from the pre-hit `MineStr` and pick tier for picks 1-8, so the number matches the stat hit for every tier and all three swings. A stale `LastHitPoints` is only used when no hit count is available.
2. **Rapid numbers sat on top of each other.** `NUMBER_SPREAD` gives six fixed offsets around the hit point, selected by a per-hit `numberSerial` counter, so seam and ore numbers in quick succession fan out.
3. **Numbers were not all cleared with the look.** Added `clearNumberPool()` that cancels both number tweens, bumps the token, parks the host, hides the label text and billboard, and resets the spread counter. `clearLook()` calls it (covering unequip, tier swap, respawn, teleport, cancel and reset). `watchPanelOpen()` wraps the HUD panel open hooks (`HG_openBag`, `HG_openTools`, `HG_openGems`, `HG_openGemProfile`) so a panel opening mid-number clears the numbers at once.
4. **A miss could still show a hit look and number.** `onImpact` now finds the seam before `flash()` and returns early when there is no seam and the hit is not ore, so a plain miss on air gives no hit bar, no flash and no number; bare hand still returns before effects.
5. **Bar and flash were not matched to the hit type.** `BREAK_BAR_WIDTH_GAIN = 1.12` widens and thickens the break bar, `ORE_BAR_WIDTH_GAIN = 1.06` makes an ore bar a touch longer than a seam (with the existing 12% ore hold), and `BREAK_FLASH_ALPHA_GAIN = 0.06` deepens the break flash before the phone transparency cap 0.62 still holds. Break arc strengths stay as pinned.
6. **Numbers could clip at the screen edge at 320 px width.** `numberOrigin()` spreads the hit point, projects through the camera, clamps it to a 24 px margin on phone (12 px on desktop) and converts back with `ViewportPointToRay`; phone floor 32 and desktop 26/34 stay as before.
7. New ready print `[Juice] feel pass 84 ready:`.

## What stays out (open owner calls)
Shared CC0 tier silhouette, flat Slate contrast on obsidian and uranium, thin 0.285 stud edge, protected `Pickaxe.luau` and movement. `PickaxeCarry.luau` and `PickaxeJuice.luau` stay untouched.

## Tests (20 new rounds, fail first)
- `scripts/test/test_pickaxe_feel_pass84_round01..20.py`. Failing first on pre-fix source: `Ran 20 tests in 0.060s FAILED (failures=14, errors=6)` (all 20 failed or errored). After fix: `Ran 20 tests in 0.024s OK`.
- Focused pickaxe: `Ran 2001 tests in 1.880s OK (skipped=227)`.
- Movement with base: `Ran 65 tests in 0.314s OK`.
- Count mirror 9249 before merge; 9249 final on the merged tree (origin map audit pass 48 and card audit pass 49 kept both sides).

## Proof (`captures/pickaxe-feel-pass84/`)
24 source SVG mockups with `frame.svg` and `note.md` each (20 rounds plus hit-number, spread, cleanup, feedback), `NOTES.md`, `LOOK-CHECK.md`, `logs/`. Source mockups, not live Studio Play. 0 Studio Play frames.

## Phone and Studio Play check for pass 84 (owed on TahaLaptop and the owner's phone)
1. Hit seams with each pick tier and all three swings: the floating number matches the stat hit (1 or 2), never doubled or missing.
2. Rapid hits on one seam and ore in quick succession: numbers fan out, do not stack, fade and clear.
3. Unequip, tier swap, respawn, teleport, cancel and open a HUD panel while a number is live: no stale number; bare hand and a swing at air show no number, bar or flash.
4. Break hit reads stronger than a plain hit; ore bar is slightly longer than seam; plain miss on air shows no bar, flash or number.
5. Phone: numbers at least 32, readable, inside a 320 px wide screen; desktop keeps 26/34 and desktop bar and flash.
6. Output shows `[Juice] feel pass 84 ready:`; R6 only, C0 only, no red errors.
