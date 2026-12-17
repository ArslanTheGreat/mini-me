# Movement audit pass 24 (TEST ONLY)

Pass 24 for `projects/hidden-gems-beta`, started from current `main` after pass 23 and the v794 movement baseline (`6b0df42f1`). Pass 22 (`08b949862`) and pass 23 (`4289a97ea`) were already closed on main, so this run does not overwrite or repeat them. This cloud chat cannot reach Studio: **no Studio Play, no save, no publish**, `SAVE-LOCK.md` untouched. R6 only, joint `C0` only, never `Right Shoulder.Transform`, no R15. Boofy's 13 read-only files and the 5 protected R6 body/movement files are untouched. Master's rule: "address all movement whether thats walking sprinting jumping crawling or vaulting".

**State coverage:** idle (rounds 03, 04, 05, 07, 16, 20), walking and striding (03, 05, 17, 18, 20), sprinting (01, 02, 03, 04, 07, 14, 15, 16), jumping (takeoff 03, air 01, landing 08, 09, 12, 13), crouch/crawl (01, 07, 08), sliding (01, 14, 16), rolling (01, 14), vaulting (01, 18), dashing (01, 14), wall running (01, 02, 18), boost (01, 02, 06, 14, 16), backward and strafe (15, 17). Each state keeps its own switch or guard and no state breaks another. Gait R3 (`7aef911e`, `8231eeb9`) untouched; `BASELINE OK`; Boofy's 13 read-only files untouched; no R15. NaN and infinite inputs are rejected at every new guard.

Every round is TEST ONLY: each test failed first on old source, then passed after the fix; proof here, ledger row, `FROM: BUCK` board heading in Central time, push to `main`. No round marked done; real Studio Play frames on Master's MP4 clips are owed for all rounds (Play checks below). Pass 24 closes on the repo side with 20 fresh rounds; MovePose and MoveClip map copies are byte-identical; HudLayout.luau is one of Boofy's read-only files and was not touched. Pass 24 added 20 fresh tests (4487 base to 4507 movement-added tests before concurrent additions); full suite note and remaining failures are recorded in the close-out section and in docs/BUCK-HANDOFF.md and docs/WHERE-WE-ARE.md.

### Round 01 - Parkour held boost clears during slide, roll, dash, vault, wall run, climb, crouch and prone (fix)
**Roasted:** The boost block ran before the move branches and only checked the switch, input and energy. A held L boost set state.boosting true every frame during slide, roll, dash, vault, wall run, climb, crouch and prone, drained energy, and the final speed block raised those moves to boost top 36 because every non-stance mode fell into the same else branch.
**Fixed:** Parkour.step now clears state.boosting whenever the mode is not ground or air before the drain step, and the final boost speed only applies in ground or air. Every other move and stance keeps its own speed and does not drain energy; ground and air boost still reach 36.
**Verified:** TEST ONLY. Round 01 test failed first on old source, then passed after the fix; map copy synced; `python3 scripts/baseline.py verify` prints BASELINE OK. Heading posted on `BOARD-BUFFY.md` from BUCK in Central time.
**Play check:** hold L boost, then enter slide, roll, dash, vault, wall run, climb, crouch or prone; HG_Boost clears, energy does not drain and the move keeps its own speed; ground and air boost still raise speed to 36.
**New problems:** No round marked done; real Studio Play frames on Master's MP4 clips are owed for all rounds; no Studio Play done.

### Round 02 - PlayerMoves wall probe cache refreshes every 0.1 s while direction is unchanged (fix)
**Roasted:** The wall probe cache was only refreshed when it was nil. Once a wall probe was cached, walking straight with the same direction never probed again, so a stale wall stayed in HG wall probes after the player walked past it or away from it.
**Fixed:** The wall probe now refreshes every 0.1 s even when the direction is unchanged; direction-change invalidation stays. A stale wall is replaced by the new probe or nil.
**Verified:** TEST ONLY. Round 02 test failed first on old source, then passed after the fix; map copy synced; `python3 scripts/baseline.py verify` prints BASELINE OK. Heading posted on `BOARD-BUFFY.md` from BUCK in Central time.
**Play check:** hold W toward a climbable wall, then keep holding W past it or turn away without changing stick direction; the climb prompt stops and no climb or wall run starts from the old wall after 0.1 s.
**New problems:** No round marked done; real Studio Play frames on Master's MP4 clips are owed for all rounds; no Studio Play done.

