# Movement audit pass 3 - 20 rounds on the R6 stride direction wiring (repo side)

Owner: movement stream (Bucky/Buffy). Repo: `ArslanTheGreat/mini-me`, BETA project
`projects/hidden-gems-beta`. No place save, no publish, no Studio edit. Every round is
**TEST ONLY**: Studio is not reachable from this cloud chat, no Play frame was captured and no
Play claim is made. The locked movement baseline in `docs/BASELINE-MOVEMENT.md` (walk 18, sprint
26, turn, walkReverse, rigidity, walk clip id) is unchanged and `python3 scripts/baseline.py
verify` passes. Sprint lean stays the recorded conflict and is not resolved here.

## What pass 3 audited

Movement audit pass 2 landed as `7ad278c3` on top of `4bbdcfc7`: contact foot split 2.04 walk /
2.51 sprint, `GAIT.reach` 2.0, swing lift 55 degrees, planted share target 0.70, and
`MoveStride` as the one hip writer. After that, MoveStride Back And Diagonal Wiring landed as
`393c3c51`: the `MovePose.ANGLES` direction stride kept rows are read through `HG_PoseDirection`
(back 0.75, back diagonals 0.80, forward diagonals 0.95, forward 1.00), with the named fallback
`"forward"`, pure strafes keeping the stock clip, and backpedal 180 by design.

This pass audits that direction wiring and the corrected gait against the clip targets, round by
round, and records what is tested, what is fixed and what still needs a Play read. The
back-diagonal rows 0.80 are tagged `[est], midpoint` in `plans/CLIP-SPEC-v2.md`; this report keeps
that honest.

## Closed numbers used in pass 3

| item | value | source |
| --- | --- | --- |
| walk speed | **18** locked | `docs/BASELINE-MOVEMENT.md`, `MovePose.WALK_SPEED` |
| sprint speed | **26** locked | `docs/BASELINE-MOVEMENT.md`, `MovePose.SPRINT_SPEED` |
| clip stride per cycle | walk **4.08** (strip 3.96), sprint **5.02** | `MovePose.STRIDE`, `plans/RUN-CYCLE.md` |
| clip step / contact split | walk **2.04** (strip 1.98), sprint **2.51** | `plans/RUN-CYCLE.md` section 2 |
| direction kept rows | forward 1.00, forward diagonals 0.95, strafes 0.85, back diagonals 0.80 `[est], midpoint`, back 0.75 | `MovePose.ANGLES`, `plans/CLIP-SPEC-v2.md` section 1 |
| stock R6 leg length / reach | **2.0** studs | `StarterCharacter.rbxmx`, `MovePose.GAIT.reach` |
| swing knee lift / sole rise | **55** degrees; forward sprint sole **1.167** studs; back walk sole **0.967** studs; clip band **1.03 ±0.15** (0.88-1.18) | `MovePose.GAIT.lift`, `plans/RUN-CYCLE.md` |
| planted share target | **0.70** or better; planted foot slides **2%** of a body step or less (1D along body facing) | `docs/MOVEMENT-PLAY-PROOF.md`, `docs/PROOF-CONTRACT.md` |
| cadence at our speeds | forward walk **4.41** cycles/s (0.227 s), forward sprint **5.18** cycles/s (0.193 s); back walk 5.88, back sprint 6.91; back diagonal sprint projected along-facing **3.98** | `plans/RUN-CYCLE.md` section 7, `MovePose`, `MoveStride` |
| back reversal | steady backpedal **180** degrees by design; no sustained **46** degrees off travel | `docs/BACK-REVERSAL-NOTE.md`, `docs/BASELINE-MOVEMENT.md` |
| sprint lean conflict | repo truth **30-35**, handoff second read **18-20**, Play measured about **15** (poseLean max 8.0 / torso 15.0) | `docs/SPRINT-LEAN-CONFLICT.md`, `captures/movement-r6/proof.md` |

## Round log

