# Movement audit pass 35 (repo side, R6, TEST ONLY)

Pass 34 was already closed on `main` before this cycle closed (doc `docs/MOVEMENT-AUDIT-PASS34.md`, test files `test_movement_pass34_round01.py` to `round10.py`, fix commits `58c86248` and `12116d9a`). Pass 35 is the next free number; pass 34 and passes 1 to 33 were not overwritten or repeated. This pass adds **20 fresh rounds, rounds 1 to 20**, each with a test that failed first on old source, a real fix, a passing focused test, proof under `captures/movement-audit-pass35/round-NN/`, a `TEST ONLY` ledger row, a Central-time `FROM: BUCK` claim-holds heading on `BOARD-BUFFY.md`, and a push to `main`.

**Scope:** walk, sprint (Shift), jump, crouch/crawl, slide, roll, vault, dash, wall run (J dash, L boost), backward and strafing, boost/Gale. Stock R6 body, joint `C0` only, never `Right Shoulder.Transform`, no R15. Sprint wind stays simple side air lines; landings stay light with no screen shake. All 20 rounds stay **TEST ONLY**, **0 Studio Play frames**; real Studio Play proof on TahaLaptop against Master's MP4 clips 8865 to 8868 is owed for every round. No save, no publish; `SAVE-LOCK.md` read only and not edited; Boofy's 13 read-only files, map/pickaxe/lighting files, gait R3 and locked baseline lines untouched. Open owner calls unchanged: sprint lean number, backward sprint block (`BACKWARD_DOT = -0.2`), turn bank off.

**Freshness:** pass 33 guarded `MovePose.ease`/`shortest`/`turnToward`/`directionOf`/`roundProof`, `Parkour.step` `state.dir`/`unit`/`input.speed`, `Landing`, `FootDust`, `MoveStride`, `SprintWind`, `GaleWind`. Pass 34 guarded `MovePose.step` negative stored speed, `MoveClip.phaseStep` overflow, `SprintStamina.step`/`spend` clamping, `StancePoseRunner.applyPose` live HipHeight, `Parkour.step` non-table input/state, and `FootIK` BasePart/planted/filter. Pass 35 guards fresh operands not covered by those: `MovePose` `easeHeadingYaw`, `strideFor`, `cadenceFor`, `gaitPhase`, `footAt`, `hipFor`, `travelAxis`, `axisStep`, `lockDistance` and `legDirection`; `Parkour.wallNormal`, `canVault` and `step` `dt`, `input.fallSpeed`, stored cooldown entry, `state.t`, `state.uses` and `state.energy`; `MoveClip.sideAngle` and `phaseStep` phase/dt/speed. All changes are same-line type prefixes that preserve line numbers and `BASELINE OK`.

## Round table

| round | owner area | what round does new | fix commit | proof |
| --- | --- | --- | --- | --- |
| 1 | `MovePose.easeHeadingYaw` | MovePose.easeHeadingYaw guards yaw and targetYaw operand types before tonumber | `1d270999` | TEST ONLY |
| 2 | `MovePose.strideFor` | MovePose.strideFor guards speed type before tonumber | `1d270999` | TEST ONLY |
| 3 | `MovePose.cadenceFor` | MovePose.cadenceFor guards speed type before tonumber | `1d270999` | TEST ONLY |
| 4 | `MovePose.gaitPhase` | MovePose.gaitPhase guards phase and distance operand types before tonumber | `1d270999` | TEST ONLY |
| 5 | `MovePose.footAt` | MovePose.footAt guards q type before tonumber | `1d270999` | TEST ONLY |
| 6 | `MovePose.hipFor` | MovePose.hipFor guards offset type before tonumber | `1d270999` | TEST ONLY |
| 7 | `MovePose.travelAxis` | MovePose.travelAxis guards along and lateral operand types before tonumber | `1d270999` | TEST ONLY |
| 8 | `MovePose.axisStep` | MovePose.axisStep guards right, forward and target operand types before tonumber | `1d270999` | TEST ONLY |
| 9 | `MovePose.lockDistance` | MovePose.lockDistance guards along and magnitude operand types before tonumber | `1d270999` | TEST ONLY |
| 10 | `MovePose.legDirection` | MovePose.legDirection guards lifted, axisRight and axisForward operand types before tonumber | `1d270999` | TEST ONLY |
| 11 | `Parkour.wallNormal` | Parkour.wallNormal guards normal x, y and z component types before tonumber | `410f95de` | TEST ONLY |
| 12 | `Parkour.canVault` | Parkour.canVault guards obstacle distance, height and clear operand types before tonumber | `410f95de` | TEST ONLY |
| 13 | `Parkour.step dt` | Parkour.step dt guards dt type before tonumber | `410f95de` | TEST ONLY |
| 14 | `Parkour.step input.fallSpeed` | Parkour.step input.fallSpeed guards input.fallSpeed type before tonumber | `410f95de` | TEST ONLY |
| 15 | `Parkour.step cooldown entry` | Parkour.step cooldown entry guards stored cooldown entry type before tonumber | `410f95de` | TEST ONLY |
| 16 | `Parkour.step state.t` | Parkour.step state.t guards stored state.t type before tonumber | `410f95de` | TEST ONLY |
| 17 | `Parkour.step state.uses` | Parkour.step state.uses guards stored state.uses type before tonumber | `410f95de` | TEST ONLY |
| 18 | `Parkour.step state.energy` | Parkour.step state.energy guards stored state.energy type before tonumber | `410f95de` | TEST ONLY |
| 19 | `MoveClip.sideAngle` | MoveClip.sideAngle guards lat and speed operand types before tonumber | `5ced9d3c` | TEST ONLY |
| 20 | `MoveClip.phaseStep` | MoveClip.phaseStep guards phase, dt and speed operand types before tonumber | `5ced9d3c` | TEST ONLY |

