# Movement audit pass 7 - 20 rounds auditing the pass 6 fixes and the pass 5 and 6 records (repo side)

Owner: movement stream (Bucky/Buffy). Repo: `ArslanTheGreat/mini-me`, BETA project
`projects/hidden-gems-beta`. No place save, no publish, no Studio edit. Every round is
**TEST ONLY**: Studio is not reachable from this cloud chat, no Play frame was captured and no
Play claim is made. The locked movement baseline in `docs/BASELINE-MOVEMENT.md` (walk 18, sprint
26, turn, walkReverse, rigidity, walk clip id) is unchanged and `python3 scripts/baseline.py
verify` passes. Sprint lean stays the recorded conflict and is not resolved here.

## What pass 7 audited

Movement audit pass 6 landed as `ea5c7d08` (all 20 rounds TEST ONLY) and the tree also carries
`dda8c1ed` (day cycle test literal) on `origin/main`. Pass 6 fixed two residual proof-attribute
faults in `projects/hidden-gems-beta/src/client/MovePoseRunner.luau`: `HG_PoseStride` now eases
from the camera-relative heading row (`runner.prevStride` captured in place, `turn` re-eases
`state.stride` and `state.outStride` with `MovePose.easePose` on the same line as
`runner.state.outDirection = runner.heading`), and `HG_PoseSide` with no camera reads world
forward `(0, 0, -1)` instead of 0. Pass 6 also recorded camera roll at the exact pole as
inherent yaw/roll coupling, not changed, and carried the open records from pass 5.

Pass 7 audits both fixes in every camera pose and re-checks every recorded open problem from
passes 5 and 6: camera roll at the exact pole, `HG_PoseStride` easing under a rotated camera,
back diagonal 0.80 `[est], midpoint`, stride pop 0.255 walk / 0.314 sprint, lateral diagonal
slide, planted 0.70, contact separation 2.04/2.51, sole 1.03 +/-0.15 and sprint 26 for 8 s.
One small code fix landed, on the same unguarded `turn` line with no baseline hash or line
number change:

1. Round 06: `HG_PoseYaw` in `publish` still read `state.outYaw` from `MovePose.step`, which
   eases toward the world-axis `MovePose.directionOf` yaw. At camera yaw 90 with `W` it read 90
   while `HG_PoseDirection` was `forward` (row yaw 0); at a vertical camera it read the world
   travel yaw rather than the screen-relative row; backpedal at camera yaw 90 read -90 against
   `back` row yaw 180. `turn` now writes `runner.state.outYaw = runner.headingSigned` right
   after `runner.state.outDirection = runner.heading` and before `outStride`, so direction,
   yaw and stride show the same camera-relative heading row on the same frame. The edit sits
   on the existing line, adds no guarded token and keeps pinned lines 193/194 and 535/536.

No number in the locked baseline, the gait tables or the stride rows changed. Sprint lean is
untouched (owner call: 30-35 repo truth vs 18-20 handoff vs Play measured about 15).

## Closed numbers used in pass 7

