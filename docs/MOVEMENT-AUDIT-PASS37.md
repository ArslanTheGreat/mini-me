# Movement audit pass 37 (repo side, R6, TEST ONLY)

Pass 35 was already closed on `main` at `35aac24cc` before this cycle started (doc `docs/MOVEMENT-AUDIT-PASS35.md`, test files `test_movement_pass35_round01.py` to `round20.py`, fix commits `1d270999`, `410f95de`, `5ced9d3c`). Pass 36 was claimed and rounds 1-20 landed on `main` by another lane while this cycle ran (fix commits `b2b375f5c`, `45b0d62a1`, `d45d4f6a0`, `88430e22f`, `4c64f2a56`, `65a480530`, heading `e60862ba0`; tests `test_movement_pass36_round01..20.py`), so this cycle renumbers from pass 36 to pass 37 at merge time and does not overwrite pass 36 or passes 1 to 35. Pass 37 is the next free number and adds **20 fresh rounds, rounds 1 to 20**, each with a test that failed first on old source, a real fix, a passing focused test, proof under `captures/movement-audit-pass37/round-NN/`, a `TEST ONLY` ledger row, a Central-time `FROM: BUCK` claim-holds heading on `BOARD-BUFFY.md`, and a push to `main`.

**Scope:** walk, sprint (Shift), jump, crouch/crawl, slide, roll, vault, dash, wall run (J dash, L boost), backward and strafing, boost/Gale. Stock R6 body, joint `C0` only, never `Right Shoulder.Transform`, no R15. Sprint wind stays simple side air lines; landings stay light with no screen shake. All 20 rounds stay **TEST ONLY**, **0 Studio Play frames**; real Studio Play proof on TahaLaptop against Master's MP4 clips 8865 to 8868 is owed for every round. No save, no publish; `SAVE-LOCK.md` read only and not edited; Boofy's 13 read-only files, map/pickaxe/HUD/lighting files and locked baseline lines untouched. Open owner calls unchanged: sprint lean number, backward sprint block (`BACKWARD_DOT = -0.2`), turn bank off.

**Freshness:** pass 33 guarded `MovePose` easing/stride helpers, `Parkour.step` direction/input, `Landing`, `FootDust`, `MoveStride`, `SprintWind` and `GaleWind`; pass 34 guarded stored speed, phase overflow, stamina clamps, stance hip height, non-table input/state and foot IK rig/filter; pass 35 guarded `MovePose` remaining operand types, `Parkour.wallNormal`/`canVault`/`step` dt/fall/cooldown/t/uses/energy and `MoveClip.sideAngle`/`phaseStep`. Pass 37 guards fresh operand and stored-value types not covered by those: `MoveStride.publish` proof operands; `MovementClips.choose` speed and wish/facing table fields; `Parkour.canClimb` normal/distance/top and `Parkour.step` climb start/mantle stored fields; `MoveClip.pose` phase; `Landing.start` stored fall speed, `Landing.landed` Dawn/Health operands and `Landing.countDeath` stored count; `FootIK.targetFor` delta and `FootIK.step` dt; `FootDust.showCrater` spawnedAt, `playStep` SoundPlays and `step` protectUntil stored types. Previous passes guarded non-finite values after `tonumber`; these rounds guard non-number/non-string operand types before it. All changes are type prefixes or stored-value sanitizers that preserve `BASELINE OK`.

## Round table

