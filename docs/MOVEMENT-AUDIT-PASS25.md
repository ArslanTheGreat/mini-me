# Movement audit pass 25 (TEST ONLY)

Pass 25 for `projects/hidden-gems-beta`, started from current `main` after pass 24 and the v794 movement baseline. Pass 23 and pass 24 were already closed on main, so this run does not overwrite or repeat them. This cloud chat cannot reach Studio: **no Studio Play, no save, no publish**, `SAVE-LOCK.md` untouched. R6 only, joint `C0` only, never `Right Shoulder.Transform`, no R15. Boofy's 13 read-only files and the pickaxe files are untouched. Master's clips 8865 to 8868 are the judge: turn lean, knee lift, stride, planted feet, reversal and the short low forward chop are read through these numbers and guards.

**New in pass 25 (what each round does that passes 1 to 24 did not):**

- Round 01: The ease-time helper itself now refuses a non-finite seconds value; pass 24 only guarded easePose current/target.
- Round 02: The upgraded 0.20 s stop-settle path now guards its own time; pass 23 and 24 did not touch settleScale.
- Round 03: Reversal heading lookup from the signed stick angle is new to pass 25.
- Round 04: The strafe hip Z angle is now protected at its own input; prior passes touched other MoveClip functions.
- Round 05: The clip phase stepper now guards phase, dt and speed together; pass 24 did not cover MoveClip phaseStep.
- Round 06: The Health order in the sprint arm frame is new; pass 23 round 17 handled the Dead state, pass 24 round 16 handled publishArms values.
- Round 07: The clip pitch read from the R6 shoulder Transform is new to pass 25.
- Round 08: Clearing published sprint arm attributes on death, seat, PlatformStand and swap is new this pass.
- Round 09: The planting plan now rejects non-finite heights before the delta; pass 23 round 20 covered the foot CFrame, not the plan inputs.
- Round 10: The planting fade step time is new; pass 23 round 19 covered a stored weight, not dt.
- Round 11: The start refusal on bad Health is new; pass 24 and pass 23 did not touch FootIK.start.
- Round 12: The stance proof rounding helper is new; pass 24 round 16 covered MoveFeel round1, not StancePoseRunner.
- Round 13: The Long Wind cast body guard is new; pass 24 round 06 covered only the seconds argument.
- Round 14: Clearing every Gale attribute on stop is new; pass 24 round 06 rejected bad seconds only.
- Round 15: Publishing off on character removal is new; pass 24 touched no SprintWind code.
- Round 16: Climb and swim states in the locomotion pick are new; pass 24 round 07 covered a stale watch during respawn.
- Round 17: Clearing stale stride proof attributes on stop is new; pass 24 round 02 covered the wall probe cache, not MoveStride.
- Round 18: The Health order in the FootDust loop is new; pass 24 covered footAt, throwChunks, playStep, isHard, landingSurface, contactFrames and stopStepSounds.
- Round 19: Energy, dash uses, grounding edge and direction reset in clear is new; pass 24 round 01 covered held boost during other moves and round 20 covered unit.
- Round 20: Dropping the pending jump edge on the sprint early guards closes pass 25; pass 24 round 14/15 covered Health and burstSpeed only.

**State coverage:** idle and pause (08, 17, 19, 20), walking and striding (01, 02, 04, 05, 10, 16, 17), sprinting and arms (01, 02, 06, 07, 08, 15, 17), jumping and landing (09, 10, 15, 19), crouch and prone, slide, roll, vault, dash, wall run, climb, boost, backward and strafing (03, 04, 05, 09, 10, 11, 12, 13, 14, 16, 18, 19, 20). Each state keeps its own switch or guard and no state breaks another. Gait R3 (`7aef911e`, `8231eeb9`) untouched; `BASELINE OK`; `MovePoseRunner` stays 735 lines with pins 193/194 and 535/536; no R15. NaN and infinite inputs are rejected at every new guard.

Every round is TEST ONLY: each test failed first on old source, then passed after the fix; proof is under `captures/movement-audit-pass25/round-NN/`, a ledger row, a `FROM: BUCK` board heading in Central time and a push to `main`. No round marked done; real Studio Play frames on Master's MP4 clips are owed for all rounds (Play checks below).

