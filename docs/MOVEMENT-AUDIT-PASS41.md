# Movement audit pass 41 (repo side, R6, TEST ONLY)

Pass 39 was already closed on newest `origin/main` when this cycle fetched (`docs/MOVEMENT-AUDIT-PASS39.md`, fix commits `ed7597ed7`, `761efb719`, `13e1aee51`), so this cycle first renumbered its draft pass 39 to pass 40; before push another lane claimed movement pass 40 round 1 on newest `origin/main` (`133a9796c`), so this cycle renumbered again from pass 40 to **pass 41** and did not overwrite pass 39 or pass 40 or passes 1 to 38. Overlapping origin pass 39 fixes were kept: `PlayerMoves.writeAttributes` finite/negative speed and `PlayerMoves.writeStamina` boolean exhausted/sprinting publish. Draft round 20 (`writeStamina` boolean flags) overlapped pass 39 round 20, so it was replaced with a fresh `MovePoseRunner.turn` stored `headingSigned` guard; draft round 14 kept only its fresh type-before-`tonumber` guard, merged with origin pass 39's finite/negative check. This pass adds **20 fresh rounds, rounds 1 to 20**, each with a test that failed first on old source, a real fix, a passing focused test, proof under `captures/movement-audit-pass41/round-NN/`, a `TEST ONLY` ledger row, a Central-time `FROM: BUCK` claim-holds heading on `BOARD-BUFFY.md`, and a push to `main`.

**Scope:** walk, sprint, jump, crouch/crawl, slide, roll, vault, dash, wall run (J dash, L boost), backward and strafing, boost/Gale, judged against Master's MP4 clips 8865 to 8868 (lean into turn, knee lift, stride, planted feet, reversal). All 20 rounds stay **TEST ONLY**, **0 Studio Play frames**; real Studio Play proof on TahaLaptop is owed for every round (one real proof is enough). No save, no publish; `SAVE-LOCK.md` read only; Boofy's 13 read-only files and map, pickaxe, HUD and lighting files untouched. Stock R6 body, joint `C0` only, never `Right Shoulder.Transform`, no R15. Sprint wind stays simple side air lines; light landings, no screen shake. Owner calls unchanged: sprint lean number, `BACKWARD_DOT = -0.2`, turn bank off. BETA and map copies byte-identical for `MoveClip`, `MovePose`, `Landing`, `FootDust`, `MovePoseRunner`, `PlayerMoves`; earlier pinned `MovePoseRunner` line count 735 and lines kept.

**Freshness:** passes 1 to 39 guarded numeric ranges, finite checks, table shapes, non-Instance arguments, BasePart rig parts, clip pose types, `Parkour`, `FootIK`, `FootDust.showCrater`/`protectUntil`, `MoveFeel`, `MoveStride`, `SprintWind`, `Locomotion`, and pass 39's `MovePose.easeLift`/`easePose`, `MoveClip.directionFor`/`settleScale`, `Parkour.unit`/`step`, `MoveFeel.clear`/`r6Shoulders`, `FootDust.step` wasAir and root height, `FootIK.step`, `MoveStride.stanceAllows`, `SprintWind.movementDirection`, `Locomotion.report`, `PlayerMoves.writeAttributes` finite speed, `writeParkour` and `writeStamina` boolean publish. Pass 41 adds new type guards before `tonumber`/arithmetic: `MoveClip.pose` `dir.hip`/`dir.shoulder`/`dir.swing`/`dir.lean`; `MovePose.step` `input.speed`/`input.moveX`/`input.moveZ` and `axisStep` `dt`; `FootDust.playStep` stored `pitch` and `step` stored `phase`; `MovePoseRunner.easeFov` `HG_SprintBurst` attribute and stored `outSprint`, `turn` move operands and stored `headingSigned`; `PlayerMoves.writeAttributes` non-number speed type before `tonumber`, `stepSprint` `plan.lift`/`plan.climbForward`, vault start `dir.x`/`dir.z`, and `writeStamina` non-table `stamina`.

## Round table

