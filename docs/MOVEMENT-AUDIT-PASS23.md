# Movement audit pass 23 (TEST ONLY)

Pass 23 for `projects/hidden-gems-beta` and the mirrored map copies, run from `main` at `55bf340f` after pass 22 close-out. This cloud chat cannot reach Studio: **no Studio Play, no save, no publish**, `SAVE-LOCK.md` read only and untouched. R6 only, joint `C0` only, never `Right Shoulder.Transform`, no R15. Boofy's 13 read-only files and the 5 protected R6 body/movement files are untouched. No lighting files are touched.

**Focus:** the restored lean into turns and all movement states (walk, sprint, jump, crouch/crawl, slide, roll, vault, dash, wall run, boost, backward, strafing), the turn bank, direction rows, hip Z clamp 14, camera roll 3/5 plus 1.5 travel roll, ease 0.30 in / 0.35 out, pause/reset, death/seat/PlatformStand/non-local reset, and the pass 22 guards.

**Method:** 20 fresh rounds in `projects/hidden-gems-beta`; each test in `scripts/test/test_movement_pass23.py` failed first on the old source, then a real source fix made the focused test pass. BETA and map copies are byte-identical for all 8 changed source files. The single fix commit is `33ce7e7f` (all 20 rounds and the stale pin updates); current main was merged with `53574be9` before close-out. `python3 scripts/baseline.py verify` prints `BASELINE OK`; `MovePose` guarded lines remain [35,115,143,149,193,196]; `MovePoseRunner` remains 735 lines with pinned lines 193/194 and 535/536; `MovePose.EASE.turn = 0.18` is untouched. Validated stale pins for wider guards in `test_movement_pass16.py`, `test_movement_pass22.py`, `test_r6_audit_round5.py` and `test_r6_audit_round12.py`.

**State coverage:** idle/pause/seat/death/PlatformStand/non-local reset (05, 12, 16, 17, 18), walking/strafing/backward (01-04, 06, 13, 14, 17, 19), sprinting/boost (01, 04, 06, 09, 10, 13, 14, 16), jumping/vaulting/climbing (07, 10, 14, 15), crouch/crawl/tuck (03, 12, 18), sliding/rolling/dashing/wall running (11, 12, 16, 17), turn lean/bank/direction rows and camera feel (02, 04, 05, 06, 08, 16, 17).

### Round 01 - MovePose.gearSpeed rejects a non-finite speed and defaults to walk 18 (fix)
**Roasted:** MovePose.gearSpeed checked only the later thresholds; a NaN speed fell through the comparisons and returned the walk gear without a finite guard, and an infinite speed could read as full sprint. A caller passing a non-finite speed got a misleading gear result.
**Fixed:** gearSpeed now reads `local s = tonumber(speed) or 0; if s ~= s or math.abs(s) == math.huge then s = 0 end` before the stride-gear thresholds, so NaN, infinity and non-numbers fall back to the walk stride speed 18.
**Verified:** TEST ONLY. Round 01 test failed first on old source, then passed after the fix; map copies synced; `python3 scripts/baseline.py verify` prints BASELINE OK. Heading posted on `BOARD-BUFFY.md` from BUCK in Central time.
**Play check:** walk, sprint and pass a probe NaN or math.huge speed into gearSpeed: the walk stride speed 18 is used; normal 18 and 26 speeds still give 18 and 26.
**New problems:** No round marked done; real Studio Play frames on Master's MP4 clips are owed for all rounds; no Studio Play done.

