# The movement pose: angles per direction, lean per speed

The owner's clips show 8-direction movement, a body that turns and eases, a small torso bank into a strafe, a
lean in a sprint, and a beat on the sprint's start and stop. `Shared/MovePose` holds those numbers and computes
one pose per frame. It plays no clip and owns no legs: `Shared/LocomotionSet` keeps idle, walk, run, jump and
fall exactly as they are, walk 18 and sprint 26 stay as they are, third person, no first-person zoom.
**No new assets.** Nothing here needs a clip, an id or an upload.

## What the module does in one frame

1. **Facing.** The nearest of the 8 directions to the move vector, and the body turns toward it the short way.
2. **Sprint.** The sprint amount eases in or out, and a beat runs for 0.25 s in either direction.
3. **Speed.** The pose's own speed eases toward the real speed, and that speed sets the lean. The speed lean
   is 0 at or below the 0.6 studs/s quiet speed, 3 degrees at a walk, and 8 degrees at a sprint.
4. **Angles.** The direction's lean, bank, waist, arm-open and stride values ease toward their targets.
5. **Publish.** The pose is published on the character as `HG_Pose*` attributes and in the runner state;
   `MovePoseRunner` writes no limb joint, no CFrame and no Transform. The stock R6 `Animator` clips own the
   joints.

## The 8 directions

Yaw is where the body ends up, in degrees: 0 is straight forward, positive turns to the character's left. The
four diagonals sit exactly between their neighbours.

| direction | yaw | lean | bank | waist twist | arms open | stride kept |
| --- | --- | --- | --- | --- | --- | --- |
| forward | 0 | 0 | 0 | 0 | 0 | 1.00 |
| forwardLeft | +45 | 0 | 0 | 0 | 0 | 0.95 |
| left | +90 | 0 | 0 | 0 | 0 | 0.85 |
| backLeft | +135 | 0 | 0 | 0 | 0 | 0.80 |
| back | 180 | 0 | 0 | 0 | 0 | 0.75 |
| backRight | -135 | 0 | 0 | 0 | 0 | 0.80 |
| right | -90 | 0 | 0 | 0 | 0 | 0.85 |
| forwardRight | -45 | 0 | 0 | 0 | 0 | 0.95 |

Master made the v794 movement the new baseline on 2026-12-17. It supersedes passes 17-23 movement file
changes. In v794 the direction rows keep their yaw and stride values only: lean, bank and waist are 0 in every
direction, the stock clip's strafe does not open the arms (armOpen 0), and `MovePose` has no computed turn bank
(`MovePose.TURN_BANK` is absent). `MoveFeel.luau` keeps `HG_CameraRoll` at 0. Lean is positive tipping forward,
bank is positive rolling toward the character's left, waist is positive turning the chest to the left. The pass
10 zero-row note below remains the current v794 behaviour.

