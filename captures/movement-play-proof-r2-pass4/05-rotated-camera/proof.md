# Shot 05 - rotated-camera direction rows and scaled stride - movement Play proof R2 pass 4

- **Result:** FAIL
- **Commit tested:** `358b5149f87fd517999b71f2e3fe9713127a5d8d` (`358b5149`)
- **Place:** HidDen Gems [BETA] (PlaceId 102583151469622, GameId 10783977372)
- **PlaceVersion:** before **755**, Play server reports **0**, after **755**
- **Studio owner chat:** BUCK. Lock released by PARTNER (Buffy) at 2026-12-17 06:25 UTC (00:25 Central) before this pass; round 14 closed at 06:36 UTC (00:36 Central) with BETA saved v794, published stays v681. `SAVE-LOCK.md` was not edited; its SHA-256 was unchanged before and after the pass (`3f6c245b2bc4...`). Studio was in Edit before and after; Play started and stopped by the proof run only. No save, no publish, no lock edit, no game source edit.
- **Play pass:** 1 completed Play pass; 5 frames per shot; timeouts 0; console errors 0 (297 console lines).
- **Date (UTC):** 2026-12-17T06:54:10Z to 2026-12-17T06:57:13Z
- **Source note:** Local main 358b5149 (origin/main at pass start; synced to Studio Edit before the run, 32 proof modules identical, all same=True). Game source at test time = 358b5149. origin/main at proof write was d7121904 (newer TEST ONLY rounds landed after the pass). This proof covers 358b5149 only.
- **Clip:** owner clip 8865 (8-direction)
- **Camera:** Scripted proof camera looking +Z (camera yaw -180 deg, 90 deg from the prior -90 deg look +X). Nameplate hidden.
- **Camera deviation:** Yaw change was set by the proof camera script, not by menu or right-stick turn.
- **Frames:**
  - `captures/movement-play-proof-r2-pass4/05-rotated-camera/f01-yaw90-W.jpg`
  - `captures/movement-play-proof-r2-pass4/05-rotated-camera/f02-yaw90-S.jpg`
  - `captures/movement-play-proof-r2-pass4/05-rotated-camera/f03-yaw90-WA.jpg`
  - `captures/movement-play-proof-r2-pass4/05-rotated-camera/f04-yaw90-SA.jpg`
  - `captures/movement-play-proof-r2-pass4/05-rotated-camera/f05-yaw90-A.jpg`

## Measured checks (target beside measured)

| check | target | measured | result |
| --- | --- | --- | --- |
| HG_PoseDirection W | forward row | forward 26/26 steady rows; wrong 0; heading mismatch 0 | PASS |
| contact separation W | 2.040 +/-0.15 (1.890-2.190) | near-contact median 2.568 studs (range 2.568-2.568, n 1); strideSep attr 2.04 | FAIL |
| speed / facing W | 18 walk; facing keeps camera row | 18.13 studs/s; facing offset 0.0 deg | cam | PASS |
| HG_PoseDirection S | back row | back 25/25 steady rows; wrong 0; heading mismatch 0 | PASS |
| contact separation S | 1.530 +/-0.15 (1.380-1.680) | near-contact median 1.613 studs (range 1.442-1.823, n 5); strideSep attr 1.53 | PASS |
| speed / facing S | 18 walk; facing keeps camera row | 18.03 studs/s; facing offset 0.0 deg | cam | PASS |
| HG_PoseDirection WA | forwardLeft row | forwardLeft 28/28 steady rows; wrong 0; heading mismatch 0 | PASS |
| contact separation WA | 1.938 +/-0.15 (1.788-2.088) | near-contact median 1.892 studs (range 1.847-2.188, n 3); strideSep attr 1.94 | PASS |
| speed / facing WA | 18 walk; facing keeps camera row | 18.11 studs/s; facing offset 45.0 deg | cam | PASS |
| HG_PoseDirection SA | backLeft row | backLeft 26/26 steady rows; wrong 0; heading mismatch 0 | PASS |
| contact separation SA | 1.632 +/-0.15 (1.482-1.782) | near-contact median 1.568 studs (range 1.457-1.678, n 2); strideSep attr 1.63 | PASS |
| speed / facing SA | 18 walk; facing keeps camera row | 18.06 studs/s; facing offset 7.1 deg | cam | PASS |
| HG_PoseDirection / speed A (stock strafe) | left row, 18 walk | {'left': 25} steady rows; wrong 0; speed 18.14; facing 10.0 deg | PASS |

## What the frames and readings show

- All five direction names follow the rotated camera, not the world axes.
- S (1.613), W+A (1.892) and S+A (1.568) contact separations read inside band this pass.
- No nameplate in frame.

## What was not seen

- Manual right-stick yaw turn (scripted camera).
- W near-contact median inside 1.89-2.19; the one near-contact sample is 2.568 while strideSep attr 2.04 is in band.
- A near-contact sample (stock strafe; n 0).

## Result

**FAIL** - Direction wiring and heading agreement pass under yaw 90. S (1.613), W+A (1.892; pass 2 was 1.704) and S+A (1.568; pass 2 was 1.804) are in band. W near-contact is a single sample 2.568, above 2.19 (strideSep attr 2.04 in band), so W contact fails. W+A and S+A each carry one trailing transition row (left) after the steady rows.

Local data: `captures/movement-play-proof-r2-pass4/probe.txt` (4209 rows), `captures/movement-play-proof-r2-pass4/console.txt`, `captures/movement-play-proof-r2-pass4/run.json`; frames local only, not committed.
