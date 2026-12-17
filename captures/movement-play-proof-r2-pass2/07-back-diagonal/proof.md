# Shot 07 - back diagonal 0.80 row and lateral slide - movement Play proof R2 pass 2

- **Result:** FAIL
- **Commit tested:** `8231eeb992254af0b1854144c4d639568fd9229d` (`8231eeb9`)
- **Place:** HidDen Gems [BETA] (PlaceId 102583151469622, GameId 10783977372)
- **PlaceVersion:** before **755**, Play server reports **0**, after **755**
- **Studio owner chat:** BUCK. Lock was held by PARTNER (Buffy) and was not edited; `SAVE-LOCK.md` SHA-256 unchanged (`843b1d41b482...`). No save, no publish, no game source edit.
- **Play pass:** 1 completed Play pass in the same session; 5 frames per shot; timeouts 0; console errors 0 (295 console lines).
- **Date (UTC):** 2026-12-17T04:11:19Z to 2026-12-17T04:14:18Z
- **Source note:** Local HEAD 8231eeb9 synced to Studio Edit before the run (32 proof modules identical). origin/main was still 8231eeb9 at proof write. This proof covers 8231eeb9 only.
- **Clip:** owner clip 8865 (8-direction, back diagonals)
- **Camera:** Scripted proof camera: rear three-quarter follow. Nameplate hidden.
- **Camera deviation:** Rear three-quarter follow, not fixed side-on.
- **Frames:**
  - `captures/movement-play-proof-r2-pass2/07-back-diagonal/f01-bd-rest.jpg`
  - `captures/movement-play-proof-r2-pass2/07-back-diagonal/f02-bd-WA-walk.jpg`
  - `captures/movement-play-proof-r2-pass2/07-back-diagonal/f03-bd-SA-sprint.jpg`
  - `captures/movement-play-proof-r2-pass2/07-back-diagonal/f04-bd-SD-sprint.jpg`
  - `captures/movement-play-proof-r2-pass2/07-back-diagonal/f05-bd-stop.jpg`

## Measured checks (target beside measured)

| check | target | measured | result |
| --- | --- | --- | --- |
| HG_PoseDirection | backLeft / backRight; kept row 0.80 [est] | backLeft 27/27 steady walk and 27/27 sprint attempt; backRight 25/25 sprint attempt; poseStride 0.8 all; stride target 3.26-3.42 median = 0.80 of walk 4.08 | PASS |
| contact separation walk | 1.632 +/-0.15 | 1.581 studs (range 1.532-1.629); strideSep attr 1.71 | PASS |
| contact separation sprint | 2.008 +/-0.15 | sprint did not start (speed 18.1, HG_Sprint 0, poseSprint max 0.05, WalkAnim); measured 1.620 S+A and 1.459 S+D | FAIL |
| HG_StrideCadence walk back diagonal | 5.51 cycles/s (pass 5.3-5.7) | median 5.95, mean 5.686 cycles/s; phase cadence 5.182 | FAIL |
| HG_StrideCadence sprint back diagonal | 6.47 cycles/s (pass 6.2-6.7) | sprint did not start; measured median 5.25 S+A and 5.79 S+D (walk cadence) | FAIL |
| lateral diagonal slide | <= 0.02 of a step (<= 0.02 studs at the contact lock; old Play 0.878-1.058 studs) | planted-run median lateral drift 0.003 studs SA walk (max 0.044), 0.040 SA sprint attempt (max 0.104), 0.023 SD sprint attempt (max 0.071); median of step 0.0018 / 0.0198 / 0.0114; no visible sideways slide in frames | FAIL |
| facing | body keeps camera facing plus +/-10 deg side lean; SIDE_LEAN 10 | facing offset +7.1 deg SA, -7.1 deg SD; body does not turn to face travel | PASS |
| speed | walk 18 | 18.06 / 18.12 / 18.09 studs/s | PASS |

## What the frames and readings show

- Back diagonal rows read backLeft/backRight and carry the 0.80 row in the stride target attribute.
- Shift+S+A and Shift+S+D did not sprint: speed stayed 18, HG_Sprint stayed 0, poseSprint max 0.05, WalkAnim played.
- Feet no longer splay wide; frames show a normal back-diagonal step.
- No nameplate in frame.

## What was not seen

- A backward sprint: PlayerMoves blocks sprint when moving backward (MoveDirection Dot camera.LookVector <= -0.2), so sprint contact 2.008 and sprint cadence 6.47 were not reached.
- Lateral drift at or below 0.02 studs on SA sprint attempt (0.040) and SD sprint attempt (0.023); SA walk median 0.003 passes but max 0.044 exceeds.
- Walk cadence inside 5.3-5.7; attribute median 5.95 fails while phase 5.182 passes.

## Result

**FAIL** - Direction name, 0.80 row, walk contact 1.581, facing and speed pass. Backward sprint is blocked by PlayerMoves; sprint checks fail as not reached. Lateral planted-run drift is 30-45x lower than old Play 0.878-1.058 studs, but medians 0.040/0.023 studs exceed 0.02 on the sprint attempts and max 0.044-0.104 exceeds on all three. Planted share is 0.688 SA walk / 0.75 SA attempt / 0.562 SD (record; SA walk slightly below 0.70). Walk cadence attribute 5.95 fails 5.3-5.7 while phase 5.182 passes; stride/cadence uses instantaneous root-delta speed, so render timing jitter moves it off band.

Local data: `captures/movement-play-proof-r2-pass2/probe.txt` (4113 rows), `captures/movement-play-proof-r2-pass2/console.txt`, `captures/movement-play-proof-r2-pass2/run.json`; frames local only, not committed.
