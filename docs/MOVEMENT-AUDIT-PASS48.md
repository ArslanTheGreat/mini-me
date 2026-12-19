# Movement audit pass 48 (repo side, R6, TEST ONLY)

Pass 47 was already closed on newest `main` (`e32fa8b68`). Pass 48 was free, so this cycle claimed it in `BOARD-BUFFY.md` (`b06bfd3a9`, 2026-12-18 00:31 Central) and kept passes 1 to 47 untouched. It adds **20 fresh rounds, rounds 1 to 20**, each with a test that failed first on old source, a real fix, a passing focused test, proof under `captures/movement-audit-pass48/round-NN/`, a `movement pass 48` `TEST ONLY` ledger row, a Central-time `FROM: BUCK` claim-holds heading on `BOARD-BUFFY.md`, and a push to `main`.

**Scope:** walk, sprint, jump, crouch/crawl, slide, roll, vault, dash, wall run, backward and strafing, boost/Gale, judged against Master's MP4 clips 8865 to 8868 (lean into turn, knee lift, stride, planted feet, reversal). All 20 rounds stay **TEST ONLY**, **0 Studio Play frames**; real Studio Play proof on TahaLaptop against clips 8865 to 8868 is owed (one real proof is enough). No save, no publish; `SAVE-LOCK.md` read only; Boofy's 13 read-only files and map, pickaxe, HUD and lighting files untouched; no HUD faults to log. Stock R6 body, joint `C0` only, never `Right Shoulder.Transform`, no R15. Sprint wind stays simple side air lines; light landings, no screen shake. Eight BETA/map pairs byte-identical: `StancePoseRunner`, `MoveStride`, `FootDust`, `Landing`, `PlayerMoves`, `MoveFeel`, `SprintWind` and `GaleWind`. Earlier pinned `MovePoseRunner` 735 lines and the four baseline items untouched.

**Freshness:** passes 1 to 47 guarded numeric ranges, finite checks, table shapes, Instance arguments, clip pose types, rig parts, `Parkour` jump/dash/stance/move/boost/dive, `MovePose` ease/turn/lean/stride/tuck, `MoveClip` pose/stride/settle/warp, `Landing` classify/damage/flash/countDeath/died/effect/landed, `FootDust` root/position/crossed/contactFrames/step flags/isHard/landingSurface/num/seq/puff/chunks, `FootIK` start/step/plan/stop/rayFilter, `MoveStride` publish/restore/writeLeg axes/offset/lifted/entry, `StancePoseRunner` row fields/capture/readStance trim/restorePose entry/findJoints/pivotRotate/publish entry, `MoveFeel` clipPitch/forgetCharacter/armFrame root, `Locomotion` build/watch/report/pick, `SprintWind` pointOffset/ring/emission/gale flag/movementDirection vectors, `SprintBar` finiteNumber and `PlayerMoves` forward/stamina/write/params/probe/vault dir guards. Pass 48 adds 20 new edges: `StancePoseRunner.applyPose` missing entry/joints/baseC0/wrote tables, `restorePose` partial entry fields and `publish` non-Instance character; `MoveStride.legAnchor` non-CFrame C0/C1, `restore` missing joints/baseC0 and `writeLeg` missing joints/baseC0/anchors tables; `FootDust.landed`, `showCrater` and `step` non-Instance `player.Character`; `Landing.start` watch non-Instance character and non-BasePart root, plus `Landing.client` CharacterAdded non-Instance character; `PlayerMoves` JumpRequest non-Instance character and non-BasePart root, `stepSprint` non-Instance character, non-BasePart root and non-table `parkour.dir`; `MoveFeel.armFrame` non-Instance character; `SprintWind.movementDirection` non-BasePart root; `GaleWind.play` non-Instance character. No own-lane stale pins were met; the full movement suite is green.

## Round table

