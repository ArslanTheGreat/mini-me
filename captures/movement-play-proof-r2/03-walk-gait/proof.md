# Shot 03 - walk gait: planted share, contact separation, swing sole, cadence - movement Play proof R2

- **Result:** FAIL
- **Commit tested:** `97a3d8bf52c737d2b67b8861423265e8c1d0c73b` (`97a3d8bf`)
- **Place:** HidDen Gems [BETA] (PlaceId 102583151469622, GameId 10783977372)
- **PlaceVersion:** before **755**, Play server reports **0**, after **755**
- **Studio owner chat:** BUCK. Lock was held by PARTNER (Buffy) and was not edited; `SAVE-LOCK.md` SHA-256 unchanged (`565ff3696b90...`). No save, no publish, no game source edit.
- **Play pass:** 1 completed Play pass in the same session; 5 frames per shot; timeouts 0; console errors 0 (299 console lines).
- **Date (UTC):** 2026-12-17T02:34:55Z to 2026-12-17T02:37:40Z
- **Source note:** Local HEAD 97a3d8bf synced to Studio Edit before the run (32 proof modules identical). origin/main moved to 5fd3aaea while the pass ran; this proof covers 97a3d8bf only.
- **Clip:** owner clip 8865 (walk)
- **Camera:** Scripted proof camera: hip-height rear-quarter follow (look +X). Full body visible, nameplate hidden.
- **Camera deviation:** Side-on 90-degree locked camera is not reachable under camera-relative controls; used rear-quarter follow at hip height.
- **Frames:**
  - `captures/movement-play-proof-r2/03-walk-gait/f01-walk-rest.jpg`
  - `captures/movement-play-proof-r2/03-walk-gait/f02-walk-contact.jpg`
  - `captures/movement-play-proof-r2/03-walk-gait/f03-walk-stance.jpg`
  - `captures/movement-play-proof-r2/03-walk-gait/f04-walk-swing-sole.jpg`
  - `captures/movement-play-proof-r2/03-walk-gait/f05-walk-toeoff.jpg`

## Measured checks (target beside measured)

| check | target | measured | result |
| --- | --- | --- | --- |
| real walk speed | 18 locked (pass 17.5-18.5 over 8 s) | 18.16 studs/s (147.73 studs / 8.13 s); speed attr 18.0 | PASS |
| planted share | >= 0.70 | 0.057 (left 0.147, right 0.014); median slip ratio 0.965 of body speed | FAIL |
| planted foot slide | <= 0.02 of one body step | no planted run reached 2 frames; median stance slip 0.965 of body speed; slide not measurable | FAIL |
| contact separation | 2.04 studs (pass 1.90-2.18) | 4.16 studs max front-to-back foot distance | FAIL |
| swing sole rise | 1.03 +/-0.15 (0.88-1.18) | 2.48 studs above ground | FAIL |
| HG_StrideCadence | 4.41 cycles/s (pass 4.3-4.5) | median 4.34, mean 4.332 cycles/s | PASS |
| HG_PoseDirection / HG_StrideActive | forward / active | forward 213/213; active 1; stride target 4.08 median | PASS |
| hip / torso lean | record only | hips -104 to +99 deg left / -107 to +101 deg right; torso lean 5.0 deg mean; poseLean 3.44 deg mean; bank 0.0 | PASS |
| stop after release | clean stop, stride inactive, no slide | speed zero at +0.033 s; stride inactive +0.067 s; root drift 0.0 studs; tail speed 0.155 max | PASS |

## What the frames and readings show

- Walk reads 18 studs/s on the ground and forward.
- Frames show the legs swung far wider than a 30-degree walk: feet reach about 4 studs apart and the white soles lift high.
- No nameplate in frame; body stays in frame.

## What was not seen

- A planted stance foot: planted share is 0.057 and there is no planted run.
- Side-on 90-degree view (rear-quarter follow used).

## Result

**FAIL** - Main failures: planted share 0.057 vs 0.70, contact separation 4.16 vs 2.04, swing sole 2.48 vs 1.03. Measured foot separation uses foot points projected on travel; cadence is the HG_StrideCadence attribute.

Local data: `captures/movement-play-proof-r2/probe.txt` (4114 rows), `captures/movement-play-proof-r2/console.txt`, `captures/movement-play-proof-r2/run.json`; frames local only, not committed.
