# Movement audit pass 26 (TEST ONLY)

Pass 26 for `projects/hidden-gems-beta`, started from current `main` after the closed pass 25. Pass 25 and the pickaxe pass 24 lane are not overwritten or repeated. This cloud chat cannot reach Studio: **no Studio Play, no save, no publish**, `SAVE-LOCK.md` untouched. R6 only, joint `C0` only, never `Right Shoulder.Transform`, no R15. Boofy's read-only files and the pickaxe files are untouched. Master's clips 8865 to 8868 are the judge: turn lean, knee lift, stride, planted feet, reversal and the short low forward chop are read through these guards.

**New in pass 26 (what each round does that passes 1 to 25 did not):**

- Round 01: MovePose.easeLift rejects non-finite current and target. MovePose.easeLift now sanitizes a non-number, NaN or infinite current or target lift to 0 before the rise and fall choice, so a bad step-height target holds a finite lift.
- Round 02: MoveClip.warpPhase rejects non-finite phase. MoveClip.warpPhase sanitizes a non-number, NaN or infinite phase to 0 before the sine warp, so the upgraded stride swing cannot turn NaN.
- Round 03: MoveClip.swingAt rejects non-finite phase. MoveClip.swingAt sanitizes a non-number, NaN or infinite phase to 0 before the warp and swing, so the hip and arm swing and its 5 percent overshoot stay finite.
- Round 04: MoveStride.publish rejects non-finite active proof values. MoveStride.publish sanitizes a non-number, NaN or infinite phase, separation, cadence and speed to 0 in the active branch before rounding the HG_Stride proof attributes.
- Round 05: MoveFeel.armFrame rejects a corrupted non-finite arm weight. MoveFeel.armFrame sanitizes a corrupted non-finite stored weight to 0 before the fade ease, so the extra shoulder C0 cannot be NaN.
- Round 06: FootIK heartbeat rejects non-number, NaN and infinite Health. The FootIK heartbeat now requires a finite number Health before the dead compare, so a string, NaN or infinite Health stops planting instead of erroring or holding stale targets.
- Round 07: FootIK.step sanitizes the stored sole before the planted recompute. FootIK.step sanitizes a non-number, NaN or infinite stored Sole to FootIK.SOLE before plan, and the planted branch recomputes the target with that finite sole instead of the raw value.
- Round 08: StancePoseRunner.capture rejects a non-finite HipHeight. StancePoseRunner.capture refuses a body whose Humanoid HipHeight is not a finite number, so a bad baseHipHeight cannot reach the crouch 3.56 or prone 1.20 pose.
- Round 09: SprintWind.movementDirection rejects non-finite velocity and look. SprintWind.movementDirection sanitizes non-number, NaN, infinite or huge-finite velocity and LookVector components before the magnitude test and Unit call, falling back to forward.
- Round 10: SprintWind.setGaleRate rejects non-finite emitter lifetime. SprintWind.setGaleRate sanitizes non-number, NaN or infinite Lifetime Min and Max to 0 before the span, so long wind keeps a finite emitter Rate.
- Round 11: Parkour.wallTilt rejects non-finite normal components. Parkour.wallTilt returns 90 degrees for a wall normal with a NaN or infinite component, so canClimb refuses the wall instead of passing a NaN tilt.
- Round 12: Parkour.step rejects non-finite dt. Parkour.step sanitizes a non-number, NaN, infinite or negative dt to 0 before the cooldown and move timer decay.
- Round 13: Parkour.step rejects non-finite input speed. Parkour.step sanitizes a non-number, NaN or infinite input.speed back to the base walk or sprint speed before the clamp.
- Round 14: Parkour.clear tolerates a missing or non-table cooldown table. Parkour.clear rebuilds state.cooldown when it is missing or not a table before wiping the five timers, so a corrupted state cannot error on respawn.
- Round 15: PlayerMoves.writeStamina rejects non-finite stamina value and seconds. PlayerMoves.writeStamina sanitizes a corrupted non-number, NaN or infinite stamina value to 0..1 and sanitizes the seconds reading before rounding HG_Stamina and HG_StaminaSeconds.
- Round 16: FootDust.showCrater rejects non-finite position and normal. FootDust.showCrater refuses a landing position or surface normal with a NaN or infinite component before the crater slot CFrame and chunk throw.
- Round 17: MovePoseRunner.flatYaw rejects non-finite camera vectors. MovePoseRunner.flatYaw returns the fallback when the camera UpVector X/Z or LookVector Y is NaN or infinite, so a bad camera cannot feed atan a NaN heading.
- Round 18: MovePoseRunner.stepLiftTarget rejects non-finite move input. MovePoseRunner.stepLiftTarget sanitizes a non-number, NaN or infinite move X or Z to 0 and returns 0 lift when the flat length is not finite.
- Round 19: MovePoseRunner.publishFeel rejects non-finite move input. MovePoseRunner.publishFeel sanitizes a non-number, NaN or infinite move X or Z to 0 and skips the side maths when the flat length is not finite.
- Round 20: PlayerMoves.sprintAllowed rejects non-finite camera look and move. PlayerMoves.sprintAllowed returns true when the camera LookVector or MoveDirection has a NaN or infinite flat component, while BACKWARD_DOT stays -0.2.

