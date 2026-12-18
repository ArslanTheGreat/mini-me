# Movement audit pass 31 (repo side, R6, TEST ONLY)

Pass 31 runs on `main` after the closed pass 30 (`8eb45b4f`, `0595061c`, `c25cd89b`, `3aee71c4`, `docs/MOVEMENT-AUDIT-PASS30.md`) and the complete v794 baseline. Pass 31 is the next free number after pass 30; no movement audit pass 31 was on newest `main` when this pass started. This pass adds **20 fresh rounds, rounds 1 to 20**, each with a test that failed first on old source, a real fix, a passing focused test, proof under `captures/movement-audit-pass31/round-NN/`, a `TEST ONLY` ledger row, a Central-time `FROM: BUCK` claim-holds heading on `BOARD-BUFFY.md`, and a push to `main`.

**Scope:** idle, walking, sprinting, jumping takeoff/air/landing, crouching/crawling, sliding, rolling, vaulting, dashing, wall running, boost, backward and strafing. All 20 rounds stay **TEST ONLY**, **0 Studio Play frames**; real Studio Play proof on TahaLaptop against Master's MP4 clips 8865 to 8868 is owed for every round. No save, no publish; `SAVE-LOCK.md` read only and not edited; Boofy's read-only files, pickaxe files, gait R3 (`7aef911e`, `8231eeb9`), the sprint lean owner call, `BACKWARD_DOT = -0.2`, cadence noise, locked baseline lines, `MovePoseRunner` 735 lines and pins 193/194 and 535/536, parked chibis and mine files untouched.

**Freshness:** every round names what it does that pass 30 and passes 1 to 29 did not. Pass 31 adds new guards in MovePose.step input speed and move operands, MovePose.roundProof scale, MovePose.easeHeadingYaw endpoints, MoveClip.pose dir fields, SprintStamina.step and spend non-table state, SprintStamina.step exhausted flag, Parkour.step energy, timer, dash uses, mode and unit scale, MovePoseRunner.stepLiftTarget speed, MovePoseRunner.flatYaw fallback, PlayerMoves.writeParkour plan numbers, FootDust.landed fall height, FootDust.showCrater foot point, FootIK.targetFor non-vector foot, MoveFeel.armFrame dt and SprintWind.buildHost root BasePart. One movement-lane pin was updated: test_movement_pass11 round 02 now accepts the new easeHeadingYaw guard line above the unchanged return line.

## Round table

| round | owner area | what round does new | fix commit | proof |
| --- | --- | --- | --- | --- |
| 1 | `MovePose.step` | sanitizes non-number, NaN, infinite and negative speed and non-number, NaN or infinite moveX/moveZ at entry | `c66aa47d` | TEST ONLY |
| 2 | `MovePose.roundProof` | sanitizes a non-number, NaN, infinite or non-positive scale to 10 | `bb9dd9da` | TEST ONLY |
| 3 | `MovePose.easeHeadingYaw` | sanitizes non-number, NaN and infinite yaw and targetYaw endpoints | `bb9dd9da` | TEST ONLY |
| 4 | `MoveClip.pose` | sanitizes the dir hip, shoulder, swing and lean fields on the legacy pose path | `bb9dd9da` | TEST ONLY |
| 5 | `SprintStamina.step` | returns false for a non-table state instead of erroring on state.value | `bb9dd9da` | TEST ONLY |
| 6 | `SprintStamina.spend` | returns false for a non-table state instead of erroring on state.value | `bb9dd9da` | TEST ONLY |
| 7 | `SprintStamina.step` | resets a non-boolean state.exhausted to false | `eaffcced` | TEST ONLY |
| 8 | `Parkour.step` | sanitizes a corrupted state.energy to 0..1 before the boost block | `eaffcced` | TEST ONLY |
| 9 | `Parkour.step` | sanitizes a corrupted state.t before the timer decrement | `eaffcced` | TEST ONLY |
| 10 | `Parkour.step` | sanitizes a corrupted state.uses before the dash gate | `eaffcced` | TEST ONLY |
| 11 | `Parkour.step` | resets a non-string, unknown or off state.mode to ground | `eaffcced` | TEST ONLY |
| 12 | `Parkour.unit` | scales huge finite components by the larger absolute value before the magnitude | `eaffcced` | TEST ONLY |
| 13 | `MovePoseRunner.stepLiftTarget` | sanitizes non-number, NaN, infinite and negative speed before the quiet check | `8f3e235f` | TEST ONLY |
| 14 | `MovePoseRunner.flatYaw` | sanitizes a non-number, NaN or infinite fallback to 0 | `8f3e235f` | TEST ONLY |
| 15 | `PlayerMoves.writeParkour` | sanitizes non-finite stance height, speed, stamina scale, climb top and vault values | `8f3e235f` | TEST ONLY |
| 16 | `FootDust.landed` | sanitizes non-number, NaN, infinite and negative fallHeight before the dust maths | `8f3e235f` | TEST ONLY |
| 17 | `FootDust.showCrater` | sanitizes a non-vector, string, NaN or infinite foot point before the offset | `e30e5f38` | TEST ONLY |
| 18 | `FootIK.targetFor` | replaces a non-vector foot with Vector3.zero before reading its coordinates | `e30e5f38` | TEST ONLY |
| 19 | `MoveFeel.armFrame` | sanitizes non-number, NaN, infinite and negative dt before easing arm weight | `e30e5f38` | TEST ONLY |
| 20 | `SprintWind.buildHost` | requires HumanoidRootPart to be a BasePart before reading its CFrame | `e30e5f38` | TEST ONLY |

