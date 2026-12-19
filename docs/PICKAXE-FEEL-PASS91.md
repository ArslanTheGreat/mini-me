# Pickaxe Feel Pass 91 - clean-up and coverage after passes 73-90 (TEST ONLY)

Date: 2026-12-19 01:08 CST (Saturday). Fix commit `129dd5a23`. TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish.

## What changed
1. **PHONE_LAYOUT was a stale constant list.** Seven fields were never read; live code hardcoded the same values. Source was wrong. Added `viewMin = 480` and `viewMax = 900`; slash, flash, tint, bar and Client phone checks now read `PHONE_LAYOUT`. Old pass 82/83/84 test pins refreshed. Values unchanged.
2. **Phone comments named the old pass 82 rule.** Both `phoneNow` headers said touch or small viewport; pass 83 requires touch and a phone-sized viewport. Source comments fixed.
3. **Three state fields were dead.** `state.impactSlot`, `state.slashFrame` and `state.impactFrame` were only written and cleared. Removed all of them; live `seamStageCue.slot`, `swingSlashDone` and local `hitFrame` stay. Old pass 81/82/88/89 pins refreshed.
4. **Four old stage readers were dead stores.** Slash, sparks, impact frame and head point read the stage, then overwrote through `swingStageNow` and ran a second clamp. Each now calls `swingStageNow(..., 1)` once. Pass 33/40/42/43/54/90 pins refreshed.
5. **Stale swingSlash comment** corrected; the removed `state.slashFrame` write no longer described live behavior.
6. New pass 91 markers and ready prints in both files.

## Constants that disagree
No source constant disagreed with pass 73-90 docs after comparison; all numbers stayed. Source was wrong about dead duplicate literals and stale comments, not values. Pass 82/83 docs need no value edit.

## Call sites and attribute writers
- Every helper in both files is called or passed as a callback (test round 17).
- Every attribute read in both files has a writer in BETA source (test round 18). `HG_PickCarry*` proof attributes have no runtime reader; they are written for tests and docs.

## What stays out (open owner calls)
Shared tier silhouette, flat Slate contrast, thin edge, protected `Pickaxe.luau`, `Tools.luau` and `PickaxeJuice.luau`, movement, mine, Boofy's 13 read-only files, `MineLifeClient.luau`, `SAVE-LOCK.md`.

## Tests (20 new rounds, fail first)
- `scripts/test/test_pickaxe_feel_pass91_round01..20.py`. Failing first on pre-fix source: `Ran 20 tests in 0.283s FAILED (failures=20)`. After fix: `Ran 20 tests in 0.278s OK`.
- Focused pickaxe: `Ran 2141 tests in 1.988s OK (skipped=227)`.
- Movement with base: `Ran 65 tests in 0.232s OK (skipped=1)`.
- Count mirror 9569 before merge; 9609 final on the merged tree (origin map audit pass 52 and NPC audit pass 51 kept both sides).

## Proof (`captures/pickaxe-feel-pass91/`)
20 source SVG mockups with `frame.svg` and `note.md` each, `NOTES.md`, `LOOK-CHECK.md`, `logs/`. Source mockups, not live Studio Play. 0 Studio Play frames.

## Phone and Studio Play check for pass 91 (owed on TahaLaptop and the owner's phone)
1. Swing and hit seams on desktop and phone: arc, flash, hit bar and number match pass 90.
2. Phone: slash readable, flash and bar light, numbers inside 320 px.
3. Equip, unequip, tier swap, respawn and cancel: carry clean; seam cues stay on seams.
4. Output shows `[Carry] feel pass 91 ready:` and `[Juice] feel pass 91 ready:`; no red errors.
5. R6 only, C0 only, no `Right Shoulder.Transform`, no R15.
