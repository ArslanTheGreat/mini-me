# Movement audit pass 18 (R6, TEST ONLY)

Started 2026-12-17 (Central, Chicago time). Repo base on `main`: pass 17 closed at
`e7b2b835`; pass 18 starts after a fresh clone of `ArslanTheGreat/mini-me`.
Movement chat only. This cloud chat has no Studio: **every round stays TEST ONLY**
until real Studio Play frames prove it. No save, no publish, `SAVE-LOCK.md` is never
touched. R6 only, joint `C0` only, never `Right Shoulder.Transform`, no R15. Motion
is matched to Master's MP4 clips, not only numbers.

**Rules kept:** fresh faults only, not repeats of passes 1 to 17. Boofy's 13
read-only files stay untouched (`HudLayout`, `HudButtons`, `HudClient`,
`VillageSnipeHud`, `Shop`, `Outfitters`, `FieldBag`, `HudNotices`, `BagClient`,
`Config`, `GuidanceHud`, `WalletHud`, `Boot`). Other runs' work and tests stay
alone. Gait R3 (`7aef911e`) and pass 17 fixes stay in place. Open owner calls stay
open: sprint lean 30-35 vs 18-20, backward sprint block `BACKWARD_DOT -0.2`, tier
gate prompt, 320 px HUD overlap, canonical names, 7 notyet girls, Boofy authorship,
old headingless commits.

**Tree pins held all pass:** `MovePoseRunner.luau` 735 lines, lines 193/194 and
535/536; guarded `MovePose.luau` lines `[35,115,143,149,193,196]`; baseline four
guards (`turn`, `walkReverse`, `turnAlign.RigidityEnabled`, walk clip id).
`MovePose` and `MoveClip` map copies stay byte-identical (MovePose map copy,
MoveClip map copy); other movement map copies are synced with their BETA fixes.

### Round 01 - report scaffold, pass 17 base and prior counts (test)
**Roasted:** Pass 17 stood at `e7b2b835`, but pass 18 started with no test file, no report, no ledger rows and no fresh fail-first round. The movement lane could regress into the same non-finite faults because nothing checked Health ordering, infinite dt, non-finite wall fields, stale retry loops or attribute echoes. The prior report list also needed proof that passes 1 to 17 stayed intact.
**Fixed:** Added `scripts/test/test_movement_pass18.py` with 20 planned fresh round methods and `docs/MOVEMENT-AUDIT-PASS18.md`; added the ledger row. Round 01 test fails first when the report is missing, then passes with the tree pins, priors and baseline intact.
**Verified:** TEST ONLY. Round 01 test failed first with `docs/MOVEMENT-AUDIT-PASS18.md is missing`, then passed after the report and ledger row. `python3 scripts/baseline.py verify` prints BASELINE OK. Heading posted on `BOARD-BUFFY.md` from BUCK in Central time.
**New problems:** No round marked done; real Studio Play frames on Master's MP4 clips are owed for all rounds; no Studio Play done.

### Round 02 - Parkour rejects non-finite wall fields (fix)
**Roasted:** A NaN wall normal, distance, top, height or clear value slipped through every comparison because `NaN < 0` and `NaN > reach` are both false. The climb and vault gates could accept a wall with no numeric position or height.
**Fixed:** Added finite guards in Parkour.wallTilt, Parkour.canClimb and Parkour.canVault for normal, distance, top, height and clear fields, returning false/90 before arithmetic; synced projects/hidden-gems/Shared/Parkour.luau.
**Verified:** TEST ONLY. Round 02 test `test_round02_parkour_climb_vault_reject_nonfinite_wall_fields` failed first before the fix and passed after it. `python3 scripts/baseline.py verify` prints BASELINE OK. Map copy synced; R6 only, joint C0 only, no Right Shoulder.Transform, no R15. Heading posted on BOARD-BUFFY.md from BUCK in Central time.
**New problems:** No new problem; test_vault_wire and climb/crouch behaviour stay with finite normal shapes. No Studio Play frames yet; Play debt stays open.