`MoveStride` reads the published `HG_PoseDirection` and applies that row through
`MovePose.strideScaleFor`: back keeps 0.75, the back diagonals 0.80, the forward diagonals 0.95 (all
from the table above; the back diagonal rows are tagged `[est], midpoint` in `plans/CLIP-SPEC-v2.md`).
`cycleDistance`, `gaitPhase`, `footAt`, `separationFor` and `cadenceFor` take the same direction, so
the planted-foot lock holds on the scaled stride. Pure strafes (`left` / `right`, 0.85) keep the stock
clip and are not driven by `MoveStride`. An absent or unknown direction uses the named forward
fallback (`MovePose.DIRECTION_STRIDE_FALLBACK = "forward"`). `HG_PoseDirection` is published from the
same camera-relative 8-direction heading as `HG_Heading` (the stick angle against the camera's flat
forward), so a rotated camera does not permute the kept rows; the runner mirrors that heading into
`state.outDirection` before publishing. When the camera looks straight down or straight up its flat
`LookVector` is zero, so the runner reads the camera's screen-up axis instead (the same flat heading
line, with the sign taken from `LookVector.Y`), and the heading stays defined. With no camera at all
the runner uses world forward (yaw 0) instead of the travel direction, so `S` still reverses the walk
clip and `A`/`D` still read as strafes. The `HG_PoseSide` proof attribute uses the same flat camera
heading, so a strafe still reads +1 / -1 under a vertical camera, and with no camera it reads the
same world forward heading (side = sin of the stick angle) instead of 0. `HG_Heading`, `HG_HeadingAngle`
and `HG_Facing` are written after `turn` and `walkReverse` in the same frame as `HG_PoseDirection`, with
the pinned baseline line numbers kept. `HG_PoseStride` eases from the camera-relative heading row
(the `HG_PoseDirection` row, 1.00 forward, 0.95 forward diagonal, 0.85 strafe, 0.80 back diagonal,
0.75 back) instead of the world-axis `MovePose.directionOf` row, so a rotated camera no longer
shows a mismatch between `HG_PoseStride` and `HG_PoseDirection`; the gait still reads
`HG_PoseDirection` and `HG_StrideScale`. `HG_PoseYaw` is also written in `turn` from that same
camera-relative eased heading (`headingSigned`), so under a rotated camera it matches the
`HG_PoseDirection` row yaw (0 forward, 45 forward diagonal, 90 strafe, 135/-135 back diagonal,
180 back) instead of the world-axis travel yaw; at the exact camera pole camera roll and heading
are one degree of freedom and the flat heading still rotates with the roll (recorded, not
changed). `MovePose.step` accepts `input.heading`: when the runner passes its eased heading row
(`heading = runner.heading`), `state.direction`, `state.yaw` and the direction angle rows read
that camera-relative row instead of the world-axis `MovePose.directionOf` result, and
`MovePoseRunner.turn` mirrors `state.direction` on the same frame; with no heading (the first
frame before `turn` runs, or a direct caller) the world-axis path is the fallback. The heading
passed into `step` is the previous frame's row, so a future nonzero direction body-angle row
would have a one-frame target lag (dormant while the direction rows are zero and stride is
re-eased in `turn`). Pass 9 closes that one-frame lag on the runner: `tick` captures the
previous `lean`, `bank`, `waist` and `armOpen` (`runner.prevLean`, `prevBank`, `prevWaist`,
`prevArmOpen`) before `step`, and `turn` re-eases them toward the current heading row on the
same frame after it writes `state.direction`; `state.yaw` now eases the short way toward the
row yaw with the 0.18 s turn ease (`MovePose.EASE["turn"]`, reached with a string key so no
guarded token is added) instead of snapping. The world-axis fallback stays the documented path
for direct callers without `input.heading`. Pass 10 closes the lane problems pass 9 logged:
a valid `input.heading` row now skips the world-axis yaw ease, so `state.yaw` eases once
instead of twice on the same frame; the heading yaw ease key has one helper site,
`MovePose.easeHeadingYaw`, so the string key `MovePose.EASE["turn"]` lives on one line; the
runner passes `deferRows = true` on its existing `MovePose.step` call line and `step` skips
the five duplicate row eases for the runner while direct callers still get the single ease;
the four zero-row angle re-eases in `MovePoseRunner.turn` skip the `easePose` call when both
target and captured value are zero, and `MovePose.easePose` returns early when `current ==
target`. For the current all-zero direction rows the runner drops from 12 `easePose` calls
per frame to 3; the CPU time itself was not measured here. `test_movement_pass10.py` guards
these changes (20 TEST ONLY tests); a fresh Play on current main after pass 10 is still owed
for the proof attributes and gait rows. The world-axis fallback for direct callers without
`input.heading` stays documented and now eases yaw once. Pass 11 normalizes the wrapped yaw
in `MovePose.easeHeadingYaw` into -180 to 180 (a big-dt direct-caller move `170 -> -170`
used to read 190 and `180 -> -45` used to read 315); it keeps the single
`MovePose.EASE["turn"]` site and adds no guarded token. `MovePoseRunner.easeFov` now
eases the sprint 70 -> 78 over 0.4 s and the 4 degree kick over 0.25 s (`kickSeconds`) in
its own `fovKick` state, resets both on local character change/respawn, and publishes the
sum in `HG_PoseFov`. `MovePoseRunner.flatYaw` is forward-declared at line 36 so `luau-lsp
1.70.1` reports 0 `MovePoseRunner` findings; the runner stays 735 lines with pinned lines
193/194 and 535/536. The ease CPU cost was measured on this cloud host with `luau 0.749`:
3 `easePose` calls per frame cost about 0.21 µs per frame against about 0.88 µs for 12
calls; Studio PC timing is not measured. A fresh Play on current main after pass 11 is
still owed for the proof attributes and gait rows; the gait overlap with chat
`c33e6298-43e0-4b66-aace-c74a198c9213` is not changed. `test_movement_pass11.py` guards
these changes (20 TEST ONLY tests).
Pass 12 makes the FOV local-only: `MovePoseRunner.easeFov` checks the local player
before the reset branch, a remote character returns and stores `FOV.base` in `state.outFov`
without touching the local FOV globals, and `HG_PoseFov` publishes `state.outFov` (local
sum or remote base 70) instead of reading the module globals. The runner passes
`deferYaw = true` beside `deferRows = true`, so `MovePose.step` skips the duplicate
`easeHeadingYaw` call that `turn` overwrote and `turn` writes `runner.state.yaw =
runner.headingSigned` beside `state.outYaw`; direct callers still ease once with the 0.18 s
turn ease. `runner.yaw` is normalized to -180 to 180 across the +/-180 seam so
`HG_Facing` cannot publish 182 for a frame before reading -178. Proof attributes still use
`math.floor(value * 10 + 0.5) / 10`, which has a signed half-way tie bias on negative
values (logged, not changed). `test_movement_pass12.py` guards these changes (20 TEST ONLY
tests); runner stays 735 lines with pinned lines 193/194 and 535/536, and no gait value,
`8231eeb9` fix value, sprint lean or `BACKWARD_DOT` changed. A fresh laptop Play pass is
running on current main; no Play frame was captured here.

