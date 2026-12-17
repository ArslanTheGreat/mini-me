# Shot 03 - walk gait: planted share, contact separation, swing sole, cadence - movement Play proof R2 pass 2

- **Result:** FAIL
- **Commit tested:** `8231eeb992254af0b1854144c4d639568fd9229d` (`8231eeb9`)
- **Place:** HidDen Gems [BETA] (PlaceId 102583151469622, GameId 10783977372)
- **PlaceVersion:** before **755**, Play server reports **0**, after **755**
- **Studio owner chat:** BUCK. Lock was held by PARTNER (Buffy) and was not edited; `SAVE-LOCK.md` SHA-256 unchanged (`843b1d41b482...`). No save, no publish, no game source edit.
- **Play pass:** 1 completed Play pass in the same session; 5 frames per shot; timeouts 0; console errors 0 (295 console lines).
- **Date (UTC):** 2026-12-17T04:11:19Z to 2026-12-17T04:14:18Z
- **Source note:** Local HEAD 8231eeb9 synced to Studio Edit before the run (32 proof modules identical). origin/main was still 8231eeb9 at proof write. This proof covers 8231eeb9 only.
- **Clip:** owner clip 8865 (walk)
- **Camera:** Scripted proof camera: hip-height rear-quarter follow (look +X). Full body visible, nameplate hidden.
- **Camera deviation:** Side-on 90-degree locked camera is not reachable under camera-relative controls; used rear-quarter follow at hip height.
- **Frames:**
  - `captures/movement-play-proof-r2-pass2/03-walk-gait/f01-walk-rest.jpg`
  - `captures/movement-play-proof-r2-pass2/03-walk-gait/f02-walk-contact.jpg`
  - `captures/movement-play-proof-r2-pass2/03-walk-gait/f03-walk-stance.jpg`
  - `captures/movement-play-proof-r2-pass2/03-walk-gait/f04-walk-swing-sole.jpg`
  - `captures/movement-play-proof-r2-pass2/03-walk-gait/f05-walk-toeoff.jpg`

## Measured checks (target beside measured)

| check | target | measured | result |
| --- | --- | --- | --- |
| real walk speed | 18 locked (pass 17.5-18.5 over 8 s) | 18.01 studs/s (145.02 studs / 8.05 s); speed attr 18.0 | PASS |
| planted share | >= 0.70 | 0.703 (left 0.708, right 0.700) | PASS |
| planted foot slide | <= 0.02 of one body step | median 0.0413 of a step (0.0842 studs), max 0.0738, path 0.0644; 29 planted runs | FAIL |
| contact separation | 2.04 studs (pass 1.90-2.18) | near-contact median 1.997 studs (range 1.75-2.134, n 19); strideSep attr median 2.04 | PASS |
| swing sole rise | 1.03 +/-0.15 (0.88-1.18) | 0.994 studs above ground (range 0.002-0.996) | PASS |
| HG_StrideCadence | 4.41 cycles/s (pass 4.3-4.5) | median 4.23, mean 4.206 cycles/s; phase cadence 4.235 | FAIL |
| HG_PoseDirection / HG_StrideActive | forward / active | forward 213/213; active 1 | PASS |
| hip / torso lean | record only | hips -36.8 to +59.8 deg left / -36.1 to +59.7 deg right; torso lean 5.0 deg mean; poseLean mean 3.54 max 4.7 | PASS |
| stop after release | clean stop, stride inactive, no slide | speed zero +0.100 s after stop tag (+0.134 s after last moving sample); stride inactive +0.134 s; root slide 0.0 studs; tail speed max 0.002 | PASS |

## What the frames and readings show

- Walk reads 18 studs/s on the ground and forward.
- Frames show a normal walk swing with soles about 1 stud above ground; legs do not splay wide.
- No nameplate in frame; body stays in frame.

## What was not seen

- Planted slide at or below 0.02 of a step; measured 0.0413 median.
- Cadence inside 4.3-4.5; attribute median 4.23 and phase 4.235 are below band.
- Side-on 90-degree view (rear-quarter follow used).

## Result

**FAIL** - Planted share, contact separation, sole rise, speed and stop pass. Planted slide 0.0413 of a step fails. Cadence attribute 4.23 and phase 4.235 fail the 4.3-4.5 band; stride/cadence uses instantaneous root-delta speed, so render timing jitter moves it off band. Contact separation uses foot points projected on travel at near-contact phase (<=0.02 cycle from 0 or 0.5); strideSep attribute median 2.04 is beside it.

Local data: `captures/movement-play-proof-r2-pass2/probe.txt` (4113 rows), `captures/movement-play-proof-r2-pass2/console.txt`, `captures/movement-play-proof-r2-pass2/run.json`; frames local only, not committed.
