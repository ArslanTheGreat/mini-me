# Movement audit pass 38 (repo side, R6, TEST ONLY)

Pass 37 was already closed on `main` before this cycle started (doc `docs/MOVEMENT-AUDIT-PASS37.md`, tests `test_movement_pass37_round01.py` to `round20.py`). This cycle pulled newest `main` at `027715437`, confirmed pass 38 was free, claimed pass 38 and did not overwrite passes 1 to 37. Pass 38 adds **20 fresh rounds, rounds 1 to 20**, each with a test that failed first on old source, a real fix, a passing focused test, proof under `captures/movement-audit-pass38/round-NN/`, a `TEST ONLY` ledger row, a Central-time `FROM: BUCK` claim-holds heading on `BOARD-BUFFY.md`, and a push to `main`.

**Scope:** walk, sprint (Shift), jump, crouch/crawl, slide, roll, vault, dash, wall run (J dash, L boost), backward and strafing, boost/Gale. Stock R6 body, joint `C0` only, never `Right Shoulder.Transform`, no R15. Sprint wind stays simple side air lines; landings stay light with no screen shake. All 20 rounds stay **TEST ONLY**, **0 Studio Play frames**; real Studio Play proof on TahaLaptop against Master's MP4 clips 8865 to 8868 is owed for every round. No save, no publish; `SAVE-LOCK.md` read only and not edited; Boofy's 13 read-only files, map/pickaxe/HUD/lighting files and locked baseline lines untouched. Open owner calls unchanged: sprint lean number, backward sprint block (`BACKWARD_DOT = -0.2`), turn bank off.

**Freshness:** pass 33 guarded `MovePose` easing/stride helpers, `Parkour.step` direction/input, `Landing`, `FootDust`, `MoveStride`, `SprintWind` and `GaleWind`; pass 34 guarded stored speed, phase overflow, stamina clamps, stance hip height, non-table input/state and foot IK rig/filter; pass 35 guarded `MovePose` remaining operand types, `Parkour.wallNormal`/`canVault`/`step` dt/fall/cooldown/t/uses/energy and `MoveClip.sideAngle`/`phaseStep`; pass 36 guarded non-Instance character/part guards in `SprintStamina`, `Parkour`, `PlayerMoves`, `FootDust`, `FootIK`, `StancePoseRunner`, `MoveStride`, `MoveFeel`, `SprintWind` and `Locomotion`; pass 37 guarded `MoveStride.publish`, `MovementClips.choose`, `Parkour.canClimb`/`step` climb, `MoveClip.pose`, `Landing`, `FootIK` and `FootDust` operand/stored types. Pass 38 guards fresh operand and stored-value types not covered by those: `MovePose.roundProof` scale; `FootDust.canStep` speed, `showCrater` position/normal/table foot fields and `stopStepSounds` stored token; `FootIK.targetFor` foot X/Y/Z fields; `Parkour.step` vault start obstacle height; `SprintWind.setGaleRate` Count attribute and Lifetime Min/Max, `startBurst` Count attribute and `evaluate` gale/burst attributes; `PlayerMoves.writeStamina` stored value, `JumpRequest` galeUntil, `writeParkour` stanceHeight/speed/stamina/climbTop/vaultHeight and vault start plan/obstacle fields. Previous passes guarded non-finite values after `tonumber`; these rounds guard non-number/non-string operand types before it. All changes are type prefixes or stored-value sanitizers that preserve `BASELINE OK`. One own-lane pin updated: `scripts/test/test_movement_pass26_round10.py` for the new Lifetime guard line.

## Round table

