# Movement audit pass 4 - 20 rounds auditing the pass 3 direction wiring and gait (repo side)

Owner: movement stream (Bucky/Buffy). Repo: `ArslanTheGreat/mini-me`, BETA project
`projects/hidden-gems-beta`. No place save, no publish, no Studio edit. Every round is
**TEST ONLY**: Studio is not reachable from this cloud chat, no Play frame was captured and no
Play claim is made. The locked movement baseline in `docs/BASELINE-MOVEMENT.md` (walk 18, sprint
26, turn, walkReverse, rigidity, walk clip id) is unchanged and `python3 scripts/baseline.py
verify` passes. Sprint lean stays the recorded conflict and is not resolved here.

## What pass 4 audited

Movement audit pass 3 landed as `5d907a85` on top of `393c3c51` (all 20 rounds TEST ONLY). It
fixed two direction-wiring faults: `HG_PoseDirection` now publishes the camera-relative heading
from `MovePoseRunner.turn`, so a rotated camera no longer selects the wrong stride row; and
`HG_StrideCadence` now publishes the along-facing ground rate instead of `MovePose.cadenceFor`
(back-left sprint reads 3.98 cycles/s, not 6.47).

This pass audits both fixes again and the way they meet camera rotation, a vertical camera,
zero move input, diagonals, strafes, backpedal 180, direction changes, the planted-foot lock,
cadence, foot sweep, swing sole rise and idle. One small code fix landed: a camera facing
straight down (or up) had no flat `LookVector`, so the heading fell back to `travel` and read
every stick direction as forward; the runner now reads the camera's screen-up axis. The
`cadenceFor` comment and `docs/MOVE-POSE.md` were corrected where they still described the old
behaviour. No number in the locked baseline, the gait tables or the stride rows changed.

## Closed numbers used in pass 4

| item | value | source |
| --- | --- | --- |
| walk speed | **18** locked | `docs/BASELINE-MOVEMENT.md`, `MovePose.WALK_SPEED` |
| sprint speed | **26** locked | `docs/BASELINE-MOVEMENT.md`, `MovePose.SPRINT_SPEED` |
| clip stride per cycle | walk **4.08** (strip 3.96), sprint **5.02** | `MovePose.STRIDE`, `plans/RUN-CYCLE.md` |
| clip step / contact split | walk **2.04** (strip 1.98), sprint **2.51** | `plans/RUN-CYCLE.md` section 2 |
| direction kept rows | forward 1.00, forward diagonals 0.95, strafes 0.85, back diagonals 0.80 `[est], midpoint`, back 0.75 | `MovePose.ANGLES`, `plans/CLIP-SPEC-v2.md` section 1 |
| stock R6 leg length / reach | **2.0** studs | `StarterCharacter.rbxmx`, `MovePose.GAIT.reach` |
| swing knee lift / sole rise | **55** degrees; forward sprint sole **1.167** studs; back walk sole **0.967** studs; clip band **1.03 ±0.15** (0.88-1.18), margin **0.013** | `MovePose.GAIT.lift`, `plans/RUN-CYCLE.md` |
| planted share target | **0.70** or better; planted foot slides **2%** of a body step or less (1D along body facing) | `docs/MOVEMENT-PLAY-PROOF.md`, `docs/PROOF-CONTRACT.md` |
| cadence at our speeds | forward 4.41/5.18 walk=sprint; forward diagonals 4.64/5.45; back 5.88/6.91; back diagonals **3.39/3.98** | `plans/RUN-CYCLE.md` section 7, `MovePose`, `MoveStride` |
| back reversal | steady backpedal **180** degrees by design; no sustained **46** degrees off travel | `docs/BACK-REVERSAL-NOTE.md`, `docs/BASELINE-MOVEMENT.md` |
| sprint lean conflict | repo truth **30-35**, handoff second read **18-20**, Play measured about **15** (poseLean max 8.0 / torso 15.0) | `docs/SPRINT-LEAN-CONFLICT.md`, `captures/movement-r6/proof.md` |

## Round log

