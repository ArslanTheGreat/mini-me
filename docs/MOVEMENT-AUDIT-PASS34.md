# Movement audit pass 34 (repo side, R6, TEST ONLY)

Pass 34 runs on `main` after the closed pass 33 (`77103df9`, `b23f7509`, `897647f6`, `72afa170`, `docs/MOVEMENT-AUDIT-PASS33.md`) and the complete v794 baseline. Pass 33 landed while this pass was in progress; pass 34 is the next free number above the highest pass at push time. This pass adds **20 fresh rounds, rounds 1 to 20**, each with a test that failed first on old source, a real fix, a passing focused test, proof under `captures/movement-audit-pass34/round-NN/`, a `TEST ONLY` ledger row, a `FROM: BUCK` claim-holds heading on `BOARD-BUFFY.md`, and a push to `main`.

**Scope:** walk, sprint, jump, crouch, prone, slide, roll, vault, dash, wall run, boost and strafe, judged against Master's MP4 clips 8865 to 8868 (lean into turn, knee lift, stride, planted feet, reversal). All 20 rounds stay **TEST ONLY**, **0 Studio Play frames**; real Studio Play proof on TahaLaptop is owed for every round. No save, no publish; `SAVE-LOCK.md` read only; Boofy read-only files, pickaxe files, gait R3 (`7aef911e`, `8231eeb9`), the sprint lean owner call, `BACKWARD_DOT = -0.2`, cadence noise, locked baseline lines, `MovePoseRunner` 735 lines and pins 193/194 and 535/536, parked chibis and mine files untouched.

**Freshness:** pass 33 already covered MovePose.ease/shortest/turnToward/directionOf/roundProof, SprintStamina.seconds value type, Parkour state.dir/unit/input.speed, FootDust step Health and root, footAt and landingSurface, MoveStride.frame infinite Health, SprintWind.follow position, GaleWind.play seconds and Landing guards; none of those are repeated. Pass 34 adds new guards in MovePose.step negative stored speed and non-boolean defer flags; MoveClip.phaseStep overflowing finite dt; SprintStamina.step and spend stored value above 1; StancePoseRunner.applyPose corrupted HipHeight; Parkour.step non-table input and state; FootIK.step BasePart rig parts, non-table filter and non-Instance humanoid, FootIK.planted non-boolean airborne and FootIK.plan negative sole; MoveFeel.publishArms symmetric negative rounding; PlayerMoves.writeParkour non-table plan, probeVault non-finite root position, stepSprint infinite Health and bindJump non-Instance character; SprintWind.setGaleRate and startBurst Count guards. Stale pins updated for changed lines: `test_movement_pass24` (MoveFeel round1), `test_movement_pass25_round09` (FootIK negative sole), `test_movement_pass25_round20` (stepSprint parkourJump count).

## Round table

| round | owner area | what round does new | fix commit | proof |
| --- | --- | --- | --- | --- |
| 1 | `MovePose.step` | MovePose.step clamps a finite negative stored state.speed to 0. | `58c86248` | TEST ONLY |
| 2 | `MoveClip.phaseStep` | MoveClip.phaseStep refuses a finite dt whose phase step overflows. | `58c86248` | TEST ONLY |
| 3 | `SprintStamina.step` | SprintStamina.step clamps a stored state.value above 1 to 1. | `58c86248` | TEST ONLY |
| 4 | `SprintStamina.spend` | SprintStamina.spend clamps a stored state.value above 1 to 1. | `58c86248` | TEST ONLY |
| 5 | `StancePoseRunner.applyPose` | StancePoseRunner.applyPose sanitizes a corrupted live HipHeight. | `58c86248` | TEST ONLY |
| 6 | `Parkour.step` | Parkour.step replaces a non-table input with an empty table. | `12116d9a` | TEST ONLY |
| 7 | `Parkour.step` | Parkour.step returns an off plan for a non-table state. | `12116d9a` | TEST ONLY |
| 8 | `FootIK.step` | FootIK.step requires BasePart root, foot and torso. | `12116d9a` | TEST ONLY |
| 9 | `FootIK.planted` | FootIK.planted treats a non-boolean airborne flag as airborne. | `12116d9a` | TEST ONLY |
| 10 | `FootIK.step` | FootIK.step sanitizes a non-table state.filter. | `12116d9a` | TEST ONLY |
| 11 | `FootIK.plan` | FootIK.plan clamps a finite negative sole thickness to FootIK.SOLE. | `cbb88707` | TEST ONLY |
| 12 | `FootIK.step` | FootIK.step clears a corrupted non-Instance state.humanoid. | `cbb88707` | TEST ONLY |
| 13 | `MoveFeel.publishArms` | MoveFeel.publishArms round1 rounds negative half-way ties away from zero. | `cbb88707` | TEST ONLY |
| 14 | `PlayerMoves.writeParkour` | PlayerMoves.writeParkour returns for a non-table plan. | `cbb88707` | TEST ONLY |
| 15 | `PlayerMoves.probeVault` | PlayerMoves.probeVault refuses a non-finite root position. | `cbb88707` | TEST ONLY |
| 16 | `PlayerMoves.stepSprint` | PlayerMoves.stepSprint treats an infinite Humanoid Health as dead. | `4f7b2c7f` | TEST ONLY |
| 17 | `PlayerMoves.bindJump` | PlayerMoves.bindJump refuses a non-Instance character. | `4f7b2c7f` | TEST ONLY |
| 18 | `MovePose.step` | MovePose.step treats non-boolean deferYaw and deferRows as false. | `4f7b2c7f` | TEST ONLY |
| 19 | `SprintWind.setGaleRate` | SprintWind.setGaleRate sanitizes a NaN, infinite or negative Count. | `4f7b2c7f` | TEST ONLY |
| 20 | `SprintWind.startBurst` | SprintWind.startBurst sanitizes a NaN, infinite or negative Count. | `4f7b2c7f` | TEST ONLY |