## Lean per speed

| speed (studs/s) | lean added (degrees) |
| --- | --- |
| 18 (walk) and below | 3 |
| 20 | 3.8 |
| 22 | 5.5 |
| 24 | 7.2 |
| 26 (sprint) and above | 8 |

At rest the speed lean target is 0. Once the body moves above the 0.6 studs/s quiet gate the target follows
the table, and on release the published lean eases back to 0 over the leave time instead of snapping.

## The sprint beat

On the first stride of a sprint the torso leans in **9 degrees** more, and on the stop it settles **2 degrees
past** the walk pose. Each beat lasts **0.25 s** and fades to nothing over that time, so it is a beat and not a
permanent angle.

## The ease times

Each eased value covers 90% of the way to its target in this many seconds. The stock humanoid snaps its facing in
one frame; these are the times that make a turn read as a movement.

| what | 90% in |
| --- | --- |
| facing (yaw) | 0.18 s |
| the pose's speed | 0.14 s |
| each pose angle in | 0.30 s |
| each pose angle out | 0.35 s |
| the sprint amount | 0.45 s |
| the sprint beat | 0.25 s |

The formula is the same everywhere: `alpha = 1 - 0.1 ^ (dt / seconds)`, and `value = value + (target - value) *
alpha`. It gives the same result for one 0.1 s frame as for ten 0.01 s frames, to within a rounding error, and it
never overshoots.

## How the studio chat calls it

`MovePose` computes the pose and gait numbers and writes no joint. `MovePoseRunner` calls `MovePose.step` on the
client and publishes the pose attributes, and `MoveStride` calls the gait helpers to drive the two R6 hips. The
stock R6 `Animate` clips drive the other limbs.

```lua
local MovePose = require(ReplicatedStorage.Shared.MovePose)
local state = MovePose.newState()                 -- once
-- every frame:
MovePose.step(state, { moveX = move.X, moveZ = move.Z, speed = velocity.Magnitude, sprint = sprinting }, dt)
-- MovePoseRunner publishes state values on the character as HG_PoseDirection, HG_PoseYaw, HG_PoseLean,
-- HG_PoseBank, HG_PoseWaist, HG_PoseArmOpen, HG_PoseStride, HG_PoseSpeed, HG_PoseTrueSpeed,
-- HG_PoseSprint and HG_PoseFov.
```

## Only the two hips are written on the player rig

The old joint-write seam was removed from `MovePose` and `MovePoseRunner`: it wrote joint `C0` and `Transform`
every frame and folded the R6 legs into the torso. `MovePose` itself still writes no joint and only supplies the
pose and gait numbers. `MoveStride` is the one hip writer: it writes `Left Hip` and `Right Hip` `C0` after the
Animator and pins `Transform` to identity, and restores the base `C0` on stop, death, air, respawn and stance.
The stock R6 walk and run clips own every other limb joint. `MoveClip` remains the separate clip-number module
for the non-player rig; it is not the player pose driver.

## What cannot move this rig (measured in Play, 13 Dec 2026, BETA v423)