| item | value | source |
| --- | --- | --- |
| walk speed | **18** locked | `docs/BASELINE-MOVEMENT.md`, `MovePose.WALK_SPEED` |
| sprint speed | **26** locked, must hold **8 s** | `docs/BASELINE-MOVEMENT.md`, `plans/MOVEMENT-CLOSE-READ.md` |
| clip stride per cycle | walk **4.08** (strip 3.96), sprint **5.02** | `MovePose.STRIDE`, `plans/RUN-CYCLE.md` |
| clip step / contact split | walk **2.04** (strip 1.98), sprint **2.51** | `plans/RUN-CYCLE.md` section 2 |
| scaled contact separation | forward 2.04/2.51, fwd diag 1.938/2.3845, back 1.53/1.8825, back diag 1.632/2.008 (walk/sprint) | pass 2 to 4 |
| direction kept rows | forward 1.00, forward diagonals 0.95, strafes 0.85, back diagonals 0.80 `[est], midpoint`, back 0.75 | `MovePose.ANGLES`, `plans/CLIP-SPEC-v2.md` section 1 |
| stock R6 leg length / reach | **2.0** studs | `StarterCharacter.rbxmx`, `MovePose.GAIT.reach` |
| swing knee lift / sole rise | **55** degrees; forward sprint sole **1.167** studs; back walk sole **0.967** studs; clip band **1.03 ±0.15** (0.88-1.18), margin **0.013** | `MovePose.GAIT.lift`, `plans/RUN-CYCLE.md` |
| planted share target | **0.70** or better; planted foot slides **2%** of a body step or less (1D along body facing) | `docs/MOVEMENT-PLAY-PROOF.md`, `docs/PROOF-CONTRACT.md` |
| lateral diagonal slide | **0.7888** of diagonal speed, rigid-R6 X-only hip writer | pass 2 to 6 |
| cadence at our speeds | forward 4.41/5.18 walk=sprint; forward diagonals 4.64/5.45; back 5.88/6.91; back diagonals **3.39/3.98** | `plans/RUN-CYCLE.md` section 7, `MovePose`, `MoveStride` |
| back reversal | steady backpedal **180** degrees by design; no sustained **46** degrees off travel | `docs/BACK-REVERSAL-NOTE.md`, `docs/BASELINE-MOVEMENT.md` |
| sprint lean conflict | repo truth **30-35**, handoff second read **18-20**, Play measured about **15** (poseLean max 8.0 / torso 15.0) | `docs/SPRINT-LEAN-CONFLICT.md`, `captures/movement-r6/proof.md` |
| heading ease / turn rate | heading **0.12 s**, yaw **0.18 s**, body turn **360** deg/s | `MovePoseRunner.turn`, `MovePose.EASE.turn` |
| pose stride ease | **0.30 s** in / **0.35 s** out (`MovePose.EASE.pose`) | `MovePose.easePose`, pass 6 |
| stride pop | forward-to-back offset **0.255 walk / 0.314 sprint**; forward-to-backLeft **0.204 walk** | pass 4/5/6 rounds 15/16 |
| FOV | **70 -> 78** over **0.4 s**, sprint only, kick 4 / 0.25 s | `MovePose.FOV`, `MovePoseRunner.easeFov` |
| `HG_PoseYaw` rows | forward 0, forward diagonal ±45, strafe ±90, back diagonal ±135, back 180 | `MovePose.ANGLES`, pass 7 round 06 |

## Round log

### Round 01 - Tree, rebase, locked baseline and suite baseline
**Roasted:** started on `dda8c1ed`; fetched `origin/main` (`dda8c1ed` is `main`, the earlier local
`origin/main` ref was stale at `c693f2be`) and `git rebase origin/main` reported up to date, so
no shared doc conflict arose. Pass 6 `ea5c7d08` is in history; `docs/MOVEMENT-AUDIT-PASS1.md`
through `PASS6.md` are present and intact (`PASS2` to `PASS6` each keep 20 round headings).
`python3 scripts/baseline.py verify` prints `BASELINE OK - the four guarded items match
docs/BASELINE-MOVEMENT.md`. Focused movement tests before edits: 141 pass, 2 skipped
(`test_movement_pass6` 20, `test_movement_pass5` 18, `test_movement_pass4` 15,
`test_movement_pass3` 10, `test_movement_pass2` 7, `test_move_pose` 31,
`test_move_pose_runner` 11, `test_move_stride` 13, `test_backward_walk` 9 with 1 skipped,
`test_movement_upgrade` 7). `queue_check.py`, `day_page.py --check` and `tools/truth_check.py`
pass. Known pre-existing non-movement failures on this tree are `test_every_push_posts` and
`test_standing_rules` (see round 20).
**Fixed:** none.
**Verified:** TEST ONLY. Baseline OK; focused movement tests 141 pass, 2 skipped; prior reports
intact; no Studio Play pass.
**New problems:** none from the tree; the pass 6 fixes and the open records are audited below.

