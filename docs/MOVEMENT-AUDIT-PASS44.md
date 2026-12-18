# Movement audit pass 44 (repo side, R6, TEST ONLY)

Pass 39 was already closed on `main` (`24aa4952f`, doc `docs/MOVEMENT-AUDIT-PASS39.md`), so this cycle claimed pass 40 round 1 (`ae55dba56`, `133a9796c` on main) and did not overwrite passes 1 to 39. While rounds 2 to 20 ran, another movement lane closed pass 41 (`1c2af920c`, `docs/MOVEMENT-AUDIT-PASS41.md`), another movement lane closed pass 42 (`3f0e1140`, `44d0bb5d`, `a14aec22`, `104ef987d`, `docs/MOVEMENT-AUDIT-PASS42.md`), and a further movement lane claimed pass 43 (`b2d53f189` heading). At push time the highest pass before a free slot was 42 and 43 was claimed, so this cycle renumbered its 20 rounds cleanly to pass 44, keeping passes 41, 42, 43 and all other lanes untouched. This pass adds **20 fresh rounds, rounds 1 to 20**, each with a test that failed first on old source, a real fix, a passing focused test, proof under `captures/movement-audit-pass44/round-NN/`, a `TEST ONLY` ledger row, a `FROM: BUCK` claim-holds heading on `BOARD-BUFFY.md`, and a push to `main`.

**Scope:** walk, sprint, jump, crouch, prone, slide, roll, vault, climb, dash, wall run, boost and strafe, judged against Master's MP4 clips 8865 to 8868 (lean into turn, knee lift, stride, planted feet, reversal). All 20 rounds stay **TEST ONLY**, **0 Studio Play frames**; real Studio Play proof on TahaLaptop is owed for every round. No save, no publish; `SAVE-LOCK.md` read only; Boofy read-only files, pickaxe, NPC, world, map and lighting files, gait R3 (`7aef911e`, `8231eeb9`), the sprint lean owner call, `BACKWARD_DOT = -0.2`, cadence noise, locked baseline lines, `MovePoseRunner` 735 lines and pins 193/194 and 535/536, parked chibis and mine files untouched.

**Freshness:** passes 1 to 39 guarded numeric ranges, finite checks, table shapes, non-Instance arguments, BasePart rig parts, phase/separation/cadence/speed operands, clip pose types, `MovePose` ease operands, `MoveClip` heading and settle time, `Parkour` move/boost/vault/sprint, `MoveFeel` clear/shoulders, `FootDust` air flag/root height, `FootIK` filter/rig positions, `MoveStride` stance read, `SprintWind` root direction, `Locomotion` report values and `PlayerMoves` write guards. None of those are repeated. Pass 44 adds new guards: numeric-string stored yaw and infinite dt in `MovePose`; non-string pose and stride names in `MoveClip`; non-boolean jump and dash in `Parkour.step`; non-finite sign and non-Instance stored character in `MoveFeel`; non-finite `crossed` operands and non-string `footAt` side in `FootDust`; non-table leg and non-string `leg.name` in `FootIK.step`; non-Vector3 direction and non-Motor6D joint in `MoveStride`; non-string point and non-table ring in `SprintWind`; non-Instance `watch` character and non-string `_play` name in `Locomotion`; non-table stamina and non-Instance `setJumps` character in `PlayerMoves`. No stale pin in the movement lane broke; the movement pass suite is green.

## Round table

