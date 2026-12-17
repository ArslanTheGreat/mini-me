# Movement Play proof R2 pass 4 - one real Studio Play pass

- **Commit tested:** `358b5149f87fd517999b71f2e3fe9713127a5d8d` (`358b5149`)
- **Place:** HidDen Gems [BETA] (PlaceId 102583151469622, GameId 10783977372)
- **PlaceVersion:** before **755**, Play server reports **0**, after **755**
- **Studio owner chat:** BUCK. Lock released by PARTNER (Buffy) at 2026-12-17 06:25 UTC (00:25 Central) before this pass; round 14 closed at 06:36 UTC (00:36 Central) with BETA saved v794, published stays v681. `SAVE-LOCK.md` was not edited; its SHA-256 was unchanged before and after the pass (`3f6c245b2bc4...`). Studio was in Edit before and after; Play started and stopped by the proof run only. No save, no publish, no lock edit, no game source edit.
- **Play pass:** 1 completed Play pass; 11 shots x 5 frames = 55 frames; timeouts 0; **console errors 0** (297 console lines).
- **No save, no publish, no lock edit, no game source edit.**
- **Source note:** Local main 358b5149 (origin/main at pass start; synced to Studio Edit before the run, 32 proof modules identical, all same=True). Game source at test time = 358b5149. origin/main at proof write was d7121904 (newer TEST ONLY rounds landed after the pass). This proof covers 358b5149 only.
- **Boot note:** The MovePose if-expression syntax error from pass 17 rounds 03/04 (which broke client movement boot and invalidated the first pass 4 run) was fixed in 358b5149 before this pass; Studio Play booted clean (HG_LinkErr nil, HG_MoveStage 4, [Move] state ready, watching Mundane_Lion, 0 console errors).
- **Gait R3 note:** The Gait R3 fix (7aef911e: gear-locked stride, torso-compensated hips, restore grace and 0.45 s sprint ease) is on main at 358b5149; this pass re-measures the pass 2/3 failures with R3 on main.
- **Date (UTC):** 2026-12-17T06:54:10Z to 2026-12-17T06:57:13Z (Central: 2026-12-17 00:54 to 00:57 CST)
- **Frames root:** `captures/movement-play-proof-r2-pass4/` (frames local only, not committed).

## Results by shot

| shot | folder | result | key measured numbers |
| --- | --- | --- | --- |
| 01-camera | `captures/movement-play-proof-r2-pass4/01-camera` | **PASS** | nameplate out; body in frame; all 5 modes seen |
| 02-vertical-camera | `captures/movement-play-proof-r2-pass4/02-vertical-camera` | **PASS** | W forward / S back / A left / D right; stride inactive A/D; speed 18.17, 18.15, 18.16, 18.16 |
| 03-walk-gait | `captures/movement-play-proof-r2-pass4/03-walk-gait` | **FAIL** | speed 18.15 pass; planted 0.584 fail; slide 0.0338 fail; contact 2.071 pass; sole 1.201 fail high; cadence attr 4.43 pass / phase 4.191 |
| 04-sprint-gait | `captures/movement-play-proof-r2-pass4/04-sprint-gait` | **FAIL** | samples 26.04,26.04,26.02,26.00,25.96,26.08,26.03,25.59 pass; held 7.983 s; start ease fail; planted 0.643 fail; slide 0.0363 fail; contact 2.514 pass; sole 1.204 fail high; cadence 5.38 fail high / phase 5.248 pass |
| 05-rotated-camera | `captures/movement-play-proof-r2-pass4/05-rotated-camera` | **FAIL** | rows match yaw90 pass; contact W 2.568 fail (attr 2.04 pass) / S 1.613 pass / WA 1.892 pass / SA 1.568 pass; heading agree |
| 06-back | `captures/movement-play-proof-r2-pass4/06-back` | **FAIL** | speed 18.01 pass; reversal pass; back row pass; contact 1.495 pass; cadence attr 6.12 fail high / phase 5.657 fail low; walkReverse -1.230 pass; slide 0.0487 fail |
| 07-back-diagonal | `captures/movement-play-proof-r2-pass4/07-back-diagonal` | **FAIL** | rows/0.80 pass; walk contact 1.562 pass; backward sprint blocked; walk cadence 5.92 fail high / phase 5.053 fail low; lateral planted drift 0.017/0.000/0.020 studs pass; planted slide 0.0150/0.0000/0.0141 pass |
| 08-strafe | `captures/movement-play-proof-r2-pass4/08-strafe` | **PASS** | stride inactive pass; left/right pass; speed 18.04-18.07-18.09-18.09 pass; lean to 3.7, roll 5.0, bank 0 pass; stand clean |
| 09-stride-pop | `captures/movement-play-proof-r2-pass4/09-stride-pop` | **FAIL** | row-change dL 0.603/0.448 to S, 1.382/0.728 to SA vs recorded 0.255/0.204 fail; phase continuous; pose holds; reads normal |
| 10-heading-lag | `captures/movement-play-proof-r2-pass4/10-heading-lag` | **PASS** | 0 disagree rows at 30 Hz; both switch same probe row; steady agree |
| 11-pickaxe-contact | `captures/movement-play-proof-r2-pass4/11-pickaxe-contact` | **FAIL** | no white bloom + exposure fix pass (luma mean 122-124, 0.0% >=245); facing 0.9617 pass; first-swing pose fail (4.8943/-0.0804/0.9705 vs stock-rig 2.99/1.91/2.60; shoulderBaseC0 rz 2.506 vs rest -85.570); respawn swing pass (3.0740/1.8022/2.6153); re-equip swing fail; old clip row 7 fail; grip 1.398 pass; head up fail (raise -0.9275); frame 7 hit pass; duplicate ignored pass; respawn/re-equip pass; frames not readable fail |

