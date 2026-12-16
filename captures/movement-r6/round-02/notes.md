# Movement cycle R6 — Round 2: wider stride, higher back kick, walk row vs sprint row

## Fault (found in round 1 Play)
- Stride was still the stock arc at both speeds: walk hipFL -70.7..39.4, run hipFL -80.7..29.4, split
  1.66 / 1.53, foot lift 0.55 / 0.75; the sprint did not kick higher than the walk. Lean 5/15 was in.

## Fix
- `MoveR6Layer.luau` round 2 (kept round 1): reads the clip's own hip swing off the posed R6 leg parts
  (`Torso.CFrame:ToObjectSpace(Leg.CFrame)`, read only — never a Transform write; reading
  `joint.Transform` at Character+9 returned identity, so the first attempt added 0.0 and the posed parts
  are the read) and adds an extra swing through each hip `C0` about its own pivot:
  reach in front, higher kick behind, small outward opening, shaped by |swing|^1.2 so the passing pose
  stays near stock and the extension only grows toward full stride.
  Numbers: walk reach 6 / kick 9 / out 2 deg; sprint reach 14 / kick 22 / out 5 deg; blended by the
  measured speed between 18 and 26 studs/s.
- Hips are restored to base C0 at rest; R6 only; no Transform write; clip keeps playing.

## Measured in Play (real probe, `r2-probe.txt`, summary in `r2-angles.txt`)
- Walk (18 studs/s, quarter pass steady): lean 5.0, roll 0.0, twist 0.0, hipFL -79.8..43.8,
  hipFR -87.9..44.3, hipSL -1.49..-0.25 (left leg out), hipSR -0.27..3.13 (right leg out),
  shFL -34.6..50.5, shFR 83.6..84.1 (still pinned by the pickaxe hold), outL 1.0..8.2, outR 0.0,
  split -1.65..1.78, liftL max 0.69, liftR max 0.79, rootY 2.99..3.03, offHip -9.0..4.4.
- Run (26 studs/s, quarter pass steady): lean 15.0, roll 0.0, twist 0.0, hipFL -102.8..38.9,
  hipFR -110.9..39.8, hipSL -3.99..-0.68, hipSR 0.1..5.6, shFL -44.4..40.3, shFR 73.6..74.1,
  split -1.67..1.74, liftL max 1.12, liftR max 1.22, rootY 3.0..3.03, offHip -22.0..10.1.
- Against baseline (stock rig): back kick -65.7 -> -79.8 (walk) and -80.7 -> -102.8 (run); split 1.70 ->
  1.78 walk / 1.74 run; foot lift 0.47 -> 1.22 in the sprint. Walk and sprint now have separate stride
  rows instead of one clip at two rates.
- Chosen Play frames: walk full stride frame 47 (quarter) hipFL=43.8 hipFR=-87.8 split=1.79;
  run full stride frame 173 (quarter) hipFL=38.3 hipFR=-110.9 split=1.72 (back foot above hip line).
- Console errors in Play: 0.

## Side by side with the owner clips
- `compare-walk-vs-owner-3.25s.jpg` — owner walk 8865 at 3.25 s next to our round 2 walk full stride.
  Legs now reach the owner's wider stance; arms are still stock (right arm up with pickaxe).
- `compare-run-vs-owner-3.00s.jpg` — owner sprint 8866 at 3.00 s (big back kick, wide arm swing, body
  rotated into the run) next to our round 2 sprint full stride (high back kick, 15 deg lean). Body
  rotation and arm swing still missing.

## Still wrong after round 2 (next round)
- Torso and hips do not rotate with the stride: twist 0.0 and roll 0.0 in walk and run; nothing banks
  into a turn.
- Right arm still locked upright with the pickaxe (shFR 83.6..84.1 walk, 73.6..74.1 run).
- First step still snaps to full stride (hipFL -59.5 at 0.20 s after start; offHip -6.1 already at 0.20 s).

## Play frames (this round, `captures/movement-r6/round-02/`)
- `walk-fullstride-left-leg-lead-lean-5-kick-9-chase.jpg`
- `walk-passing-lean-5-kick-9-chase.jpg`
- `run-fullstride-left-leg-lead-lean-15-kick-22-chase.jpg`
- `run-passing-lean-15-kick-22-chase.jpg`
- `walk-fullstride-left-leg-lead-lean-5-kick-9-quarter.jpg`
- `walk-passing-lean-5-kick-9-quarter.jpg`
- `run-fullstride-left-leg-lead-lean-15-kick-22-quarter.jpg`
- `run-passing-lean-15-kick-22-quarter.jpg`
- `compare-walk-vs-owner-3.25s.jpg`, `compare-run-vs-owner-3.00s.jpg`
- evidence: `r2-angles.txt`, `r2-probe.txt`, `r2-console.txt`, `r2-data.json`