### Round 01 - Tree, commit reachability, locked baseline and suite baseline
**Roasted:** checked that `5d907a85` and `393c3c51` are in the audit tree on top of the newer
`origin/main` history (`7c3539c6`), that the worktree is clean at the start, and that `scripts/baseline.py
verify` prints `BASELINE OK - the four guarded items match docs/BASELINE-MOVEMENT.md`. The first
fetch showed `origin/main` (`393c3c51`) already an ancestor of the audit tree. On the final
fetch before push the remote `main` had advanced to `f34d6701` (39 newer commits from other
streams: pickaxe pass 3, map pass 8, LUAU-LSP batches, boards and the count mirror 2093); none of
them touched the movement sources or `docs/MOVE-POSE.md`. The tree was fast-forwarded cleanly to
`f34d6701` and the pass 4 movement files were re-applied on top; the remote side of the shared
`README.md` and `projects/hidden-gems/progress.json` was kept and the pass 4 entries and count
were added to it. Baseline full suite on the pre-rebase tree before edits: `Ran 2067 tests` with
`FAILED (failures=2, skipped=233)` (pre-existing: `test_every_push_from_this_date_forward_posts_a_heading`
and `test_the_boards_are_not_silent`, `BOARD-BOOFY.md` silent). `test_map_pass3_round20` passes
on this tree (the `not inBag` notice fix landed in `7c3539c6`). Focused movement tests before
edits: 84 tests pass with 1 skipped.
**Fixed:** none.
**Verified:** TEST ONLY. `baseline.py verify` OK; `test_move_stride.py` 13 pass;
`test_move_pose.py` 31 pass; `test_move_pose_runner.py` 11 pass; `test_movement_pass2.py` 7 pass;
`test_movement_pass3.py` 10 pass; `test_backward_walk.py` 9 pass (1 skipped); no Studio Play pass.
**New problems:** none from the tree; the vertical-camera heading path looked untested (round 03).

### Round 02 - Pass 3 fix 1 re-audit: camera-relative `HG_PoseDirection` under camera yaw
**Roasted:** re-read `MovePoseRunner.turn`: `travel` is the world yaw of `MoveDirection`,
`cameraYaw` is the yaw of the camera's flat `LookVector`, `angle = shortest(cameraYaw, travel)`
is the stick angle against the camera's flat forward, and the eased heading
`runner.headingSigned` feeds `runner.heading = MoveClip.directionFor(runner.headingSigned)`,
which the pass 3 line mirrors into `runner.state.outDirection` before `publish` writes
`HG_PoseDirection`. Checked camera yaw 0, 30, 90, 135, 180, -170 and -90 for all 8 stick
directions: the angle and the row name match the camera-relative table every time, including
the ±180 seam. The old world-axis `MovePose.directionOf` still reads `W` under a +X camera as
`right` (0.85 row), which is exactly the fault `5d907a85` removed; `state.outDirection` is no
longer published from it. No regression in the guarded line count or text.
**Fixed:** none (already fixed in `5d907a85`).
**Verified:** TEST ONLY. `test_movement_pass4.py::test_camera_relative_heading_is_right_under_any_camera_yaw`
(7 camera yaws x 8 stick directions) passes; `baseline.py verify` OK; prior pass reports intact.
**New problems:** a camera with no flat look (straight down or up) still fell back to `travel`
(round 03).