| round | owner area | what round does new | fix commit | proof |
| --- | --- | --- | --- | --- |
| 1 | `MovePose.step` | MovePose.step accepts a numeric-string stored state.yaw instead of resetting it to 0. | `ae55dba56` | TEST ONLY |
| 2 | `MovePose.alpha` | MovePose.alpha rejects an infinite dt instead of returning full alpha. | `e0c6338a5` | TEST ONLY |
| 3 | `MoveClip.strideFor` | MoveClip.strideFor falls back to walk for a non-string name instead of indexing tables with it. | `e0c6338a5` | TEST ONLY |
| 4 | `MoveClip.pose` | MoveClip.pose normalizes a non-string name to walk before the upgrade pose lookup. | `e0c6338a5` | TEST ONLY |
| 5 | `Parkour.step` | Parkour.step resets a non-boolean input.jump to false so a truthy string cannot trigger a jump. | `e0c6338a5` | TEST ONLY |
| 6 | `Parkour.step` | Parkour.step resets a non-boolean input.dash to false so a truthy string cannot start a dash. | `e0c6338a5` | TEST ONLY |
| 7 | `MoveFeel.clipPitch` | MoveFeel.clipPitch sanitizes a non-number or non-finite sign to 0. | `e0c6338a5` | TEST ONLY |
| 8 | `MoveFeel.forgetCharacter` | MoveFeel.forgetCharacter clears arm attributes only when the stored character is an Instance. | `e0c6338a5` | TEST ONLY |
| 9 | `FootDust.crossed` | FootDust.crossed returns false for non-number or non-finite operands. | `e0c6338a5` | TEST ONLY |
| 10 | `FootDust.footAt` | FootDust.footAt ignores a non-string side before building the leg name. | `e0c6338a5` | TEST ONLY |
| 11 | `FootIK.step` | FootIK.step refuses a nil or non-table leg before leg.name. | `e0c6338a5` | TEST ONLY |
| 12 | `FootIK.step` | FootIK.step refuses a non-string leg.name before concatenating the state key. | `e0c6338a5` | TEST ONLY |
| 13 | `MoveStride.aimRotation` | MoveStride.aimRotation returns identity for a non-Vector3 or non-finite direction. | `e0c6338a5` | TEST ONLY |
| 14 | `MoveStride.legAnchor` | MoveStride.legAnchor returns zero for a non-Instance or non-Motor6D joint. | `e0c6338a5` | TEST ONLY |
| 15 | `SprintWind.isSidePoint` | SprintWind.isSidePoint returns false for a non-string point. | `e0c6338a5` | TEST ONLY |
| 16 | `SprintWind.pointOffset` | SprintWind.pointOffset returns zero for a non-table ring. | `e0c6338a5` | TEST ONLY |
| 17 | `Locomotion.watch` | Locomotion.watch refuses a non-Instance character before WaitForChild. | `e0c6338a5` | TEST ONLY |
| 18 | `Locomotion._play` | Locomotion._play normalizes a non-string name to idle before publishing. | `e0c6338a5` | TEST ONLY |
| 19 | `PlayerMoves.writeStamina` | PlayerMoves.writeStamina replaces a non-table stamina state before indexing it. | `e0c6338a5` | TEST ONLY |
| 20 | `PlayerMoves.setJumps` | PlayerMoves.setJumps ignores a non-Instance character before SetAttribute. | `e0c6338a5` | TEST ONLY |

## Round details

### Round 01 - MovePose.step

**New in pass 44:** MovePose.step accepts a numeric-string stored state.yaw instead of resetting it to 0. Not covered by passes 1 to 39.

**Roasted:** MovePose.step accepts a numeric-string stored state.yaw instead of resetting it to 0.

**Fixed:** MovePose.step accepts a numeric-string stored state.yaw instead of resetting it to 0.

**Verified:** TEST ONLY. Test `scripts/test/test_movement_pass44_round01.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `ae55dba56`. Proof under `captures/movement-audit-pass44/round-01/`.

**Play check:** check lean into turn, knee lift, stride, planted feet and reversal in clips 8865 to 8868.

**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 02 - MovePose.alpha

**New in pass 44:** MovePose.alpha rejects an infinite dt instead of returning full alpha. Not covered by passes 1 to 39.

**Roasted:** MovePose.alpha rejects an infinite dt instead of returning full alpha.

**Fixed:** MovePose.alpha rejects an infinite dt instead of returning full alpha.

**Verified:** TEST ONLY. Test `scripts/test/test_movement_pass44_round02.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `e0c6338a5`. Proof under `captures/movement-audit-pass44/round-02/`.

**Play check:** check lean into turn, knee lift, stride, planted feet and reversal in clips 8865 to 8868.

**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 03 - MoveClip.strideFor

**New in pass 44:** MoveClip.strideFor falls back to walk for a non-string name instead of indexing tables with it. Not covered by passes 1 to 39.

**Roasted:** MoveClip.strideFor falls back to walk for a non-string name instead of indexing tables with it.

**Fixed:** MoveClip.strideFor falls back to walk for a non-string name instead of indexing tables with it.

**Verified:** TEST ONLY. Test `scripts/test/test_movement_pass44_round03.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `e0c6338a5`. Proof under `captures/movement-audit-pass44/round-03/`.

**Play check:** check lean into turn, knee lift, stride, planted feet and reversal in clips 8865 to 8868.

**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 04 - MoveClip.pose

**New in pass 44:** MoveClip.pose normalizes a non-string name to walk before the upgrade pose lookup. Not covered by passes 1 to 39.

**Roasted:** MoveClip.pose normalizes a non-string name to walk before the upgrade pose lookup.

**Fixed:** MoveClip.pose normalizes a non-string name to walk before the upgrade pose lookup.

**Verified:** TEST ONLY. Test `scripts/test/test_movement_pass44_round04.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `e0c6338a5`. Proof under `captures/movement-audit-pass44/round-04/`.

