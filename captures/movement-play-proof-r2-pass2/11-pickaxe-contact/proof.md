# Shot 11 - pickaxe clip 8860 contact frame 7 and stat-driven hit - movement Play proof R2 pass 2

- **Result:** FAIL
- **Commit tested:** `8231eeb992254af0b1854144c4d639568fd9229d` (`8231eeb9`)
- **Place:** HidDen Gems [BETA] (PlaceId 102583151469622, GameId 10783977372)
- **PlaceVersion:** before **755**, Play server reports **0**, after **755**
- **Studio owner chat:** BUCK. Lock was held by PARTNER (Buffy) and was not edited; `SAVE-LOCK.md` SHA-256 unchanged (`843b1d41b482...`). No save, no publish, no game source edit.
- **Play pass:** 1 completed Play pass in the same session; 5 frames per shot; timeouts 0; console errors 0 (295 console lines).
- **Date (UTC):** 2026-12-17T04:11:19Z to 2026-12-17T04:14:18Z
- **Source note:** Local HEAD 8231eeb9 synced to Studio Edit before the run (32 proof modules identical). origin/main was still 8231eeb9 at proof write. This proof covers 8231eeb9 only.
- **Clip:** owner clip 8860 (pickaxe chop)
- **Camera:** Scripted proof camera from (4009.80, 6.55, 825.12) looking at seam face point (4006.60, 5.55, 813.90), FOV 52. Nameplate hidden.
- **Camera deviation:** Proof camera aimed at the seam; body turns to camera aim at swing start (facingDotSeam 0.9617 at start/contact/follow/rest; pre-swing -0.1592 before first click). Bright white scene behind the body still overexposes the pickaxe, pick head, fist, hip line and seam hit point in the stills.
- **Frames:**
  - `captures/movement-play-proof-r2-pass2/11-pickaxe-contact/f01-pick-start.jpg`
  - `captures/movement-play-proof-r2-pass2/11-pickaxe-contact/f02-pick-raise-f4.jpg`
  - `captures/movement-play-proof-r2-pass2/11-pickaxe-contact/f03-pick-contact-f7.jpg`
  - `captures/movement-play-proof-r2-pass2/11-pickaxe-contact/f04-pick-follow-f12.jpg`
  - `captures/movement-play-proof-r2-pass2/11-pickaxe-contact/f05-pick-rest.jpg`

## Measured checks (target beside measured)

