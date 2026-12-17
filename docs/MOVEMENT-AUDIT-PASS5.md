# Movement audit pass 5 - 20 rounds auditing the pass 4 flatYaw fix and records (repo side)

Owner: movement stream (Bucky/Buffy). Repo: `ArslanTheGreat/mini-me`, BETA project
`projects/hidden-gems-beta`. No place save, no publish, no Studio edit. Every round is
**TEST ONLY**: Studio is not reachable from this cloud chat, no Play frame was captured and no
Play claim is made. The locked movement baseline in `docs/BASELINE-MOVEMENT.md` (walk 18, sprint
26, turn, walkReverse, rigidity, walk clip id) is unchanged and `python3 scripts/baseline.py
verify` passes. Sprint lean stays the recorded conflict and is not resolved here.

## What pass 5 audited

Movement audit pass 4 landed as `3a42cddd` (all 20 rounds TEST ONLY). It fixed one real direction
bug in `projects/hidden-gems-beta/src/client/MovePoseRunner.luau`: when the camera faces straight
down or up its flat `LookVector` disappears, so `MovePoseRunner.flatYaw` now reads the camera's
screen-up axis and the guarded baseline hashes and line numbers stay unchanged.

This pass audits that helper again and every pass 4 record: vertical up and down camera with all
eight stick directions, camera roll, camera switching between vertical and level, strafes,
backpedal 180, planted-foot lock, cadence, foot sweep, swing sole, heading attribute lag and the
stride pop. Three small code fixes landed, one per round, with tests and no baseline hash or line
number change:

1. Round 06: a nil camera still fell back to `travel` (`local cameraYaw = travel`), so every stick
   direction read forward; the fallback is now world forward (`cameraYaw = 0`), changed on line 189
   in place so line 193/194 and every pinned line stay put.
2. Round 07: `HG_PoseSide` in `publishFeel` still read the raw flat `LookVector`, so a strafe read
   0 under a vertical camera while `HG_PoseDirection` was correct; the side attribute now uses the
   same `flatYaw` screen-up fallback after the guarded lines.
3. Round 08: `HG_Heading`, `HG_HeadingAngle` and `HG_Facing` were written before `turn`, so they
   lagged one frame behind `HG_PoseDirection`; the three writes moved after `turn`/`walkReverse`
   with three comment lines left in their old place, so the pinned baseline line numbers stay
   unchanged. The pass 4 round 11 test was updated to expect the fresh order.

No number in the locked baseline, the gait tables or the stride rows changed.

## Closed numbers used in pass 5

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
| FOV | **70 -> 78** over **0.4 s**, sprint only, kick 4 / 0.25 s | `MovePose.FOV`, `MovePoseRunner.easeFov` |

## Round log

### Round 01 - Tree, rebase, locked baseline and suite baseline
**Roasted:** started on the clean pass 4 tree at `c26b2204` and ran `git pull --rebase origin
main`; it fast-forwarded cleanly to `dac1c6f8` (8 newer commits from other streams: map pass 8
rounds 1-20, pickaxe research/handoff, lock entries). No shared doc conflict arose; no movement
source or `docs/MOVE-POSE.md` was changed by those commits. The pass 4 commit `3a42cddd` is still
in history. `python3 scripts/baseline.py verify` prints `BASELINE OK - the four guarded items
match docs/BASELINE-MOVEMENT.md`. Focused movement tests before edits: 92 pass, 1 skipped. Full
suite on the pulled tree before edits: `Ran 2168 tests` in 72.426s with `FAILED (failures=2,
skipped=247)`. Both failures are pre-existing and not movement: `test_the_boards_are_not_silent`
reports `BOARD-BOOFY.md` silent (last heading 22:22, 204 minutes old, off-limits here), and
`test_every_push_from_this_date_forward_posts_a_heading` lists 5 newer work commits with no
`BOARD-BUFFY.md` heading (`7c32b3a`, `5dae766`, `6011d78`, `ddb5eb3`, `4da2b2b`). The former
`test_project_tree` `HG_Beta_PlaceInfo` failure is fixed on `dac1c6f8` and passes on this tree.
`docs/MOVEMENT-AUDIT-PASS4.md`, `PASS3.md`, `PASS2.md` and `PASS1.md` are intact.
**Fixed:** none.
**Verified:** TEST ONLY. `baseline.py verify` OK; focused movement tests 92 pass, 1 skipped; full
suite baseline 2168 tests, 2 failures, 247 skipped; no Studio Play pass.
**New problems:** none from the tree; the pass 4 vertical-camera fallback and records still need
the all-directions, roll, switch and attribute-order audit below.

