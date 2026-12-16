# Movement cycle R6 — Round 1: forward lean, builds in 0.25 s, settles on stop

Baseline proven first (same build, before any movement code): `captures/movement-r6/baseline/`
`baseline-walk-stock-r6-fullstride-chase.jpg` / `baseline-run-stock-r6-fullstride-chase.jpg` are the real Play frames of the
untouched stock R6 rig (stock `Animate` LocalScript, WalkAnim 180426354; `MoveFeel` arms gain set to 0 for
the baseline probe only). Baseline angles, measured in Play: walk lean 0.0, roll 0.0, twist 0.0, hipFL
-65.7..44.1, hipFR -73.6..45.1, shFL -29.4..55.5, shFR 88.6..89.1 (right arm locked up by ToolNoneAnim),
split 1.7; run (26 studs/s) the same numbers (lean 0.0, hipFL -65.7..44.3) — the run was the walk clip
at a faster rate with a bolt-upright torso.

## Fault (worst one first)
- Torso stays bolt upright in walk and run: lean 0.0 deg at both speeds, roll 0, twist 0. The sprint
  (26 studs/s) is the walk clip at a faster rate, so the body shows no speed and no forward drive.

## Fix
- New client module `projects/hidden-gems-beta/src/client/MoveR6Layer.luau`, started from
  `BetaClientLink.luau` with the same start guard as `StancePoseRunner`. Runs at
  `Enum.RenderPriority.Character.Value + 9` (after MoveFeel +1, before PickaxeSwing +10 and
  StancePoseRunner +11). R6 only; writes only `C0` (never `Transform`) on joints captured at rest;
  plays/stops no clip and touches no WalkSpeed/camera/GUI; skipped while stance is not stand.
- Round 1 writes `RootJoint.C0` only: base C0 rotated about its own pivot by `-lean` on X.
  Target lean follows the measured ground speed: 5.0 deg at walk (18), 15.0 deg at sprint (26), 0 at rest.
  Ease in 0.25 s (90% in 0.25 s), ease out 0.30 s to settle when the stick is released; restores base C0 at rest.

## Measured in Play (real probe, `r1-probe.txt`, summary in `r1-angles.txt`)
- Walk (18 studs/s): lean 5.0 steady (quarter pass min 5.0 max 5.0; chase pass includes the start ramp, mean
  4.64), roll 0.0, twist 0.0, hipFL -70.7..39.4, hipFR -78.8..40.1, shFL -34.5..50.6, shFR 83.6..84.1,
  outL 1.0..8.2, outR 0.0, split -1.5..1.66, rootY 2.99..3.03, speed 18.0.
- Run (26 studs/s): lean 15.0 steady, roll 0.0, twist 0.0, hipFL -80.7..29.4, hipFR -88.8..30.1,
  shFL -44.6..40.6, shFR 73.6..74.1, split -1.4..1.53, rootY 2.99..3.03, speed 26.0.
  (Hip angles read in world pitch; the 15 deg body lean is added on top of the clip's own swing.)
- Start (chase, first move frames): lean 0.6 @0.00 s, 3.2 @0.10 s, 4.1 @0.20 s, 4.4 @0.30 s, 4.7 @0.40 s,
  5.0 steady — the lean builds over about a quarter second.
- Stop (chase, sprint released at 15.0 deg): 13.7 -> 12.1 -> 10.5 -> 9.4 -> 8.2 -> 7.3 -> 6.4 -> 5.7 -> 4.9
  over 0.13 s, 2.0 by 0.26 s, 0.3 by 0.52 s — the lean settles gradually instead of snapping to 0.
- Console errors in Play: 0.
- First-layer bug found and fixed during this round (kept for the record): the state guard compared
  `joint.Parent` with the character (joints are children of Torso), so the base C0 was recaptured every
  frame and the lean accumulated to a tumble. Guard is now `state.character ~= character or not
  state.joints.root:IsDescendantOf(character)`; the clip above is from the fixed run.

## Side by side with the owner clips
- `compare-walk-vs-owner-3.25s.jpg` — owner walk 8865 at 3.25 s (left leg forward stride) next to our
  round 1 walk full stride (left leg forward, 5 deg lean). Stride and arm swing are still the stock clip;
  the lean is in, the arms are not (right arm still held up by ToolNoneAnim at 84 deg with the pickaxe).
- `compare-run-vs-owner-3.00s.jpg` — owner sprint 8866 at 3.00 s (forward lean, wide arm swing, turned
  body) next to our round 1 sprint (15 deg lean). Lean reads now; wide stride, arm swing and torso
  rotation are still missing.

## Still wrong after round 1 (next round)
- Limbs: stride width/kick is still the stock arc and the run does not kick higher than the walk.
- Right arm is locked up holding the pickaxe (shFR 83.6..84.1 in walk, 73.6..74.1 in run) and the left arm
  is only the stock swing; no coordinated arm swing.
- First step still snaps to full stride amplitude (hipFL -53.9 at 0.20 s after the start) — momentum
  envelope is for a later round.

## Play frames (this round, `captures/movement-r6/round-01/`)
- `walk-fullstride-left-leg-lead-lean-5-chase.jpg`
- `walk-passing-lean-5-chase.jpg`
- `run-fullstride-left-leg-lead-lean-15-chase.jpg`
- `run-passing-lean-15-chase.jpg`
- `walk-fullstride-left-leg-lead-lean-5-quarter.jpg`
- `walk-passing-lean-5-quarter.jpg`
- `run-fullstride-left-leg-lead-lean-15-quarter.jpg`
- `run-passing-lean-15-quarter.jpg`
- `compare-walk-vs-owner-3.25s.jpg`, `compare-run-vs-owner-3.00s.jpg`
- evidence: `r1-angles.txt`, `r1-probe.txt`, `r1-console.txt`, `r1-data.json`
