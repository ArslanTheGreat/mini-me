# Movement audit pass 8 - 20 rounds on the pass 7 record and the dormant world-axis direction rows (repo side)

Owner: movement stream (Bucky/Buffy). Repo: `ArslanTheGreat/mini-me`, BETA project
`projects/hidden-gems-beta`. No place save, no publish, no Studio edit. Every round is
**TEST ONLY**: Studio is not reachable from this cloud chat, no Studio Play frame was captured
and no Play claim is made. The locked movement baseline in `docs/BASELINE-MOVEMENT.md` (walk 18, sprint
26, turn, walkReverse, rigidity, walk clip id) is unchanged and `python3 scripts/baseline.py
verify` passes. Sprint lean stays the recorded conflict and is not resolved here.

## What pass 8 audited

Movement audit pass 7 landed as `9554d970` (20 TEST ONLY rounds) and fixed `HG_PoseYaw` in
`MovePoseRunner.turn` to publish the camera-relative eased `headingSigned` on the same frame as
`HG_PoseDirection` and `HG_PoseStride`. Pass 7 also carried the pass 5 and 6 open records and
logged two new movement problems: backpedal `HG_PoseYaw` ±180 against `HG_Facing` 0, and
`MovePose.step` still reading `state.yaw`, `state.direction` and the direction angle rows from
world axes.

Pass 8 re-verifies the pass 7 `HG_PoseYaw` fix in all camera poses, re-checks every recorded
open item, and fixes the dormant world-axis direction rows in `MovePose.step`:

1. Round 03: `MovePose.step` now accepts `input.heading`. When it names a valid
   `MovePose.ANGLES` row, `state.direction` and `state.yaw` read that camera-relative row
   instead of the world-axis `MovePose.directionOf` result. The added line sits after the last
   guarded `turn` line in `MovePose.luau`, adds no guarded token, and leaves every baseline hash
   unchanged. `MovePoseRunner.tick` passes `heading = runner.heading` on the existing call
   line, and `MovePoseRunner.turn` mirrors `runner.state.direction = runner.heading` on its
   existing unguarded line, so the direction field shows the same frame with no attribute lag. The runner keeps 735 lines and pinned lines 193/194 and 535/536.
   With no heading (direct caller, or the first frame before `turn` runs) the old world-axis
   path is the fallback; on the runner `turn` writes the camera-relative direction on the same
   frame.

No number in the locked baseline, the gait tables or the stride rows changed. Sprint lean is
untouched (owner call: 30-35 repo truth vs 18-20 handoff vs Play measured about 15).

## Closed numbers used in pass 8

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
| lateral diagonal slide | **0.7888** of diagonal speed, rigid-R6 X-only hip writer | pass 2 to 7 |
| cadence at our speeds | forward 4.41/5.18 walk=sprint; forward diagonals 4.64/5.45; back 5.88/6.91; back diagonals **3.39/3.98** | `plans/RUN-CYCLE.md` section 7, `MovePose` |
| back reversal | steady backpedal **180** degrees by design; no sustained **46** degrees off travel | `docs/BACK-REVERSAL-NOTE.md`, `docs/BASELINE-MOVEMENT.md` |
| sprint lean conflict | repo truth **30-35**, handoff second read **18-20**, Play measured about **15** (poseLean max 8.0 / torso 15.0) | `docs/SPRINT-LEAN-CONFLICT.md`, `captures/movement-r6/proof.md` |
| heading ease / turn rate | heading **0.12 s**, yaw **0.18 s**, body turn **360** deg/s | `MovePoseRunner.turn`, `MovePose.EASE.turn` |
| pose stride ease | **0.30 s** in / **0.35 s** out (`MovePose.EASE.pose`) | `MovePose.easePose` |
| stride pop | forward-to-back offset **0.255 walk / 0.314 sprint**; forward-to-backLeft **0.204 walk** | pass 4/5/6/7 rounds 16 |
| FOV | **70 -> 78** over **0.4 s**, sprint only, kick 4 / 0.25 s | `MovePose.FOV`, `MovePoseRunner.easeFov` |
| `HG_PoseYaw` rows | forward 0, forward diagonal ±45, strafe ±90, back diagonal ±135, back 180 | `MovePose.ANGLES`, pass 7 round 06 |

## Round log