### Round 02 - Vertical down camera with all 8 stick directions
**Roasted:** re-read `MovePoseRunner.flatYaw` and `turn` line by line. With the camera straight
down (`look.Y = -1`, `flip = 1`) the helper reads `UpVector` and returns its yaw; all four
screen-up orientations (-Z, +X, +Z, -X) map W to the screen-up ground vector and return yaw 0,
-90, 180, 90. Re-applied the source branch condition (`abs(look.X) + abs(look.Z) > 0.001` else
`flatYaw`) and `turn` for every one of the 8 stick angles: each heading name (`forward` through
`forwardRight`), `turn_body` for forward half, `backward` for back half, `±10` side-lean target
for strafes and back diagonals, and the expected projections (1.0 forward/back, 0.1736 strafes,
0.6147 back diagonals) match the camera-relative table. The pass 4 test also checks the fallback
guard with fallback `0.0`, which cannot prove the guard; this pass tests it with fallback `37.5`
and a valid up vector ignoring a different fallback. Pinned lines 193/194 keep their text.
**Fixed:** none (pass 4 fix holds).
**Verified:** TEST ONLY.
`test_movement_pass5.py::test_vertical_down_camera_reads_all_eight_stick_directions` passes;
`test_movement_pass4.py` passes; `baseline.py verify` OK.
**New problems:** none; pass 4 test fallback assertion was weak, covered by the new test.

### Round 03 - Vertical up camera with all 8 stick directions and pole continuity
**Roasted:** checked the up-pole case (`look.Y = 1`, `flip = -1`), which pass 4 only checked for
two screen-up orientations and 4 stick directions. All four screen-up orientations give yaw 0,
90, 180, -90 and W follows `-UpVector` on the up side, continuing the flat look direction at
pitch 89.9 degrees (so 180 and -90 up cases keep the same forward line as near-pole look). All 8
stick directions keep their rows, `backward` true for the back half. Swept camera yaw 0, 45, 90,
135, 180 and -90 from -90 to +90 degrees in pitch, including the branch threshold at 89.9 / 99.99
degrees: the resolved camera yaw stays within 0.05 degrees of the camera yaw at every step, so
switching between the look branch and `flatYaw` does not jump when roll is zero.
**Fixed:** none.
**Verified:** TEST ONLY.
`test_movement_pass5.py::test_vertical_up_camera_reads_all_eight_stick_directions_and_continues_the_pole`
passes; `baseline.py verify` OK.
**New problems:** none for zero roll; rolled pole camera is recorded in round 04.

### Round 04 - Camera roll (recorded, not changed)
**Roasted:** camera roll at a non-vertical pitch does not change `LookVector`, so `turn` ignores
roll there (yaw 30, pitch -40 gives cameraYaw 30 at roll 0, 30, 90 and -45). At the exact pole
`LookVector` is vertical and the only remaining horizontal reference is `UpVector`; `flatYaw`
therefore rotates with roll (down pole yaw = +roll, up pole yaw = -roll: roll 45 reads 45 down and
-45 up). That is inherent: at a vertical look, camera yaw and roll are the same degree of freedom
in one CFrame, so they cannot be separated. The recorded consequence is a discontinuity just off
the pole: at pitch -89.94 with roll 45 the look branch reads yaw 0, while at pitch -90 `flatYaw`
reads yaw 45. Roblox's default camera does not roll, and this pass does not change the locked
camera; no code change is safe or justified without a Play read of a rolled camera.
**Fixed:** none (recorded only).
**Verified:** TEST ONLY.
`test_movement_pass5.py::test_camera_roll_behavior_is_recorded` passes and pins the non-vertical
roll invariance, the pole roll coupling and the rolled-pole discontinuity; `baseline.py verify`
OK.
**New problems:** rolled camera at the exact pole jumps the flat heading by the roll angle against
a rolled near-pole camera (0.05+ degrees difference, 45 degrees at roll 45); recorded for a Play
look only if a custom rolled camera is ever used.