### Round 03 - MovePoseRunner trackFor uses LocomotionSet.LOOPED so the jump clip plays once (fix)
**Roasted:** trackFor set built.Looped = true for every clip and ignored LocomotionSet.LOOPED, where jump is false. The jump clip looped instead of playing once through takeoff and air.
**Fixed:** trackFor now sets built.Looped from LocomotionSet.LOOPED[state] == true. Idle, walk, run and fall still loop; jump plays once. The runner stays 735 lines with pins 193/194 and 535/536.
**Verified:** TEST ONLY. Round 03 test failed first on old source, then passed after the fix; map copy synced; `python3 scripts/baseline.py verify` prints BASELINE OK. Heading posted on `BOARD-BUFFY.md` from BUCK in Central time.
**Play check:** jump once; the jump clip plays through once and does not restart while still in the air; idle, walk, run and fall still loop.
**New problems:** No round marked done; real Studio Play frames on Master's MP4 clips are owed for all rounds; no Studio Play done.

### Round 04 - MovePoseRunner easeFov and detach write base FOV when camera FieldOfView is non-finite (fix)
**Roasted:** easeFov and detach compared math.abs(camera.FieldOfView - target) > 0.05. A NaN FieldOfView made that comparison false, so the camera kept NaN; a string FieldOfView would error before the comparison.
**Fixed:** Both sites now check that camera.FieldOfView is a finite number first and write the target when it is not. The existing difference check stays for normal values. The runner stays 735 lines and pins 193/194 and 535/536 are unchanged.
**Verified:** TEST ONLY. Round 04 test failed first on old source, then passed after the fix; map copy synced; `python3 scripts/baseline.py verify` prints BASELINE OK. Heading posted on `BOARD-BUFFY.md` from BUCK in Central time.
**Play check:** walk, sprint and stop, then corrupt camera.FieldOfView to NaN or inf via probe; HG_PoseFov stays finite and the camera FieldOfView returns to 70 or the sprint target.
**New problems:** No round marked done; real Studio Play frames on Master's MP4 clips are owed for all rounds; no Studio Play done.

### Round 05 - MovePose easePose rejects non-finite current and target values (fix)
**Roasted:** MovePose.easePose compared current == target and math.abs on raw inputs. A NaN or infinite current or target made the comparison and the enter/leave choice fail and returned NaN from ease, then published NaN pose attributes and possibly NaN joint C0.
**Fixed:** easePose now replaces a non-number, NaN or infinite current or target with 0 before the equal check and the ease. Normal finite pose values keep the same 0.30 s enter and 0.35 s leave result.
**Verified:** TEST ONLY. Round 05 test failed first on old source, then passed after the fix; map copy synced; `python3 scripts/baseline.py verify` prints BASELINE OK. Heading posted on `BOARD-BUFFY.md` from BUCK in Central time.
**Play check:** walk, sprint, strafe and backpedal with a probe NaN or inf pose value; HG_PoseLean, HG_PoseBank, HG_PoseWaist and HG_PoseStride stay finite and the rig does not fold.
**New problems:** No round marked done; real Studio Play frames on Master's MP4 clips are owed for all rounds; no Studio Play done.