### Round 02 - Pass 6 nil-camera fixes with every stick direction
**Roasted:** re-read `MovePoseRunner.turn` and `publishFeel`. `turn` starts `local cameraYaw = 0`
(line 189 kept), so with no camera `angle = shortest(0, travel)` is the stick angle against world
forward. Re-applied all 8 stick directions: heading names match the table, `turn_body` true for
the forward half, `backward` true for the back half, and `S`/`S+A`/`S+D` still reverse the walk
clip. `publishFeel` resolves 0 no-camera side (pass 6 edit) and its world-forward `(0,0,-1)`
branch reads `side = sin(angle)` for all 8 sticks: `A` +1, `D` -1, `W`/`S` 0, diagonals ±0.7071.
`HG_PoseStride` eased from the same nil-camera heading row converges to the 8 rows (1.00, 0.95,
0.85, 0.80, 0.75) in 240 frames. The old travel fallback control still reads every stick
direction as `forward` and the old side 0 control is gone. Pinned lines 193/194 and 535/536 keep
their text.
**Fixed:** none (pass 6 fixes hold).
**Verified:** TEST ONLY.
`test_movement_pass7.py::test_pass6_nil_camera_fix_holds_for_turn_side_and_stride` and
`test_movement_pass6.py` pass; `baseline.py verify` OK.
**New problems:** none for nil camera; the residual world-axis `HG_PoseYaw` found in round 06.

### Round 03 - Vertical down and up cameras with every stick direction
**Roasted:** checked `flatYaw` with the camera straight down and straight up, all four screen-up
orientations each: down returns yaw 0, -90, 180, 90 and W follows the screen-up ground vector; up
returns yaw 0, 90, -90, 180 and W follows `-UpVector`, continuing the flat look line. All 8
sticks keep their heading names, `turn_body` and `backward` decisions on both poles. `HG_PoseSide`
uses the same `flatYaw(camera, 0)` fallback and matches `sin(angle)` for every stick on both
poles. `HG_PoseStride` converges to the heading row under the pole yaw. The degenerate guard
returns fallback 37.5 when the up vector has no horizontal part and a valid up vector ignores a
different fallback (-91.0). Swept pitch -89.9, -89.99, -90, 89.9, 89.99, 90 at yaw 0, 45, 90,
135, 180, -90 with zero roll: resolved yaw stays within 0.05 degrees of camera yaw.
**Fixed:** none (pass 4/5/6 vertical camera behavior holds).
**Verified:** TEST ONLY.
`test_movement_pass7.py::test_pass6_vertical_down_and_up_cameras_keep_direction_stride_and_side`
and `test_movement_pass6.py` pass; `baseline.py verify` OK.
**New problems:** none; the old world-axis `HG_PoseYaw` under a vertical camera is fixed in
round 06.

### Round 04 - Pass 6 `HG_PoseStride` ease under rotated cameras
**Roasted:** re-read the pass 6 fix: `tick` captures `runner.prevStride = runner.state.stride`
before the same `MovePose.step` call; `turn` builds `strideRow = MovePose.ANGLES[runner.heading]`
and eases `state.stride` from `runner.prevStride` with `MovePose.easePose`, then writes
`state.outStride` on the same line as `state.outDirection`. Re-applied the tick order for
cameras nil, level yaw 0/45/90/135/180/-90, down and up with all 8 stick directions: the stride
converges in 240 frames to the `HG_PoseDirection` row (1.00/0.95/0.85/0.80/0.75) on every pose.
The old world-axis row control at camera yaw 90 with W still reads `left` 0.85 against `forward`
1.00. The gait still reads `HG_PoseDirection` and `HG_StrideScale`, not `HG_PoseStride`.
**Fixed:** none (pass 6 fix holds).
**Verified:** TEST ONLY.
`test_movement_pass7.py::test_pass6_pose_stride_matches_heading_row_on_rotated_cameras` passes;
`test_movement_pass6.py` passes; `baseline.py verify` OK.
**New problems:** none for the stride row.

### Round 05 - Pass 6 stride ease through a camera rotation mid-run
**Roasted:** held a fixed world move vector and turned the camera 0 -> 90 degrees at 60 fps for
all 8 stick directions. At the switch the heading sector changes (W forward -> right, S back ->
left, etc.); `turn` eases `headingSigned` over 0.12 s and the stride re-eases each frame from
`prevStride` toward the current eased heading row with the 0.30 s in / 0.35 s out ease. No frame
moves the stride more than 0.12 (well under a full row step 0.25) and the value stays inside the
row range; after 120 frames it converges to the final heading row (`right` 0.85 for W). The
camera yaw is read every frame, so the same ease applies to a camera swap, a vertical-to-level
move or a new camera.
**Fixed:** none.
**Verified:** TEST ONLY.
`test_movement_pass7.py::test_pass6_stride_eases_continuously_when_the_camera_rotates` passes;
`test_movement_pass6.py::test_camera_switching_between_vertical_level_and_new_camera` passes;
`baseline.py verify` OK.
**New problems:** none.

