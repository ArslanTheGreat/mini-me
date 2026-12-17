# Movement audit pass 22 (TEST ONLY)

Pass 22 for `projects/hidden-gems-beta`, run from `main` after pass 21 close-out. This cloud chat cannot reach Studio: **no Studio Play, no save, no publish**, `SAVE-LOCK.md` untouched. R6 only, joint `C0` only, never `Right Shoulder.Transform`, no R15. Boofy's 13 read-only files and the 5 protected R6 body/movement files are untouched. No lighting pass is touched.

**Master's order:** the movement has no lean into turns and Master wants more immersive movement, as close to his mp4s as possible. Reading the full git history: the lean into turns existed, then baseline commit `3d9c0208` "Build baseline: bring prior R6 movement and built code onto current main" (2026-12-15 20:06 UTC) zeroed the `MovePose.ANGLES` rows (bank/waist/lean), removed the direction `state.bank` and `state.lean` values, added `-- The body has no sideways bank. A turn keeps the body upright; the lean is travel pitch only.` with `state.turnBank = 0` and `state.outBank = 0`, and made `MoveFeel` steady-camera only with `MoveFeel.targetRoll()` returning 0. **Pass 22 restores the lean into turns (removed by `3d9c0208`) and combines it with fresh movement rounds.**

**References used:** `plans/FEEL-PASS.md` section 1 (turn term 6 walk / 9 sprint from `math.abs(MovePose.shortest(state.yaw, targetYaw))` clamped 12; speed bank + turn bank add, hip Z clamp 14; camera roll max 3 walk / 5 sprint into the same turn plus 1.5 travel roll in `client/MoveFeel.luau` for the local player only; pose ease 0.30 s in / 0.35 s out already in `MovePose.EASE.pose`); `clip-study-sheets-31-frames-pages.pdf` (31 sheets cut from the four mp4 clips 8865-8868; the mp4 files themselves are not in repo history); `buffy-notes.md` sections 2-4; `docs/MOVE-POSE.md`; `plans/CLIP-SPEC-v2.md`; `docs/SPRINT-LEAN-CONFLICT.md`.

**Restoration design:** `MovePose.ANGLES` rows restored to the pre-`3d9c0208` values: forwardLeft/forwardRight bank 4 / waist 6 (lean 0); left/right lean 2 / bank 8 / waist 10; backLeft/backRight lean -3 / bank 4 / waist 6; back lean -4; armOpen stays 0 and stride shares are unchanged. Computed `turnBank` from the yaw error to the heading row clamped to 12, 6 degrees at walk and 9 at sprint pointing into the turn, eased with `MovePose.easePose` (0.30 s enter / 0.35 s leave). Speed bank and turn bank add and the hip Z bank clamps to 14 (`MovePose.TURN_BANK`), in `MovePose.step` and same-frame in `MovePoseRunner.turn`; `HG_PoseTurnBank` and the paused reset `runner.state.turnBank = 0` stay working. Camera roll in `MoveFeel`: max 3 degrees at walk and 5 at sprint into the same turn plus a 1.5 degree travel roll, eased 0.30 / 0.35, applied as `workspace.CurrentCamera.CFrame * CFrame.Angles(0, 0, math.rad(roll))` for the local player only, published in `HG_CameraRoll`, reset on clear, death, seat and non-local player. The yaw turn choice, `walkReverse`, `turnAlign.RigidityEnabled`, the walk clip id and `MovePose.EASE.turn = 0.18` are not changed.

**State coverage:** idle (turn bank returns 0 while stopped), walking and striding (01-05, 06, 08, 13-17, 19), sprinting (02-05, 06, 08, 15-17), jumping (06, 07, 10), crouch and prone (11, 15), sliding (12, 20), rolling (12, 20), vaulting (10, 11, 20), dashing (13, 14, 20), wall running (18, 19, 20), boost (09, 11, 20), backward and strafing (01-05, 12-14). Rounds 01 to 05 are the lean-into-turn restoration (center); rounds 06 to 20 are fresh guards across the movement files.