| round | owner area | what round does new | fix commit | proof |
| --- | --- | --- | --- | --- |
| 01 | `MovePose.roundProof scale` | MovePose.roundProof guards scale type before tonumber | `79890cf2` | TEST ONLY |
| 02 | `FootDust.canStep speed` | FootDust.canStep guards speed type before tonumber | `79890cf2` | TEST ONLY |
| 03 | `FootDust.showCrater position and normal` | FootDust.showCrater guards position and normal component types before the finite checks | `79890cf2` | TEST ONLY |
| 04 | `FootDust.showCrater foot fields` | FootDust.showCrater guards table foot X, Y and Z field types before tonumber | `79890cf2` | TEST ONLY |
| 05 | `SprintWind.setGaleRate Count` | SprintWind.setGaleRate guards Count attribute type before tonumber | `671ca50d` | TEST ONLY |
| 06 | `SprintWind.startBurst Count` | SprintWind.startBurst guards Count attribute type before tonumber | `671ca50d` | TEST ONLY |
| 07 | `SprintWind.setGaleRate lifetime` | SprintWind.setGaleRate guards Lifetime Min and Max field types before tonumber | `671ca50d` | TEST ONLY |
| 08 | `SprintWind.evaluate gale attributes` | SprintWind.evaluate guards HG_GaleUntil and HG_GaleVisualUntil attribute types before tonumber | `671ca50d` | TEST ONLY |
| 09 | `SprintWind.evaluate burst attribute` | SprintWind.evaluate guards HG_SprintBurst attribute type before tonumber | `671ca50d` | TEST ONLY |
| 10 | `PlayerMoves.writeStamina value` | PlayerMoves.writeStamina guards stored stamina.value type before tonumber | `b8813f54` | TEST ONLY |
| 11 | `PlayerMoves JumpRequest galeUntil` | PlayerMoves JumpRequest guards HG_GaleUntil attribute type before tonumber | `b8813f54` | TEST ONLY |
| 12 | `PlayerMoves.writeParkour stanceHeight` | PlayerMoves.writeParkour guards plan.stanceHeight type before tonumber | `b8813f54` | TEST ONLY |
| 13 | `PlayerMoves.writeParkour speed` | PlayerMoves.writeParkour guards plan.speed type before tonumber | `b8813f54` | TEST ONLY |
| 14 | `PlayerMoves.writeParkour stamina` | PlayerMoves.writeParkour guards plan.stamina type before tonumber | `b8813f54` | TEST ONLY |
| 15 | `PlayerMoves.writeParkour climbTop` | PlayerMoves.writeParkour guards plan.climbTop type before tonumber | `b8813f54` | TEST ONLY |
| 16 | `PlayerMoves.writeParkour vaultHeight` | PlayerMoves.writeParkour guards plan.vaultHeight type before tonumber | `b8813f54` | TEST ONLY |
| 17 | `Parkour.step vault height` | Parkour.step guards input.obstacle.height type before tonumber at vault start | `79890cf2` | TEST ONLY |
| 18 | `PlayerMoves vault start fields` | PlayerMoves.stepSprint guards plan.vaultHeight, obs.height and plan.speed types before tonumber at vault start | `b8813f54` | TEST ONLY |
| 19 | `FootIK.targetFor foot fields` | FootIK.targetFor guards foot X, Y and Z field types before tonumber | `79890cf2` | TEST ONLY |
| 20 | `FootDust.stopStepSounds token` | FootDust.stopStepSounds guards stored state.soundToken type before tonumber | `79890cf2` | TEST ONLY |

## Round details

