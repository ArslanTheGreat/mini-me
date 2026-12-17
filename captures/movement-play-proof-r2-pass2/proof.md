# Movement Play proof R2 pass 2 - one real Studio Play pass

- **Commit tested:** `8231eeb992254af0b1854144c4d639568fd9229d` (`8231eeb9`)
- **Place:** HidDen Gems [BETA] (PlaceId 102583151469622, GameId 10783977372)
- **PlaceVersion:** before **755**, Play server reports **0**, after **755**
- **Studio owner chat:** BUCK. Lock held by PARTNER (Buffy), not edited; `SAVE-LOCK.md` SHA-256 unchanged (`843b1d41b4828fbccff7ef4f84b6602e8f031dc831ac6d5b75f81996c3df8851`).
- **Play pass:** 1 completed Play pass; 11 shots x 5 frames = 55 frames; timeouts 0; **console errors 0** (295 console lines).
- **No save, no publish, no lock edit, no game source edit.**
- **Source note:** Local HEAD 8231eeb9 synced to Studio Edit before the run (32 proof modules identical). origin/main was still 8231eeb9 at proof write. This proof covers 8231eeb9 only.
- **Frames root:** `captures/movement-play-proof-r2-pass2/` (frames local only, not committed).

## Results by shot

| shot | folder | result | key measured numbers |
| --- | --- | --- | --- |
| 01-camera | `captures/movement-play-proof-r2-pass2/01-camera` | **PASS** | nameplate out all 5; body in frame all 5; all 5 modes seen |
| 02-vertical-camera | `captures/movement-play-proof-r2-pass2/02-vertical-camera` | **PASS** | W forward / S back / A left / D right; stride inactive A/D; speed 18.03-18.23 |
| 03-walk-gait | `captures/movement-play-proof-r2-pass2/03-walk-gait` | **FAIL** | speed 18.01 pass; planted 0.703 pass; slide 0.0413 fail; contact 1.997 pass; sole 0.994 pass; cadence 4.23 fail |
| 04-sprint-gait | `captures/movement-play-proof-r2-pass2/04-sprint-gait` | **FAIL** | samples 26.01,25.98,26.03,26.00,26.01,26.04,26.06,25.81 pass; held 8.016 s; start ease fail; planted 0.915 pass; slide 0.0592 fail; contact 2.331 fail; sole 0.848 fail; cadence 5.47 fail |
| 05-rotated-camera | `captures/movement-play-proof-r2-pass2/05-rotated-camera` | **FAIL** | rows match yaw90 pass; contact W 2.036 pass / S 1.622 pass / WA 1.704 fail / SA 1.804 fail; heading agree |
| 06-back | `captures/movement-play-proof-r2-pass2/06-back` | **FAIL** | speed 18.09 pass; reversal pass; back row pass; contact 1.560 pass; cadence 5.60 fail; walkReverse -1.225 pass; slide 0.0636 fail |
| 07-back-diagonal | `captures/movement-play-proof-r2-pass2/07-back-diagonal` | **FAIL** | rows/0.80 pass; walk contact 1.581 pass; backward sprint blocked; cadence walk 5.95 fail; lateral planted drift 0.003/0.040/0.023 studs fail |
| 08-strafe | `captures/movement-play-proof-r2-pass2/08-strafe` | **PASS** | stride inactive pass; left/right pass; speed 18.09-18.19 pass; lean 3.4-3.5, roll 5.0, bank 0 pass; stand clean |
| 09-stride-pop | `captures/movement-play-proof-r2-pass2/09-stride-pop` | **FAIL** | raw jump 1.018/1.076 to S, 0.618/0.558 to SA vs recorded 0.255/0.204 fail; below old 1.29/0.85; phase continuous; pose holds; reads normal |
| 10-heading-lag | `captures/movement-play-proof-r2-pass2/10-heading-lag` | **PASS** | 0 disagree rows at 30 Hz; both switch same probe row; steady agree |
| 11-pickaxe-contact | `captures/movement-play-proof-r2-pass2/11-pickaxe-contact` | **FAIL** | no white bloom pass; facing 0.9617 pass; stock-rig near model 3.259/1.7185/2.6526 pass; old clip row 7 fail; seam 2.788 pass; grip 1.398 pass; head up pass; frame 7 hit pass; duplicate ignored pass; respawn/re-equip pass; frames not readable fail |

## Pickaxe hit check

