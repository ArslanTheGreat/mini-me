# Round 13 — landing absorb: dip on contact, arms out, settle back to idle

## Fault (round 12 Play, land pass; baseline with rounds 11-12 code)
Nothing in the layer reacted to landing. On contact from a jump (`.tmp_move/base12/b12-angles.txt`):
- the torso and hips stayed straight (dip window: lean 0.00, hipFL -1.10..1.44, hipFR -8.79..0.00,
  torsoY equal to rootY), so there was no dip; only the root part dropped 0.24 studs from physics
  and snapped back;
- no arms out: the left arm stayed in the stock jump swing (shFL 130.8 -> -0.18 in 0.11 s) and the
  right arm stayed on the tool-none pin (shFR 88.6..89.0, outR 0.00, pHeadX 1.50, pHeadFwd -0.70,
  pHeadUp 43.9), the stock running-ready pose;
- settle window was the same still pose (lean 0.00, shFR 88.75..89.07), not the round-11 idle.

## Fix (MoveR6Layer.ROUND = 13, `LAND` table + 0.28 s landing envelope)
- `LAND = { peakAt 0.06, total 0.28, drop 0.15, lean 12.0, hip 18.0, armLeft 12.0, armOut 38.0,
  armRight 36.0, yaw 40.0, refFall 55.0, minAmp 0.45, fade 0.16, fadeBack 0.06 }`.
- Detection: the layer tracks the air state (Jumping/Freefall) and the peak fall speed. On the
  first ground frame (Landed/Running) it starts the envelope with amplitude
  `clamp(0.45 + fallSpeed/55, 0.45, 1)`.
- Envelope: smoothstep up to the full dip at 0.06 s, then squared ease back to the idle pose by
  0.28 s.
- Overlays on top of the round-11 idle / round-4 walk pose (all C0, no Transform):
  - root lean +12 deg forward and 0.15 studs drop at the peak; hips +18 deg soft knees;
  - left arm opens out 38 deg (Rz) and 12 deg forward (Rx), right arm lifts the pickaxe to the
    carry-out pose (pitch 36, yaw 40 = out to the right, head up, clear of the body);
  - arms blend back to the idle hang as the envelope falls; neck counter keeps the head level.
- Left arm fade: the stock jump clip fades the left arm down from ~115 deg to idle in ~0.1 s. A
  full-gain pitch loop chasing that fade cancels the clip one frame late, so the clip's own
  40 deg/frame fall showed as a backward swing (round-13 pass 1-3: shFL dropped to -20..-31 at
  the dip). Final fix: the left pitch loop gain is exactly 0 for 0.16 s after contact and ramps
  back to full over 0.06 s (`fade`, `fadeBack`), and the held left pitch starts clamped near the
  idle hang on landing (`clamp(measured, -10, leftPitch + 12)`). The stock clip now brings the
  left arm down smoothly; the layer only adds the side opening, then the loop resumes and holds
  the idle hang.

## Measured angles (real Play, `r13-probe.txt`, `r13-angles.txt`)
Standing jump in place (profile camera), contact 1:
- Air (frame 40): rootY 10.51, torsoY 10.50, lean 0.05, shFL 36.20, shFR 77.83, outR 0.75,
  pHeadUp 32.88, pHeadX 1.50.
- Contact dip (frame 51, 0.08 s after contact): rootY 2.98 (from 3.10 idle, 0.12 dip incl.
  physics), torsoY 2.81, lean 12.23, hipFL 6.60, hipFR 2.40, shFL 49.00 (still coming down from
  114, torso-rel ~37, left arm raised out), shFR 22.99 (torso-rel ~35), outL 21.58, outR 24.27,
  pHeadX 2.03, pHeadFwd 0.51, pHeadY 2.43, pHeadUp 3.13 (pickaxe upright, held out right),
  gripGap 0.00. Dip window: lean 0.00..12.23, torsoY 2.76..4.24, hipFL -0.90..6.77, hipFR
  -5.83..4.68, shFL 0.04..114.05 (no backward swing; was -28.6 in pass 3), shFR 16.67..87.39,
  outL 0.92..26.78, outR 0.09..24.27, pHeadX 1.50..2.08, pHeadUp 3.13..42.39.
- Settling (frame 54, 0.17 s): rootY 3.13, torsoY 3.04, lean 5.65, hipFL 3.29, hipFR 3.64,
  shFL 4.20, shFR 16.67, outL 14.29, outR 6.09, pHeadX 1.92, pHeadUp 21.90.