### Round 06 - `HG_PoseYaw` read the world-axis travel yaw under a rotated or vertical camera (fix)
**Roasted:** pass 6 round 06 fixed `HG_PoseStride` because `MovePose.step` eased it from the
world-axis `MovePose.directionOf` row while `HG_PoseDirection` is camera-relative. The same seam
had one more world-axis proof attribute: `state.outYaw = state.yaw` in `MovePose.step` eases
toward `MovePose.directionOf(moveX, moveZ)` yaw, which is the world travel direction. At camera
yaw 90: `W` read 90 while `HG_PoseDirection` is `forward` (row yaw 0); `W+A` read 135 against
`forwardLeft` yaw 45; `A` read 180 against `left` yaw 90; `S` read -90 against `back` row yaw
180 (abs). At a vertical down camera with screen-up +X (yaw -90), `W` read -90 against forward
0. The fix sets `runner.state.outYaw = runner.headingSigned` in `turn`, right after
`runner.state.outDirection = runner.heading` and before `outStride`, on the existing unguarded
line. `headingSigned` is the eased signed stick-against-camera angle in degrees (positive left),
so it matches every `MovePose.ANGLES` row yaw at steady state and shows the same frame as
`HG_PoseDirection` and `HG_PoseStride`. No joint, instance, animation, camera write, `WalkSpeed`
or `FieldOfView` write; no comment or line-count change; pinned lines 193/194 and 535/536 and
all four baseline hashes stay unchanged; the guarded `turn` regex matches no new token.
**Fixed:** `projects/hidden-gems-beta/src/client/MovePoseRunner.luau` `turn` writes
`runner.state.outYaw = runner.headingSigned`. One small source change.
**Verified:** TEST ONLY.
`test_movement_pass7.py::test_pose_yaw_follows_the_camera_relative_heading_row` checks the source
order, all 8 rows under nil/level/rotated/down/up cameras, the old world-axis mismatch controls
(90 vs 0, 135 vs 45, 180 vs 90, -90 vs 180) and the vertical down case -90 vs 0;
`test_movement_pass7.py::test_direction_yaw_stride_attributes_publish_same_frame` checks order;
`test_movement_pass6.py` and `test_movement_pass5.py` pass; `baseline.py verify` OK.
**New problems:** `HG_PoseYaw` for backpedal is ±180 (the `back` row yaw) while `HG_Facing` is
the camera facing 0; this was true before the fix (at yaw 0 the old value was 180 too) and is now
consistent across camera yaws, recorded not changed. `MovePose.step` still writes `state.yaw`,
`state.direction` and the zero-valued direction angle rows from world axes; with all direction
rows zero in lean/bank/waist/armOpen there is no visible effect today, but a future pass that
gives a direction a nonzero body angle must read the camera-relative heading row or the same
world-axis fault returns (recorded, dormant).

### Round 07 - Camera roll at the exact pole (recorded, not changed)
**Roasted:** re-checked the pass 5/6 record. At a non-vertical pitch, roll does not change
`LookVector` (yaw 30, pitch -40 reads 30 at roll 0, 30, 90, -45). At the exact pole the only
horizontal reference is `UpVector`, so `flatYaw` rotates with roll: down pole yaw = +roll and up
pole yaw = -roll (roll 45 reads 45 down and -45 up). The jump just off the pole is unchanged
(pitch -89.94 roll 45 reads yaw 0; pitch -90 reads 45). At a rolled pole direction, stride, side
and now `HG_PoseYaw` all read the same rolled flat heading, so the attributes agree with each
other; the roll-angle heading shift itself is inherent yaw/roll coupling at a vertical look. No
`RightVector`, roll read or roll hack exists in the runner; no camera was changed.
**Fixed:** none (recorded only).
**Verified:** TEST ONLY.
`test_movement_pass7.py::test_camera_roll_at_exact_pole_is_still_recorded_not_changed` passes;
`test_movement_pass6.py` passes; `baseline.py verify` OK.
**New problems:** rolled pole heading jump still needs a Play look only if a custom rolled
camera is used; recorded.

