# Movement audit pass 30 (repo side, R6, TEST ONLY)

Pass 30 runs on `main` after the closed pass 29 (`99c1b74c`, `9cf327e7`, `167a1e5b`, `9b80911e`, `docs/MOVEMENT-AUDIT-PASS29.md`) and the complete v794 baseline. Pass 30 is the next free number after pass 29. This pass adds **20 fresh rounds, rounds 1 to 20**, each with a test that failed first on old source, a real fix, a passing focused test, proof under `captures/movement-audit-pass30/round-NN/`, a `TEST ONLY` ledger row, a Central-time `FROM: BUCK` claim-holds heading on `BOARD-BUFFY.md`, and a push to `main`.

**Scope:** idle, walking, sprinting, jumping takeoff/air/landing, crouching/crawling, sliding, rolling, vaulting, dashing, wall running, boost, backward and strafing. All 20 rounds stay **TEST ONLY**, **0 Studio Play frames**; real Studio Play proof on TahaLaptop against Master's MP4 clips 8865 to 8868 is owed for every round. No save, no publish; `SAVE-LOCK.md` read only and not edited; Boofy's read-only files, pickaxe files, gait R3 (`7aef911e`, `8231eeb9`), the sprint lean owner call, `BACKWARD_DOT = -0.2`, cadence noise, locked baseline lines, `MovePoseRunner` 735 lines and pins 193/194 and 535/536, parked chibis and mine files untouched.

**Freshness:** every round names what it does that pass 29 and passes 1 to 28 did not. Pass 30 adds new guards in MovePose.directionOf/travelAxis, SprintStamina.reset/step/spend stored state, MoveClip.upgradePose/pose dir type, MovementClips.choose vector type, Locomotion.pick magnitudes, MovePoseRunner.attach root BasePart and Health type, PlayerMoves.stepSprint dt, Parkour.canVault numbers, Parkour.clear/step state tables, FootDust.canStep/showCrater/step fall height and infinite dt, SprintWind.evaluate wind attributes, and FootIK.step state type. Where an old pass 16 test pinned one of the changed lines, that movement-lane pin was updated to the new line (pass 16 attach Health and FootDust infinite dt).

## Round table

| round | owner area | what round does new | fix commit | proof |
| --- | --- | --- | --- | --- |
| 1 | `MovePose.directionOf` | sanitizes non-number, NaN and infinite moveX/moveZ and returns nil, nil for a bad vector | `8eb45b4f` | TEST ONLY |
| 2 | `MovePose.travelAxis` | scales by the larger component before the magnitude so a huge finite along or lateral value still returns a unit axis | `8eb45b4f` | TEST ONLY |
| 3 | `SprintStamina.reset` | returns a non-table state unchanged instead of indexing a number | `0595061c` | TEST ONLY |
| 4 | `MoveClip.upgradePose` | treats a non-table dir as nil before reading dir.settleScale | `0595061c` | TEST ONLY |
| 5 | `MoveClip.pose` | treats a non-table dir as nil before reading dir.hip and dir.shoulder | `0595061c` | TEST ONLY |
| 6 | `MovementClips.choose` | treats a non-Vector3 wishWorld or facing as zero instead of indexing a number | `0595061c` | TEST ONLY |
| 7 | `SprintStamina.step` | sanitizes a corrupted stored state.value and state.pause before use | `0595061c` | TEST ONLY |
| 8 | `SprintStamina.spend` | sanitizes a corrupted stored state.value before draining | `0595061c` | TEST ONLY |
| 9 | `Locomotion.pick` | clears a non-number, NaN or infinite MoveDirection or velocity magnitude to 0 before the moving compare | `c25cd89b` | TEST ONLY |
| 10 | `MovePoseRunner.attach` | requires HumanoidRootPart to be a BasePart before building the runner | `c25cd89b` | TEST ONLY |
| 11 | `MovePoseRunner.attach` | refuses a non-number, NaN, infinite or non-positive Humanoid Health | `c25cd89b` | TEST ONLY |
| 12 | `PlayerMoves.stepSprint` | sanitizes a non-number, NaN, infinite or negative dt at entry before burst and Parkour maths | `c25cd89b` | TEST ONLY |
| 13 | `Parkour.canVault` | rejects a NaN or infinite distance, height or clear before its bounds | `3aee71c4` | TEST ONLY |
| 14 | `Parkour.clear` | returns false for a non-table state instead of indexing a number | `3aee71c4` | TEST ONLY |
| 15 | `FootDust.canStep` | clears a NaN or infinite speed to 0 so a corrupt velocity cannot fire a step | `3aee71c4` | TEST ONLY |
| 16 | `FootDust.showCrater` | rejects a non-number, NaN or infinite fallHeight before the minFall compare and size maths | `3aee71c4` | TEST ONLY |
| 17 | `FootDust.step` | treats an infinite dt as a bad frame time and sets it to 0 before updateChunks and the gait phase | `3aee71c4` | TEST ONLY |
| 18 | `SprintWind.evaluate` | sanitizes a non-finite or negative HG_GaleUntil, HG_GaleVisualUntil or HG_SprintBurst attribute to 0 | `3aee71c4` | TEST ONLY |
| 19 | `FootIK.step` | returns false for a non-table state instead of indexing state.root | `3aee71c4` | TEST ONLY |
| 20 | `Parkour.step` | rebuilds a missing or non-table state.cooldown before the cooldown decrement loop | `3aee71c4` | TEST ONLY |

