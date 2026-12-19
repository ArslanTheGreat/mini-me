# Movement audit pass 29 (repo side, R6, TEST ONLY)

Pass 29 runs on `main` after the closed pass 28 (`eaca2d82`, `d5ac74cc`, `docs/MOVEMENT-AUDIT-PASS28.md`) and the complete v794 baseline. Pass 29 is the next free number after pass 28. This pass adds **20 fresh rounds, rounds 1 to 20**, each with a test that failed first on old source, a real fix, a passing focused test, proof under `captures/movement-audit-pass29/round-NN/`, a `TEST ONLY` ledger row, a Central-time `FROM: BUCK` claim-holds heading on `BOARD-BUFFY.md`, and a push to `main`.

**Scope:** idle, walking, sprinting, jumping takeoff/air/landing, crouching/crawling, sliding, rolling, vaulting, dashing, wall running, boost, backward and strafing. All 20 rounds stay **TEST ONLY**, **0 Studio Play frames**; real Studio Play proof on TahaLaptop against Master's MP4 clips 8865 to 8868 is owed for every round. No save, no publish; `SAVE-LOCK.md` read only and not edited; Boofy's read-only files, pickaxe files, gait R3 (`7aef911e`, `8231eeb9`), the sprint lean owner call, `BACKWARD_DOT = -0.2`, cadence noise, locked baseline lines, `MovePoseRunner` 735 lines and pins 193/194 and 535/536, parked chibis and mine files untouched.

**Freshness:** every round names what it does that pass 28 and passes 1 to 27 did not. Pass 29 adds new guards in MovePose.shortest/turnToward/cadenceFor/gaitPhase, MoveClip.upgradePose/pose, MovementClips.choose speed, SprintStamina.step/spend/seconds, MoveStride.stanceAllows whitespace and frame infinite dt, MoveFeel.armFrame speed, PlayerMoves.probeClimbWall geometry and JumpRequest Gale time, Locomotion.build BasePart root, StancePoseRunner.frame infinite Health, GaleWind.play payload type, FootIK.step stored weight, and Parkour.canClimb distance/top. Where an old pass 16 to 28 test pinned one of the changed lines, that movement-lane pin was updated to the new line.

## Round table

| round | owner area | what round does new | fix commit | proof |
| --- | --- | --- | --- | --- |
| 1 | `MovePose.shortest` | sanitizes non-number, NaN and infinite endpoints and returns 0 on non-finite delta, restoring the guard pass 23 lost when it was superseded | `99c1b74c` | TEST ONLY |
| 2 | `MovePose.turnToward` | sanitizes from and to inline before the turn step, keeping the baseline line anchors | `99c1b74c` | TEST ONLY |
| 3 | `MovePose.cadenceFor` | clears a non-finite speed to 0 before speed / cycle | `99c1b74c` | TEST ONLY |
| 4 | `MovePose.gaitPhase` | sanitizes non-finite phase and distance before the modulo returns | `99c1b74c` | TEST ONLY |
| 5 | `MoveClip.upgradePose` | sanitizes corrupt settleScale, speed and lat direction fields | `9cf327e7` | TEST ONLY |
| 6 | `MoveClip.pose` | sanitizes non-finite phase and reduces a huge finite phase before dispatch | `9cf327e7` | TEST ONLY |
| 7 | `MovementClips.choose` | sanitizes non-number, NaN, infinite and negative speed before run compare and playback | `9cf327e7` | TEST ONLY |
| 8 | `SprintStamina.step` | sanitizes non-finite and non-number dt before draining | `9cf327e7` | TEST ONLY |
| 9 | `SprintStamina.spend` | sanitizes dt and multiplier before draining and refuses a cleared multiplier | `9cf327e7` | TEST ONLY |
| 10 | `SprintStamina.seconds` | sanitizes a non-table state and non-finite stored value | `9cf327e7` | TEST ONLY |
| 11 | `MoveStride.stanceAllows` | trims and lowercases HG_Stance before the stand compare | `167a1e5b` | TEST ONLY |
| 12 | `MoveStride.frame` | treats infinite dt as a bad frame time and uses 1/60 | `167a1e5b` | TEST ONLY |
| 13 | `MoveFeel.armFrame` | sanitizes non-number, NaN and infinite horizontal speed before the sprint arm gate | `167a1e5b` | TEST ONLY |
| 14 | `PlayerMoves.probeClimbWall` | rejects non-finite root, move, ray-hit, floor and result values | `167a1e5b` | TEST ONLY |
| 15 | `PlayerMoves JumpRequest` | sanitizes non-finite HG_GaleUntil before the Gale extra air jump check | `167a1e5b` | TEST ONLY |
| 16 | `Locomotion.build` | requires HumanoidRootPart to be a BasePart | `167a1e5b` | TEST ONLY |
| 17 | `StancePoseRunner.frame` | treats infinite Health as dead, restores and publishes stand | `9b80911e` | TEST ONLY |
| 18 | `GaleWind.play` | treats a non-table payload as an empty table instead of indexing a number | `9b80911e` | TEST ONLY |
| 19 | `FootIK.step` | sanitizes a corrupted stored per-leg Weight before planted and fade checks | `9b80911e` | TEST ONLY |
| 20 | `Parkour.canClimb` | rejects a non-finite distance or top value | `9b80911e` | TEST ONLY |