### Round 03 - Parkour unit and step sanitize non-finite input (fix)
**Roasted:** unit({x=NaN,z=NaN}) produced a direction table of NaNs because the magnitude comparison stayed false, and step kept an infinite dt that overflowed cooldown and timer subtraction. A NaN input.speed also went straight into math.max and the plan.
**Fixed:** unit now sanitizes non-finite x and z to 0 so the magnitude check returns nil; step sanitizes non-finite/negative dt to 0 and non-finite input.speed back to base. Map copy synced.
**Verified:** TEST ONLY. Round 03 test `test_round03_parkour_unit_and_step_sanitize_nonfinite` failed first before the fix and passed after it. `python3 scripts/baseline.py verify` prints BASELINE OK. Map copy synced; R6 only, joint C0 only, no Right Shoulder.Transform, no R15. Heading posted on BOARD-BUFFY.md from BUCK in Central time.
**New problems:** No new problem; valid unit vectors and step frame plans are unchanged. No Studio Play frames yet; Play debt stays open.

### Round 04 - SprintStamina sanitizes dt and multiplier (fix)
**Roasted:** Both stamina entry points used math.max(dt or 0, 0), which keeps NaN and +inf, and spend did the same for multiplier. One NaN frame could drain or corrupt the bar and lock exhausted state.
**Fixed:** Replaced both dt clamps with finite type/NaN/infinite/negative guards and guarded scale in spend; map copy synced.
**Verified:** TEST ONLY. Round 04 test `test_round04_sprint_stamina_sanitizes_dt_and_multiplier` failed first before the fix and passed after it. `python3 scripts/baseline.py verify` prints BASELINE OK. Map copy synced; R6 only, joint C0 only, no Right Shoulder.Transform, no R15. Heading posted on BOARD-BUFFY.md from BUCK in Central time.
**New problems:** No new problem; normal 8 s sprint and 6.6 s refill timing stay unchanged. No Studio Play frames yet; Play debt stays open.

### Round 05 - MovementClips.choose rejects degenerate facing and non-finite input (fix)
**Roasted:** A character looking straight up or down has zero flat facing, so Vector3.Unit returned NaN; every forwardness and rightness test then stayed false and playback could be NaN when speed was NaN or infinite. Nil wishWorld/facing also indexed nil.
**Fixed:** choosed sanitizes spd, wish X/Z and facing X/Z with finite guards, uses a forward fallback for degenerate flatFacing, and computes playback from spd; map copy synced.
**Verified:** TEST ONLY. Round 05 test `test_round05_movement_clips_choose_rejects_degenerate_facing_and_nonfinite` failed first before the fix and passed after it. `python3 scripts/baseline.py verify` prints BASELINE OK. Map copy synced; R6 only, joint C0 only, no Right Shoulder.Transform, no R15. Heading posted on BOARD-BUFFY.md from BUCK in Central time.
**New problems:** No new problem; normal 8-way thresholds and 0.6..1.6 playback clamp stay unchanged. No Studio Play frames yet; Play debt stays open.

### Round 06 - MoveFeel armFrame checks Health type before compare (fix)
**Roasted:** The dead-body guard compared humanoid.Health <= 0 before the type check on the next line; a NaN Health was false and kept the arm pose running, and a nil/string Health raised an order error.
**Fixed:** Read local health and return through forgetCharacter when Type/NaN/infinite fails before the existing `if humanoid.Health <= 0 then` block; existing pass 16 guard line kept; map copy synced.
**Verified:** TEST ONLY. Round 06 test `test_round06_movefeel_armframe_health_type_before_compare` failed first before the fix and passed after it. `python3 scripts/baseline.py verify` prints BASELINE OK. Map copy synced; R6 only, joint C0 only, no Right Shoulder.Transform, no R15. Heading posted on BOARD-BUFFY.md from BUCK in Central time.
**New problems:** No new problem; live arm swing and dead cleanup paths stay intact. No Studio Play frames yet; Play debt stays open.

### Round 07 - GaleWind rejects bad payload and non-finite Health or dead root (fix)
**Roasted:** GaleWind.play used `payload = payload or {}` which let a string payload error on payload.seconds, and compared Health <= 0 before checking its type. A destroyed character/root could still start the 6 s window and set attributes.
**Fixed:** GaleWind.play checks payload is a table, rejects nil/detached Character, guards a root no longer found under the character, and validates finite numeric Health before the <= 0 compare; headless mock shape kept working; map copy synced.
**Verified:** TEST ONLY. Round 07 test `test_round07_galewind_rejects_bad_payload_and_nonfinite_health` failed first before the fix and passed after it. `python3 scripts/baseline.py verify` prints BASELINE OK. Map copy synced; R6 only, joint C0 only, no Right Shoulder.Transform, no R15. Heading posted on BOARD-BUFFY.md from BUCK in Central time.
**New problems:** No new problem; 6.0 s delay, Died/CharacterRemoving links and 0 new parts stay unchanged. No Studio Play frames yet; Play debt stays open.