### Round 05 - Camera switching between vertical and level
**Roasted:** switched the camera through the branch threshold (pitch -90, -89.99, -89.9, -89, -60,
0, 60, 89, 89.9, 89.99, 90) at yaw 0, 45, 90, 135, 180 and -90 with zero roll. The resolved yaw is
continuous at every step (largest step difference under 0.05 degrees), so a camera moving between
the pole and level never flips the heading row. All 8 stick directions keep the same heading,
`turn_body` and `backward` decisions when the same camera yaw is read from a vertical or a level
camera. An instant camera swap with a different yaw still goes through the 0.12 s heading ease,
not a snap; `turn` reads `workspace.CurrentCamera` every frame, so it follows the swap.
**Fixed:** none.
**Verified:** TEST ONLY.
`test_movement_pass5.py::test_camera_switching_between_vertical_and_level_is_continuous` passes;
`baseline.py verify` OK.
**New problems:** none; a rolled camera swap inherits the round 04 pole record.

### Round 06 - Nil camera still collapsed to travel (fix)
**Roasted:** pass 4 round 03 recorded that with "a camera looking straight down (or up, or a nil
camera)" every stick direction read forward, but only fixed the vertical camera. `turn` still had
`local cameraYaw = travel` on line 189, so when `workspace.CurrentCamera` is nil (client startup,
camera rebuild) `angle = shortest(travel, travel) = 0` for every input: `S` lost `walkReverse`,
`A`/`D` lost their stock strafe class, and the body turned to travel as if every input were `W`.
This is the same direction-wiring fault as pass 4. The fix changes line 189 in place to
`local cameraYaw = 0`: with no camera, the heading is measured against world forward (yaw 0), the
same convention as a default level camera. Line count is unchanged, line 189 is not a guarded
line, and lines 193/194 keep their text and numbers, so every baseline hash stays stable.
**Fixed:** `projects/hidden-gems-beta/src/client/MovePoseRunner.luau` line 189
`local cameraYaw = 0` (nil camera reads world forward); no doc number changed. One small change.
**Verified:** TEST ONLY.
`test_movement_pass5.py::test_nil_camera_no_longer_collapses_to_forward` checks all 8 stick
directions with nil camera (correct heading, `turn_body`, `backward`), the old travel fallback
control (all forward) and the pinned lines; `baseline.py verify` OK; focused movement tests pass.
**New problems:** recorded while auditing this seam: `HG_PoseStride` in `MovePose.step` eases from
`MovePose.directionOf` world-axis direction, not the camera-relative heading, so at camera yaw 90
with W it reads 0.85 (the `left` row) while `HG_PoseDirection` and `HG_StrideScale` read
`forward` 1.00. Gait behaviour uses `HG_PoseDirection` and `HG_StrideScale` and is unaffected;
the proof attribute mismatch is recorded for a later pass.

### Round 07 - `HG_PoseSide` read 0 under a vertical camera (fix)
**Roasted:** pass 4 fixed the heading and stride rows at a vertical camera, but
`MovePoseRunner.publishFeel` still built `flat` only from `camera.CFrame.LookVector`, so with a
vertical camera `flat.Magnitude <= 0.001` and `side` stayed 0 for every stick direction, including
`A`/`D`. `HG_PoseSide` is published for the proof/camera read; at the pole it contradicted
`HG_PoseDirection` and the strafe class. The fix adds the same `flatYaw` screen-up fallback inside
`publishFeel`: when the flat look is below 0.001, build the flat vector from
`math.rad(MovePoseRunner.flatYaw(camera, 0))` and keep the existing left cross and projection. A
level or tilted camera takes the unchanged raw-look branch; the edit is after the last guarded
line and adds no guarded token.
**Fixed:** `projects/hidden-gems-beta/src/client/MovePoseRunner.luau` `publishFeel` uses
`MovePoseRunner.flatYaw(camera, 0)` when the flat look is missing. One small change.
**Verified:** TEST ONLY.
`test_movement_pass5.py::test_pose_side_uses_flat_yaw_under_a_vertical_camera` checks all 8 stick
directions on level cameras at yaw 0/30/90/180, straight down with four screen-up orientations and
straight up with four screen-up orientations (`sin(angle)` exactly), plus the old flat-look-only
0-read control; `baseline.py verify` OK. `docs/MOVE-POSE.md` notes the shared flat heading for
`HG_PoseSide`.
**New problems:** the round 06 `HG_PoseStride` world-axis proof mismatch remains recorded.