### Round 01 - Commit reachability, clean tree and locked baseline
**Roasted:** checked that `7ad278c3` and `393c3c51` are both in the audit tree on top of
`4bbdcfc7`, that `git pull --rebase origin main` is up to date, and that the new wiring did not
move the locked movement baseline. `scripts/baseline.py verify` passes. The one thing not yet
checked was what `HG_PoseDirection` actually contains for a rotated camera. New shell test
baseline before edits: `Ran 2000 tests` with `FAILED (failures=2, skipped=195)` - both failures
pre-existing on `origin/main` before this pass (`test_every_push_posts` on six older commits
without a heading, and `test_the_boards_are_not_silent` for `BOARD-BOOFY.md`).
**Fixed:** none.
**Verified:** TEST ONLY. `baseline.py verify` prints `BASELINE OK - the four guarded items match
docs/BASELINE-MOVEMENT.md`; `test_move_stride.py` 13 pass; `test_move_pose.py` 31 pass;
`test_movement_pass2.py` 7 pass; `test_backward_walk.py` 9 pass (1 skipped).
**New problems:** the direction source in `HG_PoseDirection` looked world-axis based (round 02).

### Round 02 - `HG_PoseDirection` was world-space, not the camera-relative heading
**Roasted:** `MovePoseRunner.tick` reads `humanoid.MoveDirection`, a world-space vector, and
passes `moveX`/`moveZ` to `MovePose.step`, where `MovePose.directionOf` treats world `-Z` as
forward. `HG_PoseDirection` published `state.outDirection`. That was harmless while every
direction row was zero, but after `393c3c51` `MoveStride` scales the stride by that name. With
the camera facing `+X`, pressing `W` (forward) makes the world move vector `+X`;
`deg(atan2(-1, 0)) = -90` reads as `right` (kept row 0.85) instead of `forward` (1.00), and `S`
reads as `left` (0.85) instead of `back` (0.75). The locked baseline defines directions against
the camera's flat forward (`W` = 0, `S` = 180, `W+A` = 45), and `MovePoseRunner.turn` already
computes that camera-relative angle and blends it into `runner.heading`.
**Fixed:** one line in `MovePoseRunner.turn` mirrors the camera-relative `runner.heading` into
`runner.state.outDirection` on the same line as `runner.headingAngle` (no line count change, no
guarded baseline line text changed). `HG_PoseDirection` now matches `HG_Heading` and the kept
rows apply to the real direction under any camera yaw. `docs/MOVE-POSE.md` records the source.
**Verified:** TEST ONLY. `baseline.py verify` still `BASELINE OK`; `test_backward_walk.py` 9
pass (1 skipped); `test_move_pose_runner.py` 11 pass; `test_r6_audit_round19.py` 3 pass; new
`test_movement_pass3.py` proves world `+X` reads `right` while the camera-relative heading reads
`forward`.
**New problems:** Play confirmation of the rotated-camera direction rows is owed with the
laptop run; no Play claim here.

### Round 03 - Named forward fallback for absent or unknown direction
**Roasted:** both modules name the fallback: `MovePose.DIRECTION_STRIDE_FALLBACK = "forward"` and
`MoveStride.DIRECTION_FALLBACK = "forward"`. `MoveStride` replaces an absent or non-row
`HG_PoseDirection` before calling the gait helpers, and `MovePose.strideScaleFor` has the same
named fallback if a caller passes nil or an unknown string. The duplicated name could drift, but
the tests pin both to `"forward"` and the values agree.
**Fixed:** none needed.
**Verified:** TEST ONLY. `test_move_stride.py` checks the named fallback and the attribute read;
`test_movement_pass3.py` checks both names are `"forward"` and that nil, `"unknown"`, empty and
non-row strings scale exactly like forward at 18 and 26.
**New problems:** none.