## Round details

### Round 01 - MovePose.step
**New in pass 31:** MovePose.step sanitizes non-number, NaN, infinite and negative speed and non-number, NaN or infinite moveX/moveZ at entry. Pass 30 round 01 guarded directionOf operands only, not the step entry speed, moving test or lean compare.
**Roasted:** A string speed reached the lean compare, and a string or infinite moveX/moveZ errored or saturated the moving test and lean.
**Fixed:** step normalizes speed with tonumber and finite and negative guards, and normalizes moveX/moveZ before the moving multiply.
**Verified:** TEST ONLY. Test `scripts/test/test_movement_pass31_round01.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `c66aa47d`. Proof under `captures/movement-audit-pass31/round-01/`.
**Play check:** Walk, sprint and stop; a bad speed or stick probe stays idle. Check lean into turn and stride in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 02 - MovePose.roundProof
**New in pass 31:** MovePose.roundProof sanitizes a non-number, NaN, infinite or non-positive scale to 10. Pass 30 did not guard the scale argument.
**Roasted:** A zero, NaN or string scale divided by zero or wrote NaN into every published pose attribute.
**Fixed:** roundProof normalizes scale with tonumber and a finite positive check before the factor. The pinned pass 16 line stays in place.
**Verified:** TEST ONLY. Test `scripts/test/test_movement_pass31_round02.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `bb9dd9da`. Proof under `captures/movement-audit-pass31/round-02/`.
**Play check:** Walk and sprint poses; a bad scale probe leaves finite attributes. Check stride and planted feet in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 03 - MovePose.easeHeadingYaw
**New in pass 31:** MovePose.easeHeadingYaw sanitizes non-number, NaN and infinite yaw and targetYaw endpoints. Pass 29 guarded shortest and turnToward, not this wrapper.
**Roasted:** A string yaw errored on the addition and a NaN or infinite yaw returned a non-finite heading.
**Fixed:** easeHeadingYaw normalizes both endpoints with tonumber and finite checks before the shortest step.
**Verified:** TEST ONLY. Test `scripts/test/test_movement_pass31_round03.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `bb9dd9da`. Proof under `captures/movement-audit-pass31/round-03/`.
**Play check:** Turn left and right at walk and sprint; a bad heading endpoint stays finite. Check lean into turn and reversal in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 04 - MoveClip.pose
**New in pass 31:** MoveClip.pose sanitizes the dir hip, shoulder, swing and lean fields on the legacy pose path. Pass 30 round 05 guarded a non-table dir and pass 29 round 06 guarded phase only.
**Roasted:** A string hip or shoulder errored in the sine phase and a NaN lean wrote a non-finite root rotation.
**Fixed:** pose rebuilds the dir table with sanitized hip, shoulder, swing and lean values after the upgrade branch.
**Verified:** TEST ONLY. Test `scripts/test/test_movement_pass31_round04.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `bb9dd9da`. Proof under `captures/movement-audit-pass31/round-04/`.
**Play check:** Walk, sprint and strafe pose; a bad direction field probe keeps finite joint angles. Check knee lift and stride in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 05 - SprintStamina.step
**New in pass 31:** SprintStamina.step returns false for a non-table state. Pass 30 round 03 guarded reset and round 07 guarded the stored value and pause, not a non-table state passed to step.
**Roasted:** A number or string state errored on state.value before any sprint decision.
**Fixed:** step checks type(state) ~= table and returns false first.
**Verified:** TEST ONLY. Test `scripts/test/test_movement_pass31_round05.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `bb9dd9da`. Proof under `captures/movement-audit-pass31/round-05/`.
**Play check:** Sprint to empty and refill; a bad state probe refuses sprint safely. Check sprint lean and stride in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 06 - SprintStamina.spend
**New in pass 31:** SprintStamina.spend returns false for a non-table state. Pass 29 round 09 guarded dt and multiplier and pass 30 round 08 guarded the stored value, not a non-table state passed to spend.
**Roasted:** A number or string state errored on state.value before the climb and stance drain.
**Fixed:** spend checks type(state) ~= table and returns false first.
**Verified:** TEST ONLY. Test `scripts/test/test_movement_pass31_round06.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `bb9dd9da`. Proof under `captures/movement-audit-pass31/round-06/`.
**Play check:** Climb, crouch and prone drain the bar; a bad state probe drains nothing. Check stance and climb in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 07 - SprintStamina.step
**New in pass 31:** SprintStamina.step resets a non-boolean state.exhausted to false. Pass 30 round 07 guarded stored value and pause, not the exhausted flag.
**Roasted:** A string or number exhausted value stayed truthy and blocked sprint until a full refill.
**Fixed:** step checks type(state.exhausted) ~= boolean and sets it to false before the sprint gate.
**Verified:** TEST ONLY. Test `scripts/test/test_movement_pass31_round07.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `eaffcced`. Proof under `captures/movement-audit-pass31/round-07/`.
**Play check:** Sprint after a corrupt bar flag; the flag recovers to false. Check sprint lean and stride in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 08 - Parkour.step
**New in pass 31:** Parkour.step sanitizes a corrupted state.energy to 0..1 before the boost block. Pass 30 round 20 guarded state.cooldown only.
**Roasted:** A string energy errored on the boost compare and a NaN energy poisoned drain and refill.
**Fixed:** step normalizes state.energy with tonumber and finite and negative guards, then clamps 0..1.
**Verified:** TEST ONLY. Test `scripts/test/test_movement_pass31_round08.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `eaffcced`. Proof under `captures/movement-audit-pass31/round-08/`.
**Play check:** Hold boost to empty and refill; a corrupt energy probe recovers to full. Check sprint lean and stride in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 09 - Parkour.step
**New in pass 31:** Parkour.step sanitizes a corrupted state.t before the timer decrement. Pass 30 round 20 guarded state.cooldown only.
**Roasted:** A string timer errored in math.max and a NaN timer stayed NaN on every countdown read.
**Fixed:** step normalizes state.t with tonumber and finite and negative guards before the decrement.
**Verified:** TEST ONLY. Test `scripts/test/test_movement_pass31_round09.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `eaffcced`. Proof under `captures/movement-audit-pass31/round-09/`.
**Play check:** Slide, roll and vault timers run down; a corrupt timer probe starts at 0. Check reversal and dashes in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 10 - Parkour.step
**New in pass 31:** Parkour.step sanitizes a corrupted state.uses before the dash gate. Pass 30 round 20 guarded state.cooldown only.
**Roasted:** A string dash count errored on the compare and a NaN count allowed endless dashes.
**Fixed:** step normalizes state.uses with tonumber and finite, negative and floor guards.
**Verified:** TEST ONLY. Test `scripts/test/test_movement_pass31_round10.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `eaffcced`. Proof under `captures/movement-audit-pass31/round-10/`.
**Play check:** Dash twice and land to reset the count; a corrupt count recovers to two. Check reversal and dash in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 11 - Parkour.step
**New in pass 31:** Parkour.step resets a non-string, unknown or off state.mode to ground. Pass 30 round 20 guarded state.cooldown only.
**Roasted:** A corrupted mode fell through every branch and returned a plan with an unknown mode.
**Fixed:** step checks type and table.find(Parkour.MODES) and the off mode before the mode transitions, resetting to ground.
**Verified:** TEST ONLY. Test `scripts/test/test_movement_pass31_round11.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `eaffcced`. Proof under `captures/movement-audit-pass31/round-11/`.
**Play check:** Walk, vault and dash; a corrupt mode probe returns ground. Check stride and reversal in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 12 - Parkour.unit
**New in pass 31:** Parkour.unit scales huge finite components by the larger absolute value before the magnitude. Pass 24 round 20 guarded non-number inputs only.
**Roasted:** A huge finite x or z overflowed x*x and returned a zero direction instead of a unit one.
**Fixed:** unit divides both components by max(|x|, |z|) before the magnitude and returns the unit pair.
**Verified:** TEST ONLY. Test `scripts/test/test_movement_pass31_round12.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `eaffcced`. Proof under `captures/movement-audit-pass31/round-12/`.
**Play check:** Move, climb and vault along the stick; a huge stick probe still reads a unit direction. Check stride and planted feet in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 13 - MovePoseRunner.stepLiftTarget
**New in pass 31:** MovePoseRunner.stepLiftTarget sanitizes non-number, NaN, infinite and negative speed before the quiet check. Pass 26 round 18 guarded moveX and moveZ only.
**Roasted:** A string speed errored on the compare and an infinite speed passed the quiet gate into the step-lift rays.
**Fixed:** stepLiftTarget normalizes speed with tonumber and finite checks before the quiet compare, keeping 735 lines.
**Verified:** TEST ONLY. Test `scripts/test/test_movement_pass31_round13.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `8f3e235f`. Proof under `captures/movement-audit-pass31/round-13/`.
**Play check:** Walk up a low step; a bad speed probe gives no lift. Check knee lift and planted feet in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 14 - MovePoseRunner.flatYaw
**New in pass 31:** MovePoseRunner.flatYaw sanitizes a non-number, NaN or infinite fallback to 0. Pass 24 guarded the camera look vector NaN path, not the fallback argument.
**Roasted:** A bad fallback returned a string or non-finite yaw from the vertical-camera path.
**Fixed:** flatYaw normalizes fallback with tonumber and finite checks before the camera check, keeping 735 lines.
**Verified:** TEST ONLY. Test `scripts/test/test_movement_pass31_round14.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `8f3e235f`. Proof under `captures/movement-audit-pass31/round-14/`.
**Play check:** Look straight down and turn; a bad fallback stays 0. Check lean into turn and reversal in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 15 - PlayerMoves.writeParkour
**New in pass 31:** PlayerMoves.writeParkour sanitizes non-finite stance height, speed, stamina scale, climb top and vault values. Pass 29 round 14 guarded probeClimbWall geometry only.
**Roasted:** A NaN plan value passed every compare and reached the published attributes.
**Fixed:** writeParkour adds finite checks to height, speed, staminaScale, top, vaultHeight and vaultSpeed before the last-value compares.
**Verified:** TEST ONLY. Test `scripts/test/test_movement_pass31_round15.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `8f3e235f`. Proof under `captures/movement-audit-pass31/round-15/`.
**Play check:** Crouch, climb and vault; a corrupt plan probe publishes zero. Check knee lift and reversal in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 16 - FootDust.landed
**New in pass 31:** FootDust.landed sanitizes non-number, NaN, infinite and negative fallHeight before the dust maths. Pass 30 round 16 guarded showCrater fallHeight only.
**Roasted:** A string height errored in math.min and a NaN height poisoned every puff and attribute.
**Fixed:** landed normalizes fallHeight at entry before the capped and k values.
**Verified:** TEST ONLY. Test `scripts/test/test_movement_pass31_round16.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `8f3e235f`. Proof under `captures/movement-audit-pass31/round-16/`.
**Play check:** Land from height; a bad fall height probe gives a zero-drop landing. Check planted feet and landing in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 17 - FootDust.showCrater
**New in pass 31:** FootDust.showCrater sanitizes a non-vector, string, NaN or infinite foot point before the offset maths. Pass 26 round 16 guarded position and normal and pass 30 round 16 guarded fallHeight, not the optional foot.
**Roasted:** A bad foot errored on foot.X or wrote non-finite offset attributes.
**Fixed:** showCrater reads fvx, fvy, fvz only from a userdata or table foot and resets non-finite components to 0, then builds the offset from that vector.
**Verified:** TEST ONLY. Test `scripts/test/test_movement_pass31_round17.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `e30e5f38`. Proof under `captures/movement-audit-pass31/round-17/`.
**Play check:** Land from height; a bad foot probe writes zero offset. Check planted feet and landing in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 18 - FootIK.targetFor
**New in pass 31:** FootIK.targetFor replaces a non-vector foot with Vector3.zero before reading its coordinates. Pass 28 round 20 guarded non-finite coordinates and delta, not a non-vector foot.
**Roasted:** A nil, number or string foot errored on foot.X instead of returning a target.
**Fixed:** targetFor sets a non-userdata and non-table foot to Vector3.zero before reading X, Y and Z; the pinned coordinate line stays.
**Verified:** TEST ONLY. Test `scripts/test/test_movement_pass31_round18.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `e30e5f38`. Proof under `captures/movement-audit-pass31/round-18/`.
**Play check:** Walk on stairs and flat ground; a bad foot probe targets the origin. Check planted feet in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 19 - MoveFeel.armFrame
**New in pass 31:** MoveFeel.armFrame sanitizes non-number, NaN, infinite and negative dt before easing arm weight. Pass 26 guarded arm weight and pass 29 guarded horizontal speed, not the frame time.
**Roasted:** A string dt errored in the ease compare and an infinite or negative dt jumped the arm weight.
**Fixed:** armFrame normalizes dt to stepDt with tonumber and finite and negative guards, and passes stepDt to MovePose.ease.
**Verified:** TEST ONLY. Test `scripts/test/test_movement_pass31_round19.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `e30e5f38`. Proof under `captures/movement-audit-pass31/round-19/`.
**Play check:** Sprint arms fade in and out; a bad frame time probe holds the weight. Check stride and reversal in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 20 - SprintWind.buildHost
**New in pass 31:** SprintWind.buildHost requires HumanoidRootPart to be a BasePart before reading its CFrame. Pass 30 round 10 guarded MovePoseRunner.attach root, not the wind host build.
**Roasted:** A Folder named HumanoidRootPart passed the truthy check and errored on root.CFrame.
**Fixed:** buildHost refuses a root that is not a BasePart before host creation and owner assignment.
**Verified:** TEST ONLY. Test `scripts/test/test_movement_pass31_round20.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `e30e5f38`. Proof under `captures/movement-audit-pass31/round-20/`.
**Play check:** Sprint burst and Gale; a Folder root builds no host. Check sprint wind and stride in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