| round | owner area | what round does new | fix commit | proof |
| --- | --- | --- | --- | --- |
| 1 | `StancePoseRunner.applyPose` | Requires table entry, joints, baseC0 and wrote before indexing. | `81e91b44a` | TEST ONLY |
| 2 | `StancePoseRunner.restorePose` | Requires table wrote, joints and baseC0 before pairs. | `81e91b44a` | TEST ONLY |
| 3 | `StancePoseRunner.publish` | Returns on non-Instance entry.character before metrics and attributes. | `81e91b44a` | TEST ONLY |
| 4 | `MoveStride.legAnchor` | Requires CFrame C0 and C1 before multiplying. | `a5b791c12` | TEST ONLY |
| 5 | `MoveStride.restore` | Requires table joints and baseC0 before indexing. | `a5b791c12` | TEST ONLY |
| 6 | `MoveStride.writeLeg` | Requires table joints, baseC0 and anchors before indexing. | `a5b791c12` | TEST ONLY |
| 7 | `FootDust.landed` | Clears non-Instance player.Character before FindFirstChild. | `3e7fd284b` | TEST ONLY |
| 8 | `FootDust.showCrater` | Clears non-Instance player.Character before FindFirstChild and throwChunks. | `3e7fd284b` | TEST ONLY |
| 9 | `FootDust.step` | Clears non-Instance player.Character before FindFirstChildOfClass. | `3e7fd284b` | TEST ONLY |
| 10 | `Landing.start watch` | Returns on non-Instance char before detach and WaitForChild. | `62bea8f1d` | TEST ONLY |
| 11 | `Landing.start watch` | Returns on non-BasePart root before Position and velocity reads. | `62bea8f1d` | TEST ONLY |
| 12 | `Landing.client` | Returns on non-Instance CharacterAdded char before WaitForChild. | `62bea8f1d` | TEST ONLY |
| 13 | `PlayerMoves JumpRequest` | Clears non-Instance character before FindFirstChildOfClass. | `647c98ddd` | TEST ONLY |
| 14 | `PlayerMoves JumpRequest` | Clears non-BasePart root before velocity and jump write. | `647c98ddd` | TEST ONLY |
| 15 | `PlayerMoves.stepSprint` | Clears non-Instance character before FindFirstChild and root checks. | `647c98ddd` | TEST ONLY |
| 16 | `PlayerMoves.stepSprint` | Clears non-BasePart root before probe, CFrame and velocity reads. | `647c98ddd` | TEST ONLY |
| 17 | `PlayerMoves.stepSprint` | Requires table parkour.dir before copying vault moveInput. | `647c98ddd` | TEST ONLY |
| 18 | `MoveFeel.armFrame` | Clears non-Instance character before Parent and FindFirstChild. | `952cd6962` | TEST ONLY |
| 19 | `SprintWind.movementDirection` | Returns fallback on non-BasePart root before velocity and CFrame. | `e856c3222` | TEST ONLY |
| 20 | `GaleWind.play` | Clears non-Instance character before FindFirstChild and FindFirstChildOfClass. | `13b7bef12` | TEST ONLY |

## Round details

### Rounds 01-06 - StancePoseRunner and MoveStride

**New in pass 48:** `StancePoseRunner.applyPose` guards rule row and then requires table entry, joints, baseC0 and wrote before indexing; `restorePose` guards table entry and then requires table wrote, joints and baseC0 before pairs; `publish` returns on non-Instance entry.character before metrics and attribute writes. `MoveStride.legAnchor` returns zero unless C0 and C1 are CFrames after the Motor6D guard; `restore` returns reset/inactive after entry guard when joints or baseC0 is not a table; `writeLeg` returns after entry/key guard unless joints and baseC0 are tables and anchors is nil or a table. **Verified:** TEST ONLY; tests failed first then passed; BETA and map copies byte-identical; `BASELINE OK`. Fix commits `81e91b44a`, `a5b791c12`. Proof `round-01` to `round-06`.

### Rounds 07-12 - FootDust and Landing

**New in pass 48:** `FootDust.landed`, `showCrater` and `step` clear a non-Instance `player.Character` to nil before FindFirstChild / FindFirstChildOfClass and later root checks; `Landing.start` watch returns on non-Instance character before detach/WaitForChild and on non-BasePart root before Position/velocity; `Landing.client` CharacterAdded callback returns on non-Instance character before WaitForChild. **Verified:** TEST ONLY; tests failed first then passed; BETA and map copies byte-identical; `BASELINE OK`. Fix commits `3e7fd284b`, `62bea8f1d`. Proof `round-07` to `round-12`.

