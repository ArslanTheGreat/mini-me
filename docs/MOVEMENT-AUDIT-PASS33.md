# Movement audit pass 33 (repo side, R6, TEST ONLY)

Passes 28, 29, 30, 31 and 32 were already closed on `main` by other chats before this cycle closed (pass 31 fixes `c66aa47d0`, `bb9dd9daf`, `eaffcced9`, `8f3e235f2`, `e30e5f389`; pass 32 rounds 01-20 `d784ea0ae`, `98c486c54`, `a8c6af243`, `b66be9c7e`, `7ae3ac3aa`, `5cf438bf6` included MovePose.alpha/step, MoveClip phase, SprintStamina stored/exhausted, StancePose, Parkour wallNormal/cooldown/fallSpeed, FootIK, MoveFeel root, PlayerMoves stance/climb, FootDust crater, SprintWind root and GaleWind root); they were not overwritten or repeated. World pass 10 round 15 (`95ecb44d2`) guarded `Landing` non-finite numbers. Pass 33 is the next free number. This pass adds **20 fresh rounds, rounds 1 to 20**, each with a test that failed first on old source, a real fix, a passing focused test, proof under `captures/movement-audit-pass33/round-NN/`, a `TEST ONLY` ledger row, a Central-time `FROM: BUCK` claim-holds heading on `BOARD-BUFFY.md`, and a push to `main`.

**Scope:** walk, sprint (Shift), jump, crouch then prone (C), slide, roll, vault, dash, wall run (J dash, L boost), backward and strafing, boost/Gale. Stock R6 body, joint `C0` only, never `Right Shoulder.Transform`. Sprint wind stays a few simple air lines along the sides; hits and landings stay light, no screen shake. All 20 rounds stay **TEST ONLY**, **0 Studio Play frames**; real Studio Play proof on TahaLaptop against Master's MP4 clips 8865 to 8868 is owed for every round. No save, no publish; `SAVE-LOCK.md` read only and not edited; Boofy's 13 read-only files, map/pickaxe files, gait R3 and locked baseline lines untouched. Open owner calls unchanged: sprint lean number, backward sprint block (`BACKWARD_DOT = -0.2`), turn bank (off).

**Freshness:** pass 32 already covered `MovePose.alpha`/`step`, `SprintStamina.step` stored guards and `spend` exhausted flag, `Parkour.step` cooldown entries and fallSpeed, `MoveFeel.armFrame` root, `SprintWind.follow` root BasePart and `GaleWind.play` root BasePart; none of those are repeated here. Pass 33 guards new entries: `MovePose.ease`/`shortest`/`turnToward`/`directionOf` table or boolean operands and `roundProof` value type; `SprintStamina.seconds` value type; `Parkour.step` state.dir fallback, `Parkour.unit` operand types and `input.speed` type, preserving pass 32 cooldown/fallSpeed and pass 31 overflow/step guards; `FootDust.step` infinite Health and BasePart root, `footAt` and `landingSurface` root BasePart; `MoveStride.frame` infinite Health; `SprintWind.follow` finite position layered on the pass 32 root guard; `Landing.classify`/`damage`/`flash` numeric strings and table/boolean operands, plus `Landing.heightFor`; `GaleWind.play` payload.seconds type layered on the pass 32 root guard. Stale pins updated for changed lines: `test_movement_pass24` (Gale seconds, FootDust footAt and landingSurface, Parkour.unit), `test_movement_pass26_round13` (Parkour input.speed), `test_sprint_wind` (follow lookAt position), `test_map_pass12_round17` (Gale seconds).

## Round table