### Round 02 - MovePose.shortest guards huge-finite subtraction overflow (fix)
**Roasted:** MovePose.shortest subtracted two huge finite angles such as 1e308 and -1e308; the subtraction overflowed to inf, then `(delta + 180) % 360 - 180` produced NaN, poisoning the yaw error used by turn bank and heading rows.
**Fixed:** shortest now computes `local delta = to - from; if delta ~= delta or math.abs(delta) == math.huge then return 0 end` before the normal wrap, so an overflowed difference falls back to 0.
**Verified:** TEST ONLY. Round 02 test failed first on old source, then passed after the fix; map copies synced; `python3 scripts/baseline.py verify` prints BASELINE OK. Heading posted on `BOARD-BUFFY.md` from BUCK in Central time.
**Play check:** walk and turn normally: the turn bank still follows the wrapped shortest yaw error; a probe extreme angle pair returns 0 instead of NaN.
**New problems:** No round marked done; real Studio Play frames on Master's MP4 clips are owed for all rounds; no Studio Play done.

### Round 03 - MovePose.tuckAt coerces a non-number or NaN elapsed time (fix)
**Roasted:** MovePose.tuckAt tested `not elapsed` and then compared modifiers; a string elapsed value reached arithmetic and raised, and a string was not treated like a missing time for the tuck pose.
**Fixed:** tuckAt now uses `elapsed = tonumber(elapsed) or 0; if elapsed ~= elapsed or elapsed <= 0 or elapsed >= cfg.seconds then` before the tuck easing, so a non-number, NaN, infinite or out-of-range elapsed resolves to the untucked start pose 0.
**Verified:** TEST ONLY. Round 03 test failed first on old source, then passed after the fix; map copies synced; `python3 scripts/baseline.py verify` prints BASELINE OK. Heading posted on `BOARD-BUFFY.md` from BUCK in Central time.
**Play check:** crouch, crawl and jump during a tuck transition: the tuck pose still eases normally; a probe string, NaN or infinite elapsed reads 0 without an error.
**New problems:** No round marked done; real Studio Play frames on Master's MP4 clips are owed for all rounds; no Studio Play done.

### Round 04 - MovePose.roundProof rejects NaN, infinite and non-positive scale (fix)
**Roasted:** MovePose.roundProof trusted the scale argument into math.floor(v * scale + 0.5) / scale; a NaN or infinite scale produced a NaN or infinite proof number, and a zero or negative scale divided by zero or flipped the rounded value.
**Fixed:** roundProof now reads `local factor = tonumber(scale) or 10; if factor ~= factor or math.abs(factor) == math.huge or factor <= 0 then factor = 10 end` before scaling, so bad scales fall back to one decimal place while normal 10 and 100 scales keep rounding.
**Verified:** TEST ONLY. Round 04 test failed first on old source, then passed after the fix; map copies synced; `python3 scripts/baseline.py verify` prints BASELINE OK. Heading posted on `BOARD-BUFFY.md` from BUCK in Central time.
**Play check:** walk, sprint, lean and turn: HG_PoseBank, HG_PoseTurnBank and HG_PoseLean still print clean one-decimal proof values; a probe NaN, infinite, zero or negative scale prints a finite rounded value.
**New problems:** No round marked done; real Studio Play frames on Master's MP4 clips are owed for all rounds; no Studio Play done.

### Round 05 - MovePoseRunner pause resets eased lean, bank, waist, armOpen and stride state (fix)
**Roasted:** On pause MovePoseRunner cleared turnBank but left the eased pose state values lean, bank, waist, armOpen and stride from the moving body; after resume the first frame could blend from a stale turn pose instead of upright.
**Fixed:** The pause reset line now clears `runner.state.turnBank = 0; runner.state.lean = 0; runner.state.bank = 0; runner.state.waist = 0; runner.state.armOpen = 0; runner.state.stride = 1; runner.backward = false`, so pause resets the whole eased pose state as well as the turn bank.
**Verified:** TEST ONLY. Round 05 test failed first on old source, then passed after the fix; map copies synced; `python3 scripts/baseline.py verify` prints BASELINE OK. Heading posted on `BOARD-BUFFY.md` from BUCK in Central time.
**Play check:** pause while walking a turn or sprint then resume: HG_PoseTurnBank, HG_PoseBank, HG_PoseWaist, HG_PoseLean and HG_PoseArmOpen return upright and closed, HG_Stride returns 1, and the body resumes without a stale snap.
**New problems:** No round marked done; real Studio Play frames on Master's MP4 clips are owed for all rounds; no Studio Play done.

