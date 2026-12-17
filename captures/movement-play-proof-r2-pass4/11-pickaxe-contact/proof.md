# Shot 11 - pickaxe clip 8860 contact frame 7 and stat-driven hit - movement Play proof R2 pass 4

- **Result:** FAIL
- **Commit tested:** `358b5149f87fd517999b71f2e3fe9713127a5d8d` (`358b5149`)
- **Place:** HidDen Gems [BETA] (PlaceId 102583151469622, GameId 10783977372)
- **PlaceVersion:** before **755**, Play server reports **0**, after **755**
- **Studio owner chat:** BUCK. Lock released by PARTNER (Buffy) at 2026-12-17 06:25 UTC (00:25 Central) before this pass; round 14 closed at 06:36 UTC (00:36 Central) with BETA saved v794, published stays v681. `SAVE-LOCK.md` was not edited; its SHA-256 was unchanged before and after the pass (`3f6c245b2bc4...`). Studio was in Edit before and after; Play started and stopped by the proof run only. No save, no publish, no lock edit, no game source edit.
- **Play pass:** 1 completed Play pass; 5 frames per shot; timeouts 0; console errors 0 (297 console lines).
- **Date (UTC):** 2026-12-17T06:54:10Z to 2026-12-17T06:57:13Z
- **Source note:** Local main 358b5149 (origin/main at pass start; synced to Studio Edit before the run, 32 proof modules identical, all same=True). Game source at test time = 358b5149. origin/main at proof write was d7121904 (newer TEST ONLY rounds landed after the pass). This proof covers 358b5149 only.
- **Clip:** owner clip 8860 (pickaxe chop)
- **Camera:** Scripted proof camera from (4009.80, 6.55, 825.12) looking at seam face point (4006.60, 5.05, 813.90), FOV 52. Nameplate hidden.
- **Camera deviation:** Proof camera aimed at the seam; body turns to camera aim at swing start (facingDotSeam 0.9617 at start/contact/follow/rest; pre-swing -0.1662 before first click). Client-side exposure grade added for the proof stills only (ColorCorrectionEffect HG_ProofGrade Brightness -0.22, Contrast 0.12, Saturation -0.05; GemGradePost Bloom Intensity 0.06, Threshold 1.8; restored after stop).
- **Frames:**
  - `captures/movement-play-proof-r2-pass4/11-pickaxe-contact/f01-pick-start.jpg`
  - `captures/movement-play-proof-r2-pass4/11-pickaxe-contact/f02-pick-raise-f4.jpg`
  - `captures/movement-play-proof-r2-pass4/11-pickaxe-contact/f03-pick-contact-f7.jpg`
  - `captures/movement-play-proof-r2-pass4/11-pickaxe-contact/f04-pick-follow-f12.jpg`
  - `captures/movement-play-proof-r2-pass4/11-pickaxe-contact/f05-pick-rest.jpg`

## Measured checks (target beside measured)

| check | target | measured | result |
| --- | --- | --- | --- |
| no white bloom / exposure fix | no white HG_HitFlash ball or glow; stills not overexposed (luma mean < 150, 0% >=245) | fx ['[]'] in all 10 samples; hitFlashSeen 1, hitFlashActive ['0']; proof camera grade applied (Brightness -0.22, Contrast 0.12, Saturation -0.05; Bloom 0.06, Threshold 1.8); stills mean luma 122-124, 0.0% pixels >=245 (pass 3: 167-170, 24.5-26.1%); no white ball or glow halo in frames | PASS |
| body facing dot near goal and aim > 0.9 | facing dot near goal, aim > 0.9 | facingDotSeam 0.9617 at start/contact/follow/rest; pre-swing -0.1662 before first click; camAimDotSeam 0.9617 | PASS |
| pick head near stock-rig model (contact f7) | 2.99 above sole / 1.91 aheadT / 2.60 aheadF (near +/-0.30) | 4.8943 above sole / -0.0804 aheadT / 0.9705 aheadF; diffs +1.904 / -1.990 / -1.630; shoulderBaseC0 rz 2.506 vs rest -85.570 (rotated ~88 deg); respawn contact 3.0740/1.8022/2.6153 diffs +0.084/-0.108/+0.015 pass; re-equip contact 5.2173/-0.0318/1.0524 diffs +2.227/-1.942/-1.548 fail | FAIL |
| pick head clip row 7 targets (runbook) | +0.64 +/-0.15 above sole; +2.87 +/-0.15 ahead of hip | 4.8943 above sole; -0.0804 aheadT (0.9705 aheadF); fails old clip row 7 targets; R6-ACCEPTANCE rows 7 and 10 stay OPEN | FAIL |
| seam distance at contact | clearly closer than old 5.40, crack appears on seam face | 4.2196 studs to nearest seam point, 5.0532 to face plane (pass 3: 2.9257/2.9304); seam state INTACT -> CRACKED (stat hit) but pick head does not reach the seam and crack is not readable in frames | FAIL |
| grip | Right Arm -> Handle; fist-to-handle constant 1.398 in all samples | Right Arm -> Handle; [1.3979, 1.398, 1.3981, 1.3979, 1.398, 1.398]; gripOk true | PASS |
| head up | pick head above fist in all samples, shaft upright in fist | headAboveHand -0.9275 to 2.7338 (2.5356 at contact; raise_f4 -0.9275 negative); handle upAngle 23.8-74.7 deg | FAIL |
| timing and one hit at frame 7 | contact frame 7 at 0.2333 s; one click one hit; MineStr 0->1; INTACT->CRACKED; LastRefusal empty | frameNow 7, impactFrame 7, impactAt 0.2333 s, contactFrame 7; server MineStr 0->1, Stage INTACT->CRACKED, LastRefusal empty; 5 [Mining] swing lines; 6 [Swing] click lines start; 3 contact lines | PASS |
| duplicate click ignored | duplicate click ignored; one hit per click | 5 ignored lines total; cooldowns 0.90 / 0.55 / 0.55 / 0.90 / 0.90 s; one hit per accepted click | PASS |
| shoulder pose at frames 4 / 7 / 12 | pitch +60/-30/-30; roll 0/-40/0; HG_SwingElbow -45 at contact; HG_SwingWrist +10 at contact; HG_SwingRootTwist +30 at contact; cleared at rest | raise f4 pitch 60.0 roll 0.0 elbow -45.0 wrist -15.0; contact f7 pitch -30.0 roll -40.0 elbow -45.0 wrist 10.0 rootTwist 30.0 rootPitch 8.0; follow f12 pitch -30.0 roll 0.0 elbow -65.0 wrist 16.0; rest cleared done true | PASS |
| respawn / re-equip | respawn and re-equip keep tool, grip and frame 7 hit | respawn auto-equipped already|Wood Pickaxe|wood, grip ok, contact frame 7 MineStr 1->2 CHIPPED; unequip unequipped then re-equip equipped|Wood Pickaxe|wood, grip ok, contact frame 7 MineStr 2->3 BROKEN, Spent true; core pops True; seam broke in 3 hits True | PASS |
| frame readability | pick head, fist, hip line and seam hit point readable; crack appears on seam face | exposure fixed (mean luma 122-124, 0% >=245) but body is a black silhouette and pickaxe is white-on-white: readable only in f02 as a vertical white stick with head at bottom (wrong raise plane); f01/f03/f04/f05 pickaxe mostly hidden/white-on-white; pick head, fist, hip line and seam hit point not readable; crack not visible | FAIL |