**Fix commits on main:** round 01 `bcb28fed` (proof `3df5fdc8`); rounds 02 to 16 `529fdddc`; rounds 17 to 20 `f3c774bd`. Tests are `scripts/test/test_movement_pass25_round01.py` to `test_movement_pass25_round20.py` (40 test methods, 2 per round).

### Round 01 - MovePose.alpha rejects or clears non-finite ease seconds (fix)
**Roasted:** The old source let MovePose.alpha take non-finite ease seconds into movement state: the ease-time helper itself now refuses a non-finite seconds value; pass 24 only guarded easepose current/target.
**Fixed:** MovePose.alpha now returns 0 for NaN, infinite or non-number ease seconds instead of NaN into every turn, lean, sprint and FOV ease.
**Verified:** TEST ONLY. Round 01 test `scripts/test/test_movement_pass25_round01.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `bcb28fed`. Heading posted on `BOARD-BUFFY.md` from BUCK in Central time.
**Play check:** Walk, turn, sprint, stop and FOV ease normally; pass NaN or inf as ease seconds via probe and the eased value holds instead of NaN.
**New problems:** No round marked done; real Studio Play frames on Master's MP4 clips are owed for all rounds; no Studio Play done.

### Round 02 - MoveClip.settleScale rejects or clears non-finite stop-settle time (fix)
**Roasted:** The old source let MoveClip.settleScale take non-finite stop-settle time into movement state: the upgraded 0.20 s stop-settle path now guards its own time; pass 23 and 24 did not touch settlescale.
**Fixed:** MoveClip.settleScale now returns 0 for a NaN, infinite or non-number stop-settle time instead of NaN into the walk and run stop pose.
**Verified:** TEST ONLY. Round 02 test `scripts/test/test_movement_pass25_round02.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `529fdddc`. Heading posted on `BOARD-BUFFY.md` from BUCK in Central time.
**Play check:** Stop from walk and sprint: the 0.20 s settle still eases to rest; a probe NaN or inf t reads scale 0.
**New problems:** No round marked done; real Studio Play frames on Master's MP4 clips are owed for all rounds; no Studio Play done.

### Round 03 - MoveClip.directionFor rejects or clears non-finite stick angle (fix)
**Roasted:** The old source let MoveClip.directionFor take non-finite stick angle into movement state: reversal heading lookup from the signed stick angle is new to pass 25.
**Fixed:** MoveClip.directionFor now reads angle 0 (forward) for a NaN, infinite or non-number angle instead of nil or an error from DIRECTION_ORDER.
**Verified:** TEST ONLY. Round 03 test `scripts/test/test_movement_pass25_round03.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `529fdddc`. Heading posted on `BOARD-BUFFY.md` from BUCK in Central time.
**Play check:** Strafe and backpedal headings still pick the 8 rows; a probe NaN or inf angle reads forward.
**New problems:** No round marked done; real Studio Play frames on Master's MP4 clips are owed for all rounds; no Studio Play done.

### Round 04 - MoveClip.sideAngle rejects or clears non-finite lateral and speed (fix)
**Roasted:** The old source let MoveClip.sideAngle take non-finite lateral and speed into movement state: the strafe hip z angle is now protected at its own input; prior passes touched other moveclip functions.
**Fixed:** MoveClip.sideAngle now sanitizes lat and speed to 0 before the clamps, so a NaN or infinite value returns 0 hip Z instead of NaN.
**Verified:** TEST ONLY. Round 04 test `scripts/test/test_movement_pass25_round04.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `529fdddc`. Heading posted on `BOARD-BUFFY.md` from BUCK in Central time.
**Play check:** Strafe at walk and sprint: hip Z still reads +18 at full sprint strafe; probe NaN lat or speed gives 0.
**New problems:** No round marked done; real Studio Play frames on Master's MP4 clips are owed for all rounds; no Studio Play done.