### Round 06 - GaleWind.play refuses NaN and infinite seconds before scheduling the wind (fix)
**Roasted:** GaleWind.play only rejected seconds <= 0. A NaN seconds value failed that comparison and reached os.clock() + NaN and task.delay(NaN); an infinite seconds value scheduled a timer that never ends and published an infinite HG_GaleVisualUntil.
**Fixed:** GaleWind.play now rejects NaN and infinite seconds (`if not (seconds == seconds) or math.abs(seconds) == math.huge then return false end`) before the <= 0 check. A normal 6.0 s cast still writes the same attributes, timer and Died cleanup.
**Verified:** TEST ONLY. Round 06 test failed first on old source, then passed after the fix; map copy synced; `python3 scripts/baseline.py verify` prints BASELINE OK. Heading posted on `BOARD-BUFFY.md` from BUCK in Central time.
**Play check:** cast Long Wind with a normal payload; it lasts 6 s as before. Pass a probe payload seconds of NaN or inf: GaleWind.play returns false, HG_GaleWindActive stays false and no timer is scheduled.
**New problems:** No round marked done; real Studio Play frames on Master's MP4 clips are owed for all rounds; no Studio Play done.

### Round 07 - Locomotion watch ignores a stale character after respawn (fix)
**Roasted:** Locomotion.watch waited up to 15 s for each joint and then retried build for up to 2.5 s without checking the current character. A respawn during that wait let the old watch build the old rig after the new watch, so module humanoid and root pointed at the dead body and heartbeat state read the old character.
**Fixed:** watch now returns when player.Character is no longer the char it waited for, after each WaitForChild and before every build attempt. A stale watch cannot overwrite the new character's humanoid and root.
**Verified:** TEST ONLY. Round 07 test failed first on old source, then passed after the fix; map copy synced; `python3 scripts/baseline.py verify` prints BASELINE OK. Heading posted on `BOARD-BUFFY.md` from BUCK in Central time.
**Play check:** respawn during the first second after join; the old watch stops, HG_MoveState follows the new body and the old body no longer drives HG_MoveWalkSpeed or HG_MoveWanted.
**New problems:** No round marked done; real Studio Play frames on Master's MP4 clips are owed for all rounds; no Studio Play done.

### Round 08 - FootDust footAt rejects non-finite leg and root positions (fix)
**Roasted:** FootDust footAt read leg.Position and root.Position without checking them. A NaN or infinite leg position went straight into dust host CFrame and crater position, and the root fallback could also be non-finite.
**Fixed:** footAt now checks finitePosition for the requested leg, each candidate leg and the root fallback. A non-finite leg is skipped and a non-finite root falls back to Vector3.zero.
**Verified:** TEST ONLY. Round 08 test failed first on old source, then passed after the fix; map copy synced; `python3 scripts/baseline.py verify` prints BASELINE OK. Heading posted on `BOARD-BUFFY.md` from BUCK in Central time.
**Play check:** walk and land, then corrupt a leg or root position via probe; foot dust and crater stay at finite coordinates and no NaN CFrame or attribute appears.
**New problems:** No round marked done; real Studio Play frames on Master's MP4 clips are owed for all rounds; no Studio Play done.

### Round 09 - FootDust throwChunks rejects non-finite root CFrame vectors (fix)
**Roasted:** throwChunks read root.CFrame.RightVector and LookVector without checking them. A NaN or infinite root CFrame vector produced NaN chunk directions, positions and rotations in the pooled rock chunks.
**Fixed:** throwChunks now checks both root CFrame vectors for NaN and infinity and falls back to world right and world forward before projecting them onto the landing plane.
**Verified:** TEST ONLY. Round 09 test failed first on old source, then passed after the fix; map copy synced; `python3 scripts/baseline.py verify` prints BASELINE OK. Heading posted on `BOARD-BUFFY.md` from BUCK in Central time.
**Play check:** land hard enough for a crater, then corrupt root CFrame rotation via probe; rock chunks still launch on finite arcs and no chunk CFrame or attribute becomes NaN.
**New problems:** No round marked done; real Studio Play frames on Master's MP4 clips are owed for all rounds; no Studio Play done.