### Round 04 - Scaled stride rows and committed clip targets
**Roasted:** checked each kept row against `docs/MOVE-POSE.md` and `plans/CLIP-SPEC-v2.md`.
Forward 1.00 (4.08 walk / 5.02 sprint), forward diagonals 0.95 (3.876 / 4.769), strafes 0.85
(3.468 / 4.267, not driven by `MoveStride`), back diagonals 0.80 (3.264 / 4.016) and back 0.75
(3.06 / 3.765). Contact separation is half the scaled stride: back 1.53 / 1.8825, back diagonals
1.632 / 2.008, forward diagonals 1.938 / 2.3845, forward 2.04 / 2.51. The back-diagonal 0.80
rows are tagged `[est], midpoint` in `plans/CLIP-SPEC-v2.md` and that tag stays in
`docs/MOVE-POSE.md` and this report; no measurement is claimed for them.
**Fixed:** none; values verified against the sources.
**Verified:** TEST ONLY. `test_movement_pass3.py` checks the rows, the scaled stride and
separation, and the `[est], midpoint` tags; `test_move_stride.py` 13 pass.
**New problems:** back diagonal 0.80 remains `[est], midpoint`; one real Play read of back and
back-diagonal stride is still owed.

### Round 05 - Planted-foot lock on back and back diagonals with the real projection
**Roasted:** `test_move_stride.py` tested backpedal with `signed = -1` at full speed and
`backLeft` at full speed, and never tested `backRight`. Under the locked baseline the body faces
the camera for `S`, `S+A` and `S+D` (turned by `SIDE_LEAN * sin(angle)`, at most 10 degrees), so
the along-facing ground distance is the projection of travel onto `root.CFrame.LookVector`:
`back` is `-1.000 * speed`, `backLeft`/`backRight` are about `-0.6147 * speed` (127.93 degrees off
facing), and pure strafe `A`/`D` is about `+0.1736 * speed`. The gait phase advances by `signed`,
so the along-facing stance foot still holds when the stride is scaled by 0.80. The lateral part
of a back diagonal is not held by an X-only hip pitch; that is a known property of the rigid R6
leg, not a new regression.
**Fixed:** added the projected back/back-diagonal lock test in `test_movement_pass3.py` at 18 and
26 for `back`, `backLeft` and `backRight`; no movement code changed.
**Verified:** TEST ONLY. Simulated drawn-foot planted share 1.000 with drift below 1e-13 of a
body step for `back`, `backLeft` and `backRight` at walk 18 and sprint 26 with the real
projection; `test_move_stride.py` 13 pass; `baseline.py verify` OK.
**New problems:** lateral diagonal slide (about 0.79 of diagonal speed) cannot be locked by the
single-axis hip writer; needs a Play look at diagonal foot placement, recorded not fixed.

### Round 06 - Published cadence on projected back diagonals
**Roasted:** `MoveStride` published `HG_StrideCadence` from `MovePose.cadenceFor(speed,
direction) = speed / cycleDistance`. On forward straight travel (body faces travel), forward
diagonals (body turns to travel) and `back` (body faces the opposite of travel) the along-facing
speed equals the full speed, so the number is right. On a back diagonal the body keeps the camera
facing, `signed` is about 0.6147 of the ground speed, and the actual phase rate is
`|signed| / dt / cycleDistance`: back-left sprint is about **3.98** cycles/s, not the **6.47**
the old formula reported (a 63% over-report in the proof attribute). The legs advanced correctly
because `gaitPhase` already used `signed`; only the published proof number and its cadence
helper call were wrong.
**Fixed:** `MoveStride` publishes `(math.abs(signed) / step) /
MovePose.cycleDistance(speed, direction)` so `HG_StrideCadence` matches the real phase rate.
`test_move_stride.py` asserts the projected expression; `docs/MOVE-POSE.md` describes it.
**Verified:** TEST ONLY. `test_move_stride.py` 13 pass; `test_movement_pass3.py` checks the
source expression, the back-left sprint 3.98 vs 6.47 numbers, and that straight forward/back
cadence remains `speed / cycleDistance` (4.41 walk / 5.18 sprint); `baseline.py verify` OK.
**New problems:** none new; the proof attribute needs one Play read of actual phase cycles on a
back diagonal.

