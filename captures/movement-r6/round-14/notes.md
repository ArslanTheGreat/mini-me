# Round 14 — swing while moving: pickaxe stays in the fist, head up, same three contact angles

## Fault (round 13 Play, swing passes; baseline rounds 11-13 code)
Contact angles already matched standing still, but at swing end while moving the right arm whipped:
- Standing still: swing release was clean (the layer's idle loop just returned to the hang), so the
  fault only showed with the body moving.
- Walking (`.tmp_move/base12/b12-probe.txt`): the frame after the last swing ended showed shFR -31.14,
  outR -21.27, pHeadX 2.66, pHeadFwd 1.43, pHeadUp 78.22 (pickaxe thrown up and back over the
  shoulder), then 12.38/15.03/22.18 four rows later.
- Running: shFR -28.38, outR -13.90, pHeadX 2.88, pHeadUp 64.21, then -1.42/15.31/24.64.
- Cause: PickaxeSwing (+10) writes the right shoulder C0 at its own render step while a swing is
  active (HG_ComboPhase == "active"), and the stock tool-none pin holds the arm back at 89 deg on
  release. The layer's right-arm closed loop kept integrating against the swing pose (measured one
  frame late), so its delta drifted hard negative (about -120) and snapped back on release.

## Fix (MoveR6Layer.ROUND = 14, `RELEASE` table + swing gate on the right shoulder)
- `RELEASE = { blend = 0.16 }`.
- Each frame the layer reads `HG_ComboPhase` and `HG_SwingFrameNow`:
  - while a swing is active, the right-shoulder values are frozen (extra and yaw held; PickaxeSwing
    owns that joint), and the idle right-arm loop is frozen too;
  - only a swing that starts near frame 0 (`HG_SwingFrameNow < 6`) cancels a release blend. During
    a release, a tail "active" flap (the attribute reads active again on swing frame 19..20) does
    not hand the joint back to the swing and does not restart the blend;
  - on the first frame after a swing the layer records the measured swing end pose (pitch, yaw 0)
    and blends from it to the normal moving carry target (or idle hang) over 0.16 s, writing the
    pitch delta directly against TOOL.hold (rendered pitch = TOOL.hold + delta). With yaw on, the
    joint pitch is solved back from the wanted pitch (tan p * cos yaw) so the rendered pitch equals
    the carry target at the end of the blend and the closed loop takes over with no step.
- Left arm, hips, stride, lean, twist and head counter-motion are unchanged; PickaxeSwing keeps the
  last word on the right shoulder for every active swing frame (layer runs at Character +9).

## Measured angles (real Play, `r14-probe.txt`, `r14-angles.txt`)
Contact pose = pickaxe head in the torso frame at swing frame 7.0 (probe rows are 60 Hz samples of a
0.5-frame-per-step swing; where 7.0 was not sampled the two neighbours are interpolated):

| stage | mode | pHeadX | pHeadFwd | pHeadY | pHeadUp | gripGap |
|---|---|---|---|---|---|---|
| 1 | standing | 1.42 | 1.55* | 2.07* | 21.17* | 0.000 |
| 1 | walk 16-18 | 1.42 | 1.59 | 2.03 | 22.34 | 0.000 |
| 1 | run 26 | 1.42 | 1.59 | 2.03 | 22.63 | 0.000 |
| 2 | standing | 2.77* | 0.64* | 1.73* | 29.07* | 0.000 |
| 2 | walk | 2.82 | 0.64 | 1.65 | 31.30 | 0.000 |
| 2 | run | 2.82 | 0.64 | 1.66 | 31.02 | 0.000 |
| 3 | standing | -0.27 | 1.23 | 1.88 | 35.36 | 0.000 |
| 3 | walk | -0.27 | 1.22 | 1.89 | 35.13 | 0.000 |
| 3 | run | -0.27 | 1.23 | 1.88 | 35.36 | 0.000 |

