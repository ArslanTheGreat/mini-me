# Pickaxe Feel Pass 83: phone edges, shared flag agreement, touch memory and rotation (TEST ONLY)

Pass 83 is a TEST ONLY pass in the pickaxe carry and juice lane on top of pass 82. It changes only `PickaxeCarry.luau` and `PickaxeJuiceClient.luau`, BETA and map copies, plus tests, proof frames and docs. `PickaxeJuice.luau`, protected `Pickaxe.luau`, `Tools.luau`, the 13 Boofy read-only files, `MineLifeClient.luau`, movement and the mine stay untouched. R6 only, joint `C0` only, no `Right Shoulder.Transform`, no R15. TEST ONLY, 0 Studio Play frames, no save, no publish.

Fix commit: `a4418d2c5`. Date: 2026-12-18 23:42 CST (Friday).

## Real faults fixed

### PickaxeCarry.luau
1. **Small non-touch windows were misread as phones.** `phoneNow()` returned `(touch and (small or missing)) or small`, so an 800x600 or 400x300 desktop window was treated as a phone even without touch. Now a phone requires `TouchEnabled` and a short side up to 480 or both sides up to 900; a small desktop window is never a phone and a missing camera only counts on touch.
2. **The phone flag could change mid-swing.** `step` now latches `st.phone` while `HG_ComboPhase == "active"` and recomputes `phoneNow()` when idle, so Carry and Juice cannot disagree during a swing or a rotation. The existing eased `C0` lerp re-rests the shoulder smoothly.
3. **`HG_PickCarryPhone` lifecycle** stays with the other carry flags: set each step, cleared on unequip, reset, destroy, tier swap and respawn, and recomputed for the new viewport after idle.

### PickaxeJuiceClient.luau
4. **Juice ignored Carry's phone flag.** `phoneNow()` now reads `HG_PickCarryPhone` first and falls back to its own touch and viewport read. Its threshold matches Carry (touch required; short side 480 or both sides 900).
5. **The hit number phone floor was only applied at pool creation.** Every hit number now keeps at least 32 text size on a phone. `PHONE_LAYOUT` records the pass 82 floors and caps; when the flag is false the desktop number, arc, flash and bar values are unchanged.
6. **Touch drag memory could stick or be cleared by a second finger.** Added `TOUCH_LOST_SECONDS = 0.75`, `touchWall`, `clearTouchMemory()` and `clearStaleTouch()`. `TouchStarted`, `TouchMoved` and `TouchEnded` ignore a second input, `TouchMoved` ignores no primary, `TouchEnded` clears drag memory for the primary or when none is tracked, `WindowFocusReleased` clears memory and the frame, and `swingSlash` and the watcher clear stale touch before the drag guard. `touchWall` resets in `clearLook`, `releaseTool` and `watchCharacter`. A drag under 18 px never sets the drag flag.
7. New ready prints `[Carry] feel pass 83 ready:` and `[Juice] feel pass 83 ready:`.

## Stale pass 82 tests refreshed
The stricter touch-only threshold contradicts four pass 82 expectations that a small non-touch window is a phone: `test_pickaxe_feel_pass82_round02.py`, `round03`, `round09`, `round10` and `captures/pickaxe-feel-pass82/gen_tests.py` now expect `phone(False, 400, 300)` and `phone(False, 500, 400)` false and pin the new helper lines. All other pass 82 lines and values stay.

## What stays out (open owner calls)
Shared CC0 tier silhouette, flat Slate contrast on obsidian and uranium, thin 0.285 stud edge, protected `Pickaxe.luau` and movement. `PickaxeJuice.luau` stays untouched (sha256 `3a55f902fdc2262a`, 39766 B). Outside-lane touch faults in `MineLifeClient.luau` and HUD files remain documented in `docs/PICKAXE-FEEL-PASS82.md`, not edited.

## Tests (20 new rounds, fail first)
- `scripts/test/test_pickaxe_feel_pass83_round01..20.py`. Failing first on pre-fix source: `Ran 20 tests in 0.027s FAILED (failures=15, errors=5)` (all 20 failed or errored). After fix: `Ran 20 tests in 0.024s OK`.
- Focused pickaxe: `Ran 1981 tests in 1.675s OK (skipped=227)`.
- Movement with base: `Ran 65 tests in 0.279s OK`.
- Count mirror 9149 before merge; 9189 final on the merged tree (origin NPC pass 48 and map audit pass 47 kept both sides).

## Proof (`captures/pickaxe-feel-pass83/`)
24 source SVG mockups with `frame.svg` and `note.md` each (20 rounds plus phone-sizes, layout-values, touch-memory, rotation), `NOTES.md`, `LOOK-CHECK.md`, `logs/`. Source mockups, not live Studio Play. 0 Studio Play frames.

## Phone and Studio Play check for pass 83 (owed on TahaLaptop and the owner's phone)
1. Phone portrait and landscape: carry rests closer at the shoulder, hit numbers stay at least 32, slash arc reads clearly, hit bar stays narrow and the flash does not wash out the screen.
2. Rotate the phone mid-swing: carry and juice keep one phone layout; rotate mid-carry: the pickaxe re-rests cleanly after idle with no pop.
3. Second finger while dragging, finger lifted outside the screen, touch cancelled or app backgrounded: no stuck drag flag, next tap swings once.
4. Small jitter drag under 18 px: no drag flag, the tap arcs once; a drag over 18 px starts no arc.
5. Studio Play on TahaLaptop and a small desktop window: desktop look stays as before and the small window is not treated as a phone.
6. Unequip, reset, destroy, tier swap and respawn: `HG_PickCarryPhone` clears and recomputes; Output shows `[Carry] feel pass 83 ready:` and `[Juice] feel pass 83 ready:`; R6 only, C0 only, no red errors.