### Round 01 - MovePose.roundProof scale
**New in pass 38:** MovePose.roundProof guards scale type before tonumber; passes 1 to 37 did not guard this operand or stored value.
**Roasted:** A table or boolean scale errored inside tonumber or poisoned the factor.
**Fixed:** Added a type guard that sets non-number/non-string scale to 10 before tonumber, finite and positive checks.
**Verified:** TEST ONLY. `scripts/test/test_movement_pass38_round01.py` failed first then passed; BETA and map copy byte-identical; `BASELINE OK`. Fix commit `79890cf2`. Proof under `captures/movement-audit-pass38/round-01/`.
**Play check:** Walk and sprint; stride proof round factor stays 10 on bad scale and never errors. Check in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 02 - FootDust.canStep speed
**New in pass 38:** FootDust.canStep guards speed type before tonumber; passes 1 to 37 did not guard this operand or stored value.
**Roasted:** A table or boolean speed errored inside tonumber.
**Fixed:** Added a type guard that sets non-number/non-string speed to 0 before tonumber and finite checks.
**Verified:** TEST ONLY. `scripts/test/test_movement_pass38_round02.py` failed first then passed; BETA and map copy byte-identical; `BASELINE OK`. Fix commit `79890cf2`. Proof under `captures/movement-audit-pass38/round-02/`.
**Play check:** Walk and sprint; step gate reads bad speed as zero and never errors. Check in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 03 - FootDust.showCrater position and normal
**New in pass 38:** FootDust.showCrater guards position and normal component types before the finite checks; passes 1 to 37 did not guard this operand or stored value.
**Roasted:** A table or boolean position or normal component errored in math.abs.
**Fixed:** Added type guards that set non-number px, py, pz, nx, ny and nz components to 0 before math.abs.
**Verified:** TEST ONLY. `scripts/test/test_movement_pass38_round03.py` failed first then passed; BETA and map copy byte-identical; `BASELINE OK`. Fix commit `79890cf2`. Proof under `captures/movement-audit-pass38/round-03/`.
**Play check:** Fall and land hard; crater uses safe zero position and normal on bad types and never errors. Check in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 04 - FootDust.showCrater foot fields
**New in pass 38:** FootDust.showCrater guards table foot X, Y and Z field types before tonumber; passes 1 to 37 did not guard this operand or stored value.
**Roasted:** A table or boolean X, Y or Z field on a table foot errored inside tonumber.
**Fixed:** Added a table foot field guard that sets non-number/non-string X, Y and Z to 0 before tonumber.
**Verified:** TEST ONLY. `scripts/test/test_movement_pass38_round04.py` failed first then passed; BETA and map copy byte-identical; `BASELINE OK`. Fix commit `79890cf2`. Proof under `captures/movement-audit-pass38/round-04/`.
**Play check:** Fall and land hard; crater foot offset reads bad table fields as zero and never errors. Check in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 05 - SprintWind.setGaleRate Count
**New in pass 38:** SprintWind.setGaleRate guards Count attribute type before tonumber; passes 1 to 37 did not guard this operand or stored value.
**Roasted:** A table or boolean Count attribute errored inside tonumber.
**Fixed:** Added a guard that resets a non-number/non-string Count attribute to 0 before tonumber.
**Verified:** TEST ONLY. `scripts/test/test_movement_pass38_round05.py` failed first then passed; BETA and map copy byte-identical; `BASELINE OK`. Fix commit `671ca50d`. Proof under `captures/movement-audit-pass38/round-05/`.
**Play check:** Sprint and Gale boost; gale wind rate reads a bad Count attribute as zero and never errors. Check in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 06 - SprintWind.startBurst Count
**New in pass 38:** SprintWind.startBurst guards Count attribute type before tonumber; passes 1 to 37 did not guard this operand or stored value.
**Roasted:** A table or boolean Count attribute errored inside tonumber.
**Fixed:** Added a guard that resets a non-number/non-string Count attribute to 0 before tonumber.
**Verified:** TEST ONLY. `scripts/test/test_movement_pass38_round06.py` failed first then passed; BETA and map copy byte-identical; `BASELINE OK`. Fix commit `671ca50d`. Proof under `captures/movement-audit-pass38/round-06/`.
**Play check:** Sprint burst and Gale; burst wind start reads a bad Count attribute as zero and never errors. Check in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 07 - SprintWind.setGaleRate lifetime
**New in pass 38:** SprintWind.setGaleRate guards Lifetime Min and Max field types before tonumber; passes 1 to 37 did not guard this operand or stored value.
**Roasted:** A table or boolean Lifetime Min or Max field errored inside tonumber.
**Fixed:** Added raw field guards that set non-number/non-string Min and Max to 0 before tonumber.
**Verified:** TEST ONLY. `scripts/test/test_movement_pass38_round07.py` failed first then passed; BETA and map copy byte-identical; `BASELINE OK`. Fix commit `671ca50d`. Proof under `captures/movement-audit-pass38/round-07/`.
**Play check:** Sprint and Gale boost; gale wind lifetime uses zero on bad Min or Max and never errors. Check in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 08 - SprintWind.evaluate gale attributes
**New in pass 38:** SprintWind.evaluate guards HG_GaleUntil and HG_GaleVisualUntil attribute types before tonumber; passes 1 to 37 did not guard this operand or stored value.
**Roasted:** A table or boolean HG_GaleUntil or HG_GaleVisualUntil attribute errored inside tonumber.
**Fixed:** Added guards that reset non-number/non-string gale attributes to 0 before tonumber.
**Verified:** TEST ONLY. `scripts/test/test_movement_pass38_round08.py` failed first then passed; BETA and map copy byte-identical; `BASELINE OK`. Fix commit `671ca50d`. Proof under `captures/movement-audit-pass38/round-08/`.
**Play check:** Sprint and Gale boost; wind evaluate reads bad gale timers as zero and never errors. Check in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 09 - SprintWind.evaluate burst attribute
**New in pass 38:** SprintWind.evaluate guards HG_SprintBurst attribute type before tonumber; passes 1 to 37 did not guard this operand or stored value.
**Roasted:** A table or boolean HG_SprintBurst attribute errored inside tonumber.
**Fixed:** Added a guard that resets a non-number/non-string HG_SprintBurst attribute to 0 before tonumber.
**Verified:** TEST ONLY. `scripts/test/test_movement_pass38_round09.py` failed first then passed; BETA and map copy byte-identical; `BASELINE OK`. Fix commit `671ca50d`. Proof under `captures/movement-audit-pass38/round-09/`.
**Play check:** Sprint burst; wind evaluate reads a bad burst attribute as zero and never errors. Check in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 10 - PlayerMoves.writeStamina value
**New in pass 38:** PlayerMoves.writeStamina guards stored stamina.value type before tonumber; passes 1 to 37 did not guard this operand or stored value.
**Roasted:** A table or boolean stamina.value errored inside tonumber.
**Fixed:** Added a stored table value guard that sets non-number/non-string stamina.value to 0 before tonumber.
**Verified:** TEST ONLY. `scripts/test/test_movement_pass38_round10.py` failed first then passed; BETA and map copy byte-identical; `BASELINE OK`. Fix commit `b8813f54`. Proof under `captures/movement-audit-pass38/round-10/`.
**Play check:** Sprint and Gale boost; stamina write reads a bad stored value as zero and never errors. Check in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 11 - PlayerMoves JumpRequest galeUntil
**New in pass 38:** PlayerMoves JumpRequest guards HG_GaleUntil attribute type before tonumber; passes 1 to 37 did not guard this operand or stored value.
**Roasted:** A table or boolean HG_GaleUntil attribute errored inside tonumber.
**Fixed:** Added a guard that resets a non-number/non-string HG_GaleUntil attribute to 0 before tonumber.
**Verified:** TEST ONLY. `scripts/test/test_movement_pass38_round11.py` failed first then passed; BETA and map copy byte-identical; `BASELINE OK`. Fix commit `b8813f54`. Proof under `captures/movement-audit-pass38/round-11/`.
**Play check:** Jump and Gale boost; jump request reads a bad gale timer as expired and never errors. Check in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 12 - PlayerMoves.writeParkour stanceHeight
**New in pass 38:** PlayerMoves.writeParkour guards plan.stanceHeight type before tonumber; passes 1 to 37 did not guard this operand or stored value.
**Roasted:** A table or boolean plan.stanceHeight errored inside tonumber.
**Fixed:** Added a guard that sets non-number/non-string plan.stanceHeight to 0 before tonumber.
**Verified:** TEST ONLY. `scripts/test/test_movement_pass38_round12.py` failed first then passed; BETA and map copy byte-identical; `BASELINE OK`. Fix commit `b8813f54`. Proof under `captures/movement-audit-pass38/round-12/`.
**Play check:** Crouch, crawl and slide; parkour write reads bad stance height as zero and never errors. Check in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 13 - PlayerMoves.writeParkour speed
**New in pass 38:** PlayerMoves.writeParkour guards plan.speed type before tonumber; passes 1 to 37 did not guard this operand or stored value.
**Roasted:** A table or boolean plan.speed errored inside tonumber.
**Fixed:** Added a guard that sets non-number/non-string plan.speed to 0 before tonumber.
**Verified:** TEST ONLY. `scripts/test/test_movement_pass38_round13.py` failed first then passed; BETA and map copy byte-identical; `BASELINE OK`. Fix commit `b8813f54`. Proof under `captures/movement-audit-pass38/round-13/`.
**Play check:** Walk, sprint and dash; parkour write reads bad plan speed as zero and never errors. Check in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 14 - PlayerMoves.writeParkour stamina
**New in pass 38:** PlayerMoves.writeParkour guards plan.stamina type before tonumber; passes 1 to 37 did not guard this operand or stored value.
**Roasted:** A table or boolean plan.stamina errored inside tonumber.
**Fixed:** Added a guard that sets non-number/non-string plan.stamina to 0 before tonumber.
**Verified:** TEST ONLY. `scripts/test/test_movement_pass38_round14.py` failed first then passed; BETA and map copy byte-identical; `BASELINE OK`. Fix commit `b8813f54`. Proof under `captures/movement-audit-pass38/round-14/`.
**Play check:** Sprint, roll and dash; parkour write reads bad plan stamina as zero and never errors. Check in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 15 - PlayerMoves.writeParkour climbTop
**New in pass 38:** PlayerMoves.writeParkour guards plan.climbTop type before tonumber; passes 1 to 37 did not guard this operand or stored value.
**Roasted:** A table or boolean plan.climbTop errored inside tonumber.
**Fixed:** Added a guard that sets non-number/non-string plan.climbTop to 0 before tonumber.
**Verified:** TEST ONLY. `scripts/test/test_movement_pass38_round15.py` failed first then passed; BETA and map copy byte-identical; `BASELINE OK`. Fix commit `b8813f54`. Proof under `captures/movement-audit-pass38/round-15/`.
**Play check:** Climb and mantle; parkour write reads bad climb top as zero and never errors. Check in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 16 - PlayerMoves.writeParkour vaultHeight
**New in pass 38:** PlayerMoves.writeParkour guards plan.vaultHeight type before tonumber; passes 1 to 37 did not guard this operand or stored value.
**Roasted:** A table or boolean plan.vaultHeight errored inside tonumber.
**Fixed:** Added a guard that sets non-number/non-string plan.vaultHeight to 0 before tonumber.
**Verified:** TEST ONLY. `scripts/test/test_movement_pass38_round16.py` failed first then passed; BETA and map copy byte-identical; `BASELINE OK`. Fix commit `b8813f54`. Proof under `captures/movement-audit-pass38/round-16/`.
**Play check:** Vault; parkour write reads a bad vault height as zero and never errors. Check in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 17 - Parkour.step vault height
**New in pass 38:** Parkour.step guards input.obstacle.height type before tonumber at vault start; passes 1 to 37 did not guard this operand or stored value.
**Roasted:** A table or boolean input.obstacle.height errored inside tonumber at vault start.
**Fixed:** Added a guard that sets non-number/non-string input.obstacle.height to nil before tonumber.
**Verified:** TEST ONLY. `scripts/test/test_movement_pass38_round17.py` failed first then passed; BETA and map copy byte-identical; `BASELINE OK`. Fix commit `79890cf2`. Proof under `captures/movement-audit-pass38/round-17/`.
**Play check:** Vault; step reads a bad obstacle height as default rise and never errors. Check in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 18 - PlayerMoves vault start fields
**New in pass 38:** PlayerMoves.stepSprint guards plan.vaultHeight, obs.height and plan.speed types before tonumber at vault start; passes 1 to 37 did not guard this operand or stored value.
**Roasted:** A table or boolean plan.vaultHeight, obs.height or plan.speed errored inside tonumber at vault start.
**Fixed:** Added a guard that sets non-number/non-string plan and obstacle fields to nil before tonumber.
**Verified:** TEST ONLY. `scripts/test/test_movement_pass38_round18.py` failed first then passed; BETA and map copy byte-identical; `BASELINE OK`. Fix commit `b8813f54`. Proof under `captures/movement-audit-pass38/round-18/`.
**Play check:** Vault; vault start reads bad plan and obstacle fields safely and never errors. Check in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 19 - FootIK.targetFor foot fields
**New in pass 38:** FootIK.targetFor guards foot X, Y and Z field types before tonumber; passes 1 to 37 did not guard this operand or stored value.
**Roasted:** A table or boolean X, Y or Z field on a table foot errored inside tonumber.
**Fixed:** Added table foot field guards that set non-number/non-string X, Y and Z to 0 before tonumber.
**Verified:** TEST ONLY. `scripts/test/test_movement_pass38_round19.py` failed first then passed; BETA and map copy byte-identical; `BASELINE OK`. Fix commit `79890cf2`. Proof under `captures/movement-audit-pass38/round-19/`.
**Play check:** Walk, sprint and strafe; foot IK target reads bad table foot fields as zero and never errors. Check in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 20 - FootDust.stopStepSounds token
**New in pass 38:** FootDust.stopStepSounds guards stored state.soundToken type before tonumber; passes 1 to 37 did not guard this operand or stored value.
**Roasted:** A table or boolean stored state.soundToken errored inside tonumber.
**Fixed:** Added a stored value guard that sets non-number/non-string state.soundToken to 0 before tonumber and increment.
**Verified:** TEST ONLY. `scripts/test/test_movement_pass38_round20.py` failed first then passed; BETA and map copy byte-identical; `BASELINE OK`. Fix commit `79890cf2`. Proof under `captures/movement-audit-pass38/round-20/`.
**Play check:** Walk, sprint and land; step sound stop reads bad stored token as zero and increments once. Check in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