### Round 08 - One-frame `HG_Heading`/`HG_HeadingAngle`/`HG_Facing` lag (fix)
**Roasted:** pass 4 round 11 recorded that `tick` wrote `HG_Heading`, `HG_HeadingAngle` and
`HG_Facing` before `MovePoseRunner.turn` ran, while `HG_PoseDirection` was published after turn;
on a heading-change frame the three proof attributes showed the previous frame and disagreed with
`HG_PoseDirection` (gait was unaffected because `MoveStride` reads `HG_PoseDirection`). Pass 4
left it because moving the lines would shift the pinned `turn` (line 535) and `walkReverse` (line
536) line numbers in `docs/BASELINE-MOVEMENT.md`. The fix replaces the three old attribute lines
(515-517) with three comment lines so the line count before line 535 is unchanged, and writes the
three attributes immediately after `walkReverse` on line 536. All guarded lines keep their exact
text and number, so every baseline hash stays stable; `HG_Heading`/`HG_HeadingAngle`/`HG_Facing`
now show the same frame as `HG_PoseDirection`. The pass 4 round 11 test is updated to assert the
turn-first order (it had pinned the lag as a known record).
**Fixed:** `projects/hidden-gems-beta/src/client/MovePoseRunner.luau` `tick` writes the heading
proof attributes after `turn`/`walkReverse` with the pinned line numbers kept;
`scripts/test/test_movement_pass4.py` round 11 assertion updated for the fix. One small change.
**Verified:** TEST ONLY.
`test_movement_pass5.py::test_heading_attributes_publish_same_frame_after_turn_and_line_pins_kept`
checks the write order, that all three attributes sit after `turn`/`walkReverse` and before
`publish`, the pinned lines 535/536 and pass 4 lines 193/194, the eased-heading field agreement
over 30 frames of a reversal, and `baseline.py verify` OK.
**New problems:** none for the attribute order; the one-frame lag is closed.

### Round 09 - Strafes keep the stock clip under every camera
**Roasted:** checked pure `A`/`D` on level cameras at yaw 0, 75 and 180, straight down and straight
up with roll-derived screen-up, and nil camera. Every case gives heading `left`/`right`,
`turn_body` false, `backward` false, target offset `SIDE_LEAN * sin(±90) = ±10` degrees, facing-vs-
travel 80 degrees, projection 0.1736 below the 0.5 along-share gate, so `MoveStride` restores the
base C0 and keeps the stock R6 clip. The strafe rows stay zero in lean/bank/waist/armOpen with
stride 0.85 (not driven). The gate line `math.abs(signed) < magnitude * MoveStride.ALONG_SHARE`
is unchanged. Walk 18 locked.
**Fixed:** none.
**Verified:** TEST ONLY.
`test_movement_pass5.py::test_strafes_under_vertical_and_rotated_camera_keep_stock_clip_gate`
passes; `test_move_stride.py` and `test_movement_pass4.py` pass; `baseline.py verify` OK.
**New problems:** strafes still have no real Play stride-row proof; recorded.