### Round 08 - Camera switching between vertical, level and a swap
**Roasted:** swept pitch -90, -89.99, -89.9, -89, -60, 0, 60, 89, 89.9, 89.99, 90 at yaw 0, 45,
90, 135, 180, -90 with zero roll: resolved yaw is continuous within 0.05 degrees. All 8 stick
directions keep the same heading, `turn_body`, `backward`, side and stride row when the camera is
down, level at -20 or up at 90 degrees at the same yaw. An instant 0 -> 90 camera swap eases
heading over 0.12 s and stride over the pose ease, settling to forward 1.00 with no snap.
`turn` reads `workspace.CurrentCamera` every frame, so it follows a removed or replaced camera.
**Fixed:** none.
**Verified:** TEST ONLY.
`test_movement_pass7.py::test_pass6_camera_switch_keeps_direction_stride_side_and_yaw_rows`
passes; `test_movement_pass6.py` passes; `baseline.py verify` OK.
**New problems:** a rolled camera swap inherits the round 07 pole record.

### Round 09 - Strafes keep the stock clip and camera-relative rows
**Roasted:** pure `A`/`D` on level yaw 0, 75, 90, 180, straight down, rolled down, straight up
and nil camera: heading `left`/`right`, `turn_body` false, `backward` false, target offset
`SIDE_LEAN * sin(±90) = ±10` degrees, facing-vs-travel 80 degrees and projection 0.1736 below
the 0.5 along-share gate, so `MoveStride` restores the base C0 and keeps the stock R6 clip. Side
reads ±1 under every camera including nil; `HG_PoseYaw` now reads ±90 under every camera from
round 06 (previously the world travel yaw, 180 at yaw 90); stride row 0.85. Walk 18 locked;
`MoveStride` contains no `MovePose.ease` smoothing.
**Fixed:** none.
**Verified:** TEST ONLY.
`test_movement_pass7.py::test_strafes_keep_stock_clip_and_camera_relative_rows_on_every_camera`
passes; `test_move_stride.py` and `test_movement_pass4.py` pass; `baseline.py verify` OK.
**New problems:** strafes still have no real Play proof; recorded.

### Round 10 - Backpedal 180 and `walkReverse` under every camera
**Roasted:** checked `S` on level yaw 0/90, straight down, straight up and nil camera: angle
±180, `forwardDot` -1, `turn_body` false, `backward` true, target = cameraYaw (the 180 sine
term is zero), so the body keeps camera facing and `walkReverse` negates `WalkAnim`/`RunAnim`
speed. Back row 0.75: stride 3.06 walk / 3.765 sprint; phase runs negative and the stance foot
locks on the ground. `HG_PoseSide` reads 0 under every camera including nil. `HG_PoseYaw` now
reads ±180 under every camera from round 06 (previously -90 under camera yaw 90); `HG_PoseDirection`
is `back`; eased heading reaches back within 0.12 s with no sustained 46 degree residual and
steady backpedal is 180 by design. `docs/BACK-REVERSAL-NOTE.md` intact.
**Fixed:** none.
**Verified:** TEST ONLY.
`test_movement_pass7.py::test_backpedal_180_row_and_yaw_on_every_camera` passes;
`test_backward_walk.py` 9 tests (1 skipped); `test_movement_pass6.py` passes; `baseline.py
verify` OK.
**New problems:** the laptop Play reversal reading is still owed; `HG_PoseYaw` ±180 against
`HG_Facing` 0 is the round 06 record, not changed.

### Round 11 - Planted-foot lock and scaled contact separation
**Roasted:** re-ran the planted-foot lock on forward, forwardLeft/Right (projection 1.0), back
(-1.0) and backLeft/Right (-0.6147 under `SIDE_LEAN` 10) at walk 18, mid 22 and sprint 26 with
1/30, 1/60 and 1/144 s steps for 2 s each: planted share 1.000, worst drift under 1e-6 of a
body step (target 0.70, slide <= 2%). Scaled stride and separation stay: forward 4.08/5.02 and
2.04/2.51, forward diagonals 3.876/4.769 and 1.938/2.3845, back 3.06/3.765 and 1.53/1.8825, back
diagonals 3.264/4.016 and 1.632/2.008. Pure strafes stay at 0.1736 under the 0.5 gate; the
lateral back-diagonal part 0.7888 still cannot be held by the X-only hip writer. The pass 6/7
edits do not touch `MoveStride` or the gait.
**Fixed:** none.
**Verified:** TEST ONLY.
`test_movement_pass7.py::test_planted_foot_lock_and_scaled_separation_unchanged` passes;
`test_move_stride.py` and `test_movement_pass4.py` pass; `baseline.py verify` OK.
**New problems:** lateral diagonal slide and the back diagonal 0.80 `[est], midpoint` Play read
remain owed; no number invented.