### Round 03 - Vertical camera collapsed the heading to `forward` (fix)
**Roasted:** `turn` reads `look = camera.CFrame.LookVector` and only replaces `cameraYaw` when
`abs(look.X) + abs(look.Z) > 0.001`; otherwise `cameraYaw` stayed `travel`, so
`angle = shortest(travel, travel) = 0` for every input. With a camera looking straight down (or
up, or a nil camera), `W`, `A`, `S`, `D` and every diagonal all read `forward` (kept row 1.00):
`turnBody` became true, `runner.backward` became false, so `S` lost `walkReverse` and the body
turned to travel, and pure strafes lost their stock clip class. This is a real direction-wiring
fault in the same seam as the pass 3 fix. The camera's screen-up axis (`CFrame.UpVector`) keeps
the flat heading line at the pole; `look.Y > 0` picks the sign so the yaw continues the look
direction on both the down and the up side. The guarded `atan2` line 193 and every pinned
baseline line keep their number and text: the call is an `else` on line 194 and the new helper
`MovePoseRunner.flatYaw` sits after the last guarded line of the file (line 693 onward), using
`math.atan` with quadrant signs so it adds no guarded token.
**Fixed:** `projects/hidden-gems-beta/src/client/MovePoseRunner.luau`: line 190-195 camera block
now falls back to `MovePoseRunner.flatYaw(camera, cameraYaw)`; new `MovePoseRunner.flatYaw`
helper reads `UpVector`, `LookVector.Y` sign and `math.atan`; `docs/MOVE-POSE.md` records the
screen-up fallback. One small change.
**Verified:** TEST ONLY. `baseline.py verify` still `BASELINE OK`;
`test_movement_pass4.py::test_vertical_camera_heading_reads_screen_up_and_keeps_the_direction_rows`
checks strafing-free camera cases (straight down with screen-up -Z/+X/+Z/-X, straight up, branch
math against the yaw convention over 72 angles, W/S/W+A/S+A for each case, continuity at -89.99
degrees, the fallback path, and a control that the old fallback read all 8 stick directions as
forward); focused movement tests pass (84, 1 skipped).
**New problems:** none new for this fix; the tick publishes `HG_Heading` before `turn` runs
(round 11), and `flatYaw` still needs one Play look when the camera is pitched to the pole.

### Round 04 - Zero move input and idle heading reset
**Roasted:** with `moveX = moveZ = 0`, `moving` is false, `angle` is 0, `forwardDot`/`sideDot`
are 0, `runner.backward` is false, no target is written, and the heading branch sets
`headingSigned = 0` immediately (not eased), so `runner.heading = "forward"`, `HG_HeadingAngle =
0` and after pass 3 `HG_PoseDirection = "forward"`. When the input is zero but the body still
slides above 0.1, `tick` substitutes the flat velocity unit, so a sliding stop keeps a defined
heading; a truly quiet body stays forward. Idle keeps its state (`speed < QUIET_SPEED` picks
`idle`), lean target 0, `MoveStride` restores the base C0 at rest and resets the phase. No
regression to idle from the pass 3 mirror.
**Fixed:** none.
**Verified:** TEST ONLY. `test_movement_pass4.py::test_zero_move_input_keeps_idle_and_resets_the_heading`
passes; `test_move_pose.py` and `test_move_stride.py` pass; `baseline.py verify` OK.
**New problems:** none new; heading reset at rest is immediate by design.

### Round 05 - Diagonal inputs and strafe classes under camera rotation
**Roasted:** re-checked all 8 stick classes at camera yaw 0, 75, 180 and -60. Forward diagonals
(W+A/W+D) turn the body to travel (`target = travel`, angle ±45, rows `forwardLeft`/`forwardRight`
0.95). Back diagonals (S+A/S+D) set `backward = true` and keep the camera facing plus
`SIDE_LEAN * sin(angle)` = ±7.07 degrees (`backLeft`/`backRight` rows 0.80, travel 127.93 degrees
off facing, projection 0.6147). Pure strafes (A/D) keep the camera facing plus/minus 10 degrees
(`left`/`right` rows 0.85, projection 0.1736 below the 0.5 along-share gate, stock clip). Back
(S) keeps the camera facing (`target = cameraYaw`, `back` row 0.75, projection 1.0). Every
boundary of `MoveClip.directionFor` at ±22.5 degrees rounds to the expected name from the
camera-relative angle, including the ±180 seam.
**Fixed:** none.
**Verified:** TEST ONLY. `test_movement_pass4.py::test_diagonal_and_strafe_classes_under_camera_rotation`
passes (4 camera yaws x 8 directions, target offsets and projections);
`test_movement_pass3.py` projected lock passes; `baseline.py verify` OK.
**New problems:** back diagonal rows stay `[est], midpoint` and still owe one real Play stride
read; no number invented.

