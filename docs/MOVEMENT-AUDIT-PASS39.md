# Movement audit pass 39 (repo side, R6, TEST ONLY)

Pass 38 landed on `main` from another lane while this cycle reached push time (doc `docs/MOVEMENT-AUDIT-PASS38.md`, tests `test_movement_pass38_round01.py` to `round20.py`), so this cycle took the next free number, pass 39, and did not overwrite pass 38 or passes 1 to 38. This pass adds **20 fresh rounds, rounds 1 to 20**, each with a test that failed first on old source, a real fix, a passing focused test, proof under `captures/movement-audit-pass39/round-NN/`, a `TEST ONLY` ledger row, a `FROM: BUCK` claim-holds heading on `BOARD-BUFFY.md`, and a push to `main`.

**Scope:** walk, sprint, jump, crouch, prone, slide, roll, vault, climb, dash, wall run, boost and strafe, judged against Master's MP4 clips 8865 to 8868 (lean into turn, knee lift, stride, planted feet, reversal). All 20 rounds stay **TEST ONLY**, **0 Studio Play frames**; real Studio Play proof on TahaLaptop is owed for every round. No save, no publish; `SAVE-LOCK.md` read only; Boofy read-only files, pickaxe, NPC, world, map and lighting files, gait R3 (`7aef911e`, `8231eeb9`), the sprint lean owner call, `BACKWARD_DOT = -0.2`, cadence noise, locked baseline lines, `MovePoseRunner` 735 lines and pins 193/194 and 535/536, parked chibis and mine files untouched.

**Freshness:** passes 1 to 38 guarded numeric ranges, finite checks, table shapes, non-Instance arguments, BasePart rig parts, phase/separation/cadence/speed operands, clip pose types, `Parkour.canClimb`/climb start, `FootIK` dt/targetFor, `FootDust.showCrater`/`playStep`/`protectUntil` and pass 38's `Landing`, phase, collision and write guards. None of those are repeated. Pass 39 adds new guards: numeric-string operands accepted by `MovePose.easeLift`/`easePose` and `MoveClip.directionFor`/`settleScale`; a non-table `input.move` through `Parkour.unit`; a non-boolean stored `state.boosting`, a non-finite stored `state.vaultHeight` and a non-boolean `input.sprint` in `Parkour.step`; non-Instance character/root operands in `MoveFeel.clear`/`r6Shoulders`, `MoveStride.stanceAllows`, `SprintWind.movementDirection` and `PlayerMoves.writeParkour`; a non-boolean stored `state.wasAir` and a non-finite live `root.Position.Y` in `FootDust.step`; non-Instance filter entries and finite rig positions in `FootIK.step`; finite `WalkSpeed`/jump in `Locomotion.report`; a non-finite `speed` in `PlayerMoves.writeAttributes`; and boolean-only exhausted/sprinting publish in `PlayerMoves.writeStamina`. Stale pins updated for changed lines: `test_movement_pass1_round06`, `test_movement_pass16`, `test_movement_pass24`, `test_movement_pass26_round01`, `test_stamina`.

## Round table

