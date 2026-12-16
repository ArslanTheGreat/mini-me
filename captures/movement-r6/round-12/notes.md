# Round 12 — crouch: hips low, knees folded, torso forward, pickaxe held clear

## Fault (round 11 Play, crouch pass; baseline with round-10 code)
StancePoseRunner (+11) already lowers the hips and folds the knees and leans the torso in crouch
(rootY 1.55, hipFL/hipFR 93..97 deg, torso pitch 12, neck 4, head level), but nothing posed the
arms or the pickaxe in crouch because the layer early-returned to restore on every non-stand
stance:
- the stock idle clip kept swinging the left arm (shFL -40.8..23.5, outL 0..5.5),
- the tool-none pin held the right arm at 76.6..77.1 deg, so the pickaxe stood in front of the
  face: pHeadX 1.50, pHeadFwd -0.70, pHeadUp 43.8, head at torso height +2.57 (world above the
  crouched head), right arm straight out at chest height.

## Fix (MoveR6Layer.ROUND = 12, `CROUCH` table + crouch shoulder pose)
- `CROUCH = { ease 0.22, armLeft 55.0, outLeft 12.0, armRight 78.0, yawRight 40.0,
  clampMax 160.0 }`.
- In the non-stand branch the layer still restores root / hips / neck (owned by StancePoseRunner
  +11) and resets all walk state, but for `stance == "crouch"` it now keeps the shoulders:
  - left shoulder closed loop holds the arm at 55 deg forward, out 12 deg (balance arm), with a
    wide clamp (160) so the stock idle clip swing (-41..23) is fully cancelled;
  - right shoulder C0 delta (Ry(-yaw) * Rx(pitch - hold)) holds the tool arm at 78 deg pitch and
    40 deg yaw to the right, so the pickaxe stands at the right side, head up, handle bottom off
    the floor, clear of the face and knees;
  - both arms ease from the measured arm on the first crouch frame to the crouch pose over
    0.22 s (no snap in), then hold steady.
- On stand the layer clears the crouch hold; the rest branch starts from the measured arm and
  lowers both arms back to the round-11 relaxed idle over 0.20 s.

## Measured angles (real Play, `r12-probe.txt`, `r12-angles.txt`)
- Before (idle): rootY 3.02, torsoY 2.98..2.99, lean 0.85..1.33, hipFL/hipFR 2.00, shFL
  1.12..1.24, shFR 0.10..0.21, outL 4.15..4.33, outR 0.10..0.16, pHeadX 1.71, pHeadUp
  43.5..44.0.
- Entering (frame 23, mid drop): rootY 2.00, torsoY 2.00, lean 12.13, hipFL/hipFR 93.16, shFL
  24.65, shFR 38.89, outL 9.29, outR 22.62, pHeadX 1.72, pHeadFwd 0.29, pHeadY 2.61, pHeadUp
  9.50, gripGap 0.00. Enter->hold rows: rootY 1.47..2.99 (StancePoseRunner drops the hips in
  ~0.15 s, small 1.47 dip then 1.55 hold), arms shFL -0.49..42.92, shFR 2.29..65.93, outR
  3.0..39.38 easing over ~0.3 s.
- Holding (steady, 107 rows): rootY 1.55, torsoY 1.55 (hips low), hipFL/hipFR 93.16
  (knees folded), lean 12.13, hLean 3.57..4.29 (torso forward, head level), shFL
  42.83..42.92 (torso-relative 55, was -40.8..23.5), shFR 65.82..65.93 (torso-relative 78, was
  76.6..77.1 world = 89 torso), outL 12.01..12.34, outR 39.37..39.38, pHeadX 1.12..1.13,
  pHeadFwd -0.63, pHeadY 2.65, pHeadUp 35.70..35.79, grips 0.00.
- Compare baseline: pickaxe head was at torso x 1.50 / fwd -0.70 / up 43.8 (in front of the
  face); now torso x 1.12..1.13, fwd -0.63, up 35.7 (torso frame), which in world is 1.3 studs
  to the right of the crouched head and clear of the face; fist pFistX 1.75, outR 39.4.
- After stand: rootY 3.02, torsoY 2.96..2.98, lean 1.47..2.38, hipFL/hipFR 1.91..2.00, shFL
  1.53..1.93, shFR 0.63..0.94, outL 3.78..4.26, outR 0.22..0.34, pHeadX 1.69..1.71, pHeadUp
  41.7..42.9, gripGap 0.00 (back to the relaxed idle).
- Console errors: 0. Studio back in Edit, Play stopped.

## Frames
- crouch-enter-start.jpg (frame 20: stance just switched, rootY 2.99, lean 12.13, hip 93.16,
  pickaxe still low at the side: shFR 2.29, outR 3.00, pHeadX 1.86, pHeadUp 30.3)
- crouch-entering.jpg (frame 23: rootY 2.00, torsoY 2.00, shFL 24.65, shFR 38.89, outL 9.29,
  outR 22.62, pHeadUp 9.50, pHeadX 1.72)
- crouch-holding.jpg (frame 71: rootY 1.55, hipFL/hipFR 93.16, lean 12.13, shFL 42.89, shFR
  65.91, outL 12.33, outR 39.38, pHeadX 1.13, pHeadFwd -0.63, pHeadY 2.65, pHeadUp 35.77)
- crouch-stood-idle.jpg (frame 144: rootY 3.02, shFL 1.87, shFR 0.92, outL 4.05, outR 0.31,
  pHeadX 1.71, pHeadUp 42.0)
- probe r12-probe.txt, angles r12-angles.txt, console r12-console.txt, data r12-data.json,
  run log r12-run.log

## Contradictions / notes
- The owner's crouch clip is not on disk and its listed animation id (CrouchIdle 76945728259095
  and the crouch move ids in MovementClips.luau) loads with Length 0.000 in Play, so there is no
  owner crouch frame to compare with. Compared with the brief's description.
- Root, neck and hips in crouch (rootY 1.55, hip bend 93, torso lean 12.13) are StancePoseRunner's
  (read-only, Character +11); this layer cannot raise the 12 deg torso lean without editing that
  file. The round-12 change adds what was missing and free: the arms and the pickaxe carry.
- C cycles stand -> crouch -> prone -> stand in PlayerMoves. The harness enters crouch with the C
  key, holds 2.6 s, then requests `HG_StanceRequest = "stand"` directly. In prone the character
  drops to Freefall (StancePoseRunner prone, not touched here), so the old two-press cycle was
  replaced for this pass.