Every round is TEST ONLY: each test failed first on old source, then passed after the fix; proof below, ledger row in `docs/PROOF-LEDGER.md`, `FROM: BUCK` board heading in Central time, map copies byte-identical, `python3 scripts/baseline.py verify` prints `BASELINE OK`. No round is marked done; real Studio Play frames on Master's MP4 clips are owed for all rounds (exact checklist in the close-out). MovePose guarded lines [35,115,143,149,193,196]; MovePoseRunner 735 lines with pinned 193/194 and 535/536; `MovePose.EASE.turn = 0.18` untouched; Boofy's 13 read-only files untouched.

### Round 01 - MovePose restores direction lean, bank and waist rows removed by 3d9c0208 (fix)
**Roasted:** Baseline commit 3d9c0208 zeroed every MovePose.ANGLES bank, waist and lean row, so forward diagonals, strafes, back diagonals and back had no lean into turns and no waist twist. The movement lost its lean into turns that Master remembers.
**Fixed:** MovePose.ANGLES restored to the pre-3d9c0208 values: forwardLeft/forwardRight lean 0 bank 4 waist 6; left/right lean 2 bank 8 waist 10; backLeft/backRight lean -3 bank 4 waist 6; back lean -4; armOpen stays 0 and stride shares unchanged. Stale zero-row pins in test_movement_pass13/round08 and test_movement_pass14/round02 updated for the restored rows.
**Verified:** TEST ONLY. Round 01 test failed first on old source, then passed after the fix; map copies synced; `python3 scripts/baseline.py verify` prints BASELINE OK. Heading posted on `BOARD-BUFFY.md` from BUCK in Central time.
**Play check:** walk, stick left and right: HG_PoseBank reads 8 (scaled by speed) and HG_PoseWaist reads 10; forward diagonal HG_PoseBank 4 and HG_PoseWaist 6; back HG_PoseLean reads -4; on stop the bank and waist ease back to 0 over 0.35 s and the body does not tilt while standing. Compare side silhouette with clip sheets 8865-8868.
**New problems:** No round marked done; real Studio Play frames on Master's MP4 clips are owed for all rounds; no Studio Play done.

### Round 02 - MovePose computes eased turn bank from yaw error, 6 walk and 9 sprint clamped 12 (fix)
**Roasted:** MovePose.step forced state.turnBank = 0 every frame with the comment that a turn keeps the body upright, so a turn added no bank and HG_PoseTurnBank always read 0. newState had no turnBank field.
**Fixed:** MovePose.step now computes the yaw error to the heading row with MovePose.shortest, clamps it to 12 degrees (MovePose.TURN_BANK = { walk = 6, sprint = 9, clamp = 12, max = 14 }), scales 6 at walk and 9 at sprint pointing into the turn, gates it to moving, and eases state.turnBank with MovePose.easePose (0.30 s enter / 0.35 s leave). newState starts turnBank = 0 and HG_PoseTurnBank publishes state.turnBank as before.
**Verified:** TEST ONLY. Round 02 test failed first on old source, then passed after the fix; map copies synced; `python3 scripts/baseline.py verify` prints BASELINE OK. Heading posted on `BOARD-BUFFY.md` from BUCK in Central time.
**Play check:** walk a turn and read HG_PoseTurnBank: it rises toward 6 into the turn, full at a 12 degree or larger error and proportional below 12; sprint a turn and read up to 9; release the stick and read it ease to 0 over 0.35 s while standing. Direction rows still add their own bank on top.
**New problems:** No round marked done; real Studio Play frames on Master's MP4 clips are owed for all rounds; no Studio Play done.

### Round 03 - speed bank and turn bank add and hip Z bank clamps to 14 in MovePose and MovePoseRunner (fix)
**Roasted:** MovePose published only the direction speed bank and MovePoseRunner.turn recomputed outBank from runner.state.bank alone, so the restored turn bank never reached the hip Z and nothing capped the combined bank at 14.
**Fixed:** MovePose.step keeps the speed-bank line and adds state.turnBank, clamped to plus or minus MovePose.TURN_BANK.max (14), gated to moving. MovePoseRunner.turn line 253 now adds runner.state.turnBank and clamps to 14 on the same line, so the same-frame publish includes the turn bank. Line count stays 735 and pins 193/194 and 535/536 are unchanged; stale runner outBank pin in test_movement_pass14/round02 updated.
**Verified:** TEST ONLY. Round 03 test failed first on old source, then passed after the fix; map copies synced; `python3 scripts/baseline.py verify` prints BASELINE OK. Heading posted on `BOARD-BUFFY.md` from BUCK in Central time.
**Play check:** walk a left strafe while turning left and read HG_PoseBank: direction bank 8 plus turn bank 6 reads 14 (clamped); sprint turn reads up to 14; straight forward walk reads 0; backward diagonal reads bank 4 clamped with turn; compare the hip roll with clip sheet 8865 strafe and turn frames.
**New problems:** No round marked done; real Studio Play frames on Master's MP4 clips are owed for all rounds; no Studio Play done.

