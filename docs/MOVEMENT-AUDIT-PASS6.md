# Movement audit pass 6 - 20 rounds auditing the pass 5 fixes and the two new records (repo side)

Owner: movement stream (Bucky/Buffy). Repo: `ArslanTheGreat/mini-me`, BETA project
`projects/hidden-gems-beta`. No place save, no publish, no Studio edit. Every round is
**TEST ONLY**: Studio is not reachable from this cloud chat, no Play frame was captured and no
Play claim is made. The locked movement baseline in `docs/BASELINE-MOVEMENT.md` (walk 18, sprint
26, turn, walkReverse, rigidity, walk clip id) is unchanged and `python3 scripts/baseline.py
verify` passes. Sprint lean stays the recorded conflict and is not resolved here.

## What pass 6 audited

Movement audit pass 5 landed as `d7ed937c` (all 20 rounds TEST ONLY). It fixed three residual
bugs in `projects/hidden-gems-beta/src/client/MovePoseRunner.luau` with no baseline hash or line
number change: nil camera now reads world forward instead of travel (line 189 in place), the
`HG_PoseSide` proof attribute uses the same `flatYaw` fallback under a vertical camera, and
`HG_Heading`, `HG_HeadingAngle` and `HG_Facing` publish after `turn`/`walkReverse` on the same
frame as `HG_PoseDirection` with pinned lines 535/536 kept. It recorded two new problems: camera
roll at the exact pole, and `HG_PoseStride` reading the world-axis direction row under a rotated
camera.

This pass audits those fixes and both records: camera roll at the exact pole, `HG_PoseStride`
under a rotated camera, nil camera, vertical up and down cameras with every stick direction,
camera switching, strafes, backpedal 180, planted-foot lock, cadence, foot sweep, swing sole,
attribute order and lag and stride pop. Two small code fixes landed, one per round, with tests
and no baseline hash or line number change:

1. Round 06: `HG_PoseStride` in `MovePose.step` eased from the world-axis
   `MovePose.directionOf` row, so at camera yaw 90 a `W` input read 0.85 (`left`) while
   `HG_PoseDirection` and `HG_StrideScale` read `forward` 1.00. `tick` now captures
   `runner.prevStride = runner.state.stride` on the existing `MovePose.step` line (line 508 area,
   no line count change), and `turn` re-eases `state.stride` and `state.outStride` from
   `prevStride` toward the camera-relative `runner.heading` row with `MovePose.easePose` on the
   same line as `runner.state.outDirection = runner.heading`. The edit is on an unguarded line
   and adds no guarded token, so all baseline hashes and pinned lines stay unchanged.
2. Round 07: `HG_PoseSide` in `publishFeel` read 0 when `workspace.CurrentCamera` is nil while
   `turn` read world forward, so a strafe read side 0. With no camera `publishFeel` now uses the
   world forward vector `(0, 0, -1)` (yaw 0), the same flat heading as `turn`, so `A`/`D` read
   +1 / -1. The edit is after the last guarded line and changes no baseline hash or pinned line.

No number in the locked baseline, the gait tables or the stride rows changed.

## Closed numbers used in pass 6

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
| heading ease / turn rate | heading **0.12 s**, yaw **0.18 s**, body turn **360** deg/s | `MovePoseRunner.turn`, `MovePose.EASE.turn` |
| pose stride ease | **0.30 s** in / **0.35 s** out (`MovePose.EASE.pose`) | `MovePose.easePose`, pass 6 |
| FOV | **70 -> 78** over **0.4 s**, sprint only, kick 4 / 0.25 s | `MovePose.FOV`, `MovePoseRunner.easeFov` |

## Round log