| check | target | measured | result |
| --- | --- | --- | --- |
| no white bloom | no white HG_HitFlash ball or glow | fx [] in all samples; hitFlashSeen 1, hitFlashActive 0; no white ball or glow halo in frames; bright white scene overexposure remains (see readability) | PASS |
| body facing dot near goal and aim > 0.9 | facing dot near goal, aim > 0.9 | facingDotSeam 0.9617 and camAimDotSeam 0.9617 at start/contact/follow/rest; pre-swing -0.1592 before first click; server log facing 0.94 | PASS |
| pick head near stock-rig model | 2.99 above sole / 1.91 aheadT / 2.60 aheadF (near) | 3.259 above sole / 1.7185 aheadT / 2.6526 aheadF; diffs +0.269 / -0.191 / +0.053 (within +/-0.30) | PASS |
| pick head clip row 7 targets (runbook) | +0.64 +/-0.15 above sole; +2.87 +/-0.15 ahead of hip | 3.259 above sole; 1.7185 aheadT (2.6526 aheadF); fails old clip row 7 targets; R6-ACCEPTANCE rows 7 and 10 stay OPEN | FAIL |
| seam distance at contact | clearly closer than old 5.40, crack appears on seam face | 2.7881 studs to nearest seam point, 2.8776 to face plane; seam state INTACT -> CRACKED; crack not readable in frames (see readability) | PASS |
| grip | Right Arm -> Handle; fist-to-handle constant 1.398 in all five samples | Right Arm -> Handle; 1.3981, 1.398, 1.398, 1.398, 1.3979, 1.398 across pre/start/raise/contact/follow/rest; gripOk true | PASS |
| head up | pick head above fist in all five samples, shaft upright in fist | headAboveHand 2.2450-2.7879 pre-follow, 1.5505 at contact; all positive; handle upAngle 26.1-61.38 deg | PASS |
| timing and one hit at frame 7 | contact frame 7 at 0.2333 s; one click one hit; MineStr 0->1; INTACT->CRACKED; LastRefusal empty | frameNow 7, impactFrame 7, impactAt 0.233333 s, contactFrame 7; server MineStr 0->1, Stage INTACT->CRACKED, LastRefusal empty; one [Mining] swing 1/3 line; one [Swing] click 1/3 start/ended | PASS |
| duplicate click ignored | duplicate click ignored; one hit per click | 5 ignored lines total; main-swing duplicates ignored at cooldown 0.90 / 0.57 / 0.57 s; one hit per accepted click | PASS |
| shoulder pose at frames 4 / 7 / 12 | pitch +60/-30/-30; roll 0/-40/0; HG_SwingElbow -45, HG_SwingWrist +10, HG_SwingRootTwist +30 at contact; cleared at rest | raise f4 pitch 60 roll 0; contact f7 pitch -30 roll -40, elbow -45, wrist 10, rootTwist 30, rootPitch 8; follow f12 pitch -30 roll 0 elbow -65 wrist 16; rest attributes nil/cleared, done true | PASS |
| respawn / re-equip | respawn and re-equip keep tool, grip and frame 7 hit | respawn auto-equipped already|Wood Pickaxe|wood, grip ok, click contact frame 7 MineStr 1->2 CHIPPED; unequip then re-equip equipped|Wood Pickaxe|wood, grip ok, click contact frame 7 MineStr 2->3 BROKEN, Spent true, core pops, seam broke in 3 hits | PASS |
| frame readability | pick head, fist, hip line and seam hit point readable; crack appears on seam face | no white hit-flash ball/glow, but bright white scene overexposes pickaxe, pick head, fist, hip line and seam hit point; not readable in stills; crack not visible in frames | FAIL |

## What the frames and readings show

- No white hit-flash ball or glow halo in the frames; fx [] and hitFlashActive 0 in all samples.
- Body faces the camera aim at swing start: facingDotSeam 0.9617 and camAimDotSeam 0.9617 at start/contact/follow/rest.
- Pick head at contact is 3.259 above sole, 1.7185 aheadT, 2.6526 aheadF; near the stock-rig model 2.99/1.91/2.60, but not the old clip row 7 targets +0.64/+2.87.
- Grip stays 1.398 studs and the pick head stays above the fist in every sample.
- Contact happened at frame 7, 0.2333 s; one click made one hit: MineStr 0->1, INTACT->CRACKED, LastRefusal empty; duplicate clicks ignored.
- Respawn auto-equipped the pickaxe and hit at frame 7 (MineStr 1->2 CHIPPED); re-equip kept grip and hit at frame 7 (MineStr 2->3 BROKEN, core pops, seam broke in 3 hits).
- Frames still have bright white scene overexposure; pickaxe, pick head, fist, hip line and seam hit point are not readable in the stills.

## What was not seen

- Old clip row 7 targets (+0.64 above sole, +2.87 ahead of hip); measured 3.259 / 1.7185.
- A readable view of the pickaxe, pick head, fist, hip line and seam hit point in the frames; crack not visible in stills.

## Result

**FAIL** - Hit path, no white bloom, facing, stock-rig near-model, seam distance, grip, head up, frame 7 timing, duplicate-click ignore, shoulder pose and respawn/re-equip pass. Old clip row 7 targets fail (3.259 vs +0.64 above sole; 1.7185 vs +2.87 aheadT) and frames are not readable, so R6-ACCEPTANCE rows 7 and 10 stay OPEN. Stock-rig near-model diffs are +0.269 / -0.191 / +0.053. Seam distance 2.788 is closer than old 5.40; state is CRACKED but crack is not readable in frames.

Local data: `captures/movement-play-proof-r2-pass2/probe.txt` (4113 rows), `captures/movement-play-proof-r2-pass2/console.txt`, `captures/movement-play-proof-r2-pass2/run.json`; frames local only, not committed.