### Round 10 - Backpedal 180 and `walkReverse` under every camera
**Roasted:** checked `S` on level yaw 0/90, straight down, straight up and nil camera: angle ±180,
`forwardDot` -1, `turn_body` false, `backward` true, target = cameraYaw (the 180 sine term is
zero), so the body keeps the camera facing and `walkReverse` negates `WalkAnim`/`RunAnim` speed
without touching the played track. The back row is 0.75: stride 3.06 walk / 3.765 sprint, phase
runs negative and the stance foot still locks on the ground. The eased heading starts at
`forward`, passes the intermediate sectors and reaches `back` within the 0.12 s ease (before
1.25 s of samples), and steady backpedal is 180 degrees facing-vs-travel by design with no
sustained 46 degree residual. `docs/BACK-REVERSAL-NOTE.md` and the corrected round 17 rule in
`docs/MOVEMENT-PLAY-PROOF.md` are intact and unchanged.
**Fixed:** none.
**Verified:** TEST ONLY.
`test_movement_pass5.py::test_backpedal_180_and_walk_reverse_under_every_camera` passes;
`test_backward_walk.py` 9 pass (1 skipped); `test_movement_pass4.py` passes; `baseline.py verify`
OK.
**New problems:** the laptop Play reversal reading is still owed.

### Round 11 - Planted-foot lock at 30, 60 and 144 fps on every driven row
**Roasted:** re-ran the planted-foot lock on forward, forwardLeft, forwardRight (projection 1.0),
back (-1.0) and backLeft/backRight (projection -0.6147 under `SIDE_LEAN` 10) at walk 18, mid 22
and sprint 26, with frame steps 1/30, 1/60 and 1/144 s for 2 s each. Because the phase advances
by signed ground distance and `footAt`/`hipFor` use the same scaled stride, the drawn foot
`body + reach * sin(hipFor(offset))` holds the same world point in every row, speed and frame
rate: planted share 1.000, worst drift under 1e-6 of a body step (target 0.70, slide <= 2%). The
scaled row and contact split stay: forward 4.08/5.02 and 2.04/2.51, forward diagonals
3.876/4.769 and 1.938/2.3845, back 3.06/3.765 and 1.53/1.8825, back diagonals 3.264/4.016 and
1.632/2.008. Pure strafes stay under the 0.1736 gate; the lateral back-diagonal part 0.7888 still
cannot be held by the X-only hip writer (recorded rigid-R6 property).
**Fixed:** none.
**Verified:** TEST ONLY.
`test_movement_pass5.py::test_planted_foot_lock_frame_rate_independent_on_driven_rows` passes;
`test_move_stride.py` and `test_movement_pass4.py` pass; `baseline.py verify` OK.
**New problems:** lateral diagonal slide and the back diagonal 0.80 `[est], midpoint` Play read
remain owed.

### Round 12 - `HG_StrideCadence` is the along-facing phase rate
**Roasted:** re-checked the published cadence against `MovePose.gaitPhase` and
`MovePose.cycleDistance(speed, direction)` over all driven rows at walk 18 and sprint 26 (and mid
22). The published value is `(math.abs(signed) / step) / cycleDistance`, equal to
`abs(step / stride) / step`, and the wrapped gait phase matches the signed phase step; `MoveStride`
does not call `MovePose.cadenceFor`. Rows read forward 4.41/5.18, forward diagonals 4.64/5.45,
back 5.88/6.91, back diagonals 3.39/3.98; the old full-speed back-left sprint over-report would
be 6.47. `MovePose.cadenceFor` remains the ground-speed helper with the corrected comment, and
`docs/MOVE-POSE.md` records the split. No number changed.
**Fixed:** none (pass 3 fix holds).
**Verified:** TEST ONLY.
`test_movement_pass5.py::test_cadence_is_the_along_facing_phase_rate_on_all_driven_rows` passes;
`test_move_stride.py` and `test_movement_pass4.py` pass; `baseline.py verify` OK.
**New problems:** none.

### Round 13 - Foot sweep shape and seam on all rows
**Roasted:** checked `MovePose.footAt` on all 8 rows at walk 18 and sprint 26, forward and
backward in phase. Stance is linear from `+stride/4` to `-stride/4` at q 0 to 0.5 with zero lift;
swing eases back with smoothstep and `sin(pi*k)` lift; the loop seam at q 0/1 meets within 0.01
studs with zero lift; backward traversal is the time reverse with symmetric lift and max sample
jump under 0.05 studs. Max offset is `stride/4` = 1.255 studs forward sprint, inside
`GAIT.reach` 2.0; max hip angle with the 55 degree lift stays under 90 degrees on every row and
traversal.
**Fixed:** none.
**Verified:** TEST ONLY.
`test_movement_pass5.py::test_foot_sweep_is_continuous_forward_and_backward_on_every_row` passes;
`test_move_stride.py` passes; `baseline.py verify` OK.
**New problems:** none.