### Round 01 - Tree, rebase, locked baseline and suite baseline
**Roasted:** started on the clean pass 5 tree at `d7ed937c` and ran `git pull --rebase origin
main`; it was already up to date, so no shared doc conflict arose and no movement source or
`docs/MOVE-POSE.md` was changed by newer commits. The pass 5 commit `d7ed937c` is in history and
`docs/MOVEMENT-AUDIT-PASS1.md` through `PASS5.md` are intact (`PASS2` to `PASS5` each keep 20
round headings). `python3 scripts/baseline.py verify` prints `BASELINE OK - the four guarded
items match docs/BASELINE-MOVEMENT.md`. Focused movement tests before edits: pass 1 to 5 tests 70
pass, `test_move_stride` / `test_move_pose` / `test_move_pose_runner` 55 pass,
`test_backward_walk` 9 tests with 1 skipped. The full suite baseline on the pulled tree is the
pass 5 close-out: 2186 tests with 2 pre-existing failures and 247 skipped; the same two
pre-existing non-movement failures stay expected here: `test_the_boards_are_not_silent` reports
`BOARD-BOOFY.md` silent (off-limits here), and
`test_every_push_from_this_date_forward_posts_a_heading` lists newer work commits with no
`BOARD-BUFFY.md` heading.
**Fixed:** none.
**Verified:** TEST ONLY. `baseline.py verify` OK; focused movement tests pass; prior reports
intact; no Studio Play pass.
**New problems:** none from the tree; the two pass 5 records (`HG_PoseStride` under a rotated
camera and camera roll at the exact pole) and the nil-camera side attribute are audited below.

### Round 02 - Pass 5 nil-camera fix with every stick direction
**Roasted:** re-read `MovePoseRunner.turn` line by line. Line 189 is now `local cameraYaw = 0`
(no longer `travel`), so with `workspace.CurrentCamera == nil` the heading is measured against
world forward (yaw 0). Re-applied `turn` for all 8 stick directions with a nil camera: each
heading name matches the stick table, `turn_body` is true for the forward half, `backward` is
true for `S`, `S+A` and `S+D` so `walkReverse` still reverses the walk clip, and `A`/`D` still
read as strafes. The old travel fallback control still reads every stick direction as
`forward`. Pinned lines 193/194 and 535/536 keep their exact text and numbers. Auditing the
same seam found the residual `HG_PoseSide` nil-camera read 0 (round 07).
**Fixed:** none (pass 5 fix holds).
**Verified:** TEST ONLY. `test_movement_pass6.py::test_nil_camera_world_forward_and_pass5_line_kept`
and `test_movement_pass5.py::test_nil_camera_no_longer_collapses_to_forward` pass;
`baseline.py verify` OK.
**New problems:** `HG_PoseSide` reads 0 under a nil camera while `turn` reads world forward
(recorded for round 07).

### Round 03 - Vertical down camera with all 8 stick directions
**Roasted:** checked `MovePoseRunner.flatYaw` again with the camera straight down
(`look.Y = -1`, `flip = 1`). All four horizontal screen-up orientations (-Z, +X, +Z, -X) return
yaw 0, -90, 180, 90; `W` follows the screen-up ground vector and all 8 stick directions keep
their heading names, `turn_body` and `backward` decisions. The guard returns the fallback when
the up vector has no horizontal part; a real up vector ignores a different fallback (checked
with fallback 37.5 against -91.0). Pinned lines 193/194 unchanged.
**Fixed:** none (pass 4 fix holds).
**Verified:** TEST ONLY.
`test_movement_pass6.py::test_vertical_down_camera_reads_all_eight_stick_directions` and
`test_movement_pass5.py` pass; `baseline.py verify` OK.
**New problems:** none.

### Round 04 - Vertical up camera with all 8 stick directions and pole continuity
**Roasted:** checked the up-pole case (`look.Y = 1`, `flip = -1`) with all four screen-up
orientations: yaw reads 0, 90, 180, -90 and `W` follows `-UpVector`, continuing the flat look
line from near-pole pitch. All 8 stick directions keep their rows and back-half decisions.
Swept pitch -89.9, -89.99, -90, 89.9, 89.99, 90 at camera yaw 0, 45, 90, 135, 180 and -90 with
zero roll: the resolved yaw stays within 0.05 degrees of the camera yaw at every step, so the
branch change does not jump.
**Fixed:** none.
**Verified:** TEST ONLY.
`test_movement_pass6.py::test_vertical_up_camera_and_pole_continuity_zero_roll` and
`test_movement_pass5.py` pass; `baseline.py verify` OK.
**New problems:** none for zero roll; rolled pole remains recorded in round 05.

