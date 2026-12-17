# Shot 11 - pickaxe clip 8860 contact frame 7 and stat-driven hit - movement Play proof R2

- **Result:** FAIL
- **Commit tested:** `97a3d8bf52c737d2b67b8861423265e8c1d0c73b` (`97a3d8bf`)
- **Place:** HidDen Gems [BETA] (PlaceId 102583151469622, GameId 10783977372)
- **PlaceVersion:** before **755**, Play server reports **0**, after **755**
- **Studio owner chat:** BUCK. Lock was held by PARTNER (Buffy) and was not edited; `SAVE-LOCK.md` SHA-256 unchanged (`565ff3696b90...`). No save, no publish, no game source edit.
- **Play pass:** 1 completed Play pass in the same session; 5 frames per shot; timeouts 0; console errors 0 (299 console lines).
- **Date (UTC):** 2026-12-17T02:34:55Z to 2026-12-17T02:37:40Z
- **Source note:** Local HEAD 97a3d8bf synced to Studio Edit before the run (32 proof modules identical). origin/main moved to 5fd3aaea while the pass ran; this proof covers 97a3d8bf only.
- **Clip:** owner clip 8860 (pickaxe chop)
- **Camera:** Scripted proof camera from (4009.80, 6.55, 825.12) looking at seam face point (4006.60, 5.55, 813.90), FOV 52. Nameplate hidden.
- **Camera deviation:** Proof camera aimed at the seam; body stayed at prior facing (+X) so facingDotSeam = -0.1653; camera aim facing = 0.94. Frames show heavy white bloom/overexposure over pick head and torso; hip line, fist and seam hit point are not readable.
- **Frames:**
  - `captures/movement-play-proof-r2/11-pickaxe-contact/f01-pick-start.jpg`
  - `captures/movement-play-proof-r2/11-pickaxe-contact/f02-pick-raise-f4.jpg`
  - `captures/movement-play-proof-r2/11-pickaxe-contact/f03-pick-contact-f7.jpg`
  - `captures/movement-play-proof-r2/11-pickaxe-contact/f04-pick-follow-f12.jpg`
  - `captures/movement-play-proof-r2/11-pickaxe-contact/f05-pick-rest.jpg`

## Measured checks (target beside measured)

| check | target | measured | result |
| --- | --- | --- | --- |
| pick head above planted sole | +0.64 +/-0.15 studs | 3.2781 studs (groundY 2.0, sole plane 2.0) | FAIL |
| pick head ahead of hip line | +2.87 +/-0.15 studs | 1.7699 studs torso frame; 2.6635 studs facing frame | FAIL |
| seam distance at contact | clearly closer than old 5.40, crack appears on seam face | 7.2219 studs to nearest seam point, 7.6291 to face plane; crack state changed but not readable in frames | FAIL |
| grip | Right Arm -> Handle; fist-to-handle constant 1.398 in all five samples | Right Arm -> Handle; 1.398, 1.398, 1.3979, 1.3981, 1.398 across pre/start/raise/contact/follow/rest | PASS |
| head up | pick head above fist in all five samples, shaft upright in fist | headAboveHand 2.2461-2.6616 pre-follow, 1.2552 at contact; all positive; handle upAngle 26.7-67.7 deg | PASS |
| timing and one-click hit | contact frame 7 at 0.2333 s; one click one hit; MineStr 0->1; INTACT->CRACKED; LastRefusal empty | frameNow 7, impactFrame 7, impactAt 0.233333 s; click Success, clicks 1; server MineStr 0->1, Stage 0->1 CRACKED, LastRefusal empty; duplicate click ignored by 0.90 s cooldown; one [Mining] swing 1/3 line | PASS |
| shoulder pose at frames 4 / 7 / 12 | pitch +60/-30/-30; roll 0/-40/0; HG_SwingElbow -45, HG_SwingWrist +10, HG_SwingRootTwist +30 at contact; cleared at rest | raise f4 pitch 60 roll 0; contact f7 pitch -30 roll -40, elbow -45, wrist 10, rootTwist 30, rootPitch 8; follow f12 pitch -30 roll 0 elbow -65 wrist 16; rest attributes nil/cleared, done true | PASS |
| no trail / aura; pickaxe in right hand | true | fx [] in all samples; gripOk true, Right Arm -> Handle in all samples | PASS |
| frame readability | pick head, fist, hip line and seam hit point readable; crack appears on seam face | heavy white bloom/overexposure covers pick head, torso and seam; hip line, fist and seam hit point not readable; crack not visible in frames | FAIL |

## What the frames and readings show

- Grip stays 1.398 studs and the pick head stays above the fist in every sample.
- Contact happened at frame 7, 0.2333 s; one click made one hit: MineStr 0->1, INTACT->CRACKED, LastRefusal empty.
- Shoulder, elbow, wrist and root twist attributes match the contact pose and clear at rest.
- Frames have heavy white bloom over the pick head, torso and seam; the contact pose and crack are not readable in the stills.
- Body faces away from the seam (facingDotSeam -0.1653); hit used camera aim facing 0.94.

## What was not seen

- Pick head near the clip row 7 targets (+0.64 above sole, +2.87 ahead of hip, seam distance <5.40); measured 3.28 / 1.77 / 7.22.
- A readable view of the pick head, fist, hip line and seam hit point in the frames.

## Result

**FAIL** - Hit path passes: PickaxeHit accepted the hit at range 13 (7.7 studs target), camera aim facing 0.94 > 0.1, power meets seam Pick, one click one hit. Clip row 7 targets fail on height, hip lead and seam distance; frames are not readable. Study comparison only: measured 3.28 / 1.77 / 7.22 vs study 5.14 / -0.04 / 6.39. R6-ACCEPTANCE rows 7 and 10 stay OPEN.

Local data: `captures/movement-play-proof-r2/probe.txt` (4114 rows), `captures/movement-play-proof-r2/console.txt`, `captures/movement-play-proof-r2/run.json`; frames local only, not committed.