| round | owner area | what round does new | fix commit | proof |
| --- | --- | --- | --- | --- |
| 1 | `MovePose.ease` | treats a table or boolean current/target as 0 before `tonumber` | `77103df9` | TEST ONLY |
| 2 | `Parkour.step` | replaces a non-table, corrupt or zero `state.dir` with the forward fallback | `b23f7509` | TEST ONLY |
| 3 | `MovePose.shortest` | treats a table or boolean from/to as 0 before `tonumber` | `77103df9` | TEST ONLY |
| 4 | `MovePose.turnToward` | treats a table or boolean from/to as 0 before `tonumber` | `77103df9` | TEST ONLY |
| 5 | `FootDust.step` | treats an infinite Humanoid Health as dead | `897647f6` | TEST ONLY |
| 6 | `FootDust.step` | requires the root to be a BasePart | `897647f6` | TEST ONLY |
| 7 | `MoveStride.frame` | treats an infinite Humanoid Health as dead and restores the stock hips | `897647f6` | TEST ONLY |
| 8 | `MovePose.directionOf` | treats a table or boolean moveX/moveZ as 0 before `tonumber` | `77103df9` | TEST ONLY |
| 9 | `SprintWind.follow` | refuses a non-finite root position before `CFrame.lookAt` | `897647f6` | TEST ONLY |
| 10 | `Landing.classify` | accepts a numeric string speed down and rejects table, boolean, NaN or infinite safely | `72afa170` | TEST ONLY |
| 11 | `Landing.damage` | accepts a numeric string speed down and rejects table, boolean, NaN or infinite safely | `72afa170` | TEST ONLY |
| 12 | `Landing.flash` | reads numeric string Health values and rejects table, boolean or non-finite safely | `72afa170` | TEST ONLY |
| 13 | `SprintStamina.seconds` | clears a non-number or non-string `state.value` before `tonumber` | `b23f7509` | TEST ONLY |
| 14 | `MovePose.roundProof` | treats a non-number or non-string value as 0 before `tonumber` | `77103df9` | TEST ONLY |
| 15 | `GaleWind.play` | guards `payload.seconds` type and falls back to `Gale.SECONDS` | `72afa170` | TEST ONLY |
| 16 | `FootDust.footAt` | requires a BasePart root before the root Position fallback | `897647f6` | TEST ONLY |
| 17 | `FootDust.landingSurface` | requires the root to be a BasePart before reading Position | `897647f6` | TEST ONLY |
| 18 | `Parkour.unit` | guards `move.x` and `move.z` operand types before `tonumber` | `b23f7509` | TEST ONLY |
| 19 | `Parkour.step` | guards `input.speed` type before `tonumber` and keeps the base speed fallback | `b23f7509` | TEST ONLY |
| 20 | `Landing.heightFor` | sanitizes speed down before the square | `72afa170` | TEST ONLY |

## Round details

