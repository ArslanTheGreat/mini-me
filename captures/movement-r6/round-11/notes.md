# Round 11 — relaxed idle with arms down, settled weight and a small breath

## Fault (round 10 Play, idle pass)
At rest the layer only restored its own joints. The idle stayed the stock running-ready pose:
- the stock tool-none pin held the right arm up at 88.6..89.1 deg with the pickaxe leaning in front
  of the chest (pHeadX 1.50, pHeadUp 43.6..44.1),
- the stock idle clip swung the left arm +-32 deg (shFL -28.8..35.8),
- hips and knees stayed straight (hipFL -2.1..0, hipFR 0..4.0, torsoY 3.000, lean 0.00) and the
  body was dead still: no settle, no sway.

## Fix (MoveR6Layer.ROUND = 11, `IDLE` table + relax/breath weight)
- `IDLE = { settle 0.45, wake 0.16, armEase 0.20, drop 0.045, hip 3.5, lean 1.5,
  arms { leftPitch 3.0, rightPitch 2.0, out 4.0, yaw 6.0 },
  breath { period 3.2, lean 0.9, hip 0.9, bob 0.020, arm 1.3 } }`.
- `relax` weight: 0 while moving, eases to 1 at rest on the ground (0.45 s), eases back to 0 on
  the first step or in the air (0.16 s). The breath clock runs only while relaxed; breath =
  sin(2*pi*t/3.2 s) sways lean +-0.9, hips +-0.9, torso height +-0.020 studs and both arm pitches
  +-1.3 deg around the IDLE values.
- Both arms hang: closed-loop shoulder C0 holds the measured arm pitch at the hanging target.
  The left shoulder C0 cancels the stock idle clip swing; the right shoulder C0 delta
  (Ry(-yaw) * Rx(pitch - hold)) cancels the tool-none pin. The held pitch starts from the
  measured arm on the first rest frame (no snap from the carry) and eases to the hang over 0.20 s.
  out / yaw ease to the small relaxed opening (left 4.0 out, right 6.0 yaw).
- Weight settled: RootJoint C0 gets a 0.045 stud drop (plus the breath bob) and a 1.5 deg forward
  lean; both hips add a 3.5 deg soft-knee bend; the neck counter uses the total lean so the head
  stays level.
- Handoff: on the first step the walk arm swing and the carry pitch blend from the idle hang to
  the walk/carry values through `relax` (0.16 s); `toolDrop` is tied to 1 - relax while relaxing
  so the carry does not lift through the 89 deg stock pin. In the air the arm extras ease back to
  rest (0.30 s) so the stock jump clip shows through.

## Measured angles (real Play, `r11-probe.txt`, `r11-angles.txt`, idle steady rows)
- Right arm: shFR 0.05..0.96 (was 88.6..89.1), outR 0.07..0.35; left arm shFL -0.41..3.00 (was
  -28.8..35.8), outL 3.24..4.34. Both arms hang; gripGap 0.00.
- Settle/breath: torsoY 2.95..3.05 (rootY 3.02..3.11, root R0 drop 0.045 +- 0.020 under the root),
  lean 0.60..2.40 (sway amplitude 1.80 deg), hipFL -0.05..2.00 / hipFR 2.00..6.01 (soft knees on
  top of the clip's tiny leg drift), torsoY sway 0.083..0.097 studs, shFR sway 0.91, shFL sway
  3.0..3.4 deg.
- Pickaxe at rest: pHeadX 1.71, pHeadFwd 1.95..1.99, pHeadY 1.27..1.36, pHeadUp 41.7..44.3
  (held low at the right side, head up beside the shoulder, clear of the hip; was in front of
  the chest at x 1.50).
- Walk handoff (`walk` view, W 1.5 s then stop): before start shFR 0.84; first step frames shFR
  12.4 -> 19.5 -> 23.9 -> 25.1 -> 25.6 -> 27.0 -> 28.2 -> carry 21.5..37.5, outR 1.8 -> 5.1 ->
  10.1 -> 13.9 -> 16.7 -> 19.7 -> 21.6 (0.22 s), pHeadUp 42 -> 30 -> 22 -> 16 -> 13 -> 11.7 ->
  10.1 -> 7.8 (smooth lift, no one-frame snap). Walking carry steady: shFR 8.3..37.1, outR
  0.2..24.9, pHeadX 1.68..2.18, gripGap 0.00. After the stop: shFR 0.12..0.37, shFL 1.06..1.35,
  outL 4.15..4.34, pHeadX 1.71, pHeadUp 43.1..44.1 (back to relaxed idle).
- Console errors: 0. Studio back in Edit, Play stopped.

## Frames
- idle-arms-down.jpg (quarter camera, frame 76: shFL 1.56, shFR 0.49, outL 4.18, pHeadX 1.71,
  pHeadY 1.30, pHeadUp 43.4, torsoY 2.99, lean 1.13)
- idle-breath-peak.jpg (frame 45: lean 2.40, torsoY 2.96, shFL 1.87, shFR 0.82, pHeadUp 41.8)
- idlefront-arms-down.jpg / idlefront-breath-peak.jpg (front camera: both hanging arms and the
  lowered pickaxe in one frame)
- walk-carry.jpg (frame 40: shFR 22.4, outR 21.1, pHeadX 2.17, pHeadUp 11.2, speed 18.0)
- walk-stopped-idle.jpg (frame 84: shFR 0.24, shFL 1.09, outL 3.81, pHeadX 1.69, pHeadUp 44.1,
  speed 0.00)
- probe r11-probe.txt, angles r11-angles.txt, console r11-console.txt, data r11-data.json,
  run log r11-run.log

## Contradictions / notes
- No owner idle clip or idle frame exists on disk or in Studio (the only owner sheets are walk
  and sprint), so the relaxed idle is compared with the brief's description only.