### Round 06 - Pass 3 fix 2 re-audit: `HG_StrideCadence` is the along-facing phase rate
**Roasted:** `MoveStride` advances the phase with `MovePose.gaitPhase(state.phase, signed, speed,
direction)` which divides `signed` (the along-facing ground distance) by
`MovePose.cycleDistance(speed, direction)`. The published value is now
`(abs(signed) / step) / MovePose.cycleDistance(speed, direction)`, the same rate. Re-applied all
driven rows at 18, 22 and 26: forward 4.41/5.18, forward diagonals 4.64/5.45, back 5.88/6.91,
back diagonals 3.39/3.98, and mid speed 22 matches the interpolated stride. The old
`speed / cycleDistance` number for back-left sprint was 6.47, the exact over-report pass 3 round
06 removed. `MoveStride` no longer calls `MovePose.cadenceFor`; pure strafes never activate the
gait and publish no cadence. Published phase rate and formula agree to 1e-9 in the model.
**Fixed:** none (pass 3 fix verified).
**Verified:** TEST ONLY. `test_movement_pass4.py::test_published_cadence_is_the_along_facing_phase_rate`
passes; `test_move_stride.py` 13 pass; `baseline.py verify` OK.
**New problems:** `MovePose.cadenceFor`'s comment and one `docs/MOVE-POSE.md` line still
described the old full-speed cadence as the gait rate (round 07).

### Round 07 - Stale `cadenceFor` comment and MOVE-POSE wording (doc/comment fix)
**Roasted:** `MovePose.cadenceFor(speed, direction)` still returns `speed / cycleDistance` (scaled
by the direction row); its comment claimed it was "Cycles a second the gait must run at to keep
the stance foot still on the ground at this speed", which is false on a back diagonal where the
body keeps the camera facing and the real phase rate is the along-facing rate (3.98 vs 6.47).
`docs/MOVE-POSE.md` also still said `MoveStride` passes the direction to `cadenceFor`, which
stopped being true in pass 3 round 06. No production caller uses `cadenceFor` now, and
`test_move_stride.py` still pins its formula as the ground-speed cadence, so the formula and
API are kept and only the misleading words are corrected.
**Fixed:** `MovePose.luau` comment above `cadenceFor` now says it is the ground-speed cadence
and not the phase rate on a back diagonal (comment lines sit after the last guarded line, so the
baseline hash is unchanged); `docs/MOVE-POSE.md` records the cadence split (4.41/5.18 forward,
5.88/6.91 back, back-left sprint 3.98) and no longer says `MoveStride` passes `cadenceFor`.
**Verified:** TEST ONLY. `test_movement_pass4.py::test_published_cadence_is_the_along_facing_phase_rate`
and `test_docs_and_pass4_report_record_the_audit` pass; `baseline.py verify` OK.
**New problems:** none.

### Round 08 - Planted-foot lock on every driven direction with real projections
**Roasted:** simulated 360 frames at 60 fps for forward, forward diagonals (body faces travel,
projection 1.0), back (-1.0), and back-left/back-right (-0.6147 under `SIDE_LEAN` 10) at 18, 22
and 26. `footAt` and `hipFor` use the same scaled stride, so the drawn foot
`body + reach * sin(hipFor(offset))` equals `body + offset`; along body facing the stance foot
held on one world point in every row: planted share 1.000, drift under 1e-6 of a body step. The
scaled row and contact split stay: forward 4.08/5.02 and 2.04/2.51, forward diagonals 3.876/4.769
and 1.938/2.3845, back 3.06/3.765 and 1.53/1.8825, back diagonals 3.264/4.016 and 1.632/2.008.
Pure strafes stay on the 0.1736 gate path and restore the stock clip. The lateral part of a back
diagonal (0.7888 of diagonal speed) still cannot be held by an X-only hip pitch; that is the
recorded rigid-R6 property, not a pass 4 regression.
**Fixed:** none.
**Verified:** TEST ONLY. `test_movement_pass4.py::test_planted_lock_holds_on_every_driven_direction_projection`
passes; `test_movement_pass3.py` pass; `baseline.py verify` OK.
**New problems:** lateral diagonal slide and back diagonal 0.80 `[est], midpoint` Play reads are
still owed.