## Close-out

**Focused checks:** all 20 pass 38 round test files `python3 -m unittest discover -s scripts/test -p 'test_movement_pass38_round*.py'` -> `Ran 40 tests OK` (on old source the first run failed all 20 round tests: `Ran 40 tests FAILED (failures=20)`); pass 26 round 10 pin `Ran 2 tests OK`; all movement pass tests on the merged tree `python3 -m unittest discover -s scripts/test -p 'test_movement_pass*.py'` -> `Ran 992 tests OK (skipped=141)`; `python3 scripts/baseline.py verify` -> `BASELINE OK - the four guarded items match docs/BASELINE-MOVEMENT.md`.

**Map copies:** `projects/hidden-gems-beta/src/shared/MovePose.luau` and `Parkour.luau` are byte-identical to `projects/hidden-gems/Shared/` copies; `projects/hidden-gems-beta/src/client/FootDust.luau`, `FootIK.luau`, `SprintWind.luau` and `PlayerMoves.luau` are byte-identical to `projects/hidden-gems/Client/` copies.

**Fix commits:** `79890cf2` rounds 1-4, 17, 19-20; `671ca50d` rounds 5-9; `b8813f54` rounds 10-16, 18. Proofs, ledger rows and board headings commit `bcac1c08`; merge with `origin/main` (`8465b947c`, including map pass 26, NPC pass 15, pickaxe pass 40 and board/queue refresh) `781b9a75e`.