### Round 06 - MovePoseRunner.publishFeel guards a non-finite camera LookVector (fix)
**Roasted:** publishFeel read camera.CFrame.LookVector and flattened X/Z directly; a NaN or infinite camera look component flowed into the flat heading and turn direction, poisoning HG_PoseYaw/HG_PoseDirection during a camera glitch or reset.
**Fixed:** publishFeel now checks `local look = camera.CFrame.LookVector; if look.X ~= look.X or look.Z ~= look.Z or math.abs(look.X) == math.huge or math.abs(look.Z) == math.huge then look = Vector3.new(0, 0, -1) end` before building the flat vector, so a bad look falls back to forward.
**Verified:** TEST ONLY. Round 06 test failed first on old source, then passed after the fix; map copies synced; `python3 scripts/baseline.py verify` prints BASELINE OK. Heading posted on `BOARD-BUFFY.md` from BUCK in Central time.
**Play check:** walk, sprint, strafe and turn with the camera in normal poses: HG_PoseYaw and HG_PoseDirection still follow the camera; a probe NaN or infinite look component reads forward instead of NaN.
**New problems:** No round marked done; real Studio Play frames on Master's MP4 clips are owed for all rounds; no Studio Play done.

### Round 07 - MovePoseRunner.stepLiftTarget guards non-finite ray hit normals, positions and rise (fix)
**Roasted:** stepLiftTarget trusted root and ahead ray Hit.Normal.Y and Hit.Position.Y; NaN normals passed the `< 0.99` solid-ground test because NaN comparisons are false, and a NaN or infinite rise could be accepted into the step-lift target.
**Fixed:** The ground-normal test now rejects non-finite or infinite Normal.Y on both hits, and the rise test rejects non-finite or infinite rise and hit positions before comparing minRise and maxRise; normal step geometry still yields the same lift.
**Verified:** TEST ONLY. Round 07 test failed first on old source, then passed after the fix; map copies synced; `python3 scripts/baseline.py verify` prints BASELINE OK. Heading posted on `BOARD-BUFFY.md` from BUCK in Central time.
**Play check:** walk, sprint, jump and vault over a step or ledge: the same step lift as before; a probe NaN or infinite ray normal, position or rise gives 0 instead of lifting the body or poisoning the pose.
**New problems:** No round marked done; real Studio Play frames on Master's MP4 clips are owed for all rounds; no Studio Play done.

### Round 08 - MovePoseRunner.turn sanitizes a stored non-finite headingSigned (fix)
**Roasted:** MovePoseRunner.turn read the stored runner headingSigned and fed it into the turn-bank yaw error without a finite guard; a NaN or infinite stored heading made the turn bank NaN and poisoned the hip Z bank for later frames.
**Fixed:** turn now checks the stored angle and uses `if type(fromAngle) ~= "number" or fromAngle ~= fromAngle or math.abs(fromAngle) == math.huge then fromAngle = angle end` before computing the yaw error, so a poisoned stored heading falls back to the current heading.
**Verified:** TEST ONLY. Round 08 test failed first on old source, then passed after the fix; map copies synced; `python3 scripts/baseline.py verify` prints BASELINE OK. Heading posted on `BOARD-BUFFY.md` from BUCK in Central time.
**Play check:** walk and sprint holding left and right turns: HG_PoseTurnBank still rises into the turn, hip Z bank still clamps at 14, and a probe NaN or infinite stored heading reads as upright turn bank 0 on that frame.
**New problems:** No round marked done; real Studio Play frames on Master's MP4 clips are owed for all rounds; no Studio Play done.