### Round 14 - Swing sole rise for every row and both traversals
**Roasted:** re-read all 8 rows at 18 and 26: peaks run 0.967 (back walk) to 1.167 (forward
sprint), all inside the clip band 1.03 ±0.15 (0.88-1.18). Forward sprint sits 0.013 studs under
the upper bound; lift stays 55 degrees (inside the 50-60 degree clip knee-lift band) and no number
is changed without a Play look. The swing lift is symmetric under backward traversal because
`footAt` is a function of phase, and max swing angle stays below 90 degrees everywhere. Pure
strafe rows stay in the table but are not driven.
**Fixed:** none.
**Verified:** TEST ONLY.
`test_movement_pass5.py::test_swing_sole_rise_stays_inside_the_clip_band` passes; `test_move_stride.py`
passes; `baseline.py verify` OK.
**New problems:** forward sprint margin 0.013 is flagged and kept for the Play read; no change.

### Round 15 - Direction-change and backpedal-start stride pop (recorded)
**Roasted:** re-checked the pass 4 round 12 record. `HG_PoseDirection` is the eased heading, so
pressing `S` from rest walks forward -> forwardRight -> right -> backRight -> back over 0.12 s
while `runner.backward` is already true and the gait gate is open on the negative along-facing
step. The stride row therefore changes from 1.00 to 0.85/0.80/0.75 during the first 0.12 s. At
phase 0 the stance offset moves 1.02 -> 0.765 studs (0.255 walk) and 1.255 -> 0.941 studs (0.314
sprint); forward to backLeft is 0.204 studs walk. Smoothing the stride scale mid-stance would turn
the offset jump into a planted-foot slide because the stance foot world point depends on the same
stride, and no Play evidence says it reads wrong, so this stays recorded with no smoothing code
added.
**Fixed:** none (recorded).
**Verified:** TEST ONLY.
`test_movement_pass5.py::test_stride_pop_is_recorded_and_not_smoothed` and
`test_movement_pass4.py::test_direction_change_and_backpedal_start_stride_pop_is_recorded` pass;
`baseline.py verify` OK.
**New problems:** start/direction-change stride pop still needs one Play look and a decision.

### Round 16 - Joint scope, writer order and runner joint-free after pass 5
**Roasted:** `MoveStride` still runs at `RenderPriority.Character.Value + 12`, after the Animator,
`MoveFeel` (+1), `PickaxeSwing` (+10) and `StancePoseRunner` (+11); it looks up only the `Left Hip`
and `Right Hip` `Motor6D` joints, creates no instance, loads no animation and touches no camera or
`WalkSpeed`. The paired `Transform = CFrame.identity` and base `C0` restore are unchanged, and
`stanceAllows` still runs before `capture`. `MovePoseRunner` remains joint-write free; the three
pass 5 edits (line 189 fallback, `publishFeel` `flatYaw`, moved heading attribute writes) add no
joint, instance, track, camera write or `WalkSpeed` write, and all sit outside the guarded lines
except the in-place line 189 text change.
**Fixed:** none (scope verification).
**Verified:** TEST ONLY.
`test_movement_pass5.py::test_writer_scope_restore_and_no_new_joint_writes` and
`test_movement_pass4.py::test_writer_scope_and_restore_guards_after_pass4` pass;
`test_move_pose_runner.py` 11 pass; `baseline.py verify` OK.
**New problems:** none.

