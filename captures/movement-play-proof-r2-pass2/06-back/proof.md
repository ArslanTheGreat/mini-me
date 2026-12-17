# Shot 06 - back straight line (S) - movement Play proof R2 pass 2

- **Result:** FAIL
- **Commit tested:** `8231eeb992254af0b1854144c4d639568fd9229d` (`8231eeb9`)
- **Place:** HidDen Gems [BETA] (PlaceId 102583151469622, GameId 10783977372)
- **PlaceVersion:** before **755**, Play server reports **0**, after **755**
- **Studio owner chat:** BUCK. Lock was held by PARTNER (Buffy) and was not edited; `SAVE-LOCK.md` SHA-256 unchanged (`843b1d41b482...`). No save, no publish, no game source edit.
- **Play pass:** 1 completed Play pass in the same session; 5 frames per shot; timeouts 0; console errors 0 (295 console lines).
- **Date (UTC):** 2026-12-17T04:11:19Z to 2026-12-17T04:14:18Z
- **Source note:** Local HEAD 8231eeb9 synced to Studio Edit before the run (32 proof modules identical). origin/main was still 8231eeb9 at proof write. This proof covers 8231eeb9 only.
- **Clip:** owner clip 8865 (8-direction, back)
- **Camera:** Scripted proof camera: behind and slightly above the character. Nameplate hidden.
- **Camera deviation:** Proof camera followed the character from behind; not a fixed side-on camera.
- **Frames:**
  - `captures/movement-play-proof-r2-pass2/06-back/f01-fwd.jpg`
  - `captures/movement-play-proof-r2-pass2/06-back/f02-reversal-start.jpg`
  - `captures/movement-play-proof-r2-pass2/06-back/f03-back-mid.jpg`
  - `captures/movement-play-proof-r2-pass2/06-back/f04-back-contact.jpg`
  - `captures/movement-play-proof-r2-pass2/06-back/f05-settle-stop.jpg`

## Measured checks (target beside measured)

| check | target | measured | result |
| --- | --- | --- | --- |
| real back speed | 18 locked (17.5-18.5), no backward sprint (HG_Sprint false) | 18.09 studs/s ground; speed attr 18.0; HG_Sprint 0 and poseSprint 0 in all 84 steady rows | PASS |
| reversal | heading eases 0.12 s; steady backpedal 180 facing-vs-travel; no sustained 46 residual | forward to +0.033 s; stop speed 4 at +0.067 s; right +0.100 s; backRight +0.134 s; back +0.200 s; turn starts +0.100 s and takes 0.100 s; facing-vs-travel 180 steady; sustained 46 span 0.0 s; no 180 body spin | PASS |
| HG_PoseDirection / row | back, kept row 0.75 | back 84/84; strideSep attr median 1.53 | PASS |
| contact separation | 1.53 studs (pass 1.40-1.66) | near-contact median 1.560 studs (range 1.411-1.701, n 8); strideSep attr median 1.53 | PASS |
| HG_StrideCadence | 5.88 cycles/s (pass 5.7-6.1) | median 5.60, mean 5.63 cycles/s; phase cadence 5.647 | FAIL |
| walkReverse clip | walk clip reversed, rate -1.24 | WalkAnim track, speed -1.225 | PASS |
| swing sole rise / planted share (record) | record only | sole 1.064 studs above ground; planted share 0.706 (left 0.792, right 0.63) | PASS |
| planted foot slide (record) | <= 0.02 of one body step | median 0.0636 of a step (0.0973 studs), max 0.0969, path 0.0786; 5 planted runs | FAIL |
| stop after release | clean stop, stride inactive, no slide | speed zero +0.101 s after stop tag (+0.134 s after last moving sample); stride inactive +0.134 s; root slide 0.0 studs | PASS |

## What the frames and readings show

- Back speed is 18 and no backward sprint starts.
- Reversal turns the pose row through right/backRight to back in 0.100 s; steady backpedal keeps camera facing and moves backward (180 by design).
- Back legs swing to about 1.56 studs apart at contact; soles lift about 1.06 studs.
- No nameplate in frame.

## What was not seen

- Cadence inside 5.7-6.1; attribute median 5.60 and phase 5.647 are below band.
- Planted slide at or below 0.02 of a step; measured 0.0636 median.

## Result

**FAIL** - Reversal, speed, row, contact separation, walkReverse and stop pass. Cadence attribute 5.60 and phase 5.647 fail 5.7-6.1; stride/cadence uses instantaneous root-delta speed, so render timing jitter moves it off band. Planted slide 0.0636 of a step fails the 0.02 contract.

Local data: `captures/movement-play-proof-r2-pass2/probe.txt` (4113 rows), `captures/movement-play-proof-r2-pass2/console.txt`, `captures/movement-play-proof-r2-pass2/run.json`; frames local only, not committed.
