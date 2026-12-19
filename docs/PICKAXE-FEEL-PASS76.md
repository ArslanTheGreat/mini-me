# Pickaxe Feel Pass 76 (TEST ONLY)

Pickaxe feel pass 76, repo side only, on main 97248a43d (pass 75 landed). Work is only in byte-identical BETA and map copies of
`PickaxeCarry.luau` and `PickaxeJuiceClient.luau`, plus tests, proof frames and docs. R6 only, joint `C0` only, no
`Right Shoulder.Transform`, no R15, no Trail/Aura/Attachment/new parts, no movement, mine, model, Tools or protected `Pickaxe.luau`
edits. TEST ONLY, 0 Studio Play frames, no save, no publish.

Fix commit: `07dab79ad`. Date: 2026-12-18 22:13 CST (Friday).

## What pass 76 found in the pass 75 blend code

1. `blendPoseState` passed `PickaxeCarry.STATE_BLEND_SECONDS` straight to `tonumber` and indexed `st` without checking tables. A NaN or infinite state offset leaked through and could poison the carry axis.
2. `carryBasis` read the new pass 75 keys (`REST_HEAD_MIN_UP`, `BLEND_HEAD_PERTURB`, `HEAD_CLEAR_SIDE`, `HEAD_CLEAR_UP`, `CARRY_C1_X`, and the carry handle X) with no type guard, and the handle X had no upper clamp.
3. The Y clamp `Vector3.new(x, 0.86, z).Unit` lowers Y again when X or Z is large. After the side clearance push, normalising could drop the head axis below 0.86. The second Y push also did not check magnitude, and the final axis was not checked finite.
4. `SWING_BLEND_SECONDS` read had no type guard, and weight had no finite reset after the swing branch. A cancelled swing left `weight` between 0 and 1 with no handback marker.
5. After a swing, the shoulder carry restarted from the rest pose with `base:Lerp(target, eased)` in one frame, so an early cancel could pop the arm.
6. `carryShoulderC0` had no finite check after rotating the grip by the torso.
7. Slash: slot token was incremented without a finite guard; cleanup delay was not checked finite; rapid repeats needed token and total-life guards.
8. Hit bar cleanup time was not checked before `task.delay`; removing the tool mid-fade cancelled the bar tween but left the hit frame tween running.

## What changed

### PickaxeCarry.luau (BETA + map, byte-identical)

- New constants `FEEL_PASS_76 = 76`, `SHOULDER_WAKE_SECONDS = 0.12`; pass 75 constants and the pass 75 ready print are kept.
- `blendPoseState`: rejects non-table state/feel; type-guards `STATE_BLEND_SECONDS`; a non-finite offset stores and returns 0.
- `carryBasis`: type guards for `REST_HEAD_MIN_UP`, `BLEND_HEAD_PERTURB`, `HEAD_CLEAR_SIDE`, `HEAD_CLEAR_UP`, `CARRY_C1_X`; `c1X` clamped to 0.5..2.0; new `headUpClamp(v, minUp)` that lifts Y by `horizontal * minUp / sqrt(1 - minUp^2)` so the unit result is at least `headMinUp`; applied at the first Y clamp and again after the side clearance push; Y push checks magnitude; final axis checked with `finiteVector3` and falls back to `REST_HEAD_UP`; `passC1X` clamped to 0.5..2.0.
- `carryShoulderC0`: rotated grip is checked with `finiteVector3`; a bad torso rotation falls back to the torso-space grip value.
- `step`: type guard for `SWING_BLEND_SECONDS`; `st.wasSwinging` marks an active swing and clears on cancel, clamping `weight` to 0..1; weight reset if non-finite; `st.shoulderWake` smooths 0 to 1 over `SHOULDER_WAKE_SECONDS 0.12` when not swinging and resets to 0 while swinging; after the shoulder lerp, `st.shoulder.C0 = st.shoulderBaseC0:Lerp(st.shoulder.C0, wake)` blends the hand-back in.
- New print `[Carry] feel pass 76 ready: ...` after the pass 75 line.

### PickaxeJuiceClient.luau (BETA + map, byte-identical)

- Slash: slot token finite guard before `slot.token += 1`; `totalLife = seconds + maxDelay + cleanupPad` checked finite and positive (fallback resets `maxDelay = 0`, `cleanupPad = 0.05`); the pass 75 `task.delay(seconds + maxDelay + cleanupPad, ...)` line and the guarded cleanup size are kept.
- Hit bar: `barCleanupSeconds` checked finite and positive before `task.delay`.
- `releaseTool`: cancels and clears `state.frameTween` after the bar tween cancel, before `state.nextSlash = 0`.
- Pass 73/74/75 look values untouched.

### Tests (20 new rounds, fail first)

- `scripts/test/test_pickaxe_feel_pass76_round01..20.py` (20 tests). Failing first on the pre-fix source: `Ran 20 tests in 0.040s FAILED (failures=18, errors=2)`. After fix: `Ran 20 tests in 0.036s OK`.
- Focused pickaxe: `Ran 1841 tests in 1.565s OK (skipped=227)`.
- Movement with base: `Ran 65 tests in 0.421s OK`.
- Count mirror 8749; proof ledger, queue and heading checks clean.

## Proof (`captures/pickaxe-feel-pass76/`)

24 source SVG mockups with `frame.svg` and `note.md` each (20 rounds plus blend-extremes, head-clearance-exact, cancel-handback, rapid-swing), `NOTES.md`, `LOOK-CHECK.md`, `logs/`. Source mockups, not live Studio Play. 0 Studio Play frames.

## Content flags left open

- Shared CC0 tier silhouette.
- Flat Slate contrast on obsidian and uranium.
- Thin 0.285 stud CC0 edge.

## Play check for pass 76 (owed on TahaLaptop)

1. Idle, walk, run, jump, land: pickaxe stays head-up over the right shoulder, no flip.
2. Swing from idle and while moving: windup blends smoothly.
3. Cancel a swing early (release click, stun, unequip, respawn): carry returns clean, no arm pop or stuck weight.
4. Turn while carrying: right arm stays on the grip.
5. Swing down, left and right several times quickly: arcs linger about one second, fade fully, no stuck white bar.
6. Unequip mid hit fade: flash and white bar both stop, no leftover glow.
7. R6 only, C0 only, no red errors; Output shows `[Carry] feel pass 76 ready:`.