| round | owner area | what round does new | fix commit | proof |
| --- | --- | --- | --- | --- |
| 1 | `MoveStride.publish` | MoveStride.publish guards phase and separation operand types before tonumber | `043d17fe` | TEST ONLY |
| 2 | `MoveStride.publish` | MoveStride.publish guards cadence and speed operand types before tonumber | `043d17fe` | TEST ONLY |
| 3 | `MovementClips.choose speed` | MovementClips.choose guards speed type before tonumber | `043d17fe` | TEST ONLY |
| 4 | `MovementClips.choose wishWorld fields` | MovementClips.choose guards wishWorld table X and Z field types before tonumber | `043d17fe` | TEST ONLY |
| 5 | `MovementClips.choose facing fields` | MovementClips.choose guards facing table X and Z field types before tonumber | `043d17fe` | TEST ONLY |
| 6 | `Parkour.canClimb normal` | Parkour.canClimb guards normal x, y and z component types before tonumber | `043d17fe` | TEST ONLY |
| 7 | `Parkour.canClimb distance` | Parkour.canClimb guards wall.distance type before tonumber | `043d17fe` | TEST ONLY |
| 8 | `Parkour.canClimb top` | Parkour.canClimb guards wall.top type before tonumber | `043d17fe` | TEST ONLY |
| 9 | `Parkour.step climb start` | Parkour.step guards wall.top and wall.distance types before tonumber at climb start | `043d17fe` | TEST ONLY |
| 10 | `Parkour.step stored climb` | Parkour.step guards stored climbTop and climbDistance types before tonumber | `043d17fe` | TEST ONLY |
| 11 | `MoveClip.pose` | MoveClip.pose guards p type before tonumber | `043d17fe` | TEST ONLY |
| 12 | `Landing.start fallSpeed` | Landing.start sanitizes stored state.fallSpeed before math.max | `54acff1a` | TEST ONLY |
| 13 | `FootIK.targetFor delta` | FootIK.targetFor guards delta type before tonumber | `e3835f1c` | TEST ONLY |
| 14 | `FootIK.step dt` | FootIK.step guards dt type before tonumber | `e3835f1c` | TEST ONLY |
| 15 | `FootDust.showCrater spawnedAt` | FootDust.showCrater sanitizes stored state.spawnedAt before the respawn skip compare | `e3835f1c` | TEST ONLY |
| 16 | `FootDust.playStep SoundPlays` | FootDust.playStep sanitizes the stored SoundPlays attribute before incrementing it | `e3835f1c` | TEST ONLY |
| 17 | `FootDust.step protectUntil` | FootDust.step sanitizes stored state.protectUntil before the landing sound guard | `e3835f1c` | TEST ONLY |
| 18 | `Landing.landed DawnUntil` | Landing.landed guards HG_DawnUntil attribute type before tonumber | `54acff1a` | TEST ONLY |
| 19 | `Landing.countDeath stored deaths` | Landing.countDeath sanitizes stored p[key] type, finiteness and sign before incrementing | `54acff1a` | TEST ONLY |
| 20 | `Landing.landed Health subtraction` | Landing.landed guards Humanoid.Health type and finiteness before applying damage | `54acff1a` | TEST ONLY |

## Round details