### Round 07 - Foot sweep shape, continuity and reach
**Roasted:** checked `MovePose.footAt`: stance `q` in `[0, 0.5)` sweeps linearly from
`+stride/4` to `-stride/4`, swing eases back with smoothstep and `sin(pi*k)` lift, both ends
join at the same offset and zero lift (no loop pop), and the maximum offset `stride/4` is 1.255
studs forward sprint, well inside `GAIT.reach` 2.0. Hip pitch at the max offset is 38.9 degrees
forward sprint and 28.1 degrees back sprint, never clamped and never past 90. All scaled
directions keep the same shape.
**Fixed:** none needed.
**Verified:** TEST ONLY. `test_movement_pass3.py` checks endpoints, mid-stance lift 0, loop seam
continuity, max offset under reach, and max hip angle under 90 at walk and sprint for forward,
back, back-left and forward-right; `test_move_stride.py` 13 pass.
**New problems:** none.

### Round 08 - Swing sole rise and lift across every direction
**Roasted:** the existing `test_move_stride.py` only checked sole rise at forward sprint 26. A
shorter scaled stride lowers the stance hip angle and therefore the total swing angle, so the
sole rise dips on back and back diagonals. Checked all 8 rows at 18 and 26: peaks run from
**0.967** studs (back walk) to **1.167** studs (forward sprint), all inside the clip band
**1.03 ±0.15** (0.88-1.18); max swing angle stays below 90 everywhere. Forward sprint sits only
0.013 studs under the 1.18 upper bound, so lift 55 is kept as the pass 2 value and flagged.
**Fixed:** added the all-direction, both-speed sole-rise check in `test_movement_pass3.py`; no
code change.
**Verified:** TEST ONLY. `test_movement_pass3.py` passes 0.88 <= sole <= 1.18 for every row at
18 and 26, with 1.167 and 0.967 spot checks; `test_move_stride.py` 13 pass; `baseline.py verify`
OK.
**New problems:** forward sprint sole rise 1.167 is close to the 1.18 clip upper bound; no
change without a Play look, since the 55 degree lift matches the clip's 50-60 degree band.

### Round 09 - Pure strafe gate and the eight-direction heading
**Roasted:** `MoveStride.ALONG_SHARE = 0.5` skips gait writing when `|signed|` is under half the
ground magnitude. With the locked `SIDE_LEAN` 10 degrees, pure strafe `A`/`D` has projection
`cos(80°) = 0.1736` and is skipped, keeping the stock clip; back diagonals have 0.6147 and are
driven; forward diagonals turn the body to face travel so projection is 1.0 and they are driven.
After round 02 the names are camera-relative (`left`/`right` for strafes, `backLeft`/`backRight`
for back diagonals), so strafes no longer risk a forward/back row by accident.
**Fixed:** none beyond round 02's heading publish.
**Verified:** TEST ONLY. `test_movement_pass3.py` checks the 0.1736 < 0.5 strafe gate, the 0.6147
back-diagonal gate and the full-speed forward diagonal; `test_move_stride.py` `along` logic
source test and 13 tests pass; baseline direction table unchanged (`test_move_pose.py` 31 pass).
**New problems:** none; strafes still keep the stock clip by design and have no stride-row proof
until a Play read.

