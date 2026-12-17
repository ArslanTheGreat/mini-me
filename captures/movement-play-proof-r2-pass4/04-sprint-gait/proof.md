# Shot 04 - sprint gait and 8 s hold at 26 - movement Play proof R2 pass 4

- **Result:** FAIL
- **Commit tested:** `358b5149f87fd517999b71f2e3fe9713127a5d8d` (`358b5149`)
- **Place:** HidDen Gems [BETA] (PlaceId 102583151469622, GameId 10783977372)
- **PlaceVersion:** before **755**, Play server reports **0**, after **755**
- **Studio owner chat:** BUCK. Lock released by PARTNER (Buffy) at 2026-12-17 06:25 UTC (00:25 Central) before this pass; round 14 closed at 06:36 UTC (00:36 Central) with BETA saved v794, published stays v681. `SAVE-LOCK.md` was not edited; its SHA-256 was unchanged before and after the pass (`3f6c245b2bc4...`). Studio was in Edit before and after; Play started and stopped by the proof run only. No save, no publish, no lock edit, no game source edit.
- **Play pass:** 1 completed Play pass; 5 frames per shot; timeouts 0; console errors 0 (297 console lines).
- **Date (UTC):** 2026-12-17T06:54:10Z to 2026-12-17T06:57:13Z
- **Source note:** Local main 358b5149 (origin/main at pass start; synced to Studio Edit before the run, 32 proof modules identical, all same=True). Game source at test time = 358b5149. origin/main at proof write was d7121904 (newer TEST ONLY rounds landed after the pass). This proof covers 358b5149 only.
- **Clip:** owner clip 8866 (sprint)
- **Camera:** Scripted proof camera: hip-height rear-quarter follow (look +X), FOV 58 override. Nameplate hidden.
- **Camera deviation:** Side-on 90-degree locked camera not reachable under camera-relative controls; rear-quarter follow used. Camera FOV fixed at 58, so the 70->78 gameplay FOV is read from HG_PoseFov only.
- **Frames:**
  - `captures/movement-play-proof-r2-pass4/04-sprint-gait/f01-sprint-start.jpg`
  - `captures/movement-play-proof-r2-pass4/04-sprint-gait/f02-sprint-contact.jpg`
  - `captures/movement-play-proof-r2-pass4/04-sprint-gait/f03-sprint-swing-sole.jpg`
  - `captures/movement-play-proof-r2-pass4/04-sprint-gait/f04-sprint-held-8s.jpg`
  - `captures/movement-play-proof-r2-pass4/04-sprint-gait/f05-sprint-stop.jpg`

## Measured checks (target beside measured)

| check | target | measured | result |
| --- | --- | --- | --- |
| sprint speed held 8 s | 25.5-26.5 at every sample across 8 s; 26 locked | per-second ground speeds: 26.04, 26.04, 26.02, 26.00, 25.96, 26.08, 26.03, 25.59; speed attr 26.0; HG_Sprint true +0.068 to +8.051 s (7.983 s); speed >=25.9 for 7.884 s; drop below 25 at +8.084 s | PASS |
| sprint gear start / ease | 25.5 start, 0.45 s ease | first moving sample +0.134 s at 11.00; 26.0 by +0.167 s; poseSpeed max 26.6; humanoid max 26.0; no 29 overshoot; 0.45 s ease not seen | FAIL |
| planted share | >= 0.70 | 0.643 (left 0.656, right 0.629) | FAIL |
| planted foot slide | <= 0.02 of one body step | median 0.0363 of a step (0.0910 studs), max 0.0829, path 0.0651; 14 planted runs | FAIL |
| contact separation | 2.51 studs (pass 2.35-2.67) | near-contact median 2.514 studs (range 2.248-2.574, n 17); strideSep attr median 2.51 | PASS |
| swing sole rise | 1.167 studs, flag near 1.18 (pass 0.88-1.18) | 1.204 studs above ground (foot y range -0.009-1.195) | FAIL |
| HG_StrideCadence | 5.18 cycles/s (pass 5.0-5.3) | attr median 5.38, mean 5.30 cycles/s; phase cadence 5.248 | FAIL |
| lean / FOV record | record both reads; FOV 70->78 | poseLean mean 7.93 max 8.0; torso lean 15.0 deg; HG_PoseFov rest 70.0 -> sprint 74.8-76.1 (mean 75.48); proof camera FOV 58 fixed | PASS |
| HG_PoseDirection / HG_StrideActive | forward / active | forward 195/195; active [1.0] | PASS |
| stop after release | clean stop, stride inactive, no slide | speed zero +0.100 s after stop tag (+0.131 s after last moving sample); stride inactive +0.131 s; root slide 0.0 studs | PASS |

## What the frames and readings show

- Sprint reaches 26 studs/s and holds inside 25.5-26.5 at every 1 s sample.
- No 29 overshoot: humanoid speed max 26.0, poseSpeed max 26.6.
- Frames show a normal sprint swing; legs do not splay wide.
- No nameplate in frame.

## What was not seen

- A 0.45 s start ease; speed reaches 26 by +0.167 s.
- Contact separation inside 2.35-2.67; it passes at 2.514 this run (attr 2.51), pass 3 was 2.265.
- Planted share at or above 0.70; measured 0.643.
- Swing sole inside 0.88-1.18 (1.204, high; pass 3 was 0.873 low).
- Cadence attribute inside 5.0-5.3 (5.38 high; phase 5.248 passes).
- Gameplay FOV 78 on the camera (proof camera fixed at 58); gameplay FOV read from HG_PoseFov.

## Result

**FAIL** - Speed hold, contact separation (2.514, in band; pass 3 was 2.265 fail), lean/FOV record and stop pass. Planted slide 0.0363 fails <=0.02. Planted share 0.643 fails >=0.70 (pass 3 was 0.940). Sole rise 1.204 fails high (pass 3 was 0.873 fail low). Start ease is about 0.13-0.17 s, not 0.45 s; no 29 overshoot. Cadence attribute 5.38 fails high while phase 5.248 sits inside 5.0-5.3.

Local data: `captures/movement-play-proof-r2-pass4/probe.txt` (4209 rows), `captures/movement-play-proof-r2-pass4/console.txt`, `captures/movement-play-proof-r2-pass4/run.json`; frames local only, not committed.