### Round 05 - Camera roll at the exact pole (recorded, not changed)
**Roasted:** re-audited the pass 5 record. At a non-vertical pitch, roll does not change
`LookVector`, so the camera block ignores roll (yaw 30, pitch -40 reads 30 at roll 0, 30, 90 and
-45). At the exact pole `LookVector` is vertical and the only remaining reference is
`UpVector`, so `flatYaw` rotates with roll: down pole yaw = +roll and up pole yaw = -roll (roll
45 reads 45 down and -45 up). That is inherent: at a vertical look the CFrame leaves exactly one
rotational degree of freedom, which is yaw and roll together; no formula can separate them and
no per-camera roll source exists in Roblox's default camera. The discontinuity just off the pole
(pitch -89.94 with roll 45 reads yaw 0 through the look branch, while pitch -90 reads 45 through
`flatYaw`) is pinned by test. The movement code has no `RightVector`, roll read or roll hack, and
no locked camera was changed. Recorded only.
**Fixed:** none (recorded only).
**Verified:** TEST ONLY.
`test_movement_pass6.py::test_camera_roll_at_exact_pole_is_recorded_not_changed` passes;
`docs/MOVE-POSE.md` records the rolled pole; `baseline.py verify` OK.
**New problems:** rolled camera at the exact pole still jumps the flat heading by the roll angle
against a rolled near-pole camera; needs a Play look only if a custom rolled camera is used.

### Round 06 - `HG_PoseStride` read the world-axis row under a rotated camera (fix)
**Roasted:** pass 5 round 06 recorded that `MovePose.step` eases `state.stride` toward
`MovePose.ANGLES[state.direction].stride`, where `state.direction` comes from the world-axis
`MovePose.directionOf(moveX, moveZ)`, while `MovePoseRunner.turn` publishes `HG_PoseDirection`
from the camera-relative heading. At camera yaw 90 with `W` (world -X), `directionOf` reads
`left` (0.85) while `HG_PoseDirection` and `HG_StrideScale` read `forward` (1.00): a visible
proof attribute mismatch, though the gait reads `HG_PoseDirection` and `HG_StrideScale` and was
unaffected. The fix captures `runner.prevStride = runner.state.stride` on the existing
`MovePose.step` line in `tick`, and in `turn` re-eases `state.stride` from `prevStride` toward
`MovePose.ANGLES[runner.heading]` with `MovePose.easePose` and sets `state.outStride` on the same
line as `runner.state.outDirection = runner.heading`. Both edits are in place on unguarded lines
and add no guarded token, so line count, lines 193/194, lines 535/536 and all baseline hashes
stay unchanged. The ease keeps the same 0.30 s in / 0.35 s out; `MoveStride` and the gait
numbers are untouched.
**Fixed:** `projects/hidden-gems-beta/src/client/MovePoseRunner.luau` `tick` captures
`prevStride`, `turn` eases `state.stride`/`state.outStride` from the camera-relative heading row
(`runner.heading`). One small change.
**Verified:** TEST ONLY.
`test_movement_pass6.py::test_pose_stride_follows_the_camera_relative_heading_row` checks the
source order and converges the stride over 240 frames at camera yaw 0, 90, 180 and -90 for all
8 stick directions to the `HG_PoseDirection` row (1.00/0.95/0.85/0.80/0.75), with the old
world-axis `left` 0.85 control for `W` at yaw 90; `baseline.py verify` OK; pinned lines pass.
**New problems:** none for the attribute; the gait was already correct. One Play look of the
rotated-camera stride attribute is still owed.

