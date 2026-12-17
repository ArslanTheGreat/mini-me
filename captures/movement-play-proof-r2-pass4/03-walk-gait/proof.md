# Shot 03 - walk gait: planted share, contact separation, swing sole, cadence - movement Play proof R2 pass 4

- **Result:** FAIL
- **Commit tested:** `358b5149f87fd517999b71f2e3fe9713127a5d8d` (`358b5149`)
- **Place:** HidDen Gems [BETA] (PlaceId 102583151469622, GameId 10783977372)
- **PlaceVersion:** before **755**, Play server reports **0**, after **755**
- **Studio owner chat:** BUCK. Lock released by PARTNER (Buffy) at 2026-12-17 06:25 UTC (00:25 Central) before this pass; round 14 closed at 06:36 UTC (00:36 Central) with BETA saved v794, published stays v681. `SAVE-LOCK.md` was not edited; its SHA-256 was unchanged before and after the pass (`3f6c245b2bc4...`). Studio was in Edit before and after; Play started and stopped by the proof run only. No save, no publish, no lock edit, no game source edit.
- **Play pass:** 1 completed Play pass; 5 frames per shot; timeouts 0; console errors 0 (297 console lines).
- **Date (UTC):** 2026-12-17T06:54:10Z to 2026-12-17T06:57:13Z
- **Source note:** Local main 358b5149 (origin/main at pass start; synced to Studio Edit before the run, 32 proof modules identical, all same=True). Game source at test time = 358b5149. origin/main at proof write was d7121904 (newer TEST ONLY rounds landed after the pass). This proof covers 358b5149 only.
- **Clip:** owner clip 8865 (walk)
- **Camera:** Scripted proof camera: hip-height rear-quarter follow (look +X). Full body visible, nameplate hidden.
- **Camera deviation:** Side-on 90-degree locked camera is not reachable under camera-relative controls; used rear-quarter follow at hip height.
- **Frames:**
  - `captures/movement-play-proof-r2-pass4/03-walk-gait/f01-walk-rest.jpg`
  - `captures/movement-play-proof-r2-pass4/03-walk-gait/f02-walk-contact.jpg`
  - `captures/movement-play-proof-r2-pass4/03-walk-gait/f03-walk-stance.jpg`
  - `captures/movement-play-proof-r2-pass4/03-walk-gait/f04-walk-swing-sole.jpg`
  - `captures/movement-play-proof-r2-pass4/03-walk-gait/f05-walk-toeoff.jpg`

## Measured checks (target beside measured)

| check | target | measured | result |
| --- | --- | --- | --- |
| real walk speed | 18 locked (pass 17.5-18.5 over 8 s) | 18.15 studs/s (146.07 studs / 8.05 s); speed attr 18.0 | PASS |
| planted share | >= 0.70 | 0.584 (left 0.569, right 0.597) | FAIL |
| planted foot slide | <= 0.02 of one body step | median 0.0338 of a step (0.0690 studs), max 0.1015, path 0.0471; 29 planted runs | FAIL |
| contact separation | 2.04 studs (pass 1.90-2.18) | near-contact median 2.071 studs (range 1.785-2.514, n 20); strideSep attr median 2.04 | PASS |
| swing sole rise | 1.03 +/-0.15 (0.88-1.18) | 1.201 studs above ground (foot y range -0.008-1.193) | FAIL |
| HG_StrideCadence | 4.41 cycles/s (pass 4.3-4.5) | attr median 4.43, mean 4.28 cycles/s; phase cadence 4.191 | PASS |
| HG_PoseDirection / HG_StrideActive | forward / active | forward 210/210; active [1.0] | PASS |
| hip / torso lean | record only | hips -38.4 to +65.5 deg left / -38.5 to +65.2 deg right; torso lean 5.0 deg mean; poseLean mean 3.92 max 5.2 | PASS |
| stop after release | clean stop, stride inactive, no slide | speed zero +0.101 s after stop tag (+0.134 s after last moving sample); stride inactive +0.167 s; root slide 0.0 studs; tail speed max 0.064 | PASS |

## What the frames and readings show

- Walk reads 18 studs/s on the ground and forward.
- Frames show a normal walk swing; legs do not splay wide.
- No nameplate in frame; body stays in frame.

## What was not seen

- Planted slide at or below 0.02 of a step; measured 0.0338 median.
- Planted share at or above 0.70; measured 0.584.
- Swing sole inside 0.88-1.18; measured 1.201 high.
- Side-on 90-degree view (rear-quarter follow used).

## Result

**FAIL** - Speed, contact separation, cadence (attr 4.43, phase 4.191) and stop pass. Planted slide 0.0338 of a step fails <=0.02. Planted share 0.584 fails >=0.70 (pass 3 was 0.724) and sole rise 1.201 fails high (pass 3 was 0.978 pass). Contact separation uses foot points projected on travel at near-contact phase (<=0.02 cycle from 0 or 0.5); strideSep attr median 2.04 is beside it.

Local data: `captures/movement-play-proof-r2-pass4/probe.txt` (4209 rows), `captures/movement-play-proof-r2-pass4/console.txt`, `captures/movement-play-proof-r2-pass4/run.json`; frames local only, not committed.