| round | owner area | what round does new | fix commit | proof |
| --- | --- | --- | --- | --- |
| 1 | `MoveClip.pose` | Guards `dir.hip` type before `tonumber`. | `938fa33b2` | TEST ONLY |
| 2 | `MoveClip.pose` | Guards `dir.shoulder` type before `tonumber`. | `938fa33b2` | TEST ONLY |
| 3 | `MoveClip.pose` | Guards `dir.swing` type before `tonumber`. | `938fa33b2` | TEST ONLY |
| 4 | `MoveClip.pose` | Guards `dir.lean` type before `tonumber`. | `938fa33b2` | TEST ONLY |
| 5 | `MovePose.step` | Guards `input.speed` type before `tonumber`. | `938fa33b2` | TEST ONLY |
| 6 | `MovePose.step` | Guards `input.moveX` type before `tonumber`. | `938fa33b2` | TEST ONLY |
| 7 | `MovePose.step` | Guards `input.moveZ` type before `tonumber`. | `938fa33b2` | TEST ONLY |
| 8 | `MovePose.axisStep` | Guards `dt` type before `tonumber`. | `938fa33b2` | TEST ONLY |
| 9 | `FootDust.playStep` | Guards stored `state.pitch` type before `tonumber`. | `f8bde01f1` | TEST ONLY |
| 10 | `FootDust.step` | Guards stored `state.phase` type before `tonumber`. | `f8bde01f1` | TEST ONLY |
| 11 | `MovePoseRunner.easeFov` | Guards `HG_SprintBurst` attribute type before `tonumber`. | `298feb9ea` | TEST ONLY |
| 12 | `MovePoseRunner.easeFov` | Guards stored `state.outSprint` type before target arithmetic. | `298feb9ea` | TEST ONLY |
| 13 | `MovePoseRunner.turn` | Guards `moveX`/`moveZ` operands before arithmetic. | `298feb9ea` | TEST ONLY |
| 14 | `PlayerMoves.writeAttributes` | Guards non-number speed type before `tonumber`; merged with origin pass 39 finite/negative speed check. | `8ce7b55af`, merge `58e3dc94` | TEST ONLY |
| 15 | `PlayerMoves.stepSprint` | Guards `plan.lift` type before climb arithmetic. | `8ce7b55af` | TEST ONLY |
| 16 | `PlayerMoves.stepSprint` | Guards `plan.climbForward` type before climb arithmetic. | `8ce7b55af` | TEST ONLY |
| 17 | `PlayerMoves` vault start | Guards `dir.x` type and finiteness before store. | `8ce7b55af` | TEST ONLY |
| 18 | `PlayerMoves` vault start | Guards `dir.z` type and finiteness before store. | `8ce7b55af` | TEST ONLY |
| 19 | `PlayerMoves.writeStamina` | Replaces non-table stamina with safe default table before field reads. | `8ce7b55af` | TEST ONLY |
| 20 | `MovePoseRunner.turn` | Guards stored `runner.headingSigned` type, numeric string and finiteness before heading arithmetic. | merge `58e3dc94` | TEST ONLY |

## Round details