## Round details

### Round 01 - MovePose.directionOf
**New in pass 30:** MovePose.directionOf sanitizes non-number, NaN and infinite moveX/moveZ and returns nil, nil for a bad vector. Pass 29 did not guard this entry.
**Roasted:** A string, NaN or infinite move operand errored or returned a direction.
**Fixed:** directionOf reads tonumber and finite checks on both operands before the magnitude test.
**Verified:** TEST ONLY. Test `scripts/test/test_movement_pass30_round01.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `8eb45b4f`. Proof under `captures/movement-audit-pass30/round-01/`.
**Play check:** Turn left and right at walk and sprint; a bad stick vector reads no direction. Check lean into turn and reversal in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 02 - MovePose.travelAxis
**New in pass 30:** MovePose.travelAxis scales by the larger component before the magnitude so a huge finite along or lateral value still returns a unit axis. Pass 29 did not guard this entry.
**Roasted:** A huge finite along value overflowed f*f + r*r and returned a zero axis.
**Fixed:** travelAxis normalizes by max(|f|, |r|) before the magnitude and divides both components.
**Verified:** TEST ONLY. Test `scripts/test/test_movement_pass30_round02.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `8eb45b4f`. Proof under `captures/movement-audit-pass30/round-02/`.
**Play check:** Walk and sprint on the travel line; a huge finite axis probe returns unit forward. Check stride and planted feet in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 03 - SprintStamina.reset
**New in pass 30:** SprintStamina.reset returns a non-table state unchanged instead of indexing a number. Pass 29 did not guard this entry.
**Roasted:** A number or string state errored on state.value.
**Fixed:** reset checks type(state) ~= table and returns the state unchanged.
**Verified:** TEST ONLY. Test `scripts/test/test_movement_pass30_round03.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `0595061c`. Proof under `captures/movement-audit-pass30/round-03/`.
**Play check:** Respawn and sprint bar reset; a bad state probe does not error. Check sprint in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 04 - MoveClip.upgradePose
**New in pass 30:** MoveClip.upgradePose treats a non-table dir as nil before reading dir.settleScale. Pass 29 did not guard this entry.
**Roasted:** A numeric dir errored when upgradePose indexed dir.settleScale.
**Fixed:** upgradePose sets a non-table dir to nil before the settleScale read.
**Verified:** TEST ONLY. Test `scripts/test/test_movement_pass30_round04.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `0595061c`. Proof under `captures/movement-audit-pass30/round-04/`.
**Play check:** Walk, sprint and stop settle; a numeric dir probe keeps a valid pose. Check knee lift and stride in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 05 - MoveClip.pose
**New in pass 30:** MoveClip.pose treats a non-table dir as nil before reading dir.hip and dir.shoulder. Pass 29 did not guard this entry.
**Roasted:** A numeric dir errored when pose indexed dir.hip.
**Fixed:** pose sets a non-table dir to nil before the direction phase reads.
**Verified:** TEST ONLY. Test `scripts/test/test_movement_pass30_round05.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `0595061c`. Proof under `captures/movement-audit-pass30/round-05/`.
**Play check:** Walk and sprint pose; a numeric dir probe keeps the forward phase. Check stride and reversal in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 06 - MovementClips.choose
**New in pass 30:** MovementClips.choose treats a non-Vector3 wishWorld or facing as zero instead of indexing a number. Pass 29 did not guard this entry.
**Roasted:** A numeric wishWorld or facing errored on wish.World.X.
**Fixed:** choose gates wishWorld and facing to userdata or table before reading X and Z.
**Verified:** TEST ONLY. Test `scripts/test/test_movement_pass30_round06.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `0595061c`. Proof under `captures/movement-audit-pass30/round-06/`.
**Play check:** Walk, strafe and backpedal; bad vector probes read the walk forward clip at 0.6. Check stride and reversal in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 07 - SprintStamina.step
**New in pass 30:** SprintStamina.step sanitizes a corrupted stored state.value and state.pause before use. Pass 29 did not guard this entry.
**Roasted:** A string value errored and a NaN pause or value stayed non-finite.
**Fixed:** step normalizes state.value and state.pause with tonumber and finite checks before the sprint branch.
**Verified:** TEST ONLY. Test `scripts/test/test_movement_pass30_round07.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `0595061c`. Proof under `captures/movement-audit-pass30/round-07/`.
**Play check:** Sprint to empty and refill; a corrupt stored bar value recovers to zero. Check sprint lean and stride in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 08 - SprintStamina.spend
**New in pass 30:** SprintStamina.spend sanitizes a corrupted stored state.value before draining. Pass 29 did not guard this entry.
**Roasted:** A string or NaN stored value errored or corrupted the climb and stance drain.
**Fixed:** spend normalizes state.value with tonumber and finite checks and clears negatives to 0.
**Verified:** TEST ONLY. Test `scripts/test/test_movement_pass30_round08.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `0595061c`. Proof under `captures/movement-audit-pass30/round-08/`.
**Play check:** Climb, crouch and prone drain the bar; a corrupt stored value is a safe empty bar. Check stance and climb in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 09 - Locomotion.pick
**New in pass 30:** Locomotion.pick clears a non-number, NaN or infinite MoveDirection or velocity magnitude to 0 before the moving compare. Pass 29 did not guard this entry.
**Roasted:** An infinite velocity magnitude made a still or corrupt body read as walk or run.
**Fixed:** pick computes moveMag and velMag with type and finite guards before the moving compare.
**Verified:** TEST ONLY. Test `scripts/test/test_movement_pass30_round09.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `c25cd89b`. Proof under `captures/movement-audit-pass30/round-09/`.
**Play check:** Stand and walk; a corrupt infinite velocity read stays idle. Check lean and stride in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 10 - MovePoseRunner.attach
**New in pass 30:** MovePoseRunner.attach requires HumanoidRootPart to be a BasePart before building the runner. Pass 29 did not guard this entry.
**Roasted:** A Folder named HumanoidRootPart passed attach and errored when the turn Attachment was parented to it.
**Fixed:** attach refuses a root that is not a BasePart with the no HumanoidRootPart reason.
**Verified:** TEST ONLY. Test `scripts/test/test_movement_pass30_round10.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `c25cd89b`. Proof under `captures/movement-audit-pass30/round-10/`.
**Play check:** Spawn with a stock R6 character; a Folder root is refused. Check stride and lean into turn in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 11 - MovePoseRunner.attach
**New in pass 30:** MovePoseRunner.attach refuses a non-number, NaN, infinite or non-positive Humanoid Health. Pass 29 did not guard this entry.
**Roasted:** A string or infinite Health passed the dead guard and attached a corrupt body.
**Fixed:** attach requires a finite positive number Health before building the runner.
**Verified:** TEST ONLY. Test `scripts/test/test_movement_pass30_round11.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `c25cd89b`. Proof under `captures/movement-audit-pass30/round-11/`.
**Play check:** Spawn, take damage and respawn; a corrupt Health body is refused. Check stride and reversal in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 12 - PlayerMoves.stepSprint
**New in pass 30:** PlayerMoves.stepSprint sanitizes a non-number, NaN, infinite or negative dt at entry before burst and Parkour maths. Pass 29 did not guard this entry.
**Roasted:** An infinite or string dt corrupted burstLeft, climb height and vault positions.
**Fixed:** stepSprint normalizes dt with tonumber and finite checks before humanoid read.
**Verified:** TEST ONLY. Test `scripts/test/test_movement_pass30_round12.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `c25cd89b`. Proof under `captures/movement-audit-pass30/round-12/`.
**Play check:** Sprint with burst and climb; a bad frame dt is a safe no-op. Check sprint lean and stride in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 13 - Parkour.canVault
**New in pass 30:** Parkour.canVault rejects a NaN or infinite distance, height or clear before its bounds. Pass 29 did not guard this entry.
**Roasted:** NaN distance, height or clear passed every comparison and accepted a corrupt obstacle.
**Fixed:** canVault adds non-finite checks to distance and height and clears a non-finite clear to 0.
**Verified:** TEST ONLY. Test `scripts/test/test_movement_pass30_round13.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `3aee71c4`. Proof under `captures/movement-audit-pass30/round-13/`.
**Play check:** Vault low obstacles; a corrupt obstacle is refused. Check knee lift and reversal in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 14 - Parkour.clear
**New in pass 30:** Parkour.clear returns false for a non-table state instead of indexing a number. Pass 29 did not guard this entry.
**Roasted:** A number or string state errored on state.cooldown.
**Fixed:** clear checks type(state) ~= table and returns false.
**Verified:** TEST ONLY. Test `scripts/test/test_movement_pass30_round14.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `3aee71c4`. Proof under `captures/movement-audit-pass30/round-14/`.
**Play check:** Respawn or die mid-move; a corrupt state probe clears safely. Check reversal and stance in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 15 - FootDust.canStep
**New in pass 30:** FootDust.canStep clears a NaN or infinite speed to 0 so a corrupt velocity cannot fire a step. Pass 29 did not guard this entry.
**Roasted:** An infinite speed met the step threshold and fired a phantom footstep and dust puff.
**Fixed:** canStep normalizes speed with tonumber and finite checks before the minStepSpeed compare.
**Verified:** TEST ONLY. Test `scripts/test/test_movement_pass30_round15.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `3aee71c4`. Proof under `captures/movement-audit-pass30/round-15/`.
**Play check:** Walk and stop; an infinite velocity probe fires no footstep. Check planted feet in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 16 - FootDust.showCrater
**New in pass 30:** FootDust.showCrater rejects a non-number, NaN or infinite fallHeight before the minFall compare and size maths. Pass 29 did not guard this entry.
**Roasted:** A NaN or infinite fall height passed the minFall compare and wrote a NaN crater size.
**Fixed:** showCrater returns false for a non-number or non-finite fallHeight first.
**Verified:** TEST ONLY. Test `scripts/test/test_movement_pass30_round16.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `3aee71c4`. Proof under `captures/movement-audit-pass30/round-16/`.
**Play check:** Land from height; a corrupt fall height probe shows no crater. Check planted feet and landing in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 17 - FootDust.step
**New in pass 30:** FootDust.step treats an infinite dt as a bad frame time and sets it to 0 before updateChunks and the gait phase. Pass 29 did not guard this entry.
**Roasted:** An infinite dt made the footstep phase NaN and advanced chunks by an infinite age.
**Fixed:** step adds math.abs(dt) == math.huge to the bad frame time guard.
**Verified:** TEST ONLY. Test `scripts/test/test_movement_pass30_round17.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `3aee71c4`. Proof under `captures/movement-audit-pass30/round-17/`.
**Play check:** Walk and sprint on Heartbeat; an infinite dt probe holds the phase. Check planted feet and stride in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 18 - SprintWind.evaluate
**New in pass 30:** SprintWind.evaluate sanitizes a non-finite or negative HG_GaleUntil, HG_GaleVisualUntil or HG_SprintBurst attribute to 0. Pass 29 did not guard this entry.
**Roasted:** An infinite or NaN Gale or burst attribute started the wind or scheduled an infinite delay.
**Fixed:** evaluate clears a non-finite or negative galeUntil and burst to 0 before the window checks.
**Verified:** TEST ONLY. Test `scripts/test/test_movement_pass30_round18.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `3aee71c4`. Proof under `captures/movement-audit-pass30/round-18/`.
**Play check:** Sprint burst and Gale; a corrupt wind attribute does not start the wind. Check sprint wind and stride in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 19 - FootIK.step
**New in pass 30:** FootIK.step returns false for a non-table state instead of indexing state.root. Pass 29 did not guard this entry.
**Roasted:** A non-table state errored on state.root instead of skipping the foot.
**Fixed:** step checks type(state) ~= table and returns false first.
**Verified:** TEST ONLY. Test `scripts/test/test_movement_pass30_round19.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `3aee71c4`. Proof under `captures/movement-audit-pass30/round-19/`.
**Play check:** Walk on stairs and flat ground; a bad state probe skips the foot. Check planted feet in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 20 - Parkour.step
**New in pass 30:** Parkour.step rebuilds a missing or non-table state.cooldown before the cooldown decrement loop. Pass 29 did not guard this entry.
**Roasted:** A number or string state.cooldown errored on the cooldown loop index.
**Fixed:** step checks type(state.cooldown) ~= table and sets it to an empty table before the loop.
**Verified:** TEST ONLY. Test `scripts/test/test_movement_pass30_round20.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `3aee71c4`. Proof under `captures/movement-audit-pass30/round-20/`.
**Play check:** Slide, roll, vault and dash; a corrupt cooldown table recovers to empty. Check reversal and dash in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

