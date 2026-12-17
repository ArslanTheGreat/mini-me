# Shot 06 - back straight line (S) - movement Play proof R2

- **Result:** FAIL
- **Commit tested:** `97a3d8bf52c737d2b67b8861423265e8c1d0c73b` (`97a3d8bf`)
- **Place:** HidDen Gems [BETA] (PlaceId 102583151469622, GameId 10783977372)
- **PlaceVersion:** before **755**, Play server reports **0**, after **755**
- **Studio owner chat:** BUCK. Lock was held by PARTNER (Buffy) and was not edited; `SAVE-LOCK.md` SHA-256 unchanged (`565ff3696b90...`). No save, no publish, no game source edit.
- **Play pass:** 1 completed Play pass in the same session; 5 frames per shot; timeouts 0; console errors 0 (299 console lines).
- **Date (UTC):** 2026-12-17T02:34:55Z to 2026-12-17T02:37:40Z
- **Source note:** Local HEAD 97a3d8bf synced to Studio Edit before the run (32 proof modules identical). origin/main moved to 5fd3aaea while the pass ran; this proof covers 97a3d8bf only.
- **Clip:** owner clip 8865 (8-direction, back)
- **Camera:** Scripted proof camera: behind and slightly above the character. Nameplate hidden.
- **Camera deviation:** Proof camera followed the character from behind; not a fixed side-on camera.
- **Frames:**
  - `captures/movement-play-proof-r2/06-back/f01-fwd.jpg`
  - `captures/movement-play-proof-r2/06-back/f02-reversal-start.jpg`
  - `captures/movement-play-proof-r2/06-back/f03-back-mid.jpg`
  - `captures/movement-play-proof-r2/06-back/f04-back-contact.jpg`
  - `captures/movement-play-proof-r2/06-back/f05-settle-stop.jpg`

## Measured checks (target beside measured)

| check | target | measured | result |
| --- | --- | --- | --- |
| real back speed | 18 locked (17.5-18.5), no backward sprint (HG_Sprint false) | 17.99 studs/s ground; speed attr 18.0; HG_Sprint 0 in all 83 steady rows | PASS |
| reversal | heading eases 0.12 s; steady backpedal 180 facing-vs-travel; no sustained 46 residual | forward->forwardRight/right->backRight->back; poseDir back at +0.135 s; facing-vs-travel 180 steady; sustained 46 span 0.0 s; no 180 body spin | PASS |
| HG_PoseDirection / row | back, kept row 0.75 | back 83/83; stride target 3.06 median (=4.08*0.75); stride separation attr 1.53 | PASS |
| contact separation | 1.53 studs (pass 1.40-1.66) | 4.18 studs max front-to-back foot distance | FAIL |
| HG_StrideCadence | 5.88 cycles/s (pass 5.7-6.1) | median 5.72, mean 5.668 cycles/s | PASS |
| walkReverse clip | walk clip reversed, rate -1.24 | WalkAnim track, speed -1.233 | PASS |
| swing sole rise / planted share (record) | record only | sole 2.50 studs above ground; planted share 0.109 | PASS |

## What the frames and readings show

- Back speed is 18 and no backward sprint starts.
- Reversal turns the pose row through right/backRight to back in 0.135 s; steady backpedal keeps camera facing and moves backward (180 by design).
- Back fence legs also swing to about 4.18 studs apart, double the 1.53 target.
- No nameplate in frame.

## What was not seen

- A held back foot: planted share 0.109; stance foot mostly slides.
- Contact separation near 1.53.

## Result

**FAIL** - Reversal, speed, row and walkReverse pass; contact separation 4.18 vs 1.53 fails. Reversal ease measured 0.135 s against 0.12 s target; no sustained 46 deg residual.

Local data: `captures/movement-play-proof-r2/probe.txt` (4114 rows), `captures/movement-play-proof-r2/console.txt`, `captures/movement-play-proof-r2/run.json`; frames local only, not committed.