### Round 17 - FOV, locked speeds and sprint lean conflict (recorded only)
**Roasted:** `MovePoseRunner.easeFov` keeps `MovePose.FOV` 70 -> 78 over 0.4 s (sprint only, kick
4 / 0.25 s unchanged); `MoveStride` and `MovePose` write no `FieldOfView` and no camera; walk 18
and sprint 26 are unchanged in `MovePose` and `PlayerMoves`; `MoveStride` does not write
`WalkSpeed`. Sprint lean conflict is unchanged and recorded only: repo truth 30-35 degrees,
handoff second read 18-20, real Play measured about 15; `MovePose.LEAN` stays walk 3 / sprint 8,
`SPRINT_GEAR` 25.5 and sprint ease 0.45 s; `docs/SPRINT-LEAN-CONFLICT.md` still carries both reads
and the recommendation. This pass does not change or resolve it; that is the owner call. Back
diagonal rows stay tagged `[est], midpoint` in `docs/MOVE-POSE.md` and `plans/CLIP-SPEC-v2.md`.
**Fixed:** none.
**Verified:** TEST ONLY.
`test_movement_pass5.py::test_sprint_lean_conflict_and_fov_stay_recorded_only` and
`test_movement_pass4.py::test_sprint_lean_conflict_and_fov_stay_recorded_only` pass;
`test_movement_pass2.py` and `test_movement_pass3.py` pass; `baseline.py verify` OK.
**New problems:** owner call on the sprint lean number remains open; speed hold 26 for 8 s and
the proof camera/nameplate frames still need one Play read.

### Round 18 - Docs, report, feed, count mirror and `[est]` honesty
**Roasted:** updated `docs/MOVE-POSE.md` with the pass 5 fixes: no-camera fallback uses world
forward (yaw 0), `HG_PoseSide` shares the flat camera heading under a vertical camera, and the
heading proof attributes publish after `turn`/`walkReverse` in the same frame as
`HG_PoseDirection` with the pinned line numbers kept. Back diagonal 0.80 rows stay tagged
`[est], midpoint` in `docs/MOVE-POSE.md` and `plans/CLIP-SPEC-v2.md`; `docs/MOVEMENT-AUDIT-PASS1.md`,
`PASS2.md`, `PASS3.md` and `PASS4.md` are intact; this new `docs/MOVEMENT-AUDIT-PASS5.md` records
all 20 TEST ONLY rounds. Added `scripts/test/test_movement_pass5.py` (18 tests). Updated the pass
5 feature/not-proven entries in `projects/hidden-gems/progress.json` and the README/feed count
mirror with `python3 scripts/maintain.py --write --ack-source --tests 2186` after the full suite.
No off-limits file touched: `BOARD-BOOFY.md`, `SAVE-LOCK.md`, `RusticShapes.luau`, pickaxe files
and parked chibis/mine files are untouched.
**Fixed:** added `docs/MOVEMENT-AUDIT-PASS5.md`, `scripts/test/test_movement_pass5.py`; updated
`docs/MOVE-POSE.md`, `scripts/test/test_movement_pass4.py` round 11 assertion, the pass 5 feed
entries and the count mirror.
**Verified:** TEST ONLY. `test_movement_pass5.py` 18 pass; pass 4 test 15 pass; focused movement
tests 117 pass (1 skipped); `baseline.py verify` OK; `maintain.py --check --tests 2186` passes
after the count mirror update.
**New problems:** back diagonal 0.80 `[est], midpoint` Play read is still owed; no number
invented.

### Round 19 - Shared docs, board heading and push checks
**Roasted:** fetched and rebased first: the pull was a clean fast-forward to `dac1c6f8`, so no
shared doc conflict had to be merged; the remote side of `README.md`, `projects/hidden-gems/progress.json`,
`BOARD-BUFFY.md` and `plans/QUEUE-REPO.md` was kept and the pass 5 entries were added on top.
`BOARD-BUFFY.md` keeps every older and remote heading and gains the pass 5 heading posted with
`scripts/post_heading.py --from BUCK --topic "claim holds; movement audit pass 5: ..."` (the claim
is open, so the topic names it). `plans/QUEUE-REPO.md` and the other boards were not overwritten.
`docs/BUCK-HANDOFF.md`, `SAVE-LOCK.md`, `BOARD-BOOFY.md`, `RusticShapes.luau`, pickaxe and parked
files were not touched.
**Fixed:** updated pass 5 report/feed/count and posted the board heading.
**Verified:** TEST ONLY. `post_heading.py` reports one heading added and 0 older headings lost;
full suite 2186 tests with 2 pre-existing failures (see round 20), 247 skipped; baseline OK.
**New problems:** none from the push.