### Round 08 - StancePoseRunner keeps warning once and guards live root/neck joints (fix)
**Roasted:** Clearing warnedCharacter on every character branch reset the once-per-character warning every frame, flooding the output for a broken R6 rig. applyPose also wrote C0 and Transform on a destroyed RootJoint or Neck, which errors or does nothing.
**Fixed:** Removed the per-frame warnedCharacter reset so capture warns once; added joints.root.Parent guard and nested joints.neck.Parent guard around the root and neck writes while keeping the pinned `if joints.neck and base.neck then` line; map copy synced.
**Verified:** TEST ONLY. Round 08 test `test_round08_stance_runner_warn_once_and_live_root_neck_writes` failed first before the fix and passed after it. `python3 scripts/baseline.py verify` prints BASELINE OK. Map copy synced; R6 only, joint C0 only, no Right Shoulder.Transform, no R15. Heading posted on BOARD-BUFFY.md from BUCK in Central time.
**New problems:** No new problem; crouch/prone stand restore and C0 numbers are unchanged. No Studio Play frames yet; Play debt stays open.

### Round 09 - Locomotion watch and build stop on stale character (fix)
**Roasted:** A respawn during the 15 s WaitForChild or the 2.5 s retry loop let the old watch continue and call build(oldCharacter), which reassigned the module humanoid/root away from the new character. State attributes and clips could point at the dead rig.
**Fixed:** Added local stale() (missing, detached or not player.Character) to watch with early returns before waits, after waits and inside the retry loop; build also returns false for a missing/detached/non-current character; map copy synced.
**Verified:** TEST ONLY. Round 09 test `test_round09_locomotion_watch_stops_on_stale_character` failed first before the fix and passed after it. `python3 scripts/baseline.py verify` prints BASELINE OK. Map copy synced; R6 only, joint C0 only, no Right Shoulder.Transform, no R15. Heading posted on BOARD-BUFFY.md from BUCK in Central time.
**New problems:** No new problem; fresh character path still advances HG_MoveStage 3 to 4 and builds once. No Studio Play frames yet; Play debt stays open.

### Round 10 - Locomotion report sanitizes WalkSpeed and JumpPower zero fallback (fix)
**Roasted:** report published humanoid.WalkSpeed straight to HG_MoveWalkSpeed and lastWalkSpeed; a NaN or infinite WalkSpeed reached the attribute. The jump expression used Luau and/or truthiness, so UseJumpPower=true with JumpPower=0 returned JumpHeight, and a NaN stuck.
**Fixed:** report computes walk from finite nonnegative tonumber(humanoid.WalkSpeed) or Config.walkSpeed/18, publishes and stores walk, computes jump with an explicit if-expression, and sanitizes jump to finite or 0 before HG_MoveJump; map copy synced.
**Verified:** TEST ONLY. Round 10 test `test_round10_locomotion_report_sanitizes_walk_speed_and_jump` failed first before the fix and passed after it. `python3 scripts/baseline.py verify` prints BASELINE OK. Map copy synced; R6 only, joint C0 only, no Right Shoulder.Transform, no R15. Heading posted on BOARD-BUFFY.md from BUCK in Central time.
**New problems:** No new problem; normal 18/26 WalkSpeed and jump settings publish unchanged. No Studio Play frames yet; Play debt stays open.

### Round 11 - MoveStride guards non-finite RootJoint transform and infinite dt (fix)
**Roasted:** An infinite dt made step infinite and speed zero/NaN paths ambiguous while the frame guard only rejected NaN and negative values. pinHips trusted RootJoint.Transform without checking its components, so one NaN transform made torsoRel NaN and every hip write NaN.
**Fixed:** Moved an infinite-dt clamp ahead of the existing guard (which stays intact for pass 16 pin), and added finiteVector/finiteCFrame checks on RootJoint C0, Transform and C1 before torsoRel; BETA and map copy synced.
**Verified:** TEST ONLY. Round 11 test `test_round11_movestride_guards_root_transform_and_infinite_dt` failed first before the fix and passed after it. `python3 scripts/baseline.py verify` prints BASELINE OK. Map copy synced; R6 only, joint C0 only, no Right Shoulder.Transform, no R15. Heading posted on BOARD-BUFFY.md from BUCK in Central time.
**New problems:** No new problem; GAIT R3 torso compensation and RootJoint read-only behavior stay untouched. No Studio Play frames yet; Play debt stays open.

