# Movement Play proof R2 pass 3 - one real Studio Play pass

- **Commit tested:** `6c92491447749be1d984b1f900aacb5591317c07` (`6c924914`)
- **Place:** HidDen Gems [BETA] (PlaceId 102583151469622, GameId 10783977372)
- **PlaceVersion:** before **755**, Play server reports **0**, after **755**
- **Studio owner chat:** BUCK. Lock held by PARTNER (Buffy) (round 14, since 2026-12-17 04:02 UTC) at pass start, not edited; `SAVE-LOCK.md` SHA-256 unchanged before and after the pass (`843b1d41b4828fbccff7ef4f84b6602e8f031dc831ac6d5b75f81996c3df8851`). PARTNER released the lock at 2026-12-17 06:25 UTC (00:25 Central) during the pass and round 14 closed at 06:36 UTC (00:36 Central) with BETA saved v794; this run did not save or publish. Studio was in Edit before and after; Play started and stopped by the proof run only.
- **Play pass:** 1 completed Play pass; 11 shots x 5 frames = 55 frames; timeouts 0; **console errors 0** (306 console lines).
- **No save, no publish, no lock edit, no game source edit.**
- **Source note:** Local main 6c924914 (origin/main 01135f43 + the pass 2 proof record commit) synced to Studio Edit before the run (32 proof modules identical, all same=True). Game source at test time = origin/main 01135f43. origin/main at proof write was 709539da (newer TEST ONLY guard rounds landed during or after the pass). This proof covers 6c924914 only.
- **Rebase note:** the Play pass ran with local main `6c924914` (origin/main `01135f43` + the pass 2 proof record commit). Before push that record commit was rebased onto newer origin/main as `71f2eff2`; the game source at test time is origin/main `01135f43`.
- **Gait R3 note:** the Gait R3 fix list (planted slide, cadence, sprint ease/contact/sole, shot 05/09, shot 11 overexposure) is **not** on main at 6c924914; this pass re-measures those failures on current main and none of those items is fixed in code yet.
- **Date (UTC):** 2026-12-17T06:23:49Z to 2026-12-17T06:26:52Z
- **Frames root:** `captures/movement-play-proof-r2-pass3/` (frames local only, not committed).

## Results by shot

| shot | folder | result | key measured numbers |
| --- | --- | --- | --- |
| 01-camera | `captures/movement-play-proof-r2-pass3/01-camera` | **PASS** | nameplate out; body in frame; all 5 modes seen |
| 02-vertical-camera | `captures/movement-play-proof-r2-pass3/02-vertical-camera` | **PASS** | W forward / S back / A left / D right; stride inactive A/D; speed 18.14, 18.10, 18.18, 18.17 |
| 03-walk-gait | `captures/movement-play-proof-r2-pass3/03-walk-gait` | **FAIL** | speed 18.19 pass; planted 0.724 pass; slide 0.0396 fail; contact 2.036 pass; sole 0.978 pass; cadence attr 4.59 fail / phase 4.295 |
| 04-sprint-gait | `captures/movement-play-proof-r2-pass3/04-sprint-gait` | **FAIL** | samples 25.99,26.02,26.03,26.01,25.93,26.02,26.14,25.66 pass; held 7.999 s; start ease fail; planted 0.940 pass; slide 0.0722 fail; contact 2.265 fail; sole 0.873 fail; cadence 5.29 pass |
| 05-rotated-camera | `captures/movement-play-proof-r2-pass3/05-rotated-camera` | **PASS** | rows match yaw90 pass; contact W attr 2.12 pass / S 1.457 pass / WA 1.989 pass / SA 1.624 pass; heading agree |
| 06-back | `captures/movement-play-proof-r2-pass3/06-back` | **FAIL** | speed 18.19 pass; reversal pass; back row pass; contact 1.536 pass; cadence attr 6.22 fail / phase 5.656 fail; walkReverse -1.235 pass; slide 0.0729 fail |
| 07-back-diagonal | `captures/movement-play-proof-r2-pass3/07-back-diagonal` | **FAIL** | rows/0.80 pass; walk contact 1.814 fail; backward sprint blocked; walk cadence 5.69 pass; lateral planted drift 0.026/0.032/0.054 studs fail |
| 08-strafe | `captures/movement-play-proof-r2-pass3/08-strafe` | **PASS** | stride inactive pass; left/right pass; speed 18.13-18.19-18.22-18.24 pass; lean to 5.3, roll 5.0, bank 0 pass; stand clean |
| 09-stride-pop | `captures/movement-play-proof-r2-pass3/09-stride-pop` | **FAIL** | row-change dL 0.621/0.033 to S, 0.717/0.678 to SA vs recorded 0.255/0.204 fail; below pass 2 1.018/1.076 and 0.618/0.558; phase continuous; pose holds; reads normal |
| 10-heading-lag | `captures/movement-play-proof-r2-pass3/10-heading-lag` | **PASS** | 0 disagree rows at 30 Hz; both switch same probe row; steady agree |
| 11-pickaxe-contact | `captures/movement-play-proof-r2-pass3/11-pickaxe-contact` | **FAIL** | no white bloom pass; facing 0.9617 pass; stock-rig near model 2.7325/1.7915/2.6137 pass; old clip row 7 fail; seam 2.926 pass; grip 1.398 pass; head up pass; frame 7 hit pass; duplicate ignored pass; respawn/re-equip pass; frames not readable fail (luma mean 167-170, 24.5-26.1% >=245) |