### Round 04 - MoveFeel restores camera roll 3 walk and 5 sprint into the turn plus 1.5 travel roll (fix)
**Roasted:** Baseline 3d9c0208 left MoveFeel steady-camera only with MoveFeel.targetRoll() returning 0 and no camera CFrame write, so a turn had no camera lean and the local player's view stayed flat.
**Fixed:** MoveFeel.ROLL = { walk = 3, sprint = 5, travel = 1.5, enter = 0.30, leave = 0.35, max = 6.5 }; MoveFeel.targetRoll(turnBank, sprint, side) maps the full turn bank (6 walk, 9 sprint) to 3 or 5 degrees and adds 1.5 degrees times the travel side, clamped to 6.5; rollFrame eases with the 0.30 s enter and 0.35 s leave times, publishes HG_CameraRoll on player and character, and applies camera.CFrame = camera.CFrame * CFrame.Angles(0, 0, math.rad(MoveFeel.roll)). Bound in the existing HG_RunArms render step beside armFrame.
**Verified:** TEST ONLY. Round 04 test failed first on old source, then passed after the fix; map copies synced; `python3 scripts/baseline.py verify` prints BASELINE OK. Heading posted on `BOARD-BUFFY.md` from BUCK in Central time.
**Play check:** walk a turn and watch the camera roll up to 3 degrees into the turn; sprint a turn and watch up to 5 degrees; strafe and watch a small 1.5 degree travel roll; straight walk keeps the camera level; compare the horizon tilt with clip sheets 8865-8868. Read HG_CameraRoll on the character.
**New problems:** No round marked done; real Studio Play frames on Master's MP4 clips are owed for all rounds; no Studio Play done.

### Round 05 - MoveFeel camera roll resets on clear, death, seat and non-local player and clamps finite (fix)
**Roasted:** The restored rollFrame wrote roll for any character, kept a stale MoveFeel.roll through respawn and death, and did not clamp or reject a non-finite roll or non-local player before the camera write.
**Fixed:** MoveFeel.clear now sets MoveFeel.roll = 0 beside the HG_CameraRoll zero attributes. rollFrame returns via clear(character) for a non-local player, a missing character or Humanoid, dead or non-finite Health, Sit and PlatformStand; after easing it forces a non-finite roll to 0 and clamps to plus or minus ROLL.max (6.5). MovePoseRunner pause reset runner.state.turnBank = 0 and HG_PoseTurnBank publish are unchanged.
**Verified:** TEST ONLY. Round 05 test failed first on old source, then passed after the fix; map copies synced; `python3 scripts/baseline.py verify` prints BASELINE OK. Heading posted on `BOARD-BUFFY.md` from BUCK in Central time.
**Play check:** walk a turn and sit in a seat or enter PlatformStand: camera roll resets to 0 and HG_CameraRoll reads 0; die and respawn: roll resets on clear, no stale tilt; non-finite roll cannot reach HG_CameraRoll or the camera.
**New problems:** No round marked done; real Studio Play frames on Master's MP4 clips are owed for all rounds; no Studio Play done.

### Round 06 - MovePoseRunner.tick rejects infinite dt (fix)
**Roasted:** MovePoseRunner.tick accepted an infinite Heartbeat dt because the guard checked NaN and negative only; a huge dt poisoned the speed, beat and FOV eases and the stride timing.
**Fixed:** The tick dt guard now also rejects math.abs(dt) == math.huge and sets dt = 0 on the same line. Line count stays 735 and pins 193/194 and 535/536 are unchanged.
**Verified:** TEST ONLY. Round 06 test failed first on old source, then passed after the fix; map copies synced; `python3 scripts/baseline.py verify` prints BASELINE OK. Heading posted on `BOARD-BUFFY.md` from BUCK in Central time.
**Play check:** walk or sprint with a Studio probe passing math.huge as dt for one frame: the pose and FOV stay finite, the character keeps walking, and no NaN appears in HG_PoseSpeed, HG_PoseFov or the root position.
**New problems:** No round marked done; real Studio Play frames on Master's MP4 clips are owed for all rounds; no Studio Play done.