**Play check:** check lean into turn, knee lift, stride, planted feet and reversal in clips 8865 to 8868.

**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 05 - Parkour.step

**New in pass 44:** Parkour.step resets a non-boolean input.jump to false so a truthy string cannot trigger a jump. Not covered by passes 1 to 39.

**Roasted:** Parkour.step resets a non-boolean input.jump to false so a truthy string cannot trigger a jump.

**Fixed:** Parkour.step resets a non-boolean input.jump to false so a truthy string cannot trigger a jump.

**Verified:** TEST ONLY. Test `scripts/test/test_movement_pass44_round05.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `e0c6338a5`. Proof under `captures/movement-audit-pass44/round-05/`.

**Play check:** check lean into turn, knee lift, stride, planted feet and reversal in clips 8865 to 8868.

**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 06 - Parkour.step

**New in pass 44:** Parkour.step resets a non-boolean input.dash to false so a truthy string cannot start a dash. Not covered by passes 1 to 39.

**Roasted:** Parkour.step resets a non-boolean input.dash to false so a truthy string cannot start a dash.

**Fixed:** Parkour.step resets a non-boolean input.dash to false so a truthy string cannot start a dash.

**Verified:** TEST ONLY. Test `scripts/test/test_movement_pass44_round06.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `e0c6338a5`. Proof under `captures/movement-audit-pass44/round-06/`.

**Play check:** check lean into turn, knee lift, stride, planted feet and reversal in clips 8865 to 8868.

**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 07 - MoveFeel.clipPitch

**New in pass 44:** MoveFeel.clipPitch sanitizes a non-number or non-finite sign to 0. Not covered by passes 1 to 39.

**Roasted:** MoveFeel.clipPitch sanitizes a non-number or non-finite sign to 0.

**Fixed:** MoveFeel.clipPitch sanitizes a non-number or non-finite sign to 0.

**Verified:** TEST ONLY. Test `scripts/test/test_movement_pass44_round07.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `e0c6338a5`. Proof under `captures/movement-audit-pass44/round-07/`.

**Play check:** check lean into turn, knee lift, stride, planted feet and reversal in clips 8865 to 8868.

**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 08 - MoveFeel.forgetCharacter

**New in pass 44:** MoveFeel.forgetCharacter clears arm attributes only when the stored character is an Instance. Not covered by passes 1 to 39.

**Roasted:** MoveFeel.forgetCharacter clears arm attributes only when the stored character is an Instance.

**Fixed:** MoveFeel.forgetCharacter clears arm attributes only when the stored character is an Instance.

**Verified:** TEST ONLY. Test `scripts/test/test_movement_pass44_round08.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `e0c6338a5`. Proof under `captures/movement-audit-pass44/round-08/`.

**Play check:** check lean into turn, knee lift, stride, planted feet and reversal in clips 8865 to 8868.

**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 09 - FootDust.crossed

**New in pass 44:** FootDust.crossed returns false for non-number or non-finite operands. Not covered by passes 1 to 39.

**Roasted:** FootDust.crossed returns false for non-number or non-finite operands.

**Fixed:** FootDust.crossed returns false for non-number or non-finite operands.

**Verified:** TEST ONLY. Test `scripts/test/test_movement_pass44_round09.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `e0c6338a5`. Proof under `captures/movement-audit-pass44/round-09/`.

**Play check:** check lean into turn, knee lift, stride, planted feet and reversal in clips 8865 to 8868.

**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 10 - FootDust.footAt

**New in pass 44:** FootDust.footAt ignores a non-string side before building the leg name. Not covered by passes 1 to 39.

**Roasted:** FootDust.footAt ignores a non-string side before building the leg name.

**Fixed:** FootDust.footAt ignores a non-string side before building the leg name.

**Verified:** TEST ONLY. Test `scripts/test/test_movement_pass44_round10.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `e0c6338a5`. Proof under `captures/movement-audit-pass44/round-10/`.

**Play check:** check lean into turn, knee lift, stride, planted feet and reversal in clips 8865 to 8868.

**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 11 - FootIK.step

**New in pass 44:** FootIK.step refuses a nil or non-table leg before leg.name. Not covered by passes 1 to 39.