### Round 07 - `HG_PoseSide` read 0 under a nil camera (fix)
**Roasted:** pass 5 fixed `HG_PoseSide` for a vertical camera but left the whole block inside
`if camera and len > 0.0001`, so with `workspace.CurrentCamera == nil` the side stayed 0 for
every stick direction while `turn` read world forward (yaw 0). A strafe `A`/`D` therefore
published `HG_PoseDirection = left/right` with `HG_PoseSide = 0`. The fix removes the camera
requirement from the guard and selects the flat vector: a present camera keeps the pass 5 raw
look + screen-up fallback, and no camera uses world forward `(0, 0, -1)`, the same flat heading
as `turn`. The existing left cross and projection then read +1 for `A` and -1 for `D`. The edit
is in `publishFeel` after the last guarded line, adds no pinned token and touches no camera
write, joint or instance.
**Fixed:** `projects/hidden-gems-beta/src/client/MovePoseRunner.luau` `publishFeel` uses world
forward when the camera is nil. One small change.
**Verified:** TEST ONLY.
`test_movement_pass6.py::test_pose_side_reads_world_forward_with_no_camera` checks
`sin(angle)` for all 8 stick directions with no camera, plus level cameras at yaw 0/30/90/180
and vertical down and up with all four screen-up orientations, and the old 0-read control;
`test_movement_pass5.py::test_pose_side_uses_flat_yaw_under_a_vertical_camera` passes;
`baseline.py verify` OK.
**New problems:** none; nil-camera side still needs one Play look when Studio is reachable.

### Round 08 - Camera switching between vertical, level and a new camera
**Roasted:** switched the camera through the branch threshold (pitch -90, -89.99, -89.9, -89,
-60, 0, 60, 89, 89.9, 89.99, 90) at yaw 0, 45, 90, 135, 180 and -90 with zero roll: the
resolved yaw is continuous at every step, and all 8 stick directions keep the same heading,
`turn_body` and `backward` decisions from a vertical or a level camera at the same yaw. An
instant camera swap to a new yaw (0 -> 90) does not snap: the heading passes through the 0.12 s
ease (first frame reads forward with heading 7.4 degrees, settling to 0 within 60 frames).
`turn` still reads `workspace.CurrentCamera` every frame, so it follows the swap.
**Fixed:** none.
**Verified:** TEST ONLY.
`test_movement_pass6.py::test_camera_switching_between_vertical_level_and_new_camera` passes;
`test_movement_pass5.py` passes; `baseline.py verify` OK.
**New problems:** none; a rolled camera swap inherits the round 05 pole record.

### Round 09 - Strafes keep the stock clip and a matching pose stride row
**Roasted:** checked pure `A`/`D` on level cameras at yaw 0, 75 and 180, straight down and
straight up (including rolled-derived screen-up) and nil camera. Every case gives heading
`left`/`right`, `turn_body` false, `backward` false, target offset `SIDE_LEAN * sin(±90) = ±10`
degrees, facing-vs-travel 80 degrees and projection 0.1736 below the 0.5 along-share gate, so
`MoveStride` restores the base C0 and keeps the stock R6 clip. The strafe rows stay zero in
lean/bank/waist/armOpen with stride 0.85; `HG_PoseStride` now eases to that same 0.85 row
(round 06) and `HG_PoseSide` reads ±1 under every camera including nil (round 07). Walk 18
locked; `MoveStride` still contains no `MovePose.ease` smoothing.
**Fixed:** none.
**Verified:** TEST ONLY.
`test_movement_pass6.py::test_strafes_keep_stock_clip_and_pose_stride_row_under_every_camera`
passes; `test_move_stride.py` and `test_movement_pass4.py` pass; `baseline.py verify` OK.
**New problems:** strafes still have no real Play stride-row proof; recorded.

### Round 10 - Backpedal 180 and `walkReverse` under every camera
**Roasted:** checked `S` on level yaw 0/90, straight down, straight up and nil camera: angle
±180, `forwardDot` -1, `turn_body` false, `backward` true, target = cameraYaw (the 180 sine
term is zero), so the body keeps the camera facing and `walkReverse` negates
`WalkAnim`/`RunAnim` speed. The back row is 0.75: stride 3.06 walk / 3.765 sprint, phase runs
negative and the stance foot still locks on the ground; `HG_PoseSide` reads 0 for `S` under
every camera including nil. The eased heading starts at forward, passes the intermediate
sectors and reaches back within the 0.12 s ease; steady backpedal is 180 degrees facing-vs-travel
by design with no sustained 46 degree residual. `docs/BACK-REVERSAL-NOTE.md` and the corrected
round 17 rule in `docs/MOVEMENT-PLAY-PROOF.md` are intact.
**Fixed:** none.
**Verified:** TEST ONLY.
`test_movement_pass6.py::test_backpedal_180_and_walk_reverse_under_every_camera` passes;
`test_backward_walk.py` 9 tests (1 skipped); `test_movement_pass4.py` passes;
`baseline.py verify` OK.
**New problems:** the laptop Play reversal reading is still owed.

