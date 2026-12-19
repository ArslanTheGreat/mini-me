# Movement audit pass 47 (repo side, R6, TEST ONLY)

Pass 46 was already closed on newest `main` (`ba7796582`). Pass 47 was free, so this cycle claimed it in `BOARD-BUFFY.md` (`536659eb5`, 2026-12-18 00:12 Central) and kept passes 1 to 46 untouched. It adds **20 fresh rounds, rounds 1 to 20**, each with a test that failed first on old source, a real fix, a passing focused test, proof under `captures/movement-audit-pass47/round-NN/`, a `movement pass 47` `TEST ONLY` ledger row, a Central-time `FROM: BUCK` claim-holds heading on `BOARD-BUFFY.md`, and a push to `main`.

**Scope:** walk, sprint, jump, crouch/crawl, slide, roll, vault, dash, wall run, backward and strafing, boost/Gale, judged against Master's MP4 clips 8865 to 8868 (lean into turn, knee lift, stride, planted feet, reversal). All 20 rounds stay **TEST ONLY**, **0 Studio Play frames**; real Studio Play proof on TahaLaptop against clips 8865 to 8868 is owed (one real proof is enough). No save, no publish; `SAVE-LOCK.md` read only; Boofy's 13 read-only files and map, pickaxe, HUD and lighting files untouched; no HUD faults to log. Stock R6 body, joint `C0` only, never `Right Shoulder.Transform`, no R15. Sprint wind stays simple side air lines; light landings, no screen shake. Owner calls unchanged: sprint lean number, `BACKWARD_DOT = -0.2`, turn bank off. Seven BETA/map pairs byte-identical: `FootDust`, `FootIK`, `Locomotion`, `PlayerMoves`, `StancePoseRunner`, `MoveStride` and `MoveClip`. Earlier pinned `MovePoseRunner` 735 lines and the four baseline items untouched.

**Freshness:** passes 1 to 46 guarded numeric ranges, finite checks, table shapes, Instance arguments, clip pose types, rig parts, `Parkour` jump/dash/stance/move/boost/dive, `MovePose` ease/turn/lean/stride/tuck, `MoveClip` pose/stride/settle/warp, `Landing` classify/damage/flash/countDeath/died/effect, `FootDust` root/position/crossed/contactFrames/step/isHard/landingSurface flags, `FootIK` start/step/plan/stop/rayFilter, `MoveStride` publish/restore/writeLeg axes and offset/lifted, `StancePoseRunner` row fields/capture/readStance trim/restorePose/findJoints, `MoveFeel` clipPitch/forgetCharacter, `Locomotion` build/watch/report walk and jump, `SprintWind` pointOffset/ring/emission/gale flag, `SprintBar` finiteNumber and `PlayerMoves` forward/stamina/write/params guards. Pass 47 adds 20 new edges: `FootDust.num` and `seq` numeric-string/non-finite range sanitize, `puff` emit-count sanitize, `throwChunks` BasePart root guard, `landingSurface` non-finite hit guard and `updateChunks` dt sanitize; `FootIK.plan` overflowed delta; `Locomotion.report` non-Instance humanoid and `pick` non-Instance humanoid or non-BasePart root; `PlayerMoves.humanoid` non-Instance character, `probeVault` and `probeClimbWall` non-BasePart root, `stepSprint` non-table vault `plan.dir`; `StancePoseRunner.pivotRotate` non-CFrame base and `publish` non-table entry; `MoveStride.pivotApply` CFrame/Vector3 operand guards and `writeLeg` non-table entry or non-string key; `MoveClip.swingAt` numeric-string phase and `upgradePose` non-string name fallback to walk. No own-lane stale pins were met; the full movement pass suite is green.

## Round table

| round | owner area | what round does new | fix commit | proof |
| --- | --- | --- | --- | --- |
| 1 | `FootDust.num` | Sanitizes NumberRange min/max and orders the range. | `04f0bf703` | TEST ONLY |
| 2 | `FootDust.seq` | Sanitizes NumberSequence min/max and midpoint inputs. | `04f0bf703` | TEST ONLY |
| 3 | `FootDust.puff` | Sanitizes emit count before `emitter:Emit`. | `04f0bf703` | TEST ONLY |
| 4 | `FootDust.throwChunks` | Requires an Instance BasePart root before `root.CFrame`. | `04f0bf703` | TEST ONLY |
| 5 | `FootDust.landingSurface` | Rejects a non-finite hit position or normal. | `04f0bf703` | TEST ONLY |
| 6 | `FootDust.updateChunks` | Sanitizes dt before the chunk arc loop. | `04f0bf703` | TEST ONLY |
| 7 | `FootIK.plan` | Rejects an overflowed non-finite delta. | `db38eaebb` | TEST ONLY |
| 8 | `Locomotion.report` | Returns on non-Instance humanoid before speed reads. | `db38eaebb` | TEST ONLY |
| 9 | `Locomotion.pick` | Returns idle on non-Instance humanoid before GetState. | `db38eaebb` | TEST ONLY |
| 10 | `Locomotion.pick` | Returns idle on missing or non-BasePart root before velocity. | `db38eaebb` | TEST ONLY |
| 11 | `PlayerMoves.humanoid` | Returns nil on non-Instance character before FindFirstChildOfClass. | `1ab8a19f4` | TEST ONLY |
| 12 | `PlayerMoves.probeVault` | Returns nil on non-BasePart root before root.Position. | `1ab8a19f4` | TEST ONLY |
| 13 | `PlayerMoves.probeClimbWall` | Returns nil on non-BasePart root before root.Position. | `1ab8a19f4` | TEST ONLY |
| 14 | `PlayerMoves.stepSprint` | Resets a non-table vault dir to default before field guards. | `1ab8a19f4` | TEST ONLY |
| 15 | `StancePoseRunner.pivotRotate` | Returns identity on non-CFrame base before base.Position. | `1ab8a19f4` | TEST ONLY |
| 16 | `StancePoseRunner.publish` | Returns on non-table entry before entry.character. | `1ab8a19f4` | TEST ONLY |
| 17 | `MoveStride.pivotApply` | Returns identity unless base/rotation are CFrames and pivot is Vector3. | `2684b3dd0` | TEST ONLY |
| 18 | `MoveStride.writeLeg` | Returns on non-table entry or non-string key before indexing. | `2684b3dd0` | TEST ONLY |
| 19 | `MoveClip.swingAt` | Converts numeric-string phase before the finite guard. | `2684b3dd0` | TEST ONLY |
| 20 | `MoveClip.upgradePose` | Falls back to walk when name is not a string before lookup. | `2684b3dd0` | TEST ONLY |