### Round 09 - FootDust.showCrater normalizes a huge-finite normal via max-scale before unit (fix)
**Roasted:** FootDust.showCrater normalized a crater surface normal with a single vector length; a huge finite normal such as (0, 1e308, 0) overflowed the squared length to infinity and produced a NaN unit normal, which then went into the crater CFrame.
**Fixed:** showCrater now scales the normal by its largest absolute component (`nScale = math.max(...)`), computes the unit vector from the scaled values, then normalizes that unit vector, so huge finite normals stay finite and unit length while ordinary normals are unchanged.
**Verified:** TEST ONLY. Round 09 test failed first on old source, then passed after the fix; map copies synced; `python3 scripts/baseline.py verify` prints BASELINE OK. Heading posted on `BOARD-BUFFY.md` from BUCK in Central time.
**Play check:** sprint, slide, roll, vault and jump landing to spawn dust craters: crater orientation still matches the ground, and a probe huge finite normal still gives a finite upward unit normal.
**New problems:** No round marked done; real Studio Play frames on Master's MP4 clips are owed for all rounds; no Studio Play done.

### Round 10 - Parkour climb start scales a huge wall normal before direction and climbNormal (fix)
**Roasted:** Parkour climb start took the wall ray normal and used it directly in direction and state.climbNormal; a huge finite wall normal overflowed the magnitude or poisoned the climb normal with NaN/infinity, breaking the climb direction.
**Fixed:** The climb start now scales the wall normal by its largest absolute component before building the climb direction and stores the scaled normal (`wScale = math.max(math.abs(nx), ...)` with the zero fallback and `state.climbNormal = { x = nx, y = ny, z = nz }`), so huge finite normals remain finite and unit-like.
**Verified:** TEST ONLY. Round 10 test failed first on old source, then passed after the fix; map copies synced; `python3 scripts/baseline.py verify` prints BASELINE OK. Heading posted on `BOARD-BUFFY.md` from BUCK in Central time.
**Play check:** climb a wall from walk, sprint or jump: the climb normal and direction match the wall as before; a probe huge finite wall normal still gives a finite climbNormal.
**New problems:** No round marked done; real Studio Play frames on Master's MP4 clips are owed for all rounds; no Studio Play done.

### Round 11 - Parkour requires strict true for climb end jump, wallrun jump, dash start and roll dive (fix)
**Roasted:** Parkour checked boolean inputs for climb end jump, wallrun jump, dash start and roll dive with truthy tests; a non-boolean truthy value such as a string or table could start a jump, dash or roll dive. Slide lines are left untouched for the pass 19 pin.
**Fixed:** Climb end jump, wallrun jump, dash start and roll dive now require `== true` on their input flags; slide input lines stay unchanged for the pass 19 pin.
**Verified:** TEST ONLY. Round 11 test failed first on old source, then passed after the fix; map copies synced; `python3 scripts/baseline.py verify` prints BASELINE OK. Heading posted on `BOARD-BUFFY.md` from BUCK in Central time.
**Play check:** climb, wall run, dash and roll normally with the real inputs: all four still start and end as before; a probe truthy non-boolean flag does not start the jump, dash or roll dive.
**New problems:** No round marked done; real Studio Play frames on Master's MP4 clips are owed for all rounds; no Studio Play done.

### Round 12 - PlayerMoves climb state sanitizes top, climbed, dir, lift and climbForward (fix)
**Roasted:** PlayerMoves read climb state fields top, climbed, dir, lift and climbForward from the attribute table or state without numeric guards; a non-number or NaN value could reach climb arithmetic and poison the climb pose or completion.
**Fixed:** The climb state now passes top, climbed, dir, lift and climbForward through safeNumber with their existing defaults before use, so non-numbers, NaN and infinity fall back to the safe defaults.
**Verified:** TEST ONLY. Round 12 test failed first on old source, then passed after the fix; map copies synced; `python3 scripts/baseline.py verify` prints BASELINE OK. Heading posted on `BOARD-BUFFY.md` from BUCK in Central time.
**Play check:** climb a wall and mantle at walk, sprint and jump: climb progress, direction, lift and completion behave as before; a probe string, NaN or infinite stored climb field falls back safely.
**New problems:** No round marked done; real Studio Play frames on Master's MP4 clips are owed for all rounds; no Studio Play done.

