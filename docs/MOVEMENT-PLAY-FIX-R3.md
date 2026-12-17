# MOVEMENT-PLAY-FIX-R3 - Play proof R2 gait root cause, fix and tests (TEST ONLY)

Repo side only: **TEST ONLY**. No Studio Play was run in this chat, no game source outside
movement was changed, no save, no publish, no lock edit. The pickaxe contact pose and Shot 11
white bloom stay for the other chat; the pickaxe files were not touched.

## Input proof

- Play proof report: Local Part turn `1b5962ae-8387-4914-a3df-4f926f93c0cf`, proof commit
  `1d98f4fa`, tested commit `97a3d8bf`; BETA place `102583151469622`, Edit v755, 11 shots x 5
  frames, 0 console errors; data in `captures/movement-play-proof-r2/`.
- PASS: shots 01, 02, 08, 10 and the pickaxe hit check (PickaxeHit accepted at 7.7 studs, one
  click one hit at frame 7, `MineStr` 0 -> 1, Stage INTACT -> CRACKED, duplicate ignored).
- FAIL movement rows measured in Play: walk planted share 0.057 vs >= 0.70, no planted run,
  contact separation 4.16 vs 2.04, swing sole 2.48 vs 1.03; sprint planted 0.196, contact 4.18
  vs 2.51, sole 3.06 vs 1.167, slide 0.069 of step vs <= 0.02, first second sample 26.54 and an
  overshoot to 29 over about 0.2 s vs 25.5 / 0.45 s ease, HG_Sprint held 7.936 s; rotated camera
  contacts 4.10 / 3.89 / 4.17 / 3.41 vs 2.04 / 1.53 / 1.938 / 1.632; back contact 4.18 vs 1.53;
  back diagonal walk contact 3.41 vs 1.632, lateral slide 0.878 / 0.882 / 1.058 studs per stance
  run, Shift+S+A and Shift+S+D did not sprint (`HG_Sprint` 0, speed 18); stride pop observed
  one-frame foot offset jump 1.29 studs to back (separation jump 2.91) and 0.85 to backLeft
  against the recorded 0.255 / 0.204, phase circular delta 0.216 (to S) and 0.146 (to SA),
  legs splayed to about 4.1-4.2 studs and the body pose broke.

## Root causes

1. **Gait leg-swing overshoot and planted share.** Roblox `Animator` writes the stock walk/run
   clip's `Motor6D.Transform` after `PreAnimation` and before `PreSimulation`. `MoveStride` ran
   in `BindToRenderStep` at `Character + 12` and set `joint.Transform = CFrame.identity` there;
   the next Animator write replaced it before the joint solve, so the persistent hip `C0` pitch
   was composed with the clip's hip swing on top. Play read hip ranges of about +/-100 degrees
   and about twice the clip separation and sole, with planted share 0.057 / 0.196.
2. **Lateral slide and the 3.39 / 3.98 back-diagonal cadence.** The gait rotated the legs only
   about the body X axis (fore-aft pitch). A camera-facing back diagonal travels 0.7888 of its
   speed sideways, which that one axis left uncompensated: Play measured 0.878-1.058 studs of
   lateral stance drift per run. The old published cadence was the along-facing rate
   (3.39 walk / 3.98 sprint) for the same one-axis model.
3. **Stride pop.** `MoveStride.restore` reset `entry.phase = 0`; a brief quiet frame while the
   body turned through a direction change snapped the gait back to contact (phase circular delta
   0.216 / 0.146 cycles) on top of the doubled clip swing, giving the 1.29 / 0.85 stud one-frame
   jump and 2.91 separation jump.
4. **Sprint start overshoot and hold.** `PlayerMoves` set `BURST_SPEED = SPRINT_SPEED + 3` (29),
   contradicting FEEL-PASS ("start effect is lean and foot dust only, never a speed change")
   and causing the first 1 s sample 26.54 outside 25.5-26.5 and a late 26 hold of 7.936 s. The
   sprint ease itself (`MovePose.EASE.sprint = 0.45`) is unchanged.

## Fix