| round | owner area | what round does new | fix commit | proof |
| --- | --- | --- | --- | --- |
| 1 | `MovePose.easeLift` | MovePose.easeLift accepts numeric-string current and target operands like ease does instead of zeroing them. | `ed7597ed7` | TEST ONLY |
| 2 | `MovePose.easePose` | MovePose.easePose accepts numeric-string current and target operands instead of zeroing them. | `ed7597ed7` | TEST ONLY |
| 3 | `MoveClip.directionFor` | MoveClip.directionFor accepts a numeric-string angle before the nearest heading instead of reading forward. | `ed7597ed7` | TEST ONLY |
| 4 | `MoveClip.settleScale` | MoveClip.settleScale accepts a numeric-string settle time instead of treating it as settled. | `ed7597ed7` | TEST ONLY |
| 5 | `Parkour.unit` | Parkour.unit ignores a non-table move instead of indexing a number through Parkour.step input.move. | `ed7597ed7` | TEST ONLY |
| 6 | `Parkour.step` | Parkour.step resets a non-boolean stored state.boosting to false before the boost block. | `ed7597ed7` | TEST ONLY |
| 7 | `Parkour.step` | Parkour.step sanitizes a non-finite or negative stored state.vaultHeight before the vault plan returns it. | `ed7597ed7` | TEST ONLY |
| 8 | `Parkour.step` | Parkour.step resets a non-boolean input.sprint to nil so a truthy string cannot pick the sprint base speed. | `ed7597ed7` | TEST ONLY |
| 9 | `MoveFeel.clear` | MoveFeel.clear ignores a non-Instance character before character:SetAttribute. | `761efb719` | TEST ONLY |
| 10 | `FootDust.step` | FootDust.step resets a non-boolean stored state.wasAir to false at entry. | `761efb719` | TEST ONLY |
| 11 | `FootDust.step` | FootDust.step sanitizes a non-finite live root.Position.Y in the air branch before tracking airPeak. | `761efb719` | TEST ONLY |
| 12 | `FootIK.step` | FootIK.step keeps only Instance entries in the raycast filter list. | `761efb719` | TEST ONLY |
| 13 | `FootIK.step` | FootIK.step refuses a non-finite root or foot position before the raycast origin. | `761efb719` | TEST ONLY |
| 14 | `MoveStride.stanceAllows` | MoveStride.stanceAllows accepts a nil or non-Instance character instead of calling character:GetAttribute. | `761efb719` | TEST ONLY |
| 15 | `MoveFeel.r6Shoulders` | MoveFeel.r6Shoulders refuses a non-Instance character before character:FindFirstChild. | `761efb719` | TEST ONLY |
| 16 | `SprintWind.movementDirection` | SprintWind.movementDirection refuses a non-Instance root before root.AssemblyLinearVelocity. | `13e1aee51` | TEST ONLY |
| 17 | `Locomotion.report` | Locomotion.report sanitizes non-finite WalkSpeed and jump values before publishing. | `13e1aee51` | TEST ONLY |
| 18 | `PlayerMoves.writeAttributes` | PlayerMoves.writeAttributes sanitizes a non-finite speed before publishing and writing WalkSpeed. | `13e1aee51` | TEST ONLY |
| 19 | `PlayerMoves.writeParkour` | PlayerMoves.writeParkour ignores a non-Instance character before character:SetAttribute. | `13e1aee51` | TEST ONLY |
| 20 | `PlayerMoves.writeStamina` | PlayerMoves.writeStamina publishes only boolean exhausted and sprinting values. | `13e1aee51` | TEST ONLY |

## Round details