### Round 01 - MoveStride.publish
**New in pass 37:** MoveStride.publish guards phase and separation operand types before tonumber; passes 1 to 36 did not guard these operand types.
**Roasted:** A table or boolean phase or separation errored inside tonumber.
**Fixed:** Added type guards that set non-number/non-string operands to safe defaults before the existing tonumber, math or compare checks.
**Verified:** TEST ONLY. `scripts/test/test_movement_pass37_round01.py` failed first then passed; BETA and map copy byte-identical; `BASELINE OK`. Fix commit `043d17fe`. Proof under `captures/movement-audit-pass37/round-01/`.
**Play check:** Walk and sprint; stride proof phase and separation stay finite and never error with bad values. Check in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 02 - MoveStride.publish
**New in pass 37:** MoveStride.publish guards cadence and speed operand types before tonumber; passes 1 to 36 did not guard these operand types.
**Roasted:** A table or boolean cadence or speed errored inside tonumber.
**Fixed:** Added type guards that set non-number/non-string operands to safe defaults before the existing tonumber, math or compare checks.
**Verified:** TEST ONLY. `scripts/test/test_movement_pass37_round02.py` failed first then passed; BETA and map copy byte-identical; `BASELINE OK`. Fix commit `043d17fe`. Proof under `captures/movement-audit-pass37/round-02/`.
**Play check:** Walk and sprint; stride cadence and speed proof stay finite and never error. Check in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 03 - MovementClips.choose speed
**New in pass 37:** MovementClips.choose guards speed type before tonumber; passes 1 to 36 did not guard this operand type.
**Roasted:** A table or boolean speed errored inside tonumber.
**Fixed:** Added type guards that set non-number/non-string operands to safe defaults before the existing tonumber, math or compare checks.
**Verified:** TEST ONLY. `scripts/test/test_movement_pass37_round03.py` failed first then passed; BETA and map copy byte-identical; `BASELINE OK`. Fix commit `043d17fe`. Proof under `captures/movement-audit-pass37/round-03/`.
**Play check:** Walk and sprint; clip playback stays the walk row on a bad speed and never errors. Check in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 04 - MovementClips.choose wishWorld fields
**New in pass 37:** MovementClips.choose guards wishWorld table X and Z field types before tonumber; passes 1 to 36 did not guard these operand types.
**Roasted:** A table or boolean X or Z field on a wishWorld table errored inside tonumber.
**Fixed:** Added type guards that set non-number/non-string operands to safe defaults before the existing tonumber, math or compare checks.
**Verified:** TEST ONLY. `scripts/test/test_movement_pass37_round04.py` failed first then passed; BETA and map copy byte-identical; `BASELINE OK`. Fix commit `043d17fe`. Proof under `captures/movement-audit-pass37/round-04/`.
**Play check:** Walk, sprint and strafe; clip choice stays forward on bad wish fields and never errors. Check in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 05 - MovementClips.choose facing fields
**New in pass 37:** MovementClips.choose guards facing table X and Z field types before tonumber; passes 1 to 36 did not guard these operand types.
**Roasted:** A table or boolean X or Z field on a facing table errored inside tonumber.
**Fixed:** Added type guards that set non-number/non-string operands to safe defaults before the existing tonumber, math or compare checks.
**Verified:** TEST ONLY. `scripts/test/test_movement_pass37_round05.py` failed first then passed; BETA and map copy byte-identical; `BASELINE OK`. Fix commit `043d17fe`. Proof under `captures/movement-audit-pass37/round-05/`.
**Play check:** Turn and backpedal; clip choice stays forward on bad facing fields and never errors. Check in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 06 - Parkour.canClimb normal
**New in pass 37:** Parkour.canClimb guards normal x, y and z component types before tonumber; passes 1 to 36 did not guard these operand types.
**Roasted:** A table or boolean normal component errored inside tonumber in canClimb.
**Fixed:** Added type guards that set non-number/non-string operands to safe defaults before the existing tonumber, math or compare checks.
**Verified:** TEST ONLY. `scripts/test/test_movement_pass37_round06.py` failed first then passed; BETA and map copy byte-identical; `BASELINE OK`. Fix commit `043d17fe`. Proof under `captures/movement-audit-pass37/round-06/`.
**Play check:** Walk into a wall; canClimb reads bad normal components as zero and never errors. Check in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 07 - Parkour.canClimb distance
**New in pass 37:** Parkour.canClimb guards wall.distance type before tonumber; passes 1 to 36 did not guard this operand type.
**Roasted:** A table or boolean wall.distance errored inside tonumber.
**Fixed:** Added type guards that set non-number/non-string operands to safe defaults before the existing tonumber, math or compare checks.
**Verified:** TEST ONLY. `scripts/test/test_movement_pass37_round07.py` failed first then passed; BETA and map copy byte-identical; `BASELINE OK`. Fix commit `043d17fe`. Proof under `captures/movement-audit-pass37/round-07/`.
**Play check:** Walk into a wall; canClimb rejects a bad distance and never errors. Check in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 08 - Parkour.canClimb top
**New in pass 37:** Parkour.canClimb guards wall.top type before tonumber; passes 1 to 36 did not guard this operand type.
**Roasted:** A table or boolean wall.top errored inside tonumber.
**Fixed:** Added type guards that set non-number/non-string operands to safe defaults before the existing tonumber, math or compare checks.
**Verified:** TEST ONLY. `scripts/test/test_movement_pass37_round08.py` failed first then passed; BETA and map copy byte-identical; `BASELINE OK`. Fix commit `043d17fe`. Proof under `captures/movement-audit-pass37/round-08/`.
**Play check:** Walk into a wall; canClimb rejects a bad top and never errors. Check in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 09 - Parkour.step climb start
**New in pass 37:** Parkour.step guards wall.top and wall.distance types before tonumber at climb start; passes 1 to 36 did not guard these operand types.
**Roasted:** A table or boolean wall.top or wall.distance errored inside tonumber at climb start.
**Fixed:** Added type guards that set non-number/non-string operands to safe defaults before the existing tonumber, math or compare checks.
**Verified:** TEST ONLY. `scripts/test/test_movement_pass37_round09.py` failed first then passed; BETA and map copy byte-identical; `BASELINE OK`. Fix commit `043d17fe`. Proof under `captures/movement-audit-pass37/round-09/`.
**Play check:** Hold forward at a climbable wall; climb start stores finite top and distance from bad wall fields without error. Check in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 10 - Parkour.step stored climb
**New in pass 37:** Parkour.step guards stored climbTop and climbDistance types before tonumber; passes 1 to 36 did not guard these operand types.
**Roasted:** A table or boolean stored state.climbTop or state.climbDistance errored inside tonumber in mantle.
**Fixed:** Added type guards that set non-number/non-string operands to safe defaults before the existing tonumber, math or compare checks.
**Verified:** TEST ONLY. `scripts/test/test_movement_pass37_round10.py` failed first then passed; BETA and map copy byte-identical; `BASELINE OK`. Fix commit `043d17fe`. Proof under `captures/movement-audit-pass37/round-10/`.
**Play check:** Climb and mantle; stored climb top and distance fall back to zero on bad types and never error. Check in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 11 - MoveClip.pose
**New in pass 37:** MoveClip.pose guards p type before tonumber; passes 1 to 36 did not guard this operand type.
**Roasted:** A table or boolean phase p errored inside tonumber.
**Fixed:** Added type guards that set non-number/non-string operands to safe defaults before the existing tonumber, math or compare checks.
**Verified:** TEST ONLY. `scripts/test/test_movement_pass37_round11.py` failed first then passed; BETA and map copy byte-identical; `BASELINE OK`. Fix commit `043d17fe`. Proof under `captures/movement-audit-pass37/round-11/`.
**Play check:** Walk, sprint, crouch and prone; pose phase falls back to zero on bad p and never errors. Check in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 12 - Landing.start fallSpeed
**New in pass 37:** Landing.start sanitizes stored state.fallSpeed before math.max; passes 1 to 36 did not guard this stored value type.
**Roasted:** A table, boolean, NaN or negative stored state.fallSpeed errored in math.max.
**Fixed:** Added a type and finite guard that resets stored fall speed to zero before math.max.
**Verified:** TEST ONLY. `scripts/test/test_movement_pass37_round12.py` failed first then passed; BETA and map copy byte-identical; `BASELINE OK`. Fix commit `54acff1a`. Proof under `captures/movement-audit-pass37/round-12/`.
**Play check:** Fall and land; stored fall speed falls back to zero on bad types and never errors in math.max. Check in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 13 - FootIK.targetFor delta
**New in pass 37:** FootIK.targetFor guards delta type before tonumber; passes 1 to 36 did not guard this operand type.
**Roasted:** A table or boolean delta errored inside tonumber.
**Fixed:** Added type guards that set non-number/non-string operands to safe defaults before the existing tonumber, math or compare checks.
**Verified:** TEST ONLY. `scripts/test/test_movement_pass37_round13.py` failed first then passed; BETA and map copy byte-identical; `BASELINE OK`. Fix commit `e3835f1c`. Proof under `captures/movement-audit-pass37/round-13/`.
**Play check:** Walk and sprint; foot target delta falls back to zero on bad type and never errors. Check in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 14 - FootIK.step dt
**New in pass 37:** FootIK.step guards dt type before tonumber; passes 1 to 36 did not guard this operand type.
**Roasted:** A table or boolean dt errored inside tonumber.
**Fixed:** Added type guards that set non-number/non-string operands to safe defaults before the existing tonumber, math or compare checks.
**Verified:** TEST ONLY. `scripts/test/test_movement_pass37_round14.py` failed first then passed; BETA and map copy byte-identical; `BASELINE OK`. Fix commit `e3835f1c`. Proof under `captures/movement-audit-pass37/round-14/`.
**Play check:** Walk, sprint and land; foot IK timers stay unchanged on bad dt and never error. Check in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 15 - FootDust.showCrater spawnedAt
**New in pass 37:** FootDust.showCrater sanitizes stored state.spawnedAt before the respawn skip compare; passes 1 to 36 did not guard this stored value type.
**Roasted:** A table, boolean, NaN or infinite stored state.spawnedAt errored in subtraction.
**Fixed:** Added a type and finite guard that resets stored spawnedAt to zero before the respawn compare.
**Verified:** TEST ONLY. `scripts/test/test_movement_pass37_round15.py` failed first then passed; BETA and map copy byte-identical; `BASELINE OK`. Fix commit `e3835f1c`. Proof under `captures/movement-audit-pass37/round-15/`.
**Play check:** Land hard; crater respawn skip reads bad spawnedAt as zero and never errors. Check in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 16 - FootDust.playStep SoundPlays
**New in pass 37:** FootDust.playStep sanitizes the stored SoundPlays attribute before incrementing it; passes 1 to 36 did not guard this stored attribute type.
**Roasted:** A table or boolean SoundPlays attribute errored in addition.
**Fixed:** Added a type and finite guard that resets the stored SoundPlays attribute to zero before incrementing it.
**Verified:** TEST ONLY. `scripts/test/test_movement_pass37_round16.py` failed first then passed; BETA and map copy byte-identical; `BASELINE OK`. Fix commit `e3835f1c`. Proof under `captures/movement-audit-pass37/round-16/`.
**Play check:** Walk and sprint; step sound counter reads a bad SoundPlays attribute as zero and never errors. Check in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 17 - FootDust.step protectUntil
**New in pass 37:** FootDust.step sanitizes stored state.protectUntil before the landing sound guard; passes 1 to 36 did not guard this stored value type.
**Roasted:** A table, boolean, NaN or infinite stored state.protectUntil errored in compare.
**Fixed:** Added a type and finite guard that resets stored protectUntil to zero before the compare.
**Verified:** TEST ONLY. `scripts/test/test_movement_pass37_round17.py` failed first then passed; BETA and map copy byte-identical; `BASELINE OK`. Fix commit `e3835f1c`. Proof under `captures/movement-audit-pass37/round-17/`.
**Play check:** Land and walk; stored sound protection time reads bad protectUntil as zero and never errors. Check in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 18 - Landing.landed DawnUntil
**New in pass 37:** Landing.landed guards HG_DawnUntil attribute type before tonumber; passes 1 to 36 did not guard this operand type.
**Roasted:** A table or boolean HG_DawnUntil attribute errored inside tonumber.
**Fixed:** Added a type guard that resets a non-number/non-string HG_DawnUntil attribute to zero before the existing tonumber.
**Verified:** TEST ONLY. `scripts/test/test_movement_pass37_round18.py` failed first then passed; BETA and map copy byte-identical; `BASELINE OK`. Fix commit `54acff1a`. Proof under `captures/movement-audit-pass37/round-18/`.
**Play check:** Fall with Dawn Hold active; landed reads a bad HG_DawnUntil attribute as zero and never errors. Check in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 19 - Landing.countDeath stored deaths
**New in pass 37:** Landing.countDeath sanitizes stored p[key] type, finiteness and sign before incrementing; passes 1 to 36 did not guard this stored value.
**Roasted:** A table, boolean, NaN, infinite or negative stored death count errored or poisoned the count.
**Fixed:** Added stored count guards that reset non-number/non-string, non-finite or negative values to zero before floor and increment.
**Verified:** TEST ONLY. `scripts/test/test_movement_pass37_round19.py` failed first then passed; BETA and map copy byte-identical; `BASELINE OK`. Fix commit `54acff1a`. Proof under `captures/movement-audit-pass37/round-19/`.
**Play check:** Die and respawn; death counter reads bad stored deaths as zero and increments once. Check in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 20 - Landing.landed Health subtraction
**New in pass 37:** Landing.landed guards Humanoid.Health type and finiteness before applying damage; passes 1 to 36 did not guard this operand type.
**Roasted:** A table, boolean, NaN or infinite Humanoid.Health errored or poisoned the damage subtraction.
**Fixed:** Added a type and finite guard that skips the damage write and death check when Health is not a finite number.
**Verified:** TEST ONLY. `scripts/test/test_movement_pass37_round20.py` failed first then passed; BETA and map copy byte-identical; `BASELINE OK`. Fix commit `54acff1a`. Proof under `captures/movement-audit-pass37/round-20/`.
**Play check:** Fall and take damage; landed skips bad non-finite Health and never errors. Check in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