## Round details

### Round 01 - MovePose.easeHeadingYaw
**New in pass 35:** MovePose.easeHeadingYaw guards yaw and targetYaw operand types before tonumber; passes 1 to 34 did not guard these operand types.
**Roasted:** A table or boolean operand errored inside tonumber.
**Fixed:** Added same-line type guards that set non-number/non-string operands to safe defaults before the existing tonumber and finite checks.
**Verified:** TEST ONLY. `scripts/test/test_movement_pass35_round01.py` failed first then passed; BETA and map copy byte-identical; `BASELINE OK`. Fix commit `1d270999`. Proof under `captures/movement-audit-pass35/round-01/`.
**Play check:** Turn and walk; heading ease stays finite and never errors with a bad yaw probe. Check in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 02 - MovePose.strideFor
**New in pass 35:** MovePose.strideFor guards speed type before tonumber; passes 1 to 34 did not guard these operand types.
**Roasted:** A table or boolean operand errored inside tonumber.
**Fixed:** Added same-line type guards that set non-number/non-string operands to safe defaults before the existing tonumber and finite checks.
**Verified:** TEST ONLY. `scripts/test/test_movement_pass35_round02.py` failed first then passed; BETA and map copy byte-identical; `BASELINE OK`. Fix commit `1d270999`. Proof under `captures/movement-audit-pass35/round-02/`.
**Play check:** Walk, sprint, strafe and backpedal; stride scale stays the walk row and never errors. Check in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 03 - MovePose.cadenceFor
**New in pass 35:** MovePose.cadenceFor guards speed type before tonumber; passes 1 to 34 did not guard these operand types.
**Roasted:** A table or boolean operand errored inside tonumber.
**Fixed:** Added same-line type guards that set non-number/non-string operands to safe defaults before the existing tonumber and finite checks.
**Verified:** TEST ONLY. `scripts/test/test_movement_pass35_round03.py` failed first then passed; BETA and map copy byte-identical; `BASELINE OK`. Fix commit `1d270999`. Proof under `captures/movement-audit-pass35/round-03/`.
**Play check:** Walk and sprint; cadence stays zero on a bad speed and never errors. Check in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 04 - MovePose.gaitPhase
**New in pass 35:** MovePose.gaitPhase guards phase and distance operand types before tonumber; passes 1 to 34 did not guard these operand types.
**Roasted:** A table or boolean operand errored inside tonumber.
**Fixed:** Added same-line type guards that set non-number/non-string operands to safe defaults before the existing tonumber and finite checks.
**Verified:** TEST ONLY. `scripts/test/test_movement_pass35_round04.py` failed first then passed; BETA and map copy byte-identical; `BASELINE OK`. Fix commit `1d270999`. Proof under `captures/movement-audit-pass35/round-04/`.
**Play check:** Walk, sprint and reverse; gait phase stays bounded and never errors. Check in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 05 - MovePose.footAt
**New in pass 35:** MovePose.footAt guards q type before tonumber; passes 1 to 34 did not guard these operand types.
**Roasted:** A table or boolean operand errored inside tonumber.
**Fixed:** Added same-line type guards that set non-number/non-string operands to safe defaults before the existing tonumber and finite checks.
**Verified:** TEST ONLY. `scripts/test/test_movement_pass35_round05.py` failed first then passed; BETA and map copy byte-identical; `BASELINE OK`. Fix commit `1d270999`. Proof under `captures/movement-audit-pass35/round-05/`.
**Play check:** Walk and sprint; foot offset stays at the cycle start and never errors. Check in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 06 - MovePose.hipFor
**New in pass 35:** MovePose.hipFor guards offset type before tonumber; passes 1 to 34 did not guard these operand types.
**Roasted:** A table or boolean operand errored inside tonumber.
**Fixed:** Added same-line type guards that set non-number/non-string operands to safe defaults before the existing tonumber and finite checks.
**Verified:** TEST ONLY. `scripts/test/test_movement_pass35_round06.py` failed first then passed; BETA and map copy byte-identical; `BASELINE OK`. Fix commit `1d270999`. Proof under `captures/movement-audit-pass35/round-06/`.
**Play check:** Walk and sprint; hip pitch stays zero on a bad offset and never errors. Check in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 07 - MovePose.travelAxis
**New in pass 35:** MovePose.travelAxis guards along and lateral operand types before tonumber; passes 1 to 34 did not guard these operand types.
**Roasted:** A table or boolean operand errored inside tonumber.
**Fixed:** Added same-line type guards that set non-number/non-string operands to safe defaults before the existing tonumber and finite checks.
**Verified:** TEST ONLY. `scripts/test/test_movement_pass35_round07.py` failed first then passed; BETA and map copy byte-identical; `BASELINE OK`. Fix commit `1d270999`. Proof under `captures/movement-audit-pass35/round-07/`.
**Play check:** Walk, strafe and backpedal; swing axis stays forward and never errors. Check in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 08 - MovePose.axisStep
**New in pass 35:** MovePose.axisStep guards right, forward and target operand types before tonumber; passes 1 to 34 did not guard these operand types.
**Roasted:** A table or boolean operand errored inside tonumber.
**Fixed:** Added same-line type guards that set non-number/non-string operands to safe defaults before the existing tonumber and finite checks.
**Verified:** TEST ONLY. `scripts/test/test_movement_pass35_round08.py` failed first then passed; BETA and map copy byte-identical; `BASELINE OK`. Fix commit `1d270999`. Proof under `captures/movement-audit-pass35/round-08/`.
**Play check:** Turn and change direction; swing axis stays finite and never errors. Check in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 09 - MovePose.lockDistance
**New in pass 35:** MovePose.lockDistance guards along and magnitude operand types before tonumber; passes 1 to 34 did not guard these operand types.
**Roasted:** A table or boolean operand errored inside tonumber.
**Fixed:** Added same-line type guards that set non-number/non-string operands to safe defaults before the existing tonumber and finite checks.
**Verified:** TEST ONLY. `scripts/test/test_movement_pass35_round09.py` failed first then passed; BETA and map copy byte-identical; `BASELINE OK`. Fix commit `1d270999`. Proof under `captures/movement-audit-pass35/round-09/`.
**Play check:** Walk, sprint and backpedal; ground distance stays zero on a bad operand and never errors. Check in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 10 - MovePose.legDirection
**New in pass 35:** MovePose.legDirection guards lifted, axisRight and axisForward operand types before tonumber; passes 1 to 34 did not guard these operand types.
**Roasted:** A table or boolean operand errored inside tonumber.
**Fixed:** Added same-line type guards that set non-number/non-string operands to safe defaults before the existing tonumber and finite checks.
**Verified:** TEST ONLY. `scripts/test/test_movement_pass35_round10.py` failed first then passed; BETA and map copy byte-identical; `BASELINE OK`. Fix commit `1d270999`. Proof under `captures/movement-audit-pass35/round-10/`.
**Play check:** Walk and sprint; leg direction stays finite and never errors. Check in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 11 - Parkour.wallNormal
**New in pass 35:** Parkour.wallNormal guards normal x, y and z component types before tonumber; passes 1 to 34 did not guard these operand types.
**Roasted:** A table or boolean operand errored inside tonumber.
**Fixed:** Added same-line type guards that set non-number/non-string operands to safe defaults before the existing tonumber and finite checks.
**Verified:** TEST ONLY. `scripts/test/test_movement_pass35_round11.py` failed first then passed; BETA and map copy byte-identical; `BASELINE OK`. Fix commit `410f95de`. Proof under `captures/movement-audit-pass35/round-11/`.
**Play check:** Walk and sprint into a wall; wall tilt reads safely and never errors. Check in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 12 - Parkour.canVault
**New in pass 35:** Parkour.canVault guards obstacle distance, height and clear operand types before tonumber; passes 1 to 34 did not guard these operand types.
**Roasted:** A table or boolean operand errored inside tonumber.
**Fixed:** Added same-line type guards that set non-number/non-string operands to safe defaults before the existing tonumber and finite checks.
**Verified:** TEST ONLY. `scripts/test/test_movement_pass35_round12.py` failed first then passed; BETA and map copy byte-identical; `BASELINE OK`. Fix commit `410f95de`. Proof under `captures/movement-audit-pass35/round-12/`.
**Play check:** Jump at a low obstacle; vault rejects bad obstacle operands safely and never errors. Check in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 13 - Parkour.step dt
**New in pass 35:** Parkour.step dt guards dt type before tonumber; passes 1 to 34 did not guard these operand types.
**Roasted:** A table or boolean operand errored inside tonumber.
**Fixed:** Added same-line type guards that set non-number/non-string operands to safe defaults before the existing tonumber and finite checks.
**Verified:** TEST ONLY. `scripts/test/test_movement_pass35_round13.py` failed first then passed; BETA and map copy byte-identical; `BASELINE OK`. Fix commit `410f95de`. Proof under `captures/movement-audit-pass35/round-13/`.
**Play check:** Walk, sprint and jump; timers stay unchanged on a bad dt and never error. Check in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 14 - Parkour.step input.fallSpeed
**New in pass 35:** Parkour.step input.fallSpeed guards input.fallSpeed type before tonumber; passes 1 to 34 did not guard these operand types.
**Roasted:** A table or boolean operand errored inside tonumber.
**Fixed:** Added same-line type guards that set non-number/non-string operands to safe defaults before the existing tonumber and finite checks.
**Verified:** TEST ONLY. `scripts/test/test_movement_pass35_round14.py` failed first then passed; BETA and map copy byte-identical; `BASELINE OK`. Fix commit `410f95de`. Proof under `captures/movement-audit-pass35/round-14/`.
**Play check:** Jump and land from a fall; roll does not start on a bad fall speed and never errors. Check in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 15 - Parkour.step cooldown entry
**New in pass 35:** Parkour.step cooldown entry guards stored cooldown entry type before tonumber; passes 1 to 34 did not guard these operand types.
**Roasted:** A table or boolean operand errored inside tonumber.
**Fixed:** Added same-line type guards that set non-number/non-string operands to safe defaults before the existing tonumber and finite checks.
**Verified:** TEST ONLY. `scripts/test/test_movement_pass35_round15.py` failed first then passed; BETA and map copy byte-identical; `BASELINE OK`. Fix commit `410f95de`. Proof under `captures/movement-audit-pass35/round-15/`.
**Play check:** Slide, roll, dash and wall run; cooldowns reset safely and never error. Check in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 16 - Parkour.step state.t
**New in pass 35:** Parkour.step state.t guards stored state.t type before tonumber; passes 1 to 34 did not guard these operand types.
**Roasted:** A table or boolean operand errored inside tonumber.
**Fixed:** Added same-line type guards that set non-number/non-string operands to safe defaults before the existing tonumber and finite checks.
**Verified:** TEST ONLY. `scripts/test/test_movement_pass35_round16.py` failed first then passed; BETA and map copy byte-identical; `BASELINE OK`. Fix commit `410f95de`. Proof under `captures/movement-audit-pass35/round-16/`.
**Play check:** Slide, roll, vault, dash, wall run and climb; timers stay finite and never error. Check in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 17 - Parkour.step state.uses
**New in pass 35:** Parkour.step state.uses guards stored state.uses type before tonumber; passes 1 to 34 did not guard these operand types.
**Roasted:** A table or boolean operand errored inside tonumber.
**Fixed:** Added same-line type guards that set non-number/non-string operands to safe defaults before the existing tonumber and finite checks.
**Verified:** TEST ONLY. `scripts/test/test_movement_pass35_round17.py` failed first then passed; BETA and map copy byte-identical; `BASELINE OK`. Fix commit `410f95de`. Proof under `captures/movement-audit-pass35/round-17/`.
**Play check:** Dash twice and land; dash uses read safely and never error. Check in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 18 - Parkour.step state.energy
**New in pass 35:** Parkour.step state.energy guards stored state.energy type before tonumber; passes 1 to 34 did not guard these operand types.
**Roasted:** A table or boolean operand errored inside tonumber.
**Fixed:** Added same-line type guards that set non-number/non-string operands to safe defaults before the existing tonumber and finite checks.
**Verified:** TEST ONLY. `scripts/test/test_movement_pass35_round18.py` failed first then passed; BETA and map copy byte-identical; `BASELINE OK`. Fix commit `410f95de`. Proof under `captures/movement-audit-pass35/round-18/`.
**Play check:** Sprint boost; energy reads safely and never errors. Check in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 19 - MoveClip.sideAngle
**New in pass 35:** MoveClip.sideAngle guards lat and speed operand types before tonumber; passes 1 to 34 did not guard these operand types.
**Roasted:** A table or boolean operand errored inside tonumber.
**Fixed:** Added same-line type guards that set non-number/non-string operands to safe defaults before the existing tonumber and finite checks.
**Verified:** TEST ONLY. `scripts/test/test_movement_pass35_round19.py` failed first then passed; BETA and map copy byte-identical; `BASELINE OK`. Fix commit `5ced9d3c`. Proof under `captures/movement-audit-pass35/round-19/`.
**Play check:** Walk and sprint strafing; side angle stays zero on bad operands and never errors. Check in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 20 - MoveClip.phaseStep
**New in pass 35:** MoveClip.phaseStep guards phase, dt and speed operand types before tonumber; passes 1 to 34 did not guard these operand types.
**Roasted:** A table or boolean operand errored inside tonumber.
**Fixed:** Added same-line type guards that set non-number/non-string operands to safe defaults before the existing tonumber and finite checks.
**Verified:** TEST ONLY. `scripts/test/test_movement_pass35_round20.py` failed first then passed; BETA and map copy byte-identical; `BASELINE OK`. Fix commit `5ced9d3c`. Proof under `captures/movement-audit-pass35/round-20/`.
**Play check:** Walk and sprint; gait phase stays bounded and never errors. Check in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