### Round 12 - FootDust step rejects infinite dt before updateChunks (fix)
**Roasted:** The dt guard rejected NaN and negatives but not math.huge, so an infinite frame advanced state.phase to NaN and handed infinite dt to updateChunks. Every later canStep and chunk check then stayed false.
**Fixed:** Added a finite type-number infinite-dt clamp to 0 before the existing dt guard and updateChunks call, preserving the pass 16 pinned substring; map copy synced.
**Verified:** TEST ONLY. Round 12 test `test_round12_footdust_step_rejects_infinite_dt` failed first before the fix and passed after it. `python3 scripts/baseline.py verify` prints BASELINE OK. Map copy synced; R6 only, joint C0 only, no Right Shoulder.Transform, no R15. Heading posted on BOARD-BUFFY.md from BUCK in Central time.
**New problems:** No new problem; 60 fps phase, seconds, and chunk update timing stay unchanged. No Studio Play frames yet; Play debt stays open.

### Round 13 - FootDust step checks Health type before compare (fix)
**Roasted:** The dead check `if humanoid.Health <= 0 then` ran before the type guard on line 765, so NaN Health fell through to the later `type ~= number` branch only after passing a comparison, and non-number Health threw. The same shape existed in MoveFeel and FootIK.
**Fixed:** Read local health and run a finite numeric guard that clears clock, phase, air and step sounds before the existing `if humanoid.Health <= 0 then` block; kept the pass 16 dead-block pin and the second existing guard line; map copy synced.
**Verified:** TEST ONLY. Round 13 test `test_round13_footdust_step_health_type_before_compare` failed first before the fix and passed after it. `python3 scripts/baseline.py verify` prints BASELINE OK. Map copy synced; R6 only, joint C0 only, no Right Shoulder.Transform, no R15. Heading posted on BOARD-BUFFY.md from BUCK in Central time.
**New problems:** No new problem; live footstep timing, dust phase and death reset fields stay unchanged. No Studio Play frames yet; Play debt stays open.

### Round 14 - SprintWind sanitizes burst, gale attributes and emitter count (fix)
**Roasted:** A NaN or +inf gale timestamp made galeUntil infinite, so task.delay(math.huge, evaluate) and galeNow stayed true forever. A NaN burst slipped past `burst > burstFloor` as false but polluted comparisons, and emitter Count NaN went to emitter:Emit.
**Fixed:** evaluate now sanitizes rawGale and rawVisual to finite 0 before math.max, sanitizes burst to finite 0, and both Count reads clamp non-finite/negative counts to 0; original task.delay line kept; map copy synced.
**Verified:** TEST ONLY. Round 14 test `test_round14_sprintwind_sanitizes_burst_gale_attributes` failed first before the fix and passed after it. `python3 scripts/baseline.py verify` prints BASELINE OK. Map copy synced; R6 only, joint C0 only, no Right Shoulder.Transform, no R15. Heading posted on BOARD-BUFFY.md from BUCK in Central time.
**New problems:** No new problem; normal 6.0 s Gale window, burst floor and 8-line count stay unchanged. No Studio Play frames yet; Play debt stays open.

### Round 15 - SprintWind buildHost disconnects anonymous Died handler (fix)
**Roasted:** Every rebuildHost/clearHost left the old Humanoid.Died closure connected; it checked `owner == character` and could still clear a newly built host or keep old character instances alive. The connection handle was thrown away.
**Fixed:** Added module local hostDiedConn, disconnect-and-nil at buildHost start and inside clearHost before host:Destroy; assigned hostDiedConn from humanoid.Died:Connect while keeping the Died body and publish; map copy synced.
**Verified:** TEST ONLY. Round 15 test `test_round15_sprintwind_buildhost_disconnects_died_handler` failed first before the fix and passed after it. `python3 scripts/baseline.py verify` prints BASELINE OK. Map copy synced; R6 only, joint C0 only, no Right Shoulder.Transform, no R15. Heading posted on BOARD-BUFFY.md from BUCK in Central time.
**New problems:** No new problem; watchDeath/evaluate and follow loop connections stay unchanged. No Studio Play frames yet; Play debt stays open.