## Pickaxe hit check

- No white bloom and exposure fix: `fx []` in all samples, `hitFlashActive 0`; proof camera grade (Brightness -0.22, Contrast 0.12, Saturation -0.05; Bloom 0.06, Threshold 1.8) brought stills to luma mean 122-124 with 0.0% pixels >=245 (pass 3: mean 167-170, 24.5-26.1%).
- Body faces camera aim: `facingDotSeam 0.9617`, `camAimDotSeam 0.9617` at start/contact/follow/rest; pre-swing -0.1662 before first click.
- First swing pose is WRONG: `shoulderBaseC0` captured at swing start has rz 2.506 vs rest -85.570 (~88 deg rotated), so contact pick head is 4.8943 above sole / -0.0804 aheadT / 0.9705 aheadF vs stock-rig model 2.99/1.91/2.60 (diffs +1.904 / -1.990 / -1.630); raise_f4 headAboveHand -0.9275; contact upAngle 32.5 deg.
- Respawn swing is CORRECT: contact 3.0740 above sole / 1.8022 aheadT / 2.6153 aheadF (diffs +0.084 / -0.108 / +0.015), headAboveHand 0.8487, upAngle 75.9 deg. Re-equip swing is WRONG again (5.2173 / -0.0318 / 1.0524, upAngle 31.2 deg); pass 3 re-equip had the same wrong pose (5.2744 / -0.0305).
- Pick head stayed 4.2196 studs from the nearest seam point / 5.0532 from the face plane at contact (pass 3: 2.9257 / 2.9304); state still went INTACT -> CRACKED because the hit is stat-driven; crack not readable in frames.
- Grip Right Arm -> Handle, fist-to-handle 1.398 constant; head above hand -0.9275 to 2.7338 (negative at raise_f4); handle upAngle 23.8-74.7 deg.
- One hit at frame 7 (0.2333 s): server `MineStr 0 -> 1`, Stage `INTACT -> CRACKED`, `LastRefusal` empty; duplicate clicks ignored at cooldown 0.90 / 0.55 / 0.55 / 0.90 / 0.90 s; one hit per accepted click.
- Respawn auto-equipped `already|Wood Pickaxe|wood`, grip ok, contact frame 7 `MineStr 1 -> 2` CHIPPED. Re-equip `equipped|Wood Pickaxe|wood`, grip ok, contact frame 7 `MineStr 2 -> 3` BROKEN, Spent true, core pops, seam broke in 3 hits.
- Frames still not readable: body is a black silhouette; pickaxe readable only in f02 as a vertical white stick with head at bottom (wrong raise plane); f01/f03/f04/f05 pickaxe mostly hidden/white-on-white; pick head, fist, hip line and seam hit point not readable; crack not visible.