**State coverage:** idle and pause (01, 04, 08, 14, 15), walking and striding (01, 02, 03, 04, 05, 09, 10, 12, 17, 18, 19), sprinting and arms (02, 03, 04, 05, 09, 10, 15, 20), jumping and landing (06, 07, 16), crouch and prone (08), slide, roll, vault, dash, wall run, climb and boost (11, 12, 13, 14), backward and strafing (19, 20). Each state keeps its own switch or guard and no state breaks another. Gait R3 (`7aef911e`, `8231eeb9`) untouched; `BASELINE OK`; `MovePoseRunner` stays 735 lines with pins 193/194 and 535/536; no R15. NaN and infinite inputs are rejected at every new guard.

Every round is TEST ONLY: each test failed first on old source, then passed after the fix; proof is under `captures/movement-audit-pass26/round-NN/`, a ledger row, a `FROM: BUCK` board heading in Central time and a push to `main`. No round marked done; real Studio Play frames on Master's MP4 clips are owed for all rounds (Play checks below).

**Fix commits on main:** round 01 `36f18e6a`; rounds 02 to 03 `3dd75167`; round 04 `af73c619`; round 05 `199a2e0f`; rounds 06 to 07 `68193739`; round 08 `e72841f8`; rounds 09 to 10 `c65849e5`; rounds 11 to 14 `4252d95e`; round 15 `b4a625c0`; round 16 `eff85430`; rounds 17 to 19 `2c611b78`; round 20 `8c17f756`. Tests are `scripts/test/test_movement_pass26_round01.py` to `test_movement_pass26_round20.py` (40 test methods, 2 per round).

### Round 01 - MovePose.easeLift rejects non-finite current and target (fix)
**Roasted:** The old source let MovePose.easeLift take bad input into movement state: MovePose.easeLift now sanitizes a non-number, NaN or infinite current or target lift to 0 before the rise and fall choice, so a bad step-height target holds a finite lift.
**Fixed:** MovePose.easeLift now sanitizes a non-number, NaN or infinite current or target lift to 0 before the rise and fall choice, so a bad step-height target holds a finite lift.
**Verified:** TEST ONLY. Round 01 test `scripts/test/test_movement_pass26_round01.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `36f18e6a`. Heading posted on `BOARD-BUFFY.md` from BUCK in Central time.
**Play check:** Step onto a 0.15 to 0.6 stud rise: the 18-stud lift still eases in over 0.08 s and out over 0.12 s; a probe NaN or inf target holds a finite lift.
**New problems:** No round marked done; real Studio Play frames on Master's MP4 clips are owed for all rounds; no Studio Play done.

### Round 02 - MoveClip.warpPhase rejects non-finite phase (fix)
**Roasted:** The old source let MoveClip.warpPhase take bad input into movement state: MoveClip.warpPhase sanitizes a non-number, NaN or infinite phase to 0 before the sine warp, so the upgraded stride swing cannot turn NaN.
**Fixed:** MoveClip.warpPhase sanitizes a non-number, NaN or infinite phase to 0 before the sine warp, so the upgraded stride swing cannot turn NaN.
**Verified:** TEST ONLY. Round 02 test `scripts/test/test_movement_pass26_round02.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `3dd75167`. Heading posted on `BOARD-BUFFY.md` from BUCK in Central time.
**Play check:** Walk and sprint: the 0.029 phase warp is unchanged; a probe NaN or inf phase reads 0.
**New problems:** No round marked done; real Studio Play frames on Master's MP4 clips are owed for all rounds; no Studio Play done.

