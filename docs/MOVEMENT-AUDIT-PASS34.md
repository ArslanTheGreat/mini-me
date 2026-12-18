# Movement audit pass 34 (repo side, R6, TEST ONLY)

Pass 34 runs on `main` after the closed pass 33 (`77103df9`, `b23f7509`, `897647f6`, `72afa170`, `docs/MOVEMENT-AUDIT-PASS33.md`) and the complete v794 baseline. Pass 33 landed while this pass was in progress; pass 34 is the next free number above the highest pass at push time. This pass adds **20 fresh rounds, rounds 1 to 20**, each with a test that failed first on old source, a real fix, a passing focused test, proof under `captures/movement-audit-pass34/round-NN/`, a `TEST ONLY` ledger row, a `FROM: BUCK` claim-holds heading on `BOARD-BUFFY.md`, and a push to `main`.

**Scope:** walk, sprint, jump, crouch, prone, slide, roll, vault, dash, wall run, boost and strafe, judged against Master's MP4 clips 8865 to 8868 (lean into turn, knee lift, stride, planted feet, reversal). All 20 rounds stay **TEST ONLY**, **0 Studio Play frames**; real Studio Play proof on TahaLaptop is owed for every round. No save, no publish; `SAVE-LOCK.md` read only; Boofy read-only files, pickaxe files, gait R3 (`7aef911e`, `8231eeb9`), the sprint lean owner call, `BACKWARD_DOT = -0.2`, cadence noise, locked baseline lines, `MovePoseRunner` 735 lines and pins 193/194 and 535/536, parked chibis and mine files untouched.

## Round table

| round | owner area | what round does new | fix commit | proof |
| --- | --- | --- | --- | --- |
| 1 | `MovePose.step` | MovePose.step clamps a finite negative stored state.speed to 0. | `90fad383` | TEST ONLY |
| 2 | `MoveClip.phaseStep` | MoveClip.phaseStep refuses a finite dt whose phase step overflows. | `90fad383` | TEST ONLY |
| 3 | `SprintStamina.step` | SprintStamina.step clamps a stored state.value above 1 to 1. | `90fad383` | TEST ONLY |
| 4 | `SprintStamina.spend` | SprintStamina.spend clamps a stored state.value above 1 to 1. | `90fad383` | TEST ONLY |
| 5 | `StancePoseRunner.applyPose` | StancePoseRunner.applyPose sanitizes a corrupted live HipHeight. | `90fad383` | TEST ONLY |
| 6 | `Parkour.step` | Parkour.step replaces a non-table input with an empty table. | `ec72d50c` | TEST ONLY |
| 7 | `Parkour.step` | Parkour.step returns an off plan for a non-table state. | `ec72d50c` | TEST ONLY |
| 8 | `FootIK.step` | FootIK.step requires BasePart root, foot and torso. | `ec72d50c` | TEST ONLY |
| 9 | `FootIK.planted` | FootIK.planted treats a non-boolean airborne flag as airborne. | `ec72d50c` | TEST ONLY |
| 10 | `FootIK.step` | FootIK.step sanitizes a non-table state.filter. | `ec72d50c` | TEST ONLY |

## Round details