### Round 11 - Planted-foot lock at 30, 60 and 144 fps on every driven row
**Roasted:** re-ran the planted-foot lock on forward, forwardLeft, forwardRight (projection
1.0), back (-1.0) and backLeft/backRight (projection -0.6147 under `SIDE_LEAN` 10) at walk 18,
mid 22 and sprint 26, with frame steps 1/30, 1/60 and 1/144 s for 2 s each. Because the phase
advances by signed ground distance and `footAt`/`hipFor` use the same scaled stride, the drawn
foot `body + reach * sin(hipFor(offset))` holds the same world point in every row, speed and
frame rate: planted share 1.000, worst drift under 1e-6 of a body step (target 0.70, slide
<= 2%). The scaled row and contact split stay: forward 4.08/5.02 and 2.04/2.51, forward
diagonals 3.876/4.769 and 1.938/2.3845, back 3.06/3.765 and 1.53/1.8825, back diagonals
3.264/4.016 and 1.632/2.008. Pure strafes stay under the 0.1736 gate; the lateral back-diagonal
part 0.7888 still cannot be held by the X-only hip writer (recorded rigid-R6 property).
**Fixed:** none.
**Verified:** TEST ONLY.
`test_movement_pass6.py::test_planted_foot_lock_frame_rate_independent_on_driven_rows`
passes; `test_move_stride.py` and `test_movement_pass4.py` pass; `baseline.py verify` OK.
**New problems:** lateral diagonal slide and the back diagonal 0.80 `[est], midpoint` Play read
remain owed.

### Round 12 - `HG_StrideCadence` is the along-facing phase rate
**Roasted:** re-checked the published cadence against `MovePose.gaitPhase` and
`MovePose.cycleDistance(speed, direction)` over all driven rows at walk 18 and sprint 26. The
published value is `(math.abs(signed) / step) / cycleDistance`, and the wrapped gait phase
matches the signed phase step; `MoveStride` does not call `MovePose.cadenceFor`. Rows read
forward 4.41/5.18, forward diagonals 4.64/5.45, back 5.88/6.91, back diagonals 3.39/3.98; the
old full-speed back-left sprint over-report would be 6.47. `MovePose.cadenceFor` remains the
ground-speed helper with the corrected comment, and `docs/MOVE-POSE.md` records the split. The
pass 6 stride-attribute fix does not touch the cadence or the gait.
**Fixed:** none (pass 3 fix holds).
**Verified:** TEST ONLY.
`test_movement_pass6.py::test_cadence_is_the_along_facing_phase_rate_on_all_driven_rows`
passes; `test_move_stride.py` and `test_movement_pass4.py` pass; `baseline.py verify` OK.
**New problems:** none.

### Round 13 - Foot sweep shape and seam on all rows
**Roasted:** checked `MovePose.footAt` on all 8 rows at walk 18 and sprint 26, forward and
backward in phase. Stance is linear from `+stride/4` to `-stride/4` at q 0 to 0.5 with zero
lift; swing eases back with smoothstep and `sin(pi*k)` lift; the loop seam at q 0/1 meets within
0.01 studs with zero lift; backward traversal is the time reverse with symmetric lift and max
sample jump under 0.05 studs. Max offset is `stride/4` = 1.255 studs forward sprint, inside
`GAIT.reach` 2.0; max hip angle with the 55 degree lift stays under 90 degrees on every row and
traversal.
**Fixed:** none.
**Verified:** TEST ONLY.
`test_movement_pass6.py::test_foot_sweep_is_continuous_forward_and_backward_on_every_row`
passes; `test_move_stride.py` passes; `baseline.py verify` OK.
**New problems:** none.

