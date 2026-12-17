# Shot 03 - walk gait: planted share, contact separation, swing sole, cadence - movement Play proof R2 pass 3

- **Result:** FAIL
- **Commit tested:** `6c92491447749be1d984b1f900aacb5591317c07` (`6c924914`)
- **Place:** HidDen Gems [BETA] (PlaceId 102583151469622, GameId 10783977372)
- **PlaceVersion:** before **755**, Play server reports **0**, after **755**
- **Studio owner chat:** BUCK. Lock was held by PARTNER (Buffy) and was not edited; `SAVE-LOCK.md` SHA-256 unchanged (`843b1d41b482...`). No save, no publish, no game source edit.
- **Play pass:** 1 completed Play pass; 5 frames per shot; timeouts 0; console errors 0 (306 console lines).
- **Date (UTC):** 2026-12-17T06:23:49Z to 2026-12-17T06:26:52Z
- **Source note:** Local main 6c924914 (origin/main 01135f43 + the pass 2 proof record commit) synced to Studio Edit before the run (32 proof modules identical, all same=True). Game source at test time = origin/main 01135f43. origin/main at proof write was 709539da (newer TEST ONLY guard rounds landed during or after the pass). This proof covers 6c924914 only.
- **Clip:** owner clip 8865 (walk)
- **Camera:** Scripted proof camera: hip-height rear-quarter follow (look +X). Full body visible, nameplate hidden.
- **Camera deviation:** Side-on 90-degree locked camera is not reachable under camera-relative controls; used rear-quarter follow at hip height.
- **Frames:**
  - `captures/movement-play-proof-r2-pass3/03-walk-gait/f01-walk-rest.jpg`
  - `captures/movement-play-proof-r2-pass3/03-walk-gait/f02-walk-contact.jpg`
  - `captures/movement-play-proof-r2-pass3/03-walk-gait/f03-walk-stance.jpg`
  - `captures/movement-play-proof-r2-pass3/03-walk-gait/f04-walk-swing-sole.jpg`
  - `captures/movement-play-proof-r2-pass3/03-walk-gait/f05-walk-toeoff.jpg`

## Measured checks (target beside measured)

| check | target | measured | result |
| --- | --- | --- | --- |
| real walk speed | 18 locked (pass 17.5-18.5 over 8 s) | 18.19 studs/s (146.07 studs / 8.03 s); speed attr 18.0 | PASS |
| planted share | >= 0.70 | 0.724 (left 0.741, right 0.713) | PASS |
| planted foot slide | <= 0.02 of one body step | median 0.0396 of a step (0.0808 studs), max 0.0856, path 0.0826; 26 planted runs | FAIL |
| contact separation | 2.04 studs (pass 1.90-2.18) | near-contact median 2.036 studs (range 1.715-2.354, n 19); strideSep attr median 2.06 | PASS |
| swing sole rise | 1.03 +/-0.15 (0.88-1.18) | 0.978 studs above ground (foot y range 0.000-0.978) | PASS |
| HG_StrideCadence | 4.41 cycles/s (pass 4.3-4.5) | attr median 4.59, mean 4.42 cycles/s; phase cadence 4.295 | FAIL |
| HG_PoseDirection / HG_StrideActive | forward / active | forward 211/211; active [1.0] | PASS |
| hip / torso lean | record only | hips -37.9 to +58.2 deg left / -40.6 to +58.1 deg right; torso lean 5.0 deg mean; poseLean mean 3.52 max 3.7 | PASS |
| stop after release | clean stop, stride inactive, no slide | speed zero +0.099 s after stop tag (+0.134 s after last moving sample); stride inactive +0.167 s; root slide 0.0 studs; tail speed max 0.080 | PASS |

## What the frames and readings show

- Walk reads 18 studs/s on the ground and forward.
- Frames show a normal walk swing; legs do not splay wide.
- No nameplate in frame; body stays in frame.

## What was not seen

- Planted slide at or below 0.02 of a step; measured 0.0396 median.
- Cadence inside 4.3-4.5 on the attribute; median 4.59 is above 4.5 while phase 4.295 is inside band.
- Side-on 90-degree view (rear-quarter follow used).

## Result

**FAIL** - Planted share, contact separation, sole rise, speed and stop pass. Planted slide 0.0396 of a step fails <=0.02. Cadence attribute 4.59 fails high (4.3-4.5) while phase cadence 4.295 passes; stride/cadence uses instantaneous root-delta speed, so Play render timing jitter moves it off band. Contact separation uses foot points projected on travel at near-contact phase (<=0.02 cycle from 0 or 0.5); strideSep attr median 2.06 is beside it.

Local data: `captures/movement-play-proof-r2-pass3/probe.txt` (4218 rows), `captures/movement-play-proof-r2-pass3/console.txt`, `captures/movement-play-proof-r2-pass3/run.json`; frames local only, not committed.