**Roasted:** FootIK.step refuses a nil or non-table leg before leg.name.

**Fixed:** FootIK.step refuses a nil or non-table leg before leg.name.

**Verified:** TEST ONLY. Test `scripts/test/test_movement_pass44_round11.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `e0c6338a5`. Proof under `captures/movement-audit-pass44/round-11/`.

**Play check:** check lean into turn, knee lift, stride, planted feet and reversal in clips 8865 to 8868.

**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 12 - FootIK.step

**New in pass 44:** FootIK.step refuses a non-string leg.name before concatenating the state key. Not covered by passes 1 to 39.

**Roasted:** FootIK.step refuses a non-string leg.name before concatenating the state key.

**Fixed:** FootIK.step refuses a non-string leg.name before concatenating the state key.

**Verified:** TEST ONLY. Test `scripts/test/test_movement_pass44_round12.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `e0c6338a5`. Proof under `captures/movement-audit-pass44/round-12/`.

**Play check:** check lean into turn, knee lift, stride, planted feet and reversal in clips 8865 to 8868.

**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 13 - MoveStride.aimRotation

**New in pass 44:** MoveStride.aimRotation returns identity for a non-Vector3 or non-finite direction. Not covered by passes 1 to 39.

**Roasted:** MoveStride.aimRotation returns identity for a non-Vector3 or non-finite direction.

**Fixed:** MoveStride.aimRotation returns identity for a non-Vector3 or non-finite direction.

**Verified:** TEST ONLY. Test `scripts/test/test_movement_pass44_round13.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `e0c6338a5`. Proof under `captures/movement-audit-pass44/round-13/`.

**Play check:** check lean into turn, knee lift, stride, planted feet and reversal in clips 8865 to 8868.

**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 14 - MoveStride.legAnchor

**New in pass 44:** MoveStride.legAnchor returns zero for a non-Instance or non-Motor6D joint. Not covered by passes 1 to 39.

**Roasted:** MoveStride.legAnchor returns zero for a non-Instance or non-Motor6D joint.

**Fixed:** MoveStride.legAnchor returns zero for a non-Instance or non-Motor6D joint.

**Verified:** TEST ONLY. Test `scripts/test/test_movement_pass44_round14.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `e0c6338a5`. Proof under `captures/movement-audit-pass44/round-14/`.

**Play check:** check lean into turn, knee lift, stride, planted feet and reversal in clips 8865 to 8868.

**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 15 - SprintWind.isSidePoint

**New in pass 44:** SprintWind.isSidePoint returns false for a non-string point. Not covered by passes 1 to 39.

**Roasted:** SprintWind.isSidePoint returns false for a non-string point.

**Fixed:** SprintWind.isSidePoint returns false for a non-string point.

**Verified:** TEST ONLY. Test `scripts/test/test_movement_pass44_round15.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `e0c6338a5`. Proof under `captures/movement-audit-pass44/round-15/`.

**Play check:** check lean into turn, knee lift, stride, planted feet and reversal in clips 8865 to 8868.

**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 16 - SprintWind.pointOffset

**New in pass 44:** SprintWind.pointOffset returns zero for a non-table ring. Not covered by passes 1 to 39.

**Roasted:** SprintWind.pointOffset returns zero for a non-table ring.

**Fixed:** SprintWind.pointOffset returns zero for a non-table ring.

**Verified:** TEST ONLY. Test `scripts/test/test_movement_pass44_round16.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `e0c6338a5`. Proof under `captures/movement-audit-pass44/round-16/`.

**Play check:** check lean into turn, knee lift, stride, planted feet and reversal in clips 8865 to 8868.

**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 17 - Locomotion.watch

**New in pass 44:** Locomotion.watch refuses a non-Instance character before WaitForChild. Not covered by passes 1 to 39.

**Roasted:** Locomotion.watch refuses a non-Instance character before WaitForChild.

**Fixed:** Locomotion.watch refuses a non-Instance character before WaitForChild.

**Verified:** TEST ONLY. Test `scripts/test/test_movement_pass44_round17.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `e0c6338a5`. Proof under `captures/movement-audit-pass44/round-17/`.

**Play check:** check lean into turn, knee lift, stride, planted feet and reversal in clips 8865 to 8868.

**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 18 - Locomotion._play

**New in pass 44:** Locomotion._play normalizes a non-string name to idle before publishing. Not covered by passes 1 to 39.

**Roasted:** Locomotion._play normalizes a non-string name to idle before publishing.

**Fixed:** Locomotion._play normalizes a non-string name to idle before publishing.

**Verified:** TEST ONLY. Test `scripts/test/test_movement_pass44_round18.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `e0c6338a5`. Proof under `captures/movement-audit-pass44/round-18/`.