## Pickaxe hit check

- No white bloom: `fx []` in all samples, `hitFlashActive 0`, no white hit-flash ball or glow halo in frames. Bright white scene overexposure remains (stills luma mean 167-170, 24.5-26.1% pixels >=245).
- Body faces camera aim: `facingDotSeam 0.9617`, `camAimDotSeam 0.9617` at start/contact/follow/rest; pre-swing -0.1648 before first click.
- Pick head at contact: 2.7325 above sole / 1.7915 aheadT / 2.6137 aheadF; near stock-rig model 2.99/1.91/2.60 (diffs -0.258 / -0.118 / +0.014). Old clip row 7 targets +0.64/+2.87 fail, so R6-ACCEPTANCE rows 7 and 10 stay OPEN.
- Seam distance 2.9257 nearest / 2.9304 face (closer than old 5.40); state INTACT -> CRACKED; crack not readable in frames.
- Grip Right Arm -> Handle, fist-to-handle 1.398 constant; head above hand 0.870-2.849; handle upAngle 18.3-75.5 deg.
- One hit at frame 7 (0.2333 s): server `MineStr 0 -> 1`, Stage `INTACT -> CRACKED`, `LastRefusal` empty; duplicate clicks ignored at cooldown 0.90 / 0.55 / 0.55 / 0.90 / 0.90 s; one hit per accepted click.
- Respawn auto-equipped `already|Wood Pickaxe|wood`, grip ok, contact frame 7 `MineStr 1 -> 2` CHIPPED. Re-equip `equipped|Wood Pickaxe|wood`, grip ok, contact frame 7 `MineStr 2 -> 3` BROKEN, Spent true, core pops, seam broke in 3 hits.
- Frames still overexpose the pickaxe, pick head, fist, hip line and seam hit point; readability fails.

## Gait R3 re-measure against pass 2

| item | target | pass 2 (8231eeb9) | pass 3 (6c924914) | status |
| --- | --- | --- | --- | --- |
| walk planted slide | <= 0.02 step | 0.0413 fail | 0.0396 fail | not fixed |
| sprint planted slide | <= 0.02 step | 0.0592 fail | 0.0722 fail | not fixed |
| back planted slide | <= 0.02 step | 0.0636 fail | 0.0729 fail | not fixed |
| walk cadence attr | 4.3-4.5 | 4.23 fail | 4.59 fail (high); phase 4.295 pass | not fixed (moved high) |
| sprint cadence attr | 5.0-5.3 | 5.47 fail | 5.29 pass; phase 5.232 pass | this run in band (jitter) |
| back cadence attr | 5.7-6.1 | 5.60 fail | 6.22 fail (high); phase 5.656 fail (low) | not fixed (moved high) |
| back diagonal walk cadence attr | 5.3-5.7 | 5.95 fail | 5.69 pass; phase 5.363 pass | this run in band |
| sprint start ease | 0.45 s | ~0.13-0.17 s fail | first move 0.135 s, 26 by 0.168 s fail | not fixed |
| sprint contact | 2.35-2.67 | 2.331 fail | 2.265 fail (attr 2.51) | not fixed |
| sprint sole | 0.88-1.18 | 0.848 fail | 0.873 fail | not fixed |
| shot 05 W+A contact | 1.788-2.088 | 1.704 fail | 1.989 pass | in band this run (jitter) |
| shot 05 S+A contact | 1.482-1.782 | 1.804 fail | 1.624 pass | in band this run (jitter) |
| shot 09 row-change jump to S | recorded 0.255 | 1.018/1.076 fail | dL 0.621 / dR 0.033 fail | lower, not fixed |
| shot 09 row-change jump to SA | recorded 0.204 | 0.618/0.558 fail | dL 0.717 / dR 0.678 fail | lower, not fixed |
| shot 11 stills | readable, not overexposed | overexposed (mean ~168) fail | overexposed (mean 167-170, 24.5-26.1% >=245) fail | not fixed |