- `Shared/MovePose.luau`: added `AXIS_EASE = 0.30`, `MAX_SWING_ANGLE = 65.4`,
  `travelAxis(along, lateral)` (travel-line axis flipped into the forward hemisphere),
  `axisStep` (axis eased over 0.30 s), `lockDistance(along, magnitude)` (full ground distance
  along the travel line, negative on backward rows) and `legDirection(offset, lifted, axisRight,
  axisForward)` (hip pitch plus lift, capped so the swing sole stays inside 1.03 +/- 0.15).
  All locked tables are unchanged: `STRIDE` 4.08 / 5.02, `GAIT` reach 2.0 / stance 0.5 / lift
  55, `ANGLES` rows 1.00 / 0.95 / 0.85 / 0.80 / 0.75, `EASE.sprint` 0.45, `SPRINT_GEAR` 25.5,
  walk 18, sprint 26, `LEAN` walk 3 / sprint 8. The sprint lean conflict (repo 30-35, handoff
  18-20, rig Play read 8, earlier Play 31.6) is untouched and stays an owner call.
- `client/MoveStride.luau`: `pinHips` is connected to `RunService.PreSimulation` (with
  `RunService.Stepped` fallback) and pins `Left Hip` and `Right Hip` `Transform = CFrame.identity`
  only while the gait is active, after the Animator writes the clip Transform. The RenderStep C0
  writer still runs at `Character + 12`. The leg is rotated about its real R6 top anchor on the
  2D travel-line axis (`pivotApply` + `aimRotation`), with the hip anchor's along-travel
  component cancelled so the rendered contact separation on the travel line is the clip row
  value (back diagonal 1.632, not 1.632 plus the 1-stud stance width). The phase advances by
  `MovePose.lockDistance(signed, magnitude)`, the swing axis eases with `MovePose.axisStep`,
  `restore` keeps `entry.phase` (only a fresh capture starts at 0), and `HG_StrideCadence` is
  `(magnitude / step) / MovePose.cycleDistance(speed, direction)`: forward 4.41 / 5.18, forward
  diagonal 4.64 / 5.45, back 5.88 / 6.91, back diagonal **5.51 / 6.47** (the old 3.39 / 3.98
  along-facing rate was the one-axis bug; the old "wrong" 6.47 is now the correct sprint
  back-diagonal rate). The 2D travel-line phase is the Play-proven change: Play lateral slide
  0.878-1.058 studs and back-diagonal planted/contact failure showed the along-facing model is
  the bug, and this report records the cadence change. Pure strafes still keep the stock clip
  (along-share gate 0.5; the `RightVector` literal is replaced by a flat-look cross product).
- `client/PlayerMoves.luau`: `local BURST_SPEED = SPRINT_SPEED` (no 29 overshoot; the start
  beat is `MovePose.BEAT` lean and the `HG_SprintBurst` FOV kick over 0.25 s with
  `BURST_HOLD = 0.20` kept for the beat attribute). `SprintStamina.CONFIG.sprintSeconds = 8.0`
  is unchanged, so speed 26 holds the full 8 s (480 frames at 60 fps) from the first sprint
  frame, with no sample above 26.5.
- `client/MovePoseRunner.luau`, `Locomotion.luau`, `LocomotionSet.luau`, `StancePoseRunner.luau`
  and the locked baseline files were not edited; `python3 scripts/baseline.py verify` is OK.

## Tests that encode the Play values

- `scripts/test/_r6_gait.py` (helper): reads the real R6 hip `C0` / `C1` and the leg size from
  `StarterCharacter.rbxmx` and solves `Part1 = Part0 * C0 * Transform * C1^-1` for the sole
  point. It re-applies the MovePose gait formulas as written. The old planted test modelled only
  `body + leg * sin(hipFor(offset))` and claimed planted 1.000; it could never see the clip
  Transform or the stance width.
- `scripts/test/test_move_stride.py`: the planted test now measures the real joint solve and
  gets planted share 1.000, drift 0, lateral slide 0 and the clip separation on every driven
  row. It also fails two controls: the unpinned clip Transform on top of C0 (Play 0.057 / 0.196
  planted, 4.16 / 4.18 separation, 2.48 / 3.06 sole, slip 0.965) and the old one-axis pitch on
  a back diagonal (Play lateral slide 0.878 / 0.882 / 1.058 studs).
