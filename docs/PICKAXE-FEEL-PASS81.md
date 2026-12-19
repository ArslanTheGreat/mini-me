# Pickaxe Feel Pass 81 (TEST ONLY)

Pickaxe feel pass 81, repo side only, on main ab6301762 (pass 80 landed). Work is only in byte-identical BETA and map copies of
`PickaxeCarry.luau` and `PickaxeJuiceClient.luau`, plus tests, proof frames and docs. `PickaxeJuice.luau`, protected `Pickaxe.luau`,
`Tools.luau`, the 13 Boofy read-only files, movement and the mine stay untouched. R6 only, joint `C0` only, no
`Right Shoulder.Transform`, no R15. TEST ONLY, 0 Studio Play frames, no save, no publish.

Fix commit: `310aba9d5`. Date: 2026-12-18 23:14 CST (Friday).

## Focus: timing feel between the click, the swing and the hit

Swing frame timing, cooldown and combo, combo reset on cancel/unequip/tier swap/respawn/teleport, clean first swing after spawn or
rejoin, and the pass 78 `HG_SwingFrameNow` watcher against the combo phase under rapid clicks and frame drops.

## Real faults fixed

### PickaxeCarry.luau

1. **Teleport did not reset the swing or the cancel fields.** The teleport branch cleared air, fall and land but left `wasSwinging`, `returnHold` and the shoulder wake as they were, so a swing cut by a teleport kept its cancel memory. It now clears `wasSwinging`, `shoulderWake` and `returnHold` and sends `HG_PickSwingReset`.
2. **A cancelled swing did not tell the hit look.** The cancel branch now sends `HG_PickSwingReset` after the cancel fields clear, so the next click starts at swing one and the old look timing is dropped.
3. **Idle carry kept reporting the old combo stage.** `step` now forces `stageShown = 1` before the clamped `HG_PickCarryStage` write whenever no swing is active, so a stale combo stage cannot leak into the next click.
4. **Fresh attach and reset.** `attach` starts `HG_PickCarryStage` at one after clearing flags; `reset` sends `HG_PickSwingReset` on the current character after clearing attributes. New `FEEL_PASS_81 = 81`, `SWING_RESET_ATTR = "HG_PickSwingReset"` and `[Carry] feel pass 81 ready:` print.

### PickaxeJuiceClient.luau

5. **The hit look could double the arc.** The fallback slash in `onImpact` ran without setting `swingSlashDone`, so a fresh swing frame or late combo phase could play a second arc. The fallback now records `slashFrame`, sets `swingSlashDone = true`, and keeps the hit frame.
6. **Watcher, arc and hit look read the frame separately.** Added `swingFrameNow(character)`, which validates `HG_SwingFrameNow` as a non-negative finite number or nil. The watcher, `swingSlash` and `onImpact` now share it; `state.slashFrame` and `state.impactFrame` hold the frames.
7. **The pass 78 watcher fought the combo phase.** A fresh frame now starts one swing-start arc only when the combo is already active and a previous swing frame exists. Idle frames are ignored and clear the frame memory. A long gap with an early frame (late click) counts fresh; a dropped forward frame inside a swing does not. `state.lastSwingWall` tracks the gap.
8. **Stale timing on reset, unequip, swap, respawn and rejoin.** `clearLook` and `releaseTool` clear `lastSwingWall`, `impactFrame` and `slashFrame`. `watchCharacter` clears the frame and combo timing before binding, and a new `HG_PickSwingReset` watcher clears timing and calls `clearLook()`. The idle combo phase branch also clears the frame memory. New `[Juice] feel pass 81 ready:` print.

Cooldown and pattern timer stay in `MineLifeClient` and `PickaxeClip`: one click owns one swing, a click during the cooldown is ignored, and the three-swing pattern resets after the documented 1.0 s timer. Pass 81 makes the feel look follow those rules without double or late arcs.

## What stays out (open owner calls)

Shared CC0 tier silhouette, flat Slate contrast on obsidian and uranium, thin 0.285 stud edge, protected `Pickaxe.luau` and movement.
`PickaxeJuice.luau` stays untouched (sha256 `3a55f902fdc2262a`, 39766 B). Pass 80 and earlier values stay.

## Tests (20 new rounds, fail first)

- `scripts/test/test_pickaxe_feel_pass81_round01..20.py`. Failing first on pre-fix source: `Ran 20 tests in 0.020s FAILED (failures=17, errors=3)`. After fix: `Ran 20 tests in 0.025s OK`.
- Focused pickaxe: `Ran 1941 tests in 1.363s OK (skipped=227)`.
- Movement with base: `Ran 65 tests in 0.282s OK`.
- Count mirror 9029; proof ledger, queue and heading checks clean.

## Proof (`captures/pickaxe-feel-pass81/`)

24 source SVG mockups with `frame.svg` and `note.md` each (20 rounds plus swing-frame, teleport-cancel, idle-frames, rapid-clicks), `NOTES.md`, `LOOK-CHECK.md`, `logs/`. Source mockups, not live Studio Play. 0 Studio Play frames.

## Play check for pass 81 (owed on TahaLaptop)

1. One swing: swing-start slash, hit bar and impact flash land with the stat hit, one hit per click.
2. Rapid clicks and frame drops: one arc per swing, no double or lost hit.
3. Click during cooldown: ignored or queued per repo rules, no extra hit and no late arc after the swing ends.
4. Pause longer than the documented combo timer, then click: pattern starts at swing one (down).
5. Cancel, unequip, tier swap, respawn and teleport: next click starts at swing one and no stale hit look carries over.
6. Spawn or rejoin and click at once: first swing is clean.
7. Carry and Output show `[Carry] feel pass 81 ready:` and `[Juice] feel pass 81 ready:`; R6 only, C0 only, no red errors.

## Merge note

Merged origin/main `7a8090507` keeping both sides (union markdown, their README and progress feed). Final merged tree count: 9069.