**Full suite (on base `027715437` plus pass 38 before the final origin/main merge):** `python3 -m unittest discover -s scripts/test` -> `Ran 5962 tests in 120.825s`; `FAILED (failures=7, skipped=1836)`. Two failures are the count mirror (README and progress feed say 5843, suite holds 5962). The other five are outside pass 38: `test_npc_pass13_round16.NpcPass13Round16.test_well_control_class`, `test_verdant_roots.VerdantServerTest.test_critter_loop_holds_then_slows_to_sixty_percent`, `test_world_pass3_round7.GuidanceRestoreFiniteTest.test_restore_uses_finite_number_for_quest_counts`, `test_world_pass5_round14.T.test_sweep_all_seams` and `test_world_pass6_round6.T.test_strict_types`. All 40 pass 38 tests pass; proof ledger clean at PLAY FRAME 0 rows, PC ONLY 4 and TEST ONLY 2866 on the merged tree; queue OK. `maintain.py --write` was not run because the suite is not green; the count mirror stays at 5843. The final merge with origin/main adds map pass 26, NPC pass 15 close, pickaxe pass 40 close and board refresh; after it the focused pass 38 tests (40 OK), pass 26 pin (2 OK), movement pass suite (992 OK, skipped 141), `BASELINE OK`, proof ledger (PLAY FRAME 0, TEST ONLY 2866) and queue OK were rechecked, but the full suite was not rerun on that last merged tree. A second origin/main merge (`38e7d9d15`, world pass 13, pickaxe pass 42 round 1, NPC pass 16 round 1 and board refresh) at `1742a9aff` kept the checks green: focused pass 38 40 OK, pass 26 pin 2 OK, `BASELINE OK`, ledger PLAY FRAME 0 / TEST ONLY 2866, queue OK; full suite not rerun.