## Gait R3 re-measure: pass 2 vs pass 3 vs pass 4 (R3 on main)

| item | target | pass 2 (8231eeb9) | pass 3 (6c924914, no R3) | pass 4 (358b5149, R3 on main) | status |
| --- | --- | --- | --- | --- | --- |
| walk planted slide | <= 0.02 step | 0.0413 fail | 0.0396 fail | 0.0338 fail | not fixed |
| sprint planted slide | <= 0.02 step | 0.0592 fail | 0.0722 fail | 0.0363 fail | lower, not fixed |
| back planted slide | <= 0.02 step | 0.0636 fail | 0.0729 fail | 0.0487 fail | lower, not fixed |
| walk planted share | >= 0.70 | - | 0.724 pass | 0.584 fail | regressed this run |
| sprint planted share | >= 0.70 | - | 0.940 pass | 0.643 fail | regressed this run |
| walk swing sole | 0.88-1.18 | - | 0.978 pass | 1.201 fail (high) | regressed this run |
| walk cadence attr | 4.3-4.5 | 4.23 fail | 4.59 fail (high); phase 4.295 pass | 4.43 pass; phase 4.191 | in band this run (jitter) |
| sprint cadence attr | 5.0-5.3 | 5.47 fail | 5.29 pass; phase 5.232 pass | 5.38 fail (high); phase 5.248 pass | not fixed (jitter) |
| back cadence attr | 5.7-6.1 | 5.60 fail | 6.22 fail (high); phase 5.656 fail (low) | 6.12 fail (high); phase 5.657 fail (low) | not fixed |
| back diagonal walk cadence attr | 5.3-5.7 | 5.95 fail | 5.69 pass; phase 5.363 pass | 5.92 fail (high); phase 5.053 fail (low) | not fixed (jitter) |
| sprint start ease | 0.45 s | ~0.13-0.17 s fail | first move 0.135 s, 26 by 0.168 s fail | first move 0.134 s, 26 by 0.167 s fail | not fixed |
| sprint contact | 2.35-2.67 | 2.331 fail | 2.265 fail (attr 2.51) | 2.514 pass (attr 2.51) | in band this run |
| sprint sole | 0.88-1.18 | 0.848 fail | 0.873 fail (low) | 1.204 fail (high) | not fixed (moved high) |
| shot 05 W contact | 1.89-2.19 | - | attr 2.12 pass (n 0) | 2.568 fail (n 1; attr 2.04 pass) | new fail this run |
| shot 05 W+A contact | 1.788-2.088 | 1.704 fail | 1.989 pass | 1.892 pass | in band this run |
| shot 05 S+A contact | 1.482-1.782 | 1.804 fail | 1.624 pass | 1.568 pass | in band this run |
| shot 06 back contact | 1.38-1.68 | - | 1.536 pass | 1.495 pass | pass |
| shot 07 walk contact | 1.482-1.782 | - | 1.814 fail | 1.562 pass | in band this run |
| shot 07 lateral planted drift | <= 0.02 studs | - | 0.026/0.032/0.054 fail | 0.017/0.000/0.020 pass | in band this run |
| shot 09 row-change jump to S | recorded 0.255 | 1.018/1.076 fail | dL 0.621 / dR 0.033 fail | dL 0.603 / dR 0.448 fail | not fixed |
| shot 09 row-change jump to SA | recorded 0.204 | 0.618/0.558 fail | dL 0.717 / dR 0.678 fail | dL 1.382 / dR 0.728 fail | not fixed |
| shot 11 stills | readable, not overexposed | overexposed (mean ~168) fail | overexposed (mean 167-170, 24.5-26.1% >=245) fail | luma mean 122-124, 0.0% >=245 (exposure fixed); pickaxe still white-on-white in 4 of 5 frames | exposure fixed, readability fail |
| shot 11 first-swing pose | stock-rig near model | pass (2.73/1.79/2.61) | pass (2.73/1.79/2.61) | 4.894/-0.080/0.971 fail (shoulderBaseC0 rotated ~88 deg) | regressed this run |
| shot 11 respawn swing | stock-rig near model | - | pass | 3.074/1.802/2.615 pass | pass |
| shot 11 re-equip swing | stock-rig near model | - | fail (5.2744/-0.0305) | 5.217/-0.032/1.052 fail | not fixed (pre-existing) |

