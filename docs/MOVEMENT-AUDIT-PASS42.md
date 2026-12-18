# Movement audit pass 42 (repo side, R6, TEST ONLY)

Pass 42 was free on newest `origin/main` at `6aafa6677` when this cycle pulled, so this cycle claimed pass 42 and did not overwrite passes 1 to 41 (including origin pass 39 and pass 40). This pass adds **20 fresh rounds, rounds 1 to 20**, each with a test that failed first on old source, a real fix, a passing focused test, proof under `captures/movement-audit-pass42/round-NN/`, a `TEST ONLY` ledger row, a Central-time `FROM: BUCK` claim-holds heading on `BOARD-BUFFY.md`, and a push to `main`.

**Scope:** walk, sprint, jump, crouch/crawl, slide, roll, vault, dash, wall run (J dash, L boost), backward and strafing, boost/Gale, judged against Master's MP4 clips 8865 to 8868 (lean into turn, knee lift, stride, planted feet, reversal). All 20 rounds stay **TEST ONLY**, **0 Studio Play frames**; real Studio Play proof on TahaLaptop is owed for every round (one real proof is enough). No save, no publish; `SAVE-LOCK.md` read only; Boofy's 13 read-only files and map, pickaxe, HUD and lighting files untouched. Stock R6 body, joint `C0` only, never `Right Shoulder.Transform`, no R15. Sprint wind stays simple side air lines; light landings, no screen shake. Owner calls unchanged: sprint lean number, `BACKWARD_DOT = -0.2`, turn bank off. BETA and map copies byte-identical for `MoveClip`, `SprintStamina`, `MovePoseRunner`, `PlayerMoves`, `FootDust`, `MoveFeel`, `Landing` and `FootIK`; earlier pinned `MovePoseRunner` line count 735 and lines kept.

**Freshness:** passes 1 to 41 guarded numeric ranges, finite checks, table shapes, non-Instance arguments, BasePart rig parts, clip pose types, `Parkour`, `FootIK`, `FootDust`, `MoveFeel`, `MoveStride`, `SprintWind`, `Locomotion`, pass 39 and pass 40/41's `MoveClip.pose` dir fields, `MovePose` inputs/yaw, `MovePoseRunner` easeFov/turn/headingSigned, `PlayerMoves` speed/climb/vault/stamina and `FootDust` pitch/phase. Pass 42 adds new type guards before `tonumber`/attribute reads/arithmetic: `MoveClip.upgradePose` `dir.speed`/`dir.lat`; `SprintStamina.step` `dt`/stored value/stored pause and `spend` `dt`/`multiplier`/stored value; `MovePoseRunner.stepLiftTarget` speed/moveX/moveZ, `publishFeel` moveX/moveZ, `watchPlayer` `HG_AttachCount` and `tick` `HG_DoubleJumpAt`; `PlayerMoves.stepSprint` `dt`; `FootDust.step` stored `airTime` in the air branch; `MoveFeel.armFrame` `dt`; `Landing.landed` non-Instance player; `FootIK.step` stored per-leg Weight. Own-lane stale pins cleared: `test_movement_pass20` updated to the new `HG_DoubleJumpAt` line (source commit `44d0bb5d`); `test_movement_pass24` handoff check now reads `docs/MOVEMENT-AUDIT-PASS24.md` after a docs refresh trimmed old handoff entries (source commit `e6a66854`).

## Round table

| round | owner area | what round does new | fix commit | proof |
| --- | --- | --- | --- | --- |
| 1 | `MoveClip.upgradePose` | Guards `dir.speed` type before `tonumber`. | `3f0e1140` | TEST ONLY |
| 2 | `MoveClip.upgradePose` | Guards `dir.lat` type before `tonumber`. | `3f0e1140` | TEST ONLY |
| 3 | `SprintStamina.step` | Guards `dt` type before `tonumber`. | `3f0e1140` | TEST ONLY |
| 4 | `SprintStamina.step` | Guards stored `state.value` type before `tonumber`. | `3f0e1140` | TEST ONLY |
| 5 | `SprintStamina.step` | Guards stored `state.pause` type before `tonumber`. | `3f0e1140` | TEST ONLY |
| 6 | `SprintStamina.spend` | Guards `dt` type before `tonumber`. | `3f0e1140` | TEST ONLY |
| 7 | `SprintStamina.spend` | Guards `multiplier` type before `tonumber`. | `3f0e1140` | TEST ONLY |
| 8 | `SprintStamina.spend` | Guards stored `state.value` type before `tonumber`. | `3f0e1140` | TEST ONLY |
| 9 | `MovePoseRunner.stepLiftTarget` | Guards `speed` type before `tonumber`. | `44d0bb5d` | TEST ONLY |
| 10 | `MovePoseRunner.stepLiftTarget` | Guards `moveX` type before `tonumber`. | `44d0bb5d` | TEST ONLY |
| 11 | `MovePoseRunner.stepLiftTarget` | Guards `moveZ` type before `tonumber`. | `44d0bb5d` | TEST ONLY |
| 12 | `MovePoseRunner.publishFeel` | Guards `moveX` type before `tonumber`. | `44d0bb5d` | TEST ONLY |
| 13 | `MovePoseRunner.publishFeel` | Guards `moveZ` type before `tonumber`. | `44d0bb5d` | TEST ONLY |
| 14 | `MovePoseRunner.watchPlayer` | Guards `HG_AttachCount` attribute type before `tonumber`. | `44d0bb5d` | TEST ONLY |
| 15 | `PlayerMoves.stepSprint` | Guards `dt` type before `tonumber`. | `44d0bb5d` | TEST ONLY |
| 16 | `FootDust.step` | Guards stored `state.airTime` before the air branch add. | `a14aec22` | TEST ONLY |
| 17 | `MoveFeel.armFrame` | Guards `dt` type before `tonumber`. | `a14aec22` | TEST ONLY |
| 18 | `Landing.landed` | Rejects a non-Instance player before attribute reads. | `3f0e1140` | TEST ONLY |
| 19 | `MovePoseRunner.tick` | Guards `HG_DoubleJumpAt` attribute type before `tonumber`. | `44d0bb5d` | TEST ONLY |
| 20 | `FootIK.step` | Guards stored per-leg Weight type before `tonumber`. | `a14aec22` | TEST ONLY |