### Round 01 - Tree, rebase, locked baseline and suite baseline
**Roasted:** started on `9554d970` (movement pass 7). Fetched `origin/main` and ran
`git pull --rebase origin main`; the branch was already up to date, so no shared doc conflict
arose. `docs/MOVEMENT-AUDIT-PASS1.md` through `PASS7.md` are present; `PASS2` to `PASS7` each
keep 20 round headings. `python3 scripts/baseline.py verify` prints `BASELINE OK - the four
guarded items match docs/BASELINE-MOVEMENT.md`. Focused movement tests before edits: pass 7
20 pass, pass 6 pass, `test_move_pose` 31 pass, `test_backward_walk` 9 pass (1 skipped),
`test_movement_pass1_round02` and `round13` pass, `test_move_pose_runner` pass. Known
pre-existing non-movement failures on this tree: `test_every_push_posts` and
`test_standing_rules`.
**Fixed:** none.
**Verified:** TEST ONLY. Baseline OK; focused movement tests pass; prior reports intact; no
Studio Play pass.
**New problems:** none from the tree; the pass 7 open records and the dormant direction rows
are audited below.

### Round 02 - Pass 7 `HG_PoseYaw` fix re-verified in all camera poses
**Roasted:** re-read `MovePoseRunner.turn`. `runner.state.outDirection = runner.heading;
runner.state.outYaw = runner.headingSigned;` runs on the same line, then `outStride`, so
`HG_PoseDirection`, `HG_PoseYaw` and `HG_PoseStride` publish the same eased camera-relative
heading row on the same frame. Re-applied all 8 stick directions under cameras nil, level yaw
0/45/90/135/180/-90, straight down, straight up and rolled poles: `headingSigned` matches the
`HG_PoseDirection` row yaw (0 forward, ±45 forward diagonals, ±90 strafes, ±135 back diagonals,
±180 back) on every pose. Old world-axis controls still disagree by more than 44 degrees at
camera yaw 90 (`W` 90 vs 0, `W+A` 135 vs 45, `A` 180 vs 90, `S` -90 vs 180) and at the vertical
down camera with screen-up +X (-90 vs 0). Pinned lines 193/194 and 535/536 keep their text.
**Fixed:** none (pass 7 fix holds).
**Verified:** TEST ONLY. `test_movement_pass8.py` round 02 and `test_movement_pass7.py` pass;
`baseline.py verify` OK.
**New problems:** none for yaw; backpedal ±180 against `HG_Facing` 0 is the recorded semantic
record (round 10).

### Round 03 - Dormant world-axis direction rows in `MovePose.step` (fix)
**Roasted:** pass 7 round 06 recorded that `MovePose.step` still wrote `state.yaw`,
`state.direction` and the direction angle rows from the world-axis `MovePose.directionOf`
result. Re-applied the tick: at camera yaw 90 with `W`, `directionOf` on the world move vector
read `left` (stride row 0.85) while `HG_PoseDirection` was `forward` (row 1.00); `W+A` read
`backLeft` 0.80 against `forwardLeft` 0.95; `S` read `right` 0.85 against `back` 0.75. All
lean/bank/waist/armOpen rows are zero today, so the fault was dormant, but any future nonzero
direction body angle would have eased toward the wrong world-axis row. Fix: `MovePose.step`
accepts `input.heading`; when it names a valid `MovePose.ANGLES` row, `state.direction` and
`state.yaw` read that camera-relative row. `MovePoseRunner.tick` passes
`heading = runner.heading` on the existing `MovePose.step` call line and
`MovePoseRunner.turn` appends `runner.state.direction = runner.heading` on its existing
unguarded turn line. The new `MovePose.luau` line sits after the last guarded `turn` line and
adds no guarded token; `MovePoseRunner.luau` keeps 735 lines and pinned lines 193/194 and
535/536; every baseline hash is unchanged. No joint, instance, animation, camera, WalkSpeed or
FieldOfView write; no number changed.
**Fixed:** `projects/hidden-gems-beta/src/shared/MovePose.luau` (`input.heading` override in
`MovePose.step`), `projects/hidden-gems-beta/src/client/MovePoseRunner.luau` (`heading =
runner.heading` in the `MovePose.step` call, `runner.state.direction = runner.heading` in
`turn`).
**Verified:** TEST ONLY. `test_movement_pass8.py` round 03 checks the source order, the
baseline hashes, pinned lines, the world-axis mismatch controls and the 8 heading rows;
`baseline.py verify` OK.
**New problems:** one-frame row target lag on a dormant row (round 07).