### Round 20 - Close-out, full suite counts and open debt
**Roasted:** final whole-pass check. All 20 rounds are repo/code side and TEST ONLY; no Studio
Play frame was captured from this cloud chat and no Studio work was done. The pass 4 `flatYaw`
fix was re-audited and holds for straight down and straight up cameras, all 8 stick directions
and all 4 screen-up orientations; camera roll and the pole coupling are recorded; switching
between vertical and level is continuous with zero roll. Three small code fixes landed, one per
round: line 189 nil-camera fallback to world forward, `publishFeel` `HG_PoseSide` using `flatYaw`
at a vertical camera, and the heading proof attributes moved after `turn`/`walkReverse` with
pinned line numbers kept. The pass 3/4 fixes were re-verified: camera-relative
`HG_PoseDirection`, projected `HG_StrideCadence` (back-left sprint 3.98 vs 6.47), planted lock
1.000 at 30/60/144 fps, sole band 0.967-1.167, stride rows unchanged. The locked baseline (walk
18, sprint 26, turn, walkReverse, rigidity, walk clip id) is unchanged; sprint lean conflict is
recorded only and left for the owner call. Full suite after all edits:
`Ran 2186 tests` with `FAILED (failures=2, skipped=247)`. Both failures are pre-existing on the
pulled tree before this pass and none touches movement: `test_the_boards_are_not_silent` reports
`BOARD-BOOFY.md` silent (off-limits for this pass and not touched), and
`test_every_push_from_this_date_forward_posts_a_heading` lists 5 newer work commits from other
streams with no heading. `test_project_tree` now passes on `dac1c6f8` (its `HG_Beta_PlaceInfo`
hand-placed fix landed on the pulled tree).
**Fixed:** rounds 06 (`MovePoseRunner.turn` nil-camera fallback), 07 (`publishFeel` vertical
`HG_PoseSide`), 08 (heading proof attribute order with pinned lines) and the round 18/19
report/test/feed/board/count sync.
**Verified:** TEST ONLY. Full suite 2186 tests, 2 pre-existing failures, 247 skipped; focused
movement tests 117 pass, 1 skipped (`test_movement_pass4.py` 15, `test_movement_pass5.py` 18,
`test_movement_pass3.py` 10, `test_movement_pass2.py` 7, `test_move_pose.py` 31,
`test_move_pose_runner.py` 11, `test_move_stride.py` 13, `test_backward_walk.py` 9 with 1 skip,
`test_r6_audit_round19.py` 3); `baseline.py verify` prints `BASELINE OK`;
`python3 scripts/maintain.py --check --tests 2186` passes; `post_heading.py` added the heading
with 0 older headings lost. No pass 1, 2, 3 or 4 report was overwritten. No Studio Play claim is
made.
**New problems:** open debt carried forward: (1) owner ruling on sprint lean 30-35 vs 18-20 vs
measured 15 (owner call, not resolved here); (2) laptop Play re-measure of planted share (target
0.70), contact separation, swing sole, projected cadence attribute, rotated-camera direction rows
and sprint speed hold 26 for 8 s on the corrected gait; (3) back diagonal 0.80 kept row is
`[est], midpoint` and needs one real Play stride read; (4) direction-change and backpedal-start
stride offset pop (round 15: 0.255 walk / 0.314 sprint forward-to-back) needs one Play look and a
decision; (5) lateral diagonal foot slide (0.7888 of diagonal speed) cannot be locked by the
X-only hip writer; (6) strafes keeping the stock clip still need Play confirmation; (7) rolled
camera at the exact pole rotates the flat heading by the roll angle and jumps against a rolled
near-pole camera (round 04, inherent yaw/roll coupling at a vertical look; recorded); (8)
`HG_PoseStride` still eases from world-axis `MovePose.directionOf` while `HG_PoseDirection` is
camera-relative, so it can disagree under a rotated camera (round 06; gait uses
`HG_PoseDirection`); (9) proof camera/nameplate Play frames remain owed from the laptop run; (10)
vertical-camera fallback, nil-camera fallback and the closed attribute order each still need one
real Play look when reachable in Studio.