### Round 01 - MovePose.easeLift
**New in pass 39:** MovePose.easeLift accepts numeric-string current and target operands like ease does instead of zeroing them. Not covered by passes 1 to 38.
**Roasted:** MovePose.easeLift accepts numeric-string current and target operands like ease does instead of zeroing them.
**Fixed:** MovePose.easeLift accepts numeric-string current and target operands like ease does instead of zeroing them.
**Verified:** TEST ONLY. Test `scripts/test/test_movement_pass39_round01.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `ed7597ed7`. Proof under `captures/movement-audit-pass39/round-01/`.
**Play check:** check lean into turn, knee lift, stride, planted feet and reversal in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 02 - MovePose.easePose
**New in pass 39:** MovePose.easePose accepts numeric-string current and target operands instead of zeroing them. Not covered by passes 1 to 38.
**Roasted:** MovePose.easePose accepts numeric-string current and target operands instead of zeroing them.
**Fixed:** MovePose.easePose accepts numeric-string current and target operands instead of zeroing them.
**Verified:** TEST ONLY. Test `scripts/test/test_movement_pass39_round02.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `ed7597ed7`. Proof under `captures/movement-audit-pass39/round-02/`.
**Play check:** check lean into turn, knee lift, stride, planted feet and reversal in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 03 - MoveClip.directionFor
**New in pass 39:** MoveClip.directionFor accepts a numeric-string angle before the nearest heading instead of reading forward. Not covered by passes 1 to 38.
**Roasted:** MoveClip.directionFor accepts a numeric-string angle before the nearest heading instead of reading forward.
**Fixed:** MoveClip.directionFor accepts a numeric-string angle before the nearest heading instead of reading forward.
**Verified:** TEST ONLY. Test `scripts/test/test_movement_pass39_round03.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `ed7597ed7`. Proof under `captures/movement-audit-pass39/round-03/`.
**Play check:** check lean into turn, knee lift, stride, planted feet and reversal in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 04 - MoveClip.settleScale
**New in pass 39:** MoveClip.settleScale accepts a numeric-string settle time instead of treating it as settled. Not covered by passes 1 to 38.
**Roasted:** MoveClip.settleScale accepts a numeric-string settle time instead of treating it as settled.
**Fixed:** MoveClip.settleScale accepts a numeric-string settle time instead of treating it as settled.
**Verified:** TEST ONLY. Test `scripts/test/test_movement_pass39_round04.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `ed7597ed7`. Proof under `captures/movement-audit-pass39/round-04/`.
**Play check:** check lean into turn, knee lift, stride, planted feet and reversal in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 05 - Parkour.unit
**New in pass 39:** Parkour.unit ignores a non-table move instead of indexing a number through Parkour.step input.move. Not covered by passes 1 to 38.
**Roasted:** Parkour.unit ignores a non-table move instead of indexing a number through Parkour.step input.move.
**Fixed:** Parkour.unit ignores a non-table move instead of indexing a number through Parkour.step input.move.
**Verified:** TEST ONLY. Test `scripts/test/test_movement_pass39_round05.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `ed7597ed7`. Proof under `captures/movement-audit-pass39/round-05/`.
**Play check:** check lean into turn, knee lift, stride, planted feet and reversal in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 06 - Parkour.step
**New in pass 39:** Parkour.step resets a non-boolean stored state.boosting to false before the boost block. Not covered by passes 1 to 38.
**Roasted:** Parkour.step resets a non-boolean stored state.boosting to false before the boost block.
**Fixed:** Parkour.step resets a non-boolean stored state.boosting to false before the boost block.
**Verified:** TEST ONLY. Test `scripts/test/test_movement_pass39_round06.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `ed7597ed7`. Proof under `captures/movement-audit-pass39/round-06/`.
**Play check:** check lean into turn, knee lift, stride, planted feet and reversal in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 07 - Parkour.step
**New in pass 39:** Parkour.step sanitizes a non-finite or negative stored state.vaultHeight before the vault plan returns it. Not covered by passes 1 to 38.
**Roasted:** Parkour.step sanitizes a non-finite or negative stored state.vaultHeight before the vault plan returns it.
**Fixed:** Parkour.step sanitizes a non-finite or negative stored state.vaultHeight before the vault plan returns it.
**Verified:** TEST ONLY. Test `scripts/test/test_movement_pass39_round07.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `ed7597ed7`. Proof under `captures/movement-audit-pass39/round-07/`.
**Play check:** check lean into turn, knee lift, stride, planted feet and reversal in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 08 - Parkour.step
**New in pass 39:** Parkour.step resets a non-boolean input.sprint to nil so a truthy string cannot pick the sprint base speed. Not covered by passes 1 to 38.
**Roasted:** Parkour.step resets a non-boolean input.sprint to nil so a truthy string cannot pick the sprint base speed.
**Fixed:** Parkour.step resets a non-boolean input.sprint to nil so a truthy string cannot pick the sprint base speed.
**Verified:** TEST ONLY. Test `scripts/test/test_movement_pass39_round08.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `ed7597ed7`. Proof under `captures/movement-audit-pass39/round-08/`.
**Play check:** check lean into turn, knee lift, stride, planted feet and reversal in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 09 - MoveFeel.clear
**New in pass 39:** MoveFeel.clear ignores a non-Instance character before character:SetAttribute. Not covered by passes 1 to 38.
**Roasted:** MoveFeel.clear ignores a non-Instance character before character:SetAttribute.
**Fixed:** MoveFeel.clear ignores a non-Instance character before character:SetAttribute.
**Verified:** TEST ONLY. Test `scripts/test/test_movement_pass39_round09.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `761efb719`. Proof under `captures/movement-audit-pass39/round-09/`.
**Play check:** check lean into turn, knee lift, stride, planted feet and reversal in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 10 - FootDust.step
**New in pass 39:** FootDust.step resets a non-boolean stored state.wasAir to false at entry. Not covered by passes 1 to 38.
**Roasted:** FootDust.step resets a non-boolean stored state.wasAir to false at entry.
**Fixed:** FootDust.step resets a non-boolean stored state.wasAir to false at entry.
**Verified:** TEST ONLY. Test `scripts/test/test_movement_pass39_round10.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `761efb719`. Proof under `captures/movement-audit-pass39/round-10/`.
**Play check:** check lean into turn, knee lift, stride, planted feet and reversal in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 11 - FootDust.step
**New in pass 39:** FootDust.step sanitizes a non-finite live root.Position.Y in the air branch before tracking airPeak. Not covered by passes 1 to 38.
**Roasted:** FootDust.step sanitizes a non-finite live root.Position.Y in the air branch before tracking airPeak.
**Fixed:** FootDust.step sanitizes a non-finite live root.Position.Y in the air branch before tracking airPeak.
**Verified:** TEST ONLY. Test `scripts/test/test_movement_pass39_round11.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `761efb719`. Proof under `captures/movement-audit-pass39/round-11/`.
**Play check:** check lean into turn, knee lift, stride, planted feet and reversal in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 12 - FootIK.step
**New in pass 39:** FootIK.step keeps only Instance entries in the raycast filter list. Not covered by passes 1 to 38.
**Roasted:** FootIK.step keeps only Instance entries in the raycast filter list.
**Fixed:** FootIK.step keeps only Instance entries in the raycast filter list.
**Verified:** TEST ONLY. Test `scripts/test/test_movement_pass39_round12.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `761efb719`. Proof under `captures/movement-audit-pass39/round-12/`.
**Play check:** check lean into turn, knee lift, stride, planted feet and reversal in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 13 - FootIK.step
**New in pass 39:** FootIK.step refuses a non-finite root or foot position before the raycast origin. Not covered by passes 1 to 38.
**Roasted:** FootIK.step refuses a non-finite root or foot position before the raycast origin.
**Fixed:** FootIK.step refuses a non-finite root or foot position before the raycast origin.
**Verified:** TEST ONLY. Test `scripts/test/test_movement_pass39_round13.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `761efb719`. Proof under `captures/movement-audit-pass39/round-13/`.
**Play check:** check lean into turn, knee lift, stride, planted feet and reversal in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 14 - MoveStride.stanceAllows
**New in pass 39:** MoveStride.stanceAllows accepts a nil or non-Instance character instead of calling character:GetAttribute. Not covered by passes 1 to 38.
**Roasted:** MoveStride.stanceAllows accepts a nil or non-Instance character instead of calling character:GetAttribute.
**Fixed:** MoveStride.stanceAllows accepts a nil or non-Instance character instead of calling character:GetAttribute.
**Verified:** TEST ONLY. Test `scripts/test/test_movement_pass39_round14.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `761efb719`. Proof under `captures/movement-audit-pass39/round-14/`.
**Play check:** check lean into turn, knee lift, stride, planted feet and reversal in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 15 - MoveFeel.r6Shoulders
**New in pass 39:** MoveFeel.r6Shoulders refuses a non-Instance character before character:FindFirstChild. Not covered by passes 1 to 38.
**Roasted:** MoveFeel.r6Shoulders refuses a non-Instance character before character:FindFirstChild.
**Fixed:** MoveFeel.r6Shoulders refuses a non-Instance character before character:FindFirstChild.
**Verified:** TEST ONLY. Test `scripts/test/test_movement_pass39_round15.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `761efb719`. Proof under `captures/movement-audit-pass39/round-15/`.
**Play check:** check lean into turn, knee lift, stride, planted feet and reversal in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 16 - SprintWind.movementDirection
**New in pass 39:** SprintWind.movementDirection refuses a non-Instance root before root.AssemblyLinearVelocity. Not covered by passes 1 to 38.
**Roasted:** SprintWind.movementDirection refuses a non-Instance root before root.AssemblyLinearVelocity.
**Fixed:** SprintWind.movementDirection refuses a non-Instance root before root.AssemblyLinearVelocity.
**Verified:** TEST ONLY. Test `scripts/test/test_movement_pass39_round16.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `13e1aee51`. Proof under `captures/movement-audit-pass39/round-16/`.
**Play check:** check lean into turn, knee lift, stride, planted feet and reversal in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 17 - Locomotion.report
**New in pass 39:** Locomotion.report sanitizes non-finite WalkSpeed and jump values before publishing. Not covered by passes 1 to 38.
**Roasted:** Locomotion.report sanitizes non-finite WalkSpeed and jump values before publishing.
**Fixed:** Locomotion.report sanitizes non-finite WalkSpeed and jump values before publishing.
**Verified:** TEST ONLY. Test `scripts/test/test_movement_pass39_round17.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `13e1aee51`. Proof under `captures/movement-audit-pass39/round-17/`.
**Play check:** check lean into turn, knee lift, stride, planted feet and reversal in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 18 - PlayerMoves.writeAttributes
**New in pass 39:** PlayerMoves.writeAttributes sanitizes a non-finite speed before publishing and writing WalkSpeed. Not covered by passes 1 to 38.
**Roasted:** PlayerMoves.writeAttributes sanitizes a non-finite speed before publishing and writing WalkSpeed.
**Fixed:** PlayerMoves.writeAttributes sanitizes a non-finite speed before publishing and writing WalkSpeed.
**Verified:** TEST ONLY. Test `scripts/test/test_movement_pass39_round18.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `13e1aee51`. Proof under `captures/movement-audit-pass39/round-18/`.
**Play check:** check lean into turn, knee lift, stride, planted feet and reversal in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 19 - PlayerMoves.writeParkour
**New in pass 39:** PlayerMoves.writeParkour ignores a non-Instance character before character:SetAttribute. Not covered by passes 1 to 38.
**Roasted:** PlayerMoves.writeParkour ignores a non-Instance character before character:SetAttribute.
**Fixed:** PlayerMoves.writeParkour ignores a non-Instance character before character:SetAttribute.
**Verified:** TEST ONLY. Test `scripts/test/test_movement_pass39_round19.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `13e1aee51`. Proof under `captures/movement-audit-pass39/round-19/`.
**Play check:** check lean into turn, knee lift, stride, planted feet and reversal in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 20 - PlayerMoves.writeStamina
**New in pass 39:** PlayerMoves.writeStamina publishes only boolean exhausted and sprinting values. Not covered by passes 1 to 38.
**Roasted:** PlayerMoves.writeStamina publishes only boolean exhausted and sprinting values.
**Fixed:** PlayerMoves.writeStamina publishes only boolean exhausted and sprinting values.
**Verified:** TEST ONLY. Test `scripts/test/test_movement_pass39_round20.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `13e1aee51`. Proof under `captures/movement-audit-pass39/round-20/`.
**Play check:** check lean into turn, knee lift, stride, planted feet and reversal in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

