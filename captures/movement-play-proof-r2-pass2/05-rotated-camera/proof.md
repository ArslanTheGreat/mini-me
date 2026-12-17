# Shot 05 - rotated-camera direction rows and scaled stride - movement Play proof R2 pass 2

- **Result:** FAIL
- **Commit tested:** `8231eeb992254af0b1854144c4d639568fd9229d` (`8231eeb9`)
- **Place:** HidDen Gems [BETA] (PlaceId 102583151469622, GameId 10783977372)
- **PlaceVersion:** before **755**, Play server reports **0**, after **755**
- **Studio owner chat:** BUCK. Lock was held by PARTNER (Buffy) and was not edited; `SAVE-LOCK.md` SHA-256 unchanged (`843b1d41b482...`). No save, no publish, no game source edit.
- **Play pass:** 1 completed Play pass in the same session; 5 frames per shot; timeouts 0; console errors 0 (295 console lines).
- **Date (UTC):** 2026-12-17T04:11:19Z to 2026-12-17T04:14:18Z
- **Source note:** Local HEAD 8231eeb9 synced to Studio Edit before the run (32 proof modules identical). origin/main was still 8231eeb9 at proof write. This proof covers 8231eeb9 only.
- **Clip:** owner clip 8865 (8-direction)
- **Camera:** Scripted proof camera looking +Z (camera yaw -180 deg, 90 deg from the prior -90 deg look +X). Nameplate hidden.
- **Camera deviation:** Yaw change was set by the proof camera script, not by menu or right-stick turn.
- **Frames:**
  - `captures/movement-play-proof-r2-pass2/05-rotated-camera/f01-yaw90-W.jpg`
  - `captures/movement-play-proof-r2-pass2/05-rotated-camera/f02-yaw90-S.jpg`
  - `captures/movement-play-proof-r2-pass2/05-rotated-camera/f03-yaw90-WA.jpg`
  - `captures/movement-play-proof-r2-pass2/05-rotated-camera/f04-yaw90-SA.jpg`
  - `captures/movement-play-proof-r2-pass2/05-rotated-camera/f05-yaw90-A.jpg`

## Measured checks (target beside measured)

| check | target | measured | result |
| --- | --- | --- | --- |
| HG_PoseDirection under yaw 90 | W forward(1.00), S back(0.75), WA forwardLeft(0.95), SA backLeft(0.80), A left(0.85 stock) | all steady rows match: W forward 25/25; S back 22/22; WA forwardLeft 26/26; SA backLeft 25/25; A left 24/24; wrong rows 0 | PASS |
| contact separation W | 2.04 +/-0.15 | 2.036 studs (range 1.991-2.081); strideSep attr 2.08 | PASS |
| contact separation S | 1.53 +/-0.15 | 1.622 studs (range 1.34-1.702); strideSep attr 1.56 | PASS |
| contact separation W+A | 1.938 +/-0.15 | 1.704 studs (range 1.698-1.895); strideSep attr 1.975 | FAIL |
| contact separation S+A | 1.632 +/-0.15 | 1.804 studs (range 1.794-1.815); strideSep attr 1.66; 0.022 above band | FAIL |
| HG_Heading vs HG_PoseDirection | same name in steady motion | 0 mismatches in steady rows for all five inputs | PASS |
| speed | 18 walk | 18.06 / 18.04 / 18.05 / 17.95 / 18.12 studs/s | PASS |

## What the frames and readings show

- All five direction names follow the rotated camera, not the world axes.
- W and S contact separations are inside band; W+A is low and S+A is 0.022 high.
- No nameplate in frame.

## What was not seen

- Contact separation inside band for W+A (1.704 vs 1.788-2.088) and S+A (1.804 vs 1.482-1.782).
- Manual right-stick yaw turn (scripted camera).

## Result

**FAIL** - Direction wiring and heading agreement pass under yaw 90; W and S contact pass. W+A contact 1.704 is below 1.788; S+A contact 1.804 is 0.022 above 1.782. StrideSep attributes are closer to targets (1.975 / 1.66).

Local data: `captures/movement-play-proof-r2-pass2/probe.txt` (4113 rows), `captures/movement-play-proof-r2-pass2/console.txt`, `captures/movement-play-proof-r2-pass2/run.json`; frames local only, not committed.