### Rounds 01 to 04 - `MoveClip.pose` direction fields
**New in pass 41:** `MoveClip.pose` guards `dir.hip`, `dir.shoulder`, `dir.swing` and `dir.lean` types before `tonumber`, so a table or boolean bad direction field never errors and reads as the neutral value.
**Verified:** TEST ONLY; tests `scripts/test/test_movement_pass40_round01.py` to `round04.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `BASELINE OK`. Fix commit `938fa33b2`. Proof `captures/movement-audit-pass40/round-01` to `round-04`.

### Rounds 05 to 08 - `MovePose.step` inputs and `axisStep` dt
**New in pass 41:** `MovePose.step` guards `input.speed`, `input.moveX` and `input.moveZ` types before `tonumber`; `MovePose.axisStep` guards `dt` before `tonumber`.
**Verified:** TEST ONLY; tests `round05.py` to `round08.py` failed first then passed; BETA and map copy byte-identical; `BASELINE OK`. Fix commit `938fa33b2`. Proof `round-05` to `round-08`.

### Rounds 09 to 10 - `FootDust` stored pitch and phase
**New in pass 41:** `FootDust.playStep` guards stored `state.pitch` and `FootDust.step` guards stored `state.phase` before `tonumber`.
**Verified:** TEST ONLY; tests `round09.py`, `round10.py` failed first then passed; BETA and map copy byte-identical; `BASELINE OK`. Fix commit `f8bde01f1`. Proof `round-09`, `round-10`.

### Rounds 11 to 13 - `MovePoseRunner` easeFov and turn
**New in pass 41:** `easeFov` guards `HG_SprintBurst` attribute and stored `state.outSprint`; `turn` guards `moveX` and `moveZ` operands. Same-line prefix guards keep old pinned substrings and the 735-line `MovePoseRunner` pin (`local target = ...` stays its own line).
**Verified:** TEST ONLY; tests `round11.py` to `round13.py` failed first then passed; BETA and map copy byte-identical; `BASELINE OK`. Fix commit `298feb9ea`. Proof `round-11` to `round-13`.

### Rounds 14 to 19 - `PlayerMoves` speed, climb, vault and stamina
**New in pass 41:** `writeAttributes` guards non-number speed type before `tonumber` (merged with origin pass 39's `or speed < 0` and finite check); `stepSprint` guards `plan.lift` and `plan.climbForward`; vault start guards `dir.x`/`dir.z` type and finiteness; `writeStamina` replaces non-table stamina with a safe default table before reading fields.
**Verified:** TEST ONLY; tests `round14.py` to `round19.py` failed first then passed after the fix; BETA and map copy byte-identical; `BASELINE OK`. Fix commit `8ce7b55af`; merge conflict with origin pass 39 speed guard resolved in `58e3dc94`. Proof `round-14` to `round-19`.

### Round 20 - `MovePoseRunner.turn` stored `headingSigned`
**New in pass 41:** replaces the overlapping writeStamina flags draft after pass 39 closed; `turn` guards stored `runner.headingSigned` type, numeric string and finiteness on the preceding line before heading arithmetic.
**Verified:** TEST ONLY; old source failed first (`FAILED (failures=1)`), then passed after the fix; BETA and map copy byte-identical; `BASELINE OK`. Fix commit `58e3dc94` (merge carrying the fresh guard). Proof `round-20`.

## Close-out

- **Merge / renumber:** pass 39 was closed by another lane on origin/main (`c69f70a86` fetched); draft fixes/proofs were renamed from pass 39 to pass 40 in `937162367`, origin pass 39 tests/proofs/doc kept, merge `58e3dc941b9744920a0c2d0543b2986abfb59fc2` carried the merged speed guard and fresh round 20 guard. Before push another lane claimed movement pass 40 round 1 on newest origin/main (`133a9796c`), so draft pass 40 was renamed to pass 41 in `8d46966d` without overwriting pass 40. Landing pass 36/37 guards reverted by the earlier origin world pass 13 merge were restored in `6b213e61` keeping the world pass 13 character guard; origin world pass 13 close later restored the same guards, so final `Landing.luau` matches origin and pass 37 rounds 12/18/19/20 pass.
- **Checks:** pass 41 focused `Ran 40 tests in 2.784s OK`; origin pass 39 focused `Ran 40 tests OK`; origin pass 40 round 1 focused OK; movement pass suite after final merge `Ran 1074 tests in 51.550s OK (skipped=141)`; `BASELINE OK`; `QUEUE OK`; proof ledger `PLAY FRAME: 0 rows; PC ONLY: 4 rows; TEST ONLY: 2936 rows`; six BETA/map pairs byte-identical. Full suite on the tree after the first origin merge (before world pass 14, pickaxe 43 and origin pass 40 claim merges) `Ran 6142 tests in 126.438s FAILED (failures=9, skipped=1836)`: 0 pass 41, pass 39 or movement failures; 2 count mirror (README and progress feed say 6102, suite holds 6142) plus 7 outside-lane failures (`test_map_pass26_round1`, `round2`, `round3`, `round20`, `test_map_pass4_round6`, `test_stamina`, `test_world_pass3_round19`). `maintain.py --write` not run because the suite is not green; count mirror not written. This cycle's full suite before the first origin merge was `Ran 6063 tests in 123.615s FAILED (failures=12, skipped=1836)` with the same outside-lane causes plus map pass 25 rounds 19/20, map pass 3 round 3 and npc pass 9 round 2 (all cleared or changed by origin merge).
- **Later origin merges:** second merge `e47e1c6a` (world pass 14, including Landing) merged cleanly; rechecked focused pass 41 40 OK, pass 39 40 OK, pass 37 40 OK, world pass 14 40 OK, movement suite 1072 OK (skipped 141), BASELINE OK, ledger PLAY FRAME 0 / PC ONLY 4 / TEST ONLY 2936, queue OK. Third merge `ac2813f9` (origin movement pass 40 round 1, `133a9796c`) kept origin pass 40's `MovePose.step` numeric-string yaw guard together with our pass 41 `input.speed` guard; rechecked pass 41 40 OK, origin pass 40 round 1 OK, pass 39 40 OK, movement suite 1074 OK (skipped 141), BASELINE OK, ledger unchanged PLAY FRAME 0 / PC ONLY 4 / TEST ONLY 2936, queue OK. Full suite not rerun after these later merges; focused checks logged in `captures/movement-audit-pass41/final-check/checks.log`.
- **Fourth origin merge:** Fourth origin merge `65a2183b` (pickaxe 43 close, docs/proofs/ledger/queue/handoff only, no movement source) kept both lanes' ledger rows and queue entries; rechecked pass 41 40 OK, origin pass 40 round 1 OK, BASELINE OK, ledger PLAY FRAME 0 / PC ONLY 4 / TEST ONLY 2936, queue OK.
- **Open / Lock / Play:** `SAVE-LOCK.md` read only, untouched. No save, no publish, **0 Studio Play frames**, all 20 rounds `TEST ONLY`. Real Studio Play proof on TahaLaptop against Master's clips 8865 to 8868 is owed (one real proof is enough); per-round Play checks are in each proof report. Outside-lane failures were noted, not edited.