## Close-out

**Focused checks:** all 20 pass 35 round test files `python3 -m unittest discover -s scripts/test -p 'test_movement_pass35_round*.py'` -> `Ran 40 tests OK` (all 20 failed first on old source: `FAILED (failures=20)`); all movement pass tests `python3 -m unittest discover -s scripts/test -p 'test_movement_pass*.py'` -> `Ran 852 tests OK (skipped=141)`; `python3 scripts/baseline.py verify` -> `BASELINE OK - the four guarded items match docs/BASELINE-MOVEMENT.md`.

**Map copies:** `projects/hidden-gems-beta/src/shared/MovePose.luau`, `Parkour.luau` and `MoveClip.luau` are byte-identical to `projects/hidden-gems/Shared/` copies.

**Full suite:** `python3 -m unittest discover -s scripts/test` -> `Ran 5621 tests in 110.785s`; `FAILED (failures=7, skipped=1836)`. Two failures are the count mirror (README and progress feed say 5489, suite holds 5621). The other five are outside pass 35: `test_core_chance.CoreChanceGuard.test_real_popcore_rolls_one_in_three_with_a_seeded_rng`, `test_node_reconciliation.ConfigNodesShapeTest.test_consumers_still_read_config_nodes_by_kind`, `test_stamina.StaminaTest.test_bar_is_its_own_script_and_floats_at_plan_geometry`, `test_world_pass1_round3.GearPanelMalformedStateTest.test_apply_state_sanitizes_girls`, `test_world_pass7_round16.T.test_seconds_are_finite_and_bounded`. All 40 pass 35 tests pass. `maintain.py --write` was not run because the suite is not green; the count mirror stays at 5489.