### Round 10 - Backpedal 180 degrees and reversal rule
**Roasted:** under the locked v635 baseline `S` keeps the camera facing and plays `WalkAnim`
reversed at rate -1.24; steady backpedal is 180 degrees facing-vs-travel by design. After round
02, `S` publishes `back` under any camera yaw and `MoveStride` runs the 0.75 scaled stride
backward (`signed < 0`, phase `% 1` stays in `[0, 1)`); `backLeft`/`backRight` publish their own
rows. No reversal code was touched.
**Fixed:** none.
**Verified:** TEST ONLY. `test_backward_walk.py` 9 pass (1 skipped); `test_movement_pass2.py`
checks the corrected runbook rule and `docs/BACK-REVERSAL-NOTE.md`; `baseline.py verify` OK;
`test_move_pose.py` 31 pass.
**New problems:** none; the laptop Play run in progress owns the reversal Play reading.

### Round 11 - Sprint lean conflict, recorded only
**Roasted:** the conflict is unchanged: repo truth 30-35 degrees, handoff second read 18-20,
real Play measured about 15 (poseLean max 8.0 / torso max 15.0), rig `MovePose.LEAN` 3 walk / 8
sprint with sprint gear 25.5 and ease 0.45 s. This pass records it and does not change or
resolve it; the owner decides.
**Fixed:** none.
**Verified:** TEST ONLY. `test_movement_pass2.py` pins `LEAN` 3/8, sprint gear 25.5 and ease
0.45; `docs/SPRINT-LEAN-CONFLICT.md` still carries both reads; `test_movement_pass3.py` checks
the same constants, FOV 70/78 over 0.4 s, and the three numbers in this report.
**New problems:** owner call on the sprint lean number remains open.

### Round 12 - Turn state and forward-diagonal wiring
**Roasted:** baseline `W+A` turns the body toward travel at 360 deg/s capped step; `runner.heading`
blends over 0.12 s and now feeds `HG_PoseDirection`. A forward diagonal turns the body so
`MoveStride` uses `signed` near full speed with the 0.95 kept row; while the turn is still
lagging, `signed` is the projection `cos(lag)` and the stance lock along the body facing still
holds because both phase and foot pitch use that same signed distance. The guarded turn lines
and their line numbers are unchanged after round 02 (the mirror was added on an unguarded line
without adding a line).
**Fixed:** none beyond round 02.
**Verified:** TEST ONLY. `baseline.py verify` OK; `test_backward_walk.py` 9 pass (1 skipped);
`test_move_pose_runner.py` 11 pass; `test_r6_audit_round19.py` 3 pass; `test_move_pose.py` 31
pass.
**New problems:** a direction change mid-stride can change the scaled stride under the same
phase (round 13).

### Round 13 - Direction change mid-stride offset jump
**Roasted:** when `HG_PoseDirection` changes between frames while the gait is active, the scaled
stride changes and `footAt(phase, speed, newDirection)` uses the same phase fraction on the new
smaller stride, so the foot offset can jump (for example forward to back at phase 0 moves the
stance offset from +1.02 to +0.765 studs, a 0.255-stud pop). A phase remap cannot preserve both
feet at once because the stride changes length, and smoothing the scale would make the foot
sweep disagree with the ground speed during the blend. No Play evidence says this reads wrong,
so it is recorded, not changed.
**Fixed:** none.
**Verified:** TEST ONLY. Source read of `MoveStride.frame` and `MovePose.footAt`; existing
`test_move_stride.py` 13 pass and `baseline.py verify` OK.
**New problems:** direction-change foot pop (up to 0.255 studs forward-to-back at phase 0) needs
one Play look and a decision; no fix is applied in this TEST ONLY pass.

### Round 14 - Idle state, stop and restore
**Roasted:** checked `MoveStride` quiet speed 0.6 restores both hip base C0s and resets phase on
idle, death, air, teleport (`speed > 60`) and stance skip; `stanceAllows` gates the base capture;
with round 02, direction is `forward` at rest because `turn` publishes the zero heading. No
regression to idle. `restore` only writes base C0 where the writer had written, and `Transform`
is pinned to identity while writing.
**Fixed:** none needed.
**Verified:** TEST ONLY. `test_move_stride.py` restore/stance/base-capture source tests and 13
tests pass; `test_movement_pass2.py` 7 pass; `baseline.py verify` OK.
**New problems:** none.