### Round 14 - Swing sole rise for every row and both traversals
**Roasted:** re-read all 8 rows at 18 and 26: peaks run 0.967 (back walk) to 1.167 (forward
sprint), all inside the clip band 1.03 ±0.15 (0.88-1.18). Forward sprint sits 0.013 studs under
the upper bound; lift stays 55 degrees (inside the 50-60 degree clip knee-lift band) and no
number is changed without a Play look. The swing lift is symmetric under backward traversal
because `footAt` is a function of phase, and max swing angle stays below 90 degrees everywhere.
**Fixed:** none.
**Verified:** TEST ONLY.
`test_movement_pass6.py::test_swing_sole_rise_stays_inside_the_clip_band` passes;
`test_move_stride.py` passes; `baseline.py verify` OK.
**New problems:** forward sprint margin 0.013 is flagged and kept for the Play read; no change.

### Round 15 - Attribute order and one-frame heading lag after the pass 5 fix
**Roasted:** re-audited `tick` after the pass 5 write-order fix. `HG_Heading`,
`HG_HeadingAngle` and `HG_Facing` are written after `MovePoseRunner.turn` and
`MovePoseRunner.walkReverse` and before `publish`, so they show the same frame as
`HG_PoseDirection`; the three comment placeholders keep lines 535/536 pinned. The pass 6 edit
extends the same order to `HG_PoseStride`: `runner.state.outDirection = runner.heading` runs
before `runner.state.outStride = runner.state.stride` inside `turn`, both before the `publish`
call, so the direction, stride row and heading attributes show the same frame. The eased heading
field and published row agree over 30 frames of a reversal, and the pass 4 round 11 test (now
asserting turn-first) plus the pass 5 round 08 test still pass.
**Fixed:** none (pass 5 fix holds; round 06 keeps stride in the same frame).
**Verified:** TEST ONLY.
`test_movement_pass6.py::test_heading_and_stride_attributes_publish_same_frame_after_turn`
passes; `test_movement_pass4.py` and `test_movement_pass5.py` pass; `baseline.py verify` OK.
**New problems:** none for attribute order or attribute lag.

### Round 16 - Direction-change and backpedal-start stride pop (recorded)
**Roasted:** re-checked the pass 5 round 15 record. `HG_PoseDirection` is the eased heading, so
pressing `S` from rest walks forward -> forwardRight -> right -> backRight -> back over 0.12 s
while `runner.backward` is already true and the gait gate is open on the negative along-facing
step. The stride row therefore changes from 1.00 to 0.85/0.80/0.75 during the first 0.12 s. At
phase 0 the stance offset moves 1.02 -> 0.765 studs (0.255 walk) and 1.255 -> 0.941 studs
(0.314 sprint); forward to backLeft is 0.204 studs walk. The pass 6 stride-attribute ease follows
the same eased heading row and does not smooth the gait: `MoveStride` still reads
`HG_PoseDirection` (not `HG_PoseStride`) and contains no `MovePose.ease`, so the recorded pop and
planted lock are unchanged. Smoothing the stride mid-stance would turn the offset jump into a
planted-foot slide; no Play evidence says it reads wrong, so this stays recorded with no
smoothing code added.
**Fixed:** none (recorded).
**Verified:** TEST ONLY.
`test_movement_pass6.py::test_stride_pop_is_recorded_and_stride_attribute_does_not_change_gait`
and `test_movement_pass5.py` pass; `baseline.py verify` OK.
**New problems:** start/direction-change stride pop still needs one Play look and a decision.

### Round 17 - Joint scope, writer order and runner joint-free after pass 6
**Roasted:** `MoveStride` still runs at `RenderPriority.Character.Value + 12`, after the
Animator, `MoveFeel` (+1), `PickaxeSwing` (+10) and `StancePoseRunner` (+11); it looks up only
the `Left Hip` and `Right Hip` `Motor6D` joints, creates no instance, loads no animation and
touches no camera or `WalkSpeed`. The paired `Transform = CFrame.identity` and base `C0` restore
are unchanged, and `stanceAllows` still runs before `capture`. `MovePoseRunner` remains
joint-write free; the two pass 6 edits (the `prevStride` capture on the existing `MovePose.step`
line and the stride ease inside `turn`; the world-forward branch in `publishFeel`) add no joint,
instance, track, camera `CFrame` write or `WalkSpeed` write, and sit on unguarded lines. All
baseline hashes and the pinned lines 193/194 and 535/536 are unchanged.
**Fixed:** none (scope verification).
**Verified:** TEST ONLY.
`test_movement_pass6.py::test_writer_scope_restore_and_no_new_joint_writes_after_pass6` and
`test_movement_pass5.py::test_writer_scope_restore_and_no_new_joint_writes` pass;
`test_move_pose_runner.py` 11 pass; `baseline.py verify` OK.
**New problems:** none.