### Rounds 13-17 - PlayerMoves

**New in pass 48:** `PlayerMoves` JumpRequest clears a non-Instance `player.Character` to nil before FindFirstChildOfClass and clears a non-BasePart root to nil before reading and writing jump velocity; `stepSprint` clears a non-Instance character and non-BasePart root before probe, CFrame and velocity reads; `stepSprint` requires `type(parkour.dir) == "table"` before copying the vault direction into moveInput. **Verified:** TEST ONLY; tests failed first then passed; BETA and map copies byte-identical; `BASELINE OK`. Fix commit `647c98ddd`. Proof `round-13` to `round-17`.

### Rounds 18-20 - MoveFeel, SprintWind and GaleWind

**New in pass 48:** `MoveFeel.armFrame` clears a non-Instance `player.Character` to nil before Parent and FindFirstChild checks; `SprintWind.movementDirection` returns the forward fallback on a non-BasePart root before velocity and CFrame reads; `GaleWind.play` clears a non-Instance `player.Character` to nil before FindFirstChild and FindFirstChildOfClass. **Verified:** TEST ONLY; tests failed first then passed; BETA and map copies byte-identical; `BASELINE OK`. Fix commits `952cd6962`, `e856c3222`, `13b7bef12`. Proof `round-18` to `round-20`.

## Close-out

- **Commits:** claim `b06bfd3a9`; fix commits `81e91b44a` (rounds 01-03), `a5b791c12` (rounds 04-06), `3e7fd284b` (rounds 07-09), `62bea8f1d` (rounds 10-12), `647c98ddd` (rounds 13-17), `952cd6962` (round 18), `e856c3222` (round 19), `13b7bef12` (round 20); proofs/ledger/board `82c500da5`; merges of origin/main `aafde6cff`, `8eab03f0d` and `77d141c24` (kept map pass 30/31, pickaxe pass 48/49 claim and both lanes, ledger rows and board headings). Docs `docs/MOVEMENT-AUDIT-PASS48.md`; proofs `captures/movement-audit-pass48/round-01..20`; 20 `movement pass 48` TEST ONLY ledger rows; 4 Central-time board headings plus the claim heading.
- **Checks:** all 20 failed first on old source (`Ran 40 tests in 2.870s FAILED (failures=20)`); focused pass 48 after fixes `Ran 40 tests in 2.991s OK`; movement pass suite `Ran 1314 tests in 71.764s OK (skipped=141)`; `BASELINE OK`; `QUEUE OK`; proof ledger `PLAY FRAME: 0; PC ONLY: 4; TEST ONLY: 3236` before merge, `TEST ONLY: 3256` after map merge and `TEST ONLY: 3296` after final map31/pickaxe49 merge; eight BETA/map pairs byte-identical. Full suite before merge on `82c500da5`: `Ran 6606 tests in 149.861s FAILED (failures=4, skipped=1836)`. Focused pass 48 after first merge on `aafde6cff`: `Ran 40 tests in 2.833s OK`; full suite after first merge: `Ran 6626 tests in 144.793s FAILED (failures=4, skipped=1836)`. Focused pass 48 on final merged `77d141c24`: `Ran 40 tests in 3.031s OK`; final full suite on `77d141c24`: `Ran 6666 tests in 147.350s FAILED (failures=4, skipped=1836)`; the 4 are 2 count mirror failures (README/progress hold 6586 vs suite 6666) plus 2 outside-lane world stale pins (`test_world_pass7_round12` TravelDoors `safeFallback`, `test_world_pass9_round16` TalkBox pcall `savedWalk = speed`). No own-lane failures. `maintain.py --write` not run because suite is not green; count mirror not written, owned by board. Outside-lane failures noted, not edited.
- **Open / Lock / Play:** `SAVE-LOCK.md` read only, untouched. No save, no publish, **0 Studio Play frames**, all 20 rounds `TEST ONLY`. Real Studio Play proof on TahaLaptop against Master's clips 8865 to 8868 is owed (one real proof is enough); per-round Play checks are in each proof report. Outside-lane failures and the count mirror remain for their owners.