## Round details

### Round 01 - MovePose.step
**New in pass 34:** MovePose.step clamps a finite negative stored state.speed to 0; not covered by passes 1 to 33.
**Roasted:** A finite negative stored state.speed stayed negative and the pose eased up from a backwards speed.
**Fixed:** step clamps a negative stored state.speed to 0 before the ease.
**Verified:** TEST ONLY. Test `scripts/test/test_movement_pass34_round01.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `58c86248`. Proof under `captures/movement-audit-pass34/round-01/`.
**Play check:** Walk, sprint, jump, crouch and prone with a bad probe; the movement pose, clip phase, stamina bar and stance hip stay finite. Check lean into turn, knee lift, stride, planted feet and reversal in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 02 - MoveClip.phaseStep
**New in pass 34:** MoveClip.phaseStep refuses a finite dt whose phase step overflows; not covered by passes 1 to 33.
**Roasted:** A huge finite dt made v / stride * stepDt infinite and the phase became NaN.
**Fixed:** phaseStep returns the current phase when the step is non-finite.
**Verified:** TEST ONLY. Test `scripts/test/test_movement_pass34_round02.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `58c86248`. Proof under `captures/movement-audit-pass34/round-02/`.
**Play check:** Walk, sprint, jump, crouch and prone with a bad probe; the movement pose, clip phase, stamina bar and stance hip stay finite. Check lean into turn, knee lift, stride, planted feet and reversal in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 03 - SprintStamina.step
**New in pass 34:** SprintStamina.step clamps a stored state.value above 1 to 1; not covered by passes 1 to 33.
**Roasted:** A stored value above full reported more than a full bar and drained past it.
**Fixed:** step clamps state.value above 1 to 1 before the sprint branch.
**Verified:** TEST ONLY. Test `scripts/test/test_movement_pass34_round03.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `58c86248`. Proof under `captures/movement-audit-pass34/round-03/`.
**Play check:** Walk, sprint, jump, crouch and prone with a bad probe; the movement pose, clip phase, stamina bar and stance hip stay finite. Check lean into turn, knee lift, stride, planted feet and reversal in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 04 - SprintStamina.spend
**New in pass 34:** SprintStamina.spend clamps a stored state.value above 1 to 1; not covered by passes 1 to 33.
**Roasted:** A stored value above full kept the bar above 100% while a held action drained.
**Fixed:** spend clamps state.value above 1 to 1 before the drain branch.
**Verified:** TEST ONLY. Test `scripts/test/test_movement_pass34_round04.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `58c86248`. Proof under `captures/movement-audit-pass34/round-04/`.
**Play check:** Walk, sprint, jump, crouch and prone with a bad probe; the movement pose, clip phase, stamina bar and stance hip stay finite. Check lean into turn, knee lift, stride, planted feet and reversal in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 05 - StancePoseRunner.applyPose
**New in pass 34:** StancePoseRunner.applyPose sanitizes a corrupted live HipHeight; not covered by passes 1 to 33.
**Roasted:** A non-number, NaN or infinite live HipHeight errored on the target subtraction.
**Fixed:** applyPose reads liveHip and treats a non-number or non-finite value as needing the target.
**Verified:** TEST ONLY. Test `scripts/test/test_movement_pass34_round05.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `58c86248`. Proof under `captures/movement-audit-pass34/round-05/`.
**Play check:** Walk, sprint, jump, crouch and prone with a bad probe; the movement pose, clip phase, stamina bar and stance hip stay finite. Check lean into turn, knee lift, stride, planted feet and reversal in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 06 - Parkour.step
**New in pass 34:** Parkour.step replaces a non-table input with an empty table; not covered by passes 1 to 33.
**Roasted:** A number, string or boolean input errored on input.sprint before the field guards.
**Fixed:** step replaces a non-table input with an empty table before reading input fields.
**Verified:** TEST ONLY. Test `scripts/test/test_movement_pass34_round06.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `12116d9a`. Proof under `captures/movement-audit-pass34/round-06/`.
**Play check:** Walk, sprint, jump, crouch and prone with a bad probe; the parkour plan and foot IK stay finite. Check lean into turn, knee lift, stride, planted feet and reversal in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 07 - Parkour.step
**New in pass 34:** Parkour.step returns an off plan for a non-table state; not covered by passes 1 to 33.
**Roasted:** A non-table state errored on state.mode before any field guard.
**Fixed:** step returns an off plan with the walk speed and grounded jump flag for a non-table state.
**Verified:** TEST ONLY. Test `scripts/test/test_movement_pass34_round07.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `12116d9a`. Proof under `captures/movement-audit-pass34/round-07/`.
**Play check:** Walk, sprint, jump, crouch and prone with a bad probe; the parkour plan and foot IK stay finite. Check lean into turn, knee lift, stride, planted feet and reversal in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 08 - FootIK.step
**New in pass 34:** FootIK.step requires BasePart root, foot and torso; not covered by passes 1 to 33.
**Roasted:** A Folder rig part passed the Parent check and errored on Position.
**Fixed:** step requires root, foot and torso to be BaseParts before reading positions.
**Verified:** TEST ONLY. Test `scripts/test/test_movement_pass34_round08.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `12116d9a`. Proof under `captures/movement-audit-pass34/round-08/`.
**Play check:** Walk, sprint, jump, crouch and prone with a bad probe; the parkour plan and foot IK stay finite. Check lean into turn, knee lift, stride, planted feet and reversal in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 09 - FootIK.planted
**New in pass 34:** FootIK.planted treats a non-boolean airborne flag as airborne; not covered by passes 1 to 33.
**Roasted:** A nil or string airborne flag was not normalized and could plant the foot.
**Fixed:** planted sets a non-boolean airborne flag to true before the return compare.
**Verified:** TEST ONLY. Test `scripts/test/test_movement_pass34_round09.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `12116d9a`. Proof under `captures/movement-audit-pass34/round-09/`.
**Play check:** Walk, sprint, jump, crouch and prone with a bad probe; the parkour plan and foot IK stay finite. Check lean into turn, knee lift, stride, planted feet and reversal in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 10 - FootIK.step
**New in pass 34:** FootIK.step sanitizes a non-table state.filter; not covered by passes 1 to 33.
**Roasted:** A string or number state.filter errored on FilterDescendantsInstances.
**Fixed:** step passes an empty table when state.filter is not a table.
**Verified:** TEST ONLY. Test `scripts/test/test_movement_pass34_round10.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `12116d9a`. Proof under `captures/movement-audit-pass34/round-10/`.
**Play check:** Walk, sprint, jump, crouch and prone with a bad probe; the parkour plan and foot IK stay finite. Check lean into turn, knee lift, stride, planted feet and reversal in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 11 - FootIK.plan
**New in pass 34:** FootIK.plan clamps a finite negative sole thickness to FootIK.SOLE; not covered by passes 1 to 33.
**Roasted:** A negative finite sole produced a below-ground delta.
**Fixed:** plan clamps a negative sole to FootIK.SOLE before the delta.
**Verified:** TEST ONLY. Test `scripts/test/test_movement_pass34_round11.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `cbb88707`. Proof under `captures/movement-audit-pass34/round-11/`.
**Play check:** Walk, sprint, jump, crouch and prone with a bad probe; the foot IK, arm proof rounding, parkour plan, jump bind and sprint wind stay finite. Check lean into turn, knee lift, stride, planted feet and reversal in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 12 - FootIK.step
**New in pass 34:** FootIK.step clears a corrupted non-Instance state.humanoid; not covered by passes 1 to 33.
**Roasted:** A string or number state.humanoid errored on GetState in the airborne read.
**Fixed:** step clears a non-Instance state.humanoid to nil before the airborne read.
**Verified:** TEST ONLY. Test `scripts/test/test_movement_pass34_round12.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `cbb88707`. Proof under `captures/movement-audit-pass34/round-12/`.
**Play check:** Walk, sprint, jump, crouch and prone with a bad probe; the foot IK, arm proof rounding, parkour plan, jump bind and sprint wind stay finite. Check lean into turn, knee lift, stride, planted feet and reversal in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 13 - MoveFeel.publishArms
**New in pass 34:** MoveFeel.publishArms round1 rounds negative half-way ties away from zero; not covered by passes 1 to 33.
**Roasted:** -1.25 rounded to -1.2 instead of -1.3.
**Fixed:** round1 uses symmetric negative rounding for half-way ties.
**Verified:** TEST ONLY. Test `scripts/test/test_movement_pass34_round13.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `cbb88707`. Proof under `captures/movement-audit-pass34/round-13/`.
**Play check:** Walk, sprint, jump, crouch and prone with a bad probe; the foot IK, arm proof rounding, parkour plan, jump bind and sprint wind stay finite. Check lean into turn, knee lift, stride, planted feet and reversal in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 14 - PlayerMoves.writeParkour
**New in pass 34:** PlayerMoves.writeParkour returns for a non-table plan; not covered by passes 1 to 33.
**Roasted:** A non-table plan errored on plan.stance.
**Fixed:** writeParkour returns early when plan is not a table.
**Verified:** TEST ONLY. Test `scripts/test/test_movement_pass34_round14.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `cbb88707`. Proof under `captures/movement-audit-pass34/round-14/`.
**Play check:** Walk, sprint, jump, crouch and prone with a bad probe; the foot IK, arm proof rounding, parkour plan, jump bind and sprint wind stay finite. Check lean into turn, knee lift, stride, planted feet and reversal in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 15 - PlayerMoves.probeVault
**New in pass 34:** PlayerMoves.probeVault refuses a non-finite root position; not covered by passes 1 to 33.
**Roasted:** A NaN or infinite root position reached workspace:Raycast.
**Fixed:** probeVault checks finiteVector(root.Position) before the first ray.
**Verified:** TEST ONLY. Test `scripts/test/test_movement_pass34_round15.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `cbb88707`. Proof under `captures/movement-audit-pass34/round-15/`.
**Play check:** Walk, sprint, jump, crouch and prone with a bad probe; the foot IK, arm proof rounding, parkour plan, jump bind and sprint wind stay finite. Check lean into turn, knee lift, stride, planted feet and reversal in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 16 - PlayerMoves.stepSprint
**New in pass 34:** PlayerMoves.stepSprint treats an infinite Humanoid Health as dead; not covered by passes 1 to 33.
**Roasted:** An infinite Health bypassed the > 0 dead check and kept sprint running.
**Fixed:** stepSprint clears sprint, burst and jump state for infinite Health.
**Verified:** TEST ONLY. Test `scripts/test/test_movement_pass34_round16.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `4f7b2c7f`. Proof under `captures/movement-audit-pass34/round-16/`.
**Play check:** Walk, sprint, jump, crouch and prone with a bad probe; the foot IK, arm proof rounding, parkour plan, jump bind and sprint wind stay finite. Check lean into turn, knee lift, stride, planted feet and reversal in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 17 - PlayerMoves.bindJump
**New in pass 34:** PlayerMoves.bindJump refuses a non-Instance character; not covered by passes 1 to 33.
**Roasted:** A number or string character errored on FindFirstChildOfClass.
**Fixed:** bindJump returns when typeof(character) is not Instance.
**Verified:** TEST ONLY. Test `scripts/test/test_movement_pass34_round17.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `4f7b2c7f`. Proof under `captures/movement-audit-pass34/round-17/`.
**Play check:** Walk, sprint, jump, crouch and prone with a bad probe; the foot IK, arm proof rounding, parkour plan, jump bind and sprint wind stay finite. Check lean into turn, knee lift, stride, planted feet and reversal in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 18 - MovePose.step
**New in pass 34:** MovePose.step treats non-boolean deferYaw and deferRows as false; not covered by passes 1 to 33.
**Roasted:** A truthy string or number flag skipped the yaw and row eases.
**Fixed:** step resets non-boolean deferYaw and deferRows to false.
**Verified:** TEST ONLY. Test `scripts/test/test_movement_pass34_round18.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `4f7b2c7f`. Proof under `captures/movement-audit-pass34/round-18/`.
**Play check:** Walk, sprint, jump, crouch and prone with a bad probe; the foot IK, arm proof rounding, parkour plan, jump bind and sprint wind stay finite. Check lean into turn, knee lift, stride, planted feet and reversal in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 19 - SprintWind.setGaleRate
**New in pass 34:** SprintWind.setGaleRate sanitizes a NaN, infinite or negative Count; not covered by passes 1 to 33.
**Roasted:** A corrupted emitter Count wrote a NaN or negative Rate.
**Fixed:** setGaleRate clamps a non-finite or negative Count to 0 before Rate.
**Verified:** TEST ONLY. Test `scripts/test/test_movement_pass34_round19.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `4f7b2c7f`. Proof under `captures/movement-audit-pass34/round-19/`.
**Play check:** Walk, sprint, jump, crouch and prone with a bad probe; the foot IK, arm proof rounding, parkour plan, jump bind and sprint wind stay finite. Check lean into turn, knee lift, stride, planted feet and reversal in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 20 - SprintWind.startBurst
**New in pass 34:** SprintWind.startBurst sanitizes a NaN, infinite or negative Count; not covered by passes 1 to 33.
**Roasted:** A corrupted emitter Count errored in Emit and poisoned the counters.
**Fixed:** startBurst clamps a non-finite or negative Count to 0 before Emit.
**Verified:** TEST ONLY. Test `scripts/test/test_movement_pass34_round20.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `4f7b2c7f`. Proof under `captures/movement-audit-pass34/round-20/`.
**Play check:** Walk, sprint, jump, crouch and prone with a bad probe; the foot IK, arm proof rounding, parkour plan, jump bind and sprint wind stay finite. Check lean into turn, knee lift, stride, planted feet and reversal in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.