- Settle (frame 58, 0.32 s): rootY 3.10, torsoY 3.05, lean 1.89, hipFL 1.61, hipFR 2.37,
  shFL 2.59, shFR 2.53, outL 2.55, outR 0.32, pHeadX 1.64, pHeadFwd 1.96, pHeadY 1.40, pHeadUp
  40.58, gripGap 0.00 (round-11 relaxed idle). Settle window: lean 1.86..2.27, shFL 2.30..2.95,
  shFR 1.05..5.82, outL 2.49..3.76, outR 0.27..0.72.
- Left arm row by row (torso-relative, deg): 105 (contact) -> 114 -> 92 -> 69 -> 49 -> 25 -> 13
  -> 0 -> 2 -> 4 -> 6 -> 6 -> 4 -> 3 -> 2.5 -> 2.4: one smooth drop into the hang, no dip below 0.

Hop forward while walking (follow camera from behind), contact 2 (speed 18):
- Air (frame 110): rootY 10.47, shFL 71.19, shFR 81.47, pHeadUp 36.66.
- Contact dip (frame 121): rootY 3.32, torsoY 3.18, lean 13.05, roll -9.12 (walk bank), hipFL
  -26.08, hipFR 5.27, shFL 48.26, shFR 26.92, outL 17.92, outR 32.19, pHeadX 2.01, pHeadFwd
  0.44, pHeadY 2.46, pHeadUp 1.32, gripGap 0.00. Dip window: lean 0.00..13.05, torsoY
  2.73..4.41, shFL 13.94..147.06, shFR 25.46..88.23, outL 1.39..20.32, outR 0.60..32.31, pHeadX
  1.46..2.03, pHeadUp 0.08..43.23.
- Settling (frame 124): lean 6.28, shFL 13.94, shFR 36.86, outR 31.87, pHeadUp 0.31.
- Settle (frame 128, stopped): rootY 3.14, torsoY 3.13, lean 1.19, shFL -1.26, shFR 13.67,
  outR 7.86, pHeadX 1.91, pHeadUp 29.88; settle window lean 0.77..2.09, shFL -4.11..-0.10 (walk
  clip swing), shFR 2.73..32.72 (rest-branch arm lowering to idle over 0.2 s), gripGap 0.00.
- Console errors: 0. Studio back in Edit, Play stopped.

## Frames
- r13-land-air-1.jpg (frame 40: air, rootY 10.51, lean 0.05, shFL 36.2, shFR 77.8)
- r13-land-contact-dip-1.jpg (frame 51: profile, torso leaned 12.23, torsoY 2.81, pickaxe upright
  at pHeadUp 3.13 out right, shFR 22.99, outR 24.27, shFL 49.0 out 21.6)
- r13-land-settling-1.jpg (frame 54: lean 5.65, shFR 16.67, outR 6.09, pHeadUp 21.90)
- r13-land-settle-1.jpg (frame 58: idle, lean 1.89, shFL 2.59, shFR 2.53, outR 0.32, pHeadUp 40.58)
- r13-land-air-2.jpg (frame 110), r13-land-contact-dip-2.jpg (frame 121: back view, lean 13.05,
  torsoY 3.18, pickaxe upright right pHeadUp 1.32, outR 32.19, outL 17.92), r13-land-settling-2.jpg
  (frame 124), r13-land-settle-2.jpg (frame 128)
- probe r13-probe.txt, angles r13-angles.txt, console r13-console.txt, data r13-data.json,
  run log r13-run.log

## Contradictions / notes
- The owner's landing clip is not on disk and its listed animation id in MovementClips.luau loads
  with Length 0.000 in Play, so there is no owner landing frame to compare with. Compared with the
  brief's description (dip on contact, arms out for balance, settle over about a quarter second).
- The hip fold (hipFL 6.6..6.8) and dip depth come mostly from the root drop (rootY 2.98, torsoY
  2.81) and the 12.2 deg torso lean plus the round-11 soft-knee base; the envelope adds 18 deg of
  knee only at full amplitude and the standing jump lands at amp ~0.5, so the knees bend modestly.
- In the air the stock jump clip still shows (round-11 rule: extras ease to 0 in the air); the
  whole landing clip lands right at ground contact.
- Hop while walking carries the walk bank (roll -9.1 at the dip), so the dip is slightly tilted
  sideways; the absorb overlays do not cancel the round-10 turn bank.