**State coverage:** walk/sprint speed and gait via `MovePose.strideFor`/`cadenceFor`/`gaitPhase`/`footAt`/`hipFor`/`travelAxis`/`axisStep`/`lockDistance`/`legDirection` and `MovePose.easeHeadingYaw` (rounds 01-10); vault, dash, wall run, slide/roll and stored parkour state via `Parkour.wallNormal`/`canVault`/`step` (rounds 11-18); strafing and cycle phase via `MoveClip.sideAngle`/`phaseStep` (rounds 19-20). Crouch/crawl stance remains in `Parkour.step` and `StancePose`; boost/Gale remain unchanged; no state is marked done.

**TahaLaptop Play proof still owed (0 Studio Play frames here):** run Master's MP4 clip comparisons on current `main` for lean into turn, knee lift, stride, planted feet, reversal and the short low forward chop against clips 8865 to 8868; check each round's Play check line above. Also check stock R6 body with joint `C0` only, never `Right Shoulder.Transform`; sprint wind as a few simple side air lines; hits and landings light with no screen shake. Open owner calls remain unchanged: sprint lean number, backward sprint block (`BACKWARD_DOT = -0.2`), turn bank off.

**Lock / save / publish:** `SAVE-LOCK.md` read only, untouched. No save, no publish. All 20 pass 35 rounds are TEST ONLY.
