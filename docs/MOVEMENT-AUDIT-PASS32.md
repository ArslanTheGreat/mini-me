# Movement audit pass 32 (repo side, R6, TEST ONLY)

Pass 32 runs on `main` after the closed pass 31 (`c66aa47d`, `bb9dd9da`, `eaffcced`, `8f3e235f`, `e30e5f38`, `docs/MOVEMENT-AUDIT-PASS31.md`) and the complete v794 baseline. Pass 32 is the next free number after pass 31; no movement audit pass 32 or higher was on newest `main` when this pass started. This pass adds **20 fresh rounds, rounds 1 to 20**, each with a test that failed first on old source, a real fix, a passing focused test, proof under `captures/movement-audit-pass32/round-NN/`, a `TEST ONLY` ledger row, a `FROM: BUCK` claim-holds heading on `BOARD-BUFFY.md`, and a push to `main`.

**Scope:** idle, walking, sprinting, jumping takeoff/air/landing, crouching/crawling, sliding, rolling, vaulting, dashing, wall running, boost, backward and strafing, judged against Master's MP4 clips 8865 to 8868 (lean into turn, knee lift, stride, planted feet, reversal). All 20 rounds stay **TEST ONLY**, **0 Studio Play frames**; real Studio Play proof on TahaLaptop against Master's MP4 clips 8865 to 8868 is owed for every round. No save, no publish; `SAVE-LOCK.md` read only and not edited; Boofy's read-only files, pickaxe files, gait R3 (`7aef911e`, `8231eeb9`), the sprint lean owner call, `BACKWARD_DOT = -0.2`, cadence noise, locked baseline lines, `MovePoseRunner` 735 lines and pins 193/194 and 535/536, parked chibis and mine files untouched.

**Freshness:** every round names what it does that pass 31 and passes 1 to 30 did not. Pass 32 adds new guards in MovePose.alpha non-number dt and MovePose.step non-table input, non-table state and unknown state.direction; MoveClip.phaseStep negative speed; SprintStamina.step negative stored value and pause and SprintStamina.spend non-boolean exhausted; StancePose.normalize whitespace; Parkour.wallNormal non-table wall, Parkour.step cooldown values and input.fallSpeed; FootIK.targetFor table components and FootIK.step stored Weight range; MoveFeel.armFrame root BasePart; PlayerMoves.writeParkour stance and probeClimbWall flatUnit; FootDust.showCrater non-vector position and normal; SprintWind.follow root BasePart; GaleWind.play root BasePart.

## Round table

| round | owner area | what round does new | fix commit | proof |
| --- | --- | --- | --- | --- |
| 1 | `MovePose.alpha` | Alpha guards a non-number dt before the compare. | `d784ea0a` | TEST ONLY |
| 2 | `MovePose.step` | Step replaces a non-table input with an empty table. | `98c486c5` | TEST ONLY |
| 3 | `MovePose.step` | Step returns a non-table state unchanged. | `98c486c5` | TEST ONLY |
| 4 | `MovePose.step` | Step resets a non-string or unknown stored direction to forward. | `98c486c5` | TEST ONLY |
| 5 | `MoveClip.phaseStep` | phaseStep clamps a finite negative speed to 0. | `a8c6af24` | TEST ONLY |
| 6 | `SprintStamina.step` | Step clamps a finite negative stored value to 0. | `a8c6af24` | TEST ONLY |
| 7 | `SprintStamina.step` | Step clamps a finite negative stored pause to 0. | `a8c6af24` | TEST ONLY |
| 8 | `SprintStamina.spend` | spend resets a non-boolean exhausted flag to false. | `a8c6af24` | TEST ONLY |
| 9 | `StancePose.normalize` | normalize trims whitespace before lowercasing. | `b66be9c7` | TEST ONLY |
| 10 | `Parkour.wallNormal` | wallNormal returns zero components for a non-table wall. | `b66be9c7` | TEST ONLY |
| 11 | `Parkour.step` | Step sanitizes each cooldown value with tonumber and finite non-negative guards. | `b66be9c7` | TEST ONLY |
| 12 | `Parkour.step` | Step sanitizes input.fallSpeed with tonumber and finite guards. | `b66be9c7` | TEST ONLY |
| 13 | `FootIK.targetFor` | targetFor converts table foot components with tonumber. | `7ae3ac3a` | TEST ONLY |
| 14 | `FootIK.step` | Step clamps a stored per-leg Weight to 0..1. | `7ae3ac3a` | TEST ONLY |
| 15 | `MoveFeel.armFrame` | armFrame clears a non-BasePart root to nil. | `7ae3ac3a` | TEST ONLY |
| 16 | `PlayerMoves.writeParkour` | writeParkour keeps only stand, crouch or prone and defaults to stand. | `7ae3ac3a` | TEST ONLY |
| 17 | `PlayerMoves.probeClimbWall` | probeClimbWall uses flatUnit for move and look directions and refuses nil. | `7ae3ac3a` | TEST ONLY |
| 18 | `FootDust.showCrater` | showCrater requires a userdata or table position and normal. | `5cf438bf` | TEST ONLY |
| 19 | `SprintWind.follow` | follow requires root:IsA("BasePart") before the velocity read. | `5cf438bf` | TEST ONLY |
| 20 | `GaleWind.play` | play returns false for a non-BasePart root before stop and the timer. | `5cf438bf` | TEST ONLY |