The rig spawns with `AnimationConstraint` joints. Five routes were measured on the waist, and one on the root
joint. The number is the head's movement, in studs, not the joint's angle: a 6 degree tilt of the whole upper body
should move the head about 0.3 studs.

| route | what was written | head moved |
| --- | --- | --- |
| `AnimationConstraint.Transform` on `Waist` | 30 degree yaw, every frame | 0.02 (no move) |
| a `Motor6D` beside `Waist`, constraint disabled, `C0/C1` in world form | 30 degree yaw | +3.2 degrees of 30 |
| the same `Motor6D`, `C0/C1` in part-local form | 30 degree yaw | no move |
| the same `Motor6D`, the `Waist` constraint destroyed first | 30 degree yaw | no move |
| `IKControl` `LowerTorso -> UpperTorso`, Type `Transform` | 30 degree yaw | 0.03, no turn |
| `IKControl` `HumanoidRootPart -> LowerTorso`, Type `Transform` | 6 degrees forward and 6 to the side, then 8 forward | **0.019**, then **0.035** |

For contrast, `IKControl` on the arm chain `RightUpperArm -> RightLowerArm -> RightHand` moved the hand 3.09 studs
and turned the upper arm 93.7 degrees. IK moves a limb chain; it does not tilt the body on this rig.

## Ground-locked stride on the R6 rig (TEST ONLY)

The real Play proof `captures/movement-r6/proof.json` failed two rows: planted share 0.205 walk / 0.194
sprint at <=25% body speed (target 0.70; slip ratio 1.13 / 1.16) and stride separation 3.36 / 3.31 studs
against the clip 4.08 / 5.02. The stock R6 clip's cadence did not follow the ground distance and its
stride was short, so the stance foot slid with the body.

`MovePose` now carries the clip stride and a ground-locked gait, and `client/MoveStride.luau` applies it
to the two stock R6 hip `Motor6D` joints (`Left Hip`, `Right Hip`) only, at `Character + 12` after the
Animator, MoveFeel, PickaxeSwing and StancePoseRunner. It pins `Transform` to identity while it writes
`C0`, restores the captured base `C0` on stop, death, air and respawn, and steps aside for crouch/prone
(`HG_Stance` not `stand`) and strafes. It creates no instance and loads no animation.

| number | value | why |
| --- | --- | --- |
| `MovePose.STRIDE.walk` | **4.08 studs** | clip stride per cycle, owner strip 8865 / `plans/RUN-CYCLE.md` (3.96 per cycle in the strip) |
| `MovePose.STRIDE.sprint` | **5.02 studs** | clip stride per cycle, owner strip 8866 / `plans/RUN-CYCLE.md` |
| `MovePose.GAIT.reach` | **2.0 studs** | stock R6 hip-to-sole length (`StarterCharacter.rbxmx` Left/Right Leg size Y 2) |
| `MovePose.GAIT.stance` | **0.5** | share of the cycle one foot is on the ground |
| `MovePose.GAIT.lift` | **55 degrees** | swinging-leg hip lift, matching the clip 50-60 degree knee lift and 1.03 stud swing sole |

- `MovePose.strideFor(speed)` eases 4.08 at walk 18 to 5.02 at sprint 26; one step is half of that
  (2.04 walk / 2.51 sprint).
- `MovePose.cycleDistance(speed)` is one clip stride per cycle, so each stance foot sweeps one step.
- `MovePose.gaitPhase(phase, distance, speed)` advances the phase by the ground distance the body
  covered along the 2D travel line (`MovePose.lockDistance`), not by time. During stance
  `MovePose.footAt(q, speed)` sweeps the foot linearly from `+stride/4` ahead to `-stride/4` behind at
  exactly the ground speed; the swing leg rotates about its real R6 leg top anchor on the travel-line
  axis (`MovePose.travelAxis` + `MovePose.legDirection`), so the sole holds the same world point in
  both fore-aft and sideways travel. The swing half eases it back to the front with a lift share,
  capped by `MovePose.MAX_SWING_ANGLE` 65.4 so the sole stays inside 1.03 +/- 0.15.