- No white bloom: `fx []` in all samples, `hitFlashActive 0`, no white hit-flash ball or glow halo in frames. Bright white scene overexposure remains.
- Body faces camera aim: `facingDotSeam 0.9617`, `camAimDotSeam 0.9617` at start/contact/follow/rest; pre-swing -0.1592 before first click; server log facing 0.94.
- Pick head at contact: 3.259 above sole / 1.7185 aheadT / 2.6526 aheadF; near stock-rig model 2.99/1.91/2.60 (diffs +0.269 / -0.191 / +0.053). Old clip row 7 targets +0.64/+2.87 fail, so R6-ACCEPTANCE rows 7 and 10 stay OPEN.
- Seam distance 2.788 nearest / 2.878 face (closer than old 5.40); state INTACT -> CRACKED; crack not readable in frames.
- Grip Right Arm -> Handle, fist-to-handle 1.398 constant; head above hand 1.551-2.788; handle upAngle 26.1-61.38 deg.
- One hit at frame 7 (0.2333 s): server `MineStr 0 -> 1`, Stage `INTACT -> CRACKED`, `LastRefusal` empty; duplicate clicks ignored at cooldown 0.90/0.57/0.57 s; one hit per accepted click.
- Respawn auto-equipped `already|Wood Pickaxe|wood`, grip ok, contact frame 7 `MineStr 1 -> 2` CHIPPED. Re-equip `equipped|Wood Pickaxe|wood`, grip ok, contact frame 7 `MineStr 2 -> 3` BROKEN, Spent true, core pops, seam broke in 3 hits.
- Frames still overexpose the pickaxe, pick head, fist, hip line and seam hit point; readability fails.

## Deviations and notes

- Scripted proof camera used for all movement shots. Side-on 90-degree locked camera is not reachable under camera-relative controls; forward shots used a hip-height rear-quarter follow, strafe a behind-body view, vertical shot a straight-down pole camera, rotated-camera shot a proof-camera yaw change (+90 deg) rather than a right-stick turn.
- Shot 07 backward sprint is blocked by `PlayerMoves` (`MoveDirection:Dot(camera.LookVector) <= -0.2`); Shift+S+A and Shift+S+D stayed at walk 18 with `HG_Sprint = 0` and poseSprint max 0.05.
- Gait contact separation uses foot points projected on travel at near-contact phase (<=0.02 cycle from 0 or 0.5); `strideSep` attribute median is reported beside it. Walk 1.997 (attr 2.04), sprint 2.331 (attr 2.51), back 1.560 (attr 1.53), back diagonal walk 1.581 (attr 1.71).
- Cadence attribute fails walk 4.23, sprint 5.47, back 5.60 and back-diagonal walk 5.95; phase cadence is walk 4.235 fail, sprint 5.233 pass, back 5.647 fail, back-diagonal walk 5.182 pass. `MoveStride` uses instantaneous root-delta speed for stride/cadence, so Play render timing jitter moves it off band; reported, not fixed.
- Planted slide fails walk 0.0413, sprint 0.0592, back 0.0636 of a step (target <=0.02). Planted share passes walk 0.703, sprint 0.915, back 0.706; back-diagonal 0.688/0.75/0.562 recorded.
- Shot 04 sprint speed hold passes all 8 per-second samples; `HG_Sprint` holds 8.016 s; speed drops below 25 at +8.117 s. No 29 overshoot: humanoid max 26.0, poseSpeed max 27.8. Start ease is about 0.13-0.17 s, not 0.45 s.
- Shot 09 raw one-frame foot offset jump is 1.018/1.076 to S and 0.618/0.558 to SA, below old 1.29/0.85 but above recorded 0.255/0.204; phase is continuous (max delta 0.271 equals steady 0.271; 0.199 vs steady 0.202), body pose holds, frames read normal. Strict numeric fail, no visible snap or pose break.
- Shot 11 frames have no white hit-flash ball/glow, but bright white scene overexposure still hides the pickaxe, pick head, fist, hip line and seam hit point. Pick head near stock-rig model passes; old clip row 7 targets fail; R6-ACCEPTANCE rows 7 and 10 stay OPEN.
- origin/main was still `8231eeb9` at proof write; this proof covers `8231eeb9` only. No second Play pass was run.

## Local data

- `captures/movement-play-proof-r2-pass2/probe.txt` (4113 rows), `captures/movement-play-proof-r2-pass2/console.txt` (295 lines, 0 errors), `captures/movement-play-proof-r2-pass2/run.json`, `captures/movement-play-proof-r2-pass2/analysis.json`.