### Round 13 - PlayerMoves wall-probe cache scales a huge move or look direction and clears on invalid direction (fix)
**Roasted:** PlayerMoves cached wall-probe data from move and look directions; huge finite components overflowed the direction magnitude and a non-finite direction left a stale cache entry that later frames reused.
**Fixed:** The wall-probe cache now scales huge or non-finite MoveDirection and look components by their max component before direction math and clears the cache when the direction is invalid, so cached probes never come from a poisoned or stale direction.
**Verified:** TEST ONLY. Round 13 test failed first on old source, then passed after the fix; map copies synced; `python3 scripts/baseline.py verify` prints BASELINE OK. Heading posted on `BOARD-BUFFY.md` from BUCK in Central time.
**Play check:** walk, sprint, strafe and backpedal beside walls: wall probes still find the same walls and clear when moving away; a probe NaN or huge direction clears the cache instead of reusing stale results.
**New problems:** No round marked done; real Studio Play frames on Master's MP4 clips are owed for all rounds; no Studio Play done.

### Round 14 - PlayerMoves.probeClimbWall scales huge directions and validates ray hit values (fix)
**Roasted:** PlayerMoves.probeClimbWall used move and look vectors directly and trusted ray hit position, normal, distance, topY, feetY and top; huge finite inputs overflowed, and a NaN or infinite ray result could pass the hit checks and poison the climb probe. Pass 17 pinned lines had to stay intact.
**Fixed:** probeClimbWall now scales huge move and look components, validates the ray hit position, normal, distance, topY, feetY and top as finite before using them, and keeps the pass 17 pinned literals intact.
**Verified:** TEST ONLY. Round 14 test failed first on old source, then passed after the fix; map copies synced; `python3 scripts/baseline.py verify` prints BASELINE OK. Heading posted on `BOARD-BUFFY.md` from BUCK in Central time.
**Play check:** climb and vault against walls from all directions: probeClimbWall still detects the same walls and height; a probe NaN or huge move/look or ray result returns no climb instead of poisoning the state.
**New problems:** No round marked done; real Studio Play frames on Master's MP4 clips are owed for all rounds; no Studio Play done.

### Round 15 - PlayerMoves vault baseY init and landing sanitize through safeNumber (fix)
**Roasted:** PlayerMoves vault state initialized baseY from root.Position.Y and read parkourVault.baseY at landing without guards; a non-number, NaN or infinite height could poison the vault climb or landing height.
**Fixed:** Vault baseY now initializes with safeNumber(root.Position.Y, 0), and the landing height uses safeNumber(parkourVault.baseY, safeNumber(root.Position.Y, 0)), preserving the pass 19 pinned per-frame lines.
**Verified:** TEST ONLY. Round 15 test failed first on old source, then passed after the fix; map copies synced; `python3 scripts/baseline.py verify` prints BASELINE OK. Heading posted on `BOARD-BUFFY.md` from BUCK in Central time.
**Play check:** vault a low wall from walk, sprint, jump, slide and roll: vault height and landing behave as before; a probe NaN or infinite stored vault baseY lands at the safe root height instead of NaN.
**New problems:** No round marked done; real Studio Play frames on Master's MP4 clips are owed for all rounds; no Studio Play done.