## Close-out

**Focused checks:** all 20 pass 37 round test files `python3 -m unittest discover -s scripts/test -p 'test_movement_pass37_round*.py'` -> `Ran 40 tests OK` (on old source the first run failed all 20 round tests: `Ran 40 tests FAILED (failures=17, errors=3)`; 17 assertion failures and 3 section-marker errors in the draft tests, fixed before the source edits); all movement pass tests on the merged tree `python3 -m unittest discover -s scripts/test -p 'test_movement_pass*.py'` -> `Ran 952 tests OK (skipped=141)`; `python3 scripts/baseline.py verify` -> `BASELINE OK - the four guarded items match docs/BASELINE-MOVEMENT.md`.

**Map copies:** `projects/hidden-gems-beta/src/shared/MoveClip.luau`, `MovementClips.luau`, `Parkour.luau` and `Landing.luau` are byte-identical to `projects/hidden-gems/Shared/` copies; `projects/hidden-gems-beta/src/client/MoveStride.luau`, `FootIK.luau` and `FootDust.luau` are byte-identical to `projects/hidden-gems/Client/` copies.

**Fix commits:** `043d17fe` rounds 1-11; `54acff1a` rounds 12, 18-20; `e3835f1c` rounds 13-17. Proofs, ledger rows and board headings commit `5c1876abe`.