### Round 01 - MovePose.ease
**New in pass 33:** MovePose.ease treats a table or boolean current/target as 0 before tonumber. Pass 28 round 02 guarded non-finite numbers and pinned the tonumber lines.
**Roasted:** A table or boolean current or target errored inside tonumber.
**Fixed:** Added same-line type guards that set current to 0 and target to current for non-number/non-string operands before the pinned tonumber lines, keeping line numbers and baseline.
**Verified:** TEST ONLY. `scripts/test/test_movement_pass33_round01.py` failed first then passed; BETA and map copy byte-identical; `BASELINE OK`. Fix commit `77103df9`. Proof under `captures/movement-audit-pass33/round-01/`.
**Play check:** Turn and ease through walk, sprint and slide poses; pose easing stays smooth at normal frame times. Check in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 02 - Parkour.step state.dir
**New in pass 33:** Parkour.step replaces a non-table, corrupt or zero state.dir with the forward fallback. Pass 32 did not touch stored state.dir.
**Roasted:** A corrupted stored direction errored on indexing or gave a zero direction.
**Fixed:** step sanitizes state.dir operands with type-guarded tonumber and finite checks, and falls back to `{x=0,z=-1}` on bad or zero vectors.
**Verified:** TEST ONLY. `scripts/test/test_movement_pass33_round02.py` failed first then passed; BETA and map copy byte-identical; `BASELINE OK`. Fix commit `b23f7509`. Proof under `captures/movement-audit-pass33/round-02/`.
**Play check:** Walk, sprint, slide and wall run after a bad stick vector; movement keeps a forward direction and never stalls. Check in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 03 - MovePose.shortest
**New in pass 33:** MovePose.shortest treats a table or boolean from/to as 0 before tonumber. Pass 29 round 01 guarded non-finite numbers and pinned the tonumber lines.
**Roasted:** A table or boolean endpoint errored inside tonumber.
**Fixed:** Added same-line type guards before the pinned tonumber lines, keeping line numbers and baseline.
**Verified:** TEST ONLY. `scripts/test/test_movement_pass33_round03.py` failed first then passed; BETA and map copy byte-identical; `BASELINE OK`. Fix commit `77103df9`. Proof under `captures/movement-audit-pass33/round-03/`.
**Play check:** Turn left and right at walk and sprint; heading differences stay bounded and never error. Check in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 04 - MovePose.turnToward
**New in pass 33:** MovePose.turnToward treats a table or boolean from/to as 0 before tonumber. Pass 29 round 02 guarded non-finite numbers and pinned the tonumber lines.
**Roasted:** A table or boolean endpoint errored inside tonumber.
**Fixed:** Added same-line type guards before the pinned tonumber lines, keeping line numbers and baseline.
**Verified:** TEST ONLY. `scripts/test/test_movement_pass33_round04.py` failed first then passed; BETA and map copy byte-identical; `BASELINE OK`. Fix commit `77103df9`. Proof under `captures/movement-audit-pass33/round-04/`.
**Play check:** Turn left and right at walk and sprint; heading turns stay finite and never error. Check in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 05 - FootDust.step infinite Health
**New in pass 33:** FootDust.step treats an infinite Humanoid Health as dead. Pass 25 round 18 guarded a string or NaN Health only.
**Roasted:** An infinite Health bypassed the dead check and kept dust running.
**Fixed:** Added a separate infinite Health block that resets clock/phase, clears air and stops step sounds before the `<= 0` check.
**Verified:** TEST ONLY. `scripts/test/test_movement_pass33_round05.py` failed first then passed; BETA and map copy byte-identical; `BASELINE OK`. Fix commit `897647f6`. Proof under `captures/movement-audit-pass33/round-05/`.
**Play check:** Kill and respawn the character; foot puffs and step sounds stop at death and resume after respawn. Check in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 06 - FootDust.step root BasePart
**New in pass 33:** FootDust.step requires the root to be a BasePart. Pass 1 round 20 pinned the nil guard.
**Roasted:** A Folder root errored on root.Position.
**Fixed:** Added a separate root `IsA("BasePart")` block after the nil guard that resets state and stops sounds.
**Verified:** TEST ONLY. `scripts/test/test_movement_pass33_round06.py` failed first then passed; BETA and map copy byte-identical; `BASELINE OK`. Fix commit `897647f6`. Proof under `captures/movement-audit-pass33/round-06/`.
**Play check:** Walk and sprint normally; foot dust emits from the stock R6 feet with no error on a bad root. Check in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 07 - MoveStride.frame infinite Health
**New in pass 33:** MoveStride.frame treats an infinite Humanoid Health as dead and restores the stock hips. Pass 16 pinned the finite Health guard only.
**Roasted:** An infinite Health passed the positive check and kept the stride active.
**Fixed:** Added a separate infinite Health block after the pinned guard that calls `restore(state, true)` and returns.
**Verified:** TEST ONLY. `scripts/test/test_movement_pass33_round07.py` failed first then passed; BETA and map copy byte-identical; `BASELINE OK`. Fix commit `897647f6`. Proof under `captures/movement-audit-pass33/round-07/`.
**Play check:** Kill and respawn the character; the stride returns to the stock R6 pose and the hips restore. Check in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 08 - MovePose.directionOf operands
**New in pass 33:** MovePose.directionOf treats a table or boolean moveX/moveZ as 0 before tonumber. Pass 30 round 01 guarded non-finite numbers and pinned the tonumber line.
**Roasted:** A table or boolean stick operand errored inside tonumber.
**Fixed:** Added same-line type guards before the pinned tonumber line, keeping line numbers and baseline.
**Verified:** TEST ONLY. `scripts/test/test_movement_pass33_round08.py` failed first then passed; BETA and map copy byte-identical; `BASELINE OK`. Fix commit `77103df9`. Proof under `captures/movement-audit-pass33/round-08/`.
**Play check:** Walk, sprint, strafe and move backward; direction stays correct and a bad stick vector reads no direction. Check in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 09 - SprintWind.follow position
**New in pass 33:** SprintWind.follow refuses a non-finite root position before CFrame.lookAt. Pass 32 round 19 guarded the root BasePart only.
**Roasted:** A NaN or infinite position reached lookAt and built a bad frame.
**Fixed:** Added a finite position guard after the root BasePart guard and uses the checked position for lookAt; the pass 32 root guard line is preserved.
**Verified:** TEST ONLY. `scripts/test/test_movement_pass33_round09.py` failed first then passed; BETA and map copy byte-identical; `BASELINE OK`. Fix commit `897647f6`. Proof under `captures/movement-audit-pass33/round-09/`.
**Play check:** Sprint with Shift; the few sprint wind air lines stay along the sides and follow the character. Check in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 10 - Landing.classify
**New in pass 33:** Landing.classify accepts a numeric string speed down and rejects table, boolean, NaN or infinite values safely. World pass 10 round 15 guarded non-finite numbers only.
**Roasted:** A numeric string returned the wrong tier while a table or boolean errored or bypassed the check.
**Fixed:** classify converts a number or string operand before the existing finite check, preserving the world pass 10 finite helper and lines.
**Verified:** TEST ONLY. `scripts/test/test_movement_pass33_round10.py` failed first then passed; BETA and map copy byte-identical; `BASELINE OK`. Fix commit `72afa170`. Proof under `captures/movement-audit-pass33/round-10/`.
**Play check:** Jump and land from small and tall heights; the landing tier matches the drop and stays light. Check in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 11 - Landing.damage
**New in pass 33:** Landing.damage accepts a numeric string speed down and rejects table, boolean, NaN or infinite values safely. World pass 10 round 15 guarded non-finite numbers only.
**Roasted:** A numeric string missed the heavy line while a table or boolean errored.
**Fixed:** damage converts a number or string operand before the existing finite check.
**Verified:** TEST ONLY. `scripts/test/test_movement_pass33_round11.py` failed first then passed; BETA and map copy byte-identical; `BASELINE OK`. Fix commit `72afa170`. Proof under `captures/movement-audit-pass33/round-11/`.
**Play check:** Land from small and heavy heights; heavy landings apply light damage only above the heavy line. Check in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 12 - Landing.flash
**New in pass 33:** Landing.flash reads numeric string Health values and rejects table, boolean or non-finite before/after safely. World pass 10 round 15 guarded non-finite numbers only.
**Roasted:** Numeric string Health values dropped the flash while a table or boolean errored.
**Fixed:** flash converts number or string Health operands before the existing finite check, keeping `local drop = before - after`.
**Verified:** TEST ONLY. `scripts/test/test_movement_pass33_round12.py` failed first then passed; BETA and map copy byte-identical; `BASELINE OK`. Fix commit `72afa170`. Proof under `captures/movement-audit-pass33/round-12/`.
**Play check:** Take a heavy landing hit; the light health flash appears only for a real Health drop and never shakes the screen. Check in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 13 - SprintStamina.seconds
**New in pass 33:** SprintStamina.seconds clears a non-number or non-string state.value before tonumber. Pass 29 round 10 guarded non-finite numbers only.
**Roasted:** A table or boolean state.value errored inside tonumber.
**Fixed:** seconds clears a table state.value that is not a number or string before the pinned value read.
**Verified:** TEST ONLY. `scripts/test/test_movement_pass33_round13.py` failed first then passed; BETA and map copy byte-identical; `BASELINE OK`. Fix commit `b23f7509`. Proof under `captures/movement-audit-pass33/round-13/`.
**Play check:** Sprint, pause and read the stamina bar; remaining sprint seconds stay finite and the bar matches. Check in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 14 - MovePose.roundProof value
**New in pass 33:** MovePose.roundProof treats a non-number or non-string value as 0 before tonumber. Pass 31 round 02 guarded scale and pass 32 round 01 guarded alpha dt.
**Roasted:** A table or boolean value errored inside tonumber and blocked pose attribute publishing.
**Fixed:** roundProof clears a value that is not a number or string to 0 before the pinned scaled line.
**Verified:** TEST ONLY. `scripts/test/test_movement_pass33_round14.py` failed first then passed; BETA and map copy byte-identical; `BASELINE OK`. Fix commit `77103df9`. Proof under `captures/movement-audit-pass33/round-14/`.
**Play check:** Turn and move through walk, sprint and slide poses; published pose attributes stay finite and rounded. Check in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 15 - GaleWind.play seconds
**New in pass 33:** GaleWind.play guards payload.seconds type and falls back to Gale.SECONDS. Pass 27 guarded infinite Health and pass 32 guarded the root BasePart, not payload.seconds type.
**Roasted:** A table or boolean payload.seconds errored inside tonumber.
**Fixed:** play reads seconds only from a number or string and uses Gale.SECONDS otherwise while keeping the finite check and the pass 32 root BasePart guard.
**Verified:** TEST ONLY. `scripts/test/test_movement_pass33_round15.py` failed first then passed; BETA and map copy byte-identical; `BASELINE OK`. Fix commit `72afa170`. Proof under `captures/movement-audit-pass33/round-15/`.
**Play check:** Trigger Gale long wind; the wind lasts the default seconds with the few side air lines. Check in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 16 - FootDust.footAt root
**New in pass 33:** FootDust.footAt requires a BasePart root before the root Position fallback. Pass 14 guarded finite positions only.
**Roasted:** A Folder root errored on root.Position in footAt's fallback.
**Fixed:** footAt requires `root:IsA("BasePart")` together with finitePosition before using the root Position.
**Verified:** TEST ONLY. `scripts/test/test_movement_pass33_round16.py` failed first then passed; BETA and map copy byte-identical; `BASELINE OK`. Fix commit `897647f6`. Proof under `captures/movement-audit-pass33/round-16/`.
**Play check:** Walk, sprint and slide; foot dust still comes from the R6 legs and falls back safely. Check in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 17 - FootDust.landingSurface root
**New in pass 33:** FootDust.landingSurface requires the root to be a BasePart before reading Position. Pass 27 round 12 guarded ray flags only.
**Roasted:** A Folder root errored on root.Position before the landing ray.
**Fixed:** landingSurface refuses a root that is not a BasePart or has a non-finite Position.
**Verified:** TEST ONLY. `scripts/test/test_movement_pass33_round17.py` failed first then passed; BETA and map copy byte-identical; `BASELINE OK`. Fix commit `897647f6`. Proof under `captures/movement-audit-pass33/round-17/`.
**Play check:** Jump and land on village ground; the landing cloud and surface read work with the stock R6 body. Check in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 18 - Parkour.unit operands
**New in pass 33:** Parkour.unit guards move.x and move.z operand types before tonumber. Pass 31 scaled huge finite operands only.
**Roasted:** A table or boolean move component errored inside tonumber.
**Fixed:** unit reads rx/rz and converts each only when it is a number or string before the finite checks and scaling.
**Verified:** TEST ONLY. `scripts/test/test_movement_pass33_round18.py` failed first then passed; BETA and map copy byte-identical; `BASELINE OK`. Fix commit `b23f7509`. Proof under `captures/movement-audit-pass33/round-18/`.
**Play check:** Walk, sprint, strafe and move backward; direction stays correct and a bad stick vector reads no direction. Check in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 19 - Parkour.step input.speed
**New in pass 33:** Parkour.step guards input.speed type before tonumber and keeps the base speed fallback. Pass 32 guarded cooldown entries and fallSpeed, not input.speed.
**Roasted:** A table or boolean input.speed errored instead of using the walk or sprint base speed.
**Fixed:** step converts input.speed only from a number or string and falls back to the base speed for a bad or non-finite value.
**Verified:** TEST ONLY. `scripts/test/test_movement_pass33_round19.py` failed first then passed; BETA and map copy byte-identical; `BASELINE OK`. Fix commit `b23f7509`. Proof under `captures/movement-audit-pass33/round-19/`.
**Play check:** Walk, sprint and slide; parkour speed follows the right base speed and never errors. Check in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