### Round 12 - Cadence rows stay the along-facing phase rate
**Roasted:** re-checked `HG_StrideCadence` against `MovePose.gaitPhase` and
`MovePose.cycleDistance` on all driven rows at walk 18 and sprint 26. Published value is
`(abs(signed) / step) / cycleDistance`; wrapped phase matches the signed phase step; `MoveStride`
does not call `MovePose.cadenceFor`. Rows read forward 4.41/5.18, forward diagonals 4.64/5.45,
back 5.88/6.91, back diagonals 3.39/3.98; old full-speed back-left sprint 6.47 stays the
control. Pass 6/7 edits touch no cadence source.
**Fixed:** none (pass 3 fix holds).
**Verified:** TEST ONLY.
`test_movement_pass7.py::test_cadence_rows_stay_the_along_facing_phase_rate` passes;
`test_move_stride.py` and `test_movement_pass4.py` pass; `baseline.py verify` OK.
**New problems:** none.

### Round 13 - Foot sweep shape, seam and reach
**Roasted:** checked `MovePose.footAt` on all 8 rows at walk 18 and sprint 26 forward and
backward in phase: stance linear from `+stride/4` to `-stride/4` at q 0 to 0.5 with zero lift;
swing smoothstep with `sin(pi*k)` lift; loop seam meets within 0.01 studs with zero lift;
backward traversal is the time reverse with symmetric lift and sample jumps under 0.05 studs.
Max offset `stride/4` = 1.255 studs forward sprint, inside reach 2.0; max hip angle with 55
degree lift stays under 90 degrees on every row.
**Fixed:** none.
**Verified:** TEST ONLY.
`test_movement_pass7.py::test_foot_sweep_shape_and_seam_on_all_rows` passes; `test_move_stride.py`
passes; `baseline.py verify` OK.
**New problems:** none.

### Round 14 - Swing sole rise inside the clip band
**Roasted:** re-read all 8 rows at 18 and 26: peaks run 0.967 (back walk) to 1.167 (forward
sprint), all inside the clip band 1.03 ±0.15 (0.88-1.18). Forward sprint margin 0.013 under
1.18 is flagged; lift stays 55 degrees (inside the 50-60 degree clip knee-lift band). No number
changed without a Play look; swing lift is symmetric under backward traversal; max swing angle
stays under 90 degrees.
**Fixed:** none.
**Verified:** TEST ONLY.
`test_movement_pass7.py::test_swing_sole_rise_band_and_margins` passes; `test_move_stride.py`
passes; `baseline.py verify` OK.
**New problems:** forward sprint margin 0.013 stays flagged for the laptop Play read.

### Round 15 - Attribute lag closed: direction, yaw and stride publish the same frame
**Roasted:** re-audited `tick` after the pass 6 and pass 7 edits (attribute lag check): `MovePoseRunner.turn` runs
before `walkReverse`, and `HG_Heading`, `HG_HeadingAngle` and `HG_Facing` are written after both
and before `publish`. Inside `turn`, `runner.state.outDirection = runner.heading`,
`runner.state.outYaw = runner.headingSigned` and `runner.state.outStride = runner.state.stride`
run in that order before `return angle`, so `HG_PoseDirection`, `HG_PoseYaw`, `HG_PoseStride` and
the heading proof attributes show the same frame. Pinned lines 535/536 and comment placeholders
515-517 unchanged. The eased heading field and published row agree over 30 frames of a reversal.
**Fixed:** none (pass 5/6/7 order holds).
**Verified:** TEST ONLY.
`test_movement_pass7.py::test_direction_yaw_stride_attributes_publish_same_frame` passes;
`test_movement_pass4.py` and `test_movement_pass5.py` pass; `baseline.py verify` OK.
**New problems:** none for attribute order or lag.