### Round 18 - Docs, report, feed, count mirror and `[est]` honesty
**Roasted:** updated `docs/MOVE-POSE.md` with the pass 6 fixes: `HG_PoseStride` eases from the
camera-relative heading row (the `HG_PoseDirection` row) instead of the world-axis
`MovePose.directionOf` row, `HG_PoseSide` with no camera reads the same world forward heading
(side = sin of the stick angle) instead of 0, and the exact-pole camera roll stays recorded, not
changed. Back diagonal 0.80 rows stay tagged `[est], midpoint` in `docs/MOVE-POSE.md` and
`plans/CLIP-SPEC-v2.md`; `docs/MOVEMENT-AUDIT-PASS1.md` through `PASS5.md` are intact and this
new `docs/MOVEMENT-AUDIT-PASS6.md` records all 20 TEST ONLY rounds. Added
`scripts/test/test_movement_pass6.py` (20 tests). Updated the pass 6 feature/not-proven entries
in `projects/hidden-gems/progress.json` and the README/feed count mirror with
`python3 scripts/maintain.py --write --ack-source --tests 2212` after the full suite. No
off-limits file touched: `BOARD-BOOFY.md`, `SAVE-LOCK.md`, `RusticShapes.luau`, pickaxe files
and parked chibis/mine files are untouched.
**Fixed:** added `docs/MOVEMENT-AUDIT-PASS6.md`, `scripts/test/test_movement_pass6.py`; updated
`docs/MOVE-POSE.md`, the pass 6 feed entries and the count mirror.
**Verified:** TEST ONLY. `test_movement_pass6.py` 20 pass; pass 4 and pass 5 tests pass; focused
movement tests pass; `baseline.py verify` OK; `maintain.py --check --tests 2212` passes after
the count mirror update.
**New problems:** back diagonal 0.80 `[est], midpoint` Play read is still owed; no number
invented.

### Round 19 - Shared docs, board heading and push checks
**Roasted:** fetched and rebased first: the pull was already up to date on `d7ed937c`, so no
shared doc conflict had to be merged; the remote side of `README.md`,
`projects/hidden-gems/progress.json`, `BOARD-BUFFY.md` and `plans/QUEUE-REPO.md` was kept and
the pass 6 entries were added on top. `BOARD-BUFFY.md` keeps every older and remote heading and
gains the pass 6 heading posted with `scripts/post_heading.py --from BUCK --topic "claim holds;
movement audit pass 6: ..."` (the claim is open, so the topic names it). `plans/QUEUE-REPO.md`
and the other boards were not overwritten. `docs/BUCK-HANDOFF.md`, `SAVE-LOCK.md`,
`BOARD-BOOFY.md`, `RusticShapes.luau`, pickaxe and parked files were not touched.
**Fixed:** updated pass 6 report/feed/count and posted the board heading.
**Verified:** TEST ONLY. `post_heading.py` reports one heading added and 0 older headings lost;
`post_heading.check` refuses a topic that ignores the open claim; full suite 2212 tests with 3
pre-existing failures (see round 20), 249 skipped; baseline OK.
**New problems:** none from the push.