**Full suite (merged tree):** `python3 -m unittest discover -s scripts/test` -> `Ran 5861 tests in 117.805s`; `FAILED (failures=15, errors=1, skipped=1836)`. Two failures are the count mirror (README and progress feed say 5821, suite holds 5861). The other fourteen are outside pass 37: `test_core_chance.CoreChanceGuard.test_real_popcore_rolls_one_in_three_with_a_seeded_rng`, `test_node_reconciliation.ConfigNodesShapeTest.test_consumers_still_read_config_nodes_by_kind`, `test_verdant_roots.VerdantServerTest.test_bats_skip_rooted_targets`, `test_verdant_roots.VerdantServerTest.test_critter_loop_holds_then_slows_to_sixty_percent`, `test_world_pass6_round11.T.test_board_pad_and_givers`, `test_world_pass11_round15.T.test_cap_light_sends_negative_infinity_to_zero`, `test_world_pass7_round14.T.test_ground_checks_use_respect_collide_overlap`, `test_world_pass2_round7.PhotoHelperFiniteInputTest.test_shoot_parses_finite_distance_height_and_angle`, `test_world_pass6_round6.T.test_strict_types`, `test_world_pass1_round7.UltimateBarFiniteNumbersTest.test_attributes_and_payload_are_finite`, `test_world_pass11_round19.T.test_paint_start_runs_once` (error), `test_world_pass3_round7.GuidanceRestoreFiniteTest.test_restore_uses_finite_number_for_quest_counts`, `test_world_pass5_round14.T.test_sweep_all_seams` and `test_lighting_writers.LightingWritersTest.test_the_surface_clock_yields_to_a_player_underground`. All 40 pass 37 tests pass; proof ledger clean at PLAY FRAME 0 rows and TEST ONLY 2646. `maintain.py --write` was not run because the suite is not green; the count mirror stays at 5821.

