# Movement audit pass 43 (repo side, R6, TEST ONLY)

Pass 43 was free on newest `origin/main` at `0bf7dbf0f` when this cycle pulled, so this cycle claimed pass 43 (claim heading `b2d53f18`, timestamp 2026-12-17 23:33 Central) and did not overwrite passes 1 to 42. This pass adds **20 fresh rounds, rounds 1 to 20**, each with a test that failed first on old source, a real fix, a passing focused test, proof under `captures/movement-audit-pass43/round-NN/`, a `movement pass 43` `TEST ONLY` ledger row, a Central-time `FROM: BUCK` claim-holds heading on `BOARD-BUFFY.md`, and a push to `main`.

**Scope:** walk, sprint, jump, crouch/crawl, slide, roll, vault, dash, wall run, backward and strafing, boost/Gale, judged against Master's MP4 clips 8865 to 8868 (lean into turn, knee lift, stride, planted feet, reversal). All 20 rounds stay **TEST ONLY**, **0 Studio Play frames**; real Studio Play proof on TahaLaptop is owed for every round (one real proof is enough). No save, no publish; `SAVE-LOCK.md` read only; Boofy's 13 read-only files and map, pickaxe, HUD and lighting files untouched. Stock R6 body, joint `C0` only, never `Right Shoulder.Transform`, no R15. Sprint wind stays simple side air lines; light landings, no screen shake. Owner calls unchanged: sprint lean number, `BACKWARD_DOT = -0.2`, turn bank off. BETA and map copies byte-identical for `Locomotion`, `PlayerMoves`, `FootIK`, `FootDust`, `StancePoseRunner`, `MoveFeel`, `MoveStride`, `SprintWind` and `SprintBar`; earlier pinned `MovePoseRunner` line count 735 and lines kept.

**Freshness:** passes 1 to 42 guarded numeric ranges, finite checks, type guards before `tonumber`, table shapes, non-Instance arguments, BasePart rig parts, clip pose types, `Parkour`, `FootIK`, `FootDust`, `MoveFeel`, `MoveStride`, `SprintWind`, `Locomotion`, `StancePoseRunner`, `PlayerMoves`, `MovePoseRunner`, `MovePose`, `MoveClip`, `SprintStamina` and `Landing` operands. Pass 43 adds 20 new guards at remaining open edges: `Locomotion.finite` value type before `tonumber`; `Locomotion.watch` non-Instance character; `Locomotion.pick` `WalkSpeed` type/tonumber/finite before the sprint compare; `PlayerMoves.forwardHeld` `MoveDirection.Magnitude`; `PlayerMoves.stepSprint` wall-probe `MoveDirection.X/Z`; `FootIK.start` `foot.Size.Y` sole fallback; `FootDust.puff` position type and finite X/Y/Z; `StancePoseRunner.applyPose` `row.torsoPitch`, `row.hipBend`, `row.hipOffset` and `row.neckPitch`; `StancePoseRunner.pivotRotate` angle; `MoveFeel.clipPitch` sign; `MoveFeel.forgetCharacter` stored character Instance; `MoveStride.publish` active boolean; `MoveStride.restore` `writeBase` boolean; `MoveStride.writeLeg` `axisRight`/`axisForward`; `SprintWind.movementDirection` velocity and look X/Z types; `SprintBar.finiteNumber` fallback. Origin movement pass 44 landed in parallel during this pass; merge `465ebcca` kept both lanes' source, tests, board and ledger. Own-lane stale pin cleared: `test_r6_audit_round8` neck block check updated to ignore the new finite `neckPitch` guard statement while still refusing any stance skip (`50984779`).

## Round table

| round | owner area | what round does new | fix commit | proof |
| --- | --- | --- | --- | --- |
| 1 | `Locomotion.finite` | Guards value type before `tonumber` in report. | `44971f97` | TEST ONLY |
| 2 | `Locomotion.watch` | Refuses non-Instance char before `WaitForChild`. | `44971f97` | TEST ONLY |
| 3 | `Locomotion.pick` | Normalizes `WalkSpeed` before the sprint compare. | `44971f97` | TEST ONLY |
| 4 | `PlayerMoves.forwardHeld` | Normalizes `MoveDirection.Magnitude` before the forward check. | `44971f97` | TEST ONLY |
| 5 | `PlayerMoves.stepSprint` | Guards wall-probe `MoveDirection.X/Z` before flat length. | `44971f97` | TEST ONLY |
| 6 | `FootIK.start` | Guards `foot.Size.Y` and falls back to twice `FootIK.SOLE`. | `44971f97` | TEST ONLY |
| 7 | `FootDust.puff` | Guards position type and finite X/Y/Z before `CFrame.new`. | `44971f97` | TEST ONLY |
| 8 | `StancePoseRunner.applyPose` | Guards `row.torsoPitch` before `math.rad`. | `8bed3347` | TEST ONLY |
| 9 | `StancePoseRunner.applyPose` | Guards `row.hipBend` before `math.rad`. | `8bed3347` | TEST ONLY |
| 10 | `StancePoseRunner.applyPose` | Guards `row.hipOffset` before `targetHip`. | `8bed3347` | TEST ONLY |
| 11 | `StancePoseRunner.applyPose` | Guards `row.neckPitch` before `math.rad`. | `8bed3347` | TEST ONLY |
| 12 | `StancePoseRunner.pivotRotate` | Guards angle before `CFrame.Angles`. | `8bed3347` | TEST ONLY |
| 13 | `MoveFeel.clipPitch` | Normalizes sign before multiplying pitch. | `8bed3347` | TEST ONLY |
| 14 | `MoveFeel.forgetCharacter` | Checks stored character is Instance before `SetAttribute`. | `8bed3347` | TEST ONLY |
| 15 | `MoveStride.publish` | Normalizes non-boolean active flag to false. | `c18597ec` | TEST ONLY |
| 16 | `MoveStride.restore` | Normalizes non-boolean `writeBase` to false. | `c18597ec` | TEST ONLY |
| 17 | `MoveStride.writeLeg` | Guards `axisRight`/`axisForward` before anchor arithmetic. | `c18597ec` | TEST ONLY |
| 18 | `SprintWind.movementDirection` | Guards velocity X/Z types before magnitude check. | `c18597ec` | TEST ONLY |
| 19 | `SprintWind.movementDirection` | Guards look X/Z types before magnitude check. | `c18597ec` | TEST ONLY |
| 20 | `SprintBar.finiteNumber` | Guards non-number or non-finite fallback to 0. | `c18597ec` | TEST ONLY |

