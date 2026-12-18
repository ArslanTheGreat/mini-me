# Movement audit pass 46 (repo side, R6, TEST ONLY)

Pass 44 was already closed and pass 45 was already claimed on newest `main` (`d356a8650`), so this cycle renumbered its draft pass 44 cycle to **pass 46** and did not overwrite passes 1 to 45. It first cleared the own-lane `r6_audit` pins: `test_r6_audit_round18` now checks the current pcalled TalkBox read/write shape instead of the older direct-parent line (`3e8eae579`); the full `r6_audit` set is green (`OK (skipped=9)`). Pass 46 then adds **20 fresh rounds, rounds 1 to 20**, each with a test that failed first on old source, a real fix, a passing focused test, proof under `captures/movement-audit-pass46/round-NN/`, a `movement pass 46` `TEST ONLY` ledger row, a Central-time `FROM: BUCK` claim-holds heading on `BOARD-BUFFY.md`, and a push to `main`. Claim `b671b3d57`, timestamp 2026-12-17 23:55 Central.

**Scope:** walk, sprint, jump, crouch/crawl, slide, roll, vault, dash, wall run, backward and strafing, boost/Gale, judged against Master's MP4 clips 8865 to 8868 (lean into turn, knee lift, stride, planted feet, reversal). All 20 rounds stay **TEST ONLY**, **0 Studio Play frames**; real Studio Play proof on TahaLaptop against clips 8865 to 8868 is owed (one real proof is enough). No save, no publish; `SAVE-LOCK.md` read only; Boofy's 13 read-only files and map, pickaxe, HUD and lighting files untouched; no HUD faults to log. Stock R6 body, joint `C0` only, never `Right Shoulder.Transform`, no R15. Sprint wind stays simple side air lines; light landings, no screen shake. Owner calls unchanged: sprint lean number, `BACKWARD_DOT = -0.2`, turn bank off. Nine BETA/map pairs byte-identical for `Parkour`, `Landing`, `MovePose`, `MoveClip`, `FootIK`, `MoveStride`, `StancePoseRunner`, `SprintWind` and `PlayerMoves`. Earlier pinned `MovePoseRunner` 735 lines and the four baseline items untouched.

**Freshness:** passes 1 to 45 guarded numeric ranges, finite checks, table shapes, Instance arguments, clip pose types, rig parts, `Parkour` jump/dash/stance/move, `MovePose` ease/turn/lean/stride/tuck, `MoveClip` pose/stride/settle/warp, `Landing` classify/damage/flash/countDeath, `FootDust` root/position/crossed, `FootIK` start/step/plan, `MoveStride` publish/restore/writeLeg axes, `StancePoseRunner` row fields/capture/readStance trim, `MoveFeel` clipPitch/forgetCharacter, `SprintWind` pointOffset non-table ring/isSidePoint/types, `SprintBar` finiteNumber and `PlayerMoves` forward magnitude/stamina/write guards. Pass 46 adds 20 new edges: `Parkour.step` non-boolean `input.boost` and `input.dive`; `PlayerMoves.writeAttributes` non-Instance hum, `forwardHeld` non-Instance hum, `sprintAllowed` non-Instance hum and `paramsFor` non-Instance character with empty filter; `Landing.died` non-Instance player/character and `Landing.effect` non-string tier; `FootIK.stop` and `FootIK.rayFilter` non-Instance character; `MoveStride.restore` non-table entry and `writeLeg` offset/lifted numeric-string and non-finite values; `StancePoseRunner.applyPose` non-table row, `restorePose` non-table entry, `findJoints` and `readStance` non-Instance character; `MoveClip.warpPhase` numeric-string phase; `SprintWind.pointOffset` ring field sanitization through `ringNumber`, `pointEmission` non-table ring and `setGaleRate` non-boolean flag. Draft round 14 was `MovePose.leanFor` string acceptance; the old own-lane pin `test_movement_pass28_round01` requires `leanFor` to reject non-number strings, so round 14 was replaced with `PlayerMoves.paramsFor` and its new test failed first on old source before the fix. The own-lane `test_sprint_wind` pointOffset pin was updated to the sanitized return lines and is green (`650212be2`).

## Round table

| round | owner area | what round does new | fix commit | proof |
| --- | --- | --- | --- | --- |
| 1 | `Parkour.step` | Resets non-boolean `input.boost` to false before boost drain. | `3f81dbfd9` | TEST ONLY |
| 2 | `Parkour.step` | Resets non-boolean `input.dive` to false before slide-to-roll. | `3f81dbfd9` | TEST ONLY |
| 3 | `PlayerMoves.writeAttributes` | Returns on non-Instance hum before speed and WalkSpeed write. | `24fb516fd` | TEST ONLY |
| 4 | `Landing.died` | Returns on non-Instance player or character before watched lookup. | `3f81dbfd9` | TEST ONLY |
| 5 | `Landing.effect` | Normalizes non-string tier to none before effect lookup. | `3f81dbfd9` | TEST ONLY |
| 6 | `FootIK.stop` | Returns false on non-Instance character before states lookup. | `3f81dbfd9` | TEST ONLY |
| 7 | `FootIK.rayFilter` | Returns empty filter on non-Instance character before descendants. | `3f81dbfd9` | TEST ONLY |
| 8 | `MoveStride.restore` | Returns on non-table entry before writeBase checks. | `3f81dbfd9` | TEST ONLY |
| 9 | `MoveStride.writeLeg` | Sanitizes offset and lifted before anchor arithmetic and legDirection. | `3f81dbfd9` | TEST ONLY |
| 10 | `StancePoseRunner.applyPose` | Returns on non-table pose row before joints. | `24fb516fd` | TEST ONLY |
| 11 | `StancePoseRunner.restorePose` | Returns on non-table entry before iterating wrote. | `24fb516fd` | TEST ONLY |
| 12 | `StancePoseRunner.findJoints` | Returns empty table on non-Instance character before descendants. | `24fb516fd` | TEST ONLY |
| 13 | `StancePoseRunner.readStance` | Returns stand on non-Instance character before attribute reads. | `24fb516fd` | TEST ONLY |
| 14 | `PlayerMoves.paramsFor` | Normalizes non-Instance character to nil and uses an empty filter. | `24fb516fd` | TEST ONLY |
| 15 | `MoveClip.warpPhase` | Converts numeric-string phase before finite guard, keeps huge reduction. | `24fb516fd` | TEST ONLY |
| 16 | `SprintWind.pointOffset` | Sanitizes ring height/front/side/back through ringNumber before Vector3. | `70cc25629` | TEST ONLY |
| 17 | `SprintWind.pointEmission` | Treats non-table ring as empty table before reading frontEmit. | `70cc25629` | TEST ONLY |
| 18 | `PlayerMoves.forwardHeld` | Returns false on non-Instance hum before MoveDirection read. | `24fb516fd` | TEST ONLY |
| 19 | `PlayerMoves.sprintAllowed` | Returns true on non-Instance hum before camera and MoveDirection reads. | `24fb516fd` | TEST ONLY |
| 20 | `SprintWind.setGaleRate` | Resets non-boolean on flag to false before emitter Rate writes. | `70cc25629` | TEST ONLY |

