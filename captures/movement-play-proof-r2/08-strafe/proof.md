# Shot 08 - strafes keep the stock clip - movement Play proof R2

- **Result:** PASS
- **Commit tested:** `97a3d8bf52c737d2b67b8861423265e8c1d0c73b` (`97a3d8bf`)
- **Place:** HidDen Gems [BETA] (PlaceId 102583151469622, GameId 10783977372)
- **PlaceVersion:** before **755**, Play server reports **0**, after **755**
- **Studio owner chat:** BUCK. Lock was held by PARTNER (Buffy) and was not edited; `SAVE-LOCK.md` SHA-256 unchanged (`565ff3696b90...`). No save, no publish, no game source edit.
- **Play pass:** 1 completed Play pass in the same session; 5 frames per shot; timeouts 0; console errors 0 (299 console lines).
- **Date (UTC):** 2026-12-17T02:34:55Z to 2026-12-17T02:37:40Z
- **Source note:** Local HEAD 97a3d8bf synced to Studio Edit before the run (32 proof modules identical). origin/main moved to 5fd3aaea while the pass ran; this proof covers 97a3d8bf only.
- **Clip:** owner clip 8865 (8-direction, strafes)
- **Camera:** Scripted proof camera: behind the body, centered. Nameplate hidden.
- **Camera deviation:** Behind-body strafe proof camera, not a fixed side view.
- **Frames:**
  - `captures/movement-play-proof-r2/08-strafe/f01-strafe-A.jpg`
  - `captures/movement-play-proof-r2/08-strafe/f02-strafe-D.jpg`
  - `captures/movement-play-proof-r2/08-strafe/f03-strafe-A-held.jpg`
  - `captures/movement-play-proof-r2/08-strafe/f04-strafe-D-held.jpg`
  - `captures/movement-play-proof-r2/08-strafe/f05-stand.jpg`

## Measured checks (target beside measured)

| check | target | measured | result |
| --- | --- | --- | --- |
| HG_StrideActive | false on pure strafe (along-share 0.1736 below 0.5 gate) | false in all steady rows A and D; stock R6 strafe clip plays | PASS |
| HG_PoseDirection | left / right; facing 0 deg from camera, side lean +/-10 deg | left 51/51 and 30/30 held; right 51/51 and 28/28 held; facing offset +10.0 / -10.0 deg (side lean); no turn to travel | PASS |
| speed | 18 walk (17.5-18.5) | 18.16 / 17.96 / 18.09 / 18.01 studs/s | PASS |
| lean / bank | lean <=10 deg, bank <=8 deg | poseLean 3.3-3.7 deg; torso roll +/-5.0 deg; poseBank 0.0 deg | PASS |
| return to stand | clean stop and stand | stand speed 0.0; HG_StrideActive false; pose direction returns forward; no slide | PASS |

## What the frames and readings show

- Strafe keeps the stock clip: HG_StrideActive false and feet stay low (sole rise 0.50 studs).
- Body faces the camera with a 10-degree side lean; it does not turn to travel.
- Clean return to stand in f05-stand.jpg.
- No nameplate in frame.

## What was not seen

- Any stride writer taking the hips on pure strafe.

## Result

**PASS** - All Shot 08 checks pass. Facing offset +/-10 deg is the side lean read, not a turn toward travel.

Local data: `captures/movement-play-proof-r2/probe.txt` (4114 rows), `captures/movement-play-proof-r2/console.txt`, `captures/movement-play-proof-r2/run.json`; frames local only, not committed.
