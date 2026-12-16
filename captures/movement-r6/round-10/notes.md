# Round 10 — sprint turns with direction and momentum (bank already in round 4)

## Fault
The sprint stayed straight-line while the clip turned into the run. The layer read the body's yaw
rate for the round-4 bank and for the head look, but nothing else: the chest twist, the stride
rows and the leg opening/cut kept the straight-line numbers, and the bank itself was a fixed
walk-sized lean (bank = walk 7 deg only, capped small) that did not grow with speed into a run
turn. A hard sprint corner gave a thin bank and a straight-running body: no chest lead, no outer
leg stepping out around the corner, no inner leg cutting under.

## Fix (MoveR6Layer.ROUND = 10, ROTATE.bank + TURN)
- `ROTATE.bank = { walk 7, sprint 15, ref 180, ease 0.12 }`: bank target = (7 walk .. 15 sprint)
  deg x turnAmt, where turnAmt = clamp(-yawRate / 180 deg/s, -1, 1), eased over 0.12 s. The
  bank is scaled by the momentum `scale` (turnIn = turnAmt * min(1, scale)).
- `TURN = { lead 8, reach 10, out 6, cut 8, turnLook 10 }`:
  - lead 8: chest twist target gets `-TURN.lead * turnIn` so the chest twists into the turn
    first, on top of the walk/sprint twist; `twistTarget = (twistFull * s - TURN.lead * turnIn) *
    min(1, scale) * twistKeep`.
  - reach 10 / out 6: outer leg (left in a right turn) gets extra reach and opens out around the
    turn: `ouL += scale * TURN.out * (0.35 + 0.65 * max(nL, 0)) * turnIn * wF`.
  - cut 8: inner leg cuts its back kick short and stays under the body:
    `exR += scale * TURN.cut * backR * turnIn * wF` (mirrored for left turns).
  - turnLook 10: round-8 head counter `headTwist = twist + TURN.turnLook * turnAmt` lets the head
    look into the corner while the chest is twisted.
- Unchanged straight line (quarter camera): walk lean 5.0, twist -6.85..4.69, split 1.70,
  hipFL -79.7..43.7, hipFR -87.7..44.3; run lean 15.0, twist -12.27..7.66, split 1.68,
  hipFL -102.5..39.2, hipFR -111.1..39.8; tool head x 1.84..2.30 in all rows.
- Probe/harness: turn passes start at x 3950 facing -X on the open plaza (`HG_MoveTpX` = 3950,
  `HG_MoveFaceYaw` = 90, client FACE sets root CFrame + runner.yaw + HG_Turn align to the same
  yaw), camera turncam/turncamL follows behind the body. Right turn: W 0.5 s, Shift 0.7 s,
  D 0.5 s, release D 0.5 s. Left turn: same with A.

## Measured angles (real Play, `r10-probe.txt`, `r10-angles.txt`, run rows)
Right turn (sprint, turncam): heading -93 -> +71 deg in 0.78..1.53 s (peak heading rate ~490
deg/s), path x 3918..3938 z 826..834. Run rows: roll -0.7..15.4 (peak frame 68), offSide
-0.7..15.0 (bank is really in the body), twist -20.4..8.1 (chest leads right: -19.8..-17.0
through the corner), offTwist -19.8..3.0, hipSL -20.2..1.8 (outer left leg opens out-left),
hipSR -14.0..5.3 (inner right leg cuts under), hipFL -100.8..47.9, hipFR -100.3..44.0, hTwist
-8.8..2.6 (head looks into the right turn), hRoll -2.1..0.3 (head stays level).
Left turn (sprint, turncamL): heading -86 -> +102 deg in 0.77..1.50 s (peak heading rate ~460
deg/s), path x 3918..3938 z 837..845. Run rows: roll -15.5..0.7 (peak frame 72), offSide
-15.0..0.7, twist -12.1..15.8 (chest leads left), offTwist -10.4..15.3, hipSR -1.9..20.6 (outer
right leg opens out-right), hipSL -0.3..14.2 (inner left leg cuts under), hipFL -103.0..42.1,
hipFR -107.3..49.2, hTwist -0.5..11.8 (head looks into the left turn), hRoll -0.4..2.0.
Straight quarter rows above are unchanged from round 9. Console errors: 0. Studio back in Edit,
Play stopped.

## Frames
- run-turn-right-banked-15deg-chest-leads-left-leg-out.jpg (frame 68: roll 15.4, offSide 14.9,
  hipSL -20.2, hipSR -10.7, twist -1.2, hTwist -8.3, speed 26.0; chest twist is -19.8..-17.0
  a few frames before and after)
- run-turn-left-banked-15deg-chest-leads-right-leg-out.jpg (frame 72: roll -15.5, offSide -15.0,
  hipSR 20.0, hipSL 5.9, twist -4.0, hTwist 11.3, speed 26.0)
- walk-forward-straight-unchanged-split-1.70.jpg (frame 47), walk-forward-straight-unchanged-passing.jpg
- run-forward-straight-unchanged-split-1.68.jpg (frame 141), run-forward-straight-unchanged-passing.jpg
- compare-turn-right-vs-owner-3.00s.jpg, compare-turn-left-vs-owner-3.25s.jpg
- probe r10-probe.txt, angles r10-angles.txt, console r10-console.txt, data r10-data.json
