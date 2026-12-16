# Movement cycle R6 — Round 4: both arms swing together (wider at sprint, opening on the forward swing)

## Fault (found in round 3 Play)
- The arms did not swing together: the right arm stayed pinned upright by the tool hold at 84 deg in walk
  and 74 deg in run (shFR 83.6..84.1 / 73.6..74.1), only the left arm followed the clip (shFL -34.6..50.6 /
  -44.6..40.5). With the chest now twisting, the frozen pickaxe arm read clearly lopsided next to the
  owner's clips (both arms swing, wide at sprint).

## Fix
- `MoveR6Layer.luau` round 4 (keeps rounds 1–3): both shoulders are driven through their `C0` about the
  shoulder pivot. The stock shoulder swing is read off the posed left arm (same read-only part method as
  the hips); the right arm mirrors it (opposite phase), and a one-step closed-loop correction
  (`extra += desired - measured`) cancels the 89 deg tool-hold pin on the right arm so the pickaxe swings
  with the hand instead of being held up. Extra swing share of the clip: walk +20%, sprint +55%. Shoulder
  opens outward on the forward swing: walk 2 deg, sprint 10 deg. PickaxeSwing (+10) still overrides the
  right shoulder when a swing plays; at rest/during non-stand stance both shoulders restore base C0.
- R6 only, C0 only, no Transform write, no clip change.

## Measured in Play (real probe, `r4-probe.txt`, summary in `r4-angles.txt`)
- Walk (18 studs/s, quarter steady): lean 5.0, twist -6.8..4.7, hipFL -79.7..43.6, hipFR -87.9..44.3,
  split -1.43..1.64, shFL -40.3..61.4, shFR -65.9..30.4 (was 83.6..84.1 pinned), outL -0.7..9.0,
  outR -5.6..0.4, offArm -5.9..11.1.
- Run (26 studs/s, quarter steady): lean 15.0, twist -12.3..7.7, hipFL -102.5..38.8, hipFR -111.0..39.8,
  split -1.44..1.61, shFL -60.1..70.6, shFR -76.3..30.6 (was 73.6..74.1 pinned), outL -1.6..11.4,
  outR -10.1..1.4, offArm -16.2..31.0.
- Turn pass: run rows 110, roll -0.3..8.3, twist -12.3..7.7, peak bank frame roll 8.3 / offSide 8.0.
- Arm swing now spans -66..31 on the right and -40..61 on the left in walk, -76..31 / -60..71 in run:
  both arms move, opposite phase, wider in sprint and opened outward on the forward swing.
- Console errors in Play: 0.
- Observation from the frames (kept honest): with the pickaxe in the right hand, the tool head rises in
  front of the chest on the right arm's forward swing in the sprint quarter frame; the grip is unchanged.

## Side by side with the owner clips
- `compare-walk-vs-owner-3.25s.jpg` — owner walk 8865 3.25 s next to our round 4 walk full stride: legs,
  lean, chest turn and now both arms swinging; closest walk match so far.
- `compare-run-vs-owner-3.00s.jpg` — owner sprint 8866 3.00 s (wide arm swing, turned body, forward
  lean) next to our round 4 sprint full stride: arms wide and opposite phase, lean 15, twist, high back
  kick. The owner's clip shows a larger turn of the body into the run; our sprint is still straight-line.

## Still wrong after round 4 (next round)
- First step: the stock clip starts at full amplitude the moment the body moves (WALK START: hipFL
  -65.2 with offHip -7.5 at 0.20 s) — the first step is not short.
- Stop: when the clip goes idle the hip and arm C0 extras are dropped in the same frame (offHip and
  offArm read 0.0 on the first idle row) and the right arm snaps back up to the tool hold; only the lean
  eases out (0.30 s). Limbs do not settle gradually.
- Walk<->sprint switch: stride/arm numbers blend straight from the raw speed, no eased blend.

## Play frames (this round, `captures/movement-r6/round-04/`)
- `walk-fullstride-arms-swinging-lean-5-chase.jpg`
- `walk-passing-arms-cross-lean-5-chase.jpg`
- `run-fullstride-arms-swinging-lean-15-chase.jpg`
- `run-passing-arms-cross-lean-15-chase.jpg`
- `walk-fullstride-arms-swinging-pickaxe-fwd-lean-5-quarter.jpg`
- `walk-passing-arms-cross-lean-5-quarter.jpg`
- `run-fullstride-arms-swinging-pickaxe-fwd-lean-15-quarter.jpg`
- `run-passing-arms-cross-lean-15-quarter.jpg`
- `run-turning-right-banked-8deg-arms-swinging-jog.jpg`
- `compare-walk-vs-owner-3.25s.jpg`, `compare-run-vs-owner-3.00s.jpg`
- evidence: `r4-angles.txt`, `r4-probe.txt`, `r4-console.txt`, `r4-data.json`