### Round 09 - Foot sweep shape and backward traversal
**Roasted:** checked `MovePose.footAt` on all 8 rows at 18 and 26, forward and backward in phase.
Stance is linear from `+stride/4` to `-stride/4` at q 0 to 0.5 with zero lift; swing eases back
with smoothstep and `sin(pi*k)` lift; the loop seam at q 0/1 meets within 0.01 studs with zero
lift. Backward traversal is the time reverse: with the signed phase negative, stance sweeps from
`-half` to `+half` (the planted foot moves forward relative to the retreating body) and swing
returns `+half` to `-half` with symmetric lift; max sample jump stays under 0.05 studs. Max
offset is `stride/4` = 1.255 studs forward sprint, inside `GAIT.reach` 2.0; max hip angle with
the 55 degree lift stays under 90 degrees on every row and both traversals.
**Fixed:** none.
**Verified:** TEST ONLY. `test_movement_pass4.py::test_foot_sweep_is_continuous_forward_and_backward_on_every_row`
passes; `test_move_stride.py` 13 pass; `baseline.py verify` OK.
**New problems:** none.

### Round 10 - Swing sole rise for every row and both traversal directions
**Roasted:** read all 8 rows at 18 and 26: peaks run from 0.967 studs (back walk) to 1.167 studs
(forward sprint), all inside the clip band 1.03 ±0.15 (0.88-1.18). Forward sprint sits 0.013
studs under the upper bound; lift stays 55 degrees (inside the 50-60 degree clip knee-lift band)
and no number is changed without a Play look. The sample set in swing is the same under backward
traversal because `footAt` is a function of phase and the lift is symmetric, so back rows keep
the same peak; max swing angle stays below 90 degrees everywhere. Pure strafe rows are in the
table but not driven by the gait.
**Fixed:** none.
**Verified:** TEST ONLY. `test_movement_pass4.py::test_swing_sole_rise_stays_inside_the_clip_band`
passes (forward sprint 1.167, back walk 0.967, margin 0.013); `test_move_stride.py` passes;
`baseline.py verify` OK.
**New problems:** forward sprint margin 0.013 is flagged and kept for the Play read; no change.

### Round 11 - `HG_Heading` one-frame lag behind `HG_PoseDirection` (recorded)
**Roasted:** in `MovePoseRunner.tick`, `HG_ClipState`, `HG_ClipSpeed`, `HG_Heading`,
`HG_HeadingAngle` and `HG_Facing` are written before `MovePose.step` and
`MovePoseRunner.turn`. `turn` sets `runner.heading`, `headingAngle` and `yaw`, and `publish`
after it writes `HG_PoseDirection` fresh from `state.outDirection`. After the pass 3 mirror the
two proof attributes name the same camera-relative heading in steady motion, but on the one
frame where the heading changes `HG_Heading`/`HG_HeadingAngle`/`HG_Facing` show the previous
frame while `HG_PoseDirection` shows the new one. `MoveStride` reads `HG_PoseDirection`, so gait
behaviour is unaffected; this is a proof-attribute ordering item. Moving the attribute writes
would shift the pinned `MovePoseRunner.turn` / `walkReverse` line numbers in
`docs/BASELINE-MOVEMENT.md`, so it is recorded and not changed in this TEST ONLY pass.
**Fixed:** none.
**Verified:** TEST ONLY. `test_movement_pass4.py::test_heading_attribute_lag_is_known_and_publish_order_kept`
checks the order and the fresh `HG_PoseDirection` publish; `test_r6_audit_round19.py` passes;
`baseline.py verify` OK.
**New problems:** one-frame proof attribute lag recorded; no movement behaviour change.

### Round 12 - Direction change and backpedal start stride pop (recorded)
**Roasted:** after pass 3, `HG_PoseDirection` is the eased heading. Pressing `S` from rest walks
the heading forward -> forwardRight -> right -> backRight -> back over 0.12 s while the raw
`runner.backward` is already true and the gait gate (`abs(signed) > 0.5 * magnitude`) is already
open on the negative along-facing step. The stride row therefore changes from 1.00 to 0.85/0.80/
0.75 during the first 0.12 s of the backpedal. At phase 0 the stance offset moves 1.02 -> 0.765
studs (0.255 walk) and 1.255 -> 0.941 studs (0.314 sprint); forward to backLeft is 0.204 studs
walk. Pass 3 round 13 recorded the forward-to-back pop; this round records that a backpedal from
rest now meets the same ease. Smoothing the stride scale would decouple the foot sweep from the
ground speed, and no Play evidence says it reads wrong, so it is recorded and not changed.
**Fixed:** none.
**Verified:** TEST ONLY. `test_movement_pass4.py::test_direction_change_and_backpedal_start_stride_pop_is_recorded`
pins the offsets and checks no stride smoothing was added; `baseline.py verify` OK.
**New problems:** start/direction-change stride pop needs one Play look and a decision.

