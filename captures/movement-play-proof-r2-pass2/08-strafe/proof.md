# Shot 08 - strafes keep the stock clip - movement Play proof R2 pass 2

- **Result:** PASS
- **Commit tested:** `8231eeb992254af0b1854144c4d639568fd9229d` (`8231eeb9`)
- **Place:** HidDen Gems [BETA] (PlaceId 102583151469622, GameId 10783977372)
- **PlaceVersion:** before **755**, Play server reports **0**, after **755**
- **Studio owner chat:** BUCK. Lock was held by PARTNER (Buffy) and was not edited; `SAVE-LOCK.md` SHA-256 unchanged (`843b1d41b482...`). No save, no publish, no game source edit.
- **Play pass:** 1 completed Play pass in the same session; 5 frames per shot; timeouts 0; console errors 0 (295 console lines).
- **Date (UTC):** 2026-12-17T04:11:19Z to 2026-12-17T04:14:18Z
- **Source note:** Local HEAD 8231eeb9 synced to Studio Edit before the run (32 proof modules identical). origin/main was still 8231eeb9 at proof write. This proof covers 8231eeb9 only.
- **Clip:** owner clip 8865 (8-direction, strafes)
- **Camera:** Scripted proof camera: behind the body, centered. Nameplate hidden.
- **Camera deviation:** Behind-body strafe proof camera, not a fixed side view.
- **Frames:**
  - `captures/movement-play-proof-r2-pass2/08-strafe/f01-strafe-A.jpg`
  - `captures/movement-play-proof-r2-pass2/08-strafe/f02-strafe-D.jpg`
  - `captures/movement-play-proof-r2-pass2/08-strafe/f03-strafe-A-held.jpg`
  - `captures/movement-play-proof-r2-pass2/08-strafe/f04-strafe-D-held.jpg`
  - `captures/movement-play-proof-r2-pass2/08-strafe/f05-stand.jpg`

## Measured checks (target beside measured)

| check | target | measured | result |
| --- | --- | --- | --- |
| HG_StrideActive | false on pure strafe (along-share 0.1736 below 0.5 gate) | false in all steady rows A 50/50, A held 29/29, D 48/48, D held 28/28; stock R6 strafe clip plays | PASS |
| HG_PoseDirection | left / right; facing 0 deg from camera, side lean +/-10 deg | left 50/50 and 29/29 held; right 48/48 and 28/28 held; facing offset +10.0 / -10.0 deg (side lean); no turn to travel | PASS |
| speed | 18 walk (17.5-18.5) | 18.17 / 18.09 / 18.19 / 18.11 studs/s | PASS |
| lean / bank | lean <=10 deg, bank <=8 deg | poseLean 3.4-3.5 deg; torso roll +/-5.0 deg; poseBank 0.0 deg | PASS |
| return to stand | clean stop and stand | stand speed 0.0; HG_StrideActive false; pose direction returns forward; no slide | PASS |

## What the frames and readings show

- Strafe keeps the stock clip: HG_StrideActive false and feet stay low (sole rise 0.71-0.76 studs).
- Body faces the camera with a 10-degree side lean; it does not turn to travel.
- Clean return to stand in f05-stand.jpg.
- No nameplate in frame.

## What was not seen

- Any stride writer taking the hips on pure strafe.

## Result

**PASS** - All Shot 08 checks pass. Facing offset +/-10 deg is the side lean read, not a turn toward travel.

Local data: `captures/movement-play-proof-r2-pass2/probe.txt` (4113 rows), `captures/movement-play-proof-r2-pass2/console.txt`, `captures/movement-play-proof-r2-pass2/run.json`; frames local only, not committed.