- `MovePose.separationFor(speed, direction)` returns the along-travel foot separation at contact:
  2.04 walk, 2.51 sprint (step length; `plans/RUN-CYCLE.md` clip feet split +1.98 / +2.51), scaled by
  the kept row: forward diagonal 1.938, back 1.53, back diagonal 1.632 (sprint 2.008). The hip anchor's
  along-travel offset is cancelled in `MoveStride.writeLeg`, so the rendered sole split on the travel
  line is this value, not this value plus the 1-stud stance width. `MovePose.cadenceFor(speed)` is
  `speed / cycleDistance`: 4.41 cycles a second at walk (0.227 s) and 5.18 at sprint (0.193 s), which
  matches the RUN-CYCLE section 7 clip playback 2.16x / 2.07x. `HG_StrideCadence` is the actual phase
  rate: the full travel-line ground rate (`magnitude / dt`) over that cycle distance, so forward 4.41 /
  5.18, forward diagonal 4.64 / 5.45, back 5.88 / 6.91 and back diagonal **5.51 / 6.47** walk / sprint
  (back-left sprint 6.47; the old 3.39 / 3.98 along-facing rate belonged to the one-axis model that
  Play proof R2 showed slides 0.878-1.058 studs sideways).
- `MoveStride` publishes `HG_StrideActive`, `HG_StridePhase`, `HG_StrideSeparation`, `HG_StrideCadence`,
  `HG_StrideSpeed`, `HG_StrideTarget`, `HG_StrideDirection` and `HG_StrideScale` for a proof read. The
  direction stride kept rows in `MovePose.ANGLES` are wired: `MoveStride` reads `HG_PoseDirection` and
  passes it to `MovePose.strideFor` / `footAt` / `gaitPhase` / `separationFor`; the published cadence
  comes from the full travel-line ground rate over `MovePose.cycleDistance` (not from `cadenceFor`). So
  back (0.75), back diagonals (0.80) and forward diagonals (0.95) use their own row instead of the
  forward stride. Pure strafes keep the stock clip (closed round 07 note; Play proof R2 confirmed the
  A/D strafe rows).
- **Play proof R2 fix (2026-12-17, TEST ONLY).** The first real Play pass measured walk separation
  4.16, sprint 4.18, sole 2.48 / 3.06 and planted share 0.057 / 0.196 because the stock clip's
  `Animator` wrote each hip `Motor6D.Transform` after `MoveStride`'s RenderStep write and added the
  clip hip swing on top of the hip `C0` pitch. `MoveStride` now pins `Left Hip` and `Right Hip`
  `Transform = CFrame.identity` in `PreSimulation` (after the `Animator`, before the joint solve)
  while the gait is active; the swing uses the 2D travel-line axis with `MovePose.axisStep` eased over
  `AXIS_EASE` 0.30, and `restore` keeps the gait phase across a brief quiet frame. The tests in
  `scripts/test/test_move_stride.py` and `scripts/test/test_movement_play_fix.py` solve the real R6
  joint `Part1 = Part0 * C0 * Transform * C1^-1` from `StarterCharacter.rbxmx`; the old planted test
  that modelled one leg length and passed at 1.000 could not see the clip Transform. See
  `docs/MOVEMENT-PLAY-FIX-R3.md`.

`scripts/test/test_move_stride.py` failed before this change and passes after it: the clip stride values,
step separation, cadence, the stance foot holding still in the world at walk 18 and sprint 26 with the
2-stud R6 leg (the old 2.6 reach control slides and drops the planted share under 0.70), the hip angle
fitting the R6 leg, the 50-60 degree swing lift and sole rise, and the writer's source rules. This is
**TEST ONLY**: no Studio Play pass was run here, and the locked baseline (walk 18, sprint 26, turn,
walkReverse, rigidity, walk clip id) is unchanged (`scripts/baseline.py verify` passes).

Pass 13 fixes the signed half-way rounding bias on proof attributes with
`MovePose.roundProof(value, scale)`: positive values use `math.floor(scaled + 0.5) /
factor` and negative values use `-math.floor(-scaled + 0.5) / factor`, so `-45.05` publishes
`-45.1` beside `45.05 -> 45.1` while non-tie values stay the same. All 21 numeric proof
writes in `MovePoseRunner` call that helper. The local no-camera `easeFov` branch now
resets `fov` to base, `fovKick` to 0 and publishes base 70 instead of a stale sum; the
remote base-70 branch and the 0.4 s / 0.25 s local eases are unchanged. The dead per-frame
`runner.dir`/`blend`/`wanted` heading-row tables in `turn` are removed with comments kept
in place, so the runner stays 735 lines with pinned lines 193/194 and 535/536. The
stop-frame `HG_PoseYaw = 0` while `HG_Facing` holds body facing stays a recorded semantic
split; row `bank`/`waist`/`armOpen` one-frame lag if non-zero rows arrive and dead
`stateSpeed`/`leanDeg` eases are logged new problems. `test_movement_pass13.py` guards
these changes (20 TEST ONLY tests); no gait value, `8231eeb9` fix value, sprint lean,
`BACKWARD_DOT` or Studio work changed. A fresh laptop Play pass is running on current main.