## Deviations and notes

- Scripted proof camera used for all movement shots (same rig as pass 2). Side-on 90-degree locked camera is not reachable under camera-relative controls; forward shots used a hip-height rear-quarter follow, strafe a behind-body view, vertical shot a straight-down pole camera, rotated-camera shot a proof-camera yaw change (+90 deg) rather than a right-stick turn.
- Shot 07 backward sprint is blocked by `PlayerMoves` (`MoveDirection:Dot(camera.LookVector) <= -0.2`); Shift+S+A and Shift+S+D stayed at walk 18 with `HG_Sprint = 0` and poseSprint max 0.00.
- Gait contact separation uses foot points projected on travel at near-contact phase (<=0.02 cycle from 0 or 0.5); `strideSep` attribute median is reported beside it. Walk 2.071 (attr 2.04), sprint 2.514 (attr 2.51), back 1.495 (attr 1.53), back diagonal walk 1.562 (attr 1.63, n 1), shot 05 W 2.568 (attr 2.04, n 1).
- Cadence is volatile between passes because `MoveStride` uses instantaneous root-delta speed for stride/cadence: walk attr 4.43 (phase 4.191), sprint 5.38 (phase 5.248), back 6.12 (phase 5.657), back-diagonal walk 5.92 (phase 5.053). Reported, not fixed.
- Planted slide fails walk 0.0338, sprint 0.0363, back 0.0487 of a step (target <=0.02). Planted share: walk 0.584, sprint 0.643, back 0.692 (below 0.70); back-diagonal 0.579 / 0.600 / 0.647. Shot 07 back-diagonal planted slide passes (0.0150 / 0.0000 / 0.0141) and planted-run lateral drift passes (0.017 / 0.000 / 0.020 studs).
- Shot 04 sprint speed hold passes all 8 per-second samples; `HG_Sprint` holds 7.983 s; speed drops below 25 at +8.084 s. No 29 overshoot: humanoid max 26.0, poseSpeed max 26.6.
- Shot 05: W+A and S+A contacts are in band this pass (1.892 / 1.568) where pass 2 failed (1.704 / 1.804); W has one near-contact sample 2.568, above the 2.19 band, while its strideSep attr 2.04 is in band, so W contact fails. W+A and S+A each carry one trailing transition row.
- Shot 09 row-change foot offset jump is dL 0.603 / dR 0.448 to S and dL 1.382 / dR 0.728 to SA (pass 3: 0.621/0.033 and 0.717/0.678; pass 2: 1.018/1.076 and 0.618/0.558); phase is continuous (max delta 0.220 vs steady 0.278; 0.243 vs steady 0.243), body pose holds, frames read normal. Strict numeric fail against the recorded 0.255/0.204, no visible snap or pose break.
- Shot 11: exposure fix works on the numbers (luma mean 122-124, 0.0% >=245) and no white bloom, but the body is a black silhouette and the pickaxe is white-on-white in 4 of 5 frames, so frames still fail readability. First-swing pose fails because `PickaxeSwing.playR6` uses `anchors[character]` captured at equip and the captured Right Shoulder C0 was rotated ~88 deg (rz 2.506 vs rest -85.570); the respawn swing (fresh character) is correct; re-equip repeats the wrong pose and pass 3 re-equip had the same wrong pose. Pick head near stock-rig model fails on the first swing, old clip row 7 targets fail, seam distance 4.2196 nearest / 5.0532 face is not clearly closer, crack not readable; R6-ACCEPTANCE rows 7 and 10 stay OPEN.
- Gait R3 is on main at 358b5149 (7aef911e); origin/main was d7121904 at proof write; this proof covers 358b5149 only.
- Shot results: 4 pass, 7 fail (01-camera, 02-vertical-camera, 08-strafe, 10-heading-lag pass).

## Local data

- `captures/movement-play-proof-r2-pass4/probe.txt` (4209 rows), `captures/movement-play-proof-r2-pass4/console.txt` (297 lines, 0 errors), `captures/movement-play-proof-r2-pass4/run.json`, `captures/movement-play-proof-r2-pass4/analysis.json`.
