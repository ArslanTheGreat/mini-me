# Round 8 — head counter-motion (head stays level and looks ahead)

## Fault
The head rode the chest. The layer posed the neck only through the stock clip, so while the chest
twisted +-7 deg (walk) / +-13 deg (sprint) and the body leaned 5 / 15 deg, the head leaned with
the body (6.7 / 16.7 deg) and turned with the chest (twist -5.2..6.0 walk, -10.7..9.2 sprint).

## Fix (MoveR6Layer.ROUND = 8, HEAD table, Neck C0 counter)
`MoveR6Layer.HEAD = { lean 0.90, twist 1.00, bank 1.00 }`: shares of the body lean, chest twist
and bank the neck gives back (1 = fully level / looking ahead; lean 0.90 keeps a small forward
nod). Torso world = Rx(-lean) * Ry(twist) * Rz(-bank), so the neck turns by its inverse:
`counter = Rz(headBank) * Ry(-headTwist) * Rx(headLean)` on Neck C0 about the rest pivot
(`CFrame.new(pivot) * counter * CFrame.new(-pivot) * baseC0.neck`), nothing written when all
three terms are below 0.05 deg. Chest twist (round 7), hip carry and split stay as they were.

## Measured angles (real Play, `r8-probe.txt`, `r8-angles.txt`)
Walk (quarter): body lean 5.0, twist -6.85..4.69, split 1.70; head hLean 0.06..2.23 (was 6.7,
only the small nod left), hRoll -0.05..0.00 (level), hTwist 0.00..1.99 (was -5.2..6.0: looks
ahead while the chest twists). Tool head x 1.46..2.18 over all move rows.
Run (quarter): body lean 15.0, twist -12.27..7.69, split 1.68; head hLean 2.25..3.23 (was 16.7),
hRoll -0.05 (level), hTwist 1.04..1.99 (was -10.7..9.2). Tool head x 1.84..2.31.
Chase view: walk hLean 0.04..2.21 hTwist 0.00..1.99; run hLean 2.23..3.23 hTwist 1.04..1.99.
Console errors: 0. Studio back in Edit, Play stopped.

## Frames
- walk-fullstride-head-level-2deg-lookahead-quarter.jpg (frame 46: lean 5.0 twist 3.3 split 1.70)
- walk-fullstride-head-level-2deg-lookahead-chase.jpg (frame 74: twist 3.5 split 1.70)
- walk-passing-head-level-lookahead-quarter.jpg (frame 65), walk-passing-head-level-lookahead-chase.jpg
- run-fullstride-head-level-3deg-lookahead-quarter.jpg (frame 161: lean 15.0 twist 4.6 split 1.68)
- run-fullstride-head-level-3deg-lookahead-chase.jpg (frame 182: twist 4.2 split 1.69)
- run-passing-head-level-lookahead-quarter.jpg (frame 169), run-passing-head-level-lookahead-chase.jpg
- compare-walk-vs-owner-3.25s.jpg, compare-run-vs-owner-3.00s.jpg
- probe r8-probe.txt, angles r8-angles.txt, console r8-console.txt, data r8-data.json