### Round 16 - FootIK rejects non-finite Health, plan, step and positions (fix)
**Roasted:** FootIK.plan computed NaN delta from NaN ground or foot positions; step could pass NaN origin into Raycast and infinite dt into the fade; start evaluated Health <= 0 before checking type and heartbeat only compared raw Health <= 0.
**Fixed:** plan sanitizes finite nonnegative sole, rejects non-numeric/non-finite groundY as no ground and restY as bad foot; step clamps non-finite/negative dt to 0 and returns false on non-finite root/to positions; start adds a finite Health preguard before the preserved dead line; heartbeat requires finite numeric Health with the literal old check inside; map copy synced.
**Verified:** TEST ONLY. Round 16 test `test_round16_footik_plan_step_and_start_reject_nonfinite` failed first before the fix and passed after it. `python3 scripts/baseline.py verify` prints BASELINE OK. Map copy synced; R6 only, joint C0 only, no Right Shoulder.Transform, no R15. Heading posted on BOARD-BUFFY.md from BUCK in Central time.
**New problems:** No new problem; stair rise/down plans, fade timing and R6 IK targets stay unchanged. No Studio Play frames yet; Play debt stays open.

### Round 17 - MoveClip sideAngle, pose and upgradePose reject non-finite inputs (fix)
**Roasted:** MoveClip sideAngle math.clamp(NaN,...) returned NaN, then A became NaN; upgradePose multiplied that into every hip and shoulder Z angle. settleScale NaN, speed/lat NaN and base pose dir fields NaN produced NaN CFrame angles and positions for the R6 rig.
**Fixed:** sideAngle sanitizes lat and speed; upgradePose sanitizes p, settleScale, speed and lat; base pose sanitizes p and dir hip/shoulder/swing/lean; map copy synced.
**Verified:** TEST ONLY. Round 17 test `test_round17_moveclip_pose_helpers_reject_nonfinite` failed first before the fix and passed after it. `python3 scripts/baseline.py verify` prints BASELINE OK. Map copy synced; R6 only, joint C0 only, no Right Shoulder.Transform, no R15. Heading posted on BOARD-BUFFY.md from BUCK in Central time.
**New problems:** No new problem; all normal upgrade angles, side lean 18/26, settle overshoot and twist stay unchanged. No Studio Play frames yet; Play debt stays open.

### Round 18 - MovePose alpha, gaitPhase, cadenceFor and directionOf reject non-finite (fix)
**Roasted:** a NaN seconds value slipped past `not seconds or seconds <= 0` and returned NaN alpha; cadenceFor with infinite speed returned inf; gaitPhase NaN phase or distance returned NaN and reset the stride; directionOf infinite x/z produced inf or nan atan2.
**Fixed:** alpha returns 1 for non-numeric/NaN seconds and 0 for infinite seconds with the original line count; cadenceFor sanitizes speed to 0; gaitPhase sanitizes p and d to 0; directionOf converts x/z with tonumber and rejects non-finite/infinite components on the existing two lines; map copy synced and guarded lines [35,115,143,149,193,196] held.
**Verified:** TEST ONLY. Round 18 test `test_round18_movepose_alpha_phase_cadence_and_direction_reject_nonfinite` failed first before the fix and passed after it. `python3 scripts/baseline.py verify` prints BASELINE OK. Map copy synced; R6 only, joint C0 only, no Right Shoulder.Transform, no R15. Heading posted on BOARD-BUFFY.md from BUCK in Central time.
**New problems:** No new problem; gait R3 values and 8231eeb9 behavior untouched; runner stays 735 lines. No Studio Play frames yet; Play debt stays open.

### Round 19 - PlayerMoves resetSpawn clears lastSprint and sanitizes galeUntil (fix)
**Roasted:** `lastSprint = not false` is always true, so after respawn writeAttributes saw lastSprint already equal to active=false and never published HG_Sprint=false to the fresh character. JumpRequest also read HG_GaleUntil with tonumber or 0 only, so NaN passed through and `now < NaN` false but lastGaleUntil became NaN and kept resetting galeJumpUsed each call; infinity stayed true forever.
**Fixed:** resetSpawn now sets lastSprint = false; JumpRequest sanitizes nil/NaN/infinite galeUntil to 0 before comparing to lastGaleUntil; map copy synced.
**Verified:** TEST ONLY. Round 19 test `test_round19_playermoves_resetspawn_and_gale_until_finite` failed first before the fix and passed after it. `python3 scripts/baseline.py verify` prints BASELINE OK. Map copy synced; R6 only, joint C0 only, no Right Shoulder.Transform, no R15. Heading posted on BOARD-BUFFY.md from BUCK in Central time.
**New problems:** No new problem; sprint burst timing, extra Gale air jump one-use rule and respawn stance preservation stay unchanged. No Studio Play frames yet; Play debt stays open.