### Round 07 - MovePoseRunner.attach rejects infinite Health (fix)
**Roasted:** MovePoseRunner.attach refused a Health of 0 or less and NaN because not (Health > 0) is true, but Health = math.huge passed and attached a runner to an invalid body.
**Fixed:** The attach dead-Humanoid guard now also refuses math.abs(humanoid.Health) == math.huge: if type(humanoid.Health) == number and (not (humanoid.Health > 0) or math.abs(humanoid.Health) == math.huge) then refuse dead Humanoid. Line count stays 735.
**Verified:** TEST ONLY. Round 07 test failed first on old source, then passed after the fix; map copies synced; `python3 scripts/baseline.py verify` prints BASELINE OK. Heading posted on `BOARD-BUFFY.md` from BUCK in Central time.
**Play check:** join or respawn with a probe Humanoid whose Health reads math.huge: MovePoseRunner.attach refuses with dead Humanoid, no runner is bound, and the next normal Health body attaches and walks normally.
**New problems:** No round marked done; real Studio Play frames on Master's MP4 clips are owed for all rounds; no Studio Play done.

### Round 08 - MovePoseRunner step lift and feel side normalize huge finite move vectors (fix)
**Roasted:** stepLiftTarget and publishFeel computed math.sqrt(x*x + z*z); with a huge finite move such as 1e200 the square overflows to infinity and the unit vector and travel side collapsed to 0, so the step-lift ray shot at the root and HG_PoseSide read 0 on a real strafe direction.
**Fixed:** Both functions now scale x and z by math.max(math.abs(x), math.abs(z)) first, then normalize the scaled nx and nz; stepLiftTarget returns 0 below the 0.0001 gate and publishFeel uses nx/m and nz/m for the side. Line count stays 735 with pins intact.
**Verified:** TEST ONLY. Round 08 test failed first on old source, then passed after the fix; map copies synced; `python3 scripts/baseline.py verify` prints BASELINE OK. Heading posted on `BOARD-BUFFY.md` from BUCK in Central time.
**Play check:** walk toward a stair while a probe feeds 1e200, 0 as the move vector: HG_PoseSide stays plus or minus 1 in the strafe direction, HG_StepLift still reads 0.18 on the flat stair rise and 0 on ground, and no NaN appears.
**New problems:** No round marked done; real Studio Play frames on Master's MP4 clips are owed for all rounds; no Studio Play done.

### Round 09 - Parkour.wallTilt normalizes huge finite wall normals before the square root (fix)
**Roasted:** Parkour.wallTilt squared nx, ny and nz directly; a wall normal with components around 1e200 overflowed the squares to infinity, up became 0 and a 45 degree sloped wall read tilt 0 and could start a climb.
**Fixed:** wallTilt divides the normal by math.max(math.abs(nx), math.abs(ny), math.abs(nz)) first, checks the 1e-6 scale gate, then computes the length and up from the scaled ux, uy, uz components; the degrees result is unchanged for normal normals.
**Verified:** TEST ONLY. Round 09 test failed first on old source, then passed after the fix; map copies synced; `python3 scripts/baseline.py verify` prints BASELINE OK. Heading posted on `BOARD-BUFFY.md` from BUCK in Central time.
**Play check:** stand at a sloped wall with a probe normal such as 1e200, 1e200, 0: wallTilt reads about 45 degrees and the climb and wall run rules refuse it as before; a flat vertical wall still reads 0 and a floor still reads 90.
**New problems:** No round marked done; real Studio Play frames on Master's MP4 clips are owed for all rounds; no Studio Play done.

