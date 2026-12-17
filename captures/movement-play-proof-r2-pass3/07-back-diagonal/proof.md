# Shot 07 - back diagonal 0.80 row and lateral slide - movement Play proof R2 pass 3

- **Result:** FAIL
- **Commit tested:** `6c92491447749be1d984b1f900aacb5591317c07` (`6c924914`)
- **Place:** HidDen Gems [BETA] (PlaceId 102583151469622, GameId 10783977372)
- **PlaceVersion:** before **755**, Play server reports **0**, after **755**
- **Studio owner chat:** BUCK. Lock was held by PARTNER (Buffy) and was not edited; `SAVE-LOCK.md` SHA-256 unchanged (`843b1d41b482...`). No save, no publish, no game source edit.
- **Play pass:** 1 completed Play pass; 5 frames per shot; timeouts 0; console errors 0 (306 console lines).
- **Date (UTC):** 2026-12-17T06:23:49Z to 2026-12-17T06:26:52Z
- **Source note:** Local main 6c924914 (origin/main 01135f43 + the pass 2 proof record commit) synced to Studio Edit before the run (32 proof modules identical, all same=True). Game source at test time = origin/main 01135f43. origin/main at proof write was 709539da (newer TEST ONLY guard rounds landed during or after the pass). This proof covers 6c924914 only.
- **Clip:** owner clip 8865 (8-direction, back diagonals)
- **Camera:** Scripted proof camera: rear three-quarter follow. Nameplate hidden.
- **Camera deviation:** Rear three-quarter follow, not fixed side-on.
- **Frames:**
  - `captures/movement-play-proof-r2-pass3/07-back-diagonal/f01-bd-rest.jpg`
  - `captures/movement-play-proof-r2-pass3/07-back-diagonal/f02-bd-WA-walk.jpg`
  - `captures/movement-play-proof-r2-pass3/07-back-diagonal/f03-bd-SA-sprint.jpg`
  - `captures/movement-play-proof-r2-pass3/07-back-diagonal/f04-bd-SD-sprint.jpg`
  - `captures/movement-play-proof-r2-pass3/07-back-diagonal/f05-bd-stop.jpg`

## Measured checks (target beside measured)

| check | target | measured | result |
| --- | --- | --- | --- |
| HG_PoseDirection | backLeft / backRight; kept row 0.80 | backLeft 27/27 walk and 29/29 sprint attempt; backRight 27/27 sprint attempt; poseStride 0.8 all; stride target median 0.80 / 0.80 / 0.80 | PASS |
| contact separation walk | 1.632 +/-0.15 (1.482-1.782) | near-contact median 1.814 studs (range 1.814-1.814, n 1); strideSep attr 1.64 | FAIL |
| contact separation sprint | 2.008 +/-0.15 (1.858-2.158) | sprint did not start (speed 18.11, HG_Sprint 0, poseSprint max 0.08, WalkAnim); measured near-contact 1.479 S+A (n 4) and 1.690 S+D (n 1) | FAIL |
| HG_StrideCadence walk back diagonal | 5.51 cycles/s (pass 5.3-5.7) | attr median 5.69, mean 5.83; phase cadence 5.363 | PASS |
| HG_StrideCadence sprint back diagonal | 6.47 cycles/s (pass 6.2-6.7) | sprint did not start; measured median 5.67 S+A and 5.80 S+D (walk cadence) | FAIL |
| lateral diagonal slide (planted runs) | <= 0.02 of a step (<= 0.02 studs at the contact lock) | planted-run median lateral drift 0.026 studs SA walk (max 0.081), 0.032 SA sprint attempt (max 0.186), 0.054 SD sprint attempt (max 0.105); median of step 0.0158 / 0.0158 / 0.0267 | FAIL |
| lateral drift, all lower-foot runs (record) | record only | median drift 0.819 / 1.020 / 0.877 studs; max 1.627 / 1.695 / 1.463; median of step 0.5017 / 0.5079 / 0.4367 | PASS |
| planted foot slide (record) | <= 0.02 of one body step | median 0.0468 SA walk, 0.0542 SA attempt, 0.0409 SD attempt; planted share 0.750 / 0.733 / 0.562 | FAIL |
| facing | body keeps camera facing plus +/-10 deg side lean; SIDE_LEAN 10 | facing offset +7.1 deg SA, -7.1 deg SD; body does not turn to face travel | PASS |
| speed | walk 18 | 18.24 / 18.11 / 18.11 studs/s | PASS |

## What the frames and readings show

- Back diagonal rows read backLeft/backRight and carry the 0.80 row in the stride target attribute.
- Shift+S+A and Shift+S+D did not sprint: speed stayed 18, HG_Sprint stayed 0, poseSprint max 0.08, WalkAnim played.
- Frames show a normal back-diagonal step; legs do not splay wide.
- No nameplate in frame.

## What was not seen

- A backward sprint: PlayerMoves blocks sprint when moving backward (MoveDirection Dot camera.LookVector <= -0.2), so sprint contact and sprint cadence were not reached.
- Planted-run lateral drift at or below 0.02 studs; medians 0.026 / 0.032 / 0.054.
- Near-contact contact separation inside band for SA walk (1.814, n 1) and planted slide at or below 0.02.

## Result

**FAIL** - Direction name, 0.80 row, facing, speed and walk cadence pass (attr 5.69, phase 5.363; pass 2 attr was 5.95). Backward sprint is blocked by PlayerMoves; sprint checks fail as not reached. SA walk contact 1.814 (single near-contact sample) is 0.032 above 1.782 while strideSep attr 1.64 is in band. Planted-run lateral drift medians 0.026 / 0.032 / 0.054 studs are below pass 2 (0.040/0.023) on two of three legs but still above 0.02. Planted slide 0.0468 / 0.0542 / 0.0409 and planted share 0.750 / 0.733 / 0.562 are recorded; plant share SD 0.562 is below 0.70.

Local data: `captures/movement-play-proof-r2-pass3/probe.txt` (4218 rows), `captures/movement-play-proof-r2-pass3/console.txt`, `captures/movement-play-proof-r2-pass3/run.json`; frames local only, not committed.
