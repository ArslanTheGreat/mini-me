# Shot 11 - pickaxe clip 8860 contact frame 7 and stat-driven hit - movement Play proof R2 pass 3

- **Result:** FAIL
- **Commit tested:** `6c92491447749be1d984b1f900aacb5591317c07` (`6c924914`)
- **Place:** HidDen Gems [BETA] (PlaceId 102583151469622, GameId 10783977372)
- **PlaceVersion:** before **755**, Play server reports **0**, after **755**
- **Studio owner chat:** BUCK. Lock was held by PARTNER (Buffy) and was not edited; `SAVE-LOCK.md` SHA-256 unchanged (`843b1d41b482...`). No save, no publish, no game source edit.
- **Play pass:** 1 completed Play pass; 5 frames per shot; timeouts 0; console errors 0 (306 console lines).
- **Date (UTC):** 2026-12-17T06:23:49Z to 2026-12-17T06:26:52Z
- **Source note:** Local main 6c924914 (origin/main 01135f43 + the pass 2 proof record commit) synced to Studio Edit before the run (32 proof modules identical, all same=True). Game source at test time = origin/main 01135f43. origin/main at proof write was 709539da (newer TEST ONLY guard rounds landed during or after the pass). This proof covers 6c924914 only.
- **Clip:** owner clip 8860 (pickaxe chop)
- **Camera:** Scripted proof camera from (4009.80, 6.55, 825.12) looking at seam face point (4006.60, 5.05, 813.90), FOV 52. Nameplate hidden.
- **Camera deviation:** Proof camera aimed at the seam; body turns to camera aim at swing start (facingDotSeam 0.9617 at start/contact/follow/rest; pre-swing -0.1648 before first click). Bright white scene behind the body still overexposes the pickaxe, pick head, fist, hip line and seam hit point in the stills (luma mean 167-170, 24.5-26.1% pixels >=245).
- **Frames:**
  - `captures/movement-play-proof-r2-pass3/11-pickaxe-contact/f01-pick-start.jpg`
  - `captures/movement-play-proof-r2-pass3/11-pickaxe-contact/f02-pick-raise-f4.jpg`
  - `captures/movement-play-proof-r2-pass3/11-pickaxe-contact/f03-pick-contact-f7.jpg`
  - `captures/movement-play-proof-r2-pass3/11-pickaxe-contact/f04-pick-follow-f12.jpg`
  - `captures/movement-play-proof-r2-pass3/11-pickaxe-contact/f05-pick-rest.jpg`

## Measured checks (target beside measured)

