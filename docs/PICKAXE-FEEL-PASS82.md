# Pickaxe Feel Pass 82 (TEST ONLY)

Pickaxe feel pass 82, repo side only, on main e6e3449c4 (pass 81 landed). Work is only in byte-identical BETA and map copies of
`PickaxeCarry.luau` and `PickaxeJuiceClient.luau`, plus tests, proof frames and docs. `PickaxeJuice.luau`, protected `Pickaxe.luau`,
`Tools.luau`, the 13 Boofy read-only files, movement and the mine stay untouched. R6 only, joint `C0` only, no
`Right Shoulder.Transform`, no R15. TEST ONLY, 0 Studio Play frames, no save, no publish.

Fix commit: `1e4e0da9c`. Date: 2026-12-18 23:27 CST (Friday).

## Focus: the phone player

Touch input, tapping the 3D world, tapping while a panel is open and after closing it, hold and drag, small screen layout, and bare hand
on touch.

## Real faults fixed in the allowed lane

### PickaxeCarry.luau

1. **Carry had no phone or small-screen awareness.** Added `UserInputService` and `phoneNow()`, which reads `TouchEnabled` and the
   camera `ViewportSize` with type, camera and finite checks. `step` stores `st.phone` and reports `HG_PickCarryPhone`; `clearAttributes`
   clears it.
2. **The shoulder rest never adapted to a small screen.** `carryShoulderC0` now scales the shoulder grip by `PHONE_REST_SCALE = 0.86`
   when `st.phone` is true, using a guarded scale, so the carried pickaxe sits closer to the torso on a phone.
3. **No new input listeners.** Carry still reads only the shared combo phase and swing frame attributes, so touch and mouse follow the
   same path and cannot double a swing. New `FEEL_PASS_82 = 82` and `[Carry] feel pass 82 ready:` print.

### PickaxeJuiceClient.luau

4. **Juice had no phone layout.** Added `UserInputService`, `phoneNow()` and a touch drag guard with `TOUCH_DRAG_SLOP = 18`.
5. **Phone hit number and slash arc were fixed at desktop sizes.** The pooled hit number now uses at least 32 text size on a phone;
   the slash arc gets a radius floor of 1.8 and a thickness floor of 0.20 so it stays readable on a small screen.
6. **The full-screen flash and hit bar could cover a phone screen.** On a phone, flash scale is capped at 1.0, flash transparency is
   raised to at least 0.62, tint brightness and contrast are capped, and the hit bar is capped at 0.62 width and at least 0.012 tall.
7. **A touch drag could arm or leave a swing arc.** Touch handlers track one input; a move over 18 px clears `lastSwingFrame` and
   `swingSlashDone` and sets `touchDragging`. `swingSlash` returns on a drag (after the bare hand guard), and the frame watcher clears
   memory and returns on a drag. Touch end clears the drag memory. `clearLook`, `releaseTool` and `watchCharacter` clear touched drag
   memory so the first tap after spawn or rejoin is clean. New `[Juice] feel pass 82 ready:` print.

## Touch path outside the allowed files (documented, not edited)

These touch-path faults live in `PickaxeClient.luau`, `MineLifeClient.luau` or the Boofy HUD files, which this pass may not edit. They are
reported here for the owner of those files.

- **Touch swings on release, not on press.** `MineLifeClient.luau` `onSwingAction` stores the touch on `Begin` and calls `swing()` on
  `End` when the finger moved at most `TOUCH_TAP_SLOP = 18` px. A long stationary hold therefore fires one swing on release, not on
  touch down. There is no auto-repeat in the client path, so hold does not chain swings.
- **Panel opened between touch begin and release.** `onSwingAction` checks `edgeMenuOpen()` only on `Begin`, not on `End`. If a touch
  starts in the world and a HUD panel opens before the finger lifts in place, the release can still call `swing()` while the panel is
  open. This belongs in `MineLifeClient.luau`, not the feel lane.
- **Panel tap and first tap after closing.** Whether a tap on a HUD button is swallowed, and whether the first tap after closing a panel
  reaches `HG_Swing`, is decided by `HudButtons`/`HudClient` (Boofy read-only) and `ContextActionService` bind order in
  `MineLifeClient.luau`. Not edited here.
- **Second desktop trigger and cooldown.** `MineLifeClient.luau` binds `HG_Swing` to `MouseButton1`, `Touch`, `F` and `ButtonX`, and
  `Tool.Activated` is a second desktop trigger; the cooldown in `swing()` ignores an extra click inside `nextSwingAt`. Touch and mouse
  therefore use the same combo phase and swing frame attributes, with no separate input listener in Carry or Juice.
- **Touch detail is not queued.** A click during cooldown is ignored with the `[Swing] click ignored` print, per the repo rule; no
  feel-lane queue was added.

## What stays out (open owner calls)

Shared CC0 tier silhouette, flat Slate contrast on obsidian and uranium, thin 0.285 stud edge, protected `Pickaxe.luau` and movement.
`PickaxeJuice.luau` stays untouched (sha256 `3a55f902fdc2262a`, 39766 B). Pass 81 and earlier values stay.

## Tests (20 new rounds, fail first)

- `scripts/test/test_pickaxe_feel_pass82_round01..20.py`. Failing first on pre-fix source: `Ran 20 tests in 0.030s FAILED (failures=18, errors=2)`. After fix: `Ran 20 tests in 0.053s OK`.
- Focused pickaxe: `Ran 1961 tests in 3.519s OK (skipped=227)`.
- Movement with base: `Ran 65 tests in 0.703s OK`.
- Count mirror 9089; proof ledger, queue and heading checks clean.

## Proof (`captures/pickaxe-feel-pass82/`)

24 source SVG mockups with `frame.svg` and `note.md` each (20 rounds plus phone-layout, touch-drag, first-tap, outside-path), `NOTES.md`, `LOOK-CHECK.md`, `logs/`. Source mockups, not live Studio Play. 0 Studio Play frames.

## Phone and Studio Play check for pass 82 (owed on TahaLaptop and the owner's phone)

1. Tap a seam with the pickaxe in hand: one tap gives one hit and one swing look; touch and mouse-style input do not double the swing.
2. Open a UI panel and tap the world: no swing. Close the panel and tap once: the first tap is not swallowed and swings.
3. Hold still: no auto-repeat swing. Drag or scroll over the screen: no swing and no stuck swing look.
4. Phone screen: carry pickaxe stays in frame, slash arc reads clearly, hit bar stays in the middle and the flash does not wash out the screen.
5. Tap with a bare hand: no arc, slash, hit look or Output about hits.
6. Spawn or rejoin and tap at once: first swing looks clean, pattern starts at swing one.
7. Carry and Output show `[Carry] feel pass 82 ready:` and `[Juice] feel pass 82 ready:`; R6 only, C0 only, no red errors.

## Merge note

Merged origin/main `b594903fa` keeping both sides (union markdown, their README and progress feed). Final merged tree count: 9129.
