# Movement cycle R6 — Round 5: momentum envelope (short first step, build, overshoot at full stride, gradual settle)

## Fault (found in round 4 Play)
- Everything snapped at the ends of a move: the first stride started at full amplitude the moment the body
  moved (round 4 WALK START: hipFL -65.2 with offHip -7.5 at 0.20 s; the stock clip jumps to full swing);
  on stop the hip and arm C0 extras were dropped in the same frame (offHip/offArm read 0.0 on the first
  idle row) and the right arm jumped from its swing straight back to the 89 deg tool hold; walk<->sprint
  numbers followed the raw speed in one step.

## Fix
- `MoveR6Layer.luau` round 5 (keeps rounds 1–4): a momentum envelope on top of the same C0 writes.
  - Power spring (underdamped, k 55, c 9.5) targets 1 while moving and 0 at rest. `scale = 0.40 + 0.60 *
    power` scales the clip's own swing and the add-on together through the hip and shoulder C0:
    first step 40% of full, builds over ~0.35 s, extends ~4% past full at full stride, settles at 1.
  - After a stop the leftover hip/arm extras, outward openings, twist and bank ease out over 0.22–0.30 s
    instead of snapping; the right arm drifts back up to the tool hold instead of jumping.
  - Walk<->sprint numbers blend over 0.16 s; the lean keeps its 0.25 s build and 0.30 s settle.
- R6 only, C0 only, no Transform writes, clip keeps playing, no WalkSpeed/camera/GUI changes.

## Measured in Play (real probe, `r5-probe.txt`, summary in `r5-angles.txt`)
- Walk steady (quarter): lean 5.0, roll 0.0, twist -6.84..4.69, hipFL -79.7..43.7, hipFR -87.7..44.3,
  shFL -40.3..61.2, shFR -66.1..30.3, outL -0.7..9.1, outR -5.6..0.4, split -1.43..1.65,
  offHip -9.0..4.4, offArm -5.9..11.1, offTwist -6.8..4.7, stride 1.00..1.00, speed 18.0.
- Run steady (quarter): lean 15.0, roll 0.0, twist -12.26..7.68, hipFL -102.5..39.1, hipFR -111.1..39.7,
  shFL -60.2..70.6, shFR -76.2..30.7, outL -1.6..11.3, outR -10.1..1.3, split -1.43..1.61,
  offHip -22.0..10.2, offArm -16.3..30.9, offTwist -11.9..7.4, stride 1.00..1.00, speed 26.0.
- Turn pass: run rows 111, roll -0.4..8.3, twist -12.4..7.7; peak bank frame roll 8.3 / offSide 8.0.
- Start (chase, first move frames, 60 Hz probe): stride scale 0.41 @0.00 s, 0.57 @0.10, 0.79 @0.20,
  0.94 @0.30, 1.01 @0.40, 1.04 @0.50 (overshoot), 1.03 @0.60, 1.00 steady. First step: hipFL peaks at
  -55.0 (0.21 s) against -80.3 steady; first forward stride 44.9 at 0.45 s; first arm swings reach
  +28.8 / -36.8 against +62.9 / -66.0 steady. So the first step is short and the limbs build into full
  stride.
- Stop (chase, released at 26 studs/s, 60 Hz probe from the first speed-drop frame): lean 14.6 -> 11.3
  (0.05 s) -> 8.7 -> 6.8 -> 5.2 (0.15 s) -> 3.1 (0.22 s) -> 1.9 (0.28 s) -> 1.1 (0.35 s) -> 0.5 (0.45 s)
  -> 0 at 0.78 s; right arm shFR -31.9 -> -4.5 -> 16.5 -> 32.7 -> 45.9 (0.15 s) -> 62.8 -> 73.0 (0.28 s)
  -> 79.2 (0.35 s) -> 83.1 (0.42 s) -> 86.3 (0.52 s) -> 88.3 (0.69 s) -> 89 (tool hold, ~1.0 s); stride
  scale 1.00 -> 0.97 -> 0.92 -> 0.86 -> 0.78 (0.15 s) -> 0.71 -> 0.53 (0.28 s) -> 0.44 (0.35 s) -> 0.40
  (0.42 s); hip extra offHip -7.4 -> -5.7 -> -4.5 -> -3.5 -> -2.6 (0.15 s) -> -1.6 -> -0.7 (0.32 s)
  -> -0.2 (0.55 s) -> 0. Nothing snaps; the limbs and torso settle over about 0.3–0.5 s.
  (The `STOP SETTLE` line in `r5-angles.txt` starts at `clip=idle`, which arrives ~0.15 s after the legs
  stop; by then the hip/arm decay has already run down, so the timeline above is read from the probe rows
  between the last `run` row and the idle rows.)
- Console errors in Play: 0.

## Side by side with the owner clips
- `compare-walk-vs-owner-3.25s.jpg` — owner walk 8865 3.25 s next to our round 5 walk full stride: 5 deg
  lean, chest twist, wide stride, both arms swinging. Closest walk match of the five rounds.
- `compare-run-vs-owner-3.00s.jpg` — owner sprint 8866 3.00 s (forward-leaning, turned body, wide arm
  swing, high back kick) next to our round 5 sprint full stride: 15 deg lean, chest twist, both arms
  swinging wide with the pickaxe following the right hand, back foot kicked above hip line. Still a
  straight-line sprint; the owner's clip shows a larger body turn into the run.

## What is still open after round 5 (for rounds 6–20)
- Strafe/backward headings use the same forward pose (stride numbers are forward-only; side/back rows
  are not tuned yet).
- The pickaxe in the right hand rises in front of the chest on the right arm's forward swing in sprint;
  the owner's clips have no tool, so tool-in-hand arm amplitude may want its own row.
- No head/neck counter-motion (head currently follows the chest twist); foot roll / toe angle is not
  written (R6 feet are fixed to the legs).
- Run start from stand (vs walk start) and walk<->sprint transitions mid-stride are blended, but not
  yet individually measured with a Play probe.

## Play frames (this round, `captures/movement-r6/round-05/`)
- `walk-fullstride-final-lean-5-twist-arms-chase.jpg`
- `walk-passing-final-lean-5-chase.jpg`
- `run-fullstride-final-lean-15-twist-arms-chase.jpg`
- `run-passing-final-lean-15-chase.jpg`
- `walk-fullstride-final-lean-5-twist-arms-quarter.jpg`
- `walk-passing-final-lean-5-quarter.jpg`
- `run-fullstride-final-lean-15-twist-arms-quarter.jpg`
- `run-passing-final-lean-15-quarter.jpg`
- `run-turning-right-banked-8deg-final-jog.jpg`
- `compare-walk-vs-owner-3.25s.jpg`, `compare-run-vs-owner-3.00s.jpg`
- evidence: `r5-angles.txt`, `r5-probe.txt`, `r5-console.txt`, `r5-data.json`