### Round 16 - Stride pop and back diagonal 0.80 `[est]` record
**Roasted:** re-checked pass 5/6 round 16. `HG_PoseDirection` is the eased heading, so pressing
`S` from rest walks forward -> forwardRight -> right -> backRight -> back over 0.12 s while
`runner.backward` is already true and the gait gate is open on the negative along-facing step.
The stride row changes from 1.00 through 0.85/0.80 to 0.75 in that window; at phase 0 the
stance offset moves 1.02 -> 0.765 studs (0.255 walk) and 1.255 -> 0.941 (0.314 sprint); forward
to backLeft is 0.204 walk. `MoveStride` still reads `HG_PoseDirection` and contains no
`MovePose.ease`, so the pass 7 `outYaw` edit does not change the gait. Back diagonal rows stay
0.80 `[est], midpoint` in `docs/MOVE-POSE.md` and `plans/CLIP-SPEC-v2.md`; no number invented.
**Fixed:** none (recorded).
**Verified:** TEST ONLY.
`test_movement_pass7.py::test_stride_pop_and_back_diagonal_estimate_stay_recorded` passes;
`test_movement_pass5.py` and `test_movement_pass6.py` pass; `baseline.py verify` OK.
**New problems:** stride pop still needs one Play look and a decision; back diagonal 0.80 still
needs one Play stride read.

### Round 17 - Joint scope, writer order and pass 7 scope check
**Roasted:** `MoveStride` still runs at `RenderPriority.Character.Value + 12`, after the
Animator, `MoveFeel` (+1), `PickaxeSwing` (+10) and `StancePoseRunner` (+11); it touches only
`Left Hip` and `Right Hip` `Motor6D` joints, creates no instance, loads no animation and touches
no camera or `WalkSpeed`; `stanceAllows` still runs before `capture`; restore states unchanged.
`MovePoseRunner` remains joint-write free; the pass 7 `outYaw` edit sits inside the existing
`turn` line and adds no joint, instance, animation, camera write, `WalkSpeed` or `FieldOfView`
write, changes no line count (735 lines), and keeps the four baseline hashes and pinned lines.
**Fixed:** none (scope verification).
**Verified:** TEST ONLY.
`test_movement_pass7.py::test_writer_scope_restore_and_pass7_edit_adds_nothing_new` and
`test_movement_pass6.py` pass; `baseline.py verify` OK.
**New problems:** none.

### Round 18 - Docs, report, feed, count mirror and `[est]` honesty
**Roasted:** updated `docs/MOVE-POSE.md` to record that `HG_PoseYaw` is written from the same
camera-relative eased heading as `HG_PoseDirection` and `HG_PoseStride`; back diagonal 0.80 rows
stay tagged `[est], midpoint`; documented the pass 7 carry list. Added this
`docs/MOVEMENT-AUDIT-PASS7.md` (20 TEST ONLY rounds) and `scripts/test/test_movement_pass7.py`
(20 tests). Updated the pass 7 feature and not-proven entries in
`projects/hidden-gems/progress.json`, the queue DONE row and the README/feed count mirror with
`python3 scripts/maintain.py --write --ack-source --tests 2232` after the full suite. No off-limits file touched: `BOARD-BOOFY.md`, `SAVE-LOCK.md`, `RusticShapes.luau`,
pickaxe files and parked chibis/mine files are untouched; sprint lean number unchanged.
**Fixed:** added `docs/MOVEMENT-AUDIT-PASS7.md`, `scripts/test/test_movement_pass7.py`; updated
`docs/MOVE-POSE.md`, the pass 7 feed entries and the count mirror.
**Verified:** TEST ONLY. `test_movement_pass7.py` 20 pass; focused movement tests pass;
`baseline.py verify` OK; `maintain.py --check --tests 2288` passes after the count update.
**New problems:** full-suite failures are the two known pre-existing ones (`test_every_push_posts`,
`test_standing_rules`); no new failure.

### Round 19 - Shared docs, board heading and push checks
**Roasted:** fetched and rebased first: `origin/main` equals `dda8c1ed` and the branch was up to
date, so no shared doc conflict arose. The remote sides of `README.md`,
`projects/hidden-gems/progress.json`, `BOARD-BUFFY.md` and `plans/QUEUE-REPO.md` are kept and
the pass 7 entries added on top. `BOARD-BUFFY.md` keeps every older heading and gains the pass 7
heading posted with `scripts/post_heading.py --from BUCK --topic "claim holds; movement audit
pass 7: ..."` (the claim in `plans/BOOFY-CLAIM.md` is open, so the topic starts with
"claim holds;"). `plans/QUEUE-REPO.md` and other boards were not overwritten.
`SAVE-LOCK.md`, `BOARD-BOOFY.md`, `RusticShapes.luau`, pickaxe and parked files untouched.
**Fixed:** updated pass 7 report/feed/count/queue and posted the board heading.
**Verified:** TEST ONLY. `post_heading.py` reports one heading added and 0 older headings lost;
`post_heading.check` refuses a topic that ignores the open claim; `baseline.py verify` OK.
**New problems:** none from the push.