`*` = interpolated (that run's samples were 6.9/7.4, 6.5/7.1); exact-sample rows agree within
0.3 deg and 0.05 studs between standing, walk and run. gripGap 0.000 on every row of all three
passes (pickaxe stays in the fist the whole swing and release).

Release (frame after the last swing ended, t = 0 at the last active row):
- Standing: shFR 1.8 -> -0.7 -> 0.13 steady, outR 0.24 -> -0.01 -> 0.08, pHeadX 1.70 -> 1.71,
  pHeadUp 42.6 -> 45.1 -> 44.2 (round-11 relaxed idle; max step 2.5 deg).
- Walk: shFR 32.6 -> 31.0 -> 31.1 -> 31.2 -> 31.0 -> 30.4 -> 29.6 -> 28.2 -> 26.3 -> 24.6 -> 22.7
  -> 21.6 -> 21.5 -> 21.3 -> 21.5 -> 22.1 -> 22.8 -> 23.6 -> ... (back in the 21.3..37.0 stride
  range), outR 20.3 -> -2.4 -> -1.7 -> 0.6 -> 3.3 -> 7.3 -> 10.7 -> 14.3 -> 17.3 -> 19.6 -> 20.8
  -> 21.1 -> 21.5 ... -> 25.0 (carry), pHeadX 2.02 -> 1.50 -> 1.51 -> 1.58 -> 1.65 -> 1.77 -> 1.86
  -> 1.96 -> 2.04 -> 2.11 -> 2.16 -> 2.18 steady, pHeadUp 3.3 -> 9.1 -> 9.1 -> 9.1 -> 9.2 -> 9.3
  -> 9.4 -> 9.5 -> 9.9 -> 10.4 -> 11.1 -> 11.7 -> 11.6 ... (carry 0.1..11.8). Max step after the
  last swing: shFR 3.4, pHeadX 0.9, pHeadUp 4.2 (before the swing, stride steps: shFR 7.1, pHeadUp
  7.3). Baseline whip was shFR -31.1, outR -21.3, pHeadX 2.66, pHeadUp 78.2.
- Run: shFR -12.5 -> -12.8 -> -12.0 -> -10.2 -> -7.4 -> -5.1 -> -2.0 -> 1.2 -> 4.7 -> 8.0 -> 11.5
  -> 13.7 -> 17.2 -> 20.9 -> 23.9 -> 26.7 -> 29.2 -> 29.8 -> 29.6 -> 28.3 -> 25.3 -> 22.3 -> 19.2
  ... (run stride 5.5..35.0), outR 0.0 -> 0.3 -> -0.1 -> 0.7 -> 3.0 -> 4.6 -> 8.7 -> 14.1 -> 20.5
  -> 26.9 -> 31.9 -> 32.6 -> 33.3 -> 33.7 -> 32.7 ... (run carry 24.1..33.6), pHeadX 1.70 -> 1.50
  -> 1.55 -> 1.67 -> 1.87 -> 2.02 -> 2.18 -> 2.26 -> 2.27 -> 2.21 -> 2.12 -> 2.07 -> 2.01 -> 1.95
  -> 1.90 -> 1.87 -> 1.85 -> 1.84 -> 1.86 -> ..., pHeadUp 42.5 -> 42.9 -> 42.0 -> 40.1 -> 37.0 ->
  34.0 -> 29.4 -> 23.9 -> 16.7 -> 10.1 -> 4.7 -> 2.5 -> 0.0 -> 2.3 -> 4.3 -> 5.7 -> 6.6 -> 6.8 ->
  6.0 ... (run carry 0.1..13.1). Max step after the last swing: shFR 3.5 (stride steps before the
  swing: shFR 6.6, pHeadUp 6.9), pHeadX 0.3, pHeadUp 7.2. Baseline whip was shFR -28.4, outR -13.9,
  pHeadX 2.88, pHeadUp 64.2.
- Carry before the swing: walk shFR 21.04..36.76, outR 21.06..24.97, pHeadX 1.93..2.18, pHeadUp
  0.12..11.83; run shFR 5.46..34.99, outR 24.11..33.64, pHeadX 1.84..2.30, pHeadUp 0.11..13.11.
- Console errors: 0. Studio back in Edit, Play stopped.

## Frames
- r14-swing-swingstage1-contact.jpg, r14-swing-swingstage2-contact.jpg,
  r14-swing-swingstage3-contact.jpg (standing: pickaxe upright in the right fist, out right)
- r14-swingWalk-swingstage1-contact.jpg (frame 58), ...stage2..., ...stage3... (walking: pickaxe
  upright in the fist, head up, clear of the chest, right arm carrying)
- r14-swingRun-swingstage1-contact.jpg (frame 75), ...stage2..., ...stage3... (running)
- probe r14-probe.txt, angles r14-angles.txt, console r14-console.txt, data r14-data.json,
  run log r14-run.log

## Contradictions / notes
- No owner swing clip frame for "swing while moving" beyond the walk/sprint sheets (owner clips
  for crouch and landing are still absent; see round 12/13 notes).
- HG_ComboPhase reads "active" again for the last swing frames (swing frame 19..20) after dropping
  to idle: the first release fix restarted the blend there (one extra frame at walk release). The
  gate now starts a release only when the swing frame is past 6 or the blend is already running.
- Standing contact pose differs by a few degrees from the round-10-code baseline (b12: stage 1 Up
  27.44, stage 3 Up 35.28) because the swing now starts from the round-11 relaxed idle (torso lean
  about 2.1 deg, arms hanging) instead of the stock 89 deg pin pose; walk, run and standing in this
  round use the same code and land at the same torso-frame pose.