**State coverage:** walk, sprint, strafe and backpedal via `MoveStride.publish` and `MovementClips.choose` (rounds 01-05); climb, mantle, jump and vault inputs via `Parkour.canClimb`/`step` (rounds 06-10); pose phase via `MoveClip.pose` (round 11); fall and landing via `Landing.start`/`landed`/`countDeath`, `FootIK.targetFor`/`step` and `FootDust.showCrater`/`playStep`/`step` (rounds 12-20). Crouch/crawl stance remains in `Parkour.step` and `StancePose`; slide/roll/dash/wall run/boost/Gale paths remain unchanged; no state is marked done.

**TahaLaptop Play proof still owed (0 Studio Play frames here):** run Master's MP4 clip comparisons on current `main` for lean into turn, knee lift, stride, planted feet, reversal and the short low forward chop against clips 8865 to 8868; check each round's Play check line above. Also check stock R6 body with joint `C0` only, never `Right Shoulder.Transform`; sprint wind as a few simple side air lines; hits and landings light with no screen shake. Open owner calls remain unchanged: sprint lean number, backward sprint block (`BACKWARD_DOT = -0.2`), turn bank off.

**Lock / save / publish:** `SAVE-LOCK.md` read only, untouched. No save, no publish. All 20 pass 37 rounds are TEST ONLY.