### Round 05 - MoveClip.phaseStep rejects or clears non-finite phase and dt (fix)
**Roasted:** The old source let MoveClip.phaseStep take non-finite phase and dt into movement state: the clip phase stepper now guards phase, dt and speed together; pass 24 did not cover moveclip phasestep.
**Fixed:** MoveClip.phaseStep now resets a non-finite phase to 0, ignores non-finite or negative dt, and sanitizes speed before the step.
**Verified:** TEST ONLY. Round 05 test `scripts/test/test_movement_pass25_round05.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `529fdddc`. Heading posted on `BOARD-BUFFY.md` from BUCK in Central time.
**Play check:** Walk stride cycles at the same cadence; probe NaN phase or NaN/negative dt does not poison the phase.
**New problems:** No round marked done; real Studio Play frames on Master's MP4 clips are owed for all rounds; no Studio Play done.

### Round 06 - MoveFeel.armFrame rejects or clears Health type before dead compare (fix)
**Roasted:** The old source let MoveFeel.armFrame take Health type before dead compare into movement state: the health order in the sprint arm frame is new; pass 23 round 17 handled the dead state, pass 24 round 16 handled publisharms values.
**Fixed:** MoveFeel.armFrame now rejects a non-number or NaN Humanoid Health before the dead comparison, clearing the sprint arms instead of raising or passing.
**Verified:** TEST ONLY. Round 06 test `scripts/test/test_movement_pass25_round06.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `529fdddc`. Heading posted on `BOARD-BUFFY.md` from BUCK in Central time.
**Play check:** Sprint with arms active, then probe a string or NaN Health: the arm writer forgets the character and throws no error.
**New problems:** No round marked done; real Studio Play frames on Master's MP4 clips are owed for all rounds; no Studio Play done.

### Round 07 - MoveFeel.clipPitch rejects or clears non-finite shoulder Transform (fix)
**Roasted:** The old source let MoveFeel.clipPitch take non-finite shoulder Transform into movement state: the clip pitch read from the r6 shoulder transform is new to pass 25.
**Fixed:** MoveFeel.clipPitch now returns 0 when the shoulder Motor6D Transform XVector is NaN or infinite instead of feeding atan2 and the shoulder C0.
**Verified:** TEST ONLY. Round 07 test `scripts/test/test_movement_pass25_round07.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `529fdddc`. Heading posted on `BOARD-BUFFY.md` from BUCK in Central time.
**Play check:** Sprint arm swing still tracks the clip pitch; a probe NaN Transform gives clip pitch 0 and no NaN C0.
**New problems:** No round marked done; real Studio Play frames on Master's MP4 clips are owed for all rounds; no Studio Play done.

### Round 08 - MoveFeel.forgetCharacter rejects or clears stale arm attributes on drop (fix)
**Roasted:** The old source let MoveFeel.forgetCharacter take stale arm attributes on drop into movement state: clearing published sprint arm attributes on death, seat, platformstand and swap is new this pass.
**Fixed:** MoveFeel.forgetCharacter now zeroes HG_RunArmsWeight, ClipLeft, ClipRight, ExtraLeft and ExtraRight on the dropped character before clearing its reference.
**Verified:** TEST ONLY. Round 08 test `scripts/test/test_movement_pass25_round08.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `529fdddc`. Heading posted on `BOARD-BUFFY.md` from BUCK in Central time.
**Play check:** Die, sit or enter PlatformStand while sprinting: HG_RunArmsWeight and the four arm angles read 0 on the old body.
**New problems:** No round marked done; real Studio Play frames on Master's MP4 clips are owed for all rounds; no Studio Play done.

### Round 09 - FootIK.plan rejects or clears non-finite rest, ground and sole (fix)
**Roasted:** The old source let FootIK.plan take non-finite rest, ground and sole into movement state: the planting plan now rejects non-finite heights before the delta; pass 23 round 20 covered the foot cframe, not the plan inputs.
**Fixed:** FootIK.plan now returns nil with reason bad numbers for a non-finite restY or groundY, and falls back to FootIK.SOLE for a bad sole.
**Verified:** TEST ONLY. Round 09 test `scripts/test/test_movement_pass25_round09.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `529fdddc`. Heading posted on `BOARD-BUFFY.md` from BUCK in Central time.
**Play check:** Walk, sprint and climb stairs: foot planting keeps the same plan; probe NaN restY or groundY returns no delta and no NaN target.
**New problems:** No round marked done; real Studio Play frames on Master's MP4 clips are owed for all rounds; no Studio Play done.

### Round 10 - FootIK.step rejects or clears non-finite or negative dt on the fade (fix)
**Roasted:** The old source let FootIK.step take non-finite or negative dt on the fade into movement state: the planting fade step time is new; pass 23 round 19 covered a stored weight, not dt.
**Fixed:** FootIK.step now sanitizes dt to a finite non-negative step time before the FADE rate, so a bad dt holds the weight instead of writing NaN or reversing the fade.
**Verified:** TEST ONLY. Round 10 test `scripts/test/test_movement_pass25_round10.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `529fdddc`. Heading posted on `BOARD-BUFFY.md` from BUCK in Central time.
**Play check:** Step onto and off stairs: the 0.12 s weight fade is unchanged; probe NaN or negative dt holds the weight.
**New problems:** No round marked done; real Studio Play frames on Master's MP4 clips are owed for all rounds; no Studio Play done.