**Play check:** check lean into turn, knee lift, stride, planted feet and reversal in clips 8865 to 8868.

**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 19 - PlayerMoves.writeStamina

**New in pass 44:** PlayerMoves.writeStamina replaces a non-table stamina state before indexing it. Not covered by passes 1 to 39.

**Roasted:** PlayerMoves.writeStamina replaces a non-table stamina state before indexing it.

**Fixed:** PlayerMoves.writeStamina replaces a non-table stamina state before indexing it.

**Verified:** TEST ONLY. Test `scripts/test/test_movement_pass44_round19.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `e0c6338a5`. Proof under `captures/movement-audit-pass44/round-19/`.

**Play check:** check lean into turn, knee lift, stride, planted feet and reversal in clips 8865 to 8868.

**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 20 - PlayerMoves.setJumps

**New in pass 44:** PlayerMoves.setJumps ignores a non-Instance character before SetAttribute. Not covered by passes 1 to 39.

**Roasted:** PlayerMoves.setJumps ignores a non-Instance character before SetAttribute.

**Fixed:** PlayerMoves.setJumps ignores a non-Instance character before SetAttribute.

**Verified:** TEST ONLY. Test `scripts/test/test_movement_pass44_round20.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `e0c6338a5`. Proof under `captures/movement-audit-pass44/round-20/`.

**Play check:** check lean into turn, knee lift, stride, planted feet and reversal in clips 8865 to 8868.

**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

## Close-out

**Focused checks:** all 20 pass 44 round test files `python3 -m unittest discover -s scripts/test -p 'test_movement_pass44_round*.py'` -> `Ran 40 tests OK` (all 20 round tests failed first on old source before the renumber); all movement pass tests `python3 -m unittest discover -s scripts/test -p 'test_movement_pass*.py'` -> `Ran 1152 tests OK (skipped=141)`; `python3 scripts/baseline.py verify` -> `BASELINE OK - the four guarded items match docs/BASELINE-MOVEMENT.md`; `python3 scripts/queue_check.py` -> `QUEUE OK`; `python3 scripts/proof_ledger.py --check` -> `PLAY FRAME: 0 rows; PC ONLY: 4 rows; TEST ONLY: 3056 rows`.

**Stale pins updated:** none. All ten BETA/map source pairs stayed byte-identical and the full movement pass suite passed without a pin change.

**Full suite:** `python3 -m unittest discover -s scripts/test` -> `Ran 6341 tests in 128.707s FAILED (failures=4, skipped=1836)`. All 4 failures are outside pass 44: 2 count mirror rows, pickaxe pass 335 round 19 board heading check (pass 335 heading missing on newest main), and world pass 8 round 19 tier clamp pin. Logs in `captures/movement-audit-pass44/final-check/`. `maintain.py --write` was not run because the full suite is not green, so the count mirror was not changed.

**State coverage:** stored yaw and dt via `MovePose.step`/`alpha` (rounds 01-02); pose and stride names via `MoveClip.strideFor`/`pose` (rounds 03-04); jump and dash input flags via `Parkour.step` (rounds 05-06); sign and stored character via `MoveFeel.clipPitch`/`forgetCharacter` (rounds 07-08); foot crossing and side via `FootDust.crossed`/`footAt` (rounds 09-10); leg table and name via `FootIK.step` (rounds 11-12); aim direction and joint check via `MoveStride.aimRotation`/`legAnchor` (rounds 13-14); point and ring via `SprintWind.isSidePoint`/`pointOffset` (rounds 15-16); character and name via `Locomotion.watch`/`_play` (rounds 17-18); stamina table and jump character via `PlayerMoves.writeStamina`/`setJumps` (rounds 19-20). No state is marked done; Play proof is still owed.

**TahaLaptop Play proof still owed (0 Studio Play frames here):** run Master's MP4 clip comparisons on current `main` for lean into turn, knee lift, stride, planted feet and reversal against clips 8865 to 8868, and check each round's Play check line above. R6 joint `C0` only, never `Right Shoulder.Transform`, no R15; gait R3 and all open owner calls unchanged.

**Lock / save / publish:** `SAVE-LOCK.md` read only, untouched. No save, no publish. All 20 pass 44 rounds are TEST ONLY.