### Round 10 - Parkour step state.dir and vault direction normalize huge finite vectors (fix)
**Roasted:** Parkour.step copied a huge finite state.dir straight through and the vault branch copied vaultDir components without normalizing, so a vault arc or slide could carry a 1e200 direction and send the body far off the map.
**Fixed:** The step fallback now scales state.dir by its largest component and normalizes dx, dz into a unit vector after the existing fallback line. The vault branch keeps the existing sanitized vx, vz line, then scales and normalizes vx, vz into state.dir; zero vaultDir still falls back to 0, -1.
**Verified:** TEST ONLY. Round 10 test failed first on old source, then passed after the fix; map copies synced; `python3 scripts/baseline.py verify` prints BASELINE OK. Heading posted on `BOARD-BUFFY.md` from BUCK in Central time.
**Play check:** start a vault with a probe vaultDir of 1e200, 0: the vault moves 1 stud per speed step along +X, not 1e200 and not zero; slide or ground step with a huge finite state.dir moves along a unit direction and the body stays on the map.
**New problems:** No round marked done; real Studio Play frames on Master's MP4 clips are owed for all rounds; no Studio Play done.

### Round 11 - Parkour mantle climb values sanitized and Parkour.clear refuses non-table state (fix)
**Roasted:** Parkour stored wall.top and wall.distance into climbTop and climbDistance without finite clamps and the mantle plan did a raw tonumber divide, so an infinite or negative stored value produced an infinite lift or forward plan. Parkour.clear indexed any truthy state, so a string or number state raised instead of returning false.
**Fixed:** Climb start now sanitizes storedTop and storedDistance to finite non-negative values capped at C.maxTop and C.reach; the mantle branch re-sanitizes state.climbTop and state.climbDistance before planLift and planForward. Parkour.clear starts with if type(state) ~= table then return false end. Test model for non-table clear corrected before commit.
**Verified:** TEST ONLY. Round 11 test failed first on old source, then passed after the fix; map copies synced; `python3 scripts/baseline.py verify` prints BASELINE OK. Heading posted on `BOARD-BUFFY.md` from BUCK in Central time.
**Play check:** start a climb on a wall with a valid top: mantle lift and forward stay on the wall top as before; set climbTop or climbDistance to math.huge or NaN with a probe: the mantle lift and forward stay finite and capped, the body does not launch; call Parkour.clear with a string: returns false with no error.
**New problems:** No round marked done; real Studio Play frames on Master's MP4 clips are owed for all rounds; no Studio Play done.

### Round 12 - MoveClip pose and upgradePose guard a non-table direction argument (fix)
**Roasted:** MoveClip.pose and MoveClip.upgradePose read dir.hip, dir.shoulder, dir.lean and dir.settleScale after a truthy check only; when a caller passed a string, number or boolean direction the indexing raised and stopped the pose frame.
**Fixed:** Both functions now end their p guard with if type(dir) ~= table then dir = nil end before reading any direction field, so a non-table direction uses the row defaults; the existing per-field finite guards stay.
**Verified:** TEST ONLY. Round 12 test failed first on old source, then passed after the fix; map copies synced; `python3 scripts/baseline.py verify` prints BASELINE OK. Heading posted on `BOARD-BUFFY.md` from BUCK in Central time.
**Play check:** walk, turn, slide or vault while a probe calls MoveClip.pose or MoveClip.upgradePose with dir = bad: the pose returns its default row CFrame tables with no error; normal table direction values are unchanged.
**New problems:** No round marked done; real Studio Play frames on Master's MP4 clips are owed for all rounds; no Studio Play done.

### Round 13 - MoveStride.capture checks hip C1 and RootJoint C0 and C1 finite (fix)
**Roasted:** MoveStride.capture checked only the left and right hip C0 frames; legAnchor reads the hip C1 and restRel reads RootJoint C0 and C1, so a NaN or infinite C1 or RootJoint frame passed capture and poisoned the foot anchors and root stride plane.
**Fixed:** capture now refuses when either hip C1 is non-finite beside the C0 check, and refuses when RootJoint exists with a non-finite C0 or C1. Stale capture pin in test_movement_pass20/round11 updated for the wider guard.
**Verified:** TEST ONLY. Round 13 test failed first on old source, then passed after the fix; map copies synced; `python3 scripts/baseline.py verify` prints BASELINE OK. Heading posted on `BOARD-BUFFY.md` from BUCK in Central time.
**Play check:** walk while a probe sets Left Hip.C1 or RootJoint.C0 to NaN: MoveStride refuses capture, restores the stock feet and logs no stride write; with normal finite frames the stride writer still plants the feet as before.
**New problems:** No round marked done; real Studio Play frames on Master's MP4 clips are owed for all rounds; no Studio Play done.