## Round details

### Rounds 01 to 08 and 18 - shared modules
**New in pass 42:** `MoveClip.upgradePose` guards `dir.speed`/`dir.lat`; `SprintStamina.step` guards `dt`/stored value/stored pause; `SprintStamina.spend` guards `dt`/`multiplier`/stored value; `Landing.landed` rejects a non-Instance player before character and attribute checks. Same-line prefixes keep earlier pass substring pins intact.
**Verified:** TEST ONLY; tests `round01.py` to `round08.py` and `round18.py` failed first on old source then passed; BETA and map copies byte-identical; `BASELINE OK`. Fix commit `3f0e1140`. Proof `round-01` to `round-08`, `round-18`.

### Rounds 09 to 15 and 19 - client runner and controls
**New in pass 42:** `MovePoseRunner.stepLiftTarget` guards speed/moveX/moveZ; `publishFeel` guards moveX/moveZ; `watchPlayer` guards `HG_AttachCount`; `tick` guards `HG_DoubleJumpAt`; `PlayerMoves.stepSprint` guards `dt`. Pass 20 exact line pin updated to the new double-jump guard; `MovePoseRunner` stays 735 lines.
**Verified:** TEST ONLY; tests `round09.py` to `round15.py`, `round19.py` failed first then passed; BETA and map copies byte-identical; `BASELINE OK`. Fix commit `44d0bb5d`. Proof `round-09` to `round-15`, `round-19`.

### Rounds 16, 17 and 20 - dust, feel and foot planting
**New in pass 42:** `FootDust.step` guards stored `airTime` before the air branch add; `MoveFeel.armFrame` guards `dt`; `FootIK.step` guards stored per-leg Weight before `tonumber`.
**Verified:** TEST ONLY; tests `round16.py`, `round17.py`, `round20.py` failed first then passed; BETA and map copies byte-identical; `BASELINE OK`. Fix commit `a14aec22`. Proof `round-16`, `round-17`, `round-20`.

## Close-out

- **Commits:** fix commits `3f0e1140` (rounds 1-8,18), `44d0bb5d` (rounds 9-15,19 plus pass 20 pin), `a14aec22` (rounds 16,17,20); proofs/ledger/board `33b91ef7`; origin merge `d6a69f93` (pickaxe pass 44 and origin stale-pin/mirror sync; both lanes' board and ledger kept); own-lane stale pin fix `e6a66854`. Docs `docs/MOVEMENT-AUDIT-PASS42.md`; proofs `captures/movement-audit-pass42/round-01..20`; 20 `movement pass 42` TEST ONLY ledger rows; 4 Central-time board headings.
- **Checks:** pass 42 focused `Ran 40 tests in 2.750s OK`; movement pass suite after merge and stale-pin fix `Ran 1114 tests in 53.973s OK (skipped=141)`; `BASELINE OK`; `QUEUE OK`; proof ledger `PLAY FRAME: 0 rows; PC ONLY: 4 rows; TEST ONLY: 3016 rows`; eight BETA/map pairs byte-identical. Full suite on merged tree `Ran 6283 tests in 128.353s FAILED (failures=6, errors=1, skipped=1836)`: 0 movement/pass 42 failures; 2 count mirror (README and progress feed say 6243, suite holds 6283) plus outside-lane failures/error `test_ore_grades`, `test_pickaxe_pass9_round15`, `test_pickaxe_pass42_round16`, `test_pickaxe_pass43_round19`, `test_pickaxe_retime`. `maintain.py --write` not run because the suite is not green; count mirror not written. Outside-lane failures noted, not edited.
- **Open / Lock / Play:** `SAVE-LOCK.md` read only, untouched. No save, no publish, **0 Studio Play frames**, all 20 rounds `TEST ONLY`. Real Studio Play proof on TahaLaptop against Master's clips 8865 to 8868 is owed (one real proof is enough); per-round Play checks are in each proof report. Outside-lane failures and the count mirror remain for their owners.