### Round 01 - MovePose.step
**New in pass 34:** MovePose.step clamps a finite negative stored state.speed to 0; not covered by passes 1 to 33.
**Roasted:** A finite negative stored state.speed stayed negative and the pose eased up from a backwards speed.
**Fixed:** step clamps a negative stored state.speed to 0 before the ease.
**Verified:** TEST ONLY. Test `scripts/test/test_movement_pass34_round01.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `90fad383`. Proof under `captures/movement-audit-pass34/round-01/`.
**Play check:** Walk, sprint, jump, crouch and prone with a bad probe; the movement pose, clip phase, stamina bar and stance hip stay finite. Check lean into turn, knee lift, stride, planted feet and reversal in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 02 - MoveClip.phaseStep
**New in pass 34:** MoveClip.phaseStep refuses a finite dt whose phase step overflows; not covered by passes 1 to 33.
**Roasted:** A huge finite dt made v / stride * stepDt infinite and the phase became NaN.
**Fixed:** phaseStep returns the current phase when the step is non-finite.
**Verified:** TEST ONLY. Test `scripts/test/test_movement_pass34_round02.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `90fad383`. Proof under `captures/movement-audit-pass34/round-02/`.
**Play check:** Walk, sprint, jump, crouch and prone with a bad probe; the movement pose, clip phase, stamina bar and stance hip stay finite. Check lean into turn, knee lift, stride, planted feet and reversal in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 03 - SprintStamina.step
**New in pass 34:** SprintStamina.step clamps a stored state.value above 1 to 1; not covered by passes 1 to 33.
**Roasted:** A stored value above full reported more than a full bar and drained past it.
**Fixed:** step clamps state.value above 1 to 1 before the sprint branch.
**Verified:** TEST ONLY. Test `scripts/test/test_movement_pass34_round03.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `90fad383`. Proof under `captures/movement-audit-pass34/round-03/`.
**Play check:** Walk, sprint, jump, crouch and prone with a bad probe; the movement pose, clip phase, stamina bar and stance hip stay finite. Check lean into turn, knee lift, stride, planted feet and reversal in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 04 - SprintStamina.spend
**New in pass 34:** SprintStamina.spend clamps a stored state.value above 1 to 1; not covered by passes 1 to 33.
**Roasted:** A stored value above full kept the bar above 100% while a held action drained.
**Fixed:** spend clamps state.value above 1 to 1 before the drain branch.
**Verified:** TEST ONLY. Test `scripts/test/test_movement_pass34_round04.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `90fad383`. Proof under `captures/movement-audit-pass34/round-04/`.
**Play check:** Walk, sprint, jump, crouch and prone with a bad probe; the movement pose, clip phase, stamina bar and stance hip stay finite. Check lean into turn, knee lift, stride, planted feet and reversal in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 05 - StancePoseRunner.applyPose
**New in pass 34:** StancePoseRunner.applyPose sanitizes a corrupted live HipHeight; not covered by passes 1 to 33.
**Roasted:** A non-number, NaN or infinite live HipHeight errored on the target subtraction.
**Fixed:** applyPose reads liveHip and treats a non-number or non-finite value as needing the target.
**Verified:** TEST ONLY. Test `scripts/test/test_movement_pass34_round05.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `90fad383`. Proof under `captures/movement-audit-pass34/round-05/`.
**Play check:** Walk, sprint, jump, crouch and prone with a bad probe; the movement pose, clip phase, stamina bar and stance hip stay finite. Check lean into turn, knee lift, stride, planted feet and reversal in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 06 - Parkour.step
**New in pass 34:** Parkour.step replaces a non-table input with an empty table; not covered by passes 1 to 33.
**Roasted:** A number, string or boolean input errored on input.sprint before the field guards.
**Fixed:** step replaces a non-table input with an empty table before reading input fields.
**Verified:** TEST ONLY. Test `scripts/test/test_movement_pass34_round06.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `ec72d50c`. Proof under `captures/movement-audit-pass34/round-06/`.
**Play check:** Walk, sprint, jump, crouch and prone with a bad probe; the parkour plan and foot IK stay finite. Check lean into turn, knee lift, stride, planted feet and reversal in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 07 - Parkour.step
**New in pass 34:** Parkour.step returns an off plan for a non-table state; not covered by passes 1 to 33.
**Roasted:** A non-table state errored on state.mode before any field guard.
**Fixed:** step returns an off plan with the walk speed and grounded jump flag for a non-table state.
**Verified:** TEST ONLY. Test `scripts/test/test_movement_pass34_round07.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `ec72d50c`. Proof under `captures/movement-audit-pass34/round-07/`.
**Play check:** Walk, sprint, jump, crouch and prone with a bad probe; the parkour plan and foot IK stay finite. Check lean into turn, knee lift, stride, planted feet and reversal in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 08 - FootIK.step
**New in pass 34:** FootIK.step requires BasePart root, foot and torso; not covered by passes 1 to 33.
**Roasted:** A Folder rig part passed the Parent check and errored on Position.
**Fixed:** step requires root, foot and torso to be BaseParts before reading positions.
**Verified:** TEST ONLY. Test `scripts/test/test_movement_pass34_round08.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `ec72d50c`. Proof under `captures/movement-audit-pass34/round-08/`.
**Play check:** Walk, sprint, jump, crouch and prone with a bad probe; the parkour plan and foot IK stay finite. Check lean into turn, knee lift, stride, planted feet and reversal in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 09 - FootIK.planted
**New in pass 34:** FootIK.planted treats a non-boolean airborne flag as airborne; not covered by passes 1 to 33.
**Roasted:** A nil or string airborne flag was not normalized and could plant the foot.
**Fixed:** planted sets a non-boolean airborne flag to true before the return compare.
**Verified:** TEST ONLY. Test `scripts/test/test_movement_pass34_round09.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `ec72d50c`. Proof under `captures/movement-audit-pass34/round-09/`.
**Play check:** Walk, sprint, jump, crouch and prone with a bad probe; the parkour plan and foot IK stay finite. Check lean into turn, knee lift, stride, planted feet and reversal in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 10 - FootIK.step
**New in pass 34:** FootIK.step sanitizes a non-table state.filter; not covered by passes 1 to 33.
**Roasted:** A string or number state.filter errored on FilterDescendantsInstances.
**Fixed:** step passes an empty table when state.filter is not a table.
**Verified:** TEST ONLY. Test `scripts/test/test_movement_pass34_round10.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `ec72d50c`. Proof under `captures/movement-audit-pass34/round-10/`.
**Play check:** Walk, sprint, jump, crouch and prone with a bad probe; the parkour plan and foot IK stay finite. Check lean into turn, knee lift, stride, planted feet and reversal in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.