### Round 10 - FootDust playStep sanitizes a corrupted step pitch index (fix)
**Roasted:** playStep used state.pitch directly as a table index after modulo. A NaN or infinite pitch produced NaN and indexing pitches[NaN] raised; a string pitch raised on arithmetic.
**Fixed:** playStep now converts state.pitch with tonumber, falls back to 1 for non-number, NaN or infinite values, and keeps the normal rotate-through-pitches result for finite values.
**Verified:** TEST ONLY. Round 10 test failed first on old source, then passed after the fix; map copy synced; `python3 scripts/baseline.py verify` prints BASELINE OK. Heading posted on `BOARD-BUFFY.md` from BUCK in Central time.
**Play check:** walk and sprint over steps with a probe state.pitch of NaN or inf; step sounds still play and no error stops the FootDust loop.
**New problems:** No round marked done; real Studio Play frames on Master's MP4 clips are owed for all rounds; no Studio Play done.

### Round 11 - FootDust isHard reads material Name safely for non-table values (fix)
**Roasted:** isHard indexed material.Name directly. A string, number or plain table without Name raised or passed a nil index, so a bad material value could break the step handler instead of using the soft step.
**Fixed:** isHard now reads material.Name inside pcall and returns false for nil, non-string names or errors. Stone and wood tables still return true; all other surfaces stay soft.
**Verified:** TEST ONLY. Round 11 test failed first on old source, then passed after the fix; map copy synced; `python3 scripts/baseline.py verify` prints BASELINE OK. Heading posted on `BOARD-BUFFY.md` from BUCK in Central time.
**Play check:** walk over stone, wood and grass; hard steps stay hard and soft steps stay soft. A probe non-table material falls back to soft instead of raising.
**New problems:** No round marked done; real Studio Play frames on Master's MP4 clips are owed for all rounds; no Studio Play done.

### Round 12 - FootDust landingSurface rejects a non-finite root position before the ray (fix)
**Roasted:** landingSurface built root.Position + Vector3.new(0, 1, 0) and passed it to workspace:Raycast without checking root. A nil root raised; a NaN or infinite root position sent a non-finite ray origin and could return a bogus landing surface.
**Fixed:** landingSurface now returns nil, nil, nil when root is missing or root.Position is not finite, using the finitePosition helper, before any raycast.
**Verified:** TEST ONLY. Round 12 test failed first on old source, then passed after the fix; map copy synced; `python3 scripts/baseline.py verify` prints BASELINE OK. Heading posted on `BOARD-BUFFY.md` from BUCK in Central time.
**Play check:** land on stairs, grass and stone; landing surface, dust and crater are unchanged. A probe non-finite root position skips the landing surface with no error and no NaN ray.
**New problems:** No round marked done; real Studio Play frames on Master's MP4 clips are owed for all rounds; no Studio Play done.

### Round 13 - FootDust contactFrames rejects non-finite gait phases (fix)
**Roasted:** contactFrames passed prev and curr straight into crossed. A NaN or infinite phase made every comparison false and missed both contacts; a string phase raised on comparison. The step phase could then stay silent for that frame.
**Fixed:** contactFrames now returns false, false for a non-number, NaN or infinite prev or curr before computing the contact ratios. Normal phase crossings still return the right-foot and left-foot booleans.
**Verified:** TEST ONLY. Round 13 test failed first on old source, then passed after the fix; map copy synced; `python3 scripts/baseline.py verify` prints BASELINE OK. Heading posted on `BOARD-BUFFY.md` from BUCK in Central time.
**Play check:** walk and sprint; right and left footsteps still fire at phase 0.25 and 0.75. A probe NaN or inf step phase skips that frame's contacts with no error.
**New problems:** No round marked done; real Studio Play frames on Master's MP4 clips are owed for all rounds; no Studio Play done.