### Round 04 - Angle row targets camera-relative for all 8 directions on rotated cameras
**Roasted:** re-ran the step row selection for all 8 stick directions under cameras nil, level
0/45/90/180/-90, down, up and rolled poles with the runner heading supplied: `state.direction`
and the stride target read the camera-relative heading row at every pose (1.00/0.95/0.85/0.80/
0.75), matching `HG_PoseDirection`. The world-axis control still reads `left` 0.85 for `W` at
camera yaw 90 against `forward` 1.00. Every direction row stays zero in lean, bank, waist and
armOpen; only `stride` is nonzero today, and the runner's passthrough on `state.stride` is
still overwritten by `turn` from `runner.prevStride` (round 08). No number changed.
**Fixed:** none (round 03 fix holds).
**Verified:** TEST ONLY. `test_movement_pass8.py` round 04 passes; `baseline.py verify` OK.
**New problems:** none beyond the round 07 lag; nonzero direction body angles still need a
future owner call.

### Round 05 - Nil camera, first frame and unknown heading fallback
**Roasted:** with no camera, `turn` uses `local cameraYaw = 0` and all 8 sticks still map to
their rows; `MovePose.step` with no `input.heading` keeps the world-axis row path unchanged, so
direct callers see the old behaviour. On the runner's first frame `runner.heading` is nil, so
`step` uses the world row once and `turn` sets `state.direction = runner.heading` on that same
frame; from frame 2 the heading row is passed in. An unknown or non-string heading falls back to
the world-axis row because only a valid `MovePose.ANGLES` key overrides. `walkReverse` and the
back gate are untouched. No number changed.
**Fixed:** none.
**Verified:** TEST ONLY. `test_movement_pass8.py` round 05 passes; `test_backward_walk.py` 9
pass (1 skipped); `baseline.py verify` OK.
**New problems:** none new; the first-frame row target uses the world row for that one frame
(part of the round 07 record).

### Round 06 - Vertical down/up cameras and rolled pole keep the heading rows
**Roasted:** checked `flatYaw` at the vertical down and up poles for all four screen-up
orientations and all 8 sticks: camera yaw resolves continuously within 0.05 degrees of the
screen-up line, the heading override selects the same camera-relative row as
`HG_PoseDirection`, and `HG_PoseYaw` matches the row yaw. At the exact pole with roll 45 the
flat heading rotates by the roll angle (down +roll, up -roll) and the attributes agree with
each other; this remains the recorded camera roll at the exact pole (inherent yaw/roll
coupling), not changed. No `RightVector`
or roll read exists in the runner. The old vertical down world-axis control (-90 for `W` vs 0)
still shows why the fix mattered.
**Fixed:** none (recorded roll behaviour unchanged).
**Verified:** TEST ONLY. `test_movement_pass8.py` round 06 passes; `test_movement_pass7.py`
passes; `baseline.py verify` OK.
**New problems:** rolled pole heading discontinuity stays recorded for a future Play look if a
rolled camera is used.

### Round 07 - One-frame row target lag and `state.yaw` record (new problem, dormant)
**Roasted:** `MovePoseRunner.tick` computes `MovePose.step` before `MovePoseRunner.turn`, so
the `heading = runner.heading` passed in is the previous frame's eased heading row. On the
runner, `turn` writes `state.direction = runner.heading` on the same frame, so
`state.direction` and `HG_PoseDirection` agree after `turn`; hitches only affect the step's
angle-row target: with a future nonzero lean/bank/waist/armOpen row, the ease in `step` would
start one frame behind the current heading row (and on the runner's first frame it uses the
world row). Today every angle row except stride is zero, and stride is re-eased in `turn` from
`runner.prevStride`, so there is no visible effect. `state.yaw` is set directly to the row yaw
when the heading override is supplied (the guarded `turnToward` line still runs first for
direct callers). Recorded, not changed: a same-frame angle-row target would need the heading
computed before `step` or the ease moved after `turn`, both larger changes that touch pinned
lines.
**Fixed:** none (logged new problem; dormant while all direction body angle rows are zero).
**Verified:** TEST ONLY. `test_movement_pass8.py` round 07 models the first-frame world row and
the frame-2 heading row and checks the source order and report text; `baseline.py verify` OK.
**New problems:** (1) dormant one-frame direction angle-row target lag on the runner; (2)
direct callers of `MovePose.step` with no `input.heading` still get the world-axis row; (3)
`state.yaw` is a direct row-yaw assignment in the override instead of an ease, with no visible
effect because `turn` overwrites `outYaw`.