## Round details

### Rounds 01-06 - FootDust

**New in pass 47:** `FootDust.num` and `seq` sanitize numeric-string, non-number, NaN and infinite range endpoints and order the range; `puff` sanitizes count to finite fallback 1 before `Emit`; `throwChunks` returns 0 for a non-Instance or non-BasePart root before `root.CFrame`; `landingSurface` returns nil, nil, nil for a non-finite hit position or normal; `updateChunks` sanitizes dt before the chunk loop. **Verified:** TEST ONLY; tests failed first then passed; BETA and map copies byte-identical; `BASELINE OK`. Fix commit `04f0bf703`. Proof `round-01` to `round-06`.

### Rounds 07-10 - FootIK and Locomotion

**New in pass 47:** `FootIK.plan` rejects an overflowed non-finite delta before tolerance and step limits; `Locomotion.report` returns on non-Instance humanoid; `Locomotion.pick` returns idle on non-Instance humanoid and on missing or non-BasePart root before velocity. **Verified:** TEST ONLY; tests failed first then passed; BETA and map copies byte-identical; `BASELINE OK`. Fix commit `db38eaebb`. Proof `round-07` to `round-10`.

### Rounds 11-16 - PlayerMoves and StancePoseRunner

**New in pass 47:** `PlayerMoves.humanoid` returns nil on non-Instance character; `probeVault` and `probeClimbWall` return nil on non-BasePart root; `stepSprint` resets a non-table vault dir to the default; `StancePoseRunner.pivotRotate` returns identity on non-CFrame base; `publish` returns on non-table entry. **Verified:** TEST ONLY; tests failed first then passed; BETA and map copies byte-identical; `BASELINE OK`. Fix commit `1ab8a19f4`. Proof `round-11` to `round-16`.

### Rounds 17-20 - MoveStride and MoveClip

**New in pass 47:** `MoveStride.pivotApply` returns identity unless base and rotation are CFrames and pivot is a Vector3; `writeLeg` returns on non-table entry or non-string key; `MoveClip.swingAt` converts numeric-string phase before the finite guard; `upgradePose` falls back to walk for a non-string name. **Verified:** TEST ONLY; tests failed first then passed; BETA and map copies byte-identical; `BASELINE OK`. Fix commit `2684b3dd0`. Proof `round-17` to `round-20`.

## Close-out

- **Commits:** claim `536659eb5`; fix commits `04f0bf703` (rounds 01-06), `db38eaebb` (rounds 07-10), `1ab8a19f4` (rounds 11-16), `2684b3dd0` (rounds 17-20); proofs/ledger/board `ba350e8a5`; merge of origin/main `59e7a7fb1` (kept both lanes, ledger rows and board headings). Docs `docs/MOVEMENT-AUDIT-PASS47.md`; proofs `captures/movement-audit-pass47/round-01..20`; 20 `movement pass 47` TEST ONLY ledger rows; 4 Central-time board headings plus the claim heading.
- **Checks:** all 20 failed first on old source (first run `Ran 40 tests FAILED (failures=18, errors=2)`; the 2 errors were harness section-end typos in rounds 02 and 06, fixed in the tests and both then failed on the guard; rerun `Ran 4 tests FAILED (failures=2)`); focused pass 47 after fixes `Ran 40 tests in 2.786s OK`; movement pass suite `Ran 1274 tests in 65.550s OK (skipped=141)`; `BASELINE OK`; `QUEUE OK`; proof ledger `PLAY FRAME: 0; PC ONLY: 4; TEST ONLY: 3196` before merge and `TESTS ONLY: 3216` after the pickaxe pass 47 rows merged in; seven BETA/map pairs byte-identical. Full suite before merge on `ba350e8a5`: `Ran 6546 tests in 149.100s FAILED (failures=4, skipped=1836)`. Full suite after merge on `59e7a7fb1`: `Ran 6566 tests in 141.665s FAILED (failures=4, skipped=1836)`; the 4 are 2 count mirror failures (README/progress hold 6466 vs suite 6566) plus 2 outside-lane world stale pins (`test_world_pass7_round12` TravelDoors `safeFallback`, `test_world_pass9_round16` TalkBox pcall `savedWalk = speed`). No own-lane failures. `maintain.py --write` not run because suite is not green; count mirror not written. Outside-lane failures noted, not edited.
- **Open / Lock / Play:** `SAVE-LOCK.md` read only, untouched. No save, no publish, **0 Studio Play frames**, all 20 rounds `TEST ONLY`. Real Studio Play proof on TahaLaptop against Master's clips 8865 to 8868 is owed (one real proof is enough); per-round Play checks are in each proof report. Outside-lane failures and the count mirror remain for their owners.
