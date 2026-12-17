# Shot 06 - back straight line (S) - movement Play proof R2 pass 4

- **Result:** FAIL
- **Commit tested:** `358b5149f87fd517999b71f2e3fe9713127a5d8d` (`358b5149`)
- **Place:** HidDen Gems [BETA] (PlaceId 102583151469622, GameId 10783977372)
- **PlaceVersion:** before **755**, Play server reports **0**, after **755**
- **Studio owner chat:** BUCK. Lock released by PARTNER (Buffy) at 2026-12-17 06:25 UTC (00:25 Central) before this pass; round 14 closed at 06:36 UTC (00:36 Central) with BETA saved v794, published stays v681. `SAVE-LOCK.md` was not edited; its SHA-256 was unchanged before and after the pass (`3f6c245b2bc4...`). Studio was in Edit before and after; Play started and stopped by the proof run only. No save, no publish, no lock edit, no game source edit.
- **Play pass:** 1 completed Play pass; 5 frames per shot; timeouts 0; console errors 0 (297 console lines).
- **Date (UTC):** 2026-12-17T06:54:10Z to 2026-12-17T06:57:13Z
- **Source note:** Local main 358b5149 (origin/main at pass start; synced to Studio Edit before the run, 32 proof modules identical, all same=True). Game source at test time = 358b5149. origin/main at proof write was d7121904 (newer TEST ONLY rounds landed after the pass). This proof covers 358b5149 only.
- **Clip:** owner clip 8865 (8-direction, back)
- **Camera:** Scripted proof camera: behind and slightly above the character. Nameplate hidden.
- **Camera deviation:** Proof camera followed the character from behind; not a fixed side-on camera.
- **Frames:**
  - `captures/movement-play-proof-r2-pass4/06-back/f01-fwd.jpg`
  - `captures/movement-play-proof-r2-pass4/06-back/f02-reversal-start.jpg`
  - `captures/movement-play-proof-r2-pass4/06-back/f03-back-mid.jpg`
  - `captures/movement-play-proof-r2-pass4/06-back/f04-back-contact.jpg`
  - `captures/movement-play-proof-r2-pass4/06-back/f05-settle-stop.jpg`

## Measured checks (target beside measured)

| check | target | measured | result |
| --- | --- | --- | --- |
| real back speed | 18 locked (17.5-18.5), no backward sprint (HG_Sprint false) | 18.01 studs/s ground; speed attr 18.0; HG_Sprint [0.0]; poseSprint max 0.08 in 85 steady rows | PASS |
| reversal | heading eases; steady backpedal 180 facing-vs-travel; no sustained 46 residual | back row first +0.199 s; heading back first +0.199 s; turn first +0.098 s; facing-vs-travel 180 steady; sustained 46 span 0.0 s; no 180 body spin | PASS |
| HG_PoseDirection / row | back, kept row 0.75 | back 85/85; strideSep attr median 1.53 | PASS |
| contact separation | 1.53 studs (pass 1.38-1.68) | near-contact median 1.495 studs (range 1.300-1.640, n 7); strideSep attr median 1.53 | PASS |
| HG_StrideCadence | 5.88 cycles/s (pass 5.7-6.1) | attr median 6.12, mean 5.83 cycles/s; phase cadence 5.657 | FAIL |
| walkReverse clip | walk clip reversed, rate about -1.24 | WalkAnim track, speed -1.230 | PASS |
| swing sole rise / planted share (record) | record only | sole 1.000 studs above ground; planted share 0.692 (left 0.654, right 0.731) | PASS |
| planted foot slide (record) | <= 0.02 of one body step | median 0.0487 of a step (0.0745 studs), max 0.0830, path 0.0784; 4 planted runs | FAIL |
| stop after release | clean stop, stride inactive, no slide | speed zero +0.100 s after stop tag (+0.133 s after last moving sample); stride inactive +0.166 s; root slide 0.0 studs | PASS |

## What the frames and readings show

- Back speed is 18 and no backward sprint starts.
- Reversal turns the pose row to back in 0.199 s; steady backpedal keeps camera facing and moves backward (180 by design).
- Back legs swing about 1.5 studs apart at contact; soles lift about 1.00 studs.
- No nameplate in frame.

## What was not seen

- Cadence inside 5.7-6.1; attribute median 6.12 is above 6.1 and phase 5.657 is below 5.7.
- Planted slide at or below 0.02 of a step; measured 0.0487 median.

## Result

**FAIL** - Reversal, speed, row, contact separation, walkReverse and stop pass. Cadence attribute 6.12 overshoots 6.1 (pass 3 6.22 high) and phase 5.657 is low; stride/cadence uses instantaneous root-delta speed, so render timing jitter moves it off band. Planted slide 0.0487 fails the 0.02 contract; planted share 0.692 is below 0.70 (record).

Local data: `captures/movement-play-proof-r2-pass4/probe.txt` (4209 rows), `captures/movement-play-proof-r2-pass4/console.txt`, `captures/movement-play-proof-r2-pass4/run.json`; frames local only, not committed.