- `scripts/test/test_movement_play_fix.py` (new): encodes the Play proof R2 numbers from
  `captures/movement-play-proof-r2/proof.json` and checks planted >= 0.70, separation 2.04 walk,
  2.51 sprint, 1.53 back, 1.632 back diagonal (2.008 sprint), 1.938 forward diagonal, sole
  1.03 +/- 0.15 with forward sprint 1.167, lateral slide <= 0.02 studs (2% of a step), cadence
  5.51 / 6.47 back diagonal, stride pop row change 0.255 walk / 0.314 sprint / 0.204 backLeft
  with eased axis (largest 30 Hz axis step 0.19 rad vs 0.91 rad one-frame flip), sprint start
  no 29 overshoot, `EASE.sprint = 0.45` reaching 90% at 0.45 s with no overshoot, sprint 26 held
  for 8 s (480 frames at 60 fps), and the recorded R2 fix with `TEST ONLY`.
- Updated old assertions that recorded the pre-fix model: the pass 3 to 8 cadence tests now
  expect the travel-line rate `(magnitude / step) / MovePose.cycleDistance` and back-diagonal
  5.51 / 6.47 (old 3.39 / 3.98 removed), `test_movement_pass4` expects restore to keep the
  phase, and the burst assertions in `test_stamina.py`, `test_climb_crouch.py` and
  `test_movement_pass8.py` expect `local BURST_SPEED = SPRINT_SPEED` with no `+ 3`.

## Next Play pass must confirm

1. Walk shot 03: planted share >= 0.70, planted slide <= 2% of a step, contact separation
   1.90-2.18, swing sole 0.88-1.18, hip joint range within about +/-35 deg at contact (not
   +/-100), cadence 4.3-4.5, speed 17.5-18.5.
2. Sprint shot 04: planted >= 0.70, contact 2.35-2.67, sole 1.03 +/-0.15 (forward sprint
   1.167), cadence 5.0-5.3, first speed sample and every sample 25.5-26.5 across 8 s,
   `HG_Sprint` true for at least 8 s, FOV/lean ease 0.45 s with no 29 overshoot.
3. Rotated camera shot 05: contacts 2.04 / 1.53 / 1.938 / 1.632 within +/-0.15.
4. Back shot 06: contact 1.40-1.66, cadence 5.7-6.1, back speed 17.5-18.5, heading/row unchanged.
5. Back diagonal shot 07: contact 1.632 walk / 2.008 sprint +/-0.15, cadence read 5.51 / 6.47
   (pass 5.3-5.7 / 6.2-6.7), lateral stance drift <= 0.02 studs (not the Play 0.878-1.058),
   planted >= 0.70, legs no longer splayed; record whether Shift+S+A / Shift+S+D should sprint
   (see owner decision below).
6. Stride pop shot 09: forward-to-back one-frame offset jump at the recorded 0.255 walk / 0.314
   sprint and forward-to-backLeft 0.204, no 1.29 / 0.85 snap, phase continuous across the turn,
   body pose holds.
7. All shots: no console errors, no nameplate over body, no doubled hip Transform (hips read
   about +/-35 deg walk at contact, not +/-100).

## Owner decisions needed

- **Backward sprint conflict:** `PlayerMoves` still blocks sprint when the move is backward
  relative to the camera (`BACKWARD_DOT = -0.2`; FEEL-PASS "No backward sprint"; shot 06 requires
  no backward sprint), while shot 07 runbook asked for `Shift+S+A` / `Shift+S+D` sprint. Left
  unchanged in this task; the owner should decide whether backward diagonals may sprint, or
  shot 07 should record no backward sprint as PASS.
- **Sprint lean conflict (owner call, untouched):** repo truth 30-35, handoff 18-20, rig Play
  read 8, earlier Play 31.6.
- Pickaxe contact pose and Shot 11 bloom are out of scope here and belong to the other chat.