### Round 16 - MoveFeel camera roll resets on HumanoidStateType.Dead (fix)
**Roasted:** MoveFeel.rollFrame checked clearing conditions for non-local, seated and paused states but not the Dead state; a player who died while turning could keep a stale camera roll applied to the camera after death.
**Fixed:** rollFrame now checks `if humanoid:GetState() == Enum.HumanoidStateType.Dead then` before computing the camera roll, calls `clear(character)` and leaves the camera roll at 0.
**Verified:** TEST ONLY. Round 16 test failed first on old source, then passed after the fix; map copies synced; `python3 scripts/baseline.py verify` prints BASELINE OK. Heading posted on `BOARD-BUFFY.md` from BUCK in Central time.
**Play check:** turn and sprint with camera roll active, then die: HG_CameraRoll returns 0, the camera returns upright without a snap, and after respawn the roll works again; seat and non-local still reset.
**New problems:** No round marked done; real Studio Play frames on Master's MP4 clips are owed for all rounds; no Studio Play done.

### Round 17 - MoveFeel arm frame resets on HumanoidStateType.Dead (fix)
**Roasted:** MoveFeel.armFrame reset arm state on non-local and seated states but not Dead; a dead body could keep a stale arm pose state or stale arm attributes into respawn.
**Fixed:** armFrame now checks `if humanoid:GetState() == Enum.HumanoidStateType.Dead then` before the character identity branch, calls forgetCharacter() and returns upright arms; the normal live path is unchanged.
**Verified:** TEST ONLY. Round 17 test failed first on old source, then passed after the fix; map copies synced; `python3 scripts/baseline.py verify` prints BASELINE OK. Heading posted on `BOARD-BUFFY.md` from BUCK in Central time.
**Play check:** walk, sprint, jump and land with arm swing active, then die: the arm animation state clears on death and restarts cleanly after respawn; seat and non-local resets still work.
**New problems:** No round marked done; real Studio Play frames on Master's MP4 clips are owed for all rounds; no Studio Play done.

### Round 18 - StancePoseRunner.frame restores and publishes stand on HumanoidStateType.Dead (fix)
**Roasted:** StancePoseRunner.frame handled seat/non-local reset paths but not the Dead state; a player who died while crouched or prone could keep the crouch/prone hip pose into death or respawn.
**Fixed:** frame now checks `if humanoid:GetState() == Enum.HumanoidStateType.Dead then` before reading the stance key, calls restorePose(state) and publish(state, "stand"), so the body returns upright and publishes stand on death.
**Verified:** TEST ONLY. Round 18 test failed first on old source, then passed after the fix; map copies synced; `python3 scripts/baseline.py verify` prints BASELINE OK. Heading posted on `BOARD-BUFFY.md` from BUCK in Central time.
**Play check:** crouch, crawl and prone, then die: the hip pose restores upright and the stance reads stand; seated and non-local resets still work; respawn starts standing.
**New problems:** No round marked done; real Studio Play frames on Master's MP4 clips are owed for all rounds; no Studio Play done.

### Round 19 - FootIK.step sanitizes a non-number or non-finite stored weight (fix)
**Roasted:** FootIK.step read `state[leg.name .. "Weight"] or 0`; a string or table weight was truthy and reached arithmetic, and a NaN or infinite weight flowed into FootIK.planted and the fade math.
**Fixed:** The leg weight now reads `local weightNow = tonumber(state[leg.name .. "Weight"]) or 0; if weightNow ~= weightNow or math.abs(weightNow) == math.huge then weightNow = 0 end` before FootIK.planted(weightNow, ...), so bad stored weights become 0 while normal weights stay unchanged.
**Verified:** TEST ONLY. Round 19 test failed first on old source, then passed after the fix; map copies synced; `python3 scripts/baseline.py verify` prints BASELINE OK. Heading posted on `BOARD-BUFFY.md` from BUCK in Central time.
**Play check:** walk, sprint, crouch and slide on stairs and slopes: feet still plant and fade normally; a probe string, table, NaN or infinite stored leg weight reads as unplanted 0 without an error.
**New problems:** No round marked done; real Studio Play frames on Master's MP4 clips are owed for all rounds; no Studio Play done.