### Round 20 - Landing.heightFor
**New in pass 33:** Landing.heightFor accepts a numeric string speed down and returns 0 for a table, boolean or non-finite value safely. World pass 10 round 15 guarded classify/damage/flash non-finite numbers and world pass 11 round 2 guarded heightFor non-finite numbers, not string or table operands.
**Roasted:** A numeric string returned the wrong fall height while a table or boolean errored or bypassed the check.
**Fixed:** heightFor converts a number or string operand before the existing finite check and keeps the world pass 11 finite guard and square line.
**Verified:** TEST ONLY. `scripts/test/test_movement_pass33_round20.py` failed first then passed; BETA and map copy byte-identical; `BASELINE OK`. Fix commit `72afa170`. Proof under `captures/movement-audit-pass33/round-20/`.
**Play check:** Jump from low and high spots; the fall height used for dust and roll matches the drop. Check in clips 8865 to 8868.
**New problems:** No round marked done; real Studio Play frames are owed; 0 Studio Play frames.

## Close-out

**Focused checks:** all 20 pass 33 round test files `python3 -m unittest discover -s scripts/test -p 'test_movement_pass33_round*.py'` -> `Ran 40 tests OK` (all 20 failed first on old source: `FAILED (failures=20)`); origin world pass 10 round 15 and movement pass 31/32 regression pins -> `OK`; all movement pass tests `python3 -m unittest discover -s scripts/test -p 'test_movement_pass*.py'` -> `Ran 792 tests OK (skipped=141)`; `python3 scripts/baseline.py verify` -> `BASELINE OK - the four guarded items match docs/BASELINE-MOVEMENT.md`.