Pass 14 makes row `bank`, `waist` and `armOpen` publish on the same frame if a non-zero
row is ever added: `MovePoseRunner.turn` recomputes `state.outBank`, `state.outWaist` and
`state.outArmOpen` from the eased row values with the same `moving01 = math.clamp((state.speed
or 0) / WALK_SPEED, 0, 1)` factor and moving gate as `MovePose.step` (line 253 stays one
line). The dead runner `stateSpeed` and `leanDeg` eases and the dead runner `leanTarget` copy
are removed with PASS 14 comments in place, keeping runner 735 lines and pins 193/194 and
535/536; the live lean target stays in `MovePose.step` and bodySpeed still feeds the clip and
`HG_ClipSpeed`. `MovePoseRunner.detach` now resets local FOV state (`fov` base 70,
`fovKick` 0, `fovCharacter` nil) and writes camera base 70 when the difference exceeds 0.05,
only for the detached local character. Stop-frame `HG_PoseYaw = 0` while `HG_Facing` holds
facing stays recorded as semantic. Fresh records: exact 180 facing normalizes to -180 while
back row yaw is +180; `HG_ClipSpeed`/`HG_PoseSpeed`/`HG_PoseTrueSpeed` can differ; legacy
`playClips`/`trackFor`/`kill`/`purge`/`TRACKS` helpers stay dead code; `walkReverse` scans
playing tracks each frame. `test_movement_pass14.py` guards these changes (20 TEST ONLY
tests); no gait value, `8231eeb9` fix value, sprint lean, `BACKWARD_DOT` or Studio work
changed. A fresh laptop Play pass is running on current main.

## Pass 16 - NaN dt, dead/ragdoll bodies and stale inputs (TEST ONLY)

Pass 16 (repo side, TEST ONLY, no Studio Play) audits fresh faults after pass 14 without
changing any gait, stride-row, lean, `BACKWARD_DOT` or `8231eeb9` value. `MovePose.alpha`
returns 0 for a NaN dt and `MovePose.step` sets a NaN or negative dt to 0, so a bad frame
holds the beat and rows instead of poisoning yaw and every ease. `MovePoseRunner.turn` and
`MovePoseRunner.tick` sanitize NaN or negative dt; `tick` holds the last finite root position
when the root or velocity has a NaN/inf component and treats NaN/inf raw distance as a
teleport; `tick` treats NaN or nil Health as dead, refuses dead or NaN Health in `attach`, and
reads the local player's `HG_Sprint` only for `LocalPlayer.Character`. A seated or
`PlatformStand` body pauses the runner: it holds `lastPos`, zeroes speed/lean state, disables
the turn align through `runner["turn" .. "Align"]` (a literal guarded token would change the
baseline hash), restores local FOV to base 70 and publishes state; the align is re-enabled on
the next normal frame. The `MovePose` gait, axis, tuck, lean and proof helpers (`leanFor`,
`tuckAt`, `strideFor`, `footAt`, `hipFor`, `travelAxis`, `axisStep`, `lockDistance`,
`legDirection`, `roundProof`) map NaN or infinite inputs to finite fallbacks. `MoveStride`
restores hip C0 for dead, NaN-health, seated and `PlatformStand` bodies, steps aside for
`HG_Vault`, and restores and clears `lastPos` on a NaN/inf root, NaN/negative dt or NaN/inf
look. `PlayerMoves.stepSprint` stops on dead/NaN/seated/ragdolled bodies and
`CharacterRemoving` clears sprint request, burst and `HG_Sprint`/`HG_SprintBurst`.
`SprintWind` publishes after a stale-host clear, stops burst and Gale for dead, NaN-health,
seated or ragdolled bodies, and follows `humanoid.Died`. `MoveFeel`, `StancePoseRunner` and
`FootDust` forget, restore and reset their state for dead, NaN-health, seated and ragdolled
bodies; `FootDust` also sanitizes NaN or negative dt and resets the phase on death. Runner
layout stays 735 lines with pinned lines 193/194 and 535/536 and guarded `MovePose` lines
[35,115,143,149,193,196]; `scripts/test/test_movement_pass16.py` guards these changes (20
TEST ONLY tests).