## Round details

### Rounds 01-02, 04-09 - Parkour, Landing, FootIK and MoveStride

**New in pass 46:** `Parkour.step` normalizes non-boolean boost and dive flags; `Landing.died` guards player and character Instance; `Landing.effect` normalizes non-string tier; `FootIK.stop` and `rayFilter` guard non-Instance character; `MoveStride.restore` guards non-table entry; `MoveStride.writeLeg` sanitizes offset and lifted. **Verified:** TEST ONLY; tests failed first then passed; BETA and map copies byte-identical; `BASELINE OK`. Fix commit `3f81dbfd9`. Proof `round-01`, `round-02`, `round-04` to `round-09`.

### Rounds 03, 10-15, 18-19 - StancePoseRunner, MoveClip and PlayerMoves

**New in pass 46:** `StancePoseRunner.applyPose` guards non-table row; `restorePose` guards non-table entry; `findJoints` and `readStance` guard non-Instance character; `PlayerMoves.writeAttributes`, `forwardHeld` and `sprintAllowed` guard non-Instance hum; `paramsFor` normalizes non-Instance character and uses an empty filter; `MoveClip.warpPhase` converts numeric-string phase. **Verified:** TEST ONLY; tests failed first then passed; BETA and map copies byte-identical; `BASELINE OK`. Fix commit `24fb516fd`. Proof `round-03`, `round-10` to `round-15`, `round-18`, `round-19`.

### Rounds 16-17, 20 - SprintWind

**New in pass 46:** `SprintWind.pointOffset` sanitizes ring fields with `ringNumber`; `pointEmission` guards non-table ring; `setGaleRate` normalizes non-boolean on flag. **Verified:** TEST ONLY; tests failed first then passed; BETA and map copies byte-identical; `BASELINE OK`. Fix commit `70cc25629`. Proof `round-16`, `round-17`, `round-20`.

## Close-out

- **Commits:** own-lane `r6_audit_round18` pin fix `3e8eae579`; claim `b671b3d57`; fix commits `3f81dbfd9` (rounds 01-02, 04-09), `24fb516fd` (rounds 03, 10-15, 18-19), `70cc25629` (rounds 16-17, 20); proofs/ledger/board `63e306855`; own-lane `test_sprint_wind` pointOffset pin fix `650212be2`. Docs `docs/MOVEMENT-AUDIT-PASS46.md`; proofs `captures/movement-audit-pass46/round-01..20`; 20 `movement pass 46` TEST ONLY ledger rows; 4 Central-time board headings plus the claim heading.
- **Checks:** all 20 tests failed first on old source (`Ran 40 tests in 2.835s FAILED (failures=19, errors=1)`; replacement round 14 failed first separately on old source); pass 46 focused `Ran 40 tests in 2.911s OK`; movement pass suite `Ran 1234 tests in 63.246s OK (skipped=141)`; `r6_audit` set `OK (skipped=9)`; `test_sprint_wind` after pin fix `Ran 11 tests OK`; `BASELINE OK`; `QUEUE OK`; proof ledger `PLAY FRAME: 0; PC ONLY: 4; TEST ONLY: 3156`; nine BETA/map pairs byte-identical. Full suite before the `test_sprint_wind` pin fix `Ran 6486 tests in 136.987s FAILED (failures=7, skipped=1836)`: 1 own-lane stale pin `test_sprint_wind` cleared by `650212be2` (rerun 11 OK; full suite not rerun); remaining 2 count mirror (README and progress feed mismatch with suite 6486) plus 4 outside-lane failures (`test_map_pass3_round7` teleport data, `test_pickaxe_pass335` round 19 board heading, `test_world_pass7_round12` ground ray flags, `test_world_pass9_round16` TalkBox savedWalk fallback). `maintain.py --write` not run because suite is not green; count mirror not written. Outside-lane failures noted, not edited.
- **Open / Lock / Play:** `SAVE-LOCK.md` read only, untouched. No save, no publish, **0 Studio Play frames**, all 20 rounds `TEST ONLY`. Real Studio Play proof on TahaLaptop against Master's clips 8865 to 8868 is owed (one real proof is enough); per-round Play checks are in each proof report. Outside-lane failures and the count mirror remain for their owners.