## Close-out

**Focused checks:** all 20 pass 34 round test files `python3 -m unittest discover -s scripts/test -p 'test_movement_pass34_round*.py'` -> `Ran 40 tests OK` (each round's source test failed first on old source before the fix); all movement pass tests `python3 -m unittest discover -s scripts/test -p 'test_movement_pass*.py'` -> `Ran 832 tests OK (skipped=141)`; `python3 scripts/baseline.py verify` -> `BASELINE OK - the four guarded items match docs/BASELINE-MOVEMENT.md`; `python3 scripts/queue_check.py` -> `QUEUE OK`; `python3 scripts/proof_ledger.py --check` includes 20 `movement pass 34` rows.

**Stale pins updated:** `scripts/test/test_movement_pass24.py`, `scripts/test/test_movement_pass25_round09.py`, `scripts/test/test_movement_pass25_round20.py`.

**Full suite and maintain:** `python3 scripts/maintain.py --check` was run at close: `Ran 5581 tests ... FAILED (failures=7, skipped=1836)` with Pillow missing. The 7 failures are outside this lane (including world pass 7 round 16, count mirrors and board/standing checks); `maintain.py --write` was not run because the full suite is not green, so the README/progress count mirror was not changed.

**State coverage:** idle/walk/sprint stamina via `SprintStamina.step`/`spend` (rounds 03-04); pose easing/defer flags via `MovePose.step` (rounds 01 and 18); clip phase via `MoveClip.phaseStep` (round 02); stance hip via `StancePoseRunner.applyPose` (round 05); parkour plan via `Parkour.step` (rounds 06-07); foot IK via `FootIK.step`/`planted`/`plan` (rounds 08-12); sprint arms proof rounding via `MoveFeel.publishArms` (round 13); parkour plan write, vault probe, sprint dead health and jump bind via `PlayerMoves` (rounds 14-17); sprint wind counters via `SprintWind.setGaleRate`/`startBurst` (rounds 19-20). No state is marked done; Play proof is still owed.

**TahaLaptop Play proof still owed (0 Studio Play frames here):** run Master's MP4 clip comparisons on current `main` for lean into turn, knee lift, stride, planted feet and reversal against clips 8865 to 8868, and check each round's Play check line above. R6 joint `C0` only, never `Right Shoulder.Transform`, no R15; gait R3 and all open owner calls unchanged.

**Lock / save / publish:** `SAVE-LOCK.md` read only, untouched. No save, no publish. All 20 pass 34 rounds are TEST ONLY.