### Round 08 - Stride ease path unchanged after the direction fix
**Roasted:** re-read `tick` and `turn`. `tick` still captures `runner.prevStride =
runner.state.stride` before the same `MovePose.step` call; `turn` builds
`strideRow = MovePose.ANGLES[runner.heading] or MovePose.ANGLES.forward` and eases
`state.stride` from `runner.prevStride` with `MovePose.easePose`, then writes `outStride`. The
step's own stride ease (now from the previous heading row when `input.heading` is valid, the
world row on frame 1) is overwritten by the `turn` ease from `prevStride`, so the observed
stride path is the same as pass 6/7. Re-applied all 8 sticks under every camera pose for 240
frames: stride converges to the heading row (1.00/0.95/0.85/0.80/0.75) with no jump above 0.12
through a camera rotation. Gait still reads `HG_PoseDirection` and `HG_StrideScale`, not
`HG_PoseStride`. No number changed.
**Fixed:** none.
**Verified:** TEST ONLY. `test_movement_pass8.py` round 08 passes; `test_movement_pass6.py`
and `test_movement_pass7.py` pass; `baseline.py verify` OK.
**New problems:** none for stride.

### Round 09 - Strafes keep the stock clip and camera-relative rows
**Roasted:** pure `A`/`D` on level yaw 0/75/90/180, down, rolled down, up and nil camera still
read heading `left`/`right`, `turn_body` false, `backward` false, target offset
`SIDE_LEAN * sin(±90) = ±10` degrees, facing-vs-travel 80 degrees and projection 0.1736 below
the 0.5 along-share gate. `HG_PoseSide` reads ±1, `HG_PoseYaw` now reads ±90 from the same
heading row as before, stride row 0.85; the direction override selects `left`/`right` (camera-
relative), not the world travel row. `MoveStride` still contains no `MovePose.ease` smoothing
and restores the base C0. Walk 18 locked.
**Fixed:** none.
**Verified:** TEST ONLY. `test_movement_pass8.py` round 09 passes; `test_move_stride.py` and
`test_movement_pass4.py` pass; `baseline.py verify` OK.
**New problems:** strafes still have no real Play proof; recorded.

### Round 10 - Backpedal 180 and `walkReverse` unchanged
**Roasted:** `S` on level yaw 0/90, down, up and nil camera reads angle ±180, `forwardDot` -1,
`turn_body` false, `backward` true, target = cameraYaw, so the body keeps camera facing and
`walkReverse` negates `WalkAnim`/`RunAnim` speed. Back row 0.75: stride 3.06 walk / 3.765
sprint; heading reaches back within 0.12 s with no sustained 46 degree residual. The direction
override selects `back` (camera-relative), and `HG_PoseYaw` reads ±180 while `HG_Facing` reads
the camera facing 0; that semantic difference is consistent across camera yaws and remains
recorded, not changed.
**Fixed:** none.
**Verified:** TEST ONLY. `test_movement_pass8.py` round 10 passes; `test_backward_walk.py` 9
pass (1 skipped); `baseline.py verify` OK.
**New problems:** the laptop Play reversal reading is still owed; `HG_PoseYaw` ±180 against
`HG_Facing` 0 is the recorded semantic record.

### Round 11 - Planted-foot lock and scaled contact separation re-checked
**Roasted:** re-ran the planted-foot lock on forward, forwardLeft/Right, back and
backLeft/Right at walk 18, mid 22 and sprint 26 with 1/30, 1/60 and 1/144 s steps for 2 s each:
planted share 1.000, worst drift under 1e-6 of a body step (target 0.70, slide <= 2%). Scaled
stride and separation stay: forward 4.08/5.02 and 2.04/2.51, forward diagonals 3.876/4.769 and
1.938/2.3845, back 3.06/3.765 and 1.53/1.8825, back diagonals 3.264/4.016 and 1.632/2.008.
Pure strafes stay at 0.1736 under the 0.5 gate; the lateral back-diagonal part 0.7888 still
cannot be held by the X-only hip writer. The pass 8 edits touch no gait or stride table.
**Fixed:** none.
**Verified:** TEST ONLY. `test_movement_pass8.py` round 11 passes; `test_move_stride.py` and
`test_movement_pass4.py` pass; `baseline.py verify` OK.
**New problems:** lateral diagonal slide and the back diagonal 0.80 `[est], midpoint` Play
read remain owed; no number invented.