## Round details

### Round 01 - MovePose.shortest
**New in pass 29:** MovePose.shortest sanitizes non-number, NaN and infinite from and to and returns 0 for a non-finite delta. Pass 23 round 02 was superseded by the v794 baseline and pass 28 did not guard shortest.
**Roasted:** A string, NaN or infinite yaw endpoint made shortest return NaN or error, and a huge finite delta overflowed the wrap.
**Fixed:** shortest normalizes both endpoints with tonumber and finite checks, computes delta and returns 0 when delta is non-finite before the wrap.
**Verified:** TEST ONLY. Test `scripts/test/test_movement_pass29_round01.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `99c1b74c`. Proof under `captures/movement-audit-pass29/round-01/`.
**Play check:** Turn left and right at walk and sprint; a bad endpoint probe returns a finite yaw. Check lean into turn in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 02 - MovePose.turnToward
**New in pass 29:** MovePose.turnToward sanitizes non-number, NaN and infinite from and to before easing. Pass 28 round 02 guarded ease operands, not the turnToward endpoints.
**Roasted:** A bad endpoint reached the addition and returned NaN or errored instead of a finite turn angle.
**Fixed:** turnToward sanitizes from and to inline before the shortest yaw step, keeping the function line anchors.
**Verified:** TEST ONLY. Test `scripts/test/test_movement_pass29_round02.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; baseline OK. Fix commit `99c1b74c`. Proof under `captures/movement-audit-pass29/round-02/`.
**Play check:** Turn in place and while moving; bad endpoints stay finite. Check lean into turn and reversal in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 03 - MovePose.cadenceFor
**New in pass 29:** MovePose.cadenceFor clears a non-number, NaN or infinite speed to 0 before dividing. Pass 28 round 14 scaled MovementClips vectors, not this cadence helper.
**Roasted:** NaN and infinite speed passed tonumber and returned NaN or infinite cadence.
**Fixed:** cadenceFor clears a non-finite speed to 0 after tonumber.
**Verified:** TEST ONLY. Test `scripts/test/test_movement_pass29_round03.py` failed first, then passed; BETA and map copy byte-identical; baseline OK. Fix commit `99c1b74c`. Proof under `captures/movement-audit-pass29/round-03/`.
**Play check:** Walk and sprint cadence reads 4.41 and 5.18 cycles a second; a bad speed probe reads zero. Check stride and planted feet in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 04 - MovePose.gaitPhase
**New in pass 29:** MovePose.gaitPhase sanitizes non-number, NaN and infinite phase and distance before the modulo. Pass 27 round 20 guarded FootDust stored phase, not these inputs.
**Roasted:** NaN phase or distance made gaitPhase return NaN and broke the gait phase.
**Fixed:** gaitPhase sanitizes phase and distance to finite numbers before the cycle divide and modulo returns.
**Verified:** TEST ONLY. Test `scripts/test/test_movement_pass29_round04.py` failed first, then passed; BETA and map copy byte-identical; baseline OK. Fix commit `99c1b74c`. Proof under `captures/movement-audit-pass29/round-04/`.
**Play check:** Walk, sprint and reverse; bad phase or distance holds a safe phase. Check stride and reversal in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 05 - MoveClip.upgradePose
**New in pass 29:** MoveClip.upgradePose sanitizes corrupted settleScale, speed and lat direction fields. Pass 28 owned leanFor/ease and pass 26 guarded warpPhase and swingAt, not these dir fields.
**Roasted:** A NaN settleScale, speed or lat wrote non-finite joint angles into the pose table.
**Fixed:** upgradePose resets a non-finite amount to 1, speed to 0 and lat to 0 after clamping.
**Verified:** TEST ONLY. Test `scripts/test/test_movement_pass29_round05.py` failed first, then passed; BETA and map copy byte-identical; baseline OK. Fix commit `9cf327e7`. Proof under `captures/movement-audit-pass29/round-05/`.
**Play check:** Walk, sprint and stop settle; corrupted settle/speed/lat keeps a valid pose. Check knee lift and stride in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 06 - MoveClip.pose
**New in pass 29:** MoveClip.pose sanitizes non-finite phase and reduces a huge finite phase before dispatch. Pass 26 guarded warpPhase and swingAt, not the public pose entry.
**Roasted:** NaN or infinite phase passed straight into the pose maths and wrote NaN CFrame values; a huge finite phase lost precision in the sine.
**Fixed:** pose sanitizes p with tonumber and finite checks and reduces a phase above 1e6 modulo 1 before upgradePose.
**Verified:** TEST ONLY. Test `scripts/test/test_movement_pass29_round06.py` failed first, then passed; BETA and map copy byte-identical; baseline OK. Fix commit `9cf327e7`. Proof under `captures/movement-audit-pass29/round-06/`.
**Play check:** Walk and sprint pose at any phase; no NaN joint angle and a huge phase wraps to one cycle. Check stride and planted feet in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 07 - MovementClips.choose
**New in pass 29:** MovementClips.choose sanitizes a non-number, NaN, infinite or negative speed before the run compare and playback clamp. Pass 28 round 14 scaled huge vectors only.
**Roasted:** A bad speed reached the run threshold and playback division and returned a bad clip rate or errored.
**Fixed:** choose normalizes speed with tonumber and clears non-finite and negative values to 0 before the existing logic.
**Verified:** TEST ONLY. Test `scripts/test/test_movement_pass29_round07.py` failed first, then passed; BETA and map copy byte-identical; baseline OK. Fix commit `9cf327e7`. Proof under `captures/movement-audit-pass29/round-07/`.
**Play check:** Walk, sprint, strafe and backpedal; a bad speed probe reads the walk forward clip at 0.6. Check stride and reversal in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 08 - SprintStamina.step
**New in pass 29:** SprintStamina.step sanitizes a non-number, NaN, infinite or negative dt before draining. Pass 26 round 15 guarded PlayerMoves.writeStamina reads, not this step.
**Roasted:** An infinite dt drained the whole bar in one frame and a NaN or non-number dt made value or pause non-finite.
**Fixed:** step normalizes dt with tonumber and resets non-finite or negative dt to 0 before the sprint or refill branch.
**Verified:** TEST ONLY. Test `scripts/test/test_movement_pass29_round08.py` failed first, then passed; BETA and map copy byte-identical; baseline OK. Fix commit `9cf327e7`. Proof under `captures/movement-audit-pass29/round-08/`.
**Play check:** Sprint to empty over 8 s; a bad dt frame does not empty the bar in one frame. Check sprint lean and stride in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 09 - SprintStamina.spend
**New in pass 29:** SprintStamina.spend sanitizes a non-number, NaN, infinite or negative dt and multiplier before draining. Pass 26 round 15 did not touch spend.
**Roasted:** An infinite or NaN multiplier or dt drained or corrupted the bar in one frame.
**Fixed:** spend normalizes dt and scale with tonumber and finite checks and returns false when the multiplier clears to 0.
**Verified:** TEST ONLY. Test `scripts/test/test_movement_pass29_round09.py` failed first, then passed; BETA and map copy byte-identical; baseline OK. Fix commit `9cf327e7`. Proof under `captures/movement-audit-pass29/round-09/`.
**Play check:** Climb, crouch and prone drain the bar; a bad dt or multiplier frame is a safe no-op. Check stance and climb in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 10 - SprintStamina.seconds
**New in pass 29:** SprintStamina.seconds sanitizes a non-table state and a non-finite stored value before converting to seconds. Pass 20 was superseded and pass 26 round 15 guarded only the PlayerMoves read.
**Roasted:** A non-table state errored on state.value and a NaN or infinite value returned NaN seconds.
**Fixed:** seconds reads state.value only from a table, clears non-finite values to 0, then multiplies by sprintSeconds.
**Verified:** TEST ONLY. Test `scripts/test/test_movement_pass29_round10.py` failed first, then passed; BETA and map copy byte-identical; baseline OK. Fix commit `9cf327e7`. Proof under `captures/movement-audit-pass29/round-10/`.
**Play check:** Sprint bar readout; a corrupt value reads zero seconds instead of NaN. Check sprint in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 11 - MoveStride.stanceAllows
**New in pass 29:** MoveStride.stanceAllows trims whitespace on HG_Stance before the stand compare. Pass 28 round 18 trimmed StancePoseRunner.readStance and round 08 trimmed PlayerMoves requests, not the stride reader.
**Roasted:** A stance attribute with surrounding whitespace was not equal to stand and disabled the stride writer while the player stood upright.
**Fixed:** stanceAllows lowercases and trims the string attribute before comparing it with stand.
**Verified:** TEST ONLY. Test `scripts/test/test_movement_pass29_round11.py` failed first, then passed; BETA and map copy byte-identical; baseline OK. Fix commit `167a1e5b`. Proof under `captures/movement-audit-pass29/round-11/`.
**Play check:** Crouch, prone and stand; whitespace around the stance attribute still restores the stride on stand. Check planted feet and stride in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 12 - MoveStride.frame
**New in pass 29:** MoveStride.frame treats an infinite dt as a bad frame time and uses 1/60. Pass 27 round 08 guarded infinite flat look and pass 28 round 04 recaptured rig parts, not infinite dt.
**Roasted:** An infinite dt made step infinite, so speed read zero and the stride restored on a normal moving frame.
**Fixed:** frame adds math.abs(dt) == math.huge to the bad frame time check and falls back to 1/60.
**Verified:** TEST ONLY. Test `scripts/test/test_movement_pass29_round12.py` failed first, then passed; BETA and map copy byte-identical; baseline OK. Fix commit `167a1e5b`. Proof under `captures/movement-audit-pass29/round-12/`.
**Play check:** Walk and sprint on a normal Heartbeat; an infinite dt probe falls back to 1/60. Check planted feet in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 13 - MoveFeel.armFrame
**New in pass 29:** MoveFeel.armFrame sanitizes a non-number, NaN or infinite horizontal speed before the sprint arm gate. Pass 26 round 05 guarded arm weight and pass 28 round 06 guarded Health, not the speed read.
**Roasted:** An infinite velocity magnitude met the sprint arm gate and a NaN or non-number speed could pass a corrupt value into the arm target.
**Fixed:** armFrame resets a non-finite speed to 0 before comparing it with ARMS.minSpeed.
**Verified:** TEST ONLY. Test `scripts/test/test_movement_pass29_round13.py` failed first, then passed; BETA and map copy byte-identical; baseline OK. Fix commit `167a1e5b`. Proof under `captures/movement-audit-pass29/round-13/`.
**Play check:** Sprint with arms; an infinite velocity probe does not trigger the extra swing. Check stride and arms in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 14 - PlayerMoves.probeClimbWall
**New in pass 29:** PlayerMoves.probeClimbWall rejects non-finite root, move, ray-hit, floor and result values. Pass 27 round 17 guarded probeVault ray-hit values, not the climb wall probe.
**Roasted:** A non-finite ray hit, floor hit, root or move produced a NaN climb probe that passed Parkour.canClimb and drove a bad climb.
**Fixed:** probeClimbWall adds finiteNumber and finiteVector checks on root, move, hit, floor and the final distance, top, feet and direction.
**Verified:** TEST ONLY. Test `scripts/test/test_movement_pass29_round14.py` failed first, then passed; BETA and map copy byte-identical; baseline OK. Fix commit `167a1e5b`. Proof under `captures/movement-audit-pass29/round-14/`.
**Play check:** Hold forward into a wall to climb; a valid wall climbs and a corrupt hit or floor is ignored. Check climb and stance in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 15 - PlayerMoves JumpRequest
**New in pass 29:** PlayerMoves JumpRequest sanitizes a non-finite HG_GaleUntil before the Gale extra air jump check. Pass 25 round 20 guarded stale jump intent and pass 28 round 07 guarded press, not the Gale timestamp.
**Roasted:** An infinite or NaN HG_GaleUntil made the Gale extra air jump always on or reset on every jump.
**Fixed:** the JumpRequest galeUntil read clears non-finite values to 0 before the lastGaleUntil compare and extra jump check.
**Verified:** TEST ONLY. Test `scripts/test/test_movement_pass29_round15.py` failed first, then passed; BETA and map copy byte-identical; baseline OK. Fix commit `167a1e5b`. Proof under `captures/movement-audit-pass29/round-15/`.
**Play check:** Use Gale and jump in the air; one extra air jump only inside the real Gale window and a bad timestamp gives none. Check reversal and jump in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 16 - Locomotion.build
**New in pass 29:** Locomotion.build requires HumanoidRootPart to be a BasePart before accepting a character. Pass 28 round 19 guarded FootIK.start root parts, not Locomotion.build.
**Roasted:** A Folder named HumanoidRootPart passed build and later errored when pick read AssemblyLinearVelocity on it.
**Fixed:** build adds root:IsA("BasePart") to the humanoid and root refusal.
**Verified:** TEST ONLY. Test `scripts/test/test_movement_pass29_round16.py` failed first, then passed; BETA and map copy byte-identical; baseline OK. Fix commit `167a1e5b`. Proof under `captures/movement-audit-pass29/round-16/`.
**Play check:** Spawn with a stock R6 character; walk speed and state publish and a Folder root is rejected. Check stride and lean in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 17 - StancePoseRunner.frame
**New in pass 29:** StancePoseRunner.frame restores stand and publishes stand when Humanoid Health is infinite. Pass 28 round 17 recaptured replaced rig parts and pass 27 round 13 guarded publish HipHeight, not infinite Health.
**Roasted:** An infinite Health body passed the dead check and kept a stance pose on a corrupt rig.
**Fixed:** frame adds math.abs(humanoid.Health) == math.huge to the dead or seated guard before restoring and publishing stand.
**Verified:** TEST ONLY. Test `scripts/test/test_movement_pass29_round17.py` failed first, then passed; BETA and map copy byte-identical; baseline OK. Fix commit `9b80911e`. Proof under `captures/movement-audit-pass29/round-17/`.
**Play check:** Crouch or prone and take damage or a corrupt infinite Health value; the stance restores to stand. Check stance in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 18 - GaleWind.play
**New in pass 29:** GaleWind.play treats a non-table payload as an empty table instead of indexing a number. Pass 25 round 13 and pass 27 round 14 guarded Health, not the payload type.
**Roasted:** A numeric payload errored when play read payload.seconds.
**Fixed:** play replaces a non-table payload with an empty table before reading seconds.
**Verified:** TEST ONLY. Test `scripts/test/test_movement_pass29_round18.py` failed first, then passed; BETA and map copy byte-identical; baseline OK. Fix commit `9b80911e`. Proof under `captures/movement-audit-pass29/round-18/`.
**Play check:** Trigger Gale with a valid or bad payload; the 6.0 s wind still plays with the default. Check sprint wind in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 19 - FootIK.step
**New in pass 29:** FootIK.step sanitizes a corrupted stored per-leg Weight before the planted check and fade compare. Pass 27 round 12 guarded planted's argument and pass 26 round 07 guarded the stored sole, not the stored weight.
**Roasted:** A non-number or NaN stored Weight made the fade compare error or stay non-finite and the IK control never recovered.
**Fixed:** step normalizes the stored Weight with tonumber and finite checks, writes 0 back to the state, then uses that safe value.
**Verified:** TEST ONLY. Test `scripts/test/test_movement_pass29_round19.py` failed first, then passed; BETA and map copy byte-identical; baseline OK. Fix commit `9b80911e`. Proof under `captures/movement-audit-pass29/round-19/`.
**Play check:** Walk on stairs and flat ground; planted feet keep their target and weight and a corrupt weight recovers to 0. Check planted feet in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 20 - Parkour.canClimb
**New in pass 29:** Parkour.canClimb rejects a non-finite distance or top value. Pass 28 round 09 validated the wall normal and length, not the distance and top fields.
**Roasted:** A NaN distance or top passed every comparison in canClimb and accepted a corrupt wall for a climb.
**Fixed:** canClimb adds non-finite checks to the distance and top comparisons before the reach and maxTop bounds.
**Verified:** TEST ONLY. Test `scripts/test/test_movement_pass29_round20.py` failed first, then passed; BETA and map copy byte-identical; baseline OK. Fix commit `9b80911e`. Proof under `captures/movement-audit-pass29/round-20/`.
**Play check:** Climb a wall; a finite wall still climbs and a NaN or infinite distance or top is rejected. Check climb in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