### Round 11 - FootIK.start rejects or clears non-number or NaN Health (fix)
**Roasted:** The old source let FootIK.start take non-number or NaN Health into movement state: the start refusal on bad health is new; pass 24 and pass 23 did not touch footik.start.
**Fixed:** FootIK.start now refuses a body with a non-number or NaN Health with nil, dead before building any target or control.
**Verified:** TEST ONLY. Round 11 test `scripts/test/test_movement_pass25_round11.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `529fdddc`. Heading posted on `BOARD-BUFFY.md` from BUCK in Central time.
**Play check:** Foot planting starts normally on a live R6 body; probe a string or NaN Health and start returns nil, dead with no target made.
**New problems:** No round marked done; real Studio Play frames on Master's MP4 clips are owed for all rounds; no Studio Play done.

### Round 12 - StancePoseRunner.round2 rejects or clears non-finite stance proof values (fix)
**Roasted:** The old source let StancePoseRunner.round2 take non-finite stance proof values into movement state: the stance proof rounding helper is new; pass 24 round 16 covered movefeel round1, not stanceposerunner.
**Fixed:** StancePoseRunner.round2 now returns 0 for a NaN, infinite or non-number value instead of writing NaN into the six stance proof attributes.
**Verified:** TEST ONLY. Round 12 test `scripts/test/test_movement_pass25_round12.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `529fdddc`. Heading posted on `BOARD-BUFFY.md` from BUCK in Central time.
**Play check:** Crouch and prone still publish crouch 3.56 and prone 1.20; a probe NaN value writes 0 instead of NaN.
**New problems:** No round marked done; real Studio Play frames on Master's MP4 clips are owed for all rounds; no Studio Play done.

### Round 13 - GaleWind.play rejects or clears non-number or NaN Health (fix)
**Roasted:** The old source let GaleWind.play take non-number or NaN Health into movement state: the long wind cast body guard is new; pass 24 round 06 covered only the seconds argument.
**Fixed:** GaleWind.play now requires a number and non-NaN Humanoid Health before the dead compare, returning false and scheduling nothing.
**Verified:** TEST ONLY. Round 13 test `scripts/test/test_movement_pass25_round13.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `529fdddc`. Heading posted on `BOARD-BUFFY.md` from BUCK in Central time.
**Play check:** Cast Long Wind on a live body: 6.0 s window as before; probe a string or NaN Health and play returns false with no attributes set.
**New problems:** No round marked done; real Studio Play frames on Master's MP4 clips are owed for all rounds; no Studio Play done.

### Round 14 - GaleWind.stop rejects or clears stale Gale attributes after stop (fix)
**Roasted:** The old source let GaleWind.stop take stale Gale attributes after stop into movement state: clearing every gale attribute on stop is new; pass 24 round 06 rejected bad seconds only.
**Fixed:** GaleWind.stop now also clears HG_GaleWindSeconds, HG_GaleAirJump and HG_GaleWindParts to 0 beside the visual-until and active flags.
**Verified:** TEST ONLY. Round 14 test `scripts/test/test_movement_pass25_round14.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `529fdddc`. Heading posted on `BOARD-BUFFY.md` from BUCK in Central time.
**Play check:** Let Long Wind end, die or respawn: HG_GaleWindSeconds, HG_GaleAirJump and HG_GaleWindParts all read 0.
**New problems:** No round marked done; real Studio Play frames on Master's MP4 clips are owed for all rounds; no Studio Play done.