## Close-out

**Focused checks:** all 20 pass 31 round test files `python3 -m unittest discover -s scripts/test -p 'test_movement_pass31_round*.py'` -> `Ran 40 tests OK`; all movement pass tests `python3 -m unittest discover -s scripts/test -p 'test_movement_pass*.py'` -> `Ran 712 tests OK (skipped=141)`; `python3 scripts/baseline.py verify` -> `BASELINE OK - the four guarded items match docs/BASELINE-MOVEMENT.md`; `python3 scripts/queue_check.py` -> `QUEUE OK`; `python3 scripts/proof_ledger.py --check` includes 20 `movement pass 31` rows.

**Full suite:** `python3 -m unittest discover -s scripts/test` -> `Ran 5241 tests in 106.641s`; `FAILED (failures=95, errors=1, skipped=1836)`. Every failure is outside this lane: card passes 1 to 11 (89 failures and 1 error), 2 count-mirror rows, map pass 3 round 5, pickaxe pass 8 round 11, world pass 1 round 7 and world pass 8 rounds 1 and 2. No movement pass 11 or pass 31 test failed; one movement-lane pin was updated in `test_movement_pass11` round 02 for the new easeHeadingYaw guard line. `python3 scripts/maintain.py --check` was run and reports the same suite failure (`Ran 5241 tests in 122.857s`, `FAILED (failures=95, errors=1, skipped=1836)`). The full suite is not green, so `python3 scripts/maintain.py --write` was **not** run and the README/progress count mirror stays at the prior mainline count.