**State coverage:** walk, sprint, strafe and backpedal via `MovePose.roundProof`, `FootDust.canStep` and `FootIK.targetFor` (rounds 01-02, 19); jump and vault via `Parkour.step` vault start and `PlayerMoves` vault start fields (rounds 17-18); crouch/crawl and slide via `PlayerMoves.writeParkour` stanceHeight and speed (rounds 12-13); vault and parkour writes via `writeParkour` stamina, climbTop and vaultHeight (rounds 14-16); sprint burst and Gale via `SprintWind` Count, lifetime, gale and burst guards and `PlayerMoves` gale/stamina guards (rounds 05-11); fall and landing dust via `FootDust.showCrater` position/normal/foot fields and `stopStepSounds` token (rounds 03-04, 20). Slide, roll, dash, wall run, backward and strafing paths remain unchanged; no state is marked done.

**TahaLaptop Play proof still owed (0 Studio Play frames here):** run Master's MP4 clip comparisons on current `main` for lean into turn, knee lift, stride, planted feet, reversal and the short low forward chop against clips 8865 to 8868; check each round's Play check line above. Also check stock R6 body with joint `C0` only, never `Right Shoulder.Transform`; sprint wind as a few simple side air lines; hits and landings light with no screen shake. Open owner calls remain unchanged: sprint lean number, backward sprint block (`BACKWARD_DOT = -0.2`), turn bank off.

**Lock / save / publish:** `SAVE-LOCK.md` read only, untouched. No save, no publish. All 20 pass 38 rounds are TEST ONLY.