### Round 15 - SprintWind CharacterRemoving rejects or clears stale wind attributes after remove (fix)
**Roasted:** The old source let SprintWind CharacterRemoving take stale wind attributes after remove into movement state: publishing off on character removal is new; pass 24 touched no sprintwind code.
**Fixed:** SprintWind CharacterRemoving now publishes after clearing the host and flags, so HG_SprintWindActive and the part and emitter counts read 0 at once.
**Verified:** TEST ONLY. Round 15 test `scripts/test/test_movement_pass25_round15.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `529fdddc`. Heading posted on `BOARD-BUFFY.md` from BUCK in Central time.
**Play check:** Respawn or leave during a sprint burst or gale: HG_SprintWindActive is false and HG_SprintWindParts is 0 immediately.
**New problems:** No round marked done; real Studio Play frames on Master's MP4 clips are owed for all rounds; no Studio Play done.

### Round 16 - Locomotion.pick rejects or clears climb and swim read idle (fix)
**Roasted:** The old source let Locomotion.pick take climb and swim read idle into movement state: climb and swim states in the locomotion pick are new; pass 24 round 07 covered a stale watch during respawn.
**Fixed:** Locomotion.pick now returns idle for HumanoidStateType.Climbing and Swimming as well as Dead, so climb and swim cannot read walk or run.
**Verified:** TEST ONLY. Round 16 test `scripts/test/test_movement_pass25_round16.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `529fdddc`. Heading posted on `BOARD-BUFFY.md` from BUCK in Central time.
**Play check:** Climb a wall and swim: HG_MoveState stays idle; ground walk, run, jump and fall states are unchanged.
**New problems:** No round marked done; real Studio Play frames on Master's MP4 clips are owed for all rounds; no Studio Play done.

### Round 17 - MoveStride.publish rejects or clears stale stride proof attributes when inactive (fix)
**Roasted:** The old source let MoveStride.publish take stale stride proof attributes when inactive into movement state: clearing stale stride proof attributes on stop is new; pass 24 round 02 covered the wall probe cache, not movestride.
**Fixed:** MoveStride.publish now writes HG_StrideSeparation, HG_StrideCadence and HG_StrideSpeed back to 0 when it goes inactive.
**Verified:** TEST ONLY. Round 17 test `scripts/test/test_movement_pass25_round17.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `f3c774bd`. Heading posted on `BOARD-BUFFY.md` from BUCK in Central time.
**Play check:** Walk and stop, jump, die, crouch or teleport: after the stop HG_StrideActive is false and separation, cadence and speed read 0.
**New problems:** No round marked done; real Studio Play frames on Master's MP4 clips are owed for all rounds; no Studio Play done.

### Round 18 - FootDust.step rejects or clears Health type before dead compare (fix)
**Roasted:** The old source let FootDust.step take Health type before dead compare into movement state: the health order in the footdust loop is new; pass 24 covered footat, throwchunks, playstep, ishard, landingsurface, contactframes and stopstepsounds.
**Fixed:** FootDust.step now stops on a non-number or NaN Humanoid Health before the dead comparison, clearing clock, phase, air state and step sounds.
**Verified:** TEST ONLY. Round 18 test `scripts/test/test_movement_pass25_round18.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `f3c774bd`. Heading posted on `BOARD-BUFFY.md` from BUCK in Central time.
**Play check:** Walk, sprint and land: steps and craters are unchanged; probe a string or NaN Health and FootDust stops cleanly with no error.
**New problems:** No round marked done; real Studio Play frames on Master's MP4 clips are owed for all rounds; no Studio Play done.

### Round 19 - Parkour.clear rejects or clears respawn wipe of energy, dashes, grounding and dir (fix)
**Roasted:** The old source let Parkour.clear take respawn wipe of energy, dashes, grounding and dir into movement state: energy, dash uses, grounding edge and direction reset in clear is new; pass 24 round 01 covered held boost during other moves and round 20 covered unit.
**Fixed:** Parkour.clear now restores energy to 1, uses to CFG.dash.uses, wasGrounded to true and dir to {0,-1} with the other move and timer fields.
**Verified:** TEST ONLY. Round 19 test `scripts/test/test_movement_pass25_round19.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `f3c774bd`. Heading posted on `BOARD-BUFFY.md` from BUCK in Central time.
**Play check:** Spend boost and dashes, then die or respawn: HG_ParkourMode reads ground and boost energy and both dashes are back, with no false landing roll on the first frame.
**New problems:** No round marked done; real Studio Play frames on Master's MP4 clips are owed for all rounds; no Studio Play done.

### Round 20 - PlayerMoves.stepSprint rejects or clears stale jump intent on early guards (fix)
**Roasted:** The old source let PlayerMoves.stepSprint take stale jump intent on early guards into movement state: dropping the pending jump edge on the sprint early guards closes pass 25; pass 24 round 14/15 covered health and burstspeed only.
**Fixed:** PlayerMoves.stepSprint now clears parkourJump in both early-return guards (missing, dead, seated, PlatformStand, or non-number Health) before returning.
**Verified:** TEST ONLY. Round 20 test `scripts/test/test_movement_pass25_round20.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `f3c774bd`. Heading posted on `BOARD-BUFFY.md` from BUCK in Central time.
**Play check:** Press jump just before dying or sitting, then respawn: the next frame does not start a vault or slide jump from the old press.
**New problems:** No round marked done; real Studio Play frames on Master's MP4 clips are owed for all rounds; no Studio Play done.