## Close-out

**Focused checks:** all 20 pass 30 round test files `python3 -m unittest discover -s scripts/test -p 'test_movement_pass30_round*.py'` -> `Ran 40 tests OK`; all movement pass tests `python3 -m unittest discover -s scripts/test -p 'test_movement_pass*.py'` -> `Ran 672 tests OK (skipped=141)`; `python3 -m unittest scripts.test.test_movement_pass16` -> `OK`; `python3 scripts/baseline.py verify` -> `BASELINE OK - the four guarded items match docs/BASELINE-MOVEMENT.md`; `python3 scripts/queue_check.py` -> `QUEUE OK`; `python3 scripts/proof_ledger.py --check` includes 20 `movement pass 30` rows.

**Full suite:** `python3 -m unittest discover -s scripts/test` -> `Ran 5165 tests in 121.160s`; `FAILED (failures=103, errors=1, skipped=1836)`. One movement-lane pin remained (`test_footsteps` canStep line) and was updated to the new guard, then passed focused (`Ran 7 tests OK, skipped 1`); the remaining 102 failures and 1 error are outside this lane (card passes, world pass 9, pickaxe pass 8 round 11, count mirror 2, and other lanes' stale pins). `python3 scripts/maintain.py --check` was run: `Ran 5165 tests in 105.216s`, `FAILED (failures=102, errors=1, skipped=1836)`. The full suite is not green, so `python3 scripts/maintain.py --write` was **not** run and the README/progress count mirror stays at the prior mainline count.

**State coverage:** idle, walk and run selection by MovementClips.choose (round 06) and MoveClip.pose/upgradePose (rounds 04 and 05); sprint and beat easing by SprintStamina.reset/step/spend (rounds 03, 07 and 08) and PlayerMoves.stepSprint (round 12); stride and turn axis by MovePose.directionOf/travelAxis (rounds 01 and 02); locomotion state by Locomotion.pick (round 09); attach by MovePoseRunner.attach root and Health (rounds 10 and 11); vault, climb and move state by Parkour.canVault/clear/step (rounds 13, 14 and 20); foot dust and landing by FootDust.canStep/showCrater/step (rounds 15, 16 and 17); wind by SprintWind.evaluate (round 18); planted feet by FootIK.step (round 19). No state is marked done; Play proof is still owed.

**TahaLaptop Play proof still owed (0 Studio Play frames here):** run Master's MP4 clip comparisons on current `main` for lean into turn, knee lift, stride, planted feet and reversal against clips 8865 to 8868. Check each round's Play check line above; a pass with no Studio Play picture is not closed on the Play side.

**Lock / save / publish:** `SAVE-LOCK.md` read only, untouched. No save, no publish. All 20 pass 30 rounds are TEST ONLY.