## Round details

### Rounds 01 to 07 - Locomotion, PlayerMoves, FootIK and FootDust
**New in pass 43:** `Locomotion.finite` guards value type before `tonumber`; `watch` refuses non-Instance char; `pick` normalizes `WalkSpeed`; `PlayerMoves.forwardHeld` normalizes `MoveDirection.Magnitude`; `stepSprint` normalizes wall-probe `MoveDirection.X/Z`; `FootIK.start` guards `foot.Size.Y`; `FootDust.puff` guards position type and finite X/Y/Z. **Verified:** TEST ONLY; tests failed first then passed; BETA and map copies byte-identical; `BASELINE OK`. Fix commit `44971f97`. Proof `round-01` to `round-07`.

### Rounds 08 to 14 - StancePoseRunner and MoveFeel
**New in pass 43:** `applyPose` guards `row.torsoPitch`, `row.hipBend`, `row.hipOffset` and `row.neckPitch`; `pivotRotate` guards angle; `clipPitch` normalizes sign; `forgetCharacter` checks stored character is Instance. **Verified:** TEST ONLY; tests failed first then passed; BETA and map copies byte-identical; `BASELINE OK`. Fix commit `8bed3347`. Proof `round-08` to `round-14`.

### Rounds 15 to 20 - MoveStride, SprintWind and SprintBar
**New in pass 43:** `MoveStride.publish` normalizes active; `restore` normalizes `writeBase`; `writeLeg` guards axes before anchor arithmetic; `SprintWind.movementDirection` guards velocity and look X/Z types; `SprintBar.finiteNumber` guards fallback. **Verified:** TEST ONLY; tests failed first then passed; BETA and map copies byte-identical; `BASELINE OK`. Fix commit `c18597ec`. Proof `round-15` to `round-20`.

## Close-out

- **Commits:** fix commits `44971f97` (rounds 1-7), `8bed3347` (rounds 8-14), `c18597ec` (rounds 15-20); proofs/ledger/board `d4d863c4`; origin merge `465ebcca` (world pass 16, map pass 28, movement pass 44 and pickaxe pass 45; both board and ledger kept); own-lane stale pin fix `50984779`. Docs `docs/MOVEMENT-AUDIT-PASS43.md`; proofs `captures/movement-audit-pass43/round-01..20`; 20 `movement pass 43` TEST ONLY ledger rows; 4 Central-time board headings plus the claim heading.
- **Checks:** all 20 tests failed first on old source (`Ran 40 tests FAILED (failures=20)`); pass 43 focused `Ran 40 tests in 3.001s OK`; movement pass suite after origin merge `Ran 1192 tests in 60.476s OK (skipped=141)`; `BASELINE OK`; `QUEUE OK`; proof ledger `PLAY FRAME: 0 rows; PC ONLY: 4 rows; TEST ONLY: 3116 rows`; nine BETA/map pairs byte-identical. Full suite on merged tree `Ran 6423 tests in 136.243s FAILED (failures=9, skipped=1836)`: 1 own-lane stale pin `test_r6_audit_round8` cleared by `50984779` (`test_r6_audit_round8` rerun `Ran 3 tests OK`; full suite not rerun after it); 2 count mirror (README and progress feed say 6243, suite holds 6423) plus 6 outside-lane failures (`test_map_pass3_round7`, `test_pickaxe_pass335` round 19 board heading, `test_r6_audit_round18` twice on TalkBox saved walk fields, `test_world_pass7_round12`, `test_world_pass9_round16`). `maintain.py --write` not run because suite is not green; count mirror not written. Outside-lane failures noted, not edited.
- **Open / Lock / Play:** `SAVE-LOCK.md` read only, untouched. No save, no publish, **0 Studio Play frames**, all 20 rounds `TEST ONLY`. Real Studio Play proof on TahaLaptop against Master's clips 8865 to 8868 is owed (one real proof is enough); per-round Play checks are in each proof report. Outside-lane failures and the count mirror remain for their owners.