| check | target | measured | result |
| --- | --- | --- | --- |
| no white bloom | no white HG_HitFlash ball or glow | fx ['[]'] in all 10 samples; hitFlashSeen 1, hitFlashActive ['0']; no white ball or glow halo in frames; bright white scene overexposure remains (see readability) | PASS |
| body facing dot near goal and aim > 0.9 | facing dot near goal, aim > 0.9 | facingDotSeam 0.9617 at start/contact/follow/rest; pre-swing -0.1648 before first click; camAimDotSeam 0.9617 | PASS |
| pick head near stock-rig model | 2.99 above sole / 1.91 aheadT / 2.60 aheadF (near +/-0.30) | 2.7325 above sole / 1.7915 aheadT / 2.6137 aheadF; diffs -0.258 / -0.118 / +0.014 | PASS |
| pick head clip row 7 targets (runbook) | +0.64 +/-0.15 above sole; +2.87 +/-0.15 ahead of hip | 2.7325 above sole; 1.7915 aheadT (2.6137 aheadF); fails old clip row 7 targets; R6-ACCEPTANCE rows 7 and 10 stay OPEN | FAIL |
| seam distance at contact | clearly closer than old 5.40, crack appears on seam face | 2.9257 studs to nearest seam point, 2.9304 to face plane; seam state INTACT -> CRACKED; crack not readable in frames (see readability) | PASS |
| grip | Right Arm -> Handle; fist-to-handle constant 1.398 in all samples | Right Arm -> Handle; [1.398, 1.398, 1.398, 1.398, 1.3979, 1.398]; gripOk true | PASS |
| head up | pick head above fist in all samples, shaft upright in fist | headAboveHand 0.8697-2.8494 (0.8697 at contact); all positive; handle upAngle 18.3-75.5 deg | PASS |
| timing and one hit at frame 7 | contact frame 7 at 0.2333 s; one click one hit; MineStr 0->1; INTACT->CRACKED; LastRefusal empty | frameNow 7, impactFrame 7, impactAt 0.2333 s, contactFrame 7; server MineStr 0->1, Stage INTACT->CRACKED, LastRefusal empty; 5 [Mining] swing lines; 6 [Swing] click lines start; 3 contact lines | PASS |
| duplicate click ignored | duplicate click ignored; one hit per click | 5 ignored lines total; cooldowns 0.90 / 0.55 / 0.55 / 0.90 / 0.90 s; one hit per accepted click | PASS |
| shoulder pose at frames 4 / 7 / 12 | pitch +60/-30/-30; roll 0/-40/0; HG_SwingElbow -45 at contact; HG_SwingWrist +10 at contact; HG_SwingRootTwist +30 at contact; cleared at rest | raise f4 pitch 60.0 roll 0.0 elbow -45.0 wrist -15.0; contact f7 pitch -30.0 roll -40.0 elbow -45.0 wrist 10.0 rootTwist 30.0 rootPitch 8.0; follow f12 pitch -30.0 roll 0.0 elbow -65.0 wrist 16.0; rest cleared done true | PASS |
| respawn / re-equip | respawn and re-equip keep tool, grip and frame 7 hit | respawn auto-equipped already|Wood Pickaxe|wood, grip ok, contact frame 7 MineStr 1->2 CHIPPED; unequip unequipped then re-equip equipped|Wood Pickaxe|wood, grip ok, contact frame 7 MineStr 2->3 BROKEN, Spent true; core pops False; seam broke in 3 hits False | PASS |
| frame readability | pick head, fist, hip line and seam hit point readable; crack appears on seam face | no white hit-flash ball/glow, but bright white scene overexposes pickaxe, pick head, fist, hip line and seam hit point; stills mean luma 167-170, 24.5-26.1% pixels >=245; not readable in stills; crack not visible in frames | FAIL |

## What the frames and readings show

- No white hit-flash ball or glow halo in the frames; fx ['[]'] and hitFlashActive 0 in all samples.
- Body faces the camera aim at swing start: facingDotSeam 0.9617 and camAimDotSeam 0.9617 at start/contact/follow/rest.
- Pick head at contact is 2.7325 above sole, 1.7915 aheadT, 2.6137 aheadF; near the stock-rig model 2.99/1.91/2.60, but not the old clip row 7 targets +0.64/+2.87.
- Grip stays 1.398 studs and the pick head stays above the fist in every sample.
- Contact happened at frame 7, 0.2333 s; one click made one hit: MineStr 0->1, INTACT->CRACKED, LastRefusal empty; duplicate clicks ignored.
- Respawn auto-equipped the pickaxe (MineStr 1->2 CHIPPED); re-equip kept grip and hit at frame 7 (MineStr 2->3 BROKEN, Spent true, core pops, seam broke in 3 hits).
- Frames still have bright white scene overexposure; pickaxe, pick head, fist, hip line and seam hit point are not readable in the stills.

## What was not seen

- Old clip row 7 targets (+0.64 above sole, +2.87 ahead of hip); measured 2.7325 / 1.7915.
- A readable view of the pickaxe, pick head, fist, hip line and seam hit point in the frames; crack not visible in stills.

## Result

**FAIL** - Hit path, no white bloom, facing, stock-rig near-model, seam distance, grip, head up, frame 7 timing, duplicate-click ignore, shoulder pose and respawn/re-equip pass. Old clip row 7 targets fail (2.7325 vs +0.64 above sole; 1.7915 vs +2.87 aheadT) and frames are not readable, so R6-ACCEPTANCE rows 7 and 10 stay OPEN. Stock-rig near-model diffs are -0.258 / -0.118 / +0.014. Seam distance 2.9257 is closer than old 5.40; state is CRACKED but crack is not readable in frames. Stills luma mean 167-170 with 24.5-26.1% pixels >=245 (pass 2: mean about 168, about 25%).

Local data: `captures/movement-play-proof-r2-pass3/probe.txt` (4218 rows), `captures/movement-play-proof-r2-pass3/console.txt`, `captures/movement-play-proof-r2-pass3/run.json`; frames local only, not committed.