### Round 15 - Joint scope, writer order, stance and air guards
**Roasted:** `MoveStride` still runs at `RenderPriority.Character.Value + 12`, after the
Animator, `MoveFeel` (+1), `PickaxeSwing` (+10) and `StancePoseRunner` (+11); it looks up only
`Left Hip` and `Right Hip` `Motor6D`, creates no instance, loads no animation, and touches no
camera or `WalkSpeed`. The `393c3c51` and pass 3 edits kept that scope.
**Fixed:** none.
**Verified:** TEST ONLY. `test_move_stride.py` 13 pass and `test_movement_pass2.py` 7 pass,
including the writer order scan and the hips-only source checks; `test_r6_only_rig.py`,
`test_blocky_body.py` and `test_r6_audit_round*.py` are covered in the full suite.
**New problems:** none.

### Round 16 - Sprint FOV, FootDust, FootIK and proof camera
**Roasted:** `MoveStride` writes no FOV and no camera; `MovePose.FOV` stays 70 -> 78 over 0.4 s,
sprint only, and `FootIK` remains unwired by design. Proof camera and nameplate clearance remain
a Play-side capture debt from pass 2; no repo regression from this pass's edits.
**Fixed:** none needed.
**Verified:** TEST ONLY. `test_move_pose.py` FOV/lean checks 31 pass; `test_movement_pass1_*`
focused tests and the full suite pass; `baseline.py verify` OK.
**New problems:** fixed-camera, nameplate-clear Play frames are still owed from the laptop run.

### Round 17 - Locked speeds, speed hold and cadence at 18 and 26
**Roasted:** walk 18 and sprint 26 are unchanged in `MovePose` and `PlayerMoves`; `MoveStride`
does not write `WalkSpeed`. Forward cadence stays 4.41 cycles/s walk (0.227 s) and 5.18
cycles/s sprint (0.193 s); back straight lines run 5.88 / 6.91 cycles/s with the 0.75 row; back
diagonals run slower along body facing after round 06's projected cadence publish. The open
speed-hold fault (reads 28.5 down to 6.1 with `WalkSpeed` held at 26) is Play behaviour and is
still owed to the laptop proof.
**Fixed:** none.
**Verified:** TEST ONLY. `test_move_stride.py` cadence tests 13 pass; `test_move_pose.py` walk
18 / sprint 26 checks 31 pass; `test_movement_pass2.py` baseline check 7 pass; `baseline.py
verify` OK.
**New problems:** one Play read of sprint speed held at 26 for 8 s is still owed.

### Round 18 - Baseline lock re-check after the pass 3 edits
**Roasted:** re-ran the baseline and guard tests after both source fixes. The four guarded items
(`turn`, `walkReverse`, `turnAlign.RigidityEnabled`, walk clip id) keep their pinned hashes;
walk 18, sprint 26, backpedal 180, strafes, FOV and the fixed formula tables are unchanged.
Only movement source (`MovePoseRunner.luau`, `MoveStride.luau`), movement tests/docs, the
progress feed/README count mirror and the board heading are touched; pickaxe files,
`RusticShapes.luau`, `SAVE-LOCK.md`, `BOARD-BOOFY.md`, parked chibis/mine files and Studio were
not touched.
**Fixed:** none.
**Verified:** TEST ONLY. `baseline.py verify` prints `BASELINE OK`; `test_backward_walk.py` 9
pass (1 skipped); `test_move_stride.py` 13 pass; `test_movement_pass2.py` 7 pass;
`test_movement_pass3.py` 10 pass.
**New problems:** none.