### Round 12 - Cadence rows stay the along-facing phase rate
**Roasted:** re-checked `HG_StrideCadence` against `MovePose.gaitPhase` and
`MovePose.cycleDistance` on all driven rows at walk 18 and sprint 26. Published value is
`(abs(signed) / step) / cycleDistance`; rows read forward 4.41/5.18, forward diagonals
4.64/5.45, back 5.88/6.91, back diagonals 3.39/3.98; old full-speed back-left sprint 6.47
stays the control. `MoveStride` does not call `MovePose.cadenceFor` and reads
`HG_PoseDirection`, not `HG_PoseStride`. Pass 8 edits touch no cadence source.
**Fixed:** none.
**Verified:** TEST ONLY. `test_movement_pass8.py` round 12 passes; `test_move_stride.py` and
`test_movement_pass4.py` pass; `baseline.py verify` OK.
**New problems:** none.

### Round 13 - Foot sweep shape, seam and reach
**Roasted:** checked `MovePose.footAt` on all 8 rows at walk 18 and sprint 26 forward and
backward in phase: stance linear from `+stride/4` to `-stride/4` at q 0 to 0.5 with zero lift;
swing smoothstep with `sin(pi*k)` lift; loop seam meets within 0.01 studs with zero lift;
backward traversal is the time reverse with symmetric lift and sample jumps under 0.05 studs.
Max offset `stride/4` = 1.255 studs forward sprint, inside reach 2.0; max hip angle with 55
degree lift stays under 90 degrees on every row.
**Fixed:** none.
**Verified:** TEST ONLY. `test_movement_pass8.py` round 13 passes; `test_move_stride.py`
passes; `baseline.py verify` OK.
**New problems:** none.

### Round 14 - Swing sole rise inside the clip band
**Roasted:** re-read all 8 rows at 18 and 26: peaks run 0.967 (back walk) to 1.167 (forward
sprint), all inside the clip band 1.03 ±0.15 (0.88-1.18). Forward sprint margin 0.013 under
1.18 is flagged; lift stays 55 degrees (inside the 50-60 degree clip knee-lift band). No number
changed without a Play look; swing lift is symmetric under backward traversal; max swing angle
stays under 90 degrees.
**Fixed:** none.
**Verified:** TEST ONLY. `test_movement_pass8.py` round 14 passes; `test_move_stride.py`
passes; `baseline.py verify` OK.
**New problems:** forward sprint margin 0.013 stays flagged for the laptop Play read.

### Round 15 - Same-frame attribute order and the new direction field
**Roasted:** re-audited `tick` after the pass 7 and 8 edits: `MovePoseRunner.turn` runs before
`walkReverse`, and `HG_Heading`, `HG_HeadingAngle` and `HG_Facing` are written after both and
before `publish`. Inside `turn`, `runner.state.outDirection = runner.heading`,
`runner.state.outYaw = runner.headingSigned`, `runner.state.outStride = runner.state.stride`
and now `runner.state.direction = runner.heading` run in that order before `return angle`, so
`HG_PoseDirection`, `HG_PoseYaw`, `HG_PoseStride` and the internal direction field show the
same frame. Pinned lines 193/194, comments 515-517 and 535/536 unchanged; runner line count
stays 735. `publish` still writes every `HG_Pose*` attribute from the state.
**Fixed:** none (order holds after the round 03 edit).
**Verified:** TEST ONLY. `test_movement_pass8.py` round 15 passes; `test_movement_pass4.py`,
`test_movement_pass5.py`, `test_movement_pass7.py` pass; `baseline.py verify` OK.
**New problems:** none for attribute order or lag beyond round 07.

