# Shot 06 - back straight line (S) - movement Play proof R2 pass 3

- **Result:** FAIL
- **Commit tested:** `6c92491447749be1d984b1f900aacb5591317c07` (`6c924914`)
- **Place:** HidDen Gems [BETA] (PlaceId 102583151469622, GameId 10783977372)
- **PlaceVersion:** before **755**, Play server reports **0**, after **755**
- **Studio owner chat:** BUCK. Lock was held by PARTNER (Buffy) and was not edited; `SAVE-LOCK.md` SHA-256 unchanged (`843b1d41b482...`). No save, no publish, no game source edit.
- **Play pass:** 1 completed Play pass; 5 frames per shot; timeouts 0; console errors 0 (306 console lines).
- **Date (UTC):** 2026-12-17T06:23:49Z to 2026-12-17T06:26:52Z
- **Source note:** Local main 6c924914 (origin/main 01135f43 + the pass 2 proof record commit) synced to Studio Edit before the run (32 proof modules identical, all same=True). Game source at test time = origin/main 01135f43. origin/main at proof write was 709539da (newer TEST ONLY guard rounds landed during or after the pass). This proof covers 6c924914 only.
- **Clip:** owner clip 8865 (8-direction, back)
- **Camera:** Scripted proof camera: behind and slightly above the character. Nameplate hidden.
- **Camera deviation:** Proof camera followed the character from behind; not a fixed side-on camera.
- **Frames:**
  - `captures/movement-play-proof-r2-pass3/06-back/f01-fwd.jpg`
  - `captures/movement-play-proof-r2-pass3/06-back/f02-reversal-start.jpg`
  - `captures/movement-play-proof-r2-pass3/06-back/f03-back-mid.jpg`
  - `captures/movement-play-proof-r2-pass3/06-back/f04-back-contact.jpg`
  - `captures/movement-play-proof-r2-pass3/06-back/f05-settle-stop.jpg`

## Measured checks (target beside measured)

| check | target | measured | result |
| --- | --- | --- | --- |
| real back speed | 18 locked (17.5-18.5), no backward sprint (HG_Sprint false) | 18.19 studs/s ground; speed attr 18.0; HG_Sprint [0.0]; poseSprint max 0.07 in 85 steady rows | PASS |
| reversal | heading eases; steady backpedal 180 facing-vs-travel; no sustained 46 residual | back row first +0.200 s; heading back first +0.200 s; turn first +0.100 s; facing-vs-travel 180 steady; sustained 46 span 0.0 s; no 180 body spin | PASS |
| HG_PoseDirection / row | back, kept row 0.75 | back 85/85; strideSep attr median 1.56 | PASS |
| contact separation | 1.53 studs (pass 1.38-1.68) | near-contact median 1.536 studs (range 1.332-1.952, n 6); strideSep attr median 1.56 | PASS |
| HG_StrideCadence | 5.88 cycles/s (pass 5.7-6.1) | attr median 6.22, mean 5.97 cycles/s; phase cadence 5.656 | FAIL |
| walkReverse clip | walk clip reversed, rate about -1.24 | WalkAnim track, speed -1.235 | PASS |
| swing sole rise / planted share (record) | record only | sole 1.070 studs above ground; planted share 0.608 (left 0.556, right 0.667) | PASS |
| planted foot slide (record) | <= 0.02 of one body step | median 0.0729 of a step (0.1116 studs), max 0.0738, path 0.1010; 2 planted runs | FAIL |
| stop after release | clean stop, stride inactive, no slide | speed zero +0.100 s after stop tag (+0.133 s after last moving sample); stride inactive +0.169 s; root slide 0.0 studs | PASS |

## What the frames and readings show

- Back speed is 18 and no backward sprint starts.
- Reversal turns the pose row to back in 0.100 s; steady backpedal keeps camera facing and moves backward (180 by design).
- Back legs swing about 1.5 studs apart at contact; soles lift about 1.07 studs.
- No nameplate in frame.

## What was not seen

- Cadence inside 5.7-6.1; attribute median 6.22 is above 6.1 and phase 5.656 is below 5.7.
- Planted slide at or below 0.02 of a step; measured 0.0729 median.

## Result

**FAIL** - Reversal, speed, row, contact separation, walkReverse and stop pass. Cadence attribute 6.22 overshoots 6.1 (pass 2 was 5.60 low) and phase 5.656 is low; stride/cadence uses instantaneous root-delta speed, so render timing jitter moves it off band. Planted slide 0.0729 fails the 0.02 contract; planted share 0.608 is below 0.70 (record).

Local data: `captures/movement-play-proof-r2-pass3/probe.txt` (4218 rows), `captures/movement-play-proof-r2-pass3/console.txt`, `captures/movement-play-proof-r2-pass3/run.json`; frames local only, not committed.
