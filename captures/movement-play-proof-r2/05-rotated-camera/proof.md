# Shot 05 - rotated-camera direction rows and scaled stride - movement Play proof R2

- **Result:** FAIL
- **Commit tested:** `97a3d8bf52c737d2b67b8861423265e8c1d0c73b` (`97a3d8bf`)
- **Place:** HidDen Gems [BETA] (PlaceId 102583151469622, GameId 10783977372)
- **PlaceVersion:** before **755**, Play server reports **0**, after **755**
- **Studio owner chat:** BUCK. Lock was held by PARTNER (Buffy) and was not edited; `SAVE-LOCK.md` SHA-256 unchanged (`565ff3696b90...`). No save, no publish, no game source edit.
- **Play pass:** 1 completed Play pass in the same session; 5 frames per shot; timeouts 0; console errors 0 (299 console lines).
- **Date (UTC):** 2026-12-17T02:34:55Z to 2026-12-17T02:37:40Z
- **Source note:** Local HEAD 97a3d8bf synced to Studio Edit before the run (32 proof modules identical). origin/main moved to 5fd3aaea while the pass ran; this proof covers 97a3d8bf only.
- **Clip:** owner clip 8865 (8-direction)
- **Camera:** Scripted proof camera looking +Z (camera yaw -180 deg, 90 deg from the prior -90 deg look +X). Nameplate hidden.
- **Camera deviation:** Yaw change was set by the proof camera script, not by menu or right-stick turn.
- **Frames:**
  - `captures/movement-play-proof-r2/05-rotated-camera/f01-yaw90-W.jpg`
  - `captures/movement-play-proof-r2/05-rotated-camera/f02-yaw90-S.jpg`
  - `captures/movement-play-proof-r2/05-rotated-camera/f03-yaw90-WA.jpg`
  - `captures/movement-play-proof-r2/05-rotated-camera/f04-yaw90-SA.jpg`
  - `captures/movement-play-proof-r2/05-rotated-camera/f05-yaw90-A.jpg`

## Measured checks (target beside measured)

| check | target | measured | result |
| --- | --- | --- | --- |
| HG_PoseDirection under yaw 90 | W forward(1.00), S back(0.75), WA forwardLeft(0.95), SA backLeft(0.80), A left(0.85 stock) | all steady rows match: W forward 26/26; S back 24/24; WA forwardLeft 27/27; SA backLeft 25/25; A left 24/24; wrong rows 0 | PASS |
| contact separation W | 2.04 +/-0.15 | 4.10 studs | FAIL |
| contact separation S | 1.53 +/-0.15 | 3.89 studs | FAIL |
| contact separation W+A | 1.938 +/-0.15 | 4.17 studs | FAIL |
| contact separation S+A | 1.632 +/-0.15 | 3.41 studs | FAIL |
| HG_Heading vs HG_PoseDirection | same name in steady motion | 0 mismatches in steady rows for all five inputs | PASS |
| speed | 18 walk | 18.29 / 17.86 / 18.04 / 17.94 / 18.0 studs/s | PASS |

## What the frames and readings show

- All five direction names follow the rotated camera, not the world axes.
- Stride scaling changed the stride target attribute per row, but actual foot separation stayed about 3.4-4.2 studs.
- No nameplate in frame.

## What was not seen

- Contact separations near 2.04 / 1.53 / 1.938 / 1.632; all four are about double the target.
- Manual right-stick yaw turn (scripted camera).

## Result

**FAIL** - Direction wiring passes under yaw 90; scaled contact separation fails on all four gait rows because the gait swings legs to about 4 studs.

Local data: `captures/movement-play-proof-r2/probe.txt` (4114 rows), `captures/movement-play-proof-r2/console.txt`, `captures/movement-play-proof-r2/run.json`; frames local only, not committed.