### Round 16 - Stride pop and back diagonal 0.80 `[est]` record
**Roasted:** re-checked pass 7 round 16. `HG_PoseDirection` is the eased heading, so pressing
`S` from rest walks forward -> forwardRight -> right -> backRight -> back over 0.12 s while
`runner.backward` is already true and the gait gate is open on the negative along-facing step.
The stride row changes from 1.00 through 0.85/0.80 to 0.75 in that window; at phase 0 the
stance offset moves 1.02 -> 0.765 studs (0.255 walk) and 1.255 -> 0.941 (0.314 sprint); forward
to backLeft is 0.204 walk. `MoveStride` still reads `HG_PoseDirection` and contains no
`MovePose.ease`, so the pass 8 direction fix does not change the gait. Back diagonal rows stay
0.80 `[est], midpoint` in `docs/MOVE-POSE.md` and `plans/CLIP-SPEC-v2.md`; no number invented.
**Fixed:** none (recorded).
**Verified:** TEST ONLY. `test_movement_pass8.py` round 16 passes; `test_movement_pass5.py`
and `test_movement_pass6.py` pass; `baseline.py verify` OK.
**New problems:** stride pop still needs one Play look and a decision; back diagonal 0.80 still
needs one Play stride read.

### Round 17 - Joint scope, writer order, sprint lean untouched
**Roasted:** `MoveStride` still runs at `RenderPriority.Character.Value + 12`, after the
Animator, `MoveFeel` (+1), `PickaxeSwing` (+10) and `StancePoseRunner` (+11); it touches only
`Left Hip` and `Right Hip` `Motor6D` joints, creates no instance, loads no animation and touches
no camera or `WalkSpeed`; `stanceAllows` still runs before `capture`; restore states unchanged.
`MovePoseRunner` remains joint-write free; the pass 8 edits change the existing `MovePose.step`
call line and the existing unguarded `turn` line, add no joint, instance, animation, camera,
`WalkSpeed` or `FieldOfView` write, and keep the line count 735 and all four baseline hashes.
`MovePose` still has no `Camera` in code, no joint write and no new asset. Sprint lean stays
`MovePose.LEAN = { walk = 3, sprint = 8 }` and the conflict record 30-35 vs 18-20 vs about 15 is
an owner call, not changed.
**Fixed:** none (scope verification).
**Verified:** TEST ONLY. `test_movement_pass8.py` round 17 passes; `test_movement_pass7.py`
and `test_movement_pass6.py` pass; `baseline.py verify` OK.
**New problems:** sprint lean decision still owed by the owner.

### Round 18 - Sprint 26 for 8 s source and runbook
**Roasted:** `MovePose.SPRINT_SPEED = 26`, `SPRINT_GEAR = 25.5`; `PlayerMoves.luau` still has
`local SPRINT_SPEED = Config.sprintSpeed or 26`, `local BURST_SPEED = SPRINT_SPEED + 3` (the
brief 29 start burst) and `local BURST_HOLD = 0.20`, with the burst easing back to 26 by 0.25 s.
The runbook asks for 25.5 to 26.5 at every sample across 8 s and flags the old 28.5 down to 6.1
fault; sprint 26 for 8 s stays the locked target. `MovePose.FOV` stays 70 -> 78 over 0.4 s with sprint only and `MovePoseRunner.easeFov`
present. No sprint number was changed; the 8 s hold still needs the laptop Play read.
**Fixed:** none.
**Verified:** TEST ONLY. `test_movement_pass8.py` round 18 passes; `baseline.py verify` OK.
**New problems:** real Play read of sprint 26 held for 8 s is still owed.

### Round 19 - Docs, report, feed, queue, board heading and count mirror
**Roasted:** updated `docs/MOVE-POSE.md` to record that `MovePose.step` now accepts the
camera-relative heading row from the runner (`input.heading`) and falls back to world axes
without it; added this `docs/MOVEMENT-AUDIT-PASS8.md` (20 TEST ONLY rounds) and
`scripts/test/test_movement_pass8.py` (20 tests). Updated the pass 8 feature and not-proven
entries in `projects/hidden-gems/progress.json`, the queue DONE row, and the README/feed count
mirror with `python3 scripts/maintain.py --write --ack-source --tests 2313` after the full
suite. `BOARD-BUFFY.md` gains the pass 8 heading posted with
`scripts/post_heading.py --from BUCK --topic "claim holds; movement audit pass 8: ..."` (the
claim in `plans/BOOFY-CLAIM.md` is open, so the topic starts with "claim holds;"). No
off-limits file touched: `BOARD-BOOFY.md`, `SAVE-LOCK.md`, `RusticShapes.luau`, pickaxe files
and parked chibis/mine files are untouched; sprint lean number unchanged.
**Fixed:** added `docs/MOVEMENT-AUDIT-PASS8.md`, `scripts/test/test_movement_pass8.py`;
updated `docs/MOVE-POSE.md`, the pass 8 feed entries, the queue DONE row and the count mirror.
**Verified:** TEST ONLY. `test_movement_pass8.py` 20 pass; focused movement tests pass;
`baseline.py verify` OK; `maintain.py --check --tests 2313` passes after the count update;
`post_heading.py` reports one heading added and 0 older headings lost.
**New problems:** full-suite failures are the two known pre-existing ones
(`test_every_push_posts`, `test_standing_rules`); no new failure.