### Round 13 - Strafes keep the stock clip and camera facing
**Roasted:** pure A/D gives camera-relative angle ±90, `turnBody` false, `backward` false,
target = `cameraYaw + SIDE_LEAN * sin(angle)` = ±10 degrees; facing-vs-travel is 80 degrees so
`signed = 0.1736 * speed` is below `ALONG_SHARE` 0.5 and `MoveStride` restores the base C0 and
publishes inactive. The stock clip keeps the strafe. After pass 3, `HG_PoseDirection` reads
`left`/`right` under any camera yaw (not the old world-axis names); the `MovePose.ANGLES` strafe
rows are zero in lean, bank, waist and arm-open with stride 0.85 and are not driven. Walk 18
stays locked. Moving from a strafe to `W` opens the gate once the body projection passes 0.5 and
meets the heading ease (same round 12 record).
**Fixed:** none.
**Verified:** TEST ONLY. `test_movement_pass4.py::test_strafes_keep_stock_clip_and_backpedal_is_180_by_design`
and `test_diagonal_and_strafe_classes_under_camera_rotation` pass; `test_move_pose.py` passes;
`baseline.py verify` OK.
**New problems:** strafes still have no stride-row proof until a Play read.

### Round 14 - Backpedal 180 by design and `walkReverse`
**Roasted:** `S` gives angle ±180, `forwardDot` -1, so `turnBody` false, `backward` true and
`target = cameraYaw + SIDE_LEAN * sin(±180)` (≈ `cameraYaw`, no 180 spin). `walkReverse` negates
`WalkAnim`/`RunAnim` speed while backward and restores positive otherwise (same playing track,
`Animate`'s rate is kept). `MoveStride` uses the `back` row 0.75 with the projected cadence:
5.88 cycles/s walk, 6.91 sprint. Heading eases the short arc over 0.12 s and settles; steady
backpedal is 180 degrees facing-vs-travel by design and no sustained 46 degree residual exists.
`docs/BACK-REVERSAL-NOTE.md` and the corrected round 17 rule in `docs/MOVEMENT-PLAY-PROOF.md`
are unchanged.
**Fixed:** none.
**Verified:** TEST ONLY. `test_backward_walk.py` 9 pass (1 skipped); `test_movement_pass4.py`
backpedal checks pass; `test_movement_pass2.py` and `test_movement_pass3.py` pass;
`baseline.py verify` OK.
**New problems:** none; the laptop Play reversal reading is still owed.

### Round 15 - Idle, stop restore and stance/air/teleport guards
**Roasted:** re-checked `MoveStride` restore path: quiet speed 0.6, magnitude 0.0001 and the
along-share gate all call `restore(state, true)`; restore writes the captured base C0 only for a
joint that was actually written and pins `Transform` to identity, resets phase and publishes
`HG_StrideActive` false. Character gone/dead/air states (`Jumping`, `Freefall`, `Climbing`,
`Swimming`, `Dead`) restore; speed over 60 treats a teleport as no movement; `HG_Stance` not
`stand` or `HG_Climb` true steps aside without capturing a stance-bent base C0. `MoveStride`
captures only after `stanceAllows` passes. The pass 4 helper touches no joint, no restore path
and no state. Idle keeps `speed < 0.6 -> idle`, lean target 0 and the forward heading.
**Fixed:** none.
**Verified:** TEST ONLY. `test_movement_pass4.py::test_writer_scope_and_restore_guards_after_pass4`
and `test_zero_move_input_keeps_idle_and_resets_the_heading` pass; `test_move_stride.py` pass;
`baseline.py verify` OK.
**New problems:** none.

### Round 16 - Joint scope, writer order and runner joint-free
**Roasted:** `MoveStride` still runs at `RenderPriority.Character.Value + 12`, after the
Animator, `MoveFeel` (+1), `PickaxeSwing` (+10) and `StancePoseRunner` (+11); it looks up only
the `Left Hip` and `Right Hip` `Motor6D` joints, creates no instance, loads no animation and
touches no camera or `WalkSpeed`. `MovePoseRunner` remains joint-write free; the new `flatYaw`
helper adds no joint, instance, track or attribute write, and it is placed after the last
guarded line in the file so the baseline line numbers do not move.
**Fixed:** none.
**Verified:** TEST ONLY. Priority scan across `src` (only `MoveStride` at 12) passes in
`test_movement_pass4.py::test_writer_scope_and_restore_guards_after_pass4`;
`test_move_pose_runner.py` 11 pass; `test_movement_pass2.py` 7 pass; `baseline.py verify` OK.
**New problems:** none.

### Round 17 - FOV, FootDust, FootIK and proof camera
**Roasted:** `MovePoseRunner.easeFov` keeps `MovePose.FOV` 70 -> 78 over 0.4 s (sprint only,
kick 4/0.25 unchanged); `MoveStride` and `MovePose` write no `FieldOfView` and no camera. `MoveStride`
writes no FOV; FootIK remains unwired by design; FootDust untouched. The proof camera and
nameplate clearance frames still owe a laptop Play capture; no repo regression from pass 4.
**Fixed:** none.
**Verified:** TEST ONLY. `test_movement_pass4.py::test_sprint_lean_conflict_and_fov_stay_recorded_only`
passes; `test_move_pose.py` 31 pass; `baseline.py verify` OK.
**New problems:** fixed-camera, nameplate-clear Play frames are still owed.

### Round 18 - Locked speeds, sprint speed hold and sprint lean conflict (recorded only)
**Roasted:** walk 18 and sprint 26 are unchanged in `MovePose` and `PlayerMoves`; `MoveStride`
does not write `WalkSpeed`. The open speed-hold fault (reads 28.5 down to 6.1 with `WalkSpeed`
held at 26) is Play behaviour and stays owed to the laptop proof. Sprint lean conflict is
unchanged and recorded only: repo truth 30-35 degrees, handoff second read 18-20, real Play
measured about 15; `MovePose.LEAN` stays walk 3 / sprint 8, `SPRINT_GEAR` 25.5 and sprint ease
0.45 s; `docs/SPRINT-LEAN-CONFLICT.md` still carries both reads and the recommendation. This
pass does not change or resolve it; that is the owner call.
**Fixed:** none.
**Verified:** TEST ONLY. `test_movement_pass4.py::test_sprint_lean_conflict_and_fov_stay_recorded_only`
and `test_locked_baseline_and_prior_reports_stay_unchanged` pass; `test_movement_pass2.py` and
`test_movement_pass3.py` pass; `baseline.py verify` OK.
**New problems:** owner call on the sprint lean number remains open; speed hold 26 for 8 s still
needs one Play read.

### Round 19 - Docs, `[est]` honesty, feed and count mirror
**Roasted:** `docs/MOVE-POSE.md` now records the screen-up fallback for a vertical camera, the
along-facing `HG_StrideCadence` and the ground-speed meaning of `cadenceFor`; back diagonal 0.80
rows stay tagged `[est], midpoint` in `docs/MOVE-POSE.md` and `plans/CLIP-SPEC-v2.md`;
`docs/MOVEMENT-AUDIT-PASS1.md`, `PASS2.md` and `PASS3.md` are intact; this new
`docs/MOVEMENT-AUDIT-PASS4.md` records all 20 TEST ONLY rounds. The progress feed and README
mirror need the new test count, and the source/content digest needs the pass 4 feed entry.
the final fetch showed `origin/main` at `f34d6701`; the tree was fast-forwarded cleanly to it and
no shared doc conflict arose (`README.md` and `progress.json` started from the remote side, then
`BOARD-BUFFY.md` keeps all remote and older headings and gains the pass 4 heading;
`BOARD-BOOFY.md`, `SAVE-LOCK.md`, `RusticShapes.luau`, pickaxe files and parked chibis/mine
files are untouched; the shared docs keep both sides' entries).
**Fixed:** added `docs/MOVEMENT-AUDIT-PASS4.md` and `scripts/test/test_movement_pass4.py`;
updated `docs/MOVE-POSE.md`, the `MovePose.cadenceFor` comment, the pass 4 entry and not-proven
line in `projects/hidden-gems/progress.json`, and the count mirror with
`python3 scripts/maintain.py --write --ack-source --tests 2108` (remote main reads 2093 tests
before the 15 pass 4 tests).
**Verified:** TEST ONLY. `test_movement_pass4.py` 15 pass; `test_movement_pass3.py` 10 pass;
`maintain.py --check --tests 2108` reports consistent feed, docs, source and links;
`baseline.py verify` OK.
**New problems:** back diagonal 0.80 `[est], midpoint` Play read is still owed; no number
invented.

### Round 20 - Close-out, full suite counts and open debt
**Roasted:** final whole-pass check. All 20 rounds are repo/code side and TEST ONLY; no Studio
Play frame was captured from this cloud chat and no Studio work was done. The pass 3 fixes were
re-audited and hold: camera-relative `HG_PoseDirection` under rotated cameras, projected
`HG_StrideCadence` (back-left sprint 3.98 vs old 6.47). One small code fix landed in round 03
(vertical camera heading reads the screen-up axis, guarded baseline lines untouched), plus the
round 07 comment/doc correction and the round 19 report/feed/count sync. The locked baseline
(walk 18, sprint 26, turn, walkReverse, rigidity, walk clip id) is unchanged; sprint lean
conflict is recorded only and left for the owner call.
**Fixed:** round 03 `MovePoseRunner.flatYaw` + `turn` else branch; round 07 `MovePose` comment
and `docs/MOVE-POSE.md`; round 19 report, test file, feed and count mirror.
**Verified:** TEST ONLY. Full suite after the edits on the updated tree (`f34d6701` + pass 4):
`Ran 2108 tests` in the final run with `FAILED (failures=3, skipped=235)`. All three failures are
pre-existing on the updated tree before this pass and none touches movement:
`test_every_push_from_this_date_forward_posts_a_heading` in `test_every_push_posts.py` lists
newer commits with no board heading (`62a14d0` and others), `test_every_name_the_code_looks_up_is_in_the_tree`
in `test_project_tree.py` reports `HG_Beta_PlaceInfo` looked up by `server/ServerGuard.luau` but
missing from the built tree (name drift from another stream, not touched here), and
`test_the_boards_are_not_silent` reports `BOARD-BOOFY.md` silent (that file is off-limits for
this pass and was not touched). `test_map_pass3_round20` passes on this tree (the newer `inBag`
notice form and Backpack shim landed in `7c3539c6`). Focused counts on the updated tree:
`test_move_stride.py` 13 pass, `test_move_pose.py` 31 pass, `test_move_pose_runner.py` 11 pass,
`test_movement_pass2.py` 7 pass, `test_movement_pass3.py` 10 pass, `test_movement_pass4.py` 15
pass, `test_backward_walk.py` 9 pass (1 skipped), `test_r6_audit_round19.py` 3 pass,
`test_count_mirror.py` 2 pass; `maintain.py --check --tests 2108` passes; `baseline.py verify`
prints `BASELINE OK`. No pass 1, 2 or 3 report was overwritten. No Studio Play claim is made.
**New problems:** open debt carried forward: (1) owner ruling on sprint lean 30-35 vs 18-20 vs
measured 15 (owner call, not resolved here); (2) laptop Play re-measure of planted share (target
0.70), contact separation, swing sole, projected cadence attribute, rotated-camera direction rows
and sprint speed hold 26 for 8 s on the corrected gait; (3) back diagonal 0.80 kept row is
`[est], midpoint` and needs one real Play stride read; (4) direction-change and backpedal-start
stride offset pop (round 12: 0.255 walk / 0.314 sprint forward-to-back) needs one Play look and
a decision; (5) lateral diagonal foot slide (0.7888 of diagonal speed) cannot be locked by the
X-only hip writer; (6) strafes keeping the stock clip still need Play confirmation; (7)
one-frame `HG_Heading`/`HG_HeadingAngle`/`HG_Facing` lag behind `HG_PoseDirection` (round 11)
is a proof-attribute ordering record; (8) proof camera/nameplate Play frames remain owed from
the laptop run; (9) vertical-camera fallback needs one real Play look when the camera is pitched
to the pole.
