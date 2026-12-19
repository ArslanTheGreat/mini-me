# Pickaxe Feel Pass 77 (TEST ONLY)

Pickaxe feel pass 77, repo side only, on main bc457694d (pass 76 landed). Work is only in byte-identical BETA and map copies of
`PickaxeCarry.luau` and `PickaxeJuiceClient.luau`, plus tests, proof frames and docs. `PickaxeJuice.luau`, protected `Pickaxe.luau`,
`Tools.luau`, the 13 Boofy read-only files, movement and the mine stay untouched. R6 only, joint `C0` only, no
`Right Shoulder.Transform`, no R15. TEST ONLY, 0 Studio Play frames, no save, no publish.

Fix commit: `4cb291eea`. Date: 2026-12-18 22:28 CST (Friday).

## What pass 77 found and fixed

### Swing arcs (PickaxeJuiceClient.luau)

1. A stage 2 or 3 swing took its tilt and side from the stage row even when `sweep` disagreed with the arc row, so a left or right arc could draw on the wrong side.
2. `arcSide` now follows the sweep sign (left sweep flips a right side to left and the reverse), and `tiltDeg` flips when the named swing and sweep disagree.
3. A swing row and arc row with different keys now clear the arc row, so a swapped or mirrored arc cannot draw.
4. Arc lead and tail segments are clamped to a vertical band of `radius * 1.05` around the arc centre, keeping the start and end near the pick head to hip range.
5. `startFade` now skips a destroyed arc, and wraps `tween:Play()` in pcall; a failed play hides the arc at once. This closes a gray ghost path.
6. A slash slot reused under overlap now hides its old arcs before the new swing writes new values; with the token guards this stops slow fades ghosting through rapid swings.

### Impact (PickaxeJuiceClient.luau)

7. Break cue: a breaking blow now holds the screen flash longer (`breakImpactFrameHold` 1.15, capped 1..1.4) after the streak hold and before `impactFrame.Visible = true`.
8. Ore hit: the white bar now holds longer on ore (`oreImpactBarHold` 1.12, capped 1..1.4); `barCleanupSeconds` takes the boosted `barSeconds` and cleanup still waits `barCleanupSeconds + barPad`, so the fade is not clipped.
9. Seam and ore colours, pass 73/74/75/76 values and break slash cues are kept.

### Carry (PickaxeCarry.luau)

10. `clearAttributes` now clears `HG_PickCarryBlend`, `HG_PickCarryHeadUp` and `HG_PickCarryIdleRest` so unequip and respawn leave no stale carry flags.
11. New `attachInCharacter` helper, used by the first spawn and by `CharacterAdded` inside pcall with a warn fallback: spawn or respawn with the pickaxe already in hand re-attaches the shoulder carry.
12. `attach` seeds `air = 1` and `wasAir = true` from the Humanoid state (Jumping or Freefall) inside pcall, so a tool added mid-jump starts in the air pose and the next landing still fires.
13. Fresh state starts with `wasSwinging = false` and `shoulderWake = 0`; `detach` clears `wasSwinging`, `shoulderWake` and `returnHold` before restore.
14. A cancelled swing from idle or while moving also clears `returnHold`, so a stale hold cannot force the carry off.
15. `isSwinging`: an active numeric swing frame now wins over a stale `HG_SwingDone` flag from the last swing, so rapid click spam still blends the carry into windup. Bare hand and empty swing stay inert through the existing target and attach checks.
16. New constant `FEEL_PASS_77 = 77` and print `[Carry] feel pass 77 ready: ...`.

### Tests (20 new rounds, fail first)

- `scripts/test/test_pickaxe_feel_pass77_round01..20.py`. Failing first on pre-fix source: `Ran 20 tests in 0.019s FAILED (failures=18, errors=2)`. After fix: `Ran 20 tests in 0.018s OK`.
- Focused pickaxe: `Ran 1861 tests in 1.056s OK (skipped=227)`.
- Movement with base: `Ran 65 tests in 0.252s OK`.
- Count mirror 8849; proof ledger, queue and heading checks clean.

## Proof (`captures/pickaxe-feel-pass77/`)

24 source SVG mockups with `frame.svg` and `note.md` each (20 rounds plus arc-3-swings, impact-seam-vs-ore, carry-equip-cycle, cancel-and-spam), `NOTES.md`, `LOOK-CHECK.md`, `logs/`. Source mockups, not live Studio Play. 0 Studio Play frames.

## Out of scope (open owner calls)

- Shared CC0 tier silhouette.
- Flat Slate contrast on obsidian and uranium.
- Thin 0.285 stud CC0 edge.

## Play check for pass 77 (owed on TahaLaptop)

1. Swing down, left and right: arc moves and leans with the swing side, no mirrored or swapped arc; arc top and bottom line up with the pick head and hip.
2. Swing fast several times in a row: every arc fades out fully; no gray ghost or stuck white bar.
3. Hit a seam: star and hit bar pop and fade fully. Hit ore: bar holds a touch longer. Break a seam: flash and arc read stronger than a plain hit.
4. Unequip and re-equip while idle, walking and running; add the tool mid-jump; spawn or respawn with the tool in hand.
5. Cancel a swing by release click, stun, unequip and respawn from idle and while moving; rapid click spam; bare hand empty swing.
6. R6 only, C0 only, no red errors; Output shows the pass 77 ready lines.