### Round 20 - Close-out, full suite counts and open debt
**Roasted:** final whole-pass check. All 20 rounds are repo/code side and TEST ONLY; no Studio
Play frame was captured from this cloud chat and no Studio work was done. The pass 7
`HG_PoseYaw` fix is re-verified in every camera pose (nil, level, rotated, down/up, rolled
pole): `HG_PoseYaw` follows the camera-relative eased `headingSigned` row on the same frame as
`HG_PoseDirection` and `HG_PoseStride`. The dormant world-axis direction rows in
`MovePose.step` are fixed through `input.heading`: the runner passes its eased heading row and
`turn` mirrors `state.direction`, with the world-axis fallback kept for no camera, unknown
heading and the first frame. camera roll at the exact pole stays recorded, not changed
(inherent yaw/roll coupling at a vertical look; rolled pole discontinuity pinned by test). The
pass 5/6/7 open records were re-checked and unchanged: back diagonal 0.80 `[est], midpoint`;
stride pop 0.255 walk / 0.314 sprint / 0.204 back-left; lateral diagonal slide 0.7888; planted
share target 0.70 with the model at 1.000; separation 2.04/2.51 (scaled 1.938/2.3845,
1.53/1.8825, 1.632/2.008); swing sole 1.03 ±0.15 (0.967-1.167, margin 0.013); sprint 26 locked
for 8 s in the source and the runbook; sprint lean conflict recorded only (30-35 repo, 18-20
handoff, Play about 15; owner call, unchanged); backpedal `HG_PoseYaw` ±180 against
`HG_Facing` 0 (recorded). The locked baseline walk 18, sprint 26, turn, walkReverse, rigidity,
walk clip id is unchanged. Full suite after all edits ran 2313 tests on the rebased tree with
only the two known pre-existing failures (`test_every_push_posts` and `test_standing_rules`).
**Fixed:** round 03 (`input.heading` override in `MovePose.step`, `heading = runner.heading` in
`tick`, `runner.state.direction = runner.heading` in `turn`) and the round 19
report/test/feed/queue/board/count sync.
**Verified:** TEST ONLY. Baseline OK; `test_movement_pass8.py` 20 pass; focused movement tests
pass; `maintain.py --check --tests 2313` passes; `post_heading.py` added the heading with 0
older headings lost; no pass 1 to 7 report was overwritten. No Studio Play claim is made.
**New problems:** open debt carried forward plus pass 8 findings: (1) owner ruling on sprint
lean 30-35 vs 18-20 vs measured 15 (owner call, not resolved here); (2) laptop Play re-measure
of planted share (target 0.70), contact separation, swing sole, projected cadence attribute,
rotated-camera direction/yaw/stride rows and sprint speed hold 26 for 8 s; (3) back diagonal
0.80 kept row is `[est], midpoint` and needs one real Play stride read; (4) direction-change
and backpedal-start stride offset pop (0.255 walk / 0.314 sprint) needs one Play look and a
decision; (5) lateral diagonal foot slide (0.7888 of diagonal speed) cannot be locked by the
X-only hip writer; (6) strafes keeping the stock clip still need Play confirmation; (7) rolled
camera at the exact pole rotates the flat heading by the roll angle against a rolled near-pole
camera (inherent yaw/roll coupling, recorded); (8) `HG_PoseYaw` for backpedal reads ±180 while
`HG_Facing` reads the camera facing 0 (semantic record only); (9) dormant one-frame direction
angle-row target lag on the runner (`MovePose.step` runs before `turn`, so the angle row target
uses the previous frame's heading row; all direction body angle rows except stride are zero and
stride is re-eased by `turn`, so no visible effect today); (10) direct callers of
`MovePose.step` with no `input.heading` still get the world-axis row, and `state.yaw` is a
direct row-yaw assignment in the override (dormant); (11) the `HG_PoseYaw`, `HG_PoseStride`,
nil-camera, vertical-camera and direction-row proof attributes each still need one real Play
look when Studio is reachable; (12) proof camera/nameplate Play frames remain owed from the
laptop run.