### Round 14 - MoveStride.publish guards non-finite phase, separation, cadence and speed (fix)
**Roasted:** MoveStride.publish rounded phase, separation, cadence and speed straight into character attributes; a NaN or infinite stride value wrote NaN or inf into HG_StridePhase, HG_StrideSeparation, HG_StrideCadence and HG_StrideSpeed.
**Fixed:** MoveStride adds finiteOr0(v) returning 0 for a non-number, NaN or infinite value, and publish passes all four values through it before rounding. Test model for the infinity case corrected to 0 before commit.
**Verified:** TEST ONLY. Round 14 test failed first on old source, then passed after the fix; map copies synced; `python3 scripts/baseline.py verify` prints BASELINE OK. Heading posted on `BOARD-BUFFY.md` from BUCK in Central time.
**Play check:** slide, dash, vault or walk while a probe feeds a NaN phase: HG_StridePhase, HG_StrideSeparation, HG_StrideCadence and HG_StrideSpeed stay finite numbers and the feet keep their planted stride; normal phase values are unchanged.
**New problems:** No round marked done; real Studio Play frames on Master's MP4 clips are owed for all rounds; no Studio Play done.

### Round 15 - StancePoseRunner.applyPose writes target HipHeight when live value is non-finite (fix)
**Roasted:** StancePoseRunner.applyPose compared math.abs(liveHip - targetHip) > 0.0001; when the live HipHeight was NaN or infinite the comparison was false and the writer skipped, leaving a poisoned HipHeight on a crouch or prone pose.
**Fixed:** applyPose now reads liveHip and writes targetHip when liveHip is not a number, is NaN, is infinite, or differs by more than 0.0001; normal within-tolerance heights are still not rewritten.
**Verified:** TEST ONLY. Round 15 test failed first on old source, then passed after the fix; map copies synced; `python3 scripts/baseline.py verify` prints BASELINE OK. Heading posted on `BOARD-BUFFY.md` from BUCK in Central time.
**Play check:** crouch and prone with a probe setting Humanoid.HipHeight to NaN or math.huge and read HG_StancePoseHipHeight: it reads the target crouch/prone height, the body settles to the stance height, and Stand restores the base HipHeight as before.
**New problems:** No round marked done; real Studio Play frames on Master's MP4 clips are owed for all rounds; no Studio Play done.

### Round 16 - FootIK step sanitizes a non-table or non-finite foot sole before stay-planted (fix)
**Roasted:** FootIK.step passed the raw state Sole value into the stay-planted line groundY + (sole or FootIK.SOLE); a string or table sole raised on arithmetic and a NaN sole made the planted foot delta NaN.
**Fixed:** The step sole is now accepted only when it is a number, not NaN, finite and not negative; otherwise it becomes nil and the existing (sole or FootIK.SOLE) fallback line stays exactly as pinned. FootIK.plan still sanitizes its own argument.
**Verified:** TEST ONLY. Round 16 test failed first on old source, then passed after the fix; map copies synced; `python3 scripts/baseline.py verify` prints BASELINE OK. Heading posted on `BOARD-BUFFY.md` from BUCK in Central time.
**Play check:** stand on a stair or slope with a probe setting the leg Sole to NaN or a string: the stay-planted foot stays on the tread at ground + 0.15, no NaN target or error occurs; a valid sole value still plants at ground + sole.
**New problems:** No round marked done; real Studio Play frames on Master's MP4 clips are owed for all rounds; no Studio Play done.

### Round 17 - FootIK step sanitizes a non-finite stored fade weight before writing control Weight (fix)
**Roasted:** FootIK.step read the stored fade weight from state and eased it without a finite guard; a NaN stored weight made weight ~= stored weight always true and wrote NaN into control.Weight every frame, and an infinite weight stayed infinite.
**Fixed:** The fade weight is now read from state and accepted only when it is a number, not NaN and finite, then clamped to 0..1 before the existing fade math. The pinned wanted == state Weight sleep check is unchanged.
**Verified:** TEST ONLY. Round 17 test failed first on old source, then passed after the fix; map copies synced; `python3 scripts/baseline.py verify` prints BASELINE OK. Heading posted on `BOARD-BUFFY.md` from BUCK in Central time.
**Play check:** stand on a stair edge with a probe setting the leg Weight to NaN or math.huge and read the IKControl.Weight: it starts at 0, fades to 1 on the plant and 0 on release as a finite number; no NaN reaches IKControl.Weight.
**New problems:** No round marked done; real Studio Play frames on Master's MP4 clips are owed for all rounds; no Studio Play done.