### Round 19 - Docs, [est] honesty, feed and count mirror
**Roasted:** `docs/MOVE-POSE.md` now records the camera-relative `HG_PoseDirection` source and
the projected cadence; the back diagonal 0.80 rows stay tagged `[est], midpoint`;
`docs/MOVEMENT-AUDIT-PASS2.md` and `docs/MOVEMENT-AUDIT-PASS1.md` are left intact; this new
`docs/MOVEMENT-AUDIT-PASS3.md` records all 20 TEST ONLY rounds. The progress feed and README
mirror need the new test count, and the source digest needs the pass 3 feed entry.
**Fixed:** added `docs/MOVEMENT-AUDIT-PASS3.md`, `scripts/test/test_movement_pass3.py`, the
`docs/MOVE-POSE.md` wording, and a pass 3 entry in `projects/hidden-gems/progress.json`.
**Verified:** TEST ONLY. `test_movement_pass2.py` 7 pass (its doc checks still hold);
`test_movement_pass3.py` 10 pass; the branch was rebased onto newer `origin/main`
(`2e3b6598`, 2057 tests) before push and shared docs kept both sides: the newer `BOARD-BUFFY.md`
headings stay, and the pass 2 follow-up and pass 3 progress feed/not_proven entries stay beside
the newer main entries. Count mirror synced with `maintain.py --write --ack-source --tests 2067`;
`python3 scripts/maintain.py --check --tests 2067` reports consistent feed, docs, source and
links.
**New problems:** back diagonal 0.80 `[est]` Play read still owed; no number invented.

### Round 20 - Close-out, full suite counts and open debt
**Roasted:** final whole-pass check. All 20 rounds are repo/code side and TEST ONLY; no Studio
Play frame was captured from this cloud chat. The pass 3 fixes are one small change per fix
round: round 02 (camera-relative `HG_PoseDirection` publish in `MovePoseRunner.turn`), round 05
(projected planted-lock test for back and back diagonals in `test_movement_pass3.py`), round 06
(published cadence uses the along-facing ground rate in `MoveStride`, test aligned in
`test_move_stride.py`), plus the pass 3 report and guards.
**Fixed:** the three items above plus docs/feed/count sync; locked baseline unchanged; sprint
lean conflict recorded only.
**Verified:** TEST ONLY. Full suite after the edits and the rebase onto `2e3b6598` (2057 tests
on main plus this pass's 10): `Ran 2067 tests` in the final run with `FAILED (failures=3,
skipped=233)`. All three failures are pre-existing on the rebased main before this pass:
`test_every_push_from_this_date_forward_posts_a_heading` lists six older commits with no board
heading (`fdef8fc`, `7c32b3a`, `5dae766`, `6011d78`, `ddb5eb3`, `4da2b2b`),
`test_respawn_mutes_the_false_banner_and_schedules_a_recheck` (`test_map_pass3_round20`) expects
the older `PickaxeClient` `notice.Visible` text while main has the newer `inBag` form, and
`test_the_boards_are_not_silent` reports `BOARD-BOOFY.md` silent (that file and pickaxe files are
off-limits for this pass and were not touched). `test_move_stride.py` 13 pass,
`test_movement_pass2.py` 7 pass, `test_movement_pass3.py` 10 pass, `test_move_pose.py` 31
pass, `test_move_pose_runner.py` 11 pass, `test_backward_walk.py` 9 pass (1 skipped),
`baseline.py verify` OK. No pass 2 or pass 1 report was overwritten. No Studio Play claim is
made.
**New problems:** open debt carried forward: (1) owner ruling on sprint lean 30-35 vs 18-20 vs
measured 15; (2) laptop Play re-measure of planted share (target 0.70), contact separation,
swing sole, projected cadence attribute, rotated-camera direction rows and sprint speed hold 26
for 8 s on the corrected gait; (3) back diagonal 0.80 kept row is `[est], midpoint` and needs
one real Play stride read; (4) direction-change mid-stride offset pop (round 13) needs a Play
look and decision; (5) lateral diagonal foot slide cannot be locked by the X-only hip writer;
(6) back-diagonal cadence and strafes keeping the stock clip still need Play confirmation;
(7) proof camera/nameplate Play frames remain owed from the laptop run.