**Stale pins updated:** `scripts/test/test_movement_pass24.py`, `scripts/test/test_movement_pass26_round13.py`, `scripts/test/test_sprint_wind.py`, `scripts/test/test_map_pass12_round17.py` (commit `efb69b6f`).

**Full suite:** `python3 -m unittest discover -s scripts/test` -> `Ran 5447 tests in 106.459s`; `FAILED (failures=2, skipped=1836)`; the 2 failures were only the count mirror (README said 5381, suite holds 5447). After rebasing onto origin pickaxe pass 35 rounds 18-20 the suite holds 5475 tests, and `python3 scripts/maintain.py --write --tests 5475` mirrored **5475** tests in `README.md` and `projects/hidden-gems/progress.json` and reported 5475 tests consistent; `python3 -m unittest scripts.test.test_count_mirror` now passes.

**State coverage:** idle/walk/sprint via `SprintStamina.seconds` (round 13); pose easing/heading via `MovePose.ease`/`shortest`/`turnToward`/`directionOf` and `roundProof` (rounds 01, 03-04, 08, 14); parkour state dir, unit and speed via `Parkour.step`/`unit` (rounds 02, 18-19); foot dust via `FootDust.step`/`footAt`/`landingSurface` (rounds 05-06, 16-17); stride via `MoveStride.frame` (round 07); sprint wind via `SprintWind.follow` (round 09); landings via `Landing.classify`/`damage`/`flash`/`heightFor` (rounds 10-12, 20); Gale via `GaleWind.play` (round 15). No state is marked done; Play proof is still owed.

**TahaLaptop Play proof still owed (0 Studio Play frames here):** run Master's MP4 clip comparisons on current `main` for lean into turn, knee lift, stride, planted feet, reversal and the short low forward chop against clips 8865 to 8868; check each round's Play check line above. Also check stock R6 body with joint `C0` only, never `Right Shoulder.Transform`; sprint wind as a few simple side air lines; hits and landings light with no screen shake. Open owner calls remain unchanged: sprint lean number, backward sprint block (`BACKWARD_DOT = -0.2`), turn bank off.

**Lock / save / publish:** `SAVE-LOCK.md` read only, untouched. No save, no publish. All 20 pass 33 rounds are TEST ONLY.
