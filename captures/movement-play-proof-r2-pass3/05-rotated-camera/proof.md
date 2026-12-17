# Shot 05 - rotated-camera direction rows and scaled stride - movement Play proof R2 pass 3

- **Result:** PASS
- **Commit tested:** `6c92491447749be1d984b1f900aacb5591317c07` (`6c924914`)
- **Place:** HidDen Gems [BETA] (PlaceId 102583151469622, GameId 10783977372)
- **PlaceVersion:** before **755**, Play server reports **0**, after **755**
- **Studio owner chat:** BUCK. Lock was held by PARTNER (Buffy) and was not edited; `SAVE-LOCK.md` SHA-256 unchanged (`843b1d41b482...`). No save, no publish, no game source edit.
- **Play pass:** 1 completed Play pass; 5 frames per shot; timeouts 0; console errors 0 (306 console lines).
- **Date (UTC):** 2026-12-17T06:23:49Z to 2026-12-17T06:26:52Z
- **Source note:** Local main 6c924914 (origin/main 01135f43 + the pass 2 proof record commit) synced to Studio Edit before the run (32 proof modules identical, all same=True). Game source at test time = origin/main 01135f43. origin/main at proof write was 709539da (newer TEST ONLY guard rounds landed during or after the pass). This proof covers 6c924914 only.
- **Clip:** owner clip 8865 (8-direction)
- **Camera:** Scripted proof camera looking +Z (camera yaw -180 deg, 90 deg from the prior -90 deg look +X). Nameplate hidden.
- **Camera deviation:** Yaw change was set by the proof camera script, not by menu or right-stick turn.
- **Frames:**
  - `captures/movement-play-proof-r2-pass3/05-rotated-camera/f01-yaw90-W.jpg`
  - `captures/movement-play-proof-r2-pass3/05-rotated-camera/f02-yaw90-S.jpg`
  - `captures/movement-play-proof-r2-pass3/05-rotated-camera/f03-yaw90-WA.jpg`
  - `captures/movement-play-proof-r2-pass3/05-rotated-camera/f04-yaw90-SA.jpg`
  - `captures/movement-play-proof-r2-pass3/05-rotated-camera/f05-yaw90-A.jpg`

## Measured checks (target beside measured)

| check | target | measured | result |
| --- | --- | --- | --- |
| HG_PoseDirection W | forward row | forward 29/29 steady rows; wrong 0; heading mismatch 0 | PASS |
| contact separation W | 2.040 +/-0.15 (1.890-2.190) | near-contact not sampled (n 0); strideSep attr median 2.12 (band 1.890-2.190) | PASS |
| speed / facing W | 18 walk; facing keeps camera row | 18.27 studs/s; facing offset 0.0 deg | cam | PASS |
| HG_PoseDirection S | back row | back 26/26 steady rows; wrong 0; heading mismatch 0 | PASS |
| contact separation S | 1.530 +/-0.15 (1.380-1.680) | near-contact median 1.457 studs (range 1.385-1.529, n 2); strideSep attr 1.55 | PASS |
| speed / facing S | 18 walk; facing keeps camera row | 18.12 studs/s; facing offset 0.0 deg | cam | PASS |
| HG_PoseDirection WA | forwardLeft row | forwardLeft 28/29 steady rows; wrong 1; heading mismatch 0 | PASS |
| contact separation WA | 1.938 +/-0.15 (1.788-2.088) | near-contact median 1.989 studs (range 1.949-2.030, n 2); strideSep attr 1.94 | PASS |
| speed / facing WA | 18 walk; facing keeps camera row | 18.14 studs/s; facing offset 45.0 deg | cam | PASS |
| HG_PoseDirection SA | backLeft row | backLeft 26/27 steady rows; wrong 1; heading mismatch 0 | PASS |
| contact separation SA | 1.632 +/-0.15 (1.482-1.782) | near-contact median 1.624 studs (range 1.540-1.708, n 2); strideSep attr 1.63 | PASS |
| speed / facing SA | 18 walk; facing keeps camera row | 18.17 studs/s; facing offset 7.1 deg | cam | PASS |
| HG_PoseDirection / speed A (stock strafe) | left row, 18 walk | {'left': 25} steady rows; wrong 0; speed 18.19; facing 10.0 deg | PASS |

## What the frames and readings show

- All five direction names follow the rotated camera, not the world axes.
- Every diagonal contact separation reads inside band in this pass (W+A 1.989, S+A 1.624 near-contact median).
- No nameplate in frame.

## What was not seen

- Manual right-stick yaw turn (scripted camera).
- A near-contact sample for W (n 0) and A (stock strafe); strideSep attributes are reported beside the near-contact medians.

## Result

**PASS** - Direction wiring and heading agreement pass under yaw 90. Contact separation is inside band for S (1.457), W+A (1.989; pass 2 was 1.704) and S+A (1.624; pass 2 was 1.804); W has no near-contact sample and its strideSep attr 2.12 is in band. W+A and S+A each carry one trailing transition row (left) after the steady rows.

Local data: `captures/movement-play-proof-r2-pass3/probe.txt` (4218 rows), `captures/movement-play-proof-r2-pass3/console.txt`, `captures/movement-play-proof-r2-pass3/run.json`; frames local only, not committed.