### Round 03 - MoveClip.swingAt rejects non-finite phase (fix)
**Roasted:** The old source let MoveClip.swingAt take bad input into movement state: MoveClip.swingAt sanitizes a non-number, NaN or infinite phase to 0 before the warp and swing, so the hip and arm swing and its 5 percent overshoot stay finite.
**Fixed:** MoveClip.swingAt sanitizes a non-number, NaN or infinite phase to 0 before the warp and swing, so the hip and arm swing and its 5 percent overshoot stay finite.
**Verified:** TEST ONLY. Round 03 test `scripts/test/test_movement_pass26_round03.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `3dd75167`. Heading posted on `BOARD-BUFFY.md` from BUCK in Central time.
**Play check:** Walk and sprint: the swing peaks and the 5 percent overshoot are unchanged; a probe NaN or inf phase reads 0.
**New problems:** No round marked done; real Studio Play frames on Master's MP4 clips are owed for all rounds; no Studio Play done.

### Round 04 - MoveStride.publish rejects non-finite active proof values (fix)
**Roasted:** The old source let MoveStride.publish take bad input into movement state: MoveStride.publish sanitizes a non-number, NaN or infinite phase, separation, cadence and speed to 0 in the active branch before rounding the HG_Stride proof attributes.
**Fixed:** MoveStride.publish sanitizes a non-number, NaN or infinite phase, separation, cadence and speed to 0 in the active branch before rounding the HG_Stride proof attributes.
**Verified:** TEST ONLY. Round 04 test `scripts/test/test_movement_pass26_round04.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `af73c619`. Heading posted on `BOARD-BUFFY.md` from BUCK in Central time.
**Play check:** Walk and sprint: the HG_Stride attributes read the same values; a probe NaN or inf reads 0 instead of NaN.
**New problems:** No round marked done; real Studio Play frames on Master's MP4 clips are owed for all rounds; no Studio Play done.

### Round 05 - MoveFeel.armFrame rejects a corrupted non-finite arm weight (fix)
**Roasted:** The old source let MoveFeel.armFrame take bad input into movement state: MoveFeel.armFrame sanitizes a corrupted non-finite stored weight to 0 before the fade ease, so the extra shoulder C0 cannot be NaN.
**Fixed:** MoveFeel.armFrame sanitizes a corrupted non-finite stored weight to 0 before the fade ease, so the extra shoulder C0 cannot be NaN.
**Verified:** TEST ONLY. Round 05 test `scripts/test/test_movement_pass26_round05.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `199a2e0f`. Heading posted on `BOARD-BUFFY.md` from BUCK in Central time.
**Play check:** Sprint with arms active: the 0.12 s fade in and 0.20 s fade out are unchanged; a probe NaN weight fades up from 0.
**New problems:** No round marked done; real Studio Play frames on Master's MP4 clips are owed for all rounds; no Studio Play done.

### Round 06 - FootIK heartbeat rejects non-number, NaN and infinite Health (fix)
**Roasted:** The old source let FootIK heartbeat take bad input into movement state: The FootIK heartbeat now requires a finite number Health before the dead compare, so a string, NaN or infinite Health stops planting instead of erroring or holding stale targets.
**Fixed:** The FootIK heartbeat now requires a finite number Health before the dead compare, so a string, NaN or infinite Health stops planting instead of erroring or holding stale targets.
**Verified:** TEST ONLY. Round 06 test `scripts/test/test_movement_pass26_round06.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `68193739`. Heading posted on `BOARD-BUFFY.md` from BUCK in Central time.
**Play check:** Walk, sprint and stairs: foot planting runs as before; a probe bad Health stops planting cleanly.
**New problems:** No round marked done; real Studio Play frames on Master's MP4 clips are owed for all rounds; no Studio Play done.