### Round 14 - PlayerMoves stepSprint rejects non-number Health before sprint (fix)
**Roasted:** stepSprint's first guard only rejected a numeric Health that was not above zero. A nil or string Health passed it, so sprint state, speed writes and stamina calls stayed active on a body with no valid Health.
**Fixed:** stepSprint now has a non-number Health guard right after the first guard. It clears active, burstLeft, lastSprint, lastBurst, HG_Sprint and HG_SprintBurst and returns before Parkour, sprint, stamina or speed work.
**Verified:** TEST ONLY. Round 14 test failed first on old source, then passed after the fix; map copy synced; `python3 scripts/baseline.py verify` prints BASELINE OK. Heading posted on `BOARD-BUFFY.md` from BUCK in Central time.
**Play check:** force Humanoid.Health to nil or a string via probe while sprinting; HG_Sprint and HG_SprintBurst clear, WalkSpeed stops being driven and no error is thrown.
**New problems:** No round marked done; real Studio Play frames on Master's MP4 clips are owed for all rounds; no Studio Play done.

### Round 15 - PlayerMoves burstSpeed sanitizes a non-finite burst timer (fix)
**Roasted:** burstSpeed compared left > BURST_EASE and then computed (BURST_EASE - left) / BURST_EASE with raw left. A NaN burst timer produced NaN speed, an infinite one skipped the early return, and a string timer raised.
**Fixed:** burstSpeed now returns SPRINT_SPEED for a non-number, NaN, infinite or negative left before the ease. Finite burst timers keep the same BURST_SPEED to SPRINT_SPEED ramp.
**Verified:** TEST ONLY. Round 15 test failed first on old source, then passed after the fix; map copy synced; `python3 scripts/baseline.py verify` prints BASELINE OK. Heading posted on `BOARD-BUFFY.md` from BUCK in Central time.
**Play check:** sprint burst still starts at 29 and settles to 26. A probe NaN, inf or negative burst timer gives a finite 26 instead of NaN WalkSpeed.
**New problems:** No round marked done; real Studio Play frames on Master's MP4 clips are owed for all rounds; no Studio Play done.

### Round 16 - MoveFeel publishArms sanitizes non-finite arm values before attributes (fix)
**Roasted:** publishArms passed weight, clip angles and extra angles straight into math.floor(value * scale + 0.5). A NaN weight or angle wrote NaN to HG_RunArmsWeight, HG_RunArmsClipLeft/Right and HG_RunArmsExtraLeft/Right, and an infinite value gave a huge attribute.
**Fixed:** publishArms now converts each value with finiteValue (non-number, NaN or infinite to 0) and shares one round1 helper for the four one-decimal attributes. Normal arm values keep the same rounded numbers.
**Verified:** TEST ONLY. Round 16 test failed first on old source, then passed after the fix; map copy synced; `python3 scripts/baseline.py verify` prints BASELINE OK. Heading posted on `BOARD-BUFFY.md` from BUCK in Central time.
**Play check:** sprint and stop; HG_RunArmsWeight, HG_RunArmsClipLeft/Right and HG_RunArmsExtraLeft/Right still track the clip. A probe NaN arm value writes 0 instead of NaN.
**New problems:** No round marked done; real Studio Play frames on Master's MP4 clips are owed for all rounds; no Studio Play done.

### Round 17 - MovePose step sanitizes a corrupted non-finite state.yaw (fix)
**Roasted:** MovePose.step eased state.yaw with turnToward and easeHeadingYaw without checking the stored value. A NaN or infinite state.yaw made the yaw ease return NaN, and the corrupted state persisted frame after frame.
**Fixed:** The step now sets state.yaw to 0 when it is not a finite number before either yaw ease. A normal stored yaw is unchanged and both camera-relative and world-axis turns keep their ease.
**Verified:** TEST ONLY. Round 17 test failed first on old source, then passed after the fix; map copy synced; `python3 scripts/baseline.py verify` prints BASELINE OK. Heading posted on `BOARD-BUFFY.md` from BUCK in Central time.
**Play check:** walk, sprint, turn, strafe and backpedal, then corrupt state.yaw via probe; HG_PoseYaw returns to a finite value and the body keeps turning instead of locking.
**New problems:** No round marked done; real Studio Play frames on Master's MP4 clips are owed for all rounds; no Studio Play done.