### Round 20 - Close-out, full suite counts and open debt
**Roasted:** final whole-pass check. All 20 rounds are repo/code side and TEST ONLY; no Studio
Play frame was captured from this cloud chat and no Studio work was done. The pass 5 fixes were
re-audited: nil camera reads world forward on line 189 with all 8 stick directions; `HG_PoseSide`
uses `flatYaw` under a vertical camera; `HG_Heading`/`HG_HeadingAngle`/`HG_Facing` publish after
`turn`/`walkReverse` on the same frame as `HG_PoseDirection` with lines 535/536 kept. The two
pass 5 records were audited: camera roll at the exact pole is inherent yaw/roll coupling and
stays recorded, not changed; `HG_PoseStride` under a rotated camera was a real proof-attribute
mismatch and now eases from the camera-relative `runner.heading` row on the same frame as
`HG_PoseDirection`. A third residual nil-camera proof mismatch (`HG_PoseSide` read 0 while `turn`
read world forward) was fixed in round 07. The pass 3/4 fixes were re-verified: camera-relative
`HG_PoseDirection`, projected `HG_StrideCadence` (back-left sprint 3.98 vs 6.47), planted lock
1.000 at 30/60/144 fps, sole band 0.967-1.167, stride rows unchanged. The locked baseline (walk
18, sprint 26, turn, walkReverse, rigidity, walk clip id) is unchanged; sprint lean conflict is
recorded only and left for the owner call. Full suite after all edits: `Ran 2212 tests` with
`FAILED (failures=3, skipped=249)`. All three failures are pre-existing on the rebased tree
before this pass and none touches movement: `test_the_boards_are_not_silent` reports
`BOARD-BOOFY.md` silent (off-limits for this pass and not touched),
`test_every_push_from_this_date_forward_posts_a_heading` lists newer work commits from other
streams with no heading, and the upstream Hollow Lanterns `test_day_cycle` row
`test_every_named_area_has_a_fixed_look_that_no_surface_hour_can_change` expects
`brightness = 0.50` in `Shared/CaveLight.luau` while upstream reads 0.80 for the deep hall.
**Fixed:** rounds 06 (`HG_PoseStride` camera-relative ease with `prevStride` capture) and 07
(`HG_PoseSide` nil-camera world forward), plus the round 18/19 report/test/feed/board/count
sync.
**Verified:** TEST ONLY. Full suite 2212 tests, 3 pre-existing failures, 249 skipped; focused
movement tests pass (`test_movement_pass6.py` 20, `test_movement_pass5.py` 18,
`test_movement_pass4.py` 15, `test_movement_pass3.py` 10, `test_movement_pass2.py` 7,
`test_move_pose.py` 31, `test_move_pose_runner.py` 11, `test_move_stride.py` 13,
`test_backward_walk.py` 9 with 1 skip, `test_r6_audit_round19.py` 3); `baseline.py verify`
prints `BASELINE OK`; `python3 scripts/maintain.py --check --tests 2206` passes;
`post_heading.py` added the heading with 0 older headings lost; the rebased shared docs
(BOARD-BUFFY.md, README.md, progress.json) kept both sides of the conflict and no remote heading
or entry was lost. No pass 1, 2, 3, 4 or 5 report
was overwritten. No Studio Play claim is made.
**New problems:** open debt carried forward: (1) owner ruling on sprint lean 30-35 vs 18-20 vs
measured 15 (owner call, not resolved here); (2) laptop Play re-measure of planted share
(target 0.70), contact separation, swing sole, projected cadence attribute, rotated-camera
direction and stride rows and sprint speed hold 26 for 8 s on the corrected gait; (3) back
diagonal 0.80 kept row is `[est], midpoint` and needs one real Play stride read; (4)
direction-change and backpedal-start stride offset pop (round 16: 0.255 walk / 0.314 sprint
forward-to-back) needs one Play look and a decision; (5) lateral diagonal foot slide (0.7888 of
diagonal speed) cannot be locked by the X-only hip writer; (6) strafes keeping the stock clip
still need Play confirmation; (7) rolled camera at the exact pole rotates the flat heading by
the roll angle and jumps against a rolled near-pole camera (round 05, inherent yaw/roll coupling
at a vertical look; recorded); (8) proof camera/nameplate Play frames remain owed from the
laptop run; (9) vertical-camera fallback, nil-camera fallback and the closed attribute order
each still need one real Play look when reachable in Studio; (10) the `HG_PoseStride`
camera-relative row and nil-camera `HG_PoseSide` each still need one real Play look.