### Round 07 - FootIK.step sanitizes the stored sole before the planted recompute (fix)
**Roasted:** The old source let FootIK.step sanitizes the stored sole before the planted recompute take bad input into movement state: FootIK.step sanitizes a non-number, NaN or infinite stored Sole to FootIK.SOLE before plan, and the planted branch recomputes the target with that finite sole instead of the raw value.
**Fixed:** FootIK.step sanitizes a non-number, NaN or infinite stored Sole to FootIK.SOLE before plan, and the planted branch recomputes the target with that finite sole instead of the raw value.
**Verified:** TEST ONLY. Round 07 test `scripts/test/test_movement_pass26_round07.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `68193739`. Heading posted on `BOARD-BUFFY.md` from BUCK in Central time.
**Play check:** Walk, sprint and stairs: the 0.15 stud sole and planted hold are unchanged; a probe NaN sole keeps the target finite.
**New problems:** No round marked done; real Studio Play frames on Master's MP4 clips are owed for all rounds; no Studio Play done.

### Round 08 - StancePoseRunner.capture rejects a non-finite HipHeight (fix)
**Roasted:** The old source let StancePoseRunner.capture take bad input into movement state: StancePoseRunner.capture refuses a body whose Humanoid HipHeight is not a finite number, so a bad baseHipHeight cannot reach the crouch 3.56 or prone 1.20 pose.
**Fixed:** StancePoseRunner.capture refuses a body whose Humanoid HipHeight is not a finite number, so a bad baseHipHeight cannot reach the crouch 3.56 or prone 1.20 pose.
**Verified:** TEST ONLY. Round 08 test `scripts/test/test_movement_pass26_round08.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `e72841f8`. Heading posted on `BOARD-BUFFY.md` from BUCK in Central time.
**Play check:** Crouch and prone still lower the body to 3.56 and 1.20; a probe NaN or inf HipHeight refuses capture.
**New problems:** No round marked done; real Studio Play frames on Master's MP4 clips are owed for all rounds; no Studio Play done.

### Round 09 - SprintWind.movementDirection rejects non-finite velocity and look (fix)
**Roasted:** The old source let SprintWind.movementDirection take bad input into movement state: SprintWind.movementDirection sanitizes non-number, NaN, infinite or huge-finite velocity and LookVector components before the magnitude test and Unit call, falling back to forward.
**Fixed:** SprintWind.movementDirection sanitizes non-number, NaN, infinite or huge-finite velocity and LookVector components before the magnitude test and Unit call, falling back to forward.
**Verified:** TEST ONLY. Round 09 test `scripts/test/test_movement_pass26_round09.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `c65849e5`. Heading posted on `BOARD-BUFFY.md` from BUCK in Central time.
**Play check:** Sprint burst and Long Wind: the wind host still follows travel and the facing fallback; a probe NaN velocity keeps the host facing forward.
**New problems:** No round marked done; real Studio Play frames on Master's MP4 clips are owed for all rounds; no Studio Play done.

### Round 10 - SprintWind.setGaleRate rejects non-finite emitter lifetime (fix)
**Roasted:** The old source let SprintWind.setGaleRate take bad input into movement state: SprintWind.setGaleRate sanitizes non-number, NaN or infinite Lifetime Min and Max to 0 before the span, so long wind keeps a finite emitter Rate.
**Fixed:** SprintWind.setGaleRate sanitizes non-number, NaN or infinite Lifetime Min and Max to 0 before the span, so long wind keeps a finite emitter Rate.
**Verified:** TEST ONLY. Round 10 test `scripts/test/test_movement_pass26_round10.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `c65849e5`. Heading posted on `BOARD-BUFFY.md` from BUCK in Central time.
**Play check:** Long Wind cast: the 6.0 s gale rate is unchanged; a probe NaN or inf lifetime keeps Rate finite.
**New problems:** No round marked done; real Studio Play frames on Master's MP4 clips are owed for all rounds; no Studio Play done.