### Round 20 - close-out, full suite, count mirror, feed and handoff (fix)
**Roasted:** Pass 18 had 19 pushed fix rounds, but no close-out proof, no ledger row 20, no pass 18 section in MOVE-POSE, no pass 18 feature/not_proven entry, no queue DONE row, and `test_movement_pass1_round06` still pinned the raw `lastWalkSpeed = humanoid.WalkSpeed` line that round 10 replaced. The pass 17 round 19 and round 20 tests also pinned the live README count inside the historical pass 17 report and read only the top 3500 characters of the handoff/where docs, so they failed once pass 18 grew the suite and added its own top entry. The count mirrors still said 3169 while the suite held 3189 tests. Nothing in pass 18 has Studio Play proof, and a cloud-run full suite cannot replace real Studio Play frames.
**Fixed:** Fixed two stale movement pins: `scripts/test/test_movement_pass1_round06.py` now asserts `lastWalkSpeed = walk` with the sanitized walk guard and `HG_MoveWalkSpeed` (semantic check kept), and `scripts/test/test_movement_pass17.py` rounds 19 and 20 assert the historical 3162 count in the pass 17 report while still requiring the live mirror be at least 3162, and search the full handoff/where docs instead of only the top 3500 characters. Added this round 20 report block and ledger row, updated `docs/MOVE-POSE.md`, `plans/QUEUE-REPO.md`, `projects/hidden-gems/progress.json` feature/not_proven, `docs/BUCK-HANDOFF.md` and `docs/WHERE-WE-ARE.md`; mirrored the actual **3189 tests** with `python3 scripts/maintain.py --write --ack-source --tests 3189`. No game source changed in round 20, so the four baseline guards, `MovePoseRunner.luau` 735 lines with pins 193/194 and 535/536, guarded `MovePose` lines [35,115,143,149,193,196], `MovePose` map copy parity and `MoveClip` map copy parity all stay intact.
**Verified:** TEST ONLY. Pass 18 is **closed on the repo side** only; 20 pass 18 tests are present; `python3 scripts/baseline.py verify` prints BASELINE OK; `python3 scripts/maintain.py --check --tests 3189` passes; `python3 scripts/queue_check.py` prints QUEUE OK. Final full suite on current `main`: 3189 tests, 309 skipped, 9 failures, all outside the movement lane: map parity 2 (`test_hl_lm_parity`: client count 45 vs pinned 43 and `HudLayout.luau` map copy differs; `MovePose` map copy and `MoveClip` map copy remain byte-identical), `test_every_name_the_code_looks_up_is_in_the_tree` (`GemkinGuidebook` starter lookup, map/project-tree side), four Rush/Map pass 15 tests (`test_finite_guard_before_floor`, `test_rush_line_simulation_survives_nan`, `test_secs_uses_finite_guard`, `test_rush_hud_writes_only_when_values_change`), `test_every_push_from_this_date_forward_posts_a_heading` (old headingless commits, owner call), and `test_standing_rules` / `test_the_boards_are_not_silent` (`BOARD-BOOFY.md` silence, Boofy/timezone side). `test_hl_lm_parity` failures stay on the map side; `test_every_push_posts` and `test_standing_rules` stay on the board.
**New problems:** No Studio Play frames exist in this cloud chat, so every pass 18 round remains TEST ONLY and no round is marked done. Real Studio Play frames on Master's MP4 clips are still owed for all 20 rounds (R6 only, joint C0 only, never Right Shoulder.Transform, no R15) and for all earlier TEST ONLY rounds. Open owner calls stay open: sprint lean 30-35 vs 18-20, backward sprint block `BACKWARD_DOT -0.2`, tier gate prompt, 320 px HUD overlap, canonical names pippa/anwe/lyn/letty, 7 notyet girls, Boofy authorship, old headingless commits. Gait R3 (`7aef911e`) and the `8231eeb9` fix value are untouched; Boofy's 13 read-only files and SAVE-LOCK are untouched; no save, no publish, no Studio edit. Final state recorded in `docs/BUCK-HANDOFF.md` and `docs/WHERE-WE-ARE.md`.