## Close-out

**Focused checks:** all 20 pass 29 round test files `python3 -m unittest discover -s scripts/test -p 'test_movement_pass29_round*.py'` -> `Ran 40 tests OK`; all movement pass tests `python3 -m unittest discover -s scripts/test -p 'test_movement_pass*.py'` -> `Ran 632 tests OK (skipped=141)`; `python3 -m unittest scripts.test.test_movement_pass16` -> `OK`; `python3 -m unittest scripts.test.test_r6_audit_round12` -> `OK`; `python3 scripts/baseline.py verify` -> `BASELINE OK - the four guarded items match docs/BASELINE-MOVEMENT.md`; `python3 scripts/queue_check.py` -> `QUEUE OK`; `python3 scripts/proof_ledger.py --check` -> `PLAY FRAME: 0 rows; PC ONLY: 4 rows; TEST ONLY: 2085 rows`, including 20 `movement pass 29` rows.

**Full suite:** `python3 -m unittest discover -s scripts/test` -> `Ran 5089 tests in 102.873s`; `FAILED (failures=12, skipped=1828)`. No movement-lane failure remains. The 12 failures are outside this lane: 2 count-mirror failures (README/progress feed still at the prior mainline count), 1 map pass 19 round 19, 7 NPC pass 2/4/5/6 stale pins, and 1 pickaxe pass 8 round 11 stale pin. The movement-lane stale pins `test_movement_pass16` and `test_r6_audit_round12` were updated and pass. `python3 scripts/maintain.py --check` was run; it reports the suite failed, so `python3 scripts/maintain.py --write` was **not** run.