### Round 11 - Parkour.wallTilt rejects non-finite normal components (fix)
**Roasted:** The old source let Parkour.wallTilt take bad input into movement state: Parkour.wallTilt returns 90 degrees for a wall normal with a NaN or infinite component, so canClimb refuses the wall instead of passing a NaN tilt.
**Fixed:** Parkour.wallTilt returns 90 degrees for a wall normal with a NaN or infinite component, so canClimb refuses the wall instead of passing a NaN tilt.
**Verified:** TEST ONLY. Round 11 test `scripts/test/test_movement_pass26_round11.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `4252d95e`. Heading posted on `BOARD-BUFFY.md` from BUCK in Central time.
**Play check:** Climb a vertical wall under 10 degrees: climb still starts; a probe NaN or inf wall normal reads 90 tilt.
**New problems:** No round marked done; real Studio Play frames on Master's MP4 clips are owed for all rounds; no Studio Play done.

### Round 12 - Parkour.step rejects non-finite dt (fix)
**Roasted:** The old source let Parkour.step take bad input into movement state: Parkour.step sanitizes a non-number, NaN, infinite or negative dt to 0 before the cooldown and move timer decay.
**Fixed:** Parkour.step sanitizes a non-number, NaN, infinite or negative dt to 0 before the cooldown and move timer decay.
**Verified:** TEST ONLY. Round 12 test `scripts/test/test_movement_pass26_round12.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `4252d95e`. Heading posted on `BOARD-BUFFY.md` from BUCK in Central time.
**Play check:** Slide, roll, dash, vault and wall run timers decay as before; a probe NaN or inf dt keeps every timer finite.
**New problems:** No round marked done; real Studio Play frames on Master's MP4 clips are owed for all rounds; no Studio Play done.

### Round 13 - Parkour.step rejects non-finite input speed (fix)
**Roasted:** The old source let Parkour.step take bad input into movement state: Parkour.step sanitizes a non-number, NaN or infinite input.speed back to the base walk or sprint speed before the clamp.
**Fixed:** Parkour.step sanitizes a non-number, NaN or infinite input.speed back to the base walk or sprint speed before the clamp.
**Verified:** TEST ONLY. Round 13 test `scripts/test/test_movement_pass26_round13.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `4252d95e`. Heading posted on `BOARD-BUFFY.md` from BUCK in Central time.
**Play check:** Walk, sprint, slide and dash plan speeds are unchanged; a probe NaN input speed falls back to the base.
**New problems:** No round marked done; real Studio Play frames on Master's MP4 clips are owed for all rounds; no Studio Play done.

### Round 14 - Parkour.clear tolerates a missing or non-table cooldown table (fix)
**Roasted:** The old source let Parkour.clear tolerates a missing or non-table cooldown table take bad input into movement state: Parkour.clear rebuilds state.cooldown when it is missing or not a table before wiping the five timers, so a corrupted state cannot error on respawn.
**Fixed:** Parkour.clear rebuilds state.cooldown when it is missing or not a table before wiping the five timers, so a corrupted state cannot error on respawn.
**Verified:** TEST ONLY. Round 14 test `scripts/test/test_movement_pass26_round14.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `4252d95e`. Heading posted on `BOARD-BUFFY.md` from BUCK in Central time.
**Play check:** Die or respawn after a move: every cooldown reads 0 as before; a probe nil cooldown is rebuilt without error.
**New problems:** No round marked done; real Studio Play frames on Master's MP4 clips are owed for all rounds; no Studio Play done.

