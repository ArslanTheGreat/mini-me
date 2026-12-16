# Round 6 — pickaxe hold on the right arm (tool carry)

## Fault
Round 5 Play (sprint): the pickaxe head rose in front of the chest on the right arm's forward swing.
Measured on the round 5 layer (new probe columns, torso-space pickaxe): the right arm mirrored the
left arm's full swing with the grip's 45 degree forward lean. At sprint the right shoulder pitched to
+30..+89 deg and the fist stood at x 1.1 (on the chest edge, half-width 1.0) with the handle crossing
the torso's right-front corner. The clips carry no tool: ToolNoneAnim pins the right arm at ~89 deg
through the joint Transform; it is a hold, not a carry.

## Fix (MoveR6Layer.ROUND = 6, TOOL table)
Left arm and legs keep the round 2-5 clip motion. Only the right (tool) arm changes:
- `carry = { walk 36, sprint 36 }` — arm pitch that stands the pickaxe handle upright above the fist.
- `swing = { walk 8, sprint 12 }` — the tool arm still swings with the stride, opposite the left arm:
  `carry - scale * swing * clamp(clipArm / armPeak, -1, 1)`.
- `yaw = { walk 36, sprint 44 }` — shoulder turned out to the right so the arm and handle stay clear
  of the chest. A roll (Rz) tilts the handle inward (first try, measured head x 1.15, rejected); a yaw
  keeps the handle vertical and moves the whole carry to the right side.
- `hold = 89`, `drop = 0.18 s` — the carry lowers from the stock tool hold over 0.18 s (no snap on the
  first step); on stop the round 5 settle (0.30 s) lifts it back to the hold.
- C0 delta after the stock tool-none pose: `Ry(-yaw) * Rx(pitch - hold)` on Right Shoulder C0 only
  (no Transform writes). Closed-loop pitch feedback kept from round 4.
- New probe columns: `pHeadX pHeadFwd pHeadY pHeadUp pFistX pFistFwd` (torso space; pHeadUp = angle
  of the handle-head axis from straight up in degrees), plus `hLean hRoll hTwist` (used from round 8).

## Measured angles (real Play, `r6-probe.txt`, `r6-angles.txt`)
Walk (chase, steady):
- shFL -40.0..61.4 (unchanged), shFR 21.4..37.0 (was 30.3..-66.1 full mirror), outR 21.3..25.0,
  lean 4.5..4.8, twist -6.9..4.8, hipFL -79.4..43.9, hipFR -87.2..44.6, split 1.66.
- Pickaxe head in torso space: x 1.93..2.18 (chest half-width 1.0 -> at least 0.93 clear on the right),
  forward 0.42..0.77, height y 2.25..2.51, tilt from vertical 0.0..11.7 deg, fist x 1.95..1.98.
Run (sprint, steady):
- shFL -60.0..71.0, shFR 5.2..30.0, outR 24.7..33.6, lean 15.0, twist -12.2..7.7,
  hipFL -102.4..38.6, hipFR -111.0..40.0, split 1.61.
- Head x 1.84..2.30 (at least 0.84 clear on the right), forward 0.15..0.63, height y 2.22..2.58,
  tilt from vertical 0.3..13.2 deg, fist x 1.98..2.04.
All moving rows (walk + run, including transitions): min head x 1.46, min fist x 1.56, max tilt
34.8 deg (first frame of the lower while the carry comes down from the hold).
Start: shFR 75.4 (0.00 s) -> 42.5 (0.10) -> 29.4 (0.20) -> 29.2 (0.30) -> 33.5 (0.40) -> 37.0 (0.50);
fist x 1.59 -> 1.86 -> 1.95 -> 1.96; head x 1.46 -> 1.78 -> 2.01.
Stop: shFR 50.3 -> 67.1 -> 76.0 -> 81.2 -> 84.0 -> 86.0 over ~0.7 s, head tilts back to the hold.
Console errors: 0. Studio back in Edit, Play stopped.

## Frames
- walk-fullstride-tool-carry-right-arms-chase.jpg (hipFL 43.9 hipFR -87.2, frame 70)
- walk-passing-tool-carry-right-arms-chase.jpg (frame 65)
- walk-fullstride-tool-carry-right-arms-quarter.jpg (frame 46)
- walk-passing-tool-carry-right-arms-quarter.jpg (frame 74)
- run-fullstride-tool-carry-right-arms-chase.jpg (hipFL 38.6 hipFR -111.0, frame 179)
- run-passing-tool-carry-right-arms-chase.jpg (frame 165)
- run-fullstride-tool-carry-right-arms-quarter.jpg (frame 173)
- run-passing-tool-carry-right-arms-quarter.jpg (frame 159)
- compare-walk-vs-owner-3.25s.jpg, compare-run-vs-owner-3.00s.jpg (owner walk 8865 3.25 s, owner sprint 8866 3.00 s)
- probe r6-probe.txt, angles r6-angles.txt, console r6-console.txt, data r6-data.json
