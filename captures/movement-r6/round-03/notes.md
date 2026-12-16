# Movement cycle R6 — Round 3: chest twist, hip counter-rotation, bank into turns

## Fault (found in round 2 Play)
- Torso and hips did not rotate with the stride: twist 0.0 and roll 0.0 in walk and sprint, and nothing
  leaned or banked when the body turned. The chest, pelvis and legs moved as one rigid block; next to the
  owner's sprint frames (shoulders turned into the run, body tilted in a turn) it read flat.

## Fix
- `MoveR6Layer.luau` round 3 (keeps rounds 1–2):
  - Chest twist on `RootJoint.C0` (Y): walk 7.0 deg, sprint 13.0 deg at full stride, signed by the left
    leg's clip swing — chest turns left when the left leg leads (right shoulder forward, toward the
    leading arm's opposite side). Eased over 0.10 s.
  - Hips counter-rotate against the chest through the hip `C0` yaw: hip C0 yaw = -(1 + 0.5) * twist, so
    the pelvis yaws the other way by half the chest twist in world space.
  - Bank into a turn on the `RootJoint.C0` (Z): up to 8.0 deg, proportional to the measured yaw rate
    (full bank at 200 deg/s), smoothed over 0.12 s; sign banks the top toward the inside of the turn.
- R6 only, C0 only, no Transform writes, clip still plays.

## Measured in Play (real probe, `r3-probe.txt`, summary in `r3-angles.txt`)
- Walk (18 studs/s, quarter steady): lean 5.0, roll 0.0, twist -6.84..4.68, hipFL -79.7..43.8,
  hipFR -87.9..44.2, split -1.43..1.64, shFL -34.6..50.6, shFR 83.6..84.1, offTwist -6.8..4.7,
  offHip -9.0..4.4, offSide 0.0.
- Run (26 studs/s, quarter steady): lean 15.0, roll 0.0, twist -12.34..7.69, hipFL -102.5..39.2,
  hipFR -111.1..39.8, split -1.43..1.61, shFL -44.6..40.5, shFR 73.6..74.1, offTwist -11.9..7.4,
  offHip -22.0..10.3, offSide 0.0.
- Turn pass (W, Shift, then D held 0.5 s at 26 studs/s, camera following the body): run rows 111,
  roll -0.4..8.3, twist -12.3..7.7; peak bank frame: roll 8.3, offSide 8.0, twist 0.5, lean 15.1,
  speed 26.0.
- Note from the numbers: the chest twist is real and moves the hip joints with the single R6 torso block,
  so the centre split reads 1.64 (walk) / 1.56 (run) against 1.78 / 1.74 in round 2 while the hip swing
  angles stay wide (walk hipFL -79.7..43.8, run -102.5..39.2).
- Console errors in Play: 0.

## Side by side with the owner clips
- `compare-walk-vs-owner-3.25s.jpg` — owner walk 8865 3.25 s next to our round 3 walk full stride
  (chest twisted, legs wide, lean 5). Stance reads close; arms still not matching (round 4).
- `compare-run-vs-owner-3.00s.jpg` — owner sprint 8866 3.00 s (turned shoulders, big arm swing) next to
  our round 3 sprint full stride (twist + lean + high kick). Shoulder turn is in; arm swing is not.

## Still wrong after round 3 (next round)
- Arms: right arm still pinned up at 84 deg (walk) / 74 deg (run) holding the pickaxe (shFR 83.6..84.1 /
  73.6..74.1); left arm only the stock swing; no opposite-phase coordination.

## Play frames (this round, `captures/movement-r6/round-03/`)
- `walk-fullstride-twist-left-lean-5-chase.jpg`
- `walk-passing-twist-swap-lean-5-chase.jpg`
- `run-fullstride-twist-left-lean-15-chase.jpg`
- `run-passing-twist-swap-lean-15-chase.jpg`
- `walk-fullstride-twist-left-lean-5-quarter.jpg`
- `walk-passing-twist-right-lean-5-quarter.jpg`
- `run-fullstride-twist-left-lean-15-quarter.jpg`
- `run-passing-twist-right-lean-15-quarter.jpg`
- `run-turning-right-banked-8deg-jog.jpg`
- `compare-walk-vs-owner-3.25s.jpg`, `compare-run-vs-owner-3.00s.jpg`
- evidence: `r3-angles.txt`, `r3-probe.txt`, `r3-console.txt`, `r3-data.json`