### Round 15 - PlayerMoves.writeStamina rejects non-finite stamina value and seconds (fix)
**Roasted:** The old source let PlayerMoves.writeStamina take bad input into movement state: PlayerMoves.writeStamina sanitizes a corrupted non-number, NaN or infinite stamina value to 0..1 and sanitizes the seconds reading before rounding HG_Stamina and HG_StaminaSeconds.
**Fixed:** PlayerMoves.writeStamina sanitizes a corrupted non-number, NaN or infinite stamina value to 0..1 and sanitizes the seconds reading before rounding HG_Stamina and HG_StaminaSeconds.
**Verified:** TEST ONLY. Round 15 test `scripts/test/test_movement_pass26_round15.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `b4a625c0`. Heading posted on `BOARD-BUFFY.md` from BUCK in Central time.
**Play check:** Sprint 8 s and refill 6 s: the bar and seconds read the same values; a probe NaN stamina value reads 0.
**New problems:** No round marked done; real Studio Play frames on Master's MP4 clips are owed for all rounds; no Studio Play done.

### Round 16 - FootDust.showCrater rejects non-finite position and normal (fix)
**Roasted:** The old source let FootDust.showCrater take bad input into movement state: FootDust.showCrater refuses a landing position or surface normal with a NaN or infinite component before the crater slot CFrame and chunk throw.
**Fixed:** FootDust.showCrater refuses a landing position or surface normal with a NaN or infinite component before the crater slot CFrame and chunk throw.
**Verified:** TEST ONLY. Round 16 test `scripts/test/test_movement_pass26_round16.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `eff85430`. Heading posted on `BOARD-BUFFY.md` from BUCK in Central time.
**Play check:** Land from 8 studs or more: crater size and chunks are unchanged; a probe NaN position or normal places no crater.
**New problems:** No round marked done; real Studio Play frames on Master's MP4 clips are owed for all rounds; no Studio Play done.

### Round 17 - MovePoseRunner.flatYaw rejects non-finite camera vectors (fix)
**Roasted:** The old source let MovePoseRunner.flatYaw take bad input into movement state: MovePoseRunner.flatYaw returns the fallback when the camera UpVector X/Z or LookVector Y is NaN or infinite, so a bad camera cannot feed atan a NaN heading.
**Fixed:** MovePoseRunner.flatYaw returns the fallback when the camera UpVector X/Z or LookVector Y is NaN or infinite, so a bad camera cannot feed atan a NaN heading.
**Verified:** TEST ONLY. Round 17 test `scripts/test/test_movement_pass26_round17.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `2c611b78`. Heading posted on `BOARD-BUFFY.md` from BUCK in Central time.
**Play check:** Look straight down or up: the flat heading still follows the screen-up axis; a probe NaN camera vector reads the fallback.
**New problems:** No round marked done; real Studio Play frames on Master's MP4 clips are owed for all rounds; no Studio Play done.

### Round 18 - MovePoseRunner.stepLiftTarget rejects non-finite move input (fix)
**Roasted:** The old source let MovePoseRunner.stepLiftTarget take bad input into movement state: MovePoseRunner.stepLiftTarget sanitizes a non-number, NaN or infinite move X or Z to 0 and returns 0 lift when the flat length is not finite.
**Fixed:** MovePoseRunner.stepLiftTarget sanitizes a non-number, NaN or infinite move X or Z to 0 and returns 0 lift when the flat length is not finite.
**Verified:** TEST ONLY. Round 18 test `scripts/test/test_movement_pass26_round18.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `2c611b78`. Heading posted on `BOARD-BUFFY.md` from BUCK in Central time.
**Play check:** Step onto a 0.15 to 0.6 stud rise: the 0.18 stud lift is unchanged; a probe NaN move input keeps the ray origin finite.
**New problems:** No round marked done; real Studio Play frames on Master's MP4 clips are owed for all rounds; no Studio Play done.