### Round 20 - FootIK.step checks finite foot orientation and falls back to an unrotated target CFrame (fix)
**Roasted:** FootIK.step built the IK target with foot.CFrame and the foot rotation delta without checking that the foot CFrame was finite; a NaN or infinite foot orientation poisoned the planted target CFrame and IKControl target.
**Fixed:** FootIK now has `local function finiteFootCFrame(cf)`, reads `local footCFrame = foot.CFrame; local footFrameOk = finiteFootCFrame(footCFrame)` once, and uses `target.CFrame = if footFrameOk then CFrame.new(place) * (footCFrame - footCFrame.Position) else CFrame.new(place)` and `target.CFrame = if footFrameOk then footCFrame else CFrame.new(foot.Position)`, so a bad foot orientation falls back to the unrotated target.
**Verified:** TEST ONLY. Round 20 test failed first on old source, then passed after the fix; map copies synced; `python3 scripts/baseline.py verify` prints BASELINE OK. Heading posted on `BOARD-BUFFY.md` from BUCK in Central time.
**Play check:** stand, walk, sprint, crouch, slide and jump on stairs and slopes: foot orientation and IK target match the ground as before; a probe NaN or infinite foot CFrame uses the unrotated target instead of poisoning IKControl.
**New problems:** No round marked done; real Studio Play frames on Master's MP4 clips are owed for all rounds; no Studio Play done.

## Close-out

**Fix commit:** `33ce7e7f` contains the 20 fresh pass 23 rounds (all 20 tests failed first on old source before this commit) and stale pin updates. Remote main moved to pickaxe pass 18 and map pass 20 during pass 23; merge `53574be9` kept both sides and `python3 -m unittest scripts.test.test_movement_pass23` stayed 20 OK after the merge.

**Changed source files (BETA and map copies byte-identical):** `shared/MovePose.luau`, `client/MovePoseRunner.luau`, `client/FootDust.luau`, `shared/Parkour.luau`, `client/PlayerMoves.luau`, `client/MoveFeel.luau`, `client/StancePoseRunner.luau`, `client/FootIK.luau` (mirrored to `Shared/` and `Client/` map copies).

**Checks:** `python3 -m unittest scripts.test.test_movement_pass23` -> `Ran 20 tests ... OK` (each failed first on old source). `python3 -m unittest discover -s scripts/test -p 'test_movement_pass*.py'` -> `Ran 410 tests ... OK`. `python3 scripts/baseline.py verify` -> `BASELINE OK`. `python3 scripts/proof_ledger.py --check` -> clean. Focused movement groups (`test_move*.py`, `test_foot*.py`, `test_gale_long_wind.py`, `test_locomotion_owner.py`, `test_parkour.py`, `test_stance_pose.py`, `test_c_stance_key.py`, `test_vault_wire.py`, `test_r6_audit_round*.py`) pass. Full suite on the merged close-out tree: Ran 3797 tests in 97.307s, FAILED (failures=1, skipped=322); the only failure is test_the_boards_are_not_silent (board side mixed UTC/Central; BOARD-BUFFY newest 07:45 heading and BOARD-BOOFY silence; no movement failure).

**Lock / Play:** `SAVE-LOCK.md` read only, not edited. No save, no publish, no Studio Play. R6 only, joint `C0` only, never `Right Shoulder.Transform`, no R15. Boofy's 13 read-only files and the 5 protected R6 body/movement files untouched. **0 Studio Play frames**, all 20 rounds `TEST ONLY`; 0 rounds marked done.