## Close-out

**Focused checks:** all 20 pass 39 round test files `python3 -m unittest discover -s scripts/test -p 'test_movement_pass39_round*.py'` -> `Ran 40 tests OK`; all movement pass tests `python3 -m unittest discover -s scripts/test -p 'test_movement_pass*.py'` -> `Ran 1032 tests` with 4 failures in pass 37 rounds 12, 18, 19 and 20 on `main` (outside pass 39); `python3 scripts/baseline.py verify` -> `BASELINE OK - the four guarded items match docs/BASELINE-MOVEMENT.md`; `python3 scripts/queue_check.py` -> `QUEUE OK`; `python3 scripts/proof_ledger.py --check` -> `PLAY FRAME: 0 rows; PC ONLY: 4 rows; TEST ONLY: 2886 rows`.

**Stale pins updated:** `scripts/test/test_movement_pass1_round06.py`, `scripts/test/test_movement_pass16.py`, `scripts/test/test_movement_pass24.py`, `scripts/test/test_movement_pass26_round01.py`, `scripts/test/test_stamina.py` (own movement lane, guarded source shape changed).

**Full suite and maintain:** `python3 scripts/maintain.py --check` exited 1: `Ran 6063 tests ... FAILED (failures=16, skipped=1836)` with Pillow missing. All 16 failures are outside pass 39: 2 count mirror rows, map pass 25 rounds 19-20, map pass 26 rounds 1-3 and 20, map pass 3 round 3, movement pass 37 rounds 12/18/19/20, NPC pass 9 round 2, `test_stamina` bar pin against the newer SprintBar shape, and world pass 3 round 19. Logs in `captures/movement-audit-pass39/final-check/`. `maintain.py --write` was not run because the full suite is not green, so the count mirror was not changed.