### Round 19 - MovePoseRunner.publishFeel rejects non-finite move input (fix)
**Roasted:** The old source let MovePoseRunner.publishFeel take bad input into movement state: MovePoseRunner.publishFeel sanitizes a non-number, NaN or infinite move X or Z to 0 and skips the side maths when the flat length is not finite.
**Fixed:** MovePoseRunner.publishFeel sanitizes a non-number, NaN or infinite move X or Z to 0 and skips the side maths when the flat length is not finite.
**Verified:** TEST ONLY. Round 19 test `scripts/test/test_movement_pass26_round19.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `2c611b78`. Heading posted on `BOARD-BUFFY.md` from BUCK in Central time.
**Play check:** Strafe left and right: HG_PoseSide still reads +1 and -1; a probe NaN move input reads 0.
**New problems:** No round marked done; real Studio Play frames on Master's MP4 clips are owed for all rounds; no Studio Play done.

### Round 20 - PlayerMoves.sprintAllowed rejects non-finite camera look and move (fix)
**Roasted:** The old source let PlayerMoves.sprintAllowed take bad input into movement state: PlayerMoves.sprintAllowed returns true when the camera LookVector or MoveDirection has a NaN or infinite flat component, while BACKWARD_DOT stays -0.2.
**Fixed:** PlayerMoves.sprintAllowed returns true when the camera LookVector or MoveDirection has a NaN or infinite flat component, while BACKWARD_DOT stays -0.2.
**Verified:** TEST ONLY. Round 20 test `scripts/test/test_movement_pass26_round20.py` failed first on old source, then passed after the fix; BETA and map copy byte-identical; `python3 scripts/baseline.py verify` prints `BASELINE OK`. Fix commit `8c17f756`. Heading posted on `BOARD-BUFFY.md` from BUCK in Central time.
**Play check:** Hold Shift moving forward, sidestep and backward: forward and side sprint and backward walks 18; a probe NaN camera look or move allows sprint.
**New problems:** No round marked done; real Studio Play frames on Master's MP4 clips are owed for all rounds; no Studio Play done.


## Close-out (TEST ONLY)

Pass 26 closes on the repo side with 20 fresh rounds. Every round failed first on old source, then passed after the fix; all 20 pass 26 tests (40 test methods) pass; map copies for all 10 changed files (`MovePose`, `MoveClip`, `MoveStride`, `MoveFeel`, `FootIK`, `StancePoseRunner`, `SprintWind`, `Parkour`, `PlayerMoves`, `FootDust`, and `MovePoseRunner`) are byte-identical; `BASELINE OK`; R6/C0 only, never `Right Shoulder.Transform`, no R15; gait R3 (`7aef911e`, `8231eeb9`) untouched; the 8231eeb9 fix value untouched; owner calls (sprint lean number, BACKWARD_DOT = -0.2, cadence noise) untouched; MovePoseRunner 735 lines with pins 193/194 and 535/536; pickaxe files, Boofy read-only files and `SAVE-LOCK.md` untouched; no save or publish; 0 Studio Play frames; every round stays TEST ONLY; 0 rounds marked done. Play checks are listed in each round above and owed on TahaLaptop Studio. Pass 25 and the pickaxe pass 24 lane are not overwritten.

**Changed source files (BETA and map copies byte-identical):** `shared/MovePose.luau`, `shared/MoveClip.luau`, `client/MoveStride.luau`, `client/MoveFeel.luau`, `client/FootIK.luau`, `client/StancePoseRunner.luau`, `client/SprintWind.luau`, `shared/Parkour.luau`, `client/PlayerMoves.luau`, `client/FootDust.luau`, `client/MovePoseRunner.luau`.

**Checks:** `python3 -m unittest scripts.test.test_movement_pass26_round01 ... round20` -> `Ran 40 tests ... OK` (each failed first on old source). `python3 -m unittest discover -s scripts/test -p 'test_movement_pass*.py'` -> `Ran 510 tests ... OK (skipped=141)`. `python3 scripts/baseline.py verify` -> `BASELINE OK`. `python3 scripts/proof_ledger.py --check` -> clean. `python3 scripts/queue_check.py` -> `QUEUE OK`.

**Final check:** focused pass 26 tests `Ran 40 tests ... OK`; movement pass suite `Ran 510 tests ... OK (skipped=141)`; `BASELINE OK`; `queue_check.py` -> `QUEUE OK`; `proof_ledger.py --check` -> `PLAY FRAME: 0 rows; PC ONLY: 4 rows; TEST ONLY: 1939 rows`, clean. Full suite after stale-pin fixes `Ran 4812 tests`, only the 2 count-mirror failures (README/progress said 4770, suite holds 4812); three stale movement pins updated to pass 26 behaviour (`scripts/test/test_sprint_wind.py` round 9 direction guard, `scripts/test/test_r6_audit_round12.py` round 7 planted sole, `scripts/test/test_movement_pass1_round19.py` preserved pinned sprintAllowed lines). `python3 scripts/maintain.py --write --tests 4812` mirrored 4812 tests in README.md and projects/hidden-gems/progress.json; `python3 scripts/maintain.py --check --tests 4812` -> `maintain: 4812 tests; progress feed, docs and links are consistent`. No remaining failures. All open work is Studio Play proof.
