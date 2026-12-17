# Shot 08 - strafes keep the stock clip - movement Play proof R2 pass 3

- **Result:** PASS
- **Commit tested:** `6c92491447749be1d984b1f900aacb5591317c07` (`6c924914`)
- **Place:** HidDen Gems [BETA] (PlaceId 102583151469622, GameId 10783977372)
- **PlaceVersion:** before **755**, Play server reports **0**, after **755**
- **Studio owner chat:** BUCK. Lock was held by PARTNER (Buffy) and was not edited; `SAVE-LOCK.md` SHA-256 unchanged (`843b1d41b482...`). No save, no publish, no game source edit.
- **Play pass:** 1 completed Play pass; 5 frames per shot; timeouts 0; console errors 0 (306 console lines).
- **Date (UTC):** 2026-12-17T06:23:49Z to 2026-12-17T06:26:52Z
- **Source note:** Local main 6c924914 (origin/main 01135f43 + the pass 2 proof record commit) synced to Studio Edit before the run (32 proof modules identical, all same=True). Game source at test time = origin/main 01135f43. origin/main at proof write was 709539da (newer TEST ONLY guard rounds landed during or after the pass). This proof covers 6c924914 only.
- **Clip:** owner clip 8865 (8-direction, strafes)
- **Camera:** Scripted proof camera: behind the body, centered. Nameplate hidden.
- **Camera deviation:** Behind-body strafe proof camera, not a fixed side view.
- **Frames:**
  - `captures/movement-play-proof-r2-pass3/08-strafe/f01-strafe-A.jpg`
  - `captures/movement-play-proof-r2-pass3/08-strafe/f02-strafe-D.jpg`
  - `captures/movement-play-proof-r2-pass3/08-strafe/f03-strafe-A-held.jpg`
  - `captures/movement-play-proof-r2-pass3/08-strafe/f04-strafe-D-held.jpg`
  - `captures/movement-play-proof-r2-pass3/08-strafe/f05-stand.jpg`

## Measured checks (target beside measured)

| check | target | measured | result |
| --- | --- | --- | --- |
| HG_StrideActive / rows A | false on pure strafe; left row; facing +10 deg side lean | strideActive [0.0]; left 51/51 steady; facing +10.0 deg; speed 18.24; heading mismatch 0 | PASS |
| HG_StrideActive / rows A_held | false on pure strafe; left row; facing +10 deg side lean | strideActive [0.0]; left 33/33 steady; facing +10.0 deg; speed 18.13; heading mismatch 0 | PASS |
| HG_StrideActive / rows D | false on pure strafe; right row; facing -10 deg side lean | strideActive [0.0]; right 50/50 steady; facing -10.0 deg; speed 18.19; heading mismatch 0 | PASS |
| HG_StrideActive / rows D_held | false on pure strafe; right row; facing -10 deg side lean | strideActive [0.0]; right 29/29 steady; facing -10.0 deg; speed 18.22; heading mismatch 0 | PASS |
| lean / bank | lean <=10 deg, bank <=8 deg | poseLean max 5.3 deg; torso roll median +/-5.0 deg; poseBank 0.0 deg | PASS |
| return to stand | clean stop and stand | stand speed 0.00 (n 103); HG_StrideActive [0.0]; pose direction returns forward ({'forward': 15} tail) | PASS |

## What the frames and readings show

- Strafe keeps the stock clip: HG_StrideActive false and feet stay low (sole rise 0.71-0.76 studs).
- Body faces the camera with a 10-degree side lean; it does not turn to travel.
- Clean return to stand in f05-stand.jpg.
- No nameplate in frame.

## What was not seen

- Any stride writer taking the hips on pure strafe.

## Result

**PASS** - All Shot 08 checks pass. Facing offset +/-10 deg is the side lean read, not a turn toward travel.

Local data: `captures/movement-play-proof-r2-pass3/probe.txt` (4218 rows), `captures/movement-play-proof-r2-pass3/console.txt`, `captures/movement-play-proof-r2-pass3/run.json`; frames local only, not committed.