## Close-out (TEST ONLY)

Pass 25 closes on the repo side with 20 fresh rounds. Every round failed first on old source, then passed after the fix; all 20 pass 25 tests (40 test methods) pass; map copies for all 12 changed files (`MovePose`, `MoveClip`, `Parkour`, `MoveFeel`, `FootIK`, `StancePoseRunner`, `GaleWind`, `SprintWind`, `Locomotion`, `MoveStride`, `FootDust`, `PlayerMoves`) are byte-identical; `BASELINE OK`; R6/C0 only, never `Right Shoulder.Transform`, no R15; gait R3 (`7aef911e`, `8231eeb9`) untouched; the 8231eeb9 fix value untouched; owner calls (sprint lean number, BACKWARD_DOT = -0.2, cadence noise) untouched; MovePoseRunner 735 lines with pins 193/194 and 535/536; pickaxe files, Boofy read-only files and `SAVE-LOCK.md` untouched; no save or publish; 0 Studio Play frames; every round stays TEST ONLY; 0 rounds marked done. Play checks are listed in each round above and owed on TahaLaptop Studio. Pass 23 and pass 24 are not overwritten.

**Changed source files (BETA and map copies byte-identical):** `shared/MovePose.luau`, `shared/MoveClip.luau`, `shared/Parkour.luau`, `client/MoveFeel.luau`, `client/FootIK.luau`, `client/StancePoseRunner.luau`, `client/GaleWind.luau`, `client/SprintWind.luau`, `client/Locomotion.luau`, `client/MoveStride.luau`, `client/FootDust.luau`, `client/PlayerMoves.luau`.

**Checks:** `python3 -m unittest scripts.test.test_movement_pass25_round01 ... round20` -> `Ran 40 tests ... OK` (each failed first on old source). `python3 -m unittest discover -s scripts/test -p 'test_movement_pass*.py'` -> `Ran 470 tests ... OK (skipped=141)`. `python3 scripts/baseline.py verify` -> `BASELINE OK`. `python3 scripts/proof_ledger.py --check` -> clean. Full suite, maintain and ledger results are recorded in the final close-out note on the board, `docs/BUCK-HANDOFF.md` and `docs/WHERE-WE-ARE.md`.

**Final check:** focused pass 25 tests `Ran 40 tests ... OK`; movement pass suite `Ran 470 tests ... OK (skipped=141)`; `BASELINE OK`; `queue_check.py` -> `QUEUE OK`; `proof_ledger.py --check` -> `PLAY FRAME: 0 rows; PC ONLY: 4 rows; TEST ONLY: 1918 rows`, clean. Full suite `Ran 4770 tests in 93.198s`, only 2 count-mirror failures (README/progress said 4710, suite holds 4770); three stale map-pass pins updated to the pass 25 round 14/15 behaviour (`scripts/test/test_map_pass12_round19.py`, `scripts/test/test_map_pass13_round17.py`, `scripts/test/test_map_pass14_round4.py`) with the fix commit named in each docstring. `python3 scripts/maintain.py --write --ack-source --tests 4770` mirrored 4770 tests in README.md and projects/hidden-gems/progress.json and acknowledged source 13d05e6e6765; `python3 scripts/maintain.py --check --tests 4770` -> `maintain: 4770 tests; progress feed, docs and links are consistent`. No remaining failures. All open work is Studio Play proof.