## Round details

### Round 01 - MovePose.alpha
**New in pass 32:** Pass 25 round 01 guarded non-finite ease seconds and earlier passes checked NaN/infinite dt, not a non-number dt.
**Roasted:** A string, table or boolean dt reached the `dt <= 0` compare and errored.
**Fixed:** alpha checks type(dt) before the compare and returns 0 for a non-number.
**Verified:** TEST ONLY. Test `scripts/test/test_movement_pass32_round01.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `d784ea0a`. Proof under `captures/movement-audit-pass32/round-01/`.
**Play check:** Turn left and right at walk and sprint; a bad dt probe holds the pose still. Check lean into turn and stride in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 02 - MovePose.step
**New in pass 32:** Pass 31 round 01 sanitized the speed and move fields of a table input, not a non-table input.
**Roasted:** A number, string or boolean input errored on input.speed before any field guard.
**Fixed:** step replaces a non-table input with an empty table before reading speed, move and heading.
**Verified:** TEST ONLY. Test `scripts/test/test_movement_pass32_round02.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `98c486c5`. Proof under `captures/movement-audit-pass32/round-02/`.
**Play check:** Walk, sprint and stop; a bad input probe reads idle. Check lean into turn and stride in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 03 - MovePose.step
**New in pass 32:** Earlier passes guarded stored state fields, not a non-table state passed to step.
**Roasted:** A non-table state errored on state.yaw at step entry.
**Fixed:** step returns a non-table state unchanged before reading or writing any field.
**Verified:** TEST ONLY. Test `scripts/test/test_movement_pass32_round03.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `98c486c5`. Proof under `captures/movement-audit-pass32/round-03/`.
**Play check:** Respawn and move; a bad state probe returns without erroring. Check reversal in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 04 - MovePose.step
**New in pass 32:** Pass 8 and pass 9 checked the heading row assignment and angle lookup, not a corrupted stored direction.
**Roasted:** A non-string or unknown stored direction was published as outDirection and looked up in ANGLES.
**Fixed:** step resets a non-string or unknown state.direction to forward before the angle row lookup.
**Verified:** TEST ONLY. Test `scripts/test/test_movement_pass32_round04.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `98c486c5`. Proof under `captures/movement-audit-pass32/round-04/`.
**Play check:** Strafe left and right; an unknown stored direction reads forward. Check stride and planted feet in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 05 - MoveClip.phaseStep
**New in pass 32:** Pass 25 round 05 rejected non-finite phase and dt, not a finite negative speed.
**Roasted:** A finite negative speed moved the clip phase backwards while MovementClips carries the backward sign separately.
**Fixed:** phaseStep clamps v below 0 to 0 before the phase step.
**Verified:** TEST ONLY. Test `scripts/test/test_movement_pass32_round05.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `a8c6af24`. Proof under `captures/movement-audit-pass32/round-05/`.
**Play check:** Walk backward and forward; the clip phase only advances on a negative speed probe. Check reversal in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 06 - SprintStamina.step
**New in pass 32:** Pass 30 round 07 sanitized non-number, NaN and infinite stored value and pause, not a finite negative value.
**Roasted:** A finite negative stored value never refilled past 0 and reported a negative bar.
**Fixed:** step clamps a negative stored state.value to 0 after the finite check.
**Verified:** TEST ONLY. Test `scripts/test/test_movement_pass32_round06.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `a8c6af24`. Proof under `captures/movement-audit-pass32/round-06/`.
**Play check:** Sprint and rest; a negative bar probe refills from 0. Check sprint stride and reversal in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 07 - SprintStamina.step
**New in pass 32:** Pass 30 round 07 sanitized non-number, NaN and infinite stored pause, not a finite negative pause.
**Roasted:** A finite negative stored pause delayed the refill for the whole negative time.
**Fixed:** step clamps a negative stored state.pause to 0 before adding dt.
**Verified:** TEST ONLY. Test `scripts/test/test_movement_pass32_round07.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `a8c6af24`. Proof under `captures/movement-audit-pass32/round-07/`.
**Play check:** Sprint, stop and refill; a negative pause probe refills after 0.6 s. Check stride in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 08 - SprintStamina.spend
**New in pass 32:** Pass 31 round 07 fixed the flag in step and pass 31 round 06 guarded the spend state type, not the flag itself in spend.
**Roasted:** A string or number exhausted lock stayed in place while a held action drained the bar.
**Fixed:** spend resets a non-boolean state.exhausted to false before the drain branch.
**Verified:** TEST ONLY. Test `scripts/test/test_movement_pass32_round08.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `a8c6af24`. Proof under `captures/movement-audit-pass32/round-08/`.
**Play check:** Crouch and climb with a bad exhausted probe; the bar drains without a stuck lock. Check stance and knee lift in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 09 - StancePose.normalize
**New in pass 32:** Pass 28 round 18 trimmed only StancePoseRunner.readStance, not the shared normalize helper.
**Roasted:** A padded stance name from a direct caller fell back to stand.
**Fixed:** normalize matches and trims the padded name before the stance test.
**Verified:** TEST ONLY. Test `scripts/test/test_movement_pass32_round09.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `b66be9c7`. Proof under `captures/movement-audit-pass32/round-09/`.
**Play check:** Crouch and prone with a padded HG_Stance value; the stance reads crouch or prone. Check crouch and knee lift in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 10 - Parkour.wallNormal
**New in pass 32:** Pass 26 round 11 guarded non-finite normal components and pass 28 round 09 guarded canClimb, not wallNormal on a non-table wall.
**Roasted:** wallTilt(5) indexed wall.normal on a number and errored.
**Fixed:** wallNormal returns 0, 0, 0 for a non-table wall before reading wall.normal.
**Verified:** TEST ONLY. Test `scripts/test/test_movement_pass32_round10.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `b66be9c7`. Proof under `captures/movement-audit-pass32/round-10/`.
**Play check:** Hold forward into a wall; a bad wall probe reads tilt 0 and no climb. Check planted feet and stride in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 11 - Parkour.step
**New in pass 32:** Pass 30 round 20 rebuilt a missing or non-table cooldown table, not the per-key values.
**Roasted:** A string cooldown errored on the subtraction and a NaN stayed non-finite.
**Fixed:** step normalizes each cooldown value with tonumber and a finite non-negative guard before decrementing.
**Verified:** TEST ONLY. Test `scripts/test/test_movement_pass32_round11.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `b66be9c7`. Proof under `captures/movement-audit-pass32/round-11/`.
**Play check:** Dash, slide and vault in turn; a corrupted cooldown probe cools to 0. Check knee lift and reversal in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 12 - Parkour.step
**New in pass 32:** No earlier pass guarded input.fallSpeed before the roll gate.
**Roasted:** The landing roll gate compared input.fallSpeed straight to CFG.roll.minFall; a string errored.
**Fixed:** step normalizes input.fallSpeed with tonumber and finite guards before the roll gate.
**Verified:** TEST ONLY. Test `scripts/test/test_movement_pass32_round12.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `b66be9c7`. Proof under `captures/movement-audit-pass32/round-12/`.
**Play check:** Land from a high drop and roll; a string fall speed probe does not roll. Check landing and reversal in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 13 - FootIK.targetFor
**New in pass 32:** Pass 31 round 18 replaced a non-table foot and pass 28 round 20 guarded non-finite numbers, not string fields on a table foot.
**Roasted:** A table foot with a string X field reached math.abs and errored.
**Fixed:** targetFor converts fx, fy and fz with tonumber before the finite check.
**Verified:** TEST ONLY. Test `scripts/test/test_movement_pass32_round13.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `7ae3ac3a`. Proof under `captures/movement-audit-pass32/round-13/`.
**Play check:** Walk on stairs; a table foot probe with a bad X reads zero. Check planted feet and stride in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 14 - FootIK.step
**New in pass 32:** Pass 29 round 19 sanitized a non-number, NaN or infinite Weight, not a finite value outside 0..1.
**Roasted:** A finite weight above 1 or below 0 reached control.Weight and the fade compare.
**Fixed:** step clamps weightNow to 0..1 and stores the clamped value before FootIK.planted.
**Verified:** TEST ONLY. Test `scripts/test/test_movement_pass32_round14.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `7ae3ac3a`. Proof under `captures/movement-audit-pass32/round-14/`.
**Play check:** Walk on a stair; a stored weight of 5 or -3 fades from 1 or 0. Check planted feet in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 15 - MoveFeel.armFrame
**New in pass 32:** Pass 29 round 13 guarded the speed read and pass 31 round 19 guarded dt, not a non-BasePart root.
**Roasted:** A Folder named HumanoidRootPart passed the truthy check and errored on AssemblyLinearVelocity.
**Fixed:** armFrame clears a non-BasePart root to nil before the rig gate.
**Verified:** TEST ONLY. Test `scripts/test/test_movement_pass32_round15.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `7ae3ac3a`. Proof under `captures/movement-audit-pass32/round-15/`.
**Play check:** Sprint with sprint arms; a Folder root reads no arm frame. Check sprint swing in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 16 - PlayerMoves.writeParkour
**New in pass 32:** Pass 31 round 15 sanitized the plan numbers, not plan.stance.
**Roasted:** A number or table plan.stance was published raw as HG_Stance.
**Fixed:** writeParkour keeps only stand, crouch or prone and defaults to stand.
**Verified:** TEST ONLY. Test `scripts/test/test_movement_pass32_round16.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `7ae3ac3a`. Proof under `captures/movement-audit-pass32/round-16/`.
**Play check:** Crouch and prone; a bad stance plan reads stand. Check crouch and knee lift in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 17 - PlayerMoves.probeClimbWall
**New in pass 32:** Pass 29 round 14 rejected non-finite geometry, not huge finite components.
**Roasted:** Huge finite components made flat.Unit overflow and the climb ray missed.
**Fixed:** probeClimbWall uses flatUnit for the move and look directions and refuses a nil direction.
**Verified:** TEST ONLY. Test `scripts/test/test_movement_pass32_round17.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `7ae3ac3a`. Proof under `captures/movement-audit-pass32/round-17/`.
**Play check:** Hold forward into a wall at normal speed; a huge finite move probe returns unit forward. Check climb and knee lift in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 18 - FootDust.showCrater
**New in pass 32:** Pass 26 round 16 guarded non-finite position and normal components, not a number or string.
**Roasted:** A number or string position reached position.X and errored before the component check.
**Fixed:** showCrater requires a userdata or table position and normal before reading X, Y and Z.
**Verified:** TEST ONLY. Test `scripts/test/test_movement_pass32_round18.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `5cf438bf`. Proof under `captures/movement-audit-pass32/round-18/`.
**Play check:** Land from a high drop; a bad position or normal probe makes no crater. Check landing and reversal in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 19 - SprintWind.follow
**New in pass 32:** Pass 31 round 20 guarded buildHost root, not the follow loop.
**Roasted:** A Folder named HumanoidRootPart passed the truthy check and errored on AssemblyLinearVelocity.
**Fixed:** follow requires root:IsA("BasePart") before movementDirection reads its velocity.
**Verified:** TEST ONLY. Test `scripts/test/test_movement_pass32_round19.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `5cf438bf`. Proof under `captures/movement-audit-pass32/round-19/`.
**Play check:** Sprint with wind on; a Folder root does not move the host. Check sprint wind and stride in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 20 - GaleWind.play
**New in pass 32:** Pass 25, pass 27 and pass 29 guarded payload and Health, not the root type.
**Roasted:** A Folder named HumanoidRootPart passed the truthy root check and started the wind window.
**Fixed:** play returns false for a non-BasePart root before stop and the timer.
**Verified:** TEST ONLY. Test `scripts/test/test_movement_pass32_round20.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `5cf438bf`. Proof under `captures/movement-audit-pass32/round-20/`.
**Play check:** Cast Long Wind; a Folder root does not start the wind. Check sprint wind and stride in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