## What the frames and readings show

- No white hit-flash ball or glow halo in the frames; fx ['[]'] and hitFlashActive 0 in all samples.
- Exposure fix worked numerically: stills luma mean 122-124, 0.0% pixels >=245 (pass 3: 167-170, 24.5-26.1%).
- Body faces the camera aim at swing start: facingDotSeam 0.9617 and camAimDotSeam 0.9617 at start/contact/follow/rest.
- First swing pose is wrong: shoulderBaseC0 captured at swing start has rz 2.506 vs rest -85.570 (rotated ~88 deg), so the arm raises in the wrong plane; contact pick head is 4.8943 above sole, -0.0804 aheadT, 0.9705 aheadF.
- Respawn swing is correct: contact 3.0740 above sole, 1.8022 aheadT, 2.6153 aheadF, headAboveHand 0.8487, upAngle 75.9 deg.
- Re-equip swing is wrong the same way as the first swing (5.2173/-0.0318/1.0524, headAboveHand 2.5771, upAngle 31.2 deg); pass 3 re-equip had the same wrong pose.
- Grip stays 1.398 studs and the pick head stays above the fist in every sample except raise_f4 (-0.9275).
- Contact happened at frame 7, 0.2333 s; one click made one hit: MineStr 0->1, INTACT->CRACKED, LastRefusal empty; duplicate clicks ignored.
- Respawn auto-equipped the pickaxe (MineStr 1->2 CHIPPED); re-equip kept grip and hit at frame 7 (MineStr 2->3 BROKEN, Spent true, core pops, seam broke in 3 hits).
- Frames: body is a black silhouette; pickaxe readable only in f02 as a vertical white stick with head at bottom; f01/f03/f04/f05 pickaxe mostly hidden/white-on-white; scene still has bright white glow areas.

## What was not seen

- Old clip row 7 targets (+0.64 above sole, +2.87 ahead of hip); measured 4.8943 / -0.0804.
- Stock-rig near model on the first swing (diffs +1.904 / -1.990 / -1.630); it passes on the respawn swing only.
- A readable view of the pick head, fist, hip line and seam hit point in the frames; crack not visible in stills.

## Result

**FAIL** - Hit path, no white bloom, exposure fix (luma mean 122-124, 0.0% >=245), facing, grip 1.398, frame 7 timing, duplicate-click ignore, shoulder pose values and respawn/re-equip hit pass. First-swing pose fails: at swing start `PickaxeSwing.playR6` uses `anchors[character]` captured at equip, and the captured Right Shoulder C0 has rz 2.506 instead of the rest -85.570 (~88 deg rotated), so contact is 4.8943 above sole / -0.0804 aheadT / 0.9705 aheadF (stock-rig diffs +1.904 / -1.990 / -1.630), headAboveHand is -0.9275 at raise_f4 and upAngle is 32.5 deg at contact. The respawn swing (fresh character, clean capture) is correct (3.0740/1.8022/2.6153). Re-equip captured the bad base again and repeats the wrong pose; pass 3 re-equip had the same wrong pose (5.2173/-0.0318), so the equip-time capture is a pre-existing race that hit the first equip in this pass. Old clip row 7 targets fail; seam distance is 4.2196 nearest / 5.0532 face (not clearly closer, crack not readable); frames still not readable (black body, white pickaxe on bright scene); R6-ACCEPTANCE rows 7 and 10 stay OPEN.

Local data: `captures/movement-play-proof-r2-pass4/probe.txt` (4209 rows), `captures/movement-play-proof-r2-pass4/console.txt`, `captures/movement-play-proof-r2-pass4/run.json`; frames local only, not committed.