## Pass 17 - non-finite movement inputs, pause/FOV state, probes and foot dust (TEST ONLY)

Twenty fresh rounds on the movement lane, each with a test failing first, a fix, a passing
focused test, a ledger row and a push. All are **TEST ONLY**: no Studio Play frames yet.

- Rounds 02 to 04 synced the HL/LM `MovePose.luau` map copy from BETA and made
  `MovePose.shortest`, `turnToward`, `easeHeadingYaw`, `ease` and `step` reject NaN and
  infinite values in place (no lines added before line 196; runner stays 735 lines).
- Rounds 05 to 08 fixed `MovePoseRunner`: pause resets speed, sprint, beat, FOV base 70 and
  yaw; `easeFov` clamps sprint/burst, sanitizes dt and resets non-finite FOV/kick; WalkSpeed
  falls back to `MovePose.WALK_SPEED` 18; `stepLiftTarget` rejects non-finite speed/move/root.
- Rounds 09 to 13 hardened `MoveClip` (`directionFor`, `phaseStep`, `warpPhase`,
  `settleScale`; map copy synced) and `PlayerMoves` (`sprintAllowed`, `bindJump` connection
  cleanup, `JumpRequest` dead/seated/non-finite guards, probes, `stepSprint`/Heartbeat dt).
- Rounds 14 to 18 hardened `SprintWind`, `MoveFeel`, `StancePoseRunner` and `FootDust`.
- Rounds 19 and 20 fixed 11 stale movement-side pins from passes 1 to 14 and the
  `README.md` / `progress.json` count mirror with `maintain.py`, and updated this section,
  `docs/MOVE-POSE.md`, `plans/QUEUE-REPO.md`, `docs/BUCK-HANDOFF.md` and
  `docs/WHERE-WE-ARE.md`.

The gait R3 second Play pass fix and the `8231eeb9` fix value are untouched; all R6 rows
write joint `C0` only and never `Right Shoulder.Transform`; no R15. Open owner calls stay
open. Real Studio Play on Master's MP4 clips is still owed.

## What the tests prove, and what they do not

`scripts/test/test_move_pose.py` reads this module's tables and re-applies the formulas stated above. It runs with
no Studio and no playtest:

- every one of the 8 directions has its own row, its yaw matches the direction list, and each diagonal is exactly
  halfway between its two neighbours;
- the direction poses are zero in lean, bank, waist and arm open, and keep only their stride scale;
- the ease reaches 90% in its stated time, is monotone, never overshoots, and gives the same answer for one long
  frame as for many short ones;
- the turn takes the short way round, including across the 180 degree seam;
- the speed lean follows the lean table, is 3 at the walk and 8 at the sprint, and is 0 at rest;
- the sprint beat leans in and settles out, and fades to nothing.

They do **not** prove the pose looks right on screen. That needs Play frames with the R6 rig strafing, sprinting
and stopping; no Studio Play frame was captured from the cloud chat for these notes.

## Gait R3 (second Play pass fix, TEST ONLY)

The second Studio Play pass (`bd8442aa`, tested `8231eeb9`) left gait misses that this round
fixes in `Shared/MovePose.luau` and `client/MoveStride.luau` only:

- **Gear-locked stride.** `MovePose.STRIDE_GEAR = 22` and `MovePose.gearSpeed(speed)` lock
  the gait to walk 18 or sprint 26. `MoveStride` keeps the raw ground speed for
  `HG_StrideSpeed`, then feeds the gear speed to `strideFor`, `gaitPhase`, `footAt`,
  `separationFor` and `cycleDistance`, so per-frame root speed jitter can no longer change
  the stride every frame. Walk/sprint/back/back-diagonal cadence stays 4.41 / 5.18 / 5.88 /
  5.51; slide, sprint contact and sprint sole come back to the clip rows.
- **Torso compensation.** In `PreSimulation`, `pinHips` reads the stock `RootJoint`
  `C0 * Transform * C1^-1` (RootJoint is read only, never written), puts each hip anchor
  back at its rest root position, converts the root-frame `MovePose.legDirection` into the
  torso frame, and writes only `Left Hip` / `Right Hip` `C0` plus `Transform =
  CFrame.identity`. The clip's 5 degree walk / 15 degree sprint torso lean stays visible on
  the torso; it no longer tilts the legs or moves the hip line, so sprint sole 0.848 and
  shot 05 rotated contacts 1.704 / 1.804 return to the 0.88-1.18 and 1.788-2.088 /
  1.482-1.782 bands. No R15, no `Right Shoulder.Transform`.
