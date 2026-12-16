# Round 7 — hips carry the chest twist (centre split back to 1.70)

## Fault
The chest twist (round 3, RootJoint yaw about the body centre) turned the single R6 torso block, so
the two hip sockets at (+-1, -1, 0) swung fore and aft with it by -+sin(twist) each (0.12 studs at
walk twist, 0.14 at sprint) and the legs left the travel line. Measured split in round 6 Play:
walk 1.64..1.65, sprint 1.57..1.61, against the 1.70 stock baseline and the 1.78/1.74 round 2
stride reading. The twist itself was right (torso yaw -6.9..4.8 walk, -12.2..7.7 sprint).

## Fix (MoveR6Layer.ROUND = 7, ROTATE.carry)
Chest twist kept at round 3 strength; pelvis counter-rotation kept (0.5). The hips now carry the
twist: each hip C0 is written with `pivotShifted(base, shift, rx, hipYaw, +-out)`, where the socket
shift is `shift = Ry(-carry * twist) * J - J` with `J = baseC0.Position` (+-1, -1, 0). That moves
the hip socket back toward its un-twisted spot by `carry` of the twist's fore-aft shift, so the legs
swing on the travel line while the torso block still twists.
- `carry = { walk 0.50, sprint 0.85 }` (tuned from a first pass at 0.40/0.70 that gave 1.68/1.66).
- No change to twist, pelvis, bank, stride, arms or tool hold.

## Measured angles (real Play, `r7-probe.txt`, `r7-angles.txt`)
Walk (chase, steady):
- split -1.51..1.69 (max 1.69; round 6 was 1.64..1.65; baseline 1.70), twist -6.87..4.73 (kept),
  hipFL -79.4..43.3, hipFR -87.3..44.3, offHip -9.1..4.3, lean 4.5..4.8,
  shFL -39.8..61.3, shFR 21.3..36.9, pickaxe head x 1.93..2.18 (round 6 hold kept).
Run (sprint, steady):
- split -1.60..1.68 (max 1.68; round 6 was 1.57..1.61; round 2 1.74), twist -12.30..7.66 (kept),
  hipFL -102.5..38.7, hipFR -110.9..39.9, offHip -22.0..10.1, lean 15.0,
  shFL -60.0..71.2, shFR 5.1..30.0, pickaxe head x 1.84..2.31.
Full-stride frames: walk split 1.70 (quarter, frame 46, twist 3.5), 1.69 (chase, frame 68);
run split 1.69 (quarter, frame 162, twist 4.0), 1.67 (chase, frame 145).
Console errors: 0. Studio back in Edit, Play stopped.

## Frames
- walk-fullstride-split-1.70-twist-kept-quarter.jpg (frame 46: hipFL 43.8 hipFR -88.2 twist 3.5)
- walk-fullstride-split-1.69-twist-kept-chase.jpg (frame 68)
- walk-passing-twist-kept-quarter.jpg (frame 58), walk-passing-twist-kept-chase.jpg (frame 71)
- run-fullstride-split-1.69-twist-kept-quarter.jpg (frame 162: hipFL 38.9 hipFR -110.2 twist 4.0)
- run-fullstride-split-1.67-twist-kept-chase.jpg (frame 145)
- run-passing-twist-kept-quarter.jpg (frame 138), run-passing-twist-kept-chase.jpg (frame 158)
- compare-walk-vs-owner-3.25s.jpg, compare-run-vs-owner-3.00s.jpg
- probe r7-probe.txt, angles r7-angles.txt, console r7-console.txt, data r7-data.json
