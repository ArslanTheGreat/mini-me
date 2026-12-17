# Movement Play proof R2 - one real Studio Play pass

- **Commit tested:** `97a3d8bf52c737d2b67b8861423265e8c1d0c73b` (`97a3d8bf`)
- **Place:** HidDen Gems [BETA] (PlaceId 102583151469622, GameId 10783977372)
- **PlaceVersion:** before **755**, Play server reports **0**, after **755**
- **Studio owner chat:** BUCK. Lock held by PARTNER (Buffy), not edited; `SAVE-LOCK.md` SHA-256 unchanged.
- **Play pass:** 1 completed Play pass; 11 shots x 5 frames = 55 frames; timeouts 0; **console errors 0** (299 console lines).
- **No save, no publish, no lock edit, no game source edit.**
- **Source note:** Local HEAD 97a3d8bf synced to Studio Edit before the run (32 proof modules identical). origin/main moved to 5fd3aaea while the pass ran; this proof covers 97a3d8bf only.
- **Frames root:** `captures/movement-play-proof-r2/` (frames local only, not committed).

## Results by shot

| shot | folder | result | key measured numbers |
| --- | --- | --- | --- |
| 01-camera | `captures/movement-play-proof-r2/01-camera` | **PASS** | nameplate out all 5; body in frame all 5 |
| 02-vertical-camera | `captures/movement-play-proof-r2/02-vertical-camera` | **PASS** | W forward / S back / A left / D right; stride inactive A/D; speed 18.08-18.18 |
| 03-walk-gait | `captures/movement-play-proof-r2/03-walk-gait` | **FAIL** | speed 18.16 pass; planted 0.057 fail; contact 4.16 fail; sole 2.48 fail; cadence 4.34 pass |
| 04-sprint-gait | `captures/movement-play-proof-r2/04-sprint-gait` | **FAIL** | samples 26.54,25.91,26.02,25.98,26.01,26.09,26.01,25.76 fail first sample; held 7.94 s; planted 0.196 fail; contact 4.18 fail; sole 3.06 fail; cadence 5.16 pass |
| 05-rotated-camera | `captures/movement-play-proof-r2/05-rotated-camera` | **FAIL** | rows match yaw90 pass; contact W 4.10 / S 3.89 / WA 4.17 / SA 3.41 fail; heading agree |
| 06-back | `captures/movement-play-proof-r2/06-back` | **FAIL** | speed 17.99 pass; reversal pass; back row pass; cadence 5.72 pass; walkReverse -1.233 pass; contact 4.18 vs 1.53 fail |
| 07-back-diagonal | `captures/movement-play-proof-r2/07-back-diagonal` | **FAIL** | rows/0.80 pass; walk contact 3.41 vs 1.632 fail; backward sprint blocked (sprintAttr 0, speed 18); lateral slide 0.88-1.06 studs median/run |
| 08-strafe | `captures/movement-play-proof-r2/08-strafe` | **PASS** | stride inactive pass; left/right pass; speed 18.01-18.16 pass; lean 3.3-3.7, roll 5.0, bank 0 pass; stand clean |
| 09-stride-pop | `captures/movement-play-proof-r2/09-stride-pop` | **FAIL** | reads wrong; observed jump 1.29 / 0.85 studs vs recorded 0.255 / 0.204; body breaks pose |
| 10-heading-lag | `captures/movement-play-proof-r2/10-heading-lag` | **PASS** | 0 disagree rows at 30 Hz; both switch same probe row; steady agree |
| 11-pickaxe-contact | `captures/movement-play-proof-r2/11-pickaxe-contact` | **FAIL** | head above sole 3.278 vs 0.64 fail; ahead hip 1.770 vs 2.87 fail; seam 7.222 vs <5.40 fail; grip 1.398 pass; head up pass; frame 7 hit, 1 click 1 hit pass; frames bloomed/not readable |

## Pickaxe hit check

- `PickaxeHit`: target StarterRock at 7.7 studs, under range 13; camera aim facing 0.94 > 0.1; power meets seam `Pick`; one real left click -> 1 hit; server `MineStr 0 -> 1`, Stage `INTACT -> CRACKED`, `LastRefusal` empty. Duplicate click ignored by 0.90 s cooldown.
- Body facing dot seam is -0.1653 (body not facing the seam); hit used the camera aim facing 0.94. Contact pose targets fail and stills are bloomed, so R6-ACCEPTANCE rows 7 and 10 stay OPEN.

## Deviations and notes

- Scripted proof camera used for all movement shots. Side-on 90-degree locked camera is not reachable under camera-relative controls; forward shots used a hip-height rear-quarter follow, strafe a behind-body view, vertical shot a straight-down pole camera, rotated-camera shot a proof-camera yaw change (+90 deg) rather than a right-stick turn.
- Shot 07 backward sprint is blocked by `PlayerMoves` (`MoveDirection:Dot(camera.LookVector) <= -0.2`); Shift+S+A and Shift+S+D stayed at walk 18 with `HG_Sprint = 0`.
- Gait measurements show legs swinging about twice the clip targets: walk foot separation 4.16 vs 2.04, sprint 4.18 vs 2.51, back 4.18 vs 1.53, sole rise up to 2.48/3.06 vs 1.03/1.167, planted share 0.057/0.196 vs 0.70. This is reported, not fixed; no game source was edited.
- Sprint speed hold: `HG_Speed` stays 26.0, `HG_Sprint` holds 7.936 s, speed drops at +7.969 s from stamina while Shift+W is held; first 1 s ground sample is 26.54 (outside 25.5-26.5).
- Shot 11 frames have heavy white bloom/overexposure over pick head, torso and seam; hip line, fist and seam hit point are not readable. Pick head above sole 3.278 vs +0.64, ahead of hip 1.770 vs +2.87, seam nearest 7.222 vs <5.40. Study comparison only: 3.28 / 1.77 / 7.22 vs study ~5.14 / ~-0.04 / ~6.39.
- origin/main advanced to `5fd3aaea` (movement passes 6-8 and other repo commits) while this pass ran; this proof covers `97a3d8bf` only. No second Play pass was run.

## Local data

- `captures/movement-play-proof-r2/probe.txt` (4114 rows), `captures/movement-play-proof-r2/console.txt` (299 lines, 0 errors), `captures/movement-play-proof-r2/run.json`, `captures/movement-play-proof-r2/analysis.json`.