**State coverage:** idle, walk and run clip/state selection by MovementClips.choose (round 07) and MoveClip.pose/upgradePose (rounds 05 and 06); sprint and beat easing by SprintStamina.step/spend/seconds (rounds 08, 09 and 10), MovePose.cadenceFor/gaitPhase (rounds 03 and 04) and MoveFeel.armFrame (round 13); stride and hips by MoveStride.stanceAllows/frame (rounds 11 and 12) and MovePose.shortest/turnToward (rounds 01 and 02); stance and grounded body by StancePoseRunner.frame (round 17) and Locomotion.build (round 16); climb and vault by PlayerMoves.probeClimbWall (round 14) and Parkour.canClimb (round 20); jump and Gale by PlayerMoves JumpRequest (round 15); planted feet by FootIK.step (round 19); wind by GaleWind.play (round 18). No state is marked done; Play proof is still owed.

**TahaLaptop Play proof still owed (0 Studio Play frames here):** run Master's MP4 clip comparisons on current `main` for lean into turn, knee lift, stride, planted feet and reversal against clips 8865 to 8868. Check each round's Play check line above; a pass with no Studio Play picture is not closed on the Play side.

**Lock / save / publish:** `SAVE-LOCK.md` read only, untouched. No save, no publish. All 20 pass 29 rounds are TEST ONLY.
