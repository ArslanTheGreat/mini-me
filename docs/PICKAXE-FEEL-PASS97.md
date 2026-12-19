# Pickaxe Feel Pass 97 - how the pickaxe gets into the hand (TEST ONLY)

Date: 2026-12-19 16:36 CST (Saturday). Fix commit `d15e8dc5d`. TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish.

## What changed
1. Carry attach now writes `HG_PickSwingReset` once on every fresh attach from join, respawn, backpack pickup, death respawn or double tap, after reported stage one and before the new state table, so old swing look or timing never carries into the new equip.
2. Same-tool double attach (fast double tap) refreshes ride or prompt suspension at once with suspended attrs and starts no swing.
3. Juice bindTool clears `swingSlashDone` and `lastArcWall` on every fresh bind, keeps swap clearLook and tier key, and never starts a swing or arc by itself.
4. Pass 96 world-state and suspended tier behavior stays intact; carry hash pins refreshed.

## Outside-lane findings (read only)
- `ToolOwn.equip` drops the second call of a fast double tap with "equip busy"; one equip runs. Reported only.
- `HudButtons.drawTools` uses the Equip remote only and never calls PickaxeSwing. Reported read only.
- `MineLifeClient` still does not read ride, card open or TalkOpen (pass 95 finding); Equipped resets pattern to idle.
- Origin merge `3cf6e494d` left old pickaxe pins failing: BETA/map PhysicalMining copies differ, PickaxeSwing RENDER_PRIORITY +16 broke pass75 base pin, PickaxeLadder caps broke price tests. Out of lane, reported only.
- Protected lane files untouched.

## Checks (20 new rounds, fail first)
- `scripts/test/test_pickaxe_feel_pass97_round01..20.py`. Failing first on pre-fix source: `Ran 20 tests in 0.061s FAILED (failures=20)`. After fix: `Ran 20 tests in 0.084s OK`.
- Focused pickaxe: `Ran 2261 tests in 3.578s FAILED (failures=196, errors=55, skipped=227)` from origin pin/parity faults outside lane; pass 97 20 OK.
- Movement check set: `Ran 65 tests in 0.395s FAILED (failures=1, skipped=11)` from origin PickaxeSwing priority pin.
- Count mirror 9969 on final merged tree (origin pass 59 kept both sides; origin 9929 + pass 97 20 + pass 59 20).

## Proof (`captures/pickaxe-feel-pass97/`)
20 source SVG mockups with `frame.svg` and `note.md` each, `NOTES.md`, `LOOK-CHECK.md`, `logs/`. Source mockups, not live Studio Play. 0 Studio Play frames.

## Studio Play check for pass 97 (owed on TahaLaptop and the owner's phone)
1. Join the game: pickaxe auto-equips and carry settles in the same shoulder place with no swing by itself.
2. Fresh respawn: pickaxe auto-equips, carry settles clean, no old arc or lean, next click starts at swing one.
3. Phone tool button tap while riding: pickaxe equips into suspended carry with new tier key, no self-starting swing; dismount restores clean.
4. Phone tool button tap while a card or talk prompt is open: pickaxe equips into suspended carry, no swing; close prompt and carry restores.
5. Drop pickaxe to Backpack, then tap TOOLS to pick it up: carry settles in the same place, tier glow matches, no self-starting swing.
6. Death that drops tools, then respawn: old carry and hit look clear; respawn auto-equip settles clean and next click starts at swing one.
7. Fast double tap TOOLS: one equip runs, second tap is refused as equip busy; carry settles once and no swing starts.
8. Output shows `[Carry] feel pass 97 ready:` and `[Juice] feel pass 97 ready:`; no red errors. R6 only, C0 only, no Right Shoulder.Transform, no R15.