**State coverage:** idle, walk and run step input by MovePose.step (round 01); pose scale and yaw ease by MovePose.roundProof and easeHeadingYaw (rounds 02 and 03); pose direction fields by MoveClip.pose (round 04); sprint and stance stamina state by SprintStamina.step and spend (rounds 05, 06 and 07); boost, slide, roll, dash, vault, climb and mode by Parkour.step and unit (rounds 08 to 12); step lift, vertical camera yaw, parkour plan and landing dust by MovePoseRunner.stepLiftTarget and flatYaw, PlayerMoves.writeParkour and FootDust.landed (rounds 13 to 16); crater foot and foot IK target by FootDust.showCrater and FootIK.targetFor (rounds 17 and 18); sprint arms by MoveFeel.armFrame (round 19); sprint wind host by SprintWind.buildHost (round 20). No state is marked done; Play proof is still owed.

**TahaLaptop Play proof still owed (0 Studio Play frames here):** run Master's MP4 clip comparisons on current `main` for lean into turn, knee lift, stride, planted feet and reversal against clips 8865 to 8868. Check each round's Play check line above; a pass with no Studio Play picture is not closed on the Play side.

**Lock / save / publish:** `SAVE-LOCK.md` read only, untouched. No save, no publish. All 20 pass 31 rounds are TEST ONLY.