### Round 20 - Close-out, full suite counts and open debt
**Roasted:** final whole-pass check. All 20 rounds are repo/code side and TEST ONLY; no Studio
Play frame was captured from this cloud chat and no Studio work was done. Pass 6 fixes
re-audited in every camera pose: nil camera reads world forward on line 189 with all 8 sticks;
`HG_PoseSide` with no camera reads world forward (side = sin of stick angle) instead of 0;
vertical down/up cameras use `flatYaw` screen-up with all 8 sticks and side matches;
`HG_PoseStride` eases from the camera-relative `runner.heading` row on all camera poses and
converges through a camera rotation without a jump; `HG_PoseYaw` is now fixed to the same
camera-relative eased `headingSigned` row on the same frame. Camera roll at the exact pole stays
recorded, not changed (inherent yaw/roll coupling at a vertical look; rolled pole discontinuity
pinned by test). The pass 5/6 open records were re-checked and unchanged: back diagonal 0.80
`[est], midpoint`; stride pop 0.255 walk / 0.314 sprint / 0.204 back-left; lateral diagonal slide
0.7888; planted share target 0.70 with the model at 1.000; separation 2.04/2.51 (scaled
1.938/2.3845, 1.53/1.8825, 1.632/2.008); swing sole 1.03 ±0.15 (0.967-1.167, margin 0.013);
sprint 26 locked for 8 s in the source and the runbook; sprint lean conflict recorded only
(30-35 repo, 18-20 handoff, Play about 15; owner call, unchanged). The locked baseline walk 18,
sprint 26, turn, walkReverse, rigidity, walk clip id is unchanged. Full suite after all edits ran 2288 tests on the rebased tree with only the two known
pre-existing failures (`test_every_push_posts` and `test_standing_rules`) plus the count mirror
reds that `maintain.py --write` cleared, and 258 skipped.
**Fixed:** rounds 06 (`HG_PoseYaw` camera-relative heading row in `turn`) and the round 18/19
report/test/feed/queue/board/count sync.
**Verified:** TEST ONLY. Baseline OK; `test_movement_pass7.py` 20 pass; focused movement tests
pass; `maintain.py --check --tests 2288` passes; `post_heading.py` added the heading with 0
older headings lost; no pass 1 to 6 report was overwritten. No Studio Play claim is made.
**New problems:** open debt carried forward plus pass 7 findings: (1) owner ruling on sprint
lean 30-35 vs 18-20 vs measured 15 (owner call, not resolved here); (2) laptop Play re-measure
of planted share (target 0.70), contact separation, swing sole, projected cadence attribute,
rotated-camera direction/yaw/stride rows and sprint speed hold 26 for 8 s; (3) back diagonal 0.80
kept row is `[est], midpoint` and needs one real Play stride read; (4) direction-change and
backpedal-start stride offset pop (0.255 walk / 0.314 sprint) needs one Play look and a
decision; (5) lateral diagonal foot slide (0.7888 of diagonal speed) cannot be locked by the
X-only hip writer; (6) strafes keeping the stock clip still need Play confirmation; (7) rolled
camera at the exact pole rotates the flat heading by the roll angle against a rolled near-pole
camera (inherent yaw/roll coupling, recorded); (8) `HG_PoseYaw` for backpedal reads ±180 while
`HG_Facing` reads the camera facing 0 (consistent across camera yaws now, semantic record only);
(9) `MovePose.step` still writes `state.yaw`, `state.direction` and the zero-valued direction
angle rows from world axes, dormant while all lean/bank/waist/armOpen rows are zero, but a
future nonzero direction body angle must read the camera-relative row; (10) the `HG_PoseYaw`,
`HG_PoseStride`, nil-camera and vertical-camera proof attributes each still need one real Play
look when Studio is reachable; (11) proof camera/nameplate Play frames remain owed from the
laptop run.
