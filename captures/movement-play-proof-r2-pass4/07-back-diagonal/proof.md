# Shot 07 - back diagonal 0.80 row and lateral slide - movement Play proof R2 pass 4

- **Result:** FAIL
- **Commit tested:** `358b5149f87fd517999b71f2e3fe9713127a5d8d` (`358b5149`)
- **Place:** HidDen Gems [BETA] (PlaceId 102583151469622, GameId 10783977372)
- **PlaceVersion:** before **755**, Play server reports **0**, after **755**
- **Studio owner chat:** BUCK. Lock released by PARTNER (Buffy) at 2026-12-17 06:25 UTC (00:25 Central) before this pass; round 14 closed at 06:36 UTC (00:36 Central) with BETA saved v794, published stays v681. `SAVE-LOCK.md` was not edited; its SHA-256 was unchanged before and after the pass (`3f6c245b2bc4...`). Studio was in Edit before and after; Play started and stopped by the proof run only. No save, no publish, no lock edit, no game source edit.
- **Play pass:** 1 completed Play pass; 5 frames per shot; timeouts 0; console errors 0 (297 console lines).
- **Date (UTC):** 2026-12-17T06:54:10Z to 2026-12-17T06:57:13Z
- **Source note:** Local main 358b5149 (origin/main at pass start; synced to Studio Edit before the run, 32 proof modules identical, all same=True). Game source at test time = 358b5149. origin/main at proof write was d7121904 (newer TEST ONLY rounds landed after the pass). This proof covers 358b5149 only.
- **Clip:** owner clip 8865 (8-direction, back diagonals)
- **Camera:** Scripted proof camera: rear three-quarter follow. Nameplate hidden.
- **Camera deviation:** Rear three-quarter follow, not fixed side-on.
- **Frames:**
  - `captures/movement-play-proof-r2-pass4/07-back-diagonal/f01-bd-rest.jpg`
  - `captures/movement-play-proof-r2-pass4/07-back-diagonal/f02-bd-WA-walk.jpg`
  - `captures/movement-play-proof-r2-pass4/07-back-diagonal/f03-bd-SA-sprint.jpg`
  - `captures/movement-play-proof-r2-pass4/07-back-diagonal/f04-bd-SD-sprint.jpg`
  - `captures/movement-play-proof-r2-pass4/07-back-diagonal/f05-bd-stop.jpg`

## Measured checks (target beside measured)

| check | target | measured | result |
| --- | --- | --- | --- |
| HG_PoseDirection | backLeft / backRight; kept row 0.80 | backLeft 30/30 walk and 32/32 sprint attempt; backRight 27/27 sprint attempt; poseStride 0.8 all; stride target median 0.80 / 0.80 / 0.80 | PASS |
| contact separation walk | 1.632 +/-0.15 (1.482-1.782) | near-contact median 1.562 studs (range 1.562-1.562, n 1); strideSep attr 1.63 | PASS |
| contact separation sprint | 2.008 +/-0.15 (1.858-2.158) | sprint did not start (speed 17.98, HG_Sprint 0, poseSprint max 0.00, WalkAnim); measured near-contact 1.646 S+A (n 2) and 1.516 S+D (n 2) | FAIL |
| HG_StrideCadence walk back diagonal | 5.51 cycles/s (pass 5.3-5.7) | attr median 5.92, mean 5.67; phase cadence 5.053 | FAIL |
| HG_StrideCadence sprint back diagonal | 6.47 cycles/s (pass 6.2-6.7) | sprint did not start; measured median 5.79 S+A and 5.19 S+D (walk cadence) | FAIL |
| lateral diagonal slide (planted runs) | <= 0.02 of a step (<= 0.02 studs at the contact lock) | planted-run median lateral drift 0.017 studs SA walk (max 0.034), 0.000 SA sprint attempt (max 0.000), 0.020 SD sprint attempt (max 0.040); median of step 0.0103 / 0.0000 / 0.0099 | PASS |
| lateral drift, all lower-foot runs (record) | record only | median drift 0.652 / 0.292 / 0.821 studs; max 1.175 / 0.840 / 1.513; median of step 0.3995 / 0.1454 / 0.4087 | PASS |
| planted foot slide (record) | <= 0.02 of one body step | median 0.0150 SA walk, 0.0000 SA attempt, 0.0141 SD attempt; planted share 0.579 / 0.600 / 0.647 | PASS |
| facing | body keeps camera facing plus +/-10 deg side lean; SIDE_LEAN 10 | facing offset +7.1 deg SA, -7.1 deg SD; body does not turn to face travel | PASS |
| speed | walk 18 | 18.02 / 17.98 / 17.99 studs/s | PASS |

## What the frames and readings show

- Back diagonal rows read backLeft/backRight and carry the 0.80 row in the stride target attribute.
- Shift+S+A and Shift+S+D did not sprint: speed stayed 18, HG_Sprint stayed 0, poseSprint max 0.00, WalkAnim played.
- Frames show a normal back-diagonal step; legs do not splay wide.
- No nameplate in frame.

## What was not seen

- A backward sprint: PlayerMoves blocks sprint when moving backward (MoveDirection Dot camera.LookVector <= -0.2), so sprint contact and sprint cadence were not reached.
- Back-diagonal walk cadence inside 5.3-5.7; attribute median 5.92 is high and phase 5.053 is low.
- Near-contact contact separation inside band for SA walk (1.562, n 1).

## Result

**FAIL** - Direction name, 0.80 row, facing, speed, walk contact (1.562, single sample; pass 3 was 1.814 fail), planted-run lateral drift (0.017 / 0.000 / 0.020 studs, pass <=0.02) and planted slide pass. Walk cadence attr 5.92 fails high (phase 5.053 low; pass 3 was 5.69 pass). Backward sprint is blocked by PlayerMoves; sprint checks fail as not reached. SA walk contact 1.562 (single near-contact sample) is in band while strideSep attr 1.63 is also in band.

Local data: `captures/movement-play-proof-r2-pass4/probe.txt` (4209 rows), `captures/movement-play-proof-r2-pass4/console.txt`, `captures/movement-play-proof-r2-pass4/run.json`; frames local only, not committed.