## Close-out

**Focused checks:** all 20 pass 32 round test files `python3 -m unittest discover -s scripts/test -p 'test_movement_pass32_round*.py'` -> `Ran 40 tests OK`; all movement pass tests `python3 -m unittest discover -s scripts/test -p 'test_movement_pass*.py'` -> `Ran 752 tests OK (skipped=141)`; `python3 scripts/baseline.py verify` -> `BASELINE OK - the four guarded items match docs/BASELINE-MOVEMENT.md`; `python3 scripts/queue_check.py` -> `QUEUE OK`; `python3 scripts/proof_ledger.py --check` includes 20 `movement pass 32` rows.

**Full suite and maintain:** `python3 -m unittest discover -s scripts/test` -> `Ran 5381 tests in 110.318s` `FAILED (failures=96, errors=1, skipped=1836)`; 0 failures in movement pass 32 or movement passes 1-31 (focused movement pass suite 752 OK, skipped 141). `python3 scripts/maintain.py --check` -> `maintain: test suite failed` with the same 5381 tests, 96 failures, 1 error, skipped 1836 (first failure outside lane `test_world_pass8_round02`), exit 1; `maintain.py --write` not run because the full suite is not green, so the README/progress count mirror was not changed (stays 5324; full suite has 5381 tests including the 40 pass 32 tests).

**State coverage:** MovePose alpha and step input, state and direction (rounds 01 to 04); MoveClip phase speed (round 05); sprint stamina step and spend (rounds 06 to 08); stance name normalize (round 09); Parkour wall, cooldown and fall speed (rounds 10 to 12); FootIK target and weight (rounds 13 and 14); sprint arms root (round 15); parkour plan stance and climb probe direction (rounds 16 and 17); landing crater inputs (round 18); sprint wind and gale root (rounds 19 and 20). No state is marked done; Play proof is still owed.

**TahaLaptop Play proof still owed (0 Studio Play frames here):** run Master's MP4 clip comparisons on current `main` for lean into turn, knee lift, stride, planted feet and reversal against clips 8865 to 8868. Check each round's Play check line above; a pass with no Studio Play picture is not closed on the Play side.

**Lock / save / publish:** `SAVE-LOCK.md` read only, untouched. No save, no publish. All 20 pass 32 rounds are TEST ONLY.