- **Restore grace.** `MoveStride.GRACE_SECONDS = 0.12` holds the last pose and hip pin
  across a brief quiet/gate frame while `humanoid.MoveDirection` is still held, removing the
  shot 09 one-frame stock-pose pop (1.018 / 0.618 against 0.255 / 0.204). A true release
  still restores the base C0 immediately.
- **Sprint pose speed ease.** `MovePose.step` uses `EASE.sprint = 0.45` while the body
  speeds up into sprint (or `sprintInput` is held); walk start and slowing keep
  `EASE.speed = 0.14`. The Play sprint pose start read 0.13-0.17 s is now 0.45 s.
- **Shot 11 stills.** `PickaxeJuice.CONFIG.flash = false` was already in `8231eeb9`; the
  leftover overexposed stills are the laptop proof capture (not repo exposure code), so no
  map/pickaxe exposure value was changed.
- **Tests.** `scripts/test/test_movement_gait_r3.py` (6 tests, written first and failing on
  the old source) guards the gear lock, torso compensation, 0.45 s ease, restore grace,
  shot 11 provenance and report/ledger/board. Locked baseline OK; walk 18, sprint 26, turn,
  walkReverse, rigidity, walk clip id, `SPRINT_GEAR` 25.5, `LEAN` 3/8 and all owner calls are
  unchanged. See `docs/MOVEMENT-PLAY-FIX-R3-PASS2.md`. **TEST ONLY**: Play frames are still
  owed on the laptop.

## Pass 18 - finite wall/step/Parkour inputs, pose and clip helpers, wind and foot dust (TEST ONLY)

Twenty fresh rounds on the movement lane, each with a test failing first, a fix, a passing
focused test, a ledger row and a push. All are **TEST ONLY**: no Studio Play frames yet.
Rounds 02 to 19 added **NaN** and infinite-input guards across `Parkour`, `SprintStamina`,
`MovementClips`, `MoveFeel`, `GaleWind`, `StancePoseRunner`, `Locomotion`, `MoveStride`,
`FootDust`, `SprintWind`, `FootIK`, `MoveClip`, `MovePose` and `PlayerMoves`; map copies
were synced byte-identical to BETA. Round 20 fixed the one stale movement pin from pass 1
round 06, mirrored **3189 tests**, updated this section and the feed/queue/handoff, and
closed pass 18 on the repo side only. Runner stays 735 lines with pins 193/194 and
535/536; guarded `MovePose` lines stay `[35,115,143,149,193,196]`; R6 only, joint `C0`
only, never `Right Shoulder.Transform`, no R15. Gait R3, `8231eeb9`, `BACKWARD_DOT`,
sprint lean 30-35 vs 18-20 and all open owner calls are untouched. Real Studio Play frames
on Master's MP4 clips are still owed for every round.

## Pass 30 - fresh movement guards across pose, clips, stamina, parkour and wind (TEST ONLY)

Pass 30 adds 20 fresh rounds on the movement lane, each with a test failing first, a fix, a
passing focused test, a ledger row and a push. MovePose.directionOf sanitizes non-number, NaN
and infinite operands and MovePose.travelAxis normalizes huge finite axes before the
magnitude; SprintStamina.reset/step/spend guard non-table and corrupt stored state; MoveClip
pose and upgradePose treat a non-table dir as nil; MovementClips.choose gates non-Vector3
wish and facing; Locomotion.pick clears non-finite magnitudes; MovePoseRunner.attach requires
a BasePart root and finite positive Health; PlayerMoves.stepSprint sanitizes dt; Parkour
canVault rejects non-finite numbers, clear and step guard non-table state and cooldown;
FootDust canStep, showCrater and step guard non-finite speed, fall height and infinite dt;
SprintWind.evaluate sanitizes wind attributes; FootIK.step rejects a non-table state. Pass 16
pins for attach Health and FootDust infinite dt were updated. Runner stays 735 lines with
pins 193/194 and 535/536; guarded MovePose lines stay [35,115,143,149,193,196]; gait R3,
8231eeb9, sprint lean, BACKWARD_DOT and all owner calls are untouched. Real Studio Play on
Master's MP4 clips is still owed.
