# Round 9 — per-direction stride rows (strafe left, strafe right, backward)

## Fault
Strafe and backward walked with the forward stride rows. The layer never read the travel direction:
it always added the forward reach/kick/out from the clip's leg pitch along the body facing, with the
same 5 deg lean, +-7 deg twist, arm gain and tool swing. In a strafe the body faces the camera and
moves sideways, so the legs only pumped fore-aft on the forward numbers; a backward walk used the
same long stride, forward lean and full arm swing.

## Fix (MoveR6Layer.ROUND = 9, DIRECTIONS table)
Read `humanoid.MoveDirection` against the body's flat facing: `sideDot` (+ = to the body's right),
`back` when |angle| > 115 deg; eased over 0.15 s, shares wS / wB / wF. Forward keeps rounds 2/5.
- strafe (per side, sign = travel side): `lead 26` deg lead leg opens into the travel side on its
  half of the stride; `cross 12` deg trail leg crosses toward the travel side on the other half;
  `clipScale 0.55` holds the clip's own fore-aft swing to 55% so the steps go sideways;
  `foreKeep 0.25` of the forward reach/kick kept; `out 2`; torso `roll 5` deg into the travel side
  (head counter keeps the head level); `leanKeep 0.45`, `twistKeep 0.55`, `armKeep 0.60`.
- backward: own smaller stride `reach 3 / kick 6 / out 4` (walk row; sprint row 5/9/6), `clipScale
  0.75` shortens the reversed clip swing, torso `lean -2` (sits back), `twistKeep 0.45`,
  `armKeep 0.45`.
- Direction share also scales the tool-arm swing, the hip opening and the lean target.
- Probe/harness: strafe passes run down the clear +X lane (camera looks +Z for A, -Z for D), camera
  behind the body so the sideways leg spread reads; back pass holds S with the quarter camera.

## Measured angles (real Play, `r9-probe.txt`, `r9-angles.txt`, steady)
Forward (quarter, unchanged): walk lean 4.5..4.8, twist -6.8..4.7, hipFL -79.5..43.1,
hipFR -87.3..44.7, shFL -39.8..61.7, split 1.70; run lean 15.0, twist -12.3..7.7,
hipFL -102.5..39.2, hipFR -111.1..40.0, shFL -60.3..70.7, split 1.68; tool head x 1.84..2.30.
Strafe left (lead = left): lean 1.7..2.7 (cut from 4.7), roll -5.0..-4.1 (into travel left),
twist -3.8..2.8 (cut from +-7), hipFL -42.2..24.8, hipFR -44.8..24.1 (fore-aft cut),
hipSL -10.0..5.95 (left leg opens out-left), hipSR -4.35..8.61, shFL -23.4..39.1 (cut from
-39.8..61.7), split 0.92 max (was 1.70), head lean 1.94 / roll -0.05 / twist 1.0..2.0, head x 1.96..2.12.
Strafe right (lead = right): lean 1.7..2.3, roll 4.7..5.0 (into travel right), twist -3.8..2.6,
hipFL -40.7..23.7, hipFR -44.6..24.6, hipSR -3.4..8.4 (right leg opens out-right), hipSL -7.0..1.9,
shFL -23.9..39.2, split 0.97 max, tool head x 1.96..2.11.
Backward: lean -2.0..-1.8 (sits back, no forward lean), twist -3.1..2.2 (cut from +-7),
hipFL -52.3..37.4, hipFR -59.3..37.6 (shorter steps vs forward -79.5..44.7), split 1.38 max
(vs 1.70 forward), lift max 0.44 (vs 0.79), shFL -15.0..32.8, shFR 33.3..40.7, tool head x 1.97..2.09.
Console errors: 0. Studio back in Edit, Play stopped.

## Frames
- strafeL-walk-lead-leg-out.jpg (frame 71: hipFL 21.8 hipFR -38.5 hipSL -10.0 roll -5.0 lean 1.8)
- strafeR-walk-lead-leg-out.jpg (frame 57: hipFL -39.2 hipFR 18.3 hipSR 8.4 roll 5.0 lean 1.8)
- back-walk-stride.jpg (frame 46: hipFL 37.4 hipFR -59.3 lean -1.9 split 1.38 twist 1.8)
- strafeL-walk-fullstride.jpg, strafeR-walk-fullstride.jpg (old pick, kept as extra)
- quarter-walk-fullstride.jpg (forward walk, split 1.70, frame 48), quarter-walk-pass.jpg
- quarter-run-fullstride.jpg (sprint, split 1.68, frame 166), quarter-run-pass.jpg
- probe r9-probe.txt, angles r9-angles.txt, console r9-console.txt, data r9-data.json