### Round 18 - Parkour wall run requires a table wall in both start and hold branches (fix)
**Roasted:** The wall run hold branch and start branch used only a nil or truthy test on input.wall. A string, number or boolean wall value started a wall run and kept the hold branch alive even though no real wall table was present.
**Fixed:** Both wall run gates now require type(input.wall) == "table". A real probe wall still starts and holds wall running; a non-table value exits or does not start it.
**Verified:** TEST ONLY. Round 18 test failed first on old source, then passed after the fix; map copy synced; `python3 scripts/baseline.py verify` prints BASELINE OK. Heading posted on `BOARD-BUFFY.md` from BUCK in Central time.
**Play check:** jump beside a real wall and hold toward it; wall run still starts and holds HG_WallRun. A probe non-table wall value does not start wall run and ends an active one.
**New problems:** No round marked done; real Studio Play frames on Master's MP4 clips are owed for all rounds; no Studio Play done.

### Round 19 - FootDust stopStepSounds sanitizes a corrupted sound token (fix)
**Roasted:** stopStepSounds incremented state.soundToken raw. A NaN token became NaN, so the delayed stop callback compared state.soundToken == token falsely and left the step sound playing; a string token raised on arithmetic.
**Fixed:** stopStepSounds now converts state.soundToken with tonumber, resets non-number, NaN or infinite values to 0, then increments it. Normal token increments stop the prior slice the same way.
**Verified:** TEST ONLY. Round 19 test failed first on old source, then passed after the fix; map copy synced; `python3 scripts/baseline.py verify` prints BASELINE OK. Heading posted on `BOARD-BUFFY.md` from BUCK in Central time.
**Play check:** walk and sprint over steps; each step cuts the previous sound and stops at the window end. A probe NaN or string sound token does not leave a sound playing or raise.
**New problems:** No round marked done; real Studio Play frames on Master's MP4 clips are owed for all rounds; no Studio Play done.

### Round 20 - Parkour unit rejects non-number move components and closes pass 24 (fix)
**Roasted:** Parkour.unit read move.x and move.z raw. A string component failed inside math.sqrt, a NaN or infinite component slipped past the magnitude check and returned a NaN direction, so Parkour.step received a NaN move direction.
**Fixed:** Parkour.unit converts both components with tonumber, resets non-number, NaN or infinite values to 0, then keeps the normal magnitude and unit result. Pass 24 closes on the repo side with docs, ledger, board, handoff and where updated.
**Verified:** TEST ONLY. Round 20 test failed first on old source, then passed after the fix; map copy synced; `python3 scripts/baseline.py verify` prints BASELINE OK. Heading posted on `BOARD-BUFFY.md` from BUCK in Central time.
**Play check:** walk, sprint, strafe, backpedal, slide, roll, vault, dash, wall run and crawl; direction attributes stay finite. A probe string or NaN move component gives no direction instead of NaN.
**New problems:** No round marked done; real Studio Play frames on Master's MP4 clips are owed for all rounds; no Studio Play done.


## Close-out (TEST ONLY)

Pass 24 closed on the repo side with 20 fresh rounds. Every round failed first on old source, then passed after the fix; all 20 pass 24 tests pass; map copies synced; `BASELINE OK`; R6/C0 only, never `Right Shoulder.Transform`, no R15; gait R3 (`7aef911e`, `8231eeb9`) untouched; Boofy's 13 read-only files untouched; `SAVE-LOCK.md` untouched; no save or publish. 0 Studio Play frames; every round stays TEST ONLY. Play checks are listed in each round above and owed on TahaLaptop Studio. Pass 22 and pass 23 are not overwritten. Full suite: `Ran 4507 tests in 79.151s`, `OK (skipped=1855)`, 0 failures. Four movement-side stale pins were updated after the first full run: FootDust isHard keeps the old hardMaterials material.Name pin inside pcall; GaleWind uses `not (seconds == seconds)` to keep the pass 12 pin while rejecting NaN; pass 14 detach FOV pin matches the non-finite guard; round 7 audit wall probe pin matches the 0.1 s refresh. No remaining test failures; all open work is Studio Play proof.