## Deviations and notes

- Scripted proof camera used for all movement shots (same rig as pass 2). Side-on 90-degree locked camera is not reachable under camera-relative controls; forward shots used a hip-height rear-quarter follow, strafe a behind-body view, vertical shot a straight-down pole camera, rotated-camera shot a proof-camera yaw change (+90 deg) rather than a right-stick turn.
- Shot 07 backward sprint is blocked by `PlayerMoves` (`MoveDirection:Dot(camera.LookVector) <= -0.2`); Shift+S+A and Shift+S+D stayed at walk 18 with `HG_Sprint = 0` and poseSprint max 0.08.
- Gait contact separation uses foot points projected on travel at near-contact phase (<=0.02 cycle from 0 or 0.5); `strideSep` attribute median is reported beside it. Walk 2.036 (attr 2.06), sprint 2.265 (attr 2.51), back 1.536 (attr 1.56), back diagonal walk 1.814 (attr 1.64, n 1).
- Cadence is volatile between passes because `MoveStride` uses instantaneous root-delta speed for stride/cadence: walk attr 4.59 (phase 4.295), sprint 5.29 (phase 5.232), back 6.22 (phase 5.656), back-diagonal walk 5.69 (phase 5.363). Reported, not fixed.
- Planted slide fails walk 0.0396, sprint 0.0722, back 0.0729 of a step (target <=0.02). Planted share: walk 0.724, sprint 0.940, back 0.608 (below 0.70); back-diagonal 0.750 / 0.733 / 0.562.
- Shot 04 sprint speed hold passes all 8 per-second samples; `HG_Sprint` holds 7.999 s; speed drops below 25 at +8.100 s. No 29 overshoot: humanoid max 26.0, poseSpeed max 27.9.
- Shot 05: W+A and S+A contacts are in band this pass (1.989 / 1.624) where pass 2 failed (1.704 / 1.804); W has no near-contact sample and its strideSep attr 2.12 is in band. W+A and S+A each carry one trailing transition row.
- Shot 09 row-change foot offset jump is dL 0.621 / dR 0.033 to S and dL 0.717 / dR 0.678 to SA (pass 2: 1.018/1.076 and 0.618/0.558); phase is continuous (max delta 0.222 vs steady 0.320; 0.213 vs steady 0.344), body pose holds, frames read normal. Strict numeric fail against the recorded 0.255/0.204, no visible snap or pose break.
- Shot 11 frames have no white hit-flash ball/glow, but bright white scene overexposure still hides the pickaxe, pick head, fist, hip line and seam hit point. Pick head near stock-rig model passes; old clip row 7 targets fail; R6-ACCEPTANCE rows 7 and 10 stay OPEN.
- Gait R3 is not on main at 6c924914; origin/main was 709539da at proof write; this proof covers 6c924914 only.
- Shot results: 5 pass, 6 fail (01-camera, 02-vertical-camera, 05-rotated-camera, 08-strafe, 10-heading-lag).

## Local data

- `captures/movement-play-proof-r2-pass3/probe.txt` (4218 rows), `captures/movement-play-proof-r2-pass3/console.txt` (306 lines, 0 errors), `captures/movement-play-proof-r2-pass3/run.json`, `captures/movement-play-proof-r2-pass3/analysis.json`.