**Exact Studio Play checklist owed for the turn lean (0 Play frames used; all TEST ONLY):**
1. Local player, default camera, walk forward with right stick/WASD and hold a left turn, then a right turn. Read `HG_PoseTurnBank`, `HG_PoseBank`, `HG_PoseWaist`, `HG_PoseLean`, `HG_CameraRoll`: turn bank rises to about 6 into the turn side, hip Z bank (with speed bank) clamps at 14, camera roll rises to about 3 into the same turn side; mirrored left/right signs are opposite.
2. Sprint forward holding the same turns: turn bank rises to about 9, camera roll to about 5, travel roll adds up to 1.5; combined hip Z bank still clamps at 14 and `HG_PoseBank` updates on the same frame as `HG_PoseTurnBank`.
3. Walk and sprint each direction row with the stick: forwardLeft/forwardRight bank 4 waist twist 6; left/right lean 2 / bank 8 / waist 10; backLeft/backRight lean -3 / bank 4 / waist 6; back lean -4; arms stay closed (armOpen 0) and stride shares 0.95 / 0.85 / 0.80 / 0.75 match. Compare silhouettes and head/chest roll against `clip-study-sheets-31-frames-pages.pdf` (clips 8865-8868) and `buffy-notes.md` sections 2-4.
4. Ease in and out: start a turn and watch the bank/waist/lean/camera roll ease in over about 0.30 s; release the stick and confirm they ease out over about 0.35 s back to upright with camera roll 0 and no snap.
5. Pause/reset: pause while turning and confirm `HG_PoseTurnBank`, `HG_PoseBank`, `HG_PoseWaist`, `HG_PoseLean` and `HG_PoseArmOpen` reset upright/closed and `HG_Stride` resets, then resume and turn again. Die, sit, enter PlatformStand, and spectate/non-local: `MoveFeel.roll` and `HG_CameraRoll` return to 0, arm and stance pose reset upright, and no roll is applied to a non-local player's camera.
6. Pass 23 guard probes: while moving through walk, sprint, jump, crouch/crawl, slide, roll, vault, dash, wall run, boost, backward and strafing, probe the new non-finite guards (MovePose gearSpeed/shortest/tuckAt/roundProof, MovePoseRunner pause/publishFeel/stepLiftTarget/turn, FootDust.showCrater normal, Parkour climb normal and strict true flags, PlayerMoves climb state/wall-probe cache/probeClimbWall/vault baseY, MoveFeel dead reset, StancePoseRunner dead reset, FootIK weight/orientation). Normal play must keep the same feel; bad values must fall back without NaN, a stale pose or a throw.
7. Regression guards: yaw turn choice, `walkReverse`, `turnAlign.RigidityEnabled`, walk clip id and `MovePose.EASE.turn = 0.18` behave as before; forward walk/run/sprint speed lean still shows 30-35 sprint vs 18-20 walk as before. Record real Play frames and results; no save, no publish. Pass 23 stays TEST ONLY until these frames exist.


### Master's call, 2026-12-17 - v794 movement is the new baseline

Master made the v794 movement the new repo baseline and it supersedes passes 17-23 movement file changes.
The exact v794 movement scripts from saved BETA place `102583151469622` v794 are now in
`projects/hidden-gems-beta/src` and the byte-identical map copies. `docs/BASELINE-MOVEMENT.md`,
`baseline/movement-v794`, `scripts/baseline.py` and the pinned movement tests/docs now record v794 values.
All non-movement work from other owners (NPC pass 1, lighting pass 2, pickaxe pass 16, map passes,
Dream-keeper phone UI) stays intact. TEST ONLY; no publish and no further save.


### Master's final call, 2026-12-17 - complete v794 restore

Master ordered a complete restore of saved BETA v794 as the new baseline with no audit gate. Every BETA
repository script is restored to v794 (movement, pickaxe, mining, NPC, lighting, HUD, map and UI); the 3
files added after v794 were removed from BETA src; map copies are synced except HL/LM-specific and Boofy
files. GitHub history keeps the old commits. TEST ONLY; no publish, no further save.