**State coverage:** pose ease values via `MovePose.easeLift`/`easePose` (rounds 01-02); clip heading and settle time via `MoveClip.directionFor`/`settleScale` (rounds 03-04); parkour move, boost, vault height and sprint input via `Parkour.unit`/`step` (rounds 05-08); sprint clear shoulders via `MoveFeel.clear`/`r6Shoulders` (rounds 09 and 15); foot dust air flag and root height via `FootDust.step` (rounds 10-11); foot IK filter and rig positions via `FootIK.step` (rounds 12-13); stance read via `MoveStride.stanceAllows` (round 14); movement direction root via `SprintWind.movementDirection` (round 16); locomotion report values via `Locomotion.report` (round 17); movement write speed, parkour character and stamina flags via `PlayerMoves` (rounds 18-20). No state is marked done; Play proof is still owed.

**TahaLaptop Play proof still owed (0 Studio Play frames here):** run Master's MP4 clip comparisons on current `main` for lean into turn, knee lift, stride, planted feet and reversal against clips 8865 to 8868, and check each round's Play check line above. R6 joint `C0` only, never `Right Shoulder.Transform`, no R15; gait R3 and all open owner calls unchanged.

**Lock / save / publish:** `SAVE-LOCK.md` read only, untouched. No save, no publish. All 20 pass 39 rounds are TEST ONLY.