### Round 18 - GaleWind.play refuses an orphan character after the dead parent check (fix)
**Roasted:** GaleWind.play checked if character.Parent == nil and player.Character ~= character then return false end; because character was just read from player.Character the second test was always false, so the guard never refused and the wind started on an unparented body.
**Fixed:** The parent guard is now if character.Parent == nil then return false end, so an orphan character is refused before any root, Humanoid or attribute write.
**Verified:** TEST ONLY. Round 18 test failed first on old source, then passed after the fix; map copies synced; `python3 scripts/baseline.py verify` prints BASELINE OK. Heading posted on `BOARD-BUFFY.md` from BUCK in Central time.
**Play check:** cast Long Wind while a probe sets player.Character.Parent to nil: GaleWind.play returns false, HG_GaleWindActive stays false and no emitters start; a normal parented character still gets the 6 s wind as before.
**New problems:** No round marked done; real Studio Play frames on Master's MP4 clips are owed for all rounds; no Studio Play done.

### Round 19 - Locomotion Heartbeat ignores NaN and infinite WalkSpeed so report does not spam every frame (fix)
**Roasted:** Locomotion Heartbeat compared humanoid.WalkSpeed ~= lastWalkSpeed every frame; with WalkSpeed NaN or infinite the test was always true (NaN never equals anything) and report() wrote attributes every frame, and report reset lastWalkSpeed to the sanitized fallback so the next frame spammed again.
**Fixed:** The Heartbeat now guards the speed compare with humanoid.WalkSpeed == humanoid.WalkSpeed and math.abs(humanoid.WalkSpeed) ~= math.huge before the existing if humanoid.WalkSpeed ~= lastWalkSpeed then report() end nested inside; pass 1 round 6 pin still finds its line.
**Verified:** TEST ONLY. Round 19 test failed first on old source, then passed after the fix; map copies synced; `python3 scripts/baseline.py verify` prints BASELINE OK. Heading posted on `BOARD-BUFFY.md` from BUCK in Central time.
**Play check:** walk while a probe sets Humanoid.WalkSpeed to NaN or math.huge for a second: HG_MoveWalkSpeed stays the sanitized Config walk speed and report does not run every frame; normal 18 and 26 speed changes still refresh HG_MoveWalkSpeed.
**New problems:** No round marked done; real Studio Play frames on Master's MP4 clips are owed for all rounds; no Studio Play done.

### Round 20 - PlayerMoves CharacterAdded clears parkour, slide, roll, dash, wall run and boost attributes and caches at once (fix)
**Roasted:** On a new character PlayerMoves cleared stance and climb attributes at once but left HG_Vault, HG_VaultHeight, HG_VaultSpeed, HG_Slide, HG_SlideHeight, HG_Roll, HG_Dash, HG_WallRun and HG_Boost plus lastSlide, lastSlideHeight, lastRoll, lastDash, lastWallRun and lastBoost from the old life until the 0.6 s resetSpawn settle, so a fresh body could start in a stale vault, slide, roll, dash, wall run or boost state.
**Fixed:** The CharacterAdded handler now clears all nine parkour attributes on the player and the new character to false or 0 before preserveStanceOnSettle and task.wait(0.6), and sets lastSlide, lastSlideHeight, lastRoll, lastDash, lastWallRun and lastBoost to nil so the next write publishes a fresh false or 0 even if the value matches the default.
**Verified:** TEST ONLY. Round 20 test failed first on old source, then passed after the fix; map copies synced; `python3 scripts/baseline.py verify` prints BASELINE OK. Heading posted on `BOARD-BUFFY.md` from BUCK in Central time.
**Play check:** die or respawn during a slide, roll, dash, vault, wall run or boost and read the new character attributes immediately: HG_Vault, HG_Slide, HG_Roll, HG_Dash, HG_WallRun and HG_Boost read false, HG_VaultHeight, HG_VaultSpeed and HG_SlideHeight read 0, and after the 0.6 s settle the body stands and walks normally.
**New problems:** No round marked done; real Studio Play frames on Master's MP4 clips are owed for all rounds; no Studio Play done.

